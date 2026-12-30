# The Desert Fathers — what one firing does

On the shared text pipeline's queue (`../queue.txt`), built on the Run 3 machinery like the Táin.

**Follow `../run3/RUNBOOK.md` exactly, with one change: wherever it says `R3 next`, run `python3 ../run3/r3.py next main`**
(it reads `queue.txt`). Run every command from this folder. Read `conventions.md` first. Each part is established in one
firing and drafted in a later one. All pages are in `source/pages/`. Pillow is needed for crops (`pip install pillow`).

## ACTION establish
`python3 ../run3/r3.py establish-packet desert-fathers <id>` writes `drafts/<id>/establish.md`; follow it. If two separate subagents
are not available in this firing, do not establish with one reader: write that to QUESTIONS.md, release the claim, stop.

## ACTION draft
`R3 packet desert-fathers <id>` writes the packet and `novel-forms.json` / `known-forms.json`.

**Drafter** (strongest model) gets `conventions.md`, `packet.md` and `desert-fathers-001.json` as the model. Writes `drafts/<id>/units.json`:
`{"about": "This part: ...", "sentences": [{"t": "<cut by script from the packet>", "l": "...", "i": "...", "n": "..."}]}`.
The build sets `p`, `tr`, titles, group and source.

**Glosser** (strongest model for parts 002–004, then Sonnet if the review of 004 finds few errors; record which in the LOG): every
novel form in the format of conventions.md, "Glossary"; `__broaden__` for known ones.

**Reviewer** (strongest model, two passes): as RUNBOOK.md, plus every division of a bound word into its parts, every conjugation
base and every pronoun named in a note or entry, against the form itself. What cannot be checked is marked uncertain or removed. The
second pass also reads the idiomatic English alone, for any phrase that sounds remembered from a published translation, and rebuilds it.

Build: `R3 build desert-fathers <id>`, then `validate`, then `publish`. No audio. After the last part, `R3 done desert-fathers`.
