# The Saga of the Greenlanders — what one firing does

On the shared text pipeline's queue (`../queue.txt`), built on the Run 3 machinery.

**Follow `../run3/RUNBOOK.md` exactly, with one change: wherever it says `R3 next`, run `python3 ../run3/r3.py next main`.**
Run every command from this folder. Read `../run3/norse-conventions.md`, then `conventions.md`, first. Each part is established in one
firing and drafted in a later one. PyMuPDF is needed (`pip install pymupdf`).

## ACTION establish
`python3 ../run3/r3.py establish-packet graenlendinga-saga <id>` writes `drafts/<id>/establish.md` and `drafts/<id>/ocr.txt`; follow it. If two separate
subagents are not available in this firing, do not establish with one reader: write that to QUESTIONS.md, release the claim, stop.

## ACTION draft
`R3 packet graenlendinga-saga <id>` writes the packet and `novel-forms.json` / `known-forms.json`.

**Drafter** (strongest model) gets both conventions files, `packet.md` and, once one exists, the latest published part of this work as the model of
shape and register (for part 1: the latest published part of another Old Norse work, for shape only). Writes `drafts/<id>/units.json`:
`{"about": "<what the reader needs to know to start this part, without giving its events away; part 1 also carries the honesty note>",
"sentences": [{"t": "<cut by script from the packet>", "say": "<only with a Roman numeral>", "l": "...", "i": "...", "n": "..."}]}`.
The build sets `p`, `v`, `ln`, titles, group and source, and adds the work's background intro to `works.json` with the first part.

**Glosser** (Sonnet): every novel form; `__broaden__` for known ones.

**Reviewer** (strongest model, two passes): as RUNBOOK.md, plus: every case, tense and person named in a note or entry against the form itself; every kenning against the
words of the verse; `say` for numerals; compounds in f- for `norse_g2p.py`. The second pass reads the idiomatic English alone and rebuilds anything that
sounds remembered from a published translation.

Build: `R3 build graenlendinga-saga <id>`, then `validate`, then `publish`. After the last part, `R3 done graenlendinga-saga`.

The first published part also adds this line to `editions.html`, in its place among the "Editions in print":

    <li><span class="w">The Saga of the Greenlanders</span><span class="lang">Old Norse</span>
    <span class="src">Valdimar Ásmundarson, <i>Eiríks saga rauða ok Grænlendingaþáttr</i> (Íslendinga sögur 34; Reykjavík: Sigurður Kristjánsson, 1902). Read from the Harvard copy.</span></li>
