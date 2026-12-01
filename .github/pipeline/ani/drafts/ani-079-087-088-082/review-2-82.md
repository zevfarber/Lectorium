# Review 2: Spells 87, 88 and 82 (spec_C w197–w258, spec_D w259–w401, top.py)

Build: `python3 build.py spec_C.py spec_D.py` OK (C 12 units / 62 words, D 26 units / 145 words). `python3 check.py spec_C.py spec_D.py` reports 0 problems.
Units/about: 0 major, 11 minor, 4 style. Glossary: 0 major, 4 minor, 5 style. Glossary corrections are in `gloss-fixes-82.json`, and the matching HINTS/BROADEN in spec_C/spec_D were updated. The set of lemmas used is unchanged.

## Changes: units and about

- top.py · about · minor · The about said Spell 79 has Ani "sitting on the throne of Ra and rising like the god whom Nut bears". The units say he *appears* on the throne of Ra (B 5), sits on his seat in the horizon (B 6), and is *exalted as* that god (B 9). · Changed to "appearing on the throne of Ra and exalted as the god whom Nut bears every day".
- top.py · about · minor · The about said "with the tongue of Ptah and the throat of Hathor". That is Budge's "is of Ptah". The unit (D 16) reads m "as": "my tongue is as Ptah". · Changed to "his tongue as Ptah and his throat as Hathor".
- D 5 (w286–w289) · i · minor · The i spelled out "An abomination, an abomination". The house renders sp sn as "(Twice.)" in `i` as well: all 16 published occurrences do, including the parallel in Spell 124 #6. · Changed to "An abomination (Twice.): I do not eat it." The note now says "as in the published parts".
- D 6 (w290–w294) · n / i · minor · The note did not cite the published parallel, Spell 124 #7, bwt·i pw ḥs n qq·i sw "my abomination is filth: I do not eat it". That parallel supports the reading the draft takes, that pw resumes bwt. · Added the parallel to the note. Removed the "(?)" after "filth" in i, to match 124 (the glossary keeps the doubt on ḥs).
- D 2 (w271) · n · minor · ḥnqt is read with an n that has no sign, and the note did not say so (Review 1 refused this). A reader comparing the reading with the signs needs it. · Added "(its n not written)".
- D 10 (w316) · n · minor · The note stated "the imꜣ-tree is a tree of Hathor". Nothing in the grammar supports that, and the only link is this sentence. · Changed to "imꜣ is the name of a tree". The doubt is kept.
- D 11 (w325) · i · minor · The i said "grain-offerings (?)", the l said "grain(?)", and the gloss says "grain, corn". The i added a sense that the word does not carry. · i now reads "grain (?)".
- D 12 · n · minor · The closing sentence, "Fine linen is what the gods wear", was not in the text: dꜣiw is only "a garment (?)". · Changed to "The dead man is dressed as the gods are dressed."
- D 15 (w347) · n · minor · nt was labelled the feminine genitive with no comment, but its noun ꜣw is masculine. · The note now says the agreement is off: either nt is carelessly written or a feminine word is meant, and the agreement is not certain.
- D 17 · n · minor · The closing sentence "The father of the dead man, as Osiris, is the creator's heir" was unsupported speculation. · Changed to "Who 'my father' is is not said."
- D 22 (w384) · i · minor · "Geb refreshes me" supplied an object that is not written, without brackets. The note says no object is written, and the l has none. · i now reads "Geb refreshes (me) with cool water; he gives me his crowns."
- C 11 (w258) · n · minor · The note did not say that the same R22-first writing of the town is in Spell 77 (ani-086-077 #12), where it is read ḫm "Letopolis". · Added "as the same writing is read in Spell 77".
- D 19 (w370) · roles · style · snḏ was coded `l:snḏ`. Published practice for G54 is `p:snḏ` (11 against 3), including Spell 78 (078-a #5). · Changed to `p:snḏ d`.
- C 4 (w223), C 8 (w242) · n · style · The notes called U15 "the arm-like sign for ꜥ". The packet describes a low flat sign. Review 1 fixed this wording in the BROADEN only. · Changed to "the low flat sign U15 for ꜥ".
- C 9 (w244) · n · style · "the spelling of the word for 'fish' as a kind" was unclear. · Changed to "write the plural or collective rmw 'fish'; after ink, and with ꜥꜣ 'great' after it, taken as one fish".

## Changes: glossary (gloss-fixes-82.json)

- swri · top-level · minor · The entry said "written s", which is true only of Spell 82 (S29). Spell 79 (spec_B w163) writes the bolt. An entry shared by both must be general. · "written with s (the folded cloth or the bolt) and the swallow wr …". The spec_D hint matches. spec_B's own hint differs; it was not edited.
- imꜣ · top-level · minor · "a tree of Hathor (?)" was taken from this one line, "here written" pinned the entry to a line, and the entry did not say why the reading is doubtful. · "a kind of tree, the imꜣ-tree (?) (noun; written im with two strokes and no tree classifier; the reading is doubtful, as the same signs spell imy 'which is in'; Budge …)".
- ꜥwꜣ · broaden · minor · The sense "robbery" is a doubtful inference (the unit notes say so), but the entry stated it as certain. · "robbery, plunder (?) (noun; the sense is doubtful; …)".
- ksi · broaden · minor · There was no grammar label. The entry described the legs, which appear in only one of the two writings. · "also ksnw (?), bowing, homage (noun; written with the pot nw and the coil w, with the bowing man as classifier; … the pot nw is unexpected; …)".
- sḥk · top-level · style · The parenthesis gave no grammar label, and it gave a code (U15). · "(verb; written s-ḥ-k with a low flat classifier; …)".
- sḫm · broaden · style · There was no grammar label and no sense. · "also ḫm, Letopolis (?) (place name; written with the emblem ḫm first and no s: perhaps the short name of the town, or sḫm with its s dropped; Budge reads it Seχem)".
- smꜣmw · broaden · style · The sense came after the spelling, there was no grammar label, and the entry gave a sign code. · "also smꜣm, leafage, foliage (?) (noun; written with the plant sm and the hair as classifier; …)".
- ḥty · broaden · style · There was no sense, no grammar label, and a bare "classifier coded F36 (approximate)". · "also ḥtyt, throat (?) (noun f.; written with a second t and an animal head on a shaft as classifier; …)". The known entry's doubt is kept.
- wꜣḥ · broaden · style · There was no grammar label. · "(idiom; …)".

## Checked and refused

- **Review 1's claim that "published sḏm·tw·f is `p:t p:w` (54 of 54)".** This is wrong: the published parts have 58 `p:t` against 30 `s:·t` (for example 043 #3, nḥm·tw `s:·t s:w`). The `p:t p:w` that Review 1 chose is still the majority form, so it was left.
- **"Sekhem" in l/i for the reading ḫm (C 11).** Spell 77 renders ḫm as "Letopolis". Here the two parallel lines (C 10, C 11) name the same town, and the note explains the reading, so "Sekhem" is kept in both lines for the repetition. The note now cites Spell 77.
- **C 8, "brought" in l against "carried off (my prey)" in i.** Considered again. ini "fetch" covers this, and the note marks the clause as doubtful. Left.
- **Double reed y coded `p:y p:y` (w242) against `p:y c:y` (w325, w330, w353).** Both forms are published (101 and 10 occurrences). Left.
- **D 20, "(my)" in l/i taken from Budge's "[my]".** It is a single bracketed supplement and the note says where it comes from. Left.
- **r·f split as r + ·f.** All 12 published occurrences do the same. Left.
- **ifdw "from ifd 'four'".** Consistent with ifdw "four". Left.
- **ḏd in "the infinitive" (D 1) against "the verb" (C 1).** Both are correct. Left.
- **Rubric and restored signs.** Rechecked. Every one is stated: (247,5), (376,0), (377,5), (383,2), (393,4–5). Rubric: C 0, 1, 5, 6 and D 0. In D 0 the name ptḥ is black.
- **Cross-references cited in the notes.** All verified against the published files: Spell 26 ꜥm with Z11; Negeg-wer with W11 in Spells 59 and 54; ḫnn in Spell 77; m-mꜥ in Spell 15; R22 in the place of Aa13 in Spell 1's sḫm.
- **say "sureni" (D) against spec_B "sewri" for the same verb.** These are inconsistent. By the rule (w → u) "sur-" is right. spec_B is not mine to edit, so this is flagged to the other reviewer.
- **Coordinator check, genitive n.** Every genitive in spec_C/spec_D already uses lemma `ny`: w347 nt, w381 n. Lemma `n` is used only for the negative (w288, w292, w297) and the preposition "to" (w359, and n·i at w386 and w388). That matches the published n·i and the known `n` entry ("a second word of the same spelling: the preposition 'to, for'"). spec_C has no free genitive n. No change.
- **Coordinator check, swr·n·i (w270).** The first sign is S29, the folded cloth, not O34 (the packet notes "no bolt O34 here"), so `p:s` is right. No change.
- **qbḥ and r broadens.** Not changed in this review.
