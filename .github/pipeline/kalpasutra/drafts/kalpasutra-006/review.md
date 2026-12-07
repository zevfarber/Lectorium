# Review — kalpasutra-006 (Jinacaritra §§31–36)

## Pass 1

Checked all 54 units against the established text (source/established/kalpasutra-006.json), the pilot 001 (§§2–4,
the same verse), the published 002–005, conventions.md, and Jacobi 1879 read from the Wellcome scan: text and
footnotes pp. 41–44, notes pp. 104–105, every glossary entry the notes cite (pp. 129–173), and the Additions and
Corrections (PDF pp. 190–191, 0-based index; printed page = PDF index − 15). Edits made by script (str.replace with
single-occurrence asserts); `t` untouched. After editing: JSON valid, only fields t/l/i/n, the 54 units tile the 7
blocks exactly with no unit crossing a block, verse unit keeps one `l` line per `t` line.

Totals: 2 major, 8 minor, 6 style.

### Changes (unit · field · severity · what was wrong · what was done)

1. 7 · l, i, n · major · Commentary misreported. Jacobi's note on §32 (p. 104) reads: "vicitram āścaryakṛt,
   ullocasya vitānasya, citritaṃ …, talam adhobhāgo": tala is the under side *of the canopy*, painted and wondrous;
   only the variant text with *cilliya* ("shining") takes canopy above and a shining floor below. The draft said
   the commentary takes tala as "the floor below" and "either way, an adorned ceiling stands over an adorned
   floor", and l/i rendered "variegated-canopy painted-floor" / "a canopy of many colours above and a painted floor
   beneath" (also anticipating bhūmi-bhāga, the floor, which follows). Now l "wondrous-canopy-painted-underside", i
   "its canopy wondrously painted on the underside"; the note gives both of the commentary's explanations and says
   the sense of tala is uncertain.
2. 19 · n · major · Commentary reading reversed. Note on §33 (p. 104): the commentary's text is *cauddaṃtaṃ*
   ("caturdantamusalam"); "kvacit taoyacauddaṃtaṃ iti pāṭhaḥ", explained as tataujas (not tataḥ, which would
   repeat tae ṇaṃ). The draft said the commentary "also knows a text with cauddaṃta alone". Rewritten; added
   Jacobi's fn. 33.2 (taoya not in H, M; in B's margin by a second hand) and the glossary's ta’oya = tataujas.
3. 1 · n · minor · Glossary (p. 138) gives ohīramāṇā = nidrātī (fem. participle), not the verb nidrāti "sleeps".
   Corrected.
4. 2 · n · minor · haḍe called an accusative plural but equated with Skt hṛtāḥ (nom.). → hṛtān.
5. 5 · n · minor · "Every word from here to gaṃdha-vaṭṭi-bhūe is a locative singular": abbhiṃtarao and bāhirao are
   adverbs (as unit 6 itself says). Excepted them.
6. 14 · n · minor · Glossary (p. 133) gives āīṇaga = ājina(ka), not ajinaka. Corrected ("of skin").
7. 14 · n · minor · Note p. 104: "S. reads tulla (= tulya); tūla iti pāṭhe tu tūlam arkatūlam": the commentary's
   own text is tulla, and arka-floss is its gloss on the other reading. The draft had it the other way round.
   Rewritten; added fn. 32.30 (tulla C).
8. 20 · n · minor · "The commentary also allows ūsiya to be read as a separate epithet": the commentary's text has
   ūsiyaṃ as a separate word and notes that in the reading without ending it is compounded with galia etc.
   Reworded to say exactly that.
9. 42 · n · minor · "Jacobi's corrections ask for the long ā, as given here": the Additions (p. 43 l. 28) read "for
   camikara read câmikara", while the Wellcome copy already prints câmîkara (verified at zoom 6). Now states both.
10. 47 · n · minor · The commentary's variant is *ātiya-pattiya* (âtiya, p. 105, explained ā-trika-prāptika), not
    "āiya-pattiya"; and the glossary's alternative (p. 154, s.v. pattiya: "āiapattiya° ācita-pattrika …, pattrika =
    marakata-pattra") had been garbled as "‘or ācita’, heaped". Both corrected.
11. 11 · n · style · Glossary form is "sāliṅgana-vartaka" (p. 169), not "sa-āliṅgana-vartaka". Given exactly, with
    the analysis in brackets.
12. 14 · n · style · Jacobi's note has rūta (long ū), not "ruta". Corrected.
13. 29 · n · style · "like the १०० in an earlier part": made precise (§19, part 004, where the published note sits).
14. 31 · l · style · l "polished-…" while the note explains parikammiya as "worked, prepared" and i "well-tended".
    l → "worked-choice-lotus-soft".
15. 47 · i · style · "bright with a lovely network of light": "of light" not in the text (subhaga-jāl’-ujjala).
    → "bright with their lovely network".
16. 53 · n · style · The note's reading of ’ in ga’iṃda as a hiatus mark is supported by Jacobi's glossary (p. 141),
    which prints "ga’iṃda gajendra 36". Added.

### Verified and kept (selection)

- Cross-references: §3 (jaṃ rayaṇiṃ clause, Devānandā's dreams, ohīramāṇī once), §4 (the verse; vimāṇa/bhavaṇa
  explained in 001), §2 and §30 (puvva-rattāvaratta-kāla-samayaṃsi), §28 (transfer carried out), §25
  (tīya-paccuppanna-m-aṇāgayāṇam), 004 §19 (the १०० grantha figure): all checked against the published parts.
- Additions and Corrections: payarāireya → payarāirega (p. 43 l. 4), tanuya → taṇuya (l. 30), lambhaṃta →
  laṃbaṃta (p. 44 l. 7) — all correctly reported in units 24, 43, 51.
- Glossary claims verified on the scan: haḍa hṛta; dūmiya (dhavalita); ulloya ulloka; uvayāra upakāra/upacāra;
  kuṃdurukka, turukka id.; gaṃdhavaṭṭi gandhavarti; uddāla avadalana; vivvoyaṇa (bb) see note; oyaviya parikarmita;
  būra (pūra) bādara; daga-raya udaka-rajas; dāṇa dāna (mada); picchai pra+īkṣ; kayaṃbiya kadambita (alaṃkṛta);
  uvahāra upahāra (vistāraṇa); pillaṇā preraṇa; sohaṃta śobhamāna; laṭṭha laṣṭa; tuppa tupya (mrakṣita); daṃta
  dānta; pauṭṭha prakoṣṭha; patta (prasārita); visada/°ya viśada; āḍova āṭopa; aivayaṃta atipatat (ativrajat);
  uccāgaya uccāgata or uccāgaja; raiya racita or rañjita; kuruviṃdāvatta (bhūṣaṇaviśeṣa); laḍaha laṭabha; māiya
  meya; °uvaṃgī fem.; jalajaliṃta jājvalyamāna; urattha uraḥ-stha; kuḍuṃbiya kauṭumbika; pakkhaya pakṣaka
  (tālavṛnta); taḍi taḍit; daha hrada.
- Notes verified: commentary on gaṃdhavaṭṭi, sāliṃgaṇa-vaṭṭi, vivvoyaṇa, uddāla, the five-coloured floor with
  svastikas; maghamaghaṃta (Panjabi/Hindi); elephant-first "general rule" and Ms. A / Āvaśyaka; the hump (§34);
  the crucible eyes and Jacobi's remark on compound order (§35); the tail (S. kuṇḍalīkṛta, Kalpadruma); uvayamāṇa
  (commentators avapatat, Jacobi *uvavayamāṇa); toes-upward rule with Mallinātha; ujjuya … laḍaha glosses; dīnāra
  betraying late composition; āṇaṇa-kuḍuṃbia. Footnotes: §31 n. 13 (not in C), §32 n. 26 (āï EM), n. 28 (pūra A).

### Considered and refused

- Unit 2 Tisalāe khattiyāṇīe as agent ("by Triśalā") rather than genitive: the -āe form allows both; with haḍe the
  agent reading is natural and the note states the grammar correctly. Kept.
- Unit 33 āvattāyaṃta (āvartāyamāna): Jacobi's glossary gives āvartamāna, but the note does not attribute its
  etymon to Jacobi and the denominative is the closer equation. Kept.
- Unit 53 ga’iṃdoru: whether the member is uru "broad" or ūru cannot be settled from the glossary (ūru is listed for
  36, but §36 also has pīvaroruṃ); "broad" is the sense the compound needs. Kept.
- Unit 48 "the dīṇāra is the Roman denarius": not in Jacobi's note, but a standard lexical fact, not attributed to
  him. Kept.
- Unit 39 punna-caṃda-vayaṇā taken as Triśalā's (nom. fem.): hedged in the note; kept.
- Unit 25 the speck over sohaṃta: establish-log decision; reported neutrally. Kept.
- Unit 2 Jacobi's fn. 31.11 (haḍhe A; CE add me): not needed for reading; not added.
- l/i coverage, house renderings (namo/Blessed One/kṣatriya woman/brahmin woman, taṃ jahā "namely", ṇaṃ in l,
  "grand" for orāla in l, "splendid" in i as 001), and the Digambara sentence (unit 16): consistent with 001–005.

### For the coordinator (not changed: `t` is the established text)

- The Additions and Corrections emend three printed readings in this part — payarāireya → payarāirega (§34),
  tanuya → taṇuya (§36), lambhaṃta → laṃbaṃta (§36) — not adopted in `t`; the notes report them. If the establish
  step adopts them, units 24, 43, 51 (t and n) and the gloss keys must change together.
- The same list has "p. 42 l. 30 ûsiya" (a diacritic correction only; §33 ūsiya as established) and "p. 43 l. 28
  camikara → câmikara" (the Wellcome copy already prints câmîkara; `t` keeps cāmīkara).

## Pass 2

Checked all 108 gloss.json keys and every member against the text, the units as they stand after pass 1, Jacobi's
glossary (scan, pp. 129–173, every cited entry looked up), his notes pp. 104–105, footnotes pp. 42–44 and the
Additions and Corrections; then a second full pass over units.json. Corrigenda decision (coordinator): `t` stays as
printed in the body of the edition; notes and glosses report Jacobi's corrections. Edits by script (member-level
replacement with an assert on the old lemma; units by str.replace with single-occurrence asserts; `t` untouched).
After editing: both files parse; the gloss key set equals novel-forms.json exactly (108); every compound key has at
least one entry per hyphen member, in order; the 54 units still tile the 7 blocks. 140 member entries changed in
75 keys; 2 unit notes changed; 1 __broaden__ added.

Pass 2 totals: 12 major, 13 minor, 3 style.

### Changes — gloss.json (key · field · severity · what was wrong · what was done)

1. haḍe · lemma/gloss · major · "uncertain: Jacobi's glossary has no entry": glossary p. 172 "haḍa hṛta 31, 92".
   → "taken away, carried off (past participle; acc. pl. masc. in -e)".
2. dūmiya-ghaṭṭha-maṭṭhe · member 1 · major · "no entry": glossary p. 149 "dūmiya (dhavalita) 32". → "dūmiya (Jacobi:
   = Skt dhavalita) whitened, whitewashed".
3. oyaviya-khomiya-… · member 1 · major · "spread out, laid (uncertain; no entry)": glossary p. 138 "oyaviya
   parikarmita 32", as unit 13 says. → "worked, finished, dressed"; khomiya Skt kṣaumika (not kṣaumita).
4. āīṇaga-rūya-būra-… · member 3 · major · būra "no entry": glossary p. 158 "būra (pūra) bādara 32". Fixed; also
   āīṇaga ājina(ka) with the EM variant, rūya Skt rūta (not ruta), tūla with the commentary's reading tulla the right
   way round (as unit 14 after pass 1).
5. thira-laṭṭha-pauṭṭha-… · member 3 · major · pauṭṭha "well-grown, excellent (no entry)": glossary p. 152 "pauṭṭha
   prakoṣṭha 35". → Jacobi's prakoṣṭha, sense here uncertain, perhaps "prominent" (as unit 30). viḍaṃbiya "adorned,
   embellished" → "imitated, made a show of; set off (uncertain)" (unit 30).
6. ratt’-uppala-…-jihaṃ · member 7 · major · nillāliya "no entry": glossary p. 151 "nillāliya nirlālita 35". Fixed.
7. vicitta-ulloya-cittiya-tale · members 1, 2, 4 · major · tala glossed "with a wonderfully painted ceiling and
   floor-surface", the reading pass 1 removed. Aligned with unit 7: tala "surface; under side (of a canopy), floor";
   bahuvrīhi per the commentary, the cilliya variant noted; ulloya with Jacobi's "ulloka or ulloya" (ulloca in the
   commentary).
8. taoya-cauddaṃtaṃ · member 1 · major · "uncertain … or tato ca 'and then'", an alternative the commentary rejects.
   Aligned with unit 19: taoya (Skt tataujas; Jacobi ta’oya), "of far-reaching might", the commentary's reasoning.
9. pahā-samudaovahārehiṃ · member 3 · major · uvahāra "offering, gift … 'with offerings of masses of light'":
   Jacobi p. 137 "uvahāra upahāra (vistāraṇa) 34" and unit 24 have "spreading out". Corrected; samudaya → samudaa
   (the form in the compound).
10. vayaṇa-sirī-pallava-patta-cāru-jīhaṃ · member 4 · major · patta "(Skt patra) leaf": Jacobi p. 154 "patta prātta
    (prasārita) 35" and unit 38 say "spread out, not patra". Corrected.
11. kamala-pajjalaṃta-kara-gahiya-mukka-toyaṃ · member 3 · major · kara "hand; here trunk": these are Śrī's hands
    holding lotuses (unit 50). → "hand"; toya made the bahuvrīhi final with the uncertainty of unit 50.
12. Dream 4 (§36) accusatives · final members · major · Sonnet put "(acc. sg., agreeing with the fem. Siriṃ)" on the
    final noun (calaṇa, naha, jaṃghā, rūva, saṃṭhiya …). That gives the case and gender of the compound to a noun that
    is masc. or neut. in itself, and pins the gloss to a line. Each compound is checked: calaṇaṃ, nahaṃ, var’-aṃguliṃ,
    jaṃghaṃ, jāṇuṃ, pīvaroruṃ, soṇi-cakkaṃ, roma-rāiṃ, jaghaṇaṃ, majjhaṃ, aṃg’-uvaṃgiṃ, kalasaṃ, loyaṇaṃ, toyaṃ,
    kesa-hatthaṃ and pasattha-rūvaṃ are **bahuvrīhis** ("whose feet are …"), acc. sg. fem. in -aṃ (Skt -ām), -iṃ or
    -uṃ. They are now labelled that way, with the noun's own meaning given first. saṃṭhiyaṃ is a participle used as an
    adjective ("adj.; acc. sg. fem. in -aṃ"), not a noun. vāsiṇiṃ is the fem. -ī, and aṃg’-uvaṃgī the fem. in -ī that
    Jacobi's glossary enters ("°uvaṃgī fem. of the preceding"); uvaṃgi → lemma uvaṃga (Skt upāṅga).

### Changes — gloss.json, minor and style

13. Dreams 1–3 (§§33–35) · final members · minor · The bahuvrīhi finals (mūla, ppamāṇa, ghosa, ppabha, kakuha,
    cchavi, aṃga ×2, siṃga, daṃta "tooth", muha ×2, uṭṭha, jiha, nayaṇa, khaṃdha, laṃgūla, ākāra, naha, jīha, ūru ×2)
    were labelled like the plain noun. Each is now "(acc. sg. masc.); the compound is a bahuvrīhi, 'whose …'".
    subha, siva, daṃta "tamed", sohiya, picchaṇijja and kayaṃbiya are now marked as adj., participle or gerundive.
14. Invented or wrong stems · lemma · minor · oru → ūru (varoruṃ, visāla-pīvara-varoruṃ, gaya-vara-…-pīvaroruṃ);
    ovaciya → uvaciya; ovamāṇa → uvamāṇa (Jacobi "uvamāṇa upamāna 36"); ppabha → pabhā; cchavi → chavi; ppamāṇa →
    pamāṇa; ddaha → daha (Jacobi "daha hrada"); coddassa → coddasa; paṃḍurataraṃ → paṃḍura (Skt pāṇḍura, not
    paṇḍura, in both keys); gaiṃda → ga’iṃda as Jacobi prints it. The seam doubling and contractions are explained in
    the glosses.
15. Skt equivalents corrected from the glossary · lemma · minor · usabha ṛṣabha (not vṛṣabha); uddāla avadalana (not
    avadāla); mālaya mālikā; urattha uraḥ-stha; rāya rājan; jalajaliṃta jājvalyamāna (not jvalat); pariṇaddha
    parinaddha; aivayaṃta atipatat or ativrajat; vaṭṭia vartaka (Jacobi sāliṅgana-vartaka, not vartikā). vivvoyaṇa:
    "(Skt upadhāna)" was the commentary's gloss, not an etymon, so it now says so (origin uncertain; bb variant).
16. Missing or misquoted Jacobi equivalents filled · lemma/gloss · minor · taṃsi (tad, -aṃsi = tasmin); māiya (meya;
    the draft had guessed "mita or māpita; uncertain"); visaya (visada/-ya = viśada, not "probably … uncertain");
    āḍova (āṭopa; "uncertain" removed); pakkhaa (pakṣaka = tālavṛnta; "wing" and "uncertain" removed); tuppa (mrakṣita,
    not mṛkṣita); dāṇa (= mada); kuruviṃda (kuruvindāvatta = kuruvindāvarta, an ornament); laḍaha (laṭabha, with the
    commentary's "very broad" and the uncertainty); uccāgaya (both of Jacobi's readings); picchaṇijja (pecchaṇijja,
    pi-); gaṃdha-vaṭṭi (Jacobi gandhavarti, not "gandhavartti, a ball of perfumes").
17. āia-pattiya-vibhūsieṇa · members 1–2 · minor · "Jacobi: aiya, ādita or ācita" misquoted; "trusted, set (Jacobi's
    rendering)". → āia ādṛta, pattiya pratyayita, with Jacobi's alternative ācita-pattrika and the commentary's
    ātiya-pattiya, all marked uncertain (as unit 47).
18. kālāgaru-…-uddhuyābhirāme · members 3–4 · minor · kuṃdurukka "frankincense" and turukka "olibanum" were given as
    certain and contradicted each other and unit 9. Both are now "a fragrant resin … (identification uncertain)",
    with Jacobi's "id.".
19. sāliṃgaṇa-vaṭṭie · member 2 · minor · āliṃgaṇa "embrace; a body-length cushion": the cushion is the vaṭṭia.
    → "embrace, embracing".
20. tap-paḍhamayāe · member 2 · minor · "(fem. sg. in -āe)" → "(instr. sg. in -āe)", with Jacobi's tatprathamatā.
21. ūsiya-sunimmiya-…-laṃgūlaṃ · member 4 · minor · apphoḍiya "struck against the ground" is supported nowhere (the
    commentary has ācchoṭita). → "lashed, flicked".
22. Corrigenda (coordinator's decision) · gloss · minor · dhavala-…-payarāireya (aireya: Jacobi's glossary airega,
    -ya; the Corrections read payarāirega), jacc’-aṃjaṇa-… (tanuya: the Corrections read taṇuya; glossary "taṇuya
    tanu(ka)"), suvisada-…-laṃbhaṃta (the Corrections read laṃbaṃta), cāmīkara (the corrigendum against what the
    copy prints). Each gloss now gives the corrected reading.
23. āṇaṇa-kuḍuṃbieṇaṃ · member 2 · minor · Rewritten without the unsupported "uncertain"; Jacobi's kauṭumbika and
    the commentary's simile now stated plainly (as unit 49).
24. __broaden__ · minor · majjheṇaṃ (known: "instr. sg., 'through the midst'", from 005) does not cover §32 majjheṇaṃ
    gaṃbhīre, "deep in the middle". Added "in the middle (adverbial)".
25. Elision and contraction · gloss · style · Elided finals (paṇāsiy’, gaṃdh’, ratt’, suṃdar’, tupp’, tikkh’,
    nillāliy’, var’, jacc’, aṃg’, juyal’, paṃḍur’) and vowel contractions (puṃjovayāra, uddhuyābhirāma, samudaovahāra,
    maṃsalovaciya, mūsāgaya, kesarāḍova, somākāra, uccāgaya, sarisovamāṇa, kuruviṃdāvatta, vaṭṭāṇupuvva,
    tavaṇijjābharaṇa, aṃsovasatta, kamalāmala, ga’iṃdoru, karābhisiccamāṇa) are now marked on the member, in the
    005 style.
26. Assorted · gloss · style · galia "uncertain" removed (Jacobi "galiya galita"); daga-raya (udaka-rajas) added;
    uvayāra given with both of Jacobi's equivalents; maghamaghaṃta given with both of Jacobi's comparisons; gāhā gloss
    made general; vayaṇam labelled acc. sg. neut.; vāsiṇī and abhisiccamāṇa form labels.

### Changes — units.json (unit · field · severity · what was wrong · what was done)

27. 41 · n · minor · "āṇupuvva (ānupūrva)": Jacobi's glossary (p. 130) enters "aṇupuvva anupūrva 36";
    vaṭṭa + aṇupuvva contract to vaṭṭāṇupuvva. Corrected, and the contraction stated (matches the gloss).
28. 33 · n · style · āvattāyaṃta given as āvartāyamāna, while the gloss follows Jacobi's āvartamāna. The note now
    cites Jacobi's glossary form.

(The re-read of all 54 units found nothing else. Pass 1's changes were re-checked against the new glosses, and
the house renderings and § references are consistent.)

### Considered and refused

- patta in §35: the glossary's print looks like "prātta"; the gloss and unit 38 write pratta (the usual Sanskrit
  form of pra-datta). Not changed.
- jiha / jīhā: Jacobi's headword is "jiha jihvā 35"; the lemma is now jihā/jīhā (the fem. noun), with the
  short-i print noted. The difference is cosmetic.
- ga’iṃdoru: whether the member is uru or ūru cannot be settled (see pass 1); "broad" kept.
- Lists of fewer members than the gloss (e.g. su + gaṃdha, sa + citta, ai + siri + bhara) are a finer split, as
  in 005. Kept.
- Units 47–49 `l`: "with-" only on the head instrumental, with the attributes unmarked. This is consistent with
  how unit 47 is built. Kept.
- The establish-log still lists urattha and sohaṃta as unsure. Both notes and glosses state them as uncertain or
  as Jacobi prints them. Nothing to change here.
