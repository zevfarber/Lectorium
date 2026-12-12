# kalpasutra-014 — review (Jinacaritra §§102–109, Jacobi pp. 58–60 = PDF 74–76)

Checked against the page images (text and footnotes of PDF 74–76), Jacobi's notes (OCR of the notes on §§102–108,
cross-read) and his glossary (images of PDF 148 and 164; OCR for the rest). Units 0-based. All edits made by script
(/tmp/r014s/p1.py, p2.py), json indent 1 as found. Assemble test: "42 units ok".

## Pass 1

Footnote claims (all checked against the page images; the drafter had only the OCR):
- u1 · n · minor · fn. 102.3 is âro° B (long ā), not aro- · corrected.
- u2 · n · minor · fn. 102.5 is jūie C, juie E, jūie H; the note's wording ("the long ī before -e is small") and
  the variant list were muddled · rewritten: the circumflex on the second i is small; variants by manuscript.
- u4 · n · minor · fn. 102.14 reads "ussuṃkaṃ S, ussaṃkaṃ A" (S, the commentary), legible on the image; the draft
  said "not clear on the scan" · corrected.
- u4 · n · minor · Jacobi's glossary gives adijja (adejja), amijja (amejja) as bracketed variant spellings, not
  "fuller spellings"; fn. 102.16 gives -ejj- for A · corrected.
- u4 · n · major · kodaṃḍa: the commentary gives ONE definition (a small fine taken even for a great offence through
  the officials' error of judgement, kāraṇikānāṃ prajñāparādhāt); the draft split it into two alternatives · corrected.
- u4 · n · minor · fn. 102.18 is "kvacit dharimaṃ; or adhāraṇijjaṃ S" (long ā; reported from the commentary as found
  in some copies) · corrected.
- u5 · n · minor · "Jacobi leaves out of his text the figure 400 printed in the margin" was self-contradictory · now
  as 008's note: Devanagari ४०० in his margin, apparently the running grantha count, not part of the text, left out.
- u9 · n · minor · fn. 103.8 is lābhe H, not labhe · corrected.
- u12 · n · major · dhamma-jāgariyā: the note had the commentary backwards. The commentary's own lemma is jāgariyaṃ
  (ṣaṣṭhījāgaraṇa), and it says "kvacit dhammajāgariyaṃ dṛśyate" · corrected.
- u22 · n · style · E's added kucchiṃsi stands after dāragaṃsi (fn. 106.2) · made precise.
- u25 · n · minor · fn. 106.18 is vāyaṇo C, not vayāṇo · corrected.
- u27 · n · minor · fn. 107.8 gives -ṇo for C (Vaddhamāṇo), relevant to the -ṇu question; added (012 notes the same
  at §91).
- u32 · n · minor · fn. 108.4 is a variant of -tie for C whose exact letters I could not read with confidence (looks
  like °ṭie); the draft's "-tie for C" restated the text · made neutral ("a variant ending for C").
- u34 · n · minor · fn. 108.6 is khaṃto A (not khaṃte); fn. 108.7 "A om." is attached to BOTH paḍimāṇaṃ and pālage
  · corrected.
- u39 · n · major · the footnote for jeṭṭhe was wrong: the draft gave fn. 109.6 (Vāsiṭṭhā: ṭṭhī A, ṭṭha CEHM) as if it
  were for jeṭṭhe. fn. 109.9 is "ji° BE, °ṭṭho M" · corrected; added fn. 109.10 kuṃḍ° A for Koḍinnā.
- u41 · n · minor · fn. 109.15 gives ivā for E, H, M where the text has vā alone · added. "final ī blurred" narrowed to
  "the accent on the final ī".

Notes and glossary (Jacobi's notes and glossary):
- u7 · n · minor · Jacobi's glossary gives dasāhiya = daśākhya (image PDF 164), not a -ika derivative; the draft's
  etymology was presented as his · now gives Jacobi's daśākhya (parallel to bārasāha dvādaśākhya) and the plain sense.
- u8 · n · minor · "jāe (yāga), which the commentary takes as worship of the gods": Jacobi's notes have no note on §103
  (they go from 102 to 104); his glossary gives jāya = yāga · claim removed; Jacobi's yāga cited.
- u10 · n · minor · "Jacobi's glossary: ammā 'mother', piyaro pitarau" is not in the glossary: he enters only
  ammā-piu = mātā-pitṛ, with °piyaro 104 (image PDF 148) · corrected; "Jacobi's commentary" → "the commentary in
  Jacobi's notes".
- u16 · n · minor · the 010 note's two readings were paraphrased wrongly ("pure and fit to wear") · restated as 010:
  suddh'-appa "themselves pure" + vesāiṃ "fit to wear", or "clean and fit for entering the court".
- u30 · n · style · "instrumental of respect" could be read as honorific · glossed ("in respect of clan").
- u32 · n · major · saṃtiya "Skt sāntaka, a Prakrit word that Sanskrit borrowed" is invented; Jacobi's glossary:
  saṃtiya = satka (pradatta) 108 · replaced with Jacobi's equivalent.
- u33 · n · style · commentary's sammudita = rāga-dveṣa-abhāva and saha = sahabhāvin stated exactly.
- u36 · n · major · ’i vā: Jacobi's glossary gives "iva = iti vā ?" with a query and quotes K (Kiraṇāvalī):
  "ikāro vākyālaṃkāraḥ" (the i is an expletive). The draft stated iti vā as certain · now marked doubtful, K cited.
  Jasaṃsa = Yaśasvin marked "probably".
- u38 · n · minor · Videha "the country to which her family belonged" stated as fact · softened; sense of the name
  marked uncertain.

Checked and left: all grammatical labels (locative absolutes §§103–104, -aṃsi locatives, -māṇe/-māṇā participles,
acc. pl. in -e, vayāsī for two speakers), l word order, i against l, 012 parallels (§§90–91 wording and the jāva
restoration in u24 match 012's published i), house renderings (taṃ jahā, kaya-bali-kammā, kaya-kouya-…,
mitta-nāi-…, samaṇe bhagavaṃ Mahāvīre, Devāṇuppiyā, sakkāriya-sammāṇiya, ajjhatthie … saṃkappe, suhāsaṇa-vara-gayā).
All other footnote claims verified on the images (102.1, 103.1, 103.10, 104.6, 104.7, 104.17, 104.19, 104.20,
105.4, 105.7–9, 106.4, 106.10, 106.13, 106.15, 106.17, 107.2, 107.7, 107.10, 108.11, 109.1).
Refused: none of the draft's l/i choices needed changing.

Text (established) — not edited, reported:
- §103 vaṭṭamāṇīe (and §102 jūīe): on the image the second i of vaṭṭamāṇie looks short (no circumflex visible at 6×);
  the establish log reads ī on grammar and footnote evidence. Probably right (fem. part. vaṭṭamāṇī, loc. -īe), but
  worth a second look by the orchestrator. No other misreading found.

## Pass 2

units.json re-read after the edits: no further changes.

gloss.json (every entry checked; Sanskrit equivalents against Jacobi's glossary, images PDF 148, 164, OCR elsewhere):
- dasāhiyāe · lemma · minor · "daśa + ahan + -ika; uncertain" was not Jacobi's · now "Skt daśākhya, Jacobi".
- ammā-piyaro · both lemmas · minor · "ammā (Skt ambā; Jacobi)", "piyara (Skt pitarau; Jacobi) = father" — Jacobi has
  no separate ammā entry; piyara glossed "father" only · ammā attribution corrected; piyara gloss now "father;
  ammā-piyaro, mother and father, the parents (nom. pl.)".
- ammā-piu-saṃtie · saṃtia · major · "Skt sāntaka" invented · now "saṃtiya (Skt satka; Jacobi, here pradatta)".
- caṃda-sūra-daṃsaṇiyaṃ · daṃsaṇiyā · minor · Jacobi gives darśanika (104); "uncertain" removed.
- laṃbhe · gloss · minor · "printed in the singular form" was wrong/confusing (it is the acc. pl. in -e) · removed.
- vakkaṃtaṃsi · lemma · minor · "avakrānta" put first, not Jacobi's; house (011) follows Jacobi apakrānta · now
  "Skt apakrānta; Jacobi".
- sahasammuiyāe · lemma · major · "Skt sahaja + sammudita" was not Jacobi's (he has saha id., sammuiya samudita);
  "innate equanimity" was an English gloss not in the commentary · split saha + sammuiyā, Jacobi's samudita, the
  commentary's sense (freedom from passion and hatred) marked uncertain.
- nāyae, nāyāṇa, nāyaehiṃ · lemma · minor · "Skt Jñātṛ" given as Jacobi's; Jacobi: Nāya = Jñāta; known forms
  (nāya-kulaṃ) use "Skt Jñāta; Jacobi" with "Jñātṛ" in the gloss · aligned.
- i · lemma/gloss · major · iti stated as certain · now "iti?" with Jacobi's query and K's expletive explanation.
- visāemāṇā · gloss · minor · "enjoy at length" not supported (Jacobi visvādayat) · now "to savour".
- guṇṇaṃ · gloss · style · "appropriate" not in Jacobi (gauṇa) · removed.
- videhadinnā · gloss · minor · "given by Videha" stated as fact · marked uncertain.
- sijjaṃse, jasaṃse, koḍinnā · lemma · style · Jacobi enters them only as names · said so; Jasaṃsa "Yaśasvin?".
- ussukkaṃ · lemma · style · Jacobi writes uc-chulka; kept ucchulka.
- __broaden__ jāe · major · "Jacobi gives no gloss and the commentary takes it as worship of the gods" — wrong both
  ways: Jacobi's glossary has jāya = yāga 103, and his notes have no note on §103 · rewritten.

Checked and left (Jacobi agrees or the equivalent is standard and not attributed to him): savva-…, iḍḍhīe (ṛddhi),
jūīe (dyuti), samudaeṇaṃ (samudaya id.), the instruments (paṇava, bheri, jhallari, muraja, huḍukka, duṃduhi, all
"id."; jamaga yamaka, samaga samaka, pavāiya pravādita, nigghosa, nāiya nādita), ussukka, ukkara (utkara),
ukkiṭṭha (utkṛṣṭa), adijja/amijja, kodaṃḍima (Jacobi: kodaṃḍiya, see notes), adharima (id., see notes),
nāḍaijja (nāṭakīya), tālāyara (tālācara), aṇuddhuya (an-uddhūta, apari-tyakta), amilāya (a-mlāna), pakkīliya
(prakrīḍita), ṭhii-paḍiya (sthitipatita), saie/sāhassie (śatika, sāhasrika), davāvemāṇe (dāpayat), dal (√dā),
laṃbha (lābha), paḍicch (prati+√iṣ), jāgariyā (jāgarikā), bārasāha, khāima, sāima, uvakkhaḍāv (upaskāra-),
āsāe (āsvādayat), paribhāe (paribhājayati), cokkha (cokṣa), jimiya (jimita), bhutta (bhukta), nāmadhijja,
āhijj (ākhyāyante), tao (trayas), do (dvau), dhīmaṃ, arai/rai, bherava (bhairava), parīsaha, paḍimā, pālaga, daviya
(dravya, guṇāśraya; uncertain kept), vīriya, piyā (pitar), dhūyā (duhitṛ), nattuī (naptṛkā), pittijja (pitṛvya),
jeṭṭha, bhāyā (bhrātṛ), bhagiṇī, Vāsiṭṭhā (woman of the Vāsiṣṭha gotra), samāṇa (sat). Broaden entries tao, se,
ime left.

House renderings worth adding (for the orchestrator; conventions.md not edited):
ṭhii-paḍiyā "the birth festival of the family custom" (Jacobi sthiti-patita); mitta-nāi-niyaga-sayaṇa-saṃbaṃdhi-
parijaṇa "friends, kinsmen, own people, relatives, relations by marriage and household"; asaṇa-pāṇa-khāima-sāima
"food, drink, dainties and relishes"; sakkārei sammāṇei "entertains and shows respect"; ’i vā after names:
plain list in i, "or" in l, iti vā marked doubtful; X gotteṇaṃ "a X by clan"; Nāya "Jñātṛ" (Jacobi Jñāta).
