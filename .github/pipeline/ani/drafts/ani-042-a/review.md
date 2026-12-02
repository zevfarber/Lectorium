# Review — ani-042-a (Spell 42)

## Pass 1

Checked: sign sequence against the established file (545 glyphs, identical, unchanged by this pass); rubric flags glyph by glyph against the established file (identical) and every note's red-ink sentence against the flags (all 21 correct, including the black iw of lines 4 and 9, the black n of lines 3 and 16, the black m of lines 1, 6 and 7); every glyph role/tr; morph coverage (every word fully covered); bolt O34 tr z everywhere; determinatives tr empty; q of the three split groups; say forms against the conventions and published parts; l word counts against the words; lemma strings against known-lemmas.json.

### Changes

- **U20 (ln 21) · w175 reading/say/morph/note · major** — The draft treated ꜥrw as a scribal slip ("The papyrus writes ꜥrw; read ꜥrꜥw") under lemma ꜥrꜥt. This is not a misprint. ꜥ-r-w is the plural of iꜥrt "uraeus" (iꜥrwt) written without its reed, which the house already reads as written in Spell 17 (ani-017-b: ꜥrwt, lemma iꜥrt), and here also without the feminine t. Both omissions are normal spelling, not a dropped sign that the sense allows only one way. Done: reading `ꜥrw`, say `aru`, lemma `iꜥrt`. Glyph roles are unchanged (U15 phon ꜥ, D21 phon r, G43 phon w, Z1 det). The misprint opening is removed, and the note now explains the spelling and cites Spell 17.
- **U7 (ln 8) · w64 glyph roles + note · major** — W10A was coded as the bꜣ-jar (signs-egyptian.json: biliteral bꜣ) but given role det with empty tr, as an "unread censer". A sign coded as the bꜣ-jar cannot also be described as the censer R7. Done: W10A → phon `bꜣ`, E10 → det (was log bꜣ), Z1 det unchanged. The note now says the sign is coded as the jar bꜣ, the ram is the classifier, and earlier parts write a censer (R7) before the ram. The word is the same either way.
- **U19 (ln 20) · l / i / note · minor** — l "Sah" and i "Sah (Orion)" did not follow the published rendering. ani-023-024 renders sꜣḥ as "Orion" in l and i, with say `Sah`. Done: l "Orion", i "… are Orion."; the note says the name is rendered Orion as in the published parts. Say stays `Sah`.
- **about · minor** — "so that no part of him is left without a god's power" is the purpose stated in the rest of the chapter, which is not on Ani's papyrus. Ani's text does not support it. "From the hair to the toes" also presented the doubtful last member as certain. Done: "each part, from the hair downwards, is named as a god." The rest of the about was left as it was. "It stands on Plate 32, where in Budge's edition it follows the Confession of Spell 125" is phrased as Budge's edition order and matches the established file (Plate XXXII; p. 213 after the Appendix that follows the Confession).
- **U0 (ln 1) · note · minor** — "the list goes down the body to the toes, and each member becomes a god" also presented line 21's member as certain. Done: "… to the toes (?) of line 21, and each member is named as a god."
- **U3 (ln 4) · l · style** — msḏr is written in the singular with no dual. The note says both ears are meant, but l gave "the-ears" as if it were the written form. Done: l "the-ear(s)"; i unchanged ("The ears").
- **U10 (ln 11) · note · style** — The note did not say what the cobra after sꜣw classifies (the published parts give Sais the town sign). Done: the note now says it is the goddess classifier, standing after the place name and classifying the whole title.

### Drafter's doubts: rulings

- **w34 spty / w142 mnty (chick w kept as phon with tr w but absent from the reading)** — Refused change. Keeping an unread w as `phon` with tr `w` is house practice. Published precedents include ꜣḫ (G43 phon w, ani-015-b, ani-124), bs (ani-125-address), sr and sḏm (ani-133), ir·n·k (ani-015-c), sgr·n·i (ani-125-introduction). In both units the note says the w is left out of the reading and why, which is what the rule asks. Reading spwt (a plural) is excluded by the two strokes Z4 = dual y; mntw-type plural likewise. The two notes cross-refer and are consistent.
- **w50 nḥdw vs nḥbt** — Refused change. The papyrus has the hand d (D46), not the foot b. More than one reading is possible (a d-for-b slip for nḥbt, which line 9 already uses, or an unrecognised word), so the misprints rule does not allow correcting it. The draft translates what stands, marks "(?)" and says so. New lemma `nḥdw` kept.
- **w64 W10A** — Changed (above).
- **w172 ꜥrw → ꜥrꜥw** — Changed (above): not a misprint; lemma iꜥrt, reading ꜥrw.
- **w166 sꜣḥw** — Accepted. The known lemma sꜣḥ has "toe" and ani-125-address renders it "toe (?)". The plural w is written. The "(?)" in l and i and the note's statement that no classifier is written are right. Budge's "leg-bones" is not followed, and that is correctly noted.
- **w9 ḥr with F51** — Accepted. ḥr is followed by the genitive n Wsir, so the suffix ·i (Budge's ḥrà) is grammatically excluded. The curl is the body-part classifier coded F51 in every other line of the spell, and D2 log + Z1 det follows house usage (93×).
- **Splits w107 (nbw | ḫr-ꜥḥꜣw), w115 (ꜥꜣ | šfyt), w132 (irt | ḥr)** — Accepted. Each split is stated in its note. The sign sequence is unchanged, and the re-indexed q values check: nbw 0:1 / ḫr-ꜥḥꜣw 0:1-2-3-4-5*6:7-8; ꜥꜣ 0:1:2 / šfyt 0:1*2-3-4-5-6:7-8; irt 0:1*2 / ḥr 0-1.

### Checked and found correct (no change)

- **Grammar label in U0 (the construction)** — iw + noun + genitive + m + noun is iw introducing an adverbial-predicate sentence, with m of predication (equivalence) and no verb "to be" written. The note states this correctly. iw is labelled as the particle that opens a statement, is not translated, and is lemma iw, matching the known entry. U2's remark that the genitive is written n throughout (strictly nt / nw) is correct.
- **Genitive n** — all 21 use lemma `ny`.
- **Duals and plurals** — irty (D4 log irt + D4 det, as ani-133); ꜥwy and rdwy (y then w, as ani-133 / precedent ꜥwy); ḏbꜥw (as ani-017-b); ꜥnḫw with Z2 only (unwritten w, as nbw + Z2, 20× published).
- **Complements and bolt** — sꜣw O34 comp z (as ani-084, ani-175); sꜣḥ S29 comp s; Nut G43 comp w; ḥnn V28 comp ḥ, N35 comp n; Z9 with empty tr beside the viper in iwf / šfyt is the house Z9 I9.
- **Cross-references in notes** — Plate 18 for ibḥw-with-tusk and ꜥꜣ šfyt (ani-074-008-002-009-132-010, Plate 18): true. Seth with N37 / O39 / Q3 in other parts: true. "lord of Mendes … as in Spell 125" (ani-125-introduction, bꜣ nb ḏdt): true. Serqet written with the scorpion in Spell 175: true.
- **Budge-isms** — none in any l / i ("true of voice" throughout, never "triumphant"; "the Great of Awe", not Budge's "Mighty of Terror"; "Wepwawet", "Serqet", "Wadjet", "Sekhmet", not Budge's Ap-uat / Uatchit / Sekhet). No modern-translation wording recognised.
- **Refused: U12 i "is the lords of Kher-aha"** — the English verb agrees with the singular subject, as it must. Changing it to "are" would misrepresent the subject.
- **Refused: reading ḫr-ꜥḥꜣw with the coil w read** — Budge reads it, it is written, and say keeps the house name Kher-aha. Leaving the w unread would also be defensible, so there is no reason to change it.

### Lemmas

- **Not in known-lemmas.json** (glossary entries needed): `msḏr` (ear), `spt` (lip; dual spty), `nḥdw` (a part of the body, perhaps the neck (?); not known otherwise), `nḥbt` (neck, nape), `ꜥšꜥšt` (a part of the body, throat (?)).
- **Known but too narrow for this part (__broaden__):** `mrt` (entry is only "dependants, serfs"; here Meret, a goddess); `šnꜥ` (entry is only the verb "turn back"; here a part of the body, forearms (?)); `ḫpd` (entry "hindquarters (?)"; here buttocks); `srqt` (entry says "written with the scorpion"; here spelled out s-r-q-t). `iꜥrt` (now used) is adequate as it stands.

## Pass 2

Checked afresh: every glyph role/tr against the reading and Budge's transliteration (glyph codes and order untouched; only l and three notes changed in units.json); say forms against house precedent (irty, ꜥwy "awy", rdwy "reduy", mnty "menty", irt D4 log ir + X1 t, Nu, nbt under lemma nb, ẖt, psd, iwf with Z9, šfyt all match published parts); l word counts (all 21 match their words); the 21 parallel units for consistency (iw / n / Wsir ꜣny / mꜣꜥ-ḫrw / m identical in coding, say and lemma; red-ink sentences agree with the flags); grammatical labels (adverbial-predicate sentence with m of predication, direct genitives, adjective + noun ꜥꜣ šfyt, participle ꜥnḫw); sign descriptions in notes and glosses against signs-egyptian.json names (F31 "three fox skins", Aa1 "sieve / placenta", Q3 "stool", D58 "foot / lower leg", G21 "guinea fowl", D25 "two lips with teeth", M36 "bundle of flax stems", F32 "animal's belly", O29 "wooden column": all agree); cross-references (Merty with two eyes and the cobra in ani-029-027-058-059: true); lemma coverage (every morph lemma is in known-lemmas.json or gloss.json; every __broaden__ starts with the old entry whole, then " · "). No Budge-isms or remembered modern wording found.

### Units changes

- **U17 (ln 18) · note · minor** — "mnt is taken as 'thigh', as in the published parts" overstated the precedent: ani-018-b renders mnt "the thigh (?)", with a query, and another published part renders the dual with leg classifiers "the two legs"; the known lemma is "thigh, leg (?)". Done: the note now says it follows Spell 18's "the thigh (?)", mentions the "two legs" rendering, gives Budge's "hips", and says hip, thigh or leg is not certain. l / i unchanged.
- **U12 (ln 13) · note · minor** — The arm U15 after the town sign was stated as fact to be "the classifier of ꜥḥꜣ 'fight'". A plain arm is not that classifier (the arms with weapons); it is at best a reduced form of it. Done: "not read: perhaps a reduced form of the classifier of ꜥḥꜣ 'fight', the arms with weapons". Also the note called T28 "the block ḫr" without saying the sign normally writes ẖr (signs-egyptian.json: butcher's block, ẖr). Done: "the butcher's block (coded T28, approximate), which normally writes ẖr and here stands for ḫr, as in Spell 15". The glyph tr stays ḫr, as ani-015-b.
- **U10 (ln 11) · l + note · style** — l "the-forearms(?)" gave a plural that is not written (no strokes, no dual); pass 1 made the same correction for the ears in U3 ("the-ear(s)"). Done: l "the-forearm(s)(?)"; the note now says no plural or dual ending is written and both are meant, as with the ears. i unchanged.

### Gloss changes

- **msḏr · meaning/grammar · minor** — Gave an invented dual "msḏrwy 'the two ears'", which is not in the text (the unit says no dual ending is shown), and described the writing incompletely. Done: dual removed; writing given as the three fox-skins ms, the folded cloth s, the flax bundle ḏr and the ear as classifier (names as in signs-egyptian.json).
- **šnꜥ (__broaden__) · added sense · minor** — Added "plural 'forearms'", a form not written (the unit has no plural mark), and attached the noun as a bare continuation of the verb. Done: "· a second word of the same spelling: forearm (?), a part of the arm (noun; …; Budge: śenā, 'the fore-arms')". Old entry kept whole.
- **ḫpd (__broaden__) · added sense · style** — The new "buttocks" sense repeated "noun; plural ḫpdw" already in the old entry's hindquarters sense, and listed the chick w and plural strokes as if part of the lemma. Done: "· also buttocks, in a list of the parts of the body (written with the placenta ḫ, the stool p and the hand d, with the body-part curl as classifier; Budge: χeptu, 'the buttocks')". Old entry kept whole.
- **mrt (__broaden__) · added sense · style** — "also the goddess Meret" presented a different word as a sense of "dependants, serfs". Done: "· a second word of the same spelling: Meret, a goddess (goddess's name; …; Budge: Mert)". Old entry kept whole.
- **srqt (__broaden__) · added sense · style** — Lacked Budge's spelling for this writing. Done: "· also spelled out, the bolt s, r, q and t, with the cobra as classifier and no scorpion (Budge: Serqet)". Old entry kept whole.

### Refused findings

- **U12 T28 tr ḫr (sign value ẖr)** — kept: house precedent ani-015-b codes T28 phon ḫr in ḫr-ꜥḥꜣ; the note now explains the value instead.
- **U15 coded as the "arm" vs signs-egyptian.json "sledge" (U1, U7, U9, U10, U12, U20 and the ꜥšꜥšt gloss)** — kept: the house codes the arm of this type as U15 (U15 phon ꜥ 131× in published parts) and the notes say so.
- **say spty "septy", irty "irty", mnty "menty" vs "e between consonants"; ꜥwy "awy" vs rdwy "reduy"** — kept: each matches its published precedent (ani-133, ani-125-address, ani-044-045-046-050-093, ani-074 / ani-043).
- **U12 i "is the lords of Kher-aha"** — not relitigated (pass-1 ruling).
- **U6 nḥdw Z4 as det; U4 / U17 unread w; U11 Aa21 phon ẖ** — pass-1 / establish rulings, not clearly wrong (Aa21 is in fact the sign that can write Seth's name).
- **Gloss spt, nḥdw, nḥbt, ꜥšꜥšt** — checked and left: format right, doubt marked where the units mark it, sign descriptions agree with signs-egyptian.json and with the notes.
