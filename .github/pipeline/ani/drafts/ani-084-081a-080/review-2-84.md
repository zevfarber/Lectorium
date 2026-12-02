# Review 2 — Spell 84 (spec_A.py w0–w123, spec_B.py w124–w238) and its glossary entries

Second pass. Every unit was re-read word by word: roles and tr against the reading, readings against the packet's signs and Budge's transliteration, grammatical labels, `l`, `i` against `l`, Budge-isms, how sure each reading claims to be, and house consistency. That consistency was checked against the published parts by search: D37 di/dd, sṯꜣ, Tatenen, ḥnty, grg with U17, sk with V28, mꜣꜣ, mꜣ·kwi G1+U1, wi, ḏd in, imyw-ḫt, ẖrt-nṯr, kꜣri, nmtt, wsḫt, ḥꜥy, dr, iwnw/wnw. All 17 changes from review 1 were checked and are accepted. After the edits, `build.py` is OK for both specs and `check.py` reports problems 0 for both. No lemma was added or removed.

## Unit changes

1. spec_A unit 6 · n (w41 wsḫt) · minor · The spelling w-s-ḫ-t + cup W10 + house (coded O1, approximate) is the one the published address (125-address, unit 75) reads as wsḫt 'broad hall, court' (known lemma). The note offered only 'breadth' and did not say it was a doubtful choice. · The note now says 'breadth' is how the word is taken, gives the alternative 'I have made a broad hall for my strides', and marks the reading as doubtful. The reading and lemma are unchanged.
2. spec_A unit 18 · n · style · "'The place of truth' is the hall of judgement" overclaimed. · Changed to "may be".
3. spec_A unit 19 · i · style · `i` "and I enclose her" did not match `l` and the note: ḥr + infinitive is "while enclosing". · Changed to "…in truth, enclosing her (?) by night."
4. spec_A unit 20 · n · style · "The Sleeper is probably the dead god, Osiris" overclaimed. · Changed to "may be … the text does not say."
5. spec_B unit 3 · n · minor · The note said "the same signs are 'rejoicing' in Spell 15", but Spell 15 writes ḥꜥꜥwy with two ꜥ (015-b 35, 015-d 21). The exact spelling ḥ-ꜥ-y + A28 is in Spells 133 (unit 13) and 134 (unit 2). · Now reads "the same signs write the verb of rejoicing in Spells 133 and 134."
6. spec_B unit 4 · n · style · "the falling wall shows what the word means": the print shows an upright wall with knobbed sides (coded O36) with a man pushing it, and the note itself says so earlier. · Changed to "the wall and the man pushing at it show what the word means."
7. spec_B unit 15 · n · style · "The nest set at the edge of the sky is where the sun rises" overclaimed. · Changed to "may be".
8. spec_B unit 19 · n · style · "ḏt·f … the same spelling as ḏt 'everlastingness' … here with the stroke rather than the land sign" contradicted itself. · Changed to "spelled like ḏt 'everlastingness' in line 16 but with a stroke in place of the land sign."

Units: major 0 · minor 2 (1, 5) · style 6 (2, 3, 4, 6, 7, 8).

## Glossary changes (gloss-fixes-84.json; gloss.json not edited)

G1. hb · style · "sense in some contexts doubtful" is a remark about one text, not about the lemma ('ibis' is not doubtful). · Removed.
G2. __broaden__ wsḫ · minor · The new sense "wsḫt, breadth" was stated without doubt, although the same spelling with the house classifier is the known lemma wsḫt 'broad hall, court'. · Now "breadth (?)"; the entry says that the spelling also writes wsḫt 'hall', and the example carries (?). The old entry is kept whole.
G3. __broaden__ iꜣwt · minor · "old age" had no (?). The unit takes this sense as doubtful ("old-age(?)"), and Budge has 'the old man'. · Now "old age (?)".
G4. __broaden__ ḫꜣꜥ · style · The grammar term was missing from the added sense. · "(verb; …" added.
G5. __broaden__ spd · minor · The sense and the example contradicted each other: "those who are ready, prepared" (intransitive) against "'who make ready the moment'" (transitive). spd is a verb of quality. · Now "those who are ready (plural participle …); perhaps also 'who make ready' (?) (spdw ꜣt (?); Budge …)".
G6. __broaden__ ḥḥ · style · The trailing "); nb ḥḥ 'the lord of millions (of years)'" sat inside the new 'eternity' sense, but it belongs to the old sense 'million'. · Restructured as a separate " · in nb ḥḥ 'the lord of millions (of years)', a title of gods".

Glossary: major 0 · minor 3 (G2, G3, G5) · style 3 (G1, G4, G6).

Checked and left as they are: ꜥb, ḥkꜣ, ḥnskt, inq, inḥ, mꜣs, mꜥn, ḥꜥpp, spw, iꜣd, šꜥwt; and in __broaden__, šnt, grg, dšr, nhp, sḏr, ḫmi, ḥwn, nbw, ḫwi. Each broadening starts with its known entry copied whole. Doubtful senses carry (?), names carry Budge's spelling, and none of them is pinned to a line. In gloss.json, iꜣd and hb no longer have the "said of the speaker" / "in Spell 84" wording that the spec HINTS still have. The HINTS only feed new-lemmas.txt.

## Considered and refused

- **A unit 11, nw with t coded p:t but not in the reading.** This is the same kind of gap review 1 fixed in twri. Here the note says outright that the t is unexplained (a possible nnwt is mentioned as a guess), and the reading Nu is a deliberate, flagged choice. Writing the t into the reading would claim a word that is not known. Kept.
- **A unit 10, the second w in ḫw·n·i is p:w but not in the reading.** The published address (125-address, unit 93) codes and reads it the same way. This is house consistency. Kept.
- **A unit 18 / B unit 2, n sḏm·f translated "I do not …" ("in a general sense"), while A unit 22 and Spell 85 use "I have not …".** n sḏm·f can carry a past or a general or future sense. Both of these clauses read naturally as general, and the label says so. Kept. (For the lead: the 085 note's wording "says what did not happen" is narrower.)
- **A unit 16, `l` "our-face" against `i` "our faces".** ḥr is a collective singular, and the English plural is the natural rendering. Kept.
- **B unit 20, ḫwi with Z4 coded p:i where other words code Z4 as y.** The reading follows the lemma ḫwi, and the name is flagged as doubtful. Kept.
- **B unit 14, C11 coded l:ḥḥ where most parts code it n:ḥḥ.** 017-f codes it l:ḥḥ too, so the house is mixed. Kept.
- **B unit 0, D37 D37 as p:d p:d while A unit 8 has D37 p:di.** Both match the house (dd in 017-f, 018-b, 134; di·tw elsewhere). Kept.
- **Budge-isms and remembered phrasing.** None found. "Lord of millions (of years)", "the Imperishable" and "those who do not know perishing" (in the known sk entry) are house wording.

## top.py "about" (report only; not edited)

It has been revised since review 1, and the claims review 1 objected to are gone. What remains: "the spell ends with the Osiris whose name the scribe left blank, his body in Heliopolis". The spell actually ends after that, with "those who are with Khui, upon the Mound of the West" and the obscure word hb 'ibis (?)'. "Near its end" or "closes with" would be accurate. The rest of the Spell 84 sentence matches the units: heron, the beings with the knife, the aged and the spirits, the stairway, striding to his town, the gods he knows, Nu, Shu of primeval time, the creator of darkness, lord of millions of years, the unseen nest and the unbroken egg.
