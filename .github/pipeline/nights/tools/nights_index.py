#!/usr/bin/env python3
"""Index the night divisions in the Nights archive, and say which are ready to publish.

A publishing run calls this first:

    python3 tools/nights_index.py          # human-readable table
    python3 tools/nights_index.py --next   # the one night to publish, as JSON, or nothing

A "night" runs from its own opening formula to the opening formula of the next night. It is
COMPLETE only when the NEXT night's formula is also archived — otherwise its last lines are
still unread pages, and publishing it would ship a truncated night.

The formula is فلما كانت الليلة <ordinal> <tag>, which may straddle a line break, so the search
runs over the concatenated archive text rather than line by line. Night 1 is the exception: it
opens الليلة الاولى قالت شهرزاد, with no فلما كانت.

Every ordinal is parsed to a number and checked against the night's position. A night whose
ordinal does not parse to the expected number, or that is implausibly long, is a MISMATCH, and
--next never offers it or anything after it: a missed formula would otherwise swallow the next
night into this one and publish two nights as one (see the 2026-10-04 entry in QUESTIONS.md —
exactly that was about to happen to Nights 20–29).

Published is decided by the repository, never by a log: night N is published iff the root file
nights-<NN>.json exists.
"""

import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
NIGHTS = os.path.dirname(HERE)
ROOT = os.path.abspath(os.path.join(NIGHTS, "..", "..", ".."))
ARCHIVE = os.path.join(NIGHTS, "archive")


def _archive_key(name):
    """Printed order, numerically (pp1001 after pp999; vol. 2 from 2026-11-20)."""
    m = re.match(r"pp(\d+)", name)
    return (int(m.group(1)) if m else -1, name)

# The opening formula. The ordinal is one to four words: a single word up to 10 (الثانية), two
# for the teens (الحادية عشر), two joined by و for 21–29 and the like (الحادية والعشرون), and
# this edition's "completing" form at the round tens (الموفية للثلثين, "the one completing
# thirty"). The narrator's tag (قالت / قال / قلت — the spelling varies) must follow within
# those four words: found 2026-09-27 publishing what --next called "night 16", printed pp.
# 107-114 ("...فلما كانت الليلة القابلة علقت والدتي بي...", the young man's own backstory
# saying "the following night" — no tag follows, and it is not a frame-formula ordinal at all)
# — see QUESTIONS.md. Without the tag requirement this false marker split one real night into
# two and mislabeled every night after it.
#
# History: until 2026-10-04 the ordinal was (\S+(?:\s+عشر)?), one word plus an optional عشر.
# That matched العشرون but not الحادية والعشرون, so from Night 21 on no formula was found, Night
# 20 never became "complete", --next returned nothing for five days of firings (every one fell
# through to transcribing), and once Night 30's one-word-looking formula arrived Nights 20–29
# would have been published as a single "Night 20". Hence the parsed-ordinal check below.
MARKER = re.compile(r"كانت\s+(?P<w>الليلة|الليله|اللية|الميلة|اليلة)\s+(?P<o>(?:\S+\s+){1,4}?)(?:قالت|فالت|قانت|قات|قال|قلت)\b")   # فالت: P658L16 misprint (2026-11-17); اليلة: P923L03 misprint (2026-11-27)
FIRST = re.compile(r"الليلة\s+الاولى\s+قالت")
# The print sometimes drops the word الليلة: P1088L19 "فلما كانت السادسة والتسعون بعد المائتين"
# (Night 296, PDF 1110; confirmed on the image 2026-12-05). Accepted only after فلما كانت and only
# when the words before the tag parse as an ordinal, so narrative "فلما كانت ساعة قال" never matches.
# قانت: misprint for قالت after the label of Night 521 (P1573L21, 2026-12-24); without it the label was missed.
MARKER_BARE = re.compile(r"فلما\s+كانت\s+(?P<w>)(?P<o>(?:\S+\s+){1,4}?)(?:قالت|فالت|قانت|قات|قال|قلت)\b")

# Longest night published so far is 248 lines (Night 18). A unit over this many lines almost
# certainly contains a formula the regex missed; refuse to publish it.
MAX_NIGHT_LINES = 400

# --- ordinal → number -----------------------------------------------------------------------
# Spelling is normalised before lookup: diacritics stripped, ة→ه, ى→ي, hamza seats → bare
# letter, آ→ا, and the article prefix ال / لل / وال dropped from each word.

_DIACRITICS = re.compile("[\\u0610-\\u061A\\u064B-\\u065F\\u0670\\u06D6-\\u06ED\\u0640]")

def _norm(word):
    w = _DIACRITICS.sub("", word)
    w = (w.replace("ة", "ه").replace("ى", "ي").replace("أ", "ا").replace("إ", "ا")
          .replace("آ", "ا").replace("ؤ", "و").replace("ئ", "ي"))
    for pre in ("وال", "لل", "ال", "و"):
        if w.startswith(pre) and len(w) > len(pre) + 1:
            w = w[len(pre):]
            break
    return w

UNITS = {
    "اولي": 1, "اوله": 1, "حاديه": 1, "واحده": 1,
    "ثانيه": 2, "ثالثه": 3, "ثلثه": 3, "ثلاثه": 3, "رابعه": 4, "خامسه": 5, "سادسه": 6,
    "سابعه": 7, "ثامنه": 8, "تاسعه": 9, "عاشره": 10,
    "سارسه": 6,   # السارسة: misprint for السادسة in the label of Night 596 (P1774L14, 2026-12-25; both copies)
}
TEEN = {"عشر": 10, "عشره": 10,
        "مشر": 10}   # مشر: label type prints ع filled/closed as م, Night 316 (P1139L03, 2026-12-07)
TENS = {
    "عشرون": 20, "عشرين": 20,
    "ثلثون": 30, "ثلاثون": 30, "ثلثين": 30, "ثلاثين": 30,
    "اربعون": 40, "اربعين": 40, "خمسون": 50, "خمسين": 50,
    "حمسون": 50,   # والحمسون: print drops the kha dot, Night 256 (P991L16, 2026-12-01)
    "ستون": 60, "ستين": 60, "سبعون": 70, "سبعين": 70,
    "متون": 60,   # والمتون: label type prints س as م, Night 363 (P1239L14, 2026-12-12; Vision draft agrees)
    "اربعرن": 40,   # الاربعرن: misprint for الاربعون in the label of Night 749 (P2176L04, 2027-01-02)
    "ثمانون": 80, "ثمانين": 80, "مثمانين": 80,   # مثمانين: print misprint, Night 80 (2026-11-05)
     "تسعون": 90, "تسعين": 90,
    "مائه": 100, "مايه": 100, "ماءه": 100,
    "مائتين": 200, "مايتين": 200, "مائتان": 200, "مايتان": 200,   # dual, Night 200 (2026-11-24)
    # hundreds from 300 on, as the print writes them (الثلثمائة, seen in the Vision drafts of
    # PDF 1120-1138; added ahead of the transcription, 2026-12-01) and the thousand
    "ثلثمائه": 300, "ثلاثمائه": 300,
    "ثلمائه": 300, "ثلمايه": 300,   # الثلٰمائة: print drops the second tha, Night 317 (P1141L03, 2026-12-07)
    "ثلثمايه": 300, "ثلاثمايه": 300,
    "اربعمائه": 400, "اربعمايه": 400, "خمسمائه": 500, "خمسمايه": 500,
    "ستمائه": 600, "ستمايه": 600, "سبعمائه": 700, "سبعمايه": 700,
    "ثمانمائه": 800, "ثمانمايه": 800, "ثمنمائه": 800, "ثمنمايه": 800, "ثمانيمائه": 800,
    "تسعمائه": 900, "تسعمايه": 900, "الف": 1000,
}
COMPLETING = {"موفيه", "مكمله", "متممه"}


def ordinal_number(ordinal):
    """The number an ordinal phrase names, or None when it cannot be read."""
    words = [_norm(w) for w in ordinal.split()]
    words = [w for w in words if w]
    if not words:
        return None
    if words[0] in COMPLETING:
        # الموفية للثلثين = the one completing thirty
        rest = words[1:]
        if len(rest) == 1 and rest[0] in TENS:
            return TENS[rest[0]]
        if len(rest) == 2 and rest[0] in TENS and rest[1] in TENS:   # مائة وعشرين
            return TENS[rest[0]] + TENS[rest[1]]
        if len(rest) == 3 and rest[1] == "بعد" and rest[0] in TENS and rest[2] in TENS:   # الموفية للعشرين بعد المائة (Night 120, 2026-11-15)
            return TENS[rest[0]] + TENS[rest[2]]
        return None
    if len(words) == 1:
        if words[0] in UNITS:
            return UNITS[words[0]]
        if words[0] in TENS:
            return TENS[words[0]]
        return None
    if len(words) == 2:
        if words[0] in UNITS and words[1] in TEEN:          # الحادية عشر
            return 10 + UNITS[words[0]]
        if words[0] in UNITS and words[1] in TENS:          # الحادية والعشرون
            return TENS[words[1]] + UNITS[words[0]]
        if words[0] in TENS and words[1] in TENS:           # المائة والعشرون
            return TENS[words[0]] + TENS[words[1]]
        return None
    if len(words) == 3:
        # الحادية والعشرون بعد المائة is 4 words; three words: الحادية عشر بعد ... not expected.
        if words[1] == "بعد" and words[0] in UNITS and words[2] in TENS:   # الحادية بعد المائة (Night 101, 2026-11-13)
            return TENS[words[2]] + UNITS[words[0]]
        if words[0] in UNITS and words[1] in TENS and words[2] in TENS:
            return TENS[words[2]] + TENS[words[1]] + UNITS[words[0]]
        return None
    if len(words) == 4 and words[2] == "بعد":                # الحادية والعشرون بعد المائة
        head = ordinal_number(" ".join(words[:2]))
        if head is not None and words[3] in TENS:
            return TENS[words[3]] + head
    return None


def load_lines():
    """Every archived line in printed order, as (ref, text)."""
    out = []
    for name in sorted(os.listdir(ARCHIVE), key=_archive_key):
        if not (name.startswith("pp") and name.endswith(".json")):
            continue
        with open(os.path.join(ARCHIVE, name), encoding="utf-8") as fh:
            doc = json.load(fh)
        for line in doc["lines"]:
            out.append((line["ref"], line.get("t", "")))
    return out


def load_records():
    """Every archived line in printed order as its full record — ref, t, and the verse flag
    "v" where the archive sets it. --text must hand drafters this, not load_lines()'s bare
    (ref, text) pairs: until 2026-09-25 it dropped "v", so drafters could not see which lines
    were verse (found publishing Nights 11 and 12)."""
    out = []
    for name in sorted(os.listdir(ARCHIVE), key=_archive_key):
        if not (name.startswith("pp") and name.endswith(".json")):
            continue
        with open(os.path.join(ARCHIVE, name), encoding="utf-8") as fh:
            doc = json.load(fh)
        for line in doc["lines"]:
            rec = {"ref": line["ref"], "t": line.get("t", "")}
            if line.get("v"):
                rec["v"] = True
            out.append(rec)
    return out


def find_markers(lines):
    """Character-offset search over the joined text, mapped back to line indexes."""
    text_parts, owner = [], []
    for i, (_ref, t) in enumerate(lines):
        text_parts.append(t)
        owner.extend([i] * (len(t) + 1))  # +1 for the space joiner
    raw = " ".join(text_parts)
    # Match on a mark-free copy of the text (P1165L10 prints الليلَة … والعشرَون with fatḥa
    # strokes, 2026-12-08), keeping a map back to the raw offsets so refs and the ordinal
    # as read stay exactly as archived.
    keep = [k for k, ch in enumerate(raw) if not _DIACRITICS.match(ch)]
    text = "".join(raw[k] for k in keep)
    owner = [owner[k] for k in keep]
    rawo = lambda m: raw[keep[m.start("o")]:keep[m.end("o") - 1] + 1].strip()

    found = []
    m = FIRST.search(text)
    if m:
        found.append((owner[m.start()], "الاولى"))
    for m in MARKER.finditer(text):
        # anchor on الليلة, which is the line a reader would see the night begin on
        # (P545L06 prints the misprint الميلة, so anchor on the matched word itself)
        found.append((owner[m.start("w")], rawo(m)))
    for m in MARKER_BARE.finditer(text):
        if ordinal_number(m.group("o").strip()) is not None:
            found.append((owner[m.start("o")], rawo(m)))

    found.sort(key=lambda p: p[0])
    deduped = []
    for idx, ordinal in found:
        if deduped and deduped[-1][0] == idx:
            continue
        deduped.append((idx, ordinal))
    return deduped


PRINTED_AS = {70: 69}   # night -> wrong ordinal the print carries (accepted, 2026-10-31)
# Found ahead of the transcription by tools/night_labels.py and confirmed on the page images
# (2026-12-01): Night 419 is labelled "the 9th after 400" (PDF 1387), Night 437 a second "436th"
# (PDF 1423), Night 453 a second "452nd" (PDF 1450). Wrong labels on real nights; the count is unaffected.
PRINTED_AS.update({419: 409, 437: 436, 453: 452})

# Night numbers the print never uses (2026-12-01): the edition goes from Night 260 (label at
# P1004L10, closing at P1006L20) straight to a label "the 262nd" at P1007L01; no Night 261 label
# is printed anywhere (confirmed from the page images). The print's numbering is followed: there
# is no Night 261, and the unit after Night 260 is Night 262 (nights-262). See QUESTIONS.md.
SKIPPED_IN_PRINT = {261}

# Night formulas that are not in the archive because their page is missing from the scan
# (2026-11-27): the opening of Night 220 stood before vol. 2 p. 4, and the only scan of
# vol. 2 has nothing between the half-title (PDF 935) and p. 4 (PDF 936). The night is taken
# to begin at the first surviving line; a publishing run marks the lost opening as a gap.
# (2026-11-28) Likewise Night 231: vol. 2 pp. 20-21 (PDF 952-953) are missing from the scan,
# and they held the end of Night 230 and the formula and opening of Night 231. Night 230 ends
# at the foot of p. 19 (P929L22) with its ending lost; Night 231 begins at the head of p. 22 (P932L01).
# (2026-11-29) Likewise Night 240: vol. 2 pp. 42-43 (PDF 974-975) are missing from the scan, and
# they held the end of Night 239 and the formula and opening of Night 240. Night 239 ends at the
# foot of p. 41 (P951L23) with its ending lost; Night 240 begins at the head of p. 44 (P954L01).
# (2026-12-16) Likewise Night 378: vol. 2 pp. 364-365 (not 360 and 365 as pagemap.json first had it;
# see pagemap.py, PRINTED_OVERRIDE) are missing from the scan, and they held the end of Night 377 and
# the formula and opening of Night 378. Night 377 ends at the foot of p. 363 (P1273L21, mid-poem) with
# its ending lost; Night 378 begins at the head of p. 366 (P1276L01, mid-poem).
# (2026-12-18) Likewise Night 386: vol. 2 pp. 386-387 (PDF 1318-1319) are missing from the scan, and
# they held the end of Night 385 and the formula and opening of Night 386. Night 385 ends at the foot
# of p. 385 (P1295L20) with its ending lost; Night 386 begins at the head of p. 388 (P1298L01).
LOST_OPENINGS = {"P914L01": 220, "P932L01": 231, "P954L01": 240, "P1276L01": 378, "P1298L01": 386}
# Archived lines that belong to no night: a night ends before them (2026-11-27). The vol. 1
# colophon: the "rest of the tale is in the second quarter" heading and the editor's afterword.
NOT_STORY = {"P909L06": "end of vol. 1: continuation heading and editor's colophon, P909L06-P910L21",
             # (2026-12-24) Night 536 ends at P1609L14. What follows it up to the label of Night 537 (P1614L01) is
             # the printer's line and the opening of vol. 3; the start of the Sindbad tale there is published
             # with Night 537 (runbook, "Volumes 3 and 4").
             "P1609L15": "end of vol. 2: printer's line; then the preface and tale opening of vol. 3, P1612-P1613"}


def _page(ref):
    return int(ref[1:ref.index("L")])


def _scan_missing():
    """Archive page numbers of vol. 2 pages absent from the scan (910 + printed page)."""
    try:  # pagemap.missing_printed carries the 2026-12-16 correction (p. 364 missing, not p. 360)
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        from pagemap import missing_printed, EXCLUDE, PDF_TO_PRINTED
        # the half-title leaves of vols. 3 and 4 are never archived either (2026-12-24)
        return missing_printed() | {p + PDF_TO_PRINTED for p in EXCLUDE}
    except Exception:
        try:
            with open(os.path.join(os.path.dirname(ARCHIVE), "source", "pagemap.json"), encoding="utf-8") as fh:
                return {910 + n for n in json.load(fh).get("missing_printed_vol2", [])}
        except (OSError, ValueError):
            return set()


SCAN_MISSING = _scan_missing()


def build():
    lines = load_lines()
    if not lines:
        return []
    markers = find_markers(lines)
    refs = [r for r, _t in lines]
    present = {_page(r) for r in refs}
    for ref, num in LOST_OPENINGS.items():
        if ref in refs:
            markers.append((refs.index(ref), "(lost: %d)" % num))
    markers.sort(key=lambda m: m[0])
    cuts = sorted(refs.index(r) for r in NOT_STORY if r in refs)
    nights = []
    # The frame material before Night 1. The pilot (nights-frame-01) already covers printed
    # pp. 1-3 down to a mid-page sentence boundary, so a run publishing this unit starts after
    # the pilot's last sentence, not at P03L01 — see publish-runbook.md.
    if markers and markers[0][0] > 0:
        nights.append({
            "night": 0,
            "id": "nights-frame-02",
            "start": lines[0][0],
            "end": lines[markers[0][0] - 1][0],
            "lines": markers[0][0],
            "complete": True,
            "published": os.path.exists(os.path.join(ROOT, "nights-frame-02.json")),
            "ordinal_ok": True,
            "ordinal_read": "(frame, before Night 1)",
            "note": "overlaps the pilot nights-frame-01; start after the pilot's last sentence",
        })
    for i, (idx, ordinal) in enumerate(markers, start=1):
        n = i                       # night number; i is the unit's position among the markers
        for s in sorted(SKIPPED_IN_PRINT):
            if s <= n:
                n += 1
        end_idx = markers[i][0] - 1 if i < len(markers) else len(lines) - 1
        cut = next((c for c in cuts if idx < c <= end_idx), None)
        if cut is not None:
            end_idx = cut - 1
        count = end_idx - idx + 1
        lost = re.fullmatch(r"\(lost: (\d+)\)", ordinal)
        number = int(lost.group(1)) if lost else ordinal_number(ordinal)
        # Known printer's error: the edition prints night 70 as "the 69th" (P446L18).
        if n in PRINTED_AS and number == PRINTED_AS[n]:
            number = n
        complete = i < len(markers)
        # Archive gap guard (2026-12-09, push session): batches can land out of order when an
        # attended session transcribes ahead of the scheduled run. A night whose range crosses
        # an archive page that is not there yet (and is not a page missing from the scan) is
        # not complete: publishing it would silently drop the missing pages' text.
        sp, ep = _page(lines[idx][0]), _page(lines[end_idx][0])
        holes = [q for q in range(sp, ep + 1) if q not in present and q not in SCAN_MISSING]
        if complete and holes:
            complete = False
        ok = number == n and (not complete or count <= MAX_NIGHT_LINES)
        nt = {
            "night": n,
            "id": "nights-%02d" % n,
            "start": lines[idx][0],
            "end": lines[end_idx][0],
            "lines": count,
            "complete": complete,
            "published": os.path.exists(os.path.join(ROOT, "nights-%02d.json" % n)),
            "ordinal_ok": ok,
            "ordinal_read": ordinal,
            "ordinal_number": number,
        }
        if holes:
            nt["note"] = "archive gap: pages %s not transcribed yet" % ",".join(map(str, holes))
        if lost:
            nt["note"] = ("opening lost: the night formula and the start of the night stood on "
                          "vol. 2 pages missing from the scan; the archive begins mid-sentence at "
                          "%s. Publish what survives and mark the lost opening as a gap." % nt["start"])
        if complete and re.fullmatch(r"\(lost: \d+\)", markers[i][1]):
            nt["note"] = ("ending lost: the close of the night stood on vol. 2 pages missing "
                          "from the scan; the archive breaks off mid-sentence after %s. Publish "
                          "what survives and mark the lost ending as a gap." % nt["end"])
        if cut is not None:
            nt["note"] = "ends before %s (%s)" % (lines[cut][0], NOT_STORY[lines[cut][0]])
        if number != n:
            nt["problem"] = ("ordinal reads as %s, expected %d" % (number, n)
                             if number is not None else "ordinal not understood")
        elif complete and count > MAX_NIGHT_LINES:
            nt["problem"] = "%d lines — far longer than any night; a formula was missed" % count
        nights.append(nt)
    return nights


def main():
    nights = build()
    want_next = "--next" in sys.argv

    if "--text" in sys.argv:
        # --text <night-number> : the archived lines of that unit, as JSON, for drafting.
        want = int(sys.argv[sys.argv.index("--text") + 1])
        nt = next((n for n in nights if n["night"] == want), None)
        if nt is None:
            print("no such night: %d" % want, file=sys.stderr)
            return 2
        inside, out = False, []
        for rec in load_records():
            if rec["ref"] == nt["start"]:
                inside = True
            if inside:
                out.append(rec)
                if rec["ref"] == nt["end"]:
                    break
        print(json.dumps({"unit": nt, "lines": out}, ensure_ascii=False, indent=1))
        return 0

    if want_next:
        for nt in nights:
            if not nt["ordinal_ok"]:
                # Never publish this unit or anything after it — see the module docstring.
                print("MISMATCH at night %d (%s): %s — fix nights_index.py or the archive "
                      "before publishing; record it in QUESTIONS.md"
                      % (nt["night"], nt["ordinal_read"], nt.get("problem", "")),
                      file=sys.stderr)
                return 0
            if nt["complete"] and not nt["published"]:
                print(json.dumps(nt, ensure_ascii=False))
                return 0
        return 0

    if not nights:
        print("no night markers found — archive may be frame material only")
        return 0

    print("night lines range                complete           published ordinal")
    for nt in nights:
        print("%5d %5d %-8s→%-8s %-18s %-9s %s" % (
            nt["night"], nt["lines"], nt["start"], nt["end"],
            "yes" if nt["complete"] else "NO (tail unread)",
            "yes" if nt["published"] else "no",
            nt["ordinal_read"] + ("" if nt["ordinal_ok"] else "  <-- MISMATCH: " + nt.get("problem", "")),
        ))
    ready = [n for n in nights if n["complete"] and not n["published"] and n["ordinal_ok"]]
    print("\ncomplete and unpublished: %d" % len(ready))
    if any(not n["ordinal_ok"] for n in nights):
        print("ORDINAL MISMATCH: a night formula was missed or mis-detected — do not publish "
              "past it; record it in QUESTIONS.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())
