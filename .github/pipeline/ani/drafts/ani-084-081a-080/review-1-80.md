# Review 1 — spec_C.py (Spells 81A and 80, w239..w407)

Reviewer pass 1. Checked every word's roles and tr against its reading, every reading against the signs and Budge's
transliteration, every grammatical label, `l` against the Egyptian, `i` against `l`, rubric notes, joins and splits,
the Aa2 placeholder, and house consistency, by grepping the published ani-*.json and known-lemmas.json.
After the edits: `build.py spec_C.py`: OK, 27 units, 170 words. `check.py spec_C.py`: problems 0. The new lemmas
are unchanged (smdt, sšn, wḫꜣ, šrt, ꜥrq), so no HINT was added or removed.

Counts: major 0 · minor 11 · style 2.

## Changes

- unit 17 (w360-w366) · l, i, n · minor · mꜣꜥt is written with the roll and a stroke, not the goddess's classifier. The published parts render that spelling as "truth" or "what is right" (Spell 78 has exactly U1 U15 X1 Aa11 Y1 Z1 as "the truth") and keep "Maat" for the goddess. l/i had "Maat is in my body". · Now l "(iw) · truth · (is)-in · my-body · …", i "Truth is in my body, and the turquoise and faience of her months.". The note says why and that the goddess may still be meant; "'her' may be the Eye, the moon, or truth (Maat)".
- unit 2 (w259 ḥwt-ḥr) · roles · minor · the second X1 was `p:t`, but the reading ḥwt-ḥr has no second t (the note itself says it is not read). The published Hathor (ani-079-087-088-082) has `D2 p:ḥr … X1 c:t`. · Now `l:ḥwt c:t d p:ḥr c:r c:t d`. The note says the second t repeats the t of ḥwt.
- unit 3 (w260 iry·i) · n · minor · the note called it a plain sḏm·f and said nothing of the two reeds, which may write the y of the prospective. · Added that iry·i may be prospective ("I shall make") and that the present is kept because it suits the speech.
- unit 5 (w275 rdit) · n · minor · the note labelled rdit "the participle", but with its t the form is the infinitive or a feminine participle. The drafter flagged this as a doubt. · The note now names both forms. It says the sense "who gives" is secure and the form is not. The reading and the translation are unchanged.
- unit 8 (w293-w295) · i · minor · l "who-lights · in · the-darkness" became i "who lights up the darkness". That dropped the m and made kkw the object. · i is now "who gives light in the darkness".
- unit 8 (w297 rḥty) · n + BROADEN rḥwy · minor · the note said the two goddesses "are not named" and offered no candidates. The feminine dual rḥty "the two (female) companions" fits Isis and Nephthys, and this unit is about magic that raises the fallen one at Abydos. · The note and the BROADEN now say "perhaps Isis and Nephthys", with the reading still called doubtful.
- units 11-15 (w315, w323, w328, w338, w347) · l · style · the opening iw was missing from l. The house writes "(iw)" in l (about 40 units in the published parts). · "(iw) · " was added at the head of each l.
- unit 18 (w367-w373) · l, n · minor · l had "(is) · my-field · there". The note on wḏbw·f did not consider ḫsbḏ (masculine, the noun just before it) as the antecedent of ·f. · l is now "(iw) · my-field · (is)-there · …". The note adds ḫsbḏ, or a loose ·f for the field, as possible antecedents, and the sense stays doubtful.
- unit 14 (w343 ḥryw) · roles · style · D2 was `l:ḥr`. The house ḥry/ḥryw has `p:ḥr`. · Changed to `p:ḥr`.
- unit 21 (w382 swt) · n · minor · the note said the old independent pronoun swt is the subject before ḥḏ, "it is bright". In the classical language an independent pronoun as subject takes a participle (a cleft, "it is it that is bright"), not an adjective or a stative. · The note now gives two readings: swt as a cleft, or sw as the dependent pronoun used as subject before the stative, as in the later language, with t added or a stative t. It keeps "it is bright" and the doubt.
- unit 24 (w392-w396) · i · minor · "…, for they were weary" added a causal "for". bꜣgꜣy·sn is a sḏm·f of circumstance (l "weary-they"). · i is now "…who had hidden their faces, they being weary."
- unit 24 (w394 imnw) · roles, n · minor · W24 was `p:nw` and Z7 `c:w`, which spells imnnw(w) against the reading imnw. The published Spell 78 imnw has W24 `c:n` and the w `p:w`. · Now `p:i p:mn c:n c:n p:w d d`. The note says the pot nw is a second complement n.

## Findings considered and refused

- Title of 80, rdit with t: kept as "who gives" (see the change above). Reading it as an infinitive, "making transformation into the god, giving light", is no better English and no better sense.
- Title of 80, kkw with no m: the note already says m is supplied, as Budge supplies "[in]", and gives the object reading. l marks "(in)". Nothing to add.
- w254 šrt: M17 has tr `i` that the reading šrt does not carry. The writing is š-r-i(-t). The HINT and the note say so, and the reed stands in the signs. No better reading of the signs.
- w312 ḥtp·n·i: R4 is `l:ḥtp` with complements. Both `l` and `p` occur in the house (ani-001-b and ani-015-b have `l`), so it was left.
- w301 ḥkꜣ (reading) under lemma ḥkꜣw: the house has the same pairing (ani-023-024). Left.
- w305 split ḫr | itf: other parses were considered: ḫrt·f, a sḏmty·fy "who shall fall", it·i "my father". None is better supported. The note already offers it·i and calls the whole clause doubtful, and states the split. Left.
- w303 D35 read as the preposition n "for" rather than the negation: the published parts read D35 as n in both functions, and the negative gives no sense here. The note says this. Left.
- w314 sḫꜣy·f as "one whom he remembers": this is better than Budge's "I have remembered him", because ink comes before the verb and the suffix after it. The drafter's grammar is sound. Kept.
- w262 wḫꜣ·i "I seek": M12 with ꜣ and D54 is the normal writing of wḫꜣ. The second ḫ as a complement is defensible, and the note calls the reading doubtful. Kept.
- units 13 and 15, "n ii smdt nt ḥb" rendered "before … had come": n sḏm·f reads literally "had not come", and the note says it is taken as a clause of time. The i order "the festival of the fifteenth day" against l "the-fifteenth-day · of · festival" is an English idiom with the same sense. Left.
- unit 17, the mfkꜣt / ṯḥnt / ꜣbdw·s line: no parse is clearly better than the drafter's (apposition after "in my body"). The doubt is stated. Only the mꜣꜥt rendering was changed.
- w373 wḏbw "banks": wḏb is "riverbank, shore" in known-lemmas, so "banks" is better than Budge's "furrows". Kept.
- w375 / w402 ḥmt with two W24 for the t: t is supplied in the reading and the W24s are classed det. The note says what the signs are. Not a clear scribal slip that only one reading allows, so no "The papyrus writes X; read Y". Left.
- unit 22 ꜥšmyw "crocodile-forms (?)": this follows the house ꜥšm "form, image of a god" (ani-044 ꜥšmw) with the crocodile classifier. It is marked doubtful. Kept.
- unit 25 mꜣꜣ·sn wi ir·tn: the join of w399+w400 is stated, and ir·tn matches the house (ani-078-a). The "and" in i "at me, and at you (?)" was considered. It coordinates the two things looked at and adds no sense, so it was left. "Regarding you" (going with what follows) is already in the note.
- unit 26 "I am a woman. I have not let you hear about it.": the signs are clear (N41 + B1). The n sḏm·f and r + infinitive analysis is sound, and "about it / about her" is given. Kept.
- w298 imy after the dual rḥty (no imyty): this is too small to burden the note. Left.
- w393 Aa2 placeholder: already flagged plainly in the note of unit 24. No change.
- Rubric: units 0, 1, 5 and 6 all say red. Units 1 and 6 say ḏd in is red and the name black. Correct per the packet.
- Names and formulas: "Said by the Osiris (, the scribe) Ani (, true of voice):", Hathor, Horus, Thoth, Seth, Hu, Iah, Nu, "(Twice.)" and "Taking the form of …" all match the published parts. Spell cross-references were checked: Hu in Spell 85, Seth with O39 in Spell 83, mfkꜣt with ꜥ in Spell 15, sšd·n·i in Spells 78 and 89, bꜣgꜣ in Spell 78, ꜣbḏw with S34 in Spell 17.
- No Budge-isms and no remembered modern phrasing were found in l or i.

## top.py "about" (for the lead; not edited)

- "Maat's own champion": nothing in Spell 80 says this. The text says truth (or Maat) is *in her body* (unit 17), and that phrase is now rendered "truth". This claim should go.
- "the pure lotus that comes forth from the light": unit 2 has "from the Radiant One (?)", which is doubtful. "from the light" is acceptable only loosely. Something like "that came forth from the Radiant One" would be safer.
- The rest holds against the units: Spell 81A is the shortest; "lights the dark" (units 19-22) and "lifts up the fallen" (units 9 and 24) are supported; and Spell 80 does end "I am a woman".
