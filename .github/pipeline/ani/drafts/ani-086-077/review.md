# Review — ani-086-077

## Pass 1

Units are numbered from 0, in the order of `sentences` in units.json. Every edit was made by script (json load/dump, indent 1, ensure_ascii=False). Afterwards the file parses, the flattened glyph sequence is unchanged (884 signs), and morph `g` covers every glyph exactly once in every word.

### Changes
- U27 · morph/l/i/n · major · `n sw` was explained as "it is his, it belongs to him", and its morph lemma was `n` (the negative "not"). In n sw, sw is the subject and the owner has to follow it, so it means "it belongs to …". The glossary would also have glossed the word as "not". · Lemma changed to `ny`. l is now "my-body · (is)-buried · belongs-to(?) · it", i is "my body is buried; it belongs (to …) (?).", and the note now explains the construction and says the owner is not written.
- U29 · n · minor · The doubled ꜣny is a slip that can be read only one way, but the note did not open with the required formula. · The note now opens "The papyrus writes ꜣny twice; read it once.", followed by the facts it already gave (red ḏd in, Budge's "(sic)").
- U8 · smi·s glyphs (tr/role) · minor · F36 was given tr `m`. F36 is smꜣ, so it cannot write the m of smi on that reading, and the reed was then marked phon. · F36 tr is now `mi`, taken as the jug mi that the same word has in line 8 (the readers describe the same printed shape), and M17 is now `comp`. The note was rewritten to match.
- U11 · int glyphs (role)/n · minor · The fish K1 already writes `in`, so the reed in front of it is a complement, not a separate phonogram. · M17 is now `comp`, and the note says that the reed and n are complements of K1.
- U25 · wn·i morph · minor · The note takes wn·i as "be, exist", but its lemma was `wn` "open", so the glossary would have said "open". · Lemma changed to `wnn`, and the note now says "a sḏm·f of wnn".
- U34 · l/i/n · minor · iꜣbtt was called "eastern, the feminine nisba" as if it were an adjective on the masculine ḏw. That does not agree. It is the nisba used as a noun "the East", in a direct genitive. · l is now "the-mountain · of-the-East", i is "the mountain of the East", and the note now explains the construction.
- U32 · i · minor · l has "(are)-of", but i dropped the verb ("his wings of green stone"). · i is now "and his wings are of green stone of the South."
- U4 · n · minor · The note called S29 "the bolt s". S29 is the folded cloth, and the bolt is O34. The V28 sentence ("taken as that sign here") was ambiguous. · Changed to "the folded cloth s", and the V28 sentence now says "taken here as standing for the pod".
- U12 · n · minor · Here too S29 was called "the bolt". The note also did not say that the published glossary lists Letopolis under Budge's reading sḫm. · Changed to "the folded cloth s", and a clause was added saying that the reading follows the signs (no s) while the published glossary lists the city under sḫm.
- U1 · n · minor · The note said the swallow mnt "is the same" word as the published mnt "daily". They are different words with the same spelling. · Reworded to "a different word of the same spelling".
- U1 · p · minor · U1 is the title of Spell 86, the first unit of the chapter (U0 is the general heading over all the transformation spells), but it had no `p`. · Set `"p": true`.
- U1 · i · style · "Making the transformation into a swallow." is Budge's English word for word, and it also makes the plural ḫprw singular. · Changed to "Taking the form of a swallow." (l is unchanged).
- U28 · i · style · Same problem: "making the transformation into a falcon of gold" is Budge's "making the transformation into a hawk of gold". · Changed to "Spell for taking the form of a falcon of gold."
- U37 · i · style · "gathered myself together" is Budge's wording ("may I gather myself together"). · Changed to "am joined together", which follows l "am-gathered" and the stative of dmḏ "join, unite".
- U38 · i/n · style · i began with Budge's "entering to Ra" and had "— the passage is garbled" stuck on the end. The note said "Budge leaves these words untranslated", although Budge does translate ꜥq rꜥ. · i is now "going in to Ra, to him who is in (?) my father (?) (the passage is garbled)." The note now names the words Budge leaves untranslated (r imy itf·i) and adds that the footnote's "daily" (rꜥ nb) suggests the sun sign once stood for rꜥ "day".
- U36 · i · style · i said "those of their primeval time", but l says "those-who-are-in". · i now says "those who are in their primeval time (?)".
- U34 · ḏw say · style · The `say` was "djeu". In the same file ḏwt is said "djut", and the model says a final consonant + w as u ("sau", "kheperu"). · Changed to "dju".

### Considered and refused
- U0 · i "The beginning of the spells of making transformations." is close to Budge's English. Refused: it is the plain translation of ḥꜣt m rꜣw n irt ḫprw, and the conventions' own `about` uses it. Budge's word "chapters" is already replaced by "spells".
- U0 · ḥꜣt with U15 as det where t is expected. Refused: the established code stands, and the note already says the shape is doubtful.
- U3 · ink with A1 as det, where the model ink has none. Refused: the sign is printed here, and det is the right role for it.
- U3 · U38 placeholder given to tfy as det. Refused: the note says it is a placeholder and may belong to ḥḏḏt. Moving it would mean re-dividing words on no evidence.
- U4 · V28 log nḏm (the ḥ-cord read as nḏm). Refused: the note already says the reading rests on m and on the sense. I only made the wording clearer.
- U7/U13/U17/U21 · the second U15 in ꜥwy and the U15 after O29 marked det rather than comp. Refused: this matches the model (ani-124 ꜥwy·i, iry-ꜥꜣ).
- U9 · ḫt read as "things", where Budge has a question "How". Refused: no question word is written, and the note says the construction is doubtful.
- U10 · Z1 as suff ·i in iw·i (non-contiguous morph). Refused: this follows Budge's àu-à and the note says so. Non-contiguous g is allowed.
- U12 · Letopolis read ḫm, while the house glossary has the city under sḫm. Refused to change the reading: no s is written. The lemma `ḫm` must be broadened by the glosser (see below), and the note now mentions the house entry.
- U16/U17/U42 · pwy/twy/ḥty with the first M17 phon y and the second comp y. Refused as a change: two reeds write y together. The split is harmless and the build does not depend on it.
- U17 · wꜥb wi against Budge's āb - nuà (N35A as n). Refused: the note gives the reason (N35A taken as a water classifier, wi as the dependent pronoun after an adjective).
- U26 · mk wi ii·wi against Budge's mā - kuà ī - uà. Refused: the signs support it and the note marks it doubtful.
- U30/U37 · stative ḫꜥ·kwi translated "I have appeared" rather than as a wish ("may I rise", Budge). Refused: the stative supports it.
- U39 · ḥms·i "I sit" rather than "May I sit". Refused: a sḏm·f, and both readings are possible.
- U43 · m iry tp·i taken as "as the keeper", against Budge's "over". Refused: the note already says it is doubtful.
- Appendix gap (U27) · checked. It is one sentence, says what other papyri have (the closing direction: whoever knows it comes forth by day in the god's domain) and gives the source. Kept.
- Restorations (U16 n, U23 ·i, U28 rꜣ n) · all flagged `restored` and stated in the notes. Rubrics (U0, U2, U28, U29) · all marked, and the notes say red. Joins and splits · all stated in the notes, and q re-indexed correctly. No change.
- Say names (Seth, Khem, Sekhet-iaru, Neb-er-djer, Benu, Nepri, Hedjedjet, Seketet, Adjet). Not checked against parts outside my reading list. Left as drafted.

### For the glosser (__broaden__): known lemmas used here in a sense the entry lacks
- `iw` (U7): island. The entry has only the particle.
- `ḫm` (U12): Letopolis (place name; Budge: Seχem). The entry has only "not to know".
- `mnt` (U1, U3): swallow (noun f.; Budge: ment).
- `sꜣw` (U6): guardian, watchman (noun). The entry has Sais and the verb.
- `qꜥḥ` (U13): bend (the arm) (verb). The entry has only the noun.
- `psd` (U31): back (noun). The entry has only "to move (?)".
- `sšd` (U30): window (?).
- `int` (U11): harm, calamity (?). Doubtful, taken from Budge.
- `wꜥrt` (U17): region, district (?), with the land classifier.
- `nṯri`, `wꜥb`: the stative senses are already covered. No change.

Lemma strings in units.json that are not keys in known-lemmas.json: tfy, ḥḏḏt, sꜣt, qb, wrš, wpwt, pꜣi, ḫni, dnḥ, ksi, wꜣḥ, npri, ḥty.

## Pass 2

Units are numbered from 0, as in pass 1. All edits were made by script (json, indent 1, ensure_ascii=False). Afterwards both files parse. The flattened glyph sequence is unchanged (884 signs, the same codes in the same order), morph `g` covers every glyph exactly once in every word, and every `__broaden__` value begins with the exact known-lemmas entry followed by " · ".

### Units — changes
- U12 · ḫm morph lemma/n · major · The Letopolis word was filed under the lemma `ḫm`, whose known entry is "not to know". That needed an odd broadening and split the city away from the published glossary, which has it under `sḫm` (run-lead decision). · The lemma is now `sḫm`. The reading stays ḫm, as the signs give it (say "Khem"). The note still says no s is written and now says the word is filed under the house lemma sḫm.
- U36 · imyw glyph M17 role · minor · The reed before Z11 (im) was marked `phon` i, so i was written twice (the same fault pass 1 fixed in int). · M17 is now `comp`, and the note now reads "the sign im (Z11) with the reed and m as complements".
- U39 · l/i/n · minor · ipw (plural of pw) is the near demonstrative "these", not "those" (Budge's àpu "those"). The glossary entry also says "these". · Changed to "these" in l, i and the note.
- U27 · n · minor · The note called the n of n sw "the genitival n", but the morph lemma is `ny`, the genitival adjective, used as predicate. · Changed to "the genitival adjective ny, written n, as predicate, with the dependent pronoun sw as its subject".
- U4 · n · style · The classifier of sty is coded Aa1 (approximate), but the note did not say what sign the scribe probably meant. · Added "perhaps meant for the pustule Aa2, the usual classifier of smells".
- U10 · n · style · rdiw was labelled only "the passive". · Now "the passive sḏm·f".
- U16 · n · style · The note glossed ip as 'reckoned', while l and i have "counted". · Now "'counted, reckoned'".

### Units — checked, no change
- Every glyph role and tr was checked against its reading, and every reading against Budge. The divergences from Budge are all stated in the notes (mk wi, ii·wi, wꜥb wi, sꜣw, ḫsr, šmꜥt, swꜣ, šm for māśem, rdwy for uārt). Apart from U36, no complement or determinative role is wrong. sktt with V28 for sk and S29 as complement matches the published ani-124. ink with W24 for in matches ani-124.
- ln, p, rubric, restored: checked against the packet word by word. Rubric: U0, U2 (ḏd in), U28 (irt…nbw), U29 (ḏd in). Restored: U16 n, U23 ·i, U28 rꜣ n. Every one is stated in its note. Joins and splits (sty·tn, imi | n·i, in | n·i, n | nsrt, sip | n·i, wn | n·i, wꜥb | wi, mk | wi, wꜣḥ | n·i, rdi | n·i) are all stated, and q is consistent.
- No Budge-isms or remembered modern wording in l or i. The vocatives are "O …", there is no "saith", "triumphant" or "homage", and the wishes are taken as statements where the grammar gives no wish.

### Units — considered and refused
- U12 · say "Khem" → "Sekhem". Refused: the run lead lets the reading stay as the signs give it, and say follows the reading.
- U0 · reading n for the genitive after plural rꜣw (nw expected). Refused: the invariable n is a common writing, not a slip that has to be corrected, and the note says nw is written with n alone.
- U8 · reading wpt where the lemma is wpwt. Refused: leaving out w is a normal defective writing, and the note says so. U15 reads wpwt where the w is written.
- U16/U17/U42 · pwy/twy/ḥty say forms. Refused: they follow the published pattern ("awyi", "tawy"), and the rule does not settle w before y.
- U31 · interpretation "seven cubits measured along his back". Left as it is: the note presents it as an interpretation, the translation follows the signs, and Budge has the same sense.

### Gloss — changes
- __broaden__ ḫm · major · The broadening added Letopolis to "not to know". · Removed, because the lemma is now sḫm, whose known entry already has "Sekhem, Letopolis … (Budge: Seχem)".
- __broaden__ wn · minor · The broadening added "to be, exist" to wn. After pass 1, U25 uses `wnn`, whose entry already covers it, and U8's wn "open" is covered. · Removed.
- __broaden__ sꜣw · major · The part uses sꜣw "guardian" (noun, U6). The entry has only Sais and the verb, and the glosser left it out. · Added "also guardian, watchman (noun; Budge: sau, 'guardian')".
- __broaden__ ny · major · The n sw "it belongs to" construction (U27, lemma ny since pass 1) is not in the entry, which has only "of". · Added "also ny sw + noun, 'it belongs to …' (the genitival adjective as predicate, with the dependent pronoun sw as subject; written n sw)".
- __broaden__ wi · minor · The entry has only "object of a verb", but here wi is the subject after an adjective (U17 wꜥb wi) and after mk (U26). · Added that sense.
- __broaden__ bꜥḥ · minor · The entry has "flood, inundate", but U41 uses it of a person, "have abundance". · Added "also to have abundance, be sated (of a person) (verb)".
- __broaden__ iw · minor · The entry says "not translated", but U11 translates iw as "while" (a clause of circumstance). · Added that sense in front of the island sense, which is kept.
- __broaden__ mnt, qꜥḥ, sšd, int, wꜥrt, pꜣwt · style · These were correct in substance. Some were reworded to be general to the lemma (qꜥḥ "the gesture of greeting and reverence", sšd "written with the classifier of a building", int "sense uncertain"). All are checked by script to start with the exact old entry.
- psd · (no entry) · Pass 1 asked for "back", but the known entry already has "back, backbone (noun m.; Budge: pesṭ)". No broadening added.
- tfy · minor · "(demonstrative, 'that one')" did not give the gender or the position. · Now "that (feminine demonstrative, after its noun; also written tf; masculine pfy, pf; Budge: tefi)".
- ḥḏḏt · minor · The entry did not follow the format for names (it was labelled "noun f."). · Now "Hedjedjet, a scorpion goddess (?) (goddess's name; written with the scorpion as classifier; reading and sense doubtful; Budge: het'et'et, 'the scorpion')".
- npri · minor · The grammar was "noun; divine name". · Now "(god's name; Budge: neprà, 'divine wheat')", in the form the published names use.
- ḥty, sꜣt · style · Examples tied to a line were removed (ḥty·i 'my throat', sꜣt rꜥ). sꜣt now says "feminine of sꜣ 'son'".
- wpwt, ḫni, ksi, wrš, qb · style · Added the general notes "the w is often not written" (wpwt), "also written ḫnn" (ḫni) and "(in a place: m)" (wrš). ksi now gives ksw as the infinitive. qb puts "sense uncertain" before Budge's spelling.
- Set check: the lemmas used in units.json that are not in known-lemmas.json are exactly dnḥ, ksi, npri, pꜣi, qb, sꜣt, tfy, wpwt, wrš, wꜣḥ, ḥty, ḥḏḏt, ḫni (13), and gloss.json has one entry for each, nothing more. `ḫm` is no longer used.

### Gloss — considered and refused
- Broadenings for šmꜥ (written šmꜥt "of the South"), ḏw "mountain", mḥ "cubit", wꜣḏ "green stone", hrw "day", iry "belonging to", sḫt "field", ꜣḫ "be a spirit", ḥr "at", m "with/as", ẖr "bearing", ini (passive). Refused: each sense is already in the known entry.
- wpwt etymology from wpi. Refused as unverified: no etymology is given.
