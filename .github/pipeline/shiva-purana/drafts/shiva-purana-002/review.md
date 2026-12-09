# Review, pass 1: shiva-purana-002 (Rudra Saṃhitā, Kumāra Khaṇḍa 14, गणविवादवर्णनं)

Checked all 89 units against the packet text: every word Sanskrit → l, l ↔ i, the English of i, every grammatical label in every note, the cross-references (internal and to the pilot, by the pilot's `ln` numbers), quotation marks across multi-verse speeches, and the line counts. No published translation was opened. Edits were made by script (`t` untouched, l/i line counts equal to t, JSON ensure_ascii=False, indent=1, no trailing newline as before). gloss.json was not touched.

Totals: **22 changes: 3 major, 13 minor, 6 style.** Units are cited by verse (v.) number; speaker units are unchanged.

## Changes

| Unit | Field | Severity | What was wrong | What was done |
|---|---|---|---|---|
| v. 8 | n | major | The note offered `na hanyāmo 'nyathā` as the intended form. That form does not exist: the optative 1st plural of han is hanyāma, with no visarga. | Now reads: na hanmo 'nyathā (present, hanmaḥ) or na hanyāmānyathā (optative, hanyāma + anyathā). |
| v. 48 | i, n | major | i said "slapped his shins and thighs", and n called it "the wrestler's slap that dares an opponent on" as a fact. saṃspṛśan only means "touching". The slap was invented. | i: "and, with a hand to shin and thigh, / spoke to all the gaṇas…". n: the verb says only "touching"; a fighter's thigh-slap may be meant, but the text does not say so. |
| v. 63 | n | major | "brahman (masculine) is 'O brahmin', not Brahmā's own name" is false. The masculine brahman *is* the god's name (nom. brahmā, voc. brahman), and it also means "a man of sacred knowledge, a brahmin". | n now says the word means both, and that here, with Brahmā as speaker, it is "O brahmin". |
| v. 13 | i | minor | The quotation opened in v. 12 (Śiva's speech, vv. 12–13) was never closed. | Added ” after "what he did?". |
| v. 17 | i | minor | The quotation opened in v. 15 (the gaṇas' speech, vv. 15–17) was never closed. | Added ” after "you will fall." |
| v. 16 | n | minor | siṃhāsana-gṛhītaḥ was labelled "a past participle at the end of a compound with active sense". The real explanation is a bahuvrīhi with its members reversed (= gṛhīta-siṃhāsana), the āhitāgni / agnyāhita type. | Relabelled to say this. |
| v. 25 | n | minor | bhartsitaḥ kiṃ punar vadet: the note gave its reading (the boy as subject) as the only one. A general reading aimed at the gaṇas, just rebuked by the boy, is as good and fits mad-agre noditum yogyāḥ. | The draft's reading is kept as the likelier one, because it leads into v. 26's order. The alternative is added. |
| v. 33 | l | minor | sthitaḥ was rendered "stood" (past). In context it is a present state, and i has "stands". | l: "[is] stationed". |
| v. 34 | n | minor | Wrong cross-reference: "haṭhāt (… last chapter, v. 32)". In the pilot haṭhāt is v. 26 (ln 26). v. 32 is mātur ājñāṃ vinā. | Changed to v. 26. |
| v. 36 | n | minor | The yāyāntu note gave "a slip of the print or a loose form for the metre" as equal options, with no evidence for either. | Added the evidence: with yāntu the pāda has seven syllables. So the form is probably made for the metre. |
| v. 38 | n | minor | "tasmād devi, tasmāt devi" did not say that the print has a single d (तस्मादेवि, not तस्माद्देवि), and a reader would have trouble with that. | Added a note on the single d as a common print and manuscript simplification. |
| v. 39 | l, i, n | minor | The l "what will-he-do? Pride?" breaks ahaṃkāram away from the verb that governs it. The simplest construal is ahaṃkāraṃ kṛ, "to make a show of pride", with kim meaning "why". | l: "why will-he-make pride?". i: "Why should he stand on his pride? He will come round." n: this construal first, with "what will his pride achieve?" as the alternative. The line is still marked uncertain. |
| v. 46 | l, i, n | minor | i ended "there need be no feud — or else, there surely will". This supplies an opposite verb from nothing and reads as contradictory. atha vā is commonly corrective, "or rather". | l: "or-rather surely". i: "there need be no feud — that much is sure." n: explains the corrective atha vā and keeps the "or else" reading as an alternative. Still marked tentative. |
| v. 51 | l, i, n | minor | The flagged doubt about śivājñā. The draft read Śiva's command in v. 51 and Śivā's in v. 52. But v. 52 repeats the phrase word for word, with the contrast "but now, by me". That makes one duty passing from "you, when …" to "me, now". Gaṇeśa cannot mean that he himself is carrying out Śiva's order. | v. 51 is now Śivā's command in l and i ("then it will be for you to carry out Śivā's command"). n sets out both sandhi readings and the argument from the parallel, and says Śiva's is possible but breaks the parallel. |
| v. 52 | n | minor | It followed from the v. 51 change. | Rewritten: the same duty, "theirs when, his now". It keeps the draft's good point that the two commands sandhi spells alike are the whole quarrel, now anchored on śivājñā-kāriṇām (v. 29, Śiva's men). |
| v. 58 | l, i, n | minor | garhitā me gaṇā dhruvam was taken only as garhitā (fem., with khyātiḥ) plus a vocative "my gaṇas". The more natural parse is garhitāḥ me gaṇāḥ, "my gaṇas would surely be blamed". It needs no vocative, and it gives dhruvam a verb. | l and i follow the nominative-plural reading ("and my gaṇas would surely be held in contempt"). n gives both. |
| v. 11 | i | style | "rounded on his gaṇas and spoke to his own" says the same thing twice, clumsily (gaṇān … nijān are one phrase). | "rebuked his own gaṇas and spoke, in the way of the world." |
| v. 22 | n | style | The elliptical anyathā kiṃ bravīti had only one paraphrase. | Added "(or: 'otherwise, would he be saying anything at all?')". |
| v. 35 | l | style | eva in anenaiva was not rendered. | "by-this-very-one". |
| v. 47 | n | style | "the line's first letter" was ambiguous: bhūri begins a *printed* line, not the verse line. | Reworded. |
| v. 57 | n | style | "asmadīyāḥ, Śiva's plural of majesty" was stated as fact. The word can as well be the household's "ours" (his and Gaurī's), which suits the argument "he is Gaurī's gaṇa". | Both readings given. |
| v. 63 | n | style | The flagged line "The fight itself is still to come." It is correct: ch. 15's colophon in source/established/shiva-purana-003.json is गणेशयुद्धवर्णनं. But it was vague. | "The fight itself is the next chapter's subject." |

## The drafter's flagged doubts, resolved

- **v. 5 gata-smayāḥ.** The note and i are kept. smaya is "wonder" and "pride" (MW, Apte). "No longer astonished / unperturbed" is the better fit after the laughter and before the angry reply. The note already hedges.
- **v. 16 proverb.** The rendering and the hedged pun on śivam are kept. The compound label is corrected (above).
- **v. 22.** The reading is kept as tentative. An alternative paraphrase is added.
- **v. 25.** An alternative subject is added (above).
- **v. 36 yāyāntu.** Resolved as a metrical filler (above).
- **v. 39.** The construal is improved (above). It is still uncertain.
- **v. 40.** The note and rendering are kept: the half-verse layout is explained, and satī as name or as participle is properly hedged.
- **v. 46.** The rendering is revised (above). Still tentative.
- **śivāntikam, vv. 31 and 54.** Confirmed: v. 31 is Śivā (v. 32 girijāgrataḥ), and v. 54 is Śiva (v. 55 śivaṃ stutvā).
- **śivājñā, vv. 51–52.** Revised to Śivā's in both (above).
- **v. 48 thigh-slap.** The invention is removed (above).
- **v. 63 "still to come".** True. Reworded (above).

## Findings refused

- **i says "gaṇas" where the pilot's i says "troops" or "attendants".** Kept. In this chapter gaṇa is the term the whole quarrel turns on. It names Śiva's host, Gaṇeśa himself (v. 54 gaṇena, "by the gaṇa"; v. 57 "Gaurī's gaṇa"), and the colophon's title. "Troop" cannot name a single person, and v. 1's note introduces the word. l keeps the pilot's "troops", so the word-by-word layer stays consistent.
- **v. 42, the subject of sthito naiva.** The draft takes it as Śiva ("he would not wait even a moment"). Gaṇeśa (he did not hold back a moment) is conceivable, but the haṭhāt-kāra that follows is Śiva's attempt to enter. Kept.
- **v. 18, tāḍayām āsa "of the causative tāḍaya".** taḍ is strictly a class-10 root, but the pilot (v. 37) uses the same label. Kept for consistency.
- **v. 23, krośa "roughly two miles".** This is within the range of the usual reckoning (¼ yojana), and "roughly" hedges it. Kept.
- **v. 47, tasyāḥ "of her (the friend)".** One could read tasyāḥ mātuḥ as one phrase ("of her, his mother"). The draft's split (the friend's words, the mother's message) fits caiva and v. 44. Kept.
- **Pilot harmonisation (सर्वें in 001 vv. 13 and 16 against सर्वे here).** Raised in the establish log. Out of scope for this review (no other files). Left for the main session.

## Still uncertain after review
v. 8 (misprint; intended form conjectural), v. 11 lokagatir, v. 22, v. 25, v. 39 line 2, v. 46 line 2, and the śivājñā referent in v. 51 (argued, not certain).


## Pass 2

Checked all 398 gloss.json entries and all 8 `__broaden__` entries against the text as used. For each entry I checked the reading (IAST, sandhi undone, compound members hyphenated), the lemma (dictionary stem; verbs by root with prefixes), and every label against its ending, against the notes and l as revised by pass 1, and against the pilot's gloss style. I also checked all 71 known-forms entries against their uses here, to find any that still need broadening. I re-read units.json once more: every l/i/n, and every internal "v. N" cross-reference, mapped from unit index to śloka number (all correct). Edits were made by script (`t` untouched; l/i line counts equal to t; ensure_ascii=False, indent=1).

Totals: **31 changes (rows below): 5 major, 17 minor, 9 style.** A row may cover several entries of one kind. In all, 62 gloss entries were changed, 2 broadenings added and 6 rewritten, and 1 unit (v. 25 n) changed.

### Changes

| File · key / unit | Severity | What was wrong | What was done |
|---|---|---|---|
| gloss · हन्यामीन्यथा | major | Labelled "pres. 1st pl.", "misprint for hanyāmaḥ / hanmaḥ". hanyāmaḥ is no form (the error pass 1 fixed in v. 8 n). The glossary would teach it. | reading `hanmaḥ anyathā (printed hanyāmīnyathā)`. The gloss now gives hanmaḥ (pres.) or hanyāma (opt.) as the intended form, and says the print's form is garbled. Matches v. 8 n. |
| gloss · शिवांतिकम् (v. 31) | major | Read śiva-antikam, "to Śiva's side". v. 31 n, l and i (pass 1 confirmed) say Śivā's side. | reading `śivā-antikam`, lemma Śivā. It notes that the same spelling serves śiva-antikam. ययुश्शिवांतिकं (v. 54, Śiva) was already right. |
| gloss · शिवाज्ञापरिपालनम् (vv. 51–52) | major | Read śiva-ājñā, "Śiva's command". Pass 1 made both verses Śivā's command in l, i and n. | reading `śivā-ājñā-paripālanam`, lemma Śivā, with the alternative śiva-ājñā noted. शिवाज्ञया (v. 1) and शिवाज्ञाकारिणां (v. 29) stay Śiva's, as the notes have them. |
| gloss · गर्हिता (v. 58) | major | Glossed only as nom. sg. f. agreeing with khyāti. Pass 1 changed l/i to garhitāḥ me gaṇāḥ (nom. pl. m.), so the gloss contradicted l. | reading `garhitāḥ`, nom. pl. m. (-āḥ lost before a voiced sound). The fem. sg. is kept as an alternative, as in n. |
| gloss · तद्यायान्तु (v. 36) | major | The reading was silently normalised to `tad yāntu` and the form called "apparently a misprint". v. 36 n (pass 1) argues it is a metrical lengthening, because yāntu leaves the pāda short. | reading `tat yāyāntu` (as printed). The gloss gives the imper. 3rd pl. for yāntu, lengthened for the metre, as in n. |
| gloss · सिंहासनगृहीतश्च (v. 16) | minor | 'throne-seized': the bare participle sense. v. 16 n (pass 1) explains it as a reversed bahuvrīhi. | "'having seized a throne', a bahuvrīhi with its members reversed, = gṛhīta-siṃhāsana". |
| gloss · तत्स्वगणोदितम् (v. 56) | minor | Lemma `ud-vad`, an invented prefixed verb. udita is the samprasāraṇa past participle of vad (n says so). | Lemma `vad`. |
| gloss · नोदितुं (v. 25) | minor | "infinitive uditum" was given as a regular form of vad. The infinitive is vaditum, and uditum is irregular at best. noditum is also the regular infinitive of nud, 'to drive off'. | Gloss: irregular, made on the weak stem ud- of udita; the nud alternative given. |
| units · v. 25 (unit 37) n | minor | Same: "noditum is na uditum … infinitive of vad" was stated as fact. | n: taken as na uditum, an irregular infinitive (regular vaditum), or the infinitive of nud, 'not fit to drive (him) off in my presence'. l and i keep the draft's reading. |
| gloss · करिष्यत्यसद्बुद्धिः (v. 12) | minor | buddhi labelled "nom. sg. f.". asad-buddhiḥ is a bahuvrīhi for the boy (masc.); the reading kept the sandhi form asad-. | reading `asat-buddhiḥ` (pilot style: asat-buddhe). asat (-t + b- → -d b-); buddhi: 'the ill-witted one', nom. sg. m., bahuvrīhi. |
| gloss · निजाँल्लोकगतिर्मुने (v. 11) | minor | gati had no case label. The n says gatir does not construe. | "nom. sg. f. as printed gatir, which does not construe; perhaps for acc. gatim". |
| gloss · परन्तु (v. 36) | minor | Glossed as one word, parantu 'but, however'. The text is ataḥ paraṃ tu, and l and n read ataḥ param … tu. | reading `param tu`: para (adverbial acc., ataḥ param 'from now on'; -m + t- → -n t-) + tu. |
| gloss · जंघोरु (v. 48) | minor | reading `jaṅgha-ūru` with "a + ū → o". The stem is jaṅghā (n: jaṅghā + ūru). | reading `jaṅghā-ūru`, ā + ū → o. Lemma jaṅghā. |
| gloss · तस्मादेवि (v. 38) | minor | "-t + d- → -d d-" did not say that the print has one d, which n points out. | "printed with one d: tasmādevi for tasmāddevi". |
| gloss · स्वतस्त्वं | minor | reading `svatas tvam`: sandhi not undone. | `svataḥ tvam`. |
| gloss · ब्रवीत्यरिवदुच्छ्रितः | minor | reading `ari-vad`: sandhi not undone. | `ari-vat`. |
| gloss · तद्वचः, तद्वृत्तांतमथाब्रुवन्, तद्यदभून्मुने, तदद्भुतम्, यत्तद्भवत्विति | minor | Readings kept the sandhi forms tad / yad before voiced sounds. Pilot readings use pausal forms (tat-līlayā). | tat / yat in the reading. Sandhi notes added to the tad/yad morphs where missing. |
| gloss · __broaden__ गणास्सर्वे (new) | minor | The known entry is nom. pl. only. In v. 57 (śrūyatāṃ ca gaṇās sarve) it is vocative, as l and i have it. Not broadened. | Added: "also voc. pl. m., with gaṇāḥ also voc.: 'all you gaṇas'". |
| gloss · __broaden__ तस्य (new) | minor | The known entry is "him, his (gen. sg. m.)". In v. 61, tasya … phalam is "the fruit of it" (l: "of-it"). | Added: "also gen. sg. n.: 'of it'". |
| gloss · __broaden__ किं | minor | The added sense quoted a line of this chapter (kiṃ paribhāṣase), so it was pinned to a line, against the glosser rule. | "why? (also an interrogative particle: 'is it that…?, should…?')". |
| gloss · __broaden__ गणाः, सखी, सति, लज्जिता | minor | Each was pinned to this chapter's persons ("(Pārvatī's companion), where one friend acts", "(address to Pārvatī)", "(the gaṇas)") or worded against the old entry ("not only vocative"). | Made general: 'the gaṇas' (nom. pl. m.); 'the friend' (nom. sg. f.); 'O Satī', 'O good woman'; nom. pl. m. lajjitāḥ. |
| gloss · __broaden__ ततो | minor | The sandhi in the use here (tato dūre) was not given, and a line was quoted. | "also 'from there, thence' (-aḥ + d- → -o d-)". |
| gloss · शिवेच्छावशतस्सती | style | The sandhi remark was garbled ("i + i → ī... a + i → e"). | "a + i → e: śiva-icchā → śivecchā". |
| gloss · गतस्मयाः, क्लीबमता, कृतश्चैवात्र, बद्धकक्षस्तथोष्णीषं, नतस्कंधाश्शिवं, निश्चितम् | style | Participles were lemmatised as stems (gata, mata, kṛta, baddha, nata, niścita), against the file's and the pilot's rule (verbs by root). | Lemmas gam, man, kṛ, bandh, nam, nis-ci; the participle is named in the gloss. |
| gloss · श्रुत्वाद्भुतलीलो | style | Lemma līlā, while the same bahuvrīhi in चाद्भुतलीलेन (and the pilot's bahu-līlaḥ) has līla. | Both are `līla`, "bahuvrīhi final". |
| gloss · प्रत्यूचुः, न्यवेदयन्सर्वे | style | Readings `prati-ūcuḥ`, `ni-avedayan`. The pilot writes the preverb as a separate word (prati uvāca). | `prati ūcuḥ`, `ni avedayan sarve`. |
| gloss · पुनः | style | "(printed punaḥ with visarga)" says nothing. | "(-r becomes visarga at a pause)". |
| gloss · द्वारपानब्रवीदिदम्, द्वारपालं, द्वारपाला, तमूचुर्द्वारपालकम्, द्वारप, द्वारपालाश्च, द्वारपोहं | style | Hyphenated compound with a single morph entry. The packet asks for one morph entry per compound member, and the pilot (द्वारपालो) splits dvāra / pāla. | Split into dvāra + pa / pāla / pālaka; the case labels are unchanged. |
| gloss · वाग्वादः, वाग्वादे, वाग्वादस्तं | style | reading `vāg-` (sandhi form). Two of them had a single morph for the compound. | reading `vāk-vāda…`; morphs vāc (first member; -k + v- → -g v-) + vāda. |
| gloss · गणेश्वरान्, गणेश्वरः, महावीरान्निर्भयस्तान्गणेश्वरः, महेशेन, मुनीश्वर, महेश्वरि | style | Compounds were left unhyphenated, as one morph. The pilot and known-forms split महेश्वरः as mahā-īśvaraḥ. | gaṇa-īśvara, mahā-īśa, muni-īśvara, mahā-īśvarī, each as two morphs with the sandhi noted. |
| gloss · second- and first-person singular pronouns (15 entries: त्वां, त्वामपीह, स्वतस्त्वं, कस्त्वं, नानुभूतस्त्वयात्रैव, इतस्त्वं, तेऽवसरं, तव, त्वया, मर्कटवत्तेऽद्य, मदग्रे, अहं, द्वारपोहं, स्थितास्तत्राऽहं, मद्वीराः) | style | The lemmas were a mix of yuṣmad, tvad, asmad and mad. The known forms (त्वं, मे, मया) and the pilot use tvad/yuṣmad and mad/asmad. | Singular lemmas set to `tvad/yuṣmad` and `mad/asmad`. The plurals (yūyam, vaḥ, vayam, asmān, asmābhiḥ) keep yuṣmad / asmad. |


### Checked and left as they are
- **ताडयामास, ताड्यतां (lemma tāḍ), परिभर्त्स्य / निर्भर्त्स्य … (lemma -bhartsay):** taḍ is the dictionary root, but the pilot uses tāḍ and bhartsay for the same forms. Kept for consistency with the published glossary (pass 1 refused the matching note change on the same ground).
- **शिवाज्ञया (v. 1), शिवाज्ञाकारिणां (v. 29), ययुश्शिवांतिकं (v. 54):** Śiva's, as the notes have it. Correct.
- **गतस्मयाः, smaya 'wonder, astonishment (also pride)':** agrees with v. 5 n and i.
- **बलात्ते (te 'they'):** agrees with l ("they let-enter not"). The enclitic 'your' is possible, but l and i do not use it.
- **ब्रह्मन् "O brahmin; addressing Nārada":** agrees with v. 63 n as revised by pass 1.
- **कार्यो, गाणय-, हन्यामी-:** flagged as misprints in the gloss, as in n.
- **known-forms चतुर्थे "loc. sg. n." with khaṇḍe:** khaṇḍa is m./n. (MW). Not wrong. Left.
- **The other 71 known forms:** each covers its uses here, apart from the two added broadenings.

### Findings refused
- **Rewrite v. 25 l/i to the nud reading.** Refused. Both readings are possible; the draft's is kept and the alternative goes in n and the gloss.
- **Pilot harmonisation (सर्वें in 001).** Still out of scope (another part's files). Left for the main session, as pass 1 did.
