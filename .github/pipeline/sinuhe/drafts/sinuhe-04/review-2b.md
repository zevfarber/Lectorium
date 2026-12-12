## Pass 2 (units 47–89)

Reviewer pass 2 (b) makes a second full pass over units 47–89 of units.json: 43 units, packet words w260–w566, Maspero p. 14 l. 1 – p. 16 l. 2. It also checks the 55 glossary keys listed under "B_units_47_89" in pass2-split.json, whether they sit at the top level of gloss.json, under "__broaden__" or under "__doubts__". The other reviewer covers units 0–46 and the "A" keys, and nothing of theirs was touched.

What was checked:
- every word's signs, roles and tr against its reading, the packet and Maspero's transliteration;
- every grammatical label in the notes and glosses;
- `l` word by word, and `i` against `l`;
- house renderings against conventions.md and the published sinuhe-01 and sinuhe-03;
- `say`, and the (?) marks on uncertain readings;
- every use of each B key in units.json (all 90 units, not only 47–89) against its entry.

Maspero's French was used as a check on sense only. No modern translation was opened or recalled.

**Unit numbers.** Here, as in pass 1, unit numbers are the 0-based index in units.json. The "__doubts__" block counts from 1, so its "unit 61" is U60 here, its "unit 76" is U75, "unit 55" is U54, "unit 54" is U53, "unit 51" is U50 and "unit 83" is U82. The first half's ḫrt ib·f ("unit 8") is index 7.

All edits are made by `scripts/pass2_b.py`:
- Every replacement asserts its old text.
- It asserts that sign codes and their order are unchanged.
- It asserts that units 0–46 are byte for byte as loaded.
- It asserts that only B keys change, at the top level and under "__broaden__". Each broadening must start with the known entry whole + " · ".
- It leaves "__doubts__" as it is.
- The paths come from the env vars `UNITS_JSON` and `GLOSS_JSON`, and default to the real files.
- A word in 47–89 whose entry has several senses but no morph gloss prints a warning, not an assert, so the script still runs if the other reviewer's script changes an A entry first.

The script was run once, on scratch copies. It changed:
- units 50, 51, 53, 54, 56, 57, 60, 70, 75, 76, 77, 79, 80, 82 and 83;
- the top-level entries m-sꜣ, dqr, nḏ and ṯꜣst;
- the broadenings ẖr and imn-m-ḥꜣt (new).

On those copies, a copy of selfcheck.py (pointed at the copy) reports:
- 1971 signs in the units, the packet and the established file alike;
- no self-check errors;
- 0 validator errors and 0 warnings;
- "multi-sense lemmas without a morph gloss: none".

**The real units.json and gloss.json have not been changed.**

### Pass 1's changes: checked
All of pass 1 (b)'s edits in 47–89 were checked again and upheld:
- the rebuilt `i` of U49, 51, 71, 80–82 and 88–89, each checked again against `l` and the grammar;
- smwn's note (U50);
- the forearm of mi (U52);
- the misprint reading of the lone n (U66);
- (?) in U68–69;
- ꜣwt / ꜣwt-ꜥ (U71, U87);
- "Foreign land" (U79);
- the split tp·s + m (U85);
- "the inner chamber" (U86, as sinuhe-01 u17);
- the morph glosses of ꜥnḫ, wḏ and rwḏ.

### Changes: units

**Minor**
- **U60 ḫrt · lemma, morph gloss, `l`, n (the ḫrt / ẖrt question).**
  - Wrong: U60 had the same signs as the first half's ḫrt ib·f (index 7): Aa1, D21, X1 and the roll. Maspero has one word, kharouît 'ce qui est sous, condition, qualités, besoins', for both. Even so, U7 was filed under the known ẖrt and U60 under a new lemma ḫrt, so one word had two lemmas.
  - Reasoning: the signs do not force a second word. The known ẖrt entry already says "affairs, needs … also written ḫrt". The house rule for this part is to read as printed and to take the lemma in its dictionary form (mꜣẖ → mꜣḫ, sẖkr → sḫkr, and ḫrt → ẖrt in U7, which pass 1 (a) accepted). "Ask after the affairs of" is within the known sense.
  - Done:
    - lemma → ẖrt, with the reading ḫrt kept as printed;
    - morph gloss "what belongs to one, affairs (noun f.; ẖrt, here written with ḫ, Aa1, and read ḫrt as printed; nḏ ẖrt 'ask after the affairs of', greet)";
    - `l` "the-condition" → "the-affairs";
    - the note now names the word ẖrt, refers to U7, and quotes Maspero's single word for both;
    - nḏ·i's morph gloss follows ("nḏ ẖrt 'ask after the affairs of'").

    `i` ("ask after the welfare of") is unchanged. The ḫrt key in gloss.json is now unused and has been left for the caller to drop.
  - Caveat, not acted on: Egyptian may keep a ḫ-word for "condition" apart from ẖrt "possessions", and the Ani glossary has both keys. Maspero gives no ground for splitting them here, and the brief's rule is one lemma for one word.
- **U82 ṯꜣst · `l`, `i`, n, morph gloss of n·k (doubt).**
  - Wrong: "utterance, sentence" rested only on ṯs "saying". Maspero's taâsouît is 'disposer, ordonner, commander' ("ce que tu avais ordonné"). The word of the knotted cord also means "marshal, command" (Ani glossary ṯs). So the rendering chose one sense without ground.
  - Done:
    - `l` "pronouncement"; `i` "for a pronouncement of yours to be opposed (?)";
    - the note now says that ṯꜣst is what one lays down, whether said or ordered (?), and gives Maspero's verb;
    - n·k's gloss follows.
- **U79 · n.**
  - Wrong: the note read the n after sḥ (w499) as the genitive and did not say that Maspero's Glossaire takes it as the negation 'ne … pas'.
  - Done: the note now says so, and that the genitive gives "the counsel of your heart". The reading is unchanged.
- **U53, U54 sfn·n·f, dqr·n·f · n, morph gloss (doubts).**
  - Wrong: "afflict" and "drive away" were given without the reason a transitive verb is needed. Both of Maspero's senses are intransitive.
  - Done:
    - U54's note: a relative sḏm·n·f whose subject is the god and whose antecedent is its object wants a transitive verb.
    - U53's note: "afflict" follows the sparrow and the relative form, and Maspero's senses are intransitive.
    - dqr·n·f gets a morph gloss, because its entry now has two senses (see the glossary changes).
- **Morph glosses, U50–83 · minor (counted once).**
  - Wrong: the entries of these words have several senses, but the words had no morph gloss.
  - Done: 11 glosses were added, each with the sense used:
    - smwn (U50; particle, irregularly at the head with ·k, read by the misprint rule (?));
    - im (U50 "there", U57 "from there");
    - ptr (U51 the exclamation (?), U80 "what?");
    - nḥ (U56 "prayer", the noun);
    - in·tw (U77, ini "bring", the passive);
    - sšmw (U70 "condition, state", now broadened);
    - imn-m-ḥꜣt (U75, now broadened);
    - sḫr (U83 "plan");
    - dqr (U54, above).

**Style**
- **U76 wḏ · morph gloss.** It had double quotes inside the gloss ("royal decree"). It now has single quotes, as the house writes them.

Counts (units): 43 units checked; major 0, minor 5, style 1. No unit was outright wrong in its reading.

### Changes: glossary
All 55 B keys were checked, against every use in units.json, the signs and Maspero:
- 41 top-level entries;
- 11 broadenings: fḫ, gꜣw, mdw, nbt, nfr, niwt, sbi, sšmw, wꜣi, wꜣḥ, ẖr;
- the known imn-m-ḥꜣt;
- the five "__doubts__" items.

Four entries were rewritten, one broadening was corrected and one broadening was added.

**Minor**
- **nḏ.** The entry had "with m-ꜥ 'ask from'", a construction found neither in this text nor in Maspero. It was dropped. Its example now uses the one lemma (nḏ ẖrt), and it quotes Maspero fully: 'discuter', nazou-kharouît 'être mis en discussion'. *Outright wrong.*
- **ẖr (broaden).** "in (a state: ẖr sšmw 'in a condition')" quoted a phrase the text does not have (U70 has sšmw pn ntt wi ẖr·f). It now reads "in, under (a state or condition: wi ẖr·f 'I am in it')". *Outright wrong.*
- **dqr (doubt).** The entry gave only "drive away", with Maspero's intransitive sense as if it were the source. It now reads "to go away, flee (verb; with r 'from'; Maspero 's'enfuir, s'éloigner (avec r)') · (transitive) to drive away, send off (?) (not in Maspero; sense uncertain)". The word is now general, and U54's morph gloss picks the transitive sense.
- **ṯꜣst (doubt).** It now reads "a pronouncement: what one lays down, whether said or ordered (?) (noun f.; written with the knotted cord S24 of ṯꜣs / ṯs 'tie; marshal, command'; Maspero's taâsouît 'disposer, ordonner, commander'; reading and sense uncertain)". See U82.
- **imn-m-ḥꜣt (doubt; missing broadening).** The published "here Amenemhat I" does not cover U75. A broadening was added under "__broaden__": the known entry whole + " · also the son-of-Ra name in a titulary whose other names are those of Senwosret I, where his own name is expected: a slip of the copy (?) (Maspero 'Amânamhaît (nom royal)')". U75 has a morph gloss.

**Style**
- **m-sꜣ.** The entry quoted Maspero 'par la suite', which is his rendering of the phrase me-sâ (pou). His word for m-sꜣ is 'derrière, à la suite de', and the entry now quotes that.

**ḫrt.** The doubt is resolved through the units (see U60). The key is unused and its entry has been left as it was, for the caller to drop.

**Checked and kept**
- smwn (doubt): kept, with its (?). The particle reading needs the misprint rule (chick for owl) and is irregular in place. Maspero's verb 'favoriser (?)' would also need the owl he prints in samounou. The entry gives both, U50's note argues both, and U50 now has a morph gloss.
- sfn (doubt): kept as "to afflict, treat harshly (?)", with Maspero's doubtful intransitive senses quoted. Neither of his senses can stand in a relative sḏm·n·f with the god as subject, which is why the classifier-based transitive guess is kept. The reason now stands in U53's note.
- dpw, dꜥbt, stꜣ, nswyt, iṯn, tfi, wꜥꜣ, wgg, špss, nḥ, iḫ, nbty, ꜥnḫ-mswt and ḫpr-kꜣ-rꜥ: each fits its use and its signs, quotes Maspero where the sense rests on him, and carries (?) where it is doubtful.
- Entries taken over from the Ani glossary (smnḫ, nni, wrd, nḥḥ, ḏt, iꜣw, mrt, wdb, sr, sn, rꜥ, mitt, irt, tkn, ẖꜣt, ḥtpt, rnpi, sḫꜣ) were kept. Their homographs are labelled "a second word of the same spelling", as the house allows. Every use in this part carries a morph gloss where an entry has several senses.
- The broadenings fḫ, gꜣw, mdw, nbt, nfr, niwt, sbi, sšmw, wꜣi and wꜣḥ each keep the known entry whole + " · ", and each covers its use.

Counts (glossary): 55 entries checked; 2 outright wrong (nḏ, ẖr broaden). The changes are minor 5 (nḏ, ẖr, dqr, ṯꜣst, imn-m-ḥꜣt broadening) and style 1 (m-sꜣ). The ḫrt duplicate was resolved in the units.

**Total pass 2 (b): major 0, minor 10, style 2.**

### Findings considered and refused
- **U79, the first of three ḫꜣst.** In sinuhe-02 and -03, ṯnw ends with its own hill sign N25. Here it has none, and the N25 X1 Z1 that follows is a full ḫꜣst, so it cannot be read as ṯnw's classifier. The drafter's reading of it as the subject put in front stays, marked (?).
- **U53 `i` "and may he act".** irt·f is an infinitive, and the note says it continues the wish (?). A literal "his acting" is not real English. Kept.
- **U57 `i` "his hand" for a bare ꜥ.** English uses the possessive with body parts, and `l` has "the-hand". Kept.
- **U72 `i` "as he would a ruler".** This is one reading of mi ḥqꜣ n ḫꜣst nbt, and the English keeps "like". Kept.
- **U81–82 notes "one should repel / oppose" against `l` "one-repels / one-opposes".** The note names the clause of result, so the "should" is the label, not a second rendering. Kept.
- **ḥnwt "horn" and pr's pointer to pri.** The homograph is labelled as a second word. The pointer keeps the Ani key pr (a participle) apart from "house". Neither misleads the reader. Kept.
- **niwt broadening "plural niwwt; …".** The plural is not a new sense, but the idiom niwwt nḥḥ "the necropolis" is, and it is what U66 uses. Kept.
- **U78 "Tjenu" without (?) in `l`.** This matches the published sinuhe-03 (u44, u55). Kept.
- **`say`** was checked for every word in 47–89. ms·kwi `meskwi` follows the published ꜥḥꜥ·kwi `ahakwi`, and ḫsf·tw `kheseftu` follows wḥm·tw `wehemtu`. No change.
