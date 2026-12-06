# virgil-012 (G. I.118–203) — adversarial review, 2026-12-06

Two full passes over all 31 units and `about`: grammar, quantity, attribution and realia claims in `n`; `t`→`l` word by word;
`l`↔`i`; remembered English; the house rendering of 1.145–146. All 86 lines were also scanned by hand against the scanner's
output. Edits were made by script: load the JSON, change `about`/`l`/`i`/`n` by exact replacement (each old string asserted to
occur once), write with `virgil_lib.jdump`. Nothing was retyped. The script asserted that every unit's `t`, `ln`, `p` and `v` are
unchanged, that `title`/`titleEn`/`part` are unchanged, that every `l` has as many line breaks as its `t`, that no `i` has a
line break, that every note is at most 140 words, and that no `sc` exists. 23 of 31 units changed, plus `about`. No speech marks
in this part (Georgics TEI). There are three sections (118, 160, 176), and `p` is right on all three.

**`draft.py` predates this review** and was not updated. `make_units.py` must not be re-run, because it would overwrite these
edits. `units.json` is the source of record for this part.

The build's tiling check was reproduced: the units join to the source exactly, and every unit ends at punctuation (unlike
virgil-011). The build's scansion step was reproduced in a scratch script: the scanner on the units, `scan-fixes.json` applied
with the build's word check, then the validator's six-feet / 12–17 syllables / foot-pattern check. All 4 new fixes apply and all
86 lines pass. `build_virgil.py` has no dry-run mode, so the build was not run.

## Changes to units.json

| ln | field | before → after | severity |
|---|---|---|---|
| about | — | "Greenough's text is set in three paragraphs, at lines 118, 160 and 176; he brackets" (the Georgics TEI has no paragraphs; these are Perseus's sections, as fixed in 011) → "The text is divided into three sections (Perseus's), at lines 118, 160 and 176; Greenough brackets" | minor |
| about | — | "The paragraph ends with the poem's most famous words" (145–146 is mid-section; the section runs to 159) → "At its height come the poem's most famous words" | minor |
| 118 | n | "cranes from the Strymon in Thrace, wintering in Italy" (unsupported realia) → "migrants that come down on the sown fields" | minor |
| 121 | l | "the way not easy to be willed" (makes *voluit* a passive infinitive) → "not easy to be the way he willed" (*haud facilem esse viam voluit*, in order). House rendering in new-renderings.md updated | minor |
| 129 | n | "'serpentibus… atris' frames the rest of the line" (**false**: it encloses only *addidit*) → "dative with 'addidit', which stands between them" | minor |
| 133 | l | "[So that from the flint's veins …]" (disagrees with the note and `i`, which take *venis* with *abstrusum*, "hidden in the veins") → "in the flint's veins" | minor |
| 133 | n | "'usus' — 'experience, practice', the need that drives invention" (conflates *usus* with need/*egestas*) → "'experience, practice', pictured as a smith" | minor |
| 136 | n | "'alnos… cavatas' frames the line" (**false**: *Tunc* precedes) → "'alnos… cavatas' — 'hollowed alders'" | minor |
| 147 | n | "(7, and Triptolemus at 19)" (Virgil does not name him at 19; 011 hedged it) → "(7, and the boy at 19, most likely Triptolemus)" | minor |
| 150 | l | "would eat mildew" (note and `i` say "rust"; "evil mildew" is also familiar wording) → "would eat rust" | minor |
| 152 | n | "'interque' is read 'interqu' nitentia' (elision)" (**false**: *-que* stands before a consonant; the elision is *tribolique, interque*) → "'tribolique, interque' is read 'triboliqu' interque' (elision; nothing is elided before 'nitentia')" | minor |
| 152 | n | "a spiny weed named after the iron caltrop" (which was named after which is not known) → "that shares its name with the iron caltrop" | minor |
| 155 | l | "and, shaken, your hunger" (no possessive in the Latin) → "and, shaken, hunger" | minor |
| 155 | n | "'concussa… quercu' — ablative absolute, 'an oak (being) shaken'" (it is the means of *solabere*, as `l` "with an oak" and `i` show) → "ablative of means, 'with a shaken oak'" | minor |
| 165 | n | "she taught his son Triptolemus to farm (19)" (stated as fact; Triptolemus is Celeus's son only in some versions, and 19 does not name him) → "in one version his son was Triptolemus, whom she taught to farm" | minor |
| 169 | n | "'ulmus' … held back to the end" (*aratri* ends the line) → "held back until late in the second line" | minor |
| 169 | n | "'curvi… aratri' frames the second line" (**false**: *in burim et* precede) → "split around 'formam accipit ulmus'" | minor |
| 178 | i | "…so that weeds do not come up … and then all kinds of pests make sport of you:" (reads *tum inludant* as a main clause; the note rightly keeps it inside the *ne* clause) → "…so that weeds will not come up through it, or the floor give way to dust and crack, and so leave all kinds of pests free to make sport of you:" (also reworded for echo: "First of all, the threshing-floor must be levelled with a great roller, … made firm with clay that binds" was close to a familiar version) | minor |
| 184 | n | "'bufo' … a word found only here in classical Latin" (unverifiable absolute) → "a rare word in classical Latin" | minor |
| 184 | n | "'inopi… senectae' frames the line" (**false**: *curculio atque* precede) → "split around 'metuens formica'" | minor |
| 184 | n | "The provident ant … was already proverbial in Hesiod" (overstated) → "is the ant of the old fable of the ant and the grasshopper" | minor |
| 189 | n | "'magna… tritura' frames the line around 'cum magno… calore'" (**false**: *calore* ends the line, after *tritura*) → "'magna… tritura' and 'magno… calore' interlock" | minor |
| 191 | n | "'pinguis palea… culmos' frames the line" (**false**: *nequiquam* precedes) → "'pinguis… culmos' encloses 'palea teret area'" | minor |
| 197 | n | "'legeret' — imperfect subjunctive in an unreal condition, 'were not picking'" (it is a past general condition depending on *degenerare* after *vidi*, not contrary to fact) → "the condition goes with 'degenerare' and the past 'vidi', 'unless… picked'" | minor |
| 199 | n | "Hesiod's ages of men, each worse than the last" (Hesiod's age of heroes is better than the bronze) → "sinking from gold to iron" | minor |
| 118 | n | "two negatives make a strong positive: 'they do (some) harm …'" (self-contradictory) → "make a positive: 'they do harm all the same'" | style |
| 129 | i | "put deadly poison into the black snakes, told wolves to hunt …, shook the honey from the leaves, … and stopped the wine that used to run in streams everywhere," (familiar wording) → "put an evil venom into the black snakes, set the wolves to hunting and the sea to heaving, knocked the honey off the leaves, … and held back the wine that once ran in rivulets on every side," | style |
| 136 | n | added the quantities of 138: "Plē-ĭ-ă \| dās: its Greek -as, normally short, is lengthened at the beat; that of 'Hyadas' is long by position" (fix G1.138) | style |
| 139 | i | "and another trails a wet net of flax through the sea" (familiar) → "and another hauls his wet flaxen net across the open sea" | style |
| 147 | i | "Ceres was the first to teach men to turn the earth with iron, when the acorns and strawberry-tree fruit of the sacred wood were running out" (near-verbatim a familiar prose version) → "It was Ceres who first taught men to break the ground with iron, when the holy wood was running short of acorns and strawberry-tree fruit" | style |
| 150 | i | "the idle thistle bristled in the fields" (familiar "the lazy thistle bristled in the fields") → "the good-for-nothing thistle stood bristling over the fields" | style |
| 152 | i | "a prickly forest springs up instead, burrs and caltrops" (familiar) → "a rough forest of weeds rises in their place, burrs and caltrops" | style |
| 162 | i | "the slow-rolling wagons" (familiar "slow-rolling wains") → "the wagons of the Mother of Eleusis that roll along so slowly" | style |
| 165 | i | "the cheap wicker gear of Celeus" (familiar "cheap wicker-ware of Celeus") → "Celeus's cheap gear of woven twigs" | style |
| 171 | i | "To this are fitted a pole that stretches eight feet forward …, and two earth-boards," (familiar) → "Onto this beam go a pole running out eight feet from its base and a pair of earth-boards," | style |
| 172 | i | "and the share-beams, with a double back, are fitted on. The light lime-tree is felled in good time for the yoke, and the tall beech for the handle …; and the timber is hung over the hearth, for the smoke to season it." (familiar) → "and share-beams whose backs are doubled are fixed to it. The lime, a light wood, is cut well ahead of time for the yoke, and a tall beech for the handle that steers the base of the plough from behind; and the smoke tests the timber where it hangs above the hearth." (*explorat*, "tests", as `l`) | style |
| 172 | n | "'currus… imos'" → adds "accusative plural" (supports fix G1.174, *currūs*) | style |
| 178 | n | "'creta… tenaci' frames: 'with binding clay'" → adds "(crētā, both vowels long; 'sŏlĭdanda' begins with two short syllables)" (fix G1.179) | style |
| 181 | i | "has set up house under the ground and built his own granaries there, or the blind moles have dug their burrows" (familiar) → "has made his home under the ground and laid out barns there, or moles that cannot see have dug out their dens" | style |
| 187 | i | "dresses itself thickly in blossom and bends down its sweet-smelling branches" (familiar "clothes itself thickly with blossom and bends its fragrant boughs") → "puts on a dense cloak of blossom and bows its sweet-smelling branches down" | style |

Counts: **0 major, 25 minor, 15 style** (40 changes) in `units.json` and `about`; **4 scanner errors** fixed in
`scan-fixes.json` (below). The 1.122 `l` correction is carried into the 1.121–124 row of new-renderings.md, and the `i`
rewordings are recorded there in a new "Reworded in review" table with the avoided phrasings.

## Refused or kept findings (checked, no change)

- **House rendering 1.145–146**: `l` "Toil all things has conquered, / relentless, …", `i` "Relentless work has won through
  everything, …", as decided (capitalised because the unit begins a sentence). Kept.
- **154** follows the published Ecl. 5.37 ("unlucky darnel and barren … oats" in `l`, "wretched darnel and … barren wild oats"
  in `i`); checked against virgil-005.json. Kept.
- **199–200 `l`** "into the worse rush and … backward be borne": the two bare English infinitives fit both readings the note
  gives (historic infinitives, or after *vidi*, "I have seen all things rush … and be borne"). Kept.
- **143–145 parenthesis without a closing mark** and **172 no stop after *dorso***: the print, reported by the drafter, noted in
  `n`, English reads the break. Agreed; a source matter, not review's.
- **118 note** "'sint… experti' … is split by its subject 'labores'": the subject is not all that intervenes, but the claim is
  true. Kept.
- **125 note** "as in Hesiod and Ecl. 4": Hesiod's golden race has no labour, though nothing on property; the sentence reads as
  attaching the comparison to the absence of labour. Kept.
- **133 note**, "Greenough judged it [135] not Virgil's, though other editors keep it": his brackets mean as much; true that
  modern editors keep it. Kept.
- **147 note**, *sacrae… silvae* genitive "(some take it as nominative plural)": the usual reading, hedged. Kept.
- **165 note**, the winnowing-fan in the Mysteries of Dionysus/Iacchus: standard (Servius). Kept.
- **181 note**, monosyllabic line-end *mus*: true and apt. **183**, masculine *capti* with *talpae*: true (Servius notes it).
- **199 note**, *ruere… referri* as "historic infinitives stating a general truth": an unusual use but the commentators' reading of
  this line; the alternative (after *vidi*) is given. Kept. Lucretius 2.1150–74 checked.
- **201 note**, *atque* "and at once" after comparisons: the old reading (Gellius, Servius). Kept.
- Other from-memory claims checked and kept: Robigus and the Robigalia in April (150); *esset* from *edo* (151); Callisto and
  Lycaon, Pleiades and Hyades in Taurus (138); Hesiod on Zeus hiding fire and Prometheus (131); Ecl. 4.30 honey from oaks (131);
  *quot annis* printed as two words (198); *inprobus*, *inludant*, *humida*, *adsiduis*, *vomis* as Greenough's spellings.
- **Remembered English**: checked for every unit. Rephrased where listed above. Kept as drafted: 121–124, 125–128, 133–134,
  146, 167–168, 186, 199–200 and 201–203 (the drafter's new renderings, which avoid the familiar wording), and 136–138, 160–161,
  176–177, 189–192, 193–196, 197–199, where the English is distinct or the closeness is only the literal sense.
- **Notes over 140 words**: none (the longest is 138). **Advisory: none, agreed.**

## Scansion (all 86 lines hand-scanned)

Scanner errors, all entered in `scan-fixes.json` with reasons ("why"). **4 added: 2 flagged, 2 unflagged.**

| key | flagged? | error |
|---|---|---|
| G1.138 | yes (COSTLY) | *Plēĭădās* four syllables, its -as lengthened at the beat; *Hyădās* -as long by position before *cl*: Plē-ĭ-ă \| dās Hy-ă \| dās clā \| ram-quĕ Ly \| cā-ŏ-nis \| Arc-ton. The scanner ran *Ple-ia* into two long syllables (14 for 15) |
| G1.166 | yes (COSTLY) | *Ĭacchī* three syllables, vocalic I: van-nŭs Ĭ \| ac-chī. The scanner read a consonantal I and made *vannus* a spondee (14 for 15) |
| G1.174 | no | *stīvăquĕ* a dactyl; *currūs* (acc. pl.) and *ā* long: stī-vă-quĕ \| quae cur \| rūs ā \| ter-gō \| tor-quĕ-ăt \| ī-mōs. The scanner made *va*, *que* long and *rus*, *a* short (right count, wrong quantities) |
| G1.179 | no | *crētā* (abl.) both long, *sŏlĭdanda* short-short: n(u) et crē \| tā sŏ-lĭ \| dan-dă tĕ \| nā-cī. The scanner had *cre*, *ta* short and *so*, *li* long (right count, wrong quantities) |

Confirmed correct by hand (no entry), including the watch list: 163 *tardaqu(e) Ĕleusīnae* (*eu* a diphthong, *E* short in the
elided foot: tar-dă-qu(e) Ĕ \| leu-sī \| nae mā); 165 *Cĕlĕī* three syllables, *praetĕrĕā* with long final *a*; 166
*arbŭtĕae*; 198 *quŏt annīs*; 164 *trībŭlăquĕ trăhĕaequ(e) et*, with *trī-* long (the line requires it) and *-que* long by position
before *tr* (as 153 *lappaeque tribolique*); 120 *Strȳmŏnĭaeque*; 186 *curcŭlĭ(o) atqu(e)*; 138 *Lycāŏnis*. Consonantal i after a
word or prefix: 125 *Ante Iovem*, 141 *funda iam*, 148 *cum iam*, 173 *iugo*, 200 *peius* (*pei-ius*, first syllable long). No
hiatus in this part: 201 *qui adverso* and 203 *atque illum in* elide normally. Also: 151 *ēsset* (from *edo*) and *rōbīgo*; 160
*ā-grestibus* long by position before *gr* (the line needs it), 200 *rē-tro* likewise (as Aen. 2.169); 162 *vōmis*; 170 *būrim*;
171 *Huic* one syllable; 172 *bīn(ae) aures*; 176 *tibī* at the caesura; 183 *fōdēre* (perfect); 184 *būfo*; 191 *exūberat*;
192 *nēquīquam*, *paleā*. Where the scanner's ‖ sits at a different caesura from the sense pause, the quantities are right and no
entry was made.

## For QUESTIONS.md

- `draft.py` is stale against the reviewed `units.json`. Do not re-run `make_units.py` for this part without first carrying
  these edits into `draft.py`.
- Scanner watch list, added: the two flagged lines were right to be flagged (*Pleiadas* synizesis; *Iacchi* consonantal I). Two
  more plain quantity errors with the right syllable count went unflagged (*stivaque … currus a*, *creta solidanda*), as with
  four lines of virgil-011: only a syllable-by-syllable check catches them.
- Recurring drafting fault, again: false "frames the line" claims (six in this part: 129, 136, 169, 184, 189, 191), plus a
  misplaced elision at 152. Drafters should check the first and last words of the line before writing "frames the line".
