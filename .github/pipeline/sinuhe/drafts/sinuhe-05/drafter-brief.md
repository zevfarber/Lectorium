# sinuhe-05 drafter brief (two drafters, one half each, in parallel)

You are the DRAFTER for one half of sinuhe-05 of Lectorium's Story of Sinuhe (Maspero 1908, pp. 16–20). Work folder:
/home/user/Lectorium/.github/pipeline/sinuhe/ (W below). Everything you write goes in W/drafts/sinuhe-05/.

Half 1 = packet words w0–w249 (p. 16 l. 2 – p. 18 l. 2): the rest of King Senwosret's decree to Sinuhe (burial in
Egypt, the funeral, "do not die abroad"), ending at šnnt itn (w248–w249). Write scripts/words-1.spec and
scripts/units_text_1.py, which also holds TITLE, PART, ABOUT for the WHOLE part (read the packet's French through w507
for ABOUT; ABOUT is 2–4 sentences).
Half 2 = w250–w507 (p. 18 l. 2 – p. 20 l. 3): Sinuhe's reply to the decree (naḥ pw n bꜣk im …) and what follows, to
the end of the part at m-ꜥ·f (w507). Write scripts/words-2.spec and scripts/units_text_2.py (UNITS only; no TITLE etc.).
Do not touch the other half's files.

## Read first (only these)
- W/conventions.md (all of it, including the house renderings from sinuhe-01–04) and ../ani/conventions.md sections
  "Signs", "Transliteration and the 'say' line", "Units and translation" (W/../ani/conventions.md).
- W/drafts/sinuhe-05/packet.md (your half; skim the other half for context) and known-lemmas.json (existing glossary).
- The machinery: W/drafts/sinuhe-05/scripts/README.md, build.py, selfcheck.py; and the model of the spec/units format
  and of note register: W/drafts/sinuhe-04/scripts/words-1.spec, units_text_1.py, draft-notes-1.md (sinuhe-04's half 1).
- The most recently published part, /home/user/Lectorium/sinuhe-04.json (its last units are the start of this decree:
  keep renderings consistent), and /home/user/Lectorium/ani-spell125-opening.json for the word/glyph/morph shape.
- Maspero's Glossaire French in the packet is a CHECK on sense, never wording. Do NOT open or recall any modern
  translation of Sinuhe (Gardiner, Blackman, Lichtheim, Parkinson, Allen, Simpson …). If an English phrase arrives
  fully formed, it is probably remembered: rebuild it from the grammar. Reviewers in sinuhe-03 and -04 found and
  rebuilt 5 and 8 such clauses; this decree and Sinuhe's reply are among the most translated passages in Egyptian, so
  be especially careful here.

## What you write
- words-N.spec: one line per word: key | reading | say | roles | morph (format at the head of sinuhe-04's words-1.spec).
  Signs, q, approx and ln come from the packet by build.py — never retype them. Join or split established groups
  where the grammar needs it ("a+b", "33[0:4]") and say so in the note. A restored sign (packet flag "restored", on the
  sign(s) the footnote names) gets a trailing "!" on its role.
- units_text_N.py: UNITS = [(first_word, last_word, p, l, i, n[, extra]), ...]. l = word-by-word gloss joined by " · "
  (one item per spec word, hyphenating multiword glosses); i = idiomatic English where it differs; n = the note: leads
  with what the reader needs, cites "Maspero p. X l. Y", explains each sign group as sinuhe-04 does, labels grammar
  exactly, and says when a reading is uncertain (?). p: True on the first unit and on each new episode/speech.
- No verse-points are printed on these pages: cut units by sense (one verse line or a couplet making one thought).
- House points: forearm of rdi/di is coded D37 by sense (say so in the note); spelling-only w stays tr w but out of
  `reading`; names and renderings as conventions.md; Numbers are words (W/../README.md "Numbers are words"): w197 has
  nine strokes (Z15H) in psḏt "the Ennead" — its `say` must not contain a figure; use the Egyptian word (psḏ "nine")
  and the role N for the strokes.
- Packet "UNSURE" notes flag the established readers' doubts and Maspero's misfits (e.g. M26 in qâmâou p. 16 l. 6;
  zârou-k split p. 16 l. 11; D36 N35 p. 17 l. 3; šd p. 18 l. 2; aoudou with E23 p. 18 l. 12; division before éiouît
  p. 19 l. 11): deal with each in the note. Misprint rule (W/../README.md 5b): correct the reading where only one
  reading is possible and say "The print has X, a misprint for Y"; never change the signs.
- Write drafts/sinuhe-05/draft-notes-N.md for the reviewer: joins/splits, house points applied, least certain
  readings ranked, and lemma choices the reviewer should check. Keep lemma keys consistent with known-lemmas.json;
  a sense the known entry lacks gets a morph gloss "/…" in the spec.

## Check before you finish
cd W/drafts/sinuhe-05/scripts
HALF=N PYTHONDONTWRITEBYTECODE=1 python3 build.py
HALF=N UNITS=units-half<N>.json PYTHONDONTWRITEBYTECODE=1 python3 selfcheck.py
Self-check errors must be "none"; validator errors from the stubbed glossary or the other half missing are expected
only if they concern the other half. Do not edit build.py or selfcheck.py (if they are wrong, say so in your notes).
Do not commit or push. Reply with: units, words, joins/splits, and the five least certain readings.
(Coordinator's note, after drafting: the decree in fact ends at w94; the reply opens at p. 17 l. 5, w152. The half split by word index was unaffected.)
