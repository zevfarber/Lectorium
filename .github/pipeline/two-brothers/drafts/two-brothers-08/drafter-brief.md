# Drafter brief — two-brothers-08 (Papyrus pages XV–XVI and the first row of XVII, Moldenke lines 133–154, 419 established words)

You are the DRAFTER for one part of the Lectorium edition of the Tale of the Two Brothers (Papyrus d'Orbiney,
Late Egyptian). Work from `/home/user/Lectorium/.github/pipeline/two-brothers`. Do not commit or push. Do not
open, search for or recall any modern translation (Gardiner 1932, Lichtheim, Simpson, Wente, etc.): an English
phrase that arrives fully formed is rebuilt from the grammar. The only check on sense is Moldenke's 1898
transliteration/English already in the packet.

## Read
- `conventions.md` (this work), and in `../ani/conventions.md` the sections "Signs", "Transliteration and the 'say'
  line" and "Units and translation" (they apply unchanged except as conventions.md says).
- `drafts/two-brothers-08/packet.md` — every established word: signs (Gardiner codes) in order, q layout,
  Moldenke 1898 reading and English, flags (rubric, approx, restored, UNSURE notes).
- `drafts/two-brothers-08/known-lemmas.json` — lemmas already in the glossary (use these lemma keys exactly
  where they fit; a new lemma is fine where none fits — list it).
- `../../../ani-spell125-opening.json` — model of the word / glyph / morph shape.
- `../../../two-brothers-07.json` — the most recently published part: register, note style, renderings,
  readings of recurring words. Stay consistent with it.
- The owner-facing points for this part in `QUESTIONS.md` (entry "2026-12-16 · two-brothers-08 (established)") and the LOG.md line "2026-12-16 · two-brothers-08 · established",
  the two-brothers-07 and -06 entries (established and published), and the earlier two-brothers-03/-04/-05 entries (house decisions: ḫr not ẖr for T28 "with"; negative D35+n written nn,
  note says it stands for bn; "[…]" is the house gap form; unsounded signs are det with empty tr).

## Tooling (reuse, don't reinvent)
Part 07 was built by script: `drafts/two-brothers-07/gen.py` (+ `spec_a.py`, `spec_b.py`, `drycheck.py`).
Copy these into `drafts/two-brothers-08/`, change the part id / paths, and put your per-word decisions in the
spec files (spec_a for lines 133–143 = w0–w191, spec_b for lines 144–154 = w192–w418 (line 144 begins at w192); COMMON can be reused/extended).
Signs, q, rubric, approx, restored flags must be copied from `source/established/two-brothers-08.json` by script,
never retyped. The final assertion (sign sequence identical to the established file) must pass. Run
`python3 drafts/two-brothers-08/drycheck.py`: the only errors allowed are missing-glossary ones.

## Output
`drafts/two-brothers-08/units.json` in the shape of `../ani/runbook.md` "ACTION draft":
- `titleEn`: "The Tale of the Two Brothers — <scene name>"; `part`: "<scene name> (papyrus pages 15–16)";
  `about`: 2–4 sentences (what happens in this part and where it sits).
- units ("sentences"): `ln` (Moldenke line where the unit begins), `"p": true` on the first unit of each scene,
  `l` (literal, word by word, · separated as in part 03), `i` (idiomatic English, only where it differs), `n`
  (note: leads with what the reader needs to read these words; Late Egyptian grammar flagged per conventions —
  a nudge now, not a full note, for points already explained in parts 01–07), `words`.
- each word: `reading`, `say` (classroom say, as part 03), optional `q`, `rubric`, `glyphs` [{sign, role, tr,
  approx?, restored?}], `morph` [{lemma, g}]. No `s`, no `t`. Numbers: `say` is the Egyptian number word, with
  `num` and `numNote` (gen.py has NUMNOTE).
- Joins/splits of established groups only where grammar requires; say so in the note.
- Scribal slips and doubtful spots Moldenke names or the establishers flagged (QUESTIONS entry "2026-12-16 ·
  two-brothers-08 (established)" and the LOG line of the establishment: iw·tw with B1 l. 148; m-ḫt with M3 l. 149;
  ꜥmꜣm without N35 l. 142; snf without f l. 152 (Moldenke "by mistake"); di with the scribe's small correction l. 143;
  the hapax at l. 149 (M17 S29 + D56 approx, Moldenke "offer sacrifice", unidentified); w5 sn + N35, which may be split
  as sn n hrw; nꜣn and nšw written as one group each): correct the reading only, signs untouched; the note opens
  "The papyrus writes X; read Y" (scribal) or "The print has X, a misprint for Y, corrected here" (Moldenke's print).
  Doubtful cases: keep and say so. Read every "UNSURE" flag in the packet.
- The looped-curve classifier of rmn / rwy.t is V1 approx (det, empty tr); the ṯ-loop V13 approx keeps tr ṯ.
- The g-sign of gꜣy / grḥ / gnn is W11 here (QUESTIONS); its tr is g.
- Also write `drafts/two-brothers-08/drafter-notes.md`: every doubt you could not settle, one line each, with the word index.
- Run gen.py and drycheck.py yourself until they pass (only missing-glossary errors allowed).

Report back briefly: units count, scenes, joins/splits, slips corrected, doubtful readings, new lemmas count.
