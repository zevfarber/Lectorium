# sinuhe-07 drafter brief (one drafter, the whole part)

You are the DRAFTER of sinuhe-07, the LAST part of Lectorium's Story of Sinuhe (Maspero 1908, pp. 24–25; packet words
w0–w213, p. 24 l. 1 – p. 25 l. 9). Work folder: /home/user/Lectorium/.github/pipeline/sinuhe/ (W below). Everything you
write goes in W/drafts/sinuhe-07/. Content: Sinuhe goes out from the inner apartments, is given a house and its
provision, is rid of his Asiatic grime and dressed as an Egyptian; a pyramid tomb is built and furnished for him by the
king's officials; he lives in the king's favour until the day of mooring; and the colophon ("it has come, from its
beginning to its end, as it was found in writing").

Write W/drafts/sinuhe-07/scripts/words.spec and scripts/units_text.py (TITLE, PART, ABOUT, UNITS). PART names the episode
with "(Maspero pp. 24–25)" (the established file shows the part ends on p. 25; parts.json's pp. 23–26 was a first pass).
TITLE = "The Story of Sinuhe — <episode>". ABOUT is 2–4 sentences, and may say this part ends the story.

## Read first (only these)
- W/conventions.md (all of it, including the house renderings from sinuhe-01–06) and W/../ani/conventions.md sections
  "Signs", "Transliteration and the 'say' line", "Units and translation".
- W/drafts/sinuhe-07/packet.md (every word, with footnotes, flags and the readers' UNSURE notes) and known-lemmas.json.
- W/drafts/sinuhe-07/reread.json and W/QUESTIONS.md's last section ("sinuhe-07 established") for the established
  reading's doubts.
- The machinery: W/drafts/sinuhe-07/scripts/README.md, build.py, selfcheck.py; the model of spec/units format and of
  note register: W/drafts/sinuhe-06/scripts/words-2.spec, units_text_2.py, draft-notes-2.md.
- The most recently published part, /home/user/Lectorium/sinuhe-06.json (keep renderings consistent), and
  /home/user/Lectorium/ani-spell125-opening.json for the word/glyph/morph shape.
- Maspero's Glossaire French in the packet is a CHECK on sense, never wording. Do NOT open or recall any modern
  translation of Sinuhe (Gardiner, Blackman, Lichtheim, Parkinson, Allen, Simpson …). If an English phrase arrives
  fully formed, it is probably remembered: rebuild it from the grammar. Reviewers of sinuhe-03 to -06 found and rebuilt
  5, 8, 19 and 24 such clauses; the ending (the bath and fine linen, the tomb and its furniture, the statue overlaid
  with gold, "until the day of mooring", the colophon) is among the most quoted passages in Egyptian. Be careful.

## What you write
- words.spec: one line per word: key | reading | say | roles | morph (format at the head of sinuhe-05's words-1.spec).
  Signs, q, approx and ln come from the packet by build.py — never retype them. Join or split established groups
  where the grammar needs it ("a+b", "33[0:4]") and say so in the note. A restored sign (packet flag "restored", on the
  sign(s) the footnote names) gets a trailing "!" on its role; mark only the signs the footnote says Maspero supplied
  (8 restored words here, and one word on plate OC, the title imy-r at p. 25 l. 2).
- units_text.py: UNITS = [(first_word, last_word, p, l, i, n[, extra]), ...]. l = word-by-word gloss joined by " · "
  (one item per spec word, hyphenating multiword glosses); i = idiomatic English where it differs; n = the note: leads
  with what the reader needs, cites "Maspero p. X l. Y", explains each sign group as sinuhe-06 does, labels grammar
  exactly, and says when a reading is uncertain (?). p: True on the first unit and on each new episode (and on the
  colophon).
- No verse-points are printed on these pages: cut units by sense (one verse line or a couplet making one thought).
- House points: Maspero's type prints one plain forearm for both ꜥ (D36) and the rdi/di arm (D37); read every forearm
  by sense (the established coding follows the rule: classifier/ꜥ D36, rdi/di/dd D37; say so in the note where it
  matters). S29 is "the folded cloth", never "the bolt". Spelling-only w stays tr w but out of `reading`. Names and
  renderings as conventions.md. Quotations in single quotes. Numbers are words (W/../README.md "Numbers are words"):
  any figure's `say` is the Egyptian number word, with `num` / `numNote` on the word in the shape sinuhe-06.json uses.
- The packet's footnotes and UNSURE notes (p. 24 l. 4 the seal-on-cord sign; p. 25 l. 2 fn 2 the incense-cup group
  R7 X1 G4 A1 Z2 that Maspero thinks may be a scribal error; fn 3 Y3 without phonetic signs; fn 5 a repeated ḥr printed
  once; fn 6 the kilt S26 with supplied V7 N35 D46 M17 M17 X1; the lion group p. 24 l. 11; sꜥḫꜣr (?) p. 25 l. 6; the
  pr | ir split p. 25 l. 4; N37 approx p. 25 l. 5): deal with each in the note. D35 N35 is read n (negation) pending the
  owner's ruling (conventions). Misprint rule (W/../README.md 5b): correct the reading where only one reading is
  possible and say "The print has X, a misprint for Y"; never change the signs.
- Write drafts/sinuhe-07/draft-notes.md for the reviewer: joins/splits, house points applied, least certain readings
  ranked, and lemma choices the reviewer should check. Keep lemma keys consistent with known-lemmas.json; a sense the
  known entry lacks gets a morph gloss "/…" in the spec.

## Check before you finish
cd W/drafts/sinuhe-07/scripts
PYTHONDONTWRITEBYTECODE=1 python3 build.py && PYTHONDONTWRITEBYTECODE=1 python3 selfcheck.py
Self-check errors must be "none"; validator errors from the stubbed glossary are expected only if they concern stubs
(the four signs new to the sign glossary, N39 O24 S26 Z15C, have been added).
Do not edit build.py or selfcheck.py (if they are wrong, say so in your notes). Do not commit or push.
Reply with: units, words, joins/splits, signs missing from the sign glossary, and the five least certain readings.
