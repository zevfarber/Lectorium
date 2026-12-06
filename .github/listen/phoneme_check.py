#!/usr/bin/env python3
"""Sound-by-sound listener for the languages voiced through IPA pins (started 2026-12-06, Zev's yes).

Whisper cannot judge Ancient Greek, Latin, Old English or Akkadian: the voice is a borrowed (German or
English) voice reading the sounds we pin for each word, so there is no language for Whisper to write.
What we can compare instead is sounds: a phone recognizer writes down the sounds it hears (in IPA) and
we line them up against the IPA the voice was given (texts.json holds the exact request).

Recognizer: facebook/wav2vec2-xlsr-53-espeak-cv-ft (multilingual, writes IPA phones). Both sides are
reduced to broad sound classes before comparing (stress and length dropped, close variants merged),
because no recognizer hears vowel length or fine vowel quality reliably on a borrowed voice; what it
does hear is a missing, extra or wrong word, a letter name read aloud, a garble.

Two modes:
  --calibrate N   N clips per language: each clip is compared with its own request (the real score)
                  and with two planted mistakes — (a) one word of the request swapped for a word from
                  another clip, (b) the request of a different clip of similar length — to measure how
                  well the score separates a good clip from a bad one. Writes phoneme/CALIBRATION.md.
  --sweep         every clip not yet checked at its current version (git blob id), like sweep.py.
Results go to the `listen-results` branch (phoneme/<story>.json); the site is never touched.
"""
import argparse, json, os, random, re, statistics, subprocess, sys, time, unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from listen_check import error_rate  # noqa: E402
from sweep import clip_blobs, push_results, shard_of  # noqa: E402

PINNED = ["Ancient Greek", "Latin", "Old English", "Akkadian (Old Babylonian)", "Old Norse"]
MODEL = "facebook/wav2vec2-xlsr-53-espeak-cv-ft"
PH = re.compile(r'<phoneme[^>]*\bph="([^"]*)"[^>]*>(.*?)</phoneme>', re.S)

# Broad classes. Order matters: multi-character units first.
MULTI = [("t͡s", "ts"), ("d͡z", "dz"), ("t͡ʃ", "tʃ"), ("d͡ʒ", "dʒ"), ("ts", "ts"), ("dz", "dz"), ("tʃ", "tʃ"),
         ("dʒ", "dʒ"), ("aɪ", "a i"), ("aʊ", "a u"), ("ɔʏ", "o i"), ("ɛʊ", "e u"), ("eɪ", "e i"), ("oʊ", "o u")]
CLASS = {
    "a": "a", "ɑ": "a", "æ": "a", "ɐ": "a", "ʌ": "a", "ɒ": "o",
    "e": "e", "ɛ": "e", "ə": "e", "ɜ": "e", "œ": "e", "ø": "e", "ɘ": "e",
    "i": "i", "ɪ": "i", "y": "i", "ʏ": "i", "ɨ": "i", "j": "j",
    "o": "o", "ɔ": "o", "u": "u", "ʊ": "u", "ɯ": "u", "w": "w", "ʋ": "w", "v": "v",
    "p": "p", "b": "b", "t": "t", "d": "d", "k": "k", "g": "g", "ɡ": "g", "q": "k", "ʔ": "",
    "f": "f", "θ": "θ", "ð": "ð", "s": "s", "z": "z", "ʃ": "ʃ", "ʒ": "ʒ", "x": "x", "χ": "x", "ç": "x",
    "ɣ": "g", "h": "h", "ħ": "h", "ʕ": "", "m": "m", "n": "n", "ŋ": "n", "ɲ": "n", "l": "l", "ɫ": "l", "ʎ": "l",
    "r": "r", "ɾ": "r", "ɹ": "r", "ʁ": "r", "ʀ": "r", "ɐ̯": "a", "ʂ": "ʃ", "ɕ": "ʃ", "ʐ": "ʒ", "ʑ": "ʒ",
    "ṣ": "s", "ṭ": "t",
}
DROP = set("ˈˌːˑ̯̩̃͡ʰʲʷ.‿|-_ ")


def broad(ipa):
    """IPA string -> list of broad sound classes (word boundaries ignored)."""
    s = unicodedata.normalize("NFC", ipa.lower())
    for a, b in MULTI:
        s = s.replace(a, " " + b + " ")
    out = []
    for tok in s.split():
        if tok in ("ts", "dz", "tʃ", "dʒ"):
            out.append(tok)
            continue
        for ch in unicodedata.normalize("NFD", tok):
            if ch in DROP or unicodedata.category(ch) == "Mn":
                continue
            c = CLASS.get(ch)
            if c is None:
                c = ch if ch.isalpha() else ""
            if c:
                out.append(c)
    # a doubled sound (geminate, or a long vowel written twice) counts once: the recognizer rarely hears it
    return [c for k, c in enumerate(out) if k == 0 or c != out[k - 1]]


def request_words(said):
    """The IPA of each word the voice was asked to say, in order (from the SSML of texts.json)."""
    if said.lstrip().startswith("{"):
        try:
            said = json.loads(said).get("ssml") or json.loads(said).get("text") or said
        except ValueError:
            pass
    return [m.group(1) for m in PH.finditer(said)]


class Listener:
    def __init__(self):
        import torch
        from transformers import AutoProcessor, AutoModelForCTC
        self.torch = torch
        self.proc = AutoProcessor.from_pretrained(MODEL)
        self.model = AutoModelForCTC.from_pretrained(MODEL).eval()

    def hear(self, path):
        import numpy as np
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-f", "f32le", "-ac", "1", "-ar", "16000", "-"],
                             capture_output=True, check=True).stdout
        x = np.frombuffer(raw, dtype=np.float32)
        inp = self.proc(x, sampling_rate=16000, return_tensors="pt")
        with self.torch.no_grad():
            ids = self.model(inp.input_values).logits.argmax(-1)
        return self.proc.batch_decode(ids)[0]


def score(ref_words, heard):
    ref = broad(" ".join(ref_words))
    return round(error_rate(ref, broad(heard)), 3), len(ref)


def word_scores(ref_words, heard):
    """Per word of the request: the share of its broad sounds the recognizer heard differently, from one
    edit-distance alignment of the whole clip (so a single wrong word stands out even in a long line)."""
    ref, owner = [], []
    for k, w in enumerate(ref_words):
        b = broad(w)
        ref += b
        owner += [k] * len(b)
    hyp = broad(heard)
    n, m = len(ref), len(hyp)
    D = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(n + 1):
        D[i][0] = i
    for j in range(m + 1):
        D[0][j] = j
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            D[i][j] = min(D[i - 1][j - 1] + (ref[i - 1] != hyp[j - 1]), D[i - 1][j] + 1, D[i][j - 1] + 1)
    bad = [0.0] * len(ref_words)
    i, j = n, m
    while i > 0 or j > 0:
        if i > 0 and j > 0 and D[i][j] == D[i - 1][j - 1] + (ref[i - 1] != hyp[j - 1]):
            bad[owner[i - 1]] += ref[i - 1] != hyp[j - 1]
            i, j = i - 1, j - 1
        elif i > 0 and D[i][j] == D[i - 1][j] + 1:
            bad[owner[i - 1]] += 1
            i -= 1
        else:
            if i > 0:
                bad[owner[i - 1]] += 0.5          # an inserted sound is charged to the word it falls in
            j -= 1
    sizes = [max(1, len(broad(w))) for w in ref_words]
    return [round(min(1.0, b / s), 2) for b, s in zip(bad, sizes)]


# Tuned on the 2026-12-06 calibration (160 real clips, 5 planted one-word swaps each): a word is flagged when this
# share of its sounds is heard wrong (and it has 3+ sounds). Catch rate of a planted wrong word / clips flagged that
# were not planted: Greek 79%/5%, Latin 80%/5%, Old English 74%/18%, Akkadian 82%/8%.
WORD_FLAG = {"Akkadian (Old Babylonian)": 0.6}
WORD_FLAG_DEFAULT = 0.7
WORD_MIN = 3
# Whole-clip line: the 90th percentile of real clips + 0.02 (same calibration); catches 100% of wrong-clip plants.
CLIP_FLAG = {"Ancient Greek": 0.31, "Latin": 0.21, "Old English": 0.37, "Akkadian (Old Babylonian)": 0.28}


def flagged_words(ref_words, heard, lang=None):
    sc = word_scores(ref_words, heard)
    th = WORD_FLAG.get(lang, WORD_FLAG_DEFAULT)
    return [k for k, (w, x) in enumerate(zip(ref_words, sc)) if x >= th and len(broad(w)) >= WORD_MIN], sc


def stories(lib, langs):
    return [e for e in lib if e.get("language") in langs]


def fetch_clip(sid):
    subprocess.run(["git", "sparse-checkout", "add", "/audio/%s/*.mp3" % sid, "/audio/%s/texts.json" % sid,
                    "/audio/%s/voice.txt" % sid], check=True, capture_output=True)


def calibrate(n, results, seed=7):
    rnd = random.Random(seed)
    lib = json.load(open("stories.json", encoding="utf-8"))["stories"]
    off = set(json.load(open("audio/_off.json", encoding="utf-8")).get("ids", []))
    blobs = clip_blobs()
    L = Listener()
    rows = []
    for lang in PINNED:
        cands = [e["id"] for e in stories(lib, [lang]) if e["id"] in blobs and e["id"] not in off]
        rnd.shuffle(cands)
        picked = []
        for sid in cands[:max(4, n // 4)]:
            tpath = "audio/%s/texts.json" % sid
            if not os.path.exists(tpath):
                fetch_clip(sid)
            if not os.path.exists(tpath):
                continue
            given = json.load(open(tpath, encoding="utf-8"))
            for i in sorted(blobs[sid]):
                w = request_words(given.get(str(i), ""))
                if 4 <= len(w) <= 40:
                    picked.append((sid, i, w))
        rnd.shuffle(picked)
        picked = picked[:n]
        pool = [w for _, _, ws in picked for w in ws]
        for sid, i, words in picked:
            fetch_clip(sid)
            try:
                heard = L.hear("audio/%s/%d.mp3" % (sid, i))
            except Exception as ex:
                rows.append({"lang": lang, "id": sid, "i": i, "error": str(ex)[:200]})
                continue
            real, nref = score(words, heard)
            swapped = list(words)
            k = rnd.randrange(len(swapped))
            alt = [w for w in pool if broad(w) != broad(swapped[k]) and abs(len(w) - len(swapped[k])) <= 3] or pool
            swapped[k] = rnd.choice(alt)
            one_wrong, _ = score(swapped, heard)
            fl_real, sc_real = flagged_words(words, heard, lang)
            fl_swap, _ = flagged_words(swapped, heard, lang)
            others = [ws for s2, i2, ws in picked if (s2, i2) != (sid, i)]
            other = min(others, key=lambda ws: abs(len(" ".join(ws)) - len(" ".join(words)))) if others else words
            wrong_clip, _ = score(other, heard)
            rows.append({"lang": lang, "id": sid, "i": i, "n": nref, "words": len(words), "real": real,
                         "one_word_wrong": one_wrong, "wrong_clip": wrong_clip,
                         "flags_real": [words[x] for x in fl_real], "swap_caught": k in fl_swap,
                         "word_scores": sc_real,
                         "said": " ".join(words), "heard": heard})
            print(lang, sid, i, real, one_wrong, wrong_clip, flush=True)
    os.makedirs(os.path.join(results, "phoneme"), exist_ok=True)
    json.dump(rows, open(os.path.join(results, "phoneme", "calibration.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=0)
    md = ["# Sound-by-sound listener — calibration", "",
          "Recognizer: `%s`. Score = share of broad sounds that differ (0 = identical)." % MODEL,
          "Planted mistakes: the same clip scored against its request with one word swapped, and against "
          "another clip's request.", "",
          "| Language | Clips | Real (median / 90th pct) | One word wrong (median) | Whole clip wrong (median) | "
          "Gain from one wrong word (median) | Catch rate at line | One wrong word caught (word check) | Clips with a flagged word (real) |",
          "|---|---|---|---|---|---|---|---|---|"]
    for lang in PINNED:
        r = [x for x in rows if x["lang"] == lang and "real" in x]
        if not r:
            md.append("| %s | 0 | | | | | |" % lang)
            continue
        real = sorted(x["real"] for x in r)
        p90 = real[min(len(real) - 1, int(0.9 * len(real)))]
        gain = statistics.median(x["one_word_wrong"] - x["real"] for x in r)
        line = p90 + 0.02
        caught = sum(1 for x in r if x["wrong_clip"] > line) / len(r)
        md.append("| %s | %d | %.2f / %.2f | %.2f | %.2f | %+.3f | whole clip wrong caught %d%% at %.2f | %d%% | %d%% |" % (
            lang, len(r), statistics.median(real), p90, statistics.median(x["one_word_wrong"] for x in r),
            statistics.median(x["wrong_clip"] for x in r), gain, round(100 * caught), line,
            round(100 * sum(x["swap_caught"] for x in r) / len(r)), round(100 * sum(bool(x["flags_real"]) for x in r) / len(r))))
    md += ["", "Rows with the largest real score (most likely real faults), per language:", ""]
    for lang in PINNED:
        r = sorted((x for x in rows if x["lang"] == lang and "real" in x), key=lambda x: -x["real"])[:5]
        for x in r:
            md.append("- %s · %s/%d · %.2f · flagged words: %s · said: %s · heard: %s" % (lang, x["id"], x["i"], x["real"], ", ".join(x["flags_real"]) or "none", x["said"][:160], x["heard"][:160]))
    open(os.path.join(results, "phoneme", "CALIBRATION.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
    push_results(results, "phoneme listener: calibration (%d clips)" % len(rows))


def sweep(results, shard, shards, minutes, flag):
    lib = json.load(open("stories.json", encoding="utf-8"))["stories"]
    off = set(json.load(open("audio/_off.json", encoding="utf-8")).get("ids", []))
    blobs = clip_blobs()
    deadline = time.time() + minutes * 60
    rdir = os.path.join(results, "phoneme")
    os.makedirs(rdir, exist_ok=True)
    todo = [e["id"] for e in stories(lib, PINNED) if e["id"] in blobs and e["id"] not in off
            and shard_of(e["id"], shards) == shard]
    L = None
    done = 0
    for sid in todo:
        if time.time() > deadline:
            break
        rpath = os.path.join(rdir, sid + ".json")
        res = json.load(open(rpath, encoding="utf-8")) if os.path.exists(rpath) else {"story": sid, "clips": {}}
        want = sorted(i for i, b in blobs[sid].items() if res["clips"].get(str(i), {}).get("blob") != b)
        if not want:
            continue
        fetch_clip(sid)
        lang = next(e["language"] for e in lib if e["id"] == sid)
        tpath = "audio/%s/texts.json" % sid
        given = json.load(open(tpath, encoding="utf-8")) if os.path.exists(tpath) else {}
        if L is None:
            L = Listener()
        for i in want:
            if time.time() > deadline:
                break
            words = request_words(given.get(str(i), ""))
            row = {"blob": blobs[sid][i], "said": " ".join(words)}
            if not words:
                row["skipped"] = "no-ipa"
            else:
                try:
                    row["heard"] = L.hear("audio/%s/%d.mp3" % (sid, i))
                    row["err"], row["n"] = score(words, row["heard"])
                    fl, sc = flagged_words(words, row["heard"], lang)
                    row["words_flagged"] = [words[x] for x in fl]
                    row["flag"] = row["err"] > CLIP_FLAG.get(lang, flag) or bool(fl)
                except Exception as ex:
                    row["error"] = str(ex)[:300]
            res["clips"][str(i)] = row
            done += 1
        json.dump(res, open(rpath, "w", encoding="utf-8"), ensure_ascii=False, indent=0, sort_keys=True)
    push_results(results, "phoneme listener shard %d: %d clips" % (shard, done))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--results", required=True)
    ap.add_argument("--calibrate", type=int, default=0)
    ap.add_argument("--sweep", action="store_true")
    ap.add_argument("--shard", type=int, default=0)
    ap.add_argument("--shards", type=int, default=1)
    ap.add_argument("--minutes", type=float, default=300)
    ap.add_argument("--flag", type=float, default=0.35)
    a = ap.parse_args()
    if a.calibrate:
        calibrate(a.calibrate, a.results)
    if a.sweep:
        sweep(a.results, a.shard, a.shards, a.minutes, a.flag)
