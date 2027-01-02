#!/usr/bin/env python3
"""Which voice says Syriac best? (2027-01-02; the rule: the higher score in the phoneme check wins.)

Synthesizes a sample of a published part in each candidate and scores all of them against the convention's own sounds
(syriac_g2p.ideal_ipa) with two phone recognizers, in phone_score.py's broad classes (v counts as w, ħ as x).
Usage: python3 syriac_trial.py <story> <how many units> <out dir>     Env: GOOGLE_TTS_KEY
"""
import collections, json, os, statistics, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(os.path.dirname(HERE), "scripts")]
import build_pinned as BP, phone_score as S, phoneme_check as P, syriac_g2p as G   # noqa: E401,E402

MODELS = ["facebook/wav2vec2-lv-60-espeak-cv-ft", "facebook/wav2vec2-xlsr-53-espeak-cv-ft"]
CANDIDATES = [("ar-XA-Chirp3-HD-Achernar", "ar", 1.0), ("ar-XA-Chirp3-HD-Achernar", "ar-fa", 1.0), ("ar-XA-Wavenet-A", "ar", 0.9),
              ("ar-XA-Wavenet-B", "ar", 0.9), ("ar-XA-Wavenet-B", "ar-fa", 0.9), ("de-DE-Wavenet-B", "de", 0.85),
              ("en-US-Wavenet-D", "en", 0.85), ("es-ES-Wavenet-E", "es", 0.85)]
if len(sys.argv) > 4:                                   # only these, by the second name: de,de2,en2
    CANDIDATES = [c for c in CANDIDATES + [("de-DE-Wavenet-B", "de2", 0.85), ("en-US-Wavenet-D", "en2", 0.85)] if c[1] in sys.argv[4].split(",")]
SAME = {"v": "w", "ħ": "x"}


def broad(x):
    return [SAME.get(c, c) for c in S.broad(x)]


def request(s, how):
    return {"text": G.sentence_arabic(s["tr"], how == "ar-fa")} if how.startswith("ar") else {"ssml": G.sentence_ssml(s, how)}


def main():
    sid, n, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    units = [s for s in json.load(open(sid + ".json", encoding="utf-8"))["sentences"]][3:3 + n]
    os.makedirs(out, exist_ok=True)
    made, sent = {}, collections.Counter()
    for voice, how, rate in CANDIDATES:
        tag, files = voice + "+" + how, []
        try:
            for i, s in enumerate(units):
                x = request(s, how)
                f = os.path.join(out, "%s-%02d.mp3" % (tag, i))
                open(f, "wb").write(BP.synth_input(x, {"voice": voice, "lang": voice[:5], "rate": rate}, os.environ["GOOGLE_TTS_KEY"]))
                sent[BP._family(voice)] += BP.input_cost(x)
                files.append(f)
            made[tag] = files
        except Exception as e:  # noqa: BLE001
            print(tag, "refused:", str(e)[:300])
    print("characters sent:", dict(sent))
    total, table = collections.defaultdict(list), {}
    for model in MODELS:
        P.MODEL = model
        ear = P.Listener()
        print("==", model)
        for tag, files in made.items():
            acc, sounds = [], collections.defaultdict(collections.Counter)
            for s, f in zip(units, files):
                ref, heard = broad(" ".join(map(G.ideal_ipa, G.WORD.findall(s["tr"])))), ear.hear(f)
                d, pairs = S.align(ref, broad(heard))
                acc.append((1 - d / len(ref), len(ref)))
                table.setdefault(tag, {}).setdefault(model, []).append(heard)
                for a, b in pairs:
                    if a:
                        sounds[a][b or "-"] += 1
            score = 100 * sum(a * k for a, k in acc) / sum(k for _, k in acc)
            total[tag].append(score)
            print("%-34s %.1f  median line %.0f" % (tag, score, 100 * statistics.median(a for a, _ in acc)))
            print("    " + "; ".join("%s %d/%d (%s)" % (x, c[x], sum(c.values()), " ".join("%s:%d" % y for y in c.most_common(3)))
                                      for x, c in sorted(sounds.items())))
    print("== both listeners")
    for tag, v in sorted(total.items(), key=lambda x: -sum(x[1])):
        print("%-34s %.1f" % (tag, sum(v) / len(v)))
    json.dump({"units": [s["tr"] for s in units], "heard": table, "score": total}, open(os.path.join(out, "trial.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
