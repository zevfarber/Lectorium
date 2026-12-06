# Chunhyang — what one firing does

Follow `../run3/RUNBOOK.md`; this file adds what is particular to Chunhyang. Read `notes.md` first (the
conventions of the pilot, chunhyang-001). Every part takes two firings: ACTION establish (the text), then
ACTION draft. `pip install pymupdf` first (for strip.py).

## ACTION establish
`python3 ../run3/r3.py establish-packet chunhyang <id>` writes `drafts/<id>/establish.md`: the four page images,
where the part starts and stops, and how to write the text. Read every column from the images (whole page, then
`python3 strip.py <page> <k>` for strips 1–4, adding `--rows 2` where the letters are small). There is no OCR:
the image is the only source. Write `source/established/<id>.json`, log decisions and unsure syllables in
`drafts/<id>/establish-log.md`, copy the part's name into its `name` in parts.json, then
`python3 ../run3/r3.py pin chunhyang <id>`.

## ACTION draft
`python3 ../run3/r3.py packet chunhyang <id>` → `drafts/<id>/packet.md`, `novel-forms.json`, `known-forms.json`.

**Drafter** (strongest model) gets `notes.md`, `packet.md`, `known-forms.json`, `chunhyang-001.json` (the model).
Writes `drafts/<id>/units.json` (schema in packet.md): `t` cut from the established paragraphs by a small script,
never retyped; `mt` one modern-spelling word per printed word; `say` the mt words with punctuation; `l`, `i`, `n`
as in the pilot; `names` the proper-name stems (they are capitalized in the romanization line).

**Glosser** (Sonnet) gets `notes.md`, `novel-forms.json`, `units.json` (for context), `known-forms.json`. Writes
`drafts/<id>/gloss.json`: one entry per novel printed form, in the pilot glossary's style.

**Reviewer** (strongest model), two passes, as in RUNBOOK.md; checks each `mt` against the printed word (and the
image where the reading is doubtful), and on the second pass every gloss.json entry.

Build: `python3 ../run3/r3.py build chunhyang <id>`, then `validate`. The site's audio build voices the part by
itself (Korean, the voice chosen for the pilot); nothing to do for audio in the firing.
