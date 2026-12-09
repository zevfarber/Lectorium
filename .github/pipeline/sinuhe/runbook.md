# The Story of Sinuhe — what one firing does

This work sits on the shared text pipeline's queue (`../queue.txt`) but is built on the Run 3 machinery, like the Book of
the Dead of Ani, from whose files it is adapted. So:

**Follow `../run3/RUNBOOK.md` exactly, with one change: wherever it says `R3 next`, run `python3 ../run3/r3.py next main`**
(it reads `queue.txt`). If it answers `OWN-RUNBOOK`, read that work's `runbook.md` and do its job instead. Run every command
from this folder. Read `conventions.md` first. Every part is established in one firing and drafted in a later one, strictly
in order (each part starts where the previous part's established text ends).

The scan: `source/raw/maspero1908.pdf` (the text pp. 1–26 and the Glossaire pp. 43ff.; PDF page = printed page + 68). If
the file is missing, write one line to QUESTIONS.md and stop.

## ACTION establish
`R3 establish-packet sinuhe <id>` writes the procedure with this part's pages, start and end. In short: two
independent readers on the strongest model read every printed row (signs as Gardiner codes, page / manuscript / line,
layout, verse-points); `python3 hooks.py diff A.json B.json` lists where they differ; a third reader decides each difference from a tight
crop; then each word gets Maspero's transliteration and French from his Glossaire as a check. Write
`source/established/<id>.json`, then `R3 pin sinuhe <id>`. Reading hieroglyphic type is the one place this work can
go quietly wrong: zoom in, one row at a time, and never let a reader "complete" a word from a transliteration without
seeing each sign.

## ACTION draft
`R3 packet sinuhe <id>` lists every established word and writes `known-lemmas.json`.

**Drafter** (strongest model) gets `conventions.md`, `packet.md`, `known-lemmas.json`, `../../../ani-spell125-opening.json`
(the model of the word / glyph / morph shape) and the most recently published `sinuhe-*.json` if any. Writes
`drafts/<id>/units.json` in exactly the shape described in `../ani/runbook.md` ("ACTION draft"); `part` names the
episode, with Maspero's pages. A lost stretch is a unit (or part of one) with `"gap": "<what is lost, how long>"` and
"[…]" in `l` / `i`.

**Glosser** (Sonnet): `drafts/<id>/gloss.json`, `{lemma: "lemma — meaning (grammar)"}` for every lemma not in
`known-lemmas.json`; a known entry too narrow goes under `"__broaden__"`.

**Reviewer** (strongest model, two passes): as `../ani/runbook.md`, with Maspero's transliteration and French as the
check in place of Budge's, and the verse units of conventions.md.

New signs: `python3 ../run3/signs.py add egyptian …`, then `python3 ../run3/signs.py check`. Then `R3 build sinuhe
<id>`, `R3 validate sinuhe <id>`, `R3 publish sinuhe <id>`. No audio.

When the last part is published, `R3 done sinuhe`. Leave every part's draft mark as it is: the owner decides when a
text stops being a draft.

**Readings already made (2026-12-09).** If `drafts/<id>/reader-A.json` and `reader-B.json` both exist, they are the two independent readings of step 2 of establish.md: do not read again; start at step 3 (diff, third reader on each difference, glossary fields, write the established file, pin).
