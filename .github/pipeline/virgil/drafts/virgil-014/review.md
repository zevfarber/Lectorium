# virgil-014 (G. I.311–423) — adversarial review, 2026-12-07

Two full passes over all 42 units and `about`: grammar, quantity, elision, attribution, citation and realia claims in `n`;
`t`→`l` word by word; `l`↔`i`↔`n` on the construction; remembered English in `i`; the drafter's new house renderings. All 113
lines were also scanned by hand against the scanner's output. Edits were made by script: load the JSON, change `about`/`l`/`i`/`n`
by exact replacement (each old string asserted to occur once), write with `virgil_lib.jdump`. Nothing was retyped. The script
asserted that every unit's `t`, `ln`, `p` and `v` are unchanged, that `title`/`titleEn`/`part` are unchanged, that every `l` has as
many line breaks as its `t`, that no `i` has a line break, that every note is at most 140 words (the longest is now 125), and that
no `sc` exists. 18 of 42 units changed, and `about`. No speech marks in `t` or `i` (Georgics TEI; no speech in this part). Three
sections (311, 351, 393); `p` is right on all three.

**`draft.py` predates this review** and was not updated. `make_units.py` must not be re-run, because it would overwrite these
edits. `units.json` is the source of record for this part.

The build's tiling and sha checks were reproduced: the units join to the source exactly. The build's scansion step was reproduced
in a scratch script: the scanner on the units, `scan-fixes.json` applied with the build's word check, then the validator's six-feet /
12–17 syllables / foot-pattern check. All 8 new entries apply, the scanner report is empty after them, and all 113 lines pass.
`build_virgil.py` has no dry-run mode, so the build was not run.

## Print issues (checked; `t` kept as printed)

- **313 *viris.* and 315 *turgent.***: full stops where the sense is a question hanging on *Quid… dicam* (311), with lower-case
  *vel* after the first. `l` and `i` end both units with "?", and the 311 and 313 notes say Greenough prints full stops. Right.
- **409 *pinnis*** has no punctuation in the archived text (checked in the TEI, `phi0690.phi002`, line 409), though 410 opens with
  capital *Tum*. The unit runs 408–411 to the comma after *ingeminant*; `l` supplies the stop after "wings", `i` puts a full stop
  there, and the note says Greenough prints none. Right. See "For QUESTIONS.md" on rule 5.

## Changes to units.json

| ln | field | before → after | severity |
|---|---|---|---|
| about | about | "This part finishes the first book's teaching on weather" (**false**: the signs from moon and sun follow at 424, as the 422 note itself says) → "carries on" | minor |
| about | about | "he has seen … tear the crop out by the roots, and a cloudburst come down" (*vidi* governs only 318; 322 is a separate *Saepe etiam… venit*) → "…by the roots; often, too, a cloudburst comes down" | minor |
| 311 | l | "Why the storms of autumn" (the note glosses *tempestates* "spells of weather, not only storms", and `i` has "weather") → "Why the weathers of autumn". House-rendering row updated | minor |
| 316 | n | elision list omitted *Saepe ego* (316) → added | minor |
| 320 | n | "the imperfect subjunctive runs on from 'eruerent' (some take it as a past potential, 'would carry off')" (*ita… ferret* is a main clause, not part of the *quae* clause; the "alternative" gave the same English) → "a new main clause, its imperfect subjunctive a past potential, in step with 'eruerent' before it" | minor |
| 322 | n | "'altum' is the high sea" (asserted) → "most likely the high sea … it could also mean 'from on high'" | minor |
| 338 | n | only *atque annua* given as the elision; *casum hiemis* (340) missing → "Elisions: 'atque annua', 'casum hiemis'" | minor |
| 415 | n | "some take it as ablative of comparison, 'greater than fate'" (unverifiable) → cut; added "'quia' has two short syllables here (quĭ-ă)" (supports fix G1.415) | minor |
| 316 | n | added "'late' (lātē, both vowels long)" (supports fix G1.319) | style |
| 316 | i | "Often, when a farmer was bringing the reaper into his yellow fields" (familiar shape) → "Often, just when a farmer was leading the reaper into fields gone yellow" | style |
| 331 | n | added "'deicit' has three syllables, dē-ĭ-cĭt, a dactyl" (supports fix G1.333) | style |
| 343 | n | added "'tibi' has its final i long here (tibī), at the beat of the second foot" (the scanner's correct, unusual reading) | style |
| 345 | i | "going with it in triumph" (close to a familiar "escort it in triumph") → "rejoicing as they walk beside it" | style |
| 347 | n | added "(mōtūs, accusative plural)" (supports fix G1.350) | style |
| 351 | l | "the Father has ordained" (the note calls *statuit* a historic perfect, `i` "laid down") → "the Father ordained" | style |
| 351 | n | added "the -que of 'aestusque' is long here, at the beat of the second foot" (352; the scanner is right) | style |
| 356 | i | "a dry crashing begins to be heard high in the mountains … the murmur of the woods grows thicker and thicker" (familiar) → "a dry, splintering noise starts to sound high up in the mountains, or the beaches, booming far and wide, are thrown into turmoil, and the woods' murmuring comes thicker and faster" | style |
| 370 | i | "all the countryside is awash with brimming ditches, and every sailor at sea is hauling in his dripping sails" (familiar) → "the ditches fill to the brim and the whole countryside swims, and every sailor out on the sea is taking in his wet sails" (as `l` "wet") | style |
| 383 | l | "you may see them exult" ("them" not in the Latin; the note has "you could see") → "you could see exult" | style |
| 390 | i | "have known that a storm was coming" (familiar) → "have been able to tell a storm was on its way" | style |
| 395 | i | "the Moon does not seem to rise in debt to her brother's rays" (close to the familiar "indebted to") → "the Moon does not seem, as she rises, to owe her light to her brother's rays" (as the note: "as if her light were only borrowed") | style |
| 408 | i | "on swift wings" (*raptim* is an adverb; `l` "swiftly cuts") → "she slices away swiftly through the thin air on her wings" | style |
| 411 | i | "they chatter together among the leaves" (familiar) → "they make a din with one another among the leaves" (as the note's "make a din") | style |

Counts: **0 major, 8 minor, 15 style** (23 changes) in `units.json`; **8 entries** added to `scan-fixes.json` (6 scanner errors and
2 carrier lines, below). The 311–313 `l` change is carried into its house-rendering row in new-renderings.md; the `i` rewordings are
recorded there in a new "Reworded in review" table with the avoided phrasings.

## Refused or kept findings (checked, no change)

- **Iliad 2.461** (383 note, Homer's "Asian meadow" by the Cayster): confirmed against the published `iliad-011.json` (Monro–Allen):
  the simile opens at 2.459, and 2.461 is Ἀσίῳ ἐν λειμῶνι Καϋστρίου ἀμφὶ ῥέεθρα. Kept as written. Also checked: Ovid, *Met.* 8
  (Nisus and Scylla), right; "the next part goes on to the signs given by the moon and the sun" (424 ff.), right; 409 = 406 less
  *quacumque*, plus *raptim*, right.
- **"Frames"/position and count claims**: *flagranti… telo* at the ends of 331 and 332; *magnae… Cereri* (338/339); *marinae… fulicae*
  (362/363); *tractus* held to the end of 367; *seros… cantus* either side of *exercet noctua*; *Nisus* last in its clause (408);
  "four infinitives" after *incipiunt* (357–359) and *videas* (385–387); "three indirect questions" (353–355). All true.
- **Construction labels**: 311 *vigilanda (sint)* gerundive with dative of agent; 316 *flavis… arvis* dative with the compound;
  319 *quae… eruerent* relative of result; 328 *maxuma* with *terra*, not *motu*; 330 *humilis* with *gentis*, not *corda*; 349
  *redimitus tempora* Greek accusative; 351 purpose clause before *statuit*; 355 *propius stabulis*; 374 gnomic perfects; 395 *stellis*
  dative of reference; 399 *Thetidi* dative with the participle; 415 *quia sit*, a rejected reason. All right. **333** *plangunt*
  taken intransitively, with the transitive reading given as an alternative: kept.
- **328 *corusca***, "its place at the line-end cannot decide": true (final anceps). Kept.
- **332 *Athon***: the metre needs a short *-on* (aut Ă-thŏn | aut Rhŏ-dŏ | pēn…), as the scanner reads; the note makes no quantity
  claim. Kept.
- **`l` word order**: 316 "into the yellow … fields" (preposition moved), 336 "where" for *quo*, 401 "and of the sun the setting" for
  *solis et occasum*, 419 "thickens which were loose just now" (the note explains *erant* put first). Coherence wins; kept.
- **Remembered English**: checked for every unit. Rephrased where listed above. Kept as drafted: the drafter's house renderings
  (new-renderings.md) and the units already reworded while drafting, and 320, 331, 333, 365–367, 368–369, 374–376, 379–382,
  383–387, 388–389, 393–394, 404–407, 410–411, 413–414, 417–419, 420–422, where the English is distinct or the closeness is only
  the literal sense (e.g. "the great rainbow has drunk", "long trails of flame").
- **Advisory: none, agreed.** No hypermetric line in this part: every line that ends in a vowel or -m before a vowel-initial line
  (322, 328, 331, 356, 362, 370, 383, 412 …) scans complete with its last syllable counted.

## Scansion (all 113 lines hand-scanned)

Entries added to `scan-fixes.json`, each with its reason ("why"). **8 added: 6 errors (2 flagged, 4 unflagged) and 2 carrier lines.**

| key | flagged? | error |
|---|---|---|
| G1.319 | no | *lātē* long-long, *sĕgĕtem* short-short: quae gră-vĭ \| dam lā \| tē sĕ-gĕ \| t(em) ab rā \| dī-cĭ-bŭs \| ī-mis. The scanner had *la*, *te* short and *se*, *ge* long (right count, wrong quantities) |
| G1.333 | no | *dē-ĭ-cĭt* three syllables, its -t not making position before *ingeminant*: dē-ĭ-cĭ \| t‿in-gĕ-mĭ \| nant aus \| tr(i) et den \| sis-sĭ-mŭs \| im-ber (15). The scanner ran *dei* into one syllable and made *cit* long (14) |
| G1.341 | yes (COSTLY 2.0) | Hiatus at the caesura, *agnī et*: Tum pin \| gues ag \| nī et \| tum mol \| lis-sĭ-mă \| vī-na (S S S S D S). The scanner elided *agni* and made *-si-ma* long. Drafter's reading confirmed |
| G1.350 | no | *mōtūs* long-long, *incompŏsĭtōs*: det mō \| tūs in \| com-pŏ-sĭ \| tōs et \| car-mĭ-nă \| dī-cat. The scanner had *mo*, *tus* short and *po*, *si* long (right count, wrong quantities) |
| G1.395 | carrier | Scanner's fit correct (nam nĕ-quĕ \| tum stel \| līs ă-cĭ \| ēs ob \| tun-să vĭ \| dē-tur); listed only because the unit 395–397 gets no `sc` when 397 is UNRESOLVED |
| G1.396 | carrier | Scanner's fit correct (nec frā \| trīs ră-dĭ \| īs ob \| nox-ĭ-ă \| sur-gĕ-rĕ \| Lū-na); same reason |
| G1.397 | yes (UNRESOLVED) | *tenuia* with consonantal u (ten-wi-a, as *genua*, Aen. 5.432): ten-vĭ-ă \| nec lā \| nae per \| cae-lum \| vel-lĕ-ră \| fer-rī (D S S S D S). Drafter's reading confirmed |
| G1.415 | no | *quĭă* two short syllables: haud ĕ-quĭ \| dem crē \| dō quĭ-ă \| sit dī \| vī-nĭ-tŭs \| il-lis (15). The scanner made *quia* one long syllable (14) |

Confirmed correct by hand (no entry), including the watch list: 371 *Eurique* (Eu- one long syllable, -que long before Z: S D D D D
S, the drafter's reading); 375 *āĕrĭae*, 404 *āĕre*; 386 *ob-iec-tare*, 400 *iactare*, 413 *iuvat*, 416 *maior* (consonantal i);
383 *qu(ae) Āsia*; 384 *Căys-trī*; 343 *tibī* (long final i at the beat); 352 *aestūsquē* (-que long at the beat before *pl-*); 317
*āgricola* (gr making position); 321 and 340 *hĭems*/*hĭĕmis*; 330 *fūgēre*; 332 *Athŏn*; 346 *sŏcĭī*; 399 *Thetid(i) alcyones*;
403 *nēquīquam*; 412 *nescĭŏ*. No other hiatus, and no hypermetric line, in this part.

## For QUESTIONS.md

- `draft.py` is stale against the reviewed `units.json`. Do not re-run `make_units.py` for this part without first carrying these
  edits into `draft.py`.
- **409, no stop after *pinnis***: the runbook's "Missing punctuation in the source" (README rule 5) would add the mark to
  `source/virgil-greenough.json` and re-pin the sha. This review was told to keep `t` as printed, so the source is unchanged and the
  English supplies the stop; the owner may prefer rule 5 (it would move the unit boundary to 409 and change `t`). 313 and 315 are
  not missing marks but Greenough's punctuation of a question as statements, and are better left alone.
- **Decided in review, for the owner to overrule if he wishes**: 333 *deicit* as three syllables (dē-ĭ-cĭt); 415 *quia* disyllabic.
- Scanner watch list, added: 4 of the 6 errors were unflagged; two were right counts with wrong quantities (319, 350), and two
  were false contractions (333 *deicit*, 415 *quia*) that the scanner fitted without cost.
