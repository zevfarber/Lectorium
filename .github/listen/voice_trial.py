#!/usr/bin/env python3
"""Several voices, same pins: which one says the sounds best? (2026-12-24, Old Norse)

Takes a random sample of lines that already have clips in the current voice, synthesizes the same SSML in the
other voices, and scores them all against the pins with two phone recognizers (phoneme_check.py's broad classes).
Lines whose recorded request differs from today's pins are left out. Writes OUT/trial.json and the new clips.

Usage: python3 voice_trial.py --lang "Old Norse" --voice en-US-Wavenet-D,is-IS-Wavenet-B --stories a,b --sample 30 --out DIR
Env: GOOGLE_TTS_KEY
"""
import argparse, collections, json, os, random, statistics, sys, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "scripts"))
import phoneme_check as P                       # noqa: E402
import build_pinned as BP                       # noqa: E402

MODELS = ["facebook/wav2vec2-xlsr-53-espeak-cv-ft", "facebook/wav2vec2-lv-60-espeak-cv-ft"]


def pairs(ref, hyp):
    """(wanted sound, heard sound) for each wanted sound, "-" when it is missing."""
    n, m = len(ref), len(hyp)
    D = [[i + j if not i * j else 0 for j in range(m + 1)] for i in range(n + 1)]
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            D[i][j] = min(D[i - 1][j - 1] + (ref[i - 1] != hyp[j - 1]), D[i - 1][j] + 1, D[i][j - 1] + 1)
    out, i, j = [], n, m
    while i:
        if j and D[i][j] == D[i - 1][j - 1] + (ref[i - 1] != hyp[j - 1]):
            out.append((ref[i - 1], hyp[j - 1]))
            i, j = i - 1, j - 1
        elif D[i][j] == D[i - 1][j] + 1:
            out.append((ref[i - 1], "-"))
            i -= 1
        else:
            j -= 1
    return out


def main():
    ap = argparse.ArgumentParser()
    for x in ("--lang", "--voice", "--stories", "--out"):
        ap.add_argument(x, required=True)
    ap.add_argument("--sample", type=int, default=30)
    a = ap.parse_args()
    cfg = BP.PINNED[a.lang]
    G = __import__(cfg["module"])
    pool = []
    for sid in a.stories.split(","):
        story = json.load(open(sid + ".json", encoding="utf-8"))
        had = json.load(open("audio/%s/texts.json" % sid, encoding="utf-8"))
        for i, s in enumerate(story["sentences"]):
            x = BP.sentence_input(s, G, cfg)
            if had.get(str(i)) == BP._key(x):
                pool.append((sid, i, x))
    random.Random(11).shuffle(pool)
    os.makedirs(a.out, exist_ok=True)
    rows, sent, voices = [], 0, []
    for v in a.voice.split(","):
        if v.count("-") == 1:                    # a bare language code: Google's cheap voices for it, first male
            url = "https://texttospeech.googleapis.com/v1/voices?languageCode=%s&key=%s" % (v, os.environ["GOOGLE_TTS_KEY"])
            names = [(x["ssmlGender"] != "MALE", "Wavenet" not in x["name"], x["name"])
                     for x in json.load(urllib.request.urlopen(url, timeout=60)).get("voices", [])]
            print("voices for %s: %s" % (v, ", ".join(sorted(n for _, _, n in names)) or "none"))
            voices += [n for _, _, n in sorted(names) if "Wavenet" in n or "Standard" in n][:1]
        else:
            voices.append(v)
    for sid, i, x in pool[:a.sample]:
        rows.append({"clip": "%s/%d" % (sid, i), "pins": P.request_words(x["ssml"]),
                     "files": {"current": "audio/%s/%d.mp3" % (sid, i)}, "scores": {}, "input": x})
    for v in list(voices):
        try:
            for n, r in enumerate(rows):
                mp3 = os.path.join(a.out, "%s-%s.mp3" % (v, r["clip"].replace("/", "-")))
                c = dict(cfg, voice=v, lang="-".join(v.split("-")[:2]))
                open(mp3, "wb").write(BP.synth_input(r["input"], c, os.environ["GOOGLE_TTS_KEY"]))
                sent += BP.input_cost(r["input"])
                r["files"][v] = mp3
        except Exception as e:  # noqa: BLE001
            print("%s refused: %s" % (v, str(e)[:300]))
            voices.remove(v)
            for r in rows:
                r["files"].pop(v, None)
    print("characters sent: %d" % sent)
    for model in MODELS:
        P.MODEL = model
        L = P.Listener()
        print("== %s, %d lines, %d words" % (model, len(rows), sum(len(r["pins"]) for r in rows)))
        for tag in ["current"] + voices:
            errs, wrong, sounds = [], collections.Counter(), collections.defaultdict(collections.Counter)
            for r in rows:
                heard = L.hear(r["files"][tag])
                fl, _ = P.flagged_words(r["pins"], heard, a.lang)
                err = P.score(r["pins"], heard)[0]
                r["scores"].setdefault(model, {})[tag] = {"err": err, "heard": heard,
                                                          "flagged": [r["pins"][k] for k in fl]}
                errs.append(err)
                wrong.update(r["pins"][k] for k in fl)
                for x, y in pairs(P.broad(" ".join(r["pins"])), P.broad(heard)):
                    sounds[x][y] += 1
            print("%s: %.1f%% of sounds as intended; words clearly misheard %d %s" % (
                tag, 100 - 100 * statistics.mean(errs), sum(wrong.values()), wrong.most_common(8)))
            print("   " + "; ".join("%s %d%% (%s)" % (x, 100 * c[x] / sum(c.values()),
                                    " ".join("%s:%d" % y for y in c.most_common(3)))
                                    for x, c in sorted(sounds.items()) if sum(c.values()) >= 25))
            print("   first line heard: " + rows[0]["scores"][model][tag]["heard"])
    print("pins of the first line: " + " ".join(rows[0]["pins"]))
    json.dump(rows, open(os.path.join(a.out, "trial.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
