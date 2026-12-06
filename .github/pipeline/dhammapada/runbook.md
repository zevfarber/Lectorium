# The Dhammapada — what one firing does

Follow `../run3/RUNBOOK.md`; this file adds what is particular to the Dhammapada. Read `conventions.md` first.
Every part takes two firings: ACTION establish (the text), then ACTION draft. `pip install pymupdf` first.

## ACTION establish
`python3 ../run3/r3.py establish-packet dhammapada <id>` writes `drafts/<id>/establish.md`: the verses, the PDF page
where the previous part ended, and how to read Fausbøll's letters. Read every line from the page images
(`../run3/page.py` takes --clip in PDF points: the page is 344 × 573). The OCR in `source/raw/` is only a working
draft. Write `source/established/<id>.json`, log decisions and unsure letters in `drafts/<id>/establish-log.md`, then
`python3 ../run3/r3.py pin dhammapada <id>`.

## ACTION draft
`python3 ../run3/r3.py packet dhammapada <id>` → `drafts/<id>/packet.md`, `novel-forms.json`, `known-forms.json`.

**Drafter** (strongest model) gets `conventions.md`, `packet.md`, `known-forms.json`, `dhammapada-001.json` (the
model). Writes `drafts/<id>/units.json`: `{"about": "<only for a part that opens a vagga>", "sentences": [{"t", "l",
"i", "n"}]}` — one unit per block, `t` cut from the established blocks by a small script, never retyped.

**Glosser** (Sonnet) gets `conventions.md`, `novel-forms.json`, `units.json` (for context), `known-forms.json`.
Writes `drafts/<id>/gloss.json` (format in packet.md), one entry per member of a compound or joined group.

**Reviewer** (strongest model), two passes, as in RUNBOOK.md; on the second pass checks every gloss.json entry.

Build: `python3 ../run3/r3.py build dhammapada <id>`, then `validate`. No audio.
