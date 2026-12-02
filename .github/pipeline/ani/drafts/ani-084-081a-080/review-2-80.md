# Review 2 — spec_C.py (Spells 81A and 80, w239..w407) and its glossary entries

This is the second reviewer pass. It rechecked every word's roles and tr against its reading, every reading against the signs and Budge's transliteration, and every grammatical label in the notes. It also checked l word by word, i against l, the continuation fragments, doubt marking, and the house forms, by grepping the published ani-*.json and known-lemmas.json. The accepted changes from pass 1 were checked and all of them stand (hꜣy, imnw, ḥwt-ḥr, mꜣꜥt "truth", swt, "(iw)" in l, and the rest).

After the edits, `build.py spec_C.py` gives OK, 27 units, 170 words, and `check.py spec_C.py` gives problems 0. The new lemmas are unchanged (smdt, sšn, wḫꜣ, šrt, ꜥrq).

Counts:
- Units: major 0 · minor 6 · style 1.
- Glossary: major 0 · minor 3 · style 1. The corrections are in gloss-fixes-80.json, and the matching BROADEN texts in spec_C were changed so the two files agree.

## Changes: units

- **Unit 3 (w261 hꜣy·i) · n · minor.** The note called hꜣy "the infinitive of hꜣi". The infinitive of this 3ae-inf verb ends in t: the house writes hꜣyt "going down" in Spells 1 and 17, and hꜣy·i has no t. The note now takes it as a noun from hꜣi, the object of iry·i ("my descent"). It says the infinitive would have t, and that hꜣy·i may instead be a second sḏm·f, "I go down".
- **Unit 3 (w262 wḫꜣ·i) · l, i · minor.** The note calls the reading doubtful, but the doubt was not shown in l or i. l is now "seek(?)-I" and i is now "I make my descent; I seek (?) him for Horus." The rest of the sentence reads acceptably: who "him" is is left open in the note, and n is the dative "for".
- **Units 7 and 8 (the run 7 → 8 → 9) · i · minor.** Unit 8 ("who gives light in the darkness, …") and unit 9 ("for raising …") are fragments that continue unit 7. But unit 7 and unit 8 each ended in a full stop, so a full stop came before a lowercase fragment. The house closes the earlier unit with a comma when the next one continues it (about 190 such units in the published parts). Unit 7's i now ends "keeper of his front," and unit 8's i ends "of my utterance,". With this, 7–9 read as one sentence.
- **Unit 8 (w302 tp-rꜣ·i) · n · minor.** The note said tp-rꜣ·i "follows ḥkꜣ wr as a genitive with no n written" as if that were regular. With the adjective wr between the two nouns, a direct genitive is irregular and n would be expected. The note now says so and offers apposition, "great magic, my utterance", as the other reading. l and i are unchanged.
- **Unit 13 (w329 sšd·n·i) · n · minor.** The note called the coil w (Z7) "a classifier". A w is not a classifier. The house sšd·n·i (Spells 78, 89, 147) has no w, and Budge reads seśeṭu. The note now says the coil w is not read (Budge: seśeṭu). The role stays det with empty tr, the house practice for an unread sign.
- **Unit 13 (n ii smdt) · n · minor.** The note gave only n sḏm·f "had not come", which it then took as a clause of time. It now also offers n sḏmt·f, "before … had come", with the t of iit not written. That form is the regular one for "before", and it supports the i "before the festival … had come". The house uses this form elsewhere.
- **Unit 4 (w270 sḫt) · n · style.** The note described M20 as "a tuft of reeds over water". The sign is reeds growing from ground. The note now reads "a clump of reeds on a strip of ground".

## Changes: glossary (gloss-fixes-80.json, `__broaden__`)

- **rḥwy · minor.** gloss.json had "perhaps two goddesses (?)", but pass 1 had changed the spec_C BROADEN and the note to "two goddesses, perhaps Isis and Nephthys (?)". The fix entry is the known entry copied whole + " · " + the current spec_C BROADEN text.
- **sšp · minor.** The example "sšpt m kkw 'she who lights up the darkness'" made kkw the object and dropped the m. Pass 1 had already corrected this in unit 8's i. The example now reads "'she who gives light in the darkness'", and the same change was made in the spec_C BROADEN.
- **ꜥšm · minor.** The entry had "beings in crocodile form, enemies of the light (?)". "Enemies of the light" comes from the background sentence in the note, not from the word, so it is an invented meaning. The entry also had no grammar term. It is now "beings in crocodile form (?) (plural noun; Budge: āśemi, 'the destroyers')", in both the spec and the fix file.
- **iwty · style.** The words "of the Eye" in the example pinned the entry to this line. They were removed, leaving "(m iwty·s 'in its lack'; doubtful; …)", in both the spec and the fix file.

The fix-file entries were checked: each one equals the known-lemmas entry + " · " + the spec_C BROADEN.

## Findings considered and refused

- **Gloss ꜥrq:** gloss.json reads "to bind, tie on (verb); also band, girdle (?) (noun; …)", and the HINT has no "also". This is harmless wording and the doubt is kept, so no change.
- **Gloss smdt, sšn, wḫꜣ, šrt, sꜣt, bgꜣ, swt and iꜣkb:** the grammar terms are right, doubts are kept as (?), and Budge's forms are given. The broadenings copy the old entry whole. None of them invents a sense. No change.
- **Double reeds tr i i vs y y (iry·i, hꜣy·i, ꜣny vs rdy·i, sḫꜣy·f, iꜣkbyw, ꜥšmyw, bꜣgꜣy·sn):** both codings are frequent in the house (297 and 110 instances). Left.
- **sšp tr šsp on O42 with reading sšp, and s + šsp in the s-spellings:** this matches the house (Spells 22, 85, 124, 147). Left.
- **wi coded Z1 d + G43 p:w:** the house wi has G43 p:w + A1 d, and the stroke here stands for that seated man. Left.
- **Unit 25 "They looked at me, and at you (?)":** the "and" is the translator's. Treating ir·tn as the particle ir "as for you" going with unit 26 was considered. The note already offers "regarding you" with what follows, so the change was not needed.
- **Unit 26 "I am a woman. I have not let you hear about it.":** the signs are clear, and n sḏm·f "have not let" is right. rdi + r + infinitive is flagged as unusual in the note, and "about her" is offered. Left.
- **Unit 9 "the fallen one, the father (?), who fell":** the repetition is literal, and the split ḫr | itf and the doubt are stated in the note. Left.
- **Unit 10 sḫꜣy·f "one whom he remembers" as a passive participle with the doer as a suffix:** this is a sound analysis. The relative form is equally possible and gives the same English. Left.
- **Unit 14 "because of the Old One who is with him (?)":** "who is" is supplied in i only. It is marked (?), and the note says the join is unclear. Left.
- **Unit 18 "along its banks (?)" for m:** acceptable English for "in its banks", and it is marked (?). Left.
- **Unit 21 swt:** the two readings are both hedged after pass 1. Left.
- **Budge-isms and remembered phrasing:** none found in l or i.
- **Say forms (wekhai, Rehty, Abedju, Iah, nety, weserui and the rest):** they agree with the rule and the house. Left.

## top.py "about" (report only, not edited)

- "the pure lotus that came forth from the Radiant One": the reading of ꜣḫw is doubtful (i has "(?)"). The about states it plainly, so a "(?)" or "the Radiant One (?)" would be safer.
- "In Spell 80 he becomes the god who gives light in the darkness, who lights the dark, raises the fallen and the weary mourners": this is supported by units 5, 9, 19–22 and 24, and "I am a woman" is unit 26. The "Maat's own champion" claim that pass 1 flagged is no longer present.
