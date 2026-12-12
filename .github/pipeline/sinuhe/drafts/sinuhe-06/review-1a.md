## Pass 1 (a): units 0–25 and the top-level fields

Reviewer pass 1a covers units 0–25 of units.json: packet words w0–w183, Maspero p. 20 l. 3 – p. 21 l. 10. It also covers the top-level titleEn, part and about. Units 26–67 belong to the other reviewer, and nothing in them was touched.

Every word was checked against the packet: its signs, Maspero's transliteration and his French, the readers' UNSURE notes, and third-pp20.json / third-pp21.json where a sign was doubtful. Renderings were checked against conventions.md, ../ani/conventions.md and the published sinuhe-01 to sinuhe-05.

All edits are made by script, in place: `scripts/pass1_review_a.py`.
- Each replacement asserts its old text (and, for glyphs, the old role and tr).
- The script asserts that the sign codes and their order are unchanged.
- It asserts that units 26–67 are exactly as loaded and that the top-level keys are unchanged, so it can run before or after the other reviewer's script.
- The path comes from the env var `UNITS_JSON` and defaults to the real units.json.

The script was first run on a scratch copy, where all assertions passed. It was then run on the real units.json, and the result was byte-identical to the scratch result. That run raised one validator warning: the U15 note was 1667 characters, over the 1600 limit.
- Before anything else could touch the file, I checked that units.json still matched the scratch result and then restored the file byte for byte.
- I shortened the U15 note in the script and tested it on scratch again.
- I then ran it on the real file. That is the run that counts, and its result is identical to the scratch result.

On the real file, `selfcheck.py` reports:
- signs 1440 in the units, the packet and the established file alike;
- self-check errors: none;
- validator: 0 errors and 0 warnings;
- multi-sense lemmas without a morph gloss: none.

The list of lemmas not in known-lemmas.json is unchanged (51). U24 and S18 are now in the sign glossary, so the validator no longer complains about U24.

NB: after this script runs, `words-1.spec` and `units_text_1.py` are behind units.json. Do not rebuild units.json from them.

### Major

Every major item is wording that echoes a remembered modern translation. Each was rebuilt from the grammar and `l`.

- **unit 3 · l, i, n.**
  - Wrong: "The commander there, who was in charge of the patrol, sent a message to the Residence to make it known" reads as the remembered wording, almost word for word.
  - Done:
    - `l` "… who-was · over · the-men-of-the-rounds · … · cause · that-one-know". m-sꜣ is "at the back of", and pẖrt is "the men who go the rounds" (Maspero "litt. les hommes qui font la ronde"). rḫ·tw is the sḏm·f with impersonal tw.
    - `i` "The commander there, the one over the men of the rounds, sent a message to the Residence to have it known."
    - The note follows `l`, and its label for rḫ·tw now says "impersonal tw, 'that one know'".
- **units 11–12 · i.**
  - Wrong: "someone came to summon me. / four men to come for me and four men to go with me (?)" had two problems. "came to summon me" is remembered wording. U12 also opened in lower case after a full stop.
  - Done:
    - U11 "…, one came calling to me," follows iw·tw iꜣš n·i, which `l` has as "one-came · calling · to-me".
    - U12 "four men coming and four men going (?), leading me to the palace." follows s fdw m iwt, s fdw m šmt.
- **unit 14 · i.** "The king's children were standing in the gateway (?) to meet me." is now "The king's children stood in the gateway (?), there to meet me (lit. making my meeting)." The new wording keeps ḥr irt ḫsfw·i visible.
- **unit 16 · i.** "on the great throne" is the remembered wording, and `l` has "the-seat · great" (Maspero "le grand siège"). It is now "I found His Majesty upon the great seat, in a recess (?) of electrum."
- **unit 19 · l, i, gloss.** "I was like a man seized by the dusk" is remembered wording. It is now `l` "taken", `i` "I was like a man whom the dusk has taken." iṯi is "take, seize". The gloss of iṯw is now "'taken, seized'".
- **unit 25 · i, n.**
  - Wrong: "after roaming (lit. striking) the foreign lands and making your flight. Old age has fallen upon you" has three problems:
    - "roaming" and "has fallen upon you" are remembered wording;
    - "your" is not in the Egyptian (wꜥrt has no suffix);
    - the house has ḥwt tꜣ as "tramping".
  - Done: `i` "having tramped (lit. struck) the foreign lands and taken flight. Old age has set upon you;". hd is "attack, fall upon". The note's "'having made (your) flight'" is now "'having made flight', fled".

Count: 6.

### Minor

- **unit 4 · l, n, gloss (grammar label).**
  - Wrong: in rdi·in ḥm·f iwt imy-r …, the draft read iwt as an infinitive, "caused the coming of" (?). After rdi, the caused verb stands in the subjunctive sḏm·f, and iwi forms that with t (iwt), with imy-r as its subject.
  - Done: `l` "then-caused · His-Majesty · come · an-overseer · …". The note and the gloss now say this. `i` already had "had … come".
- **unit 6 · glyph tr.** O35, the bolt on legs, in sbt·i had tr sb. sinuhe-01 and sinuhe-04 give O35 tr **zb**, because the bolt keeps z by the house rule. It is now zb. The reading and `say` keep s.
- **unit 15 · l, i, n (house rendering).**
  - Wrong: ꜥ-ẖnwty is "the inner chamber" in sinuhe-01 and sinuhe-04, in known-lemmas, and in half 2 here (U67). The draft had "the private apartments". Also, `i` "had brought me" did not match `l` "who-led".
  - Done: `l` "to-the-inner-chamber"; `i` "The companions who had led me to the columned hall were putting me on the way to the inner chamber."; the note was changed to match.
- **unit 18 · glyph role/tr, gloss, n.**
  - Wrong: in wšd·i, the lizard I1 had tr š. In sinuhe-05 (p. 18 l. 2), Maspero's waterskin šd was also coded as a lizard and was given tr šd.
  - Done:
    - I1 is now phon **šd**, and D46 is now comp d (it was phon d);
    - the gloss and note say that the sign is read as the type's form of šd (?), and that Maspero's ouâshadou has an ꜥ that the signs do not give.
- **unit 20 · n, gloss (grammar label).** The t of stꜣt was offered as "an infinitive ending, or a stative ending". A stative with the masculine bꜣ as its subject would end in ·w, not t. The note now gives the infinitive (?) and says why the stative is ruled out. The gloss was changed to match.
- **unit 25 · n.**
  - Wrong: the note said "The king's sentence goes on in the next half …; the unit boundary falls between two clauses." That is pipeline talk, which must not appear in a published note.
  - Done: it now says "The king's words go on with pḥ·n·k iꜣwt 'you have reached old age'."
- **say (3 words).**

  | Word | Was | Now | Why |
  |---|---|---|---|
  | ꜣtp·t | atpet | atepet | e between consonants in the stem |
  | wꜣwt-ḥr (U2, U6) | Wawet-Horus | Waut-Horus | sinuhe-02 has wꜣwt `waut` |

  The drafter asked about wꜣwt-ḥr. Horus keeps its settled name. The U2 note now says "said Waut-Horus (wꜣwt is said waut, as in sinuhe-02)".
- **about (top level).** It now uses the house renderings:
  - "the royal children" is now "the king's children";
  - "the inner apartments" is now "the inner chamber".

Count: 8.

### Style

- **unit 6 · i.** "who had come following me" came straight after U5's "following him", and `l` has "behind-me". It is now "who had come behind me, escorting me to the Ways of Horus."
- **unit 7 · i.** It now ends with ";" instead of ".", because U8 opens in lower case ("and every craftsman …").
- **unit 10 · i.** "mixing and brewing (?)" is now "mixing (?) and brewing (?)", as `l` has it. Both infinitives are doubtful: this is the drafter's least certain 5.
- **unit 13 · n.** The note now opens "Maspero p. 21 l. 1." Its `ln` 1 is on a new page.
- **unit 15 · n (the coordinator's Aa28 question).** The tr **ty** for the slim upright coded Aa28 (w116) is right:
  - sinuhe-01 and sinuhe-04 write this word with the pestle U33, tr ty;
  - Maspero's âkhounouîti ends in -ti;
  - Aa28 writes qd elsewhere (in Qdm), which this word cannot have.

  The note now says that the sign is read ty and that Aa28 is only the nearest shape (?). To keep the note under the 1600-character limit, "(D37 by sense, the house rule)" was shortened to "(D37 by sense)". Half 2's w399 has the same reading and should keep it.
- **unit 21 · i.** "that I might know life from death" read as a purpose achieved. It is now "my heart was not in my body for me to know life from death." The rḫ·i depends on the negative clause.

Count: 6.

**Total: major 6, minor 8, style 6.**

### Checked and left as they are

- **titleEn and part.** "The Story of Sinuhe — The homecoming and the audience" and "(Maspero pp. 20–24)" are right. The text runs from p. 20 l. 3 to p. 24 l. 1, and both follow the convention. The rest of ABOUT matches the units of both halves.
- **Numbers.**
  - The four strokes of both "s 4" groups (w86, w90) are role num, with tr fdw on the first stroke and `say` `fedu`. No figure appears.
  - sp-sn (w81) has Z15A as num sn, `say` `sep-sen`, as in Ani.
- **O34.** The bolt has tr z everywhere in scope: ṯsw, s (three times) and ṯs.
- **Restored signs.** All agree with the packet's footnotes, including the drafter's choice to leave V2 D54 A1 of stꜣ·i unmarked (fn 2 names only S29 X1 F51 G1). The iṯ-tꜣwy emendation (fn 7) is noted with no mark, which is right.
- **The drafter's least certain readings.** All are kept with (?).
  - **ḥḏ·n·tf (U11).** It is kept with the unexplained tf, as sinuhe-02's n tf. The house "When the land grew light" is kept.
  - **dm·n·i (U7).** The verb is doubtful, but the sense "called … by his name" rests on m rn·f, whatever the verb is. So `i` was left without (?), and the gloss carries it.
  - **ḫm·n wi (U17).** It is kept with (?). I did not reword "I did not know myself": it is the only literal rendering of ḫm·n(·i) wi.
  - **ḫnmw (U18).** "breathing hard (?)" follows Maspero's sense. Any other sense, such as "pleasant", would come from outside the signs, so it was not offered.
  - **šbb ꜥtḫ (U10).** Kept, with (?) now on both words.
- **Splits and joins** (rḫ·tw, ḫr-nswt, ḏd·in ×2, fꜣ·n + wi, iꜣš + n·i, stꜣw + wi, n + tf, and nn n kept whole). All are accepted, and the q layouts support them.
- **Lemmas.**
  - bꜣḥ is kept apart from bꜣḥwt;
  - stꜣ for V2 follows sinuhe-05;
  - tni is used for ṯni, as in sinuhe-05;
  - ·kwi is said `kwi`, as published;
  - fꜣ·n is said `faen`, like sinuhe-02's siꜣ·n `siaen`.
- **Remembered wording checked and left.** These lines follow `l` word by word, and any literal rendering would give them:
  - U2 "I halted at the Ways of Horus";
  - U13 "I touched the ground with my forehead between the statues (?)";
  - U17 "stretched out on my belly";
  - U21 "my heart was not in my body" (the sinuhe-02 house line);
  - U22–U24 (ḏd·in ḥm·f …; ṯs sw imi mdw·f n·i; mk tw iw·ti).
- **iw "and" (U8).** It was left as it is. Unlike in sinuhe-05, the morph gloss here says "here of a circumstance, 'and'", so `l` agrees with it.

### For the coordinator

- **Aa28 = ty (w116, and w399 in half 2).** The reading is confirmed (see Style). Both halves should keep tr ty with the "nearest shape" wording.
- **The lizard read as šd (U18).** This follows the sinuhe-05 precedent. If the owner wants the lizard sign looked at again on the page, p. 21 l. 6 is the place.
- **ḫnmw (U18).** It is still the least secure sense in my range. A second look at the page will not settle it, because the problem is the grammar, not the sign.
