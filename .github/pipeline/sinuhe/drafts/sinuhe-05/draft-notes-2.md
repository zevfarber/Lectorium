# sinuhe-05, half 2 (packet w250–w507, Maspero p. 18 l. 2 – p. 20 l. 3): drafter's notes for the reviewer

Output: `scripts/words-2.spec` and `scripts/units_text_2.py` (UNITS only). `HALF=2 build.py` writes `units-half2.json`:
30 units, 260 words, 838 signs. `HALF=2 selfcheck.py`: SELF-CHECK ERRORS none; the signs match the packet for w250–w507.
The validator's three errors are the expected ones (missing titleEn / part, which half 1 supplies; the other half's
signs missing). No warnings. No multi-sense lemma is left without a morph gloss. build.py and selfcheck.py not edited.

Units are cut by sense (no verse-points printed). `p: true` on: w250 (the body of Sinuhe's letter after the wishes),
w301 (Your Majesty is Horus; the request for witnesses follows), w310 (the request), w340 (the account of the flight),
w373 (no one pursued him), w404 (he was not proud), w449 (he will settle his affairs), w490 (the narrative resumes after
the letter). The letter is taken to end at ꜥnḫ·f ḏt (w489).

## Joins and splits
- w348 split → n + s: n s(y) m ib·i, the negation with the dependent pronoun as subject (q cut clean: 0:1 | 2).
- w352 split → qmd·i + s: the last s is the dependent pronoun, object (q cut clean).
- w388+w389 → wpw-ḥr "except" (Maspero prints ouâpou and ḥar apart).
- w423 and w426 split → mk + wi: the seated man is the dependent pronoun wi written alone (L:wi, as sinuhe-04 w152).
- w471+w472 → ꜥnḫ·tw (Maspero prints the tw apart as "flexion du passif").
- Not done, for the reviewer: the D54 printed after tn (w460) belongs by sense to iwt (w461), as the packet and
  Maspero's Glossaire say. build.py cannot both split w460 and join its piece to w461 ("460[2:3]+461" is not a key it
  parses), so the legs stay in tn as a det, and the notes on both units say so. A reviewer editing units.json by hand
  may move the glyph.

## House points applied
- Forearm read di by sense: w296 di·tw is D37 in the packet (Glossaire dâdâî; note says so). The other arms read
  di/d by sense are coded D36 (approx) in the packet and were left as coded: w313 rdit, w414 di·n, w476 dd·k (two arms),
  w490 rdi·tw. The notes say "printed like ꜥ, read di (d) by sense".
- Spelling-only w/i/ꜥ kept in tr, out of `reading`: wḏ (w310, w), ḫꜣt (w370, w); the arm in mki / qdm / mk
  (P:ꜥ, as sinuhe-04's mk and qdm); i in swr·tw·f (w442) and ḫnm·tw·f (w447); the second w in rwd·i (w355).
- ṯnw "Tjenu (?)" at w335 (no r written), roles as sinuhe-04. nfw (not ṯꜣw) at w444, w474. Qedem (w317) as sinuhe-04.
- w378–w387 repeat Sinuhe's words to Amunenshi (sinuhe-02 unit 28); reading, roles and the English are kept the same.
- Restored (!): im w345 (fn 6), ·i of ist·i w357 (fn 1), last A1 of wḥmw w387 (fn 3), r and ꜥ of rꜥ w478 (fn 6).
  Variant-only notes cited: fn 1 p. 18 l. 3 (rḫyt), fn 2 (dashed Z3 of nbw), fn 3 (iw·s), fn 4 (ṯsmw), fn 5 (wꜥrt sg.),
  fn 2 p. 19 (ḫꜣt in PR form), fn 4 (nftft), fn 5 (t of nbt), fn 1 p. 20 (doubled wḥwyt·i).
- Misprint rule applied once: w288 is printed I10 D46 I9 (ḏd·f); no speech follows and Maspero reads zasou-f, so it is
  read ḏs·f "himself"; the glyph keeps D46 with tr d, and the note says "a misprint for the bolt s". Please check that
  the hand here is not simply this type's form of the bolt.
- No numerals in this half.

## Least certain readings (ranked; all marked (?) in l / i / n)
1. w454 ḏꜣtyw·i "my dependants (?)": a bird with raised wings (coded G41) + t + people classifiers. The reading follows
   Maspero's zaâtiou (?) "compagnons, hommes-liges"; the value ḏꜣ for G41 is his, not the sign's. The final A1 is read ·i.
2. w289–w300 iw bꜣk im m nḏ rꜣ ḥr·f di·tw n·i ẖr sḫr·f im: each word is read, the sense is a guess. The arm before
   nḏ (w293) and the small pot W24 in it are not read; im (w300) is attached to this clause as "there".
3. w355 rwd·i: E23 G43 G43 D46 D54 A1. Maspero's aoudou "s'écarter de" does not fit the lion; read rwd, a verb of
   going away akin to rwi (new lemma rwd). w352 qmd "devise (?)" against Maspero's "s'affliger".
4. w328 tnw "each one (?)" (V13 for t) and w327 mtrw "witnesses / of good report"; w325–w332 as a whole.
   w333–w334 n ꜥꜣ (ꜥꜣ with A2, no Maspero entry): "Tjenu is no great thing to you (?)" or "does not boast (?)".
5. w314 in·tw·f: the ·f has no antecedent; taken as pointing forward to the three named men.
6. w257 šd: the packet's I1 K1 D36 give no šd; read as Maspero's šd group (waterskin, d, arm), participle "who
   rescues (?)" (infinitive also possible).
7. w461–w470 iwt pw irt r bꜣk im: "what is done for the servant is a homecoming (?)" (A pw B with irt a passive
   participle); Maspero's paraphrase "puisqu'on est venu" differs.
8. Foreign names read by their signs: ḫnty-ꜣiꜥwš "Khenti-aiaush" (w318), ḫnt-kꜣšw "Khent-kashu" (w320; Maspero has w
   before š), mnws "Menus", mki "Meki", fnḫw "Fenkhu". The reviewer may prefer Maspero's order for the place.
9. w361 rswt: the first sign (coded Y1, approx) is taken as the rs sign. w365 idḥy: the classifier coded Q7 is odd.
10. w372 tꜣ-ḫnty "the Southern Land" (Maspero ta-Khonti, Nubia); w370 ḫꜣt "marsh" (new lemma).
11. w423–w429 mk wi … mk wi … read as "whether … or" (?). w502 m-sꜣ "over, in charge of (?)". w409 gr taken as
    enclitic closing the n ink is sentence. w410–w413 snḏ s rḫ tꜣ "a man who knows his land is afraid (?)".
12. w394 htht "run" (O4 = h; Maspero writes ḥ); w376 sḫs "run" (no Maspero entry); w390 nftft "quiver (?)".

## Lemma choices to check
New to known-lemmas.json (34). Taken from the Ani glossary where it has the key: šd, rḫyt, ḏs, tnw (Ani "where?";
here gloss "number; each"), ḫrp (Ani noun; gloss verb), is (Ani's second word, the particle), qꜣ, ntk, ḥbs, wbn, itrw,
swri, ḫnm (Ani "smell"), ḥwt-ḥr, wꜣst, m-ꜥ. Wholly new: sšsꜣ (causative of šsꜣ, "make wise"), mki, ḫnty-ꜣiꜥwš,
ḫnt-kꜣšw, mnws, fnḫw, qmd (?), rwd (?), rswt "dream", idḥy "Delta-man", ꜣbw "Elephantine", ḫꜣt "marsh", tꜣ-ḫnty,
sḫs "run", wpw-ḥr "except", htht "run (?)", swḏ "hand over, bequeath", ḏꜣtyw (?).
Known lemmas used in a new sense or spelling, each with a morph gloss (for `__broaden__`):
- siꜣ as a noun "perception" (w261);
- mitt written mitw "likeness, equal" (w283);
- st written ist (M40) "place" (w357, w428, w459);
- ist written is (w340);
- sšmw written sšm "manner" (w360);
- bꜣk as the verb "work, serve" (w287);
- nḏ "consult" with rꜣ (w293);
- ꜥꜣ as a verb with A2 "be great / boast (?)" (w334);
- ḫmt "plan", passive (w347);
- imntt written imnt (w259);
- mrwt "wish" (w470);
- m-sꜣ "over, in charge of" (w502);
- špss as the adjective "august" (w483);
- iwi written wt (w461).

## Not done
- Signs: F5 (w286) is in the packet's list of signs to add with signs.py (outside this folder); the self-check treats
  it as known.
