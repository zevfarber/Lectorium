"""Write sizes.json: how long each text in the library is, for reading progress and goals.

The reader shows how much of a work you have read and spreads a reading goal over the days
left, so it needs every part's length without opening every story file (Zev, 2026-12-06).

  sizes.json = {"<story id>": [sentences, units, verse_sentences], ...}

units counts each verse sentence by its lines ("\\n" in t) and each prose sentence as one;
a line shared by two sentences counts once (see sent_units).
The reader counts a work in lines when most of its sentences are verse, otherwise in sentences.

Run from the repository root:  python3 .github/scripts/build_sizes.py
"""
import json, os


def sent_units(s, prev_last, by_line=True):
    """Units of one sentence, and the number of its last line (for the next sentence).
    Must match sentUnits() in index.html. A verse line split between two sentences (a new
    sentence starting mid-line, so its "ln" equals the previous sentence's last line) counts once."""
    if not s.get("v"):
        return 1, None
    n = len([x for x in str(s.get("t", "")).split("\n") if x.strip()]) or 1
    ln = s.get("ln")
    if by_line and isinstance(ln, int):
        last = ln + n - 1
        return (n - 1 if prev_last == ln else n), last
    return n, None


def main():
    stories = json.load(open("stories.json", encoding="utf-8"))["stories"]
    out = {}
    for m in stories:
        f = m.get("file")
        if not f or not os.path.exists(f):
            continue
        try:
            doc = json.load(open(f, encoding="utf-8"))
            sents = doc.get("sentences") or []
            by_line = doc.get("numbering") in (None, "line")   # "ln" is a line, not a stanza/clause
        except Exception:
            continue
        units = verse = 0
        prev_last = None
        for s in sents:
            u, prev_last = sent_units(s, prev_last, by_line)
            units += u
            verse += 1 if s.get("v") else 0
        out[m["id"]] = [len(sents), units, verse]
    with open("sizes.json", "w", encoding="utf-8") as fh:
        json.dump(out, fh, separators=(",", ":"), sort_keys=True)
        fh.write("\n")
    print(f"sizes.json: {len(out)} of {len(stories)} texts")


if __name__ == "__main__":
    main()
