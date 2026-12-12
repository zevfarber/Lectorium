# Review — kalpasutra-015 (Jinacaritra §§110–115, Jacobi pp. 60–62 = PDF 76–78)

Reviewer checked every footnote attribution against the page images (PDF pp. 76–78, zoomed footnote bands),
Jacobi's notes (OCR of Notes I, §§110–116, checked against the claims) and his glossary (OCR, printed pp. 97 ff.).
All edits made by script (json load/dump, ensure_ascii=False, indent 1). Tiling untouched; assemble test: 47 units ok.

## Pass 1

Changes (unit index · field · severity · what was wrong · what was done):

- 32 · n · major · Footnote misplaced: the commentary's reading "abhibhaviya gāmakaṃṭage" is Jacobi's fn 22 on
  bhaya-bheravāṇaṃ (§114), not on haṃtā parīsaha-camuṃ. Removed from 32, added to 35 with its true place.
- 12 · n · minor · "H and M have āhoieṇaṃ": fn 6 reads "āhoieṇaṃ M" only. Corrected to M.
- 11 · n · minor · "A and B add ahohie": fn 3 reads "AB add āhohie, ahohie kvacit S, āhoie H". Corrected.
- 40 · n · minor · "A ghoseṇaṃ" was attached to the later ghoseṇa; fns 9–10 are on jaya-sadda-ghosa-mīsieṇaṃ
  (A ghoseṇaṃ and lacks mīsieṇaṃ; B -mīsaeṇaṃ). Corrected; added fn 8: muiṃga is only in B (reader-relevant:
  Jacobi prints a word only one manuscript has).
- 4 · n · minor · "loa- E, loga- B and C": the page reads "lo’ E, log BC"; also fn 12 "jiya HM" added.
- 42 · n · minor · footnote "nina-" is "ninā-" (fn 17); "the reading saṃnināeṇaṃ is faint" removed — it is clear on
  the image; Skt "saṃninnāda: nd → n" corrected to saṃnināda (Jacobi's glossary).
- 25 · n · minor · fn 2 reads "C adds jaya 2 khattiyavaravasahā" (with h): wording made exact.
- 16 · n · minor · fn 21 spans dāṇaṃ … paribhāittā: "A and E lack the second dāṇaṃ dāiyāṇaṃ paribhāittā".
- 10 · n · minor · fn 5 not reported: A, B, E and M omit para (the word whose sense the note calls uncertain). Added.
- 32 · n · style · fn 14 "mo° CH" added to the mukkha remark (supports reading it as mokkha).
- 29 · n · style · Jacobi's glossary: dhaṇiya = dhanika (atyartham); added.
- 44 · n · style · fn 18 (paṇava not in M) added.

Checked and found correct (no change): footnotes in units 0, 1, 3, 5, 7, 9, 15, 17, 19 (C and H gloss
paścātya-prahara: Jacobi's note confirms), 22 (khaṃḍiya = chattra-samudāya: note confirms), 23 (brackets = ABEM om.),
24, 26, 29, 34, 37, 38, 39, 41; notes on §110 (Hindi ne-construction), §111 (bhaddaṃ te ≠ bhante), §112 (ahohiya =
abbhiṃtarohī; viggovaittā = prakaṭīkṛtya, gg by most MSS; dāiya = gotrika), §114 (siddhi-majjhe; ut-tamas),
§116 (Lassen p. 309). Grammar labels and l ↔ i checked unit by unit; house renderings (teṇaṃ kāleṇaṃ…, tti kaṭṭu
"With these words", majjhaṃ majjheṇaṃ, samaṇe bhagavaṃ Mahāvīre, jaya 2) consistent with conventions.md/012/013.

Refused:
- Unit 44: [jāva raveṇaṃ] not restored in i, against the house rule "jāva restored in i". Refused to change: the
  jāva follows a description that has already ended in raveṇaṃ, so nothing determinable is skipped; the note says so.
- Unit 3: fn 6 "piihiṃ E" (same as the text?) left unreported; not reader-relevant.

Established text: no misreading found in §§110–115 against the images (checked cicca short a, paḍirūvo -o,
jeṇ’ eva / teṇ’eva spacing, mahureṇa/ghoseṇa/jiṇa-varovaiṭṭheṇa without ṃ, vitimiram, āhohieṇaṃ).

## Pass 2

units.json after edits re-read: consistent. gloss.json: all 198 entries read; Sanskrit equivalents checked against
Jacobi's glossary where he has an entry.

Changes (key · severity · what was wrong · what was done):
- viggovaittā · major · invented sense "to apportion, set aside, hand out" and "not verified". Jacobi: vigopya =
  prakaṭīkṛtya "having made public"; commentary's alternative added; marked uncertain.
- videhaj’acce · major · glossed as jacca (jātya) "of Videha stock", contradicting the unit and the commentary
  (videhajā + arcā "body"). Rewritten as videhajā + acca (arcā), uncertain; Jacobi's glossary only refers to notes.
- abbhaṇunnāe · minor · garbled gloss ("the printed ending -āe is taken for -āe"). Cleaned.
- ālīṇe · minor · "reserved, self-contained" not Jacobi; now ālīna, guptendriya (Jacobi's glossary).
- videha-sūmāle · minor · "Videha; or distinguished body" / "tender-bodied" did not match the commentary used in
  the unit (videha = household life). Aligned, uncertain.
- āhohieṇaṃ · minor · "Jacobi notes variant āhoia" (it is M only; glossary lists ahohiya only as v.l.). Corrected.
- dāijjamāṇe · minor · "not verified in Jacobi": Jacobi's glossary has darśyamāna. Verified, note removed.
- paribhāittā · minor · lemma "paribhājya" → paribhāe- (paribhājayati, Jacobi).
- dhaṇiya (in dhii-…-kacche) · minor · "derivation uncertain" → Jacobi dhanika (atyartham).
- tuḍia (3 entries) · minor · Jacobi gives tūrya; lemma now "Skt tūrya, Jacobi's glossary; also truṭita".
- saṃnināa · minor · Skt saṃninnāda → saṃnināda (Jacobi); "reading faint" removed.
- vicchaḍḍaittā · style · sense aligned with commentary (give up entirely / great display).
- loy’-aṃtiehiṃ, ābhoei, ciccā · style · lemmas aligned with Jacobi (lokāntika; ābhogayati/vilokayati;
  tyaktvā, vv.ll. cecca, cejja; removed unverified "absolutive of caya-").
- saṃvaccharāiṃ, avigghaṃ, bhaya-bheravāṇaṃ, maṃju-maṃjuṇā · style · lemma typos (saṃvaccharaa, avigha, bheravā,
  maṃjuṇā) corrected.

Not changed: the remaining entries agree with Jacobi's glossary where checked (jīyakappiya jītakalpika, sūmāla
sukumāra, saiya śatika, dāiya dāyika, samaicchamāṇa samatikrāmat, unnaṃdijjamāṇa, vicchippamāṇa vispṛśyamāna,
pacchijjamāṇa prārthyamāna, porisī pauruṣī, nāḍaya nāṭaka, oroha avarodha, vāiya vāditra, vitimira, camū, kaccha
kakṣa, dhii dhṛti, ārāhaṇā). __broaden__ entries fine.

House renderings worth adding (orchestrator): jaya 2 "Victory, victory (to you)"; bhaddaṃ te "good fortune be
yours" (not bhante); loy’-aṃtiya devā "the Laukāntika gods"; ciccā "left behind"; nikkhamaṇa "going forth";
dhamma-tittha "the ford of the dharma"; parīsaha "hardships"; sīyā "palanquin"; nayaṇa-mālā-sahassehiṃ … 2
"again and again by thousands on thousands of eyes"; ujjāṇa "park".
