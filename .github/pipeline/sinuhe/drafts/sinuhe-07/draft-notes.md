# sinuhe-07 (packet w0–w213, Maspero p. 24 l. 1 – p. 25 l. 9): drafter's notes for the reviewer

Output: `scripts/words.spec` and `scripts/units_text.py` (TITLE, PART, ABOUT, UNITS).
`python3 build.py` writes `units.json`: 33 units, 212 words, 738 signs (= packet = established).
`python3 selfcheck.py`: self-check errors none; validator 0 errors, 0 warnings; no multi-sense lemma is left without a
morph gloss. `build.py` and `selfcheck.py` were not edited.

Title: "The Story of Sinuhe — The house, the tomb and the end"; part "The house, the tomb and the end (Maspero pp. 24–25)".
The ABOUT says that this part ends the work.

## Units and `p`
No verse-points are printed; units are cut by sense. `p: true` on: the opening (w0), the house of a king's son (w15), the
making-young (w46), the house and estate (w81), the food (w101), the pyramid (w120), the statue (w177), the last sentence
(w194) and the colophon (w205).

## Joins and splits
- **111+112 → ḥrw-r** (compound preposition, as sinuhe-03).
- **198+199 → ḫr nswt** (nswt written first by honour before the preposition ḫr; one word, as msw nswt). Please check:
  keeping them as two words would put "king" before "from" in `l`.
- Kept as one word because the q stacks the signs (no cut possible): **w164 ir n·i** (D4 over N35; read passive ir + n·i,
  ir·n·i "I made" named as the alternative), as n ꜥ·f in sinuhe-06.
- **w60 nmiw** keeps its N35 as the complement of nm (sinuhe-02/03 coding); the dative n "to" is then not written apart.
  The N35 is stacked with T34 and G17, so it cannot be split off in any case.
- The packet's own re-divisions (reread.json) are followed as given: ḫws | n·i, irt·f with its classifiers, nꜥꜥ with Y3,
  pr | ir.

## House points applied
- **Forearms by sense.** D37 (rdi/di/dd): w7, 15, 46, 55, 71, 82, 113, 154, 161, 187. D36 as ꜥ or classifier: ꜥwy (w9),
  ꜥꜥb, ꜥt, ꜥḥ, ꜥntyw, ḫꜥs (both arms), nꜥꜥ, gs (classifier), šsp, ḫt, ṯtḥw (classifier), sẖr (classifier). qd·f (w95)
  has the forearm where d is expected; read as a classifier, reading unaffected (note says so).
- **D35 N35 = n** (negation) at w115, w189, pending the owner's ruling.
- **S29** called "the folded cloth" throughout.
- **Spelling-only signs** keep tr, out of `reading`: the w of ḫꜥs (w121), the w of ḫt "carve" (w142), the second reed of
  mni (w204, tr i, reading mni), the second O1 of pr-ḥḏ (taken as classifier).
- **Numbers are words.** w107 sp ḫmt (Z15B N:ḫmt, say "sep khemet"), w108 sp fdw (Z15C N:fdw, say "sep fedu"). No
  `num` / `numNote`: sinuhe-06.json (and every published Sinuhe part) carries none on its Egyptian numerals, and build.py
  has no way to emit word-level fields. If the owner wants them, they should be added to all the Sinuhe parts at once.
- **Restored (!)**, only the signs each footnote names: A1 of n·i (p. 24 fn 1); S29 V4 G1 of swꜣ (fn 3); A1 of rdi·i
  (fn 4); N35 D36 D36 of nꜥꜥ (p. 25 fn 3); both signs of imy-r, plate OC (fn 4); V7 N35 D46 M17 M17 X1 of šndyt·f (fn 6);
  G43 Z4 of pḥwy·fy (fn 8). **Not marked:** ḥswt (fn 7): the packet flags the word restored, but the footnote does not say
  which signs Maspero added, so none is marked and the note says so. Please rule.
- **Misprint rule.** Not applied: every doubtful spelling here gives possible Egyptian or more than one reading.
- **Names / renderings.** msw nswt, ꜥ-ẖnwty "the inner chamber", rwty wrty "the Great Double Gate", ḫꜣst "foreign land"
  (here "the desert" in `i`, the note gives the house rendering), nmiw-šꜥ "sand-travellers", smr "companion", imy-r
  "overseer", ḏꜥm "electrum", mni "moor / the day of mooring". Quotations in single quotes.

## Footnotes and UNSURE items named in the brief
- p. 24 l. 4 the seal-on-cord sign (w26): read sḏꜣwt "valuables" after Maspero; ḫtmt named as the alternative.
- p. 25 l. 2 fn 2 (w136, R7 X1 G4 A1 Z2): read as the same word as w26, sḏꜣwtyw "sealers (?)"; Maspero's doubt quoted.
- fn 3 Y3 without phonetic signs (w138): nꜥꜥ "draw (?)", N35 D36 D36 restored.
- fn 5 the repeated ḥr: noted in unit "ẖrtyw-nṯr ḥr ḫt".
- fn 6 the kilt: šndyt·f, six signs restored.
- the lion group p. 24 l. 11 (w92): read brwt as coded, sense from qd (?).
- sꜥḫꜣr / sẖr p. 25 l. 6 (w179): read as printed, sẖr, lemma sḫkr, no k (?).
- pr | ir split p. 25 l. 4: kept as two words.
- N37 approx p. 25 l. 5 (w170): treated as a classifier; O39 named.
- p. 25 l. 1 fn 1 (Erman's collation) and p. 24 fn 2 (Vogelsang's collation): notes only.
- Maspero's citation slips (Glossaire ḥarou "p. 24 l. 1", tâou "p. 25 l. 3", mai "p. 25 l. 5") are not repeated in the
  notes; the notes cite the lines as the packet counts them.

## Least certain readings (ranked)
1. **w143–w160, the workmen and the house** (ḥrt, ḏꜣt tꜣ r sḫꜥw nb, dd·i r rwd, pr ir ẖrt·f im). The parse is a best
   guess; dd·i "which I gave" vs a passive participle; pr as the tomb chapel. Please look hardest here.
2. **w164–w171, the garden of the necropolis**: ir n·i (passive) vs ir·n·i; š ḥrt "garden of the necropolis"; m ḫntt dmi
   "in front of the town" against Maspero's khounouît "woodland".
3. **w51 ḏꜣꜥ·kwi "I was shaved (?)"**: the bird (G41 approx) is read ḏꜣ only from Maspero's zâou; no known verb.
4. **w92 brwt "builders (?)"** (Maspero's own fn 5 doubt; the lion does not give his bâ-).
5. **w130–w136, ṯtḥw "surveyors (?)", ḥm·f as a genitive after it, and sḏꜣwtyw "sealers (?)"** for the incense-cup group.
Also doubtful: w42 ibꜣ "servant (?)" (F34 G1 A1; no such word otherwise known here); w23 ꜥẖmw nw pt "images of heaven";
w32 sšr "linen" for V33 (Maspero shasou); w62 sd·kwi "I was clothed"; w10 šm·n with one n; w38 mrt·f with t after a
plural; w4 ꜥ-ẖnwty with a reed for ty.

## Lemma choices to check (new to known-lemmas.json: 29)
sqbbwy, ꜥḫm (read ꜥẖmw as printed), sḏꜣwt, pr-ḥḏ, sšr, ꜥntyw, ibꜣ, ḏꜣꜥ, ꜥꜥb, šnw (hair; not šni), sbwt, sd, ḥnkyt, šꜥy
(Ani's key for "sand"), mrḥt, wrḥ, brwt, srwḏ, mꜣwt, šꜣbw, ṯtḥw, nꜥꜥ, ẖrty-nṯr, kꜣwty, ḥrt, sḫꜥw, ꜣḥt, šnḏyt, šwꜣ.
Existing keys with a new sense given as a morph gloss: gs "anoint", ḫt "carve", mr "pyramid", ꜥt "room", twt "statue", tpy (tpt "finest oil"), ꜣb (w119 ꜣbw "pause", from ꜣb "stop", a second word beside ꜣb "rush at"; not keyed ꜣbw, which is Elephantine), ḫr "from", in "it is … who", sꜣṯw "site", ẖrt "furnishings", sḫkr (read sẖr).
