# virgil-024 (G. III.284–383): adversarial review, 2026-12-08

I made two full passes over all 36 units and `about`. Each pass checked:
- every grammatical label, quantity, elision, "split across the line", "framing", "between" and "head/end of the line" claim (against the line numbers), and every attribution and realia claim in `n` and `about`;
- `t`→`l` word by word (Latin order, nothing added that the Latin lacks, nothing dropped, the same line breaks), and `l`↔`i`↔`n`;
- remembered English in `i`, above all at 284 (*fugit inreparabile tempus*, a house rendering, used as written), 322–338 (the summer day) and 349–383 (the Scythian winter);
- speech marks, paragraphs and the print.

All 100 lines were also scanned by hand and compared with the scanner's output for each line.

No modern translation was opened, and nothing was searched for on the web. Remembered-English checks were made from memory only. Cross-references were checked against the archives (`source/virgil-greenough.json`, the Perseus TEI `phi0690.phi002`) and the published parts (`virgil-006`, `-013`, `-021`–`-023`).

I edited `units.json` by script, in two runs:
- `/tmp/claude-0/-home-user-Lectorium/e8d118db-b850-55e5-80e4-501953bd8009/scratchpad/edit024.py` (27 replacements);
- `/tmp/claude-0/-home-user-Lectorium/e8d118db-b850-55e5-80e4-501953bd8009/scratchpad/edit024b.py` (1 replacement, found in the second pass).

Each script changes `l`/`i`/`n` by exact replacement (each old string asserted to occur once in its field) and writes with `virgil_lib.jdump`. Re-dumping the untouched file gave the same bytes, so the format is unchanged. The scripts asserted that:
- every unit's `t`, `ln`, `p` and `v` are unchanged, and so are `title`/`titleEn`/`part`/`about`;
- every `l` has as many line breaks as its `t`, and no `i` has a line break;
- every note is at most 140 words (the longest is 138, at 300);
- no `sc` exists.

There are 28 replacements for 27 findings (the 381 spelling is one finding in `l` and `i`). There are no speeches and no speech marks: the whole part is the poet's own voice (288 *sperate* and 294 address the farmers and Pales; 339–340 is a rhetorical question). `p` is right at 284, 295, 339 and 349, and on nothing else. Advisory: none, agreed (the deer killed in the snow, 371–375, is ordinary hunting, told without gore; nothing sexual).

**`draft.py` predates this review and was not updated.** Do not re-run `make_units.py`: it would overwrite these edits. `units.json` is the source of record for this part.

## Print decisions

Rulings follow the Georgics precedents (G. 1.409, 1.463, 2.149, 3.14, 3.59, 3.83, 3.114, 3.146, 3.201, 3.223, 3.244): where Greenough's page cannot be confirmed, no mark is added or changed under rule 5; `t` stays as archived, `l`/`i` read the sense, and the note says so. I checked each place against the TEI (lines 294, 318, 351): the archive is faithful to it (294 has no mark, then the `card` milestone at 295; 318 ends *nivalis* with no comma; 351 ends *axem.*).

- **294 *sonandum* / 295 *Incipiens*, no mark where the invocation ends. Agreed with the drafter: not added under rule 5.**
  - *Nunc… magno nunc ore sonandum* is complete (*sonandum est*); capital *Incipiens* opens a new sentence and a new Perseus section.
  - Same case as G. 3.114, 3.201, 3.223: nothing is missing but a mark, and the page cannot be confirmed.
  - The unit has to end at 294 anyway, since no unit crosses a section boundary; `l` supplies a full stop, and the note says so.
- **318 *nivalis*, no comma before the clause *quo minor… egestas* (319). Agreed: kept as printed.**
  - The clause has a comma after *egestas* but none before it; most printings set it off on both sides.
  - Same case as G. 3.83 (virgil-021): one comma, no cut depends on it, and the page cannot be confirmed.
  - `l`/`i` read the clause as an aside, and the 318 note says so in one sentence.
- **351 *axem.*, the *At non, qua… quaque…* clauses (349–351) closed by a full stop. Agreed with the drafter: not a print issue.**
  - *At non* has its verb left out ("but it is not so where…"): the period is elliptical but complete, and Latin bears it.
  - *Illic* (352) resumes the *qua* clauses in a new sentence, which is just what a full stop before it implies.
  - It is not like 3.14 *aquam. Tardis ingens ubi* (virgil-021), where a clause was cut off from what it belongs to: nothing after the stop at 351 needs anything before it except as a resumption ("there").
  - Nothing goes to QUESTIONS.md for this line; 349–351 stays one unit, and the note explains the ellipsis.
- **356 *cauri*, 382 *euro* in small letters beside capital *Rhiphaeo*.** Greenough's own (the winds as common nouns, as 3.278 *caurumque*, *auster*). Kept, not a print issue.
- **363 *vulgo* beside 3.246 *volgo*.** Greenough's own inconsistency. Kept, not remarked.
- **Greenough's spellings, kept** (the drafter's list is right): *inreparabile* (284), *inrorat* (304), *mulctra* (309), *expectatum* (348), *adsurgit* (355), *hiemps* (356), *setius* (367), *extant* (370), *Rhiphaeo* (382); the -is accusatives *turpis*, *recentis*, *comantis*, *horrentis*, *amantis*, *nivalis*, *ingentis*, *tenuis*, *flaventis*, *pallentis*, *orbis*, *trudentis*, *rudentis*; the *-ere* perfects *vertere*, *advolvere*, *dedere*; *virum* (382).
- No bracketed line, no small letter after a stop, and no other missing or doubtful mark.

## Changes to units.json

| ln | field | before → after | severity |
|---|---|---|---|
| 284 | n | "'capti… amore' … framing the line": the line is framed by *singula… amore*; *capti… amore* frames the verb → "framing the verb" | minor |
| 294 | n | "as 'memorande' at 3.1, where Pales is first called on" read as if *memorande* were said of Pales; at 3.1 it is said of Apollo (*te memorande… pastor ab Amphryso*) → "as 'memorande' at 3.1 (said there of Apollo), the line where Pales is first called on" | minor |
| 295 | i | "so that the chill of the frost does no harm to the delicate beasts or bring on scab": the verbs did not agree ("does… or bring") → "so that the chill of the frost may not harm the delicate beasts or bring on scab" | minor |
| 295 | n | "'duram… humum' … framing 297–298": *duram* is the third word of 297 and *humum* the third of 298, so the pair is split, not framing → "split across 297–298" | minor |
| 300 | n | "'extremo… anno' — 'at the year's end'" (ablative), while `l` ("the closing bedews… year") and `i` ("sprinkling the end of the year") take *anno* as what Aquarius bedews → "'the closing year', taken in the English as dative with 'inrorat' (or ablative, 'at the year's end')" | minor |
| 305 | n | "'Haec' — 'these', the goats ('caprae', feminine)": did not say why *haec* is feminine plural → "an old form of the feminine plural 'hae'" | minor |
| 309 | l | "glad the more" for *laeta* (310), where the note has "rich streams" and `i` "more richly" → "rich the more" | minor |
| 314 | n | "'Pascuntur' … deponent in form": *pascor* is the passive of *pasco* with a middle sense (as *pascitur* in virgil-023) → "'they graze, feed (themselves)', passive in form with a middle sense" | minor |
| 327 | n | "'querulae… cicadae' … framing the line": 328 begins *et cantu*; *querulae* is the third word → "with the verb and its object between" | minor |
| 331 | n | "'Iovis' begins with a consonant." The note did not say how the line scans at *Iovis antiquo*, where the scanner went wrong (below) → adds "and its short final syllable is lengthened at the main pause of the line" | minor |
| 339 | n | "'raris… tectis' … ablative of description": the ablative goes with the participle *habitata* ("lived in as scattered dwellings"), not with a noun → "ablative with 'habitata', 'lived in as dwellings set far apart', the pair framing the phrase; 'rārīs' has a long a" (the scanner read *răris*, below) | minor |
| 346 | n | "'patriis… in armis' … framing the line" (second pass): *patriis* is the fourth word of 346 → "with 'acer Romanus' between" | minor |
| 352 | n | "Elision: 'campo apparent'." missed *neque ullae* (352, *nĕqu(e) ūllae*) → "Elisions: 'neque ullae', 'campo apparent'." | minor |
| 367 | n | "Elision: 'nova et'." missed *confertoque agmine* (369) → "Elisions: 'confertoque agmine', 'nova et'." | minor |
| 367 | i | "the huge carcasses of cattle stand sheathed in rime": *corpora magna boum* are "great bodies"; "carcasses" says they are already dead, which *stant* does not → "the great bodies of the cattle stand sheathed in rime". `new-renderings.md` row updated | minor |
| 295 | n | "'(ovis) herbam carpere'": the parentheses mark a word as understood, but *ovis* is in the text (296) → "'herbam carpere ovis'" | style |
| 308 | n | "the word repeated at the head of each half": the first *hinc* follows *densior* → "in each half of the line" | style |
| 309 | n | "'laeta… flumina' … framing the next line": the words are in 310 itself, the line the note is glossing, and *mammis* closes it → "spanning most of 310" | style |
| 311 | i | "the beards and grizzled chins" (close to a familiar "grizzled chins") → "the beards and greying chins" | style |
| 322 | i | "the cold fields" where `l` and `n` have "cool" for *frigida* → "the cool fields". `new-renderings.md` row updated | style |
| 349 | n | "'turbidus… Hister' … framing 350": *harenas* closes the line → "spanning 350" | style |
| 360 | n | "'subitae… crustae' … framing the line": *Concrescunt* opens it → "spanning the line after the verb" | style |
| 371 | l | "and with great glad shouting carry home" made "glad" go with the shouting; *laeti* is the hunters → "and with great, glad, shouting carry home" | style |
| 371 | i | "without loosing hounds on them" (the frame of a familiar "not by loosing hounds") → "without setting dogs on them". `new-renderings.md` row updated | style |
| 381 | l, i | "Rhiphaean" (`l`), "Riphaean" (`i`), "Rhipaean" (`n`): three spellings in one unit; virgil-013 (G. 1.240) has "Rhipaean" throughout → "Rhipaean" in `l` and `i` (two replacements). `new-renderings.md` row and list of names updated | style |
| 381 | n | added that *subiecta* has three syllables, *sub-* long before a consonantal i (the scanner read four, below) | style |
| 346 | n | added that *iniusto* has three syllables, the i after *in-* a consonant (the scanner divided it wrongly, below) | style |

Counts: **0 major, 15 minor, 12 style** (27 findings, 28 replacements).

In `new-renderings.md` the 322–326, 367–370, 371–375 and 381–383 rows were updated in place (the reworded `i`, and "Rhipaean"), the list of names in the header now says "Rhipaean", and a "Reworded in review" line was added at the end. The 311 change falls on a line no row quotes; the 309 and 371 `l` changes fall on lines the rows do not quote.

## The drafter's doubts

- **319 *quo minor est illis curae mortalis egestas*. Kept.** The note takes *curae mortalis* as a genitive ("need of human care"), *mortalis* agreeing with *curae*, and *illis* as dative of possession: the less they ask of men, the more they deserve care in winter. The grammar holds (*mortalĭs* is short at 319, as a genitive singular must be). The other old reading, *curae* a predicative dative ("the less their mortal want is a concern to them", so they cannot fend for themselves), gives the same advice. `l`/`i`/`n` agree on the drafter's reading. Listed below for the owner.
- **290 *animi* (289) as locative. Kept.** Allen & Greenough treat *animi* with words of doubt and feeling as a locative in origin; the note's "(Allen & Greenough treat it as a locative)" says that.
- **304 *olim* "at length". Kept.** With *iam cadit* it marks the time when the winter is ending; `l` "at last", `i` "at last", and `n` "at length" agree.
- **348 *hosti / ante expectatum*. Kept.** *ante* with the neuter participle used as a noun ("before (it is) expected"), *hosti* dative of the agent with the participle: the usual explanation, and `l`/`i` follow it.
- **379 *fermento*. Kept.** "probably a beer brewed from grain" is hedged; *fermentum* is "leaven, ferment" (Lewis & Short), and a grain brew is the natural sense beside the *sorbis*.
- **381 *septem… trioni*. Kept.** The note's account (tmesis of *Septemtrio*, the seven plough-oxen of the Great Bear) is right; `l`'s "seven… Plough-ox" and `i`'s "the seven oxen of the Plough" agree with it.
- **293 the Callimachus mention. Kept.** It is general ("goes back to the Greek poet Callimachus"), and published parts already name Callimachus for the same programme (virgil-006, the *Aetia* prologue at Ecl. 6.3–5). The *Aetia* prologue's untrodden path is the claim, and it is correct.

## Attributions and realia checked

- **3.1 *memorande*** (294): right after the fix (said of Apollo, *pastor ab Amphryso*; Pales is called on in the same line).
- **3.2 *Lycaei*** (314): right. **3.221 *lavit*** (359): right (*lavit ater corpora sanguis*). **3.242 hypermetric** (377 note "as at 3.242"): right. **3.278 small *caurumque*, *auster***: right.
- **Parnassus, Castalia at Delphi** (291–293); **Miletus wool, Tyrian dye** (306–307); **Cinyps in Libya** (312); **goat-hair cloth for camps and sailors** (313); **Aquarius, the year ending with February** (304); **the fourth hour counted from sunrise** (327); **the oak as Jupiter's tree** (332); **halcyon, acalanthis** (338); **mapalia as an African word** (340); **Spartan hounds of Amyclae, Cretan archers** (345); **the legionary's load** (347); **Scythia, Maeotis = Sea of Azov, Hister = lower Danube, Rhodope in Thrace** (349–351); **the *formido* of red feathers** (372); **service-berries** (380); **Hyperboreans, Septentriones, the Rhipaean mountains** (381–382): all right, and the doubtful ones hedged.
- **Maecenas** as the addressee (339 *tibi*): right, and offered as one of two.

## Refused or kept findings (checked, no change)

- **294, 318 as rule-5 additions; 351 as a print issue**: not adopted (see Print decisions).
- **284 the house rendering** (`l` and `i` from the conventions table): used as written, as the conventions require; it is not a distinctive echo ("running away past all recovering").
- **381 `l` "Such, to the Hyperborean seven lying under the Plough-ox"**: a little hard to read, but the order is Virgil's and the note explains the tmesis. Kept.
- **324 `l` "of the Morning Star at the first, with the star"**: literal for *Luciferi primo cum sidere*; kept.
- **354 `i` without "but" for *sed***: the previous unit ends with a semicolon after two negatives, and "the land lies buried" reads as the contrast. Kept.
- **376 note "both ablatives with long final a"**: *altā* stands at the line end, so the metre does not show its length; the claim is grammatical (ablative singular), and true. Kept.
- **Remembered English, kept** (each checked; where it matches a familiar version, it is the plain sense of the Latin):
  - 285–296, 322–338, 339–348, 349–383 (rephrased by the drafter, avoided phrasings listed in `new-renderings.md`), apart from the three changes above;
  - 297–299 "ugly disease of the feet", 300–304 "facing the winter sun and turned to the south", 305–310, 314–317 "barely get over the doorstep", 318–321 "leave your hay-lofts open the whole winter through".
- **Construction labels, all right** (besides those changed):
  - *fugit… fugit* repetition; *singula* accusative after *circum-*; *dum* with the present;
  - *satis (est)*; *superat* "remains"; *agitare* explaining *pars altera*; *capella* diminutive;
  - *Hic labor (est)*; *sperate* imperative; *fortes… coloni* vocative;
  - *quam magnum… sit* indirect question; *angustis… rebus* dative with *addere*;
  - *raptat* frequentative; *ardua* neuter plural as noun; *iuvat* impersonal; *iugis* ablative of the way; *Castaliam* accusative of goal;
  - *veneranda* gerundive in the vocative; *sonandum (est)* impersonal;
  - *edico* with accusative and infinitive; *dum* "until"; *subter* adverb; *ne* postponed; *turpis* accusative plural;
  - *iubeo* with three infinitives; *recentis* accusative plural; *hiberno… soli* dative;
  - *tuendae (sunt)* with *nobis* dative of the agent; *quamvis* with the subjunctive; *magno* ablative of price; *incocta* with the retained accusative *rubores*;
  - *largi* with *lactis*; *quam magis… magis*; *spumaverit* future perfect; *mulctra* from *mulgeo*;
  - *Cinyphii… hirci* genitive singular; *usum in castrorum* with the preposition inside; *comantis* accusative plural;
  - *amantis* with its own object *ardua*; *gravido… ubere* ablative;
  - *avertes* future for advice; *illis* dative; *laetus* for an adverb; *tōtā… brūmā* ablative of time (the metre confirms it);
  - *Zephyris… vocantibus* ablative absolute; *carpamus* hortatory; *mane* noun; *canent* from *caneo*; *pecori* dative;
  - *collegerit* future perfect; *rumpent* future; *ilignis* from *ilex*;
  - *sicubi* with the subjunctives; *antiquo robore* ablative of quality; *sacrā… umbrā* ablative (the metre confirms it);
  - *tenuis* accusative plural; *aera* Greek accusative (āĕra); *alcyonem*, *acalanthida* Greek accusatives;
  - *prosequar* deliberative; *mapalia*;
  - *diem… mensem* accusatives of duration; *pascitur itque* singular with *pecus*; *campi* partitive;
  - *secum… agit*; double *-que*;
  - *non secus ac*; *positis… castris* ablative absolute;
  - *qua… quaque*; *Maeotia* four syllables; *Rhodope* Greek nominative;
  - *clausa* predicative; *ullae* with both nouns; *campo*, *arbore* ablatives of place;
  - *in ulnas* of extent;
  - *aethera* Greek accusative; *lavit* present of *lavere* (the metre confirms *lăvit*);
  - *hospita* feminine with *unda*, with the datives *puppibus*, *plaustris*;
  - *aera* "bronzes" (diphthong); *vertere* = *verterunt*; *impexis* from *in-* and *pecto*;
  - *toto… aere* ablative of place (āĕre, three syllables); *ninguit* impersonal; *boum* genitive plural; *mole nova* ablative of cause;
  - *non immissis canibus* ablative absolute; *-ve*; *trudentis*, *rudentis* accusative plural; *laeti* with the subject;
  - *specus* fourth declension; *otia* plural; *advolvere… dedere* perfects; *focis* dative;
  - *pocula… vitea*; *laeti*;
  - *Hyperboreo… trioni* dative with *subiecta*; *virum* old genitive plural; *velatur corpora* accusative of the part.
- **Split, span and "between" claims**: all checked against the line numbers; all right except those changed (284, 295, 308, 309, 327, 346, 349, 360).
- **Elision lists**: every unit's list checked against the hand scansion; all right except 352 and 367 (above). The units that say "No elision" (284, 286, 288, 291, 292, 294, 305, 308, 309, 314, 339, 356, 381) have none. No elision before consonantal i at 292 *iuvat… iugis*, 332 *magna Iovis*, 343 *campi iacet*, 361 *undaque iam*; none at 357 *haud umquam* or 371 *non immissis*.

## Scansion (all 100 lines hand-scanned)

I added 7 entries to `scan-fixes.json`, in the existing format:
- one string per word;
- an elided syllable is unmarked; the hypermetric *-que* is left unmarked after the end mark (as G3.242);
- appended after G3.277, in line order. Re-dumping the untouched file with `virgil_lib.jdump` gave the same bytes, so its format is unchanged.

The scanner was wrong on 5 lines: 377 (flagged UNRESOLVED) and four it did not flag, 332, 340, 347 and 381. Lines 376 and 378 share the unit 376–378 with the hypermetric 377 and get carrier entries (as G2.70, G3.243).

I reproduced the build's scansion step in `/tmp/claude-0/-home-user-Lectorium/e8d118db-b850-55e5-80e4-501953bd8009/scratchpad/scancheck024.py`. It runs `scan_latin.scan_story` on the units, applies the fixes with the build's own word check, and applies the validator's hexameter test. Results:
- all 7 entries pass the word check and apply;
- no UNRESOLVED, MISMATCH or COSTLY report is left;
- all 100 lines pass.

`build_virgil.py` itself was not run.

| key | flagged? | reading |
|---|---|---|
| G3.332 | no | *Iovis* keeps its consonantal I and its short *-is* is lengthened at the penthemimeral caesura; *sīcŭbĭ*, *antīquo*: sī-cŭ-bĭ \| māg-nă Iŏ \| vīs ān \| tī-quō \| rō-bŏ-rĕ \| quer-cus (15, D D S S D S). The scanner made *sicubi* three longs and *magna* long, and read *antĭquo* (S S D D D S) |
| G3.340 | no | *rārīs*, *hăbĭtāta*; the metre then gives *mă-pā-lĭ-ă*: prō-sĕ-quăr \| ēt rā \| rīs hă-bĭ \| tā-tă mă \| pā-lĭ-ă \| tec-tis (16, D S D D D S). The scanner read *răris*, *hā-*, *mā-* (D D D S D S) |
| G3.347 | no (cost 1.5) | *iniusto*, consonantal i after the prefix: īn-iūs \| tō sŭb \| fās-cĕ vĭ \| ām cūm \| car-pĭt ĕt \| hos-ti (14, S S D S D S). The scanner had the same feet but divided the word *i-nius-to*. Drafter confirmed |
| G3.376 | carrier | The scanner's fit is right: Īps(i) īn \| dē-fōs \| sīs spĕ-cŭ \| būs sē \| cū-ră sŭb \| al-ta (14, S S D S D S); entry needed because the unit 376–378 gets no sc while 377 is unresolved |
| G3.377 | UNRESOLVED | Hypermetric: *totasque*'s -que elides into *advolvere* (378); *terrā* ablative: ō-tĭ(a) ă \| gūnt tēr \| rā cōn \| gēs-tă-quĕ \| rō-bŏ-ră \| tō-tās(que) (D S S D D S). Drafter confirmed |
| G3.378 | carrier | The scanner's fit is right: ād-vŏl \| vē-rĕ fŏ \| cīs ūl \| mōs īg \| nī-quĕ dĕ \| dē-re (14, S D S S D S) |
| G3.381 | no | *subiecta*, consonantal i after the prefix, *sub* long: Tā-lĭs Hy \| pēr-bŏ-rĕ \| ō sēp \| tēm sūb \| iēc-tă trĭ \| ō-nī (15, D D S S D S). The scanner read *su-bi-ec-ta* (16, D D S D D S). Drafter confirmed |

The drafter's other hand-scanned lines, each checked; the scanner is right in all:
- 312 *Cīnyphiī* (Cī-nȳ-phĭ-ī would be needed at the head of a hexameter; the drafter's header has a short *Cĭ*, which no hexameter allows; the scanner's long *Cī* is right, and the notes make no claim);
- 336 *āĕra* and 367 *āĕre* (three syllables, air) beside 363 *aeră-que* (bronzes, diphthong);
- 349 *Maeōtia* four syllables, its *-que* elided into *unda*; 351 *Rhŏdŏpē*, *rĕdit* long by position before *m*;
- 359 *praecipit(em) Ōcĕănī*, *rūbro* long by position, *lăvit*;
- 338 *ăl-cy̆-ŏ-nem*, *ă-că-lān-thĭ-dă*, five dactyls;
- 382 *eūrō* two syllables, *Rhīphaeō* (the metre needs the long *Rhī*);
- 304 *Ăquārĭus*; 325 *cānent*; 321 *tōtā… brūmā*, 334 *sacrā… umbrā*, 376–377 *altā… terrā*; 332 *magnă* nominative; 342 *longa* (elided) neuter plural.

Confirmed correct by hand (no entry): every other line, 284–331, 333–339, 341–346, 348–380 (other than 376–378), 382–383. Among them: 284 five dactyls after the first foot (*intereā*); 289 *sum animi* elided; 297 *multā… stipulā* ablative; 301 *sufficere et*; 302 *stabula ā*; 306 *Mīlēsia*; 313 *usum in*, *castrorum et*; 315 *et amantis* (short *et* before a vowel); 335 *tenuīs* three syllables; 346 *ācer*; 348 *stăt in*; 352 *nequ(e) ullae*; 355 *gelū*; 358 *nec cum* close; 365 *vertēre*; 367 *sētius*; 368 *pruīnis* three syllables. No initial *Ae-* proper name occurs; *aestas*, *aestibus*, *aethera*, *aequore*, *aera* (363) are all read as diphthongs, rightly.

## For QUESTIONS.md (for the run; the reviewer may not edit it)

- **G. 3.294 *sonandum* / 295 *Incipiens***: no mark where the invocation of Pales ends before the section break. Not added under rule 5 (as G. 3.114, 3.201, 3.223); `l`/`i` supply a full stop; the 294 note says so. If the owner confirms: add "." in the source and re-pin virgil-024 (no cut changes).
- **G. 3.318 *nivalis***: no comma before *quo minor… egestas* (319), which has one after it. Not added (as G. 3.83); `l`/`i` read an aside; the 318 note says so.
- **Reading calls, for the owner to overrule**: 319 *curae mortalis egestas* read as "need of human care" (*curae* genitive; the predicative-dative reading gives the same advice); 300–304 *extremo… anno* taken in `l`/`i` as what Aquarius bedews (dative), the ablative "at the year's end" named in the note; 332 *Iovis* with its *-is* lengthened at the caesura; 340 *măpālia* from the metre.
- **Scanner watch list, added**: a short closed syllable lengthened at the caesura (G3.332 *Iovis*), with right counts and wrong quantities elsewhere in the line; *rārus* read short (G3.340); consonantal i after a prefix again (G3.347 *iniusto*, divided wrongly; G3.381 *subiecta*, a syllable too many). 4 of the 5 errors were unflagged.
- **Drafter watch list, added**: "framing" only when the two words stand at the two ends of what they frame (six notes said "framing" of words that only span or split a line); a parenthesised word in a note means "understood", so do not bracket a word that is in the text; check `l`'s gloss against the note's (309 *laeta*); keep one English spelling of a name across `l`/`i`/`n` and the published parts (*Rhipaean*); check the elision list against every line of the unit (352, 369).
- **`draft.py` is stale** against the reviewed `units.json`. Do not re-run `make_units.py` for this part.
