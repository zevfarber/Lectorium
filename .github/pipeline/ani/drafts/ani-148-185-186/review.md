# Review — ani-148-185-186

## Pass 1 — units

The file was edited in place by script (json load/dump, indent 1, ensure_ascii=False). Glyph codes and their order are
unchanged: the 737-sign sequence still equals the packet's (checked by script after the last edit), and every word's
morph indices still cover its glyphs exactly once. No words were joined or split. Units are numbered from 0 in
`sentences` order. Word numbers (wN) are the packet's.

### Changes

| Unit | Field | Severity | What was wrong | What was done |
|---|---|---|---|---|
| S21 (w160) | reading / say / glyphs / morph / l / i / n | major | The signs were divided iry·k wi, "may you make me", with wi (G43 + A40) as the dependent pronoun. The note itself said "make me their seat" is not good Egyptian. wi cannot name the person something is made for. The same ending V31 G43 A40 was read as the stative ir·kwi in S23 (w178), and as swꜣḏ·kwi in S3. Budge's letters àri-kuà also give the stative. | Reading `iry·kwi`, say `irykwi`. G43 and A40 are now suff w / i, and the morph is ir [0–2] + ·kwi [3–5]. With a transitive verb the 1st person stative is active ("I have made"), and st·sn is its object. l "have-made · I · seat · their · in-front-of(?) · the-necropolis"; i "I have made their seat (?) in the necropolis." The note gives the wish reading and says why it is not taken. It marks ḫnty (W17 alone, used as a preposition) as doubtful. The lemma wi was dropped. |
| S25 (w192) | l / i / n | major | imi·k was labelled "a sḏm·f 'may you cause'", but imi has no sḏm·f of its own (the sḏm·f of rdi is di·f). The positive imi is only an imperative, so that label had no support and the i rested on it. | The word is now read as the imperative imi, the house's spelling with the arm classifier. The note says the ·k is not explained. It gives the other reading, mk "behold" with a reed in front, and notes that no other mk in the papyrus has that reed. l "cause · you(?) · come · they · …"; i "Cause them all to come to you (?), the great as well as the small." |
| S28 (w238) | lemma / l / i / n | major | The word was read as ẖnw "inside" in m ẖnw "among". That leaves the t and the boat classifier unread, and m ẖnw takes no genitive n, yet n follows here. The note's own second suggestion, a crew of rowers (from ẖni "row"), accounts for every sign. | Lemma ẖnwt (new; line added to new-lemmas.txt). l "in · the-crew(?) · of · the-favoured-ones"; i "in the crew (?) of the favoured ones". m ẖnw (Budge "among (?)") is kept in the note as the alternative, with the reasons against it. |
| S28 | l / i | minor | i had "the seat of peace", Budge's English word for word ("The seat of peace"). | l "the-seat · of-rest"; i "the seat of rest". The note already says "the place of rest". |
| S4 (w29) | reading / say / glyph tr / n | minor | The reading was `didyw`, with tr di on each D37, and the note said "with its di doubled". The house reads these signs as ddyw (dedyu): the imperfective participle of rdi with its doubled stem dd, tr d (Spells 1 and 17). | Reading `ddyw`, say `dedyu`, D37 tr `d`. The note names the plural imperfective participle and cites the published parts. |
| S4 (w33) | n | minor | The note said "The papyrus writes ꜣḫtw", but no w is written. The signs are G25 X1 A40 Z3. | "The papyrus writes ꜣḫt with plural strokes; read ꜣḫw". |
| S4 (w30) | n | minor | X4 was called "a round loaf", but X4 is the long loaf. | "a long loaf (X4)". |
| S1 | n | minor | The note ends "lord of the two kinds of eternity, nḥḥ and ḏt", but the text has ḥḥ, not nḥḥ. The doubled nb was explained only as predicate plus title. | "greeted as lord of eternity, ḥḥ, and maker of ḏt". The note now names a plain doubling of nb as another possibility. |
| S6 (w40) | n | minor | The note did not say that one of the two readers saw F22 (the lion's hindquarters, pḥ) where the third reader decided on X1 (packet). F22 would bear on Budge's "thighs". | A sentence on the readers' disagreement and what F22 would imply was added. The word stays untranslated. |
| S9 | n | minor | Claim not supported by the text: the rudders are those "by which the sun's course and the dead man's are steered". | Cut to "one for each quarter of the sky." |
| S11, S12 (w77, w88) | n | minor | The t after tp is not read, but the notes did not open with the misprint formula that the conventions ask for. | They now open "The papyrus writes ḥr tpt; read ḥr tp (doubtful …)". The second note says "again". |
| S12 | l | minor | l "the-temple · of-sand" did not agree with i "the Mansion of Sand". | l "the-Mansion · of-Sand". |
| S16 (w122) | glyph tr | minor | O34 in šmsw had tr `s`. The house rule is that the bolt keeps tr z. | tr `z`. |
| S20 (w153) | i / n | minor | i put in an "and" that the Egyptian does not have ("… and people"). The note did not say that the same signs are read m-ꜥ·tn "with you" in ani-125-address and Spell 44. It also did not say that neither reading fits the singular ·k with which the hymn speaks to Osiris. | i "See, they are with you, as gods … people (?)." The note now cites both house readings, gives the problem of number, and gives the reason m·tn is kept (doubtful). |
| S22 | n | minor | Claim not supported: "The ka's statues receive the offerings brought to it for ever". The text names no offerings. | Sentence cut. |
| S23 (w176, w178) | l / i / n | minor | The note read ir·kwi "I have done", but l showed "…(?)" and i left it out. pḥw was called "a noun or infinitive", but the infinitive of a strong verb has no w. | l "have-done(?) · I"; i "Arriving, mooring … I have done (?) …". The note says the w is unexplained if this is the infinitive, and that it may be a noun "arrival". It cross-refers to the same ending in S21. |
| S24 | n | minor | Claim not supported: "Delay, the boat held back from its mooring, is what the dead man fears." | Sentence cut. |
| S26 | n | minor | sbꜣw: S29 was called "the bolt s", but S29 is the folded cloth. The note also said "the wish every Book of the Dead makes", which overstates. | "the folded cloth s"; "a wish made throughout the Book of the Dead". |
| S27 (w219) | l / i | minor | The note calls wrt "the Great (Land)" doubtful, but l and i carried no mark. | "(?)" added in l and i. |
| S27 (w226–227) | l / i / n | minor | ḥr nfrt was rendered "the beautiful face", but ḥr is masculine and nfrt is feminine, and the note did not say so. | The note says the t agrees with Hathor: the epithet nfrt-ḥr "beautiful of face", written with ḥr first (doubtful). l "face · beautiful-(of)"; i "beautiful of face (?)". |
| S29 | n | minor | ir (D4 D21) was called "the infinitive" without saying that the infinitive of iri is irt. Claim not supported: Hathor "receives the sun at evening" and "receives the vindicated dead into the bark of Osiris". | "the infinitive of iri, whose t (irt) is not written". The last sentence is cut to "With this, the last row of Plate 37, the papyrus of Ani ends." |
| S0 | n | minor | "other copies call it a spell for providing the dead in the next world" comes from outside the packet and is close to a remembered modern title. | Cut. The note keeps "with no red title of its own". |
| S29 | i | style | "the great Neshmet bark". The house writes "the Neshmet-bark" (ani-125-introduction). | i "the place for making the great Neshmet-bark (sail), to ferry the righteous one across (?)." |
| S24 | l | style | l "Ta-meri". The house renders tꜣ-mri "Egypt" in l (ani-125-introduction, ani-125-address). | l "Egypt". |
| S5 (w36) | glyph role | style | G29 in bꜣ was phon. The house has G29 log after R7 (57 times). | role `log`. |
| S11, S12 (w78, w89) | glyph role | style | O6 in ḥwt was phon. The house mostly has O6 log with the X1 complement. | role `log`. |
| S14 (w104) | glyph role | style | G14 in mwwt was log. The house has G14 phon mwt with the X1 complement throughout. | role `phon`. |
| S27 (w225) | glyph role | style | F4 in ḥꜣt·f was log. The house has F4 phon ḥꜣt with the X1 complement. | role `phon`. |
| S28 (w233) | glyph role | style | R4 in ḥtp was log. The house mostly has R4 phon with the X1 and Q3 complements. | role `phon`. |

### Findings refused

- **w6 (N5 Z1 read rꜥ)**: kept. N5 Z1 is the plain writing of rꜥ on these plates. Budge leaves the place blank, and the "(?)" in l and i says the reading is doubtful.
- **w15 irt "maker"**: kept. D4 X1 is read irt with lemma iri in 30+ places in the house. The note already says that the t is not explained in a masculine participle.
- **w24 kꜣwt "cows"**: kept, as doubtful in the sign and clear in the sense, as the note says. The known kꜣt entry is "work, labour". The unit's gloss override for "cow" stands, and the glosser should broaden kꜣt (`__broaden__`), not make a new key.
- **w26 (the A1 after ḥnꜥ)**: kept unread, as det. Budge marks the place (sic). ḥnꜥ·i "with me" gives no sense after "the lord of the seven cows".
- **w40 pḫt·tn**: kept untranslated. Only a sentence on the readers was added (above).
- **w65 pẖr against Budge's rer**: kept. The intestine signs write pẖr. Budge's letters cannot be got from the sign as coded, and the note says that the first sign is uncertain.
- **w104 nṯrw mwwt**: kept as "gods, mothers". The note already gives "mother-goddesses" as the other way to read it.
- **w153 m·tn (mk) against mꜥ·tn**: m·tn is kept, with the house parallels and the problem of number now in the note (above). The house has the same signs both ways. Budge's "the gods who live with you" would tie m-ꜥ·tn to the wnnyw before it, and that leaves sn ḫr·k as a fragment.
- **w178 ir·kwi**: kept. w160 is now read the same way.
- **Hymn lines 6–9 (S23–S24)**: kept as not understood. The l and i show the gaps with "…", and Budge's blanks agree.
- **w219 wrt**: kept as "the Great Land", with "(?)" added.
- **w250 mꜣꜥty**: kept. With pꜣ (masculine) before it, the nisba "the righteous one" fits better than the dual "the Two Truths", and the note gives both.
- **S1 "m nty nb" ("as the one who is lord")**: kept. The construction is doubtful, but Budge's "who art the lord" reads the same words, and the note now gives the doubling as another possibility.
- **S3 "in the vignette of other copies they are drawn and named"** and **S27 "Hathor appears as a cow coming out of the western mountain"**: kept. These are background from the vignettes, not claims about the wording of the text.
- **w45 r nḥḥ split**: kept. Budge's stack of r over n is lost from `q` once the two words are split. That is acceptable, because the note says Budge prints them as one group.

## Pass 2 — units

The file was edited in place by script (json load/dump, indent 1, ensure_ascii=False). Glyph codes and their order are
unchanged: the 737-sign sequence still equals the packet's, every word's morph indices still cover its glyphs exactly
once, and no word was joined or split. All signs, roles, readings and lemmas were checked against the packet, Budge's
letters and the published parts. Words whose readings and signs match a published word were compared by script: they differ from the house only in
two roles that pass 1 set on purpose. Every `say` agrees with the house except wrt "Weret", which is a name here.

### Changes

| Unit | Field | Severity | What was wrong | What was done |
|---|---|---|---|---|
| S21 | n | minor | The note said "with a verb that takes an object the 1st person stative is active". That overstates the rule. The 1st person stative of a transitive verb is often active (rḫ·kwi), but not always. | "is often active". |
| S19 | n | minor | Claim not supported: "the falcon stands for nṯr 'god' in later writings". The packet has no evidence for this. It is the only G5-for-nṯr in the published parts. | The note now says the falcon, elsewhere a classifier of gods, stands here for the word nṯr itself, as Budge reads it (neter, neteru). |
| S27 (w222) | n | minor | Budge reads D4 X1 Z1 as maat, but the reading is irt. The note did not say why it differs from Budge. | Added: "Budge reads maat, another word for 'eye', which these signs do not spell". |
| S1 (w7) | n | minor | m was labelled "the m of predication". In the house that label means the m of iw X m Y (Spell 42). Here the m stands in a greeting with no subject, so there is no clause for it to predicate. | "taken as 'as', naming what the god is". |
| S18 (w140) | n | minor | sbby was called "the participle". The doubled b marks the imperfective participle, and the note did not say so. | "the imperfective participle of sbi". |
| S10 (w67) | n | minor | Budge's letters "sem" for sšm were not mentioned. | "(Budge: sem)" added. |
| S11 (w78) | l / i | style | ḥwt was "temple" in S11 but "Mansion" in S12, the parallel greeting directly after it. Pass 1 set S12 to Mansion. The house uses both words. | l "the-Mansion · of-the-Divine-Images"; i "the Mansion of the Divine Images". |
| S11 (w84) | n | style | iꜣbtt was described as "without the b of its fuller spelling". That reads as if a consonant were missing, but R15 itself carries iꜣb. | "without the b that often follows it as a complement". |

### Findings refused

- **ḥꜣt·f F4 role (S27) and ḥr·sn D2 role (S23)**: the one published occurrence with exactly these signs has `log`. Pass 1 set F4 to phon from the house majority (F4 phon with the X1 complement). D2 phon with the r complement is equally sound. Neither is changed, because no concrete error is involved.
- **iṯy M17 tr y (S19)**: ani-hymn-to-osiris and ani-hymn-to-ra give the two reeds tr i. Here the reading ends in y, which the reeds write, so tr y agrees better with the reading. Kept.
- **ꜣḫw / ꜣḫ·f misprint readings (S4, S8)**: the t is written but not read. Both notes open with the misprint formula and S8 states doubt. Kept.
- **S3 and S27 vignette sentences**: pass 1 kept these as vignette background. No new reason to cut them.
- **S5 i "give (them)" against the note's "may you give" (sḏm·f)**: a sḏm·f addressed to a vocative is a request, and "give" renders it. Kept.
- **S29 "(sail)" in i**: pass 1's wording. The "(?)" and the note carry the doubt. Kept.
- **S24 n (D35 N35) against Budge's àn**: this is the house's plain negation (69 times). It needs no note.
- **ẖnwt (S28)**: pass 1's reading. ẖni "row" is a known house lemma, and doubt is stated in the l, i, note and gloss. Kept.

Count: 0 major, 6 minor, 2 style.

## Pass 2 — gloss

The key set of gloss.json (without `__broaden__`) equals, by script, the morph lemmas in units.json that are not in
known-lemmas.json: isq, mꜣꜥty, pḫt, pẖr, snmḥ, wrt, ẖnwt. The one broadened entry (kꜣt) begins with the known entry whole, followed by " · ".

| Lemma | Field | Severity | What was wrong | What was done |
|---|---|---|---|---|
| kꜣt (`__broaden__`) | entry | minor | "also cow" filed the cow under kꜣt "work" as if it were a sense of the same word. It is a different word with the same spelling, which the house marks "a second word of the same spelling". The entry also ended "written with the ka sign, no ending shown", which belongs to this one line. It cited no Budge spelling, and gave no doubt although the reading of the sign is doubtful. | "… · a second word of the same spelling: cow (?) (noun f.; plural kꜣwt; the feminine of kꜣ 'bull'; Budge: kauit, 'cows')". |
| mꜣꜥty | entry | minor | "'the Two Truths' also possible" did not name the other word. The house files the dual "the Two Truths" as mꜣꜥti (known lemma). | "doubtful: the dual mꜣꜥti 'the Two Truths' is also possible". |

### Findings refused

- **pḫt "a guess"**: this is about Budge's reading, and the house has the same wording (mꜣꜥtyw "a guess"). Kept.
- **isq, pẖr, snmḥ, wrt, ẖnwt**: checked against the units. The grammar is right, the Budge spelling is cited, and the doubt is kept where the units have it (wrt, ẖnwt). No invented forms. ẖnwt's derivation from ẖni rests on a known house lemma. Unchanged.

Count: 0 major, 2 minor, 0 style.
