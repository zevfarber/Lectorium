# Review — kalpasutra-009 (Jinacaritra §§52–60: Triśalā accepts the reading and keeps the dream-vigil; the hall is prepared; the king rises and goes to the gymnasium)

## Pass 1

### What was checked

All 46 units against the established text (source/established/kalpasutra-009.json), conventions.md, the
establish log, the packet and known-forms.json; the pilot 001; for consistency 002 (§§10–12: Ṛṣabhadatta's reading
and Devānandā's answer, which §§52–53 follow; the añjali of §§5 and 12; haya-hiyayā; aṇuvūhai), 003 (§13, the
formula of assent; the footstool), 004 (saddāvei), 005 (§§26–27: the order formula, āṇāe viṇaeṇaṃ, khippām eva,
paccappiṇaha, karayala jāva), 006 (§32, the incense and flowers) and 008 (§§47–51: the walk, sāmī, raṇṇā,
abbhaṇunnāyā; the review format).

Jacobi 1879 read from the Wellcome scan: text and every footnote for §§52–60 on pp. 48–50 (PDF index 63–65; the
page images were read at zoom 2.5–3.2, and viṃhaṇijjehiṃ at zoom 8). Note: printed page p is at PDF index p + 15
(0-based), which is page p + 16 counted from 1. Also read: his notes to §§56, 59 and 60 (p. 107, OCR) and to §5 on
sirasā vattaṃ (OCR); the Additions and Corrections (image, PDF index 191; OCR for the first page); and every
glossary entry a note cites (OCR of both scans; rayāv- on p. 162 and laṭṭha on p. 163 checked on the image). No
translation was opened.

Edits were made by script: str.replace, each with an assert that it occurs exactly once, on fields l, i and n only.
Afterwards all 46 `t` were checked identical to the draft, the key sets were unchanged, and each block's units,
joined by single spaces, still equal the block text (2/3/6/2/1/7/8/7/10 units for §§52–60). 33 fields changed.

### Changes (unit · field · severity · what was wrong · what was done)

1. 6 · n · major · "the sixth clause, icchiya-paḍicchiya, … is new against §13". This is false by Jacobi's own
   Additions and Corrections (image): "p. 36 line 4 add icchiya-paḍicchiyam eyaṃ, Devāṇuppiyā! after Devāṇuppiyā!".
   Line 4 of p. 36 is in §13. Rewritten: the clause is not printed in §13, but Jacobi's corrections add it there, so
   Triśalā's formula is Devānandā's without taham eyaṃ. (The published 003 does not report this correction. That is
   outside this part's scope, so it is raised in the report for QUESTIONS.md.)
2. 4 · l · minor · haya-hiyayā was given as "heart-struck". 002 §12 and 008 §47 publish "heart-carried-away", and the
   draft's own i says "her heart carried away", so l and i did not match. → "heart-carried-away". The note still
   gives Jacobi's hata (glossary "haya hata 15, 53. see āhaya", verified) and calls the sense uncertain.
3. 22 · l · minor · The same "heart-struck" → "heart-carried-away". In the n the two senses are reordered to match.
4. 22 · n · minor · The añjali to restore was quoted as "kara-yala-pariggahiyaṃ dasa-nahaṃ sirasā vattaṃ matthae …
   (§5)". §5 prints sirasā vattaṃ before dasa-nahaṃ (002 unit 8); this order is the one in §12. → "(so in §12; §5 has
   sirasā vattaṃ before dasa-nahaṃ)".
5. 2 · l, i · minor · aṇuvūhai was "confirms" / "confirmed it". 002 §11 publishes "praises" / "he praised them". →
   l "praises", i "he praised them a second time, and a third".
6. 2 · n · minor · "usually traced to Sanskrit anu-bṛṃh" did not name its source. Jacobi's glossary (verified) has
   "aṇuvūhai (°bū°) anuvṛṃhati 11, 53". The note now cites it, and says the rendering "praises" is the one used in §11.
7. 5 · n · minor · "the printed ṭṭh is probably a misprint". Jacobi prints asaṃdiṭṭham twice, here and in §13, while
   his glossary has only "asaṃdiddha a-saṃdigdha 13". The Additions state that he did not make the spelling uniform
   and usually followed manuscript A. So "probably a misprint" overstates the case. The note now says it may be the
   manuscripts' spelling, and that the sense is the same either way.
8. 13 · i · minor · "and when they had come, he spoke thus". The arrival is not in the text: 2 ttā is saddāvittā.
   → "and having summoned them, he spoke thus".
9. 29 · i · minor · The i left out the subject of the whole of §59, "tate ṇaṃ Siddhatthe khattie". Units 30–35 never
   name him, so the reader met only "he" in 35. → "Then the kṣatriya Siddhārtha, early in the morning, …".
10. 30 · l · minor · aha-paṃḍure was "then-pale". That commits to atha, which the note itself calls uncertain. →
    "then(?)-pale".
11. 30 · n · minor · "his glossary explains ahā = yathā only in ahakkama". True, but it hid that the glossary also has
    "aha atha S. 43", for a passage of the Sāmācārī only, and has no entry for this aha. Now stated exactly. The
    footnote "ahā CEM" was verified.
12. 31 · n · minor · Footnote 59.8 at sarise (image) reads "not in BEM, S kvacit." The draft said it was unclear
    whether the note covers one word or the whole compound. Jacobi puts a note on a single word unless he says
    otherwise: footnote 17 says "this compound" when it means the compound. And B, E and M do have the bracketed
    compound (only A lacks it, fn 17). So without the word those copies run the red list straight on into the
    bracketed one, which ends in its own sarise. The note now reads the footnote as covering the one word ("it seems").
13. 32 · n · minor · Footnote 17. On the image it sits before kamalāyara, right after the closing bracket, and reads
    "not in A, kvacit S.; in CH this compound and 19 after bohae." The "19" is Jacobi's footnote 19, set after
    jīva-loe), which reads "not in A": it is the second bracketed passage. So in manuscripts C and H both the
    bracketed compound and the passage ahakkameṇa … jīva-loe stand after kamalāyara-saṃḍa-bohae. The draft's
    "exactly how they order the words is not clear from the note" was over-hedged and has been replaced with this
    reading.
14. 34 · l, i · minor · khaciya was "dappled". The note itself gives Jacobi's glossary "khaciya khacita (piñjarita)"
    (verified), meaning tinged tawny or reddish-yellow, not spotted. → "tinged" in l and i.
15. 39 · i · minor · vāmaddaṇa was "limb-twisting" in l but "wrestling" in i, which also gave wrestling twice
    ("wrestling and bouts of wrestling"). → "practice, leaping, twisting of the limbs, bouts of wrestling".
16. 40 · n · minor · "names of costly medicated oils … the names are explained in more than one way". That comes from
    outside knowledge that Jacobi does not give: his glossary has only "pāga pāka 60" and his notes say nothing. Now:
    the names are literally "hundred-cooked" and "thousand-cooked", Jacobi does not say what the numbers count, and
    "cooked … times" (as in i) is only the plain sense of the words.
17. 41 · l · minor · mayaṇijja was "exhilarating". Jacobi's glossary has "madanavardhana-kara 60" and the commentary in
    his notes has "manmathavardhanīyaiḥ", and the i already says "stir desire". → l "desire-rousing". The n now cites
    both sources.
18. 41 · n · minor · Two misquotations. (a) "viṃhaṇijja (Jacobi: bṛṃhaṇīya)": the glossary and the notes both print
    vṛṃhaṇīya. → "Jacobi: vṛṃhaṇīya, that is bṛṃhaṇīya". (b) jiṃthaṇijjehiṃ was "a word he could not explain". The
    glossary enters it as "jiṃthaṇijja ? 60 v. l.", and the note now says exactly that. It also places the addition,
    which footnote 60.7 sets after pīṇaṇijjehiṃ. The rest checked: 60.8 "AB add dappaṇijjehiṃ" after dīvaṇijjehiṃ;
    60.10 "not in A" on both viṃhaṇijjehiṃ and dappaṇijjehiṃ. The printed form is viṃhaṇijjehiṃ, with a dot under the
    m (zoom 8).
19. 43 · n · minor · "uvvalaṇa, which Jacobi's glossary gives as udvalana, 'rubbing' (probably … with a paste)". The
    glossary has only "uvvalaṇa udvalana 60", with no meaning, and the paste is outside knowledge. → Jacobi gives only
    Skt udvalana; the word is taken here as "rubbing (down)" and the exact sense is uncertain.
20. 27 · n · minor · "2 ttā stands for rayāvittā", while unit 20 has rayāvettā. Jacobi's glossary (image, p. 162)
    reads "rayāv. caus. of √rac. °ei 63; °iṃti 58; °eha 57, °ettā 57, 58, 63", so rayāvettā is his form for §58 too.
    Aligned with unit 20 and the glossary.
21. 12 · i · minor · paḍijāgaramāṇī 2 is doubled by the figure 2 (the note: "she keeps watch on and on"), but the i
    ("stayed awake and kept the dream-vigil") did not show the doubling. Compare ohīramāṇī 2, "drowsing and drowsing",
    in 006 and 008. → "she remained awake, keeping the dream-vigil on and on, with talk …".
22. 4 · n · style · "(mastake: st → tth, k → y lost)" was garbled. → "the k lost between vowels".
23. 13 · n · style · "kauṭumbika-puruṣa: t → ḍ" → "ṭ → ḍ". The Sanskrit has a retroflex ṭ.
24. 15 · n · style · "(k → y lost)" → "(k → y)". The cow-dung plaster (flagged by the drafter) was not from Jacobi.
    It is now kept only as marked general background: the text does not say what the floor is smeared with.
25. 1 · n · style · "The hearer knows that the boy will in the end leave the kingdom …" (flagged). Kept, because the
    Kalpasūtra itself narrates his renunciation, so this is not outside knowledge about the text. Reworded to "as this
    text will tell, … leaves the household for the ascetic life instead". Mahāvīra never rules, so "leave the kingdom"
    was loose.
26. 10 · n · style · The footnote reading was verified on the image: 54.9 "CH add sayaṇijjaṃ durūhai, 2 ttā"; 54.10
    evaṃ "not in A"; 54.11 vayāsī "not in AB". So the note's "A lacks evaṃ, and A and B lack vayāsī" is right. Its
    further guess that in those copies §55 "could be read as her thought" was speculation, and it has been dropped.
27. 23 · i, n · style · ‘evaṃ sāmi!’ was "Yes, my lord!". 005 §27 renders the same assent evaṃ as "So be
    it" (‘evaṃ jaṃ devo āṇavei’, "So be it, as the god commands!"). → "So be it, my lord!", and the note points to §27.
28. 28 · n · style · vattaṃ (flagged). The house rendering "circling" (002, 003, 005) is kept. The note now says that
    Jacobi's vyāpta is argued in his note to §5 (OCR: "I think vatta is the equivalent of vyāpta", against the
    commentary's śirasy-āvarta and śirasā aprāptam) as well as given in his glossary ("vatta vyāpta 5, 12, 15 etc.",
    verified).
29. 32 · n · style · "(Jacobi: japā, the red China rose)": the glossary has only "jāsuyaṇa japā 59". → "(Jacobi:
    japā; the japā is the red China rose)".
30. 34 · n · style · "which C and H place elsewhere" → "directly after kamalāyara-saṃḍa-bohae", following the reading
    of footnote 17 (change 13).
31. 37 · n · style · The glossary entry is "aṭṭaṇasālā vyāyāmaśālā or pariśramaśālā 60, 102", and the commentary (note
    to §60) gives "vyāyāmaśālā". The note now separates the two sources and gives both of the glossary's words.

### Verified and kept (selection)

- Additions and Corrections: there is no entry for pp. 48–49. The p. 50 entries (l. 5 "nāṇa read nāṇā", l. 19
  "naddha") fall in §61 and belong to the next part.
- Footnotes, every one the notes cite, checked on the image: 52.8 vatī A; 53.1 u HM, 53.2 du° BEM, 53.3 aṇub° H,
  53.4 tae BEM, 53.8 °talaṃ A; 54.2 M adds taham eyaṃ sāmī, 54.3 om. in C (the three sāmī), 54.5 eyaṃ BCHM,
  54.6 vay° BEM, 54.7 °āto CH, 54.8 gatīe A, 54.9–11 (see 26); 55.2 ṇṇ A, 55.3 ti A, om. in B, 55.4 °baṃdh° C; 56.1
  tae BCEM, 56.2 °ia BE; 57.3 suia CM, not in AH, 57.5 ṇṇ A, 57.6 °garu A, 57.7 ya not in H, 57.8 °ve° A, 57.9 mama EM,
  57.11 not in ABM; 58.3/58.4 °ṭṭhā AB, tuṭṭha not in AB, 58.6 °iyāo A, °iāto CH, 58.8 suci A, suia EM, 58.9 °aṃti E,
  °itti H, 58.10 °ito A, 58.11 dasa-nahaṃ not in AB; 59.3 ahā CEM, 59.9 °aya CHM, S, 59.18 not in BEM (ahakkameṇa uie
  divāyare), 59.19 not in A; 60.1 sayaṇijjāo abbhuṭṭhittā M, 60.2 joga BCE, joggaṇa M, 60.3 saṃte not in AB,
  60.5 tillaga A, tella C, 60.16 niuṇehiṃ not in AB, niuṇa-sippovagaehiṃ kvacit S, 60.19 chaṃdehiṃ A, 60.20 M adds
  purisehiṃ, 60.21 tth A, 60.25 S adds kheya kvacit.
- Jacobi's notes (OCR): §56 "kauṭumbikapuruṣān ādeśakāriṇaḥ"; §59 pahara shortened per Hem. I 68; §60 aṭṭaṇaśālā =
  vyāyāmaśālā, karaṇāni mallaśāstraprasiddhāni, śrānta in general and pariśrānta in every limb, and the gerundives
  (prīṇanīya = rasa-rudhirādi-dhātu-samatā-kārin; dīpanīya = agni-janana; madanīya; vṛṃhaṇīya = māṃsopacaya-kārin;
  darpaṇīya = bala-kara). All are reported correctly.
- Glossary entries cited, each found: rajjavai (°ī) rājya-pati 52, 80; vinnāya (ṇṇ) vijñāta 10, 52; mitta mātra;
  ummukka; jovvaṇaga; docca, tacca; tate tatas 56, 58, 59; haya hata 15, 53; matthaya mastaka 53; asaṃdiddha 13;
  icchiya īpsita, paḍicchiya pratīpsita; sacca, tubbhe; laṭṭha laṣṭa (manohara) 34–36, 40, T. 55 (image); devaya,
  dhammiya, kahā 55; jāgariyā jāgarikā 55; paḍijāgaramāṇī; paccūsa 56; saddāv- 56; khippa … khippām eva 26, 29, 57,
  64; bāhiriya 57, 58; uvaṭṭhāṇa (°sālā); suiya śuci v. l. (the glossary marks it v. l.); sammajjiya; uvalitta;
  uvayāra upakāra or upacāra; kuṃdurukka, turukka id.; gaṃdhiya gandhika 32, 57; gaṃdhavaṭṭi gandhavarti; mam’ 57;
  āṇattiyā ājñapti(ka) 26, 29, 57, 58; vutta ukta; sāmi svāmin 49, 58; ummilliya unmīlita 59; pabhāya; pagāsa
  prakāśa 39, 59; kiṃsuya kiṃśuka; suya śuka 59; guṃj’addha guñjārdha 39, 59; baṃdhujīvaga; pārāvaṇa pārāvata 59;
  parahuya parabhṛta 59; loyaṇa locana 59; jāsuyaṇa japā 59; hiṃguluya hiṅgulaka 59; niyara nikara 59; airega
  atireka 34, 59; rehaṃta rājamāna 59; bohaya bodhaka 16, 59; saṃḍa ṣaṇḍa 59; rassi raśmi 59; jalaṃta jvalat 59;
  vva iva (after vowels) 59; aparaddha aparāddha 59; aṃdhayāra; bālāyava bālātapa 59; kuṃkuma id. 59; khaciya
  khacita (piñjarita) 59; jogga yogya 60; vaggaṇa valgana; vāmaddaṇa vyāmardana; saṃta śrānta, parissaṃta
  pariśrānta 60; pāga pāka 60; tilla taila 60; āiya ādika 60; dīvaṇijja, dappaṇijja (bala-), mayaṇijja; abbhaṃgiya
  abhyakta 60; camma carman 60; abbhaṃgaṇa abhyañjana, parimaddaṇa; nimmāya nirmāta (abhyasta) 60; cheya cheka 28,
  29, 60; dakkha, paṭṭha praṣṭha, kusala, mehāvi 60; taya tvac 60; roma; parikammaṇa parikarman 60; saṃvāhaṇā,
  saṃvāhiya 60; avagaya apagata 60.
- Consistency: §52 follows 002 §10 word for word (l and i identical); the §51 verdict restored in unit 2 matches 008
  units 37–38, including the order "welfare and blessing"; the chain of joy restored as in 002 §12; the walk (unit 9)
  as in 008; jeṇ’eva "where-indeed … there-indeed"; 2 ttā restored as absolutives; the order formula and paccappiṇaha
  as in 005 §§26–27; āṇāe viṇaeṇaṃ vayaṇaṃ paḍisuṇaṃti as in 005; the incense compound as in 006; tti kaṭṭu after
  spoken words "with these words"; sāmī "lord" in l and "my lord" in i (008); Devāṇuppiyā (pl.) "beloved of the gods";
  rannā with nn (as 005), raṇṇā in §48 (verified in 008).
- Grammar labels, unit by unit: the -aṃmi/-aṃsi locatives, the locative absolutes of §59, the ablatives in -āo, the
  future passive paḍihammissaṃti, mā with the future, the imperatives kareha/kāraveha/rayāveha/paccappiṇaha (2nd pl.),
  rayāviṃti (3rd pl. causative), the absolutives karittā/kāravittā, the gerundives in -aṇijja, the participles
  abbhaṃgie, saṃvāhie samāṇe and paḍijāgaramāṇī. No error found. The sound changes stated are correct, except those
  corrected in changes 22 and 23.

### Considered and refused

- Units 14 and 18: the i of 14 brings "make ready … and have it made ready" forward, and 18 says it again ("make it so,
  and have it made so"). 008 brought "you will bear a boy" forward without repeating it. Here, though, the repetition
  after the long list carries the sense, and unit 19's "when you have made it so and had it made so" needs it. Kept.
- Unit 22: karayala jāva kaṭṭu is restored with matthae ("set them to their foreheads"), although §58 later writes out
  its own añjali without matthae (unit 28). The restoration follows 005 §27 and 002 §12, the published parallels.
  Kept.
- Unit 7: se ("this matter, it …") is left untranslated in i. The note explains it and calls its construction
  uncertain. Kept.
- Unit 32: "that the last words mean 'shining beyond a mass of vermilion' is likely but not certain" (flagged).
  Jacobi gives each member (nikara, atireka, rājamāna) but not how they are joined. The hedge is honest and is one
  sentence. Kept.
- Unit 31 i "the red half of a guñjā seed": "red" interprets addha. It is the only half that fits a list of red things.
  Kept.
- Unit 16: the five colours listed as black, dark blue, red, yellow and white is general Jain background, and the
  same sentence is already published in 006. Kept.
- Unit 17 l "black-aloe-" against 006's "black-aloe-wood-". Trivial, and the n says "black aloe-wood". Kept.
- Unit 10: the note on A/B lacking evaṃ/vayāsī is correct (see change 26). Nothing beyond the trim.
- Unit 26: rayāviṃti is glossed in the note from footnote 58.9 (°aṃti E, °itti H) as rayāvaṃti, rayāvitti. That
  expansion is a fair reading of the footnote. Kept.

### For the glosser (no change made here)

- known form haya-hiyayā is glossed "(nom. sg. fem.)". In §58 it is masculine nominative plural, so it needs
  __broaden__.
- sāmi (short i, §58) is distinct from the known sāmī. Gloss it "voc. sg." (Jacobi: sāmi svāmin 49, 58).
- rayāvettā is Jacobi's form for the absolutive behind 2 tta / 2 ttā in §§57–58 (glossary p. 162).

### Recommended house renderings (for conventions.md)

None of these forms occurs in 002–008. I checked the published `tr` for koḍuṃbiya, uvaṭṭhāṇa, aṭṭaṇa, kareha and
jāgariyā, so every one is new.

- koḍuṃbiya-purisa: l "household-men", i "household servants". Adopt.
- (bāhiriyā) uvaṭṭhāṇa-sālā: l "(the-outer) audience-hall", i "(the outer) audience hall". Adopt.
- aṭṭaṇa-sālā: "gymnasium" (Jacobi: vyāyāmaśālā). Adopt.
- kareha kāraveha / karittā ya kāravittā ya: l "make, have-made" / "and having-made and having-had-made"; i "make it
  so, and have it made so" / "when you have made it so and had it made so". Adopt.
- sumiṇa-jāgariyā: "dream-vigil". Adopt.
- ‘evaṃ sāmi!’: "So be it, my lord!", not the drafter's "Yes, my lord!", to match 005's evaṃ "So be it". Adopt in
  that form.
- Already published, worth writing into conventions: haya-hiyayā l "heart-carried-away", i "her/their heart(s)
  carried away" (002, 008, now 009); aṇuvūhai "praises" (002, now 009); sirasā vattaṃ "circling at the head", kept
  against Jacobi's vyāpta (002, 003, 005, 009).

Totals: 1 major, 20 minor, 10 style.

## Pass 2

### What was checked

- **units.json** was re-read in full after the pass-1 edits. One slip was found (change 1 below).
- **gloss.json** (124 forms plus `__broaden__`), every entry checked:
  - against its unit;
  - against known-forms.json;
  - against Jacobi's glossary. The OCR of both scans was used, and the scan images for every entry the OCR garbles:
    - p. 137: uvaṭṭhāṇa, uvayāra, uvvalaṇa, uvalitta, uvāgacch-
    - p. 155: palhāyaṇijja, parissaṃta, parissama, parimaddaṇa, pasattha
    - p. 156: pahāṇa, pārāvaṇa, pāga, pāu°, pāya, pāṇi
    - p. 157: pīṇaṇijja
    - p. 162: rayāv-
    - p. 163: rehaṃta, laṭṭha
    - p. 169: saṃbaddha, sarisa, saya, sammajjiya
- Further glossary entries found in the OCR: aṭṭaṇasālā, koḍuṃbiya, vāyāma, mayaṇijja, viṃhaṇijja, dīvaṇijja, dappaṇijja, paṭṭha, bohaya, saṃḍa, āyara, kama, khaciya, jāsuyaṇa, hiṃguluya, airega, niyara, kālāgaru, abhirāma, jīva, paḍipunna, uiya, bho, uttama, kaliya, ḍajjhaṃta.

The edits were made by script. Each replacement asserts a single occurrence; the file was rewritten with json.dump (ensure_ascii=False, indent=1) and is still valid JSON.

The script check afterwards found:
- every key of novel-forms.json present in gloss.json, and no extra keys;
- every form's entry count equal to its member count (split on hyphens and spaces): 0 mismatches;
- every entry has exactly lemma and gloss;
- every `__broaden__` key is a known form.

In units.json, all 46 `t` are still identical and the blocks still tile.

### Changes: units.json (unit · field · severity · what was wrong · what was done)

1. 34 · n · minor · The note did not give the case of jīva-loe or say anything about the bare khaciya. The bracketed passage is a chain of locative absolutes, and the i ("the world … was as if tinged") reads it so. Added: jīva-loe is a locative like the rest, and khaciya seems to stand before vva without its case ending.

### Changes: gloss.json (form · member · severity · what was wrong · what was done)

2. nāṇā-maṇi-rayaṇa-bhatti-cittāo · citta · minor · "abl. sg. fem. in -āo, agreeing with bhaddāsaṇāo". bhaddāsaṇa is neuter (Skt bhadrāsana, and the glosser's own entry says neut.). The -āo ablative serves every gender. → abl. sg. neut.
3. aṭṭaṇa-sālā / -sālaṃ / -sālāo · aṭṭaṇa · minor · The gloss was "exercise, wrestling", with no Jacobi. "Wrestling" has no source. Jacobi's entry is "aṭṭaṇasālā vyāyāmaśālā or pariśramaśālā 60, 102". → "exercise (aṭṭaṇa-sālā, the hall of exercise; the commentary: vyāyāma-śālā)"; the lemma now cites Jacobi and still says the origin is uncertain. Applied to all three forms.
4. mayaṇijjehiṃ · minor · The gloss "exhilarating, increasing desire" had no Jacobi. He has "mayaṇijja madanavardhana-kara 60", and the unit now has "desire-rousing". → gloss "rousing desire"; the lemma cites Jacobi.
5. viṃhaṇijjehiṃ · minor · "(Skt bṛṃhaṇīya; Jacobi)" misquoted him. He prints vṛṃhaṇīya, both in the glossary and in the note. → "Jacobi: vṛṃhaṇīya".
6. aṇega-…-karaṇehiṃ · vāyāma · minor · "Jacobi vayama" was the OCR's garble. His entry is "vāyāma vyāyāma 60". → "(Skt vyāyāma; Jacobi)".
7. rattāsoga-…-sarise · sarisa · minor · "agreeing with pabhāe or sūre; the bracketed construction is not clear". The note on unit 31 settles it: these locatives describe the sun. → "agreeing with sūre, the sun, named below".
8. khaciya · minor · "tinged, dappled with reddish-yellow". Jacobi's piñjarita means tinged; "dappled" was dropped from the unit in pass 1. → "tinged reddish-yellow (past participle; printed without a case ending before vva)".
9. jīva-loe · loa · minor · Labelled "nom. sg. masc.". It ends a chain of locative absolutes. → "loc. sg. masc. in -e, in the locative absolute".
10. saya-pāga-sahassa-pāgehiṃ · pāga (both) · minor · "a costly medicated oil … the names are explained in more than one way": outside knowledge (see Pass 1, change 16). → the names of oils, "hundred-cooked" and "thousand-cooked"; Jacobi does not say what the numbers count; pāga now cites Jacobi (pāka 60). "instr. pl. neut." → "instr. pl.".
11. abbhaṃgaṇa-…-nimmāehiṃ · uvvalaṇa · minor · "rubbing down, probably with a paste", credited to Jacobi. His entry is only "uvvalaṇa udvalana 60" (p. 137). → "rubbing (down); Jacobi gives only the Sanskrit, and the exact sense is uncertain".
12. pahāṇā · minor · Jacobi was left off. Scan p. 156: "pahāṇa pradhāna 55, 147, 211". Added.
13. uvaṭṭhāṇa-sālaṃ, uvaṭṭhāṇa-sālā · uvaṭṭhāṇa · minor · Jacobi was left off. Scan p. 137: "uvaṭṭhāṇa upasthāna 89. °sālā 57, 58, 62". Added, with °sālā 57, 58.
14. baṃdhujīvaga-…-sarise · pārāvaṇa · minor · Marked "(Skt pārāvata; uncertain)", but Jacobi gives the equation: scan p. 156, "pārāvaṇa pārāvata 59". → "(Skt pārāvata; Jacobi)".
15. paṭṭhehiṃ · minor · Marked "(Skt praṣṭha; uncertain)", but Jacobi gives "paṭṭha praṣṭha 60". → "Jacobi".
16. savv’-iṃdiya-gāya-palhāyaṇijjehiṃ · palhāyaṇijja · minor · Jacobi was left off. Scan p. 155: "palhāyaṇijja prahlādanīya 47, 60, 110, 113". Added.
17. pīṇaṇijjehiṃ · minor · Jacobi was left off. Scan p. 157: "pīṇaṇijja prīṇanīya 60". The OCR drops the entry. Added.
18. `__broaden__` evaṃ · minor · "'yes, so'" did not match the unit after Pass 1, change 27. → "'so (be it)', assent in a reply (evaṃ sāmi!, 'So be it, my lord!')".
19. `__broaden__` aṇuvūhai · minor · Missing. The known gloss "strengthen, dwell on and confirm" does not cover the rendering "praises" (002 §11, now 009 §53). Added: "praises (rendered so in §§11 and 53; Jacobi: anuvṛṃhati)".
20. dīvaṇijjehiṃ · style · Jacobi was left off ("dīvaṇijja dīpanīya 60"). Added.
21. koḍuṃbiya-purise, koḍuṃbiya-purisā · koḍuṃbiya · style · The first had "Jacobi kodumbiya" (OCR spelling), the second no Jacobi. His entry is "koḍuṃbiya kauṭumbika 56". Both → "(Skt kauṭumbika; Jacobi)".
22. baṃdhujīvaga-…-sarise · jāsuyaṇa, hiṃgulaya, niyarāireya · style · The Jacobi references were made exact:
    - "Jacobi jasuyaṇa = japā" → "Jacobi" (his headword is jāsuyaṇa);
    - hiṃgulaya: his headword is hiṃguluya;
    - aireya: Jacobi's entry "airega (°ya) atireka 34, 59" added.
23. kamalāyara-saṃḍa-bohae · saṃḍa, bohaa · style · Jacobi added ("saṃḍa ṣaṇḍa 59"; "bohaya bodhaka 16, 59").
24. paḍipunna-…-talehiṃ · tala · style · "instr. pl. masc./neut." The bahuvrīhi agrees with purisehiṃ. → "instr. pl. masc., agreeing with purisehiṃ".
25. aha-paṃḍure, pabhāe · style · "loc. sg. masc." The gender of pabhāa cannot be seen from the form, and Skt prabhāta is neuter. → "loc. sg."; pabhāa cites Jacobi (pabhāya 59); aha says Jacobi has no entry for it (Pass 1, change 11).
26. kālāguru-…-uddhuyābhirāmaṃ · kālāguru · style · Jacobi's entry ("kālāgaru kālāguru 32, 44, 57") added.
27. sahassa-rassiṃmi · rassi · style · Jacobi ("rassi raśmi 59") added, and the compound marked as a bahuvrīhi.
28. `__broaden__` se · style · Added: "'it', taking up a masculine noun again (sacceṇaṃ esam aṭṭhe se)". The known gloss had only "that, he".
29. `__broaden__` vattaṃ · style · Added Jacobi's vyāpta (note to §5 and glossary), to match unit 28.

### Verified and kept

- `__broaden__` khattiyassa (gen. for dat.), devāṇuppiyā (voc. pl.), haya-hiyayā (nom. pl. masc.) and viharai (with a participle): all correct and all needed here.
- sāmi (short i) needs no broaden entry. It is a novel form with its own entry: "sāmi (Skt svāmin; Jacobi) … voc. sg., printed here with a short i". Jacobi's entry is "sāmi svāmin 49, 58".
- Jacobi references confirmed:
  - rajjavai (°ī) rājya-pati 52, 80; docca (ducca) dvitīya 53; tacca tṛtīya 53;
  - dhammiya, devaya, kahā 55; laṭṭha (manohara) … 55; jāgariyā jāgarikā 55;
  - suiya śuci v. l.; uvayāra upakāra or upacāra 57; kuṃdurukka, turukka id.; gaṃdhiya 57; gaṃdhavaṭṭi;
  - paccappiṇ- prati + √arp; parahuya parabhṛta 59; ummilliya unmīlita 59; rehaṃta rājamāna 59; niyara nikara 59;
  - ahakkama (ahā = yathā; kama krama in ahakkama 59); jalaṃta jvalat 59; tilla taila 60; jogga yogya 60;
  - dappaṇijja darpaṇīya 60; abbhaṃgiya abhyakta 60; nimmāya nirmāta (abhyasta) 60; cheya cheka 60;
  - mehāvi medhāvin 60; saṃvāhaṇā 60; abhirāma id.; jīva id.
- Grammar checked form by form:
  - instr. pl. fem. in -āhiṃ (§55) and instr. pl. masc. in -ehiṃ (the men, §60);
  - fem. instr. sg. in -āe (the massage);
  - loc. in -aṃmi/-aṃsi; acc. sg. fem. of the hall's epithets (§57);
  - nom. pl. masc. uttamā, pahāṇā;
  - future passive paḍihammissaṃti; imperatives (2nd pl.); rayāviṃti (3rd pl. causative);
  - bahuvrīhis: vitthinna-viula-bala-vāhaṇe, jiya-parissamehiṃ, avagaya-parissame.
- Consistency with known-forms: sāmi/sāmī, rāya (ranno, rannā), eya, ta and sumiṇa are glossed in the same way.

### Considered and refused

- maghamaghaṃta, "no Sanskrit equivalent given". Jacobi's entry refers to his notes, where he compares Hindi and Panjabi words (006). The gloss is accurate. Kept.
- sae is glossed under "sa (Skt sva)", while Jacobi's headword is "saya sva(ka) 66, 88" and does not cite this section. Kept.
- No glossary entry covers kallaṃ, savisesaṃ or the absolutive tta beyond what the glosser gives, so nothing was added.
- The member-count rule here counts contracted pairs as one member (gaṃdhodaya, pupphovayāra, uddhuyābhirāma, niyarāireya, paharāparaddha, bālāyava, kamalāyara), as in 008. Kept.

Pass 2 totals: 0 major, 19 minor (changes 1–19), 10 style (changes 20–29).
