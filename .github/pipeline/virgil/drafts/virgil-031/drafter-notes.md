# virgil-031 (G. IV.453–566): drafter's notes

48 units. This is the last part of the Georgics. The paragraphs are at 453, 494, 528, 548 and 559. make_units.py sets `p: true` on
each, and no unit crosses one. The cuts are listed at the head of draft.py. `t` is cut by virgil_lib.cut, and no `sc` is written.
`titleEn` and `part` carry "G. IV.453–566". make_units.py printed no SPEAKER, CROSSES, LINE COUNT or TOO LONG warning. Notes run
from 39 to 121 words. Every unit ends at a mark. The longest units are four lines.

Choices of cut:
- 453 ends at a semicolon, but it is kept with 454 *magna luis commissa:*. The charge and its first statement belong together, and
  454's colon introduces the explanation.
- The period 471–480 is split at the commas after *carentum* (472), *imber* (474, the end of the simile) and *parentum* (477, the end
  of the list that recurs at Aen. 6.306–308).
- 499–503 is split at *diversa,* (500). Her vanishing is one unit, and his loss of her and Charon's refusal is the next.
- 523–527 is split at *vocabat:* (526), so that the banks' echo, 527, stands alone and closes Proteus's speech.
- 554–558 is split at *costis,* (556).

## Print issues, for the run to decide
**None found.** No misprint and no missing mark, so I propose no emend.json entry and no rule-5 addition. Each of the following
was checked and kept as printed:
- *noviens* (480): Greenough's spelling, as at Aen. 6.439. He prints *coercet* here without the diaeresis of the Aeneid's *coërcet*.
- *tartara* (482) is in lower case. It is a common noun in the plural, "the depths", and lower case here is not a slip.
- *philomela* (511) is in lower case, as a common noun, "nightingale".
- *Fata* (496) is capitalised as the goddesses.
- *adfata* (530), *adfectat* (562), *adspiciunt* (555), *inrita* (519): unassimilated spellings, Greenough's usual.
- *Vergilium* (563): the spelling Greenough prints.
- *dixit* (499) has a small letter after *palmas!”*. *at illa* (513) and *Ibi* (491) follow Greenough's habits after a stop.
- *Manis* (505) is an accusative plural in *-is*.
- *viridis* (539) is a genitive singular with *Lycaei*. It is not an accusative plural.
- *misere* (534) is *mīsēre* = *miserunt*. The metre settles it.
- *venit* (549) is the present *vĕnit*. The metre settles it.
- *fugit* (500) is the perfect *fūgit*. The metre settles it.

## Speech marks
`t` carries the archive's marks: 6 opening and 6 closing. `l` mirrors them unit by unit, which I checked by script.
- **Proteus, 453–527**: “ opens on the 453 unit and ” closes on the 527 unit, in `t`, `l` and `i`.
- **Eurydice, 494–498**, inside Proteus's speech. The print has *Illa, “Quis et me,” inquit, “miseram … palmas!”*. `l` keeps the
  print's double marks. `i` uses single marks, ‘ on the 494 unit and ’ on the 497 unit, because Proteus's speech is still open.
- **The head's cry, 526 *“ah miseram Eurydicen!”*, and the banks' echo, 527 *“Eurydicen”***: `l` follows `t`. `i` uses single
  marks inside Proteus's speech. The 527 unit's `i` ends with ” for Proteus.
- **Cyrene, 531–547**: “ opens on the 531 unit and ” closes on the 547 unit.

Counts in `i`: “ 2 and ” 2; ‘ 3 and ’ 3. Validator check 5 counts only the double marks. They balance in all three layers.

## Reading calls, for the reviewer to check
- **453 *non… nullius numinis***: litotes, "the anger of some god". *irae* is a plural for a single anger.
- **455 *haudquaquam ob meritum… ni fata resistant***:
  - The note takes *haudquaquam ob meritum* with *poenas*, "far below your guilt", and names the alternative, with *miserabilis*,
    "pitiable through no fault of his".
  - *ni fata resistant* is glossed "unless the fates resist", "perhaps" meaning that he would do more if fate did not hold him back.
  - `i` keeps the Latin's ambiguity.
- **457 *dum… fugeret***: *dum* "while" with the subjunctive. The note compares *cum*. I made no stronger claim.
- **479 *tardaque palus inamabilis unda***: *tardā… undā* is an ablative with *inamabilis*. The metre requires a long *-ā* in
  *tardā*, because it stands in the arsis of the third foot.
- **484 *Ixionii vento rota constitit orbis***: *orbis* is a genitive with *rota*, and *vento* means "in the wind" that whirls the
  wheel. Others take *vento* as "the wind dropped" or as an instrumental. The note keeps it simple.
- **491 *victus animi***: *animi* is a genitive of the sort used with adjectives of feeling, locative in origin (A&G).
- **506**: *Illa* is Eurydice. *frigida* is nominative with *illa*.
- **520 *quo munere***: a connecting relative, "by this devotion" (to Eurydice's memory). The note says the sense is not certain.
- **541 *his***: dative, "for these". It is most naturally the victims. Some take it as the goddesses. The note says "most naturally".
- **547 *placatam***: proleptic.
- **549 *venit***: the present (metre).
- **559 *Haec… super arvorum cultu pecorumque… et super arboribus***: Books I, III and II. *Haec* covers the whole poem.
- **562 *Olympo***: a dative, "the road to Olympus".
- **565 *audax… iuventa***: an ablative of cause. The final *a* is anceps, so the metre cannot settle it.

## Outside claims (from memory; the reviewer should check or soften)
- Taenarus (467) is the cape in the southern Peloponnese, with a cave held to lead to the dead.
- Rhesus (462) was the Thracian king killed at Troy. I verified Aen. 1.469 *Rhesi niveis tentoria velis* in aeneid-006.
- Mars was associated with Thrace (462).
- The Getae (463) are a people of the lower Danube.
- Orithyia (463) was an Athenian princess carried off to Thrace by the North Wind (Boreas). *Actias* = Attic; virgil-002's note
  already explains *Acte*. I verified Orithyia at Aen. 12.83 in aeneid-091, though that line says nothing of Boreas.
- Oeagrus (524) was Orpheus's father, a Thracian king.
- The Cicones (521) are a Thracian people.
- Ixion is on a wheel in the underworld (483). G. 3.38 is cross-referenced; I verified it in virgil-021.
- The Tanais (517) is the Don.
- The Rhipaean mountains (518) and the Hyperboreans (517) are legendary peoples and places of the north.
- The Napaeae (535) are nymphs of the glens, from Greek *nape*, a wooded valley.
- Lycaeus (539) is a mountain in Arcadia.
- Black victims for the dead (546).
- Parthenope (564) = Naples, called after a Siren.
- 559–562: "Octavian was settling the East after Actium" (30–29 BC; the date is not in the note).
- Virgil "names himself" (563). I did not claim that this is the only place he does so.

## References checked against our published files
- **475–477 = Aen. 6.306–308**, word for word (aeneid-043). **480 = Aen. 6.439** (aeneid-044); 6.438 has *tristisque palus
  inamabilis undae*. **Aen. 6.309–312** is the leaves-and-birds simile (aeneid-043). `l` and `i` were compared word by word with
  aeneid-043 and aeneid-044 and are worded differently:
  - mothers and "husbands"/"grown men", "discharged of life", "high-souled";
  - "set upon pyres… in front of the faces";
  - "hems in" and "coiled nine times about, keeps them shut in". aeneid-044 has "winding nine times between, keeps them penned".
- **Aen. 2.790–791** *lacrimantem et multa volentem / dicere* (aeneid-016): the words are used of Aeneas.
- **Aen. 5.740** *tenuis fugit, ceu fumus, in auras* (aeneid-038).
- **Aen. 5.856** *natantia lumina* (aeneid-039, the unit at 854; the third line is 856).
- **Aen. 3.548** *Haud mora, continuo* (aeneid-022). Our `i` there is "Without delay"; here it is "He loses no time".
- **Aen. 2.680** *subitum dictuque oritur mirabile monstrum* (aeneid-015).
- **Ecl. 2.69** *quae te dementia cepit*: the house row is "laid hold of", and `i` at 488 uses the same verb.
- **Ecl. 6.79** Philomela (virgil-006).
- **G. 1.78** *Lethaeo perfusa papavera somno* (virgil-011, the unit at 77).
- **Proteus two syllables "as at 388"**: per virgil-030's scan-fix.
- **Ecl. 1.1**: the conventions house row.

## Advisory
**None.** Under `claude/content-advisory.md` (sexual violence always; graphic detail rarely; never bowdlerize):
- **521–522**, Orpheus torn apart by the Ciconian women: one line, *discerptum… sparsere per agros*, with no anatomical detail,
  blood or lingering.
- **523**: the severed head is a single phrase, *caput a cervice revulsum*. The scene's weight is the voice calling Eurydice, not
  gore.
- **542**, *sacrum iugulis demitte cruorem*: an ordinary sacrifice, in one half-line.
- **555–556**: the bees swarming from the oxen's melted flesh and burst ribs. It is two lines, and it is the miracle, not horror. The
  earlier bugonia (G. 4.295–314, virgil-029) carried no advisory, and this is milder.

For comparison, the Aeneid's advisory at aeneid-063 (Mettus) fired for entrails dragged and brambles dripping with blood. Nothing
here comes near that. Book II's Priam, with the headless trunk on the shore, carried none. Orithyia's abduction (463) is named only
in my note, as a fact of the myth, and not in the text. No sexual content.

## Scansion (for the reviewer; nothing written to scan-fixes.json)
I ran scan_latin.scan_line on all 114 lines (report only) and scanned every line by hand. Syllable counts are taken from the foot
pattern: 12 + the number of dactyls in feet 1–5.

### Proposed hand scansions: the scanner is wrong (12 lines; only 463 is flagged, and 7 are at cost 0)
- **453** (not flagged, cost 1.8). Nōn tē | nūl-lī | ūs ēx | ēr-cēnt | nū-mĭ-nĭs | ī-rae (S S S S D, 13 syllables).
  - *nullīus* keeps the genitive's long ī.
  - The final *-us* is lengthened in the arsis of the third foot, at the penthemimeral caesura, before the vowel of *exercent*.
    Compare *pectoribūs inhians*, Aen. 4.64.
  - No other fit exists. With *nullĭus* a dactyl in the second foot, the fifth foot would have to begin on the short *mĭ*.
  - The scanner split *irae* into three syllables (ĭ-rā-ĕ) and read *nūmīnĭs* (14).
  - **Reviewer, please confirm the lengthening.**
- **461** (not flagged, cost 1.5). ĭm-plē | rūnt mōn | tēs flē | rūnt Rhŏ-dŏ | pē-ĭ-ăe | ār-cēs (S S S D D, 14 syllables).
  - *Rhŏdŏpēĭae* (Greek Rhodopē, -ēïos): the *-ae* stands in hiatus before *arces* and is shortened.
  - The scanner elided *-ae* and made *Rhō-dō-pĕ-ĭ* (13), with wrong quantities.
- **463** (flagged, COSTLY 2.6). āt-quĕ Gĕ | tae āt | qu(e) Hē-brŭs ĕt | Āc-tĭ-ăs | Ō-rī | thȳ-ia (D S D D S, 15 syllables).
  - Hiatus after *Getae*: the long diphthong is unshortened in the arsis of the second foot.
  - *atque Hebrus* is elided, and *Hē-* is long by position before *br*.
  - *Ōrīthyia* (Ὠρείθυια) is four syllables, with *thy* long before consonantal i (as *Harpȳia*). That gives a spondaic fifth foot
    with a Greek name.
  - I checked every combination of elision and hiatus at the two junctures by script. Only this one scans.
  - The scanner elided at *Getae atque* and made *Hebrus et* long, *Actias* long and *O-ri* short.
- **465** (not flagged, cost 1.2). tē dūl | cīs cōn | iūnx tē | sōl(o) īn | lītŏrĕ | sēcūm (S S S S D, 13 syllables). *coniunx* has
  consonantal i, cōn-iūnx. The scanner made *cŏ-nĭ-ūnx* (14).
- **476** (not flagged, cost 0). māg-nă-nĭ | m(um) hē-rō | ūm pŭ-ĕ | r(i) īn-nūp | tae-quĕ pŭ | ēl-lae (D S D S D, 15 syllables). This
  is the scan-fix already made for Aen. 6.307: *magnănĭmum*, *hērōum*. The scanner made *-nā-* long and *hĕ-rŏ-* short.
- **485** (not flagged, cost 0). Iām-quĕ pĕ | dēm rĕ-fĕ | rēns cā | sūs ē | vā-sĕ-răt | ōm-nēs (D D S S D, 15 syllables).
  - *rĕfĕrens* has two shorts, and the accusative plural *cāsūs* is long.
  - The scanner made *rē-fē-rens* long and *casŭs* short (D S S D D): right count, wrong quantities.
- **515** (not flagged, cost 0). ĭn-tĕ-grăt | ēt maes | tīs lā | tē lŏ-că | quēs-tĭ-bŭs | īm-plēt (D S S D D, 15 syllables).
  - The adverb *lātē* is long in both syllables.
  - The scanner made *lă-tĕ* short and *lō-cā* long (D S D S D).
- **528** (not flagged, cost 1.4). Haec Prō | teus ēt | sē iāc | tū dĕ-dĭt | aequŏr ĭn | āltum (S S S D D, 14 syllables).
  - *Prōteus* has two syllables, as at 388, 422, 429 and 447 (virgil-030's scan-fixes).
  - The scanner made *Prŏ-tĕ-ŭs* (D S S D D, 15).
- **533** (not flagged, cost 0). cūm quĭ-bŭs | īl-lă chŏ | rōs lū | cīs ă-gĭ | tā-băt ĭn | āl-tīs (D D S D D, 16 syllables).
  - *lūcis* (from *lūcus*) is long, and *ăgĭtābat* begins short.
  - The scanner made *lŭ-cĭs* short and *ā-gī-* long (D D D S D).
- **534** (not flagged, cost 0). ēx-ĭ-tĭ | ūm mī | sēr(e) ă-pĭ | būs tū | mū-nĕ-ră | sūp-plēx (D S D S D, 15 syllables).
  - *mīsēre* = *miserunt*: both i and e are long.
  - The scanner read the adverb *mĭsĕrē*, with *ā-pī* long (D D S S D). This is also a reading point, noted in the unit.
- **547** (not flagged, cost 0). plā-cā | t(am) Eū-ry̆-dĭ | cēn vĭ-tŭ | lā vĕ-nĕ | rā-bĕ-rĕ | cae-sā (S D D D D, 16 syllables).
  - *plācātam* is long-long-long. *Eu* is one syllable and receives the elision of *-am*.
  - The scanner split *E-u* and shortened *-cā-* (D D D D D).
- **549** (not flagged, cost 0). ād dē | lū-bră vĕ | nīt mōn | strā-tās | ēx-cĭ-tăt | ā-rās (S D S S D, 14 syllables).
  - *dēlūbra* is long-long, and *vĕnit* is present.
  - The scanner made *dĕ-lŭ-* short (D S S S D). This is the watch-list *dēlūbra* again (G3.23).

### Flagged by the scanner but its reading is right: confirm only
- **484** (COSTLY 2.0). āt-qu(e) Ī | xī-ŏ-nĭ | ī vēn | tō rŏ-tă | cōn-stĭ-tĭt | ōr-bīs (S D S D D, 15 syllables). *Īxīŏnĭī* has five
  syllables, with *I-* long by position before x.
- **486** (COSTLY 2.1). rēd-dĭ-tă | qu(e) Eū-ry̆-dĭ | cē sŭ-pĕ | rās vĕ-nĭ | ē-băt ăd | au-rās (D D D D D, 17 syllables). *Eu* is one syllable, and *-que* is elided into it.
- **494** (COSTLY 2.1). Īl-lă quĭs | ēt m(e) īn | quīt mĭ-sĕ | r(am) ēt tē | pēr-dĭ-dĭt | Ōr-pheū (D S D S D, 15 syllables). *Orpheu* is the
  Greek vocative, two syllables.
- **504** (COSTLY 2.1). Quĭd fă-cĕ | rēt quō | sē rāp | tā bīs | cōn-iŭ-gĕ | fēr-rēt (D S S S D, 14 syllables). *raptā* is ablative,
  and *coniuge* has consonantal i.
- **526** (COSTLY 2.1). āh mĭ-sĕ | r(am) Eū-ry̆-dĭ | cēn ă-nĭ | mā fŭ-gĭ | ēn-tĕ vŏ | cā-bāt (D D D D D, 17 syllables). *āh* is long here
  (the watch list has it read short at E10), and *animā* is an ablative absolute.

### Checked, not flagged, right (Greek eu/ei/oe, consonantal i, ae split, long Greek vowels)
- Greek eu, ei and oe:
  - 454 (D S D D D; *Orpheus* two syllables, line-end);
  - 483 (D D D D D; *Eumenides*);
  - 490 (D D D S D), 519 (S S D S D), 525 (D D S S D) and 527 (D S D S D): *Eurydice-* with *Eu* one syllable;
  - 545 and 553 (*Orphei* two syllables, D S S D D and D S S S D);
  - 524 (D D S S D; *Oeagrius* four syllables, Oe-ā-grĭ-ŭs, *ā* by position before gr);
  - 561 (D S S S D; *Euphrātēn*).
- Consonantal i after a prefix:
  - 456 (D S D S D) and 504: *coniuge*;
  - 503 (D S S S D): *obiectam*.
  - 469 (S S D S D): *adiit* is vocalic, a-di-it, from *ad-eo*. It is not consonantal.
- *ae* read as two vowels, rightly:
  - 508 (D D S S D): *āĕrĭā*, four syllables;
  - 516 (D S D S D): *hy̆mĕnaeī*, with *flexer(e)* elided into it.
- Long Greek vowels and quantities:
  - 460: *Dry̆ădum*;
  - 462: *Pangaea*, *Māvortia*;
  - 517: *Hy̆perbŏrĕas*, *Tănăim*;
  - 518: *Rhīpaeis*;
  - 530: *Cȳrēnē*;
  - 535: *Năpaeās*;
  - 539: *Ly̆caei*;
  - 511: *pōpulea*, *phĭlŏmēla*;
  - 564: *Parthĕnŏpē*;
  - 566: *Tītyre*.
- Other words checked: 514 *rāmo* (the scanner has it right), 480 *nŏvĭēns* three syllables with *cŏērcet*, 500 *fūgit*, 479
  *tardā*.
- Hiatus in this part: **461 *Rhodopeiae arces*** (shortened) and **463 *Getae atque*** (unshortened). Both are in the
  hand-scansion list above.
