#!/usr/bin/env python3
"""Gate for one published Afanasyev tale. Prints PASS or the failures (and WARN lines worth reading).
Usage: python3 validate_afanasyev.py <id>
Checks: JSON parses; units tile the emended source exactly (text matches the print token for token, apart
from the corrections in emend.json); p/v flags; every word has a glossary entry; mt/say/tr present and
well-formed; no pre-1918 letter reaches the voice; each correction's note opens its unit's n; each of
Afanasyev's footnotes is given in the note of the unit holding its word; stories.json lists the tale.
"""
import json, os, re, sys, unicodedata
import afa_lib as A

OLD = re.compile("[ѣѢіІѳѲѵѴ]|[ъЪ](?=$|[^а-яёА-ЯЁ])")


def main(tid):
    errs, warns = [], []
    story = json.load(open(os.path.join(A.ROOT, tid + ".json"), encoding="utf-8"))
    gdoc = json.load(open(os.path.join(A.ROOT, story["glossaryFile"]), encoding="utf-8"))
    g = gdoc["glossary"]
    src, fixes = A.emended(tid)
    parts = A.load("parts.json")["parts"]
    part = next(p for p in parts if p["id"] == tid)
    if part["sha256"] != A.source_sha(tid):
        errs.append("source sha256 does not match parts.json")
    S = story["sentences"]

    # tiling
    want = [b["text"] for b in src["blocks"]]
    # A block may be cut into several units (a long song into stanzas, verse lines joined by "\n"), so
    # units are joined until they make up the next source block exactly; a unit never spans two blocks.
    got, cur, kind = [], [], None
    for s in S:
        k = "verse" if s.get("v") else "prose"
        if cur and (s.get("p") or k != kind):
            got.append(("\n" if kind == "verse" else " ").join(cur))
            cur = []
        kind = k
        cur.append(s["t"])
        joined = ("\n" if kind == "verse" else " ").join(cur)
        if len(got) < len(want) and joined == want[len(got)]:
            got.append(joined)
            cur = []
    if cur:
        got.append(("\n" if kind == "verse" else " ").join(cur))
    if got != want:
        errs.append("units do not tile the source blocks (got %d blocks, want %d)" % (len(got), len(want)))
        for a, b in zip(got, want):
            if a != b:
                errs.append("  first difference:\n   got  %r\n   want %r" % (a[:160], b[:160]))
                break
    # token-for-token against the print, corrections aside
    raw = A.read_source(tid)
    pt = [x for b in raw["blocks"] for x in A.tokens(b["text"])]
    st = [x for s in S for x in A.tokens(s["t"])]
    allowed = {(x, y) for f in fixes for x, y in zip(A.tokens(f["print"]), A.tokens(f["read"]))}  # every word of a multi-word correction
    if len(pt) != len(st):
        errs.append("token count %d differs from the print's %d" % (len(st), len(pt)))
    else:
        for a, b in zip(pt, st):
            if a != b and (a, b) not in allowed:
                errs.append("token %r differs from the print's %r without a correction in emend.json" % (b, a))
    # paragraphs
    paras = sum(1 for s in S if s.get("p"))
    if paras != len({b["para"] for b in src["blocks"]}):
        errs.append("p flags: %d, source paragraphs: %d" % (paras, len({b['para'] for b in src['blocks']})))
    # per unit
    for i, s in enumerate(S):
        toks = A.tokens(s["t"])
        for f in ("l", "say", "tr"):
            if not s.get(f):
                errs.append("unit %d: no %s" % (i, f))
        if "mt" in s and len(s["mt"]) != len(toks):
            errs.append("unit %d: mt has %d words for %d" % (i, len(s["mt"]), len(toks)))
        sy = A.tokens(s.get("say", ""))
        if len(sy) != len(toks):
            errs.append("unit %d: say has %d words for %d" % (i, len(sy), len(toks)))
        if OLD.search(s.get("say", "")):
            errs.append("unit %d: pre-1918 letter in say: %r" % (i, s["say"]))
        if s.get("v") and s["l"].count("\n") != s["t"].count("\n"):
            errs.append("unit %d: l has %d line breaks, t has %d" % (i, s["l"].count("\n"), s["t"].count("\n")))
        if s.get("i") and s.get("v") and s["i"].count("\n") != s["t"].count("\n"):
            warns.append("unit %d: i has %d line breaks, t has %d" % (i, s["i"].count("\n"), s["t"].count("\n")))
        for x in toks:
            if A.word_key(x) not in g:
                errs.append("unit %d: no glossary entry for %r" % (i, A.word_key(x)))
        if len(toks) > 70:
            warns.append("unit %d is %d words long" % (i, len(toks)))
    # corrections and footnotes
    owner = [i for i, s in enumerate(S) for _ in A.tokens(s["t"])]
    for f in fixes:
        a, b = A.tokens(f["print"])[0], A.tokens(f["read"])[0]
        idx = [k for k, (x, y) in enumerate(zip(pt, st)) if x == a and y == b] if len(pt) == len(st) else []
        holder = [S[owner[k]] for k in idx]
        opening = "The print has «%s»" % f["print"]
        if a == b:
            # punctuation-only correction: its first word is unchanged, so find the unit by the corrected text
            holder = [s for s in S if f["read"] in s["t"].replace("\n", " ") and s.get("n", "").startswith(opening)] or holder
        if not holder or not holder[0].get("n", "").startswith(opening):
            errs.append("correction %s→%s: its unit's note must open with “The print has «%s»”" % (f["print"], f["read"], f["print"]))
    for fn in raw["footnotes"]:
        holder = next((s for s in S if fn["word"] in A.tokens(s["t"]) or fn["word"] in [A.word_key(x) for x in A.tokens(s["t"])]), None)
        if holder is None:  # the word with a printed stress mark, or inside a hyphened compound (блоха-попрядуха)
            bare = lambda w: unicodedata.normalize("NFC", "".join(c for c in unicodedata.normalize("NFD", w) if c not in "\u0300\u0301")).lower()
            holder = next((s for s in S if any(bare(fn["word"]) in bare(x).split("-") for x in A.tokens(s["t"]))), None)
        if holder is None and raw.get("title") and A.nfc(fn["word"]) == A.nfc(raw["title"]):
            holder = S[0]  # a footnote on the title is given in the first unit's note
        if not holder or "Afanasyev" not in holder.get("n", ""):
            errs.append("footnote %d (%s): the first unit with the word must give it, naming Afanasyev" % (fn["n"], fn["word"]))
    # library entry
    sj = json.load(open(os.path.join(A.ROOT, "stories.json"), encoding="utf-8"))
    if not any(e.get("id") == tid and e.get("file") == tid + ".json" for e in sj["stories"]):
        errs.append("stories.json has no entry for %s" % tid)
    for k in ("title", "titleEn", "language", "langCode", "source", "about", "glossaryFile"):
        if not story.get(k):
            errs.append("story has no %s" % k)
    for w in warns:
        print("WARN", w)
    if errs:
        for e in errs:
            print("FAIL", e)
        sys.exit(1)
    print("PASS %s: %d units, %d words" % (tid, len(S), len(st)))


if __name__ == "__main__":
    main(sys.argv[1])
