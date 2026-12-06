# virgil-013 (G. I.204–310) — adversarial review, 2026-12-06

Two full passes over all 42 units and `about`: grammar, quantity, attribution and realia claims in `n`; `t`→`l` word by word;
`l`↔`i`↔`n` on the construction; remembered English in `i`; the drafter's new house renderings. All 107 lines were also scanned
by hand against the scanner's output. Edits were made by script: load the JSON, change `about`/`l`/`i`/`n` by exact replacement
(each old string asserted to occur once), write with `virgil_lib.jdump`. Nothing was retyped. The script asserted that every unit's
`t`, `ln`, `p` and `v` are unchanged, that `title`/`titleEn`/`part` are unchanged, that every `l` has as many line breaks as its
`t`, that no `i` has a line break, that every note is at most 140 words, and that no `sc` exists. 19 of 42 units changed; `about`
unchanged. No speech marks in `t` or `i` (Georgics TEI; no speech in this part). There are five sections (204, 231, 257, 276, 287),
and `p` is right on all five.

**`draft.py` predates this review** and was not updated. `make_units.py` must not be re-run, because it would overwrite these
edits. `units.json` is the source of record for this part.

The build's tiling check was reproduced: the units join to the source exactly. The build's scansion step was reproduced in a
scratch script: the scanner on the units, `scan-fixes.json` applied with the build's word check (stripped `sc` = `WORD_RE` words of
the line), then the validator's six-feet / 12–17 syllables / foot-pattern check. All 10 new fixes apply and all 107 lines pass.
`build_virgil.py` has no dry-run mode, so the build was not run.

## Changes to units.json

| ln | field | before → after | severity |
|---|---|---|---|
| 227 | n | "Bootes … sets in the evening sky in the autumn" (unverified astronomy, from memory) → "sets in late autumn" | minor |
| 242 | n | "'sub pedibus' — 'under feet', whose is not said: ours, or those of the dead who look up at it" (self-contradictory: feet one stands on are not looked up at) → "'under feet': ours, though the Latin does not say so" | minor |
| 283 | n | "'ter' … the third 'ter' in three lines" (**false**: *ter* stands only at 281 and 283) → "answering the 'ter' of 281" | minor |
| 293 | l | "the long with song having solaced toil" (past; the note gives *solata* present force, and `i` has "singing to make … lighter") → "the long with song solacing toil" | minor |
| 293 | n | added: "Line 295 has a syllable too many: the -em of 'humorem' is elided into the 'et' that begins 296 (a hypermetric line)" (missed; supports fix G1.295). To stay under 140 words, dropped the glosses of 'interea', 'percurrit telas' and 'despumat' (all given in `l`) | minor |
| 299 | n | "Hesiod gives the same rule (Works and Days, about line 391): plough and sow in the mild days of spring and autumn, wearing no more than a tunic" (Hesiod says nothing of mild days or a tunic) → "(Works and Days 391–392): sow stripped, plough stripped, reap stripped, if you mean to bring in all the work in its season; … 'lightly clad', in a tunic without a cloak" | minor |
| 302 | n | "Line 304 recurs almost word for word at Aen. 4.418" (it is identical; checked against the Aeneid archive) → "recurs word for word at Aen. 4.418 (spelled 'imposuere' there)" | minor |
| 307 | n | "cranes, which winter in Italy (120)" (the realia 012's review struck from the note on 118) → "'for cranes' (as at 120)" | minor |
| 208 | i | "are halving the world between light and shade, work your bulls, men, and sow barley in the fields" (close to a familiar version) → "are now cutting the globe in two, half to light and half to shadow, put your bulls to work, men, and get the barley sown in the fields" | style |
| 215 | n | "'with gilded horns'" → adds "(aurātīs, both long)" (supports fix G1.217) | style |
| 219 | i | "hardy spelt" (familiar) → "sturdy spelt" (as `l`) | style |
| 221 | i | "let Atlas's daughters, the Pleiades, sink out of your sight at dawn, and the bright star of the Crown … go down, before you hand the furrows the seed that is due to them" (familiar shape) → "wait for Atlas's daughters, the Pleiades, to drop out of your sight at dawn, and for the bright star of the Crown … to go down, before you give the furrows the seed they are owed" | style |
| 242 | i | "This pole is always high above us" (near-verbatim a familiar version) → "Over our heads this pole stands high at all times". House rendering row in new-renderings.md updated | style |
| 244 | i | "Here the great Snake slides out in winding coils around and between the two Bears like a river" (familiar) → "In these parts the enormous Snake comes slipping out, bending this way and that like a river, round the two Bears and between them" | style |
| 264 | i | "two-pronged forks" (familiar) → "two-horned forks" (as `l`, *bicornis*) | style |
| 266 | i | "a light basket" (`l` and `n` have "pliant") → "a pliant basket" | style |
| 268 | n | "later gives a list of the same kind of the tasks allowed" (ungrammatical) → "later gives a similar list of tasks allowed" | style |
| 276 | n | "'felicis' is accusative plural" → "'felicis' (fēlīcīs, every syllable long) is accusative plural" (supports fix G1.277) | style |
| 278 | n | "'the brothers sworn together'" → adds "('coniuratos' has a consonantal i, con-iu-)" (supports fix G1.280) | style |
| 289 | i | "the parched meadows" (familiar) → "the dry meadows" | style |
| 305 | i | "stripping acorns off the oaks, and berries off the bay, and olives" (familiar shape) → "gathering acorns from the oak, bay-berries, olives" | style |
| 307 | i | "setting traps for cranes and nets for stags" (familiar) → "laying foot-snares for cranes and spreading nets for stags" | style |

Counts: **0 major, 8 minor, 14 style** (22 changes) in `units.json`; **10 scanner errors** fixed in `scan-fixes.json` (below).
The 242–243 `i` rewording is carried into its house-rendering row in new-renderings.md, and the other `i` rewordings are recorded
there in a new "Reworded in review" table with the avoided phrasings.

## Refused or kept findings (checked, no change)

- **Citations the drafter flagged as from memory**: Od. 11.315–316 (the Aloadae put Ossa on Olympus and Pelion on Ossa), confirmed;
  Il. 18.489 (the Bear alone has no share in Ocean's baths), confirmed; Lucretius 6.1 (*mortalibus aegris*), confirmed; Aen. 4.418,
  confirmed against `aeneid-greenough.json` and "almost" struck (above); Hesiod WD ~391, corrected to 391–392 with what Hesiod
  actually says (above). Also checked: Hesiod on the fifth day and the Furies at the birth of Oath (277; WD 802–804), and the
  "middle seventh" (284; WD 805); cross-references to G. 1.5, 8, 51, 68, 73, 84, 120, 143, 154, 178, 181 and Ecl. 6.86, all right.
- **"Frames"/"either end" claims**: three (221 *invitae… terrae* in 224, 259 *Frigidus… imber*, 276 *Ipsa… Luna*); all true.
- **204 `l`** "as by those by whom": the antecedent of *quibus* is supplied, as the note says it is left out. Kept.
- **221 `l`** "before … than … and than": shows *ante… quam* split and *quamque*; odd English, but it teaches the split. Kept.
- **273 `l`** "the slow little donkey's ribs the driver": *tardi… aselli* is not shown split; coherence wins. **291 `l`** likewise
  reorders *seros hiberni ad luminis ignis*. Kept.
- **227 `i`** "vetch or the humble kidney-bean" for *-que… -que*: in a condition, "or" is the English. Kept.
- **231 note**, *Idcirco* "looking forward … (252)": a commentators' reading. **252 note**, *dubio… caelo* ablative absolute
  beside `l` "in a doubtful sky": compatible. **208 note**, *die* an old genitive: Gellius's reading of this line. Kept.
- **Realia**: lucerne from Media (215), *Aprilis* from *aperire* (hedged "may lie behind"), Eratosthenes' Hermes (hedged), *per
  ambas* (237), the millstone of 274 (hedged "most likely"), sheep washed against scab (269), parched spelt (267), Amerian willows
  (265). Kept.
- **Quantities and scansion in notes**: 221 *Eoae* hiatus, 229 *Bŏōtes*, 278 *Iapetum*/*Typhoea*, 281 the two hiatuses, 282's
  three elisions, 283 *dis-ie-cit*, 288 *Ĕous* (Greek ἑῷος beside ἠῷος), 293 *con-iunx* and *a-e-ni*, 299 *hi-ems*, 309
  *Balearis*. All right.
- **Remembered English**: checked for every unit. Rephrased where listed above. Kept as drafted: the drafter's house renderings
  (233–234, 250–251, 276–277, 281–283, 299, 302–304) and the units already reworded while drafting (new-renderings.md), and
  237–239, 240–241, 247–249, 252–256, 257–258, 259–261, 269–272, 273–275, 284–286, 287–288, 293–296, 297–298, 300–301, where the
  English is distinct or the closeness is only the literal sense.
- **Notes over 140 words**: none (the longest is 138). **Advisory: none, agreed.**

## Scansion (all 107 lines hand-scanned)

Scanner errors, all entered in `scan-fixes.json` with reasons ("why"). **10 added: 2 flagged, 8 unflagged.**

| key | flagged? | error |
|---|---|---|
| G1.217 | no | *aurātīs* long-long after *au*, *ăpĕrit* short-short: can-dĭ-dŭs \| au-rā \| tīs ă-pĕ \| rit cum \| cor-nĭ-bŭs \| an-num. The scanner had *ra*, *tis* short and *a*, *pe* long (right count, wrong quantities) |
| G1.221 | yes (COSTLY) | *tibi* elided, *Ēōae* in hiatus with -ae long, spondaic fifth foot: an-tĕ tĭ \| b(i) Ē-ō \| ae At \| lan-tĭ-dĕs \| abs-con \| dan-tur (14). The scanner elided *Eoae* too, with *te* long and *E*, *o* short (13). Drafter's reading confirmed |
| G1.277 | no | *fēlīcīs* all long, *ŏpĕrum*: fē-lī \| cīs ŏ-pĕ \| rum Quin \| tam fŭ-gĕ \| pal-lĭ-dŭs \| Or-cus. The scanner had *li*, *cis* short and *o*, *pe* long (right count, wrong quantities) |
| G1.279 | no | Same feet, wrong syllables: *Iapetum* has a vocalic I (Horace, *Odes* 1.3.27 *audax Iapeti genus*), so *Coeumque*'s -que is elided; *Typhoea* is Ty-phō-ea, no diphthong *oe* (as the Aeneid fix for *Typhoeo*, 9.716): Coe-um \| (que) Ī-ă-pĕ \| tum-quĕ crĕ \| at sae \| vum-quĕ Ty \| phō-ea. Drafter's reading confirmed |
| G1.280 | no | *con-iū-rā-tos*, consonantal i after the prefix: et con \| iū-rā \| tōs cae \| lum re \| scin-dĕ-rĕ \| frā-tres (13). The scanner read *co-ni-u-* (14) |
| G1.281 | yes (COSTLY) | Two hiatuses, *conātī inponere* and *Pēlĭŏ Ossam* (o shortened, not elided): Ter sunt \| cō-nā \| tī in \| pō-nĕ-rĕ \| Pē-lĭ-ŏ \| Os-sam (14). The scanner elided *Pelio* (13). Drafter's reading confirmed |
| G1.283 | no | *dis-iē-cit*, consonantal i after the prefix: ter pă-tĕr \| ex-struc \| tōs dis \| iē-cit \| ful-mĭ-nĕ \| mon-tis (14). The scanner read *di-si-e-cit* (15) |
| G1.294 | no | *con-iunx*: ar-gū \| tō con \| iunx per \| cur-rit \| pec-tĭ-nĕ \| tē-las (13). The scanner read *co-ni-unx* (14) |
| G1.295 | no | **Hypermetric**: *humorem*'s -em elides into the *et* that opens 296: aut dul \| cis mus \| tī Vol \| cā-nō \| dē-cŏ-quĭt \| hū-mō(rem), the final syllable left unmarked, × on *mo* (the Aeneid's format). The scanner forced a fit with *Volcanō*'s ō and *dē-* short, *cŏ-* long, *hū-* short |
| G1.296 | no | *ă-ē-nī* three syllables (as Aen. 1.449 *aenis*), *trĕpĭdī*: et fŏ-lĭ \| īs un \| dam trĕ-pĭ \| dī dē \| spū-măt ă \| ē-nī (15). The scanner made *aeni* two syllables, *tre*, *pi* long and *spu* short (14) |

Confirmed correct by hand (no entry), including the watch list: 288 *inrorat Ĕōus* (flagged COSTLY; the scanner is right, E short
here as the note says); 278 *Eumenides* (*eu* a diphthong); 205 *Haedorumque*, 236 *caeruleae* (*ae* initial/medial, diphthongs);
264 *Exăcŭunt*; 225 *Māiae* (consonantal i doubled); 302 *hĭems*, 299 *hĭems*; 229 *Bŏōtes*; 246 *Ōcĕănī*; 265 *atqu(e) Ămĕrīna*;
270 *rēlĭgĭō*; 272 *bālantum*; 304 *inpŏsŭēre*; 309 *Bălĕārīs* (-ris long by position); 212 *līnī*, *Cĕrĕāle*; 216 *mĭlĭō*; 241
*Lĭbyae*; 247 monosyllabic end *nox*. Consonantal i after a word or prefix: 209/303 *iam*, 213 *iamdudum*, 269 *iura*, 310 *iacet*.
No other hiatus in this part.

## For QUESTIONS.md

- `draft.py` is stale against the reviewed `units.json`. Do not re-run `make_units.py` for this part without first carrying these
  edits into `draft.py`.
- **G. 1.295 is the Georgics' first hypermetric line**, entered in the Aeneid's format (final -rem unmarked, × on the syllable
  before). The audio step should elide -rem into *et* across the line end, as for the Aeneid's hypermetric lines; worth a listen
  when the part is voiced.
- **Decided in review, for the owner to overrule if he wishes**: 221 *Eoae* in hiatus with *tibi* elided (the usual reading); 279
  *Iapetum* with vocalic I and *Typhoea* as Ty-phō-ea (syllable division only; the feet are the scanner's).
- Scanner watch list, added: 8 of the 10 errors were unflagged again. Consonantal i after *con-*/*dis-* (280, 283, 294) and
  trisyllabic *aeni* (296) are the Aeneid's known blind spots; two lines had right counts with wrong quantities (217, 277); and
  at 295 the scanner did not return UNRESOLVED for a hypermetric line, as it did in the Aeneid, but forced a false fit, so a
  hypermetric line can now slip through unflagged.
- Recurring drafting fault: a false count in a note (283, "the third 'ter' in three lines") and a misreported source (299,
  Hesiod). No false "frames the line" claims this time.
