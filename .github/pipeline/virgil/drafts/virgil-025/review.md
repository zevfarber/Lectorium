# virgil-025 (G. III.384–477): adversarial review, 2026-12-08

I made two full passes over all 35 units and `about`. Each pass checked:
- every grammatical label, quantity, elision, "split across the line", "framing", "between" and "head of the line" claim (against the line numbers), and every attribution, cross-reference and realia claim in `n` and `about`;
- `t`→`l` word by word (Latin order, nothing added that the Latin lacks, nothing dropped, the same line breaks), and `l`↔`i`↔`n`;
- remembered English in `i`, above all at 391–393 (Pan and the Moon), 414–439 (the snakes), 440–477 (disease and plague) and 474–477;
- speech marks, paragraphs and the print.

All 94 lines were also scanned by hand and compared with the scanner's output for each line.

No modern translation was opened, and nothing was searched for on the web. Remembered-English checks were made from memory only. Cross-references were checked against the archives (`source/virgil-greenough.json`, the Perseus TEI `phi0690.phi002`), the published parts (`virgil-001`, `-002`, `-009`, `-010`, `-013`, `-019`, `-021`–`-023`), `drafts/virgil-024/units.json`, and the published `aeneid-013.json` (Aen. 2.471–475).

I edited `units.json` by script, in one run: `/tmp/claude-0/-home-user-Lectorium/e8d118db-b850-55e5-80e4-501953bd8009/scratchpad/edit025.py` (16 replacements). It changes `l`/`i`/`n` by exact replacement (each old string asserted to occur once in its field) and writes with `virgil_lib.jdump`. Re-dumping the untouched file gave the same bytes, so the format is unchanged. The script asserted that:
- every unit's `t`, `ln`, `p` and `v` are unchanged, and so are `title`/`titleEn`/`part`/`about`;
- every `l` has as many line breaks as its `t`, and no `i` has a line break;
- every note is at most 140 words (the longest is 140, at 416, untouched);
- no `sc` exists.

There are no speeches and no speech marks: the whole part is the poet's own voice (420 *pastor* is his address; 435 *mihi* is himself). `p` is right at 384, 394, 404, 414 and 440, and on nothing else. Advisory: none, agreed (see the end).

**`draft.py` predates this review and was not updated.** Do not re-run `make_units.py`: it would overwrite these edits. `units.json` is the source of record for this part.

## Print decisions

Rulings follow the Georgics precedents (G. 1.409, 1.463, 2.149, 3.14, 3.59, 3.83, 3.114, 3.146, 3.201, 3.223, 3.244, 3.318): where Greenough's page cannot be confirmed, no mark is added or changed under rule 5; `t` stays as archived, `l`/`i` read the sense, and the note says so. I checked 402 and 461 against the TEI (lines 1622 and 1684): the archive is faithful to it.

- **402 *sub lucem exportant calathis adit oppida pastor;*: Greenough's *exportant*, no mark before *adit*. Agreed with the drafter: kept as printed, no mark added.**
  - *exportant* makes sense ("they carry it out at dawn in baskets"), so it is not a rule-5b misprint; *exportans* is a known variant, not a correction.
  - With *exportant*, *adit oppida pastor* is an aside. Editions that read it so set it off with marks; the print has none. Adding them is a change of the source that the page cannot confirm (as G. 3.83, 3.318).
  - No cut depends on it (the unit runs 401–403). `l`/`i` set the aside off with dashes; the 401 note gives the print's reading and names *exportans* (now "some editions", not "other editions", which claimed more than we can check).
- **461 *Gelonus;*, a semicolon before the *cum* clause that belongs with him. Agreed: kept as printed.**
  - The Gelonian is the one who drinks mare's blood when he roams to Rhodope; the clause cannot stand alone after a semicolon.
  - Same case as G. 3.146 *ilicibusque; virentem* (virgil-022): one wrong mark, which the owner may rule a misprint; only the note's sentence would change.
  - The unit runs 459–463 so the clause stays with its subject; `l`/`i` run on with a comma; the 459 note says so.
- **386 capital *Continuoque* after the semicolon at 385.** Kept and noted in passing (as 2.436 *Sufficiunt*, 3.162 *Tu*). Agreed.
- **416 small *saepe* after the full stop at 415.** Greenough's habit (virgil-003 ruling); noted in passing, not read as a misprint. Agreed.
- **427 *alvum* / 428 *qui*, no comma.** None needed. Agreed.
- **Greenough's spellings, kept** (the drafter's list is right): *lanitium* (384), *tribolique* (385; the same at G. 1.153), *Hiberos* (408), *inlotus* (443), *elleborosque* (451), *volnera* (455), *volgus* (469); the -is accusatives *frequentis*, *velocis*, *montis*, *gravis* (415, 451), *ovis*, *pinguis*, *Alpis*, *vacantis*; *mulsere*; *venabere*; *nascentum*, *balantum*.
- No bracketed line and no other missing or doubtful mark.

## Changes to units.json

| ln | field | before → after | severity |
|---|---|---|---|
| 384 | n | "'villis… mollibus' … ablative of description with 'albos'": an ablative of description goes with a noun, not an adjective → "ablative of description with 'greges' (or of respect with 'albos', 'white in their soft fleeces')" | minor |
| 391 | n | "An ancient critic says Virgil took the story from the Greek poet Nicander: …": an attribution to a source not archived (the precedent is G. 3.272 in virgil-023, Varro/Pliny removed) → "In the story Pan won the Moon with a white fleece, given as a present or, in another version, worn as a disguise." | minor |
| 394 | n | "'cytisum' … (as at Ecl. 1.78)": *cytisum* is at Ecl. 1.79 (*florentem cytisum et salices carpetis amaras*); 1.78 is *carmina nulla canam…* → "(as at Ecl. 1.79)" | minor |
| 409 | n | "'onagros' … a Greek word (ŏnăgrŏs)": the accusative plural *-ōs* is long, and in this line the second syllable is long by position before *gr* (*ŏ-nā-grōs*, 6th foot) → "a Greek word: its a is short, but the syllable is long here before 'gr', and the accusative plural '-ōs' is long" | minor |
| 426 | l | "and with markings its long, spotted, large, belly,": made "large" go with the belly, but *grandibus* agrees with *notis* → "and with markings, large ones, spotted along its long belly," | minor |
| 437 | i | "renewed and glistening with youth … rearing up to the sun, its three-forked tongue darting in its mouth": "glistening with youth" is close to a familiar version of these lines, and "rearing to the sun" is the wording of our own aeneid-013 for Aen. 2.475, which the drafter meant to keep distinct → "made new and bright with youth … holding itself high towards the sun, its three-forked tongue quivering in its mouth" (aeneid-013 has "flickering", so "quivering"). `new-renderings.md` row updated | minor |
| 452 | l | "the top / of the sore mouth:": read as an adjective, "the sore mouth" → "of the sore, mouth:" | minor |
| 470 | i | "The squalls that come rushing across the sea with a storm at their backs": reversed *agens hiemem*, where the squall drives the storm (`l` "driving a storm", `n` the same) → "The squalls that come rushing across the sea, driving the storm before them". `new-renderings.md` row updated | minor |
| 474 | i | "…would know it then: the shepherds' realms deserted, and the glades lying empty far and wide.": made the deserted realms what the onlooker would know; they are objects of *videat*, with the Alps, forts and fields, and the note says what he would know is told from 478 → "…and saw the shepherds' realms abandoned and the glades lying empty far and wide, would know it then." `new-renderings.md` row updated | minor |
| 401 | n | "other editions read 'exportans'" claimed more than can be checked → "some editions read 'exportans'" | style |
| 425 | i | "There is that deadly snake as well, in the glades of Calabria," is close to a familiar version → "There is also that vicious snake that haunts the woodland pastures of Calabria," | style |
| 426 | n | "'squamea… terga' … spanning 426": the two words are the first and last of 426 → "framing 426"; added that the line comes again, a little changed, at Aen. 2.474 (*lubrica convolvit sublato pectore terga*, checked in aeneid-013) | style |
| 430 | l | "insatiable gullet": made *improbus* go with *ingluviem*; it is the snake, and the note says English turns it into an adverb → "insatiably, gullet" | style |
| 432 | i | "out it darts onto dry land": `l` and `n` have "leaps out" for *exsilit*, and "darts" with "rolling its flaming eyes" is near a familiar version → "out it leaps onto dry land" | style |
| 435 | i | "or to lie in the grass along some wooded ridge" is close to a familiar version → "or to stretch out on the grass on a wooded hillside" | style |
| 459 | i | "to Rhodope or the empty lands of the Getae": *atque* is "and" (`l` "and") → "and" | style |

Counts: **0 major, 9 minor, 7 style** (16 findings, 16 replacements).

`new-renderings.md`: the 437–439, 470–471 and 474–477 rows were updated in place, the avoided phrasings for 437 were extended, and a "Reworded in review" line was added at the end, which also lists the 425, 432, 435 and 459 changes (lines no row quotes).

## The drafter's doubts

- **396–397 *magis et magis*. Kept.** The line is built on *et… et… et* (*Hinc et amant fluvios magis et magis ubera tendunt / et… referunt*): each *magis* belongs to its own clause, "they love the rivers more, and they stretch their udders more". Reading *magis et magis* as "more and more" would leave the first *et* without a partner. `l`/`i`/`n` agree.
- **422–424. Kept.** *Iamque… abdidit… cum… solvuntur* is the "already…, when…" construction: the head has got away into its hole while the beaten body goes slack and drags. The metre confirms *fugā* ablative (long a, third foot), "in flight". `tardos… orbis` accusative plural, *sinus ultimus* subject: right.
- **452 *fortuna laborum*. Kept.** "No fortune in their troubles is more effective", *fortuna* a lucky turn or relief, *laborum* the sheep's sufferings, *praesens* of help that works at once. `i` "nothing brings more help in their troubles" gives the sense without forcing "fortune".
- **468 *culpam ferro compesce*. Kept.** *culpa* the sick animal as the source of harm; "probably by killing it (some take it of lancing)" is properly hedged, and 452–454 has already treated lancing, which favours the drafter's main reading.
- **474 *Tum sciat*. Kept.** A potential subjunctive in the apodosis of *si quis… videat*, "then he would know"; the object of his knowing is left to what follows (478–). Only the `i` was changed, above, so that the deserted realms are what he sees.
- **408 *Hiberos*. Kept.** Raiders from Spain, *impacatos* "not yet subdued": true of Spain in Virgil's lifetime, and the note says no more.
- **Hedged claims 384 and 425. Kept.** 384 "probably because lush feeding was thought to coarsen the wool" and 425 "probably the snake the Greek writers called 'chersydros'" are hedged and name no unarchived author.

## Attributions and realia checked

- **391** Nicander attribution removed (above). The two versions of the story (a gift, a disguise) are left general.
- **Ecl. 10.26** *Pan deus Arcadiae* (391): right. **Ecl. 1.79** *cytisum* (394): corrected from 1.78. **G. 2.214** *chelydris* (414): right. **G. 1.194** *amurca* (448): right. **G. 2.115** *Gelonos* (459): right. **Ecl. 8.6** *Timavi* (474): right. **G. 1.153** the same *lappaeque tribolique*: not cited, consistent. **Aen. 2.473, 2.475** = 437, 439 (437 note): right; 426 ≈ Aen. 2.474 added.
- Tree-medick as fodder (the published parts use the same gloss); lotus as a fodder plant; iron-spiked muzzles; Spartan hounds and the Molossian guard-dog of Epirus; Spain unsubdued; galbanum as an Eastern gum burnt against snakes; ancient Calabria as the heel of Italy; litharge, native sulphur, Ida pitch, squill, hellebore, bitumen; the Bisaltae (Thrace), Geloni, Rhodope, the Getae by the lower Danube; Noricum, the Iapydes, the Timavus at the head of the Adriatic: all right, the doubtful ones hedged.
- Name spellings agree with the published parts and virgil-024 (*Rhodope*, *Timavus*, *Arcadia*, *Geloni*/*Gelonian*).

## Refused or kept findings (checked, no change)

- **402 and 461 as rule-5 changes**: not adopted (see Print decisions).
- **404 *una* "together, along with the flock"**: one of the usual explanations (the other: both breeds together); `l` "together" covers both. Kept.
- **420 note "The one-word sentence at the head of 422 is the blow"**: *deice.* is the first word of 422. Kept.
- **464 *videris* "future perfect"**: right (a perfect subjunctive is also possible; the note need not say so). Kept.
- **441 `i` "Ugly scab"**, **452–456**, **464–469**, **471–473**: checked against memory; where they match a familiar version it is the plain sense. Kept.
- **391–393 `i`**: "caught you by a trick", "you did not say no" — rephrased by the drafter, no distinctive echo left. Kept.
- **474–477 "far and wide"**: the plain sense of *longe… lateque*, as the drafter says. Kept.
- **Construction labels, all right** (besides those changed):
  - *curae* predicative dative; *absint* jussive; *lege* imperative; *quamvis… sit*; *subest* with dative; *ne… infuscet* purpose; *nascentum* participle as noun, gen. pl. -um;
  - *sic* pointing back; *captam… fefellit* participle for a second verb; *Luna* vocative; *aspernata (es)* deponent;
  - *cui* dative of possession with the verb left out; *ferat* jussive; *frequentis* acc. pl.; *praesepibus* dative;
  - *iam excretos* from *excerno*; *prima… ora*; *praefigunt… capistris*;
  - *Quod… mulsere* relative clause as object, *mulsere* = *mulserunt*; *surgente die* ablative absolute; *hiemi* dative;
  - *Nec… fuerit* perfect subjunctive of prohibition; *velocis* acc. pl.; *Molossum* singular for the breed; *custodibus illis* ablative absolute without participle; *incursus* acc. pl.;
  - *venabere* = *venaberis*; *volutabris* ablative of separation; *montis* acc. pl.;
  - *cedrus* feminine; *gravis* acc. pl.; *delituit… fugit… fovit* perfects of what often happens; *tactu* supine; *adsuetus* with datives and infinitive; *pestis acerba* apposition;
  - *colla* accusative of the part; *deice* imperative of *deicio*;
  - *sublato pectore* ablative absolute; *longam maculosus… alvum* accusative of the part; *alvus* feminine; *rumpuntur* middle; *vere… udo*, *austris* ablatives of cause;
  - *ripis* ablative of place; *improbus* with the subject; *exusta (est)*; *in siccum*; *agris* ablative of place; *-que… atque*;
  - *Ne… libeat… neu* wish; *mollis* acc. pl.; *iacuisse* perfect infinitive for present;
  - *positis… exuviis* ablative absolute; *volvitur* middle; *tectis* ablative of place; *linguis… trisulcis* poetic plural;
  - *docebo* with two accusatives; *ovis* acc. pl.; *horrida… bruma* second subject; *tonsis* dative with *adhaesit*;
  - *mersatur* frequentative; *secundo… amni*; *pices*, *ceras*, *elleboros* objects of *miscent*;
  - *quam si quis… potuit* perfect indicative; *tegendo* gerund with passive sense; *posco* with two accusatives;
  - *cum* held back; *lapsus* from *labor*; *depascitur* deponent with object;
  - *profuit* impersonal perfect with infinitive subjects; *quo more*; *Rhodopen* Greek accusative;
  - *Quam… videris*; *saepius*, *ignavius* comparatives of excess; *nocti* dative;
  - *prius quam… serpant* subjunctive of the forestalled act;
  - *Non tam… quam*; *aequore* ablative of the way; *hiemem* three syllables;
  - *aestiva* neuter plural; *-que… -que*;
  - *Tum sciat… si quis… videat*; *post tanto* = *tanto post*; *vacantis* acc. pl.
- **Split, span and "between" claims**: all checked against the line numbers; all right (426 "spanning" was true but is now the exact "framing").
- **Elision lists**: every unit's list checked against the hand scansion; all right. The units that say "No elision" (394, 396, 404, 411, 420, 435, 440, 441, 454, 468, 470) have none. No elision before consonantal i at 398 *Multi iam*, 422 *deice. Iamque*, 436 *libeat iacuisse*; *dum amnes* (428) and *laborum est* (452) rightly listed.

## Scansion (all 94 lines hand-scanned)

I added 3 entries to `scan-fixes.json`, in the existing format (one string per word; an elided syllable unmarked), appended after G3.381 in line order. Re-dumping the untouched file with `virgil_lib.jdump` gave the same bytes, so its format is unchanged. The entries were made by `/tmp/claude-0/-home-user-Lectorium/e8d118db-b850-55e5-80e4-501953bd8009/scratchpad/newfixes025.py` and merged by `mergefix025.py` (same folder).

The scanner was wrong on 2 lines, neither flagged: 389 and 418. 422 (flagged COSTLY 2.0) is right and is entered so the reading is on record, as with earlier COSTLY lines.

I reproduced the build's scansion step in `/tmp/claude-0/-home-user-Lectorium/e8d118db-b850-55e5-80e4-501953bd8009/scratchpad/scancheck025.py` (it runs `scan_latin.scan_story` on the units, applies the fixes with the build's own word check, and applies the validator's hexameter test). Results: all 3 entries pass the word check and apply; no UNRESOLVED, MISMATCH or COSTLY report is left; all 94 lines pass. `build_virgil.py` itself was not run.

| key | flagged? | reading |
|---|---|---|
| G3.389 | no (cost 1.5) | *reice* three syllables, *nē* long, *măcŭlīs*: rē-ĭ-cĕ \| nē mă-cŭ \| līs īn \| fūs-cēt \| vēl-lĕ-ră \| pūl-līs (15, D D S S D S). The scanner ran *rei* into one syllable, made *ne* short and *ma*, *cu* long (14, D S S S D S). Drafter confirmed |
| G3.418 | no | *adsuetus* three syllables, consonantal u, *suē-* long: aut tēc \| t(o) ad-suē \| tūs cŏ-lŭ \| bēr sŭc \| cē-dĕ-r(e) ĕt \| um-brae (14, S S D S D S). The scanner read *ad-sŭ-ĕ-tus* with a short e (15), which *suētus* does not allow. Drafter confirmed |
| G3.422 | COSTLY 2.0 | Scanner right: dē-ĭ-cĕ \| Iam-quĕ fŭ \| gā tĭ-mĭ \| dum că-pŭt \| ab-dĭ-dĭt \| al-tē (15, D D D D D S); *deice* three syllables (as G1.333 *dēicit*), no elision before consonantal *Iamque*, *fugā* ablative. Drafter confirmed |

The lines the brief named, each checked; the scanner is right in all but 389 and 418:
- 387 *ă-rĭ-ēs* three syllables after long *quamvīs*; 446 *ūdīsqu(e) ă-rĭ-ēs* elided, *-ēs* long before *in*;
- 388 and 394 *cui* one syllable; 388 *nĭgra* long by position before *gr*;
- 392 *Pān dĕŭs Ārcădĭae*, short second a, *-ae* at the caesura;
- 398 *Multī iam* no elision, *iam excretos* elided, *excrētos*;
- 415 *galbaneoque* elided into *agitare*, *chĕlȳdros* long before *dr*; 425 *mălus*, *Călăbris*, *etiam ille* elided;
- 461 *Bī-sāl-tae* (the metre needs the long first syllable), *ācer*, *Gĕlōnus*;
- 474 *ā-ĕ-rĭ-ās* four syllables, *Nōrica*; 475 *Iāpydis* with consonantal I (the metre needs *ēt* long by position before it).

Confirmed correct by hand (no entry): every other line, 384–388, 390–417, 419–421, 423–477. Among them: 385 *-que* lengthened before *tr* and *tribolī* nom. pl. (as G1.153); 386 *Cōntĭnŭōque*; 396 *magĭs ēt magĭs* (*et* long before *m*); 400 *mulsēr(e) hōrisque*; 402 *lūc(em) ēxportant*, *călăthis*; 406 *sĕrō*; 408 *Hĭbēros*, *impācatos*; 409 *ŏnā-grōs*; 411 *ăpros* long by position; 423 *mĕdĭī*, *nexūs*; 428 *dum amnes* elided; 429 *plŭvĭālibus*; 431 *ingluviem* four syllables; 433 *siccum et*; 434 *sit(i) atqu(e) exterritus*; 436 *lĭbĕāt* before consonantal *iacuisse*; 437 *exŭvĭīs* four; 443 *gelū*, *inlōtus*; 444 *sĕcŭērunt*; 450 *Īdaeas*, *pĭcēs*; 451 *nīgrum* long by position; 455 *ădhĭbēre* (h makes no position); 457 *etiam ima*, *bālantum*; 459 *avertere et*; 462 *Rhŏdŏpēn*, *Gĕtārum*; 466 *sequ(i) aut*; 470 *hiemem* three; 472 *tot(a) aestiva*; 477 *pastor(um) et*. No Greek *eu*, no initial *Ae-* name, and no hiatus in the part; *aestu*, *aequore*, *aestiva*, *Idaeas* are diphthongs, rightly.

## Advisory

The drafter's "none" is right against the conventions. 391–393 is a seduction by a gift that the Moon accepted (*nec tu aspernata vocantem*), told in one sentence with nothing described: not sexual violence. 440–477 (lancing, bleeding a vein, killing a sick sheep, mare's blood in milk, plague) is husbandry in a plain line or two each, without gore; "graphic detail rarely" does not fire. The Noric plague proper (478–) falls in the next part, which must decide for itself.

## For QUESTIONS.md (for the run; the reviewer may not edit it)

- **G. 3.402 *exportant calathis adit oppida pastor***: Greenough's *exportant* (some editions *exportans*) with no mark before the aside *adit oppida pastor*. Kept as printed, not a misprint; `l`/`i` set the aside off with dashes; the 401 note says so. If the owner confirms marks on Greenough's page: add them in the source and re-pin virgil-025 (no cut changes).
- **G. 3.461 *Gelonus;***: a semicolon before the *cum* clause that belongs with *Gelonus*. Kept as printed (as G. 3.146); `l`/`i` run on; the 459 note says so. A rule-5b candidate if the owner wants it (only the note's sentence changes).
- **Reading calls, for the owner to overrule**: 396 *magis et magis* read as *et… et* (two clauses), not "more and more"; 468 *culpam ferro compesce* read as killing the sick sheep, lancing named; 452 *fortuna laborum* "fortune (relief) in their troubles"; 404 *una* "along with the flock"; 474 *Tum sciat* potential, its object left to 478–. 391 Nicander attribution removed (not archived; as G. 3.272).
- **Scanner watch list, added**: *reice* run into two syllables where three are needed, with *nē* short and *măcŭlīs* lengthened to fit (G3.389, cost 1.5, unflagged); consonantal u in *adsuetus* read as a vowel with a short e (G3.418, unflagged, as G3.168). 2 of 2 errors were unflagged; the one COSTLY flag (G3.422 *deice*) was a right fit.
- **Drafter watch list, added**: check line references for cross-citations against the archive (Ecl. 1.78 for 1.79); give an accusative plural's long *-ōs* when marking a Greek word's quantities; an ablative of description goes with a noun, not an adjective; keep `i` distinct from our own published Aeneid English where Virgil repeats himself (aeneid-013 for 437/439); keep the agent of a participle the same in `i` as in `l` (470 *agens hiemem*).
- **`draft.py` is stale** against the reviewed `units.json`. Do not re-run `make_units.py` for this part.
