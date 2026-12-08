# virgil-026 (G. III.478–566) — drafter's notes

35 units; paragraphs at 478 and 525 (p:true on each, made by make_units.py). Cuts are listed at the head of draft.py.
`t` cut by virgil_lib.cut (which applies emend.json); no `sc` written. `titleEn` and `part` carry "G. III.478–566", on the
pattern of virgil-025 (`title` "Pestis Norica", `titleEn` "The Cattle Plague in Noricum — G. III.478–566"). The build's
tiling and unit gates (the part of `build_virgil.py` before "# ---- story") were run on units.json and pass; the build itself
was not run (it writes to the repository root).

## Decisions for the reviewer / QUESTIONS.md
- **G. 3.549, corrected reading (emend.json).** 548–550 is one unit, so only one note opens "The print has 'artes nocent
  quaesitaeque', a transposition no hexameter fits, for 'quaesitaeque nocent artes', corrected here." Splitting at 549 *artes;*
  would put line 549 in two units and need the opening twice.
- **548 *refert* / 549, no mark.** None is needed in the Latin: *-que* on *quaesitaeque* joins the two clauses (*nec… refert*,
  *nocent*). `l`/`i` add a comma for English; the note says so. Not a rule-5 candidate.
- **489 *sacerdos* / 490 *inde*, no comma** where the *si* clause ends. Kept as printed (the sense is clear without it; as G. 3.83);
  `l`/`i` supply the pause; the 489 note says so. If the owner confirms a comma on Greenough's page: add it under rule 5 and re-pin.
- 557 *tabo* / 558 *donec*: no comma, none needed; not noted. 553 *effert:* / 554 *Balatu* and 555 *supini:* / 556 *Iamque*:
  colons before capitals, Greenough's habit; mentioned once, in the 554 note.
- **552 *Morbos… Metumque*** capitalised: taken as personifications driven before Tisiphone like a herd; `l`/`i` give
  "Sicknesses" and "Fear" with capitals; the note says Greenough prints them as persons.
- **Reading calls, for the owner to overrule:** 486–487 *lanea… infula* nominative (subject of *circumdatur*), *nivea… vitta*
  ablative (long final a by the metre); 500–501 *ibidem* "in the same place", about the ears; 504–507 verbs understood
  (*sunt*, *est*), *ima… ilia* object of *tendunt* with the horses as subject; 511–514 subject still the horses (*refecti*);
  515 *concidit* present (the perfect has the same form); 520–524 the stricken ox of 515, not the surviving yoke-mate;
  527 *repostae* = *repositae*, "laid out (course after course)"; 530 *salubris* acc. pl. with *somnos* (the nominative with
  *cura* named in the note); 531–533 *quaesitas* implying the search failed; the rite "seems to have" needed a pair of cows
  (kept tentative; no cult or place named); 539 *dammae* masculine (*timidi*; cf. Ecl. 8.28); 544–545 singular *Interit*
  with the nearer subject; 556 subject Tisiphone, 558 *discunt* the people; 559 *viscera* "flesh"; 565 *sequebatur*
  singular with the nearer subject *sudor*; 566 *sacer ignis* "a name for an inflamed, spreading disease of the skin"
  (no modern identification given).
- **Outside claims kept general**, no ancient author named in a note: Lucretius appears once, in `about` only, in the certain
  statement that he ended *On the Nature of Things* with a plague (no claim that Virgil imitates particular lines); Thucydides
  not named. Lenaeus = Bacchus; Massic wine from Mount Massicus in Campania; *urus* the wild ox; *electrum* amber or the
  gold–silver alloy; Chiron the centaur and Melampus the seer as healers of legend; Tisiphone a Fury; *di meliora* as a set
  formula of prayer.
- **Virgil cross-references checked** in source/virgil-greenough.json and the published aeneid-*.json: G. 3.459 (*profuit*),
  G. 3.474 (*Tum sciat*), G. 2.4, 2.7 (*Lenaee*), G. 2.143 (*Bacchi Massicus humor*), G. 2.374 (*silvestres uri*), Ecl. 8.54
  (*electra*), Ecl. 8.28 (*timidi… dammae*), Aen. 6.555 and 6.571 (Tisiphone), Aen. 10.761 (*pallida Tisiphone… saevit*).
- **Drafter watch list applied:** `i` kept distinct from our published Aen. X.761 English (aeneid-080: "pale Tisiphone raged");
  `-que` and *iam* kept in `l`; adjectives held by their nouns in `l` where the order would mislead (486–487, 522–523); the
  agent of each participle the same in `l` and `i`; the elision list checked against every line of each unit.
- **New house renderings:** 511–514 (*di meliora*), 515–517, 517–519, 520–522, 525–526, 528–530, 541–543, 548–550, 551–553,
  556–558, 563–566 — see new-renderings.md. The drafted `i` of 556–558 was reworded before writing (see the table).

## Advisory
**Decision: none.** Judged against the Advisories section of ../aeneid/conventions.md ("sexual violence always; graphic detail
rarely; never bowdlerize"; claude/content-advisory.md is not in the repository) and the Aeneid's practice: one advisory in the
Aeneid for graphic detail (aeneid-063, Mettus torn apart — a man, deliberately tortured, and even that called borderline), and
none for heads on spears (068), blood and wine vomited (067), or Mezentius's living men bound to corpses (061). Here the subjects
are animals dying of disease, described as a farmer's manual describes symptoms: each detail takes a line or two (black blood
and froth 507–508, 516; the horses tearing their own limbs 511–514, a single sentence, which the poet himself prays away; the
rotting carcasses 556–557; the blisters and sweat on people who wore the wool 563–566). Nothing is lingered over. The plague itself is the part's subject and is stated in `about`.
If the owner wants one, ready to paste:
- lede: "This part describes a plague among animals: black blood and froth from the mouth and nostrils (507–508, 516), horses
  maddened by their medicine tearing their own limbs with their teeth (511–514), carcasses rotting in the stalls (556–557), and
  the sores that broke out on people who wore the infected wool (563–566)."
- more: "Each detail is told in a line or two, as symptoms, in the manner of a farming manual's account of disease, and the poet
  breaks off the horses' frenzy with a short prayer. The text is presented unaltered, and the translations and notes render what
  the Latin says at the force it says it."

## Scansion (for the reviewer and scan-fixes.json; nothing written there)
The scanner was run on all 89 lines (scan_latin.scan_line, on the reading text with the emend.json correction applied).
- **G3.523 (flagged UNRESOLVED).** *urguet* with consonantal u after g (two syllables, ur-guet), as Greenough's spelling of
  *urget*: sōl-vūn | tūr lă-tĕ | r(a) āt-qu(e) ŏ-cŭ | lōs stŭ-pŏr | ūr-guĕt ĭ | nēr-tīs (16 syllables, S D D D D S;
  *latera* elided into *atque*, *atque* into *oculos*; *stupor* short -ŏr before a vowel; *ūr-* long by position).
  **Carrier lines** of the same unit (522 from *at ima* to 524): G3.522 and G3.524 (522's unit-start is mid-line; the unit
  holding 523 begins at *at ima*). The scanner reads both right; they need entries only if the build leaves the whole unit
  unscanned:
  - 522: pū-rĭ-ŏr | ē-lēc | trō cām | pūm pĕ-tĭt | ām-nĭs ăt | ī-mă (15, D S S D D)
  - 524: ād tēr | rām-quĕ flŭ | īt dē | vēx-ō | pōn-dĕ-rĕ | cēr-vīx (15, S D S S D)
- **G3.546 (not flagged, cost 0.3): wrong.** The scanner runs *aer* into one syllable and makes *ăvĭbus* long-long
  (Īp-sīs | ēst aer | ā-vī | būs nōn | …). *āēr* is two long syllables (Greek ἀήρ): Īp-sīs | ēst ā | ēr ă-vĭ | būs nōn |
  ae-quŭs ĕt | īl-lae (14 syllables, S S D S D S). Needs a scan-fixes entry.
- **G3.550 (not flagged, cost 1.5): probably wrong.** The scanner makes *-ly-* of *Phillyrides* long and runs *-nius* of
  *Amythaonius* into one syllable (15 syllables, S S D D D). Without synizesis: Phīl-ly̆-rĭ | dēs Chī | rōn Ă-my̆ | thā-ŏ-nĭ |
  ūs-quĕ Mĕ | lām-pūs (16 syllables, D S D D D S), with short y in both names (Φιλυρίδης, Ἀμυθάων), long ā and short ŏ in
  *Amythāŏnius* (oblique stem -ŏn-), *Chīrōn* both long, *-ūs* long by position before *qu-*. Greenough's double l in
  *Phillyrides* gives the long first syllable the metre needs (four shorts otherwise). The quantities of the Greek names rest
  on memory; the reviewer should confirm.
- **Right as the scanner has them** (checked by hand): 478 *coorta* (cŏ-ōr-tă) with *est* in prodelision; 486 *deum*
  two syllables; 493 *ieiuna* three syllables (iē-iū-nă, both i consonantal); 496 *rabies* three, 497 *sues* two; 510
  *Lenaeos* (Lē-nae-ōs); 515 *Ecce autem* elided; 518 *abiungens* (consonantal i after the prefix: āb-iūn-gēns, three
  syllables; cost 1.5 is the price of forcing the j, the fit is right); 532 *Iunonis* (consonantal I), *sācra*; 534 *Ergo aegre*
  (ae a diphthong, initial *Ae-* not split); 542 *ceu* one syllable; 545 *vipera et* elided, *hydri*; 548 *rēfert* (long rē);
  552 *Tīsĭphŏnē*; 561 *morbo inluvieque*, *perēsa*; 564 *păpŭlae*; 565 *deinde* two syllables (dein- in synizesis).
  Lines with small costs checked and right: 481, 504, 511, 517, 520, 527, 531, 534, 552, 561.
- No hiatus in the part; no Greek *eu*; no initial *Ae-* except *aegre* (534), *aegros* (496), *aegra* (512), *aequus* (546),
  all diphthongs and right; consonantal i after a prefix only in 518 *abiungens* (right).
