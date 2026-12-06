#!/usr/bin/env python3
"""Try other IPA pins for words the voice keeps getting wrong, and let the listener judge (2026-12-06).

The sweep (phoneme_check.py) showed that most flagged clips share a few dozen words (Latin quid, fuit, puer;
Greek eu-; Old English þǣr …). For each word in .github/listen/pin-trials.json this takes up to N clips where
the listener flagged it, swaps the word's pin in the clip's own SSML for each candidate, synthesizes the line
with the story's own voice, and scores the target word against the ORIGINAL pin (the sound we want), so a
candidate wins only if the recognizer hears what was meant, never by gaming it. The first candidate is
always the current pin (baseline). Writes phoneme/PIN-TRIALS.md (+ pin-trials.json, and the trial clips under
phoneme/trials/ to listen to) on the listen-results branch. Nothing on the site changes.

Usage: python3 pin_trial.py --results ../results [--clips 3]     Env: GOOGLE_TTS_KEY
"""
import argparse, glob, json, os, re, statistics, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "scripts"))
import phoneme_check as P                       # noqa: E402
import build_pinned as BP                       # noqa: E402
from sweep import push_results                  # noqa: E402


def flagged_clips(results, word, lang, lib, limit):
    out = []
    for f in sorted(glob.glob(os.path.join(results, "phoneme", "*.json"))):
        try:
            d = json.load(open(f, encoding="utf-8"))
        except ValueError:
            continue
        if not isinstance(d, dict) or "clips" not in d or lib.get(d["story"], {}).get("language") != lang:
            continue
        for i, r in sorted(d["clips"].items(), key=lambda x: int(x[0])):
            if word in (r.get("words_flagged") or []):
                out.append((d["story"], int(i)))
                if len(out) >= limit:
                    return out
    return out


def all_clips(results, lang, lib):
    out = []
    for f in sorted(glob.glob(os.path.join(results, "phoneme", "*.json"))):
        try:
            d = json.load(open(f, encoding="utf-8"))
        except ValueError:
            continue
        if isinstance(d, dict) and "clips" in d and lib.get(d["story"], {}).get("language") == lang:
            out += [(d["story"], int(i)) for i, r in d["clips"].items() if r.get("heard")]
    return out


def apply_rule(ssml, subs):
    def one(m):
        p = m.group(1)
        for a, b in subs:
            p = re.sub(a, b, p)
        return 'ph="%s"' % p
    return re.sub(r'ph="([^"]*)"', one, ssml)


def run_rules(a, lib, L, key):
    import random
    rules = json.load(open(os.path.join(HERE, "pin-trials.json"), encoding="utf-8")).get("rules", [])
    tdir = os.path.join(a.results, "phoneme", "trials")
    os.makedirs(tdir, exist_ok=True)
    md = ["# Rule trials", "", "Each rule rewrites every pin of a line; lines are a random sample of the language (seed 11). "
          "Scores are against the ORIGINAL pins (lower is better). 'Flagged words' counts words over the language's word line.", "",
          "| rule | lang | lines | line score now → with rule | lines better / worse | flagged words now → with rule |",
          "|---|---|---|---|---|---|"]
    out = []
    for r in rules:
        lang = r["lang"]
        pool = all_clips(a.results, lang, lib)
        random.Random(11).shuffle(pool)
        rows = []
        for sid, i in pool[:a.sample]:
            P.fetch_clip(sid)
            given = json.load(open("audio/%s/texts.json" % sid, encoding="utf-8")).get(str(i), "")
            if not given.lstrip().startswith("<speak"):
                continue
            new = apply_rule(given, r["subs"])
            if new == given:
                continue
            voice = open("audio/%s/voice.txt" % sid, encoding="utf-8").read().strip().split()[0] \
                if os.path.exists("audio/%s/voice.txt" % sid) else BP.PINNED[lang]["voice"]
            cfg = dict(BP.PINNED[lang], voice=voice)
            ref = P.request_words(given)
            res = {}
            for tag, ss in (("now", given), ("rule", new)):
                mp3 = os.path.join(tdir, "rule-%s-%s-%d-%s.mp3" % (re.sub(r"\W", "", r["name"]), re.sub(r"\W", "", sid), i, tag))
                open(mp3, "wb").write(BP.synth_ssml(ss, cfg, key))
                heard = L.hear(mp3)
                fl, _ = P.flagged_words(ref, heard, lang)
                res[tag] = {"line": P.score(ref, heard)[0], "flagged": len(fl), "heard": heard}
            rows.append({"clip": "%s/%d" % (sid, i), **res})
            print(r["name"], sid, i, res["now"]["line"], res["rule"]["line"], flush=True)
        out.append({"rule": r, "rows": rows})
        if rows:
            m0 = statistics.mean(x["now"]["line"] for x in rows)
            m1 = statistics.mean(x["rule"]["line"] for x in rows)
            better = sum(x["rule"]["line"] < x["now"]["line"] - 0.01 for x in rows)
            worse = sum(x["rule"]["line"] > x["now"]["line"] + 0.01 for x in rows)
            md.append("| %s | %s | %d | %.3f → %.3f | %d / %d | %d → %d |" % (
                r["name"], lang, len(rows), m0, m1, better, worse,
                sum(x["now"]["flagged"] for x in rows), sum(x["rule"]["flagged"] for x in rows)))
    json.dump(out, open(os.path.join(a.results, "phoneme", "rule-trials.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    open(os.path.join(a.results, "phoneme", "RULE-TRIALS.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
    push_results(a.results, "phoneme listener: rule trials (%d rules)" % len(out))


def swap(ssml, old, new):
    return ssml.replace('ph="%s"' % old.replace('"', "&quot;"), 'ph="%s"' % new.replace('"', "&quot;"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--results", required=True)
    ap.add_argument("--clips", type=int, default=3)
    ap.add_argument("--rules", action="store_true")
    ap.add_argument("--sample", type=int, default=25)
    a = ap.parse_args()
    key = os.environ["GOOGLE_TTS_KEY"]
    lib = {e["id"]: e for e in json.load(open("stories.json", encoding="utf-8"))["stories"]}
    if a.rules:
        return run_rules(a, lib, P.Listener(), key)
    trials = json.load(open(os.path.join(HERE, "pin-trials.json"), encoding="utf-8"))["trials"]
    L = P.Listener()
    tdir = os.path.join(a.results, "phoneme", "trials")
    os.makedirs(tdir, exist_ok=True)
    rows = []
    for t in trials:
        lang, word, cands = t["lang"], t["word"], [t["word"]] + [c for c in t["candidates"] if c != t["word"]]
        clips = flagged_clips(a.results, word, lang, lib, a.clips)
        res = {"lang": lang, "word": word, "note": t.get("note", ""), "clips": [], "cands": {c: [] for c in cands}}
        for sid, i in clips:
            P.fetch_clip(sid)
            given = json.load(open("audio/%s/texts.json" % sid, encoding="utf-8")).get(str(i), "")
            if not given.lstrip().startswith("<speak"):
                continue
            voice = open("audio/%s/voice.txt" % sid, encoding="utf-8").read().strip().split()[0] \
                if os.path.exists("audio/%s/voice.txt" % sid) else BP.PINNED[lang]["voice"]
            cfg = dict(BP.PINNED[lang], voice=voice)
            ref = P.request_words(given)
            idx = [k for k, w in enumerate(ref) if w == word]
            if not idx:
                continue
            res["clips"].append("%s/%d" % (sid, i))
            for ci, c in enumerate(cands):
                mp3 = os.path.join(tdir, "%s-%s-%d-c%d.mp3" % (lang.split()[0].lower(), re.sub(r"\W", "", sid), i, ci))
                open(mp3, "wb").write(BP.synth_ssml(swap(given, word, c), cfg, key))
                heard = L.hear(mp3)
                ws = P.word_scores(ref, heard)
                clip_err, _ = P.score(ref, heard)
                res["cands"][c].append({"clip": "%s/%d" % (sid, i), "word": max(ws[k] for k in idx),
                                        "line": clip_err, "heard": heard, "mp3": os.path.relpath(mp3, a.results)})
                print(lang, word, c, sid, i, max(ws[k] for k in idx), clip_err, flush=True)
        rows.append(res)
    json.dump(rows, open(os.path.join(a.results, "phoneme", "pin-trials.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    md = ["# Pin trials", "", "Word score = share of the word's sounds heard wrong, against the ORIGINAL pin (lower is "
          "better); line = whole-line score. The first row of each word is the current pin.", ""]
    for r in rows:
        md += ["## %s · %s  (%s)" % (r["lang"], r["word"], ", ".join(r["clips"]) or "no flagged clips found"), "",
               "| pin | word score (mean) | line (mean) | heard (first clip) |", "|---|---|---|---|"]
        for c, xs in r["cands"].items():
            if xs:
                md.append("| %s%s | %.2f | %.2f | %s |" % (c, " (current)" if c == r["word"] else "",
                          statistics.mean(x["word"] for x in xs), statistics.mean(x["line"] for x in xs), xs[0]["heard"][:90]))
        md.append("")
    open(os.path.join(a.results, "phoneme", "PIN-TRIALS.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
    push_results(a.results, "phoneme listener: pin trials (%d words)" % len(rows))


if __name__ == "__main__":
    main()
