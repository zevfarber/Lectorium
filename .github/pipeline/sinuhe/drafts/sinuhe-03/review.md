## Pass 1

Reviewer pass 1 covers units.json (69 units, 363 words, 1330 signs). Every word was checked against the packet: the signs, Maspero's transliteration and his French. The renderings were checked against conventions.md and the published sinuhe-01 and sinuhe-02. All edits were made by script, in place: `scripts/pass1_review.py`. Every replacement asserts its old text, and the script asserts that the sign codes and their order are unchanged. Afterwards `scripts/selfcheck.py` reports 1330 signs in the units, the packet and the established file alike, no self-check errors, and 0 validator errors and 0 warnings.

gloss.json was not touched.

NB: `build.py`, `words.spec` and `units_text.py` (the drafter's sources) are now behind units.json. Do not rebuild units.json from them.

### Major

**units 11, 14, 17–18, 28–29, 31 · i (remembered modern wording)**
- Wrong: each of these `i` lines was, whole clause or nearly, the wording of a remembered modern English translation of Sinuhe. In each case `i` had also drifted from `l`. The lines were:
  - "He will not fail to do good to a land that will be loyal to him"
  - "what I do for you will be good"
  - "He let me choose for myself … from the choicest of what he had, on his border with another land"
  - "daily fare … cooked meat and roast fowl, besides the game of the desert"
  - "the catch of my hounds"
- Done: each line was rebuilt from the grammar and kept close to `l`:
  - U11: "He will not leave good undone for a foreign land that will be loyal to him."
  - U14: "Look, you are here. You shall be with me, and good is what I shall do for you.'" (nfr comes first as the predicate.)
  - U17: "He had me make my own choice from his land,"
  - U18: "from the best of what was his, on his border toward another land."
  - U28: l "daily-ration", i "I had bread as my daily ration and wine as each day's need," (mint is Maspero's 'rations'). The note was changed to match.
  - U29: "boiled meat and fowl on the roast, besides the flocks of the hill-country." (pfs is Maspero's 'faire bouillir'; ꜥwt is 'the-flocks' in `l`.) The note now ends "the beasts of the desert hills".
  - U31: "besides what my hounds brought in." (inw means 'what is brought in'.)

Count: 5 (one per passage: U11, U14, U17–18, U28–29, U31).

### Minor

- **unit 4 (w28) dd · l, n, morph gloss.** The note called dd "the form of rdi used for a lasting action, here a noun, 'the giving'". dd is the imperfective stem of rdi, not an infinitive, so it cannot be "the giving". After the genitive n it is the relative form with nṯr as its subject. Changes:
  - `l` now reads "of · what-gives · the-god".
  - The note now reads "n dd nṯr 'of what the god gives'" and names the form.
  - The gloss says the same.
  - `i` ("a gift of the god") is kept.
- **unit 11 · n.** n tm·f was rendered "he will not fail" without a word on the form. The house rule says n sḏm·f is the past negation. The note now says that n sḏm·f mostly denies the past, but is read of the future here, because the praise and the following wnnty·sy require it.
- **unit 63 · n, morph gloss.** The gloss "n sḏm·f 'I do not …'" went against the house label. The note and gloss now say that n rḫ·i is the past negation, 'I did not learn', which is the usual way to say 'I do not know' (as n rḫ·i in sinuhe-02).
- **unit 55 · l, i.** The note calls iwt an infinitive and says its reading is not certain, but `l` gave a finite "came". `l` is now "coming (?) · a-strong-one · of · Tjenu" and `i` is "There came (?) a strong man of Tjenu".
- **unit 65 · l.** wsṯn·i is a sḏm·f ("that I should stride"), but `l` gave "striding". `l` is now "should-stride · I".
- **units 41, 51, 61 · l, i (uncertain readings not marked).** The notes mark these readings as doubtful, but `l` and `i` did not:
  - ꜥwꜣ 'the robbed one'
  - nmtwt 'movements'
  - sḥ 'counsel' (Maspero's own query)

  Each now carries (?) in `l` and `i`.
- **unit 25 (w146) ḏrw · glyph roles, n.** The draft had E23 as comp r and G43 as phon w. sinuhe-01's ḏrw·sn has the lion E23 as phon rw and G43 as comp w, and this word is now brought into line. In the note:
  - "lion E23 (r), w" now reads "(rw) with w".
  - "nn ḏrw as in the part before" was wrong: the phrase is in sinuhe-01, not sinuhe-02. It now reads "as in the first part (nn ḏrw·sn)".
- **unit 47 (w273) smw · glyph role.** S29 was phon s before M21 (sm), which already carries the s. It is now comp s, in line with S29 before F29 in sṯtyw.
- **units 8, 11, 42, 45 · l, i, n (house rendering).** ḫꜣst / ḫꜣswt was "hill-land(s)". The published parts have "foreign land(s)" (sinuhe-01 u15; sinuhe-02 u13, 31, 37), and the four units now use "foreign land(s)". Where Amunenshi's own land is meant, "land" is kept, as in sinuhe-02 u29. U29's ꜥwt ḫꜣst keeps "hill-country", because there it means the desert hills, not foreign countries.
- **unit 10 · n.** The note gave n. 2 as "the Berlin papyrus's own spelling and a variant hꜣw from the Ramesseum papyrus". The packet says something else: n. 2 gives PB's spelling of r ptpt (with the walking legs) and PR's spelling of hꜣ as O4 G1 M17 D54 (with a reed, not w). The note was corrected.
- **units 8, 14, 42, 56, 64 · n (readings against Maspero's transliteration not explained).** In each case the reading follows the signs, and the note now says so:
  - U8: Maspero reads the hill sign samît. The note says this as sinuhe-02 u13 does.
  - U14: ꜥꜣ 'here' against Maspero's âdou.
  - U42: wꜣ against Maspero's headword wꜣt 'road'. No t is written, and r with an infinitive follows.
  - U56: imꜣw against amâraou. His r has no sign.
  - U64: smꜣ against sânaou. The sign is F36 smꜣ.
- **unit 68 · n.** The draft read rqt-ib as the abstract "hostility of heart" without saying that Maspero takes it as a person ('un jaloux'). The note now gives his reading, why the abstract is preferred (the t), and keeps his reading as possible.
- **units 1, 12–13, 21, 23, 37, 43, 44, 57–58, 60, 61 · i (and l in 13, 57; remembered or drifting wording).** Each `i` was made to follow the grammar and `l`:
  - U1: "now that he is king" becomes "he being king".
  - U12: "Well then, Egypt is fortunate" becomes "Now truly, Egypt is well off" (`l` has "is-well-off").
  - U13: `l` and `i` now have "is strong" for rwḏ (Maspero 'être fort'), not "flourishes".
  - U21: "It had more wine than water" becomes "Wine was more plentiful there than water."
  - U23: "Fruit of every kind was on its trees."
  - U37: "who went north, or south" (the "or" is not in the Egyptian) becomes "going north and going south to the Residence".
  - U43: "kept … in check" changed the force of Maspero's 'diriger'. It is now "I directed (?) their movements."
  - U44: "had me spend … as the commander" becomes "made me spend … as commander" (di·f 'he caused').
  - U57: `l` "his-equal" becomes "his-second" (snnw), and `i` is "with no second".
  - U58: "he had subdued the whole of it" (r-ḏr·s).
  - U60: "thought he would beat me" becomes "meant to strike me" (ḥwi 'strike').
  - U61: "planned to plunder" becomes "had it in mind to plunder … on the counsel (?)".

Count (each bullet once): 13.

### Style

- **unit 5 · n.** The note said "the pronoun 'it' is not written", as if a pronoun had been left out. When the antecedent is the object of the relative form, no resumptive pronoun is expected. The note now says: "since tꜣ is the object of the verb, no pronoun takes it up."
- **unit 51 · n.** For ḫpš·i 'my strong arm' (the reading of sinuhe-02), the note now adds that Maspero takes the word as the curved sword, which the bow beside it would also suit.

Count: 2.

**Total: major 5, minor 13, style 2.**

### Findings refused

- **U2 i "He was a conqueror while still in the egg".** Kept. It is not the remembered wording, and the sense of iṯ·n·f m swḥt is kept. Turning the verb into a noun is a small liberty that `l` corrects.
- **U41 ꜥwꜣ as passive "the robbed one" (against Maspero's 'voleur').** Kept, now with (?). The two clauses before it are kindnesses (water to the thirsty, the strayed set on the road), so the parallel favours it, and the note gives Maspero's 'I put down the robber'.
- **U49 ꜥmt·sn 'provisions (?)' against Maspero's 'servants'.** Kept. The classifiers (mouth, bread, grain) favour it, the note gives Maspero's sense, and it is marked (?).
- **U40 dnm with its reed left out of the reading.** Accepted as an extension of the house rule for a spelling-only w (it is the same case as imi's w in U10). The note says so.
- **U10 hꜣ n·f as an imperative (?).** Kept. The signs give good Egyptian, the imperative imi follows, and the doubt is marked, so rule 5b does not apply.
- **U66 ꜥꜣ·f 'his door' against Maspero's sbꜣ.** Kept without (?) in `l` / `i`. Both words mean 'door', so only the reading is in doubt, and the note says so.
- **rnpwt (U34, U44): M4 log rnp with X1 comp t.** Strictly, X1 is not a complement of rnp. The analysis is left as it is because it is the published one (sinuhe-01 u6, sinuhe-02 u15, u31). Any change should be made for the whole work, not in one part.
- **U0: the low X1 kept inside the ḥꜥi morph and not read.** Kept. It follows the house rule for spelling-only signs, and the note says that its function is uncertain.
- **U60 ḫmt coded D52 where sinuhe-02 coded D53.** Not touched, because signs are never changed. Both are read mt, and the note's "as in ḫmt·f in the last part" refers to the reading only.
- **p flags at changes of speaker (U12, U15, U44, U55, U62).** Kept. sinuhe-02 also flags speaker turns (units 6, 13, 20, 32).
- **U16 / U20 / U24 / U27 / U52–54 i.** Kept. The wording is forced by the grammar (e.g. "He married me to his eldest daughter"), and no rewording would be closer to the Egyptian.
- **U51 i** ("with my strong arm and my bow, by my movements (?) and my excellent plans"). Kept apart from the (?). The four m's are rendered as the English allows.

## Lemmas changed (for the glosser and pass 2)

No lemma spelling was changed. The new morph glosses are:
- dd (U4): "the imperfective stem of rdi; the relative form".
- n (U63): "the negation of the past; n rḫ·i 'I do not know'".

The glossary entry for **ḫꜣst** should give "foreign land; hill-country" in line with the published parts.

## Pass 2

Reviewer pass 2 makes a second full pass over units.json (69 units, 363 words, 1330 signs) and checks every entry of gloss.json (76 new entries and 17 "__broaden__" entries from the Sonnet glosser). The checks were against the packet (Maspero's transliteration and French) and the grammar. All edits were made by script, and each script asserts the text it replaces:
- `scripts/pass2_gloss.py` edits gloss.json. Run it first.
- `scripts/pass2_units.py` edits units.json. It reads the final gloss.json and asserts that every word whose lemma entry (known, new or broadened) has several senses carries its own morph gloss.

Sign codes and their order are unchanged, as the script asserts. selfcheck.py reports 1330 signs in units, packet and established file alike, no self-check errors, and 0 validator errors and 0 warnings. The real validator was also run in memory with the real gloss.json, with nothing built. It reports 0 errors, 0 warnings, and 182 glossary entries for 182 lemmas. selfcheck.py's list of multi-sense lemmas without a morph gloss now names only mk and wn. It flags them because their Ani entries have several senses. Their sinuhe entries (in gloss.json) have only one sense, so the popup is right.

### Pass 1's changes: verified
- The rebuilt `i` lines in U11, 14, 17–18, 28–29 and 31 were upheld. Each was checked against the grammar again.
- U4 dd as the imperfective relative form of rdi: upheld.
- U25 ḏrw roles, U47 smw S29 comp: upheld.
- (?) in U41, 51 and 61: upheld.
- ḫꜣst "foreign land(s)" in U8, 11, 42 and 45, and "hill-country" in U29: upheld.

ḫꜣst is a known lemma, and its known entry already reads "foreign land, hill-country". No broadening is needed.

### Changes: units
- **U8 · n · minor.**
  - Wrong: n kꜣ·f (n sḏm·f) was rendered as a present, and the note did not name the form. Under the house rule, n sḏm·f is the past negation.
  - Done: the note now says that n sḏm·f mostly denies the past. Beside the future of the clause before, it is read here as a lasting state (?).
- **U11 · l · minor.**
  - Wrong: bw nfr is two words, and `l` had one ("good").
  - Done: `l` now reads "to-do · what-is · good · to".
- **U39 · l, i · minor.**
  - Wrong: the note and the iw construction say that iw·i di·i is what Sinuhe used to do, as with the iw sḏm·f of U37–38. `l` and `i` gave a single past act ("I gave").
  - Done: `l` now reads "I · would-give · I"; `i` reads "I would give water to the thirsty,".
- **U42 · n · minor.**
  - Wrong: the form of wꜣ (`l` "who-fell") was not named.
  - Done: the note now reads it as the participle describing the Asiatics, and gives the stative as possible (?).
- **Morph glosses, units 2–68 · minor (counted once).**
  - Wrong: these words had no morph gloss, although their lemma entry (known, new or broadened) has several senses. The popup would have shown the whole entry, for example "horn" under U37 ꜥb·f.
  - Done: 55 morph glosses were added, each with the sense used:
    - sḏm·n·f ×24: completed action. The script asserts that none follows the negation n.
    - ir ×6
    - nfr ×3
    - ꜥꜣ ×2 (U22, U26)
    - wꜣi ×2: U10 'be far', U42 'fall to'
    - ·ti ×2
    - one each: msi, rsy, mḥty, imi, tm, mni, stp, grt, ḥqꜣ (noun, U27), ẖrt, ꜣšr, wꜣḥ, ꜥb (with "not ꜥb 'horn'"), nḥm (U49), qn, wsṯn
- **U2 · i · style.**
  - Wrong: "He was a conqueror" made the sḏm·n·f iṯ·n·f into a noun.
  - Done: `i` now reads "He conquered while he was still in the egg." Pass 1 had kept this line.
- **U26 · l · style.**
  - Wrong: dmit is 'what reached' in the note and in the gloss, but `l` had "what-came".
  - Done: `l` now reads "what-reached".
- **U30 · say · style.**
  - Wrong: grg·tw was said "gergtu", without the e between the consonants.
  - Done: the say is now "geregtu", as sinuhe-02 says wḥm·tw "wehemtu".
- **U33 · i · style.**
  - Wrong: pfst is 'cooking' in `l` and the note, but `i` had "prepared".
  - Done: `i` now reads "milk cooked in every way".
- **U44 · l · style.**
  - Wrong: `l` had "this · ruler", against the Egyptian order of ḥqꜣ pn.
  - Done: `l` now reads "ruler · this", as U5 has "land · this" and U62 has "ruler · that".
- **U47 · i · style.**
  - Wrong: smw has no suffix, but `i` had "its pastures".
  - Done: `i` now reads "the pastures".
- **U5 · morph gloss · style.**
  - Wrong: ḥqꜣ·n·f's gloss gave the derivation "from ḥqꜣ 'ruler'", which is not supported.
  - Done: the gloss is now "to rule, govern (verb)", in line with the glossary.

Counts (units): major 0, minor 5, style 7.

### Changes: glossary
gloss.json still has exactly one entry for each of the 76 lemmas that are not in known-lemmas.json, and no other keys (the script asserts this). 8 entries were rewritten and 68 were kept as the glosser wrote them. Every "__broaden__" entry was checked: each keeps the old known entry whole + " · " + the new sense. Of the glosser's 17, 16 were kept and 1 (ḥqꜣ) was corrected. 2 new ones were added, so there are now 19.

**Major**
- **tm.** The glosser's example misnamed the construction: "tm·f ir 'he does not fail to do'". tm·f ir means 'he does not do'. 'He does not fail to do' is n tm·f ir, as in U11. Corrected.
- **ꜥwt.** The entry had "ꜥwt ḫꜣst 'the game of the desert'". This is the remembered modern wording that pass 1 removed from U29, and it goes against the unit. The entry now gives 'the flocks of the hill-country', the beasts of the desert hills, with Maspero's 'chèvres sauvages'.

**Minor**
- **inw.** "the catch (of hunting)" is not a sense of the word. It was made to fit the remembered "catch of my hounds" that pass 1 removed. The entry now reads "what is brought: produce, gifts, tribute", with Maspero.
- **ḏꜣsi.** "keep in check" changes the force of Maspero's 'diriger', as pass 1 found in U43. The entry now reads "to direct, govern (?)".
- **msi.** "msyt, births" was given as if it were an established noun. It now carries (?), cites Maspero, and says that this msyt is not msyt 'supper'.
- **mḥty.** The entry had "feminine and plural mḥtt", which conflates the forms, and an unsupported derivation from "mḥt 'north'". It now reads "plural mḥtyw, feminine mḥtt, the feminine plural also written mḥtt".
- **Missing broadenings (2).**
  - rwi: the known entry is "go away, escape", but U45 uses it with r, 'go off against (a land) (?)'. Added.
  - wꜥ: the known entry is "one; someone", but U4 uses wꜥ pw, 'he is the only one'. Added "alone, unique".

**Style**
- **bꜣq.** "moringa" now carries (?), as in U22.
- **ꜥwꜣ.** The participle note, which was pinned to the reading of U41, was made general: 'robber', or passive 'one who has been robbed'.
- **ḥqꜣ (broaden).** The unsupported derivation "(from ḥqꜣ 'ruler')" was dropped. The U5 morph gloss was changed with it.

Checked and kept as the glosser wrote them: the other 68 entries and 16 broadenings. They include:
- grg: three senses, and the U30 morph gloss picks 'equip, prepare (?)'.
- ẖry, sḥ, ꜣḫ, nty, ꜥꜣ, ḫt, smꜣ, tr, sbi, ir, ḫr, n, r, ḥr, ḥnꜥ, wr, nfr, sḏm·n·f, ꜥb: each broadening keeps the old entry whole.
- wsṯn: "act rashly (?)" is kept, because it is the Ani glossary's sense of the word.

Counts (glossary): major 2, minor 6 (4 wrong entries + 2 missing broadenings), style 3.

**Total pass 2: major 2, minor 11, style 10.**

### Findings considered and refused
- **U10 `i` "as one who asks after him (?)".** "after him" is not in the Egyptian. However, the sense of šni is already marked doubtful, and the note gives Maspero's 'saluer'. Kept.
- **U36 `i` "keeping his tribe in hand" for m dꜣir.** dꜣir means 'subdue, bring under control', and the English keeps that force. Kept.
- **U67 `i` "or passed through".** The "or" is the English of a question of two alternatives, not an addition to the sense. In U37, pass 1 removed an "or" from a statement. Kept.
- **U16 mni·f as a narrative sḏm·f after rdi·n·f.** No n is written (Y5 N35 is mn with its complement). The drafter's label is the plain reading of the signs. Kept.
- **U12 D36 after ḥm and U0 X1 after ·s: phon with tr, not read.** This is the house practice for spelling-only signs (sinuhe-01's w). Kept.
- **U64 ink with W24 read in.** This is marked (?), and the note gives Maspero's noukou. Signs are never changed. Kept.
- **Say "nemtuti" (U51) and "renput" (U34, 44).** These agree with the published "nemtet" and "renpet". Kept.
- **selfcheck.py's flags on mk and wn.** The flags come from the Ani entries. The sinuhe entries have one sense each. No change.
