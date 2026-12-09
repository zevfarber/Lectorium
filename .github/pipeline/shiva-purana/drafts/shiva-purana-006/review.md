# Review, pass 1: shiva-purana-006 (Rudra Saṃhitā, Kumāra Khaṇḍa 18, गणेशगणाधिपपदवीवर्णनं)

Checked all 86 units against the packet text: every word Sanskrit → l, l ↔ i, the English of i, every grammatical label in every note, every internal "v. N" cross-reference (mapped from unit index to śloka number; all correct), the quotation marks across the multi-verse speeches (balanced: vv. 7–12, 21–24, 29–31, 35–60), and the line counts. Consistency was checked against the published shiva-purana-001/002 and drafts/shiva-purana-002/review.md. No published translation was opened. Edits were made by script: `t` untouched, l/i line counts equal to t, ensure_ascii=False, indent=1, no trailing newline (as before). No gloss.json was written.

Sources checked beyond the packet: the scan source/pages/n0477.jpg (v. 1, and ch. 17's close); drafts/shiva-purana-005/units.json (ch. 17: the śaktis, the charged water, Pārvatī's demand that the boy be pūjya and sarvādhyakṣa, all as v. 1, v. 14 and v. 27 n say); the OCR finding aid source/raw/venkatesvara_djvu.txt (the ketaka episode; chs. 19–20).

Totals: **36 changes: 1 major, 18 minor, 17 style.** Units are cited by verse (v.) number. The speaker units are unchanged.

## Changes

| Unit | Field | Severity | What was wrong | What was done |
|---|---|---|---|---|
| colophon | n | major | "The six chapters of Gaṇeśa's story end here" is false. The OCR of the leaves after n0481 shows ch. 19 opening with Nārada asking for more of Gaṇeśa, and chs. 19–20 telling of his marriage (to Prajāpati Viśvarūpa's daughters). Only the app's story group ends here. | "This is the last of the six chapters of the story group 'The Birth of Gaṇeśa'. Gaṇeśa's story itself goes on in chapters 19–20, which tell of his marriage." |
| v. 41 | n | minor | saṃpūjayet was called the "optative of the causative sam-pūj". pūj is a class-10 root: pūjaya- is its ordinary present stem, not a causative. | Relabelled: optative of sam-pūj, with the class-10 point stated. |
| v. 41 | i | minor | "when the first watch of the night has passed": "first" is not in the text (rātreḥ prahare jāte), and l has "a-watch". | "when a watch of the night has passed". |
| v. 45 | l, n | minor | l rendered eva (ekaviṃśatikenaiva) as "or". eva is "just". The "or" is the drafter's construal, not a word of the text. | l: "with-a-twenty-one-set just". n: says that i's "or" is supplied. |
| v. 46 | n | minor | The note said "the ai-stroke has slipped from स्त to थ". The print is स्तवस्तैथा for स्तवैस्तथा: the ai belongs on व and is printed on the second स्त (as the establish log says). थ is not involved. | Corrected. |
| v. 46 | n | minor | "ends with worship of the moon at its rising (v. 35)" stated the rising as fact. bāla-candra "young moon, crescent" was not squared with a dark-fortnight fourth, when the moon is waning, a few days past full. | Moonrise is now "presumably", tied to v. 35's hour. Added that bāla-candra is either loose here or carried over from a bright-fortnight rule. |
| v. 32 | i, n | minor | i made Śaṃkara only the speaker ("So Śaṃkara spoke, and … the rite was performed for him"). The construction is that of v. 6: an absolutive (uktā = uktvā) with its doer in the instrumental because the main verb (kṛtāḥ) is passive. So Śaṃkara also performs the worship and gives the blessings. | i: "When he had spoken so, Śaṃkara at once performed the rite of worship for him many times over, / and pronounced many blessings upon him." n: says so, with a cross-reference to v. 6. |
| v. 62 | i, n | minor | i "by all of them, and by the gaṇas dear to Śambhu" supplied an "and". tais sarvair gaṇaiḥ is one phrase. Since Śiva's own gaṇas come only in v. 63, gaṇa is more likely the general "hosts" (as in v. 68), i.e. the gods and sages of v. 61. | i: "and by all those hosts dear to Śambhu". n: gives the general sense as probable and Śiva's gaṇas as possible. l was already neutral ("by-the-troops") and is kept. |
| v. 10 | l | minor | eva in gandhenaiva was not rendered. | "with-fragrance indeed, auspicious and". |
| v. 7 | i, n | minor | i "You have suffered, now —" followed by v. 8's "but you are blessed" read as a broken sentence. The note gave only one sense of jātaḥ. | i: "You have been through suffering just now;". n: adds the possible sense jātaḥ "born": born only lately, he has suffered now. |
| v. 72 | n | minor | It called dhāmam "the masculine accusative". An accusative in -am cannot show its gender. The point is that it is made as if from an a-stem dhāma instead of the n-stem dhāman. | Relabelled. |
| v. 61 | n | minor | It said ca ṛṣi- stays unjoined "as epic verse often does for the metre". The hiatus of a short a before ṛ is an option the grammar allows (Pāṇini), not only an epic licence. | It now says this, and that verse uses the option for the metre. |
| v. 2 | n | minor | It said vacmi is "rare outside verse". That is unsupported and misleading: what is uncommon is vac's own present system. | "the athematic present of vac itself, uncommon in the classical language, which mostly says brū or vad in the present." |
| v. 52 | n | minor | "Married women and boys are fed and honoured as embodiments of the Goddess and of Gaṇeśa": the text says strī, not "married", and gives no reason. | The reason is now hedged ("probably … stand-ins"), with a cross-reference to v. 54. "Married" is dropped. |
| v. 38 | n | minor | It said worship is done on each fourth for the year as if the text said so. It does not say so here. | Hedged ("presumably … though the text does not say so here"), with a pointer to v. 49. |
| v. 23 | n | minor | "every Hindu rite, of whatever god, opens with a prayer to Gaṇeśa" overclaims. | "Hindu rites, whatever their god, customarily open with a prayer to Gaṇeśa." |
| v. 35 | n | minor | The calendar framing ("The great Gaṇeśa Caturthī festival is now kept …") did not say clearly that the text and modern practice differ. | It now begins "The text does not match the best-known modern practice: Gaṇeśa Caturthī is today usually kept on the fourth of the bright fortnight of Bhādrapada". The Saṅkaṣṭa Caturthī comparison is kept. Both are well-established practice and stated as such. Nothing is claimed about why the text differs. |
| v. 15 | n | minor | It said "ninyuḥ has no expressed object". taṃ devam can serve as the object of both prasādya and ninyuḥ. | "most likely shares its object taṃ devam … with prasādya". The śivāntikam discussion is kept. |
| v. 34 | n | minor | "The boon that follows is a festival": the text calls it a vrata. | "a vow (vrata) kept on the day of his birth". |
| v. 16 | n | style | saṃsādya was given only as "having seated". | Added "like the commoner āsādya it could also mean 'having approached (Giriśa)'". |
| v. 22 | n | style | The prākṛta argument lacked the obvious supporting doctrine. | Added, hedged: Purāṇic teaching commonly makes the three gods the forms of prakṛti's three guṇas. |
| v. 40 | n | style | "(saṃkalpa)" equated the announcement with the saṃkalpa outright. | "much like the saṃkalpa or formal statement of intent that opens a rite". |
| v. 44 | n | style | vyaṅgā: the usual ritual demand for undamaged blades (avyaṅga) was not mentioned. | Added as a possibility, with the plain statement that the print reads vyaṅgā. |
| v. 51 | n | style | The plural agent (priests or household) was stated as fact. | "probably". |
| v. 54 | n | style | "the boy stands for Gaṇeśa" was stated as fact. | "probably stands for". |
| v. 66 | n | style | "closes the last chapter too": the phrase is in ch. 17 v. 58, the next-to-last verse (seen on n0477, line 2). | "is also the phrase near the close of the last chapter (its v. 58)". |
| v. 72 | n | style | āgacchāva is also the imperative 1st dual. The ambiguity was not mentioned, though it was for modetām in v. 67. | Added. |
| v. 1 | i | style | Nārada's question was in “ ”. The pilot leaves frame-speaker speech (Nārada, Brahmā) unquoted. | Quotes removed. |
| v. 3 | n | style | "at the end of the chapter": the installation is in the middle and at the end. | "later in the chapter (vv. 27, 66)". |
| v. 4 | n | style | "after most vowels but a" is imprecise for the ṣ rule. | "after any vowel but a and ā". |
| v. 4 | i | style | "hugged" is below the register. | "embraced". |
| v. 19 | i | style | "Pride of this kind belongs to men." is stiff. | "Forgive my offence: such pride is only human." This is what the hedged note says. |
| v. 31 | i | style | "for putting obstacles to death" is awkward English. | "the foremost in slaying obstacles". |
| v. 33 | l | style | "had-performed" hid the causative kārayām āsuḥ. | "caused-to-be-performed". |
| v. 75 | i | style | "attentive and" was added to su-saṃyataḥ. | "with self-restraint". |
| v. 23 | l | style | "[when]" duplicated yadā, which l already renders at the line's end. | Removed. |

## The drafter's flagged doubts, resolved

- **v. 1 किमभवतत्र.** I viewed n0477 (top lines, enlarged). The print has किमभवतत्र: full व, then full त, then त्र, with no halant and no conjunct. So the established text is faithful to the print. The note's "slip for kim abhavat tatra; one त has dropped out" is correct and is kept. **For the main session:** this misprint is not in establish-log.md's misprint list. The established text needs no change, but the log could add it. I did not edit it.
- **v. 15 śivāntikam.** Kept as Śivā's side. It fits v. 16 (Śiva seated, the boy put on his lap) and vv. 70–71. The note's object statement is corrected (above).
- **v. 16.** The singular sannyaveśayat with a plural subject is kept as Purāṇic looseness. The alternative "from Maheśānī" (ablative) is kept. An alternative sense of saṃsādya is added.
- **v. 7.** The i is repaired, and an alternative sense of jātaḥ is added (above). The line is still uncertain.
- **v. 19 māna.** The hedged reading ("such pride is only human") is kept. The i is made smoother. 'Measure, standard' ("such is the way of men") is a possible alternative but was not added, because it comes to the same sense.
- **v. 22 prākṛta.** The reading 'of Prakṛti' is kept and supported (above). 'Common' is still rejected, as in the draft.
- **v. 23.** The double negative and "only when" in i are a fair paraphrase of yadā … nāyaṃ cāpūjitaḥ. Kept. The overclaim in n is softened.
- **v. 6 siddhibhiḥ.** "with powers" is kept as the likelier sense. The note already hedges it and weighs the personified Siddhi against the plural.
- **Ritual terms vv. 11, 44, 45, 55.** v. 11: prakramaṇa is already marked as a guess, and nīrāja is hedged ("usually nīrājana"). Kept. v. 44: vyaṅgā is hedged further (above). v. 45: the gender clash is explained properly. The eva/"or" in l is fixed (above). v. 55: the note's "most likely … could also mean" is kept.
- **v. 35 calendar.** Reframed and hedged (above).
- **v. 57 ketakī.** The note is kept. The claim is in this very edition: the OCR (source/raw) has the ketaka cursed as a false witness and barred from Śiva's worship in the Vidyeśvara Saṃhitā (before its ch. 12 colophon). The note's "Vidyeśvara Saṃhitā's story of the pillar of light" is accurate.
- **v. 67 modetām.** Kept. mud is ātmanepada: modetām is the imperative 3rd dual middle, and amodetām the imperfect. The augmentless-imperfect reading suits the narrative.
- **vv. 61, 72, 75.** v. 61: the hiatus explanation is corrected (above). devataiḥ for devatābhiḥ is kept. v. 72: dhāmam is relabelled and the āgacchāva ambiguity added (above). v. 75: i is trimmed (above). The note's sa-before-consonant point is correct.

## Findings refused

- **v. 64, bhavān "closes his speech on a note of honour".** This could be metrical convenience. But the note does not claim more than it should, and the reading is attractive. Kept.
- **v. 18, the lap as a "gesture by which a father acknowledges him".** v. 17's "this is another son of mine" makes the reading explicit in the text. Kept.
- **v. 9 sindūra "above all in western India".** This is a general statement of present practice, and it is not load-bearing. Kept.
- **v. 42 śvetārka root images; v. 53 immersion of festival images.** These are well-known present practice, and both are introduced as such. Kept.
- **v. 3 vikṛtaḥ.** "changed (in form)" is kept. A misprint for avikṛtaḥ is not supported by the print or the metre.
- **v. 40 ramā.** The draft's hedged note ("odd … may be corrupt") is right. rama, 'delightful', is an adjective in MW, so ramā is grammatical as a feminine adjective. No emendation is offered.
- **v. 50 argha.** The gloss "welcome water" is kept. argha also means 'worth', and "valuable fine substances" is possible, but the ritual sense is more natural next to tāmbūla.

## Still uncertain after review
v. 7 line 2 (jātas tvaṃ duḥkhito 'dhunā), v. 11 prakramaṇa, v. 16 subject of sannyaveśayat, v. 19 māna, v. 22 prākṛta, v. 40 ramā, v. 44 vyaṅgā, v. 45 pratimāṃ sthitam, v. 55 nānākāryam, v. 59 udayābhimukheś (emended in sense only), v. 69 kīdṛśaṃ yuddham.


## Pass 2

I checked all 487 gloss.json entries, verse by verse in text order, against the text as used. For each one I checked the reading (IAST, sandhi undone, compound members hyphenated, tat/yat), the lemma (real stem, verbs by root with prefixes, participles by root, tvad/yuṣmad and mad/asmad), and every label against its ending and against l and n as pass 1 revised them. Tokens used in more than one unit were checked at every use. I also checked the 7 `__broaden__` entries and the 95 known-forms entries against all of their uses here. I re-read units.json once more (every l, i, n). Style follows drafts/shiva-purana-002/review.md "Pass 2". Edits were made by script: `t` was untouched, ensure_ascii=False, indent=1, with no trailing newline. units.json was not changed.

Totals: **24 changes: 1 major, 15 minor, 8 style.** In all, 20 gloss entries were changed, 3 broadenings were rewritten and 4 added, and 1 line was added to establish-log.md.

### Changes

| File · key / unit | Severity | What was wrong | What was done |
|---|---|---|---|
| gloss · जगत्स्वास्थ्यं (v. 66) | major | It was read as one compound, jagat-svāsthyam, 'the world's well-being' (acc.). That left prāpa without a subject, against l ("The-world well-being then obtained") and i. | reading `jagat svāsthyam`: jagat is nom. sg. n., the subject (t + s joined), and svāsthya is acc. sg. n. |
| gloss · हरेण (v. 6) | minor | "instr. sg. n., agreeing with kareṇa". kara is masculine, and the entry's own करेण says instr. sg. m. | instr. sg. m. |
| gloss · यास्यंत्यसंशयम् (v. 12) | minor | asaṃśayam was called "acc. sg. m. used as an adverb". The adverbial accusative is neuter. | acc. sg. n. |
| gloss · गिरिजायास्सुचेतसः (v. 36) | minor | cetas was labelled "gen. sg. n.: 'the good-hearted'". su-cetas is a bahuvrīhi agreeing with girijāyāḥ, so it is feminine. The n allows genitive or ablative, and the gloss gave only the genitive. | It is now a bahuvrīhi, gen. or abl. sg. f. Girijā is gen. or abl. sg. f., as in n. |
| gloss · व्रतं (vv. 37, 40, 55) | minor | It was glossed as nom. sg. n. only. In v. 40 (vrataṃ viprān nivedayet) it is the object. | nom. or acc. sg. n. |
| gloss · पूज्या (vv. 21, 50) | minor | It was glossed as nom. pl. m. only ("-āḥ lost before j-"). In v. 50 it is pūjyā mūrtiḥ, nom. sg. f. | reading `pūjyāḥ (or pūjyā)`. The gloss gives both forms, and the sandhi is made general ("before a voiced sound"). |
| gloss · इदं (vv. 75, 78) | minor | It was labelled acc. sg. n. In v. 78 (idaṃ gāṇeśam ākhyānaṃ … tiṣṭhati) it is the subject. | nom. or acc. sg. n. |
| gloss · गाणेशमाख्यानं (v. 78) | minor | Both members were labelled acc. sg. n. They are the subject of tiṣṭhati (l: "this Gaṇeśa-tale … stays"). | nom. sg. n. |
| gloss · कीदृशं, युद्धमेव (v. 69) | minor | kīdṛśam was given as acc. and yuddham as nom., although they agree. n leaves the phrase without a verb. | Both are nom. or acc. sg. n. |
| gloss · आगमो (v. 73) | minor | "2nd sg. past form with augment" did not name the tense. n calls it an aorist. The sandhi was given as before b-, but the next word is bhavanam. | "aorist 2nd sg. of gam with ā: ā + agamaḥ; -aḥ + bh- → -o bh-". Reading `ā agamaḥ` (preverb before augment written apart, as in 002). |
| gloss · विघ्नेशयशस्संमिश्रमादरात् (v. 74) | minor | saṃmiśra was lemmatised `sam-miśra` and called a "past participle". miśra is an adjective, not a participle. | lemma `saṃmiśra`, "adjective". |
| gloss · __broaden__ जाते | minor | "('the year having come')" pinned the broadening to v. 49's line. | "also loc. sg. n. (in a locative absolute)". |
| gloss · __broaden__ नारद (new) | minor | The known entry is nom. sg. only ("-aḥ lost before the u- of uvāca"). In v. 67 (viśeṣeṇāti nārada) and v. 73 (nārada tvaṃ ca) it is vocative. | Added "also voc. sg.: 'O Nārada'". |
| gloss · __broaden__ दुःखं, भूरि (new) | minor | The known entries are acc. sg. n. In v. 66 (sarvaṃ duḥkhaṃ kṣayaṃ gatam) and v. 67 (āsīt sumaṅgalaṃ bhūri) they are nominative. | Added "also nom. sg. n." to each. |
| gloss · __broaden__ स (new) | minor | The known entry gives "-aḥ lost before h-" only. Here sa stands before g- (v. 27) and l- (v. 79). This matches the 002 precedent for ततो. | Added "saḥ loses its visarga before any consonant". |
| gloss · पुनरप्यर्चयत्तथा (v. 13) | style | "-aḥ + a- → -ar a-" read as a general visarga rule, which it is not. It is the r of punar. api + a- was not noted. | "the -r of punar stays before a vowel". Added "(i + a → ya)" to api. |
| gloss · चापूजितो (v. 23), अस्मिन्नपूजिते (v. 24) | style | lemma `a-pūj`, which is not a root. | lemma `pūj`. The gloss says "a- 'not' + past participle pūjita". |
| gloss · निर्व्यग्रो (v. 3) | style | reading `nis-vyagraḥ`, while this file's निर्धनो and the published glossaries (Gītā, Rāmāyaṇa, sp-003) write nir-. | `nir-vyagraḥ`. |
| gloss · सन्न्यवेशयत् (v. 16), आगच्छाव (v. 72) | style | Readings ran the preverb into the augment. The 002 pass-2 rule writes the preverb apart (prati ūcuḥ, ni avedayan), and this file already does so for sam ānarcuḥ. | `sam ni aveśayat`, `ā agacchāva`. |
| gloss · परमो (v. 71) | style | "-aḥ + b- → -o b-": the next word is bhakta-. | "bh-". |
| gloss · भुंज्यान्मधुरं (v. 47) | style | The active optative of bhuj 'eat' was not flagged. The classical form is the middle, bhuñjīta. | Added "active, where the middle bhuñjīta is the usual form for 'eat'". |
| gloss · __broaden__ कार्यं, यो | style | कार्यं restated the gerundive as if new. यो was a bare sandhi string. | "also 'to be done', gerundive of kṛ (nom. sg. n.)". "also before other voiced consonants (-aḥ + v-, n- → -o v-, n-)". |
| establish-log.md | — | Pass 1 noted that the v. 1 misprint किमभवतत्र is missing from the misprint list. | Added a line to "Misprints kept as printed". |

### Checked and left as they are
- **ते, यदि, स्वयं, निश्चितम् broadenings.** Each is correct and general, and each is needed by a use here (te 'you/your' in vv. 2, 11, 36; yadi 'since' in v. 9; svayam 'himself' in v. 47; niścitam as an adverb in v. 60).
- **The other known forms.** Each covers its uses here, apart from the four broadenings added (e.g. गणाः, गणास्सर्वे, तस्य, ततो, नो, शिवांतिकम्, शिवाज्ञया, चतुर्थे).
- **Misprint entries:** किमभवतत्र, से, स्तवस्तैथा, लंभेत्, श्रीगणेशंप्रसादतः, प्रकर्त्तव्यो, उदयाभिमुखेश्चैव, स्थितम्, देवतैश्चैव, मार्द्दिकां, व्यंगा, रमा. Each is flagged as in n and the establish log.
- **Pronoun lemmas.** tvad/yuṣmad and mad/asmad are used throughout (त्वन्नाम, मेऽपरः, मह्यं, ब्रह्माहं, ममाज्ञया …). The plural वयं keeps asmad, as in 002.
- **Participles by root.** These are correct throughout (jīv, dṛś, jan, vi-kṛ, abhi-sic, ut-kṛṣ, sam-pṝ, pra-vas, ā-viś, sam-yuj, ud-yam …). So are the causatives: sparśita, nivedita, pratiṣṭhāpya, saṃsādya, prasādya, bhojayet, visarjayet, prakalpayet. saṃpūjayet is not called a causative (pass 1's v. 41 point).
- **एवमुक्ता, तथेत्युक्ता, इत्युक्ता** (uktā for uktvā), **मोदेतां**, **स्वधामं**, **देवतैः**, **शिवांतिकम्** (Śivā): these agree with n as pass 1 revised it.

### Findings refused
- **pra-kramaṇa as a lemma (प्रक्रमणैरपि).** A noun lemma with its preverb hyphenated is unusual, but it is not wrong, and it shows the derivation that n discusses. Kept.
- **कृतास्तस्मिं… kṛtāḥ "nom. pl. f." though it also covers the masc. pūjā-vidhiḥ.** n (pass 1) says it agrees with the nearer noun, āśiṣaḥ. Kept.
- **units.json.** I found nothing more to change after pass 1. The v. 77 i ("regains them") is a fair paraphrase of l. The v. 59 "by those who seek to prosper" is hedged in n.

### Coverage
Every whitespace token of every t in units.json (752 tokens) is a key in gloss.json, known-forms.json or source/forms.json. There are no gaps. The l and i line counts equal t's.
