# virgil-030 (G. IV.333–452): drafter's notes

48 units. The paragraphs are at 333, 387 and 415. make_units.py sets `p: true` on each, and no unit crosses one. The cuts are listed at
the head of draft.py. `t` is cut by virgil_lib.cut, and no `sc` is written. `titleEn` and `part` carry "G. IV.333–452". make_units.py
printed no SPEAKER, CROSSES, LINE COUNT or TOO LONG warning. Notes run from 41 to 118 words. Every unit ends at a mark. Two units are
five lines long, 347–351 and 363–367. Long periods are split at commas:
- the Nymph catalogue 334–344, at *Phyllodoceque,* (336) and *labores,* (340);
- the rivers 363–373, at *locis,* (367) and *Caicus,* (370).

347–351 has to run to *obstipuere;* because the print has no mark after *amores* (347), so no unit can end there. The other option
was 347–349 *devolvunt,* followed by 349–351. I rejected it because it would cut the *dum* clause off from its main clause.

## Print issues, for the run to decide

### Proposed emend.json entries (rule 5b). Not added: the drafter may not edit emend.json.
```json
  {
   "ref": "G4.336",
   "part": "virgil-030",
   "print": "drymoque",
   "read": "Drymoque",
   "why": "misprint: lower case for the name (Drymo, first of a list of Nymphs' names, all capitalised)"
  },
  {
   "ref": "G4.387",
   "part": "virgil-030",
   "print": "Carphatio",
   "read": "Carpathio",
   "why": "misprint: letters out of place (Carpathium, Aen. 5.595; L&S Carpathius); the metre is the same"
  }
```
- **336 *drymoque***: the print has the name in lower case at the head of a list of four names, where the other three are
  capitalised. This is the same kind of slip as G. 2.383 *thesidae* and 2.494 *panaque*, both already in the list. Only one
  reading is possible. The 334 unit's note already opens: "The print has 'drymoque' (336) in lower case, a misprint for the name
  'Drymoque', corrected here." `l` and `i` read "Drymo".
- **387 *Carphatio***: no such word exists. Greenough prints *Carpathium* at Aen. 5.595, Lewis & Short gives *Carpathius*, and
  the Carpathian sea lies round Carpathus. Only one reading is possible, and the scansion is the same either way. The 387 note
  already opens: "The print has 'Carphatio', with the h out of place, a misprint for 'Carpathio' (as 'Carpathium', Aen. 5.595),
  corrected here." `l` and `i` read "Carpathian".
- If the run adds both entries, it re-runs packet.py and make_units.py; nothing else changes. If the run declines either one, the
  first sentence of that note must change to say the print is kept.

### Missing marks (README rule 5 candidates). Not added: Greenough's page cannot be confirmed, as at G. 1.144, 2.149, 3.114.
`l` and `i` supply each mark, and the note on each unit says so ("The print has no mark after …; the English supplies …").
- **347 *amores*** has no mark where the sentence ends. *Carmine quo* (348) is a connecting relative that starts a new sentence;
  its small c follows Greenough's usual habit after a stop. The English supplies a full stop.
- **368 *Enipeus*** has no comma before the second *unde* (369), although the *unde* clauses form a series. The English supplies
  a comma.
- **406 *ferarum*** has no mark where the sentence ends, before capital *Fiet* (407). The English supplies a full stop. The cut
  does not depend on it: 405–408 ends at *leaena,*.
- **447 *quicquam*** has no mark before *sed* (448), where the clause ends. The English supplies a semicolon.

None of these blocks the build: no unit ends at one of them, and no section ends at one.

### Not misprints (the edition's spellings or real forms)
These are kept and not noted as errors:
- *adolescunt* (379), *adolesco* in the sense "be kindled";
- *adgrediare* (404);
- *vinclis*/*vincla* (396, 409, 412);
- *divum*, *deum* (347, 358, 448);
- *Nesaee* (338, printed *Nisaee* at Aen. 5.826);
- *reperit* (443), the present;
- *exsultans* (431).

*hinc* (449) is a real word with a good sense ("from here", echoing *hinc* at 446), so it is kept as a reading. See the reading
calls.

## Speech marks
`t` carries the archive's marks.
- Arethusa, 353–356, in one unit (353), which opens with “ and closes with ”.
- Cyrene, 358–359, inside the 357 unit. `l` and `i` open and close inside the unit, around *duc… tangere*.
- Cyrene, 380–381, inside the 380 unit, the same way.
- Cyrene, 387–414: “ on the 387 unit and ” on the 411 unit. The units between carry no marks.
- Proteus, 445–446, in one unit (445).
- Aristaeus, 447–449: “ on the 446 unit (which begins with the narrative *At ille:*) and ” on the 448 unit (which ends with the
  narrative *Tantum effatus.*).

Proteus's prophecy begins at 453, in the next part. I checked by script that “ and ” appear in `l` and `i` exactly where they
appear in `t`.

## Reading calls, for the reviewer to check
- 335 *carpebant* "were plucking, spinning" (drawing out the wool). 348–349 *fusis* "with the spindles", taken as an ablative.
- 337 *caesariem effusae* is a passive participle with a middle sense and an accusative object, and goes with the four Nymphs of
  336.
- 341 *Oceanitides ambae* applies to Clio and Beroe only.
- 343 *Asia Deiopea* is "Asian", from the Asian meadow of the Cayster (G. 1.383; Āsia as in Aen. 7.701).
- 345–346 *curam… inanem Vulcani*: Vulcan's useless watch over Venus. The note names Odyssey 8 (Demodocus).
- 355 *Penei genitoris*: *genitor* is read as a title of honour for the river-god (compare *pater Tiberinus*), with no claim about
  genealogy.
- 357 *Huic* is dative with *ait*, meaning Arethusa.
- 360 *qua… inferret* is a relative clause of purpose.
- 371 *gemina auratus… cornua* is an accusative of respect. River-gods are horned.
- 375 *fletus inanes* "needless tears", because she can help him. 375 *cognovit* "learned of".
- 384 *Vestam* stands for the hearth-fire.
- 386 *firmans animum* is taken as her son's spirit; the note says it could be her own. This is a real choice, and `i` says "his
  heart".
- 389 *piscibus et… curru… equorum* is one picture: hippocamps, horse in front and fish behind.
- 391–392 *hunc et Nymphae veneramur et ipse… Nereus*: two subjects with a first-person plural verb ("we Nymphs").
- 399 *capto*, the dative of the participle, "on him when caught".
- 400 *circum haec* "around these (chains)". *inanes* is predicative.
- 401 The print has a comma after *ego*, before *te*. It is kept, and `l` keeps it ("I myself, you, …").
- 406 *eludent* has an understood object "you", shown as "(you)" in `l`.
- 407 *atra tigris* is feminine, "a black tigress". The note adds that *ater* can also mean "deadly", and `i` has "murderous".
- 414 *videris* is a future perfect; the note says the perfect subjunctive has the same form. *tegeret* is the imperfect
  subjunctive in a *cum* clause.
- 416 *perduxit* "anointed, spread over".
- 417 *illi* is a dative of reference.
- 418 *venit* is the perfect *vēnit* (required by the metre).
- 427 *medium… orbem hauserat* "had used up half his circuit", meaning midday.
- 429–430 *cum… ibat* is an inverted *cum* with the indicative.
- 432 *somno* is a dative of purpose; the ablative is named.
- 435 *auditis… balatibus* is called an ablative only, with no subtype, and the note describes the sense.
- 437 *Cuius*: a connecting relative used as an objective genitive with *facultas*.
- 443 *reperit* is the present (the perfect is *repperit*; *rĕpĕrit* fits the metre).
- 444 *locutus* is a perfect with *est* understood, not a participle taken up by *inquit*. The *atque* joins it to *redit*.
- 447 *neque est te fallere quicquam*: *est* means "it is possible", and *quicquam* is an inner accusative.
- 448 *desine velle* "stop wishing (to deceive me)".
- 449 *hinc* "from here" is kept as printed. The note says it echoes *hinc* at 446. I believe some editions print *huc*, but this
  comes from memory and could not be checked against an archived witness, so the note does not mention it.
- 449 *lapsis… rebus* is a dative of advantage; the ablative absolute is named.
- 450 *vi… multa* "with great effort", meaning he speaks only under compulsion.

## Outside claims, kept general
- Wool of Miletus prized (G. 3.306).
- Homer's list of Nereids, Iliad 18, which has Nesaee, Spio, Thalia, Cymodoce and Clymene. The same names are in the aeneid-039
  note.
- Lucina, goddess of childbirth (Ecl. 4.10).
- Arethusa a former huntress (the line's *positis… sagittis*) and the spring-nymph of Ecl. 10.1.
- Ares and Aphrodite in Odyssey 8.
- The old idea of rivers rising from waters under the earth (stated generally, no author named).
- Places: Phasis in Colchis; Lycus, a name shared by several rivers of Asia Minor; Enipeus in Thessaly; Anio joining the Tiber
  above Rome; Hypanis = the Bug in Scythia; Caicus in Mysia; Eridanus = the Po (G. 1.482).
- River-gods shown horned.
- Panchaia, a land of incense (G. 2.139).
- Maeonia = Lydia.
- *carchesium*, the cup shape as Lewis & Short gives it.
- Ocean the origin of all things (Iliad 14.246).
- Carpathian sea between Crete and Rhodes.
- Proteus and Menelaus in Odyssey 4, with the seals at noon and the counting.
- Emathia = Macedonia (G. 1.492). Pallene, the westernmost peninsula of Chalcidice.
- Nereus, father of the Nereids.
- Calchas's knowledge of the three times (Iliad 1.70).
- Sirius rising in high summer.
- *Indi* used loosely.

## References checked
In source/virgil-greenough.json: G. 1.383–384 (*Asia… prata Caystri*), G. 1.482, G. 1.492, G. 2.139, G. 3.306, Ecl. 4.10,
Ecl. 10.1, and G. 4.317–332.

In ../aeneid/source/aeneid-greenough.json: Aen. 5.595 (*Carpathium*), 5.826, 1.127, 1.161, 1.702, 3.142 and 7.701 (from its
scan-fix).

For the lines shared with the Aeneid, our published English was read word by word, and `l` and `i` here are phrased differently:
- aeneid-039 for 5.826;
- aeneid-002 for 1.127 and 1.161;
- aeneid-008 for 1.702;
- aeneid-018 for 3.142.

## Advisory
None. This part has no violence beyond Proteus being seized and chained, and no sexual content: the loves of the gods at 345–347
and Mars and Venus are mentioned only by name.

## Scansion (for the reviewer; nothing written to scan-fixes.json)
I ran scan_latin.scan_line on all 120 lines (report only) and scanned every line by hand. Proposed hand scansions:

**Flagged lines**
- **336** (COSTLY 2.0): the scanner is right. Drȳ-mō | quē Xān | thō-quĕ Lĭ | gē-ă-quĕ | Phy̆l-lŏ-dŏ | cē-quĕ (S S D D D). *-que*
  is long by position before X, and *Lĭgēa* has ē from ει. The first syllable of *Drymo* has to be long.
- **338** (COSTLY 1.2): wrong quantities. Nē-sae | ē Spī | ō-quĕ Thă | lī-ă-quĕ | Cȳ-mŏ-dŏ | cē-quĕ (S S D D D, 16 syllables),
  with Spīō, Thălīa and Cȳmŏdŏcē as at Aen. 5.826 (its scan-fix). The scanner shortened Spi-o and lengthened -que and -a.
- **341** (COSTLY 2.8): wrong count. Clī-ō | qu(e) ēt Bĕ-rŏ | ē sŏ-rŏr | Ō-cĕ-ă | nī-tĭ-dĕs | ām-bae (S D D D D, 16 syllables).
  *Clio* has two syllables, Κλειώ; *et* is long by position before B. The scanner ran *Clio* into one syllable.
- **343** (COSTLY 3.0): āt-qu(e) Ĕ-phy̆ | rē āt | qu(e) Ō-pĭs ĕt | Ā-sĭ-ă | Dē-ĭ-ŏ | pē-ă (D S D D D, 16 syllables).
  - *Ephyrē* keeps its long ē in hiatus before *atque*, in the second foot. This is a Greek hiatus, like G. 1.437.
  - *atque* is elided into *Ephyre* and into *Opis*. *Ōpis* comes from Ὦπις, *Āsia* has a long A (Aen. 7.701), and *Dēĭŏpēa*
    has five syllables.
  - Eliding *Ephyre* leaves *pĭs* at the head of a foot, so the line will not scan. The scanner lengthened *phy*.
- **407** (COSTLY 2.1): Fī-ĕt ĕ | nīm sŭ-bĭ | tō sūs | hōr-rĭ-dŭs | ā-tră-quĕ | tī-grĭs (D D S D D, 16 syllables). *fīet* has
  two syllables, ī before a vowel in *fio*. The scanner made *Fiet* one syllable.
- **429** (COSTLY 2.0): cūm Prō | teūs cōn | suē-tă pĕ | tēns ē | flūc-tĭ-bŭs | ān-tră (S S D S D, 14 syllables). *Proteus* has
  two syllables (Greek eu, as 388 requires), and *consueta* has a consonantal u. The scanner read Prō-tĕ-ŭs as three syllables.
  That also fits the metre, but 388 needs two syllables, so I propose two here for consistency.

**Unflagged errors I believe the scanner makes** (cost shown)
- **354** (0.9): Cȳ-rē | nē sŏ-rŏr | īp-sĕ tĭ | bī tŭ-ă | māx-ĭ-mă | cū-ră (S D D D D, with *tibī* long). *Cȳrēnē* is long in
  every syllable (as 376). The scanner made *re* and *ne* short and *so* long.
- **355** (0): trīs-tĭs Ă | rīs-tae | ūs Pē | nei gĕ-nĭ | tō-rĭs ăd | ūn-dām (D S S D D, 15 syllables). *Penei* has two
  syllables by synizesis, and *Pēnēus* has long e's (*Pēnēia*, 317). The scanner read Pĕ-nĕ-ī as three short syllables
  (16 syllables).
- **356** (0): stāt lă-crĭ | māns ēt | tē crū | dē-lēm | nō-mĭ-nĕ | dī-cĭt (D S S S D, 14 syllables). The pronoun *tē* is long,
  and *crūdelem* and *nōmine* have long first syllables. The scanner had *cri* long and *te* and *cru* short.
- **376** (0): Cȳ-rē | nē mă-nĭ | būs lĭ-quĭ | dōs dānt | ōr-dĭ-nĕ | fōn-tēs (S D D S D). The scanner had Cȳ-rĕ-nĕ and long
  *ma-ni*.
- **385** (0): tēr flām | m(a) ād sūm | mūm tēc | tī sūb | iēc-tă rĕ | lūx-ĭt (S S S S D, 14 syllables). *subiecta* has a
  consonantal i after the prefix, so *sub-* is long by position. The scanner read su-bi-ec-ta (15 syllables).
- **388** (0): cāe-rŭ-lĕ | ūs Prō | teūs māg | nūm quī | pīs-cĭ-bŭs | āe-quŏr (D S S S D, 15 syllables). *Prōteus* has two
  syllables, with Prō long (Πρω-). The scanner made Prŏ-tĕ-ŭs three syllables with a short Pro (16 syllables).
- **391** (0): Pāl-lē | nēn hūnc | ēt Nym | phāe vĕ-nĕ | rā-mŭr ĕt | īp-sĕ (S S S D D). *Pāllēnēn* is long throughout, and
  *vĕnĕrāmur* has two short syllables. The scanner had *le-nen* short and *ve-ne* long.
- **392** (0): grān-dae | vūs Nē | reūs nō | vīt nām | qu(e) ōm-nĭ-ă | vā-tēs (S S S S D, 14 syllables). *Nēreus* has two
  syllables (Greek eu) with Nē long. The scanner made Nĕ-rĕ-ŭs (15 syllables).
- **403** (0): īn sē | crē-tă sĕ | nīs dū | cām quō | fēs-sŭs ăb | ūn-dīs (S D S S D). *sēcrēta* is long in its first two
  syllables. The scanner had them short and *ta se* long.
- **422** (0.6): īn-tūs | sē vās | tī Prō | teūs tĕ-gĭt | ō-bĭ-cĕ | sāx-ī (S S S D D, 15 syllables). This is *Proteus* again; the
  scanner gave 16 syllables with a short Pro.
- **444** (0.3): īn sē | sē rĕ-dĭt | āt-qu(e) hŏ-mĭ | nīs tān | d(em) ō-rĕ lŏ | cū-tŭs (S D D S D). *sēsē* is long. The scanner
  had *se se* short and *re* long.
- **447** (0.6): scīs Prō | teū scīs | īp-sĕ nĕ | qu(e) ēst tē | fāl-lĕ-rĕ | quīc-quām (S S D S D, 15 syllables). The vocative
  *Prōteu* has two syllables. The scanner made it Prŏ-tĕ-ū.

**Lines with Greek names or other watch-list features that the scanner read right** (check):
- 334 *Mīlēsia*; 335 *hy̆ălī*; 339 *Cȳdippē*, *Ly̆cōrias*, with *et* long before fl; 344 *Ărĕthūsa*; 345 *Cly̆mĕnē*;
- 347 *ā… Chăō*; 350 *Ărīstaeī*; 367 *Phāsim*, *Ly̆cum*;
- 368 *Ĕnīpeus*, with eu as one syllable in the sixth foot (cost 1.5, the scanner's fit is right);
- 369 *Tĭbĕrīnus*, *Ănĭēna*; 370 *Hy̆pănis*, *Mȳsus*, *Căīcus*; 372 *Ērĭdănus*, with *pinguia* taking a consonantal u
  (pīn-gwĭ-ă);
- 379 *Panchaeīs*, three syllables; 380 *Maeŏnĭī*, with initial Ae- not split, and *carchēsia*; 381–382 *Ōcĕănus*;
- 390 *Ēmăthĭae*; 404 *adgrĕdĭārĕ*; 408 *lĕaena*; 410 *tĕnŭēs*, three syllables; 418 *vēnit*; 425 *Sīrius*;
- 428 *rădĭī*; 436 *consīdit*; 437 *cūius*; 449 *vēnimus*.

**Elisions in the part:**
- 337, 339, 340, 341, 342, 343 (two), 351, 353, 359, 361;
- 368 (two), 369, 371, 374, 375, 384, 385;
- 392, 394 (two), 395, 397, 398, 399, 400, 401, 402 (*herbae et* and the prodelision *umbra est*), 404 (two), 405, 406 (two),
  408, 409, 411;
- 415, 418, 419, 420, 423 (two), 426, 427, 432, 434, 437, 441, 442, 443, 444 (two), 446, 447, 449, 450.

Each is listed in its unit's note.

No other hiatus was found. There is no initial Ae- word apart from *Maeonii*, which has Ae inside the word, and no other
consonantal i after a prefix apart from 385 *subiecta*. 422 *obice* has a long first syllable, from *ob-iacio*.
