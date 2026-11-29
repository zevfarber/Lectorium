# Review — ani-124

## Pass 1

Units are numbered from 0 in the order of `sentences`, as in the ani-134 review. The comments in `scripts/spec124.py` count from 1, so U0 there is "# 1 title". I checked all 36 units and all 229 words against these sources: packet.md (signs, Budge's transliteration and English, flags), the established file, conventions.md, known-lemmas.json, the model, ani-133, ani-134 and the other published parts.

A script compared every drafted word with every published word (all `ani-*.json`) that has the same sign sequence: reading, say, roles, tr and lemma. I also grepped the published parts for each reading and lemma in doubt.

I did not change any sign code or the order of the signs, and I did not touch gloss.json. The edits are in `scripts/edit1.py` and `scripts/edit2.py`. These are one-shot string replacements on spec124.py, which is now the edited source, (edit2 only rewords the U2 note that edit1 added), followed by `python3 scripts/build124.py scripts/spec124.py`. `scripts/check124.py` then reports `problems 0`:
- the sequence equals the established file's, 834 glyphs;
- the rubric matches sign for sign;
- the one restored glyph (the A1 of wꜣḏt·i, U3) is kept and its note says it is restored;
- `ln` matches the first sign of every unit;
- morph `g` covers every glyph;
- there are no det with a tr, no empty tr and no `s`/`t`/morph gloss.

What I checked, unit by unit:
- **Signs.** I checked every role and tr against the reading. This covers complements, determinatives, logograms, U15 for ꜥ and U15 as a classifier, and the seated-man suffix. The house agrees on ḏꜣḏꜣt, hꜣy, bꜣ·i, ḏdw, ꜥwy·i, ḫnd·i, ḥnmmt, nrw, rḫ·kwi, iry-ꜥꜣ (U15 as det, as in Spell 146), ink, ꜥpr, ẖnw, šmsw, sšp and sip.
- **Readings.** I checked every reading against Budge's transliteration. Every join and split is stated in its note: qd | n·i, in | n·i (×2), irt | n·i, sṯs | wi, wn | n·i, sꜥry | n·k, iḫmw (from iw + ḫmw), iry-ꜥꜣ and isk | wi.
- **Rubric.** U0 and U1 say red, and U0 says that Osiris stands in black.
- **Scribe's-mistakes rule.** The drafter used it three times. I tested each one, and two were wrong (see Changes).
- **Doubtful readings.** All are said to be doubtful, and the notes lead with the reading aids.
- **Wording.** There is no Budge phrasing in l/i ("saith", "triumphant", "homage", "builded", "endowed", "visible forms" and others were searched). The one remaining word of his, 'proclaim', is under Refused.
- **Names and say-forms.** I checked these against the house: Osiris, Min, Hapy, Busiris/Djedu, Henmemet, Mehet-weret, Sektet, Adjet. The say-forms of sḏm·n·f (…aeni), t, ḥnqt and the suffixes follow the published parts.

There are 3 major, 6 minor and 7 style changes.

### Changes
- U12 · reading, say, lemma, l, i, n · major · The drafter read the morning bark (V26 D46 X1 X1 P3) as a scribe's slip: "The papyrus writes ꜥnḏt; read mꜥnḏt". The house reads exactly this group as ꜥḏt, 'Adjet', in four places in Spell 15 and the Hymn to Ra, and ꜥḏt is in known-lemmas. ꜥḏt is a real name of the bark, so the misprints rule, which is only for one-way slips, does not apply. · The reading is now ꜥḏt / Adjet, with roles p:ꜥḏ c:d p:t c:t d and lemma ꜥḏt. l and i now say "the Adjet-bark". The opening sentence of the note is cut. The note now says that the reading follows the signs and that the bark is also often named mꜥnḏt.
- U16 · lemma · major · nw 'those' (U19 W24 G43) had the lemma nw. In known-lemmas, nw is "Nu, the primeval water · to look, see", so the build would gloss the demonstrative as Nu. The house writes this demonstrative group under nn ('these, those … also written nnw': Spell 17, Spell 1, the 125 address). · The lemma is now nn. The reading stays nw, as the signs give it. The note names it as the demonstrative nw 'these, those' (the house's nn).
- U21 · l, i, n · major · iw r ir wsir sš ꜣny mꜣꜥ-ḫrw was taken with the Osiris Ani as the subject of the infinitive: "they are for the doing of the Osiris Ani … to deal with". A noun after a transitive infinitive is normally its object, and ir + object + mꜣꜥ-ḫrw gives a plain sense: "to make him true of voice", followed by "at the head of the year" in U22. l also had "(they-are) · for · the-doing" and "(of)-Osiris". · l is now "… · whom-he-passes(?) · (iw)-(they) · to · make · the-Osiris · the-scribe · Ani · true-of-voice". i is now "…they are to make the Osiris, the scribe Ani, true of voice (?)". The note gives r + infinitive with its object, keeps the drafter's reading as the alternative, and still calls the sentence doubtful.
- U2 · l, i, n · minor · "My ba has built" gave the iw + sḏm·f the force of a past (Budge's tense, 'Hath builded'), while the note called it a sḏm·f after iw. Also, l had "(statement)" where the house writes "(iw)". · l is now "(iw) · builds · …". i is now "My ba builds a dwelling (?) for me in Busiris,". The note says the form is a present.
- U8 · reading, say, lemma, n · minor · ḥtpt was read from R4 X1 Q3 X4 Z2. R4 X1 Q3 is the plain writing of ḥtp, so the final t of ḥtpt has no sign. Budge has ḥetepau, and Spell 147 reads the same group as ḥtpw (lemma ḥtp). · The reading is now ḥtpw / hetepu, with lemma ḥtp. The note says the plural w is not written.
- U14 · l, i, n · minor · i had "my glorifying (?), with the White Crown there". The "with" had no ground in l or the note, and the note's "(is) there" left ḥḏt im as a clause standing alone. · sꜣḫ·i is now taken as a sḏm·f with ḥḏt as its object. l is now "so · doing · for-me · (that)-glorify · I · the-White-Crown · there". i is now "So let it be done for me that I may glorify (?) the White Crown there,". The note keeps the drafter's reading (infinitive + "the White Crown (is) there") and Budge's as alternatives, and says none is sure.
- U18 · n · minor · ḫr 'before' is written with T28 (ẖr), and its glyph tr is ẖr, but the note did not say that the sign stands for ḫ. · The note now says that T28 stands for ḫ, as in the house's ḫr with T28 in Spell 18.
- U25 · reading, lemma · minor · T28 D21 X1 Y1 Z2 'portion' was read ḫrt (lemma ḫrt, 'condition, state'). Its glyph tr was ẖr, and the house reads the same group as ẖrt in the 125 address. ẖrt 'what belongs to someone' is in known-lemmas. · The reading and lemma are now ẖrt. The say stays kheret, and the note is updated.
- U31 · n · minor · The note opened "The papyrus writes rṯ; read rmṯ: the m is left out." r + ṯ with the classifiers is the ordinary short writing of rmṯ, and the house reads it so without comment (Hymn to Osiris, Spell 125). The misprints rule does not apply. · That sentence is cut. The note now says this is the usual writing, without m.
- U1 · l · style · "said · by · Osiris". The house writes "the-Osiris" for Wsir N in l. · Changed to "the-Osiris".
- U5 · l · style · "(statement)". · Changed to "(iw)", as the house writes it.
- U13 · l · style · "(statement)-I". · Changed to "(iw)-I".
- U19 · l · style · "with · Osiris · Ani". · Changed to "the-Osiris".
- U21 · l · style · "(of)-Osiris". · Changed to "the-Osiris" (part of the U21 change above).
- U25 · l · style · "(statement) · the-portion · of-Osiris". · Changed to "(iw) · the-portion · of-the-Osiris".
- U33 · l · style · "Osiris · Ani". · Changed to "the-Osiris".

### Refused
- U12 · "The papyrus writes in n·t; read in n·i". I tested whether this is a one-way slip, and kept it. Budge prints (sic) by the t and reads n[à]. The next clause, 'and I eat them', needs 'to me'. A feminine participle int agreeing with the barks would not explain the second n. The note already says Budge marks it (sic).
- U8 · iḫmw from Budge's iw + ḫmw, with the chick after the reed not read. I kept it. The house spells iḫmw-sk the same way (M17 G43 at the front, Spell 15). The note says that the second element is not written and that the whole sentence is doubtful.
- U30 · tmꜣmw 'proclaim (?)' is Budge's sense ('I proclaim', 'what he announceth'). I kept it. The word is unknown, l and i mark it (?), and the note says that the sense is Budge's and that the reading is doubtful. No better ground was found.
- U5, U10 and others · ḥr is given as p:ḥr where the house more often has l:ḥr (79 to 12). The house is mixed, and the drafter is consistent within the part, so I changed nothing.
- U24, U35 · ꜣḫ is read without w although G43 is p:w. This is the house's practice (Spell 15).
- U26 · iḥwy is said "Ihy", the god's settled modern name (Budge: Àḥui). There is no published form. It is kept, since conventions allow a settled name.
- U2 · qd·n(·i) as a sḏm·n·f was considered. With bꜣ·i following, it gives no clean sentence, so the drafter's qd n·i bꜣ·i is kept.
- U34 · sꜥr·n·k 'you have presented' was considered for S29 U15 D21 Z4 U38 D54 N35 V31. The two strokes y favour the drafter's participle sꜥry, and the note already calls the sense doubtful.

### For pass 2 (gloss)
- These known lemmas are used in a sense their known entries lack, so gloss.json needs `__broaden__` for each:
  - ꜥḫm, used for ꜥḫmyw 'divine images' (U20). The known entry is only 'to quench'.
  - dhn, used as the noun 'brow' (U28). The known entry is only the verb.
- nn (U16) and ẖrt (U25) are now used. Both are already known.
- The new lemmas are unchanged by this pass: dšr, iḥy, iḫ, iḫmw, mrwt, mꜣmꜣ, r-mꜣꜥ, skꜣ, smꜣmw, tmꜣmw, ḫnt, ꜥrꜥt.
