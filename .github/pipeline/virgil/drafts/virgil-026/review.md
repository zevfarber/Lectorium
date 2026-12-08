# virgil-026 (G. III.478–566): adversarial review, 2026-12-08

## Pass 1

I checked all 35 units and the top-level fields (`title`, `titleEn`, `part`, `about`). For each unit I checked:
- every grammatical label, quantity, elision list, "framing" and "between" claim, cross-reference and realia claim in `n`;
- `t`→`l` word by word;
- `l`↔`i`↔`n` agreement;
- remembered English in `i`. This passage is well known, so I read every `i` against memory of the familiar versions.

I hand-scanned all 89 lines, with 549 in its corrected reading. No modern translation was opened and nothing was looked up on the web.

**Cross-references** were checked in `source/virgil-greenough.json` and the published `aeneid-*.json`, and all are right:
- G. 3.459 *profuit… avertere*; G. 3.474 *Tum sciat*;
- G. 2.4 and 2.7 *Lenaee*; G. 2.143 *Bacchi Massicus humor*; G. 2.374 *silvestres uri*;
- Ecl. 8.54 *electra*; Ecl. 8.28 *timidi… dammae*;
- Aen. 6.555 and 6.571 *Tisiphone* (aeneid-045); Aen. 10.761 *pallida Tisiphone… saevit* (aeneid-080). Our `i` is distinct from aeneid-080's "raged".

**Top-level fields.** `titleEn`/`part` carry the cite from `parts.json` (`G. III.478–566`), and `p` is set at 478 and 525 only.

**The corrected line.** Line 549 is corrected through `emend.json`. Unit 548–550's note opens "The print has 'artes nocent quaesitaeque', a transposition no hexameter fits, for 'quaesitaeque nocent artes', corrected here." That meets the conventions and the build check. No speeches fall in the part.

**Outside claims** are general and true. Lucretius is named only in `about`, and only for the certain fact that his poem ends with a plague.

**How `units.json` was edited.** The script is `/tmp/claude-0/-home-user-Lectorium/30c7ea98-97a7-550d-8f51-b62c94314428/scratchpad/edit026.py`. It makes exact replacements, asserts each old string occurs once, and writes with `json.dumps(ensure_ascii=False, indent=1)`; the untouched file round-tripped byte for byte. The script asserted:
- `t`, `ln`, `p`, `v`, `title`, `titleEn` and `part` are unchanged;
- each `l` has as many line breaks as its `t`, and no `i` has one;
- every note is 15–140 words (now 58–117);
- no `sc` exists;
- the 548 note still opens "The print has".

**`draft.py` predates this review. Do not re-run `make_units.py`.**

### Changes to units.json

| ln | field | before → after, and why | severity |
|---|---|---|---|
| 482 | i | "had shrivelled the poor limbs, a watery humour would well up in its turn and draw into itself all the bones" → "had drawn the poor limbs tight and wasted them, a flood of liquid would rise in its turn and take all the bones into itself". The old wording, with "shrivelled", "watery humour" and "draw into itself all the bones", sat too close to a familiar version. | minor |
| 482 | n | "Elision: 'omniaque in'" → "Elisions: 'ubi ignea', 'omniaque in'". *ub(i) ignea* in 482 was missing. | minor |
| 482 | n | "'ignea… sitis' — 'fiery thirst', framing;" → "across the line-break, with 'venis omnibus acta' between;". The pair frames nothing: *ignea* ends 482 and *sitis* stands mid-483 (drafter watch list: "framing" only for words at the two ends). | minor |
| 498 | l | "Sinks, unlucky, his old pursuits and forgetful of grass," → "Sinks, unlucky, of his pursuits and forgetful of grass,". "old" is not in the Latin, and the genitive *studiorum* had lost its "of". | minor |
| 503 | n | "'Haec… signa' — 'these signs', framing the line, with 'ante exitium'… between" → "far apart, with 'ante exitium', 'before death', and 'primis dant' between". *signa* is not the last word, and *primis dant* also stands between. | minor |
| 511 | i | "and save that madness for our enemies!" → "and turn that delusion on our enemies!". The old wording was close to the drafter's own avoided "and that madness to our foes". It now agrees with `l` "delusion". Row updated. | minor |
| 511 | n | "'and that madness to our enemies'" → "'and that delusion (madness) to our enemies'". This keeps the note in step with `l`/`i`. | style |
| 520 | n | "Elision: 'umbrae altorum'" → "Elisions: 'umbrae altorum', 'movere animum'". *mover(e) animum* in 521 was missing. | minor |
| 525 | n | "'terras… gravis'… split by 'vomere… invertisse'" → "split by 'invertisse' and the line-break". *vomere* stands before *terras*, so only *invertisse* separates the pair. | minor |
| 528 | n | "Elision: 'liquidi atque'" → "Elisions: 'liquidi atque', 'atque exercita'". *atqu(e) exercita* in 529 was missing. | minor |
| 537 | n | "'acrior… cura'… framing 'illum domat'" → "across the line-break, enclosing 'illum', 'him'; 'domat' — 'tames'". *domat* comes after *cura*, so the pair encloses only *illum*. | minor |
| 537 | i | "The wolf lays no traps around the sheepfolds and does not prowl round the flocks at night:" → "The wolf does not go scouting round the sheepfolds for a place to lie in wait, nor prowl about the flocks at night:". "lays no traps/snares around the fold(s)" is the stock wording. The new version is also nearer *insidias explorat*. | minor |
| 556 | l | "stalls, with foul melting gore, the carcasses," → "stalls, the carcasses, dissolving in foul rot,". "melting" read as agreeing with "gore", but *dilapsa* goes with *cadavera*. "gore" also clashed with the note's "with foul rot" and with *tabo* = "rot" at 481. Row updated, and the Latin cell's comma after *tabo* (not in the text) was removed. | minor |
| 563 | i | "was eating away the limbs it had touched" → "the limbs the infection had touched". *contactos* means touched by the contagion of the garment, but "it" pointed to the fire. Row updated. | minor |
| 478 | n | "framing a line-break" → "across the line-break, with 'coorta est' between". Wording only. | style |
| 478 | i | "tainted the grazing with corruption" → "with decay". "with corruption" for *tabo* is the familiar wording. | style |
| 494 | i | "dying all over the place" → "dying on every side". The old wording was too casual for the register. "everywhere" was avoided as the stock word. | style |
| 500 | l | "and that one, for those about to die, cold" → "and that indeed, …". *quidem* had no English in `l`. | style |
| 500 | n | "'and that, too, cold', 'ille' picking up 'sudor'" → "'and that indeed cold', 'ille quidem' picking up 'sudor' with emphasis". *quidem* is not "too". | style |
| 509 | i | "pour in the juice of the wine-god through a horn" → "pour Bacchus' liquor in through a horn". This is a precaution against a familiar phrasing; the note explains *Lenaeus* = Bacchus. | style |
| 539 | i | "timid deer and fleet-footed stags now roam among the hounds and about the houses" → "timid deer and stags that are quick to run now wander in among the dogs and about the dwellings". This is a precaution: "among the hounds and around the homes" is near a familiar version. | style |
| 561 | i | "the fleeces, eaten through by sickness and filth," → "the fleeces, which sickness and filth had eaten through,". This is a precaution against "eaten up with disease and filth". | style |
| about | — | "men dragging the hoes and wagons themselves" → "men breaking the ground with hoes and hauling the wagons themselves". Hoes are not dragged. | style |
| about | — | "drives Sickness and Fear" → "drives the Sicknesses and Fear". This matches `l`/`i`/`n` (*Morbos*, plural). | style |
| about | — | "a burning thirst that shrivelled the body" → "that wasted the body". This keeps `about` in step with the reworded 482 `i`. | style |

Counts: **0 major, 13 minor, 12 style** (25 replacements in 21 unit fields and `about`).

`new-renderings.md`: the 511–514 `i`, 556–558 `l` (and Latin cell) and 563–566 `i` cells were updated in place, and a "Reworded in review (pass 1)" line was added at the end. Every row was checked by script against `units.json` (`t`, `l`, `i`) and matches.

### Findings refused or kept (checked, no change)

- **486–487 *lanea… infula* nominative, *nivea… vitta* ablative.** Confirmed by the metre: *lā-nĕ-ă* ends short in foot 1, and *nĭvĕ | ā* is long in foot 3.
- **515 *concidit* "present (the perfect has the same form)".** This is true of *concĭdo* (from *cado*). The metre gives *cōncĭdĭt*.
- **520–524 the stricken ox of 515, not the yoke-mate.** Kept. The loosening flanks and the sinking neck are the dying beast, and 525 asks what *his* labour earned.
- **530 *salubris* with *somnos*.** Kept, and the note names the nominative.
- **531–533 *quaesitas* "and could not be found" in `i`.** Kept: it is implied, and the note says "by implication". See the reading calls.
- **489 note "The print has no comma after 'sacerdos'".** Kept. The build's "The print has" rule applies only to units with an emended line, and here the phrase is a plain description. Not a rule-5 addition unless the owner confirms the page.
- **503 `i` "These are the signs they give in the first days, before the end".** This is the literal sense, not a distinctive echo. Kept.
- **492–493 `i` "darkens the surface of the sand", 534–536 "with their necks straining", 546 "Even to the birds the air is no friend", 548–550 names and patronymics.** Each is forced by the Latin, and none is a distinctive echo. Kept.
- **541 `l` "the wave" vs `i` "the waves" (*fluctus* sg.).** This is idiomatic English in `i`. Kept.
- **554 *Balatu… mugitibus* "ablatives of cause".** "Of means" is equally possible, and nothing in `l`/`i` turns on it. Kept.
- **528–530 `l` "nor their sleep breaks off care, wholesome".** *salubris* stands last, so `l` keeps the order. `i` and `n` give the reading. Kept.
- **489–491 `l` "laid on them" ("them" not in the Latin).** This is a pronoun supplied for sense, as house `l` does. Kept.
- **Elision lists.** All 35 were re-checked line by line against the scansion. The three omissions above are the only errors.

### Scansion (all 89 lines hand-scanned; 549 as corrected)

I added 5 entries to `scan-fixes.json`, inserted after G3.422 in line order, in the existing format: one `sc` string per reader word, elided syllables unmarked, ‖ at the main caesura. They were made by `/tmp/claude-0/-home-user-Lectorium/30c7ea98-97a7-550d-8f51-b62c94314428/scratchpad/fixes026.py`. That script asserts, for each entry:
- the words equal `WORD_RE` on the reading line, from `virgil_lib.reading_lines`, so `emend.json` is applied;
- six feet, 12–17 syllables and one ×.

`/tmp/claude-0/-home-user-Lectorium/30c7ea98-97a7-550d-8f51-b62c94314428/scratchpad/scancheck026.py` reproduces the build's scansion step without writing anything:
- `L = A.reading_lines(P)`;
- `scan_story` on the reviewed units;
- the fix overlay with the build's word check;
- the validator-style hexameter test.

Result: all 5 entries apply, no UNRESOLVED, MISMATCH or COSTLY report is left, and 89/89 lines pass. `build_virgil.py` was not run.

| key | flagged? | reading |
|---|---|---|
| G3.523 | UNRESOLVED | *urguet* has a consonantal u (ur-guet, two syllables): sōl-vūn \| tūr lă-tĕ \| r(a) āt-qu(e) ŏ-cŭ \| lōs stŭ-pŏr \| ūr-guĕt ĭ \| nēr-tīs (16, S D D D D S), caesura after *oculos*. Drafter confirmed. |
| G3.522, G3.524 | carriers | These share the unit "at ima… cervix" with 523, which otherwise gets no `sc`. 522 is split across two units, so its whole line is entered. The scanner's fits are right: 522 (15, D S S D D S); 524 (14, S D S S D S). The drafter's notes gave 524 as 15 syllables; it is 14. |
| G3.546 | no (cost 0.3) | *āēr* has two syllables and *ăvĭbus* two shorts: Īp-sīs \| ēst ā \| ēr ă-vĭ \| būs nōn \| ae-quŭs ĕt \| īl-lae (14, S S D S D S). The scanner had *aer* as one syllable and *āvī-*. Drafter confirmed. |
| G3.550 | no (cost 1.5) | Phīl-ly̆-rĭ \| dēs Chī \| rōn Ă-my̆ \| thā-ŏ-nĭ \| ūs-quĕ Mĕ \| lām-pūs (16, D S D D D S). The quantities: *Philyra* (Φιλύρα) has short y; *-ĭdes* is the short-i patronymic of the -ίδης type; the long first syllable comes from Greenough's double l; *Chīrōn* (Χείρων) has two longs; *Amythāŏnius* comes from Ἀμυθάων, with short A and y, long ā, and short ŏ in the oblique stem -ον-; *-ius* has two syllables, with no synizesis. The scanner had *-ly-* and *-my-* long, *-ron* short, and *-nius* as one syllable. Drafter confirmed. |

**Other lines the brief named or that needed care** (all right as the scanner has them, so no entry):
- 549 corrected: quaesī \| taequĕ nŏ \| cēnt ār \| tēs cēs \| sērĕ mă \| gīstrī (S D S S D S).
- 518 *abiungens*: consonantal i after *ab-*, three syllables, *āb-* long.
- 493 *iēiūna*: three syllables.
- 532 *Iunonis*: consonantal I; *sācra* long by position before *cr*.
- 552 *Tīsĭphŏnē*: long Tī, as at Aen. 10.761.
- 565 *deinde*: two syllables.
- 530 *ābrumpit*: *ab-* closed.
- 542 *ceu*: one syllable.
- 478 *coorta est*: prodelision.
- 486 *deum*: two syllables.
- 510 *Lēnaeōs ĕă*.
- 561 *inlŭvĭēque*, *perēsa*.
- 554 *bālātū*.

There is no hiatus in the part, and no Greek *eu*. Every initial *Ae-* is a diphthong.

### Advisory

The drafter decided on none, and I agree. The Aeneid's Advisories section gives the rules: sexual violence always, graphic detail rarely, never bowdlerize. By the Aeneid's practice, only the deliberate torture of a man (aeneid-063) earned one. Here every detail is a symptom of animal disease, told in a line or two:
- the black blood and froth;
- the horses' self-mangling, one sentence that the poet himself prays away;
- the carcasses;
- the sores on people.

Nothing is lingered over. The drafter's ready-to-paste text is accurate if the owner wants one anyway.

## For QUESTIONS.md (for the run; the reviewer may not edit it)

- **Reading calls, for the owner to overrule** (the drafter's, confirmed in review):
  - 486–487 *lanea… infula* is nominative and *nivea… vitta* ablative (by the metre);
  - 500–501 *ibidem* "in the same place", about the ears;
  - 504–507 the verbs are understood;
  - 511–514 the subject is still the horses;
  - 515 *concidit* is present;
  - 520–524 describe the stricken ox, not the yoke-mate;
  - 527 *repostae* "served course on course";
  - 530 *salubris* is acc. pl. with *somnos*;
  - 531–533 *quaesitas* = sought in vain: `i` says "could not be found", and the note says "by implication";
  - 539 *dammae* is masculine;
  - 556 the subject is Tisiphone, 558 *discunt* the people;
  - 559 *viscera* = "flesh";
  - 565 *sequebatur* agrees with *sudor*;
  - 566 *sacer ignis* gets no modern identification.
- **Kept as printed, for the owner**: no comma at 489 *sacerdos* / 490 *inde*, and no mark after 548 *refert*. `l`/`i` supply the pause, and the notes say so.
- **Scanner watch list, added**:
  - *urguet* (gu + vowel) UNRESOLVED (G3.523);
  - *aer* run into one syllable, unflagged (G3.546, cost 0.3);
  - Greek names given wrong quantities and synizesis, unflagged (G3.550 *Phillyrides*, *Amythaonius*, cost 1.5).
  - 2 of 3 errors were unflagged.
- **Drafter watch list, added**:
  - check the elision list across the middle of every line: *ubi ignea* (482), *movere animum* (521) and *atque exercita* (529) were missed;
  - "framing" and "split by" claims were still loose (482, 503, 525, 537);
  - in `l`, don't let a participle read as agreeing with the wrong noun (557 *dilapsa*);
  - keep one rendering of a recurring noun (*tabo* "rot", not "gore");
  - `i` drifted toward familiar versions in this famous passage: check every `i`, not only the rows listed in `new-renderings.md` (482, 537 and 511 needed rewording).
- **`draft.py` is stale** against the reviewed `units.json`. Do not re-run `make_units.py` for this part.

## Pass 2

I re-checked all 35 units from scratch, without relying on pass 1. For each unit I checked:
- every label against its form in the line;
- `t`→`l` word by word;
- `l`↔`i`;
- every `i` against memory of the familiar English versions;
- note length and outside claims.

I re-checked every cross-reference in `source/virgil-greenough.json` and in aeneid-045/080, and all are right (G. 3.459, 3.474; G. 2.4, 2.7, 2.143, 2.374; Ecl. 8.28, 8.54; Aen. 6.555, 6.571, 10.761). Line 549 reads *quaesitaeque nocent artes*, and the 548 note still opens "The print has". No modern translation was opened and nothing was looked up.

**How `units.json` was edited.** The script is `/tmp/claude-0/-home-user-Lectorium/30c7ea98-97a7-550d-8f51-b62c94314428/scratchpad/edit026p2.py`. It makes exact replacements, asserts each old string occurs once, and writes with `json.dumps(ensure_ascii=False, indent=1)` (the file round-tripped first). The script asserted:
- `t`, `ln`, `p`, `v`, `title`, `titleEn`, `part` and `about` are unchanged;
- each `l` has as many line breaks as its `t`, and no `i` has one;
- there is no `sc`;
- every note is 15–140 words (the changed notes are now 117 and 112);
- the 548 note still opens "The print has".

### Changes to units.json

| ln | field | before → after, and why | severity |
|---|---|---|---|
| 551 | i | "and lifts her hungry head higher with every day that passes" → "and, climbing day after day, carries her hungry head ever higher". The old `i` dropped *surgens*. | minor |
| 551 | n | "'avidum… caput' — 'her greedy head', framing. 'surgens' — 'rising'." → "… with 'surgens' between; 'surgens' — 'rising', best taken as nominative with Tisiphone (it could also be neuter accusative with 'caput')". The pair frames only *surgens*, not a line or a clause, and the note did not say which word *surgens* goes with. | minor |
| 551 | l | "her greedy, rising, head higher lifts" → "day by day, rising, her greedy head higher lifts". The old order made *surgens* read as agreeing with *caput*; it is now in step with `i` and `n`. | style |
| 489 | i | "the altars will not blaze when its entrails are laid on them, and the seer, when he is consulted, can give no answer" → "the altars will not flare up when its entrails are set on them, and the seer has no answer to give back to those who consult him". The two clauses together ran almost word for word with a familiar version. | minor |
| 500 | i | "a fitful sweat breaks out about them" → "in that same place a sweat comes and goes". The old wording is a familiar version's phrase, inverted. It now also renders *ibidem*. | minor |
| 520 | i | "Nothing can stir his heart now:" → "Nothing touches him now:". "can stir his heart" is the familiar wording, and the drafter had listed "can stir his spirit" as avoided. | minor |
| 534 | i | "and haul the creaking wagons over the high hills with their necks straining" → "and, necks strained to the yoke, pull the grating wagons up and over the high hills". The old wording matched a familiar version's last clause almost word for word. Pass 1 had kept it as forced. | minor |
| 541 | i | "Now the waves wash the offspring of the boundless sea, every kind of creature that swims, up on the edge of the shore like corpses from a wreck" → "Now the waves cast up the young of the measureless sea, every kind of swimming thing, on the shore's outermost edge like the drowned from a wreck". "offspring of the boundless sea" + "wash… up" + "on the edge of the shore" together were a familiar version's sentence. | minor |
| 546 | i | "they leave their lives behind high up under the clouds and fall headlong" → "they lose their lives high up beneath the clouds and come plunging down". The old wording was close to the familiar "leave their life high up under the clouds". Pass 1 had kept it. | minor |
| 478 | i | "poisoned the lakes, and tainted the grazing" → "fouled the lakes, and infected the grazing". The old wording was a familiar version's pair of verbs, swapped. The new one matches `l` (*corrupit*, *infecit*). | style |
| 504 | i | "at times weighed down with a groan, and they strain the bottom of their flanks with long, sobbing gasps" → "heavy now and then with a groan, and they strain their flanks right down to the bottom with long, gasping sobs". This is a precaution against "at times weighted with a groan" and "long sobbing". | style |
| 507 | i | "presses on the choked throat" → "weighs on the throat that is already stopped up". This is a precaution: the familiar version has "presses on the blocked throat". | style |
| 509 | i | "this seemed the one way of saving the dying" → "it seemed the dying had no other chance of rescue". This is a precaution against "the sole means of saving the dying". | style |
| 563 | n | Added "'edebat' — 'was eating', from 'edo', 'eat'." The form is the same as the imperfect of *ēdo* "give out", which is what the glossary's existing entry gives. | style |

Counts: **0 major, 8 minor, 6 style**.

`new-renderings.md`:
- updated the 520–522 `i`, the 541–543 `i`, and the 551–553 `l` and `i` cells;
- added a "Reworded in review (pass 2)" line;
- checked every row against `units.json`. The 511, 528 and 563 cells are given with "…" and match.

### Scansion

I re-verified the 5 entries by hand, and the words in each match the reading line:

| key | scansion | syllables | feet | notes |
|---|---|---|---|---|
| G3.522 | pū-rĭ-ŏr \| ē-lēc \| trō cām \| pūm pĕ-tĭt \| ām-nĭs ăt \| ī-mă | 15 | D S S D D S | caesura after *electro* |
| G3.523 | sōl-vūn \| tūr lă-tĕ \| r(a) āt-qu(e) ŏ-cŭ \| lōs stŭ-pŏr \| ūr-guĕt ĭ \| nēr-tīs | 16 | S D D D D S | consonantal u in *urguet*; hephthemimeral caesura |
| G3.524 | ād tēr \| rām-quĕ flŭ \| īt dē \| vēx-ō \| pōn-dĕ-rĕ \| cēr-vīx | 14 | S D S S D S | |
| G3.546 | Īp-sīs \| ēst ā \| ēr ă-vĭ \| būs nōn \| ae-quŭ-s ĕt \| īl-lae | 14 | S S D S D S | *āēr* two syllables; -īs of *ipsis* long by nature |
| G3.550 | Phīl-ly̆-rĭ \| dēs Chī \| rōn Ă-my̆ \| thā-ŏ-nĭ \| ūs-quĕ Mĕ \| lām-pūs | 16 | D S D D D S | |

`/tmp/claude-0/-home-user-Lectorium/30c7ea98-97a7-550d-8f51-b62c94314428/scratchpad/scancheck026.py` was re-run on the reviewed units: all 5 entries apply, no report is left, and 89/89 lines pass. I also read the scanner's full output for all 89 lines. The lines I checked by hand are all right:
- 493 *ieiunā* (long, ablative);
- 504 *sīn īn prōcessū*;
- 527 *nocuēre*;
- 530 *ābrumpit*;
- 532 *sācra*, *Iūnōnis*;
- 538, with its caesura in foot 3;
- 541 *prōl(em) et*;
- 547 *altā* (ablative);
- 548 *praetereā*, *rēfert*;
- 554 *bālātū*, *mūgītibus*;
- 558 *dōnĕc hŭmō*;
- 559 *nĕqu(e) ĕrat*;
- 560 *ăbŏlēre*;
- 563–565, with *deinde* in two syllables.

I added no new entries.

### Findings refused or kept

- **492 `i` "darkens the surface of the sand"** and **503 `i`**. These are literal, and I agree with pass 1 to keep them.
- **531 `i` "lofty temple… badly matched"**. This is near the familiar "ill-matched… lofty shrine", but each word is forced by *imparibus… alta… donaria*, and the sentence around them differs. Kept.
- **544 `i` "The viper dies too"**. This is forced by *Interit et… vipera*. Kept.
- **559 *coriis***. Dative or ablative are both arguable with *usus est*. The note's dative is kept, and the gloss now agrees.
- **489 `i` "will not"** for the present *ardent*. This is a habitual "will" and good English. Kept.
- **Glossary *gravis***. The existing entry is already 356 characters, so it cannot be broadened. It already lists f. acc. pl. in -is, so its parse is right for 526 *terras… gravis*. Left as it is.
- **Glossary *infundere***. The existing entry was pinned to "after videas". Broadened rather than changed, since broadening is the only edit allowed to an existing entry.

### Gloss corrections (gloss.json)

Entry fixes:
- *collapsa*: "n. nom. pl." → "n. acc. pl." *ossa* is the object of *trahebat*. This is the glosser's default-case weakness in reverse.
- *coriis*: "abl. pl." → "dat. pl., with ūsus: 'use for the hides'". This agrees with the 559 note.
- *tinguntur*: lemma "tingō" → "tinguō (tingō)". The form is from *tinguo*, as the 492 note says.
- `__broaden__` *turpi*: "also m. abl. sg. (turpī … tabō)" → "n. abl. sg. (… tābō)". *tabum* is neuter.

New `__broaden__` entries, where the existing glossary entry did not cover the use in this part. Each begins with the existing entry exactly and is 230 characters or fewer:
- *ima*: n. nom. pl. (*ima… latera*, 522);
- *imaque*: n. acc. pl. adj. (*imaque… ilia*, 506; the entry had only an adverbial use);
- *summaque*: f. nom. sg. (*summa… harena*, 493; short -ă by the metre);
- *dulcis*: f. acc. pl. (*dulcis animas*);
- *surgens*: f. nom. sg. (with Tisiphone);
- *proluit*: 3rd sg. pres.;
- *resistit*: "to resist, push back" (the entry had only "stop, halt");
- *edebat*: *edō* "eat" (the entry had only *ēdō* "give out");
- *infundere*: as subject of an impersonal verb.

All other 93 new entries and 18 broadenings were checked against their forms in this part and are right.

## For QUESTIONS.md (pass 2 additions)

- **Reading call, for the owner to overrule**: 553 *surgens* is taken as nominative with Tisiphone. It could also be neuter accusative with *caput*, and the note names both.
- **Drafter watch list, added**: in this famous passage, `i` echoes ran past both the drafter and pass 1, at 489, 500, 520, 534, 541 and 546. Read each `i` sentence whole against memory: a run of literal phrases can add up to a familiar version's sentence even when each phrase is forced. Also, keep a participle's agreement the same in `l`, `i` and `n` (553 *surgens*).
- **Glosser (Sonnet) watch list**: it gave a participle the nominative where its noun is the object (*collapsa*), and called a neuter noun masculine in a broadening (*turpi… tabo*). It also missed broadenings where a known entry's parse or meaning did not cover this part, for 9 forms (*ima*, *imaque*, *summaque*, *dulcis*, *surgens*, *proluit*, *resistit*, *edebat*, *infundere*). So known forms need the same parse check as novel ones. 4 corrections and 9 additions in 111 entries.
