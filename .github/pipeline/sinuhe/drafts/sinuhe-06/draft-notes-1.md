# sinuhe-06, half 1 (packet w0–w183, Maspero p. 20 l. 3 – p. 21 l. 10): drafter's notes for the reviewer

Output: `scripts/words-1.spec` and `scripts/units_text_1.py` (TITLE, PART, ABOUT for the whole part).
`HALF=1 python3 build.py` writes `units-half1.json`: 26 units, 184 words, 661 signs.
`HALF=1 UNITS=units-half1.json python3 selfcheck.py` reports:
- self-check errors: none;
- validator: two errors, no warnings.
  - The expected one: the other half's signs are missing from sign 661 on.
  - **U24 is not in the sign glossary** (unit 8, ḥmww, w61). The packet marks it `U24*`, "add it with signs.py before
    building". I did not add it: that writes `signs-egyptian.json` outside this drafts folder. Someone needs to run
    `../run3/signs.py add egyptian U24 …` (the drill, ḥm) before the full build.
- no multi-sense lemma is left without a morph gloss.

`build.py` and `selfcheck.py` were not edited.

## Part name, title and ABOUT
- PART: "The homecoming and the audience (Maspero pp. 20–24)".
- TITLE: "The Story of Sinuhe — The homecoming and the audience".
- ABOUT: written from the packet's French through w403. It covers:
  - the household left in Iaa;
  - the Ways of Horus and the ships;
  - Itj-tawy and the audience;
  - Sinuhe's fear;
  - the queen and the children with their sistrums and song;
  - the king's order (companion among the officials, the inner apartments, "to be provided for").

  The last clause stands for r irt ꜥḥꜥw·f, left vague on purpose. The second drafter should check ABOUT against their
  reading of pp. 22–24, especially the children's song and the king's order.

## Units
- The units are cut by sense: no verse-points are printed.
- `p: true` is set on:
  - the first unit (the household list);
  - the journey (iwt pw irt·n bꜣk im, w7);
  - the morning at the Residence (ḥḏ·n·tf tꜣ, w78);
  - the audience (gm·n·i ḥm·f, w117);
  - the king's order to the companion (ṯs sw, w166);
  - the king's first words to Sinuhe (ḏd·in ḥm·f mk tw iw·ti, w171).
- **The split at w183/w184.** It falls between two clauses: hd im·k ṯni ends half 1, and pḥ·n·k iꜣwt (w184) begins
  half 2. It is not awkward. The last unit's note says the king's sentence goes on in the next half.

## Joins and splits
**Joins:**
- w28+29 → rḫ·tw. This is the sḏm·f after rdi, in the passive (Maspero rakhoutou).
- w44+45 → ḫr-nswt ("from the king"). nswt is written first by honour before the preposition that governs it, so the
  honour order binds the two. The q is "0-1:2-3:4".
- w158+159 and w171+172 → ḏd·in. This is the sḏm·in·f, as ḏd·in·f in sinuhe-03. Maspero takes in as the
  subject-particle.

**Splits** (each q cuts cleanly):
- w67 → fꜣ·n (0:5) + wi (5:7). The pronoun object stands before the noun subject nfw, as Egyptian order requires.
- w84 → iꜣš (0:4) + n·i (4:6). Maspero reads "iâshou-néi, on vint me convoquer".
- w109 → stꜣw (0:9) + wi (9:10). The last seated man is the dependent pronoun, written with A1 alone, as in sinuhe-05.
- w151 → n (D35 N35) + tf (X1 I9). This matches sinuhe-02's "ḥꜣty·i n tf m ẖt·i".

**Not split:**
- w78 ḥḏ·n·tf. N35, X1 and I9 are stacked in one q group ("3:4:5"), so tf cannot be cut off. It stays inside the verb
  word, with lemma `tf` on glyphs 4–5.
- w164 "nn n". M22 M22 N35 are stacked ("0*1:2"), so it stays one word. It follows the precedent of "ḏd n" in sinuhe-04.

## House points applied
- **Forearm of rdi coded D37 by sense.** Applied at w27 rdit, w30 rdi·in and w113 rdit·i, and said in each note.
- **Spelling-only signs.** These keep their tr, are left out of `reading`, and are named in the note:
  - the w of iṯ-tꜣwy (w77);
  - the w of ḏꜥm (w125);
  - the w of dm·n·i (w54);
  - the w of imi (w168);
  - the w and two strokes of mꜣꜥ·i (w72);
  - the reed of bnr (w6);
  - the reed of ḫnmw (w139), as ḫnm·tw·f in sinuhe-05.
- **Numbers are words.**
  - w86 and w90 fdw "four": the four strokes are coded N, with tr fdw on the first and empty tr on the other three,
    following sinuhe-01's ḫmt and sfḫ. `say` is "fedu".
  - w81 sp-sn: O50 is L:sp and Z15A is N:sn, `say` "sep-sen", following ani-018-introduction's sp-sn.
  - No figure appears anywhere.
  - No `num` / `numNote` is added. The published Egyptian parts (sinuhe-01's mꜥbꜣ, ḫmt and sfḫ, and sinuhe-05's psḏt)
    carry none, and build.py has no way to emit word-level fields. If the owner wants `num` on Egyptian numerals, it
    should be added to all the published parts at once.
- **Names.**
  - ẖnw "the Residence", sṯtyw "Asiatics", ḫꜣswt "foreign lands" (Maspero reads samouîtou), ꜥ-ẖnwty "the private
    apartments", msw-nswt "the king's children" (one word, as sinuhe-01), smrw "companions".
  - New: wꜣwt-ḥr "the Ways of Horus", said **Wawet-Horus** (coined; please check against "Horwer-Ra"); iṯ-tꜣwy
    "Itj-tawy", said Itj-tawy.
- **D35 N35** is read n (negation) at w151, pending the owner's ruling. The note says so.
- **Restored signs.** Each is marked with ! on the sign(s) the footnote names as supplied, not on the whole word:
  - Q3 F32 of pẖrt (w21, fn 3);
  - G1 X1 Q3 of ꜣtp·t (w39, fn 4);
  - Y2 Z2 of ꜣwt-ꜥ (w42, fn 5);
  - N25 of the second wꜣwt-ḥr (w53, fn 6);
  - all four signs of wꜣt (w66, fn 7);
  - I9 G1 of fꜣ·n and G43 of wi (w67, fn 7);
  - S29 X1 F51 G1 of stꜣ·i (w94, p. 21 fn 2). The packet's line says "restored on S29 X1 F51 G1 V2 D54 A1", but the
    footnote names only S29, X1:F51 and G1 as supplied, so V2 D54 A1 are not marked.
  - the first N35 of dhn·n·i (w97, fn 3);
  - V4 G1 of wꜣt (w115, fn 4);
  - S29 X1 F51 G1 of stꜣt (w147, fn 5);
  - V31 of ir·n·k and G43 D36 D21 of wꜥrt (w179–180, fn 6). PB has D4:N35, D56 and X1 over strokes.
- **Emendation without a restored mark.** The fn 7 faulty group in iṯ-tꜣwy (p. 20 l. 12; Maspero Introduction p. xi)
  is noted in the unit, and no sign is marked.

## Least certain readings (most doubtful first)
1. **w78 ḥḏ·n·tf.** The X1 I9 after the n is unexplained. Maspero reads "ḥazou-nétouf". The house phrase ḥḏ·n tꜣ is
   followed for the sense, and tf is read but not translated. It is the same group tf as in n tf m ẖt·i (w151 and
   sinuhe-02).
2. **w54 dm·n·i.** No m is printed. The thin stick (coded T14) is read as the knife T30 that writes dm, with d as a
   complement before it and w as spelling only. This rests on Maspero's doumou and on rn·f.
3. **w131–132 ḫm·n wi.** This is read as "I did not know myself", with the sḏm·n·f's suffix ·i unwritten. The
   Glossaire supports wi as the object, but the construction is doubtful.
4. **w139 ḫnmw.** The reading ḫnm "breathe" is secure, but its role after ḥr wšd·i is not. It is rendered "breathing
   hard (?)" after Maspero's "souffler fortement (à voix rude)".
5. **w69–70 šbb ꜥtḫ.** Taken as infinitives, "mixing (?) and brewing (?)", bread and beer made beside him on board.
   Maspero is unsure himself: "mêler, changer (?), plutôt approvisionner".

Also doubtful:
- w83 iw·tw: the impersonal "one came", with tw written t (?). An infinitive is also possible.
- w104 and w123 wmtt: rendered "gateway (?)" in the first place and "recess (?)" in the second, one word in two
  places.
- w125 ḏꜥm "electrum" against Maspero's wꜣs-reading ouâsemou.
- w64 irt·f "his task".
- w116: Aa28 is read as ty, in the place of sinuhe-01's U33.
- w39 ꜣtp·t: stative or participle.
- w100 šspw "statues (?)".
- w138 wšd: the lizard I1 is read š.

## Lemma choices to check
New keys (24):

bnr, ḥdb, wꜣwt-ḥr, pẖrt, imy-r, sḫty, ꜣtp, dm, fꜣi, šbb, ꜥtḫ, iṯ-tꜣwy, dwꜣ, iꜣš, fdw, dhn, wmtt, wꜣḫ, ḏꜥm, dwn,
bꜣḥ, wšd, ꜥḫḫw, bꜣ.

Senses the known entry lacks, each given a morph gloss:
- ꜥḥꜥw "cargo ship" (a third word);
- ḫt "tree";
- ḫr "from (a person)" (a third word beside "fall" and "now");
- ḥmw "craftsman" (a second word beside "rudder");
- šsp "image, statue";
- mꜣꜥ "side" (in tp mꜣꜥ);
- ir: the noun irt "task";
- ḫsf "meet" (ir ḫsfw);
- ·ti as the 2nd sg. stative ending (iw·ti). The known entry already mentions "also you".

Choices to check:
- bꜣḥ "presence" is a new key, kept apart from bꜣḥwt as the conventions ask.
- pẖrt is keyed apart from pẖr. Folding it in as a gloss on pẖr is possible.
- tni is used for the noun "old age" (ṯni), with a gloss.
