# The Iroquois creation story (Mohawk) — what one firing does

This work sits on the shared text pipeline's queue (`../queue.txt`) but is built on the Run 3 machinery, like Adapa
and the Two Brothers. So:

**Follow `../run3/RUNBOOK.md` exactly, with one change: wherever it says `R3 next`, run `python3 ../run3/r3.py next main`**
(it reads `queue.txt`). Run every command from this folder. Read `conventions.md` first. Each part is established in one
firing and drafted in a later one. PyMuPDF is needed (`pip install pymupdf`).

The source: `source/raw/hewitt1903-ia_bw.pdf` (PDF page, 1-based = printed page − 120). If it is missing, write one line
to QUESTIONS.md and stop.

## ACTION establish
`python3 ../run3/r3.py establish-packet iroquois-creation <id>` writes `drafts/<id>/establish.md`: two independent
readers (strongest model, separate subagents, neither sees the other) read the Mohawk lines from page crops; a script diff;
every disagreement settled on a fresh crop and logged; `source/established/<id>.txt` written; `name`, `closing` and the
next part's `after` set in parts.json; then `R3 pin`. If two separate subagents are not available in this firing, do not
establish with one reader: write that to QUESTIONS.md, release the claim, stop.

## ACTION draft
`R3 packet iroquois-creation <id>` writes the packet (the established paragraphs + the establishment log) and
`novel-forms.json` / `known-forms.json`.

**Drafter** (strongest model) gets `conventions.md`, `packet.md`, and, once one exists, the latest published part
(`../../../iroquois-creation-NN.json`) as the model of shape and register; part 01 has no model: follow conventions.md.
It may render Hewitt's glosses on the part's pages as a meaning check (conventions.md, "Sole source"). Writes
`drafts/<id>/units.json`: `{"about": "<what happens in this part; part 01 also carries the honesty note>",
"sentences": [{"t": "<cut by script from the packet>", "l": "...", "i": "...", "n": "..."}]}`.
The build sets `p`, title, titleEn (`The Iroquois Creation Story — <name>`) and source.

**Glosser** (Sonnet): every novel form in the `iroquois-creation-glossary.json` format; `__broaden__` for known ones.

**Reviewer** (strongest model, two passes): as RUNBOOK.md, plus every `l` against the Mohawk's structure, and every
note's grammar (pronoun prefix, gender, aspect) against the form. Mohawk grammar is easy to invent: where a claim
cannot be checked against the form or Hewitt's gloss, the note must say it is uncertain.

Build: `R3 build iroquois-creation <id>`, then `validate`, then `publish`. The first published part also adds the
work's entry to `works.json` (pipeline README, "Background intro"): a Haudenosaunee (Iroquois) creation story, told
in Mohawk; Sky Woman falls from the sky world onto the turtle's back, the earth grows, and her grandsons, the twins,
shape the world. No audio.
