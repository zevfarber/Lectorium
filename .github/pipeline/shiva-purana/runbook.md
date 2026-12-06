# The Śiva Purāṇa — what one firing does

Follow `../run3/RUNBOOK.md`; this file adds what is particular to the Śiva Purāṇa. Read `conventions.md` first.
Every part takes two firings: ACTION establish (the text), then ACTION draft.

## ACTION establish
`python3 ../run3/r3.py establish-packet shiva-purana <id>` writes `drafts/<id>/establish.md`. Read the chapter from
the leaf images it names (each image is a two-page pothi leaf; the leaf range is approximate — find the chapter's
start after the previous chapter's colophon and its end at its own colophon). If a leaf is missing, `block` the part
and move on. Write `source/established/<id>.json`, log unsure letters in `drafts/<id>/establish-log.md`, then
`python3 ../run3/r3.py pin shiva-purana <id>`.

## ACTION draft
`python3 ../run3/r3.py packet shiva-purana <id>` → `drafts/<id>/packet.md`, `novel-forms.json`.

**Drafter** (strongest model) gets `conventions.md`, `packet.md`, `shiva-purana-001.json` (the model). Writes
`drafts/<id>/units.json`: `{"about": "<first chapter of a story group only>", "sentences": [{"t","l","i","n"}]}` —
one unit per block, `t` copied from the established blocks by a small script, never retyped.

**Glosser** (Sonnet) gets `conventions.md`, `novel-forms.json`, `units.json`. Writes `drafts/<id>/gloss.json`.

**Reviewer** (strongest model), two passes, as in RUNBOOK.md.

Build: `python3 ../run3/r3.py build shiva-purana <id>`, then `validate`, then `publish`. No audio.
