# virgil-020 (G. II.426–542): adversarial review, 2026-12-07

I made two full passes over all 49 units and `about`. Each pass checked:
- every grammatical label, quantity, elision, "split across the line" and "framing" claim (against the line numbers), attribution and realia claim in `n` and `about`;
- `t`→`l` word by word (Latin order, nothing added that the Latin lacks, nothing dropped, the same line breaks), and `l`↔`i`↔`n`;
- remembered English in `i`, above all in the famous lines (458–460, 475–477, 490–494, 513, 527–535, 538–542);
- speech marks, paragraphs and the print.

All 117 lines were also scanned by hand and compared with the scanner's output for each line.

No modern translation was opened, and nothing was searched for on the web. Remembered-English checks were made from memory only. Cross-references were checked against the archive (`source/virgil-greenough.json`, `../aeneid/source/aeneid-greenough.json`) and the published `aeneid-047.json`.

I edited `units.json` by script (`/tmp/claude-0/-home-user-Lectorium/53dd7bf0-1142-53de-825e-76d98fb3ad08/scratchpad/edit020.py`). The script changes `l`/`i`/`n` by exact replacement (each old string asserted to occur once) and writes with `virgil_lib.jdump`. Re-dumping the untouched file gave the same bytes, so the format is unchanged. The script asserted that:
- every unit's `t`, `ln`, `p` and `v` are unchanged, and so are `title`/`titleEn`/`part`;
- every `l` has as many line breaks as its `t`, and no `i` has a line break;
- every note is at most 140 words (the longest is now 532–535 at 128);
- no `sc` exists.

There were 12 replacements in 8 units. `about` is unchanged. There are no speeches and no speech marks: 475–489 is the poet's own prayer. `p` is right at 426, 458, 475, 519 and 541, and on nothing else. Advisory: none, agreed.

**`draft.py` predates this review and was not updated.** Do not re-run `make_units.py`: it would overwrite these edits. `units.json` is the source of record for this part.

## Print decisions

- **433 *curam* and 454 *tulerunt*, no question mark.** Agreed. Both are plainly questions (434 *quid maiora sequar?* begins a new one; 455 *Bacchus et…* answers 454). The marks are not added under rule 5, as at G. 1.144, 172, 409 and 2.149, 160, 300, because Greenough's page cannot be confirmed. `t` is as archived, `l`/`i` supply "?", and the notes at 433 and 454 say so. Both units therefore run on (433–436, 454–455).
- **436 *Sufficiunt*, capital mid-sentence.** Agreed: a probable slip that changes no word, treated like 2.299 *Neve* (virgil-018). `t` as printed, `l`/`i` read "supply", and the 433 note says so.
- **438 *naryciaeque* and 494 *panaque*.** Agreed: misprints under rule 5b, like 2.383 *thesidae* (virgil-019) and the Aeneid's *silvius*. In each, the small letter turns a proper adjective or a name into a non-word (no Latin *narycius*; *pana* is no form of *pānus*). Greenough prints *Pana* at Ecl. 2.31 (checked) and capitalises every other proper adjective in the part. Both notes open with the house formula ("The print has X…, a misprint for Y, corrected here; t keeps the print…"). For QUESTIONS.md.
- **456 *centauros*, 474 *iustitia*, 517 *cerealis*, kept.** Agreed. Each is a real Latin word in lower case: a group noun, a personified abstract noun, a common adjective. The capital is editorial, and the sense is the same either way.
  - Greenough's Aeneid has both *Centauri* (6.286) and *centauri* (7.675) for the creatures (checked). The 455 note's claim that the print "often prints such group names" in lower case was replaced with these two facts (below).
  - *Cereale* at G. 1.212 (checked) is cited in the 516 note.
- **Greenough's spellings, kept**:
  - *inpendere*, *genestae*, *adsidue*, *inlusas*, *adsueta*, *tinguere*, *inpia*, *inpositos*, *inmensum*, *Baccheia*;
  - the -is accusatives;
  - the old genitives *salutantum*, *deum*, *boum*, *equum*.
- No other missing punctuation.

## Changes to units.json

| ln | field | before → after | severity |
|---|---|---|---|
| 532 | l, i, n | **535 *una* is nominative, "one city", not "with one wall".** The metre forces it: sep-tem \| qu(e) ū-nă sĭ \| bī mū \| rō cir \| cum-dĕ-dĭt \| ar-ces. With an ablative *ūnā*, the third foot would have to begin with the short *sĭ-* of *sibi*. So *una* agrees with *Roma* and is set against *septem*. The published Aen. 6.783, the same line with *circumdabit*, already reads it so (aeneid-047). `l` "and seven, with a single, for herself, wall, enclosed citadels." → "and seven, one city, for herself with a wall enclosed citadels." (the Aeneid's `l`, perfect tense). `i` "and took all seven of her citadels inside one wall of her own." → "and, one city, threw a single wall around seven strongholds." (the Aeneid's `i` in the past tense, so the repetition shows, as Ecl. 5.78 reuses Aen. I.609). `n` "framing the line with 'una… muro' ('with one wall') inside" → "framing the line. 'una' — 'one (city)', nominative with 'Roma', set against 'septem': the metre needs its short final a, so it cannot go with 'muro', 'with a wall'. … The line returns at Aen. 6.783." Row updated | **major** |
| 437 | i | "the woods of Narycium that yield pitch" → "the Narycian woods that yield pitch". The woods are in Bruttium, around Italian Locri, not at Naryx in Greece. Row updated | minor |
| 437 | n | The Naryx–Locri link is right: Aen. 3.399 has *Narycii posuerunt moenia Locri* (checked in Greenough's Aeneid). But "whose pine forests gave pitch" stated the realia more firmly than needed. → "Locrians from Naryx in Greece were held to have founded Locri in the toe of Italy (the 'Narycii… Locri' of Aen. 3.399), and the forests of that region were known for pitch." | minor |
| 455 | n | "the print has 'centauros' in lower case, as it often prints such group names" (not borne out) → "the print has 'centauros' in lower case (its Aeneid has both 'Centauri', 6.286, and 'centauri', 7.675); kept as printed." | minor |
| 473 | n | "…was the last of the gods to leave the earth; the story is told in Aratus." Being "the last of the gods" to go is Ovid's Astraea (*ultima caelestum*, Met. 1.150), not what Aratus says. In Aratus the Maiden withdraws as the races decline and becomes the constellation. → "the maiden goddess of Ecl. 4.6, who lived among men in the Golden Age and left the earth as they grew wicked; the Greek poet Aratus tells the story." No line number is given | minor |
| 486 | n | Wrong scansion claim: "'Taygeta' has three syllables here, Tāy-gĕ-tă, and there is hiatus before 'O'". Virgil's other two uses need four syllables with short y in a first-foot dactyl: G. 3.44 *Tāy̆gĕtīque canes* and G. 4.232 *Tāy̆gĕtē simul* (both checked in the archive). Here, then, the final -a elides before *O*. The rule that "an interjection is not elided" concerns the O's own vowel, not a vowel before it. → "'Taygeta' has four syllables, Tā-y̆-gĕ-tă, as at G. 3.44 and 4.232, and its final a is elided before 'O' (488); the interjection itself keeps its long vowel. Elisions: 'Spercheosque et', 'Taygeta O'." Also "'campi' — the plains of Thessaly" → "probably the plains of Thessaly" | minor |
| 446 | l | "the cornel; into Ituraean yews are bent bows." This read as if yews were bent into something Ituraean, and the misplaced "into" helped nothing. → "the cornel; Ituraean, yews are bent into bows." | style |
| 461 | n | "'Si non… vomit' — 'if (it is) not (so that)… spews out'" (an obscure gloss) → "'if (their) house does not spew out…'" | style |
| 513 | i | "The farmer, meanwhile, has been opening up the soil with his curved plough:" This keeps the shape of a familiar version ("has been cleaving the soil with crooked plough") and adds a "meanwhile" the Latin lacks. → "The farmer has parted the earth with his curved plough:" ("parted" as in `l`; "curved plough" is the house wording of G. 1.494). Row updated | style |

Counts: **1 major, 5 minor, 3 style** (12 single replacements in 8 units; 532 changes three fields, 437 two, and 486 has two replacements in `n`).

In `new-renderings.md`, the rows for 2.437–439, 2.513 and 2.532–535 were updated to the new `l`/`i`, each saying what changed in review. 446 has no row; its change is `l` only.

## Attributions and realia checked

- **Naryx–Locri (438)**: right, and now anchored to Aen. 3.399 (see above).
- **Aratus, Justice leaving the earth (474)**: the story is in Aratus' *Phaenomena* (Dike, the Maiden). The "last of the gods" detail is Ovid's and was removed. Hedged, with no line numbers.
- **Empedocles (483–484)**: right. His saying that the blood round the heart is thought matches the note's "put the power of thought in the blood about the heart". It is named only generally. Kept.
- **Lucretius (490)**: "usually taken as Lucretius, or the Epicurean thinker in general" is properly hedged. Kept.
- **Aratus, the ploughing ox (537)**: right. Aratus' bronze race are the first to eat the ploughing ox. The note says only "an idea also found in Aratus". Kept.
- **Other claims, all right**:
  - Pholus (456): the note says only "three Centaurs" and does not say where each died;
  - Cytorus, box, Black Sea coast;
  - Ituraean archers;
  - Ephyra = Corinth, bronze;
  - Sarra = Tyre;
  - the Dacians beyond the Danube;
  - the rostra;
  - *cunei*;
  - Dicte and Jupiter;
  - the Sicyonian olive;
  - Tempe;
  - Spercheus in Thessaly;
  - Haemus in Thrace;
  - the chariot at G. 1.512–514 (checked).
- **Cross-references checked in the archive**: G. 1.136 (alder boats), G. 1.494 (*incurvo… aratro*), G. 2.4 and 2.7 (*Lenaee*), Ecl. 2.31 (*Pana*), G. 1.212 (*Cereale*), "so at 2.320" (*vēnit*).

## Refused or kept findings (checked, no change)

- **443 hypermetric, and 444**: confirmed (see the scansion table). The drafter's thought that 444 "may need its own fix entry" does not apply. G2.70 needed one because it was in the same unit as G2.69. Here 444 begins a new unit (444–445), so the scanner fits it alone and it gets `sc`. No entry for 444.
- **488 hiatus (drafter)**: refused (see 486 above and the scan fix). The three-syllable reading gives the same feet, so it is listed for the owner.
- **436 *satīs*, 449 *lēvēs*, 519 *vēnit*, 505 *excĭdiis***: all confirmed by the metre (hand scans below).
- **505 *excidiis* "ablative"**: a dative of purpose ("for destruction") is also possible. The note's reading is legitimate. Kept.
- **479 *quae… mora… obstet*, "so that winter nights are long"**: one standard reading, paired with the winter suns of 481–482. Kept.
- **475 *ante omnia* with *dulces***: the note gives both constructions. Kept.
- **455 `l` "centaurs"** in lower case follows the print, while `i` has "Centaurs". Kept.
- **`l` possessives** ("their own", "his") stand only where the Latin has *suas*, *sua* or *propria*. Kept.
- **Construction labels, all right**:
  - accusative of exclamation (458);
  - *norint* = *noverint*;
  - *si non… at* (461–471);
  - *inhiant* + accusatives;
  - *dives* + genitive;
  - *patiens* + genitive;
  - indirect questions after *monstrent*;
  - *ne* after *obstiterit*;
  - wish subjunctives (477, 485–486);
  - *O qui… sistat* (relative of wish);
  - *subiecit*;
  - *invideo* + dative;
  - the relative with its antecedent inside the clause (500–501);
  - *muto* + ablative of price;
  - *quin* + subjunctive after a negative;
  - *fusus* middle;
  - *cratera* Greek accusative;
  - *ante… quam* split;
  - *epulor* + ablative;
  - *inflari classica* accusative and infinitive;
  - *equum* genitive plural;
  - *obnoxia* + dative;
  - the ablative of respect (446);
  - *nec… non* (449–450);
  - *Pado* ablative of the way;
  - *incubat* + dative.
- **Split, span and framing claims**, all checked against the line numbers and all right: 455/456 *furentis / centauros*; 503/504 *ruunt / in ferrum*; 524/525 *ubera / lactea*; 525–526 *pingues… haedi*; 536/537 *ante… quam*; and the framing claims at 429–430, 444–445, 448, 457, 473–474, 484, 486–487, 489, 510–512, 513, 521–522, 523, 527, 535, 540 and 541.
- **Elision lists**: every unit's list was checked against the hand scansion, and all are right except 486 (now includes *Taygeta O*). The units that say "No elision" (446, 458, 459, 461, 488, 493, 495, 503, 505, 508, 514, 519, 521, 541) have none.
- **Remembered English**, checked for every unit. Only 513 was moved. Kept:
  - 458 "fortunate past all reckoning — if only they understood the good things that are theirs" is clear of "O happy/too happy husbandmen" and "if they but knew their blessings";
  - 475–477 is clear of "whose priest I am", "smitten", "heaven's pathways" and "many eclipses";
  - 490–492 is the house rendering plus "set every fear beneath his feet" (the literal *subiecit pedibus*), which is clear of "cast beneath his feet all fear" and "inexorable fate";
  - 493–494 is clear of "Happy too is he who knows the rustic gods" and "the sister Nymphs";
  - 527–535 is clear of "Such a life the old Sabines once lived", "waxed strong" and "fairest of all things"; 535 now follows the house Aen. VI.783 on purpose;
  - 538–540 is clear of "such was the life golden Saturn lived" and "the clang of swords";
  - 541–542 is clear of "loose the necks of our steaming steeds".
- **G. 2.490** is as written in the conventions table (`l` capitalised at the head of the unit, with the line-end comma). Agreed.

## Scansion (all 117 lines hand-scanned)

I added 14 entries to `scan-fixes.json`, in the existing format:
- one string per word;
- an elided syllable is unmarked;
- the hypermetric *-que* is unmarked after the `×`, as at G1.295, G2.69 and G2.344;
- consonantal i after a prefix is written *con–iu*, *sub–ie*, as at G1.280 and E5.29.

The scanner was wrong on 11 lines:
- 2 flagged:
  - 443, UNRESOLVED (hypermetric; no fit was right);
  - 488, COSTLY (wrong fit);
- 9 unflagged: 441 (hidden in the unresolved unit), 454, 467, 468, 486, 487, 492, 497, 516 and 535.

2 carrier entries are needed (440 and 442), because 440–443 is one unit and a unit with an unresolved line gets no `sc` at all. 441 is both a carrier and a real error.

I reproduced the build's scansion step in `/tmp/claude-0/-home-user-Lectorium/53dd7bf0-1142-53de-825e-76d98fb3ad08/scratchpad/scancheck020.py`. It runs `scan_latin.scan_story`, applies the fixes with the build's own word check, and applies the validator's hexameter test. Results:
- all 14 entries pass the word check and apply;
- no UNRESOLVED, MISMATCH or COSTLY line remains;
- all 117 lines pass.

`build_virgil.py` itself was not run (there is no `gloss.json` yet).

| key | flagged? | reading |
|---|---|---|
| G2.440 | — | Carrier; the scanner is right: Īp-sae \| Cau-că-sĭ \| ō stĕ-rĭ \| lēs in \| ver-tĭ-cĕ \| sil-vae (15) |
| G2.441 | no (hidden) | Carrier, and the scanner split *Eu-*: quās ă-nĭ \| mōs(i) Eū \| r(i) ad-sĭ-dŭ \| ē frān \| gunt-quĕ fĕ \| runt-que (15, D S D S D S). Drafter confirmed |
| G2.442 | — | Carrier; the scanner is right (15) |
| G2.443 | UNRESOLVED | Hypermetric: nā-vĭ-gĭ \| īs pī \| nūs dŏ-mĭ \| bus cē \| drum-quĕ cŭ \| pres-sos(que), with *-que* elided into *Hinc*; *cē-* is long by position before *dr*. Drafter confirmed |
| G2.454 | no | *Baccheia* has four syllables: quid mĕ-mŏ \| rān-d(um) ae \| quē Bac \| chē-ĭ-ă \| dō-nă tŭ \| lē-runt (15, D S S D D S). The scanner ran *-ia* into one long syllable (14). The note already says four syllables |
| G2.467 | no | *quĭ-ēs* has two syllables, and *secūră* has a short final a: at sē \| cū-ră quĭ \| ēs et \| nes-cĭ-ă \| fal-lĕ-rĕ \| vī-ta (15). The scanner made one syllable of *quies* and lengthened *-ra* (14) |
| G2.468 | no | dī-vĕs ŏ \| pum vă-rĭ \| ā-r(um) at \| lā-tīs \| ō-tĭ-ă \| fun-dis (15, D D S S D S). The scanner had *-ves*, *o-* and *va-* long and *lā-* short (S S D D D S) |
| G2.486 | no | flū-mĭ-n(a) ă \| mem sil \| vās-qu(e) in \| glō-rĭ-ŭs \| Ō ŭ-bĭ \| cam-pi (15). The scanner made *mi* long and *glō* short, and elided *O* (14) |
| G2.487 | no | Sper-chē \| ōs-qu(e) et \| vir-gĭ-nĭ \| bus bac \| chā-tă Lă \| cae-nis (14). The scanner contracted *-cheos* and lengthened *gi*, *ni* (13). Drafter confirmed |
| G2.488 | COSTLY | Tā-y̆-gĕ \| t(a) Ō quī \| mē gĕ-lĭ \| dīs con \| val-lĭ-bŭs \| Hae-mi (15, D S D S D S); four syllables as G3.44, G4.232. The drafter's Tāy-gĕ-tă with hiatus is refused (same feet; for the owner). The scanner lengthened *ge* (14) |
| G2.492 | no | *sub-iē-cit* with consonantal i: sub-iē \| cit pĕ-dĭ \| bus strĕ-pĭ \| tum-qu(e) Ă-chĕ \| rōn-tĭs ă \| vā-ri (16, S D D D D S). The scanner read *su-bi-e-cit* (17). Drafter confirmed |
| G2.497 | no | *con-iūrātō*: aut con \| iū-rā \| tō dē \| scen-dens \| Dā-cŭs ăb \| His-tro (13, S S S S D S), as G1.280. The scanner read *co-ni-u-* (14). Drafter confirmed |
| G2.516 | no | *rĕ-quĭ-ēs* has three syllables: nec rĕ-quĭ \| ēs quin \| aut pō \| mīs ex \| ū-bĕ-rĕt \| an-nus (14). The scanner made two syllables of *requies* (13) |
| G2.535 | no | sep-tem \| qu(e) ū-nă sĭ \| bī mū \| rō cir \| cum-dĕ-dĭt \| ar-ces (14, S D S S D S), as at Aen. 6.783. The scanner had *ūnā*, *sī-*, *mŭ-* (S S D S D S). This decides the grammar (the major change above) |

Confirmed correct by hand (no entry):
- 426, 427 *vīris*;
- 428 *propriā*;
- 430 *sanguineis* (gu consonantal);
- 433;
- 434 *mā-iōra*;
- 436 *satīs* (the fourth foot needs a long *-tīs* before *et*);
- 437 *iŭvat*;
- 438 *Nā-ry̆-ci-ae*;
- 444 (fitted alone, the *-que* of 443 elided into it);
- 445 *āgricolae* (by position);
- 448 *Ĭtūraeos*;
- 449 *lēvēs* (the second foot needs *lē-*);
- 451 *lĕvis*;
- 452;
- 453 *īlicis*;
- 455–457 (*Hȳlaeum*, elided after *magno*);
- 458;
- 459 *āgricolas*;
- 462 *salutantum*;
- 463;
- 464 *Ephyrēĭăque aera*;
- 465, 466 *casiā*;
- 469, 470 *boum* (two syllables);
- 471, 472 *patiens* (three syllables), *adsuēta*;
- 473–476;
- 479;
- 480 *ōbicibus* (ob-ji-, four syllables either way);
- 481 *tantum Ōceano*;
- 482–485;
- 489–491;
- 493, 494 *Pāna*;
- 495, 496, 498–515;
- 505 *excĭdiis*;
- 509 *cuneos* (three syllables);
- 517 *Cĕrĕālis*;
- 518;
- 519 *vēnit*, *hiems* (two syllables), *Sĭcy̆ōnia* (D D D D D S);
- 520–528;
- 529 *Lēnaee* (three syllables);
- 530–534 (534 *facta est* prodelision);
- 536 *Dictaei* (three syllables);
- 537–541;
- 542 *equum*, two syllables (S D S D D S).

Apart from 443, no line is hypermetric. There is no true hiatus in the part: 486 *inglorius. O* ends in a consonant, and 488 is elision.

## For QUESTIONS.md (for the run; the reviewer may not edit it)

- **Misprints G. 2.438 `naryciaeque` and 2.494 `panaque`**, both in lower case. They are treated as misprints for *Naryciaeque* and *Panaque* under rule 5b (precedent: 2.383 *thesidae*). `t` is as printed, `l`/`i` give the reading, and the notes at 437 and 493 open with the house formula. This work has no emend list, so record them here.
- **Missing question marks at G. 2.433 *curam* and 2.454 *tulerunt*.** Not added under rule 5 (Greenough's page cannot be confirmed). `l`/`i` supply them, and the notes say so. The owner may want them in the source; that would mean re-pinning virgil-020.
- **G. 2.436 *Sufficiunt*** has a capital mid-sentence, kept as printed, like 2.299 *Neve*. **456 *centauros*, 474 *iustitia*, 517 *cerealis*** are kept in lower case without comment beyond a clause.
- **Scansion and reading calls, for the owner to overrule**:
  - 488 *Taygeta* is four syllables with *-a* elided before *O* (the drafter had three syllables with hiatus; the feet are the same);
  - 535 *una* is nominative, as the metre requires (the drafter had "one wall"; now as Aen. 6.783);
  - 443 is hypermetric (*-que* into *Hinc*; 444 needs no entry, being in another unit);
  - the metre also decides 436 *satīs* (dative of *sata*), 449 *lēvēs* ("smooth") and 519 *vēnit* (perfect).
- **Scanner watch list, added**:
  - *quies*/*requies* run into one syllable (G2.467, 516);
  - *Baccheia* (454) and *Spercheos* (487) contracted;
  - *sub-iēcit* (492) read with vocalic i;
  - right count but wrong quantities in *dīvĕs ŏpum variārum* (468) and *ūnă sĭbī mūro* (535);
  - *inglōrius. O* (486).
  - 9 of the 11 errors were unflagged.
- **Drafter watch list, added**:
  - a quantity that decides the grammar (*una*, 535) — scan before parsing;
  - a parallel line in the Aeneid already published (Aen. 6.783) should be checked for its reading;
  - attribute a myth's details to the author who has them (Ovid's "last of the gods", 474).
- **`draft.py` is stale** against the reviewed `units.json`. Do not re-run `make_units.py` for this part.
