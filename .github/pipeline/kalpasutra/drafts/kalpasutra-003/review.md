## Pass 1

Checked: tiling by script (4 blocks, §13–16; 40 units: 3 + 9 + 15 + 13; every block reproduced exactly by its units joined with single spaces; no unit crosses a block; every `t` asserted unchanged after the edits). Every note's grammar and Sanskrit equivalents, l against t word by word, l against i, notes against conventions.md, the published parts (kalpasutra-001.json, kalpasutra-002.json) and the pass-1/2 findings on 002. Jacobi's printed text (pp. 36–38) and his 1879 glossary (pp. 130–165) were used as a lexical aid. No modern translation consulted. units.json edited by script (json load/replace/dump, ensure_ascii=False, indent 1).

### Changes (unit · field · severity · what was wrong · what was done)

- 27 · n · **major** · Said the figures [1]–[9] "are not manuscript brackets" and that "the tradition" divides the hymn, implying the numbers are editorial. Jacobi's footnote (16.3) says the numbers stand in manuscripts A, B and C and mark the sampadās. · Now: not the missing-word brackets; Jacobi notes the numbers stand in A, B and C and mark the nine sampadās.
- 0 · n · minor · Asaṃdiṭṭham called a form of uncertain derivation with no further evidence; Jacobi's own glossary lists the word at §13 as asaṃdiddha = a-saṃdigdha. · Now cites the glossary: the printed ṭṭh is probably a misprint (gdh becomes ddh).
- 3 · n · minor · "deva-rāyā devarājaḥ": rāyā is the nominative of rājan (rājā), not of the a-stem compound form. · Now "devarāja, with rāyā the nominative of rājan, rājā".
- 3 · n · minor · "Jina" used in notes from unit 3 on, explained only at unit 34; conventions want Jain terms explained at first use in each part. · Added "(the ‘conquerors’, the Tīrthaṅkaras whose lives this book tells)".
- 4 · n · minor · Logāhivaī = lokādhipatiḥ: the list of sound changes left out dh becoming h. · Added.
- 6 · n · minor · The bracket note is right for the convention, but Jacobi's footnote to this passage (14.11) adds that it is not in A and stands in the margin of B in a second hand. · Added that detail after the standard explanation.
- 8 · n · minor · "Prakrit uses the genitive where Sanskrit has the genitive or locative": muddled (with words for rule Sanskrit also uses the genitive). · Now "with the genitive of the thing ruled, as in Sanskrit".
- 8 · n · minor · "battīsāe and caurāsīe agree with the feminine sāhassī": they are feminine genitive singulars of numeral nouns, with what is counted in the genitive plural; agreement is the wrong description (and tāyattīsāe was left out). · Rewritten.
- 8 · n · minor · Cited "agga-mahisī" where the text has agga-māhisīṇaṃ. · Now agga-māhisī, with the long ā noted.
- 10 · n · minor · Porevacca given as "paurapatya" with a gloss ("going at the head") that belongs to a different etymon; Jacobi's glossary gives purovartitva. · Now: explained as purovartitva, the form looking like paurapatya.
- 11 · n · minor · The compound has vāiya twice; the note explained only the first (vāditra, Jacobi's equation). · Added: the second vāiya, before rava, is vādita, ‘played’.
- 11 · i · minor · āhaya (‘struck’, in l) not represented in i. · "of instruments struck and played".
- 7 · i · minor · "on the throne called Śakra’s" mixes the two readings the note offers. · Now "on the throne named Śakra" (the commentators' reading the note leads with).
- 16 · l · minor · A comma split the single compound payaliya-…-hāra-virāyaṃta-vacche into two in l. · Comma removed; the note now says the compound is one word and that i's division (trembling ornaments / chest lit by the necklace) is one way of reading it.
- 19 · n · minor · oviya "probably ‘polished’": Jacobi gives parikarmita, ‘worked, finished’. · Now cites Jacobi; derivation still marked uncertain.
- 21 · n · minor · mauliya < mukulita "with k lost" does not account for u → a. · Added "the u of mukula becomes a, as in maula".
- 22 · n · minor · aṃcei from añc only; Jacobi equates it with ākuñcayati. · Added Jacobi's equation (it supports "drew up").
- 24 · n · minor · "the n is doubled and becomes ṇṇ": unnamati already has nn. · Now "the nn of unnamati becomes ṇṇ".
- 27 · n · minor · Arhat not explained in this part. · Added "a Jina who has reached omniscience and teaches, still living in a body" (the pilot's wording, adapted).
- 31 · n · minor · "not in every version of the hymn" for jīva-dayāṇaṃ: Jacobi's footnote (16.11) says A and H lack it. · Added.
- 35 · n · minor · Siddhas not explained in this part. · Added "the liberated souls".
- 2 · i · style · "noble pleasures" for orālāiṃ … bhoga-bhogāiṃ: 002 renders orāla "splendid" throughout, and unit 11 renders bhoga-bhoga "the choicest pleasures"; "noble" also dropped bhoga-bhoga's force. · "the splendid, choicest pleasures of human life".
- 12 · i · style · "surveying, surveying": 002 renders the same "2" doubling "drowsing and drowsing". · "surveying and surveying".
- 14 · i · style · "glad … supremely happy" against 002's "supremely glad" for the same parama-somaṇassie chain. · naṃdie now "gladdened", parama-somaṇassie "supremely glad".

Totals: 1 major, 20 minor, 3 style (24 changes).

### Considered and refused

- 3 · i/l · **For the orchestrator:** conventions.md gives the house rendering of teṇaṃ kāleṇaṃ teṇaṃ samaeṇaṃ as "at that time, at that moment", but published 001 (units 2, 9) has i "In that age, at that time" and l "In-that time, in-that occasion". The draft follows conventions.md. Not changed, since conventions.md is the stated authority; one of the two should be brought into line (either 001 or conventions.md).
- 0 · n · "Icchiya is īpsita … paḍicchiya the same verb with paḍi-": looked inconsistent (īpsita is from āp, paḍicchai from prati-iṣ), but Jacobi's glossary gives icchiya = īpsita and paḍicchiya = pratīpsita at §13; left.
- 11 · n · vāiya = vāditra (the first): vādita would be the regular source, but vāditra is Jacobi's equation; left, with the second vāiya added as vādita.
- 11 · n · tuḍiya = tūrya; 16 · n · tuḍiya = truṭika: both are Jacobi's (tūrya 14; truṭika, bāhurakṣaka, 15); left.
- 5 · n · ālaiya = ālagita, 'put in its proper place': Jacobi's glossary exactly (yathāsthānaṃ sthāpita); left.
- 6 · n · boṃdī = vapus, deśī: Jacobi's glossary; left. 6 · i "hanging down from his neck" adds a phrase not in t, but it is what a vanamālā does; left.
- 15 · n · ūsaviya "Skt ucchrita or a causative of it": Jacobi gives *ucchrāpita = ucchrita; consistent; left. caṃcumālaiya = cañcumālita (pulakita): Jacobi; left.
- 1 · n · "esam aṭṭhe … with a sandhi m": Jacobi's glossary lists esam as a form of the pronoun; the sandhi-m account is the usual one and not wrong; left.
- 26 · n · sirasā vattaṃ: Jacobi's glossary puts vatta = vyāpta at §§5, 12, 15; the note already says the derivation is uncertain and refers to 002; left (the 002 note and gloss already settled this wording).
- 31 · n · "-daya is Sanskrit -da": strictly -da + -ka (-daka), but the equation is functional and not misleading; left.
- 36 · i · The restored jāva passage says the embryo Mahāvīra "is awakened … is freed" while the note stresses he has yet to reach the goal: the text applies the hymn's epithets to him, and the note states its fill as a likely restoration; left.
- 38 · n · Jacobi's footnote says "2 ttā" is not in A, B, M: a variant footnote, which conventions drop; not added.
- 39 · i · eyārūve not rendered separately ("this inward resolve"): same treatment as refused in 002 pass 1; left.
- 18 · n · "eight steps of reverence": counted (paccoruhai, omuyai, karei, aṇugacchai, aṃcei, nivesei, paccuṇṇamai, sāharai); correct.
- Checked and correct: "2" (unit 12) and "2 ttā" (unit 38) treatment; jāva (unit 36: "…" in l, restored in i, skipped matter named and hedged); bracket note at first square bracket (unit 6); house renderings (namo "homage", Devāṇuppiya "beloved of the gods", soccā/nisamma not present, kevala-vara-nāṇa-daṃsaṇa → "supreme knowledge and perception", arahaṃta "Arhat", Tīrthaṅkara explained at first use, unit 21); Digambara sentence (unit 39) neutral.

### For the glosser (gloss.json not touched)

- Known form `kappe` is glossed "ritual, the Vedic auxiliary science of rites (loc. sg.)"; here (§14) it is the kalpa heaven: needs `__broaden__` ("heaven, a kalpa world of the vaimānika gods").
- Known form `bhagavaṃ` is glossed "(nom. sg.)"; in §15 it is accusative (Jacobi: Acc. 15, 16, 21): needs `__broaden__` ("also acc. sg.").

## Pass 2

Checked: every gloss.json entry (229 forms, 2 broadenings) against the text, the units' notes and Jacobi's 1879 glossary (pp. 129–173, read in full for this part's words); all 40 units again (grammar in notes, t → l word by word, l ↔ i, consistency with 001/002). No modern translation consulted. Both files edited by script (json load/replace/dump, ensure_ascii=False, indent 1, no trailing newline, as before). Coverage by script: gloss.json keys minus `__broaden__` = novel-forms.json keys exactly (229 = 229, none missing, none extra); both `__broaden__` keys are known forms. Tiling by script: §13 3 units, §14 9, §15 15, §16 13 (40); each block = its units joined by single spaces; every `t` asserted unchanged.

### Changes — units.json (unit · field · severity · what was wrong · what was done)

- 3 · l, i · minor · House rendering of teṇaṃ kāleṇaṃ teṇaṃ samaeṇaṃ followed conventions.md ("at that time, at that moment"), against published 001. · Decision (orchestrator): follow 001. l "In-that time, in-that occasion Śakra, …", i "In that age, at that time, Śakra, …".
- 6 · n · minor · Explained mahabbale's doubled b but not the shortening mahā- → maha- (mahaḍḍhie, mahajjuie, mahabbale; Jacobi's glossary states the rule). · Added.
- 16 · n · minor · Payaliya given only as pracalita; Jacobi's glossary gives pradalita for §15 (pracalita at §39). · Added, with what pradalita would mean; sense left open.
- 33 · n · minor · "Dīva can also be dīpa" without saying that Jacobi's glossary takes it so at §16 (dīva = dīpa 16; dvīpa 2, 15). · Added; i keeps "island", both readings stated.
- 11 · l · style · tuḍiya "trumpet" in l against "horn" in note and "horns" in i. · "horn".
- 14 · l · style · naṃdie "rejoicing" in l against "gladdened" in note and i (pass 1 change). · "gladdened".
- 36 · l · style · "by-former-Tīrthaṅkaras-foretold" dropped the genitive marking every other epithet in the line carries. · "to-the-one-foretold-by-former-Tīrthaṅkaras".

### Changes — gloss.json (form [member] · field · severity · what was wrong · what was done)

- haya-naṭṭa-…-raveṇaṃ [haya] · lemma, gloss · **major** · Glossed "unbroken (Skt ahata)", contradicting units.json (l "struck", i "struck and played", note: mahayā āhaya, ā elided). Jacobi's glossary has no §14 entry under āhaya, ahaya or haya, so it cannot settle it. · Now āhaya (Skt āhata), "struck, beaten (of instruments; printed ’haya …; also explained as ahaya, Skt ahata, 'unbroken, continuous': reading and sense uncertain)". Gloss and note now agree, uncertainty stated in both.
- battīsāe · lemma, gloss · minor · "gen., in a fem. form agreeing with the fem. pl. noun": agreement is wrong (pass 1, unit 8). · battīsā (Skt dvātriṃśat), "gen. sg. fem.; … a feminine noun, with what is counted in the gen. pl.".
- caurāsīe · gloss · minor · Same "agreeing" error. · "gen. sg. fem., a numeral noun".
- tāyattīsāe · lemma, gloss · minor · Lemma tāyattīsa (Skt trāyastriṃśa) mixed the numeral with the class of gods, and "agreeing" again. Jacobi: tāyattīsā = trayastriṃśat 14. · tāyattīsā (Skt trayastriṃśat), "gen. sg. fem., a numeral noun".
- caurāsītīe · gloss · minor · Same "agreeing" error. · "gen. sg. fem., a numeral noun".
- asaṃdiṭṭham eyaṃ [asaṃdiṭṭha] · lemma, gloss · minor · "form and derivation uncertain", no Sanskrit; Jacobi lists asaṃdiddha = asaṃdigdha 13 (as the unit 0 note says). · Lemma "asaṃdiṭṭha, for asaṃdiddha (Skt asaṃdigdha)"; gloss says the printed ṭṭh is probably a misprint.
- taham eyaṃ [taha] · lemma, gloss · minor · "Skt tatha … derivation uncertain": Jacobi taha = tathā 13. · "taha (Skt tathā, tatha)"; "uncertain" removed.
- paḍicchiyam eyaṃ [paḍicchiya] · lemma · minor · "Sanskrit equivalent uncertain": Jacobi gives pratīpsita 13. · Added.
- eyaṃ · gloss · minor · "acc. sg. neut." only: pinned to jah’ eyaṃ … vayaha; the form is general (nom./acc. neut., acc. masc. per Jacobi). · Broadened.
- sata-kkatū [kkatu] · lemma · minor · Lemma "kkatu": the stem is katu (Jacobi katu = kratu), kk is the doubling at the seam. · katu (Skt kratu), doubling noted.
- aray’-aṃbara-vattha-dhare [aṃbara] · gloss · minor · "garment, cloth" only, against l ("sky") and note (sky, ambara can also mean garment). · "sky; also garment, cloth".
- ālaiya-māla-mauḍe [ālaiya] · lemma, gloss · minor · "hung, put on (derivation uncertain)": Jacobi ālagita (yathāsthānaṃ sthāpita) 14, as in the note. · Fixed.
- nava-…-gaṃḍe [vilihijjamāṇa] · lemma, gloss · minor · "uncertain", "rubbed": Jacobi vilikhyamāna 14; note and l "grazed". · Fixed.
- mahajjuie [jjuia] · lemma · minor · Lemma "jjuia": the stem is juiya (dyutika), jj from the seam. · Fixed.
- mahāsukkhe [sukkha] · lemma · minor · Skt sukha: Jacobi sukkha = saukhya 14; note has mahāsaukhyaḥ. · saukhya.
- bhāsura-boṃdī [boṃdi] · gloss · minor · "uncertain" only; Jacobi gives vapus, and the note calls it deśī. · Aligned with note.
- sakkaṃsi · gloss · minor · "belonging to Śakra, Śakra's" only; unit 7 i follows the commentators' "the throne named Śakra". · Both senses.
- sāmāṇiya-sāhassīṇaṃ [sāmāṇiya] · gloss · minor · "equal in rank to the Indra": the unit 8 note says equal in life, power and enjoyment, not in rank. · Aligned.
- tāyattīsagāṇāṃ · gloss · minor · Printed long final -āṇāṃ not mentioned (note calls it a probable misprint). · Added.
- porevaccaṃ · lemma · minor · "derivation uncertain": Jacobi purovartitva 14 (as the note). · Fixed, the paurapatya look noted.
- mahattaragattaṃ · lemma · minor · "derivation uncertain": Jacobi mahattarakatva 14. · Fixed; gloss "being the greatest" as the note.
- haya-…-raveṇaṃ [naṭṭa] · lemma · minor · Skt nṛtya: Jacobi naṭṭa = nāṭya 14 (the note's equation). · nāṭya; gloss "dance, drama".
- haya-…-raveṇaṃ [first vāiya] · lemma · minor · Skt vādita: Jacobi vāiya = vāditra 14; the note gives vāditra for the first and vādita for the second. · vāditra.
- haya-…-raveṇaṃ [ghaṇa] · gloss · minor · "gong, cymbal" against note and i (ghana-mṛdaṅga, a drum deep as a cloud; Jacobi ghanamṛdaṅga 14). · "cloud: in ghaṇamuiṃga … a drum deep as a thunder-cloud".
- imaṃ · gloss · minor · "(acc. sg.)" without gender; form is acc. masc. (here) and nom./acc. neut. · Broadened.
- ābhoemāṇe · lemma · minor · "derivation uncertain": Jacobi ābhogayat, ābhoei = ābhogayati (vilokayati); unit 12 note says so. · Fixed.
- vakkaṃtaṃ · lemma · minor · "derivation uncertain": published 001 glosses vakkaṃta (Skt avakrānta). · Aligned with 001.
- dhārā-…-kūve [caṃcumālaiya, ūsaviya] · lemma · minor · Both "uncertain"; ūsaviya compared with ucchvasita (a variant). Jacobi: cañcumālita (pulakita) 15; ūsaviya = *ucchrāpita, ucchrita 15 (as the note). · Fixed.
- payaliya-…-vacche [payaliya] · lemma · minor · "derivation uncertain": Jacobi pradalita 15, pracalita 39. · Both given.
- veruliya-…-maṃḍiyāo [variṭṭha, riṭṭha, oviya, misimisiṃta] · lemma, gloss · minor · variṭṭha "a precious stone, or excellent (uncertain)", against l "most-excellent"; Jacobi variṣṭha 15, riṭṭha riṣṭa 15, oviya parikarmita 15, misimisiṃta dedīpyamāna 15 not cited. · Fixed and cited.
- jāṇum aṃcei, aṃcittā [aṃc] · lemma, gloss · minor · "Skt añc, to raise, lift": Jacobi aṃcei = ākuñcayati 15; note and i "drew up". · "aṃc (Skt ākuñcay-, so Jacobi; or añc)", "to draw up, bend (the knee)".
- tikkhutto · lemma · minor · "derivation uncertain": trikṛtvaḥ (Jacobi; unit 23 note). · Fixed.
- muddhāṇaṃ · lemma · minor · Lemma "muddhāṇa": the stem is muddhan (Jacobi: sing. acc. muddhāṇaṃ 15). · Fixed.
- dīvo · lemma, gloss · minor · dīpa only as a side remark; Jacobi's glossary takes dīva at §16 as dīpa. · Both, with Jacobi's view.
- jāvayāṇaṃ · lemma · minor · "derivation uncertain": Jacobi "from the causative of ji"; note jāpaka. · jāvaya (Skt jāpaka).
- sannisanne · lemma · minor · Lemma spelled sannisaṇṇa; the text and Jacobi have sannisanna. · Fixed.
- ayam eyārūve [aya] · lemma · minor · "aya (Skt ayam)": ayam is the nom. sg. masc. of ima (idam) (Jacobi s.v. ima). · ima (Skt idam).
- ajjhatthie · lemma · minor · "derivation uncertain": Jacobi adhyātmika; note ādhyātmikaḥ. · ajjhatthiya (Skt ādhyātmika).
- __broaden__ bhagavaṃ · minor · Pinned to a line ("as in 'samaṇaṃ bhagavaṃ Mahāvīraṃ'"); conventions: general to the form. · "also acc. sg.".
- __broaden__ kappe · style · Wording. · "a kalpa heaven, one of the world-regions of the vaimānika gods (loc. sg.)".
- 8 entries (paḍicchittā, paccoruhittā, omuittā, aṇugacchittā, sāhaṭṭu, nivesittā, paccuṇṇamittā, sāharittā) · gloss · style · "gerund" where 002 and the notes say "absolutive" throughout. · "absolutive".
- esam aṭṭhe [esa] · lemma · style · Jacobi lists esam under eya (nom. ms.); 002 glosses eyam aṭṭhaṃ under eya. · eya (Skt etad), "esam: nom. sg. masc., esa with a sandhi m".
- tubbhe · gloss · style · "used in respect for one person" read as pinned. · "also the respectful plural to one person", Skt yūyam added.
- mahaḍḍhie, mahajjuie, mahabbale [mahā]; mahaḍḍhie [iḍḍhia] · style · Form is maha-; spelling iḍḍhia. · "great (maha- before a double consonant)"; iḍḍhiya.
- vimāṇa-vāsa-saya-sāhassīṇaṃ [sāhassī] · style · "a thousand (…; 'hundred-thousands', i.e. lakhs)" muddled the member with the compound. · Reworded.
- bhaṭṭittaṃ · style · "maintainership". · "lordship, the position of master" (as l "lordship").
- haya-…-raveṇaṃ [tuḍiya] · style · "trumpet" against note "often a horn". · "musical instrument, often a horn · armlet (Skt truṭika)" (both senses kept, per the decision).
- kevala-kappaṃ [kappa] · style · "'wholly, quite' … sense uncertain": kevala-kappa is "entire, complete" (unit 12 note). · Reworded.
- pālaṃba-…-dhare [gholaṃta] · style · "derivation uncertain" only. · Jacobi's itastato bhramat cited.
- ttā · style · Wording against 002's 2ttā entry. · "-ttā (Skt -tvā): absolutive ending …" as in 002.
- saṃpāviu-kāmassa [saṃpāv] · style · Lemma was the root, gloss described the infinitive. · saṃpāviu (Skt saṃprāptum), "to reach (infinitive, in compound with kāma)".

### Considered and refused

- Point (b) numerals: Jacobi's glossary files battīsāe as a form of battīsa ("āe 14"); the lemma is given as battīsā to match the feminine ā-stem genitive in the unit 8 note. Not a disagreement with Jacobi on case or gender, which he does not state.
- Point (c) tuḍiya: both senses joined by " · " kept in both compounds (tūrya first in §14, truṭika first in §15), as decided.
- talatāla, ghaṇamuiṃga, vaṇamālā, and others written closed (logāhivaī, aṇiyāhivaīṇaṃ, uttarāsaṃgaṃ, purisottamāṇaṃ, titthagarābhimuhe, puratthābhimuhe) are split into members though Jacobi lists some as one word: left; 002 set the precedent (mahāsumiṇāṇaṃ, rāyahaṃsa-sarisīe, guṇovaveyaṃ). karayala kept as one entry (Jacobi karayala; 002 the same).
- dhārā-haya [haya] (Skt hata): Jacobi haya = hata 15; correct; left.
- Known form vattaṃ ("turning, circling … derivation uncertain"): Jacobi gives vyāpta; settled in 002 and refused in pass 1; not reopened.
- Known form gabbhattāe (gabbhattā, garbhatā) against Jacobi gabbhatta = garbhatva: published known form; not touched.
- agga-māhisīṇaṃ [māhisī] Skt mahiṣī: Jacobi prints māhiṣī; the note already says the ā is as Jacobi prints it; left.
- ega-sāḍiyaṃ [sāḍiya] Skt śāṭika: Jacobi śāṭaka; both are Sanskrit forms; left.
- -daya (Skt da): Jacobi "pitiful or giving"; the gloss "giver" matches unit 31; left.
- omuyai / omuittā lemmas spelled omuy / omui: follows Jacobi's two spellings; left.
- Other known forms checked for this part's use (te, teṇaṃ, kāleṇaṃ, samaeṇaṃ, se, ṇaṃ, cauṇhaṃ, ca, ya, jaṃbuddīve, dīve, bhārahe, vāse, māhaṇa-kuṃḍaggāme, usabhadattassa, māhaṇassa, koḍāla-sagottassa, bhāriyāe, devāṇaṃdāe, māhaṇīe, jālaṃdhara-sagottāe, kucchiṃsi, gabbhattāe, pāsittā, abbhuṭṭhei, abbhuṭṭhittā, karei, karittā, sirasā, dasa-nahaṃ, matthae, aṃjaliṃ, evaṃ, vayāsī, namo, jāva, tae, tassa, devāṇuppiyā, tti, kaṭṭu, sumiṇe): all cover this part; no further broadening.
- 11 · n · "the commentators also explain it as ‘unbroken’": cannot be checked from Jacobi's glossary (no §14 entry), but it is hedged and the uncertainty is stated; left.
- 15 · l · "-flower-like" with no piva in t: the comparison is carried by the compound (the note explains); left.
- 34 · l · "to-the-makers-conquer" is awkward but transparent; left.
- 22 · l "bends" with i "drew up": l is the root sense, i follows Jacobi's ākuñcayati and the note; left.
- 3 · n · "Jain commentators reinterpret the hundred" (sata-kkatū): general and hedged; left.
- conventions.md house rendering: left for the orchestrator to fix (stated decision).

Totals (pass 2): 1 major, 42 minor (4 units + 38 gloss), 15 style (3 units + 12 gloss): 58 changes.

## After pass 2 (main session)
- jah’ eyaṃ (§13) · gloss · minor · hooks.py's tokenizer treated the elision ’ in jah’ eyaṃ as closing the open ‘quotation’, so the block split jah’ | eyaṃ while the unit joined them and the build refused. Tool fixed (a ’ before a vowel stays an elision even inside a quotation; 001/002 tokens unchanged, checked); packet re-run (228 novel forms); gloss key jah → jah’ eyaṃ (jahā + eya), stray eyaṃ entry removed.
