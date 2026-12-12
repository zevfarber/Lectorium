# Review — kalpasutra-024

## Pass 1

Checked against packet.md, establish-log.md, known-forms.json, conventions.md, the pilot (001), drafts/kalpasutra-023
(units.json, review.md) and published 018, 019, 023. Jacobi's text and footnotes read on the scan (PDF pp. 94–96 at
zoom 3, every doubtful footnote at 6–10), with his footnote on Sthavirāvalī §1 (PDF p. 93) that the small figures in
this list refer back to. His Notes on the Sthavirāvalī (nn. 4–6, PDF p. 135) and the Kalpadruma passage in his note on
§148 read on the scan/OCR; glossary entries read on the scan (ahā/ahāvacca p. 133, āhijjaṃti p. 134, paloijjai p. 155,
vāyaṇā p. 165) and the rest (Ukkosiya, Jāīsara, vayara, Elāvacca, Vagghāvacca, Koḍiya, Kākaṃdaga, Chaluya, Vaira) in
the raw OCR. Every mora count in the verse notes redone by hand. No modern translation consulted. Edits made by script
(scratchpad review1/scripts/fix.py); every `t` unchanged (verified against a copy taken before editing).

### Changes (unit · field · severity · what was wrong · what was done)

1. 0 · n · **major** · "Vāyaṇā (vācanā …; Jacobi's glossary writes vacana)": invented. The glossary (p. 165) has
   **vāyaṇā vācanā 148, Th. 4, 5**. · "(vācanā, 'recitation, reading', as Jacobi's glossary gives it: …)".
2. 0 · n · minor · Jacobi fn 4.1 reported as "vāyaṇāte in A". The scan (zoom 10) reads "°āto A", i.e. vāyaṇāto. ·
   Corrected.
3. 0 · n · minor · the detailed reading given as "(§§5–6)"; it runs on beyond this part (unit 11 says so). · "(from §5 on)".
4. 1 · n · minor · Jacobi's note 1.7 reported as "E writes y only after ĭ and ā". The scan has "y only after ă, â in E"
   (short and long a), and p. 79 fn 5.12 repeats it as "a, â". · "after a and ā".
5. 1 · n · minor · "the nominative plural of an in-stem has the same ending -ī": not the regular plural (-iṇo, as
   duvālas'aṃgiṇo, cauddasapuvviṇo in 023). · Reworded: the lists keep the form in -ī with plural subjects, where the
   usual plural ends in -iṇo.
6. 1 · l, i · minor · "Tuṃgiyāyaṇa" where published 023 (`l` and `i`) has "Tuṅgiyāyana". · Aligned with 023 (see open
   decision). Unit 9's note "as with Tuṃgiyāyaṇa" changed to "as with Tuṅgiyāyana (part 023)".
7. 22 · n · minor · Jacobi's note 6 (scan, p. 119) is headed *Chulue Rohagutte tti*: the commentary's reading is
   Chulue, not Chalue, and its clan word is Kosie gotteṇaṃ. The draft presented the ṣaḍ-ulūka explanation as if of
   the printed Chalue. · "Chalue (the commentary in Jacobi's note reads Chulue) is explained there as ṣaḍ-ulūka".
8. 22 · n · minor · fn 6.10 ("see¹, °io A" = Kosia in E by his y-note, Kosio° in A) and fn 6.2 on gotteṇaṃ (-go° H,
   -gu° M) given only as "Kosio° in A". · Completed.
9. 23 · n · minor · footnotes: "Kosia- and -sagottehiṃto in A". The figure on Kosiya here is 1 (= "see 1⁷", E); fn 11
   is "see², sago° A". So Kosia is E's, and sagottehiṃto A's (with -go° H, -gu° M by "see²"). · Corrected.
10. 23 · n · minor · "Jacobi dates it 544 years after Mahāvīra": Jacobi only summarizes the commentary's legend
    "(544 A.V.)". · "dated, by Jacobi's summary, 544 years after Mahāvīra".
11. 14 · n · minor · the plural of respect attributed to the commentary "explaining such a plural": the commentary's
    pūjyatvāt (note 4) is said of the Susthita–Supratibuddha link, not of -ehiṃto here. · Reworded to say so.
12. 14 · n · minor · the gaṇa verse paraphrased as "two or more kulas"; the verse says doṇha kulāṇa, "two kulas …
    depending on one another". · Corrected, and the commentary's prose definition (ekavācanācāryayatisamudāyo gaṇaḥ)
    added in one clause.
13. 28 · n · minor · "Dasa do ya … is twelve, said so for the metre": false by count. da-sa-do-ya = 1+1+2+1 = 5 morae,
    du-vā-la-sa = 1+2+1+1 = 5; the quarter (12 morae) scans either way. · Metrical claim removed; a remark that the
    metre does not force it.
14. 4 · n · minor · not said that Jacobi prints koḍiya-kākaṃdagā with small initials (against his glossary's n. pr.),
    which bears on the names-or-epithets question the note discusses. · Added.
15. 7 · n · style · "(as I read his line)", first person in a reader's note. The printed footnote is "°iss°, E °īss° M"
    (comma misplaced). · "(the line is misprinted, with the comma before E, and the second vowel is hard to read)".
16. 9 · i · style · "The pupil of … Vajra … (was … Vajrasena …; and the pupils of … Vajrasena …,) were four elders":
    without the bracket the sentence reads "The pupil … were four elders". · Recast so it reads with and without the
    bracket: "Of the elder, the venerable Vajra, … (the pupil was …; of the elder, the venerable Vajrasena, …,) the
    pupils were four elders:".
17. 23 · i · style · "the Trairāśika branch", where `l` and every other branch in `i` keep the feminine (-ā/-ī). ·
    "Trairāśikā".

Counts: major 1 · minor 13 · style 3.

### Refused (considered and rejected)
- Drafter's flag, Jasabhaddāo (abl.) in the §4 chain (unit 1): scan confirms the ablative, with no footnote figure on
  it. Keeping the form, rendering it literally in `l` ("from-the-venerable-Yaśobhadra") and in the sense the chain
  needs in `i`, with the note, follows 023's handling of the slipped Sijjaṃbhava link. Kept.
- Missing there before ajja-Dinne (unit 6): scan confirms ("aṃtevāsī ajja-Dinne Goyama⁸-sagotte⁹"); note accurate. Kept.
- Bracketed Vajrasena link (unit 9): brackets and fn 16 "not in ACH" confirmed; fn 15 figure cut at the margin on
  Vairaseṇe, as the note says. The note does not say that by the edition's own rule words missing in A and C would
  stand in square brackets; it says the footnote "is more exact", which is fair. Kept.
- ther' in the §6 verse (unit 27): fn 6.17 "there Mss." confirmed; Jacobi splits Bha-|ddajase as stated. Mora counts:
  ther' aj-ja-Ro-ha-ṇe Bhad- = 2+2+1+2+1+2+2 = 12; -da-ja-se Me-he ga-ṇī ya Kā-miḍ-ḍhī = 18. With there (hiatus) the
  first quarter ends at Rohaṇe (12) and the second would be 20, two too many: the claim holds. Kept.
- Tīsabhadda (unit 17) and Rakkhiya (unit 27) as bare stems "for the metre": counted, both right (Tīsabhadde would
  give 19 in an 18-mora quarter; Rakkhie, 16 for 15). The other three gāthās also scan (12/18/12/15, last syllable
  anceps). Kept.
- bhagiṇīo Thūlabhaddassa (unit 20): both readings given, tradition attributed and hedged. Kept.
- koḍiya-kākaṃdagā (units 4, 5): the two views are the commentary's (note 4, checked on the scan); "called" in `i`
  leaves the question open. Kept (with change 14).
- Sanskrit reconstructions: Elāpatya, Vyāghrāpatya each called a reconstruction; Ukkosiya, Balissaha, Vomila, Veṇā,
  Reṇā, Soittiyā, Dāsīkhabbaḍiyā kept in Prakrit with the reason; Jāīsara as jātismara offered as possible only.
  Honest. Kept. Ṣaḍulūka in `l`/`i` (units 22–23) follows the commentary, and the note says the sound history is
  unclear; kept (keeping "Chalue" in `i` would also be defensible: left for pass 2 / owner).
- Kalpadruma claim (unit 0): Valabhī and Māthurī recensions each with a sthavirāvalī, all disagreements put down to
  the vācanā: confirmed in the note on §148. Kept.
- Other note claims checked and found right: paloijjai "pralokyate (procyate)"; āhijjaṃti "ākhyāyante"; ahāvacca
  under ahā = yathā (yathāpatya inferred, and said as an inference); Ukkosiya n. pr. Th. 4 beside ukkosiya utkṛṣṭa;
  Jāīsara (Jāissara) n. pr.; vayara (vaira) vajra; Vaira-śākhā named from Vairasvāmin (note 5); branches lost or
  renamed and readings spoilt by copyists (note 5); Koḍavāṇī/Kuṃḍadhārī (note 5); Trairāśika jīva/ajīva/nojīva and
  Vaiśeṣika (note 6); Sthūlabhadra held the twelve Aṅgas only in part (note 2, part 023).
- All other footnote reports (units 2–3, 5–6, 8, 10–13, 15–21, 24–28) checked against the scan and found right.
- Unit 10 `i` leaves the closing tti untranslated: it closes the list, `l` has "— thus", and the note explains it;
  English needs no word for it. Kept.
- Unit 13 Kāsava-gotteṇaṃ read of all four: hedged ("most simply read"), and unit 14 shows it covers Godāsa. Kept.

### Open decision (for QUESTIONS.md)
- conventions.md (023 entry) says "Tuṃgiyāyaṇa kept in Prakrit", but published 023 has "Tuṅgiyāyana" in `l`, `i` and
  the gloss. 024 now follows the published form; conventions.md should be corrected to "Tuṅgiyāyana", or the owner
  should choose the Prakrit spelling and 023 should be republished.

## Pass 2

Fresh adversarial pass over units.json (every label, `l` word by word, `l` ↔ `i`, consistency with published 023
and conventions.md) and every gloss.json entry, including the `__broaden__` list. Jacobi's glossary read on the scan
(PDF 149 ff. = printed 133 ff.; the entries Chaluya p. 144, Jakkhā/Jakkhadinnā/Janadatta/Jaṃbunāmadhijja p. 144,
Tīsabhadda/Tuṃgiyāyaṇa p. 147, Terasayā (so printed)/thera/therāvalī/Thūlabhadda p. 148, Dāsīkhabbaḍiya p. 148,
Dinna/Dīhabhadda/duve/do/Dhaṇaḍḍha p. 149, Naṃdaṇabhadda/Nāila/Nāilā/Nāga/Nāgamitta p. 150, Baṃbha/Balissaha p. 158,
Sirigutta/Siriḍḍha/sīsa p. 170, Suṭṭhiya/Suppaḍibuddha/Sumaṇabhadda p. 171, Kāsava/Koṭṭuvāṇī/Koḍinna/Koḍiya p. 140,
Caṃdanāgarī p. 143, Tāmalittiyā/Tāvasa/Tāvasā/taha p. 147, vāyaṇā/Vāsiṭṭha p. 165; the rest — Kosiya, Elāvacca,
Vagghāvacca, Kosaṃbiyā, Soittiyā, Poṃḍavaddhaṇiyā, Koḍīvarisiyā, Ukkosiya, Rohaṇa, Rohagutta, ima, nāma — in the raw
OCR). Jacobi's notes 4–6 on the Sthavirāvalī (PDF 135) and the text and footnotes of pp. 79–80 (PDF 95–96) re-read on
the scan. No modern translation consulted. Edits by script (scratchpad review2/fix_units.py, trim22.py,
fix_gloss.py); every `t` unchanged (verified against a copy taken before editing). A dry run of hooks.assemble +
validate (nothing written) gives no errors and no warnings.

Open point (a), Tuṃgiyāyaṇa: units 1 (`l`, `i`) and 9 (note) use the published 023 form "Tuṅgiyāyana"; the gloss
lemma is identical to the published 023 entry. Consistent; pass 1's open decision on conventions.md stands.
Open point (b), Chalue: decided — kept in Prakrit (changes below).

### Units (unit · field · severity · what was wrong · what was done)

1. 22, 23 · l, i, n · **major** · "Ṣaḍulūka" in `l` and `i`: it rests only on the commentary in Jacobi's note 6
   (which reads Chulue, not the printed Chalue) and on a contraction cha + ulua → Chalua that is not regular; Jacobi's
   glossary enters Chaluya as n. pr. with no Sanskrit. The house keeps such names in Prakrit (Tuṅgiyāyana, Vomila,
   Balissaha). · `l`/`i` "Chalua" (the stem of Chalue/Chaluehiṃto); unit 22 note: Chalua kept in Prakrit, Jacobi's
   Chaluya, the commentary's ṣaḍ-ulūka (reading Chulue) given as the commentary's interpretation, the irregular
   contraction stated; unit 23 note points back to it.
2. 22 · l, i, n · minor · "Śryāḍhya" in `l`/`i`, and the note's "Siriḍḍha (śrī-āḍhya …)" as certain. Siri + aḍḍha
   (āḍhya) or siri + iḍḍha (ṛddha) are both possible with contraction, and Jacobi gives no Sanskrit. · `l`/`i`
   "Siriḍḍha"; note gives both analyses as uncertain. Dhaṇaḍḍha = dhana-āḍhya (a + ā, ḍhy → ḍḍh) is regular: kept.
3. 22 · n · minor · footnotes on this unit incomplete: fn 6.4 (-gu° BEM on Elāvacca-sagottassa) and 6.3 (hu° BEM)
   not reported, though every other unit reports them. · Added.
4. 15 · n · minor · "Poṃḍavaddhaṇiyā from Puṇḍravardhana (u → o before the nasal group …)" while `l`/`i` give the
   Sanskrit as Pauṇḍravardhanikā. · "Poṃḍavaddhaṇiyā (Pauṇḍravardhanikā: au → o, ṇḍr → ṃḍ, rdh → ddh) from
   Puṇḍravardhana".
5. 25 · n · minor · Jacobi's glossary entry for the word not reported: it is headed **Koṭṭuvāṇī** "name of a śākhā
   Th. 6" (p. 140, zoom 6), against the text's Koḍḍavāṇī. · Added.
6. 27 · n · minor · gaṇī ya Kāmiḍḍhī (and gaṇī ya Baṃbhe gaṇī ya … Some) taken with the following name without saying
   that gaṇī ya can as well go with the name before it (Megha the gaṇin, and Kāmarddhi). · `i` kept; note states the
   reading chosen and the alternative.
7. 23 · n · style · no word that Chalua is kept in Prakrit here too. · One sentence added.

Counts (units): major 1 · minor 5 · style 1.

### gloss.json (form · field · severity · what was wrong · what was done)

1. saṃkhitta-vāyaṇāe, vitthara-vāyaṇāe [1] · lemma · **major** · "vāyaṇā (Skt vācanā; Jacobi: vacana)": invented
   (the error pass 1 removed from unit 0). The glossary (p. 165) has **vāyaṇā vācanā 148, Th. 4, 5**. · "vāyaṇā (Skt
   vācanā; Jacobi)"; vitthara lemma cites Jacobi (vistara Th. 5).
2. siriḍḍhe · lemma, gloss · **major** · "Skt Śrī-āḍhya", gloss "Śrīāḍhya": not a Sanskrit form (śryāḍhya), and the
   analysis is not secure (see units 2). · "Siriḍḍha (Skt uncertain: siri, śrī, with aḍḍha, āḍhya, or iḍḍha, ṛddha;
   Jacobi: n. pr.)", gloss "Siriḍḍha, an elder".
3. chalue, chaluehiṃto · lemma, gloss · **major** · "Chalua (Skt ṣaḍ-ulūka per the commentary; Jacobi)" — Jacobi's
   glossary gives no Sanskrit, the commentary reads Chulue; gloss "Chaluya … another name of Rohagupta", against the
   lemma's Chalua and the note (one man, Chalue an epithet/name beside Rohagutte). · Lemma "Chalua (Jacobi: Chaluya,
   n. pr.; the commentary in his note, reading Chulue, takes it as Skt ṣaḍ-ulūka, 'the six-Ulūka'; uncertain)", gloss
   "Chalua, a name or epithet of the elder Rohagupta" + case, in line with the units.
4. ther’ ajja-rohaṇe · entries · minor · two entries, the first lumping thera and ajja ("thera (Skt sthavira) + ajja
   (Skt ārya)"). The build (hooks.words_of) makes the elided pair one word and shows its morph list in order, without
   counting; the house gives one entry per member across an elision (forms.json jeṇ’ eva, ih’ eva, dev’-iṃde: one
   each). · Three entries: thera (ther’ for there, e elided before the vowel), ajja (the standard entry), Rohaṇa
   (Jacobi n. pr.).
5. duve · lemma, gloss · minor · "duve (Skt dvau)", "nom. pl. masc. in -e; agreeing with therā": misnamed (not an
   a-stem plural; used for all genders), pinned, and Jacobi enters it under do (dvau; duve Th. 4, p. 149). · "do (Skt
   dvi; Jacobi: do, dvau; duve)", "two (duve: nom., used for all genders; cf. Skt dve)" (as 023's dunni).
6. gaṇe · gloss · minor · "formed by two or more kulas": the commentary's verse says two kulas (pass 1, unit 14). ·
   Known gaṇā wording + "by the commentary, a company formed of two kulas".
7. terāsiyā · lemma, gloss · minor · "Skt trairāśikā" without source (Jacobi's glossary, headed Terasayā, so printed,
   gives none; the commentary in note 6 gives Trairāśikā); pinned "agreeing with sāhā". · Source stated; pin removed.
8. paloijjai · lemma · minor · invented stem "paloijj". · "paloe- (Skt pra-√lok; Jacobi: paloijjai, pralokyate,
   procyate)", passive in -ijja-.
9. therehiṃto · gloss · minor · "a plural of respect for one teacher": the same ending is a true plural with
   Uttara-Balissehiṃto (two teachers). · "also used of one teacher, as a plural of respect".
10. koḍiya-kākaṃdagā, koḍiya-kākaṃdagāṇaṃ [1] · gloss · minor · "(stem form); nom. pl. …" contradictory. · Case only,
    "closing the dvandva".
11. ajjanāilā, ajjavomilā, ajjajayaṃtī, ajjatāvasī · lemma, gloss · minor · "the Āryanāgila branch", "the Ārya-Vomila
    branch" against units' Āryanāgilā, Āryavomilā; "Skt Āryavomilā" though Vomila's Sanskrit is unknown. · Aligned
    with the units; Ajjavomilā lemma "ajja, Skt ārya, + Vomila, Sanskrit form uncertain"; Jacobi's entries (Nāilā,
    Vomilā, Tāvasā "name of a śākhā") cited.
12. uttara-balissehiṃto · lemma, gloss · minor · lemma "Balissa(ha)"; [0] without "stem form". · "Balissaha (Sanskrit
    form uncertain; Jacobi: n. pr.)", "here shortened to Balissa-"; [0] "(n. pr., stem form)".
13. ahāvaccā, ahāvaccāo · lemma · minor · "Skt yathāpatya; Jacobi: ahā = yathā" reads as Jacobi's Sanskrit; he
    enters the word only under ahā = yathā. · "yathāpatya, inferred; Jacobi enters it under ahā = yathā".
14. bhūyadinnā · gloss · minor · "'given by Bhūta'": no source and not in the unit. · Removed.
15. koḍḍavāṇī · lemma · minor · Jacobi's headword Koṭṭuvāṇī not given. · Added.
16. tāmalittiyā (and koḍīvarisiyā, poṃḍavaddhaṇiyā, kosaṃbiyā, caṃdanāgarī) · lemma, gloss · minor · "(Skt
    Tāmraliptikā; Jacobi)" implies Jacobi's Sanskrit — he has only "name of a śākhā"; "fem. in -ā" without case. ·
    "Jacobi: name of a śākhā"; "nom. sg. fem.". (The four others the same, counted here.)
17. ajja-jasabhaddāo [1], niggayā, niggae, bhaṇiyā, imāo · gloss · minor · pinned to one line: "as printed; the chain
    after it wants the genitive" (wrong for unit 0, where the ablative is right), "agreeing with sāhā / gaṇe /
    therāvalī / sāhāo, aṃtevāsiṇīo". · Pins removed; imāo "(nom. pl. fem., Skt imāḥ)", lemma "ima (Skt idam; Jacobi)".
18. rohagutte, rohaguttehiṃto, dhaṇaḍḍhe, jaṃbunāmadhijje, godāsagaṇe, dāsīkhabbaḍiyā, soittiyā · lemma, gloss ·
    style · Jacobi's "n. pr." / "name of a śākhā" added (Jaṃbunāmadhijja is n. pr. in his glossary); "(Skt
    Godāsagaṇa)" dropped (Jacobi gives none; the compound is transparent); case added.
19. kāsava-gottehiṃto, kosiya-gottehiṃto [1] · gloss · style · gotta pinned "'of the Kāśyapa/Kauśika clan'". ·
    "clan; at the end of a compound, 'of the … clan'" + case (as 023 item 31).
20. __broaden__ · taṃ · minor · redundant: "taṃ jahā, namely" is the house rendering since 001 and is covered by the
    known jahā "as, namely"; no part has broadened taṃ for it. · Dropped.
21. __broaden__ · gaṇaharā · minor · redundant: the known "chief disciple heading a gaṇa" already covers Suhastin's
    pupils. · Dropped.
22. __broaden__ · aṃtevāsī · minor · "also nom. pl. masc. in -ī" contradicts unit 1's note (the plural is -iṇo; the
    lists keep the -ī form with plural subjects). · "also with a plural subject (duve therā aṃtevāsī …), where the
    plural is usually aṃtevāsiṇo".
23. __broaden__ · tti · minor · missing: known "thus (closes a quotation)"; here it closes a list (unit 10). · Added.
24. __broaden__ · nāmaṃ · minor · missing: known "name (nom./acc. sg. neut.)"; here adverbial, "by name, called"
    (Godāsagaṇe nāmaṃ gaṇe). · Added.
25. __broaden__ · some · minor · missing: known gloss makes the proper name Soma "one of Pārśva's eight gaṇadharas";
    here Soma is a pupil of Suhastin. · Added.
    nāge (a man's name, against the known karaṇa sense): checked, needed; kept.

Counts (gloss.json): major 3 · minor 20 · style 2.

### Refused (considered and rejected)
- Elāpatya, Vyāghrāpatya kept in `i`: Elā/vyāghra + apatya (ty → cc, a + a contracted) is regular sound for sound;
  units and glosses call both reconstructions, and the cch of Elāvaccha is reported as a probable misprint. Kept.
- Dhanāḍhya, Trairāśikā (regular, and Trairāśikā is the commentary's own word), the branch names Tāmraliptikā,
  Koṭīvarṣikā, Pauṇḍravardhanikā, Kauśāmbikā, Candranāgarī, the Ārya- branch names, Nāgila (g lost: regular),
  Tiṣyabhadra (ṣy → s with lengthening), Sumanobhadra, Kāmarddhi, Bhadrayaśas, Ṛṣigupta, Śrīgupta, Brahman: regular
  and secure; kept in Sanskrit form. Ukkosiya, Jāīsara, Vomila, Balissaha, Veṇā, Reṇā, Soittiyā, Koḍḍavāṇī,
  Dāsīkhabbaḍiyā already in Prakrit; kept.
- Koṭika in `l`/`i` beside the commentary's kauṭika: koḍiya ← koṭika is regular and the note gives the commentary's
  form. Kept.
- Iṃdadinna/Dinna/Jakkhadinnā lemmas "Skt Indradatta/Datta/Yakṣadattā" beside `i` Indradinna etc.: the equivalence
  dinna = datta is right and the unit 5 note explains the house keeping dinna. Kept.
- Jaṃbunāmadhijja rendered "the one named Jambū" though Jacobi enters it as n. pr.: his glossary also has
  nāmadhijja = nāmadheya, which is the note's analysis. Kept (n. pr. added to the gloss only).
- Known cattāri pinned "agreeing with mahāsumiṇe": a known entry, and its "also nom. pl." covers this use; not
  broadened.
- Footnote reports in units 13–28 rechecked on PDF 95–96 (fnn. 5.7–5.29, 6.1–6.19): right apart from change 3.
  Note-claims rechecked on PDF 135: note 4 (two views of Susthita/Supratibuddha and Koṭika/Kākandaka, pūjyatvād
  bahuvacanam), note 5 (vācanā differences from copyists; Koḍavaṇī / Kuṃḍadhārī; the gaṇa verse doṇha kulāṇa and
  ekavācanācāryayatisamudāyo gaṇaḥ; the Vaira branch from Vairasvāmin), note 6 (Chulue, Kosie gotteṇaṃ, Trairāśikā,
  "544 A.V.", the Vaiśeṣika out of the Trairāśika doctrine): right.
