#!/usr/bin/env python3
"""Two voices, same pins: does a cheaper voice say the sounds as well? (2026-12-24, Old Norse)

Takes a random sample of lines that already have clips in the current voice, synthesizes the same SSML in the
other voice, and scores both against the pins with two phone recognizers (phoneme_check.py's broad classes).
Lines whose recorded request differs from today's pins are left out. Writes OUT/trial.json and the new clips.

Usage: python3 voice_trial.py --lang "Old Norse" --voice de-DE-Wavenet-B --stories a,b --sample 30 --out DIR
Env: GOOGLE_TTS_KEY
"""
import argparse, collections, json, os, random, statistics, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "scripts"))
import phoneme_check as P                       # noqa: E402
import build_pinned as BP                       # noqa: E402

MODELS = ["facebook/wav2vec2-xlsr-53-espeak-cv-ft", "facebook/wav2vec2-lv-60-espeak-cv-ft"]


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
    rows, sent = [], 0
    for sid, i, x in pool[:a.sample]:
        mp3 = os.path.join(a.out, "%s-%d.mp3" % (sid, i))
        open(mp3, "wb").write(BP.synth_input(x, dict(cfg, voice=a.voice), os.environ["GOOGLE_TTS_KEY"]))
        sent += BP.input_cost(x)
        rows.append({"clip": "%s/%d" % (sid, i), "pins": P.request_words(x["ssml"]),
                     "files": {"current": "audio/%s/%d.mp3" % (sid, i), "trial": mp3}, "scores": {}})
    print("characters sent: %d" % sent)
    for model in MODELS:
        P.MODEL = model
        L = P.Listener()
        wrong = {"current": collections.Counter(), "trial": collections.Counter()}
        for r in rows:
            for tag, f in r["files"].items():
                heard = L.hear(f)
                fl, _ = P.flagged_words(r["pins"], heard, a.lang)
                r["scores"].setdefault(model, {})[tag] = {"err": P.score(r["pins"], heard)[0], "heard": heard,
                                                          "flagged": [r["pins"][k] for k in fl]}
                wrong[tag].update(r["pins"][k] for k in fl)
        cur = [r["scores"][model]["current"]["err"] for r in rows]
        new = [r["scores"][model]["trial"]["err"] for r in rows]
        print("== %s, %d lines, %d words" % (model, len(rows), sum(len(r["pins"]) for r in rows)))
        print("sounds heard as intended: current %.1f%%  trial %.1f%%" % (100 - 100 * statistics.mean(cur), 100 - 100 * statistics.mean(new)))
        print("lines where the trial is better / worse / same: %d / %d / %d" % (
            sum(n < c - .01 for c, n in zip(cur, new)), sum(n > c + .01 for c, n in zip(cur, new)),
            sum(abs(n - c) <= .01 for c, n in zip(cur, new))))
        for tag in wrong:
            print("words clearly misheard, %s: %d  %s" % (tag, sum(wrong[tag].values()), wrong[tag].most_common(12)))
        worst = sorted(rows, key=lambda r: r["scores"][model]["current"]["err"] - r["scores"][model]["trial"]["err"])[:4]
        for r in worst:
            print("  %s\n    pins    %s" % (r["clip"], " ".join(r["pins"])))
            for tag in ("current", "trial"):
                print("    %-7s %.2f %s" % (tag, r["scores"][model][tag]["err"], r["scores"][model][tag]["heard"]))
    json.dump(rows, open(os.path.join(a.out, "trial.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
