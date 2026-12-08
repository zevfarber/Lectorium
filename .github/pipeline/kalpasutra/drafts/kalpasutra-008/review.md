# Review — kalpasutra-008 (Jinacaritra §§44–51: dreams 12–14; Tisalā wakes and tells the king; his first reading)

## Pass 1

Checked all 45 units against the established text (source/established/kalpasutra-008.json), conventions.md, the
published 001, 002 (§§5–12: Devānandā's waking, report and Ṛṣabhadatta's reading, which §§47–51 follow), 003
(Śakra's chain of joy, the footstool), 005 (jeṇ’eva), 006 (§§31–32, the bed, gaya-usabha-gāhā, the incense) and
007 (dreams 5–11), and Jacobi 1879 read from the Wellcome scan: text and footnotes pp. 46–48 (PDF index 61–63, all
footnotes for §§44–51 read on the image, the doubtful ones at zoom 5–8); his notes to §§44 and 46 (p. 106) and the
general notes on piva, māna/unmāna/pramāṇa, vaḍiṃsaya and dropped case endings (pp. 100–101); the Additions and
Corrections (PDF index 190–191, image); and every glossary entry the notes cite (OCR, with the scan for teya p. 148,
dhagadhagāiya p. 149, īhāmiga p. 135, sāya p. 170).

Edits made by script (str.replace with single-occurrence asserts, fields l/i/n only). `t` untouched: all 45 `t`
identical to the draft, and each block's units joined by single spaces equal the block text (9/3/4/2/1/8/2/3/5/8
units for §44, §45, §46, 46b prose, 46b verse, §§47–51).

### Changes (unit · field · severity · what was wrong · what was done)

1. 3 · n · major · "Īhāmiga is īhāmṛga, 'wolf' (Jacobi's glossary)": the glossary (p. 135) has only
   "īhāmiga (°ya) īhāmṛga 44, 63", with no meaning. The note put a meaning in Jacobi's mouth. Now: Jacobi gives
   only the Sanskrit word, usually taken as "wolf", and the animal is not certain.
2. 8 · n · major · "his glossary enters uvabhoga for this section but not the whole word, and the analysis is not
   certain": the glossary also enters "sāya sāta 44" (p. 170, image) beside "uvabhoga upabhoga 44". So sāta + upabhoga
   is Jacobi's own analysis, and the note hid that. Rewritten to say so. C's variant also corrected: the footnote
   prints sāvaogabhogaṃ, with long ā, not savaogabhogaṃ.
3. 8 · l · minor · "pleasure-enjoyment-made": "made" is not in the word (sāta-upabhoga, a bahuvrīhi "having the
   enjoyment of pleasure"). → "for-pleasure-enjoyment". i ("made for pleasure and enjoyment") kept as idiom.
4. 1 · n · minor · "Jacobi's glossary takes it as a word for 'pillar' (stambha)": true, but it hid how odd his entry
   is. The scan prints "teya treya (stambha) 44". The entry is now quoted as printed.
5. 6 · n · minor · The commentator's variant was given as "sarasaṃga". Footnote 44.12 prints "kvacit sārasaṃga S",
   with long ā. Corrected, and the source is now named.
6. 14 · n · minor · "manuscripts C and H have annamannaṃ": footnote 46.5 is "aṇṇamaṇṇaṃ CH, annamannaṃ E, annumannaṃ
   M". Corrected. The glossary claim for aṇuppainna is also made exact: Jacobi enters the word under his corrected
   spelling, "aṇupainna anuprakīrṇa 46".
7. 19 · n · minor · "in the words used of Devānandā in §5": §5 is "te sumiṇe pāsittā …". The phrase ime eyārūve orāle
   … coddasa mahāsumiṇe comes from §4, where it has the epithets kallāṇe … sassirīe as well. → "§§4–5 (without the
   epithets kallāṇe … sassirīe)".
8. 31 · n · minor · "Devānandā's question of §7, in the same words": §7 reads "eesi ṇaṃ, Devāṇuppiyā! orālāṇaṃ jāva
   coddasaṇhaṃ …", not "taṃ eesiṃ, sāmī! orālāṇaṃ coddasaṇhaṃ …". → "nearly word for word", with the §7 wording
   quoted.
9. 37 · n · minor · "manuscript A leaves out the passage that follows here": footnote 51.2 stands at kallāṇā, in the
   middle of this unit, not after it. Placed correctly ("set at kallāṇā … the passage that begins there").
10. 20 · n · style · "it is printed with a space each side": Jacobi prints kalaṃbu[puppha]yaṃ solid. The spaces are
    this edition's. Now says so.
11. 20 · i · style · The bracketed puppha was bracketed in l but not in i. 001 and 002 keep the brackets in i
    ("[without delay]"). → "like a kadamba [flower] struck by a shower of rain".
12. 38 · n · style · "a bold figure 300 … as the manuscripts keep it". The figure is a Devanagari ३०० (004 and 006 call
    their १०० and २०० Devanagari figures). The claim about the manuscripts is now hedged ("it seems"), as in 004,
    and the note ties the figure to the earlier ones.
13. 41 · n · style · "Every word is a masculine accusative singular", but amhaṃ in the same unit is genitive (as the
    note itself says). → "Every kula- compound".

### Verified and kept (selection)

- Additions and Corrections (image, PDF index 191): "p. 46 l. 23 aṇuppainnaṃ read aṇupainnaṃ and add a note:
  aṇupaiṃtaṃ B" (unit 14); "p. 47 l. 26 sassirīyahiṃ read sassirīyāhiṃ" (unit 36). Both are reported correctly,
  and in both the text is kept as printed. There is no entry for pp. 46–48 beyond these. The p. 51 l. 8 "rayaṇa bhatti"
  entry concerns a later section, not §48.
- Footnotes, every claim in the notes, all checked on the image: 44.2 tea BCE, taiya H; 44.7 gaṃdhavvovajjhamāṇa
  kvacit S; 44.15 sāto° M; 44.14/46.6 pe° H; 45.2 M adds masāragalla; 46.1 kh H; 46b.4 M om. (daṭṭhūṇa); 46b.7 savve
  CH; 46b.10 arahā EHM; 47.7 haya not in BCH; 47.8 kayaṃba EHM, kalaṃba BC, pupphagaṃ BCEHM; 48.6 nisiittā A; 49.2
  not in CH, they add sutta; 49.3 vasaha CM, om. B; 50.5 down to hiyae om. in M, indicated by jāva; 50.11 aṇupa°
  CEHM, S; 51.15 kula-vitti-karaṃ CEHM, kvacid api dṛśyate S.
- Jacobi's notes: §44 (vāsāṅga per the Gandhamālinī); §46 (jvālojjvalanaka, ārṣa loss of the case ending, "tena";
  the descriptions of the dreams missing in many copies, worded differently and left unexplained by many
  commentators); the list of dropped case endings ("ujjalaṇaga in § 14"); māna/unmāna/pramāṇa = volume, weight,
  length (unit 44, "bulk, weight and height/stature").
- Glossary equivalents cited, each found: teya (stambha); payara pratara (pattraka) 44; vālaga vyāla(ka);
  saṃsatta (śvāpadaviśeṣa); gaṃdhavva gandharva 44; aṇunāi anunādin 44; seya śveta 44; dippaṃta and dippamāṇa
  dīpyamāna (41, 44); pulaga pulaka, vera vaira, sāsaga sasyaka, kakkeyaṇa karketana, sogaṃdhiya saugandhika, phaliha
  sphaṭika, haṃsagabbha haṃsagarbha (a jewel) 45; aṃta anta 45 (so "edge" in unit 10 is right, not antar as in §38);
  tuṃga id., sannikāsa saṃnikāśa 45; dhagadhagāiya (crackling); taratama id.; katthai kutracit 46; payaṃta pacat
  46; sihi śikhin; suviṇa svapna 46; daṭṭhūṇa dṛṣṭvā 46; aravimda id. 46; caudasa caturdaśan 46; vakkaṃta apakrānta;
  maṇāma manorama 47; maṇunna manojña 47; palhāyaṇijja prahlādanīya 47; aturiya, avilaṃbiya 5, 47; vaṇṇao varṇakaḥ
  49; maṇṇe (ṇṇ) manye 49; sāmi svāmin 49; sāhāviya svābhāvika 50; saṃlavamāṇa saṃlapat 50; caṃcumālaiya
  cañcumālita (pulakita) 15, 50; vaggūhiṃ vāgbhis 50; rajja rājya 51; sokkha saukhya 51; naṃdi °kara 51.
- Consistency: tao puṇo "Then again" in l and "Then" in i (as 007); picchai "sees"/"she saw"; the figures 12.–14.
  in i and noted as numbers, not words; the memory-verse names; the gaya-usabha-gāhā rendering of 006 §31;
  the §32 bed restored in unit 29's i exactly as 006 gives it (ohīramāṇī there is single, so "drowsing" is right);
  the chain of joy and haya-hiyayā (002 §12); the dream epithets; the Śakra image with "-like-" in l (003 unit 15);
  jeṇ’eva "where-indeed … there-indeed" (005); "having heard and pondered"; Devāṇuppie "beloved of the gods"; 2 ttā
  restored as absolutives; saṃlavamāṇī/-e 2 "addressing, addressing" / "again and again"; all three jāva rendered
  "…" in l with the skipped words restored in i (units 20, 28, 36, each checked word for word against §47 and §5).
- Verse: four l lines for four t lines; the āryā scansion (12/18/12/15) checked, which confirms vakkamaī's long ī.
- Grammar labels, unit by unit: the case strings of the three dream sections; the -iṇā in-stem instrumental (5);
  the bahuvrīhis (2, 4, 17, 43); present, passive and causative participles (5, 10, 13, 26); the gerundives in
  -aṇijja; the absolutive daṭṭhūṇa (the first -ūṇa in the published text, confirmed); the futures bhavissai and
  payāhisi; the genitive absolute (40); sayaṇijje locative and neuter (24); feminine nominative participles (17, 27).
  No error found.

### Considered and refused

- Unit 1 l "eight-thousand" against i "a thousand and eight": the note gives the reason and the alternative. A
  literal l with an interpretive i is the house pattern. Kept.
- Unit 6 i "from perfumes and their ingredients": the commentary (vāsāṅgāni vāsānāṃ … taddravyāṇi ca) supports
  taking perfumes and their ingredients together. Kept.
- Unit 20: footnote 47.6, "not in ACH", stands after tuṭṭha before jāva. It is unclear whether it refers to jāva, so
  nothing was added.
- Unit 26: saṃlavamāṇī glossed Skt saṃlapantī, though the form is in -māṇa. Jacobi's glossary gives saṃlapat, so
  this was kept.
- Unit 41: the commentator's variant heuṃ (fn. 51.14, pāṭhāntara S) is not reported. It is optional, and the note
  does not claim to list all variants.
- Unit 17 "another scan has -majjhe": on the Wellcome image the last letter does look like -o. The note already says
  the reading is not quite certain, and only the locative construes. Kept.
- Unit 24 note "by which way … by that way" against l "where-indeed": the note explains the idiom; the l follows
  005. Kept.

Totals: 2 major, 7 minor, 4 style.

## Pass 2

Re-checked all 45 units after pass 1, and every entry of gloss.json: 123 keys, 297 member entries and the
`__broaden__`. Each entry was checked against the form's ending, the units' notes, the published glossary
(source/forms.json: khattiya, āṇaṃdiya, sābhāviya, kalaṃbuya …) and Jacobi's glossary. The OCR was used to find each
entry, and the scan to read it. Pages viewed: 132, 133, 134, 135, 138, 140, 146, 147, 148, 149, 150, 155, 159, 161,
166, 167, 170 and 172.

All 15 words the glosser marked "(not in Jacobi's glossary)" were looked up on the images. **14 of them are in his
glossary**, mostly cited for exactly these sections:
- taruṇa id. 42, 44 (p. 146)
- sūra sūrya 39, 44 (p. 172)
- kālāgaru kālāguru 32, 44 (p. 140)
- parisiccamāṇa pariṣicyamāna 46 (p. 155)
- māyā mātṛ, Nom. sing. 46 (p. 161)
- asaṃbhaṃta a-sambhrānta 5, 47 (p. 133)
- saṃlavamāṇa saṃlapat 50; °ī 47, 48 (p. 167)
- abbhaṇunnāya abhyanujñāta 47 (p. 132)
- bhadda bhadra, °āsana 5, 48 (p. 159)
- vīsattha viśvasta 5, 48 (p. 166)
- sāmi svāmin 49 (p. 170)
- āṇaṃdiya ānandita 5, 15, 50 (p. 134)
- ogiṇh. ava+√grah, °ai 50 (p. 138)
- sāhāviya svābhāvika 50 (p. 170)

Only kuṃjara is truly absent: it is not between kucchi and kujjā on p. 140.

Edits were made by script: gloss entries addressed by key, index and field, with an assert on the old value; units
by str.replace with single-occurrence asserts; `t` never touched. After editing:
- both files parse;
- the gloss key set equals novel-forms.json (123);
- every key still has at least one entry per member, in order (297 entries);
- the 45 units still tile the 10 blocks, and every `t` is identical to the draft.

### Changes: gloss.json (form · member · severity · what was wrong · what was done)

1. 15 entries · lemma, gloss · major · The 14 words listed above (16 entries, since saṃlav serves both saṃlavamāṇī
   and saṃlavamāṇe), plus āloya in niccāloyaṃ ("not in Jacobi's glossary"), when Jacobi enters "āloya āloka … 44"
   (p. 134). The OCR check had missed them. The false notes were removed; the Jacobi tags were added; the -ia stems
   became -iya as in Jacobi and the published glossary (āṇaṃdiya, sāhāviya; khattie's khattia → khattiya, style). Two
   useful facts were added where they belong: kālāguru printed kālāgaru in §32; sāhāviya spelt sābhāviya in §8. In
   gaṃdhavvopavajjamāṇa the note now applies only to upavajjamāṇa: "gaṃdhavva gandharva 44" is in Jacobi.
2. sāovabhogaṃ · sāa + uvabhoga · major · "the analysis is uncertain (the compound is not in Jacobi's glossary, which
   has uvabhoga alone for this section)". Jacobi also enters "sāya sāta 44" (p. 170), and the entry now contradicted
   the corrected unit 8 note. The lemma is now sāya (Jacobi), and the compound is named as a bahuvrīhi, "having the
   enjoyment of pleasure".
3. uttama-…-naha-ppaīvaṃ · ppaīva · major · "Jacobi paiva": he enters paīva, the same error that pass 2 of 007
   corrected. "The compound is a bahuvrīhi, 'with a lamp of the sky'" also misread the phrase: the palace *is* the
   lamp of the sky (unit 1, i "a lamp in the sky, shining with …"). Corrected, with acc. sg. masc. and the pp at the
   seam.
4. same · teya · minor · Lemma "Skt stambha, Jacobi" gave Jacobi's explanation as the Sanskrit equivalent. → Jacobi's
   entry quoted as printed: "treya (stambha)".
5. kaṇaga-…-samujjalaṃ · samujjala · minor · "Jacobi samujjyala" is an OCR garble of samujjvala. Tag simplified.
6. īhāmiga-… · īhāmiga · minor · "wolf", stated flatly. Jacobi gives only Skt īhāmṛga. Hedged, as in unit 3.
7. īhāmiga-… · citta; kālāguru-… · uddhuyābhirāma · minor · Both were called bahuvrīhis, but each compound is a
   tatpuruṣa adjective ("variegated with patterns of …"; "delightful with the fragrance … wafted"). Relabelled, in the
   style of 007 pass 2 (adjectival finals marked adj.).
8. mahi-yala-paiṭṭhiyaṃ · paiṭṭhiya; aṇuppainnaṃ; payaṃtaṃ; aṃbaraṃ · minor · paiṭṭhiyaṃ was "acc. sg. neut.", but it
   agrees with rāsiṃ, which is masc. aṇuppainnaṃ and payaṃtaṃ were "masc./neut.", but both belong to the fire, which
   is masc. ambara was "masc./neut.", but it is neut. All corrected.
9. dhārā-haya-kalaṃbu · kalaṃbu · minor · "Jacobi kalaṃbaya" is invented: his entry is kalaṃbuya 5 v.l., 8, 47. The
   gloss "kadamba tree" became "kadamba (flower)", the first part of kalaṃbuya. In yaṃ, "neut." was dropped (as in
   the published kalaṃbuyaṃ).
10. kaṃtāhiṃ · kaṃta · minor · "Jacobi kamti": his kaṃti is kānti, "loveliness" (p. 139), a different word. Tag
    removed.
11. kula-kitti-/diṇa-/naṃdi-/jasa-/vivaddhaṇa-karaṃ · kara · minor · "Jacobi id.": Jacobi's "kara id." is kara,
    "hand" (36, 59, see karayala). Tag removed in all five.
12. ahīṇa-…-sarīraṃ · sarīra; māṇ’-…-aṃgaṃ · aṃga · minor · Both were labelled "acc. sg. neut.", but these are
    bahuvrīhi finals agreeing with dārayaṃ, which is masc. Relabelled.
13. eyārise, suviṇe, mahāyaso · lemma · minor · Jacobi's forms were misquoted: "etadṛśa" (he has etādṛśa, p. 138);
    "suvina" (OCR); "Jacobi jasa" (he enters mahāyasa mahāyaśas 14, 46, p. 161). Corrected.
14. dhārā-haya-nīva-…-kūve · caṃcumālaiya · minor · "a native word" was added to Jacobi's "(pulakita)". He gives Skt
    cañcumālita and says nothing of deśya. Removed.
15. jāl’-ujjalaṇaga · ujjalaṇaga · minor · It was tagged "Jacobi", but the word is cited in his notes ("ujjalaṇaga in
    § 14"), not in his glossary. Said so.
16. pulaga-… · pavāla, kakkeyaṇa; mahi-yala · yala; īhāmiga-… · vaṇalaya; aṇuppainnaṃ · style · Jacobi's own
    headwords were added: prabāla, kakkeaṇa, mahiyala mahītala, vanalatā, and aṇupainna (under which he enters the
    word).
17. māṇ’-…-aṃgaṃ · ummāṇa, ppamāṇa · style · "(uncertain)" was replaced by Jacobi's note (weight; pramāṇa "length"),
    and the pp at the seam is noted.
18. niccaṃ; __broaden__ seyaṃ · style · niccaṃ is relabelled as an adverbial acc. sg. neut. The broaden entry now
    says it is a different word: "also a different word, seya (Skt śveta; Jacobi): white (acc. sg. masc./neut.)". The
    known gloss is seya = śreyas, and Jacobi has two separate entries (seya śveta 44; seyaṃ śreyas 21).

### Changes: units.json (unit · field · severity · what was wrong · what was done)

19. 9 · n · minor · "The Sanskrit equivalents are Jacobi's: … pavāla pravāla". Jacobi has prabāla 45 (p. 155). →
    "pavāla prabāla (pravāla)".
20. 14 · n · style · My pass-1 edit left a broken sentence ("Aṇuppainna, …, Jacobi's glossary, which enters it …,
    takes as …"). Rewritten as "is taken by Jacobi's glossary … as Skt anuprakīrṇa".
21. 20 · n · style · My pass-1 edit left two clauses joined by a semicolon after "a kadamba flower". Split into two
    sentences.

### Re-read of units.json

The other pass-1 edits (units 1, 3, 6, 8, 19, 31, 37, 38, 41) read correctly and agree with the corrected glosses
(īhāmiga, sāovabhoga, teya, kālāguru). No other slip was found. The pass-1 note in unit 23, "asaṃbhaṃta is new
here", stands: Jacobi's glossary cites §5 for it, but §5's printed text has no asaṃbhaṃtāe (the citation must be to a
reading in his apparatus), so in the text the word is new here.

### Known forms

All 107 known forms were checked against their uses here. Only seyaṃ needed broadening (item 18). The others cover
their uses here, among them puṇa, sihiṃ, ime and subhe (acc. pl. masc.), jaṃ (acc. sg. fem.), taṃsi (loc.), ke,
kallāṇe (nom. sg. masc.), se, te, eyam aṭṭhaṃ and the gerunds.

### Considered and refused

- Entries finer than the hyphen members (naha-ppaīvaṃ's mahāmaṇi split into mahā + maṇi; mahāraveṇaṃ;
  mahāyaso; kula-diṇakaraṃ): a finer split, as in 007. Kept.
- Contractions given as one combined entry (gaṃdhavvopavajjamāṇa, saddāṇunāiṇā, uddhuyābhirāmaṃ, bhaddāsaṇaṃsi,
  sāovabhogaṃ): the 006/007 style. Kept.
- "masc./neut." labels where the head noun allows only one gender but nothing else is wrong (e.g. aṃtaṃ, tuṃgaṃ,
  pūrayaṃtaṃ): the published glossary uses the same form for general entries. Only the clearly wrong ones were
  changed (item 8).
- saṃlavamāṇī "pres. participle middle": the form is in -māṇa. Jacobi's equivalent saṃlapat is now in the lemma.
  Kept.
- Jacobi tags I could not read cleanly in the OCR and did not find on the pages viewed (maragaya, caṃdappaha,
  acavala, naha, dīva): no contrary evidence, and the equivalents are regular. Kept.
- vaggūhiṃ's lemma has no Sanskrit stem: Jacobi's headword is the form itself (vaggūhiṃ vāgbhis). Kept.
- gāhā "nom. sg. fem." in usabha-gāhā: the word stands as a cited label, and the nominative is the natural reading.
  Kept.
- vaṇṇao's stem is given as vaṇṇaa: Jacobi's headword is the form vaṇṇao, and the published glossary uses -a stems
  (aṃtia). Kept.

Pass 2 totals: 3 major, 13 minor, 5 style (gloss: 3 major, 12 minor, 3 style; units: 1 minor, 2 style).
