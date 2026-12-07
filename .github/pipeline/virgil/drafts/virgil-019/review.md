# virgil-019 (G. II.315–425): adversarial review, 2026-12-07

I made two full passes over all 39 units and `about`. Each pass checked:
- every grammatical label, quantity, elision, "split across the line" claim (against the line numbers), attribution and realia claim in `n` and `about`;
- `t`→`l` word by word (Latin order, nothing added that the Latin lacks, nothing dropped, the same line breaks), and `l`↔`i`↔`n`;
- remembered English in `i`, above all in the drafter's new house renderings;
- speech marks, paragraphs and the print.

All 111 lines were also scanned by hand and compared with the scanner's output for each line.

No modern translation was opened, and nothing was searched for on the web. Checks for remembered English were made from memory only.

I edited `units.json` by script (`/tmp/claude-0/-home-user-Lectorium/bcca4e74-df77-5104-be25-0e8a48b3c0d1/scratchpad/edit019.py`, then `edit019b.py` for the second pass). The scripts load the JSON, change `l`/`i`/`n`/`about` by exact replacement (each old string asserted to occur once), and write with `virgil_lib.jdump`. Re-dumping the untouched file gives the same bytes, so the format is unchanged. The scripts asserted that:
- every unit's `t`, `ln`, `p` and `v` are unchanged, and so are `title`/`titleEn`/`part`;
- every `l` has as many line breaks as its `t`, and no `i` has a line break;
- every note is at most 140 words (the longest is now 380–384 at 138);
- no `sc` exists.

There were 28 replacements, in 18 units and `about`. There are no speech marks in `t` or `i`: *dicemus… feremus* (393–396) is the poet's own voice, and there are no speeches. `p` is right at 315, 346, 354, 362, 371, 397 and 420, and on nothing else. Advisory: none, agreed.

**`draft.py` predates this review and was not updated.** Do not re-run `make_units.py`, because it would overwrite these edits. `units.json` is the source of record for this part.

## Print issues

- **383 *thesidae*** (lower case, a proper name). **Ruling: a misprint under rule 5b, as the drafter proposed.**
  - The 018 precedent does not cover it. 299 *Neve* was a wrong capital on an ordinary word, and the sense is the same either way.
  - Here the small letter turns a patronymic into a non-word. The sense allows only one reading, the name *Thesidae*.
  - The exact precedent is the Aeneid's lower-case *silvius* for *Silvius* in Book VI (aeneid-047), treated as a misprint with `t` as printed.
  - The note now opens in the house formula used there and in the Aeneid's other rule-5b notes: "The print has 'thesidae' (383) in lower case, a misprint for the name 'Thesidae', corrected here; t keeps the print, because t must match the pinned source; l and i give the reading."
  - The drafter's bare "corrected here" did not say that `t` still carries the print.
  - This work has no emend list, so the correction belongs in `QUESTIONS.md` (see the end of this file).
- **368–369 *tonde— / ante reformidant ferrum—tum***: a complete parenthesis. No space after the second dash, so no unit can end there, as the drafter says. Agreed; nothing missing.
- **Greenough's spellings, kept**:
  - *adfigere*, *inluxisse*, *inmissae*, *inmissus*, *conpesce*, *inprudens*, *inludunt*, *conplentur*, *adsuescant*, *adsidue*, *humor*/*humorem*, *quot annis*;
  - the -is accusatives *omnis*, *surgentis*, *squalentis*, *imbris*, *bidentis*, *luctantis*, *levis*, *valentis*, *fluentis*, *tenacis*.
  - *adolescit* is not a Greenough spelling (*adolesco* is the ordinary form), and the note is corrected below.
- No missing punctuation (rule 5).

## Changes to units.json

| ln | field | before → after | severity |
|---|---|---|---|
| 319 | l, i, n | **The metre needs *vēnit*, the perfect.** In *cān-dĭ-dă \| vē-nĭt ă \| vīs…*, a present *vĕnit* would open the second foot with a short syllable. `l` "the white comes bird" → "the white has come bird". `i` "the white bird arrives" → "the white bird has arrived". The note now says: "'candida venit avis' — 'the white bird has come': 'vēnit' is perfect, as the metre shows (the present has a short e)". Row updated | minor |
| 349 | n | "'tenuis' here has two syllables, ten-vis, the u a consonant" → "'tenuis' has its usual three syllables here (te-nu-is), unlike G. 2.180, where the metre makes it two (ten-vis)". Both readings scan here: the scanner's *ĭn-tĕr ĕ \| nīm lā \| bēn-tŭr ă \| quae tĕ-nŭ \| īs-quĕ sŭ \| bī-bit* (16, with *-is* long by position before *q*), and the drafter's *…\| quae tēn \| vīs-quĕ sŭ \|…* (15). Nothing forces the consonantal u, so the ordinary reading stands (as at G. 4.6 *at tenuis non gloria*) and no scan fix is made. The drafter's claim is refused | minor |
| 362 | n | "'adolescit'… (Greenough's spelling of 'adulescit')" → "(from 'adolesco')". *adolesco* is the ordinary spelling of the verb, and *adul-* is the variant | minor |
| 380 | n | Opening sentence → the rule-5b house formula (see Print issues) | minor |
| 413 | n | The elision list missed *incultique exercet* (415; the scanner and the hand scan both elide it). It is added | minor |
| 423 | l | "and heavy, when with the share, crops." → "and heavy, with the share, crops.". Here *cum* is the preposition, as the note itself says, so "when" was the conjunction of 423 carried into `l` | minor |
| about | — | "where masks of the god are hung swinging from the pines" (states as fact what the 385 note rightly hedges: *oscilla*, "small masks or figures, probably of Bacchus") → "where little images, probably of the god, are hung to swing from the pines" | minor |
| 315 | n | "'Borea' is the Greek-style ablative of 'Boreas'": *Boreā* is an ordinary first-declension ablative → "'Borea' is the ablative of 'Boreas' (first declension)" | style |
| 328 | i | "Then the trackless thickets ring with the song of birds, and the herds turn again to mating at their appointed time;" ("the trackless/pathless thickets ring with birds" and "at their appointed time/season" are likely stock wording) → "Then the thickets far from any path are loud with singing birds, and on the days that nature has fixed the herds look for their mates again;" | style |
| 330 | l | "loosen the ploughlands their folds" (no possessive in the Latin) → "the folds". Row updated | style |
| 330 | i | "the bountiful land is in labour" ("bountiful" was on the drafter's own avoided list: "the bountiful/bounteous earth") → "the kindly soil is in labour", matching `l` "kindly" for *almus*. Row updated | style |
| 336 | i | "I could well believe that it was no other kind of day that dawned at the first birth of the growing world, and that the season ran no other course:" ("first birth" and "dawned at the first … of the … world" are on the avoided list) → "I would readily believe that the days which broke when the growing world was first beginning were of no other kind, and held to no other course:". Row updated | style |
| 338 | i | "it was spring then; the whole great world was keeping spring" (the avoided "the great world was keeping spring" with one word added) → "it was spring then, spring that the whole great world was living through". "and wild beasts were let loose into the woods and stars into the sky" (the avoided "beasts were let loose into the woods and stars into heaven") → "and wild beasts were sent into the forests and the stars into the sky". Rows updated | style |
| 338 | n | "'inmissae (sunt)'… with both 'ferae' and 'sidera'" (the feminine agrees only with *ferae*) → "agreeing with 'ferae' and understood with 'sidera'" | style |
| 343 | i | "if so long a respite did not come between the cold and the heat" (word for word the drafter's own avoided "if so long a respite did not come between cold and heat") → "if no such long spell of rest came in between the cold and the heat". Row updated | style |
| 363 | l | "but with bent / must be plucked fingers the leaves" (*manibus* is "hands"; the note has "hooked hands") → "hands" | style |
| 363 | i | "instead the leaves should be plucked with curved fingers and thinned here and there." (close to a familiar "the leaves must be plucked with bent fingers and here and there culled") → "instead, pick the leaves off with fingers crooked like hooks, and thin them out here and there." Added to the review table | style |
| 390 | i | "…ripens with a generous crop… and every place towards which the god has turned his comely face." ("every spot towards which the god has turned his comely head/face" is a familiar version's) → "…ripens with a plentiful yield, and the hollow valleys and the deep glades fill with fruit, and so does every place the god has turned his handsome face towards." Added to the review table | style |
| 397 | l | "of which never worked through enough is there" (the note has *cui* as a dative, "for which") → "for which…" | style |
| 403 | l | Possessives the Latin lacks: "when its late has laid aside" → "when the late"; "has shaken their glory" → "the glory"; "keen his cares into" → "keen cares into" | style |
| 403 | i | "and the cold north wind has shaken their glory from the woods" (a familiar "has shaken from the woods their glory") → "and the cold north wind has stripped the woods of their splendour". Added to the review table | style |
| 408 | i | "Be the first to dig the ground, the first to cart the prunings away and burn them, the first to bring the vine-props home under cover; be the last to gather the grapes." (this keeps the familiar version's shape and most of its words) → "Be first of all to dig the soil, first to haul off the cut brushwood and burn it, first to carry the stakes back under a roof; but be last of all at the vintage." Row updated | style |

Counts: **0 major, 7 minor, 15 style** (28 single replacements in 18 units and `about`; 319, 330, 338, 363 and 403 change more than one field).

In `new-renderings.md`:
- the rows for 2.319–320, 330–331, 336–339, 340–342, 343–345 and 408–410 were updated to the new `l`/`i`;
- each updated row's avoided list now carries the drafted wording where it was an echo;
- a "Reworded in review" table was added for 328, 363–366, 390 and 403, which have no row or changed outside it.

## Specific decisions adjudicated

- **383 *thesidae***: a misprint (rule 5b), as above. The scansion *Thē-sī \| dae pŏ-sŭ \| ē-r(e) āt \| qu(e) īn-tēr \| pō-cŭ-lă \| lae-ti* is right: the -ī- comes from Greek -ει-. The scanner has it right.
- **344 hypermetric**: confirmed. *sī nōn \| tan-tă quĭ \| ēs ī \| rēt frī \| gus-quĕ că \| lō-rem(que)* (S D S S D S), with *-que* elided into *inter* (345). The note's account is right. Fix entered (below).
- **353 *ubi hiulca***: an ordinary elision, as the note says. Hiatus would put a short *hĭ-* at the head of the second foot. The line is *hōc ŭ-b(i) hĭ \| ūl-că sĭ \| tī fīn \| dīt că-nĭs \| aes-tĭ-fĕr \| ar-va*. The drafter's header marks *dĭt* short; it is long by position before *c*. The feet are the same, and nothing in the note is affected. The scanner has it right.
- **423 *satis***: the note's hedge (probably the dative plural of *sata*, possibly the adverb) is kept. The metre cannot decide, since *-is* before *t-* is long either way.
- **385 *Troiā***: ablative, as the note says. *Au-sŏ-nĭ \| ī Trō \| iā gēns*: the arsis of the fourth foot needs a long final a, and *gens* begins with a single consonant. So it is "from Troy", not the adjective. The scanner has it right.
- **358 *lēvīs***: right. *tūm lē \| vīs*: *-vis* is long by position before *c*, so the first foot is a spondee only if *lē-* is long. The word is *lēvis*, "smooth". The scanner has it right.
- **349 *tenuis***: three syllables (see the change above). Refused as a consonantal-u case.
- **412–413 Hesiod**: the saying from *Works and Days* ("praise a small ship, but put your cargo in a big one") is stated accurately. Virgil reverses the pattern (praise the large, work the small), so "turns round" is right. The note gives no line number, and none is added. (It is line 643, from memory, but it was not verified, so it stays out.)
- **Lucretius at 325–327**: "father Aether" raining into the lap of "mother Earth" is accurate (Lucr. 1.250–251, *pater aether / in gremium matris terrai*). The note names no line, which is right as it stands.

## Refused or kept findings (checked, no change)

- **340 `l` "when first the light the beasts drank in"**: *primae* taken predicatively ("were the first to drink") is legitimate Latin usage, like *primus… fodito* at 408. `i` gives the attributive sense. Kept.
- **325 `l` "of his wife"**: *coniunx* is relational ("spouse" of someone), so "his" is not an addition in the way "its late leaves" was. Kept.
- **338 `l` "its head", 349 `l` "their spirits"**: kept for English idiom (*caput extulit*, *animos tollent*).
- **342 `l` "were let loose"** for *inmissae*: kept in `l` as the literal sense. Only `i` was moved off the familiar wording.
- **365 *temptanda***: feminine with the vine understood. A fair reading. Kept.
- **392 *deus*** as the swinging image, and **400 *versis bidentibus*** as "probably the back of the blade": both are hedged. Kept.
- **341 *terrea*/*ferrea***: the note gives both. Kept.
- **398 *satis est***: the note says no elision, and the scanner reads *să-tĭ \| s‿ēst* (no prodelision). Consistent. Kept.
- **420 *ulla est***: the note says prodelision; the scanner's notation elides the *-a*. The syllables are the same. Kept.
- **384 *utres***: *ŭter* has a short u, long here by position (*tr*) in the sixth foot. The scanner is right and nothing is said in the note. Kept.
- **Construction labels, all right**:
  - the jussive *persuadeat* with the dative;
  - the ablatives absolute (*Borea spirante*, *semine iacto*, *Seminibus positis*);
  - *invisa* + dative;
  - *contingit equis*;
  - *utile* + datives;
  - the contrary-to-fact imperfect subjunctives (343–345);
  - *inter* postponed, and then adverbial at 349;
  - *labentur* future deponent;
  - *sata* the participle of *sero*;
  - *qui… urgerent* (characteristic);
  - *hoc… munimen*;
  - *hiulca* proleptic and *sitī* ablative;
  - *superest* + infinitives;
  - *saepius* comparative;
  - *quarum… viribus*;
  - *adsuescant* relative of purpose;
  - *parcendum* impersonal + dative;
  - the tmesis *interque legendae*;
  - *amplexae* deponent participle;
  - *exierint* future perfect;
  - the gerundives of obligation;
  - *frons, frondis*;
  - *inprudens laborum*;
  - *cui* connecting relative with *inludunt*;
  - *super* preposition;
  - *nec tantum… quantum*;
  - *nocuere* = *nocuerunt*;
  - *saluere* from *salio*;
  - *circum* postponed;
  - *Nec non*;
  - *Troiā* ablative;
  - *pinus* feminine;
  - *quocumque… egit* perfect;
  - *cui… exhausti satis est* partitive;
  - *quot annis*;
  - *aeternum* adverb;
  - *actus* from *ago*;
  - *putando* gerund;
  - the six *-to* imperatives (408–413), and *nutritor* the future imperative of deponent *nutrior*;
  - *ingruit* + dative;
  - *caeditur* agreeing with the nearer subject;
  - *metuendus… uvis* dative;
  - *Contra* adverb;
  - *cum* conjunction (423) and preposition (424);
  - *Hoc* ablative.
- **"Split across the line" claims**, all checked against the line numbers and all right: 326/327 *omnis… fetus*, 338/339 *magnus… orbis*, 340/341 *virum… progenies*, 349/350 *tenuis… halitus*, 356/357 *ipsa… vineta*, 369/370 *dura… imperia*, 378/379 *duri… dentis*, 398/399 and 400/401 *omne*, 413/414 *rusci… vimina*. The "split by" claims inside one line are right too (316, 347, 392, 397, 424, 425).
- **Elisions**: every note's list was checked against the hand scansion. Every list is right except 413–415 (fixed). The units that say "No elision" (315, 325, 328, 330, 332, 338, 362, 390, 410) have none.
- **Remembered English**, checked for every unit; rephrased where listed above. Kept as drafted:
  - 325–327, "into the lap of his rejoicing wife… mighty… mighty", is the literal sense;
  - 332–335, "pushes out its buds and opens all its leaves", is literal;
  - 380, "merry over their cups", is ordinary English, not a particular version's;
  - 393–396, "roast the rich entrails on spits of hazel-wood", is literal;
  - 412–413 is distinct from "praise a large estate, farm a small";
  - 401–402 and 416–425 are distinct from the familiar versions.

## Scansion (all 111 lines hand-scanned)

I added 5 entries to `scan-fixes.json`, in the existing format: one string per word, an elided syllable unmarked, and a hypermetric syllable unmarked after the `×`, as at G1.295 and G2.69.

The scanner was wrong on 3 lines:
- 1 flagged (344, UNRESOLVED);
- 2 unflagged (336, 396).

2 carrier entries are needed (343, 345), because 343–345 is one unit and a unit with an unresolved line receives no `sc` at all. 336 shares its unit with 337–338 and 396 with 393–395. The scanner fits those lines, so the fixes overwrite in place and no carriers are needed.

I reproduced the build's scansion step in `/tmp/claude-0/-home-user-Lectorium/bcca4e74-df77-5104-be25-0e8a48b3c0d1/scratchpad/scancheck019.py`. It runs `scan_latin.scan_story` on the units, applies `scan-fixes.json` with the build's own word check, and applies the validator's hexameter check. Results:
- all 5 entries pass the word check and apply;
- no UNRESOLVED, MISMATCH or COSTLY line remains;
- all 111 lines pass, with no empty tokens.

`build_virgil.py` itself was not run.

| key | flagged? | reading |
|---|---|---|
| G2.336 | no | *prīmā* is ablative with *origine*, and *crescentĭs* has a short *-is* before *ŏrīgine*: nōn ă-lĭ \| ōs prī \| mā crēs \| cēn-tĭ-s ŏ \| rī-gĭ-nĕ \| mun-di (15, D S S D D S). The scanner had *prĭmă* and a long *-tīs ō-* (D D S S D S). The drafter did not list this line |
| G2.343 | — | Carrier; the scanner's fit is right (14) |
| G2.344 | UNRESOLVED | Hypermetric: sī nōn \| tan-tă quĭ \| ēs ī \| rēt frī \| gus-quĕ că \| lō-rem(que), with *-que* elided into *inter* and left unmarked after `×`. Drafter's reading confirmed |
| G2.345 | — | Carrier; the scanner's fit is right: in-tĕr ĕt \| ex-cĭ-pĕ \| rēt cae \| l(i) in-dul \| gen-tĭ-ă \| ter-ras (15) |
| G2.396 | no | *pinguia* has three syllables, pin-gwĭ-ă: pīn-gwĭ-ă \| qu(e) īn vĕ-rĭ \| būs tor \| rē-bĭ-mŭs \| ex-tă cŏ \| lur-nis (16, D D S D D S). The scanner read *pingu-iā* as two long syllables (15). Drafter's reading confirmed |

Confirmed correct by hand (no entry):
- 315 *persuādeat* (u consonantal);
- 316 *Bŏrĕā*;
- 320 *vēnit* (see the change above);
- 322 *nondum hiemem*;
- 326 *coniugis*;
- 337 *aliumve habuisse*;
- 339 *Euri*;
- 341 *tēr-rĕ-ă*;
- 347 *pingui et*, *multā*;
- 349 *tĕnŭīs-que* (three syllables);
- 353 *ubi hiulca*;
- 358 *lēvīs*;
- 361 *adsuescant*;
- 365 *ipsa acie*;
- 373 and 398 *cui*, one syllable;
- 374 *ūri*, *căprĕae*;
- 376 *cānā… pruīnā*;
- 383 *Thēsīdae*;
- 384 *saluēre*;
- 385 *Troiā*;
- 398 *satis est*;
- 401 *agricolis* (ā by position before *gr*, as at 2.459);
- 403 *iam olim*;
- 405 *tum acer*, *venientem extendit*;
- 414 *fluviālis*;
- 415 *incultique exercet*;
- 420 *ulla est*;
- 423 *satis*;
- 425 *nūtrītŏr ŏlīvam*.

There is no hiatus, and no line other than 344 is hypermetric.

## For QUESTIONS.md (for the run; the reviewer may not edit it)

- **G. 2.383 *thesidae***, lower case, treated as a misprint for *Thesidae* under rule 5b (the precedent is the Aeneid's *silvius*, aeneid-047). `t` is as printed, because the build matches the source character for character. `l`/`i` read *Thesidae*, and the 380 note opens with the print's reading. This work has no emend list, so record the correction here.
- **Decided in review, for the owner to overrule**:
  - 320 *vēnit* read as perfect, on the metre;
  - 349 *tenuis* as three syllables, where both readings scan;
  - 423 *satis* hedged (dative of *sata* or the adverb).
- **`draft.py` is stale** against the reviewed `units.json`. Do not re-run `make_units.py` for this part.
- **Watch list for drafters**:
  - a verb's tense where the metre decides it (*vēnit*);
  - a note's elision list on the last line of a unit (415);
  - an `i` that keeps a phrase from the drafter's own avoided list (330, 338, 343).
