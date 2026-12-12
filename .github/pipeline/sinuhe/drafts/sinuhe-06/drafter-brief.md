# sinuhe-06 drafter brief (two drafters, one half each, in parallel)

You are the DRAFTER for one half of sinuhe-06 of Lectorium's Story of Sinuhe (Maspero 1908, pp. 20–24). Work folder:
/home/user/Lectorium/.github/pipeline/sinuhe/ (W below). Everything you write goes in W/drafts/sinuhe-06/.

Half 1 = packet words w0–w183 (p. 20 l. 3 – p. 21 l. 10): Sinuhe hands over his household in Retenu, travels south to
the Ways of Horus, is brought by ship to the Residence, and is received by the king; the king's first words to him.
Write scripts/words-1.spec and scripts/units_text_1.py, which also holds TITLE, PART, ABOUT for the WHOLE part (read
the packet's French through w403 for ABOUT; ABOUT is 2–4 sentences; PART names the episode with "(Maspero pp. 20–24)").
Half 2 = w184–w403 (p. 21 l. 11 – p. 24 l. 1): the rest of the king's speech, Sinuhe's answer, the queen and the royal
children, their song and plea for Sinuhe, and the king's order, to the end of the part at ꜥḥꜥw·f (w403). Write
scripts/words-2.spec and scripts/units_text_2.py (UNITS only; no TITLE etc.). Do not touch the other half's files.
(If the sentence across w183/w184 makes the split awkward, keep the split anyway and say so in your notes: a unit may
not cross it.)

## Read first (only these)
- W/conventions.md (all of it, including the house renderings from sinuhe-01–05) and ../ani/conventions.md sections
  "Signs", "Transliteration and the 'say' line", "Units and translation" (W/../ani/conventions.md).
- W/drafts/sinuhe-06/packet.md (your half; skim the other half for context) and known-lemmas.json (existing glossary).
- The machinery: W/drafts/sinuhe-06/scripts/README.md, build.py, selfcheck.py; and the model of the spec/units format
  and of note register: W/drafts/sinuhe-05/scripts/words-1.spec, units_text_1.py, draft-notes-1.md (sinuhe-05's half 1).
- The most recently published part, /home/user/Lectorium/sinuhe-05.json (keep renderings consistent with it), and
  /home/user/Lectorium/ani-spell125-opening.json for the word/glyph/morph shape.
- Maspero's Glossaire French in the packet is a CHECK on sense, never wording. Do NOT open or recall any modern
  translation of Sinuhe (Gardiner, Blackman, Lichtheim, Parkinson, Allen, Simpson …). If an English phrase arrives
  fully formed, it is probably remembered: rebuild it from the grammar. Reviewers in sinuhe-03, -04 and -05 found and
  rebuilt 5, 8 and 19 such clauses; the homecoming, the audience and the children's song are among the most
  translated passages in Egyptian, so be especially careful here.

## What you write
- words-N.spec: one line per word: key | reading | say | roles | morph (format at the head of sinuhe-05's words-1.spec).
  Signs, q, approx and ln come from the packet by build.py — never retype them. Join or split established groups
  where the grammar needs it ("a+b", "33[0:4]") and say so in the note. A restored sign (packet flag "restored", on the
  sign(s) the footnote names) gets a trailing "!" on its role. This part has many restored words (24): mark only the
  signs the footnote says Maspero supplied.
- units_text_N.py: UNITS = [(first_word, last_word, p, l, i, n[, extra]), ...]. l = word-by-word gloss joined by " · "
  (one item per spec word, hyphenating multiword glosses); i = idiomatic English where it differs; n = the note: leads
  with what the reader needs, cites "Maspero p. X l. Y", explains each sign group as sinuhe-05 does, labels grammar
  exactly, and says when a reading is uncertain (?). p: True on the first unit and on each new episode/speech.
- No verse-points are printed on these pages: cut units by sense (one verse line or a couplet making one thought).
- House points: forearm of rdi/di is coded D37 by sense (say so in the note); spelling-only w stays tr w but out of
  `reading`; names and renderings as conventions.md (ẖnw "the Residence", ḥnwt-tꜣ etc.); Numbers are words
  (W/../README.md "Numbers are words"): the "s 4" groups (O34 A1 Z1 + four strokes, p. 20 l. 12 and p. 21 l. 1,
  Glossaire fadouou) — the strokes take role N and the word's `say` must give the Egyptian number word (fdw "four"),
  never a figure; add `num` / `numNote` on the word if the published parts do (check sinuhe-05.json for the nine
  strokes of psḏt and follow its shape).
- Packet "UNSURE" notes flag the established readers' doubts and Maspero's misfits (e.g. p. 22 l. 11 D36 S29 N35 Z2
  against Maspero's sššwt-sn; p. 22 l. 8 the "lecture incertaine" word; p. 23 l. 5 tn; p. 23 l. 6 mꜣtnw; p. 24 l. 1
  the type's .f against the Glossaire's ꜥḥꜥw.i; the fn 7 emendation on p. 20 l. 12; D35 N35 / D35 alone as the
  negation): deal with each in the note. D35 N35 is read n (negation) pending the owner's ruling (conventions).
  Misprint rule (W/../README.md 5b): correct the reading where only one reading is possible and say "The print has X,
  a misprint for Y"; never change the signs.
- Write drafts/sinuhe-06/draft-notes-N.md for the reviewer: joins/splits, house points applied, least certain
  readings ranked, and lemma choices the reviewer should check. Keep lemma keys consistent with known-lemmas.json;
  a sense the known entry lacks gets a morph gloss "/…" in the spec.

## Check before you finish
cd W/drafts/sinuhe-06/scripts
HALF=N PYTHONDONTWRITEBYTECODE=1 python3 build.py
HALF=N UNITS=units-half<N>.json PYTHONDONTWRITEBYTECODE=1 python3 selfcheck.py
Self-check errors must be "none"; validator errors from the stubbed glossary or the other half missing are expected
only if they concern the other half. Do not edit build.py or selfcheck.py (if they are wrong, say so in your notes).
Do not commit or push. Reply with: units, words, joins/splits, and the five least certain readings.
