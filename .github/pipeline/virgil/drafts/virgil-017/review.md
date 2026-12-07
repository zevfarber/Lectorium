# virgil-017 (G. II.109–225): adversarial review, 2026-12-07

I made two full passes over all 50 units and `about`. Each pass checked:
- every grammatical label, quantity, elision, attribution, citation, identification and realia claim in `n` and `about`;
- `t`→`l` word by word (Latin order, nothing added that the Latin lacks), and `l`↔`i`↔`n` on the construction;
- remembered English in `i`, above all at 2.136–139, 149–150, 155–157, 167–176 (173 *Salve, magna parens*) and the drafter's new house renderings;
- speech marks, paragraphs and the print.

All 117 lines were also scanned by hand against the scanner's output.

No modern translation was opened, and nothing was searched for on the web. Checks for remembered English were made against memory only.

I edited `units.json` by script (`/tmp/claude-0/-home-user-Lectorium/cde407ff-f1fa-52e8-a31f-fdf9895f5e6b/scratchpad/edit017.py`, then `edit017b.py` for the second pass). The scripts load the JSON, change `l`/`i`/`n`/`about` by exact replacement (each old string asserted to occur once) and write with `virgil_lib.jdump`. Nothing was retyped. The scripts asserted that:
- every unit's `t`, `ln`, `p` and `v` are unchanged, and so are `title`/`titleEn`/`part`;
- every `l` has as many line breaks as its `t`, and no `i` has a line break;
- every note is at most 140 words (the longest is now 131);
- no `sc` exists.

21 of 50 units changed, and `about` changed too (33 replacements). There are no speech marks in `t` or `i`: the addresses to Clitumnus (146), to the lakes (159–160), to Caesar (170) and to Italy (173–176) are the poet's own voice. `p` is right at 109, 136 and 177, and on nothing else.

**`draft.py` predates this review** and was not updated. `make_units.py` must not be re-run, because it would overwrite these edits. `units.json` is the source of record for this part.

I reproduced the build's scansion step in a scratch script (`/tmp/claude-0/-home-user-Lectorium/cde407ff-f1fa-52e8-a31f-fdf9895f5e6b/scratchpad/scan017check.py`). It:
- runs `scan_latin.scan_story` on the units;
- applies `scan-fixes.json` with the build's own word check (the same `strip` and comparison as `build_virgil.py`);
- applies the validator's check (six feet, 12–17 syllables, one `×`, dactyl or spondee in each foot).

Results:
- all 11 new entries pass the word check and apply;
- all 117 lines pass;
- no UNRESOLVED, MISMATCH or COSTLY line is left in the report.

`build_virgil.py` has no dry-run mode, so the build itself was not run (it also needs a `gloss.json`, which this draft does not have yet).

## Print issues (checked; `t` kept as printed)

- **135–136 *anhelis. / sed neque***: lower-case after a full stop. This is Greenough's habit (as at 2.9–10), not a misprint, and the 136 note says so. Right.
- **149 *aestas*** (no mark at the line-end) and **160 *marino*** (no question mark): possible missing punctuation under rule 5, but the run cannot confirm Greenough's page. Neither is added to the source, as at G. 1.105–106, 1.144, 1.172 and 1.409. `l`/`i` supply the mark, and each note says so. Right. **158 *infra*** and **218 *remittit***: also no mark, but the sense runs on, so nothing needs saying. Agreed.
- **174 *et artem***: most texts have *artis*. *artem* makes grammatical sense (a second object of *ingredior*), so it is a doubtful reading, not a clear misprint. Rule 5b says to keep the print and say so. The note does this ("many texts read 'artis'… with much the same sense"). Kept.
- **Genuine misprints (README rule 5b): none.** I checked every form in 109–225 against the standard text as I know it. Greenough's spellings are kept, and noted where the sense needs it:
  - *inmanis*, *inplevere*, *inmensos*, *inmittitur*, *inbellem*, *inpulso*;
  - *humor*, *volt*, *maxume*, *adluit*, *adsurgens*, *adsiduum*, *adsuetum*;
  - *Vesevo*, *liquuntur*, *arbos*;
  - the -is accusatives.

## Changes to units.json

| ln | field | before → after | severity |
|---|---|---|---|
| 110 | n | "the wild mountain ash" (in English "mountain ash" means the rowan, a different tree from *ornus*, the manna-ash) → "a wild ash of the mountains" | minor |
| 114 | l | "by its farthest tamed cultivators" (no possessive in the Latin) → "by the farthest" | minor |
| 122 | l | "by their shot" (no possessive; *iactu*) → "by shot" | minor |
| 122 | n | "'sinus' nominative in apposition to 'India'" (stated as certain; *sinus* could also be an accusative plural in apposition to *lucos*) → "probably nominative" | minor |
| 146 | l, i, n | "the flocks" / "the white flocks" / "'white flocks'" (*greges* here are the Clitumnus's white cattle, as the note's own gloss says; "white flocks" was also on the drafter's avoided list) → "the herds" / "the white herds" / "'white herds', of cattle". Row updated | minor |
| 155 | l | "and rivers ancient beneath gliding walls." (reads as "ancient rivers" and "gliding walls"; *antiquos* goes with *muros* and *labentia* with *flumina*) → "and rivers, ancient, beneath, gliding, walls." (the house comma style). Row updated | minor |
| 158 | n | "with a long final i (from '-ie')" (the derivation of the -ī vocative from -ie is not established; cut) → "with a long final i" | minor |
| 160 | n | "harbour works … of the late 30s BC: Agrippa walled the Lucrine Lake off from the sea and cut a channel through to Lake Avernus" ("late 30s BC" is vague, and "walled off" leaves out the openings that let the sea into the harbour, which 161–164 describe) → "built by Agrippa in 37 BC: he raised the barrier between the Lucrine Lake and the sea, cut openings in it for ships, and joined the Lucrine to Lake Avernus by a channel" | minor |
| 173 | n | "'Salve' — 'hail', the greeting given to a god." (*salve* is an ordinary greeting, not a word kept for gods) → "a greeting, here in the solemn style of a hymn." | minor |
| 188 | l | "also fern … feeds" (*et* joins *editus* and *pascit*; "also" misleads) → "and fern … feeds" | minor |
| 197 | l | "on its grassy river" (no possessive) → "on the grassy river" | minor |
| 203 | l | "under the pressed rich share, land" (reads as "rich share"; *pinguis* goes with *terra*) → "and, pressed, rich, under the share, land" | minor |
| 207 | l | "through many idle years" (**wrong agreement**: *ignava* is neuter plural with *nemora*, not with *annos*; the note and `i` have it right) → "many, idle, through years" | minor |
| about | — | "balsam and the evergreen acacia" (the identification is unhedged here, though the note hedges it) → "the evergreen acanthus (probably an acacia)". "the citron of Media" → "the 'lucky apple' of Media, probably the citron". "the most famous passage of the book" (contestable: 2.458–540 is at least as famous) → "one of the most famous passages of the poem" | minor |
| 126 | l | "of the blessed apple" (did not match the note's and `i`'s "lucky") → "of the lucky apple" | style |
| 127 | n | added "'miscuerunt' has a short e here (-ĕrunt), as the metre shows" (the line scans only with *miscuĕrunt*) | style |
| 155 | n | "'subter' standing between the adjective and the noun" (*labentia* stands between them as well) → "'subter labentia' standing between" | style |
| 155 | i | "all the towns piled up by hand on sheer crags" (close to a familiar version) → "all the towns that hands have stacked up on sheer rock". Row updated | style |
| 173 | i | "I greet you, land of Saturn, great mother of crops, great mother of men!" (apart from "Hail", this is the familiar version word for word and in its order) → "I salute you, Saturn's country, great mother of the harvest, great mother of men!" Row updated | style |
| 174 | i | "and I sing the song of Hesiod's Ascra through the towns of Rome." (close to the familiar "sing Ascra's song through Roman towns") → "and through the towns of Rome I sing as Hesiod sang at Ascra." Also "for you" → "For you", because 173's `i` now ends with "!". Row updated | style |
| 120 | i | "Why tell of the woods of the Ethiopians, white with soft wool, or of how the Seres comb fine fleeces off the leaves;" (follows a familiar version clause by clause) → "What need to tell of the Ethiopians' forests, whitened with soft wool, or of the Seres, who strip fine fleeces from the foliage with combs;" Row updated | style |
| 179 | l | "in scrubby gravel fields" (reads as "gravel fields"; *calculus* is the subject) → "in scrubby, gravel, fields" | style |
| 197 | i | "a plain like the one that luckless Mantua lost" (close to the familiar "such plains as hapless Mantua lost") → "a plain such as Mantua, to her misfortune, lost". Added to the review table in new-renderings.md | style |
| 210 | n | "at the pause in the third foot" (there is no pause after *enituit*; it is the caesura) → "at the caesura in the third foot" | style |
| 212 | l | "of hilly gravel country / … cassias" (reads as "gravel country"; and "cassias" against the note's and `i`'s *casia*, which the note says is not the spice) → "of hilly, gravel, country / … casias" | style |
| 221 | i | "and that land, as you work it, you will find both kind to cattle" (close to the familiar "as you till it, you will find kind to the flock") → "and that land, you will learn by working it, is easy on cattle". Row updated | style |
| 224 | l | "and to empty Clanius not kind Acerrae." (reads as "empty Clanius") → "and to empty, Clanius, not kind, Acerrae." | style |
| 224 | i | "Such is the land that rich Capua ploughs, and the coast that lies close under the ridge of Vesuvius, and the Clanius, no friend to deserted Acerrae." (close to the familiar "Such is the soil that rich Capua tills … unkind to deserted Acerrae") → "Land of this kind is what wealthy Capua ploughs, and the shore that neighbours the ridge of Vesuvius, and the Clanius, so unkind to emptied Acerrae." Added to the review table | style |

Counts: **0 major, 14 minor, 14 style** (33 single replacements in 21 units and `about`). The 146 change touches three fields, and `about` takes three replacements. **11 entries** were added to `scan-fixes.json` (below).

In `new-renderings.md`:
- the rows for 2.120–121, 2.146–148, 2.155–157, 2.173–174, 2.174–176 and 2.221–223 were updated;
- each updated row's avoided list now carries the drafted wording;
- a "Reworded in review" table was added, with the reason for each change.

## Refused or kept findings (checked, no change)

- **116 `l` "to the Sabaeans alone belongs the incense bough"**: the Latin order is *solis est turea virga Sabaeis*, so `l` moves *Sabaeis* forward. Every order-keeping version I tried ("to alone is the incense bough the Sabaeans") does not read as English. Coherence wins ties. Kept.
- **136 `l` "the land of the Medes"** (*Medorum… terra* frames the line): the split is shown in the note's lemma, and the reordering keeps `l` readable. Kept.
- **143 `l` "have filled them; hold them"**: the pronouns supply the object the note says is understood (*haec loca*). This follows the 016 ruling at 55. Kept.
- **182 `l` "the wild olive, the same"**: *eodem* goes with *tractu*. The comma style cannot separate it, and the note glosses *tractu… eodem* together. Kept.
- **Identifications, each hedged where uncertain, kept**:
  - acanthus as probably the Egyptian acacia;
  - *felix malum* as "generally taken to be the citron" (Theophrastus's Median apple);
  - Panchaia as "fabled";
  - casia as "perhaps a kind of daphne";
  - Acerrae "said to have been" emptied by the Clanius's floods.
- **Sure identifications, kept**: *ornus* (manna-ash), alder, yew, myrtle, ebony, the Seres and silk, the Geloni as Scythians, Saba in south-west Arabia, *chelydrus*, tufa, *ros* = rosemary.
- **History, checked and right**:
  - the Decii, father and son, devoted themselves in 340 (Veseris) and 295 BC (Sentinum);
  - Marius and the Cimbri and Teutones; Camillus and the Gauls; the two Africani;
  - Octavian settling the East after Actium (31 BC);
  - the Mantuan land confiscations after Philippi, and the link to Eclogues 1 and 9;
  - Portus Iulius (now dated, 37 BC);
  - white victims at the triumph sacrificed on the Capitol;
  - Jason's fire-breathing bulls and dragon's teeth at Colchis;
  - Saturn hiding in Latium;
  - Ascra and Hesiod's *Works and Days*;
  - Massicus between Latium and Campania; the Clitumnus in Umbria and its whitening water;
  - Larius = Como, Benacus = Garda; the Upper and Lower Seas;
  - Capua, Vesevus, the Clanius.
- **Construction labels, all right**:
  - deliberative subjunctives *referam*, *memorem*;
  - *quo* ablative of comparison (127);
  - *laurus erat* the vivid imperfect indicative (133);
  - *faciem* accusative of respect;
  - *ad prima* (Servius's *adprime*);
  - *silvae ditissima* genitive of plenty;
  - *certent* potential subjunctive with dative of the rival;
  - *satis* participle of *sero*;
  - *Indicio est* predicate dative;
  - *quos… lucos* and *quique… campus* with the antecedent drawn in;
  - *pateris et auro* as hendiadys;
  - *petito* future imperative;
  - *cui* dative of possession (204);
  - *experiere* = *experieris*;
  - *deerunt* by synizesis;
  - *ut… depectant* (3rd conjugation, so subjunctive).
- **Elisions**: I checked each note's list against the hand scansion of every line, and every list is right. The units that say "No elision" (110, 125, 126, 140, 146, 151, 167, 173, 174, 190, 192, 200, 201, 212) have none. 143 is right to say "No elision" and to explain the hiatus.
- **Remembered English**, checked for every unit. Rephrased where listed above. Kept as drafted:
  - 109, 110–118, 122–136;
  - 136–139: distinct from "richest in forests… fair Ganges… vie with the glories of Italy";
  - 140–145;
  - 149–150: distinct from "eternal spring, and summer in months not her own";
  - 151–154, 158–172, 177–196, 200–220.
  - The names, "great mother of … men" and "twice… twice" are literal and unavoidable.
- **`l` pronouns and English order** elsewhere (118 "fragrant wood", 160 "where the Julian…"): acceptable fall-backs to sense. Kept.
- **Advisory: none, agreed.**

## Scansion (all 117 lines hand-scanned)

I added entries to `scan-fixes.json`, each with its reason ("why"). The format is the existing one: one string per word, an elided syllable unmarked, a hiatus vowel marked. A carrier line has the scanner's own reading, as G1.396 does.

**11 added.** The scanner was wrong on 8 lines: 3 flagged (115 COSTLY, 121 and 180 UNRESOLVED) and 5 unflagged. Three more entries are carriers that the build needs.

| key | flagged? | error |
|---|---|---|
| G2.115 | yes (COSTLY 2.1) | *Ēōās* has three syllables and *-quĕ* is short: Ē-ō \| ās-quĕ dŏ \| mōs Ă-ră \| būm pic \| tōs-quĕ Gĕ \| lō-nos (15). The scanner ran Eo- into one syllable. Drafter's reading confirmed |
| G2.120 | — | Carrier. The scanner's reading is right, but 121 is unresolved and shares the unit, so the whole unit gets no `sc` |
| G2.121 | yes (UNRESOLVED) | *tenuia* is ten-vĭ-ă, with a consonantal u (as G1.397); *ut* is long by position: vel-lĕ-ră \| qu(e) ut fŏ-lĭ \| īs dē \| pec-tant \| ten-vĭ-ă \| Sē-res (15). Drafter's reading confirmed |
| G2.123 | no | *aera* is the Greek accusative ā-ĕ-ră, not a diphthong: … or-bĭs ŭ \| b(i) ā-ĕ-ră \| vin-cĕ-rĕ \| sum-mum (16). The scanner made a spondee *aē-rā*. Drafter's reading confirmed |
| G2.139 | no | *Panchāĭă* has four syllables, with a short final a: … rīs Pan \| chā-ĭ-ă \| pin-guĭs hă \| rē-nis (16). The scanner's two-syllable *cha-ia* needs a long nominative -a. Drafter's reading confirmed |
| G2.144 | no | Hiatus *oleae armentaque*, with the diphthong long in the arsis of the fourth foot: … nent ŏ-lĕ \| ae ar \| men-tă-quĕ \| lae-ta (15). The scanner had the right feet, but its notation split *ae* into a long a and an elided e. Drafter's reading confirmed |
| G2.158 | no | Right count, wrong quantities. *sŭprā* (long by position, and a long final a), *mĕmŏrem*: An mă-rĕ \| quod sū \| prā mĕ-mŏ \| rem quod \| qu(e) ad-lŭ-ĭt \| in-fra (15). Drafter's reading confirmed |
| G2.168 | no | *adsuetum* is ad-suē-tum, with a consonantal u and a long e (as E5.56): ad-suē \| tum-quĕ mă \| lō Lĭ-gŭ \| rem Vols \| cōs-quĕ vĕ \| rū-tos (15). The scanner gave it four syllables with a short ē. Drafter's reading confirmed |
| G2.179 | — | Carrier for 180, which shares the unit |
| G2.180 | yes (UNRESOLVED) | *tenuis* is ten-vĭs, with a consonantal u; *ubi* and *argilla* are elided: ten-vĭ-s ŭ \| b(i) ar-gil \| l(a) et dū \| mō-sīs \| cal-cŭ-lŭs \| ar-vis (14). Drafter's reading confirmed |
| G2.181 | — | Carrier for 180, which shares the unit |

Summary:
- The drafter's list (115, 121, 123, 139, 144, 158, 168, 180) is complete, and every reading in it is right.
- **The drafter missed the carrier entries.** Without 120, 179 and 181, the units 120–121 and 179–181 would reach the validator without `sc` on five lines, and the build's output would fail validation.

Confirmed correct by hand (no entry), including the drafter's "thought right" list:
- **211** *ēnĭtŭīt*: the final -it is lengthened in the arsis at the third-foot caesura. This is the only such lengthening in the part, and the note says so.
- **129** *miscuĕrunt*: the short e (systole) is the only possible scansion. The scanner has it (cost 0.3), and a note was added.
- Also right:
  - 113 *aquilōnem*;
  - 117 *Săbaeīs*;
  - 120 *Aethĭŏpum*, *cānentia*;
  - 127 *mālī*;
  - 128 *quandō*;
  - 138 *Ītaliae*;
  - 146 *Clītumne*;
  - 152 *aconīta*;
  - 159 *Lārī*;
  - 163 *Iūlia*, with a consonantal I;
  - 170 *Scīpĭădās*;
  - 177 *cuique*, two syllables;
  - 182 *Indici(o) est*;
  - 187 *līquuntur*;
  - 197 *pĕtĭtō*;
  - 200 *deerunt*, by synizesis;
  - 203 *Nigra*, long by position;
  - 204 *hoc*, long (*hocc*);
  - 212 *ieiuna*, three syllables;
  - 221 *tibī*;
  - 222 *experiēre*;
  - 224 *Căpua*, *Vĕsēvo*;
  - 225 *Clănius*, *Ăcerris*.
- Line-final vowels before a vowel at the head of the next line (149–150, 158–159, 210–211) do not elide in the scanner's line-by-line reading, and none is hypermetric.
- No other hiatus. No hypermetric line.

## For QUESTIONS.md

- **`draft.py` is stale** against the reviewed `units.json`. Do not re-run `make_units.py` for this part without first carrying these edits into `draft.py`.
- **Decided in review, for the owner to overrule if he wishes**:
  - 144 *oleae armentaque* is a hiatus;
  - 211 *enituit* is lengthened at the caesura;
  - 174 *artem* is kept as printed (most texts read *artis*), as a doubtful reading under rule 5b, with a note.
- **Possible missing punctuation** that the run cannot confirm on Greenough's page: 149 *aestas* (most texts have a colon) and 160 *marino* (most texts have *marino?*). Neither is added to the source. If the owner confirms 160, 159–160 could become their own unit.
- **Scanner and build watch list, added**:
  - consonantal u in *tenuis*/*tenuia* (121, 180) and in *adsuetus* (168);
  - Greek *aera* read as a diphthong (123);
  - *Panchaia* (139);
  - an unflagged notation fault on hiatus *oleae* (144).
  - The drafter's list did not include the carrier lines that an UNRESOLVED line forces on its unit (120, 179, 181). Future drafters should list them.
