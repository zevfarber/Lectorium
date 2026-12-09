# Review, pass 1: shiva-purana-003 (Rudra Saṃhitā, Kumāra Khaṇḍa 15, गणेशयुद्धवर्णनं)

I checked all 83 units against the packet text: Sanskrit → l word by word, l ↔ i, the English of i, every grammatical label in every note, and the internal cross-references (unit index mapped to śloka number). I checked the references to ch. 13 and ch. 14 against the published shiva-purana-001.json and -002.json. Quotation marks in i balance across the multi-verse speeches, and l/i line counts equal t's. I opened no published translation. To confirm the closing remark in v. 72, I looked up the colophon of ch. 16 in the OCR finding aid: it reads गणेशयुद्धगणेशशिरश्छेदनवर्णनं, with Śiva taking up his trident.

The edits were made by script (`t` untouched; ensure_ascii=False, indent=1, no trailing newline, as before). gloss.json does not exist yet and was not touched.

Totals: **21 changes (table rows): 0 major, 16 minor, 5 style**, which come to 29 edited fields. Units are cited by verse (v.) number.

## Changes

| Unit | Field | Severity | What was wrong | What was done |
|---|---|---|---|---|
| v. 2 | n | minor | "Brahmā now calls the boy Gaṇeśa outright" is false. Ch. 14 already calls him Gaṇeśa (002, the gaṇeśa uvāca speaker lines; dvārapālaṃ gaṇeśaṃ, ch. 14 v. 10). | Cut. The note now reads "gaṇeśo 'pi, 'Gaṇeśa for his part'". |
| v. 6 | i, n | minor | i: "it is on you that the shame of Girijā and Śiva rests here". This put Girijā's shame on the gaṇas, against the draft's own v. 7 point that the boy carries Girijā's honour. | i: "Even so, the shame here is yours, and Girijā's and Śiva's." n: two owners of the one shame. A defeat by a boy shames the gaṇas, and the contest is between the parents (v. 5). Still marked uncertain. |
| v. 7 | l, i, n | minor | l and n gave mama eva as "mine alone", and i said "On me alone, and on you", which contradicts itself. eva stresses; it does not exclude "yours" in the same breath. | l "mine-indeed". i: "The shame here is mine and yours alike, Girijā's and Śiva's." n: the two pairs may match in order (mama … bhavatām / girijā … śiva): my shame is Girijā's, yours Śiva's. Still marked a guess. |
| v. 9 | i | minor | kriyate kīdṛśaṃ yuddham is a question. i turned it into a concessive ("Whatever sort of war it turns out to be"). | "What sort of war will it be? What must be, let it be:" |
| v. 14 | n | minor | "the narrator gives him the name he is winning in this fight". He is already gaṇādhipa in ch. 13 (001 v. 39, l "the-troop-lord") and Gaṇeśa in v. 2. | "a name he already bears (gaṇādhipa in ch. 13; Gaṇeśa, v. 2), here set beside the gaṇas he is beating." |
| v. 8 | n | minor | gaṇeśvarāḥ, "the title the boy is about to earn for himself". Same error as v. 14: the narrator has used such titles for him since ch. 13. | "the narrator gives the boy himself the like titles (gaṇādhipa in ch. 13, gaṇapati in v. 14)." |
| v. 31 | i, n | minor | i "tore my beard and scattered it" and n "he plucks at the beard". The tearing and plucking were invented. śmaśrūṇy avākirat says only "scattered the beard-hairs". | i: "and scattered the hairs of my beard." n: plucked out, it seems, though the text says only "scattered". |
| v. 38 | n | minor | Kārttikeya was called "Śiva's elder son". Seniority is not at issue in this text, and the note did not hedge it. | "Śiva's son". |
| v. 42 | l, i, n | minor | ब्रह्मांडक्षयमेति was parsed as brahmāṇḍa (nominative subject) + kṣayam eti. As printed it is one word with no case ending on brahmāṇḍa (a neuter subject would show brahmāṇḍam). So it is the compound brahmāṇḍa-kṣayam, the goal of eti, with the subject unexpressed. | l: "to-the-Brahmā-egg's-destruction [it] goes indeed". i: "and yet it is coming to the destruction of the world-egg". n explains the compound and why the nominative reading would need an ending. |
| v. 53 | n | minor | Wrong cross-reference: devagaṇāḥ as "gods and gaṇas, since both fled together (v. 52)". In v. 52 they gather; they flee in v. 58. | "since both were routed and gathered together (vv. 51–52)". |
| v. 59 | n | minor | One of the drafter's flagged speculations: "the boy's elder brother, though neither knows it." The text says nothing of kinship or of what either knows. | Cut. The note keeps "ṣaṇmukhaḥ, Kārttikeya (v. 38)". |
| v. 60 | n | minor | saṃkṣiptāni was given as "thrown" without a hedge. saṃ-kṣip is first "throw together, heap up; compress, draw in". "Hurl" is a stretch made to fit the agent amarair gaṇaiḥ. | Kept as the reading. The note now says it is taken so, gives "draw in" (the Śaktis' swallowing, v. 48) as the alternative, and marks the line not certain. |
| v. 62 | l | minor | (a) gaṇa-varaḥ was "this troop-chief" in l, but n and i have "best of gaṇas" / "champion among gaṇas". (b) l opened a single quote ('Who …) that never closes (the speech runs to v. 64). 002's l carries whole speeches without quotes. | "Who [is] this best-of-troops, O-lord?", with the stray quote removed. |
| v. 72 | n | minor | (a) The drafter's flagged speculation: "Perhaps the epithet hints that death at Śiva's hand is no loss, but that is a guess." Nothing in the text supports it. (b) "It is Nārada who first calls for the boy's death" is false: the gods went hantu-kāmāḥ, "eager to kill him", by Śiva's order (v. 39). | (a) Cut. (b) "Nārada asks outright for the boy's death (the gods were sent 'eager to kill him', v. 39)." |
| v. 4 | n | minor | "The epic language uses the middle freely" is too sweeping, and the genitive-plural participle reading of paśyatām was not mentioned. | "paś- is otherwise active, but the epic language often puts middle endings on active verbs." The participle reading is added ("as they look on", but then line 1 has no verb). |
| v. 57 | n | minor | The draft's construal was kept, but the note gave no way out of the difficulty it named. | A conjecture is added and marked as one: saṃbhramam, "turmoil", for saṃbhavam would give "they caused the turmoil of battle". The print is not changed. |
| v. 68 | l, i, n | style | nānā-līlā-viśāradaḥ was "in-many-plays-skilled" / "skilled in play of every kind". The published parts render this exact epithet "in-many-sports-skilled" (001 v. 38 l) and "master of many sports" (002 v. 87 i). The note's "Nārada names the battle for what it is: play" leaned on a stock epithet. | l and i now match 001/002. n points to the next verse, where Nārada does call the battle mahā-līlā. |
| v. 44 | i | style | vibodhanā was "who misses nothing" in i, which reads omniscience into "wakeful" (l "the-wakeful"). | "the ever-wakeful Mother of the World". The hedged note is kept. |
| v. 61 | i | style | "for all the gods had fled" made the repeated half-line into a reason, which the text does not do. | Juxtaposed: "Those who were left all came to Śiva's side; / all the gods had fled, and every one of the gaṇas." |
| v. 5 | n | style | bhavadbhiḥ, "sharp in his mouth", stated the tone as fact. | "in his mouth it may be ironic." |
| v. 17 | n | style | "Śarva, 'the archer'" was given as certain. The etymology from śaru, "arrow", is itself uncertain. | "perhaps 'the archer' (from śaru, 'arrow')". |

## The drafter's flagged doubts, resolved

- **vv. 6–7.** Revised as above, using the matching order of the two pairs. Still uncertain, and marked so in both notes.
- **v. 57 cakruḥ saṃgrāma-saṃbhavam.** The draft's construal ("made what comes of battle") and its "may be corrupt" are kept. A labelled conjecture (saṃbhramam) is added.
- **v. 2.** The construal is kept: vidhāya goes with Gaṇeśa (the absolutive shares the main verb's subject), and the note keeps the alternative with sthitān. The false "now calls him Gaṇeśa outright" is cut. "Squared up for battle" for yuddhāṭopaṃ vidhāya is fair English for "making a show of war".
- **v. 4 paśyatām.** The middle third singular imperative ("let her see") is kept as the best reading, given paśyatu in the parallel line. The labels are correct (middle 3rd sg. impv. = active 3rd du. impv. = gen. pl. pres. participle, all paśyatām). The hedge on the middle is reworded and the participle option added.
- **v. 29 ब्रह्मन्नयः.** Correct as drafted: brahman + nayaḥ or brahman + ayaḥ (n doubled after a short vowel before a vowel) are spelled the same. Left as it is.
- **v. 30 ayām.** Correct: the imperfect 1st sg. of yā (class 2: ayām, ayāḥ, ayāt). Left as it is.
- **v. 44 vibodhanā.** The hedged note is kept; i is brought back to "ever-wakeful" (above). No emendation is proposed.
- **v. 48 cikṣipe.** Correct: the perfect middle 3rd sg. of kṣip, used with passive force with tābhyām ("by the two"), and singular for the plural tāni. The note says so. Left as it is.
- **v. 60.** Hedged (above).
- **v. 67 abravīt … tvam.** The note is correct: a third-person verb with tvam, a Purāṇic looseness. The speaker line नारद उवाच confirms that Nārada is the speaker. Left as it is.
- **देवगणा उचुः.** Kept as printed, with l "The gods and gaṇas said." The dvandva reading fits vv. 51–52 (both are routed, both gather). "The hosts of gods" is noted as the alternative. The note's cross-reference is fixed (above).
- **Speculations in vv. 59 and 72.** Both cut (above).

## Findings refused

- **v. 20 n, "pralayaṃ-karaḥ keeps an accusative ending inside the compound".** Pāṇini treats the m as an augment (mum). But Whitney describes such compounds (bhayaṃ-kara, ariṃ-dama) as having a prior member in the form of an accusative, and the note's wording matches that. Kept.
- **v. 50 i, "vast as an ocean" for dustaram ("hard to cross").** Kept. The note explains that the epithet belongs to the ocean and prepares the simile, so i carries the simile's point.
- **v. 66 n, "the gods take heart and rejoice as if the day were won".** This is an interpretation of samutsavaṃ mahat kṛtvā, but a modest one that the text supports (Śiva is now in the field). Kept.
- **v. 72 n, "The next chapter takes up the fight with Śiva himself in the field."** Checked: ch. 16's colophon (OCR) is गणेशयुद्धगणेशशिरश्छेदनवर्णनं, and Śiva takes up his trident (ch. 16 v. 17). Kept.
- **v. 13 tābhyām as an ablative.** It could be instrumental, but "wrenched free from the two" is the natural construal with utkṣiptau. Kept.
- **"gaṇas" in i where l has "troops".** This follows the 002 decision (see its review). Kept.

## Still uncertain after review
vv. 6–7 (the construal of the two lajjā lines), v. 44 vibodhanā, v. 57 saṃgrāma-saṃbhavam, v. 60 saṃkṣiptāni, and v. 2 (who makes the yuddhāṭopa). All are hedged in their notes.

## Pass 2

I checked all 420 gloss.json entries and the 6 `__broaden__` entries against the text as used. For each entry I checked the reading (IAST, sandhi undone, compound members hyphenated, tat/yat), the lemma (real stem; verbs by root with prefixes; participles by root; tvad/yuṣmad, mad/asmad), and every case, number, gender, tense, mood and participle label against its ending. I also checked each entry against l and n as revised by pass 1 and against the 002 pass-2 style decisions. I checked the 107 known forms against their uses here, to find any that still need broadening, and re-read units.json once (l/i/n and every internal "v. N" reference, unit index mapped to śloka). Edits were made by script (ensure_ascii=False, indent=1). units.json was not changed.

Totals: **24 changes (rows below): 0 major, 14 minor, 10 style.** In all, 25 gloss entries were changed, 4 broadenings added and 2 rewritten, and 1 line of this file's pass-1 table was repaired.

### Changes

| File · key / unit | Severity | What was wrong | What was done |
|---|---|---|---|
| gloss · शिवाज्ञापरिपालकः (v. 3b) | minor | The reading was śiva-ājñā ('Śiva's command'), with Śivā only as an alternative. v. 3 l and n give the boy Śivā's command, against the gaṇas' Śiva's in line 1. | reading `śivā-ājñā-paripālakaḥ`, lemma Śivā, with śiva-ājñā given as the other reading of the spelling. The gaṇas' entry (…पालकाः) stays śiva-. |
| gloss · कीदृशं (v. 9), ईदृशं (v. 56) | minor | Both were labelled "acc. sg. n.", but both agree with yuddham as the subject of a passive (kriyate; na dṛṣṭam). | "nom./acc. sg. n." |
| gloss · दिशो, दश (vv. 18, 53) | minor | Labelled "acc. pl." only. In v. 53, na jñāyante diśo daśa, they are the subject of a passive verb, so nominative. | "acc. pl. f., or nom. pl. f. as subject"; daśa "nom./acc. pl." |
| gloss · आयुधानि, सर्वाणि, मोचितानि (v. 48) | minor | Labelled "nom. pl. n.". They are the object of gṛhītvā (l "having-seized"), and tāni beside them is glossed acc. | "nom./acc. pl. n." |
| gloss · समायान्तं (v. 31) | minor | "present participle samāyānt": an invented stem. The participle of yā is yāt, with the strong stem yānt-. | "present participle samāyāt, strong stem samāyānt-". |
| gloss · ब्रह्मणोऽप्यायुर्ब्रह्मांडक्षयमेति (v. 42) | minor | kṣaya: "with the accusative -m inside the compound". This is false: -am is the ending of the whole compound brahmāṇḍa-kṣayam (v. 42 n). | "acc. sg. m., the ending of the whole compound brahmāṇḍa-kṣayam, the goal of eti". |
| gloss · भ्रामयत्येष (v. 53) | minor | etad: "-aḥ lost before e-". The next word is savyāpasavyam: eṣaḥ, like saḥ, drops its visarga before any consonant. | Sandhi corrected. |
| gloss · द्यौर्ग्रहर्क्षगणैर्घूर्ण्णा (v. 58) | minor | ghūrṇa was called "past participle" under a root ghūrṇ. ghūrṇa is an adjective, 'whirling', and the participle would be ghūrṇita. The n does not claim a participle. | lemma `ghūrṇa`: "whirling, reeling (adjective; nom. sg. f. ghūrṇā; the print doubles the ṇ)". |
| gloss · महत्कृत्वा (v. 66) | minor | mahat was labelled "acc. sg. m.". mahat is the nom./acc. neuter form, and the masculine would be mahāntam; samutsava is masculine. | "nom./acc. sg. n. form, with masc. samutsavam where mahāntam would be expected". |
| gloss · __broaden__ ब्रह्मन् | minor | "(voc. sg. m., Śiva addressing Brahmā)" was pinned to this chapter's speaker, against the glosser rule. | "also 'O Brahmā' (voc. sg. m.)" |
| gloss · __broaden__ परमं | minor | "also acc. sg. n.". In v. 56 (īdṛśaṃ paramaṃ yuddhaṃ na dṛṣṭam) it is nominative. | "also nom./acc. sg. n., 'supreme' with a neuter noun" |
| gloss · __broaden__ पश्यतां (new) | minor | The known entry is the participle (gen. pl.), with a confused "imper. 3rd sg. 'let (them) see'". v. 4 n and l take it as the middle 3rd sg. imperative 'let her see'. Not broadened. | Added: "also imper. 3rd sg. middle, 'let (her) see' (a middle ending on an active verb)". |
| gloss · __broaden__ तं (new) | minor | The known entry is "him (acc. sg. m.)". In raṇaṃ taṃ (v. 56) and taṃ gaṇam (v. 39) it is the adjective 'that'. | Added: "also 'that' (acc. sg. m., with a noun)". |
| gloss · __broaden__ चरितं (new) | minor | The known entry is acc. sg. n. In v. 49 (kṛtaṃ … caritaṃ paramādbhutam) it is the subject, nominative. | Added: "also nom. sg. n." |
| gloss · भिन्नाँस्तदा (v. 25) | style | Sandhi was given as "-n + t- → -ām̐s t-", which is garbled. | "-ān + t- → -ām̐s t-". |
| gloss · न्यवेदयत् (v. 25) | style | reading `nyavedayat`. 002 pass 2 writes the preverb apart (`ni avedayan sarve`). | reading `ni avedayat`; gloss "causative impf. 3rd sg., nyavedayat; i + a → ya". |
| gloss · सर्वैर्ऋषिवरैरयाम् (v. 30) | style | ayām: "a + yām; the print gives the verb as one word with the ending" says nothing. | "impf. 1st sg. ayām: augment a- + yā + ending -m". |
| gloss · शांतिकर्तानुपद्रवः (v. 32) | style | Sandhi "-ā + a- → -ā a-", where the join is a vowel coalescence. | "ā + a → ā". |
| gloss · विज्ञापयांचक्रुस्तद्वृत्तांतमशेषतः, तद्वृत्तांतं, तद्युद्धे, जगदम्बा, तच्चरितं | style | Readings kept the sandhi forms tad-, jagad-, against the 002 decision (pausal tat/yat, vāk-). तच्चरितं was read `tat caritam` with a "first member" morph, and v. 44 n has the compound tac-caritam. | `tat-vṛttāntam`, `tat-yuddhe`, `jagat-ambā`, `tat-caritam`; a sandhi note was added where missing. mad-/tvad- are kept as compound stems, as in 002 (mad-agre, mad-vīrāḥ). |
| gloss · शिवाज्ञाता (v. 39) | style | lemma `ā-jñap`, a causative stem given as a root. | lemma `ā-jñā`; gloss "past participle ājñapta of the causative ājñāpaya". |
| gloss · द्वारस्थितो (v. 14) | style | lemma `dvār`, but the member is dvāra-. 002 uses dvāra for the same member. | lemma `dvāra`. सुद्वारि stays `dvār` (loc. dvāri). |
| gloss · पूरितो (v. 55) | style | lemma `pūr`, plain past participle. pūrita is the past participle of the causative pūraya of pṝ. | lemma `pṝ`, "causative past participle pūrita". |
| gloss · __broaden__ स (new) | style | The known entry gives "-aḥ lost before h-", the environment of its first use. Here it stands before g- (vv. 31, 33). | Added: "saḥ drops its visarga before any consonant". |
| review.md · pass-1 table, v. 17 row | style | The row was truncated and ran into stray text ("perhaps 'the aw. By field there are 29 edits.)"), which left the table broken. | Repaired to the note as it stands in units.json: "perhaps 'the archer' (from śaru, 'arrow')". |

### Checked and left as they are
- **यावत्पादे (v. 13), "acc. dual; the print has the neuter dual -e"**: agrees with v. 13 n. The masculine would be pādau, and the gloss says so in effect.
- **ताभ्यां (vv. 48–49) instr. dual f.; हस्तयोस्ताभ्यामुत्क्षितौ abl. dual**: both agree with their notes.
- **चिक्षिपे "perf. 3rd sg. middle, used with passive force"**: as in v. 48 n (pass 1 confirmed).
- **सर्वैर्ऋषिवरैरयाम्, ब्रह्मन्नयः, कुरुष्वेश, समागमन् (root aorist), लोडयामास, विज्ञापयांचक्रुः**: labels correct.
- **ह्यायातान्गणसत्तमान्, मुनिसत्तम lemma `sat-tama`**: an analysed stem, acceptable. Left.
- **बलवद्बालयुद्धं, भवानीशिव, गिरिजाशिवयोरिह, सरमेशसुरेश्वराः, षण्मुखप्रवरान्**: agree with l and n.
- **भर्त्सितास्ते lemma bhartsay, ā-puth (आपोथयत्), niṣphalī-kṛ**: kept for consistency with the published glossary (as in 002 pass 2).
- **known च॰ "loc. sg. n." with khaṇḍe**: left, as in 002.
- **The other known forms**: each covers its uses here, apart from the broadenings above. These are already covered: तस्य gen. n. (v. 9), गणास्सर्वे, इत्युक्ता (uktvā sense, v. 72), स्वयं, बाल, नारद, शंकर.
- **units.json**: one more full read. I checked every v. N cross-reference (unit index mapped to śloka) and all were right. Every grammatical label in n agrees with the corrected glosses, and l/i line counts equal t's. No change.

### Findings refused
- **Gloss the v. 48 accusatives as acc. only.** Refused. The line is loose (cikṣipe singular, tāni resuming), and the general entry is better as nom./acc.
- **Note mahat/samutsavam in v. 66 n.** Refused. It is a small concord looseness, and the gloss now carries it. The unit note does not need it.

### Coverage
A script found every whitespace token of every t in units.json (705 tokens) as a key in gloss.json, known-forms.json or source/forms.json, with none missing. gloss.json keys equal novel-forms.json exactly (420). Every `__broaden__` key is a known form.
