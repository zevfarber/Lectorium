#!/usr/bin/env python3
"""Phoneme check for sample readings (2026-12-08). Zev: "why is the best way to decide this based on my ear?
These are languages that I don't know at all." A machine check:

  1. A language-independent phoneme recognizer (facebook/wav2vec2-lv-60-espeak-cv-ft, trained to write the
     sounds it hears in IPA, not words of any language) transcribes each sample.
  2. The intended sounds come from the convention itself (say_g2p.ideal_ipa etc.), not from what any voice
     was able to send, so a voice that turns ġ into g or drops ʿ loses for it.
  3. Both are reduced to broad sound classes (vowel length, stress, aspiration and fine vowel quality are
     ignored: the recognizer does not hear them reliably) and aligned. Score = share of intended sounds heard
     (100% - phone error rate), plus how many of the convention's distinctive sounds (ʕ ħ ɣ x q θ ð ʔ ʃ ts)
     came out as themselves.

Scores only compare samples of the SAME passage with each other; they are not absolute. The recognizer has
its own habits (it hears German r as r, and is weakest on sounds rare in its training data: ʕ ħ q).

Reads audio-pilot/voices/voices.json; writes a "score" line into each work and audio-pilot/voices/scores.json.
"""
import json, os, re, sys, unicodedata as U

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import say_g2p as S

OUT = "audio-pilot/voices"
MODEL = "facebook/wav2vec2-lv-60-espeak-cv-ft"
KEY_SOUNDS = set("ʕħɣxqθðʔʃ") | {"ʦ", "ʧ", "ʤ"}

# ------------------------------------------------------------------ broad classes
AFFR = [("t͡ʃ", "ʧ"), ("tʃ", "ʧ"), ("d͡ʒ", "ʤ"), ("dʒ", "ʤ"), ("t͡s", "ʦ"), ("ts", "ʦ"), ("d͡z", "ʣ"), ("dz", "ʣ")]
DROP = set("ˈˌːˑʰʼˤ̥̩̯̃͡‿ʲʷ.-'’ 0123456789") | {"̆", "̚", "͡", "˞"}
CLASS = {}
for k, v in {"aɑɐæäʌ": "a", "eɛəɜɘ": "e", "iɪɨ": "i", "oɔɒ": "o", "uʊɯ": "u", "yʏ": "y", "øœ": "ø",
             "rɾʁʀɹɽ": "r", "χ": "x", "ç": "x", "ʋ": "v", "ɓ": "b", "ɗ": "d", "ɲɳ": "n", "ʈ": "t", "ɖ": "d",
             "ɭɫ": "l", "ɡ": "g", "ɕʂ": "ʃ", "ʑʐ": "ʒ", "ʍ": "w", "ɦ": "h"}.items():
    for c in k:
        CLASS[c] = v


def broad(ipa):
    s = U.normalize("NFD", ipa)
    for a, b in AFFR:
        s = s.replace(a, b)
    out = []
    for ch in s:
        if ch in DROP or U.category(ch) == "Mn":
            continue
        ch = CLASS.get(ch, ch)
        if out and out[-1] == ch and ch not in "aeiouyø":   # geminates count once (the recognizer cannot hear length)
            continue
        out.append(ch)
    return out


def align(ref, hyp):
    n, m = len(ref), len(hyp)
    D = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(n + 1):
        D[i][0] = i
    for j in range(m + 1):
        D[0][j] = j
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            D[i][j] = min(D[i - 1][j] + 1, D[i][j - 1] + 1, D[i - 1][j - 1] + (ref[i - 1] != hyp[j - 1]))
    i, j, pairs = n, m, []
    while i or j:
        if i and j and D[i][j] == D[i - 1][j - 1] + (ref[i - 1] != hyp[j - 1]):
            pairs.append((ref[i - 1], hyp[j - 1])); i -= 1; j -= 1
        elif i and D[i][j] == D[i - 1][j] + 1:
            pairs.append((ref[i - 1], None)); i -= 1
        else:
            pairs.append((None, hyp[j - 1])); j -= 1
    return D[n][m], pairs[::-1]


# ------------------------------------------------------------------ intended sounds per work
PALI = [("kh", "kʰ"), ("gh", "gʰ"), ("ch", "tʃʰ"), ("jh", "dʒʰ"), ("ṭh", "ʈʰ"), ("ḍh", "ɖʰ"), ("th", "tʰ"),
        ("dh", "dʰ"), ("ph", "pʰ"), ("bh", "bʰ"), ("c", "tʃ"), ("j", "dʒ"), ("ñ", "ɲ"), ("ṅ", "ŋ"), ("ṃ", "ŋ"),
        ("ṇ", "ɳ"), ("ṭ", "ʈ"), ("ḍ", "ɖ"), ("ḷ", "ɭ"), ("y", "j"), ("v", "ʋ"), ("ā", "aː"), ("ī", "iː"),
        ("ū", "uː"), ("e", "eː"), ("o", "oː")]
KICHE = [("ch'", "tʃʼ"), ("tz'", "tsʼ"), ("k'", "kʼ"), ("q'", "qʼ"), ("b'", "ɓ"), ("ch", "tʃ"), ("tz", "ts"),
         ("j", "χ"), ("x", "ʃ"), ("y", "j"), ("'", "ʔ")]


def table_ipa(text, table):
    s = text.lower()
    out, i = "", 0
    while i < len(s):
        for a, b in table:
            if s.startswith(a, i):
                out += b; i += len(a); break
        else:
            out += s[i] if s[i].isalpha() else " "
            i += 1
    return out


def intended(work, voices_pilot):
    w = next(x for x in voices_pilot.WORKS if x["id"] == work["id"])
    a = w["A"]
    lang = a.get("lang3")
    if lang:
        return " ".join(S.ideal_ipa(x, lang) for x in a["words"] if x not in ",.;")
    if work["id"] == "dhammapada":
        return table_ipa(w["B"]["text"], PALI)
    if work["id"] == "popol-vuh":
        return table_ipa(w["B"]["text"], KICHE)
    return None


# ------------------------------------------------------------------ recognizer
_M = {}


def recognize(path):
    import librosa, torch
    from transformers import AutoProcessor, AutoModelForCTC
    if not _M:
        _M["p"] = AutoProcessor.from_pretrained(MODEL)
        _M["m"] = AutoModelForCTC.from_pretrained(MODEL).eval()
    y, _ = librosa.load(path, sr=16000, mono=True)
    x = _M["p"](y, sampling_rate=16000, return_tensors="pt").input_values
    with torch.no_grad():
        ids = _M["m"](x).logits.argmax(-1)
    return _M["p"].batch_decode(ids)[0]


def main():
    os.environ.setdefault("GOOGLE_TTS_KEY", "-")
    import voices_pilot as VP
    VP.build_works()
    jf = os.path.join(OUT, "voices.json")
    data = json.load(open(jf, encoding="utf-8"))
    report = []
    for work in data["works"]:
        ref_ipa = intended(work, VP)
        if not ref_ipa:
            work.pop("score", None)
            continue
        ref = broad(ref_ipa)
        lines, best = [], None
        for opt in ("A", "B", "C"):
            o = work.get(opt)
            path = os.path.join(OUT, work["id"], opt + ".mp3")
            if not (o and o.get("ok") and os.path.exists(path)):
                continue
            heard = recognize(path)
            hyp = broad(heard)
            dist, pairs = align(ref, hyp)
            acc = max(0.0, 1 - dist / max(1, len(ref)))
            keys = [(r, h) for r, h in pairs if r in KEY_SOUNDS]
            key_ok = sum(r == h for r, h in keys)
            missed = sorted({r for r, h in keys if r != h})
            o["phones"] = {"heard": heard, "accuracy": round(acc, 3), "key": [key_ok, len(keys)], "missed": missed}
            lines.append("%s %d%%%s" % (opt, round(acc * 100),
                                        (", distinctive sounds %d of %d" % (key_ok, len(keys))) if keys else ""))
            if best is None or acc > best[1]:
                best = (opt, acc)
            report.append({"id": work["id"], "option": opt, "accuracy": acc, "key": [key_ok, len(keys)],
                           "missed": missed, "intended": "".join(ref), "heard": "".join(hyp)})
            print(work["id"], opt, round(acc, 3), key_ok, len(keys), missed)
        if lines:
            work["score"] = "Machine check (sounds heard as intended): " + "; ".join(lines) + (
                ". Best: %s." % best[0] if len(lines) > 1 else ".")
    json.dump(data, open(jf, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump({"model": MODEL, "results": report}, open(os.path.join(OUT, "scores.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
