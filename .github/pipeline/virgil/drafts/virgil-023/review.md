# virgil-023 (G. III.179–283): adversarial review, 2026-12-08

I made two full passes over all 40 units and `about`. Each pass checked:
- every grammatical label, quantity, elision, "split across the line", "between", "far apart" and "head/end of the line" claim (against the line numbers), and every attribution and realia claim in `n` and `about`;
- `t`→`l` word by word (Latin order, nothing added that the Latin lacks, nothing dropped, the same line breaks), and `l`↔`i`↔`n`;
- remembered English in `i`, above all in the lines most often quoted (182–186 the colt's schooling, 196–204 the North Wind simile, 219–241 the bulls and the wave, 242–283 *Amor omnibus idem*, Leander, the mares, *hippomanes*);
- speech marks, paragraphs and the print.

All 105 lines were also scanned by hand and compared with the scanner's output for each line.

No modern translation was opened, and nothing was searched for on the web. Remembered-English checks were made from memory only. Cross-references were checked against the archives (`source/virgil-greenough.json`, `../aeneid/source/aeneid-greenough.json`, the Perseus TEI) and the published parts.

I edited `units.json` by script (`/tmp/claude-0/-home-user-Lectorium/d6328c14-5bd8-5d28-94f2-2682c390695e/scratchpad/edit023.py`). The script changes `l`/`i`/`n`/`about` by exact replacement (each old string asserted to occur once) and writes with `virgil_lib.jdump`. Re-dumping the untouched file gave the same bytes, so the format is unchanged. The script asserted that:
- every unit's `t`, `ln`, `p` and `v` are unchanged, and so are `title`/`titleEn`/`part`;
- every `l` has as many line breaks as its `t`, and no `i` has a line break;
- every note is at most 140 words (the longest is 138);
- no `sc` exists.

There are 15 replacements in 13 units plus `about` (16 findings: one replacement at 244 fixes two). There are no speeches and no speech marks: the whole part is the poet's own voice (the questions at 258, 264–265 are rhetorical). `p` is right at 179, 209 and 242, and on nothing else. Advisory: none, agreed (Glaucus devoured by his mares is one line; Leander's death is implied, not told).

**`draft.py` predates this review and was not updated.** Do not re-run `make_units.py`: it would overwrite these edits. `units.json` is the source of record for this part.

## Print decisions

Rulings follow the Georgics precedents (G. 1.409, 1.463, 2.149, 3.14, 3.59, 3.83, 3.114, 3.146): where Greenough's page cannot be confirmed, no mark is added or changed under rule 5; `t` stays as archived, `l`/`i` read the sense, and the note says so. Rule 5b ("misprint…, corrected here") has been used for marks only once (Ecl. 3.74); the Georgics runs have kept every doubtful mark as printed. I checked each place against the TEI (`phi0690.phi002`, lines 201, 223, 244): the archive is faithful to it.

- **201 *verrens* / 202 *Hinc*, no mark where the simile ends. Agreed with the drafter: not added under rule 5.**
  - The simile (196–201) is complete; capital *Hinc* opens a new sentence with its own verb *sudabit*.
  - Same case as G. 3.114 *victor* / 115 *Frena* (virgil-022): nothing is missing but a mark, the page cannot be confirmed, and whether a full stop or a semicolon was meant is not certain.
  - `l` supplies a full stop, `i` makes two sentences, and the 201 note says so. The unit runs 201–204 for want of a cut at 201.
- **223 *Olympus* / 224 *Nec*, no mark where the fight ends. Agreed: same treatment.** The 220 note says so; the period 220–228 is split at the comma after *stabulare* (224), so the unit 220–224 is exactly five lines.
- **244 *in furias. ignemque ruunt.*, a full stop inside the phrase, then small *ignemque*. Agreed: kept as printed, flagged for the owner.**
  - The stop is certainly wrong: *in furias ignemque ruunt* is one phrase, and the small letter after it shows the stop is not a sentence break. It is not "Greenough's habit" of a stop before a small connective (the small *namque* and *his* noted in virgil-016 and virgil-018), since nothing can end at *furias*.
  - It is the strongest rule-5b candidate in the Georgics so far (one mark, the correction certain: delete it). It is still kept, as the single wrong mark at G. 3.146 was in virgil-022, because the page cannot be confirmed and nothing is lost: no cut is made there, and `l`/`i` read straight on.
  - For the owner: if he wants the Ecl. 3.74 treatment, only the 242 note's sentence changes ("The print has a full stop after 'furias', a misprint, removed here").
- **278 *caurumque*, *auster* in small letters beside *Borean*, *Eure*, *Zephyrum*.** Greenough's own (the winds as common nouns). Kept, not a print issue.
- **Greenough's spellings, kept** (the drafter's list is right): *maxuma* (202), *volneribus* (221), *volnera* (257), *urguentur* (222), *inlecebris* (217), *volgo* (246), *inlisa* (261), *exulat* (225); the -is accusatives *ferocis*, *volantis*, *sonantis*, *ingentis*, *viris* (209, 215, 229, = *vires*), *amantis*, *bellantis*, *montis* (254, 270), *omnis*, *levis*, *convallis*; the *-ere* perfects *dedere*, *absumpsere*, *legere*; *virum*, *bellantum*.
- No bracketed line, and no other missing or doubtful mark.

## Changes to units.json

| ln | field | before → after | severity |
|---|---|---|---|
| 201 | l | "and foam will drive from his mouth, bloody," made the foam the subject; the horse drives it (*spumas aget*) → "and foam he will drive from his mouth, bloody,". Added to the review table | minor |
| 244 | n | "Greenough prints 'Amor' with a capital, as at Ecl. 10.69 … love as a power, almost a god": *Amor* follows the full stop after *ruunt*, so the capital only begins the sentence and proves nothing → "'Amor' — 'love'; its capital only begins the sentence, but the words make love a power over every creature, as at Ecl. 10.69" | minor |
| 244 | n | "The half-line sums up…": 244 is a full line, not one of Virgil's half-lines; the unit is its second half → "These three words, closing 244, sum up…" (same replacement as the row above) | minor |
| 259 | l | "in night he swims, blind, late, the straits;" read "blind" as the swimmer; the note (rightly) has *caecā* with *nocte* → "in blind night he swims, late, the straits;" | minor |
| 262 | n | "'super' — here probably an adverb … 'crudeli funere' — 'at his cruel death'": the construction is disputed (preposition with *funere*, or adverb) → "'super… crudeli funere' — 'over (his) cruel death': 'super' may be the preposition with the ablative 'funere' or an adverb, 'besides, after (him)'; the sense is much the same." | minor |
| 264 | n | "the beasts that drew his chariot in the usual pictures": not verifiable as stated → "beasts sacred to him, which some poets yoke to his chariot" | minor |
| 264 | n | "'lynces' has a long y": the vowel's own quantity is hidden and not shown by the metre → "The first syllable of 'lynces' is long by position." | minor |
| 272 | n | "Varro and Pliny the Elder both tell it of mares in Lusitania": neither text is in the repository's archives, so the attribution cannot be checked here; names removed → "The belief is old, and Roman prose writers tell it too, of mares in Lusitania in the far west of Spain." | minor |
| about | about | "to win at Olympia": Virgil says only that the horse will sweat at the turning-posts of Elis (202–203) → "to race at Olympia" | minor |
| 182 | i | "the horse's first lesson is to look on the courage and the weapons of fighting men, … the rattle of bits in his stall" (the frame of a familiar "the horse's first task is to see the courage and arms of warriors … the clink of the bridle in the stall") → "the first thing a horse must learn is to watch fighting men, their courage and their weapons, to put up with the trumpets, to bear the groan of a wheel dragged along behind him, and to hear bits jingling in his stall;". Added to the review table | style |
| 190 | l | "and with steps to ring / measured": "ring" for *sonare* clashed with "the ring" for *gyrum* in the same line, and the note has "to sound" → "and with steps to sound / measured" | style |
| 196 | l | "such as from Hyperborean the North Wind, when massed, from the shores": "from" twice for one *ab* → "such as Hyperborean the North Wind, …" | style |
| 198 | i | "then the tall corn and the rippling fields shiver and bristle in the gentle gusts" (close to a familiar "the tall corn and billowy plains shiver under gentle gusts") → "then the high-standing corn and the fields that ripple like water bristle and shudder under the light gusts". Added to the review table | style |
| 201 | i | "he flies on, sweeping land and sea together as he goes." (a familiar "he flies on, sweeping in his course both field and flood") → "and on he flies, brushing fields and sea alike in his flight." Added to the review table | style |
| 248 | l | "then most deadly the tigress" (*pessima* is "worst", as the note says; "most deadly" was also the drafter's own avoided phrasing) → "then worst the tigress" | style |
| 271 | i | "As soon as the flame has been kindled in their eager marrow — in spring above all, because in spring warmth comes back into the bones —" (the shape of a familiar "as soon as the flame has crept into their eager marrow (chiefly in spring, for in spring warmth returns to their bones)") → "The moment a fire is set beneath their hungry marrow — and most of all in spring, since it is in spring that heat comes back into the bones —". Added to the review table | style |

Counts: **0 major, 9 minor, 7 style** (16 findings, 15 replacements).

In `new-renderings.md`, a "Reworded in review" table was added for 182–184, 198–200, 201–204 and 271–272. No existing row's wording changed (the 248 and 259 `l` changes fall on lines the 245–249 and 258–263 rows do not quote).

## Attributions and realia checked

- **Aen. 12.104–106 = G. 3.232–234** with *temptat* for *discit* and *aut sparsa* for *et sparsa*: right (archive: *irasci in cornua temptat, / arboris obnixus trunco, ventosque lacessit / ictibus aut sparsa ad pugnam proludit harena*).
- **Aen. 12.715 Sila in the bull simile** (*Ac velut ingenti Sila summove Taburno*): right.
- **Aen. 7.528 *fluctus uti primo coepit cum albescere vento***: right; "almost the same line" is fair.
- **G. 2.167 *genus acre virum*; G. 1.103 *Gargara*; G. 2.30 *mirabile dictu*; Ecl. 10.69 *omnia vincit Amor*; *Venerem* at G. 3.64, 97, 137; *gyros* at 3.115; *Nonne vides* at 3.103 (and G. 1.56)**: all right.
- **Alpheus, Pisa, Olympia, Elis (179–181, 202)**: right. *Elei* as genitive with *campi*, governing both *metas* and *spatia*: right.
- **Hyperboreans (196), Scythia (197)**: right, and told as legend.
- **Belgic *esseda* (204)**: the war-chariot Virgil calls Belgic; kept (see refused findings).
- ***lupata* named from wolf's teeth (208)**: the ancient explanation; kept.
- **Sila (219)**: the forest of Bruttium; right.
- ***pernix* (230) "probably 'persevering', as an ancient commentator explained it"**: hedged, and the ancient gloss is as stated. Kept; `l` "persevering", `i` "stubbornly" agree.
- ***signa movet* (236)**: the army's phrase for marching out; right.
- **Leander and Hero (258–263)**: Virgil names neither; the note says so and tells the story as "the story". Hero a priestess at Sestos who threw herself from her tower: the usual story; kept. The *super* clause hedged (above).
- **Lynxes of Bacchus (264)**: hedged (above).
- **Glaucus of Potniae (267–268)**: "in one version Venus drove them mad because he kept them from mating" is hedged as one version. Kept.
- **Gargara, peaks of Ida above Troy; the Ascanius a river of Bithynia (269–270)**: right.
- **Wind-pregnant mares, Varro and Pliny (275)**: attribution removed (above): not checkable from the repository.
- **Stepmothers as poisoners (282)**: right (as G. 2.128 *saevae infecere novercae*).

## Refused or kept findings (checked, no change)

- **244 as a rule-5b misprint, and 201/223 as rule-5 additions**: not adopted (see Print decisions). All three are listed for the owner.
- **237–238 *longius ex altoque*, the note's "'-que' joining the adverb and the phrase"**: one could take the *-que* as postponed, joining *trahit* to *coepit*. The drafter's reading is also sound: the *uti* clause then has *trahit* as its verb, answered by *utque … sonat … procumbit*, with *cum … coepit* inside it. Both are defensible, and `l`/`i` read well either way. Kept.
- **204 *esseda* "the war-chariot of the Belgae of northern Gaul"**: the word is Celtic, and Caesar uses it of the Britons, but Virgil himself calls these *Belgica*. Kept.
- **205 *farrago* "a mixed fodder of spelt and other grain cut green"**: the usual explanation (from *far*). Kept.
- **187 *primo* an adverb, "at first" (*iam primo*, "from the very first")**: the usual reading. Kept.
- **211 *sive boum*, the use understood**: right. Kept.
- **220 "the long reach of the sky" for *longus Olympus***: Olympus as the sky, as the note says. Kept.
- **Remembered English, kept** (each checked; where it matches a familiar version, it is the plain sense of the Latin, not a distinctive phrasing):
  - 179–181, 185–186, 193–195, 209–211, 219, 224–228, 232–234, 237–241, 242–244, 245–249, 250–251, 258–263, 264–265, 266–268, 269–270, 272–275, 280–283 (all already rephrased by the drafter, avoided phrasings listed in `new-renderings.md`);
  - 187–189, 190–193, 196–198 "the rainless clouds" (not "dry clouds"), 205–208, 212–214 "in front of full mangers", 215–218, 220–224, 229–231 "prickly leaves and sharp-edged sedge" (literal *frondibus hirsutis … carice acuta*), 235–236 "he breaks camp" (not "moves the standards"), 252–254, 255–257, 276–279 "darkens the sky with rain and cold" (not "saddening the sky with rainy cold").
- **Construction labels, all right**:
  - *studium* with the verb left out; *praelabi* deponent infinitive; *rotis* ablative of means;
  - *bellantum* genitive plural in -um; *tractu* ablative of cause; *stabulo* ablative of place;
  - *blandis … laudibus* ablative with *gaudere*; *plausae* participle of *plaudo*;
  - *audeat … det* jussive; *inscius aevi* genitive with an adjective of knowing;
  - *tribus exactis* ablative absolute; *accesserit* future perfect; *laboranti* dative with *similis*;
  - *vocet* serving both *tum* clauses; *habenis* ablative of separation; *summā … harenā* ablative (the metre confirms it);
  - *incubuit … differt* perfect and present; *hiems* "storm"; *flabris* ablative; *horrescunt* inceptive;
  - *fugā* ablative (the metre confirms it); *Elei* genitive with *campi*; *sudabit … aget … feret* futures;
  - *crassā farragine* ablative; *corpus … crescere* accusative and infinitive with *sinito*; *domitis* dative; *sinito* future imperative;
  - *ante domandum* gerund; *prensi* participle of *prendo*; *lupatis* dative with *pārēre*;
  - *vīrīs* accusative plural of *vis* (the metre confirms it at 209, 215, 229); *magis … quam*; *boum* genitive plural;
  - *relēgant* (the metre confirms it); *satura* neuter plural with *praesepia*;
  - *femina* held back; *videndo* ablative of the gerund; *meminisse* with genitives; *quidem* stressing *illa*;
  - *Pascitur* middle; *magnā Sīlā* ablative (the metre confirms it);
  - *multā vi* (the metre confirms it); *lăvit* present of *lavere* (the metre confirms it); *bellantis* subject of *stabulare*;
  - *alter* "one of two"; *multa* adverbial; *gemens* with three objects; *amores* plural for singular;
  - *aspectans* frequentative; *regnis … avitis* ablative of separation; *excessit* perfect;
  - *omni cūrā* (the metre confirms it); *instrato* negative *in-*; *pastus* from *pascor* with ablatives;
  - *irasci in cornua*; *ictibus* held over; *sparsā harenā* ablative;
  - *Post* adverb; *esse* left out; *oblitum* participle of *obliviscor*;
  - *uti* old form of *ut*; *immane* adverbial; *ipso monte* ablative of comparison; *subiectat* frequentative;
  - *adeo* stressing *omne*; double *-que*; *omnibus* dative, *est* left out;
  - *oblita* with genitive; *saevior* comparative adjective; *erravit … dedere* gnomic perfects; *campis* ablative;
  - *est* understood; *tigris* feminine (by *pessima*); *erratur* impersonal passive; *sōlīs* from *solus*;
  - *ut … pertemptet* indirect question; *tota* neuter plural with *corpora*;
  - *neque … neque … non*; *retardant* with all the subjects; *undā* ablative (the metre confirms it); *torquentia* with *flumina*;
  - *prosubigit* = *pro* + *subigo*; *arbore* ablative;
  - *Quid iuvenis* with the verb left out; *cui* dative, one syllable; *durus amor* subject;
  - *turbata* with *freta*; *caecā* with *nocte* (the metre confirms it); *nato* + accusative; *serus* adjective for adverb;
  - *quem super* anastrophe; *scopulis* dative with *inlisa*; *aequora* subject;
  - *moritura* future participle;
  - *quae … proelia* the noun drawn into the relative clause;
  - *ante omnis* accusative plural; *mālīs* "jaws" (the metre confirms it); *absumpsere*;
  - *Gargara* neuter plural; *tranant* = *trans* + *no*;
  - *continuo … ubi*; *avidis medullis* dative with *subdita*; *vere* ablative of time; *ossibus* dative;
  - *ore* ablative of respect; *exceptant* frequentative; *levis* accusative plural; *vento* ablative; *dictu* supine;
  - *saxa per* anastrophe; *tuos* with *ortus* understood; *Borean* Greek accusative;
  - *hippomanes* Greek neuter; *lēgēre* (the metre confirms it); *non innoxia* understatement.
- **Split, span and "between" claims**: all checked against the line numbers, and all are right (185/186, 187–188, 190/191, 193/194, 196, 197/198, 199/200, 200, 205, 210, 212/213, 216, 217/218, 222/223, 224/225, 225, 226/227, 228, 229/230, 231, 237, 239/240, 245/246, 250/251, 251, 252/253, 254, 255, 258, 259, 260, 260/261, 262, 264, 267/268, 269/270, 271, 274/275, 279, 280/281, 280, 282).
- **Elision lists**: every unit's list was checked against the hand scansion, and all are right. The units that say "No elision" (179, 185, 193, 205, 219, 244, 248, 250, 258, 262, 269) have none. No elision before consonantal i at 181 *et Iovis*, 206 *crescere iam*, 219 *formosa iuvenca*, 230 *dura iacet*, 252 *eos iam*, 258 *Quid iuvenis*; none across the line-end at 272/273 *illae / ore*. There is no hiatus in the part.
- **276, flagged COSTLY**: the scanner's fit is right (sak-să pĕ | rēt scŏ-pŭ | lōs ēt | dē-prēs | sās cōn | vāl-līs: D D S S S S, a spondaic fifth foot, 14 syllables), and the note says so. No entry was made, as for G3.148 in virgil-022.

## Scansion (all 105 lines hand-scanned)

I added 10 entries to `scan-fixes.json`, in the existing format:
- one string per word;
- an elided syllable is unmarked; the hypermetric -que is left unmarked after the end mark (as G2.344);
- appended after G3.168, in line order.

The scanner was wrong on 7 lines, **all unflagged**: 180, 202, 241, 253, 272, 275 and 277. Line 242 is hypermetric (flagged UNRESOLVED), so 243 and 244, which share its unit, get carrier entries.

I reproduced the build's scansion step in `/tmp/claude-0/-home-user-Lectorium/d6328c14-5bd8-5d28-94f2-2682c390695e/scratchpad/scancheck023.py`. It runs `scan_latin.scan_story` on the units, applies the fixes with the build's own word check, and applies the validator's hexameter test. Results:
- all 10 entries pass the word check and apply;
- no UNRESOLVED or MISMATCH line is left; the only report left is 276 COSTLY (fit right, see above);
- all 105 lines pass.

`build_virgil.py` itself was not run: it has no dry-run mode (it writes the part, the glossary and the manifest), and `gloss.json` is not yet in the draft folder.

| key | flagged? | reading |
|---|---|---|
| G3.180 | no | *Alphēa* three syllables, *rŏtis* short: aut Al \| phē-ă rŏ \| tīs prae \| lā-bī \| flū-mĭ-nă \| Pī-sae (14, S D S S D S). The scanner ran -phea into one syllable and made ro long (13) |
| G3.202 | no | *Ēlēī* long-long, *vel* and *ad* short before vowels: Hīnc vĕl ă \| d Ē-lē \| ī mē \| tās ĕt \| māx-ŭ-mă \| cam-pi (14, D S S S D S). The scanner had vel and ad long and E, le short. Drafter confirmed |
| G3.241 | no | *subiectat*, consonantal i after the prefix: ver-tĭ-cĭ \| bus nĭ \| gram-qu(e) al \| te sub \| iec-tăt hă \| rē-nam (14, D S S S D S). The scanner read su-bi-ec-tat (15). Drafter confirmed |
| G3.242 | UNRESOLVED | Hypermetric: *ferarumque*'s -que elides into *et* (243): Ōm-n(e) ă-dĕ \| ō gĕ-nŭs \| īn tēr \| rīs hŏ-mĭ \| nūm-quĕ fĕ \| rā-rum(que) (D D S D D S). Drafter confirmed |
| G3.243 | carrier | The scanner's fit is right (D D D S D S, 16); entry needed because the unit 242–244 gets no sc while 242 is unresolved (as G2.345) |
| G3.244 | carrier | The scanner's fit is right (in fŭ-rĭ \| ās ig \| nem-quĕ rŭ \| unt ă-mŏ \| r om-nĭ-bŭ \| s i-dem, D S D D D S, 16); the line is split between two units, so the whole line is entered |
| G3.253 | no | *obiecta*, consonantal i after the prefix: nōn scŏ-pŭ \| lī rū \| pēs-quĕ că \| v(ae) at-qu(e) ob \| iec-tă rĕ \| tar-dant (15, D S D S D S). The scanner read o-bi-ec-ta (16). Drafter confirmed |
| G3.272 | no | *quia* two short syllables (as G1.415): vē-rĕ mă \| gīs quĭ-ă \| vē-rĕ că \| lōr rĕ-dĭ \| t os-sĭ-bŭ \| s il-lae (17, five dactyls). The scanner made quia one long syllable (16) |
| G3.275 | no | *coniugiis*, consonantal i after the prefix: con-iŭ-gĭ \| īs ven \| tō gră-vĭ \| dae mī \| rā-bĭ-lĕ \| dic-tu (15, D S D S D S). The scanner read co-ni-u-giis. Drafter confirmed |
| G3.277 | no | Greek *eu*: Eū-rĕ one long syllable, *nōn* long: dif-fŭ-gĭ \| ūnt nōn \| Eū-rĕ tŭ \| ōs nĕ-quĕ \| sō-lĭs ăd \| or-tus (16, D S D D D S). The scanner split Eure into three and made non short (17). Drafter confirmed |

The drafter's other hand-scanned lines, each checked; the scanner is right in all:
- 276 (COSTLY, fit right, above);
- 209, 215, 229 *vīrīs*; 212 *relēgant*; 268 *mālīs*; 201 *fugā*, five dactyls; 189 five dactyls;
- 195 *summā*, 205 *crassā*, 219 *magnā Sīlā*, 220 *multā*, 234 *sparsā* (elided), 254 *undā*, 260 *caecā*;
- 208 *pārēre*; 282 *lēgēre*; 249 *heu* one syllable, *sōlīs*; 194 *ceu* one syllable; 211, 258 *cui* one syllable; 183 *lituos* three; 245 *leaena* three;
- 181 *et Iovis*, 219 *formosa iuvenca*, 252 *eos iam*, 258 *Quid iuvenis* (no elision); 278 *Boreān*; 280, 282 *hippomanēs*;
- 236 *ōblītum* (ob long by position before bl); 255 monosyllabic close *sus*; 240 *exaestuat*.

Confirmed correct by hand (no entry): every other line, 179, 181–201, 203–240, 245–252, 254–271, 273–274, 276, 278–283 (among them 216 five dactyls; 231 *cārice*, long a as at Ecl. 3.20 *cārecta*; 245 *oblīta*, ob long by position; 264 *lyn-* long by position, *ăcre* before cr; 271 five dactyls). No initial *Ae-* proper name occurs; the *ae-* words (*aequora* 195, 201, 262, *aequoreum* 243, *aevi* 189, *aestas* 190) are all read as diphthongs, rightly.

## For QUESTIONS.md (for the run; the reviewer may not edit it)

- **G. 3.244 *in furias. ignemque ruunt.***: a full stop inside the phrase, followed by a small letter; certainly wrong and a single mark, the strongest rule-5b candidate in the Georgics so far. Kept as printed (as G. 3.146); `l`/`i` read straight on; the 242 note says so. If the owner wants it corrected, only the note's sentence changes.
- **G. 3.201 *verrens* / 202 *Hinc*** and **G. 3.223 *Olympus* / 224 *Nec***: no mark where a sentence ends before a capital. Not added under rule 5 (as G. 3.114); `l`/`i` supply a full stop; the 201 and 220 notes say so.
- **Reading calls, for the owner to overrule**: 237–238 *longius ex altoque* (the note joins *longius* and *ex alto*; a postponed *-que* joining *trahit* to *coepit* is also possible); 262 *super* (preposition or adverb, left open in the note).
- **Attribution removed**: the 272 note named Varro and Pliny for the wind-pregnant mares of Lusitania; neither text is archived, so the names were taken out and the claim left general.
- **Scanner watch list, added**: *quia* contracted again (G3.272, as G1.415); consonantal i after a prefix read as a vowel three times (G3.241 *subiectat*, 253 *obiecta*, 275 *coniugiis*, as E5.29, E8.18); Greek *eu* split (G3.277 *Eure*); Greek *ē* / *ei* names read short or contracted (G3.180 *Alphea*, 202 *Elei*). All 7 errors were unflagged.
- **Drafter watch list, added**: `l` should keep an adjective next to its noun where the order might mislead (259 *caeca*), and should not make an object read as a subject (201 *spumas aget*); a note should not call the second half of a full line a "half-line" (244), nor draw a conclusion from a capital that only begins a sentence.
- **`draft.py` is stale** against the reviewed `units.json`. Do not re-run `make_units.py` for this part.
