# Review, pass 1: shiva-purana-009 (Rudra Saṃhitā, Satī Khaṇḍa 28, सतीयात्रावर्णनं)

Checked all 56 units (43 ślokas, 12 speaker lines, colophon) against the packet text. For each: Sanskrit → l word by word, l ↔ i, the English of i, every grammatical label and claim in every note, the cross-references (internal by śloka number; to ch. 26 and ch. 27 in drafts/shiva-purana-007 and -008; to 001), quotation marks across multi-verse speeches, line counts, and consistency with the published 001, 002 and 006 (troops in l and gaṇas in i, "lord of sages", Śivā, "of the two Śivas", the colophon's l/i/n pattern). Checked and confirmed: Dadhīci leaves for his hermitage at the end of ch. 27 (008 v. 52). The gods (Viṣṇu, Indra's hosts) as well as the seers attend (008 vv. 6–8). Nandin's anger is calmed by Śiva in ch. 26 (007), where Dakṣa curses Śiva. deva-deva is in 001. sūti-kṛt is in 001 v. 10. Jayā and Vijayā are in 001. No published translation was opened. Edits were made by a script (string replacements, each asserted unique; `t` untouched and verified identical; l/i line counts asserted equal to t; ensure_ascii=False, indent=1). gloss.json was not made.

Totals: **29 changes: 2 major, 21 minor, 6 style.** Units are cited by śloka (v.). Speaker units and the colophon are unchanged.

## Changes

| Unit | Field | Severity | What was wrong | What was done |
|---|---|---|---|---|
| v. 30 | l, i, n | major | i said the six gifts "are not the wicked man's own", and n said "the qualities are those of the good, not the bad man's own". That misreads asad-anyaiḥ and inverts the point. The wicked man (Dakṣa) does have learning, birth and wealth. The verse's paradox is that gifts good in themselves breed pride in him. | l: "other-than-bad". i: "the six gifts of the good, learning and the rest, good in themselves, have struck down their judgement". n: asad-anyaiḥ "other than bad", agreeing with guṇaiḥ, with the paradox stated. The satām-with-smṛtau alternative is kept. |
| v. 27 | n, l, i | major | n made a lexicon claim (rīḍha "despised", rīḍhā "contempt") from memory, with an internal to-do "(to be checked against Monier-Williams)" printed in a reader's note. It is unsupported. | Cut. n now says rīḍhā cannot be construed with confidence and most likely stands for vrīḍā "shame" (establish log), which needs two changes. l: "A-shame [?]". i: "A journey of that kind is a disgrace." |
| v. 1 | n | minor | "makha … one of four words for it in this chapter (with yajña, yajana and, in the last chapter, adhvara)". That is self-contradictory. This chapter has three. | "one of three words for it in this chapter (with yajña and yajana; the last chapter also has adhvara)." |
| v. 1 | n | minor | sura-ṛṣayaḥ was given only as a dvandva. The published 005 and draft 008 read the compound like devarṣi, "divine seers". | The dvandva is kept for this chapter, with its ground (ch. 27 brings the gods too). The "divine seers" reading is noted as the house reading elsewhere and possible here. |
| v. 1 | n | minor | "a mountain of the far north in Purāṇic geography" was recalled background, stated flat. Sources place Gandhamādana variously. | "a mountain that epic and Purāṇic geography places in the far north; the text says no more of it." The etymology is kept, since it is read off the compound. |
| v. 2 | n | minor | dhārā-gṛha "cooled by jets or falls of water, the pleasure-house of a royal garden" over-specified the word. | "a house or pavilion with running water, perhaps fountains or a shower-bath." |
| v. 2 | n | minor | "Dakṣa + -āyana, feminine -āyanī". The feminine is -āyaṇī (ṇ after ṣ), and the vṛddhi of the first syllable was not mentioned. | Corrected, with both points. |
| v. 3 | n | minor | "the tradition makes the twenty-seven lunar mansions Dakṣa's daughters" was not marked as general tradition. The drafter's doubt over rohiṇyā āpṛcchya was left open. | "by general tradition". Added: "having taken leave of Rohiṇī" would need the accusative rohiṇīm, so "with Rohiṇī" stands. With her beside him, Satī sees a sister going to their father's rite. |
| v. 5 | n | minor | "crossing the sky in his chariot" was recalled background the verse does not need. | Cut: "The god Candra is the Moon itself, so Satī can watch him pass." |
| v. 10 | l, i, n | minor | This was a flagged doubt. n took satī as Satī's name set into her own first-person thoughts ("why — thought Satī —"), and said the participle "makes no clear sense". But the participle gives good Sanskrit. satī, "being", agrees with the mother as a concessive ("why, though she is our mother, …"), and it agrees with the feminine vismṛtā and the singular karoti. The Asiknī aside was recalled other-Purāṇa background. | l: "to-us-two why, being [so], / invitation not made [she]". i: "why has she, our own mother, sent no invitation to the two of us? / Has she forgotten me, her own dear daughter?" n: participle reading first. The name reading (a possible play) comes second. The Asiknī aside is cut ("Vīriṇī is Dakṣa's wife, Satī's mother"). The vismṛtā discussion is kept. |
| v. 15 | n | minor | "seated on Śiva's left thigh … in temple sculpture" was recalled detail beyond the text (aṅka, "lap"). | "the Goddess seated on Śiva's lap is a familiar image of the divine pair in Indian art." |
| v. 16 | n | minor | "līlā … is the Purāṇa's word for all that Śiva does" overstated. | "a word this Purāṇa often uses of what Śiva does." |
| v. 17 | n | minor | "these are stray sorts" was stated flat. The establish log says "probably". | "probably stray sorts". |
| v. 18 | l | minor | "spoke to-the-lord, the-auspicious" let the nominative śivā (Satī) read as an epithet of the lord. | "spoke to-the-lord, [she,] Śivā." This follows published usage (Śivā). |
| v. 20 | n | minor | deva-deva-īśa was glossed "god of gods and lord", a dvandva reading of a tatpuruṣa. | "'lord of the gods of gods', a vocative heaping title on title". |
| v. 21 | n | minor | "suhṛd … also a kinsman" was an unsupported sense. | "a friend or well-wisher; Satī applies the word to her own family." |
| v. 29 | l, n | minor | This was a flagged doubt. l rendered yathā twice ("as, … he [is], as [is] thought"). There is one yathā, the correlative of tathā. | l: "as he [is], by-his-own-people's ill-words struck-in-the-vitals, [so it is] held." n: the draft's construal is kept, and mata "esteemed" ("as he, a man of standing, suffers") is added as an alternative. |
| v. 30 | i | minor | Śiva's speech (vv. 24–30) was never closed. | Added ” at the end of v. 30. |
| v. 30 | n | minor | This was a flagged doubt. The Bhāgavata parallel was stated as "a near twin". | Kept, as a hedged remark: "A verse very like this one stands in Śiva's warning to Satī in the Bhāgavata Purāṇa's telling of the story (book four); there the six are named …". See "Still uncertain". |
| v. 35 | n | minor | "Rudra, 'the roarer' or 'the howler' by the traditional derivation". rud is "to cry, weep, howl", not "roar". | "Rudra, the god's Vedic name, is traditionally derived from rud, 'to cry, howl'." |
| v. 37 | i | minor | "saddled" was invented. sajja is "ready, equipped". | "made ready for you". |
| v. 41 | n | minor | This was a flagged doubt. "the locative must mean 'on the occasion of' / 'on the way to'" was too certain, and the five faces were "by tradition" without saying whose. | "probably means". The faces are now "in Śaiva tradition … one of his five faces". i ("on the way to that sacrifice") is kept. |
| v. 43 | n | minor | gamane jagad-ambike was called a locative absolute. gamana is an action noun, not a participle. | It now says it is no true locative absolute: jagad-ambike stands for a genitive, "at the World-Mother's going". |
| v. 4 | i | style | "turned and spoke" and "always had her good at heart" added things not in the text. | "Satī spoke to Vijayā", "who had her good at heart". |
| vv. 13, 16, 40, 41, 42 | l | style | l had "gaṇas", while the published 001, 002 and 006 keep "troops" in l and "gaṇas" in i. | l harmonised to "troops" (i unchanged). |
| v. 21 | i | style | "the company such people keep, which makes love grow" was clumsy and hung loose. | "This, Mahādeva, is the way of those who love one another: they keep company together, / and the company they keep makes their love grow." |
| v. 25 | n | style | "read so under the house decision" is pipeline jargon in a reader's note. | "a blot joined to the e-stroke is read as part of it, not as an anusvāra (establish log)." This follows published practice. |
| v. 35 | n | style | "The epithets hint that he already knows how the visit will end" stated an interpretation as fact. | "perhaps hint". |
| v. 39 | n | style | "param-ātman" was mis-hyphenated. | "paramātman (parama-ātman)". |

## The drafter's flagged doubts, resolved

- **v. 4 sīmantayā bhūtām.** The note is kept: the l marks the words, the i passes over them, and the guess is labelled a guess. A conjecture (sāmanta-bhūtām, "being near") was considered and not added: it needs more than one change and would be an invented reading. Only i's additions were trimmed.
- **vv. 3/5 rohiṇyā āpṛcchya.** "With Rohiṇī, having taken leave" is kept. The argument from case is added to n (above).
- **v. 10.** This is revised to the participle reading. The Asiknī aside is cut (above).
- **v. 27 rīḍhā.** The lexicon claim is cut. The vrīḍā reading is kept (above).
- **v. 29.** The l is fixed and an alternative added. It is still awkward.
- **v. 30.** The construal is corrected (major). The Bhāgavata remark is kept but hedged.
- **v. 35.** The note is kept: vijñāta-akhila-dṛk is hedged ("perhaps"), and the Rudra derivation is corrected.
- **v. 38.** The note is kept. The two senses of satī (name and participle "being") and of yuktā are correctly given. i chooses "with her escort", and n gives the alternative.
- **v. 41.** Hedged (above).
- **v. 42 bālāntaḥ.** The note is kept: the word is marked obscure in l, left out of i, and no conjecture is offered. The puplubuḥ / pupluvuḥ note is correct.
- **Recalled background.** Gandhamādana (hedged), five faces (marked Śaiva tradition), Rudra (corrected), Goddess on Śiva's lap (trimmed to the lap), lunar mansions (marked general tradition), the Moon's chariot (cut), and the dhārā-gṛha (trimmed). Nandin as Śiva's bull is kept as fact: the text itself says so (v. 37 nandinam … vṛṣabham).

## Findings refused

- **"establish log" in reader notes.** Kept. The published 002–006 cite it throughout.
- **i names the Moon in v. 3, before the text does (v. 5).** Kept. l marks "[him]", n says the Moon is named only in v. 5, and i would be unreadable otherwise.
- **v. 17 i "my love" for su-prītyā (which goes with vada).** Kept. It carries the speaker's affection, and n gives the construction.
- **v. 24 i "my enemy above all others" for viśeṣataḥ.** Kept. It is within the range of "especially, pre-eminently".
- **v. 11 Kālikā "the Great Goddess born as Dakṣa's daughter".** Kept. It is the Satī Khaṇḍa's own premise, and the chapter itself calls her Kālikā, Śivā and Jagadambikā.
- **v. 32 sa-phala explanation.** Kept. It paraphrases the verse's own claim.
- **v. 43 bhuvana-traya "earth, sky and heaven in the usual reckoning".** Kept. It is already hedged.
- **Colophon aṣṭaviṃśa / aṣṭāviṃśa.** Kept. "the commoner form" is accurate.

## Still uncertain after review

v. 4 sīmantayā bhūtām (unconstrued). v. 10 satī (participle argued, the name not excluded). v. 27 rīḍhā (vrīḍā is probable). v. 29 sa yathā mataḥ. v. 30 (construal argued). v. 35 vijñātākhiladṛk. v. 41 yajane ("on the way to" is inferred from ch. 29's opening). v. 42 bālāntaḥ (obscure). The v. 30 Bhāgavata parallel (book 4) and its list of six rest on the reviewer's knowledge, not on a text opened in this run. The second pass, or the main session, should cut that last sentence of the v. 30 note if house rules do not admit recalled cross-text parallels.

## Pass 2

I checked all 254 gloss.json entries and the 8 `__broaden__` entries the glosser made against the text as it is used. For each entry I checked the reading (IAST, sandhi undone, compound members hyphenated, pausal first members), the lemma (real stem; verbs and participles by root; tad/yad, tvad/yuṣmad, mad/asmad), every case, number, gender, tense, mood and participle label against its ending, the misprint flags, and agreement with l and n as pass 1 left them. I also checked the published glossary (source/forms.json) for lemma conventions (mahat, bhagavat, tāḍ, a-jñā, vāk-). I checked the 84 known forms against their uses here, and re-read units.json once (every l/i/n, and every internal "v. N" reference mapped from unit index to śloka; all were right). Edits were made by script, with each old value asserted. `t` was left untouched and verified identical, l/i line counts equal t's, and the files were written with ensure_ascii=False, indent=1.

Totals: **28 changes (rows below): 1 major, 10 minor, 17 style.** In all, 29 gloss entries were changed, 4 broadenings added, 1 rewritten and 2 removed, and 3 units were changed.

### Changes

| File · key / unit | Severity | What was wrong | What was done |
|---|---|---|---|
| units v. 43 n, l · gloss जागदम्बिके | major | This was the glosser's flag. Pass 1's n called gamane jagad-ambike "two locatives side by side", and l had "at-the-World-Mother". ambike is not a locative of ambikā: that would be ambikāyām, and ambike is the vocative. The gloss said "voc." and the note said "loc.", so they contradicted each other. | n now says that gamane is locative but ambike is the vocative form, which the verse uses loosely beside gamane where a genitive is wanted ('at the World-Mother's going'), and that this is no locative absolute. l: "[of-]the-World-Mother". Gloss: ambikā names the voc. form and the regular locative, with the sense as in n. jagat gets the pausal sandhi (-t + a- → -d a-). |
| units v. 30 n | minor | This was pass 1's "Decision for you". The last sentence recalled a Bhāgavata parallel and gave its list of six (learning, austerity, wealth, beauty, youth, birth) from memory, not from any text opened in this run. | Cut, as the brief requires when there is a list recalled from memory. The note now ends "Śiva means Dakṣa." The verse's own vidyā-ādibhiḥ, 'learning and the rest', stays. |
| gloss · सती | minor | The entry gives only the name. In v. 38, su-bhūṣitā satī, the second satī is the present participle 'being' (n, l "being"). | Added: "the same form is also satī, 'being', the feminine present participle of as (nom. sg. f.)". |
| gloss · प्रयांतं | minor | "present participle prayānt-" gave an invented stem (as in 003 pass 2). | "present participle prayāt, strong stem prayānt-". |
| gloss · कथयामास | minor | The auxiliary āsa was glossed "did", which is the sense of kṛ (005 pass 2). "stem kathayā-" was also wrong: the stem is kathaya + -ām. | kath: "class-10 stem kathaya + -ām". as: "was (perf. 3rd sg. āsa, the auxiliary of the periphrastic perfect)". |
| gloss · यदुक्तं (v. 8) | minor | yat was labelled acc. sg. n. while uktam was nom.: yad uktaṃ śaśinā is passive, so yat is its subject. | "nom. sg. n., subject of the passive uktam". |
| gloss · मरणादधिकं (v. 26) | minor | adhikam was labelled acc. sg. n. It agrees with avamānam, which the gloss's own अवमानं labels acc. sg. m. | "acc. sg. m., agreeing with avamānam". |
| gloss · __broaden__ शिव | minor | "also nom. sg. in the speaker line 'Śiva said'" was pinned to one line, and the known entry already gives the nom. for exactly that use (the only use here). | Removed. |
| gloss · __broaden__ एवमुक्ता | minor | "here a true past participle …" was pinned by "here". | "also a true past participle, 'addressed, spoken to' (nom. sg. f.), not standing for uktvā". |
| gloss · __broaden__ तत्सर्वं (new) | minor | The known entry is nom. sg. n. only. In vv. 8, 20 and 33 it is the object (kathayāmāsa, kathaya, jñātum). | Added: "also acc. sg. n.: 'all that', the object". |
| gloss · __broaden__ विजया (new) | minor | The known entry calls Vijayā "a companion of Pārvatī", from the Gaṇeśa story. Here (vv. 6, 8) she is Satī's friend, and the novel विजयां already says so. | Added: "also the name of a friend of Satī". |
| gloss · __broaden__ प्राप (new) | style | The known entry is "obtained". v. 14 has prāpa śaṅkara-saṃnidhim (l "reached"). | Added: "also reached, arrived at". |
| gloss · __broaden__ देवो (new) | style | The known sandhi is "-o v-". Here it is devo maheśvaraḥ (m-). This follows the 006 precedent for यो. | Added: "-aḥ becomes -o before any voiced consonant (-o v-, -o m- …)". |
| gloss · __broaden__ इति | style | "also closes a quotation or thought" is not needed: the only standalone इति here is the colophon's, which "so ends" covers. The quoting iti is in sandhi tokens, glossed there. | Removed. |
| gloss · सखीभिःपरिवारिता | style | "causative-formed past participle" was garbled. | "past participle parivārita of the causative vāraya". |
| gloss · सीमंतया | style | "the printed instr. sg. f. is not a regular form" did not say why. | sīmanta is masculine, so the form, an instr. sg. f. in shape, is no regular form of it. It is still obscure and perhaps corrupt. |
| gloss · प्राणप्रियां, प्राणप्रिये, प्रियां, सखीप्रवरे | style | The adjectives were lemmatised by their feminine (priyā, pravarā). The file's own प्रवरां and महावीराश्शिवप्रियाः use pravara and priya, as do the published forms. priyā stays where it is the noun 'beloved' (प्रिये, स्वप्रिया, शिवप्रियायाः). | Lemmas `priya`, `pravara`, with the feminine form named in the gloss. |
| gloss · नौ | style | The dual had lemma mad/asmad. The house gives singulars mad/asmad and non-singulars asmad (002, 006; published वयं, नः, अस्माभिः). | Lemma `asmad`. |
| gloss · वचोभिस्सा | style | The sandhi -iḥ + s- → -is s- was put on sā. It belongs to vacobhiḥ. | Moved. |
| gloss · त्वरितं | style | Lemma `tvarita`, while the file's त्वरिता uses the root (participles by root). | Lemma `tvar`, "past participle tvarita; adverbial acc. sg. n." |
| gloss · सुमध्यंमे | style | The reading `sumadhyame` did not hyphenate, though n writes su-madhyamā. There was one morph for two members. | Reading `su-madhyame`. Morphs su + madhyama ('waist'; voc. sg. f. of the bahuvrīhi su-madhyamā). The misprint flag was kept. |
| gloss · सांजलिस्सुप्रणम्याशु | style | The reading `su pra-ṇamya` wrote su apart and hyphenated the gerund's preverb, unlike every other gerund here (āpṛcchya, vimṛśya, āruhya). | `su-praṇamya`. su is "first member, set before the gerund". |
| gloss · महान्, महानस्ति, महानासीद्यजने · भगवान् | style | The lemmas were `mahant` and `bhagavant`. The published glossary uses mahat (19×, mahant 2×) and bhagavat, and n uses bhagavat. | `mahat`, `bhagavat`. |
| gloss · दक्षवागिषुहृद्विद्धो | style | The reading `dakṣa-vāg-iṣu-hṛd-viddhaḥ` kept sandhi forms of the first members, against the house pausal rule (published vāk-vādaḥ). | `dakṣa-vāk-iṣu-hṛt-viddhaḥ`, with -k + i- → -g i- and -t + v- → -d v- in the morphs. n keeps its expository spelling. |
| gloss · दुरुक्तिभिर्…, तद्विधा, दुष्टकारिणा, पूरितं | style | Lemmas were not real stems or roots: `marma` (stem marman), `vidhā` for the adjectival final -vidha (the file's तद्विधः has vidha), `duṣṭa` (a participle, so by root duṣ), `pūr` (003 pass 2: pṝ, causative past participle pūrita). | `marman` ("first member, marma-"), `vidha`, `duṣ`, `pṝ`. |
| gloss · षड्भिरसदन्यैस्सतां, सद्वस्त्राभरणानि, तस्माच्चाद्यैव | style | Sandhi was missing for pausal asat- / sat- before a- / v-, and for ca + adya. | "-t + a- → -d a-", "-t + v- → -d v-", "a + a → ā". |
| units v. 33 n | style | "(printed tasmāccādyaiva: t + c → c c; a + e → ai)" left out ca + adya. | "a + a → ā" added. |

### Checked and left as they are
- **The other broadenings.** तत्र 'in that matter' (v. 11), गंतव्यं impersonal (v. 28), भव voc. of Bhava (v. 33), महेश्वर voc. (v. 34) and शिवा 'Satī, the Goddess as Śiva's consort' (v. 18) are each correct, general and needed.
- **Misprint flags.** सभामंध्ये, सुमध्यंमे, रीढा (vrīḍā probable, as n), पुप्लुबुः (b for v), जागदम्बिके (jaga-), सीमंतया (obscure), बालांतः (obscure), अवश्यकम् (āvaśyaka), प्रीतिवर्द्धिनीम् (doubled d) and the missing avagrahas (चन्द्रोयं, गतोपींद्रो, ह्यर्दितोपि, शंभोखिलेश्वरः, अनाहूतोसि, पितुर्मेद्य, नामाष्टविंशोध्यायः) each agree with n and the establish log.
- **Pronouns and participles.** tvad/yuṣmad and mad/asmad are used for singulars throughout. Participles are by root (gam, vac, sthā caus., pra-mud, sam-ava-i, vyadh, muh, vṛj, ā-hvā, han, sam-yuj, anu-i, sam-anu-i, bhūṣ, prī, yu, yuj).
- **Labels that agree with n.** These all agree with n: rohiṇyā āpṛcchya (instr.), kutaḥ satī (participle), nau (dual), vismṛtā with active sense, dhāma acc., mahā-līlaḥ bahuvrīhi, satyāḥ / śiva-priyāyāḥ gen., śivayoḥ gen. du., ṣaṣṭi-sahasrāṇi, avaśyakam nom., mahā-rāja-upacārāṇi nom./acc. (object in v. 37, subject in v. 39), and dvitīye with satī-khaṇḍe.
- **The other known forms.** Each covers its uses here apart from the broadenings above: तस्य, ते, तेन, तं, सा, स (sa tvam), गणाः, मे, यथा, स्थापयित्वा, कृतः, वचः, महेश्वरः, शिवं, चापि.

### Findings refused
- **Lemma `jñā` for तत्राज्ञात्वा (a-jñā is not a root; 006 pass 2 changed a-pūj).** Refused. The published glossary has a-jñā for the same form (प्रभोर्वाक्यमज्ञात्वा…), so the entry stays consistent with it.
- **Reading `ut jaguḥ` (pausal) for उज्जगुः.** Refused. ud is the preverb's citation form, the preverb is written apart as house style requires, and the sandhi is given. It is not wrong.
- **Lemma `taḍ` for tāḍita.** Refused. The published glossary uses tāḍ throughout (ताडितस्तेन, ताडयामास, ताड्यतां).
- **Drop the known गंतव्यं's "'where is it to be gone?'".** Refused. It is a published entry. The broadening now adds the impersonal sense.

### Coverage
A script found every whitespace token of every t in units.json (418 tokens) as a key in gloss.json, known-forms.json or source/forms.json. None is missing. gloss.json keys equal novel-forms.json (254). Every `__broaden__` key is a known form. l and i line counts equal t's.
