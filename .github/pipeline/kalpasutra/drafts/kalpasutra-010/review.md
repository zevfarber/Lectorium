# Review — kalpasutra-010 (Jinacaritra §§61–68: the king bathed and adorned; seats and curtain set out; the interpreters of dreams summoned and seated)

## Pass 1

### What was checked

All 44 units were checked against:
- the established text (source/established/kalpasutra-010.json, including the orchestrator's two corrections: niggao, nāṇa);
- conventions.md, the establish log, the packet and known-forms.json;
- the pilot 001;
- for consistency:
  - 002 (§5 jaeṇaṃ vijaeṇaṃ, §§9 and 12, the chain of joy and the añjali);
  - 003 (§14 Sohamma-vaḍiṃsaga, the throne "facing east");
  - 004 and 005 (Kṣatriya and Brahmin Kuṇḍagrāma; majjhaṃ majjheṇaṃ "through the very midst", 005 §§27/28);
  - 006 and 007 (ceva as an emphatic "indeed");
  - 008 (§44 the pattern repertory, §46 piya-daṃsaṇa and suviṇa, §48 Triśalā's chair and nisiyai);
  - 009 (§§56–58: the order to the household servants, khippām eva bho Devāṇuppiyā, the restored chain of joy and añjali, ‘evaṃ sāmi!’, aṃtiāo paḍinikkhamaṃti, rayāvettā).

Jacobi 1879 was read from the Wellcome scan with pypdfium2 (PDF index = printed page + 15):
- **Text:** the §§61–68 text on pp. 50–52 (zoom 3), with doubtful letters checked at zoom 8–14.
- **Footnotes:** every footnote for §§61–68 on pp. 50, 51 and 52, read on the image at zoom 6–10.
- **§45 note 1** ("y om. in BE"). The repeated "see 45¹" refers to it.
- **Additions and Corrections** (image, PDF index 191).
- **Jacobi's notes to §§60–66** on pp. 107–108 (OCR, checked against the claims): the vīravalaya challenge, the feminine cāmara, the commentary on the list of officials, siddhārthaka, paṭṭaṇa, the eight aṅgas of nimitta, and the bali, kautuka, maṅgala, pāyacchitta and suddhappavesa readings of §66.
- **Glossary entries on the image:**
  - p. 131: addhahāra, attharaya, appa, aṃtiya
  - p. 136: ujjoviya, uddhuvvamāṇī, uttarijja, udaya
  - p. 140: kāsāiya, kouya, koṭṭima, Kuṃḍapura, Kuṃḍaggāma, kinnara
  - p. 142: gosīsa, gevijja, gatta, geha, gaha
  - p. 149: dūsa, dūya, dovāriya, disī
  - p. 152: nisanna, nisīyati, nhāṇa, nhāya, pauma °laya, paccutthuya
  - p. 155: pavesa, parihiya, palaṃbamāṇa, pavara
  - p. 156: pālaṃba, pāvesa, piṃgala, piṇiddha
  - p. 160: majjaṇa, majjiya, maṃḍava, mauḍa, mauya, masūraga, maṃti
  - p. 163: lūhiya, laliya, layā, rikkha, Lacchī
  - p. 166: vīra °valaya, viraiya, viva, vihi, vilevaṇa, vimala, visiṭṭha
- **Glossary entries from the OCR:** oviya, otthaya, misimisiṃta, tuḍiya, tisariya, koriṃṭa, nigama, aṃchāvei, tāṇa/tāna, hariyāliyā, suddhappa, milaṃti, siraya, sassirīya, puiya, patt'eyaṃ, nattha, muddhan, kallāṇaga, egao/egayao.

No translation was opened.

The edits were made by script: str.replace on fields l, i and n only, with an assert that each old string occurs exactly once in its field. After the edits:
- all 44 `t` and all key sets are unchanged;
- each block's units, joined by single spaces, equal the block text (18/2/7/3/3/6/3/2 units for §§61–68);
- 31 fields changed.

### Changes (unit · field · severity · what was wrong · what was done)

1. 7 · n · **major** · "Lūhiya, in Jacobi's glossary rūkṣita, 'made dry' (r → l)". The glossary (image, p. 163) reads "lûhiya lûshita 61", that is lūṣita, so the citation was false, along with the sound change built on it. → "Lūhiya Jacobi's glossary gives as lūṣita, 'wiped' … 'whose limbs were wiped (dry)', the drying taken from the sense of the towel." The l "dried-limbed" and the i are kept.
2. 7 · n · minor · Footnote 15 was misread as "kasābhiya in H". The image reads "°ia EM, kāsāti A, kāsābhi B, kasāhiya H". → kasāhiya, and °ia in E and M added.
3. 8 · n · minor · "Jacobi's footnotes give °bhi in C, E and H". Footnote 19 at surabhi reads "°hi CEH", that is surahi (bh → h). The draft gave the printed text's own form as the variant. Corrected. The ṇṇ of A (footnote 7, at vannaga) is now placed.
4. 9 · n · minor · addhahāra "which Jacobi's glossary explains as one of nine strings". The glossary has "ardhahāra (nava-sarika) 61", a necklace of nine strings, not one string of nine. → "as nava-sarika, 'of nine strings'".
5. 14 · n · minor · "Ceva (ca eva) stands here for 'like'" was stated as fact. In 006 and 007 ceva is the emphatic "indeed". The "like" comes from the sense, and from the variant viva of B, E and M, which Jacobi's glossary enters as "viva iva 61 v. l.". The note now says that ceva itself meaning "like" is not certain.
6. 16 · n · minor · The commentary was misreported. The golden band belongs to the śreṣṭhins ("śrīdevatādhyāsita-sauvarṇa-paṭṭa-bhūṣitottamāṅgāḥ"). Talavaras are "paritushṭa-narapati-pradatta-paṭṭabandha-vibhūṣitā rājasthānīyāḥ": a band given by the king, not said to be golden. The alternative sense of īśvara is "aṇimādy-aiśvarya-yuktāḥ" (the superhuman powers), not "men of great power". All three corrected.
7. 15 · i · minor · sa-koriṃṭa-malla-dāma: the i had "wreaths" only and dropped malla (garlands). → "hung with garlands and wreaths of koriṇṭa flowers".
8. 3 · i · minor · ākula ("filled") was not in the i, and "hangings of pearl strings" was more than jāla gives. → "lovely, delightful, filled with networks of pearls".
9. 23 · l, i · minor · The l "fine-weaving-town-produced" and the i "made in a famous town of weavers": "weaving" is not a member of the word, and "famous" is not vara. The weaving is the commentary's (vara-vastrotpatti-sthāne udgatā vyūtā ca). → l "fine-town-produced"; i "woven in a fine town of weavers" (the commentary's sense; the note already cites it).
10. 32 · l, i · minor · majjhaṃ majjheṇaṃ was "middle by-the-middle" / "right through the middle of". 005 publishes "middle through-the-middle" / "through the very midst of". Aligned.
11. 39 · l, i · minor · The same alignment.
12. 36 · n · minor · "his glossary gives … pavesa (praveśa or praveśya)". The glossary (p. 155) reads "pavesa praveśa 66, or praveśya 102 (see notes)". For this place, then, it gives praveśa. Corrected. Also added from footnote 8: E reads suddhappā°.
13. 37 · n · minor · "Jacobi's footnotes give °iyā in A". Footnote 10 at hariyāliyā reads "see³, °iyà A". The first part refers to 45¹ (B and E drop the y). The reading given for A cannot be told apart from the printed form on the scan, so the claim as drafted said nothing. → The note now says exactly what the footnote gives and that the reading of A is not certain.
14. 38 · n · minor · "Saehiṃ 2 is saehiṃto saehiṃto". The figure 2 repeats the word as printed: saehiṃ saehiṃ. → Corrected. The note now says that saehiṃ has the instrumental's -ehiṃ but goes with the ablative gehehiṃto.
15. 40 · i · minor · bhavaṇa-vara-vaḍiṃsaga was cut to "the palace", so part of the word was left out. → "at the gate of that crest of palaces" (unit 39 has given it in full).
16. 42 · n · minor · Footnote 5 reads "not in EH, °iaṃ B", but the draft had "B reads °iyaṃ", which is the printed form itself. → °iaṃ.
17. 5 · n · minor · Footnote 9 reads "not in BH, uṇho° M, uṇho C placed before kallāṇa". The draft left out that M and C read uṇho-. Added.
18. 1 · n · style · "Like the toilet in the gymnasium" was unclear. → "Like the account of the gymnasium in §60".
19. 4 · n · style · "sukha-niṣaṇṇa, 'seated (ṣaṇṇ → s, nn) at ease'" was garbled. → "(ṣ → s, ṇṇ → nn; Jacobi's footnote gives ṇṇ in A)".
20. 11 · n · style · "(udyotita, Jacobi: dy → jj, t → v)" credited the sound changes to Jacobi. His glossary gives only udyotita. → "(Jacobi: udyotita; dy → jj, t → v)".
21. 15 · n · style · "the white parasol is a mark of kingship". The text gives no colour to the parasol (seya goes with the chowries). → "the parasol".
22. 21 · n · style · "nisīittā". Jacobi's glossary (p. 152) has "nisîyati … °ittā", that is nisīyittā. Aligned, and the glossary cited.
23. 22 · n · style · "rayāvittā (Jacobi's glossary gives rayāvettā)". As in 009 (review change 20), the form is now Jacobi's rayāvettā (°ettā 57, 58, 63).
24. 27 · n · style · The same, for the first 2 ttā.
25. 23 · n · style · "tāṇa, which Jacobi's glossary gives as tāna, the stretched threads". The glossary gives only the Sanskrit. → "Skt tāna, here taken as the stretched threads of the web".
26. 24 · n · style · paumalaya was "a judgment, not certain". Jacobi's glossary (p. 152) enters it: "pauma … °laya °latā 44, 63". The note now cites that. Footnote 14 is set at both vaṇalaya and paumalaya, so °lata in A now covers both.
27. 28 · n · style · "smaller marks such as moles". The moles are not in the commentary, which gives only vyañjana. → "bodily marks (lakṣaṇa) and lesser marks (vyañjana)".
28. 39 · n · style · "Kṣatriya Kuṇḍagrāma, the warriors' quarter of Kuṇḍagrāma". The text calls it a nagara, and 004/005 treat it as a town set against Brahmin Kuṇḍagrāma. → "the town of the kṣatriyas, as against Brahmin Kuṇḍagrāma (§21)".
29. 44 · n · style · "(ny → nn, the n doubled at the seam)" said the doubling twice. → "nattha is nyasta (Jacobi's glossary; ny → n, st → tth), its n doubled after the first member".

### Verified and kept (selection)

- **Additions and Corrections** (image): "p. 50 line 5 nâṇa read nâṇâ"; "p. 50 line 19 naddha⁴⁷ read naddha"; "p. 51 line 8 rayaṇa bhatti read rayaṇa-bhatti". The line counts were checked, and units 4, 13 and 25 report all three correctly. On p. 51 the scan shows a short, heavy mark between rayaṇa and bhatti, so the hyphen is in the text either way.
- **Footnotes on p. 50, checked on the image:**
  - 61.1 S samaṃta-jālābhirāme kvacit; 2 muttā M; 9, 10 (EM add subhodaehi); 13 tattha not in A; 14 satehiṃ H;
  - 16 S kvacit: the long reading of the robe (dhavala, kaṇaga-khaciy’-aṃta …);
  - 21 sutta CEHM; 22 sukaya CEHM; 24 °ṇa° C and S kvacit (a longer reading); 25 nāṇā-maṇi-kaṇaga-rayaṇa-vara CH; 26 bhute A, bhuve H;
  - 27 °otit° H, °oi° E; 28 u° BM, a° E; 32 misamisaṃta H; 34 viva BEM; 39 so° A; 40 °vāla M; 42 majje A;
  - 43 "down to dippamāṇe not in AH" (set before the second nar’iṃde);
  - 62.2 nisīai BE.
- **Footnotes on p. 51:**
  - 63: 4 °ei BEM; 6 pi° BCE; 9 the commentary's readings for citta-tāṇaṃ; 11 °ga CHM; 13 nn H; 14 °lata A; 16 atthuriya A; 17 u° BE, otthu° C; 21 °eti A;
  - 64: 2 A adds maṃgala; 3 pārae AH, C adds pārae pāḍhae; 5 sum° C; 7 tao B; 9 °ā AB; 10 not in AB; 11 not in M; 12 °iṃti A, °eṃti M;
  - 65: 1 °ia° BE; 2 °iyāo CHM; 3 khattiyakuṃḍagāmaṃ H, kuṃḍaggāmaṃ M; 4 nay° C; 5 sum° ACEH; 6 sum° BCH; 7 °eṃti H, °eti C;
  - 66: 1 tate A; 4 °ā ABE; 6 vali A; 7 kou B, koua E, koūya A; 8 suddh’appa-vesāiṃ; 9 barāiṃ H; 11 ṇṇ CH;
  - 67: 2 egayao AH; 3 bāhiriyā not in BE; 6 °iṃti M, °aṃti B;
  - 68: 1 tate A; 2 sum° ABE.
- **Footnotes on p. 52:** 68.4 "not in B, tāhiṃ iṭṭhāhiṃ vaggūhiṃ uvaggahiyā samāṇā CH"; 5 ṇṇ A, ṇ H; 6 nisi° C.
- **Jacobi's notes, all reported correctly:**
  - vīravalaya: the challenge "let him defeat me and take these off";
  - cāmara feminine (the commentary on the gender);
  - the officials' dvandva with "tṛtīyā-bahuvacana-lopa";
  - siddhārthaka-pradhāna upacāra, with kṛta set in the middle of the compound;
  - vara-paṭṭane udgatā vyūtā ca;
  - the eight aṅgas (divya, utpāta, antarikṣa, bhauma, aṅga, svara, lakṣaṇa, vyañjana);
  - §66: bali to the household gods; prāyaścitta against bad dreams; kautuka = maṣī-tilaka; maṅgala = siddhārthaka, dadhi, akṣata, dūrvāṅkura; the pāda-cchupta reading against the evil eye; śuddhātman / veṣya / rājasabhā-praveśocita.
- **Glossary entries confirmed as quoted:**
  - majjaṇa mārjana; majjiya mārjita; kouya kautuka; kāsāiya kāṣāyikā (raktā śāṭikā); dūsa dūṣya (vastra) °rayaṇa;
  - gosīsa gośīrṣa (candanaviśeṣa); āviddha id. (parihita); tisariya trisarika; piṇiddha pinaddha; tuḍiya truṭika (bāhurakṣaka);
  - siraya śiraska; otthaya avastṛta 61, 63; raiya ratika (?) 61; oviya parikarmita; misimisiṃta dedīpyamāna; viraiya virājita 36, 61;
  - vīra … °valaya 61 (long ī); koriṃṭa "(a flower)"; nigama id. (vaṇij); aṃchāvei ākarṣayati; tāṇa … tāna 63; attharaya āstaraka;
  - hariyāliyā haritālikā (dūrvā); suddhappa śuddhātman 66; parihiya parihita 66; Kuṃḍapura n. pr. 65, 100; milaṃti id. 67; patt’eyaṃ pratyekam 68.
- **Grammar labels, unit by unit:**
  - the locatives in -aṃsi and -e; the instrumentals in -ehi without ṃ;
  - fem. instr. vihīe and lacchīe; the instrumental absolutes of unit 15; nominative niggao in -o beside the -e series;
  - gen. pl. gaṇāṇa without ṃ; abl. majjaṇa-gharāo, aṃtiāo, gehehiṃto;
  - neut. pl. in -āiṃ (bhaddāsaṇāiṃ, gehāiṃ, vatthāiṃ); acc. pl. in -e (pāḍhae, purise); gen. khattiyāṇie;
  - 3rd pl. saddāviṃti and vaddhāveṃti; imperative saddāveha; nom. pl. participles with samāṇā.
  - No error was found beyond those corrected.
- **Jāva restorations.** Unit 30 restores the chain of joy, the añjali and ‘evaṃ sāmi!’ tti āṇāe viṇaeṇaṃ vayaṇaṃ, word for word as in 009 units 23–24. Unit 35 has the chain of joy only. Unit 42 has the añjali, as in 009 unit 23 (with matthae, following 002/005).
- **Consistency checks:**
  - Unit 29 is identical to 009 unit 22, and unit 31 to 009 unit 25.
  - The chair's compound (unit 4) is rendered as in 008 §48 and 009 §56.
  - The pattern repertory (unit 24) follows 008 §44, and the differences are stated correctly.
  - jaeṇaṃ vijaeṇaṃ follows 002 §5.

### Considered and refused

- Unit 1: majjaṇa-ghare is called a locative, although the jeṇ’ eva frame also takes a nominative (§62 bāhiriyā uvaṭṭhāṇa-sālā). 005 §28 (gihe) and 009 render the -e form as a locative, so the note is consistent. Kept.
- Unit 14: the wish-granting tree "gives men their food, clothing and ornaments in the happy ages". This is general Jain background, given once to explain the term, as conventions allow. Kept.
- Unit 12, i: "his fingers were golden with signet rings" for piṃgala, "tawny". The l keeps "tawny", and the note explains that the gold of the rings colours the fingers. Kept.
- Unit 37, i: "ornaments few but costly", while the note says "light in weight". Both readings of appa are open. Kept.
- Unit 30, n: "haṭṭha-tuṭṭha printed without the final ā that the plural would have". Before jāva the stem form is usual (002 §12, haṭṭha-tuṭṭha jāva hiyae), but A and B do have °ā, so the remark is fair. Kept.
- Unit 44, i: "each one on his own" for patt’eyaṃ 2. Possible alternatives are "one by one" or "each in his place", and the note gives both. Kept.
- Remembered English: none detected. "Why say more?", "a jewel of a robe", "hero's bracelets", "lord of men, Indra of men, bull among men, lion among men" all follow the words.

### For the orchestrator (text: not changed here)

- **§61, ṇhāṇa twice. The scan has nhāṇa, with a plain n.** Both are printed "nhâṇa": ṇhāṇa-maṃḍavaṃsi on p. 50, line 5, and ṇhāṇa-pīḍhaṃsi on line 6. This was checked at zoom 8 and 14: there is no dot under the first n, while ramaṇijje on the same line shows its dot clearly. Three things confirm it:
  - footnote 61.5 "ṇh AB" and footnote 61.6 "ṇh A" give ṇh as the *variant*;
  - Jacobi's glossary (p. 152) enters "nhāṇa snāna 61";
  - the glossary also has "nhāya see ṇhāya". §66 ṇhāyā is printed with ṇ, and footnote 66.5 gives "nh EH".

  Under "text as printed", both §61 words should be nhāṇa; ṇhāyā in §66 stays. When `t` is corrected:
  - in unit 3's n, change "ṇhāṇa-maṃḍavaṃsi" → "nhāṇa-maṃḍavaṃsi" and "ṇhāṇa is snāna, with sn → ṇh," → "nhāṇa is snāna, with sn → nh (Jacobi prints nh here, and his footnotes give ṇh in A and B),";
  - in unit 4's n, change "ṇhāṇa-pīḍhaṃsi" → "nhāṇa-pīḍhaṃsi";
  - the forms in novel-forms.json/forms.json need the same change.
- No other mismatch was found between the established text and pp. 50–52 in the passages read closely. These included niggao, nāṇa, gosīsa, piṇiddha, vira, sitthi/siṭṭhi, nisīyati, khattiyāṇie, tāṇaṃ, paumalaya, rayaṇa-bhatti, nnatthesu and nisīyaṃti.

### For the glosser (no change made here)

- lūhiya: Jacobi's glossary has lūṣita, not rūkṣita.
- nhāṇa: Jacobi enters it with plain nh (snāna); this applies once the text is corrected.
- addhahāra: ardhahāra (nava-sarika), "of nine strings".
- pavesa: praveśa (66).
- ujjoviya: udyotita.
- uddhuvvamāṇī: uddhūyamānā (udvījyamānā).
- nisīyati: absolutive °ittā.
- nattha: nyasta (68).
- pauma-laya: Jacobi gives °latā (44, 63).
- viva: iva, v. l. (61).

### New house renderings this part sets (for conventions.md)

- suviṇa-lakkhaṇa-pāḍhaga: l "dream-sign-reader(s)", i "interpreter(s) of dreams".
- majjaṇa-ghara: "bath-house". ṇhāṇa-maṃḍava is "bathing pavilion" (or nhāṇa-, see above).
- bhaddāsaṇa: l "chair-of-state", i "chair of state" (as 008).
- javaṇiyā: "curtain"; abbhiṃtariyā javaṇiyā is "an inner curtain".
- kiṃ bahuṇā: "Why say more?"
- vaṃdiya-pūiya-sakkāriya-sammāṇiya: "saluted, honoured, entertained and shown respect".
- nara-vaī nar’iṃde nara-vasahe nara-sīhe: "the lord of men, Indra of men, bull among men, lion among men".
- majjhaṃ majjheṇaṃ: l "middle through-the-middle", i "through the very midst of" (as published in 005; now also 010).
- khattiya-Kuṃḍaggāma: "Kṣatriya Kuṇḍagrāma" (004, 005, 010).

Totals: 1 major, 16 minor, 12 style.
