# sinuhe-04, half 1 (packet w0–w259, Maspero p. 12 l. 1 – p. 13 l. 13): drafter's notes for the reviewer

Output: `scripts/words-1.spec` and `scripts/units_text_1.py` (TITLE, PART, ABOUT for the whole part). The check
`HALF=1 python3 build.py` writes `units-half1.json`: 47 units, 258 words, 943 signs. A copy of `selfcheck.py` pointed at
the half (in the scratchpad, not in the repo) gives no self-check errors. The signs match the packet and the
established file for w0–w259. The validator's only error is the expected one: the other half's signs are missing.
No lemma whose known or Ani entry has several senses is left without a morph gloss. `build.py` was not edited.

Episode name, for the whole part: "The duel and the king's decree (Maspero pp. 12–16)". ABOUT was written from the
packet's French through w566. It names King Senwosret, not the throne name, so it does not commit the other half on
Kheperkare. It also says "Tjenu" and not "Retenu" (see below).

The units are cut by sense: no verse-points are printed in this stretch. `p: true` is set on:
- the first unit (Sinuhe's answer goes on);
- the night before the fight (p. 12 l. 7);
- the onlookers' words (p. 12 l. 13);
- the narrative after them (ꜥḥꜥ·n, p. 12 l. 13);
- the reflection on the god (ḫr irt nṯr, p. 13 l. 9).

The last part closed its quotation at wpwt·f. Unit 0 reopens it and says that the answer goes on. The answer ends at
mi wꜥ (p. 12 l. 7).

## Joins and splits
- w61+w62 → šꜣt·n·f: the relative form, whose n·f Maspero prints as its own group.
- w131+w132 → m-ḫt "after" (Maspero prints m and ḫt apart).
- w165+w166 → sḫr·n·i. A second N35 is printed after the verb's own n·i, as a group of its own (Maspero's "ne" of the
  past). It is kept inside the sḏm·n·f morph and is not read, as a doubled n (?). Please check.
- w152 split → ḥwt·f + wi. The seated man after ·f is the dependent pronoun wi, written with the man alone. It is coded
  log wi, as in ani-015-d. The q cut is clean (group 5 stands alone).

## House points applied
- Forearm of rdi / di coded D37 (as established) and read by sense at w73, 99, 135, 178, 188, 247. The notes say that
  the print shows it like the ꜥ arm. w204 ṯꜣ·n·i has a forearm with a loaf (D37, as established), taken as a classifier.
- ṯnw "Tjenu (?)" at w81: no r is written. ḫꜣst / ḫꜣswt "foreign land(s)" at w86 and w229.
- ꜥmw-nnši "Amunenshi" at w187, with sinuhe-02's roles glyph for glyph.
- Spelling-only w kept as phon w and left out of the reading: imi (w53), mr (w113), nmi (w177), rw (w251, second w),
  ꜥnḫw (w5, second w).
- No numerals in this half.
- PR stretches. p. 12 l. 11 (w92–w102) and p. 13 ll. 1–2 (w147–w152) are Maspero's intercalations from PR. He restored
  the lost signs himself and admitted the phrases only "after long hesitation". Each unit's note says so and cites n. 1
  and Introduction pp. xxv–xxvi. ꜥwn (w149) is a word Maspero restored in a mutilated passage of PR l. 183. It is
  unbracketed, so it is noted but not flagged. ẖꜥm·n·f wi (w153) is PB again, as the Glossaire says.
- Restored signs, marked with !:
  - the G43 of wd·n·i (w170; n. 2: PB l. 140 leaves it out);
  - nb (V30 A1, w257; n. 5: restored after Leiden I 344).
- Not marked, but noted in the unit:
  - the A1 suffixes of p. 13 l. 9 (n. 4: PB writes the verbs without them; the packet says "variant only");
  - n. 3, where the second PR fragment stops (w206).
- Misprint rule: not applied. No group here gives impossible Egyptian, so where the reading is unsure the note says so
  with (?), and no signs were changed.

## Least certain readings (all marked (?) in l / i / n)
1. w126 / w169 minb "axe" and w182 mryw·f. The same bracketed bar over a wedge (coded N36+N21, approx) is read mi in
   minb and mr in mryw. Maspero reads w126 anebou "lance" and has no entry for w182. The two values for one sign are
   the weakest point of the half. The alternative is Maspero's "lance" with the first sign unexplained.
2. w23–24 šꜣw ḥry "appointed (?) a chief (?)". The domed pot and stroke after šꜣw are not read. The last group is
   read ḥry against Maspero's ḥr·i "over me", which the note gives.
3. w29 sḥw "wise man (?)" and w30–33 ptr smn dyt gr. ptr is taken as the interrogative (Maspero: "behold"), and dyt as
   "dispute" (Maspero "plaidoirie (?)"). The whole couplet is obscure.
4. w63–67 rḫ nt pw mi wꜥ. The last two words are obscure: wꜥ is written without the harpoon.
5. w96 ꜥḥꜥ·tw (PR). X1 G43 is read as impersonal ·tw, "a stand was taken". The sense "I stood" would want ·kwi.
6. w8–9 ky kꜣt "other cows (?)". A masculine ky before a feminine noun; kꜣt follows Maspero's kait "vache".
7. w15 gꜣw "long-horned bull (?)". Maspero has no entry. It is taken as ngꜣw with the n unwritten. It uses the known
   lemma gꜣw (the place) with a morph gloss, so the glosser should add a second word.
8. w113 mr: the insect (coded L2, the bee) is read mr from the word and Maspero's headword.
9. w139–146 sp n iwtt wꜥ ḥr ẖn m wꜥ. Maspero's sense is followed: the two did not close. iwtt is read with D35 = iwt.
10. w183 ḥb "mourn (?)" (Maspero), although the festival bowl W3 is written. w182–184 could mean the opposite.
11. w133 spr "make come out" (Maspero's factitive of pri). The sense "drew out his weapons" (?) is uncertain.
12. w218–229. The t of irt is unexplained, and ṯs·n·f im·f is read "had found fault with" (?).
13. w234–237 wꜥr wꜥr n hꜣw·f: the force of n hꜣw·f. w239 mtrw "witnesses (?)", with Z4 not read.
14. w242–243 sꜣꜣ / sꜣꜣy (A47 read sꜣ, after Maspero's sââ); w110 ꜥꜥi "cry out" (Maspero's âouâouî);
    w83 ḏdb "stir up (?)" (Maspero: "lecture incertaine"); w204 ṯꜣ·n·i with ꜣ unwritten.
15. w124 šsp·n·f: O42 is printed faint (damaged or restored?) and no Glossaire entry cites the line.

## Spellings taken by sign value, lemma by the dictionary form
These are for the reviewer to accept or refuse.
- mꜣẖ (w105, lemma mꜣḫ), sẖkr (w77, lemma sḫkr) and ḫrt (w55, lemma ẖrt): the reading follows the print (F32 = ẖ,
  Aa1 = ḫ), and the lemma is the usual spelling.
- fnd·f (w164, lemma fnḏ): D46 for ḏ.
- nswt (w129, lemma nsywt "javelins"): this keeps it apart from nswt "king". The y is not written.

## Interpretive choices to check
- w82 ii·t: a stative with its feminine ending written t, with Tjenu as a feminine land. The ·s of w83–89 agrees.
- w88 gswy·s: the dual is shown only by the Z4 after the suffix.
- w122 ꜥḥꜣ r·f: a participle, "who will fight against him".
- w136–138 swꜣ ḥr·i ꜥḥꜣw·f: rdi + sḏm·f, with the noun subject after the pronoun phrase.
- w197–203: the relative kꜣt·n·f is fronted and taken up by st.
- w250 gsy: the A1 is read as a classifier, "a neighbour", not ·i.

## Lemmas
53 lemmas are not in known-lemmas.json:
kꜣ ꜥnḫw ḥr-ib kꜣt ꜣmꜥ twꜣ sḥw ptr smn dyt gr mꜥḫꜣ sḏr qꜣs bꜣgsw sḫkr ḏdb sḥwi mꜣḫ ꜥꜥi mr minb ḥpt nsywt spri swꜣ
iwtt ẖn ꜥwn sṯi mn nḥbt sbḥ fnḏ išnn iꜣt ꜥꜣm ḥknw mnṯw ḥb kfꜥ wsḫ ꜥḥꜥw ḥtp tḥ min wꜥr sꜣꜣ ḥqr t gsy ḥꜣyt pꜣqt.

Several of these have an Ani entry:
- kꜣ (bull is its 2nd word), kꜣt (cow is its 2nd), gr, mn, mr (sick is its 2nd), wsḫ, ḥtp, t, smn, ḥknw, sḏr and min;
- iꜣt and ḥb, where the Ani sense differs: "standard" and "festival".

Each of these occurrences carries a morph gloss.

Known lemmas used in a new sense, each with a morph gloss (for the glosser's `__broaden__`):
- ḫꜥw: "weapons" (w78, w134);
- gꜣw: a bull (?) (w15);
- sḫr: "fell" (w165), the causative of ḫr;
- ir: "if" (w48);
- pry: the champion bull (w39);
- nmi: "shout" (w177);
- wdi: "shoot", "utter" (w71, w170);
- ꜥꜣ: the verb "become great" (w210);
- ꜥšꜣ: the verb (w215);
- ꜥḥꜣ: the noun "fight" (w90);
- ḥpt (new): both "armful" and "embrace";
- ḫr: the particle written with A15 (w130);
- ṯs: "raise (a charge) against (?)" (w224);
- iꜥi: iꜥ ib "content" (w233);
- mtr: the noun mtrw (w239);
- mri: mrrw, mryw (w22, w182).

## Sign list
- T8 (w76, w77; the packet marks it *) is not in the sign glossary. It is treated as known in the self-check. Someone
  must run `signs.py add` before publication. That file is outside this drafter's folder, so it was not done here.

# sinuhe-04, half 2: drafter's notes for the reviewer (packet w260–w566, Maspero p. 14 l. 1 – p. 16 l. 2)

Sources: `scripts/words-2.spec` and `scripts/units_text_2.py`. `HALF=2 python3 build.py` runs clean and gives
**43 units and 303 words** (307 packet groups, 4 joins, no splits), 1028 signs, in the packet's order. I also ran
selfcheck.py against units-half2.json (on a scratch copy). The only errors were the expected ones for a half: the
sign sequence covers only w260–566, and titleEn and part are missing (half 1 writes them). It found no morph-cover,
det/tr or say errors, and no multi-sense lemma is left without a morph gloss. build.py was not edited.

Episode content: the end of Sinuhe's boast (pp. 14.1–2), his prayer to the god and to the king (p. 14.2–14), the
narrative of the king's reply and gifts (p. 15.1–4), and the decree up to "join the companions" (p. 15.4 – p. 16.2).
`p: true` is set on three units: the prayer (w275), the narrative (w405 ist rf) and the decree heading (w446 mitt n wḏ).

## Joins and splits
- **w299+w300 → ms·kwi** "I was born" (p. 14 l. 5). The packet divides it as ms·k + wi. "msi·k wi" ("you bore me")
  gives no sense in "the land in which ___ in it", so I read the stative with ·kwi (k, w, A1).
- **w303+w304 → m-sꜣ** "after", the compound preposition (Ani lemma m-sꜣ).
- **w418+w419 → wn·in**, the sḏm·in·f of wnn (Maspero prints in apart).
- **w536+w537 → tp·s m** "her head (is) as". The packet group S29 G17 gives no word, so I split it as ·s (with tp)
  and m. build.py cannot both join and split, so the whole pair is one word with three lemmas (tp, ·s, m).
- Groups kept whole although they hold two words, because the print stacks their signs and cut_q cannot split a stack:
  `ir n·i` (w279), `di n·i` (w309), `n wḏꜣ` (w388), `ḏd n` (w407), `mitt n` (w446), `ib r·k` (w525) and `ir n·k` (w551).
  Their readings contain a space, as Ani's "sp sn" and "rḫ sn" do.

## House points applied
- The forearm of rdi/di is read as D37 by sense: w281, 287, 309, 443, 481, 492. The notes say that the type prints it
  without the loaf.
- ḫꜣst / ḫꜣswt "foreign land(s)". ṯnw "Tjenu (?)" at w490, where no r is written.
- King's names: nswt-bity, sꜣ-nht, imn-m-ḥꜣt, ꜥ-ẖnwty, rwty, smr, šmsw and ẖnw are coded and read as in sinuhe-01. The
  new names are ḫpr-kꜣ-rꜥ "Kheperkare", ꜥnḫ-mswt "Ankhmesut", nbty "the Two Ladies" and sꜣ-rꜥ "son of Ra".
- Honorific transposition is noted where it occurs: rꜥ in ḫpr-kꜣ-rꜥ, msw nswt (w438–439), wḏ nswt (w468–469) and
  ḫr nswt "from the king" (w426–427).
- Spelling-only signs keep phon + tr but stay out of `reading`:
  - w in wrš, ntf, wḏ and mr
  - the two reeds in sḫꜣw·i
  - the second t of kmt (w353)
  - the flat arc (X1) over pr·i
  - the forearm in mi (w302) and in qdm
  - W24 in nḏ·i
  - V1 in nnw is coded D, because it has no value
- Restored signs: bw (w340, both signs), ·i of ib·i (w384), im (w432, both), S29 V28 of both sḥ (w498, w513), and dpw
  (w535, all three).
- n sḏm·f is read as the past negation (w506 n wꜥꜣ·k, w510 n mdw·k). Two places need more: w377 n sḫꜣ is read as a
  lasting state (?), and w523 n tf is marked (?).

## Misprint rule (signs kept, reading corrected)
- **w285 smwn·k.** The print has s-w-wn (quail chick, not owl), which gives no word. I read smwn, the particle
  "surely", after Maspero's samounou. Maspero himself takes it as a verb, "favoriser (?)".
- **w390 n.** A lone n stands between sb·sn and wi. It is not read, so the print's sb·sn n wi becomes sb·sn wi (?).
  The alternative is a misplaced sḏm·n·f n.
- **w463 imn-m-ḥꜣt.** The signs give good Egyptian and are kept. In this place, however, the decree should name the
  reigning king, Senwosret I, whose other names (Ankhmesut, Kheperkare) the titulary gives. The titulary unit (w456–467) marks this (?).

## Least certain readings (all marked (?) in l / i / n)
1. **w260 stꜣ "drag (oneself) along".** The F18-coded sign carries the word, and the reading follows Maspero's satâou.
   The sense in the couplet is a guess.
2. **w295 dꜥbt "cleansing".** The reading and sense rest on Maspero. ptr wrt is read as an exclamation: no r "than"
   is written, so I did not read a comparison.
3. **w302 mi "come!".** The forearm is not read. In the same unit, m-sꜣ pw "after this" uses pw as a noun.
4. **w312–319 irt·f mi ḫt … sfn·n·f.** The infinitive, "in the same way" and the verb sfn are all uncertain.
5. **w319 sfn, w323 dqr.** I took both as relative sḏm·n·f forms with the god as subject ("afflicted", "drove
   away"). Maspero takes dqr as intransitive "flee". Maspero's n. 1 ("doubtful groups") falls just here.
6. **w331–332 ntf ḥtp.** This is either a cleft sentence or a pronoun with the stative.
7. **w341 ḥw·n·f tꜣ "struck the ground".** I took it as "set foot (?)". Who "he" and "him" are in this unit is not
   settled.
8. **w376–378 irty·i n sḫꜣ "my eyes do not remember (?)".** The sense is unclear.
9. **w380 nnw "are weary".** The second sign (coded V1) has no match. The reading rests on the A7 classifier.
10. **w386–388 tkn wi n wḏꜣ "I am near to setting out (?)".** The tall cone (coded Aa28) is read as the fire-drill
    ḏꜣ. Maspero instead takes tkn as transitive.
11. **w370 ntt·f.** The ·f is read as anticipating iꜣw.
12. **w397–404.** I read msw·s as a direct genitive after nfrt, but it may instead open a new clause. sb·s nḥḥ ḥr·i
    "may she pass eternity over me" has the queen as subject (·s, a single S29).
13. **w407 ḏd n.** I read a passive sḏm(w) + n "to", not ḏd·n ḥm "His Majesty said". The genitive n of ḥm (n)
    nswt-bity is unwritten.
14. **w418–421 wn·in ḥm·f hꜣb·f.** This is sḏm·f after wn·in, not the usual ḥr + infinitive.
15. **w491–501 ḫꜣst di·n tw ḫꜣst n ḫꜣst.** One ḫꜣst too many for a simple reading. I take the first as the subject
    put in front.
16. **w517–518 ṯꜣst n·k.** I read "your words". In w521–525 (int·f as a narrative infinitive; n tf ib r·k "no heart
    started up against you"), the sense is uncertain.
17. **w535–537 dpw tp·s m nswyt nt tꜣ.** dpw is Maspero's conjecture, and none of these words has a Glossaire entry
    citing the line (nswyt included).
18. **w544 wꜣḥ·k.** "Set aside" (Maspero: abandon) or "lay up". In ntt·sn / ꜣwt·sn, the referent of ·sn is open.
19. **w357 nḏ·i.** The pot W24 is unread.
20. **w296 ḫꜣt·i.** I read it as ẖꜣt "corpse" (the Ani lemma), but it is spelled with M12 ḫꜣ, so the reading keeps ḫ.

## Lemmas
I used 160 lemmas, 50 of them not in known-lemmas.json. Of these 50, 31 have an entry in the Ani glossary, and I
reused those spellings: stꜣ mrt pr wsḫ sḫꜣ ḥtp ẖꜣt m-sꜣ smnḫ mr min wdb ḥtpt nḏ ḫrt ḥnwt iḫ rnpi iꜣw irt nni wrd tkn
nḥḥ sꜣw mitt rꜥ ḏt sr mn sn.

19 are new to the project: wꜥr (also used by half 1), smwn, ptr (also half 1), dꜥbt, sfn, dqr, nḥ, wgg, ḫpr-kꜣ-rꜥ,
ꜣwt, ꜥnḫ-mswt, nbty, wꜥꜣ, iṯn, ṯꜣst, tfi, dpw, nswyt, špss.

Some Ani keys are a different word with the same spelling. For these, every occurrence carries a morph gloss for the
sense used here, and the glosser should write the sinuhe entry for that sense:

| Lemma | Ani sense | Sense here |
|---|---|---|
| sꜣw | Sais / guard | "make wide" |
| ḥnwt | deceit | "mistress" |
| nḏ | protect | "ask after, greet" |
| sn | two / brother | "kiss" |
| dpw (key chosen to avoid Ani's dp) | Dep, a place name | "band, diadem (?)" |

Known lemmas used in a new sense (each with a morph gloss, for `__broaden__`):

| Lemma | Known entry | Sense here |
|---|---|---|
| gꜣw | Gau; half 1 has "bull" | "lack" (n gꜣw "for lack of") |
| ḫr | — | the preposition "from beside" (ḫr nswt) |
| ḥr | — | "Horus" (the Horus name) |
| wꜣi | — | the participle "one far off" |
| ḥtp | — | the noun "grace, favour" (w280, w311) |
| ẖr | — | "under, in (a state)" and "with (bearing)" |
| pw | — | "this" as a noun after m-sꜣ |
| iwi | — | the imperative mi |

## Small source points
- The cartouches are not coded, as in earlier parts.
- Maspero's footnotes on pp. 14–16 are all reflected in the notes:
  - p. 14 nn. 1–3
  - p. 15 nn. 1–4, with n. 2 (the incomplete cobra of ḏt) in the titulary unit
  - p. 16 n. 1, the iw·s correction at sn·k
- No footnote in this half says the text leaves PB.
- The part ends at smrw (w566). The notes say that sinuhe-05 begins with M17 G43 (iw min …) on p. 16 l. 2, as a new
  sentence.
