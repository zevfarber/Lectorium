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
