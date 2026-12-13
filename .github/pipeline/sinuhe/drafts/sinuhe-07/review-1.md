## Pass 1: the whole part (units 0–32, packet w0–w213, Maspero p. 24 l. 1 – p. 25 l. 9) and the top-level fields

Every word was checked against the packet: its signs, Maspero's transliteration and French, the footnotes and the readers' UNSURE notes, with third-p24/p25.json and reread.json where a sign or a division was doubtful. Renderings were checked against conventions.md, ../ani/conventions.md and the published sinuhe-01 to sinuhe-06.

All edits are made by script, in place: `scripts/pass1_review.py`.
- Each replacement asserts its old text; each glyph edit asserts the old role and tr.
- The sign codes and their order are asserted unchanged (738), as are the top-level keys; every note is asserted ≤ 1600 characters.
- The path comes from `UNITS_JSON` and defaults to the real units.json.

The script was run first on a scratch copy (all assertions passed), then once on the real units.json. The two results are byte-identical (md5 318fe9c9…; before: 847d509e…).

`selfcheck.py` on the real file:
- signs 738 in the units, the packet and the established file alike; 33 units, 212 words;
- self-check errors: none;
- validator: 0 errors, 0 warnings;
- multi-sense lemmas without a morph gloss: none;
- lemmas not in known-lemmas.json: 30 (the drafter's 29 + ḫnt-š, below).

NB: `words.spec` and `units_text.py` are now behind units.json. Do not rebuild units.json from them.

### Major

Each is wording that echoes a remembered modern translation of the ending. Each was rebuilt from the grammar and `l`.

- **U4 · l, i.** "and treasures (?) from the Treasury in it" is the stock phrase, and "from" is not the genitive nt. Now `l` "sealed-goods (?) · in-it · of · the-Treasury"; `i` "and sealed goods (?) of the Treasury in it." (Maspero "les choses du sceau"; the gloss already gives "sealed goods").
- **U5 · i.** "clothes of royal linen (?), myrrh, the king's finest oil" is stock; `l` has "linen · of-the-king". Now "There were clothes of the king's linen (?), myrrh, and the king's best oil;".
- **U10 · l, i.** "I was dressed in fine linen and anointed with finest oil" is the stock line. Also sd "clothe" carries (?) in gloss and note but not in `l`/`i`. Now `l` "was-clothed-I (?) · …"; `i` "I was clothed (?) in fine linen, I was anointed with the best oil;". The two statives (·kwi, ·kwi) stay parallel.
- **U12 · l, i, n, gloss.** "I gave up the sand to those who live in it, and the tree-oil to him who anoints himself with it" is stock almost word for word. Now `i` "I handed the sand over to those who dwell in it, and the wood-oil to the one who smears himself with it." `l` "one-who-smears-himself" (wrḥ "anoint, smear oneself"). The note ("tree-oil", "one who anoints himself", "one who anoints") and the wrḥ gloss now say "wood-oil" and "smears himself".
- **U16 · i.** "Meals (?) were brought to me from the palace three or four times a day" is stock. Now it follows the Egyptian order (verb first) and keeps the two numbers side by side, as `l` has them: "There were brought to me meals (?) from the palace, three times, four times in a day,". The note still explains that the two numbers mean "three or four times".
- **U19 · i.** "A pyramid of stone was built for me in the midst of the pyramids." is stock. Now "There was built for me a pyramid of stone amid the pyramids." (iw ḫws n·i mr, verb first).
- **U28 · l, i.** "My statue was adorned with gold, its kilt of electrum" is stock. Also sẖr is (?) in note and gloss but not in `l`/`i`. Now `l` "was-adorned (?)"; `i` "My statue was adorned (?) with gold, its kilt being of electrum;". šndyt·f m ḏꜥm is a clause with an adverbial predicate.
- **U29 · i.** "it was His Majesty who had it made." is stock. Now, from in + participle rdi + infinitive irt·f: "His Majesty it was who caused it to be made."
- **U30 · i.** "There is no humble man for whom the like was done." is stock, and `l` has "a-poor-man". Now "Not a poor man had the like done for him."
- **U31 · i.** "I was in the favours that come from the king until there came the day of mooring." is stock, and `l` has "under". Now "I was under favours from the king until the coming of the day to moor." (r iwt hrw n mni: r + infinitive with its genitive). The note still explains "the day of mooring" as the literal gloss.
- **U32 · i (colophon).** "… from its beginning to its end, as it was found in writing." is the stock colophon. mi gmyt is "like what was found" (passive participle, feminine as neuter) and sš is "a written copy". Now "So it has come, its beginning to its end, like what was found in the written copy."

Count: 11.

### Minor

- **U0 · i.** `l` has "their-arms"; `i` had "hands". Now "…, with the king's children giving me their arms." The note keeps "help him along".
- **U8 · n, gloss (drafter's point c, w51 ḏꜣꜥ·kwi).** The reading is kept, with (?). The bird read ḏꜣ after Maspero's z has a published precedent: sinuhe-05 read the same bird ḏꜣ in ḏꜣtyw·i (p. 19 l. 10), also after his z. The note and gloss now cite it. No known verb ḏꜣꜥ "shave" is supported by any other means, so the (?) stays on `l`, `i` and gloss.
- **U9 · i.** "I gave back the grime" — "back" is not in the Egyptian (rdi "give"). Now "I gave the grime to the desert, and the clothes to the sand-travellers."
- **U13 · i.** "the house of a man of property (?)" did not follow `l` "an-owner-of-a-garden (?)". Now "There was given to me the house of an owner of a garden (?), such as a companion holds." (passive rdi n·i first).
- **U14 · i.** ḥr qd·f is the progressive with ·f as object (`l` "at building-it"). "were at work on it" is now "were building it".
- **U15 · glyph roles, n, i.**
  - Wrong: in srwḏ, D46 was phon d and V25 comp wḏ. V25 is the only sign that carries the w, so it cannot be a complement.
  - Done: V25 phon wḏ, D46 comp d (spelt d for ḏ, as in rwd). The note says so.
  - `i` "and all its woodwork was made sound again" did not follow `l` "was-made-firm · as · new", and the passive is (?) in the note. Now "and all its timber was made firm (?) anew."
- **U23 · l, i, n, gloss (drafter's point c).**
  - Wrong: ntyw ḥr ḥrt was read "who are over, in charge of the necropolis". That makes the workmen the ones in charge, and their overseer is already named. ḥr here is "at, on". `i` also dropped ntyw and the (?) of ḏꜣt tꜣ.
  - Done: `l` "who-are · at · the-necropolis (?) · at · crossing · the-land (?) · …"; `i` "the overseer of the workmen who are at the necropolis (?) was crossing the land (?) for all the fine materials (?)". The note and the ḥr gloss were changed to match.
- **U24 · i, n (drafter's point c).** "and for the house (?), what it needed was made there" — "for" is not in the grammar. pr stands first as the topic of ir ẖrt·f. Now "which I gave (?) to make it firm (?); as for the house (?), what it needed was made there." The note says "stands first as the topic, 'as for the house'".
- **U26 · reading, say, glyph roles, morph, l, i, n (drafter's point c, w170).**
  - Wrong: ḫntt "front" took the plain long rectangle (N37, the pool š) as a classifier. A pool has no place as a classifier of "front". This reading also goes against Maspero's khounouît "terrain boisé, bois".
  - Done: the group is read ḫnt-š "garden, pleasure-ground" (?): ḫnt spelt as the word for "front" (W17, n, t, the nose), then š.
    - This accounts for every sign, and it gives Maspero's sense.
    - N37 is now phon š. X1 is now comp t, part of ḫnt.
    - The reading is ḫnt-š, said `khenet-she` (sinuhe-06 says ḫnt `khenet`; nb-š `neb-she`).
    - The lemma is ḫnt-š, a new key for the glosser.
  - m is now "as" (m of predication), and dmi is a genitive without n.
  - `l` "a-plot (?) · … · as · a-garden (?) · of-the-town". š is now "plot", so that "garden" is not used twice.
  - `i` "a plot (?) of the necropolis (?) was made for me, with fields in it, as a garden (?) of the town,".
  - The note names "in front of the town" as the reading that leaves the rectangle unexplained.
  - **For the coordinator:** this is a change in the drafter's least-certain stretch. It rests on the signs and on Maspero's sense, not on a modern rendering.
- **about.** "washed of the grime of the desert" is not in the text: the grime is given to the desert. That clause now reads "where he is shaved (?), combed, dressed in fine linen and anointed, and gives the desert's grime, clothes and sand to those they belong to."

Count: 10.

### Style

- **U7 · i.** `l` has "my-limbs"; `i` had "body". Now "I made the years pass from my limbs:".
- **U17 · i.** "besides what the king's children gave" is now "over and above what the king's children gave," (ḥrw-r). This also moves it away from the stock "besides/apart from what …".
- **U20, U21, U22 · i.** The list of overseers is ḥr + infinitive, the progressive (`l` "at taking / at drawing / at carving"). `i` had three simple pasts, one of them stock-like ("took in hand its site"). They are now "was taking up its ground (?)", "was drawing (?)" and "was carving", matching U23's "was crossing". The (?) on "its ground" matches the šsp gloss.

Count: 5.

**Total: major 11, minor 10, style 5.**

### The drafter's points: rulings

- **(a) ḥswt, p. 25 fn 7 — no restored marks: upheld.**
  - The footnote says only that PB spells the word incompletely and that Maspero prints it complete. It does not name the signs. The packet's "(word restored)" is its generic flag: it also stands on šndyt·f and pḥwy·fy, where only the named signs are marked.
  - House practice is to mark only signs a footnote names. sinuhe-04 left PB's "incomplete cursive form" of ḏt (p. 15 l. 6) and the collated "doubtful groups" of p. 14 l. 6 unmarked.
  - Marking all seven signs would claim more than the footnote says. The U31 note already says why none is marked.
- **(b) sp ḫmt / sp fdw without num/numNote: upheld.**
  - No published Sinuhe part carries num or numNote fields; I checked sinuhe-01 to -06. sinuhe-06's fdw has the strokes as role num, tr fdw on the first stroke, `say` fedu, and no field.
  - Here: Z15B num ḫmt and Z15C num fdw; `say` "sep khemet" / "sep fedu"; lemmas ḫmt (as sinuhe-01) and fdw (as sinuhe-06); no figure in `say` or `i`.
  - The validator reports no error.
  - O50 is phon sp here, as in sinuhe-04's sp with s and p before it. sinuhe-01 has log. That is left as it is.
- **(c) least-certain stretches.**
  - **w143–w160 (U23–U24).** U23 ḥr "at" and the progressive, and U24 "as for the house" (both above). dd·i "which I gave (?)" is kept with (?), the passive participle being named as the alternative. The sense is weak, because Sinuhe gives nothing elsewhere in the passage. The passive participle (with A1 as a classifier) fits the sense better but the signs less well. Neither is certain, so the order was not changed. **Coordinator:** a second opinion is welcome.
  - **w164–w171 (U26).** ir n·i (passive, ir·n·i named as the alternative) is kept. š ḥrt "plot of the necropolis (?)" is kept. ḫntt is now read ḫnt-š (above).
  - **w51 ḏꜣꜥ·kwi.** Kept with (?); the sinuhe-05 precedent was added.
  - **w92 brwt.** Kept with (?). The lion E23 is rw, as published (ḏrw, rwd). Maspero's bâ- is not in the signs, and his fn 5 doubts his own reading. The sense rests on qd "build".
  - **w130–w136.**
    - ṯtḥw "surveyors (?)" is kept, with the forearm as classifier, as in Maspero's own Glossaire print.
    - ḥm·f as a genitive after imy-r ṯtḥw (?) is kept. It is the only reading that makes U36 A40 I9 part of the clause.
    - sḏꜣwtyw "sealers (?)" with R7 as log sḏꜣw is kept, as fn 2 says the papyrus has the seal sign of p. 24 l. 4.
- **ḫr nswt joined (w198+199).** Accepted. nswt written first by honour before the preposition, made one word as msw nswt, keeps `l` in a readable order.

### Checked and left as they are

- **Restored flags.** The 18 marks match the footnotes exactly:
  - A1 of n·i (p. 24 fn 1); S29 V4 G1 of swꜣ (fn 3); A1 of rdi·i (fn 4);
  - N35 D36 D36 of nꜥꜥ (p. 25 fn 3); both signs of imy-r (fn 4, OC);
  - the six phonetic signs of šndyt·f, not I9 or S26 (fn 6);
  - G43 Z4 of pḥwy·fy (fn 8, where the call follows those two signs).
  - p. 24 fn 2, p. 25 fn 1, fn 2 and fn 5 are notes only, and are said so.
- **O34/O35.** The bolt has tr z in sꜣṯw, ḥbsw, sd, gs, sḏr and sp. The bolt-on-legs has tr zb in sbwt (as published).
- **D37/D36 by sense.** Checked on all ten rdi/di/dd forms and on every ꜥ and classifier arm. qd·f's arm as a classifier is accepted.
- **Grammar labels checked and accepted:**
  - the narrative infinitive prt·i;
  - the ·kwi statives;
  - the passive sḏm·f of rdi, ir and ḫws;
  - in·tw with tw written t;
  - the relative form ddt;
  - the participles wrḥ, wn, rdi (after in) and irt;
  - iry with y written;
  - the passive participle gmyt;
  - iw·f pw.
- **say.** Checked word by word against the classroom rule and the published forms; nothing else to change.
- **Remembered wording checked and left.** These are the only literal renderings of their grammar:
  - U8 "I was shaved (?), and my hair was combed.";
  - U11 "I slept on a bed.";
  - U18 "without a moment's halt.";
  - U27 "as is done for a first companion.";
  - U1 "Afterwards we went to the Great Double Gate." (house rendering);
  - U2 "I was lodged in the house of a king's son" (it already avoids the literal "put").
- **U3 ꜥẖmw nw pt "images (?) of heaven".** Kept as Maspero's sense, with (?). The drafter's sqbbwy "cool room" is kept.
- **Notes.** None speaks of the pipeline. Citations follow the packet's line counts, not Maspero's Glossaire slips.

### For the coordinator

1. **U26 ḫnt-š (w170).** The reading was changed from ḫntt "in front of" to ḫnt-š "garden (?)", with N37 now phonetic. This is a new lemma for the glosser.
2. **U24 dd·i.** Should the passive participle "which are given (?)" be put first, ahead of "which I gave (?)"? I left the drafter's order.
3. **NB for pass 2.** `words.spec` / `units_text.py` are stale. The glossary needs ḫnt-š instead of the drafter's ḫnt "front" sense; ḫnt is no longer used in this part.
