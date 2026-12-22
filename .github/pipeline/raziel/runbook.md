# Sefer Raziel HaMalakh — what one firing does

This work sits on the shared text pipeline's queue (`../queue.txt`) with its **own pipeline** (no work.json), so
`python3 ../run3/r3.py next main` answers `OWN-RUNBOOK` for it. One firing = one part. Run every command from this
folder. Read `conventions.md`, then `part001.py` (the model), before anything else.

1. `git pull --rebase origin main`. If `python3 ../../scripts/check_sources.py --work raziel` says REFUSED, stop.
   `python3 page.py next` names the part and where the previous part ended.
   If it says ALL PUBLISHED: `touch DONE`, commit "Sefer Raziel: DONE", push, stop.
   If the page images cannot be fetched, write one line to QUESTIONS.md, push, stop.
2. **Claim**: set the part's `status` to `"claimed"` with `"claimedAt"` (UTC) in parts.json; commit
   "Sefer Raziel: claim <id>" and push. A claim older than 12 hours may be taken over.
3. **Read the page(s)**: `python3 page.py tiles <scanpage>`; read every tile in order (R then L for each row,
   top to bottom; Hebrew runs right to left across both halves). Start exactly after the previous part's `end`;
   stop at the last paragraph end on the page (see parts.json boundaryRule). Zoom (`page.py zoom`) on every
   doubtful letter: ב/כ, ד/ר, ה/ח/ת, ו/ז/ן, ס/ם, מ/ט, worn type. Write `source/transcription-<num>.txt`.
4. **Second reading** (strongest model, independent — a subagent if you can start one): it reads the same tiles
   with the transcription beside it and lists every disagreement; decide each from a tight zoom. Record the count
   of corrections in LOG.md.
5. **Figures**: crop each drawing/seal/amulet/alphabet with `page.py fig` (coordinates are in the page image, 3380 x 4038;
   find them with a zoom), and attach as `fig` per conventions.md.
6. **Draft** `part<num>.py` in exactly the pilot's shape (`EMEND`, `U` with (t, v, tr, l, i, n, flags));
   flags may hold `p`, `fig`, `nm`. Add the part's entry to `PART` in meta.py (Hebrew heading or opening words,
   English name, "<seq> · <name> (<fol.>)", cite "fol. Xa"). Add new words to `glossary.py`.
7. **Review** (strongest model, two passes): pass 1 — `t` against the transcription and the page; `v` and `tr`
   against `t`; translation accuracy of every unit from the Hebrew/Aramaic alone; pass 2 — notes (sources right,
   obscurity admitted, nothing invented), names marked (`nm`), glossary entries accurate. Fix what they find.
8. `python3 build.py <num>` — must print `ok`. It writes `raziel-<num>.json`, `raziel-glossary.json` and the
   library entry in `../../../stories.json`. Check `cmp ../../../reader.html ../../../index.html` is unchanged.
9. In parts.json set the part's `status: "published"`, `file`, real `start`, `end`, `scanPages`, `name`.
   Append to LOG.md one line: date, part, pages, units, words, new glossary keys, figures, corrections, open
   questions. Questions for the owner go in QUESTIONS.md with what was decided meanwhile — nothing waits on him.
10. Commit "Sefer Raziel: <id> (<fol.>, <name>)" with the part's files, the glossary, stories.json, parts.json,
    LOG/QUESTIONS, img/raziel-<num>/; push to main (rebase and retry on a moved main; never force). The audio
    workflow voices it on push (he-IL, Wavenet-A); the run never builds audio itself.

If a stretch cannot be done (unreadable print, content you will not translate), set aside the smallest piece,
mark it per README rule 7 (`"gap"` on the unit before, entry in BLOCKED), and publish the rest.
