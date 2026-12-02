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
