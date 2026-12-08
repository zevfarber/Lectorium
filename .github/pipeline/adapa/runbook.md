# Adapa — what one firing does

This work sits on the shared text pipeline's queue (`../queue.txt`) but is built on the Run 3 machinery, like the Laws
of Hammurabi and the Sumerian King List. So:

**Follow `../run3/RUNBOOK.md` exactly, with one change: wherever it says `R3 next`, run `python3 ../run3/r3.py next main`**
(it reads `queue.txt`). If it answers `OWN-RUNBOOK`, read that work's `runbook.md` and do its job instead. Run every command
from this folder. Read `conventions.md` first. Each part is established in one firing and drafted in a later one.

The sources: `source/raw/knudtzon1915-vol1.pdf` (the readings) and `source/raw/schroeder1915-vs12.pdf` (the copy). If a file
is missing, write one line to QUESTIONS.md and stop.

## ACTION establish
`R3 establish-packet adapa <id>` writes the procedure: Knudtzon's transliteration of the part's lines, read by two independent
readers and settled on the page, plus the PDF page(s) of Schroeder's copy. Write `source/established/<id>.json`, then
`R3 pin adapa <id>`.

## ACTION draft
`R3 packet adapa <id>` lists the established lines and the sign keys already in `signs-cuneiform.json`.

**Drafter** (strongest model) gets `conventions.md`, `packet.md`, `../hammurabi/conventions.md` (the glyph contract), the
published part `../../../hammurabi-laws-26-41.json` (the model of the word / glyph / morph shape) and the copy pages it renders
itself (`python3 ../run3/page.py source/raw/schroeder1915-vs12.pdf <page> --zoom 3` and crops; read every sign — the copy
decides which sign stands for each of Knudtzon's values). Writes `drafts/<id>/units.json`:
`{"titleEn": "Adapa and the South Wind — <scene> (lines a–b)", "part": "<scene> (lines a–b)", "about": "<what happens here and
where the tablet sits in the story>", "sentences": [{"ln": 1, "p": true, "l": "...", "i": "...", "n": "...", "words": [...]}]}`
— words exactly as in `../hammurabi/runbook.md` (glyphs with `sign` keys; `nl: true` on the first word of each new tablet line
after the unit's first, so that the build can check line coverage). `ln` = the tablet line the unit begins on. A unit is a
sentence or clause group; together the units cover every line of the part in order; a wholly lost line is a `lost` unit with
the LACUNA pseudo-sign (see ../king-list/conventions.md).

**Glosser** (Sonnet): `{lemma: gloss}` for lemmas not in this work's published glossary, house format of
`hammurabi-laws-26-41.json`.

**Reviewer** (strongest model, two passes): as RUNBOOK.md, plus every sign against the copy, every reading against Knudtzon
(the validator writes `drafts/<id>/linecheck.md` for lines whose values differ: confirm each on the copy).

New signs: `python3 ../run3/signs.py add cuneiform …`, then `python3 ../run3/signs.py check`. Then `R3 build adapa <id>`,
`R3 validate adapa <id>`, `R3 publish adapa <id>`. No audio here: once a voice is chosen for this text, audio.yml does it.

When the last part is published, `R3 done adapa`.
