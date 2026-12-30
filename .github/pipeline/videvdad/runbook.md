# The Videvdad — what one firing does

On the shared text pipeline's queue (`../queue.txt`), built on the Run 3 machinery like the Táin.

**Follow `../run3/RUNBOOK.md` exactly, with one change: wherever it says `R3 next`, run `python3 ../run3/r3.py next main`**
(it reads `queue.txt`). Run every command from this folder. Read `conventions.md` first. Each part is established in one
firing and drafted in a later one. All 137 page images are already here (`source/pages/`). `pip install pillow fonttools brotli`.

## ACTION establish
`python3 ../run3/r3.py establish-packet videvdad <id>` writes `drafts/<id>/establish.md`; follow it. If two separate subagents
are not available in this firing, do not establish with one reader: write that to QUESTIONS.md, release the claim, stop.
Helpers: `python3 hooks.py compare <id>` (the two readings against each other) and `python3 hooks.py render <id>` (the established
lines drawn in Avestan type, to set beside the page).

## ACTION draft
`R3 packet videvdad <id>` writes the packet and `novel-forms.json` / `known-forms.json` (keys in transliteration).

**Drafter** (strongest model) gets `conventions.md`, `packet.md` and `units_017.py`, the pilot, as the model of shape and register. Writes
`drafts/<id>/units.json`: `{"about": "This part: …", "sentences": [{"tr": "<cut by script from the packet, stops ⁘ included>", "l": "...", "i": "...", "n": "..."}]}`.
The build makes the Avestan letters, section numbers, paragraphs, title and source.

**Glosser** (strongest model for parts 01 to 02-3, then Sonnet if the review of 02-3 finds few errors; record which in the LOG): every novel form, in the
format of conventions.md, "Glossary"; `__broaden__` for known ones. The first part has no shared glossary yet: take over the entries of `units_017.py` for
forms that recur, widened where chapter 17 made them too narrow.

**Reviewer** (strongest model, two passes): as RUNBOOK.md, plus every case and verb form named in a note or entry against the form itself.
What cannot be checked is marked uncertain or removed.

Build: `R3 build videvdad <id>`, then `validate`, then `publish`. No audio. `works.json` and `editions.html` already have this work.

After the last part, `R3 done videvdad`.
