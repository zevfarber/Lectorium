# Review — kalpasutra-016 (Jinacaritra §§116–120)

Checked against the Wellcome images (PDF pp. 78–80, footnotes read at zoom 4–6) and Jacobi's glossary (OCR
kalpastraofbha00bhad_djvu.txt, glossary section). Edits made by script (json, ensure_ascii=False, indent as found).
Quick assemble test: "36 units ok".

## Pass 1

Changes (unit index from 0 · field · severity · what was wrong · what was done):
- 32 · i · major · "the last quarter of the day was complete" says the day was over (that would be nightfall), and
  differs from 015's rendering of the same formula at §113 ("the porisī was complete, having reached its full
  measure"). Now as 015; note says so.
- 22 · n · major · said the start of the stretch missing in A/H "cannot be read with certainty". The footnote marks are
  clear: fn. 35 "down to jāva not in A" stands before pijje, fn. 36 "the same in H" before kalahe. Corrected; added
  fn. 34 (°ṇa C on kohe/māṇe).
- 10 · n · major · "one copy of the commentary reads chinna-soe": fn. 5 is "gaṃthe BH, kvacit chinna-sôo S", i.e. the
  commentary reports that some copies read chinna-soa. Corrected; gaṃthe BH added.
- 26 · n · minor · footnote report "marks not clear": fn. 6 sattu BM stands clearly on saṃga; the "B adds ya" is fn. 5 on
  jīviya-maraṇe (unit 25). Corrected, the ya moved to unit 25's note (with fn. 2 li° BEH).
- 20 · n · minor · "misaesu in A, misiesu in H" wrong: fn. 26 reads °sesu A, °sīesu H. "aranne with nn in A" wrong:
  fn. 23 is "ṇṇ A" (attached to both pannatte and araṇṇe). Corrected; khe° BCH added.
- 29 · n · minor · A's reading "cannot be made out": fn. 7 reads clearly "°ia E, soyavvuiyanivvāṇaphala A". Given.
- 28 · n · minor · vague footnote report made exact: fn. 3 °ie H; fn. 4 A om. aṇuttarāe guttīe (kvacit S); fn. 5
  aṇuttarāe buddhīe only in A.
- 21 · n · minor · āṇā-pāṇu glossed "(āna-prāṇa)"; Jacobi's glossary: āṇāpāṇuya = ānāpānaka. Corrected. Added fn. 30
  (B om., before ahoratte) and fn. 31 ūū EH.
- 24 · n · minor · rāiyaṃ AM is footnoted on both ega-rāie and paṃca-rāie, not the first only. Corrected.
- 25 · n · minor · kappa "disposition, manner": Jacobi's glossary gives kalpa = ācāra, "conduct". Added.
- 34 · l · minor · "heating-himself again-and-again" for āyāvemāṇassa 2; house practice (015 picchijjamāṇe 2) repeats the
  word in l. Now "heating-himself, heating-himself". Note: ukkuḍuya Skt utkaṭuka (Jacobi), not utkuṭuka.
- 35 · n · minor · paḍipunna derived from paripūrṇa "r → ḍ"; Jacobi's glossary gives pratipūrṇa (prati → paḍi). Corrected.
- 2 · n · style · "omuati for M": fn. 2 gives only the ending "°ati M". Corrected.
- 13 · l · style · "unheedless" (double negative, easily misread) → "not-careless" for appamatte.

Checked and left (all labels in the other units agree with the forms; footnotes verified): fn. 116.2; 117.2 (E om.
jāva), 117.3, 117.7–8; 118.7–10, 118.12–14, 118.17–21 (fn. 20 "only in EM, the text is given according to S. kvacit
ādarśeṣu dṛśyate" as the verse note says); 119.1, 119.6; 120.1, 120.2, 120.9. "(118.)" does stand after "no evaṃ
bhavai" (p. 63), as unit 18's note says.

Refused / not changed:
- 4 · i · "having had his head shaven" though he plucked his own hair: it is the house rendering of muṃḍe bhavittā (012);
  left for consistency (orchestrator may prefer "having become shaven-headed" here).
- 5 · jāva read as yāvat and left untranslated, said uncertain in the note: acceptable.

Text: no misreading of the established text found in the places checked (araṇṇe printed with ṇṇ is right as printed;
pakkhe vā twice is printed; soma-lese. with a full stop is printed).

## Pass 2

units.json re-read after edits: consistent; assemble test passes.

gloss.json — every entry checked against Jacobi's glossary (OCR, glossary section) where he has the word. Changes:
Major (wrong or invented):
- kaṭṭha-karaṇaṃsi: "field cleared of wood?" invented; Jacobi: kaṭṭhakaraṇa = kṣetra. Members now marked doubtful,
  the compound's sense given as Jacobi's.
- viyāvattassa: "apparently 'occupied, busy' (vyāvṛta)" invented; Jacobi: vyāvṛtta. Now: name or epithet of a shrine,
  sense uncertain (the commentary's two readings).
- jaṃbhiyagāmassa / ujuvāliyāe / sāmāgassa: Sanskrit forms given as if Jacobi's; he gives only "n. pr.". Now said so,
  the later forms marked as such / doubtful.
- khela: Skt "kheṭa, not certain" → Jacobi śleṣman. jalla: "Skt jalla; sweat" → Jacobi jalma? (queried), śarīramala.
  siṃghāṇa: Sanskrit removed, Jacobi's nāsikāmala given.
- akohe / kohe: lemma "akohia"/"kohia" (no such stem) → akoha / koha.
- gimha-hemaṃtie "loc. sg." → acc. pl. masc. with māse. ega-rāie / paṃca-rāie "loc. sg." → nom. sg. masc. (agreeing
  with the subject, as the unit note says). appaḍihaya-gaī "nom. sg. fem." → bahuvrīhi, nom. sg. masc.
  jāya-rūve "nom. sg. neut." → masc. vaisāha-suddhe "loc." → nom. (je se … frame).
- vāsī-caṃdaṇa-samāṇa-kappe: kappa "resembling, like" → Jacobi kalpa = ācāra, "conduct".
- āṇā-pāṇue: pāṇua = "prāṇa" → Jacobi āṇāpāṇuya = ānāpānaka.
Minor (Sanskrit equivalent not Jacobi's, or doubt where Jacobi is plain):
- sīyaṃ/sīyāo śibikā → śivikā (and the invented quotation "Jacobi's sīyā, 'a litter'" removed); vosaṭṭha vyutsṛṣṭa →
  vyavasṛṣṭa; pāṇi-paḍiggahie pratigrahika → pratigrahin; ahiyāsei → adhyāsayati, doubt removed; soḍīre śauṭīra
  "uncertain" → śauṇḍīra; soma-lese lesa "Skt uncertain" → leśyā (Jacobi), Jain sense added; sovaciya "sopacita?"
  → sopacita; pijje "preman, premya, not certain" → preman; niravakaṃkhe nirapekṣa → niravakāṅkṣa; hāse + "or harṣa";
  kei ke 'pi → kecit; ukkuḍuya utkuṭuka → utkaṭuka; mīsaa miśraka → mīsaya, miśra; doṇṇi dvi → dve; akhobha
  akṣobhya → a-kṣobha (as the unit note).
- Lemma stems: saṃvaccharaa → saṃvacchara (3 forms); sāiregā → sāirega; kummo → kumma; uū → uu; bho → bhav-, ho-.
- thove, lave, chaṭṭheṇaṃ: traditional values marked "by tradition"/"by the usual explanation"; bhāruṃḍa "two-headed"
  marked as tradition; vihaga "final -e shortened" (speculation) → "printed without ending".
- __broaden__: sūre "as well as brave" dropped; jāe "also in the compound ega-jāe" dropped (a broaden is for the form).
Left: arai-raī (case marked uncertain — fair); jhāṇ’aṃtariyāe (doubt marked); suvvaeṇaṃ, muṭṭhiya, matta (not in
Jacobi's glossary as checked; plausible, unmarked).

House renderings worth adding (orchestrator): samie "careful (in …)" for the five samitis; gutta "guarded" (the three
guptis); uvasagga "trouble(s)" (Jain upasarga); vāsā-vāsa "the rains-dwelling"; aṇuttara "unsurpassed"; porisī kept as
"porisī" (015, 016).
