# The Tale of the Two Brothers — what one firing does

This work sits on the shared text pipeline's queue (`../queue.txt`) but is built on the Run 3 machinery, like the Book of
the Dead of Ani, from whose files it is adapted. So:

**Follow `../run3/RUNBOOK.md` exactly, with one change: wherever it says `R3 next`, run `python3 ../run3/r3.py next main`**
(it reads `queue.txt`). If it answers `OWN-RUNBOOK`, read that work's `runbook.md` and do its job instead. Run every command
from this folder. Read `conventions.md` first. Every part is established in one firing and drafted in a later one, strictly
in order (each part starts where the previous part's established text ends).

The scans: `source/raw/moldenke1909.pdf` (the text; PDF page = printed page + 12) and `source/raw/moldenke1898.pdf` (the
check: Glossary and hieratic plates). If a file is missing, write one line to QUESTIONS.md and stop.

## ACTION establish
`R3 establish-packet two-brothers <id>` writes the procedure with this part's pages, start and end. In short: two
independent readers on the strongest model read every printed row (signs as Gardiner codes, page / papyrus page / line,
layout); `python3 hooks.py diff A.json B.json` lists where they differ; a third reader decides each difference from a tight
crop; then each word gets Moldenke's 1898 transliteration and English from his Glossary as a check. Write
`source/established/<id>.json`, then `R3 pin two-brothers <id>`. Reading hieroglyphic type is the one place this work can
go quietly wrong: zoom in, one row at a time, and never let a reader "complete" a word from a transliteration without
seeing each sign.

## ACTION draft
`R3 packet two-brothers <id>` lists every established word and writes `known-lemmas.json`.

**Drafter** (strongest model) gets `conventions.md`, `packet.md`, `known-lemmas.json`, `../../../ani-spell125-opening.json`
(the model of the word / glyph / morph shape) and the most recently published `two-brothers-*.json` if any. Writes
`drafts/<id>/units.json` in exactly the shape described in `../ani/runbook.md` ("ACTION draft"), with "Papyrus page"
in place of "Plate" in `part`. A lost stretch is a unit (or part of one) with `"gap": "<what is lost, how long>"` and
"[…]" in `l` / `i`.

**Glosser** (Sonnet): `drafts/<id>/gloss.json`, `{lemma: "lemma — meaning (grammar)"}` for every lemma not in
`known-lemmas.json`; a known entry too narrow goes under `"__broaden__"`.

**Reviewer** (strongest model, two passes): as `../ani/runbook.md`, with Moldenke's 1898 transliteration and English as the
130-year-old check in place of Budge's, and the Late Egyptian grammar points of conventions.md.

New signs: `python3 ../run3/signs.py add egyptian …`, then `python3 ../run3/signs.py check`. Then `R3 build two-brothers
<id>`, `R3 validate two-brothers <id>`, `R3 publish two-brothers <id>`. No audio.

When the last part is published, `R3 done two-brothers`. Leave every part's draft mark as it is: the owner decides when a
text stops being a draft.

**Readings already made (2026-12-09).** If `drafts/<id>/reader-A.json` and `reader-B.json` both exist, they are the two independent readings of step 2 of establish.md: do not read again; start at step 3 (diff, third reader on each difference, glossary fields, write the established file, pin).
