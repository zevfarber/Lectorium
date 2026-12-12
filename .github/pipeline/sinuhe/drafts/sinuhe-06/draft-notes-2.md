# sinuhe-06, half 2 (packet w184–w403, Maspero p. 21 l. 11 – p. 24 l. 1): drafter's notes for the reviewer

Output: `scripts/words-2.spec` and `scripts/units_text_2.py` (UNITS only).
`HALF=2 python3 build.py` writes `units-half2.json`: 42 units, 219 words, 779 signs.
`HALF=2 UNITS=units-half2.json python3 selfcheck.py` reports:
- self-check errors: none;
- validator: three errors, all expected for a lone half 2 (no titleEn, no part, and the signs start at w184
  instead of w0);
- no multi-sense lemma is left without a morph gloss.

`build.py` and `selfcheck.py` were not edited.

## The split at w183/w184
Half 1 ends with hd im·k tni "old age has attacked you", and half 2 begins with its pair, pḥ·n·k iꜣwt "you have
reached old age". The two clauses make a couplet, and the split runs through it. As the brief asks, the split is kept:
unit 1 of half 2 is pḥ·n·k iꜣwt alone, with `p` false (the king's speech goes on). Its note names the first line of
the pair. The reviewer may want to merge the two units once both halves are in.

## Units and `p`
The units are cut by sense, since no verse-points are printed. Two couplets are kept as single units with "\n":
- ir·n·f wꜥrt … / rwi·n·f tꜣ … (w360–w367);
- n ṯꜣyt ḥr … / n snḏ irt … (w368–w379).

`p: true` is set on these units:
- Sinuhe's narrative, snḏ·n·i (w202);
- Sinuhe's answer, ptr ḏdt (w210);
- rdi·in stꜣ·tw msw nswt (w242);
- the king to the queen (w245);
- the queen's cry (w258);
- the children's words (w266);
- the king's reply (w276);
- ist rf in·n·sn, the menits and sistra (w282);
- the song, ꜥwy·ky (w294);
- the king's order (w380).

## Joins and splits
- **287+288 → sššt·sn.** The packet's UNSURE group D36 S29 N35 Z2 has no owl before the arm, so it cannot be
  m-ꜥ·sn. I joined it to sššt, as the Glossaire does ("sashashouitou-sounou"). The arm is taken as a classifier that
  is not read (D), and S29 N35 Z2 is taken as ·sn.
  - The alternative is ꜥ·sn "their hands", with m unwritten.
  - Please check: this is the weakest join in the half.
- **328 split → m (G17) + pwt (Q3 G43 X1 G37).** The q cuts cleanly ("0" | "1-2-3:4").
  - The packet joined the owl to the word, after the Glossaire's mâpouît.
  - But sḥr X m Y "keep X far from Y" needs the preposition. With the owl inside the word, the clause cannot be
    parsed.
- **396+397 → wḏꜣ·tn.** The suffix ·tn was printed as a group of its own. It is joined to its verb, as every other
  suffix is.
- **w384 n ꜥ·f is kept as one word.** The q stacks D35 over D36 ("0:1"), so the group cannot be cut. This follows
  the precedent of bs tw in sinuhe-05.

## House points applied
- **Forearm D37 coded by sense:**
  - rdi·in (w242);
  - di (w303);
  - di·tw (w322);
  - rdi·tw·f (w392).

  Each note says so.
- **D35 N35 read n** (negation) throughout (w186, 190, 217, 374, 382). D35 alone is also read n (w198, 269, 368).
  - At w190 and w382 the sense is future ("shall not"), as in sinuhe-05's n sḏm·f "he will not …". The notes say
    so, and the owner's nn/n ruling may touch these.
- **Spelling-only signs.** These keep their tr and are left out of the reading:
  - the second G1 of šꜣt (w232);
  - the two arms of mm (w390), as ḥm's ꜥ in sinuhe-01/03;
  - the arm of sššt·sn, which is coded D rather than P:ꜥ. Please check which treatment the house prefers.
- **Numbers are words.** sp sn (w194–196): O50 is L:sp and Z4 is N:sn, with say "sep sen". This is Ani's shape. No
  `num` / `numNote` fields are used, because the published Sinuhe parts have none (psḏt in sinuhe-05 has none
  either). There are no "s 4" groups in this half: both are in half 1.
- **sp sn rendered "(Twice.)"**, as in the house rule. The note also gives Maspero's "a second time".
- **Restored signs (!).** Only the signs each footnote names are marked:
  - the final I9 of ḫsf·f (p. 22 fn 1);
  - G43 D36 D21 X1 of wꜥrt (fn 2: the packet header lists these four, although the footnote text also says "leg, t
    and strokes");
  - S29 X1 F51 G1 of stꜣ·tw (fn 3);
  - S29 of sṯtyw (fn 4);
  - D36 G1 of ꜥꜣ (fn 5);
  - O34 N37 N37 of sšš·sn (fn 6);
  - the second Z4 of ꜥwy·ky (fn 7);
  - I12 of sbꜣw (p. 23 fn 1);
  - S29 of smꜣ (fn 2);
  - D21 D36 of rꜥ (fn 4);
  - A21 and A1 of sꜣ-mḥy (fn 6, "the classifier": I marked both figures; please check whether only one is meant);
  - the N35 at w377 (fn 7).

  Not marked:
  - fn 3 (p. 23), the twꜣw/mpwt group, is a collation note only;
  - fn 5 (p. 23), tn, is Maspero's emendation (PB has the 2nd pl. pronoun). It is read as printed, and the note says
    so;
  - fn 8 is a collation note.
- **Misprint rule.** Not applied anywhere. In the cases below the print gives possible Egyptian, so it is kept and
  read as printed:
  - ḫꜣt·k (w189) and ẖkryt (w299, F32 for ḫ);
  - fnd·k (d for ḏ).
- **Names and renderings.**
  - sꜣ-nht "Sinuhe".
  - ꜥꜣm and sṯtyw are both "Asiatic(s)", as in earlier parts.
  - tꜣ-mri is "Egypt".
  - ḥmt nswt is kept as two words (nswt first by honour), as in sinuhe-01.
  - msw nswt is spelt as in sinuhe-05 ("msw nswt", say "mesu nesut").
  - ḥryt is read with its t unwritten, as in sinuhe-04/05.
  - nbt-r-ḏr uses sinuhe-04's three-lemma split.
  - stꜣ follows sinuhe-05's key and coding (not sṯꜣ).
- **New name: sꜣ-mḥy (w355).** It is rendered "Simehi" and said "Simehi" (coined on the pattern Sinuhe/Si-; please
  check). The print has no t, so the reading is sꜣ-mḥy.
- **Aa28 in ꜥ-ẖnwty (w399).** The packet recoded the slim upright as Aa28, but the word needs ty (U33, as sinuhe-01/04
  code it). I gave it tr "ty", and the note says so. Half 1 has the same word at p. 21 l. 3; the two halves should
  agree.
- **The packet's UNSURE items named in the brief:**
  - p. 22 l. 11, D36 S29 N35 Z2: see Joins.
  - p. 22 l. 8, "lecture incertaine" (w264): read mḏyt by the code V20 (?), sense "outcry" from Maspero and the
    classifier.
  - p. 23 l. 5, tn: read as printed, and the emendation is named.
  - p. 23 l. 6, mꜣtnw: the type shows mꜥṯn, so it is read mꜥṯn (sinuhe-02's key).
  - p. 24 l. 1: the type's ·f is kept, and the Glossaire's ·i is named in the note.
- **Sign S18** (w285, the menit counterpoise) is listed in the packet as not yet in signs-egyptian.json. I did not run
  signs.py add, because that is a shared file. The validator raised nothing for it here, but the orchestrator should
  add S18 (and U24, half 1) before the final build.

## Least certain readings (ranked)
1. **w282–w290, the menits and sistra.**
   - The join sššt·sn takes D36 as a classifier.
   - m-ꜥ·s "with it" may refer to the set the children carry.
   - mꜥs·in·sn "presented" rests wholly on Maspero's maâsi. The bolt-on-legs ligature has no b, so it is not sbi.
   - The whole stretch is uncertain.
2. **w194–w196, m irt·k sp sn.** It is read as the negative imperative "do not act so! (twice)". But the t and the ·k
   do not suit the negatival complement. Maspero's "when you do it a second time" (m + infinitive + sp snw) is the
   alternative, and the note gives both.
3. **w312–w321, the crowns.** šmꜥs and mḥs as the two crowns rest on Maspero. smꜣ is read by the coded sign F36,
   against Maspero's sꜣw "satiety", and twt "assembled" is a guess from the classifier.
4. **w262–w265, mḏyt.** The word is unread in Maspero; I read it by the code V20 (mḏ).
5. **w326–w328, sḥr·n·k twꜣw m pwt.** The split is my own, and pwt "harm" is a guess from the bad-bird classifier.

Also uncertain, and marked (?):
- gr as an exclamation (w197);
- dm·tw with tw written t (w200);
- n ḫsf·f "at his rebuff" (w203–w204);
- n irt·i read as a relative form (w218);
- ntk ꜥnḫ / irt ḥm·k m mrt·f (w236–w241);
- qmꜣ "creature" with an extra m (w255);
- ity written with two crocodiles (w274);
- wꜣḥ as an imperative (w298);
- wꜣḏyt from M13 alone (w323);
- hy for hꜣy (w334);
- nḫt ꜥb·k sfḫ šsr·k (w338–w341);
- itmw "lack of breath" (w346);
- ḫnt "gift" (w349);
- ṯꜣyt "paleness" (w369);
- n ꜥ·f "cry out" (w384);
- dwꜣt "adoration" (w400);
- r irt ꜥḥꜥw·f "to provide his riches" (w401–w403).

## Lemma choices for the glosser
- **New keys, not in known-lemmas.json** (selfcheck lists 29). Several already exist in Ani and should take Ani's
  entry, with this part's sense added:
  - iꜣwt (Ani: office · old age);
  - sḫpr;
  - m-bꜣḥ;
  - qmꜣ;
  - mꜣꜥt;
  - ḫkr (here ẖkryt);
  - sbꜣ (second word, star);
  - wꜣḏyt;
  - hꜣy (written hy here);
  - ·n;
  - ·tn;
  - dgi;
  - dwꜣ (here dwꜣt "adoration (?)"; not Ani's Duat);
  - ḫnt (Ani's ḫnt is a different word, "dwelling (?)"; this is "gift (?)", Maspero khounouîtou, so it may need its
    own key).
- **Genuinely new:** šrr, dm, mḏyt (?), mnit, sššt, mꜥs (?), nbwt, šmꜥs (?), mḥs (?), pwt (?), šsr, itmw, sꜣ-mḥy,
  ṯꜣyt (?), mm.
- **Known keys given a new sense by morph gloss:**
  - m "do not!" (the negative imperative);
  - in "by" (agent);
  - ꜥ "cry out (?)" (verb, w384);
  - sfḫ "loosen" (second word beside "seven");
  - twt "be assembled" (verb, beside "likeness");
  - snḏ "fearful man" (w209);
  - wšb "answer" (noun);
  - wr "very" (wrt as adverb);
  - smꜣ "united" (stative);
  - ꜥḥꜥw "wealth" (the second word, as in sinuhe-04).
