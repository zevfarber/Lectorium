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
