# The Story of an Orphan (Navajo) — what one firing does

On the shared text pipeline's queue (`../queue.txt`), built on the Run 3 machinery like the Iroquois creation story.

**Follow `../run3/RUNBOOK.md` exactly, with one change: wherever it says `R3 next`, run `python3 ../run3/r3.py next main`**
(it reads `queue.txt`). Run every command from this folder. Read `conventions.md` first. Each part is established in one
firing and drafted in a later one. PyMuPDF is needed (`pip install pymupdf`).

The source: `source/raw/adahooniligii-1949-04-01-p2-4.pdf`. If it is missing, write one line to QUESTIONS.md and stop.

## ACTION establish
`python3 ../run3/r3.py establish-packet orphan-story <id>` writes `drafts/<id>/establish.md`; follow it. If two separate
subagents are not available in this firing, do not establish with one reader: write that to QUESTIONS.md, release the
claim, stop.

## ACTION draft
`R3 packet orphan-story <id>` writes the packet and `novel-forms.json` / `known-forms.json`.

**Drafter** (strongest model) gets `conventions.md`, `packet.md` and, once one exists, the latest published part as the
model of shape and register. It may render the paper's English as a meaning check. Writes `drafts/<id>/units.json`:
`{"about": "<what happens in this part; part 01 also carries the honesty note>", "sentences": [{"t": "<cut by script from
the packet>", "l": "...", "i": "...", "n": "..."}]}`. The build sets `p`, title, titleEn and source.

**Glosser** (Sonnet): every novel form in the `orphan-story-glossary.json` format; `__broaden__` for known ones.

**Reviewer** (strongest model, two passes): as RUNBOOK.md, plus every `l` against the Navajo's structure and every note's
grammar against the form. An analysis that cannot be checked is marked uncertain or removed.

Build: `R3 build orphan-story <id>`, then `validate`, then `publish`. The first published part also adds the work's entry
to `works.json` (pipeline README, "Background intro"): Nancy Woodman, a Navajo weaver of Lukachukai, Arizona, tells her own
life in Navajo in 1949: a hungry childhood after her mother's death, her goats, her rugs, and why children should learn. No audio.
