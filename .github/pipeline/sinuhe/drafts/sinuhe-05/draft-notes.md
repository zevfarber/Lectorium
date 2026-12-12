# sinuhe-05, half 1 (packet w0–w249, Maspero p. 16 l. 2 – p. 18 l. 2): drafter's notes for the reviewer

Output: `scripts/words-1.spec` and `scripts/units_text_1.py` (TITLE, PART, ABOUT for the whole part).
`HALF=1 python3 build.py` writes `units-half1.json`: 35 units, 250 words, 872 signs.
`HALF=1 UNITS=units-half1.json python3 selfcheck.py` reports:
- self-check errors: none;
- validator: one error, the expected one (the other half's signs are missing from sign 872 on);
- no multi-sense lemma is left without a morph gloss.

`build.py` and `selfcheck.py` were not edited.

## Part name, title and ABOUT
- PART: "The end of the decree and Sinuhe's answer (Maspero pp. 16–20)".
- TITLE: "The Story of Sinuhe — The end of the decree and Sinuhe's answer".
- ABOUT: written from the packet's French through w507. It covers the burial the decree promises, the reading of the
  decree, the letter (gods, the flight not planned, "like a dream"), and the day in Iaa handing over goods to the
  children. The second drafter should check that ABOUT matches their reading of p. 19 (the flight "like a dream", the
  king's pleasure).

The packet header says "pp. 15–19", but its own source line says pp. 16–20. I used pp. 16–20.

## Units
The units are cut by sense: no verse-points are printed. `p: true` is set on:
- the first unit (the decree goes on from sinuhe-04's smrw);
- the narrative (spr·n wḏ pn, p. 16 l. 12);
- Sinuhe's words to himself (irt nn mi m, p. 17 l. 2);
- the heading of the reply letter (mitt n smi, p. 17 l. 5).

The decree ends at iwt·k (w94). Sinuhe's speech ends at m ẖnw (w151). The letter runs from w163 into the second half.
The list of gods (w187–w224) is the subject of di·sn (w225), and the unit notes say so.

## Joins and splits
- w85+w86 → ḏr·k. The Glossaire reads one word, zârou-k, with the cord as its uncertain classifier (packet UNSURE).
- w88 split → nꜣ (N35 G1) + ꜣw (F40 G43 Z1). The q cut is clean ("0:1" | "2:3-4").
  - Maspero's single word nâîou "largesse (?)" gives no sense.
  - Read as "iw nꜣ ꜣw ḥwt tꜣ", "this tramping of the earth has gone on long" (?).
  - Please check: this is the boldest division in the half.
- w76 is kept as one word, "bs tw" (verb + dependent pronoun). The q stacks W15 with X1 ("2:3"), so the group cannot
  be cut between them.

## House points applied
- **Forearm of rdi / di coded D37 by sense.** Applied at w39, 79, 105, 111, 146, 225 and 234, and said in each note.
- **Spelling-only w / extra signs.** These keep their tr, are left out of the reading, and are named in the note:
  - the w of wḏ (w96, w156);
  - the second w of smsw (w200);
  - the second ꜣ of bꜣḥwt (w6) and the ꜣ of wnḥt (w21);
  - the two reeds of šnbt (w115);
  - the extra reed of inmw (w81).

  The ꜥ that this print writes with ḥm follows sinuhe-01/03: it is coded P:ꜥ and not read, in ḥm (w135) and nḥm (w139).
- **Numbers are words.** w197 psḏt·f: N9 is coded P:psḏ, the nine strokes Z15H are coded N:psḏ, and `say` is
  "pesedjetef". There is no figure anywhere.
- **Names.**
  - sꜣ-nht "Sinuhe", mnṯw "Montu", ḫꜣst / ḫꜣswt "foreign land(s)", ẖnw "the Residence": as before.
  - New gods and places: Amun, Sobek-Ra, Hathor, Atum, Sopdu, Neferbau, Semsu, Horus the Easterner, Min, Wereret, Punt,
    Nut, Haroeris-Ra, Ta-meri (rendered "Egypt"), the Great Green (wꜣḏ-wr), Thebes (wꜣst, said Waset as in Ani).
  - `say` for ḥr-wr-rꜥ is "Horwer-Ra" (coined; please check).
- **Restored signs.** Each is marked with ! on the sign(s) the footnote names:
  - V28 of bꜣḥwt (w6, n. 2);
  - i n r of inr (w65, n. 4);
  - im (w128, n. 2);
  - the Z3 strokes of nbw (w220, n. 3);
  - N35A of wꜣḏ-wr (w224, n. 4);
  - f n d of fnd·k (w229, n. 4);
  - Y2 and the first Z2 of ꜣwt-ꜥ·sn (w233, n. 4).

  F39 of imꜣḫt (n. 3) is Maspero's reading of signs that are present, so it is not marked. The double n of w105 / w116
  (n. 1) is a variant only.
- **Packet UNSURE items.** Each is dealt with in its note:
  - M26 in qâmâou: read šmꜥw "musicians", by the sign.
  - The zârou-k split: joined, as above.
  - D36 N35 on p. 17 l. 3 (w126): read n "for", with the arm not read (?). The note gives ꜥn "again" as the
    alternative and says why it is refused.
- **Misprint rule.** Not applied: no sign group gives impossible Egyptian. Where the print's letter differs from the
  usual spelling, the reading follows the print and the lemma keeps the dictionary form. The cases:
  - ṯni / tni (w4);
  - sft / sfṯ (w20);
  - sfꜣ·tw / sfṯ (w58);
  - ḫsbd / ḫsbḏ (w36);
  - ḫꜥs·t / ḫws (w63);
  - sꜣṯw printed with t (w110);
  - thꜣ·n / th (w129);
  - tm / itm (w195).

## Least certain readings (all marked (?) in l / i / n)
1. **w87–w94: iw nꜣ ꜣw ḥwt tꜣ / mḥꜥ ḥr ḫꜣwt iwt·k.** The w88 split (above) is uncertain. The first sign of w91 (coded
   V12, a figure-eight loop) is read mḥ after Maspero's maḥaâou, and mḥꜥ is not a word I can confirm. iwt·k is read as an
   exhortation, "come!". The end of the decree is the weakest stretch of the half.
2. **w85+86 ḏr·k "your wrapping (?)".** This is Maspero's zârou (?); the verb is otherwise unknown. ir·tw ḏr·k is taken as
   a clause of time.
3. **w50 nwyw "mourners (?)" and w209 nwy.** The unknown outline sign (coded O40) is read as a cursive w in both (?). In
   nwy it stands before the pot nw.
4. **w41 msgt "sledge (?)".** Maspero has a tree ("sapin (?), cyprès (?)"). The sense comes from the oxen that draw it,
   and the forearm-like sign is taken as a classifier.
5. **w21 wnḥt "wrappings".** w + G21 (nḥ) + ꜣ + t + cloth is read as the word for clothing usually spelt wnḫ. Maspero
   has ouîtou "bandelettes", which gives the sense. The lemma key is wnḫw.

Also uncertain, and noted in the units:
- w207 ḏꜣḏꜣt: the pot nw and the shaft (coded O29) are not read.
- w236 nḥḥ: the bird is coded G1 but read nḥ, by the word (the last part had G21). Its tr is "nḥ"; please check this
  against the house practice on tr.
- w62 wḏw "stelae": by the coded sign O26; Maspero reads anouou, i.e. iwnw "pillars".
- w63 ḫꜥs·t: the stative t is used of a plural.
- w16 wḏꜥ·tw: "set apart". Maspero has "tu es pesé".
- w7–w15: sḫꜣ n·k / sbi n·k are taken as imperatives with a dative. Maspero has sḏm·n·f; the n·k groups stand apart,
  unlike šꜣꜥ·n·k / fḫ·n·k.
- w103 šd: "read out". Maspero has "délivré, remis".
- w113 sš: "spread open". "Pass over" is also possible.
- w147 irt·i after rdit: the t is unexplained.
- w167 rḫt: an infinitive with t.
- w204 imḥt: the place name.
- w222 iww: M4 is read as i.
- w242 wḥm: a passive sense without tw.

## Lemma choices for the glosser
- **New keys, not in known-lemmas.json** (selfcheck lists 56). Several exist in the Ani glossaries with another sense; the
  morph gloss gives this part's sense, and the glosser should add the second word:
  - is "indeed" (Ani: tomb · indeed);
  - tni "grow old" (Ani: Thinis);
  - bꜣḥ "virility" (Ani: presence);
  - bs "inter" (Ani: flame);
  - šmꜥ "musician" (Ani: Upper Egypt);
  - imn "Amun" (Ani: hide);
  - wꜣs "dominion" (Ani: sceptre);
  - wrrt "Wereret" (Ani: crown);
  - imḥt (Ani: region of the world below);
  - ḥr-wr (Ani: an assessor god);
  - ꜥbꜣ "offering-stone" (Ani: pass through);
  - ẖꜣt with the M12 spelling;
  - ḥtp "offering";
  - tpy "who is over".
- **Known keys given a new sense by morph gloss:**
  - wi "mummy-case" (second word);
  - sr "ram" (third word);
  - ḏr "wrap (?)" (second word);
  - wḏ "stela" (second word);
  - kꜣ "ox";
  - šni "encircle" (second word);
  - sfṯ: used for both the oil (w20) and "slaughter" (w58), two words of the same spelling;
  - ḥr: Horus, at w193, w201, w211;
  - iw "island";
  - rꜣ "door".
- **Keys that are possibly new words:** msgt, nwyw, mḥꜥ, ḏrḏry, m-ꜥ (compound preposition), nꜣ (the Ani entry is
  "these, those"), nhm.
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
