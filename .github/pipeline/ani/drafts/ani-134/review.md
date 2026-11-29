# Review — ani-134

## Pass 1

Units are numbered from 0 in the order of `sentences`. I checked all 33 units and all 274 packet words against the packet, the established file, conventions.md, the model, ani-133 and the published parts. A script compared every word with every published word (all `ani-*.json`) that has the same sign sequence (reading, say, roles, tr, lemma) and with every published word of the same reading (say). I did not change any sign code or the order of the signs, and I did not touch gloss.json. After editing, all of these checks pass by script:
- the JSON loads, with the same shape (indent 1, no `s`/`t`);
- the concatenated sign sequence equals the established file's (899 glyphs);
- every `q` indexes its word's glyphs exactly. No word was joined or split in this pass, so every q is unchanged;
- morph `g` covers every glyph of every word exactly once;
- every det has an empty tr, and no other role has an empty one;
- the `ln` of every unit matches the line of its first word;
- rubric flags match the established file glyph for glyph.

Every unit with rubric words says in its note that the papyrus writes them in red (U0, U4, U17, U22, U24–U32), and says which words are black. Every join and split is stated in its note:
- joins: šꜥd·n, ḥsq·n, m-ꜥb, nb·f (with its repeated pair), ms·n, rnn·n, irt·n·sn, mꜣꜣ·n·sn (×2), ḫr·n·sn, n·sn;
- split: ḏd | mdw.

The drafter's coined names were checked against the published parts:
- These match the house: Khepri (ḫpri, 5 places), Apep (ꜥꜣpp, 147-b and hymn-to-ra), Geb, Shu, Tefnut (018-a) and Atum for the spelling tm (015-a, 017).
- These were wrong and are corrected below: Nebet-hut (house: Nephthys), Suty (house: Seth, 017-d and 074-…) and henmemet (house: henememet).
- Inerty has no published form. It is kept and said by rule.

There are no major findings. The changes are 11 minor and 17 style.

### Changes
- U8 · l, i, n · minor · ḫpdw·tn was rendered as a verb, 'you fall (?)', which is Budge's sense. It stands in exact parallel with tpw·tn 'your heads' of the line before (heads r pt m ꜣpdw, ḫpdw·tn r tꜣ). The note said only that the word is unknown. Also, i had "cattle" where l has "small-cattle". · Taken as the noun ḫpdw 'hinder parts, buttocks (?)' with ·tn 'your', and '(go)' supplied. l is now "your-hinder-parts(?) · to · the-earth · …". i is now "your hinder parts (?) (go) to the earth, and (you) are put (?) upon the earth as small cattle, as fish." The note gives the parallel, keeps Budge's verb reading as the alternative, and calls both a guess.
- U17 · l, i, n · minor · m Wsir … was taken as the m of predication, 'as the Osiris', and the second m as 'in the bark'. But the subject is ·tn 'you' (plural), so 'You destroy them, as the Osiris Ani' makes the addressed beings the Osiris Ani, which gives no sense. · Both m are now 'from', as Budge also has at the second m. l is now "… · them · from · Osiris · scribe · Ani · from · the-bark · …". i is now "You destroy (?) them, (keeping them) from the Osiris, the scribe Ani, (and) from the bark of his lord, Ra-Horus." The note says why 'as' is ruled out.
- U22 · i, n · minor · i had "in favour (?) through the Great Crown". 'Through' is Budge's bracketed supply ('[through]'), and the signs show no preposition. · i is now "he being in the favour (?) of the Great Crown". The note says wrrt is taken as a direct genitive.
- U23 · l, i, n · minor · i "Vindicated is the Osiris Ani …" kept the shape of Budge's sentence ("Victorious is Osiris Ani"). Also, l showed the written particle in as a supplied word, "(is)". · i is now "The Osiris Ani, true of voice, is vindicated against his enemies, …". l now has "is(?)" for in. The note now says the English gives the loose construction as a plain statement.
- U18, U25 · say (nbt-ḥwt) · minor · "Nebet-hut" was coined. The house says Nephthys (5 places: 017-b, 017-e, 017-f, 018-a, 125-address). · Both are now Nephthys.
- U19 · say (swty) · minor · "Suty" was coined. The house says this exact spelling as Seth, with lemma stẖ (017-d, 074-008-002-009-132-010). · Now Seth. The note keeps "(Budge: Suti)".
- U3 · say, glyph role/tr (ḥnmmt), n · minor · The say "henmemet" was coined, where the house has "henememet" (015-b, 044-…). The coding (N8 log ḥnmmt, X1 comp t) differed from the house's (N8 phon ḥnmm, X1 phon t). · Now say henememet, N8 phon ḥnmm and X1 phon t. The note is reworded to match.
- U20 · glyph role/tr, morph, say (mn·ṯi), n · minor · The draft's morph for mn was not contiguous (mn [0, 1, 3], ·ti [2, 4, 5]), with the first loop as suffix ·ṯ and the second as comp ṯ. Spell 15 (015-b) codes this same six-sign group differently: V13 det, Y1a det, V13 suff ·ṯ, M17 suff i; mn [0–3], ·ti [4, 5]; say menetji. · Now coded as 015-b, with say menetji. The note says it follows 015-b.
- U13 · say (pr) · minor · pr 'who comes forth' was said "per". Conventions: prj is `peri`, and per is only the house. The house says this same group peri in 5 places. · Now peri.
- U15 · reading, say (tn) · minor · The reading tn, said "ten", gave the spelling, not the word meant. The lemma is ṯn, and the house reads the same three signs ṯn, said tjen (001-b). · The reading is now ṯn and the say tjen. The note still says it is written tn.
- U6 · i · minor · i "who would destroy (?)" added a modal that l ("destroy · they") and the note (sḏm·f) do not show. · Now "the destroyers (?) who destroy (?) the bark of Ra."
- U1, U4 · i · style · Both had "within his bark", which is Budge's word ("within his boat"). l has "who-is-in". · U1 is now "Hail to you who are in his bark, rising (Twice.)!" and U4 is now "Khepri, who is in his bark: he has felled Apep."
- U1, U4, U28 · say (wiꜣ·f) · style · "wiaf" did not follow the house, which has "wiaef" (3 places). · Now wiaef.
- U22, U23 · say · style · "iuf" and "kheftyuf" did not follow the house, which has "iuef" (10 places) and "kheftyuef" (018-a). · Changed.
- U1 · say (ind) · style · "ined" did not follow the house, which has "inedj" (015-a, 015-b). · Changed.
- U2 · say (s) · style · "se" did not follow the house, which has "es" for this group (023-024, 029-…, 043-…). · Changed.
- U14 · say (n·k) · style · "enek" did not follow the house, which has "nek" (017-f, 125-address). · Changed.
- U15 · say (šfšft) · style · "shefsheft" did not follow the house, which has "shefshefet". · Changed.
- U2 · glyph role (C11 in ḥḥ) · style · It was coded log. Every published word of this sequence codes it num (015-c, 017-b ×3, 022-072). · Now num.
- U0, U28 · glyph role (N14 in dwꜣ) · style · It was coded log. The house codes N14 for dwꜣ as phon in all 36 places. · Now phon.
- U18, U25 · glyph role (Q1 in ꜣst) · style · It was coded phon. The house codes the seat in Isis's name as log ꜣs (12 places, against 1 phon). · Now log.
- U27 · glyph role (Z9 in sḏt) · style · It was coded phon. The house codes it as log sḏ (125-address ×4). · Now log.
- U8 · glyph role (S39 in ꜥwt) · style · It was coded log. The house codes it as phon ꜥwt (018-b). · Now phon.
- U23 · glyph tr (first X1 in nṯrt) · style · Its tr was "ṯ" with role comp. The sign is t, and the house codes this same group with comp t (026-030b). · Now t.
- U29, U32 · glyph role/tr (W24 in sqdd·f, sqdd), n · style · The pot was coded phon nw but said to be not read. Spell 15 codes the pot in this same word as a classifier (015-d), and U23's ḏꜣḏꜣt in this part does the same. · Now det with an empty tr. Both notes say it is not read and is coded as in 015-d.
- U9 · n · style · The note on in (W25 + n) gave only 'by'. The house reads these two signs as ini 'bring' in 5 places. · The note now gives ini as possible.
- U19 · i · style · i "who drives back" did not match l "who-repels" or the lemma ḫsf 'repel'. · Now "who repels".
- U25 · l · style · "of · newness" was Budge's English ("newness"). The house (133) has "new". · Now "of · new".

### Refused
- U5 in 'O' as the vocative i written with n (lemma i, reading in). The signs give in. The note calls the spelling unusual, and no other reading suits the start of an address. Kept.
- U6, U9, U17 ḫmi 'destroy (?)', a new lemma beside the known ḫm 'not know'. The ticked upright (O36 approx) may be the ḫm sign, and the note says so. 'Not know' gives no sense against the bark. The rendering carries (?). Kept.
- U2 m mrr·f 'at what he wishes'. 'As he wishes' is equally possible, and both come from the relative form, so this is a choice, not an error. ḏd is left untranslated with "(ḏd ?)" and a note. Kept.
- U10 prt·f has the second t coded comp t, though it repeats a uniliteral, not a multiliteral. The note says it is not read. The rule's other choice (phon t) changes nothing in the reading. Kept as drafted.
- U20, U22 wrrt with the coil Z7 coded phon w, not in the reading. 133 codes the coil in wrrt the same way (phon w, not read). Kept.
- U12 i "cut them down" for ḥsq "cut off" (l). The English sense of slaughter is right, and "cut them off" would mislead. Kept.
- U21 rt as rmṯ 'people (?)', and the lone r after numeral 14: both are called doubtful in the note. Kept.
- U23 ḏꜣḏꜣt with W24 det: identical to 133. Kept.
- U26 ḥknw with N35 phon (015-d has comp): n is uniliteral, so either code is defensible. The custom morph gloss for the oil and the note on the classifier of praise are right. Kept.
- U29 "The one who does it (?)" for wnn ir·f sy: the note says the construction is not clear. Kept.
- U31 sisnw read as the ordinal, and nt before masculine ḥb: both are flagged in the note. Kept.
- U32 sqdd read as the infinitive 'sailing' rather than Budge's bark name: the signs are the same as the verb's in line 21, and the note says why. Kept.
- U18 "living of heart" and U20 "established" are close to Budge ("living of heart", "stablished") only because they are the literal words (ꜥnḫ ib, stative of mn). Kept.
- U9 ḏꜣyw/ḏꜣyt with M17 phon y (015-a has i): the reading has y. Kept.
- U17 "The papyrus writes nb·f … twice; read nb·f once": a real dittography that only one reading fits. The formula is right. Kept.
- Budge-isms: by script, I found no triumph, saith, homage, thee, thou, hath, behold, fiend, damned, divine, starry, substitute, repeller, plaque, unguent, gore or netherworld in l, i, about, part or titleEn, after the changes above. House renderings agree with the published parts: "the Osiris (the scribe) Ani", "true of voice", "(Twice.)", "ḫnty-colour", "a new bowl (?)".
- Glossary, for the glosser:
  - This pass adds, renames and removes no lemma key.
  - The new keys in the draft are bik, bnꜥnꜥn, dšrw, idn, inrty, m-ꜥb, ḫmi, ꜣpd and ꜣšr.
  - Known entries this part needs broadened:
    - ḫpd: 'hinder parts, buttocks (?)', the noun taken in U8;
    - ḥknw: the sacred oil (U26 carries a morph gloss);
    - ·ti: the 3rd feminine stative, here ·ṯi (U20);
    - st: the dependent pronoun written sy (U29);
    - smꜣyw: also feminine smꜣyt (U19);
    - i: also written in (U5);
    - ḏꜣyw: also feminine ḏꜣyt (U9);
    - psḏ: also the noun psḏt 'radiance' (U2).

## Pass 2

I re-read all 33 units (numbered as in Pass 1) against the packet, the established file, conventions.md, the model, ani-133 and the published parts. I checked every gloss.json entry against the units, the grammar and the packet's Budge spellings. Sign codes and order are untouched. After editing, these checks pass by script:
- both files load, with the same shape (indent 1, no `s`/`t`);
- the sign sequence equals the established file's (899 glyphs), and rubric flags match it sign for sign;
- every `q` indexes its word exactly, morph `g` covers every glyph once, no det has a tr, and no other role has an empty one;
- every word whose sign sequence is published elsewhere matches the house coding. The one exception is U5 in (lemma i), kept as Pass 1 kept it;
- every morph lemma is in known-lemmas.json or gloss.json, and gloss.json has no unused key and no new key that is already known;
- every `__broaden__` value is the known entry, copied whole, + " · " + the new sense.

Units: 0 major, 4 minor, 3 style. Gloss: 2 major, 9 minor, 5 style.

### Changes — units.json
- U6 · n · minor · The note dismissed ḫm 'not know' ("poor sense against a bark"). But 'who do not know the bark of Ra' is grammatical, with ḫm taking a direct object, and it makes sense. · The note now gives that reading as possible. It says why 'destroy (?)' is preferred: the enemy classifier and the slaughter around it.
- U8 · l, i, n · minor · Three problems:
  - Pass 1's "hinder parts" does not follow the house, which renders ḫpdt (017-c) as "hindquarters(?)".
  - The note did not cite that known word, which has the same first three signs and supports the noun reading.
  - It also said the passive's subject is not written, without weighing ꜥwt as that subject.

  What was done:
  - l is now "your-hindquarters(?)" and i is now "your hindquarters (?) (go) …".
  - The note cites ḫpdt (017-c).
  - The note adds that ꜥwt may be the subject ('small cattle are put upon the earth').
- U14 · n · minor · gr was labelled "the adjective-verb". gr 'be silent' is an ordinary verb. · The note now calls it a sḏm·f (or the stative) with idn as its subject after it, and gives the imperative 'be silent!' as possible.
- U24 · i · minor · "standing, with the White Crown on its head" is Budge's sentence ("standing with the white crown upon his head"), and 'with' is not written. · i is now "Words to be said over a great falcon standing, the White Crown on its head,".
- U15 · i, n · style · i and the note had "mighty in dread", but l and the note's own pattern have 'mighty of …'. The house has "great of dread" (043-089-091-092). · Both now have "mighty of dread".
- U26 · glyph role (N35 in ḥknw), n · style · N35 was coded phon n before the pot nw, which gave two n's in the tr chunks of a one-n reading. It is the complement of nw, as the house codes it (015-d). Pass 1 refused this. I overrule that, because comp is the code for a sign that repeats a consonant of the multiliteral sign after it. · Now comp n. The note says "water n as complement of the pot nw".
- U18 · glyph role (G14 in mwt·f) · style · It was coded log, with the complement t after it. The house codes G14 + t as phon mwt (14 places, against 3 log). · Now phon.

### Changes — gloss.json
- inrty · major · The entry had "Budge: Anrut-f / Inerty". Budge prints Ànreti (packet w87). Also, "the two-stone one" was invented, and "the one who comes from it" was pinned to the line. · The entry is now "Inerty, a place (?) written with two house signs as classifiers; perhaps 'the Two Rocks', from inr 'stone' with the dual ending (?) (place name; not otherwise known; Budge: Ànreti)".
- ḫpd (broaden) · major · The broadening added a verb 'fall down, sink', which contradicts the noun taken in U8, and it was pinned to the line ("ḫpdw·tn 'you fall'"). · It now adds "also hindquarters (?) (noun; plural ḫpdw; compare ḫpdt …; Budge: χepṭu, read by him as a verb)".
- ḥknw (broaden) · minor · "an unguent" is Budge's word ("with unguents"). · Now "a second word of the same spelling: ḥknw-oil, one of the sacred oils used for anointing (noun m.)".
- idn · minor · "substitute" is Budge's word ("becometh the substitute"), and the entry had no Budge spelling. · Now "deputy, one who stands in for another (noun m.; also written idnw; from the verb idn 'stand in for' (?); written with the ear sign; Budge: àṭen)".
- ḫmi · minor · The entry had three problems:
  - "lay waste" is invented;
  - "3ae-inf." is not shown by any writing;
  - it did not say that the sense comes from Budge.

  · The entry is now "to destroy (?) (verb; … reading and sense uncertain, the sense taken from Budge: χemi)".
- m-ꜥb · minor · "In the midst of" is not this preposition's sense, and the etymology "ꜥb 'proximity'" was invented. · Now "together with, in the company of (compound preposition, from m 'in'; Budge: em āb)".
- ꜣšr · minor · The entry was pinned to the line ("as in roast ducks"), and it called ꜣšrt a "participle". · Now "to roast (verb 3-lit.); ꜣšrt, roast meat, a roast (noun f.) (Budge: aśert)".
- ꜣpd · minor · "Duck as food offering" pinned the entry to the rubric. · Now "bird, fowl, duck (noun m.; plural ꜣpdw; written with a duck as classifier; Budge: apṭ)".
- ḏꜣyw (broaden, added) · minor · The known entry gives only the masculine, and U9 uses the feminine ḏꜣyt. · Added "also ḏꜣyt, female opponents (noun f. plural; Budge: t'ait)".
- st (broaden, added) · minor · U29 sy is the 3rd feminine singular dependent pronoun. The known entry covers only "it, them", written s-t or s. · Added "also sy, she, her, it (3rd person feminine singular dependent pronoun; written s with two strokes y)".
- ḥsi (broaden, added) · minor · In U22 ḥs is the noun 'favour' (l "favour"), but the known entry has only the verb and ḥsy. · Added "also ḥswt, favour, praise (noun f.; also written ḥs, without its ending)".
- dšrw, bik, bnꜥnꜥn · style · Each was missing Budge's spelling. Also, dšrw's "red blood" duplicated its own "blood", and bnꜥnꜥn's "wash, splash" were guesses. · Budge's spelling is added as he prints it (ṭeśe[r]u, bàk, benānān). bnꜥnꜥn is now "to bathe (?) … the sense taken from Budge".
- psḏ, smꜣyw (broaden) · style · Both are reworded to the house form. psḏt is marked as not the Ennead, and smꜣyt now has its Budge spelling, samait.

### Refused
- ·ti broadening: the known entry already has the 3rd feminine singular written ·ṯi. Not added.
- i broadening (written in): the sense, the vocative, is covered. The spelling is explained by U5's occurrence gloss and note. Not added.
- U10 prt·f, second X1 comp t, and U12 "cut them down": I agree with Pass 1's refusals.
- U29 "The one who does it (?)" against l "does · he · it": the note says that the construction is unclear and that i is loose. Kept.
- U15 is ṯn pw: other analyses are possible ('you are this god' needs an independent pronoun, so it is ruled out). The rendering is tentative and says so. Kept.
