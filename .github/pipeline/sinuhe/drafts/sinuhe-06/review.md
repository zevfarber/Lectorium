# sinuhe-06 review (passes 1a, 1b, 2a, 2b and coordinator)

---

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

---

## Pass 1 (b): units 26–67

Reviewer pass 1b covers units 26–67 of units.json: packet words w184–w403, Maspero p. 21 l. 11 – p. 24 l. 1. Units 0–25 and the top-level fields (titleEn, part, about) belong to the other reviewer. The script asserts that they are exactly as loaded, and nothing in them was touched.

Every word was checked against the packet: its signs, Maspero's transliteration and his French, and third-pp21/22/2324.json. For the two doubtful places, the type itself was checked on the scan (source/raw/maspero1908.pdf, PDF p. 91 = p. 23): footnote 6 and the crowns on p. 23 ll. 1–2. Renderings were checked against conventions.md, ../ani/conventions.md and the published sinuhe-01 to -05.

All edits are made by script, in place: `scripts/pass1_review_b.py`.
- Each replacement asserts its old text. The one flag change asserts the sign and the old flag.
- The script asserts that the sign codes and their order are unchanged, and that units 0–25 and the top-level fields are exactly as loaded. It can therefore run before or after pass1_review_a.py.
- The path comes from `UNITS_JSON`, and defaults to the real units.json.

The script was first run on a scratch copy, and selfcheck.py on that copy gave the same result as below. It was then run once on the real file, and the output is byte-identical to the scratch result. `selfcheck.py` on the real file reports:
- 1440 signs in the units, the packet and the established file alike;
- 68 units and 403 words;
- no self-check errors;
- 0 validator errors and 0 warnings;
- no multi-sense lemma without a morph gloss.

The list of lemmas not in known-lemmas.json is unchanged. This pass adds no lemma.

NB: `words-2.spec` and `units_text_2.py` are now behind units.json. Do not rebuild units.json from them.

### Major

- **unit 61 (w355) sꜣ-mḥy · restored flag on A21, n.**
  - Wrong: both A21 and A1 were flagged as restored. On the scan, Maspero's p. 23 fn 6 reads "ne donne pas le déterminatif [one sign] après le nom propre", and the one sign printed is the seated man with a raised arm. That is the A1 form of this line; it is not the man with the staff.
  - Done: the `restored` flag is removed from A21 and kept on A1. The note now says the footnote prints one sign, so only the seated man is restored, and the man with the staff is in the papyrus.
- **unit 46 · l, i, n, gloss of ·s (sense).**
  - Wrong: m-ꜥ·s "with it (?)" took the feminine singular ·s as "the whole set the children carry". No such noun is written.
  - Done: the last feminine singular person named is the queen (U42 wd·s), so ·s is read as "her (?)":
    - `l` "with-her (?)";
    - `i` "… and their rattles (?) with her (?),";
    - the gloss of ·s is "her (…; here taken as the queen) (?)";
    - the note keeps "it" as the alternative and says why it is weaker.
- **Remembered wording, rebuilt from `l` and the grammar (12 units).** The audience and the children's song are famous passages, and these `i` lines echoed a remembered modern English version. Each was rebuilt to follow `l`:
  - **U35:** "It was not my doing (?); it was the hand of a god." is now "It is not what I did (?); the hand of a god it is, indeed." (is … pw is now rendered).
  - **U36:** "… like the dread that brought about the flight that was ordained (?)" is now "A dread it is, being in my body, like what brought about the flight that was ordained (?)." This follows wnn·s and mi sḫpr.
  - **U38:** "Life is yours (?); what your Majesty does is as he wishes (?)" is now "Yours is life (?); what Your Majesty does is according to his wish (?)." This follows `l` "yours · life" and m mrt·f "according to his wish", and uses the capital of sinuhe-05's "Your Majesty".
  - **U41:**
    - "a creature (?) of the Asiatics" is now "a thing formed (?) of the Asiatics", which follows the gloss of qmꜣ, "a creation, a thing formed". `l` is now "a-thing-formed (?)".
    - "come back" is now "come", because "back" is not in iw.
  - **U44:** "It is not really he, O Sovereign, my lord!" is now "It is not he, in truth, O Sovereign, my lord!". This follows `l` "… in · truth".
  - **U45:** "It is really he." is now "It is he, in truth."
  - **U52:**
    - "The crown of the South (?) goes north, the crown of the North (?) goes south" is now "The White Crown (?) sails north, the Red Crown (?) sails south;".
    - `i` now matches `l`, which already had White/Red Crown.
    - "sails" follows ḫdi / ḫnti with their boat classifiers, and `l` is now "sails-north / sails-south".
  - **U53:** "they are united and joined (?) at the word of your Majesty" is now "they are united (?) and assembled (?) in the mouth of Your Majesty.". This follows `l` "united · assembled · in · the-mouth · of"; "joined" and "at the word of" were not in `l`.
  - **U59:** "Give breath to one who is stifling (?)" is now "Give breath to one who is in lack of breath (?);", which follows `l` and the gloss of itmw.
  - **U62:** "He fled for fear of you;" is now "He made the flight for fear of you;", which follows `l` "made-he · the-flight" and U25's "making your flight".
  - **U63:**
    - "The face of one who sees your face does not grow pale (?)" is now "There is no paleness (?) in the face of one who sees your face;".
    - The note and the gloss read n before a noun, "there is no …", but the draft's `i` had invented a verb.
    - The second line is now "… is not afraid."

Count: 14 (the flag, the referent, 12 units of wording).

### Minor

- **Quotation marks · i (U30, 33, 38, 44, 45, 48, 63, 64, 67).** Half 1 opens the king's speech with a single quote at U24 ("'Look, you have come,"), and the house quotes with single marks (sinuhe-05). The draft never closed the king's speech, left Sinuhe's answer and the children's song unquoted, and used double quotes in U44, U45 and U64–67. Now:
  - the king's speech closes at U30;
  - Sinuhe's answer is quoted from U33 to U38;
  - the children's words are in single quotes in U44, and the king's in U45;
  - the song is quoted from U48 to U63;
  - the king's order is quoted from U64 to U67.
- **U48 · i (`i` against `l`).** "Your arms be turned to good, O king!" added a verb that is not in the Egyptian. It is now "'Your two arms to what is good, O king!", which follows `l` "your-two-arms · to · good" and the dual.
- **U49 · i, n.**
  - Wrong: "set down (?)" contradicted the note, which has the king taking up what the children hold out. A lower-case `i` also followed U48's "!".
  - Done: `i` is now "Put on (?) the ornaments of the Lady of Heaven;", after Maspero's "pose (sur toi), revêts". The note says "set (on yourself), put on".
- **U43 · i (`i` against `l` and the note).** "and the king's children cried out (?) with one voice" invented a verb, while the note reads the adverbial phrase as the predicate. It is now "and the king's children were in a single outcry (?)."
- **U32 · l, i.** "a frightened man" did not match the gloss of snḏw, "a fearful man", and echoed remembered wording. It is now "a fearful man" in both.
- **U27 · i.** "… is no small thing" sat near remembered wording and turned the adjectival sentence round. It is now "Not small is the cleansing (?) of your body.", with the predicate first as in `l`.
- **U67 · i (`i` against `l`).** "to provide his riches (?)" is now "to make ready his wealth (?)", which follows `l` "to · make · his-wealth" and the note.
- **S29 called "the bolt" · n (U36, 39, 41, 53 twice, 55, 58, 65).** The bolt is O34, and these words have S29, the folded cloth. Each one is now "the folded cloth s". U53's restored sign, the one Maspero's fn 2 names ("sans [S29] initiale"), is now "the folded cloth". The real bolts, in sšš, sššt and mꜥs, are untouched. (sinuhe-05 has the same slip in a few notes. It is outside my scope.)
- **U65 · n, glosses of iw and r (grammatical label).** "r + a noun gives the future" mislabels the form, because the future is iw·f r + infinitive. The note and glosses now say that r before a noun after iw·f marks what he is to become, in the same frame as the future.
- **say:**
  - tꜣwy `tawy` is now `tawi`, as in sinuhe-05.
  - ṯꜣyt `tjayt` is now `tjait`, with y → i as in ḥryt `herit`, šnyt `shenit` and mḏyt `medjit`.

Count: 10.

### Checked and left as drafted (the coordinator's points)

- **The menit/sistrum stretch, w282–w290, and the 287+288 join.** Kept.
  - The join sššt·sn with D36 as a classifier that is not read follows Maspero's own quotation (sashashouitou-sounou), and the packet confirms that no owl stands before the arm. The alternative, ꜥ·sn with m unwritten, needs a sign the type does not show.
  - The arm as a classifier of an activity suits Maspero's "jouer du sistre".
  - The (?) flags are in place.
  - The spelling-only treatment (D36 `det`, no tr) differs from mm's arms, which keep tr ꜥ. This is defensible: here the arm is read as a classifier, while in mm it is a phonetic sign that the scribe wrote and does not read. I do not take this as a house conflict.
  - mꜥs·in·sn rests on Maspero and is flagged.
- **m irt·k sp sn, w194–196.** Kept. Both readings are in the note, and neither fits every sign. The sp sn glyphs (O50 log sp, Z4 num sn, `sep sen`) match the Ani shape exactly.
- **The crowns, w312–321.**
  - On the scan, the second sign of w316 is a dark block with a slanting stalk rising from it, which fits F36 (lungs and windpipe) better than any s-sign. The ꜣ complement suits smꜣ as well as sꜣw.
  - smꜣ against Maspero's sꜣw is kept, and the note gives his reading.
  - twt "assembled (?)" is kept.
  - Only the English was changed (U52, U53 above).
- **mḏyt, w264.** Kept. The code V20 gives mḏ, Maspero lists the word as unread, and the reading and sense are flagged (?).
- **The m + pwt split, w328.** Kept. sḥr X m Y needs the preposition. Footnote 3 is only a collation note, and the third reader places its call after the group Q3 G43 X1 G37, without the owl.
- **The name sꜣ-mḥy "Simehi".** Kept. No t is printed, the form is coined on the pattern Sinuhe/Si-, and the gloss carries Maspero's Samahaî/Simahî. The coordinator may still want to log it as a house rendering.
- **fn 6, p. 23.** Changed (see Major): only A1 is restored.

### Findings refused

- **U29, "Do not act so (?)! (Twice.)".** It is close to remembered wording, but it is forced by m + ir + sp sn under the negative-imperative reading. Any rebuild would only reword the same grammar. Left as drafted.
- **U61, "a bowman born in Egypt".** This is literal: pḏty ms m tꜣ-mri, with the house renderings pḏty "bowman" and tꜣ-mri "Egypt". Left.
- **U50 "the Golden One", U54 "Wadjet is placed on your brow", U56 "May Ra … be gracious to you".** These are literal, transparent renderings of the signs. Left.
- **U64 "He shall not be afraid".** This follows n snḏ·f with the house's future n sḏm·f. The n/nn reading of D35 N35 throughout (w186, 190, 217, 374, 382) awaits the owner's ruling and was not touched.
- **ity with two crocodiles (U44), qmꜣ (U41), dꜥbt/ḫꜣt (U27), gr (U30), n ꜥ·f (U64), wꜣḏyt (U54), ḫnt (U60), itmw (U59).** These readings are flagged (?) in their notes and rest on Maspero or on the code, as the notes say. I found nothing in the signs that argues for a different reading.

### For the coordinator

1. **The split at U25/U26.** The couplet hd im·k tni / pḥ·n·k iꜣwt is cut across the two halves. U26 is mine and U25 is the other reviewer's, so neither of us can merge them alone. Merging them is a coordinator decision after both scripts have run.
2. **Quotation marks.** My units now close the king's speech at U30, which assumes that half 1's opening quote at U24 stays. If reviewer 1a changes the quoting in U23–U25, U30's closing mark must agree with it.
3. **Signs file.** S18 (w285) and U24 (half 1) still need `signs.py add` before the final build.
4. **Earlier slip.** The "bolt" for S29 slip also stands in a few sinuhe-05 notes (units 8, 11 and 22 have S29 without O34). They are already published and outside this scope.

---

## Pass 2 (a): units 0–25, the top-level fields, and the glossary keys first used in units 0–25

Reviewer pass 2 (a) covers:
- units 0–25 of units.json (packet words w0–w183, Maspero p. 20 l. 3 – p. 21 l. 10);
- titleEn, part and about;
- every gloss.json entry, broadening and doubt whose lemma first occurs in units 0–25.

Units 26–67 and the keys first used there belong to pass 2 (b).

**Pass 2 (b) ran first.** By the time this pass ran, pass 2 (b) had already been applied to the real files, with the coordinator's leave. Its changes that touch this range:
- It moved hd im·k ṯni from U25 to the head of U26, making the couplet one unit.
- U25 now holds ḥw·n·k ḫꜣswt ir·n·k wꜥrt and ends "… and taken flight."
- It made its own glossary changes (šrr→šri, ḫnt, sššt, mḏyt, twt).

This pass works on that state.

What was checked:
- every word of the 26 units against the packet: signs, roles, tr, reading, Maspero's transliteration and French, and `say` by the classroom rule;
- every grammatical label in the notes and morph glosses;
- `l` word by word, and `i` against `l`;
- house renderings (conventions.md, the published sinuhe-01–05, the Ani glossaries);
- the (?) marks;
- pass 1 (a)'s changes;
- remembered modern-translation wording;
- every glossary key in scope, against all of its uses in units.json and against Maspero's French.

**Edits.** The edits are in `scripts/pass2_a.py`. The script:
- loads both files fresh, immediately before the edits, and writes them straight after;
- asserts every old text it replaces;
- asserts that the sign codes and their order are unchanged;
- asserts that units 26–67 equal the current file;
- asserts that no gloss.json key outside this reviewer's set changed, so pass 2 (b)'s keys are untouched;
- asserts that every lemma used has an entry, that no key is unused, and that every word of units 0–25 whose final entry has several senses carries a morph gloss.

It was first run on scratch copies of the current files and then once on the real files. The two results are byte-identical:
- units.json md5 29c70dcb…
- gloss.json md5 bde2ff2b…, before the step below.

The coordinator then asked for the "__doubts__" block to be deleted. `scripts/pass2_a_doubts.py` does this:
- it re-loads gloss.json and asserts the twelve doubt keys;
- it deletes the block and changes nothing else.

gloss.py was **not** rerun.

**selfcheck.py** (real files, after both scripts):
- signs: 1440 in the units, 1440 in the packet, 1440 in the established file;
- 68 units and 403 words;
- self-check errors: none;
- validator: 0 errors and 0 warnings;
- multi-sense lemmas without a morph gloss: none;
- lemmas not in known-lemmas.json: 52. This is pass 2 (b)'s 51 + dwꜣw.

What changed:
- units 3, 4, 11, 14, 15, 16, 17, 19 and 25;
- the top-level field about;
- in gloss.json, the entries bnr, fꜣi, dwꜣ, wmtt and bꜣḥ, the new key dwꜣw (placed right after dwꜣ), and the broadening of stꜣ;
- the "__doubts__" block, which was deleted.

### The doubts in this range: decided
- **dwꜣ "morning" (U11): rekeyed to dwꜣw.**
  - Ani keys "tomorrow, the morning" as dwꜣw. U11's reading stays dwꜣ, as printed (N14 G1 N5, no w).
  - The new entry is Ani's entry whole, followed by " · also written dwꜣ, without the w, with the sun as classifier (Maspero dâouî 'le matin'; dâouî sapou-snaou 'le lendemain matin')".
  - The "morning" sense was removed from dwꜣ. dwꜣt (U67) stays under dwꜣ.
- **fdw: kept.**
  - The published Ani glossary has only ifdw, "the four sides, the four quarters". That is a different word (a noun), even though it is built on "four".
  - Ani has no key ifd or fdw, so by the coordinator's rule the numeral stays fdw (Maspero fadouou, `say` fedu).
- **bꜣḥ: Ani's key "presence", kept.**
  - The unused second word "phallus (… whence bꜣḥwt 'virility')" was dropped. This follows the sinuhe-05 pass 2 precedent of dropping unused homographs (mnw).
  - bꜣḥwt has its own key, and the entry still names the phallus as the classifier.
- **dm: accepted.** "Pronounce (a name)" rests on dm rn and on Maspero's own "énonce ton nom", given under w200.
- **n: accepted, (?) kept.** The D35 N35 n/nn question is still waiting for the owner's ruling (see below).

### Major (remembered wording; rebuilt from the grammar)
- **U11 · i, n, morph gloss.**
  - Wrong: "very early in the morning" is the stock modern rendering of dwꜣ sp-sn.
  - Done:
    - `i` is now "When the land grew light, at the first of the morning (lit. morning, twice), one came calling to me,".
    - The note and the gloss say "the first of the morning (?)". The gloss also gives Maspero's "le lendemain matin".
- **U14 · l, i, n, morph gloss (and the wmtt entry).**
  - Wrong: "The king's children stood in the gateway (?), there to meet me" keeps the frame of a remembered "… waited in the gateway to meet me". "Gateway" is not in Maspero either.
  - Done: wmtt is rebuilt from wmt "thick" and Maspero's "la salle épaisse":
    - `l` is now "the-thick-walled-hall (?)";
    - `i` is now "The king's children stood in the thick-walled hall (?), there to meet me (lit. making my meeting).";
    - the note now says "a thick-walled hall of the palace (?)".
  - U16 keeps "recess (?)". The entry and both glosses now read "a thick-walled place in the palace, a hall or recess (?)".
- **U4 · l, i, n, morph gloss.**
  - Wrong: "an able overseer" leans on a remembered "capable overseer". It is also not the house sense: the house entry for mnḫ is "beneficent, effective, excellent".
  - Done:
    - `l` and `i` now say "excellent";
    - the note now has "mnḫ 'excellent, effective'";
    - the gloss is now "excellent, effective (adjective; …)".

Count: 3.

### Minor
- **U4 · n, morph gloss of imy-r (misnamed construction).**
  - Wrong: "the one in whom is the mouth" turns imy "who is in" round.
  - Done: both now say "literally 'he who is in the mouth'", as the house (Ani) entry has it.
- **U3 · morph gloss of rḫ.** Pass 1 made rḫ·tw impersonal ("that one know") in `l` and in the note, but the gloss still said "in the passive … 'that it be known'". The gloss now says "with the impersonal tw: rdit rḫ·tw 'to cause that one know', to have it known".
- **U15 · l.**
  - Wrong: "the-way · to-the-inner-chamber" puts in a "to" that is not in the Egyptian. wꜣt ꜥ-ẖnwty is a direct genitive.
  - Done: `l` is now "the-way · of-the-inner-chamber". `i` keeps "on the way to the inner chamber".
- **U17 · say.** dwn·kwi `dewenkwi` is now `dunkwi`, as Ani publishes dwn `dun` (ani-026-030b).
- **U25 · morph glosses (·k ×2).** ·k is broadened in this part ("· also written ·ky after a dual noun"), so its final entry has two senses. ḥw·n·k and ir·n·k now carry "you, your (2nd masc. sg. suffix pronoun)", as sinuhe-05 does.
- **about (top level).**
  - Wrong, three points:
    - "the queen and the king's children are brought in": U39 brings in only the children, and U40 is the king speaking to the queen.
    - "sistrums": U46 has "sistra".
    - "[he is] taken to the inner chamber to be provided for": U67 sends someone to the inner chamber to make ready his wealth.
  - Done: the passage now reads "the king's children are brought in, and they and the queen cry out at the sight of him in the guise of an Asiatic; with their sistra and a song they ask the king's grace for him, and the king orders that he be made a companion among the officials, and sends to the inner chamber to make ready his wealth."
- **Glossary bnr.** "Written with the fruit sign as classifier" contradicted U0, where M30 has role log, tr bnr, after its b n r complements. The entry now says "written with the fruit sign M30 (bnr) after its complements".
- **Glossary bꜣḥ.** The unused second word was dropped (see above).
- **Glossary dwꜣ / dwꜣw.** The new key and the change to dwꜣ are described above. The lemma of U11 was changed with them.

Count: 9.

### Style
- **U11 · l.** "and" is now "(iw)". The gloss of iw here does not say "and", and sinuhe-05 shows an untranslated iw as (iw).
- **U19 · n.** "iṯw 'seized'" is now "iṯw 'taken'", following pass 1's `l` and `i`.
- **Glossary fꜣi.** "(of the wind; …)" pinned the second sense to U9, so it was removed.
- **Broadening stꜣ.** "usher in (a person)" is now "bring in (a person)". "Usher" is remembered wording (the procession to the palace). Pass 2 (b) independently made U39 "led in".
- **Glossary wmtt.** The entry now reads "a thick-walled place in the palace, a hall or recess (?)", as in U14 above. Counted here as a glossary change.
- **U16 · morph gloss of wmtt.** The same wording as the entry.

Count: 6.

**Total: major 3, minor 9, style 6.**

### Checked and left as they are
- **Pass 1 (a)'s changes.** All upheld:
  - U3, U11/12, U14, U16, U19 and U25 (rebuilt wording);
  - U4 (iwt as the subjunctive after rdi);
  - U6 (O35 tr zb);
  - U18 (the lizard read as šd);
  - U20 (the infinitive t);
  - U15 (Aa28 = ty);
  - the `say` table.
- **Wording close to remembered lines but forced by the grammar:**
  - U2 "I halted at the Ways of Horus";
  - U12 "four men coming and four men going (?)" (s fdw m iwt, s fdw m šmt);
  - U13;
  - U17 "I did not know myself (?)";
  - U21 "my heart was not in my body …";
  - U22–U24.
- **Other wording checked for remembered echoes and left:**
  - U8, U9 "I set out (lit. took the road)", U10, U16 "recess (?)";
  - U18 "breathing hard (?)", which follows Maspero, not the modern "pleasantly".
- **All 154 `say` lines.** Only dwn·kwi changed. imy-r `imi-er` follows the Sinuhe y→i rule; Ani has `imy-er`.
- **Glyph roles and tr.** All checked against the published precedents (stꜣ, ṯs, iṯ, dhn, ḥw·n·k, mnmnt, ꜥ-ẖnwty, smrw, ḥꜥw, wꜥrt, tni). The mk arm (phon ꜥ, not read) follows sinuhe-03–05.
- **The other glossary keys in scope.** These are accepted as written: ḥdb, wꜣwt-ḥr, pẖrt, imy-r, sḫty, ꜣtp, dm, šbb, ꜥtḫ, iṯ-tꜣwy, iꜣš, fdw, dhn, wꜣḫ, ḏꜥm, dwn, wšd, ꜥḫḫw and bꜣ, and the broadenings ir, m, ꜥḥꜥw, ḥmw, šsp, mꜣꜥ, ḫsf, ꜣd, st, ꜥ, n, mk, ·k, r, sḏm·tw·f and rḫ.
  - ḫsf's "· to rebuff, punish (?)" and ꜥ's "to cry out" serve U31 and U64. Those units belong to pass 2 (b), so these senses were left.
  - tni's first use is now in U26, after the move, so it was not touched.
- **U17 m + bꜣḥ·f against U37 m-bꜣḥ·k.** U17 is two words and U37 is one compound. This follows the packet's grouping (w133/w134 against w235), so it was left.

### For the coordinator
1. **·k morph glosses in units 26–67.** The ·k broadening is mine, but its 21 uses in units 26–67 have no morph gloss: U26 im·k and pḥ·n·k, U27–U30, U37, U38, U50, U53–U58, U62 and U63. The self-check does not flag them, because it tests the known entry, which has one sense. Either gloss them, as sinuhe-05 did, or accept them.
2. **U26 "Old age has fallen upon you".** Pass 2 (b) moved this line, and its `i` has the wording that pass 1 (a) removed as remembered ("has fallen upon you" became "has set upon you"). It is now in (b)'s unit, so I did not touch it.
3. **D35 N35 n/nn.** The owner's ruling is still pending. The n broadening keeps its (?).
4. **"__doubts__" was deleted**, as asked (`scripts/pass2_a_doubts.py`). The decisions on the doubts in pass 2 (b)'s range are in review-2b.md.
5. `words-1.spec` and `units_text_1.py` are further behind units.json. `signs.py add` is still needed for U24 and S18.

---

## Pass 2 (b): units 26–67 and their glossary keys

Reviewer pass 2 (b) makes a second full pass over units 26–67 of units.json (packet words w184–w403, Maspero p. 21 l. 11 – p. 24 l. 1). It also covers every gloss.json entry, broadening and doubt whose lemma first occurs in units 26–67:
- 27 top-level entries: iꜣwt, šrr (now šri), sḫpr, m-bꜣḥ, qmꜣ, mḏyt, mꜣꜥt, mnit, sššt, mꜥs, ḫkr, nbwt, sbꜣ, šmꜥs, mḥs, wꜣḏyt, pwt, hꜣy, šsr, itmw, ·n, ḫnt, sꜣ-mḥy, ṯꜣyt, dgi, mm, ·tn;
- 7 broadenings: snḏ, wšb, mri, sbḥ, twt, sfḫ, rwi;
- 7 doubts: mm, šrr, ḫnt, itmw, wꜣḏyt, ḫkr, pwt.

Units 0–25, the head fields and the other keys belong to the other reviewer. The one exception is the U25/U26 move, which the coordinator allowed (see below). No modern translation was opened.

What was checked:
- every word against the packet: its signs, roles and tr, the reading, Maspero's transliteration and French, the UNSURE notes;
- every grammatical label in the notes and morph glosses;
- `l` word by word, and `i` against `l`;
- (?) marks, `say`, and house renderings against conventions.md and sinuhe-01 to -05;
- pass 1 (b)'s changes;
- each entry I own against its uses, the Ani glossaries (ani-*.json) and Maspero.

All edits are made by `scripts/pass2_b.py`.
- Each replacement asserts its old text, and each morph gloss asserts its old gloss.
- It asserts that sign codes and their order are unchanged, that units 0–24 and the head fields are unchanged, and that the file still has 68 units.
- It loads gloss.json again just before writing and changes only my keys in that fresh copy. It asserts that every other top-level key and broadening is untouched, that no key is added or lost except šrr → šri, and that `__doubts__` is untouched (left for the coordinator to delete).
- Paths come from `UNITS_JSON` and `GLOSS_JSON`.

The script ran once on scratch copies, and selfcheck.py on that copy was clean. It then ran once on the real files (md5s checked first: neither file had changed since I loaded them). The output is byte-identical to the scratch result. `PYTHONDONTWRITEBYTECODE=1 python3 selfcheck.py` on the real files reports:
- signs 1440 = packet = established;
- 68 units and 403 words;
- SELF-CHECK ERRORS: none;
- VALIDATOR errors 0, warnings 0;
- multi-sense lemmas without a morph gloss: none.

### The U25/U26 couplet: one unit now (major, structural)
- Wrong: hd im·k ṯni / pḥ·n·k iꜣwt is a parallel couplet that makes one thought ("old age has fallen upon you; you have reached old age"). The draft cut it at the line between the two drafters' halves.
  - U25 held the end of the king's sentence that began in U24 (ḥw·n·k ḫꜣswt ir·n·k wꜥrt) and also the first line of the couplet.
  - U26's note talked about "the two halves of the draft" and quoted the word as "tni", but it is written ṯni.
  - conventions.md says a unit is "one verse line or a couplet of verse lines that make one thought". U62 and U63 keep their couplets in one unit, with "\n".
- Done: this is a move of three words, not a merge of the two units. A merge would have mixed two sentences and pushed the note past 1600 characters.
  - The last three words of U25 (hd, im·k, ṯni) move to the head of U26. Their part of U25's `l`, `i` and note moves with them, word for word.
  - U25 now ends at "… and taken flight." Its note ends "The king's words go on with a couplet on Sinuhe's age." The rest of the U25 note is unchanged.
  - U26:
    - ln is now 10;
    - `l` is "has-fallen · on-you · old-age\nhave-reached-you · old-age";
    - `i` is "Old age has fallen upon you;\nyou have reached old age." "set upon" is now "fallen upon", which follows `l` and the note;
    - the note opens "Maspero p. 21 ll. 10–11: a couplet on Sinuhe's age …", and the draft-process sentence is gone.
  - The unit count stays at 68, so U27–U67 keep their numbers.
- **For the other reviewer / coordinator:** pass2_b.py asserts the old U25 `l`/`i`/`n` tails. If pass2_a.py changes U25's hd/ṯni text or its last sentence, whichever script runs second will fail its assertion and must be adjusted. Mine has already run, so it is pass2_a.py that must take the new U25 (4 words) and U26 (5 words) into account. tni's broadening is still theirs.

### Changes: units

**Major**
- **U60 · l, i, ḫnt gloss; U61 · n (remembered wording).**
  - Wrong: "give us this good gift (?)" has the shape of a remembered modern rendering. "Gift" does not come from Maspero, who has "khounouîtou, grâce".
  - Done:
    - `l` is now "favour (?)";
    - `i` is now "give us this good favour (?)";
    - the morph gloss is now "favour, grace (?) …";
    - in U61's note, "what the gift is" is now "what the favour is".

**Minor**
- **U39 · i, stꜣ gloss (remembered wording, possible).**
  - Wrong: "Then the king's children were ushered in." "Ushered in" is not in `l` ("to-be-led-in") or in Maspero's "conduire".
  - Done: "… were led in." The gloss is now "to draw, lead; to lead in (… Maspero satâou 'conduire')".
- **U27 šrr · lemma key.** Keyed to Ani's šri; see the doubts below. The reading and `say` stay as šrr / `sherer`, so the "n šrr" in the other reviewer's n broadening still matches. The gloss now says "here read šrr, a writing of šri 'small', the second r not written".
- **U50 nbwt · role of X1.** The t was `comp`, but it is the feminine ending, not a complement of nbw. It is now `phon` t. Sign and tr are unchanged.
- **U53 twt · gloss.** "to be gathered, assembled; to be alike" mixed two words: "be alike" belongs with twt "likeness". It is now "to be gathered, assembled".

**Style**
- **U65 iw·f, r · gloss.** Both glosses opened with a bracket and gave no meaning. Now:
  - iw: "opens a statement (particle; …)", as in sinuhe-03 and -05;
  - r: "to, as (preposition; …)".

Units: 42 checked (U25 touched only for the move); major 2 (the couplet, U60), minor 4, style 1.

### Changes: glossary (my keys)
- **šrr → šri (doubt; minor).** Ani's šri "little, small" is the same word: the adjective-verb "be small", here with the small-bird classifier. Coordinator's rule: follow the Ani key where the word is the same. The šrr key is deleted, and šri takes its place in the key order, with Ani's entry (ani-110) kept whole: "šri — little, small, brief (adjective; feminine šrit; Budge: śerà) · also child, little one (noun; šriw plural) · also written šrr, to be small (adjective-verb; with the small bird as classifier; Maspero sharaou 'petit')".
- **ḫnt (major, with U60).** The second word was "gift, favour (?)". It is now "favour, grace (?)", after Maspero's 'grâce'. Ani's first word is kept whole.
- **sššt (minor).** The entry made sšš feminine and cited Maspero's verb "jouer du sistre" as if it were the noun. Maspero has sashashou as a masculine noun, 'sistre', and sashashouît as a verb. Now: "sššt — sistrum, the sacred rattle of Hathor (noun f.; with the sistrum as classifier) · also sšš, without t (noun m.; Maspero sashashou 'sistre'; he takes the writing with t, sashashouît, as the verb 'jouer du sistre')".
- **twt broadening (minor).** "to be gathered, assembled; to be alike (?)" is now "to be gathered, assembled (?)". The known entry is kept whole, as the script asserts.
- **mḏyt (style).** The entry now names the plural strokes and quotes Maspero in full: "subst. fém. plur.: cri, clameur (lecture incertaine)".

Checked and left as drafted:
- iꜣwt: Ani's whole, with the (?) on "old age" dropped because the A19 classifier and Maspero make it sure;
- sḫpr, m-bꜣḥ, qmꜣ, mꜣꜥt, sbꜣ, wꜣḏyt, hꜣy, dgi, ·n, ·tn: Ani's entry whole, with Maspero added;
- mnit, mꜥs, ḫkr (ḫkryt (?) beside Ani's ḫkrw), nbwt, šmꜥs, mḥs, pwt, šsr, itmw, sꜣ-mḥy, ṯꜣyt, mm;
- the broadenings snḏ (snḏw), wšb (noun), mri (mrt), sbḥ (noun), sfḫ ("loosen"), rwi ("leave");
- each was checked against all its uses, and none is pinned to a line, invents a form or misnames the grammar.

Glossary: 34 entries checked; major 1 (ḫnt), minor 3 (šri, sššt, twt), style 1 (mḏyt).

**Total pass 2 (b): major 3, minor 7, style 2.**

### Doubts in my scope: decided (the `__doubts__` block is left for the coordinator to delete)
- **šrr:** rekeyed to Ani's šri (above). It is the same word, so a separate key would split one lemma across the two works.
- **mm:** kept as a separate key, not Ani's mmꜥ.
  - Ani's mmꜥ is "a word or particle not identified … taken as 'since' (?)", read in one Ani passage after mi. It is not the preposition "among".
  - Here the word is the known preposition mm "among, between", as Maspero says (maâ-maâ "entre, parmi"), and the sense fits (smr mm srw).
  - They are not the same word, so they keep separate keys.
- **ḫnt:** kept as a second word under Ani's key. Both senses are doubtful; the sense is now "favour, grace (?)".
- **itmw:** kept. "Lack of breath (?)" fits the parallel with nfw "breath", and Maspero's "en perdition" is in the entry.
- **wꜣḏyt:** kept under Ani's goddess. The uraeus is the goddess on the brow, and the unwritten ending is marked (?).
- **ḫkr:** kept: ḫkryt (?) as a feminine plural writing beside Ani's ḫkrw.
- **pwt:** kept. The m + pwt split stands, as pass 1 (b) found: sḥr X m Y needs the preposition.
- **dwꜣ (not mine):** dwꜣ first occurs in U11 (the "morning" the other reviewer is rekeying to dwꜣw), so the entry is theirs and I did not touch it. U67's dwꜣt "adoration (?)" stays under dwꜣ and is covered by the entry's "dwꜣt, adoration (?)" sense. Once U11 is rekeyed, the "morning" sense must leave the dwꜣ entry. If pass2_a.py does not drop it, the coordinator should.

### Findings refused
- **U42 "She let out a very great cry", U47 "presented (?) them", U55 "kept the humble far from harm (?)", U65 "a companion among the officials", U66 "placed in the midst of the court".** These are literal renderings of the grammar, and the verbs follow Maspero's sense ("émettre", "faire passer devant", "écarter"). Any rebuild would only reword them.
- **U28 and U64 n sḏm·f as a future.** In standard grammar, n sḏm·f is past or general and the future is nn sḏm·f. The house reads D35 N35 as n until the owner rules (QUESTIONS 2026-12-12), and pass 1 left it. I leave it too and only flag it.
- **U46 sšš / sššt as "sistra … rattles (?)".** The join and the classifier reading are as pass 1 (b) upheld. Only the glossary entry's gender and Maspero citation were fixed.
- **U37 D53 as `phon` bꜣḥ.** The house uses it 20 times (Ani and Sinuhe), so it is left.
- **iꜣwt "pḥ iꜣwt 'reach old age'" in the entry.** This is a common phrase, not tied to one line, so it is left.

### For the coordinator
1. **The U25/U26 move** changes unit 25 (now 4 words) and unit 26 (now 5 words, ln 10). If pass2_a.py was written against the old U25, it must be adjusted.
2. **`__doubts__`** is untouched. All the doubts in my scope are decided above; delete the block after both scripts have run.
3. **dwꜣ:** drop the "morning" sense once U11 is rekeyed to dwꜣw (it is the other reviewer's key).
4. **Stale sources:** words-2.spec, units_text_2.py and gloss.py are now behind units.json and gloss.json (šrr → šri, the U25/U26 move). Do not rebuild from them.

---

## Coordinator (after pass 2)
- U26 · l/i/n · minor · pass 2b's merge brought back 'has fallen upon you', the wording pass 1a had rebuilt as remembered · restored 'has set upon you' (scripts/coord_fix.py).
- ·k · morph · style · 21 uses in units 26–67 without a morph gloss after the entry gained the ·ky spelling · plain sense added.
