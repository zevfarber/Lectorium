# Drafter brief — two-brothers-07 (Papyrus pages XIII–XIV, Moldenke lines 117–133, 331 established words)

You are the DRAFTER for one part of the Lectorium edition of the Tale of the Two Brothers (Papyrus d'Orbiney,
Late Egyptian). Work from `/home/user/Lectorium/.github/pipeline/two-brothers`. Do not commit or push. Do not
open, search for or recall any modern translation (Gardiner 1932, Lichtheim, Simpson, Wente, etc.): an English
phrase that arrives fully formed is rebuilt from the grammar. The only check on sense is Moldenke's 1898
transliteration/English already in the packet.

## Read
- `conventions.md` (this work), and in `../ani/conventions.md` the sections "Signs", "Transliteration and the 'say'
  line" and "Units and translation" (they apply unchanged except as conventions.md says).
- `drafts/two-brothers-07/packet.md` — every established word: signs (Gardiner codes) in order, q layout,
  Moldenke 1898 reading and English, flags (rubric, approx, restored, UNSURE notes).
- `drafts/two-brothers-07/known-lemmas.json` — lemmas already in the glossary (use these lemma keys exactly
  where they fit; a new lemma is fine where none fits — list it).
- `../../../ani-spell125-opening.json` — model of the word / glyph / morph shape.
- `../../../two-brothers-06.json` — the most recently published part: register, note style, renderings,
  readings of recurring words. Stay consistent with it.
- The owner-facing points for this part in `QUESTIONS.md` (entry "2026-12-15 · two-brothers-07 (established)"),
  the two-brothers-06 entries (established and published), and the earlier two-brothers-03/-04/-05 entries (house decisions: ḫr not ẖr for T28 "with"; negative D35+n written nn,
  note says it stands for bn; "[…]" is the house gap form; unsounded signs are det with empty tr).

## Tooling (reuse, don't reinvent)
Part 06 was built by script: `drafts/two-brothers-06/gen.py` (+ `spec_a.py`, `spec_b.py`, `drycheck.py`).
Copy these into `drafts/two-brothers-07/`, change the part id / paths, and put your per-word decisions in the
spec files (spec_a for lines 117–125 = w0–w178, spec_b for lines 126–133 = w179–w330 (line 126 begins at w179); COMMON can be reused/extended).
Signs, q, rubric, approx, restored flags must be copied from `source/established/two-brothers-07.json` by script,
never retyped. The final assertion (sign sequence identical to the established file) must pass. Run
`python3 drafts/two-brothers-07/drycheck.py`: the only errors allowed are missing-glossary ones.

## Output
`drafts/two-brothers-07/units.json` in the shape of `../ani/runbook.md` "ACTION draft":
- `titleEn`: "The Tale of the Two Brothers — <scene name>"; `part`: "<scene name> (papyrus pages 13–14)";
  `about`: 2–4 sentences (what happens in this part and where it sits).
- units ("sentences"): `ln` (Moldenke line where the unit begins), `"p": true` on the first unit of each scene,
  `l` (literal, word by word, · separated as in part 03), `i` (idiomatic English, only where it differs), `n`
  (note: leads with what the reader needs to read these words; Late Egyptian grammar flagged per conventions —
  a nudge now, not a full note, for points already explained in parts 01–06), `words`.
- each word: `reading`, `say` (classroom say, as part 03), optional `q`, `rubric`, `glyphs` [{sign, role, tr,
  approx?, restored?}], `morph` [{lemma, g}]. No `s`, no `t`. Numbers: `say` is the Egyptian number word, with
  `num` and `numNote` (gen.py has NUMNOTE).
- Joins/splits of established groups only where grammar requires; say so in the note.
- Scribal slips and doubtful spots Moldenke names or the establishers flagged (QUESTIONS entry "2026-12-15 ·
  two-brothers-07 (established)", points 1–8: ptr with an extra stick l. 118; ist l. 123; šsp without ·f and tꜣ l. 120;
  iry + im·sn with transposed signs l. 128; m-di + m l. 128; psḏ with extra determinatives l. 130; im with A40 l. 131;
  wn·n·f l. 127): correct the reading only, signs untouched; the note opens "The papyrus writes X; read Y" (scribal)
  or "The print has X, a misprint for Y, corrected here" (Moldenke's print). Doubtful cases: keep and say so.
- The g-sign of gꜣy / grḥ / gnn is W11 here (QUESTIONS); its tr is g.
- Also write `drafts/two-brothers-07/drafter-notes.md`: every doubt you could not settle, one line each, with the word index.
- Run gen.py and drycheck.py yourself until they pass (only missing-glossary errors allowed).

Report back briefly: units count, scenes, joins/splits, slips corrected, doubtful readings, new lemmas count.
