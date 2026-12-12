# Review — kalpasutra-011 (Jinacaritra §§69–83)

Reviewer, both passes in one sitting. Sources: Jacobi's text and footnotes on PDF pp. 68–70 (rendered at zoom 2.5, details
at 5–16), his glossary (PDF pp. 146–189, printed + 16, rendered and read), published 008–010 and their established
blocks, conventions.md. All edits were made by script (json load/dump, ensure_ascii=False, indent 1). Units numbered from 0.

## Pass 1

Every footnote of §§69–83 was checked against the notes; apart from the items below they are reported correctly.
Grammar labels, original → l and l ↔ i were checked unit by unit; renderings agree with 008–010 and the house list
(the chain of joy, the karayala formula restored, ohīramāṇī 2, the §51 epithets, evam eyaṃ … formula, taṃ jahā, gāhā).

| unit · field | severity | what was wrong | what was done |
|---|---|---|---|
| 37 · n | major | 2 ttā after dalayati was expanded as dalaittā, "most likely" (drafter's flag). Jacobi's glossary, s.v. dal. √dā: "°ai 28, 83 v. l.; °ittā 28, 83; °amāṇa 103; °ayati caus. 83" — he reads the absolutive at both 2 ttā places (§28 and §83) as dalittā. | Note now says "2 ttā stands for dalittā", citing the glossary and that 005 read dalaittā at §28. The assemble now gives ⟨dalittā⟩. ORCHESTRATOR: 005 (published) has dalaittā at §28 — Jacobi's glossary says dalittā; decide whether to correct 005. |
| 15 · n | minor | §76 Vāsudeva note (drafter's flag): "rules half the world" is loose. The rest is right (9 Vāsudevas, 9 Baladevas, 24 Tīrthaṅkaras, 12 Cakravartins; Baladeva the elder half-brother; Kṛṣṇa/Balarāma; the subject vāsudeva-māyaro vā is supplied). | Now "a half-Cakravartin, a conqueror who rules half of Bharata …; the Baladeva his elder half-brother, born of another mother". |
| 15 · n, 16 · n | minor (text error flagged) | Jacobi prints **cauddasanhaṃ** with dental n in §76 (p. 52, line "cauddasanham³"; checked at zoom 10; his footnote 76.3 "co° C, ṇh E" confirms nh in the text). The established block and units t have cauddasaṇhaṃ. Note 16 said "cauddasaṇhaṃ in §§76 and 78". | Notes now report cauddasanhaṃ for §76 (and coddasanhaṃ for C). t NOT changed (cut from the established block). ORCHESTRATOR: fix source/established/kalpasutra-011.json §76 and units[15].t to cauddasanhaṃ (and the novel form key cauddasaṇhaṃ, still needed for §78). |
| 11 · n, 12 · n | minor | Footnote 74.1 (Devāṇuppiyā¹ of unit 11: °iā BE, °io CH) was reported under unit 12, whose Devāṇuppiyā has footnote 74.7 (°iā BE only). | Moved: unit 11 reports Devāṇuppiā B, E and Devāṇuppio C, H; unit 12 Devāṇuppiā B, E. |
| 17 · n | minor | "Jacobi's glossary gives as maṇḍalika" — the glossary prints māṇḍalika (p. 176). | Corrected. |
| 28 · n | minor | telokka < trailokya explained as "ai → e, the consonant after it doubled": the l is not doubled. | Now "tr → t, ai → e, ky → kk, k → g". |
| 30 · n | minor | Footnote 82.3 on the first sumiṇa ("su° H M", drafter's flag) not reported. | Added: as printed it changes nothing; perhaps a misprint for suv° (M's reading in the next unit). |
| 36 · n | minor | Footnote 83.13 "°lati H" was given as dalāti; it is dalati. | Corrected; added Jacobi's glossary for dalayati (caus. of dal) and jīviya/ariha (jīvita, arha). |
| 29 · n | minor | "āruggа" contained a Cyrillic а (U+0430). | Replaced with Latin a. |
| 9 · l | style | l reversed the compound members ("meaning-obtained" for laddh’-aṭṭhā). | l now "obtained-meaning, grasped-meaning, asked-meaning, decided-meaning, understood-meaning". |
| 6 · n | style | haya: Jacobi's glossary (p. 189) gives hata. | Added, with "the house rendering keeps 'carried away'". |

Checked and refused (no change):
- jīviyārihaṃ (drafter's flag): jīvita + arha is Jacobi's (glossary s.vv. jīviya, ariha: "jīviy'- 83"); the note already hedges the sense ("most likely … not quite certain"); i kept.
- §74 bāyālisaṃ short i: at zoom 16 I cannot tell the i from î with confidence (tīsaṃ in the same line shows a clearer hat); the establisher read short i at zoom 8; kept, note unchanged. Low-priority re-check for the orchestrator.
- §74 Devanagari ४०० after cakkaharaṃsi vā: confirmed on the page; note correct.
- ohīramāṇī "of uncertain origin": Jacobi's glossary glosses it nidrātī (a sense, not an etymology); left.
- tīsāe as genitive of tīsā: confirmed by the glossary ("tīsaṃ triṃśat … Gen. °āe 74").
- i of 36 ("generous enough to last them all their lives"): interpretive but flagged in the note; kept.

Pass 1 counts: major 1, minor 8, style 2.

## Pass 2

Re-read units.json after the edits: no further changes. The quick assemble test gives "38 units ok" and the 2 ttā
expansions ⟨ṭhavittā⟩, ⟨ogiṇhittā⟩, ⟨aṇupavisittā⟩, ⟨saṃlāvittā⟩, ⟨paḍicchittā⟩, ⟨dalittā⟩; validate() reports no errors.

Every gloss.json entry (75 forms) was checked; Sanskrit equivalents against Jacobi's printed glossary (pages read:
146, 150–155, 158, 163–164, 169–170, 174, 176–178, 180–181, 183, 185, 189; OCR used only to find entries, and for a few
plain entries — annayara anyatara, aṃtariya antarita, aṇṇamaṇṇa anyonyam, javaṇiyā yavanikā, ariha arha, asaṇa aśana,
cakkahara cakradhara, pāḍhaga pāṭhaka, pīi prīti, laddha labdha — where the OCR line is unambiguous).

| form · member | severity | what was wrong | what was done |
|---|---|---|---|
| rajja-vatī · 2 | major | Invented equivalent "vatī (Skt vartin) = one who holds"; Jacobi: "rajjavai (°tī) rājya-pati 52, 80". | lemma vatī (vaī; Skt pati; Jacobi), gloss "lord". |
| sumiṇa-lakkhaṇa-pāḍhae · 3 | minor | lemma "pāḍhaa" (the inflected stem with g lost). | lemma pāḍhaga (Skt pāṭhaka; Jacobi). |
| sumiṇa-lakkhaṇa-pāḍhage · 3 | minor | "acc. sg." — te … pāḍhage is plural. | acc. pl. masc. |
| pucchiy’-aṭṭhā · 1 | minor | "Skt pṛṣṭa; pucchita" — pucchita is not Sanskrit. | Skt pṛṣṭa; Jacobi. |
| cakkaharaṃsi | minor | "the Sanskrit equivalent is reconstructed" — Jacobi gives cakradhara (74). | Skt cakradhara; Jacobi; remark removed. |
| vakkamamāṇaṃsi | minor | "vyutkram / avakram; prefix doubtful". Jacobi: "vakkam. apa+√kram … °amāṇa 74, 76, 77". | lemma per Jacobi (apa + √kram). |
| tīsāe | minor | "ending irregular, case uncertain". Jacobi: Gen. °āe 74. | gen. sg. of the feminine tīsā. |
| -māyaro (4 forms) · 2 | minor | lemma "māyar (Skt mātṛ)"; Jacobi's headword is māyā mātṛ, nom. pl. māyaro, base māu. | lemma māyā (Skt mātṛ; Jacobi). |
| maṃḍaliya-māyaro, maṃḍaliyaṃsi · 1 | minor | Skt maṇḍalika; Jacobi prints māṇḍalika (78). | Corrected. |
| maṃgalla-kāragā, ārogga-…-kāragā · maṃgalla | minor | Skt maṅgalya; Jacobi: māṅgalya. | Corrected (and gloss "blessing" in the compound). |
| tumhaṃ | minor | gloss "‘for you, to you’" for a genitive meaning "your" (yuṣmākam, Jacobi 79). | "your". |
| payāhiti | minor | "the Skt equivalent is uncertain" — Jacobi: "payāhi. prajaniṣya. °si 9, °ti 79". | Skt prajaniṣyati (Jacobi). |
| haya-hiyae · 1 | minor | "Skt hata = struck, carried away" mixed the two etymologies as certain. | "Skt hata, Jacobi; perhaps hṛta"; sense marked uncertain, house rendering named. |
| jīviyārihaṃ · 2 | minor | "acc. sg. masc." (agrees with neuter pīi-dāṇaṃ); "a sufficient maintenance" given as certain. | acc. sg. neut.; sense marked not certain. |
| dalayati | minor | "Pkt dal-, replacing Skt dā … irregular". Jacobi: dal √dā, °ayati caus. 83, °ittā. | lemma dal (Skt √dā; Jacobi); absolutive dalittā named. |
| __broaden__ | minor | Missing: known forms used here in senses their entries do not cover. | Added 7: khattiyāṇīe, tisalāe (instr., agent), eyaṃ (acc. sg. masc.), ime (nom. pl.), vakkaṃte, samāṇe (loc. sg.), khattiyassa (gen. of source). |
| cauddasa | style | gloss pinned to one line ("here acc. pl."); the form is nom. in §79. | General gloss. |
| viulaṃ | style | "acc. sg. masc./neut." | acc. sg. neut. |
| sammāṇeti, sammāṇittā | style | Jacobi's equivalent is printed sanmānaya-. | Noted in lemma. |
| sakkāreti | style | Jacobi tag missing. | Added. |

Accepted as right (sample of checks): ṭhavei sthāpayati; saṃlāviṃti saṃlāpayanti; uccāremāṇā uccārayamāṇa;
paḍivisajjei prativisarjayati; iyāṇiṃ idānīm; īhā; ogiṇh ava+√grah; uveya upeta; ega eka; kāraga kāraka; telokka
trailokya; diṇayara dinakara; dīha dīrgha; bāyālīsaṃ dvācatvāriṃśat; bāvattariṃ dvāsaptati; Baladeva, Vāsudeva id.;
vaṃjaṇa vyañjana; vaḍiṃsaga avataṃsaka; vitthiṇṇa vistīrṇa; viṇicchiya viniścita; viula vipula; cāuraṃta cāturanta;
malla mālya; sakkār° satkāraya°; laddha, gahiya, purao, sattha, maṇṇe as Jacobi.

Pass 2 counts: major 1, minor 15, style 4 (gloss.json); units.json 0.

## For the orchestrator
- Establish error: §76 cauddasanhaṃ (dental n) printed; established/units have cauddasaṇhaṃ.
- 005 §28 published ⟨dalaittā⟩; Jacobi's glossary gives dalittā for §§28 and 83. This part now follows Jacobi.
- Possible conventions.md additions: 2 ttā after dalai/dalayati = dalittā (Jacobi's glossary); vakkam- = apa+√kram (Jacobi),
  "enter (the womb)"; rajja-vaī/-vatī "lord of a kingdom" (rājya-pati); maṃḍaliya "Maṇḍalika" (Jacobi māṇḍalika), a
  provincial king; cāuraṃta-cakkavaṭṭī "a Cakravartin whose wheel rolls to the four ends of the earth" and dhamma-vara-
  cāuraṃta-cakkavaṭṭī "the supreme emperor of the dharma"; sumiṇa-sattha / suviṇa-sattha "the treatises (science) of dreams".
