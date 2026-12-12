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

## Pass 1 (b): units 47–89

Reviewer pass 1 (b) covers units 47–89 of units.json: packet words w260–w566, Maspero p. 14 l. 1 – p. 16 l. 2. That is 43 units, about 300 words and 1028 signs. A second reviewer covers units 0–46.

What was checked, for every word:
- the signs, roles and tr against the reading, the packet, Maspero's transliteration and his French;
- every grammatical label in the notes against the form;
- `l` against the Egyptian, and `i` against `l`;
- names and house renderings against conventions.md and the published sinuhe-01, -02 and -03.

The edits are made by script, in place: `scripts/pass1_review_b.py`.
- Every replacement asserts its old text, and every edit asserts that its unit is in 47–89.
- The script asserts that the sign codes and their order are unchanged.
- It reads the path from env `UNITS` and defaults to the real units.json.
- It touches only units 47–89, so it can run before or after the other reviewer's script.

The script was tested once, on a scratch copy. Units 49–52, 54, 59, 66, 68, 69, 71, 73–77 and 79–89 changed, and no unit outside 47–89. A copy of selfcheck.py pointed at that copy reports:
- 1971 signs, the same in the units, the packet and the established file;
- no self-check errors;
- 0 validator errors and 0 warnings;
- no multi-sense lemma without a morph gloss.

The script has not been run on the real units.json.

NB: `build.py`, `words-2.spec` and `units_text_2.py` no longer match units.json. Do not rebuild from them.

### Major

**U49, U51, U71, U80–82, U88–89 · i (remembered or drifting wording).** Each of these `i` lines read like a remembered modern rendering, or added sense the Egyptian does not have. Each has been rebuilt from the grammar and `l`.
- **U49 (w275–286).**
  - Was: "O god, whichever you are, who ordained my flight: show me your grace, and set me in the Residence."
  - Now: "O god, whatever god ordained my flight: work your grace for me, and may you put me in the Residence."
  - Why: ir n·i is "make for me", and di·k is a sḏm·f of wish.
- **U51 (w293–301), one of the drafter's flagged passages.**
  - Was: "What a great thing it would be, …"
  - Now: "How great a thing is the cleansing (?) of my body in the land in which I was born!"
  - Why: the note reads ptr wrt as an exclamation, and nothing in the Egyptian grounds "would be".
- **U71.**
  - Was: "with gifts from the king's own hand". The drafter's own note called this free.
  - Now: "with gifts from the king". ḫr nswt means "from (beside) the king", Maspero 'de par le roi'.
  - The note's sentence on the free rendering was removed.
- **U80–82 (w502–518), flagged by the drafter.** The pattern "…, that one should …" / "that your words should be …" was the remembered shape. The new lines follow the sḏm·tw·f clauses of result:
  - U80: "What is it that you have done, for action to be taken against you?"
  - U81: "You did not curse, for your speech to be repelled;" (`l` has mdt·k as "your-speech")
  - U82: "…, for an utterance of yours to be opposed (?)." (ṯꜣst is 'utterance' in `l`)
- **U88–89 (w551–566), flagged by the drafter.**
  - Was: "Make your way to Egypt, so that you may see the Residence in which you grew up, | kiss the ground … and join the companions."
  - What was wrong: "make your way" is not ir n·k iwt. "Grew up" is not ḫpr. The imperatives "kiss … join" turned the sḏm·f forms of purpose (sn·k, ẖnm·k) into commands.
  - Now:
    - U88: "Make your coming to Egypt, that you may see the Residence in which you came into being,"
    - U89: "may kiss the ground at the Great Double Gate, and may join with the companions."
  - The U88 note now says that ḫpr "come into being" is said of the place where he was born and grew up.

Count: 5 (U49; U51; U71; U80–82; U88–89).

### Minor

- **U50 (w285 smwn·k) · n.** I accepted the misprint correction: the chick stands for the owl. s-w-wn gives no word, and Maspero also reads samounou with m. The note did not say that the particle reading is grammatically irregular. smwn is an enclitic: it follows the first word of its clause and takes no suffix, yet here it stands at the head of the clause with ·k. The note now says this, and adds that Maspero's verb would make the line one more wish ("may you favour me by letting me see …"). The drafter's reading and its (?) are kept.
- **U52 (w302 mi) · n, l, i.**
  - The forearm is part of the usual writing of the imperative mi (m, ꜥ, i, legs). It is not an unexplained sign, so the note says so and its "(?)" is dropped. The house rule for spelling-only signs still applies: phon, tr ꜥ, not in the reading.
  - m-sꜣ pw "after this" is marked (?) in the note and in the gloss. `l` and `i` now carry the (?) too.
- **U66 (w390 n) · morph gloss, n.**
  - The gloss of sb·sn said "they will conduct", but `l` and `i` give a wish. The gloss is now "a sḏm·f of wish, 'may they conduct' (?)".
  - The misprint correction (the lone n is not read) is accepted. The note now gives the other reading and why it fails: as the n of a sḏm·n·f set out of place, it would say that he has already been conducted to the burial-ground, which does not suit a man still praying to come home. So the sense allows only one reading, and rule 5b holds.
- **U68, U69 · l, i.** The note marks two readings as doubtful: msw·s as a direct genitive after nfrt, and the sense of sb·s nḥḥ ḥr·i. `l` and `i` now carry (?) on "of her children" and "over me".
- **U71, U87 · morph gloss, n (one lemma per meaning).** The key ꜣwt meant "gifts" in U71 and "abundance" in U87. "Gifts" is the compound ꜣwt-ꜥ, not ꜣwt.
  - U71's gloss is now "fullness, abundance (noun f.; ꜣwt-ꜥ 'fullness of the arm', gifts; …)". This follows Maspero's 'plénitude de main' and his âouît 'plénitude, abondance'.
  - The note now gives "literally 'the fullness of the arm'" and points to the U87 use.
- **U79 · i (house rendering).** ḫꜣst "Land … to land" is now "Foreign land has given you over to foreign land (?)", as sinuhe-03 pass 1 ruled for ḫꜣst.
- **U83 · i.** sḫr pn is put in front and taken up by ·f in int·f, so `i` is now "As for this plan, it carried off your heart". In "no heart had started up", the pluperfect is not in n sḏm·f, so it is now "no heart started up against you (?)".
- **U85 (w536–537 tp·s m) · words, l, n.** The drafter kept tp·s m as one word with three lemmas only because build.py cannot join and split in one step. The print does not stack s or m with the head, so the q "0:1-2-3" cuts cleanly into two words:
  - tp·s (D1 Z1 S29, q 0:1-2, say `tepes`)
  - m (G17, say `em`, with the drafter's gloss "the m of predication")

  `l` is now "of-her-head · is-as", and the note says how the packet's groups are divided.
- **U86 · l, i (house rendering).** ꜥ-ẖnwty was "the inner apartments". The note cites the first part, where sinuhe-01 u17 has "the inner chamber", and `l` and `i` now use that.
- **U54, U59, U87, U74, U76, U77, U84 · morph glosses.** The known entries of three lemmas have more than one sense:
  - ꜥnḫ: "to live (verb); life (noun)"
  - wḏ: "to command (verb); decree (noun)"
  - rwḏ: "firm, strong; prosper, flourish"

  The occurrences that had no morph gloss now have one: ꜥnḫ "to live" (×3), wḏ "decree" (×3), and rwḏ "to be strong, firm" (as rwḏ is rendered in sinuhe-03).

Count: 10.

### Style

- **U73 · l, i.**
  - `l` now shows the unwritten m: "who-are · (in) · his-palace". The note already says it is not written.
  - `i` "who are in his palace were letting" mixed tenses. It is now "who were in his palace were letting".
- **U75 · n.** The note now says why rule 5b is not applied to the Amenemhat cartouche (see below).

Count: 2.

**Total: major 5, minor 10, style 2.**

### Drafter's points considered and left as they are

- **w463 imn-m-ḥꜣt in the decree heading.** Kept as Amenemhat (?).
  - The signs read imn-m-ḥꜣt without doubt: reed, mn, n, m, the lion's forepart, t. They are coded as in sinuhe-01 u5, and Maspero reads Amânamhaît too.
  - The other names (Ankhmesut, Kheperkare) are Senwosret I's. But a son-of-Ra name in the wrong king's name is not a dropped or doubled sign that the sense allows only one way to read. Correcting it would mean replacing the whole name, so rule 5b does not apply.
  - `l`, `i` and the note mark it (?), and the note now says why rule 5b is not used.
- **w299+w300 ms·kwi.** Accepted. F31 S29 A17 + V31 G43 A1 is the stative 1st sg. of msi, "I was born", with im·f taking up tꜣ. Read as "ms·k wi", the group gives no sense after m tꜣ … im·f.
- **w303+w304 m-sꜣ, w418+w419 wn·in.** Accepted. Both are standard compounds and are coded correctly (E34 wn + N35 comp, then M17 N35 for in).
- **Stacked two-word groups kept whole** (ir n·i, di n·i, n wḏꜣ, ḏd n, mitt n, ib r·k, ir n·k). Kept. Their q stacks the signs, so they cannot be cut, and the Ani precedent allows a reading with a space.
- **w285 smwn·k as the particle.** Kept, with the note expanded (see Minor).
- **w260 stꜣ "drags himself along (?)".** Kept with its (?). F18 carries the word, with S29 and X1 as complements; this is consistent, given that the sign is approximate.
- **w295 dꜥbt "cleansing (?)", ptr wrt as an exclamation.** Kept: no r "than" is written, so there is no comparison. Only `i` was changed (Major).
- **w296 ḫꜣt·i with lemma ẖꜣt.** Kept. The reading follows the print (M12 ḫꜣ), as the half-1 rule does for mꜣẖ and sẖkr.
- **w312–323 irt·f mi ḫt … sfn·n·f … dqr·n·f.** Kept. The relative sḏm·n·f forms with the god as subject are a coherent reading, and every doubt is marked. Maspero's n. 1 (the doubtful groups) is cited.
- **w331–332 ntf ḥtp.** Kept. Both analyses are given and marked.
- **w341 ḥw·n·f tꜣ "set foot (?)".** Kept. It is the relative form, the doubt is marked, and the referents are discussed.
- **w357 nḏ·i with W24 unread, w380 nnw with V1 as an unread classifier.** Kept. Both follow the house rule for spelling-only or unidentifiable signs, and both are marked (?).
- **w376–378 n sḫꜣ, w386–388 tkn wi n wḏꜣ.** Kept with their (?). tkn is not a quality verb, so the adjectival-sentence label is a stretch. But Maspero's transitive reading leaves wi with no subject, and the note gives both.
- **w370 ntt·f anticipating iꜣw.** Kept. A suffix after ntt is unusual, and the note marks it (?).
- **w397–404 msw·s and sb·s nḥḥ ḥr·i.** Kept. The (?) was carried into `l` and `i` (Minor).
- **w407 ḏd n as a passive with n "to".** Agreed. ḏd·n ḥm would make the king the speaker, when he is the one told.
- **w418–421 wn·in ḥm·f hꜣb·f (sḏm·f, not ḥr + infinitive).** Kept, marked (?) in the note.
- **w491–501 ḫꜣst di·n tw ḫꜣst n ḫꜣst.** Kept, with the first ḫꜣst put in front, marked (?). Only `i` got the house rendering.
- **w517–525 ṯꜣst n·k, int·f, n tf ib r·k.** Kept, with their (?). `i` of U82 and U83 changed (Major / Minor).
- **w535–537 dpw.** The key dpw differs from the reading dp. It was chosen to keep the word apart from Ani's dp (the place Dep), and it follows Maspero's dapou. Kept. The house could instead file it as "a second word" under dp. That is the glosser's choice, and every occurrence carries a gloss.
- **w544 wꜣḥ·k "set aside (?)".** Kept, with both senses in the gloss.
- **gꜣw "lack" (U47).** Kept under the key gꜣw, as instructed; the other reviewer rekeys half 1's bull. The note's mention of "'bull' on p. 12" is about spelling only and stays true.
- **Homographs under one key with morph glosses** (ḥr "Horus", ḫr "from beside", sꜣw "widen", ḥnwt "mistress", nḏ "ask after", sn "kiss"). Kept. This is the Ani practice ("a second word of the same spelling"), and every occurrence carries a gloss for the glosser.
- **Honorific transposition** (ḫpr-kꜣ-rꜥ, msw nswt, wḏ nswt, nswt ḫr). Checked; `l` gives the spoken order.
- **King's titles.** Checked against sinuhe-01: nswt-bity (M23 X1 L2 X1), mꜣꜥ-ḫrw, ḥm·f, sꜣ-nht, smrw, rwty wrty "the Great Double Gate" and ẖnw "the Residence" all match. U70's mꜣꜥ-ḫrw has U1 as a complement of Aa11. The print differs from sinuhe-01, which has D36 and no Aa11, so the roles differ rightly.
- **`say`.** Checked against the classroom rule for every word in the range. No figures appear, and no changes were needed (Horus, Ra and Sinuhe take their settled names; niwwt is `niwut`, after the house's `niut`).

## Lemmas and glosses changed (for the glosser and pass 2)

No lemma key was changed. New or changed morph glosses:
- ꜣwt (U71): "fullness, abundance; ꜣwt-ꜥ 'fullness of the arm', gifts". The glossary entry for ꜣwt should be one meaning, "fullness, abundance", with ꜣwt-ꜥ "gifts" as a phrase.
- sbi (U66): "a sḏm·f of wish".
- ꜥnḫ (U54, U59, U87): "to live".
- wḏ (U74, U76, U77): "decree (noun m.)".
- rwḏ (U84): "to be strong, firm".
- m (U85): now its own word, with the drafter's gloss unchanged.

## Pass 2 (units 0–46)

Reviewer pass 2 (a) covers units 0–46 of units.json: packet words w0–w259, Maspero p. 12 l. 1 – p. 13 l. 13. It also covers the 82 glossary keys listed under "A_units_0_46" in pass2-split.json: 55 top-level entries and 27 "__broaden__" entries. Units 47–89 and the B keys belong to the other reviewer, and nothing in them was touched.

Unit numbers here are 0-based, as in units.json and review.md. The "__doubts__" block in gloss.json counts from 1, so its "unit 8" is U7 here and its "unit 61" is U60.

What was checked:
- every word of the 47 units against the packet: signs, roles, tr, reading, Maspero's transliteration and French, and `say` by the classroom rule;
- every grammatical label in the notes;
- `l` word by word, and `i` against `l`;
- house renderings, against conventions.md and the published sinuhe-01–03;
- the (?) marks;
- pass 1's own changes;
- every A-key glossary entry, against each use in the whole of units.json and against the signs.

The edits are made by `scripts/pass2_a.py`, which loads units.json and gloss.json fresh and edits both in place. The script:
- asserts every text it replaces;
- asserts that the sign codes and their order are unchanged;
- asserts that units 47–89 are untouched;
- asserts that every gloss.json key outside the A list is untouched, in the top level, in "__broaden__" and in "__doubts__". The script therefore runs the same before or after the other reviewer's script;
- writes nothing until all of its assertions have passed;
- leaves the "__doubts__" block for the coordinator to delete.

The paths come from the env vars `UNITS_JSON` and `GLOSS_JSON`.

**The script was run once, on scratch copies only. The real files are unchanged** (md5 checked after the run).

On the copies:
- Units 0, 4, 6–10, 15, 17, 19, 28, 35, 38, 41, 45 and 46 changed, and no other unit.
- The glossary entries kꜣt, ngꜣw, nsywt, nḥbt, mniw and ḥb changed, and "__broaden__" lost ẖrt.
- A copy of selfcheck.py pointed at the copy reports:
  - 1971 signs in the units, the packet and the established file alike;
  - no self-check errors;
  - 0 validator errors and 0 warnings;
  - no multi-sense lemma without a morph gloss.
- The real validator was also run in memory with the copied gloss.json (with "__doubts__" left out). It reports:
  - 0 errors and 0 warnings;
  - 258 glossary entries for 258 lemmas;
  - every new lemma has an entry, and every gloss key and broadening is used.

### Pass 1's changes: verified
These were all checked again and upheld:
- **minb / mniw (U23, U32, U36).** One value, *mn*, for the bracketed bar. The (?) marks and Maspero's anebou are in the note.
- **Rebuilt lines.** The `i` lines of U6, U12 and U45, and `l` / `i` of U22, U24, U30, U42 and U44.
- **tr and roles.** S29 is tr s and O34 is tr z throughout. In U0, D36 is a classifier. In U42 the verb is th·n·f.
- **Rekeyings.** U1 is ngꜣw. U24 is spri.
- **The `say` changes.**
- **U9's stative label.**

### The ḫrt / ẖrt question (U7 and U60): decided as one word, key ḫrt
Both places have the same signs: the ring Aa1 (ḫ), r, t and the roll. Maspero has one word, kharouît 'ce qui est sous…, condition, qualités, besoins', and he cites it both for kharouît abouî-f (p. 12 l. 6) and for nazou-kharouît (p. 14 l. 9). So it is one word, and the two places take one key.

The signs decide which key:
- The known ẖrt is written with the sign ẖr (T28) in every published use: sinuhe-03 u28 and Ani ×4.
- The house's lemma for the Aa1 spelling is ḫrt, "condition, state, affairs; what belongs to one" (ani-125-address).
- nḏ ḫrt 'ask after the condition of' (U60) is that word.

Filing Aa1 r t under ẖrt would make the print's ḫ stand for ẖ in a word the house already spells with ḫ. That is not the same as mꜣẖ or sẖkr, where the lemma has only one spelling. **U7 therefore takes ḫrt.** Its reading and `say` (`kheret`) do not change. The other reviewer's U60 already has ḫrt, so no change is needed there.

Consequences:
- U7's morph gloss and note are rewritten (see below).
- The "__broaden__" entry for ẖrt (my key) is no longer used anywhere in the part, so the script deletes it. If ẖrt is still in use when the script runs, the script keeps the entry and prints a warning instead.
- The B entry ḫrt ("condition, state, affairs; what belongs to one …") already covers U7 through "what belongs to one". The other reviewer may add "ḫrt ib 'what belongs to the heart', its wish" as an example, but this is not required.
- The script first asserts that a top-level ḫrt entry exists. If pass 2 (b) has rekeyed U60 to ẖrt and dropped ḫrt, the script stops before writing anything, and the coordinator must reconcile.

### Changes: units

**Major:** none.

**Minor**

- **U7 (ḫrt) · lemma, morph gloss, n.**
  - Wrong: the word was filed under ẖrt (see above).
  - Done:
    - The lemma is now ḫrt.
    - The gloss reads: "condition, affairs, what belongs to one (noun f.; with ib, ḫrt ib 'what belongs to the heart', its wish, intent; Maspero 'l'intention de son cœur') (?)".
    - The note now says that this is the same word as nḏ ḫrt on p. 14 l. 9, and that it is not ẖrt, which is written with ẖr.
- **U8 · n (grammar label).**
  - Wrong: ḫm was called a sḏm·f. In in iw nṯr ḫm šꜣt·n·f, the noun subject comes first, after iw, and the verb has no suffix. A sḏm·f has its subject after the verb.
  - Done: the note now reads ḫm as the stative, with its ending unwritten. Like rḫ, the stative of a verb of knowing takes an object: 'is ignorant of'.
- **U19 · n (grammar label).**
  - Wrong: ḥꜣty nb mꜣẖ n·i was called "A sḏm·f". The construction is the same as in U8: a noun subject first and a bare verb.
  - Done: the note now reads mꜣẖ as the stative, 'every heart was burning'. It adds that ib nb mr n·i (U21) is built the same way.
- **U9 · i (i against l).**
  - Wrong: "He knows what it is like (?) for each one (?)" added "for each". The Egyptian has mi wꜥ 'like one'.
  - Done: "He knows what it is, like (?) one (?).'", which follows `l`.
- **Morph glosses, U4–U46 (counted once).**
  - Wrong: 13 words had no gloss, although their final entry has several senses. The popup would have shown, for example, "the smn-goose" under U4 smn, "Herit" under U6 ḥryt, and "lifetime" under U41 ꜥḥꜥw.
  - Done: a gloss was added to each, with the sense used:
    - U4: ptr 'what?' (?) and smn 'make firm'
    - U6: ḥryt 'fear'
    - U9: pw 'it is'
    - U10: qꜣs 'string (a bow)'
    - U17: pw 'it is' and iwt 'coming'
    - U28: ḥwt·f 'strike', the infinitive
    - U35: ḥknw 'praise'
    - U38: in·n·i 'bring; carry off'
    - U41: ꜥḥꜥw 'wealth'
    - U45: ḥqr 'hunger'
    - U46: ḥꜣyt 'nakedness'

**Style**

- **U0 · i.**
  - Wrong: `i` "a bull of the herd (?) … other cattle (?)" did not match `l` "the-livestock (?) … cows (?)", or the glossary (ꜥnḫw 'livestock', kꜣt 'cow').
  - Done: "like a bull of the livestock (?) in the midst of other cows (?)".
- **U6 · l.**
  - Wrong: wḥm sꜣ is two words, and `l` had one ("turning-back (?)").
  - Done: `l` now reads "repeating · the-back (?)", as in the note and the gloss. `i` keeps "turn back (?)".
- **U15 · i.**
  - Wrong: "both its halves" did not match `l` "its-two-sides" (gs 'side'), and "and gathered" broke the pluperfect of U14 and U16.
  - Done: "and had gathered the foreign lands of its two sides (?);".
- **U38, U41 · i, n (house rendering).**
  - Wrong: mnmnt is "cattle" in `l` here and in the published sinuhe-01–03, but `i` and the notes had "herds".
  - Done: `i` and the notes now have "his cattle" and "my cattle".
- **U46 · i.**
  - Wrong: "because he is naked" and "white cloth" did not match `l` "because-of · nakedness" and "white-linen".
  - Done: "because of nakedness", as in U45's "because of hunger", and "white linen".

**Counts (units): 47 units checked; outright wrong in 4 (U7, U8, U9, U19); major 0, minor 5, style 5.**

### Changes: glossary (A keys)

All 82 entries were checked against every use in units.json: 55 top-level entries and 27 broadenings.
- Each of the 27 broadenings keeps the old known entry whole + " · " + the new sense. The script asserts this.
- The senses fit every use, including the uses in units 47–89 of the shared keys (m, n, r, ḥr, ir, im, ini, iwi, pw, ḥtp, ḥwi, ḫr, mn, mr, min, wsḫ, wꜥr, ꜥšꜣ, ptr, sḫr).

**Minor**
- **mniw.** "plural mniw" is not a form: the plural is shown here only by the man and the dashes. The entry now reads "herdsman (noun m.; the plural written with the man and the dashes) (?); Maspero has no entry for the group".
- **nsywt.** "the y not always written" claimed a spelling with y that nothing attests. The y exists only in the key, which was chosen to keep the word apart from nswt 'king'. The entry now:
  - says that the word is written nswt, with the horn classifier that sets it apart from nswt 'king';
  - says that the key's y is not written;
  - adds that the reading and sense rest on Maspero.
- **nḥbt.** "the body-part curl as classifier" names a sign that does not exist. The print's sign is unidentified, coded Z7 (approx), which is the coil w. The entry is now "neck, nape (noun f.; Maspero 'cou')".
- **ẖrt (__broaden__).** Removed: U7 now takes ḫrt, and ẖrt is not used anywhere else in the part.

**Style**
- **ngꜣw.** "read so where only gꜣw is written, the n taken as unwritten (?)" pinned the entry to U1, whose morph gloss already says this. The entry is now general: "long-horned bull, long-horned cattle (noun m.; with the bull as classifier); Maspero has no entry".
- **kꜣt.** "also written without its ꜣ, kt (?)" described one line, and it collided with kt 'other' (fem.). The clause was dropped, and the U0 note keeps the spelling point.
- **ḥb.** "written with the festival bowl, so also 'to hold a feast, celebrate (?)'" read like a second sense of 'mourn'. The entry now reads "to mourn (?) (verb; Maspero 'être en deuil de'); written with the festival bowl, it may instead be 'to hold a feast, celebrate' (?)".

**Counts (glossary): 82 entries checked; outright wrong 3 (mniw, nsywt, nḥbt); minor 4, style 3.**

**Total pass 2 (a): major 0, minor 9, style 8.**

### "__doubts__" items in the A keys: resolved
- **kꜣt (U0; its "unit 1").** Kept, with this note.
  - The masculine ky before the feminine kꜣt is odd, and the unit says so: its note calls the pair perhaps corrupt, and `l` / `i` carry (?).
  - The signs are clear: k, t, the beast and strokes. kꜣt follows Maspero's kait 'vache'.
  - No other reading of the group gives better Egyptian, so the signs and the reading stand.
  - The entry needed only the style fix above.
- **ḫrt (U7 and U60).** Decided as one word under the key ḫrt (see above). The B entry ḫrt stands, and the A broadening of ẖrt goes.

### Findings considered and refused
- **U3, n with a noun + stative (n pḏty smꜣ).** A sentence like this would more often be negated with nn. The print has D35 N35, which is n, and the stative already carries (?). No change.
- **U24, m-ḫt before a sḏm·n·f.** A preposition followed by the sḏm·n·f is an admissible construction, and the note states it plainly. Kept.
- **U36, mniw·f 'his herdsmen (?)' and ḥb 'mourned (?)'.** Pass 1's reading is kept. It follows from the one value mn, and both alternatives (mryw·f, and 'held a feast') are in the note.
- **U27, ꜥwn ib 'greed of heart (?)'.** This sense is not Maspero's: he restored the word and gives no French for it. The sense comes from the regular compound and carries (?) in `l`, `i`, the note and the entry. Kept.
- **U17, `l` "it-was" for pw; U43, `l` "is-washed" against `i` "is content"; U37, `l` "put" against `i` "took (into his embrace)".** Each is the literal word in `l` and the idiom in `i`, and the notes explain each one. Kept.
- **The nsywt key itself.** The key carries a y that the print never writes. Renaming it would need a key that collides with nswt 'king', or an artificial key. The entry now says plainly that the y is not written (see above). The coordinator may prefer to file the word as "a second word of the same spelling" under nswt, as the house does for other homographs. That would touch a key in units 23 only, and it was not done here.
- **`say`.** All 258 words in the range were checked against the classroom rule and the published forms. ·sn attached without e (`djedsen`) agrees with sinuhe-01–03 (`habsen`, `shemetsen`). No changes.
- **`ln` and `p`.** Every unit's `ln` matches the line of its first word in the packet, and the five `p` flags are where the episode turns. No changes.
- **T8 in the sign list.** This is outside these files. Someone must still run `signs.py add` before publication, as the drafter and pass 1 say.

## Pass 2 (units 47–89)

Reviewer pass 2 (b) makes a second full pass over units 47–89 of units.json: 43 units, packet words w260–w566, Maspero p. 14 l. 1 – p. 16 l. 2. It also checks the 55 glossary keys listed under "B_units_47_89" in pass2-split.json, whether they sit at the top level of gloss.json, under "__broaden__" or under "__doubts__". The other reviewer covers units 0–46 and the "A" keys, and nothing of theirs was touched.

What was checked:
- every word's signs, roles and tr against its reading, the packet and Maspero's transliteration;
- every grammatical label in the notes and glosses;
- `l` word by word, and `i` against `l`;
- house renderings against conventions.md and the published sinuhe-01 and sinuhe-03;
- `say`, and the (?) marks on uncertain readings;
- every use of each B key in units.json (all 90 units, not only 47–89) against its entry.

Maspero's French was used as a check on sense only. No modern translation was opened or recalled.

**Unit numbers.** Here, as in pass 1, unit numbers are the 0-based index in units.json. The "__doubts__" block counts from 1, so its "unit 61" is U60 here, its "unit 76" is U75, "unit 55" is U54, "unit 54" is U53, "unit 51" is U50 and "unit 83" is U82. The first half's ḫrt ib·f ("unit 8") is index 7.

All edits are made by `scripts/pass2_b.py`:
- Every replacement asserts its old text.
- It asserts that sign codes and their order are unchanged.
- It asserts that units 0–46 are byte for byte as loaded.
- It asserts that only B keys change, at the top level and under "__broaden__". Each broadening must start with the known entry whole + " · ".
- It leaves "__doubts__" as it is.
- The paths come from the env vars `UNITS_JSON` and `GLOSS_JSON`, and default to the real files.
- A word in 47–89 whose entry has several senses but no morph gloss prints a warning, not an assert, so the script still runs if the other reviewer's script changes an A entry first.

The script was run once, on scratch copies. It changed:
- units 50, 51, 53, 54, 56, 57, 60, 70, 75, 76, 77, 79, 80, 82 and 83;
- the top-level entries m-sꜣ, dqr, nḏ and ṯꜣst;
- the broadenings ẖr and imn-m-ḥꜣt (new).

On those copies, a copy of selfcheck.py (pointed at the copy) reports:
- 1971 signs in the units, the packet and the established file alike;
- no self-check errors;
- 0 validator errors and 0 warnings;
- "multi-sense lemmas without a morph gloss: none".

**The real units.json and gloss.json have not been changed.**

### Pass 1's changes: checked
All of pass 1 (b)'s edits in 47–89 were checked again and upheld:
- the rebuilt `i` of U49, 51, 71, 80–82 and 88–89, each checked again against `l` and the grammar;
- smwn's note (U50);
- the forearm of mi (U52);
- the misprint reading of the lone n (U66);
- (?) in U68–69;
- ꜣwt / ꜣwt-ꜥ (U71, U87);
- "Foreign land" (U79);
- the split tp·s + m (U85);
- "the inner chamber" (U86, as sinuhe-01 u17);
- the morph glosses of ꜥnḫ, wḏ and rwḏ.

### Changes: units

**Minor**
- **U60 ḫrt · lemma, morph gloss, `l`, n (the ḫrt / ẖrt question).**
  - Wrong: U60 had the same signs as the first half's ḫrt ib·f (index 7): Aa1, D21, X1 and the roll. Maspero has one word, kharouît 'ce qui est sous, condition, qualités, besoins', for both. Even so, U7 was filed under the known ẖrt and U60 under a new lemma ḫrt, so one word had two lemmas.
  - Reasoning: the signs do not force a second word. The known ẖrt entry already says "affairs, needs … also written ḫrt". The house rule for this part is to read as printed and to take the lemma in its dictionary form (mꜣẖ → mꜣḫ, sẖkr → sḫkr, and ḫrt → ẖrt in U7, which pass 1 (a) accepted). "Ask after the affairs of" is within the known sense.
  - Done:
    - lemma → ẖrt, with the reading ḫrt kept as printed;
    - morph gloss "what belongs to one, affairs (noun f.; ẖrt, here written with ḫ, Aa1, and read ḫrt as printed; nḏ ẖrt 'ask after the affairs of', greet)";
    - `l` "the-condition" → "the-affairs";
    - the note now names the word ẖrt, refers to U7, and quotes Maspero's single word for both;
    - nḏ·i's morph gloss follows ("nḏ ẖrt 'ask after the affairs of'").

    `i` ("ask after the welfare of") is unchanged. The ḫrt key in gloss.json is now unused and has been left for the caller to drop.
  - Caveat, not acted on: Egyptian may keep a ḫ-word for "condition" apart from ẖrt "possessions", and the Ani glossary has both keys. Maspero gives no ground for splitting them here, and the brief's rule is one lemma for one word.
- **U82 ṯꜣst · `l`, `i`, n, morph gloss of n·k (doubt).**
  - Wrong: "utterance, sentence" rested only on ṯs "saying". Maspero's taâsouît is 'disposer, ordonner, commander' ("ce que tu avais ordonné"). The word of the knotted cord also means "marshal, command" (Ani glossary ṯs). So the rendering chose one sense without ground.
  - Done:
    - `l` "pronouncement"; `i` "for a pronouncement of yours to be opposed (?)";
    - the note now says that ṯꜣst is what one lays down, whether said or ordered (?), and gives Maspero's verb;
    - n·k's gloss follows.
- **U79 · n.**
  - Wrong: the note read the n after sḥ (w499) as the genitive and did not say that Maspero's Glossaire takes it as the negation 'ne … pas'.
  - Done: the note now says so, and that the genitive gives "the counsel of your heart". The reading is unchanged.
- **U53, U54 sfn·n·f, dqr·n·f · n, morph gloss (doubts).**
  - Wrong: "afflict" and "drive away" were given without the reason a transitive verb is needed. Both of Maspero's senses are intransitive.
  - Done:
    - U54's note: a relative sḏm·n·f whose subject is the god and whose antecedent is its object wants a transitive verb.
    - U53's note: "afflict" follows the sparrow and the relative form, and Maspero's senses are intransitive.
    - dqr·n·f gets a morph gloss, because its entry now has two senses (see the glossary changes).
- **Morph glosses, U50–83 · minor (counted once).**
  - Wrong: the entries of these words have several senses, but the words had no morph gloss.
  - Done: 11 glosses were added, each with the sense used:
    - smwn (U50; particle, irregularly at the head with ·k, read by the misprint rule (?));
    - im (U50 "there", U57 "from there");
    - ptr (U51 the exclamation (?), U80 "what?");
    - nḥ (U56 "prayer", the noun);
    - in·tw (U77, ini "bring", the passive);
    - sšmw (U70 "condition, state", now broadened);
    - imn-m-ḥꜣt (U75, now broadened);
    - sḫr (U83 "plan");
    - dqr (U54, above).

**Style**
- **U76 wḏ · morph gloss.** It had double quotes inside the gloss ("royal decree"). It now has single quotes, as the house writes them.

Counts (units): 43 units checked; major 0, minor 5, style 1. No unit was outright wrong in its reading.

### Changes: glossary
All 55 B keys were checked, against every use in units.json, the signs and Maspero:
- 41 top-level entries;
- 11 broadenings: fḫ, gꜣw, mdw, nbt, nfr, niwt, sbi, sšmw, wꜣi, wꜣḥ, ẖr;
- the known imn-m-ḥꜣt;
- the five "__doubts__" items.

Four entries were rewritten, one broadening was corrected and one broadening was added.

**Minor**
- **nḏ.** The entry had "with m-ꜥ 'ask from'", a construction found neither in this text nor in Maspero. It was dropped. Its example now uses the one lemma (nḏ ẖrt), and it quotes Maspero fully: 'discuter', nazou-kharouît 'être mis en discussion'. *Outright wrong.*
- **ẖr (broaden).** "in (a state: ẖr sšmw 'in a condition')" quoted a phrase the text does not have (U70 has sšmw pn ntt wi ẖr·f). It now reads "in, under (a state or condition: wi ẖr·f 'I am in it')". *Outright wrong.*
- **dqr (doubt).** The entry gave only "drive away", with Maspero's intransitive sense as if it were the source. It now reads "to go away, flee (verb; with r 'from'; Maspero 's'enfuir, s'éloigner (avec r)') · (transitive) to drive away, send off (?) (not in Maspero; sense uncertain)". The word is now general, and U54's morph gloss picks the transitive sense.
- **ṯꜣst (doubt).** It now reads "a pronouncement: what one lays down, whether said or ordered (?) (noun f.; written with the knotted cord S24 of ṯꜣs / ṯs 'tie; marshal, command'; Maspero's taâsouît 'disposer, ordonner, commander'; reading and sense uncertain)". See U82.
- **imn-m-ḥꜣt (doubt; missing broadening).** The published "here Amenemhat I" does not cover U75. A broadening was added under "__broaden__": the known entry whole + " · also the son-of-Ra name in a titulary whose other names are those of Senwosret I, where his own name is expected: a slip of the copy (?) (Maspero 'Amânamhaît (nom royal)')". U75 has a morph gloss.

**Style**
- **m-sꜣ.** The entry quoted Maspero 'par la suite', which is his rendering of the phrase me-sâ (pou). His word for m-sꜣ is 'derrière, à la suite de', and the entry now quotes that.

**ḫrt.** The doubt is resolved through the units (see U60). The key is unused and its entry has been left as it was, for the caller to drop.

**Checked and kept**
- smwn (doubt): kept, with its (?). The particle reading needs the misprint rule (chick for owl) and is irregular in place. Maspero's verb 'favoriser (?)' would also need the owl he prints in samounou. The entry gives both, U50's note argues both, and U50 now has a morph gloss.
- sfn (doubt): kept as "to afflict, treat harshly (?)", with Maspero's doubtful intransitive senses quoted. Neither of his senses can stand in a relative sḏm·n·f with the god as subject, which is why the classifier-based transitive guess is kept. The reason now stands in U53's note.
- dpw, dꜥbt, stꜣ, nswyt, iṯn, tfi, wꜥꜣ, wgg, špss, nḥ, iḫ, nbty, ꜥnḫ-mswt and ḫpr-kꜣ-rꜥ: each fits its use and its signs, quotes Maspero where the sense rests on him, and carries (?) where it is doubtful.
- Entries taken over from the Ani glossary (smnḫ, nni, wrd, nḥḥ, ḏt, iꜣw, mrt, wdb, sr, sn, rꜥ, mitt, irt, tkn, ẖꜣt, ḥtpt, rnpi, sḫꜣ) were kept. Their homographs are labelled "a second word of the same spelling", as the house allows. Every use in this part carries a morph gloss where an entry has several senses.
- The broadenings fḫ, gꜣw, mdw, nbt, nfr, niwt, sbi, sšmw, wꜣi and wꜣḥ each keep the known entry whole + " · ", and each covers its use.

Counts (glossary): 55 entries checked; 2 outright wrong (nḏ, ẖr broaden). The changes are minor 5 (nḏ, ẖr, dqr, ṯꜣst, imn-m-ḥꜣt broadening) and style 1 (m-sꜣ). The ḫrt duplicate was resolved in the units.

**Total pass 2 (b): major 0, minor 10, style 2.**

### Findings considered and refused
- **U79, the first of three ḫꜣst.** In sinuhe-02 and -03, ṯnw ends with its own hill sign N25. Here it has none, and the N25 X1 Z1 that follows is a full ḫꜣst, so it cannot be read as ṯnw's classifier. The drafter's reading of it as the subject put in front stays, marked (?).
- **U53 `i` "and may he act".** irt·f is an infinitive, and the note says it continues the wish (?). A literal "his acting" is not real English. Kept.
- **U57 `i` "his hand" for a bare ꜥ.** English uses the possessive with body parts, and `l` has "the-hand". Kept.
- **U72 `i` "as he would a ruler".** This is one reading of mi ḥqꜣ n ḫꜣst nbt, and the English keeps "like". Kept.
- **U81–82 notes "one should repel / oppose" against `l` "one-repels / one-opposes".** The note names the clause of result, so the "should" is the label, not a second rendering. Kept.
- **ḥnwt "horn" and pr's pointer to pri.** The homograph is labelled as a second word. The pointer keeps the Ani key pr (a participle) apart from "house". Neither misleads the reader. Kept.
- **niwt broadening "plural niwwt; …".** The plural is not a new sense, but the idiom niwwt nḥḥ "the necropolis" is, and it is what U66 uses. Kept.
- **U78 "Tjenu" without (?) in `l`.** This matches the published sinuhe-03 (u44, u55). Kept.
- **`say`** was checked for every word in 47–89. ms·kwi `meskwi` follows the published ꜥḥꜥ·kwi `ahakwi`, and ḫsf·tw `kheseftu` follows wḥm·tw `wehemtu`. No change.

## Pass 2 reconciliation (orchestrator)
- ḫrt / ẖrt: pass 2a keyed U7 ḫrt (ring Aa1 spelling; ẖrt is written with T28 in every published use), pass 2b keyed U60 ẖrt by the default rule it was given. Both found one word; 2a's sign argument adopted: U60 moved to ḫrt (morph, gloss, note), the ẖrt broadening dropped as unused. scripts/pass2_reconcile.py. The glosser's __doubts__ block removed (each item answered in review-2a/2b).
