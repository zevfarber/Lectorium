# Drafter brief — two-brothers-05 (Papyrus pages VIII (end)–X, Moldenke lines 75–93, 370 established words)

You are the DRAFTER for one part of the Lectorium edition of the Tale of the Two Brothers (Papyrus d'Orbiney,
Late Egyptian). Work from `/home/user/Lectorium/.github/pipeline/two-brothers`. Do not commit or push. Do not
open, search for or recall any modern translation (Gardiner 1932, Lichtheim, Simpson, Wente, etc.): an English
phrase that arrives fully formed is rebuilt from the grammar. The only check on sense is Moldenke's 1898
transliteration/English already in the packet.

## Read
- `conventions.md` (this work), and in `../ani/conventions.md` the sections "Signs", "Transliteration and the 'say'
  line" and "Units and translation" (they apply unchanged except as conventions.md says).
- `drafts/two-brothers-05/packet.md` — every established word: signs (Gardiner codes) in order, q layout,
  Moldenke 1898 reading and English, flags (rubric, approx, restored, UNSURE notes).
- `drafts/two-brothers-05/known-lemmas.json` — lemmas already in the glossary (use these lemma keys exactly
  where they fit; a new lemma is fine where none fits — list it).
- `../../../ani-spell125-opening.json` — model of the word / glyph / morph shape.
- `../../../two-brothers-04.json` — the most recently published part: register, note style, renderings,
  readings of recurring words. Stay consistent with it.
- The owner-facing points for this part in `QUESTIONS.md` (entry "2026-12-14 · two-brothers-05 (established)"),
  the two-brothers-04 entries, and the earlier two-brothers-03 entries (house decisions: ḫr not ẖr for T28 "with"; negative D35+n written nn,
  note says it stands for bn; "[…]" is the house gap form; unsounded signs are det with empty tr).

## Tooling (reuse, don't reinvent)
Part 04 was built by script: `drafts/two-brothers-04/gen.py` (+ `spec_a.py`, `spec_b.py`, `drycheck.py`).
Copy these into `drafts/two-brothers-05/`, change the part id / paths, and put your per-word decisions in the
spec files (spec_a for lines 75–83 = w0–w177, spec_b for lines 84–93 = w178–w369 (line 84 begins at w178); COMMON can be reused/extended).
Signs, q, rubric, approx, restored flags must be copied from `source/established/two-brothers-05.json` by script,
never retyped. The final assertion (sign sequence identical to the established file) must pass. Run
`python3 drafts/two-brothers-05/drycheck.py`: the only errors allowed are missing-glossary ones.

## Output
`drafts/two-brothers-05/units.json` in the shape of `../ani/runbook.md` "ACTION draft":
- `titleEn`: "The Tale of the Two Brothers — <scene name>"; `part`: "<scene name> (papyrus pages 8–10)";
  `about`: 2–4 sentences (what happens in this part and where it sits).
- units ("sentences"): `ln` (Moldenke line where the unit begins), `"p": true` on the first unit of each scene,
  `l` (literal, word by word, · separated as in part 03), `i` (idiomatic English, only where it differs), `n`
  (note: leads with what the reader needs to read these words; Late Egyptian grammar flagged per conventions —
  a nudge now, not a full note, for points already explained in parts 01–04), `words`.
- each word: `reading`, `say` (classroom say, as part 03), optional `q`, `rubric`, `glyphs` [{sign, role, tr,
  approx?, restored?}], `morph` [{lemma, g}]. No `s`, no `t`. Numbers: `say` is the Egyptian number word, with
  `num` and `numNote` (gen.py has NUMNOTE).
- Joins/splits of established groups only where grammar requires; say so in the note.
- Scribal slips Moldenke names (QUESTIONS entry "2026-12-14 · two-brothers-05 (established)", e.g. point 5: beḥu for beḥes l. 76; points 2–4 for ḥꜣt·f, ḥwt, i.mḥ): correct the reading only, signs untouched; the note opens
  "The papyrus writes X; read Y" (scribal) or "The print has X, a misprint for Y, corrected here" (Moldenke's
  print). Doubtful cases: keep and say so.
- Translate everything; never bowdlerise.
- House renderings: Anubis, Bata, Pharaoh (per-aa), "the cedar" / "the Valley of the Cedar", the Ennead,
  Pre-Harakhti.

Also write `drafts/two-brothers-05/drafter-notes.md` (like part 03's): joins/splits, slips corrected, new lemmas
(lemma — short meaning) not in known-lemmas.json, doubtful points, scene breaks.

Report back briefly: units count, words, signs, new lemma list, anything you could not resolve.
