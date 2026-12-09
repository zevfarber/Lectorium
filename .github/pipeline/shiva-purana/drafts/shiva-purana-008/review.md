# Review, pass 1: shiva-purana-008 (Rudra Saṃhitā, Satī Khaṇḍa 27, यज्ञप्रारंभो)

I checked all 64 units (56 ślokas, 7 speaker lines and the colophon) against the packet text. The checks:
- Sanskrit → l word by word, and l ↔ i in sense and force.
- The English of i.
- Every grammatical label and every claim in every note.
- Quotation marks across the multi-verse speeches. Dadhīca's speech runs vv. 26–35, Dakṣa's vv. 37–45, Dadhīca's v. 47 and Dakṣa's vv. 51–54; all open and close correctly.
- Line counts.
- Consistency with the published 001, 002 and 006 (colophon l/i/n pattern; "(?)" appears only in l) and with the draft of ch. 26 (drafts/shiva-purana-007/units.json, which renders veda-vāda-rata and cites the Gītā the same way).

No published translation was opened. Edits were made by a script: 29 string replacements, each asserted unique in its field. `t` was not touched, l/i line counts equal t's, and the JSON was written with ensure_ascii=False and indent=1. gloss.json does not exist yet and was not made.

Cross-references to ch. 26 (source/established/shiva-purana-007.json), each checked against the text:
- Confirmed as they stand: 26.2 (स मायाता split), 26.3 (Vedas and Āgamas in bodily form), 26.11 (Śiva keeps his seat and does not bow), 26.14–18 (Dakṣa's charges; कुलजन्महीनः), 26.19 (Bhṛgu and others mock Śiva), 26.22 (yasya smaraṇa-mātreṇa … saphalā makhāḥ), 26.25 (roṣa-samanvita), 26.26 (veda-bāhya) and 26.33 (veda-vāda-ratāḥ).
- Corrected: 26.31–35 at v. 12, and the cremation-ground reference at v. 22.

The Gītā claim at v. 54 is correct: Gītā 2.42 has vedavādaratāḥ … nānyad astīti vādinaḥ, and 26.33 takes over both phrases. Its wording matches the ch. 26 draft's note, so it is kept.

Totals: **23 changes: 3 major, 16 minor, 4 style.** Units are cited by verse (v.); speaker units and the colophon are unchanged.

## Changes

| Unit | Field | Severity | What was wrong | What was done |
|---|---|---|---|---|
| v. 4 | n | major | "the letters could equally hide the well-known sage Asita (kakup asitaḥ)". False sandhi: kakup + asitaḥ gives ककुबसितः (p → b before a vowel). The printed ककुपस्सितः is kakupaḥ sitaḥ, with the print's usual doubled s after the visarga. Asita is therefore not an equal reading. It is possible only through a corruption. | n now says the letters give kakupaḥ sitaḥ, Asita is possible only as a corruption (with the form kakup asitaḥ would actually take), and the reading is not secure. Also "two names that are otherwise unknown" is now "not otherwise known as sages" (Kaṅka is a known name). |
| v. 6 | i, n | major | i had "with their own attendants", and n claimed upakāra as "followers". upakāra is "help, service" and does not mean attendants. l ("service-[and]-strength") and i disagreed. | i: "each with the service and the strength he had to give". n: upakāra is "help, service"; "gear" is given only if upakāra stands for upakaraṇa. |
| v. 52 | n | major | surāḥ ca munayaḥ were called "nominatives used as vocatives". Wrong label: in the plural the vocative is identical in form to the nominative, so these are simply vocatives. (Contrast v. 29 dakṣaḥ, a real nominative singular for the vocative.) | "vocatives (in the plural the vocative has the same form as the nominative)". |
| v. 8 | l | minor | l had "having-been-entreated", a passive. saṃprārthya is an active absolutive with Dakṣa as its subject, as n rightly says. | l: "[Dakṣa] having-entreated [him]". |
| v. 11 | n | minor | n labelled the word "sammānita, past participle of the causative of sam-man" without saying that the print has सन्मानिता. | n gives the printed form, its link to sanmāna (sat + māna), and the common spelling sammānita from sam-man. |
| v. 12 | n | minor | Nandin's curse on Bhṛgu and the brahmins is 26.32–36 (curse proper 33–36), not 26.31–35. | "26.31–36". |
| v. 13 | n | minor | "the print writes an avagraha in tatrā'bhavam, though nothing is elided". The a of abhavam is taken into the long ā, and the sign marks that, as it does at v. 31 (where n already says so for ऽऽ). | n says the avagraha marks the short a absorbed into ā, and points to मयाऽधुना (v. 44). |
| v. 44 | n | minor | Same error: "mayā adhunā, where nothing is elided". | It now says the sign marks the a of adhunā taken into ā (as in v. 13). |
| v. 14 | i, n | minor | l had "wonder-making", but i had "always eager at their posts". -kara, "making, causing", points to "arousing wonder", and n gave that only as a second option. | i: "a wonder to behold at every moment". n says -kara favours "arousing wonder", which l and i take, and keeps "full of zeal" as possible. |
| v. 17 | n | minor | "Eighty-eight thousand is a set number for the seers in Purāṇic lists" was stated too flatly. | "a number the Purāṇas often give for the seers". |
| v. 18 | n | minor | Flagged doubt (समा गाथाः). One construal was missing: samāḥ can be the noun samā, "year", in the accusative of time. | Added as a third option. l and i keep "like verses". |
| v. 19 | n | minor | Flagged doubt (नागचरान्). n did not give the sense "elephant" for nāga. | Added: "riders of elephants". sa-yajñān (sa-yakṣān as a guess) and saṃkhyā-vara were already hedged and are kept. |
| v. 22 | n | minor | "(26.15, 26.18)" was attached to the skull-bowl claim. Ch. 26 says nothing of a skull, only of the cremation ground. | The skull-bowl is marked as general tradition. The references now attach to Dakṣa calling him a cremation-ground dweller. |
| v. 29 | l, i | minor | i carried "(?)" and broken syntax ("through him of the three and five(?), blessings, even the ancient and remote, come at once"). The published chapters put "(?)" only in l. | l: "(?)" after "by-the-three-and-five-[one]". i: "and through the One of the three and the five, blessings of old come at once from beyond." n (tentative) is unchanged. |
| v. 32 | n | minor | "Dadhīca reminds Dakṣa whose child she is" stated an intention as fact. | "the patronymic may be pointed, a reminder …". |
| v. 39 | l | minor | l gave "he [has] come", rendering स as a pronoun, while n rightly reads स मायातो as samāyātaḥ. | l: "From-Satyaloka [has] come". |
| v. 42 | n | minor | "as the earlier chapters of the Satī Khaṇḍa tell" was an unsupported background claim about chapters not in the edition yet. | The claim now rests on Dakṣa's own words here ("So Dakṣa says that the narrator himself pressed the marriage on him"), and the earlier chapters are cited only as telling of the match. |
| v. 54 | n | minor | kurvantu was called "a polite form of address". Its subject in sense is yūyam: this is the same loose concord (3rd-person imperative with yūyam) that the ch. 26 draft notes at 26.26. | n is rewritten to say this, with viprāḥ and surāḥ as vocatives. |
| v. 54 | n | minor | Flagged doubt (माऽचिरम्). The note did not say that this print uses ऽ where a long ā meets a word (vv. 13, 15, 44), which weakens the case for reading the sign as an elision. | Added. mā ciram, "without delay", is kept. |
| v. 6 | i | style | mahodayāḥ ("of great fortune / exaltation") was rendered "mighty". | "exalted". |
| v. 18 | i | style | "each sang verses of praise, all alike, each on his own": "of praise" is not in the text, and "each" appeared twice. | "and the Seven Seers chanted like verses, each on his own." |
| v. 33 | n | style | The note on the repair of vv. 33–35 was accurate but loose. It said "the words" (one word) and did not say that ॥३३॥ moved with it, or show the printed sequence. | n now quotes the printed sequence (… वृषध्वजः ॥३४॥ समागते परमात्मना ॥३३॥ शंकरेऽत्र …) and says the word is restored with nothing added or dropped. |
| v. 47 | i | style | "and ruin above all will come upon you here" was ambiguous. viśeṣeṇa goes most naturally with te. | "and ruin too will come here, upon you above all." |

## Drafter's doubts, resolved without change
- **v. 43 metre.** The establish log says "a syllable short, as printed", but my count is 8 syllables: ha-ro-ku-lī-no-sau-vi-pra. Both avagraha a's are elided; syllables 5–7 are heavy, so the line is not pathyā, but the count is complete. The draft's note makes no metre claim, so nothing was changed. The establish log's remark looks like a miscount.
- **v. 20 मखोपवेत्राः.** It scans (ma-kho-pa-vet-rāḥ closes an 11-syllable pāda) and is hedged as uncertain. I have no better reading.
- **v. 23 दयिता.** Taking it with sva-sutā ("his own beloved daughter") is right. The note's alternative ("beloved of Śiva") is fairly hedged.
- **v. 47.** l, n and the mahājāta options are sound. Only i was changed (above).
- **v. 7 द्रुतोहं.** The note gives stuto 'ham as the alternative, from the establish log. This is fine.
- **v. 2, v. 55** (relative compounds yad-yajña, yan-makhe), **v. 9** (दक्षेन), **v. 12** (तीथ), **v. 41** (स मायातो, matching ch. 26 draft v. 2), **v. 45** (मेसफलो), **v. 17** (चतुषष्टि; sahartvijaḥ): labels and claims are correct.

## Refused / not changed
- **v. 42 i**, "only because Brahmā pressed me to": "only" slightly sharpens hi. It is kept because Dakṣa's point is that the marriage was not his choice.
- **v. 26 i**, "and hear it gladly": mudā is rendered. The phrasing is a little heavy but faithful, so it is kept.
- **v. 46 l**: the genitive absolute is rendered without genitive marking ("all hearing"). This is acceptable in l, and n explains it.
- **v. 54, the Gītā 2.42 phrase** "those who know only the letter of the Veda": kept for consistency with the ch. 26 draft's note on 26.33.

## Remaining uncertainties (for pass 2 / the owner)
- v. 4 ककुपस्सितः and सुमंतुत्रिककंकाः: the names remain unidentified.
- v. 19 sa-yajñān, saṃkhyā-vara, nāga-cara, and v. 20 makhopavetrāḥ: all tentative.
- v. 29 line 2 (tri-pañcaka, parataḥ purāṇi) remains obscure, and the rendering is tentative.
- v. 54 mā ciram against the printed avagraha.

## Pass 2

I checked all 333 gloss.json entries in text order against the text as used, and all 8 of the glosser's `__broaden__` entries. For each entry I checked the reading (IAST, sandhi undone, compound members hyphenated, pausal tat-/yat-), the lemma (real stem; verbs and participles by root with preverbs; tvad/yuṣmad and mad/asmad, plurals asmad/yuṣmad), and every case, number, gender, tense, mood and participle label against its ending and against l and n as pass 1 revised them. I also checked all 87 known-forms entries against every use here, to find any that need broadening, and re-read units.json once (every l, i and n, and every internal "v. N" reference, mapped from unit index to śloka). Style follows the "Pass 2" sections of 002–006. Edits were made by script, each asserted against the old text. `t` was not touched; l/i line counts equal t's; ensure_ascii=False, indent=1, with no trailing newline, as before.

Totals: **23 changes (rows below): 2 major, 11 minor, 10 style.** In all, 26 gloss entries were changed, 3 broadenings added and 1 rewritten, and 2 unit notes changed.

### Changes

| File · key / unit | Severity | What was wrong | What was done |
|---|---|---|---|
| gloss · दक्ष (speaker line before v. 51) | major | It was glossed "Dakṣa (voc. sg. m.)", reading `dakṣa`. Its only use is दक्ष उवाच, a nominative with the visarga lost before u-. Compare the file's own दधीच. | reading `dakṣaḥ`; "nom. sg. m.; -aḥ lost before u-". |
| gloss · पुराणि (v. 29) | major | "purāṇa :: ancient (nom. pl. n.)". The nom. pl. n. of purāṇa is purāṇāni; purāṇi cannot carry that label. purāṇi is the regular plural of pura, 'city'. | The gloss gives 'ancient' as the reading l and i take, which would need a shortened purāṇāni, and pura 'city' as the regular form. Obscurity kept. |
| units · v. 29 n | minor | Same point: "purāṇi may be 'ancient (blessings)', agreeing with maṅgalāni, or 'cities'" did not say that only 'cities' is the regular form. Pass 1 did not catch it. | n now says purāṇi is regularly the plural of pura, and that 'ancient' would need purāṇāni, a syllable longer than the metre allows. l and i are unchanged (tentative, with "(?)" in l). |
| gloss · सप्तर्षयस्समा (v. 18) | minor | samāḥ was glossed "nom. pl. f.". With gāthāḥ (acc. pl. f., object of kurvanti), as l and i take it, it is accusative. With the Seven Seers it would be masculine. | "acc. pl. f., with gāthāḥ; or nom. pl. m., 'together', with the Seven Seers; or acc. pl. of samā, 'year'": the three construals of v. 18 n. |
| gloss · वसुप्रमुख्या (v. 20) | minor | "printed -मुख्या, probably for -pramukhāḥ". The pāda वसुप्रमुख्या गणदेवताश्च is a clean upendravajrā (⏑–⏑––⏑⏑–⏑–⏓), and it needs mu to be heavy. -pramukhāḥ would break the metre, so this is not a misprint. | "a by-form of pramukha in -ya, which the metre needs, not a misprint for -pramukhāḥ". |
| units · v. 20 n | minor | n cited vasu-pramukha without saying that the print has -pramukhyāḥ. | A parenthesis gives the printed form and the metre point. |
| gloss · मेसफलो (v. 45) | minor | me: "e + a → e 'a-, the avagraha not printed". That is the sandhi of me + asaphalaḥ ('my fruitless'), against the entry's own saphala and against n. The print only joins two words. | "printed joined to the next word, मेसफलो". |
| gloss · शांकरा (v. 49), वेदवादरता (v. 54) | minor | "-āḥ lost before m-" / "before v-". The next word is ये / यूयं in each case. | "-āḥ lost before y-". |
| gloss · देवर्षिप्रमुखा (v. 26) | minor | "nom. pl. m. as vocative": the label pass 1 corrected at v. 52. | "voc. pl. m., the same form as the nominative". |
| gloss · तस्मात्त्वमीदृशं, वाक्यं (v. 45) | minor | Both were "acc. sg. n.". In tvam īdṛśaṃ vākyaṃ punar vācyaṃ na they are the subject of the gerundive (n). | "nom./acc. sg. n." (वाक्यं: "nom. as the subject of a gerundive"). |
| gloss · सादरम् (v. 56) | minor | "acc. sg. m.: adverbial". The adverbial accusative is neuter (006 pass 2, asaṃśayam). | "acc. sg. n. of the bahuvrīhi sādara, used as an adverb". |
| gloss · सायुधास्सपरीवाराः (v. 14) | minor | The reading `sa-parivārāḥ` silently normalised the printed ī. The file's own ससुतस्सपरीवारो and सपार्षदपरीवार… keep parīvāra. | reading `sa-parīvārāḥ`, lemma parīvāra, "parivāra with lengthened ī". |
| gloss · __broaden__ निजं, विष्णुना, मे (new) | minor | The known entries did not cover the uses here. nijaṃ rūpam (v. 16) is neuter, but the entry says "acc. sg. m.". viṣṇunā in v. 30 is the agent of kartavyam, but the entry has only accompaniment. me in vv. 52, 56 (saṃmataṃ me, varṇito me; l "by me") is the agent of a participle, but the entry has "my, to me". | Added: "also nom./acc. sg. n."; "also 'by Viṣṇu' (instrumental of the agent)"; "also 'by me' (gen. sg. as the agent of a past participle)". |
| gloss · सन्मानिता (v. 11) | style | The gloss did not reflect pass 1's v. 11 n (the printed form as if from sanmāna, sat + māna). | The gloss now follows n. Lemma sam-man is kept. |
| gloss · अराजंस्ते (v. 11), कस्मान्नैवागतश्शंभुरस्मिन् (v. 26) | style | "the print writes -ṃs for -n", "the print reads -n n- for -t n-". Both are regular sandhi, not print habits. | "-n + t- → -ṃs t-"; "-t + n- → -n n-". |
| gloss · एतस्मिन्नंतरेऽदृष्ट्वा (v. 25) | style | "-n + a- joined" did not state the doubling. | "-n + a- → -nn a-". |
| gloss · कनखले (v. 12) | style | "loc. sg." with no gender. | "loc. sg. n." (MW kanakhala n.). |
| gloss · दधीचो (vv. 25, 46, 51) | style | "-aḥ + v- → -o v-" was pinned to the first use. In v. 51 it stands before n-. | "-aḥ → -o before a voiced consonant". |
| gloss · अध्वर्यवोथ, सर्वथाऽऽनयनीयोसौ, योग्योसौ, द्रुतोहं | style | "-o 'a-" for forms printed without the avagraha. The file's other such entries (कश्यपोत्रिश्च, विनाशोपि …) say so. | ", the avagraha not printed" added. |
| gloss · रक्षकाः, त्रयीविधिनिदर्शकः | style | Agent nouns were lemmatised by root (rakṣ, ni-dṛś), while this file's kāraka and the published glossary (rakṣaka, pālaka, nivāraka) use the noun. | Lemma `rakṣaka`, `nidarśaka`, with the root given in the gloss. |
| gloss · विनिश्चित्य (v. 22) | style | Lemma `vi-niḥ-ci`. The published form is nis-ci, and this file has vi-nir-gam. | `vi-nis-ci`. |
| gloss · किमस्माकं (v. 42) | style | The plural asmākam had the lemma mad/asmad. House rule (002, 006): plurals take asmad, as in the published वयं and नः. | Lemma `asmad`. |
| gloss · __broaden__ सकला | style | "(-āḥ lost before v-)" was pinned to this line. | "(-āḥ lost before a voiced sound)", as in 004 for गता. |

### Checked and left as they are
- **देवेशास्सांबेन, `sāmbena` unsplit.** Neither 002–006 nor source/forms.json splits sāmba, so the reading stays one word. The gloss gives the analysis (sa + ambā), and v. 33 n's "sa-amba" is a note, not a reading. Left.
- **सत्यलोकात्स / मायातो (v. 39).** The split matches the 007 draft (मायातास्स…: `-māyātāḥ`, "the rest of the word begun in the previous token"). The sa- token is lemmatised sam-ā-yā, and l and n agree. Left.
- **The other misprints:** दक्षेन, तीथ, सर्वेषुधिष्ण्येषु, उद्गातारश्चतुषष्टि…, वेदैस्सोपनिषद्भिश्चविविधैरागमैस्सह, वर्त्तमाने, यज्ञपूर्त्तये, सतीखंडे. Each is flagged as in n and the establish log.
- **Broadenings:** सह, विना, विविधानि, ऋषयो, दत्ता, रूपं and कुर्वंति are each correct, needed by a use here, and general. Only सकला was rewritten.
- **Preverbs:** no preverb + augment form occurs in this chapter (upatasthe, niryayuḥ and the like are perfects). No reading needed the 002 apart-writing.
- **Pronouns:** tvayā, tvam, mayā, me, aham and mama are tvad/yuṣmad and mad/asmad. yūyam (known) is yuṣmad.
- **Participles by root** (ā-hve, dīkṣ, vi-muh, sam-ā-nī, sam-yu, anu-i, sam-anu-i, vi-vṛj, sam-bhū caus., nud caus., stambh, ram, vi-naś, vi-i, tvar …) are correct. sahita keeps the published lemma `sahita`, and mahattara and śubhatara stay as lemmas (004 precedent).
- **units.json:** re-read once. Every v. N cross-reference maps correctly (speaker units shift the index: unit 27 = v. 26, 38 = v. 36, 49 = v. 46, 51 = v. 47, 56 = v. 51, 61 = v. 55). Apart from the two notes above, nothing more was found.

### Findings refused
- **Rewrite the pinned sandhi notes of the known forms बहवो, शंकरो, देवो, कर्तव्यो** (written for another line). Refused. These are published entries, and the notes are not wrong as sandhi (as in 005 pass 2).
- **Broaden सर्वे to a vocative for सर्वे शृणुत (v. 26).** Refused. A nominative subject with a 2nd-person imperative is regular, and l does not need it.
- **Normalise "-t + ś- → -cch" (स्याच्छम्भुना, एतच्छ्रुत्वा, एतच्छुभतरं) to "-c ch-".** Refused. It is understandable and consistent within the file.
- **Lemma for ucita, dayita, samasta (by root).** Refused. These are lexicalised adjectives, and the participle is named in the gloss where it matters.

### Coverage
A script found every whitespace token of every t in units.json (520 tokens, 420 distinct) as a key in gloss.json, known-forms.json or source/forms.json, with none missing. gloss.json keys equal novel-forms.json exactly (333). No gloss key is also a known or published form, and every `__broaden__` key is a known form.
