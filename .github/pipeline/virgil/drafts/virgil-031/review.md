# virgil-031 (G. IV.453–566): adversarial review, 2026-12-08

## Pass 1

I checked all 48 units and the top-level fields (`title`, `titleEn`, `part`, `about`). For each unit I checked:
- every grammatical label, quantity, elision list, "framing" / "enclosing" claim, cross-reference and outside claim in `n`;
- `t`→`l` word by word (tense, case, number, every *-que*, *et*, *iam*; the same line breaks);
- `l`↔`i`↔`n` agreement, and the narrative tense of `i` within each section;
- remembered English in `i`, with each `i` sentence read whole against memory of the familiar versions;
- the lines shared with the Aeneid, against our published `l`/`i`, which I read: 475–477 = Aen. 6.306–308 and the simile ~ 6.309–312 (aeneid-043), 480 = 6.439 (aeneid-044), 496 ~ 5.856 (aeneid-039), 499–502 ~ 5.740 and 2.790–791 (aeneid-038, aeneid-016), 548 ~ 3.548 (aeneid-022), 554 ~ 2.680 (aeneid-015).

No modern translation was opened and nothing was looked up on the web. The remembered-English checks were made from memory only.

**Speech marks, confirmed by script.** `t` and `l` each have 6 “ and 6 ”, in the same units. `i` has “ 2 / ” 2 (Proteus 453 → 527, Cyrene 531 → 547) and ‘ 3 / ’ 3 (Eurydice 494 → 497; the head's cry inside 523; the echo inside 527).

**Print issues: none, confirmed.** No misprint (rule 5b) and no missing mark (rule 5). *coercet* (480) without the Aeneid's diaeresis, *tartara* and *philomela* in lower case, *dixit* (499) with a small letter after *palmas!”*, *Vergilium*, and the unassimilated *adfata*, *adfectat*, *adspiciunt* and *inrita* are all Greenough's habits, kept.

**Advisory: none, confirmed.** Under `../aeneid/conventions.md` (sexual violence always; graphic detail rarely; never bowdlerize):
- Orpheus's death (521–522) is one line, *discerptum… sparsere per agros*, with no detail.
- The severed head (523) is a single phrase. The weight of the scene is the voice.
- The sacrifice (542) and the bees bursting from the carcasses (555–556) are brief, and milder than the bugonia at G. 4.295–314 (virgil-029, no advisory).
- Orithyia's abduction is named only in a note, as a fact of the myth.

**Outside claims, checked from memory and kept:** Taenarus (the cape in the southern Peloponnese with a cave to the dead); Rhesus the Thracian king killed at Troy (Aen. 1.469); Thrace as Mars's land; the Getae of the lower Danube; the Hebrus as Thrace's chief river; Orithyia, the Athenian princess carried off by the North Wind; *Actias* = Attic; the Cicones, a Thracian people; Oeagrus, Orpheus's father, a Thracian king; the Strymon, a Thracian river; the Tanais = the Don; the Hyperboreans and Rhipaean mountains of the legendary north; *Napaeae* < Greek *nape*, a glen; Lycaeus in Arcadia; black victims for the dead; Parthenope = Naples, named after a Siren; *Cocytus* "wailing"; Ixion's wheel (G. 3.38); Lethe's poppies (G. 1.78). **Softened:** Philomela (511; the Greek and Latin tellings differ on which sister became the nightingale) and the Octavian reference at 559–562 (now "usually taken of").

`units.json` was edited by script, `/tmp/claude-0/-home-user-Lectorium/081ab4d2-692f-585a-8cfa-973c3f29703e/scratchpad/edit031.py`:
- It makes exact replacements, each old string asserted to occur once in its field.
- It writes with `json.dumps(ensure_ascii=False, indent=1)` (`virgil_lib.jdump`'s format; re-dumping the untouched file gave the same bytes).
- It asserts that these are unchanged: `t`, `ln`, `v`, `p`, `title`, `titleEn` and `part`; the “ ” counts in `l` and `i`; and the ‘ ’ counts in `i`.
- It asserts that `l` keeps `t`'s line breaks, that `i` has no line break and that no `sc` is present. Notes stay at 15–140 words (now 39–126).

### Changes to units.json

| ln | field | before → after, and why | severity |
|---|---|---|---|
| 453 | i | "The anger that hounds you is not without a god behind it:" → "Some god's anger is at work against you, be sure of it:". The old wording had the shape of a familiar version ("Not without divine… is the wrath that pursues thee"). "at work" also catches *exercent*. | style |
| 454 | i | "it is pitiable Orpheus who is stirring up… — by no means what you deserve — unless the fates oppose him, and he rages bitterly" → "pitiable Orpheus is the one stirring up… — not in the measure you deserve — unless the fates stand in his way, and he is raging bitterly". "by no means what you deserve" read as "undeserved", against the note's reading (the penalty falls short of the guilt). "It is Orpheus… that seeks to rouse" is also a familiar version's shape. | minor |
| 457 | i | "She, as she fled from you headlong along the stream, a girl with death before her, never noticed" → "She, for her part, running headlong by the river to get away from you, a girl already marked for death, never saw". The old wording was close to "as headlong she fled from thee along the stream". | style |
| 464 | i | "comforting his heartsick love" → "easing the sickness of his love". "heartsick love" is a familiar version's phrase. | style |
| 473 | l | "drives them" → "drives (them)". The Latin has no object. Brackets are used as at virgil-030 405/446. | minor |
| 473 | i | "in numbers like the countless birds… when evening, or a winter rainstorm, sends them down off the mountains," → "as many as the birds that tuck themselves away in their thousands among the leaves when dusk, or a winter downpour, sends them down from the high ground,". The old wording followed a familiar version ("countless as the thousands of birds that hide in the leaves when evening or a wintry shower drives them from the hills"). | style |
| 475 | i | "laid on the pyre" → "laid on funeral pyres". The 475 `i` runs parallel to aeneid-043's ("youths set on the pyre"), and this keeps the two apart. | style |
| 478 | l | "and nine-fold Styx" → "and nine times over Styx". *noviens* is an adverb. | minor |
| 478 | i | "with its unmoving water… and the Styx, coiled nine times about, keeps them shut in." → "with its slow-moving water… and the Styx, coiling nine times through, walls them in.". *tarda* is "slow", not "unmoving", and "keeps them shut in" was close to aeneid-044's "keeps them penned". | style |
| 478 | n | "'alligat… coercet' — 'binds… confines', singular verbs with several subjects." → "'alligat' — 'binds', singular with several subjects; 'coercet' — 'confines', with 'Styx'.". *coercet* has one subject. | minor |
| 486 | i | "walking behind him — that was the condition Proserpina had set — when" → "walking behind him, as Proserpina's law required, when". The old wording was a familiar version's dash-and-clause ("— for that condition had Proserpine ordained —"). | style |
| 495 | l | "Fates call me" → "Fates call (me)". The Latin has no *me*. | minor |
| 500 | i | "with so much more he wanted to say; and the ferryman of Orcus would not let him cross the marsh that lay between a second time." → "with so many things he still wished to tell her; and the ferryman of Orcus would no longer allow him across the marsh that stood in his way.". The old final phrase read as "the marsh that lay between a second time". "so much more he wanted to say" was also close to our aeneid-016 `i` for the same Latin ("wanting to say much more"). | minor |
| 507 | i | "making the oak trees follow his song" → "drawing the oaks after him with his song". This was close to a familiar version ("making the oaks attend his strain"). | style |
| 511 | n | "a common noun here, in lower case: Philomela of the myth was turned into the bird (Ecl. 6.79)." → "a common noun here, in lower case, the bird named after Philomela of the myth (Ecl. 6.79).". The Greek and Latin tellings differ on which sister became the nightingale, so the claim is softened. | minor |
| 513 | i | "and she weeps the whole night through, and perched on a branch starts her pitiful song over and over, and fills the country far and wide with her grieving cries." → "but she weeps the night away, and from her seat on a bough begins her pitiful song again and again, and the country far and wide is filled with her grieving.". The old sentence tracked a familiar version step by step. *at* is now "but", as in `l` and `n`. | style |
| 516 | n | "plural with both subjects." → "plural with 'hymenaei', and 'Venus' shares the verb.". *hymenaei* is itself plural, so the plural is not owed to two subjects. | minor |
| 517 | i | "Alone he wandered the ice of the far North, the snow-bound Tanais and the plains that the Rhipaean frosts never leave," → "He went alone through the frozen lands of the far North, by the snow-bound Tanais, over plains that the Rhipaean frosts never let go,". The old wording followed a familiar version's order ("Alone he roamed the Hyperborean ice, the snowy Tanais…"). | style |
| 523 | l | "carrying it… was rolling it" → "carrying (it)… was rolling (it)". The Latin has no pronoun. | style |
| 523 | i | "Even then, while the Hebrus… bore the head… and rolled it along in mid-current, the voice by itself… as the breath left it — ‘Ah, Eurydice, unhappy Eurydice!’ —" → "Then too, as the Hebrus… carried the head… and rolled it down the middle of its stream, the voice on its own… while the breath left it — ‘Ah, unhappy Eurydice!’ —". The cry doubled a name the Latin gives once (*ah miseram Eurydicen*), against the note's count of the name. The frame followed a familiar version's order. | minor |
| 527 | l | "gave back" → "were giving back". *referebant* is imperfect, as `n` says. | minor |
| 528 | i | "So spoke Proteus, and with a leap he plunged into the deep sea," → "Thus far Proteus; then with a leap he threw himself into the deep water,". The old wording was nearly verbatim a familiar version ("So spake Proteus, and with a bound plunged into the deep sea"). Pass 2 revised this again. | style |
| 530 | l | "for unasked she addressed him, fearing:" → "for unasked she addressed the fearful one:". As worded, "fearing" read as Cyrene's. *timentem* is Aristaeus. | minor |
| 532 | i | "That is the whole cause of the sickness; this is why the Nymphs, with whom she used to dance in the tall groves, sent this miserable ruin on your bees." → "There you have the root of the whole sickness; it is for this that the Nymphs, who used to dance with her in the tall groves, brought this pitiful destruction on your bees.". The old sentence was close to a familiar version throughout. | style |
| 532 | n | "'omnis' — 'the whole', agreeing with 'causa'." → adds "(or genitive with 'morbi', 'of all the sickness')". *omnis* can be either case here. | minor |
| 534 | i | "for they will grant forgiveness to your prayers and put their anger aside." → "for they will forgive you when you pray, and let their anger go.". The old wording was close to "grant pardon to thy prayers, and abate their wrath". | style |
| 538 | i | "Pick out four fine bulls" → "Choose four fine bulls". "Pick out" opened a familiar version's sentence of the same shape. | style |
| 544 | i | "Then, when the ninth Dawn has shown her rising light," → "Later, when the ninth day's Dawn has shown her rising light,". This moves the sentence away from a familiar version's opening. | style |
| 547 | i | "and you will honour Eurydice, her anger soothed, with the sacrifice of a calf." → "and with the sacrifice of a calf you will honour Eurydice and soothe her anger.". *placatam* is proleptic (`n`). The old `i` placed the appeasement before the sacrifice and echoed "Eurydice, now appeased". | style |
| 552 | i | "Then, once the ninth Dawn has brought in" → "And when the ninth day's Dawn has brought in". This matches 544 and moves away from a familiar version. | style |
| 554 | n | "the words come also at Aen. 2.680." → "Aen. 2.680 has nearly the same words, 'subitum dictuque oritur mirabile monstrum'.". The Aeneid line has *dictuque* and *oritur*, so the repetition claim was not exact. | minor |
| 559 | n | "Octavian was settling the East after Actium." → "The lines are usually taken of Octavian in the East after Actium.". This softens a from-memory historical claim. | minor |
| 559 | i | "and setting out on the road to Olympus." → "and reaching for the road to Olympus.". *adfectat* is "aims at, strives for". | style |
| 563 | i | "In those days sweet Parthenope was nursing me, Virgil, as I flourished… — I who played at shepherds' songs and, with a young man's daring, sang of you" → "All that while sweet Parthenope kept me, Virgil, in her care, thriving in the pursuits of a leisure that won no fame: the same man who once amused himself with shepherds' songs and, young and bold, sang of you". Read whole, the sentence followed a familiar version's shape clause by clause ("In those days I, Virgil, was nursed of sweet Parthenope… — I who toyed with shepherds' songs, and, in youth's boldness, sang of thee, Tityrus…"). The house wording of Ecl. 1.1 ("in the shade of a broad beech") is kept. | style |
| about | — | "on condition that she follow behind him." → "on condition that he not look round at her on the way up.". *pone sequens* is how she walks. The condition, as the 486 note says, is that he must not look back. | minor |

Counts for pass 1: **0 major, 15 minor, 20 style** (35 replacements).

### Scansion

I ran the build's scanner (`scan_latin.scan_line`, as `build_virgil.py` calls it through `scan_story`) on all 114 lines and checked every line's syllable quantities by hand, not only the flagged ones. Counts were taken from the foot pattern (D = 3, S = 2, sixth foot 2). **12 lines are wrong in the scanner, and only 463 is flagged.** All 12 are now in `scan-fixes.json`, in the format of G4.444/447, each checked by script: stripped tokens equal the line's words, the feet are numbered 1–6, each of feet 1–5 is –⏑⏑ or ––, and the line ends in ×. A dry run of the build's fix-application step applied all 12 with no mismatch. These are the drafter's 12 proposals, all confirmed:

| line | hand scansion | scanner's error |
|---|---|---|
| G4.453 | nōn tē \| nūl-lī \| ūs ēx \| ēr-cēnt \| nū-mĭ-nĭs \| ī-rae (S S S S D, 13) | *irae* split into three syllables, and *nūmīnĭs* |
| G4.461 | ĭm-plē \| rūnt mōn \| tēs flē \| rūnt Rhŏ-dŏ \| pē-ĭ-ăe \| ār-cēs (S S S D D, 14) | *-ae* elided where it stands in hiatus; *Rhō-dō-pĕ* |
| G4.463 | āt-quĕ Gĕ \| tae āt \| qu(e) Hē-brŭs ĕt \| Āc-tĭ-ăs \| Ō-rī \| thyī-a (D S D D S, 15) | flagged; elided *Getae*, and *Hebrus et* / *Actias* given long |
| G4.465 | tē dūl \| cīs cōn \| iūnx tē \| sōl(o) īn \| lī-tŏ-rĕ \| sē-cūm (S S S S D, 13) | *coniunx* read *cŏ-nĭ-ūnx* |
| G4.476 | māg-nă-nĭ \| m(um) hē-rō \| ūm pŭ-ĕ \| r(i) īn-nūp \| tae-quĕ pŭ \| ēl-lae (D S D S D, 15; = Aen. 6.307's fix) | *magnā-*, *hĕ-rŏ-* |
| G4.485 | Iām-quĕ pĕ \| dēm rĕ-fĕ \| rēns cā \| sūs ē \| vā-sĕ-răt \| ōm-nēs (D D S S D, 15) | *rē-fē-*, *casŭs* |
| G4.515 | ĭn-tĕ-grăt \| ēt maes \| tīs lā \| tē lŏ-că \| quēs-tĭ-bŭs \| īm-plēt (D S S D D, 15) | *lă-tĕ*, *lō-cā* |
| G4.528 | haec Prō \| teūs ēt \| sē iāc \| tū dĕ-dĭt \| ae-quŏr ĭn \| āl-tum (S S S D D, 14) | *Proteus* three syllables |
| G4.533 | cūm quĭ-bŭs \| īl-lă chŏ \| rōs lū \| cīs ă-gĭ \| tā-băt ĭn \| āl-tīs (D D S D D, 16) | *lŭcĭs*, *āgī-* |
| G4.534 | ēx-ĭ-tĭ \| ūm mī \| sēr(e) ă-pĭ \| būs tū \| mū-nĕ-ră \| sūp-plēx (D S D S D, 15) | adverb *mĭsĕrē*, *āpī-* |
| G4.547 | plā-cā \| t(am) Eū-ry̆-dĭ \| cēn vĭ-tŭ \| lā vĕ-nĕ \| rā-bĕ-rĕ \| cae-sā (S D D D D, 16) | *E-u* split, *plăcā-* |
| G4.549 | ād dē \| lū-bră vĕ \| nīt mōn \| strā-tās \| ēx-cĭ-tăt \| ā-rās (S D S S D, 14) | *dĕlŭbra* (as G3.23) |

- **453, the question put to the reviewer:** *nullīus* has the long ī by nature, and the drafter's scansion already keeps it. That does not make the line scan. With nūllīŭs, the syllable *-ŭs* (open, before *e-xercent*) would have to open the third foot, which needs a long. With nūllĭŭs as a second-foot dactyl, the fifth foot would open on short *mĭ*. The 13 syllables need four spondees, so the final *-us* must be lengthened in the arsis, at the penthemimeral caesura, as the drafter says. **Confirmed.** The note's wording is right.
- **463:** I followed Aen. 12.83's hand fix for *Orithyia* (`5O–ri–6thyi–a×`, Greek υι long). It is the same quantity as the drafter's "thy–ia".
- **Flagged but right:** 484 (*Īxīŏnĭī*), 486, 494 (*Orpheu*), 504 and 526 (*āh*).
- **Hand-checked and right in the scanner:**
  - *Eurydice-* with *Eu* as one syllable: 490, 519, 525, 527.
  - *Orpheus* / *Orphei* as two syllables: 454, 545, 553.
  - *Oeagrius* (524), *Eumenides* (483) and *Euphrātēn* (561).
  - Consonantal i in *coniuge* (456, 504) and *obiectam* (503), and *adiit* (469) as three syllables.
  - Consonantal u in *mansuescere* (470).
  - *āĕrĭā* (508), *hy̆mĕnaeī* (516) and *Strȳmŏnis* (508).
  - *tardā* (479), *fūgit* (500), *raptā* (456, 504), *Stygiā… cumbā* (506), *tibī* at the caesura (498), *cālīgantem* (468) and *Cȳrēnē* (530).
  - *rāmo* (514), *pōpulea* (511), *vĕnit* (549, in the fix) and *lĭquĕfacta* (555).

### Findings refused or kept (checked, no change)

- **Tense, 548–558:** this part is in the present in `i` ("He loses no time… they see"), while 528–530 is past. Virgil himself moves from perfects (*dedit*, *torsit*, *adfata*) to presents (*facessit*, *venit*, *adspiciunt*) at the new section, and each section keeps one tense, so it is kept. The owner may prefer the past throughout, to match virgil-030.
- **Reading calls, all confirmed:**
  - 453 litotes;
  - 455 *haudquaquam ob meritum* with *poenas* (alternative named);
  - 457 *dum* with the subjunctive;
  - 479 *tardā… undā* with *inamabilis* (the metre);
  - 484 *vento* "in the wind" (others take it as "the wind dropped"; the note keeps it simple);
  - 491 *animi*;
  - 506 *frigida* nominative;
  - 520 *quo munere* (sense flagged uncertain);
  - 539 *viridis* genitive;
  - 541 *his* "most naturally" the victims;
  - 549 *vĕnit* present;
  - 562 *Olympo* dative;
  - 565 *iuventa* ablative of cause.
- **557 `l` "trailing"** for the passive infinitive *trahi*: kept, because `n` explains it ("a passive with the sense of 'trail'").
- **506 `i` "was being carried"** for *nabat*: kept, as a fair sense of "floated" in Charon's boat.
- **464 `i` "his dear wife"** for the vocative *dulcis coniunx*: kept. `n` explains the apostrophe, and a bare "you" in `i` would collide with Proteus's "you" to Aristaeus.
- **461 `i` "Orithyia, daughter of Attica"** for *Actias*: kept.
- **Elision lists:** checked against every line of every unit. All are right, including the units that begin mid-line (454, 461, 491, 500, 513, 534).
- **Framing and enclosing claims:** 497 *invalidas… palmas* and 538 *Quattuor… tauros* are words at the two ends of the line, and are right. No "half-line" claim is made.
- **Repetition claims:** these are exact against the published Aeneid `t`, after the 554 fix: 475–477 = Aen. 6.306–308; 480 = 6.439 (6.438 *tristisque palus inamabilis undae*); 3.548 begins *Haud mora, continuo*; 5.856 *natantia lumina* (Palinurus); 5.740 Anchises; 2.790–791 *multa volentem / dicere*; 550 = 538; 551 = 540 with *ducit*; 552 = 544 with *induxerat*.
- **Ecl. 1.1 house wording at 566:** it is kept in `l` and `i`.
- **`draft.py` is now stale** against the reviewed `units.json`. Do not re-run `make_units.py`.

## Pass 2

I re-read every unit whole, `l`, `i` and `n` together, as they now stand. I re-checked the speech-mark counts and the notes' repetition, framing and number claims by script, and checked the new `i` wording against the familiar versions and our Aeneid English.

| ln | field | before → after, and why | severity |
|---|---|---|---|
| 528 | i | "he threw himself into the deep water, and where he went in he set the foaming water spinning" → "he threw himself into the depths of the sea, and where he went in he set the foaming water spinning". Pass 1's wording repeated "water" in one sentence. | style |

Counts for pass 2: **0 major, 0 minor, 1 style.**

`new-renderings.md`: these cells were updated in place, and a "Reworded in review" line was added:
- `i`: 464–466, 486–489, 500–503, 507–510, 513–515, 523–526, 559–562 and 563–566;
- `l`: 495–496, 523–526 and 527.

All 20 rows match `units.json` (checked by script).

## For QUESTIONS.md

- **Reading calls, for the owner to overrule:**
  - 453 *nullīus* with final *-us* lengthened at the caesura;
  - 463 hiatus *Getae atque* with *Ōrīthyia* four syllables and a spondaic fifth foot;
  - 461 hiatus *Rhodopeiae arces*;
  - 484 *vento* "in the wind";
  - 455 *haudquaquam ob meritum* with *poenas*;
  - 520 *quo munere*;
  - 541 *his* the victims;
  - 548–558 kept in the present in `i`, as the Latin is, while 528–530 is past.
- **Scanner watch list, added:** 12 errors in 114 lines, only 1 flagged (463). Unflagged:
  - *irae* split and *nullius* (453);
  - hiatus at *Rhodopeiae arces* (461);
  - *coniunx* (465);
  - *magnanimum heroum* (476, as Aen. 6.307);
  - *Proteus* (528, as 388);
  - *Eurydicen* after elided *-am* (547);
  - right counts with wrong quantities at cost 0 in 485, 515, 533, 534 and 549 (*rĕfĕrens*, *lātē*, *lūcis*, *mīsēre*, *dēlūbra*).
- **Drafter watch list, added:**
  - Echoes of familiar versions were found in 18 `i` sentences, beyond those the drafter avoided: 453, 454, 457, 464, 473, 486, 507, 513, 517, 523, 528 (near-verbatim), 532, 534, 538, 544, 547, 552 and 563 (the whole sentence's shape). In this passage especially, read each sentence whole.
  - A repetition claim must quote what the other line has (554, Aen. 2.680).
  - An adverb made into an adjective in `l` (480 *noviens*, "nine-fold").
  - "Singular verbs with several subjects" said of a verb with one subject (480 *coercet*).
  - `i` doubled a word the Latin gives once (526).
  - An imperfect given as a simple past in `l` (527).
  - A participle object in `l` that reads as the subject's (530 *timentem*).
  - Pronouns the Latin lacks, added in `l` without brackets (474, 496, 524–525).
  - `i` close to our own Aeneid English for shared lines (477 "on the pyre", 480 "keeps them…", 501–502 "wanting to say much more").
  - The drafter's 12 hand scansions were all right this time.
