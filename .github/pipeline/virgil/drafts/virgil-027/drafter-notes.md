# virgil-027 (G. IV.1–115) — drafter's notes

47 units; paragraphs at 1, 8, 51, 67, 88, 103 (p:true on each, made by make_units.py). Cuts are listed at the head of draft.py.
`t` cut by virgil_lib.cut; no `sc` written. `titleEn` and `part` carry "G. IV.1–115". Pattern of virgil-021 (book opening):
the first note opens "The opening of Book IV…", the about opens "Book IV, the last book of the Georgics, is about bees."

## Decisions for the reviewer / QUESTIONS.md
- **No print issues needing a rule-5 or 5b call.** Every sense break has a mark in the archive. 65 *ipsae* and 82 *ipsi* are
  small letters after a full stop: Greenough's habit (virgil-003 ruling), `t` as printed, noted in passing in the 65 and 82 notes.
- **Cuts round the dashes:** 9 *aditus—nam* and 10 *prohibent—neque* have no space after the dash, so 9–12 is one unit; 8 stands
  alone, ending at the comma after *petenda*. 37–41 is five lines (starting mid-37 after *metuenda;*).
- **67–70:** the *nam* clause (67–68) is a parenthesis marked only by commas; `l` keeps the commas, `i` uses round brackets.
- **Reading calls, for the owner to overrule:** 43 *fovere* = *fōvērunt*, perfect (the metre needs long *fō-*; the present
  infinitive would have short *fŏ-*); 45 *lēvi* "smooth" (metre); 55 *lĕves* "light", nominative with *illae*; 91 *Alter* = the
  better king, described first; 96–99 *lita corpora*: *lita* neuter plural with *corpora*, which stands in apposition to *aliae*
  (not an accusative of respect); 4.7 *numina laeva* "unfriendly powers" (the note says left could be lucky or unlucky in Roman
  usage); 64 the cymbals "thought to make a swarm settle"; 86–87 the dust tossed by the beekeeper (no explanation of why it works
  is offered); 112 *pinos* left unexplained beyond "to be planted round the hives".
- **Outside claims kept general** (no ancient author named): honey believed to fall from the air as dew (1); Procne as the swallow,
  the red on its throat taken for blood (15); the "king" really a queen (21); *fucus* as the bees' resin / bee-glue (39); Ida's
  pitch (41, cf. G. 3.450); the yew bad for bees (47, cf. Ecl. 9.30); Cybele's cymbals (64); Priapus's cult at Lampsacus (111).
- Virgil cross-references checked in source/virgil-greenough.json: G. 1.4 (*apibus… parcis*), G. 1.2, 2.41, 3.41 (Maecenas), G. 2.9
  (*Principio*), G. 2.213 (*casias* for bees), G. 1.397 (*tenuia*, consonantal u), G. 3.450 (*Idaeasque pices*), Ecl. 9.30 (*taxos*).

## Advisory
None. Checked against the Advisories section of ../aeneid/conventions.md (claude/content-advisory.md is not in the repository):
no sexual violence and no graphic detail. 15 *Procne* is a one-clause allusion (the note says she killed her son to punish
Tereus; Philomela and the rape are not mentioned, nor in the Latin); 88–90 the worse king is "given over to death" in one plain
word of husbandry; 106–107 the kings' wings are pulled off — husbandry, no detail. Priapus (111) is named only as garden guardian.

## Scansion (for the reviewer and scan-fixes.json; nothing written there)
The scanner was run on all 115 lines (scan_latin.scan_line). Flags and the lines where I think it is wrong:
- **G4.4 (flagged COSTLY 2.0): the scanner's fit is right.** māg-nă-nĭ | mōs-quĕ dŭ | cēs tō | tī-ūs | qu(e) ōr-dĭ-nĕ | gēn-tĭs
  (15 syllables, D D S S D S): *tōtīus* with the regular long ī of the genitive in -īus, *-us* long by position before *qu-*,
  *-que* elided into *ordine*. The cost is the long ī (the scanner evidently prefers it short); enter it as confirmed, as G3.422.
- **G4.38 (flagged UNRESOLVED):** *tenuia* with consonantal u, three syllables, the first long by position (as G1.397, G2.121):
  nē-quī | qu(am) īn tēc | tīs cēr | tā-tīm | tēn-vĭ-ă | cē-ră (13 syllables, S S S S D S; *nequiquam* elided into *in*, which is
  long before *tectis*). A heavily spondaic line. **Carrier lines** of the same unit (37–41, starting mid-37): G4.37, 39, 40, 41.
  The scanner reads each of them right; they need entries only if the build leaves the whole unit unscanned (QUESTIONS, virgil-016/017):
  - 37: Ū-tră-quĕ | vīs ă-pĭ | būs pă-rĭ | tēr mĕ-tŭ | ēn-dă nĕ | qu(e) īl-lae (17, D D D D D S; *ŭtra-* long by position before tr)
  - 39: spī-rā | mēn-tă lĭ | nūnt fū | cō-qu(e) ēt | flō-rĭ-bŭs | ō-rās (14, S D S S D S)
  - 40: ēx-plēnt | cōl-lēc | tūm-qu(e) haec | īp-s(a) ād | mū-nĕ-ră | glū-tĕn (13, S S S S D S)
  - 41: ēt vīs | c(o) ēt Phry̆-gĭ | ae sēr | vānt pĭ-cĕ | lēn-tĭ-ŭs | Ī-dae (15, S D S D D S)
- **G4.45 (not flagged, cost 0): wrong quantities.** The scanner gives Tū tă-mĕn | ēt lē | vī rĭ-mŏ | sā cū | bī-lĭ-ă | lī-mō,
  with short *rĭmŏ-* and long *cū-*. *rīmōsa* has long ī and ō, *cŭbīlia* short cŭ: Tū tă-mĕn | ēt lē | vī rī | mō-să cŭ |
  bī-lĭ-ă | lī-mō (15 syllables, D S S D D S). *lēvi* "smooth" long, as the scanner has it.
- **G4.73 (not flagged, cost 0.6): probably wrong.** The scanner runs *coeunt* into two syllables (sē coe | ūnt pēn, D S S S D S,
  14). The ordinary reading is three, cŏ-ĕ-ūnt: tūm trĕ-pĭ | d(ae) īn-tēr | sē cŏ-ĕ | ūnt pēn | nīs-quĕ cŏ | rūs-cānt (15, D S D S D S).
  Both fit; I take the trisyllable (the note says three syllables).
- **G4.86 (not flagged, cost 0): wrong quantities.** The scanner gives Hī mŏ-tŭs | ā-nī | mō-r(um) āt | qu(e) haec cēr | tā-mĭ-nă
  | tān-tă, with short *mŏ-tŭs* and long *ā-nī*. *mōtus* has long ō (from *mōvi, mōtum*); *ănĭmōrum* short ă-nĭ: Hī mō | tūs ă-nĭ
  | mō-r(um) āt | qu(e) haec cēr | tā-mĭ-nă | tān-tă (14 syllables, S D S S D S).
- Checked and right as the scanner has them: 1 *āĕrĭī* four syllables; 14 *mĕrŏpēs*; 15 *Prōcnē*; 29 *Eurus* (eu one syllable),
  *Neptuno immerserit*; 36 and 51 *hiems* two syllables, *hiemem* three; 43 *fōvēre* (perfect, long fō); 46 *superinice*
  (sŭ-pĕ-rī-nĭ-cĕ, the hidden consonantal i lengthening *-rin-*); 26 *conice* (cō-nĭ-cĕ); 63 *mĕlĭsphȳlla* with elision, *cērinthae*
  long ē, elided into *ignobile*; 64 *cie et* elided; 80 *āĕrĕ* three syllables; 84 *usque adeo obnixi* double elision; 111
  *Hellespontiaci* (six syllables) and *Prĭāpī*; 112 *thy̆mum*; 113 *cui* one syllable; 98 *aliae et* elided; 92 *genera hic* elided.
- No hiatus in the part; no Greek *eu* except *Eurus* (29); no initial *Ae-*; consonantal i after a prefix only in 26 *conice*
  and 46 *superinice*, both right.
