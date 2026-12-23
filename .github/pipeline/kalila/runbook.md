# Kalīla wa-Dimna — what one firing does

On the shared text pipeline's queue (`../queue.txt`), built on the Run 3 machinery. **Follow `../run3/RUNBOOK.md` exactly, with one change:
wherever it says `R3 next`, run `python3 ../run3/r3.py next main`.** Run every command from this folder. Read `conventions.md` first, then
`../nights/reading-conventions.md` ("Vocalisation", "Hamza encoding", "The three layers", "Glossary"). PyMuPDF is needed (`pip install pymupdf`).

Parts are done in the order of `parts.json`: the tales first (kalila-016 to 058), then the four prefaces (001–015). The library sorts them
into the book's order by `seq`.

## ACTION establish
`R3 establish-packet kalila <id>` writes the steps: two independent readers, script comparison, log, established text, `emend.json`, `name` /
`closing` / next `after`, `R3 pin`. If two separate readers are not available in this firing, do not establish with one: say so in QUESTIONS.md,
release the claim, stop.

## ACTION draft
1. `R3 packet kalila <id>` (novel/known forms are not listed: the vocalised forms exist only after drafting).
2. **Drafter** (strongest model; for a long part two drafters on disjoint halves) gets both conventions files, `packet.md`, and as model the latest
   published `kalila-NNN.json` (until one exists, `nights-128.json`). Writes `drafts/<id>/units.json`:
   `{"title": "<vocalised Arabic chapter title>", "about": "<what happens in this part, two or three sentences; the honesty note>",
   "sentences": [{"t", "tr", "l", "i", "n", "p", "v"}]}`.
3. `python3 hooks.py fix <id>`: must print RESULT PASS. A FAIL line is a wrong, missing or extra word: correct it against the packet. Put back every
   sign listed under MARK. A drafter's word that it checked this counts for nothing.
4. `python3 hooks.py need <id>`, then the **glosser** (Sonnet) writes `drafts/<id>/gloss.json` (`{"form": "entry"}`, `"__broaden__"` for a known
   entry that does not cover this use) for every form in `need.json`.
5. **Reviewer** (strongest model, two passes): RUNBOOK.md, plus every case ending and verb voice against the grammar of its sentence (the usual
   fault in vocalised drafts), `tr` against `t`, who speaks to whom, and every new glossary entry.
6. Run `fix` again after the review, then `R3 build kalila <id>`, `validate`, `publish`.

## The first published part also
- adds the work to the root `works.json` (pipeline README, "Background intro"), under `"Kalīla and Dimna"`:
  "Kalīla and Dimna is a book of animal fables told to teach princes and everyone else how to live wisely among friends, enemies and kings.
  An Indian king, Dabshalīm, puts questions to the philosopher Baydabā, who answers with tales inside tales; the longest is about two jackals,
  Kalīla and Dimna, at the court of a lion. The stories began in India, in Sanskrit, and were carried into Persian in the sixth century. Around
  750 ʿAbd Allāh ibn al-Muqaffaʿ, a Persian convert to Islam, put them into Arabic, and his version became one of the first great works of Arabic
  prose. It belongs to worldly wisdom rather than to any one religion, and from it the tales spread to most of the languages of Europe and Asia."
- writes in QUESTIONS.md: "Editions page: add Kalīla and Dimna (a run cannot edit editions.html)."

Don't touch `reader.html`, `index.html`, audio or other works' files.
