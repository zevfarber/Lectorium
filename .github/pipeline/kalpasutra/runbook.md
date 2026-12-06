# The Kalpasūtra — what one firing does

Follow `../run3/RUNBOOK.md`; this file adds what is particular to the Kalpasūtra. Read `conventions.md` first.
Every part takes two firings: ACTION establish (the text), then ACTION draft. `pip install pymupdf` first.

## ACTION establish
`python3 ../run3/r3.py establish-packet kalpasutra <id>` writes `drafts/<id>/establish.md`: the pages, where the
part starts and stops, and how to read Jacobi's letters. Read every line from the page images (render halves at
zoom 3); the OCR in `source/raw/` is only a working draft. Write `source/established/<id>.json`, log decisions and
unsure letters in `drafts/<id>/establish-log.md`, copy the part's name into its `name` in parts.json, then
`python3 ../run3/r3.py pin kalpasutra <id>`.

## ACTION draft
`python3 ../run3/r3.py packet kalpasutra <id>` → `drafts/<id>/packet.md`, `novel-forms.json`, `known-forms.json`.

**Drafter** (strongest model) gets `conventions.md`, `packet.md`, `known-forms.json`, `kalpasutra-001.json` (the
model). Writes `drafts/<id>/units.json`: `{"about": "<only for the first part of a division>", "sentences":
[{"t", "l", "i", "n"}]}` — `t` cut from the established blocks by a small script, never retyped; units tile the
blocks in order and never cross a block.

**Glosser** (Sonnet) gets `conventions.md`, `novel-forms.json`, `units.json` (for context), `known-forms.json`.
Writes `drafts/<id>/gloss.json` (format in packet.md), one entry per compound member. Jacobi's 1879 glossary
(pp. 97 ff. of the scan) is a public-domain aid.

**Reviewer** (strongest model), two passes, as in RUNBOOK.md; on the second pass checks every gloss.json entry.

Build: `python3 ../run3/r3.py build kalpasutra <id>`, then `validate`. No audio.
