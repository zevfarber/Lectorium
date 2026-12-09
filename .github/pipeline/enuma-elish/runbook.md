# Enuma Elish — what one firing does

This work sits on the shared text pipeline's queue (`../queue.txt`) but is built on the Run 3 machinery, like the Laws
of Hammurabi and the Sumerian King List. So:

**Follow `../run3/RUNBOOK.md` exactly, with one change: wherever it says `R3 next`, run `python3 ../run3/r3.py next main`**
(it reads `queue.txt`). If it answers `OWN-RUNBOOK`, read that work's `runbook.md` and do its job instead. Run every command
from this folder. Read `conventions.md` first. Each part is established in one firing and drafted in a later one.

The sources: `source/raw/langdon1923.pdf` (the readings), `source/raw/king1902-vol1.pdf` (the check), and the copies
`source/raw/ct13-1901-a.pdf` / `-b.pdf`, `source/raw/king1902-vol2.pdf`, `source/raw/kar1-ebeling1919.pdf`. If a file is
missing, write one line to QUESTIONS.md and stop.

## ACTION establish
`R3 establish-packet enuma-elish <id>` writes the procedure: Langdon's transliteration of the part's lines, read by two independent
readers and settled on the page, with King's reading beside it and, for every line, the copy its signs are read from. Write `source/established/<id>.json`, then
`R3 pin enuma-elish <id>`.

## ACTION draft
`R3 packet enuma-elish <id>` lists the established lines and the sign keys already in `signs-cuneiform.json`.

**Drafter** (strongest model) gets `conventions.md`, `packet.md`, `../hammurabi/conventions.md` (the glyph contract), the
published part `../../../hammurabi-laws-26-41.json` (the model of the word / glyph / morph shape) and the copy pages the packet names
(render them with `python3 ../run3/page.py <pdf> <page> --zoom 3` and crop; read every sign — the copy decides which sign
stands for each of Langdon's values). Lines with no copy, or whose copy cannot be read sign by sign with confidence (owner, 2026-12-09): signs from Langdon's reading, `"fromReading": true` on the unit and a short note. Writes `drafts/<id>/units.json`:
`{"titleEn": "Enuma Elish — Tablet N: <scene> (lines a–b)", "part": "Tablet N: <scene> (lines a–b)", "about": "<what happens here and
where it sits in the poem>", "sentences": [{"ln": 1, "p": true, "l": "...", "i": "...", "n": "...", "words": [...]}]}`
— words exactly as in `../hammurabi/runbook.md` (glyphs with `sign` keys; `nl: true` on the first word of each new tablet line
after the unit's first, so that the build can check line coverage). `ln` = the poem line (Langdon's number, within the tablet) the unit begins on. A unit
is one verse line or a couplet (the poem's natural unit); together the units cover every line of the part in order; a wholly lost line is a `lost` unit with
the LACUNA pseudo-sign (see ../king-list/conventions.md).

**Glosser** (Sonnet): `{lemma: gloss}` for lemmas not in this work's published glossary, house format of
`hammurabi-laws-26-41.json`.

**Reviewer** (strongest model, two passes): as RUNBOOK.md, plus every sign against the copy, every reading against Langdon and King
(the validator writes `drafts/<id>/linecheck.md` for lines whose values differ: confirm each on the copy).

New signs: `python3 ../run3/signs.py add cuneiform …`, then `python3 ../run3/signs.py check`. Then `R3 build enuma-elish <id>`,
`R3 validate enuma-elish <id>`, `R3 publish enuma-elish <id>`. No audio here (see conventions.md, Voice).

When the last part is published, `R3 done enuma-elish`.
