## Pass 1 (a): units 0–46

Reviewer pass 1a covers units 0–46 of units.json: packet words w0–w259, Maspero p. 12 l. 1 – p. 13 l. 13. Units 47–89 are the other reviewer's, and nothing in them was touched.

Every word was checked against the packet: its signs, Maspero's transliteration and his French, and the two readers' notes in third-pp1213.json where a sign was doubtful. Renderings were checked against conventions.md and the published sinuhe-01, sinuhe-02 and sinuhe-03.

All edits are made by script, in place: `scripts/pass1_review_a.py`.
- Each replacement asserts its old text.
- The script asserts that the sign codes and their order are unchanged.
- It asserts that units 47–89 are byte-for-byte as loaded, so it can run before or after the other reviewer's script.
- The path comes from the env var `UNITS_JSON` and defaults to the real units.json.

The script was run once, on a scratch copy only. On that copy, `selfcheck.py` (pointed at the copy) reports:
- 1971 signs in the units, the packet and the established file alike;
- no self-check errors;
- 0 validator errors and 0 warnings;
- no multi-sense lemma without a morph gloss.

**The real units.json has not been changed.**

NB: after this script runs, `words-1.spec` and `units_text_1.py` are behind units.json. Do not rebuild units.json from them.

### Major

- **units 23, 32 (w126, w169) minb·f · glyph tr, n.**
  - Wrong: the draft gave the first sign of the group (coded N36 + N21, approx) the value *mi* in minb "axe". In U36 it gave the same printed sign the value *mr* (mryw·f). One sign was given two values. The note called it "the canal sign with the value mi", but the canal has no such value.
  - Done: the sign is read *mn*, as the gaming-board Y5 printed without its pieces. Reader A identified it as Y5 in all three places (third-pp1213.json, p. 12 l. 14, p. 13 ll. 4–5). Reader A also saw the axe T7 as the last sign of minb. With this value, minb is the regular spelling *mnb*: N35 becomes comp n, and the curved blade is the classifier. The code N36 (approx) is kept, because the signs are not changed. The U23 note says all this, gives Maspero's anebou 'lance', and marks the reading (?).
- **unit 36 (w182) mryw·f → mniw·f · reading, say, lemma, gloss, l, i, n.**
  - Wrong: the reading depended on the second value of the same sign (see above).
  - Done: with *mn*, the group is mniw "herdsman". The plural is shown by the seated man and the dashes: "his herdsmen (?)". These are the keepers of the herds that Sinuhe carries off two units later. The changes:
    - say `meniuf`;
    - lemma `mniw` (new) with a gloss;
    - `l` "his-herdsmen (?)" and `i` "and his herdsmen (?) mourned (?) for him." The draft's `i` had "his people", which echoed remembered wording;
    - the note keeps mryw·f "those who love him" as the alternative (?) if the sign is after all the canal mr.

    Maspero has no entry for this group.
- **unit 6 · i, n (remembered wording).**
  - Wrong: "for fear of being matched (?)" was passive, and it echoed remembered modern wording. The note itself says that mꜥḫꜣ·f sw is an infinitive with ·f as its subject and sw as its object.
  - Done: `i` "… for fear that another should weigh himself against him (?)?". The note now reads "'his weighing himself against him', that another should match the champion (?)".
- **unit 12 · l, i, n, morph gloss (remembered wording).**
  - Wrong: "I gave my dagger free play" and `l` "free-play" are remembered wording.
  - Done: the line was rebuilt from sš "loosen, open" (Maspero 'déployer, dégager, ouvrir'):
    - `l` "gave · I · loosening (?) · to · my-dagger";
    - `i` "I loosened (?) my dagger,";
    - the note and gloss say "'loosening' (?)": rdi sš n, he made the blade come freely out of its sheath.
- **unit 45 · i (remembered wording, and `i` against `l`).**
  - Wrong: "but I give bread to my neighbour" is remembered wording. It also added "my", which the Egyptian does not have (`l` has "a-neighbour").
  - Done: "A wanderer (?) wanders off because of hunger, while I give bread to a neighbour."

Count: 5.

### Minor

- **units 10, 23, 25 · glyph tr, n (S29 read z).**
  - Wrong: the folded cloth S29 had tr **z** in sḏr·n·i (w68), qꜣs·n·i (w69), nswt (w129) and swꜣ (w136). Only the bolt O34 keeps tr z. In sinuhe-01–03, S29 is always s. The notes of U10 and U25 also called S29 "the bolt".
  - Done: tr s in all four. The notes now say "the folded cloth s (S29)".
- **unit 26 (w139) sp · glyph tr.** The bolt O34 had comp tr **s**. It is now z (house rule: O34 keeps tr z).
- **unit 0 (w0) nḥmn · glyph role, n.**
  - Wrong: D36 was phon ꜥ, but the reading nḥmn has no ꜥ.
  - Done: the spelling here is the spelling of the verb nḥm in the last part (nḥm·n·i, D36 det). The arm is now a classifier (det). The note no longer says "m, ꜥ and n". It now says that in sinuhe-02 the particle was written with w and ꜥ, which were not read, and that Maspero takes the group as nḥm in the past (nahmouné).
- **unit 42 (w226) tḥ·n·f → th·n·f · reading, lemma, n.** The sign is O4 (h), and the verb "go astray, transgress" is th (the Ani glossary has th "to transgress, overstep"; Maspero tahaou). The reading and lemma now follow the sign; say is unchanged (`tehenef`).
- **unit 1 (w15) gꜣw · lemma key.**
  - Wrong: the key gꜣw would have held three meanings:
    - the known place name Gau;
    - this bull;
    - half 2's "lack".
  - Done: I agree with the drafter that the bull is ngꜣw "long-horned bull" with its n unwritten (the bull classifier; Maspero has no entry). The lemma key is now **ngꜣw**, and the reading stays gꜣw as printed. The morph gloss was rewritten for that key: "long-horned bull (?) (noun m.; written here gꜣw, its n not written …)".
  - Two consequences:
    - Ani's glossary already has a key ngꜣw, for the gatekeeper Negau, "spelled as ngꜣw 'long-horned bull'". The Sinuhe entry is the common noun, which is the same word.
    - gꜣw is left to half 2's "lack" and the place name. That key is for the other reviewer.
- **unit 9 · n (grammar label).** The note called rḫ "the sḏm·f with … its unwritten subject". A sḏm·f must have its subject written. The note now reads rḫ as the stative "he knows" (subject: the god of the question before) or as a participle "one who knows" (?).
- **unit 22 · l, i, n, morph gloss (grammar label).**
  - Wrong: ꜥḥꜣ was rendered "who-will-fight". A plain participle has no future. A future would need the sḏm·ty·fy ending, which is not written.
  - Done: `l` "who-fights"; `i` "Is there another strong man who fights against him?" ("who could fight" also echoed remembered wording). The note and gloss say "active participle".
- **unit 30 · i, n (grammar).** ꜥḥꜣw·i mn m nḥbt·f is a noun with a stative after the main clause and no iw, so it is a clause of circumstance. `i` is now "I shot him, my arrow fixed fast in his neck." (The draft had two main clauses, close to remembered wording.) The note says so.
- **unit 19 · n.** The note said "the hearts were hot with fear for him", but n·i is "for me". It now reads "… for Sinuhe", and the sḏm·f is called a scene-setting form.
- **unit 20 · l, i.** ꜥꜥi is among the drafter's least certain readings (Maspero âouâouî), but it had no (?). "crying-out (?)" / "crying out (?)".
- **unit 2 · i.** "Is a humble man ever loved who has been appointed (?) a chief (?)?" added "ever" and moved wn "there is" out of the sentence. It is now "Is there a humble man who is loved, appointed (?) as a chief (?)?", which follows `l`.
- **unit 24 · i.** "after I had made him bring out (?) his weapons" added "him", but spr·n·i ḫꜥw·f has the weapons as the object of the causative. It is now "Now after I had made his weapons go out (?),".
- **unit 44 · i.** "there are those who speak for me (?)" had moved away from `l` "my-witnesses (?) · are-in". It is now "A fugitive flees because of (?) his surroundings, while my witnesses (?) are in the Residence."
- **unit 42 · l, n.**
  - `l` "one-he-had-found-fault-with (?) · against-him" said "with/against" twice. It is now "one-whom-had-raised-he (?) · against-him", with im·f as the resumptive.
  - The note offered "the form sḏm·t·f" for the t of irt. The sḏmt·f stands after prepositions and the negation n, not after ḫr. The note now says that the t is unexplained (?): either a spelling or the infinitive.
- **unit 23 · n.** "iqm·f … as in the last part" was wrong. The word is in sinuhe-02 (u53), so the note now says "as in the part before last".
- **say (units 12, 14, 15, 24, 44, 46).** The classroom rule is e between consonants, as in the published parts (ḥḏ·n `hedjen`, spr·i `seperi`, msyt `mesit`, ḥꜣꜥyt `haait`, wḥwyt `wehwit`). The changes:

  | Word | Was | Now |
  |---|---|---|
  | ḥḏ·n | heden | hedjen |
  | bꜣgsw·i | bagsui | bagesui |
  | spr·n·i | spereni | sepereni |
  | mtrw·i | metrui | meterui |
  | ḥꜣyt | hayt | hait |
  | gswy·s | gesuis | geswis |

Count: 16.

### Style

- **unit 4 · i.** "And what could settle …" added "And" and "could". It is now "What (?), moreover (?), settles a dispute (?)?" (gr "moreover" is now in `i`).
- **unit 31 · i.** "fell forward on his nose": "forward" is not in the Egyptian, so it was removed.
- **unit 33 · i.** "raised a cry of victory" did not match `l` "a-war-cry". It is now "I uttered a war-cry over his back,".
- **unit 34 · i.** "roaring" did not match `l` "shouting". It is now "shouting".

Count: 4.

**Total: major 5, minor 16, style 4.**

### Drafter's points considered and left as they are

- **Least certain 2, šꜣw ḥry (U2).** Kept. The signs allow ḥry "chief" with the man as classifier, and they also allow Maspero's ḥr·i "over me". The note gives both, and `l` / `i` carry (?).
- **Least certain 3, sḥw / ptr / smn dyt gr (U3–4).** Kept, with (?). Reading ptr as the interrogative against Maspero's 'behold' is argued in the note. Only `i` was brought closer to `l` (see Style).
- **Least certain 4, rḫ nt pw mi wꜥ (U9).** The reading was kept, and only the grammar label was changed (see Minor). wꜥ without the harpoon stays (?).
- **Least certain 5, ꜥḥꜥ·tw (U18).** Kept. The X1 G43 after the legs gives ·tw, and the note says that "I stood" would need ·kwi.
- **Least certain 6, ky kꜣt (U0).** Kept, with (?). The note already says that a masculine ky before a feminine noun is odd.
- **Least certain 8, mr with the insect L2 (U21).** Kept. The value comes from the word and Maspero's headword (mirou), whose Glossaire prints the same insect. The sense "be sick for" is his. The sign code is approx, and the note says that the value is not the code's.
- **Least certain 9, sp n iwtt … (U26).** Kept. Maspero's sense is followed, and the note and `l` / `i` carry (?).
- **Least certain 10, ḥb (U36).** Kept, with (?). The note still gives the festival-bowl alternative.
- **Least certain 11, spr "make come out" (U24).** The reading was kept. The new lemma key spri keeps the word apart from spr "reach". Only `i` changed.
- **Least certain 12, ṯs·n·f im·f (U42).** The reading was kept, with (?). Only `l` and the note on irt changed.
- **Least certain 13, n hꜣw·f and mtrw (U44).** Kept, with (?). The unread Z4 in mtrw is acceptable as a stroke-like flourish. In sinuhe-02, mtr·n had Z4 as y, but here the noun's w ending is unwritten, so no y is read.
- **Least certain 14 and 15: sꜣꜣ / sꜣꜣy (A47 read sꜣ), ḏdb, ṯꜣ·n·i with ꜣ unwritten, šsp with a faint O42.** All kept. Each is Maspero's reading, each is noted, and each is marked (?) where its sense is in doubt.
- **Joins and splits.** All four were accepted:
  - šꜣt·n·f;
  - m-ḫt;
  - ḥwt·f + wi, identical to sinuhe-03 u60 ("his striking me", ·f subject and wi object);
  - sḫr·n·i with the second N35 inside the sḏm·n·f morph and not read (?). Maspero prints it as the past "ne"; no other word can take it, and the note marks it.
- **Spellings by sign value, lemma by dictionary form.** mꜣẖ (lemma mꜣḫ), sẖkr (sḫkr), ḫrt (ẖrt), fnd·f (fnḏ) and nswt (nsywt) were all accepted:
  - the reading follows the print;
  - the known ẖrt entry already has "affairs, needs";
  - nsywt keeps "javelins" apart from nswt "king".
- **Interpretive choices.** All accepted, with the reasons:
  - ii·t: a feminine stative with Tjenu as a land, which the ·s that follows confirms;
  - gswy·s: the dual shown by Z4 after the suffix;
  - swꜣ ḥr·i ꜥḥꜣw·f: a pronoun phrase before the noun subject;
  - kꜣt·n·f … st: the clause put first and taken up by st;
  - gsy: A1 as a classifier, since `l` / `i` now have "a neighbour".
- **Lemma senses.** These are kept as one key each, because each is either one word or a "second word of the same spelling", which the glossary format supports:
  - ḫꜥw "weapons" beside "diadems";
  - sḫr "fell" beside "plan";
  - nmi "shout";
  - wdi "shoot / utter";
  - mtr used for the noun mtrw;
  - ḥpt "armful" and "embrace" (one word, Maspero 'embrassade, brassée');
  - ꜥꜣ and ꜥšꜣ as verbs;
  - ṯs;
  - iꜥi.

  mri is no longer used for w182.
- **House points.**
  - ṯnw "Tjenu (?)" with no r, ḫꜣst / ḫꜣswt "foreign land(s)", and ꜥmw-nnši as in sinuhe-02 are all correct.
  - kt ḫꜣst "another land" follows sinuhe-03 u18.
  - D37 by sense for the forearm of rdi is correct.
  - The PR stretches (U17–18, U27–28) are noted with n. 1 and Introduction pp. xxv–xxvi.
  - The restored signs are G43 of wd·n·i and nb.
  - n. 4's suffixes are noted but not marked, which is right: the type does not bracket them.
- **Remembered wording checked and left.** These lines are close to any literal rendering, and each follows `l` word by word:
  - U19 / U21 "Every heart burned for me … was sick for me"
  - U23 "took up his shield, his axe (?) and his armful of javelins"
  - U31 "fell on his nose"
  - U38–40 "carried off his goods … What he had planned to do against me, I did against him … stripped his camp"
- **T8 in the sign list.** This is outside these two files and was not done. Someone must still run `signs.py add` before publication, as the drafter says.
