# virgil-018 (G. II.226–314): adversarial review, 2026-12-07

I made two full passes over all 39 units and `about`. Each pass checked:
- every grammatical label, quantity, elision, attribution, citation, identification and realia claim in `n` and `about`;
- `t`→`l` word by word (Latin order, nothing added that the Latin lacks), and `l`↔`i`↔`n` on the construction;
- remembered English in `i`, above all in the drafter's new house renderings (252–253, 256–258, 272, the vine rows as a legion 279–287, the aesculus 290–297, the prohibitions 298–301, the forest fire 303–314);
- speech marks, paragraphs and the print.

All 89 lines were also scanned by hand against the scanner's output.

No modern translation was opened, and nothing was searched for on the web. Checks for remembered English were made against memory only. The Aeneid citation (291–292 = Aen. IV.445–446) was checked against `../aeneid/source/aeneid-greenough.json`: the words *quantum vertice ad auras / aetherias, tantum radice in Tartara tendit* are identical there, of an oak (*quercum*, 4.441). Right.

I edited `units.json` by script (`/tmp/claude-0/-home-user-Lectorium/bd937434-c786-5079-aad9-343d45af9547/scratchpad/edit018.py`, then `edit018b.py` for the second pass). The scripts load the JSON, change `l`/`i`/`n`/`about` by exact replacement (each old string asserted to occur once) and write with `virgil_lib.jdump`. Nothing was retyped. The scripts asserted that:
- every unit's `t`, `ln`, `p` and `v` are unchanged, and so are `title`/`titleEn`/`part`;
- every `l` has as many line breaks as its `t`, and no `i` has a line break;
- every note is at most 140 words (the longest is now 139; the drafter's 279 and 298 notes were 152 and 151);
- no `sc` exists.

19 of 39 units changed, and `about` changed too (39 replacements). There are no speech marks in `t` or `i`: the wish at 252–253 is the poet's own voice, and there are no speeches. `p` is right at 226, 259, 288 and 298, and on nothing else.

**`draft.py` predates this review** and was not updated beyond a note appended to its header. `make_units.py` must not be re-run, because it would overwrite these edits. `units.json` is the source of record for this part.

I reproduced the build's scansion step in a scratch script (`/tmp/claude-0/-home-user-Lectorium/bd937434-c786-5079-aad9-343d45af9547/scratchpad/scan018check.py`). It:
- runs `scan_latin.scan_story` on the units;
- applies `scan-fixes.json` with the build's own word check (the same `strip` and comparison as `build_virgil.py`);
- applies the validator's check (six feet, 12–17 syllables, one `×`, dactyl or spondee in each foot).

Results:
- all 3 new entries pass the word check and apply;
- all 89 lines pass;
- no UNRESOLVED, MISMATCH or COSTLY line is in the report, before or after the fixes.

`build_virgil.py` has no dry-run mode, so the build itself was not run (it also needs a `gloss.json`, which this draft does not have yet).

## Print issues (decided; `t` kept as printed in every case)

- **259 *his* and 289 *ausim***: lower-case after a full stop. Greenough's habit, not misprints: the virgil-003 ruling (37 cases in the Eclogues), and in the Georgics the archive has the same at 1.489, 2.10, 2.110, 2.136, 2.503, 3.97, 3.416, 4.65, 4.82, 4.170, 4.203. Both notes say so. Agreed; kept.
- **299 capital *Neve***, mid-sentence after a comma. It is the only mid-sentence *Neve/Neu/Nec/Et/Aut/Sed* capital after a comma at a line head in the archived Georgics, so it is probably a slip (Greenough's or the transcription's). The Aeneid run treated such capitals as misprints under rule 5b (7.323 *Horrenda*, 8.498 *Signaque*), with `t` as printed because the build demands it and the note opening with the print's reading. I did the same here: the 298 note now **opens** "The print has a capital 'Neve' at the head of 299, mid-sentence, probably a slip for 'neve'; kept as printed." `l`/`i` read it as *neve*. The sense is the same either way. For QUESTIONS.
- **300–301 *plantas / tantus amor terrae—neu***: the dash closing the parenthesis has no opening dash after *plantas*. This is probably a dropped mark (rule 5), but the run cannot confirm Greenough's page, so nothing was added to the source (as at G. 1.105–106, 1.144, 2.149, 2.160). `l`/`i` supply the dash; the note says so (now shortened). Agreed. For QUESTIONS.
- **Genuine misprints (rule 5b): none.** Greenough's spellings, all kept: *humida*, *adclive*, *setius*, *inmota*, *conprendit*, and the -is accusatives (*cunctantis*, *montis*, *vitis*, *collis*, *cohortis*, *viris*, *fortis*, and now *silvestris* at 302).

## Changes to units.json

| ln | field | before → after | severity |
|---|---|---|---|
| 301 | n, l | "'oleae silvestris… truncos' — 'trunks of wild olive'" (*silvestris* taken as a genitive with *oleae*). **The metre rules this out**: *sē-mĭ-nă \| nē-v(e) ŏ-lĕ \| ae sīl \| vēs-trīs \| īn-sĕ-rĕ \| trun-cos* needs a long *-trīs* before the vowel of *insere*, and a genitive *-ĭs* there would be short. So *silvestrīs* is accusative plural with *truncos*. Note → "'wild trunks of olive', wild-olive stocks: 'silvestris' is accusative plural in -is with 'truncos', as the metre shows (a genitive with 'oleae' would end in a short -is)". `l` "of olive wild plant in trunks" → "of olive, wild, plant in, trunks". Row note added | major |
| about | — | "the last of them planting wild olive among the vines" (states the reading of *insere* as certain, though the 301 note rightly hedges it) → "setting wild olive among the vines (or, as some take it, grafting it)" | minor |
| 227 | l | "Whether loose it is or beyond the usual if dense, you will ask—" ("if dense" reads as a condition on *densa*; *si* goes with *requires*, and "whether" moves a word in front of *Rara*) → "Loose whether it is, or beyond the usual, if, dense, you will ask—" | minor |
| 248 | n | "indirect question, subject of 'discimus'" (**wrong**: the question is what we learn, so it is the object) → "object of 'discimus'" | minor |
| 252 | n | "'nimium… fertilis' — 'too fertile', split across the line" (both words are in 252) → "split by 'ne sit mihi'" | minor |
| 252 | i | "Ah, may no land of mine be too fertile" (*illa* is "that land", the wet land of 251, not every land) → "Ah, may the land I farm not be of that kind, too fertile for its own good". The second pass replaced the first-pass "too fertile by half", which is too casual. Row updated | minor |
| 256 | i | "only pitch-pines, or harmful yews, or now and then dark ivy, bring its traces to light." (pins *interdum* to the ivy alone. The note rightly makes it qualify all the signs, and "dark ivy … traces" was on the avoided list.) → "only pitch-pines and harmful yews, or dark ivy, now and then give away some trace of it." Row updated | minor |
| 259 | l | line 3 "upturned to the north wind to show the clods," / line 4 "before the thriving you bury…" (**drops the second *ante***, which opens 261; the note itself says "the second 'ante' repeats the first") → "earlier, upturned to the north wind to show the clods, / than the thriving you bury of the vine stock." | minor |
| 285 | n | "'animum… inanem' — 'the idle mind', split across the line" (both words are in 285) → "framing the line" | minor |
| 298 | n | "A new section: what to avoid. The print capitalises 'Neve'… kept as printed." → the note now opens with the print's reading (rule 5b, as the Aeneid's 7.323 and 8.498): "The print has a capital 'Neve' at the head of 299, mid-sentence, probably a slip for 'neve'; kept as printed. A new section…" | minor |
| about | — | "if it falls short the soil is loose, good for the vine" (*pecorique et vitibus*) → "good for flocks and vines" | style |
| 226 | l | "in what each way" → "in what, each, way" (house comma style; *quamque* is the object, not "each way") | style |
| 227 | n | "Lў-ae-us" (a Cyrillic letter in the note) → "Ly-ae-us, with a short y" (checked: Aen. 1.686 *laticemque Lyaeum* needs the short y) | style |
| 230 | l | "with your eyes", "with your feet" (no possessives in the Latin) → "with the eyes", "with the feet" | style |
| 246 | n | "i.e. the taste will plainly;" (unfinished) → "i.e. the taste will plainly show it;" | style |
| 262 | i | "the winds and the cold frosts see to that, and so does the strong digger who works over the acres" (close to a familiar "the winds and cold frosts see to this") → "that is the work of the winds and the chill frosts, and of the strong digger who turns over the acres". Added to the review table | style |
| 276 | l | "with its path cut, lane should square" (adds a possessive and reorders *secto via limite*) → "with cut, lane, boundary, should square" | style |
| 279 | l | "when, long, its cohorts" (no possessive) → "the cohorts". Row updated | style |
| 279 | i | "have not yet closed in grim battle" ("grim battle" was on the avoided list; `l` and the note have "bristling" for *horrida*) → "have not yet come together in the bristling clash of battle". Row updated | style |
| 279 | n | trimmed from 152 to 133 words: cut the glosses on *Ut*, *campo… aperto*, *fluctuat* and *necdum*, which `l` makes plain | style |
| 285 | i | "or the branches be able to spread out into open space" (close to the listed "nor can the boughs stretch out into free/open space") → "or the branches find empty room to stretch into". Row updated | style |
| 289 | i | "I would venture to trust a vine even to a shallow furrow." (close to a familiar "I would dare to entrust the vine even to a shallow furrow") → "A vine I would be bold enough to set even in a shallow furrow." Added to the review table | style |
| 296 | l | "far and wide its branches" (no possessive) → "far and wide, branches". Row updated | style |
| 298 | i | "Do not let your vineyards slope toward the setting sun;" (except for the word order, this is the listed "let not your vineyards slope towards the setting sun" word for word) → "See that your vineyards do not tilt toward the sun as it goes down;". Row updated | style |
| 298 | n | trimmed from 151 to 139 words: cut *tibi* and *plantas*, which `l` makes plain, and "(a poetic use)"; shortened the dash remark | style |
| 303 | n | "'conprendit' ('seizes', Greenough's spelling of 'comprehendit')" (it is the contracted verb *comprendo*, not just a spelling) → "the contracted 'comprendit' of 'comprehendo', spelled with n" | style |
| 306 | i | "and wraps the whole wood in flame," (the listed "wraps/enfolds the whole grove in flames" with two words changed) → "and engulfs the whole wood in fire,". Row updated | style |
| 312 | l, i, n | "cut back" in `l` and `i` against the note's "'caesae', 'cut down'" → "cut down" in both. Added to the note: "'non' denies both 'valent' and 'possunt'", since `l` "are they able" otherwise reads as positive. Row updated | style |

Counts: **1 major, 9 minor, 18 style** (39 single replacements in 19 units and `about`). Some changes touch more than one field: 301 changes `n` and `l`; 312 changes `l`, `i` and `n`; 279 and 298 each change three fields in separate entries.

In `new-renderings.md`:
- the rows for 2.252–253, 256–258, 279–283, 284–287, 296–297, 298–301, 306–309 and 312–314 were updated to the new `l`/`i`;
- each updated row's avoided list now carries the drafted wording where it was an echo;
- a "Reworded in review" table was added, with the reason for each change, including 262, 289 and 302, which have no row.

## Refused or kept findings (checked, no change)

- **233 *deerunt* reasoning in `draft.py`**: the drafter says de-e-runt is impossible "because the prefix dē- is long". That reason is wrong: a long vowel before a vowel is normally shortened, so *dĕ-ĕ-runt* is not ruled out by quantity, and the scanner's three-syllable reading does scan. The result is still right: Virgil contracts every form of *desum*, as at G. 2.200, where the line end forces it. The unit's note ("two syllables, dē-runt (synizesis)") is right and kept. The header now says this.
- **241 *spisso vimine* "ablative of material"**: it could equally be called description, and the sense is the same. Kept.
- **257 *taxi nocentes* "thought poisonous"**: yew is in fact poisonous; the hedge is harmless. Kept.
- **290 *penitus terrae* "locative or dative"**: a fair hedge (dative with *defigitur* is likelier). Kept.
- **289 *ausim* "= ausus sim"**: this is the school-grammar equation (Lewis & Short gives it). Kept.
- **296 *fortis*** (accusative, with nominative given as possible) and **297 *media ipsa*** (nominative, the elision hiding the quantity): both rightly hedged. Kept.
- **301 *insere*** as "set among" rather than "graft": hedged with "probably", and the fire story supports it. Kept; `about` now hedges it too.
- **312 `l` "are they able"**: Latin order puts *non* before *valent* only. No order-keeping `l` can carry the negative to *possunt* and still read as English, so the note now says it.
- **306 `l` "pitchy thick with murk"**: readable as it stands. Kept.
- **284 `i` "so let every part…"**: "so" supplies the correlative of *Ut* (279), which Virgil leaves out. This is normal English for a simile's point. Kept.
- **233 `i` "cattle"** for *pecori*: *pecus* is livestock in general. Kept.
- **Identifications and realia, checked and right or hedged**:
  - Lyaeus "usually explained as" the Loosener;
  - *picea* as "probably the pitch-pine or spruce";
  - the quincunx "usually taken to be" the pattern;
  - a legion's ten cohorts (true of Virgil's day);
  - *in unguem* "said to come from" the craftsman's nail test;
  - the aesculus, "perhaps the Italian oak; the exact tree is uncertain", and sacred to Jupiter as at 2.15–16;
  - the hazel "thought bad for vines";
  - *tantus amor terrae* "usually explained as";
  - *excidit* and *conprendit* each have the same form in the present and the perfect (true).
- **Construction labels, all right**:
  - *quamque* feminine accusative of *quisque*;
  - *rarissima quaeque*;
  - *densa magis Cereri*;
  - the instructional futures;
  - *iubebis… demitti*;
  - *Si deerunt* future of *desum*;
  - *aptius… uber* neuter;
  - *scrobibus… repletis* ablative absolute;
  - *calcentur* jussive;
  - *eluctabitur* deponent future;
  - *temptantum* -um genitive;
  - *iusto* ablative of comparison;
  - the wish subjunctives *ne sit… nec ostendat*;
  - *cui* one syllable, dative of possession;
  - *memento* with three infinitives;
  - *ante… quam* split;
  - *concīdere* from *caedo*;
  - *fūgit* perfect;
  - relative clauses of purpose (*ubi… paretur… quo… feratur*);
  - *quaeque… steterit*;
  - *metabere* = *metaberis*;
  - *densa* adverbial;
  - *ubere* of respect;
  - *indulge ordinibus* dative;
  - *arboribus positis* ablative absolute;
  - *quadret* jussive;
  - *cum… explicuit* perfect indicatives;
  - *sint… dimensa* passive sense of a deponent's participle;
  - *uti* = *ut*;
  - *vīrīs* of *vis*;
  - *quae sint fastigia* indirect question;
  - *ausim* potential;
  - *arbos*;
  - *quantum… tantum*;
  - *virum* genitive plural;
  - *durando* gerund;
  - *neve* + imperative;
  - *summā* ablative beside neuter plural *summa*;
  - *neu* one syllable;
  - *caelo* dative of direction;
  - *ruit* transitive;
  - *piceā* adjective;
  - *crassus* with the fire;
  - *caesae* feminine with *vites* understood;
  - *īmā… terra*;
  - *infelix* "unfruitful".
- **Elisions**: I checked each note's list against the hand scansion of every line, and every list is right. The units that say "No elision" (226, 227, 241, 246, 251, 252, 254, 273, 284, 288, 289, 310, 314) have none.
- **Remembered English**, checked for every unit. Rephrased where listed above. Kept as drafted:
  - 226–251, 254–255, 259, 265–276, 288, 290–297, 301–303, 310–314;
  - 272: "That is how much it matters what one grows used to while young" is distinct from the familiar "so strong is habit in tender years";
  - 290–292: the drafter reverses the familiar "as far as it lifts its top… so far it strikes its roots";
  - 293–295: distinct from "unmoved it stands … outlives many generations".
  - The names, "the setting sun" in `l`, "as far… as" and "bitter leaves" are literal and unavoidable.
- **Advisory: none, agreed.**

## Scansion (all 89 lines hand-scanned)

I added entries to `scan-fixes.json`, each with its reason ("why"). The format is the existing one: one string per word, an elided syllable unmarked, synizesis written as one syllable (`dee–`, as the scanner itself writes it at G. 2.200).

**3 added.** The scanner was wrong on 3 lines, none of them flagged. **No carrier entries are needed.** In 017, carriers were needed because 121 and 180 were UNRESOLVED, so their units got no `sc` at all. Here the scanner fits every line, every unit receives `sc`, and the build overwrites only the fixed line's tokens in place. Each fix was confirmed to apply inside its unit, including 233 and 286, which share units with other lines.

| key | flagged? | error |
|---|---|---|
| G2.233 | no | *deerunt* is two syllables by synizesis: Sī dē \| rūnt rā \| rūm pĕ-cŏ \| rī-qu(e) ēt \| vī-tĭ-bŭs \| al-mis (14, S S D S D S). The scanner's *dĕ-ĕ-runt* also scans (D S D S D, 15), so this fix rests on Virgil's usage, not on the metre (see refused findings). Drafter's reading confirmed |
| G2.286 | no | *vīrīs* (of *vis*), *quĭă* two shorts, *nōn* long: sēd quĭ-ă \| nōn ă-lĭ \| tēr vī \| rīs dă-bĭt \| om-nĭ-bŭs \| ae-quas (16, D D S D D S). The scanner made *quia* one syllable, *non* short and *a-li-* long. Drafter's reading confirmed |
| G2.313 | no | *īmā* (long ī by nature, ablative ā), *sĭmĭlēs*: pos-sunt \| at-qu(e) ī \| mā sĭ-mĭ \| lēs rĕ-vĭ \| res-cĕ-rĕ \| ter-ra (15, S S D D D S). The scanner had *ĭmă* and *sī-mī-*. Drafter's reading confirmed |

The drafter's list is complete, and every one of its readings is right.

Confirmed correct by hand (no entry), including the drafter's "right as the scanner has them" list:
- 227 *sūprā*;
- 229 *Lўaeō*, with a short y;
- 232 *aequābis*;
- 239 *mansuescit* with a consonantal u, and *ĕă*;
- 251 *maiōrēs*;
- 256 *cui*, one syllable;
- 257 *pĭcĕae*, and *taxīque* with the long ī of the nominative plural;
- 260 *concīdere*;
- 263 *pruīnae*, three syllables;
- 265 *fūgit*;
- 272 *consuescere*, with *adeo in* and *multum est*;
- 282 *aere*;
- 285 *ŭtī*;
- 289 *tĕnŭī*, three syllables;
- 291 *aesculus*, 292 *aetherias* and *rādīce*;
- 297 the double elision *media ipsa ingentem*;
- 300 *summā… arbore*;
- 301 *neu*;
- **302 *silvestrīs*, long** (the scanner has it right, and the metre is what decides the case);
- 303 *excĭdit*;
- 309 *piceā*, *cālīgine*;
- 312 *hōc* (hocc), *ā stirpe*.

Other points:
- 246 is a legal all-dactyl line (D D D D D, 17 syllables).
- 279, 296, 304 and 310 have four spondees (13 syllables).
- No hiatus and no hypermetric line.

## For QUESTIONS.md

- **`draft.py` is stale** against the reviewed `units.json`, and its header now says so. Do not re-run `make_units.py` for this part without first carrying these edits into `draft.py`.
- **299 capital *Neve*** mid-sentence. Treated as a probable slip under rule 5b, following the Aeneid's 7.323 and 8.498. `t` is as printed, because the build matches the source character for character. `l`/`i` read *neve*, and the note opens with the print's reading. If the owner wants mid-sentence capitals kept without comment, only the note's opening changes. (The same question was asked for the Aeneid in item 55: "Is a note wanted at all for a mid-sentence capital?")
- **300 no dash after *plantas*** to open the parenthesis that *terrae—* (301) closes. Probably a dropped mark (rule 5), but not added because Greenough's page cannot be checked. If the owner confirms it, add "—" at the end of 300 in the source and re-pin virgil-018. Nothing else changes, since 298–301 is one unit; drop the note's last sentence about the dash.
- **Decided in review, for the owner to overrule**:
  - 233 *deerunt* scanned with synizesis on Virgil's usage, though the three-syllable reading also scans;
  - 302 *silvestris* read as accusative plural with *truncos*, on the metre;
  - 301 *insere* as "set among", with "graft" given as possible.
- **Watch list for drafters**:
  - a note's "split across the line" must be checked against the line numbers (252 and 285 were wrong);
  - the drafter's notes at 279 and 298 ran over 140 words.

## Build fix by the run (after review)
The build refused unit 298–301 as ending mid-word: the source has *terrae—neu* (301) with no space after the dash, so a unit cannot end on the dash. Merged 298–301 and 301–302 into one five-line unit (298–302), `l`/`i` joined unchanged; the two notes combined and condensed to 138 words (every grammatical point kept; the explanatory glosses of *corylum*, *flagella summa* and *summā* dropped as duplicated in `l`). Same treatment as virgil-017's 186–189. The house row G. 2.298–301 is the opening of this unit.
