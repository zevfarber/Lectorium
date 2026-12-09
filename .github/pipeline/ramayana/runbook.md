# The Rāmāyaṇa — what one firing does

Follow `../run3/RUNBOOK.md`; this file adds what is particular to the Rāmāyaṇa. Read `conventions.md` first.
Every part takes two firings: ACTION establish (the text), then ACTION draft.

## ACTION establish
`python3 ../run3/r3.py establish-packet ramayana <id>` writes `drafts/<id>/establish.md`. Read the sarga from
the page images it names (one printed page each, ślokas in large type over the editor's notes in small type; the page
range is approximate — find the sarga's start after the previous sarga's colophon and its end at its own colophon).
`r3.py next` only hands out a part whose pages are all here; if the sarga runs past them, release the claim and stop
(the rolling fetch brings the next pages within hours). Write `source/established/<id>.json`, log unsure letters in `drafts/<id>/establish-log.md`, then
`python3 ../run3/r3.py pin ramayana <id>`.

## ACTION draft
`python3 ../run3/r3.py packet ramayana <id>` → `drafts/<id>/packet.md`, `novel-forms.json`.

**Drafter** (strongest model) gets `conventions.md`, `packet.md`, `ramayana-002.json` (the model). Writes
`drafts/<id>/units.json`: `{"about": "<first sarga of each kāṇḍa only>", "sentences": [{"t","l","i","n"}]}` —
one unit per block, `t` copied from the established blocks by a small script, never retyped.

**Glosser** (Sonnet) gets `conventions.md`, `novel-forms.json`, `units.json`. Writes `drafts/<id>/gloss.json`.

**Reviewer** (strongest model), two passes, as in RUNBOOK.md.

Build: `python3 ../run3/r3.py build ramayana <id>`, then `validate`, then `publish`. No audio.
