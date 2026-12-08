# virgil-030 (G. IV.333–452): adversarial review, 2026-12-08

## Pass 1

I checked all 48 units and the top-level fields (`title`, `titleEn`, `part`, `about`). For each unit I checked:
- every grammatical label, quantity, elision list, "framing" / "enclosing" claim, number, cross-reference and realia claim in `n`;
- `t`→`l` word by word (tense, case, number, every *-que*, *et*, *iam*; the same line breaks);
- `l`↔`i`↔`n` agreement;
- remembered English in `i`, with each `i` sentence read whole against memory of the familiar versions;
- the lines shared with the Aeneid (338 = Aen. 5.826, 352 ~ 1.127, 377 ~ 1.702, 420 ~ 1.161, 427 ~ 3.142), against our published aeneid-039, aeneid-002, aeneid-008 and aeneid-018 `l`/`i`, which I read. All are phrased differently. The 374 `i` "close-clipped pile" was moved further from both the Aeneid's "closely shorn wool" and a familiar version (below).

No modern translation was opened and nothing was looked up on the web. The remembered-English checks were made from memory only.

**Corrections list (run decision), confirmed.** G4.336 *drymoque* → *Drymoque* and G4.387 *Carphatio* → *Carpathio* are both clear rule-5b misprints with only one possible reading, and the metre is unchanged. The 334 note opens "The print has 'drymoque' (336)…, corrected here." and the 387 note opens "The print has 'Carphatio'…, corrected here.", as the build requires. `t` carries the corrected readings.

**Missing marks, confirmed (not misprints; `t` as archived, `l`/`i` supply them, notes say so):**
- 347 *amores*: the sentence ends here, and *carmine quo* is a connecting relative.
- 368 *Enipeus*: a comma is wanted before the second *unde*.
- 406 *ferarum*: a stop is wanted before capital *Fiet*.
- 447 *quicquam*: a stop is wanted before *sed*.

None of these is a cut point. Each is a rule-5 addition for the owner if he can confirm Greenough's page, as at G. 1.409, 3.114 and others.

**Speech marks, confirmed by script, with `t`, `l` and `i` agreeing unit by unit:**
- Arethusa: “ and ” both in the 353 unit.
- Cyrene: 357 and 380, each opening and closing within its unit; then 387 (“) to 411 (”), with no marks in the units between.
- Proteus: 445, opening and closing within the unit.
- Aristaeus: 446 (“, after the narrative *At ille:*) to 448 (”, before *Tantum effatus.*).

Proteus's prophecy opens in the next part.

**Advisory: none, confirmed.** Proteus is seized and chained. Nobody is hurt, and nothing is sexual beyond the bare mention of Mars and Venus.

`units.json` was edited by script, `/tmp/claude-0/-home-user-Lectorium/f2244793-3f38-5c3d-af3d-b366ff4c1189/scratchpad/edit030.py`:
- It makes exact replacements, each old string asserted to occur once in its field.
- It writes with `json.dumps(ensure_ascii=False, indent=1)` (`virgil_lib.jdump`'s format; re-dumping the untouched file gave the same bytes).
- It asserts that these are unchanged: `t`, `ln`, `v`, `p`, `title`, `titleEn`, `part`, `about`, and the “ ” counts in `l` and `i`.
- It asserts `l` line breaks equal to `t`'s, no line break in `i`, no `sc`, notes of 15–140 words (now 41–118), and the two "The print has" openings.

### Changes to units.json

| ln | field | before → after, and why | severity |
|---|---|---|---|
| 337 | n | "…are in Homer's list of Nereids (Iliad 18) and again at Aen. 5.826:" → "…are in Homer's list of Nereids (Iliad 18), and this line is Aen. 5.826 (where the print has 'Nisaee'):". The whole line recurs at Aen. 5.826, and Greenough spells the name differently there; a reader comparing the two would otherwise be puzzled. | style |
| 347 | i | "…from Chaos onward. While they were running the soft wool off on their spindles, held by her song, once more the lament of Aristaeus struck his mother's ears, and all of them sat stunned on their seats of glass;" → "…all the way back to Chaos. Held by her song, they were reeling the soft wool off their spindles when once again Aristaeus's cry of grief beat upon his mother's ears, and every one of them sat stunned on her seat of glass;". Read whole, the sentence followed a familiar version's shape and order ("from Chaos onward… while, charmed by…, they… again the grief of Aristaeus smote his mother's ears, and all… on their glassy…"). | style |
| 353 | n | "'calls you cruel by name', as in his complaint (321–332)." → "'calls you cruel by name', summing up the reproaches of his complaint (321–332), where the word itself is not used.". *crudelis* does not occur in 321–332, so "as in his complaint" was untrue as worded. | minor |
| 359 | i | "At once she commands… so that the young man may make his way in." → "At once she ordered… so that the young man might make his way in.". The narrative `i` around it (357 "answered", 360 "stood") is in the past. The present tense left a jolt between units. | style |
| 363 | i | "dazed by the vast movement of the waters… each in its own place," → "stunned by the huge heaving of the waters… each running apart in a different quarter,". Both phrases were close to a familiar version. "stunned" is `l`'s word for *stupefactus*. | style |
| 367 | i | "the Hypanis roaring among its rocks," → "the rock-strewn, clamorous Hypanis,". A familiar version has "Hypanis, roaring amid his rocks". | style |
| 371 | i | "on his bull's brow" → "on his bull's face". *vultu* is "face" (`l`, `n`), and "bull's brow" is a familiar version's wording. | style |
| 374 | i | "and Cyrene had heard the cause of her son's needless tears… towels with a close-clipped pile;" → "and Cyrene had been told of her son's needless weeping… towels with the nap trimmed short;". "the cause of" was not in the Latin, nor in `l` ("had learned of"). "close-clipped pile" was close to a familiar version's "close-cropped pile" and to our aeneid-008 "closely shorn". | minor |
| 378 | i | "some heap… and the altars flare" → "some heaped… and the altars flared". This continues the 374 English sentence, whose verbs are past ("poured… brought"). | style |
| 380 | i | "and his mother says," → "and his mother said,". The verbs are past through the scene. | style |
| 381 | i | "she prays to Ocean" → "she prayed to Ocean". The same reason. | style |
| 384 | i | "Three times she pours… and three times the flame leapt" → "Three times she poured… and three times the flame leapt". The sentence mixed present and past. | style |
| 401 | i | "I myself will lead you, when the sun has lit the fires of noon, when the grass is thirsty and the herds find the shade more pleasant, to the old man's secret retreat, where he takes himself, tired, out of the waves, so that you may fall on him easily as he lies asleep." → "I myself, when the sun has set the noonday heat ablaze, when the grass is thirsty and the shade is by now more to the herd's liking, will bring you to the old man's hiding-place, where he comes in tired from the sea to rest, so that you can set upon him easily as he lies asleep.". Read whole, the sentence tracked a familiar version step by step ("…the old man's retreat, whither he withdraws, weary, from the waves, so that thou mayst easily assail him as he lies asleep"). *iam gratior* is now kept ("by now more to… liking"). | style |
| 405 | n | "Elisions: 'variae eludent', 'atque ora', 'draco et'." → "Elisions: 'Verum ubi', 'variae eludent', 'atque ora', 'draco et'.". *Verum ubi* (405) elides and was missing from the list. | minor |
| 405 | i | "and a murderous tigress," → "and a black and deadly tigress,". `l` has "black" and `n` gives both senses of *atra*. `i` gave only the other one, so the layers disagreed. | style |
| 409 | i | "or melt away into thin water and be gone." → "or dissolve into thin water and vanish.". The old wording was close to a familiar version. | style |
| 415 | i | "So she speaks, and pours out… and with it she anointed" → "So she spoke, and poured out… and with it she anointed". The sentence mixed present and past. | style |
| 418 | n | "the second half of 420 repeats Aen. 1.161" → "420 after its first word repeats Aen. 1.161 (which has 'frangitur')". Everything but *cogitur* repeats it, which is more than "the second half" (drafter watch list: no "half-line" for the larger part of a line). | minor |
| 423 | i | "Here the Nymph sets… while she herself stays at a distance" → "Here the Nymph placed… while she herself stood off at a distance". This keeps the narrative past of 425–429. | style |
| 430 | i | "frolic" → "frolicked". It follows 429 "came". | style |
| 432 | i | "The seals lie down" → "The seals lay down". The same reason. | style |
| 433 | i | "…and the lambs whet the wolves' hunger with their bleating, sits down on a rock in their midst and goes over their number." → "…and the bleating of the lambs, once heard, sharpens the wolves' appetite, sat down on a rock in their midst and went over their number.". "the lambs whet the wolves' hunger with their bleating" is a familiar version's phrase. *auditis* is now rendered. The main verbs are made past; the simile stays in the present. | style |
| 440 | i | "changes himself" → "changed himself". It sits between 437 "rushed" and 443 "gave in". | style |

Counts for pass 1: **0 major, 4 minor, 19 style** (23 replacements).

`new-renderings.md`: the 405–408, 409–410 and 433–436 `i` cells were updated in place, and a "Reworded in review (pass 1)" line was added. All 10 rows match `units.json` (checked by script).

### Findings refused or kept (checked, no change)

- **Reading calls, all confirmed:**
  - 335 *carpebant* "spinning";
  - 337 *caesariem effusae* middle, with the four Nymphs of 336;
  - 341 *Oceanitides ambae* of Clio and Beroe only;
  - 343 *Asia* "Asian";
  - 345 *curam… inanem Vulcani*;
  - 355 *genitoris* as a title of honour;
  - 357 *Huic* with *ait*;
  - 360 *qua… inferret* purpose;
  - 371 *cornua* accusative of respect;
  - 375 *fletus inanes*;
  - 384 *Vestam* = the hearth-fire;
  - 386 *firmans animum* his heart, hedged;
  - 389 one picture of hippocamps;
  - 391–392 *veneramur* with two subjects;
  - 399 *capto* dative;
  - 400 *inanes* predicative;
  - 401 the comma after *ego* kept;
  - 406 *eludent* (you);
  - 407 *tigris* feminine;
  - 414 *videris* future perfect;
  - 416 *perduxit* "anointed" (L&S *perduco*, "spread over");
  - 427 *medium orbem hauserat*;
  - 429 inverted *cum*;
  - 432 *somno* dative, ablative named;
  - 437 *Cuius* objective genitive;
  - 443 *reperit* present;
  - 444 *locutus* (*est*);
  - 447 *est* "it is possible", *quicquam* inner accusative (*quicquam* as subject, "nor can anything deceive you", is also possible, and the `i` "no one can deceive you" sits between the two);
  - 448 *desine velle*;
  - 449 *hinc* kept as printed (a real word with good sense; no archived witness, so no variant is noted);
  - 449 *lapsis rebus* dative;
  - 450 *vi multa*.
- **334 `l` "were spinning" against `n` "were plucking".** The note goes on "of drawing wool out into thread", so the two agree. Kept.
- **357 `i` "answered her" placed before the speech.** *ait* follows the speech in the Latin, and English puts the verb of speaking first naturally. Kept.
- **387 `i` "sea-dark" for *caeruleus*** (`n` "sea-blue"). This is a fair `i` choice for a sea-god's colour. Kept.
- **446 `i` "Aristaeus answered"** for *At ille*. The name is supplied for clarity. Kept.
- **Framing and enclosing claims, all true:**
  - framing: 361 *curvata… unda*, 417 *dulcis… aura*, 421 *deprensis… nautis*;
  - enclosing: 353 *gemitu… tanto*, 357 *nova… formidine*, 395 *turpes… phocas*, 411 *formas… in omnes*, 431 *vasti… ponti*, 438 *defessa… membra*, 440 *suae… artis* and *omnia… miracula*, 445–446 *nostras… domos*, 450 *vi… multa*;
  - other placement claims: 345 *inanem* at the line end, 363 and 384 interlacing.
- **Elision lists.** All 48 units were checked join by join. The only miss was 405 *Verum ubi* (fixed above). The 343 hiatus *Ephyre atque* is correctly described as unelided.
- **Numbers.** These are right: four names (336), four objects of *mirans*, three *-que* (442), "only three of the changes" (440), two subjects (391).
- **Realia and cross-references, kept:**
  - in the Georgics and Eclogues: G. 1.383, 1.482, 1.492, 2.139, 3.306; Ecl. 4.10, 10.1;
  - in the Aeneid: Aen. 1.127, 1.161, 1.702, 3.142, 5.595, 5.826, 7.701;
  - in Homer: Iliad 1.70, 14.246, 18 (Nesaee, Spio, Thalia, Cymodoce, Clymene); Odyssey 4 and 8;
  - places: Pallene the westernmost peninsula of Chalcidice, Hypanis = the Bug, Carpathus between Crete and Rhodes;
  - the *carchesium* as Lewis & Short describes it.
- **Tense in the 430–436 block.** I considered keeping these as historic presents, but 429 "came" and 437 "had come" are past on both sides, so I made them past. In the simile, "drives" stays present, as a general truth.

### Scansion (all 120 lines hand-scanned)

I ran the scanner on every line (`scan030.py`, report only) and checked every syllable's quantity against the scanner's output, not just the costs. **The scanner is wrong in 17 lines. Only 4 of them were flagged COSTLY (341, 343, 407, 429). The drafter caught all 17**, and I confirm every one, though several of the drafter's syllable counts were off by one (noted per line).

I added 17 entries to `scan-fixes.json`, appended after G4.286 in line order, in the existing format and with their reasons. They were made by `fixes030.py`, which asserts for each entry:
- its words equal `WORD_RE` on the reading line;
- six feet, one ×, one ‖, a valid foot pattern, and the syllable count and pattern stated in the reason;
- it differs from the scanner's output.

Re-dumping the untouched file gave the same bytes.

`scancheck030.py` reproduces the build's scansion step on the reviewed units without writing anything:
- all 17 fixes apply;
- no UNRESOLVED or MISMATCH report remains;
- all 120 lines pass the validator's hexameter test.

The one report left is the COSTLY 2.0 at 336, where the scanner is right (below); it does not stop the build. **`build_virgil.py` was not run.**

| key | flagged? | reading |
|---|---|---|
| G4.338 | no (1.2) | Nē-sae \| ē Spī \| ō-quĕ Thă \| lī-ă-quĕ \| Cȳ-mŏ-dŏ \| cē-quĕ (15, S S D D D S), as Aen. 5.826. The drafter counted 16. |
| G4.341 | COSTLY 2.8 | *Clīō* two syllables, *ēt* long before B: Clī-ō \| qu(e) ēt Bĕ-rŏ \| ē sŏ-rŏr \| Ō-cĕ-ă \| nī-tĭ-dĕs \| ām-bae (16, S D D D D S). |
| G4.343 | COSTLY 3.0 | Hiatus *Ephyrē atque*: āt-qu(e) Ĕ-phy̆ \| rē āt \| qu(e) Ō-pĭs ĕt \| Ā-sĭ-ă \| Dē-ĭ-ŏ \| pē-ă (16, D S D D D S). |
| G4.354 | no (0.9) | *Cȳrēnē*, *sŏrŏr*, *tibī*: Cȳ-rē \| nē sŏ-rŏr \| īp-sĕ tĭ \| bī tŭ-ă \| māx-ĭ-mă \| cū-ră (16, S D D D D S). |
| G4.355 | no (0) | *Penei* two syllables by synizesis, long Pē-: trīs-tĭs Ă \| rīs-tae \| ūs Pē \| nei gĕ-nĭ \| tō-rĭs ăd \| ūn-dăm (15, D S S D D S). |
| G4.356 | no (0) | *lăcrĭmans*, *tē*, *crūdēlem*: stāt lă-crĭ \| māns ēt \| tē crū \| dē-lēm \| nō-mĭ-nĕ \| dī-cĭt (14, D S S S D S). |
| G4.376 | no (0) | *Cȳrēnē*, *mănĭbus*: Cȳ-rē \| nē mă-nĭ \| būs lĭ-quĭ \| dōs dānt \| ōr-dĭ-nĕ \| fōn-tēs (15, S D D S D S). |
| G4.385 | no (0) | *subiecta* with consonantal i: tēr flām \| m(a) ād sūm \| mūm tēc \| tī sūb \| iēc-tă rĕ \| lūx-ĭt (13, S S S S D S). The drafter counted 14 and gave the scanner 15; the counts are 13 and 14. |
| G4.388 | no (0) | *Prōteus* two syllables: cae-rŭ-lĕ \| ūs Prō \| teūs māg \| nūm quī \| pīs-cĭ-bŭs \| ae-quŏr (14, D S S S D S). The drafter counted 15. |
| G4.391 | no (0) | *Pāllēnēn*, *vĕnĕrāmur*: Pāl-lē \| nēn hūnc \| ēt Nym \| phae vĕ-nĕ \| rā-mŭr ĕt \| īp-sĕ (14, S S S D D S). The scanner placed no caesura. |
| G4.392 | no (0) | *Nēreus* two syllables: grān-dae \| vūs Nē \| reūs nō \| vīt nām \| qu(e) ōm-nĭ-ă \| vā-tēs (13, S S S S D S). The drafter counted 14. |
| G4.403 | no (0) | *sēcrēta*, *sĕnis*: īn sē \| crē-tă sĕ \| nīs dū \| cām quō \| fēs-sŭs ăb \| ūn-dīs (14, S D S S D S). |
| G4.407 | COSTLY 2.1 | *Fīĕt* two syllables: Fī-ĕt ĕ \| nīm sŭ-bĭ \| tō sūs \| hōr-rĭ-dŭs \| ā-tră-quĕ \| tī-grĭs (16, D D S D D S). |
| G4.422 | no (0.6) | *Prōteus*: īn-tūs \| sē vās \| tī Prō \| teūs tĕ-gĭt \| ō-bĭ-cĕ \| sāx-ī (14, S S S D D S). The drafter counted 15. |
| G4.429 | COSTLY 2.0 | *Prōteus*: cūm Prō \| teūs cōn \| suē-tă pĕ \| tēns ē \| flūc-tĭ-bŭs \| ān-tră (14, S S D S D S). The scanner's Prŏ-tĕ-ŭs also scans here, but 388 allows only Prō-teus. |
| G4.444 | no (0.3) | *sēsē*, *rĕdit*: īn sē \| sē rĕ-dĭt \| āt-qu(e) hŏ-mĭ \| nīs tān \| d(em) ō-rĕ lŏ \| cū-tŭs (15, S D D S D S). |
| G4.447 | no (0.6) | vocative *Prōteu* two syllables: scīs Prō \| teū scīs \| īp-sĕ nĕ \| qu(e) ēst tē \| fāl-lĕ-rĕ \| quīc-quām (14, S S D S D S). The drafter counted 15. |

**336 (COSTLY 2.0): the scanner is right**, so no entry. The line scans Drȳ-mō \| quē Xān \| thō-quĕ Lĭ \| gē-ă-quĕ \| Phy̆l-lŏ-dŏ \| cē-quĕ (S S D D D S). The metre requires a long first syllable for *Drymo*, the line's opening syllable, and the 334 note gives *Drȳmō*.

**Watch-list features, checked by hand and right in the scanner:**
- Greek *eu*: 368 *Ĕnīpeus* (eu one syllable, sixth foot).
- *Ae-*: 380 *Maeŏnĭī*.
- Consonantal i or u: 385 *subiecta* (fixed above); 422 *ōbice*; 429 *consuēta*; 372 *pīnguĭa*.
- Hiatus: only 343.

**Also confirmed by hand (no entry):**
- 335 *hy̆ălī*; 339 *Cȳdīppē*, *Ly̆cōrĭăs*, *ēt* before fl;
- 345 *Cly̆mĕnē*; 347 *ā… Chăō*; 348 *fūsīs*; 350 *sĕdīlibus*;
- 359 and 381 *ăĭt* with -it long by position before *Simul*;
- 367 *Phāsim*, *Ly̆cum*; 369 *Ănĭēna*; 370 *Căīcus*;
- 372 *Ērĭdănus*, *alius pēr* (position);
- 379 *Panchaeīs*; 390 *Ēmăthĭae*; 404 *adgrĕdĭārĕ*;
- 408 *lĕaena*; 410 *tĕnŭēs*; 418 *vēnit*;
- 421 *ōlim*, *stătĭō*; 425 *Sīrius*;
- 437 *ōblāta* (ob- long before l across the prefix); 449 *vēnimus*.

## Pass 2

I re-read all 48 units from scratch against the same list, as if someone else had written them, and gave the 23 pass-1 changes the same scrutiny. I checked labels, elision lists (join by join again), cross-references, `t`→`l`, `l`↔`i`↔`n`, and echoes: every `i` sentence was read whole against memory of the familiar versions, against the drafter's own avoided phrasings in `new-renderings.md`, and against aeneid-039, aeneid-002, aeneid-008 and aeneid-018 for the shared lines. Note lengths are now 41–118 words. No modern translation was opened.

The script was `/tmp/claude-0/-home-user-Lectorium/f2244793-3f38-5c3d-af3d-b366ff4c1189/scratchpad/edit030p2.py`. It makes exact replacements, each asserted once; re-dumping the untouched file gave the same bytes. It asserts that `t`, `ln`, `v`, `p` and the top-level fields are unchanged, that the line breaks and “ ” counts are unchanged, that there is no `sc`, that notes are 15–140 words, and that the two "The print has" openings are still there.

### Changes to units.json

| ln | field | before → after, and why | severity |
|---|---|---|---|
| 333 | n | "'thalamo' — 'in her chamber', an ablative of place without a preposition; … 'sub fluminis alti' — 'beneath the deep river', where she lives…" → "'thalamo sub fluminis alti' — 'in her chamber beneath the deep river': 'sub' follows 'thalamo', the noun it governs, and 'fluminis alti' is a genitive with it, 'the deep river's chamber'; she lives at its source (319–322). 'thalamus' is…". The old note called *thalamo* an ablative without a preposition and paired *sub* with a genitive. In fact *sub* governs *thalamo* (anastrophe). Missed in pass 1. | minor |
| 374 | n | "the half-line repeats Aen. 1.702, at Dido's banquet." → "377 after its first word repeats Aen. 1.702 (which has 'expediunt'), at Dido's banquet.". 377 differs from Aen. 1.702 only in its first word (*germanae*/*expediunt*). This is the same fault pass 1 fixed at 420 (drafter watch list). | minor |
| 386 | i | "With this omen to steady his heart, she herself began:" → "Steadying his spirit with this omen, she herself began:". Read whole, it had a familiar version's shape ("With this omen to strengthen his heart, she thus begins"). The reading call (his spirit) is kept. | style |
| 418 | i | "…at times the safest of moorings for sailors caught by a storm;" → "…a mooring where sailors overtaken by bad weather have at times found the surest shelter;". This was close to the drafter's own avoided "a haven safest for storm-caught sailors". | style |
| 422 | i | "Inside it Proteus shelters behind the barrier of a massive rock." → "Inside it Proteus keeps himself hidden behind a huge rock that bars the way.". Nearly word for word a familiar version ("Proteus shelters himself behind the barrier of a huge rock"). | style |
| 437 | i | "Since the chance at him had come to Aristaeus, he barely let the old man lay down his tired limbs before he rushed on him with a great shout and caught him in manacles where he lay." → "Now that the chance was his, Aristaeus scarcely gave the old man time to settle his tired body before he charged with a great cry and clapped manacles on him as he lay.". Read whole, the sentence tracked a familiar version step by step ("Since Aristaeus had the chance…, scarce allowing the old man to lay his weary limbs to rest, he rushes on him with a loud shout…"). | style |
| 446 | i | "no one can deceive you in anything;" → "there is no deceiving you in anything;". This was close to the drafter's own avoided "nor can anyone deceive you". The new wording also follows `l`'s "it is possible" reading of *est* more closely. | style |

Counts for pass 2 (units): **0 major, 2 minor, 5 style**.

`new-renderings.md`: the 418–421 and 446–448 `i` cells were updated, and the "Reworded in review" line now covers pass 2. All 10 rows match `units.json` (checked by script).

**Totals (units, both passes): 0 major, 6 minor, 24 style.**

### Re-checked and kept (units)

- **The pass-1 changes.** None introduced an error:
  - the 347, 363, 367, 371, 374 and 401 rewordings;
  - the past-tense passes at 359, 378–384, 415, 423 and 430–440 (the simile stays present);
  - the 337 note on Aen. 5.826 / *Nisaee*, which I checked against aeneid-039;
  - the 353 note;
  - the 405 elision list;
  - the 418 note on Aen. 1.161, which I checked against aeneid-002.
- **The shared lines.** 352 is distinct from aeneid-002 ("raised his untroubled head from the top of the waves"). 377 is distinct from aeneid-008 ("towels of closely shorn wool"). 420 is distinct from aeneid-002 ("shatters and divides into the deep-set bays"). 427 is distinct from aeneid-018 ("the grass withered").
- **Elision lists.** All 48 units were rechecked, and none was missed. Across line ends: 365–366 *aquarum / omnia*, 343–344 and others. There is no synaphoea, and none is claimed.
- **Considered and left:**
  - 351 `i` "golden head above the surface of the water" (literal *summa… unda*);
  - 360 `i` (the Latin's own order);
  - 430 `i` "far and wide" (common English);
  - 450 `i`.
- **Not mentioned in notes, so no claim to check:** 334 *Eam* and 430 *eum* (one syllable or two; both scan). The scanner takes two, and nothing depends on it.
- **Speech marks, rechecked:** “ and ” in the 353 unit; 357 and 380 each within their unit; 387 “ to 411 ”; 445; 446 “ to 448 ”. The 386 note "speaks to the end of 414" is right.

### Scansion (pass 2)

I rechecked all 17 `scan-fixes.json` entries for G4.333–452 against their lines: each one's syllable count, the quantity of every syllable, the foot division, the foot pattern stated in the reason, and the caesura position. All are correct, and none was changed:
- 338 (15, SSDDDS); 341 (16, SDDDDS); 343 (16, DSDDDS);
- 354 (16, SDDDDS); 355 (15, DSSDDS); 356 (14, DSSSDS);
- 376 (15, SDDSDS); 385 (13, SSSSDS); 388 (14, DSSSDS);
- 391 (14, SSSDDS); 392 (13, SSSSDS); 403 (14, SDSSDS);
- 407 (16, DDSDDS); 422 (14, SSSDDS); 429 (14, SSDSDS);
- 444 (15, SDDSDS); 447 (14, SSDSDS).

I also reran the scanner (`scan030.py`) and read its output for the other 103 lines syllable by syllable. Its quantities are right in every one: 368 *ē-rumpit*, 372 *pinguia*, 380 and 381 *ăĭt*/*Maeŏnĭī*, 402 *pecorī*, 404 *adgrediāre*, 415 *ăĭt*, 418 *vēnit*, 437 *Cuius*/*oblata*, 441 *mīracula*, 442 *lĭquentem*, 449 *ōracula*. No entry is needed.

### gloss.json (Sonnet glosser: 110 novel forms, 24 under `__broaden__`)

I checked every entry against the lines, the reviewed `l`/`n` and `known-forms.json`: lemma, quantities, parse, agreement and construction. I also checked every known form against each place it occurs in this part. Every novel form is keyed (110/110, no extras), and every novel entry is 230 characters or fewer. Every `__broaden__` value begins with the existing entry verbatim (asserted).

The edits were made by `/tmp/claude-0/-home-user-Lectorium/f2244793-3f38-5c3d-af3d-b366ff4c1189/scratchpad/gloss030p2.py`. It makes exact replacements, each asserted once, and writes with `json.dumps(ensure_ascii=False, indent=1)`; re-dumping the untouched file gave the same bytes.

**Corrections to novel entries (17):**

| form | change and why | severity |
|---|---|---|
| auditisque | "ablative absolute with balātibus: 'the bleatings heard'" → "with balātibus, abl. of means: 'by their bleatings, once heard'". The bleatings are the lambs' own, the instrument of *acuunt*, as the 433 note has it. This is not an ablative absolute (glosser watch list). | minor |
| divum | "deus, -ī (m.) — god (gen. pl., contracted poetic form = deōrum…)" → "dīvus, -ī (m.) — god (gen. pl., old form = dīvōrum, of the gods)". *dīvum* is from *dīvus*; *deum* is the gen. pl. of *deus*. | minor |
| effluit | "efflūō" → "effluō". A false macron: *fluo* has a short u. | minor |
| enipeus | "Ēnīpeus" → "Enīpeus". Ἐνιπεύς has a short E (the 367 note gives Ĕnīpeus, and the scan has ĕ). | minor |
| liquentem | "liquor, -ī (also liqueō, -ēre) — to flow, be liquid" → "liqueō, -ēre, licuī — to be liquid, flow; liquēns, flowing". 442 scans *lĭquentem*, the participle of *lĭqueo*; the deponent *līquor* has a long ī. | minor |
| lycorias | "Lȳcōriās" → "Lycōrias". The y is short (the 337 note gives Ly̆cōrias), and so is the final -as in 339. | minor |
| phocas | "(acc. pl., Greek -as, with turpēs)" → "(acc. pl., with turpēs)". -ās is the ordinary first-declension accusative, not a Greek ending. | minor |
| proteus | "(nom. sg.; in apposition to vātēs at 387)" → "(nom. sg., two syllables; in apposition to vātēs, or subject: Prōteus tegit, Prōteus … ībat)". The entry covered only 388; at 422 and 429 the form is the subject. "387" was also a wrong line number: *Proteus* is in 388. | minor |
| speluncisque | "(abl. pl., with in understood from the preceding phrase)" → "(abl. pl., with clausōs: lacūs spēluncīs clausōs, lakes shut in caves)". No *in* precedes it, and the ablative goes with *clausos*. | minor |
| clioque | "Clio, a Nereid" → "Clio, an Oceanid (not the Muse)". The line itself calls her and Beroe *Oceanitides ambae*. | minor |
| clymene | "Clymene, an Oceanid" → "Clymene, a Nymph (in Homer a Nereid)". This keeps it consistent with the 345 note. | style |
| drymoque, xanthoque, ligeaque, phyllodoceque, cydippeque, lycorias, ephyre | "…, a Nereid" → "…, a Nymph, one of Cyrene's sisters". None of these is in Homer's Nereid list. Virgil calls them only *Nymphae* and *germanae* (377), and the notes do the same. Xantho is an Oceanid in Hesiod, if memory serves. Counted as 6 entries; *lycorias* is counted above. | style |

**`__broaden__` changes (12), 4 to the glosser's and 8 new:**

| form | change and why | severity |
|---|---|---|
| piscibus | Removed. The glosser added "also dat. pl. (… the sea for the fishes)", which contradicts the 387 note: *piscibus* goes with *curru* as means, "with fishes and a chariot", one picture. The existing entry "(abl. pl.)" already covers this. | minor |
| eridanus | " · also subject of effluit, the river Po as river-god" → " · also nom. sg., the river-god with a bull's face (aurātus … Ēridanus)". The subject of *effluit* is *alius… amnis*, not *Eridanus*. | minor |
| fusis | The added reading was shortened: " · also fūsus, -ī (m.) spindle, abl. pl. (fūsīs, with the spindles, abl. of means)" → " · also abl. pl. (fūsīs, with the spindles)". The old entry already names *fūsus* "spindle". 256 → 217 characters. | style |
| est | The added reading was trimmed to " · also + inf., it is possible (neque est tē fallere)". It is 304 characters, over 230 only because the old entry (251) is kept whole. | style |
| exsultans (new) | " · also f. nom. sg. (gēns ūmida … exsultāns)". The old entry is m. only; *gens* is feminine (431). | minor |
| exterrita (new) | " · also f. voc. sg. (Ō … exterrita)". 353 is vocative, as the note says. | minor |
| glauco (new) | " · also n. abl. sg. (lūmine glaucō, with a grey-green light)". The old entry is m. (*amictu*); *lumen* is neuter (451). | minor |
| motu (new) | " · also abl. of cause (ingentī mōtū stupefactus…)". The old entry says "of respect", which does not fit 365. | minor |
| nam (new) | " · also before an interrogative, then? (nam quis tē … iussit?)". The old entry covers only *nam* after the interrogative (445; the note likens it to *quisnam*). | minor |
| prospiciens (new) | " · also f. nom. sg. (Arethūsa … prōspiciēns)". The old entry is m. only (352). | minor |
| reponunt (new) | " · also to set out, serve (plēna repōnunt pōcula)". "Put back, lay away, store, replace" does not cover 378 (the note says "set out"). | minor |
| subiecta (new) | " · also thrown up, shooting upward (flamma … subiecta)". The old sense, "thrown under… lying under", is not 385's. | minor |

Counts for the glossary: **0 major, 20 minor, 9 style** (29 changes: 17 to novel entries, 12 to `__broaden__`).

**The glosser's doubts:**
- *lapsis*: dat. pl. with *rebus*, as the 448 note has it. Kept; the note names the ablative absolute too.
- *piscibus*: the broadening is removed (above).
- *aniena*: n. nom. pl. with *fluenta*, in the *unde* clause with its verb understood. Right; kept.
- *auratus*: m. nom. sg. with *Eridanus*, *cornua* acc. of respect. Right; kept.
- *liquentem*: corrected (above).
- *tegeret*: impf. subj. in the *cum* clause. Right; kept.
- *emathiae*: gen. sg. with *portus*. Right; kept.
- *est*, *fusis*: shortened (above).

**Checked and kept:**
- **The other novel entries, among them:**
  - *aque* (ab + -que), *adgrediare*, *adolescunt* (with the note's sense);
  - *capiendus* (dat. of agent);
  - *confidentissime*, *correptum* (with understood *eum*);
  - *deprensis*, *eam* (postponed *circum*), *excidet*, *exesi*;
  - *firmans* (f., with *ipsa*), *fucata* (n. acc. pl. with *vellera*), *horribilemque*;
  - *inferret* (relative clause of purpose), *latere* (postponed *in*);
  - *mirans*, *pallenen*, *penei*, *quanto*, *reperit* (present);
  - *saturo*, *sitientes*, *trahantur*, *vinclisque*, *vultu*.
- **The other 20 broadenings** are correct: *colore*, *effusae*, *pictis*, *arethusa*, *milesia*, *curvata*, *cyrene*, *summum*, *ventura*, *turpes*, *expediat*, *inanes*, *contende*, *incepto*, *liquidum*, *dulcis*, *olim*, *vasti*, *torrens*, *feram*.
- **Known forms whose existing entries already cover every use here:**
  - *ardentem* (f. acc. with *Vestam*, covered);
  - *atraque*, *flamma* (nom.), *mutato* (abl. abs.), *quis*, *quo*, *quae*, *senem*, *soror* (nom. and voc.), *sorores* (acc.), *sonans* (m.), *talis* (m. nom.), *tenacia*, *violentior*.
- **Two known entries carry a false "Greek" label:** *phocae* ("nom. pl., Greek form") and *nymphasque* ("acc. pl., Greek -as"). The endings are ordinary Latin. They were not changed here, since `__broaden__` only adds; listed below for the glossary owner.

## For QUESTIONS.md

- **Reading calls, for the owner to overrule:**
  - 386 *firmans animum*: Aristaeus's heart (Cyrene's own named in the note);
  - 407 *atra tigris* "black" (with "deadly" also in `i`);
  - 447 *neque est te fallere quicquam*: *est* "it is possible", *quicquam* an inner accusative (subject reading possible);
  - 449 *hinc* kept as printed (some editions are thought to read *huc*; no witness archived, not noted);
  - 449 *lapsis rebus* dative; 450 *vi multa* "with a great effort";
  - 355 *Penei* two syllables by synizesis;
  - 343 hiatus *Ephyrē atque*;
  - 336 *Drȳmo* with its first syllable long, from the metre.
- **Missing marks (rule-5 additions if the owner confirms Greenough's page):** 347 *amores* (full stop), 368 *Enipeus* (comma), 406 *ferarum* (stop before capital *Fiet*), 447 *quicquam* (stop before *sed*). `t` as archived; `l`/`i` supply them; the notes say so.
- **Corrections list:** G4.336 *Drymoque* and G4.387 *Carpathio* added (run decision, confirmed in review).
- **Scanner watch list, added:**
  - 17 errors in 120 lines, only 4 flagged.
  - Greek *eu* split in *Proteus*/*Proteu* (388, 422, 429, 447) and *Nereus* (392).
  - Wrong natural quantities at cost 0 in 354, 356, 376, 391, 403 and 444 (*Cȳrēnē* twice, *tē*, *crūdēlem*, *Pāllēnēn*, *sēcrēta*, *sēsē*).
  - *Penei* not contracted (355).
  - *subiecta* (385, as G3.381).
  - *Clio* and *Fiet* run into one syllable (341, 407).
  - *Ephyre* elided where Virgil keeps the hiatus (343).
  - Greek names with long vowels shortened in 338 (as Aen. 5.826).
- **Drafter watch list, added:**
  - Count syllables from the foot pattern (D = 3, S = 2, sixth foot 2): five hand-scan counts were off by one (385, 388, 392, 422, 447; 338 also).
  - Check the elision list against every line, including the first line of the unit (405 *Verum ubi*).
  - Don't say "the second half" for a repeated line that differs only in its first word (420).
  - Don't attribute to a passage a word it does not use (353 "as in his complaint").
  - Keep one tense for the narrative `i` within a scene, and never mix tenses inside one `i` sentence (359, 378–384, 415, 423, 430–440).
  - Read each `i` sentence whole in a famous passage: echoes were found at 347, 363, 367, 374, 401, 409 and 433, beyond the ones the drafter had already avoided; pass 2 found more at 386, 422 and 437.
  - An `i` must not keep a phrase the drafter listed as avoided (418 "safest… for sailors caught by a storm", 446 "no one can deceive you").
  - Check "the half-line repeats" claims against the whole line (377, as 420).
  - A postponed preposition is still a preposition: don't call its noun an ablative without one (333 *thalamo sub*).
- **Glosser (Sonnet) watch list, added:** an ablative called absolute that is not (*auditis*); false macrons (*efflūō*, *Ēnīpeus*, *Lȳcōriās*); "Greek -as" for an ordinary first-declension *-ās*; *divum* given under *deus*; a deponent lemma that does not fit the scansion (*liquentem*); a parse that covers only one of the form's places (*proteus*); "Nereid" for Nymphs the line calls Oceanids (*Clio*); a broadening that contradicts the note (*piscibus*); 8 broadenings missed (*exsultans*, *exterrita*, *glauco*, *motu*, *nam*, *prospiciens*, *reponunt*, *subiecta*). 29 changes for 134 entries; kept on Sonnet with review.
- **For the glossary owner:** existing entries *phocae* ("Greek form") and *nymphasque* ("Greek -as") carry a false label (the endings are Latin).
