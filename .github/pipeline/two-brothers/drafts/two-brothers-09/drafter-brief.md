# Drafter brief — two-brothers-09 (Papyrus pages XVII–XX and verso, Moldenke lines 154–188, 566 established words; the LAST part)

You are the DRAFTER for one part of the Lectorium edition of the Tale of the Two Brothers (Papyrus d'Orbiney,
Late Egyptian). Work from `/home/user/Lectorium/.github/pipeline/two-brothers`. Do not commit or push. Do not
open, search for or recall any modern translation (Gardiner 1932, Lichtheim, Simpson, Wente, etc.): an English
phrase that arrives fully formed is rebuilt from the grammar. The only check on sense is Moldenke's 1898
transliteration/English already in the packet.

## Read
- `conventions.md` (this work), and in `../ani/conventions.md` the sections "Signs", "Transliteration and the 'say'
  line" and "Units and translation" (they apply unchanged except as conventions.md says).
- `drafts/two-brothers-09/packet.md` — every established word: signs (Gardiner codes) in order, q layout,
  Moldenke 1898 reading and English, flags (rubric, approx, restored, LOST, UNSURE notes).
- `drafts/two-brothers-09/known-lemmas.json` — lemmas already in the glossary (use these lemma keys exactly
  where they fit; a new lemma is fine where none fits — list it).
- `../../../ani-spell125-opening.json` — model of the word / glyph / morph shape.
- `../../../two-brothers-08.json` — the most recently published part: register, note style, renderings,
  readings of recurring words. Stay consistent with it (and 01–07 where needed).
- QUESTIONS.md entry "2026-12-16 · two-brothers-09 (established)" and the LOG.md line "2026-12-16 · two-brothers-09 ·
  established"; the two-brothers-08 entries (established and published), and the earlier entries for house decisions
  (ḫr not ẖr for T28 "with"; negative D35+n written nn, note says it stands for bn; "[…]" is the house gap form;
  unsounded signs are det with empty tr; two-stroke numeral + n split into snwy + n as part 08).
- `../../README.md` "Numbers are words" and `../../scripts/numwords.py` (numerals: 2 at l. 154, the 30 of l. 180, the
  verso numerals 17, 50, 48): `say` is the Egyptian number word, with `num` and `numNote` (gen.py has NUMNOTE).

## Tooling (reuse, don't reinvent)
Part 08 was built by script: `drafts/two-brothers-08/gen.py` (+ `spec_a.py`, `spec_b.py`, `drycheck.py`).
Copy these into `drafts/two-brothers-09/`, change the part id / paths, and put your per-word decisions in the
spec files (spec_a for lines 154–170 = w0–w312, spec_b for lines 171–188 = w313–w565; COMMON can be reused/extended).
Signs, q, rubric, approx, restored flags must be copied from `source/established/two-brothers-09.json` by script,
never retyped. The final assertion (sign sequence identical to the established file) must pass. Run
`python3 drafts/two-brothers-09/drycheck.py`: the only errors allowed are missing-glossary ones.

## Output
`drafts/two-brothers-09/units.json` in the shape of `../ani/runbook.md` "ACTION draft":
- `titleEn`: "The Tale of the Two Brothers — <scene name>"; `part`: "<scene name> (papyrus pages 17–20 and verso)";
  `about`: 2–4 sentences (what happens in this part, that it ends the tale, and that the colophon, the owner's titles and
  verso memoranda follow).
- units: `ln`, `"p": true` on the first unit of each scene (the colophon ll. 180–183, the owner's titles ll. 184–185 and
  the verso memoranda ll. 186–188 may be their own scenes), `l`, `i` (only where it differs), `n`, `words`.
- each word: `reading`, `say`, optional `q`, `rubric`, `glyphs` [{sign, role, tr, approx?, restored?}], `morph`
  [{lemma, g}]. No `s`, no `t`.
- **Two lost stretches** (l. 168, l. 185) are established as lost words (no signs). Render each as rule 7 of
  `../../README.md` and `runbook.md` say: the unit containing it gets `"gap": "<what is lost, how long>"` and "[…]"
  in `l` / `i`; the note says what Moldenke prints / says. Check how gen.py / hooks.py handle a lost word (hooks.py
  mentions "LOST STRETCH") and make the build accept it. List the two gaps in drafter-notes.md so the run can add
  gaps.json entries.
- Joins/splits of established groups only where grammar requires; say so in the note.
- Scribal slips (QUESTIONS points 4–6: the second ꜥꜣyw of l. 154 with T21; hrw with G43 at l. 161; pw Q3 Z7 at l. 180;
  ∩∩∩ + n after wḏꜣ at l. 180) and anything else Moldenke names: correct the reading only, signs untouched; the note
  opens "The papyrus writes X; read Y" (scribal) or "The print has X, a misprint for Y, corrected here." Doubtful
  cases: keep and say so. Read every "UNSURE" flag in the packet.
- Names: follow conventions.md; the owner's name in the cartouche (Seti-Merenptah) and the scribe's names in the
  colophon: give a Leiden reading and a plain English form, say in the note that the reading is uncertain where it is.
- Also write `drafts/two-brothers-09/drafter-notes.md`: every doubt you could not settle, one line each, with the word index.
- Run gen.py and drycheck.py yourself until they pass (only missing-glossary errors allowed).

Report back briefly: units count, scenes, joins/splits, slips corrected, doubtful readings, gap units, new lemmas count.
