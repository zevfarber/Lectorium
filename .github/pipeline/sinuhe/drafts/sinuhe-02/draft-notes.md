# sinuhe-02 draft: points for the reviewer

59 units, 401 words (402 established groups: one lost sign, one split, one join), 1434 signs. Signs, q, approx and `ln`
are copied from packet.md by script (scripts/build.py); the self-check passes against packet and established file, and
hooks.assemble + r3lib.common_checks + hooks.validate report 0 errors, 0 warnings with a stub glossary (and the 5 new
signs D34 E29 F25 O11 Z8 treated as known: they still have to be added with signs.py before the build). gloss.json is
not written yet. 147 of the 221 lemmas are not in known-lemmas.json; where a lemma exists in the Ani glossary its
spelling is reused (inb, ḥqꜣ, ḫsf, šsp, ksi, mꜣꜣ, ḫni, km-wr, siꜣ, mtr, rmṯ, nty, išst, wḏꜣ, swt, ḫm, iṯi, iwꜥt, itf, snnw,
ky, ẖr, iqr, wḏ, pri, hꜣi, ntf, smi, ḫpš, twt, ꜥb, iꜥi, wpt, pḏ, nmtt, sk, pḥwy, ꜣt, ḥꜣ, wdi, rš, rwi, bꜣw, ꜥḥꜣ, niwt, mrwt, …).

## Joined / split
- w33 (U1 D4 G1 G1 G43 A1, p. 5 l. 4) is split into mꜣꜣ + wi: the verb and its object pronoun before the noun subject
  wršyw. q "0:1-2-3-4-5" cut to "0:1-2-3" and "0-1". (Maspero n. 4: the G43 A1 is not in PB.)
- w308 + w309 (ṯs + N35, p. 8 l. 2) are joined as ṯs·n, read with the negation before them as n sḏm·n·f "his enemies
  cannot marshal (?)". q re-indexed "0:1-2-3-4-5". Maspero takes the N35 as the genitive "de".
- Not split: w329 dd·n·f (D37 D37 N35 I9): Maspero reads n dd·n·f sꜣ "he does not turn his back" (parallel to n rdi·n·f
  sꜣ·f on l. 5) and is followed; the note gives the alternative nn pḥwy n dd n·f sꜣ.
- Not split: rꜣ-pḏtyw (w299, w360) and rꜣ-ḏꜣw (w301) are kept as Maspero's collectives (rꜣ + noun), morph rꜣ [0,1] with a
  gloss + pḏtyw / ḏꜣw; the r could be the preposition "against" (but ḥꜣq "plunder" on l. 7 wants a direct object).
- nswt and bity (w156–157) stay two words, both with lemma nswt-bity. nmiw + šꜥ (w25–26) two words, one lemma nmiw-šꜥ.

## The lost sign (w8)
- One small sign after ḏw "mountain" (p. 5 l. 1), hatched in Maspero (n. 1). No word is made for it; unit 0 carries
  "gap" and "[…]" in l / i. hooks / r3 need nothing more (validation passes). gaps.json and QUESTIONS.md are outside
  this folder and were not touched: the publish step should add the gaps.json entry if the house wants one for a single
  damaged sign that loses no word.

## Uncertain readings (marked "(?)" in l / i, or said in the note)
- w3 iꜣkw "Iaku": second sign (A2 approx) given tr ꜣ only on Maspero's Iaoukou; no sign of that shape has the value.
- w5 Ḥryt "Herit", a goddess (Maspero Harouît).
- w55 ꜣs·n·s: the middle signs (S24 approx, X1, Z5 approx) are not read. w57 nḏꜣ·kwi "gasping (?)" (Maspero 'râler').
- w59 ḫm·w "parched (?)" (P5 classifier; Maspero 'brûler, se dessécher'). Lemma ḫm with a gloss: it collides with ḫm
  "not know" (w228, w383) — the glossary needs two words under ḫm.
- w70 nmi "low (of cattle) (?)" against Maspero's adjective "fort"; a second word beside nmi "travel".
- w78 mꜥṯn "chief (?)" (Maspero maâtonou, 'cheikh'). w80 pꜣ taken as the past auxiliary "who had once", not Maspero's
  demonstrative.
- w104 swnw "Sunu (?)" (T11 alone; Maspero Souânou(?)); w105 ḥs·n·i "went (?)".
- w118 ṯnw "Tjenu (?)": the print has no r. Maspero reads Tonou. The conventions name the land Rṯnw "Retenu"; I did not
  emend under 5b because the r is not a slip the sense forces. The `about` and l / i say Tjenu; the reviewer / owner
  should decide whether this is Retenu written without r (then reading rṯnw, say Retenu, and the house name).
- w114 the name: signs begin with the arm ꜥ, so ꜥmw-nnši (said Amunenshi), not the conventions' Imw-nnši.
- w156–165: no word marks the change of speaker; taken as Sinuhe's answer (the king has died), then "But I spoke in
  pretence (?)" (w166–169) introducing the misleading account. It could also be read as Amunenshi's question going on.
- w169 iwms "pretence (?)". w181 ꜣd·w "fled (?)". w184 tf: Maspero's slip for a pronoun ("it was not in my body", n. 2).
- w191 the A1 of wꜥrt read as ·i "my flight" (Maspero 'fuyard' may take it as the person classifier).
- w193 wfꜣ·i read as a passive "I was not spoken against (?)"; Maspero 'consentir'. w195 psg·n·f: ·f has no antecedent.
- w228 m ḫmt·f "without him" with Maspero's corrigé (ḫm). w241 r·i unclear ("for my part (?)").
- w245 nḥmn "surely (?)" with w and ꜥ written and not read.
- w297 mꜣꜣ·tw·f (only t of tw written) or the infinitive mꜣꜣt·f.
- w302 wꜥf ꜥb "bends the horn (?)"; w311–314 ḫsfw iꜥ-ḥr pw "drives back and punishes (?)": the order is not the usual
  one for an epithet with pw.
- w356 ꜣbt "to the attack (?)"; w349–350 ḥmsw ḥꜣ ib·f "no idleness about his heart (?)".
- w382–389: how ꜥḥꜣ·f ḫmt rn·f pḥwy n sꜣi·n·f n spyt hang together is not clear; Maspero takes ḫmt rn·f as "the one who
  does not know his name". sꜣi "spare" is Maspero's, with his own query.
- w391 iꜣm "graciousness (?)" (M1 approx; Maspero mirou 'pitié'; D21 not read).
- w361 G47 read ṯꜣi "take" (Maspero zââou; the packet's footnote list itself calls it ṯꜣ.f).

## Signs written but not read (tr kept, the note says so)
- G1 after X1 in iꜣbtt (w2), as in imntt of sinuhe-01. D36 after ḫr (w53), as in sinuhe-01's ḫr. D36 after the owl in
  ḥr-m (w147) and m "what" (w226) (perhaps the m-arm). X1 in ꜣs·n·s (w55) and ṯs·i (w64). W24 in qdm (w107). M17 in ḏd·n·f
  (w219, the PR clause). Second D36 in iwꜥt (w251). Spelling-only w (house rule): swt (w167), wḏ·f (w275), ṯs·n (w308:
  G43 and Z7), spyt (w389, Z7), nḥmn (w245, G43 and D36). M17 in bnrt (w394) and D21 in iꜣm (w391).
- Classifier roles given to signs with no clear value: Z9 before F25 in wḥm / wḥmw (Maspero's form of the wḥm sign is
  printed as a cross over the leg-bone; the cross gets no tr), Z8 before the ba-birds (w379), Z4 with the water sign in
  ꜥmw-nnši, W24 in qd (w132).
- w135: the print has mt-t + two strokes; read mtr (note opens "The print writes …; read mtr"). Z4 tr y kept.
- w90 irṯt: the second t stands for ṯ (tr t).
- w195: N35 restored by Maspero (n. 3) carries "restored": true.

## Lemma collisions (morph gloss set)
- With this work's known lemmas: sš (pass), ḥr (on / because of / face), tp (on top of), hrw, tr, ḥḏ, tꜣ, dmi (touch,
  reach), n (to / not), gs (half), ꜥḥꜥ (ꜥḥꜥ·n "then"; stand firm), rḫ (know), in, iw, ꜣḫt, ẖnw (Residence / inside),
  wr (the Great One), ḥry (upper), sꜣ (son / back), nn (demonstrative "this"), r (than), rf (irf), nmi (low), snḏ
  (fear, noun), mdw, ḥqꜣ (ruler).
- With Ani lemmas of another first sense: dpt (taste, Ani boat), mwt (death), mi (like, Ani "come!"), pꜣ (past
  auxiliary, Ani article), sk (wipe out), sḫr (plan, Ani overthrow), qd (character, Ani build), ḏrt (hand, Ani kite),
  ḫt (through), ḫpš (strong arm), wꜥrt (flight, Ani leg), nḫt (strong one), twt (equal), ṯs (raise / saying / marshal),
  sꜣq (gather), m (interrogative "what"), ḏw (mountain), wḏꜣ (proceed), wḏ (command, noun), ḫsf (participle).
- ḫm is used for two words (w59 "parched (?)", w228/w383 "not know"): the glossary needs both.

## Episode marks ("p": true on 5 units)
- p. 4 l. 5 the crossing to the east (first unit of the part); p. 5 l. 6 thirst and rescue (ḫr ibt); p. 6 l. 4 Retenu /
  Qedem (rdi·n wi ḫꜣst n ḫꜣst); p. 6 l. 8 Amunenshi's question and Sinuhe's account (ꜥḥꜥ·n ḏd·n·f n·i); p. 7 l. 7 the praise
  of the new king (ḏd·kwi … wšb·i n·f).

## Manuscript choices (all in the notes)
- PR/OC words: ptpt nmiw-šꜥ (p. 5 l. 3, n. 3, PB omits), ḥr for PB's r (p. 5 l. 6, n. 8, from OC), pn (p. 7 l. 1, n. 1,
  from PR), ꜥḥꜥ·n ḏd·n·f ḫft·i (p. 7 l. 5, n. 5, PB omits). Supplied by Maspero: wi of mꜣꜣ wi (n. 4), ·f of pfs·f (p. 6 n.
  3), N35 of psg·n·f (p. 7 n. 3, restored), ·i of sḏm·i (n. 4), ·s of ḥꜥw·s (p. 8 n. 8, from PR). OC ends at irṯt (p. 6 n. 4).
- The part ends at p. 8 l. 11 "mr sw niwt·f r ḥꜥw·s", in the middle of the praise.
