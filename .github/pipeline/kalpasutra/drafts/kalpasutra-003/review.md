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
