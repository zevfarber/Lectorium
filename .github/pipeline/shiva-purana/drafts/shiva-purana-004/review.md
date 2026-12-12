# Review, pass 1: shiva-purana-004 (Rudra Saṃhitā, Kumāra Khaṇḍa 16, गणेशयुद्धगणेशशिरश्छेदनवर्णनं)

I checked all 39 units against the packet text. The checks covered every word from Sanskrit to l, l against i, the English of i, every grammatical label in every note, quotation marks across speeches with no speaker line, and line counts. I also checked every cross-reference: those to ch. 15 against source/established/shiva-purana-003.json (jahi v. 72; the Śaktis vv. 45–48; the parigha v. 14; samutsavam v. 66), and those to the pilot (ch. 13: yaṣṭi v. 27, prītitaḥ v. 1, bhavācārarataḥ at the chapter's end). All of them hold except as listed below. No published translation was opened. Edits were made by script, with assertions on exact strings. `t` is untouched (verified against a copy). The l and i line counts equal those of t. The JSON is written with ensure_ascii=False, indent=1.

Totals: **26 changes: 1 major, 18 minor, 7 style.** Units are cited by verse number (unit index = verse; unit 0 is the speaker line).

## Changes

| Unit | Field | Severity | What was wrong | What was done |
|---|---|---|---|---|
| v. 21 | i, n | major | The note stated as fact that "Śiva has ten arms, as in his five-faced form", and i said "with the other five". The text says only that five hands were struck and that he took the trident with five. The ten arms were the drafter's gloss. | i: "and with five he took up his trident again". n: the text implies at least ten arms without saying so. A five-faced, ten-armed Śiva is described as a familiar image of the wider tradition, not as this text's statement. |
| v. 5 | i, n | minor | i and n favoured "the two Śaktis" as the givers of his strength (śakti-datta-mahābala). But the Śaktis hand over their strength only in v. 14, and the boy is called śakti-suta in v. 11. | i: "a hero whose great strength was Śakti's gift". n gives both readings and says the order of events favours the Goddess here. vv. 23 and 14 are unchanged (after v. 14 the Śaktis fit). |
| v. 8 | l | minor | i quotes Śiva's resolve, but l did not. The pilot quotes speech in l as well. | Quotes added in l. |
| v. 10 | n | minor | "sarve is printed without the anusvāra" suggests an anusvāra was expected. sarve is the regular nom. pl. m. here. The establish-log point (a mark read as the repha hook) is not a reader's problem. | Sentence removed. |
| v. 11 | n | minor | "-tas for an instrumental, a loose use common in this text" was not verified. | Replaced with a verified parallel: "a loose use of later Sanskrit (compare prītitaḥ, 'with affection', in ch. 13, v. 1)". |
| v. 12 | l | minor | Viṣṇu's unmarked speech was quoted in i but not in l. | Quotes added in l. |
| v. 13 | n | minor | "the avagraha marks the a swallowed by prāpya" is wrong sandhi: prāpya + abhavat is a + a → ā (a merger, not an elision). | It now says this, and that the avagraha marks where the a of abhavat merged. |
| v. 14 | i | minor | līnam was rendered twice ("withdrew … and were absorbed"). "in him" is not in the text. "so engaged" blurs tathāvidham, which n explains as "bent on delusion". | "Then the two Śaktis, seeing Hari bent on his deception, / gave their strength to Gaṇeśa, sage, and melted away." |
| v. 14 | n | minor | The description of the Śaktis said one "swallowed the gods' weapons". Ch. 15 vv. 46–48 say she took them into her mouth (svamukhe) and hurled them back. Nor does the note say whether līna means "into Gaṇeśa". | The description is corrected to the text. The note now says the text does not say what they melted into. |
| v. 17 | n | minor | "this is the trick (chala) of v. 8" is over-interpretation. The trick fails here, because the boy sees Śiva coming (v. 18). It succeeds only in v. 34. | Reworded to say Śiva looks for the chance the trick needs, that it fails here, and that it succeeds in v. 34. |
| v. 18 | i, n | minor | Flagged doubt, nijam. i supplied "his own lord". n asserted that the boy "does not know" Śiva is his mother's husband. That is unverified (he names Śiva and Pārvatī together in ch. 15 v. 4). | i: "bent on killing his own", which keeps the Sanskrit's ambiguity. n sets out both construals (his own lord / his own son) and drops the unverified claim. |
| v. 19 | n | minor | Flagged doubt, śaktyā. n and l/i took "spear" without saying it is uncertain. No spear has been named in the fight (staff, club). | l and i keep the spear, because the blow knocks the trident from Śiva's hand. n now says "with (his) might" is possible and that the reading is a choice. |
| v. 20 | n | minor | "Divided sa dūtikaḥ it would be 'he, with a messenger (woman)'" conflated two parses. sa dūtikaḥ is "he, a messenger". "With a (female) messenger" needs the bahuvrīhi sa-dūtika (dūtikā). | n now gives the bahuvrīhi parse correctly. The word is still marked obscure, and l keeps (?). |
| v. 27 | l | minor | The quotation opened in v. 25's l (Viṣṇu's praise, vv. 25–27) was never closed. | ” added at the end of l. |
| v. 28 | n | minor | Wrong label: saṃbruvate was called "the dative of the present middle participle". bruvat is the active participle (the middle is bruvāṇa). | "the dative of the present active participle saṃbruvat (sam-brū)". |
| v. 29 | n | minor | Flagged doubt. "which, the Śiva Purāṇa tells elsewhere, Śiva gave him" was unverified as a claim about this Purāṇa. | Hedged as general tradition: "in Śaiva tradition it is Śiva's gift to him, won by his worship". |
| v. 30 | n | minor | It said viphalīkṛtaḥ (m.) stands "against the neuter khaṇḍam". But the note itself says khaṇḍa is also masculine, and khaṇḍam (acc.) can be m. as well as n. So there is no discord. | Reworded: the participle agrees with khaṇḍa as masculine (or the writer has the parigha in mind). |
| v. 34 | l, i, n | minor | Flagged doubt, uttare. i said "came up from the north", but a locative cannot be "from". l and i committed to the reading although n listed alternatives. | l: "in-the-north (?)". i: "came in on the north side". n marks uttare as uncertain, adds "upper", and notes that tathottare may hide another phrase. |
| v. 37 | i | minor | Flagged doubt. "the sage only does what he has in mind": "only" is invented, and it pushed the reading that Nārada acts on his own whim, which n calls the less likely one. | "the sage carries out what is in his mind". "his" leaves open whether the mind is Śiva's or Nārada's, as n has it. A sentence is added to n saying so. |
| v. 3 | i | style | "for Śiva's gracious eye was on them" turned an attributive participle into a cause. | "with Śiva's gracious eye upon them". |
| v. 9 | i | style | "came on into the battle again": "again" is not in the text (n infers a return, which is fine in n). | "and when Viṣṇu then came into the battle". |
| v. 10 | i | style | "and rejoiced" lost cakrur utsavam, "made a festival", which n and v. 35's n ("no festival now") rely on. | "and made a festival". |
| v. 12 | n | style | "(vinā takes the accusative)" was incomplete. "here the blind fury" stated an interpretation of tāmasa flatly. | "(vinā takes the accusative, as here, or the instrumental)". "here perhaps the blind fury". |
| v. 19 | n | style | A typo in the printed form: "-pa-dāṃbujam". | "-padāṃbujam". |
| v. 25 | n | style | "i.e. what a fellow!" was too colloquial for the house register. | "i.e. fortunate, admirable". |
| v. 37 | n | style | "the avagraha … marks the swallowed a" had the same sandhi imprecision as v. 13 (uktā + antarhitaḥ, ā + a → ā). | "marks the a of antarhitaḥ merged into the long ā". |

## The drafter's flagged doubts, resolved

- **v. 4 महादेव्यायुधो.** Kept. The note already gives both readings (mahādevī-āyudha / a misprint for mahā-divya-āyudha), and l marks (?). I considered "Mahādeva's weapon" (Viṣṇu as Śiva's arrow at Tripura). It needs two changes to the print, so I did not add it.
- **v. 6 viṣṇunā / tena.** Kept. An instrumental of accompaniment without saha is loose but possible, and it is the only construal that does not make Viṣṇu beat the gods. The note explains it, and i ("and Viṣṇu with them") is faithful to it.
- **v. 11 वीरगत्यो, pūjayām āsa.** Kept. vīragatyā is assumed and said to be assumed, and l keeps (?). "periphrastic perfect of pūjaya" is right (pūj, class 10). Both the ironic and the straight reading of "honoured" are hedged in n, and i ("paid his respects") keeps both open. Only the -tas remark changed (above).
- **v. 14.** Revised (above). The plural abhavan with dvayam, by sense, is kept.
- **v. 18 nijam.** Revised (above).
- **v. 19 śaktyā.** Hedged (above).
- **v. 20 सदूतिकस्तं.** The parse was corrected (above). It is still obscure. I tried a conjecture, sa dhūrjaṭis (Dhūrjaṭi = Śiva; the metre fits). It is graphically too far from the print to offer, so it was not added.
- **v. 21 ten hands.** Hedged (above, major).
- **v. 29 the discus.** Hedged as tradition (above).
- **v. 34 uttare.** Hedged (above).
- **v. 36 सर्वे for सर्वं.** The note is correct: the masc. pl. does not go with niveditam, and the sense needs sarvam. l shows "(sarve)", and i has "everything". Kept.
- **v. 37.** The construal is kept as uncertain. i was adjusted (above).
- **Unmarked speeches, vv. 12, 22, 25–27.** All three speakers are identified in n (Viṣṇu, Śiva, Viṣṇu) and quoted in i. The missing quotes in l for v. 12 (and v. 8, Śiva's resolve) and the unclosed quote in v. 27 l are fixed. v. 36 (Nārada's one-line speech) was already quoted in both.

## Findings refused

- **v. 2 "absolutive of the denominative sam-mantraya".** mantraya is a class-10 / denominative stem. Whitney lists it as a denominative. Kept.
- **v. 3 yuyudhuḥ "active … the epics use both".** Correct. Kept.
- **v. 7 the astonishment "part of his play".** It is interpretive, but the chapter itself marks Śiva's feelings as play (v. 22 bhavācārī, v. 37 avikārī). Kept.
- **v. 22 i "my gaṇas".** "my" is supplied, but Śiva speaks of his own host. Kept.
- **v. 26 the gender of devatāḥ with bahavaḥ / dṛṣṭāḥ.** Correct as stated. Kept.
- **v. 33 aviṣahya, a negative absolutive.** It is attested, and the alternative (gerundive) is named. Kept.
- **The colophon "glorious Purāṇa of Śiva" (no "Great").** This follows the print (श्रीशिवपुराणे), and n says so. Kept.

## Still uncertain after review
v. 4 mahādevyāyudhaḥ; v. 6 the instrumental viṣṇunā; v. 11 vīragatyo; v. 14 what the Śaktis melt into; v. 18 nijam; v. 19 śaktyā (spear or might); v. 20 sadūtikaḥ (unsolved); v. 34 uttare; v. 37 line 2.

## Pass 2

I checked all 231 gloss.json entries and the `__broaden__` entries against the text as it is used. For each entry I checked the reading (IAST, sandhi undone, compound members hyphenated, tat/yat), the lemma, and every label against its ending and against l and n as pass 1 revised them. I also checked all 58 known-forms entries against their uses here, to find any that need broadening, and re-read units.json once more. Edits were made by script with assertions on exact strings. `units.json` is unchanged. ensure_ascii=False, indent=1.

Totals: **13 changes: 0 major, 6 minor, 7 style** (a row may cover several entries). Coverage: all 346 whitespace tokens of t are keys in gloss.json, known-forms.json or source/forms.json. l/i line counts equal t's.

### Changes

| File · key / unit | Severity | What was wrong | What was done |
|---|---|---|---|
| gloss · पूजयामास, वंचयामास | minor | Each periphrastic perfect had one morph for two words (reading `pūjayām āsa`). pūjaya was also called a "causative stem", but it is the class-10 stem of pūj, as pass 1 notes in v. 11. | Split into two morphs, as in the pilot (स्थापयामास: sthā + as) and in 003 (लोडयामास): pūj / vañc ("class-10 stem pūjaya" / "causative stem vañcaya" + -ām) + `as` ("perf. 3rd sg. āsa, the auxiliary"). 002's single-morph ताडयामास is the outlier. It was not touched (another part's file). |
| gloss · पिनाकं | minor | "(acc. sg.)" with no gender. | "acc. sg. m.; the word is m. or n., and tam marks it m. here" (MW: pināka m. n.). |
| gloss · सदूतिकस्तं (tad), तमप्यपातयद्भूमौ (tad) | minor | tam was glossed "him". In v. 20 it is "that (famous)" with pinākam (n, i "his famous bow"). In v. 21 it is the bow (l "That too"). | "that (acc. sg. m., with pinākam …)"; "that, it (acc. sg. m.: the bow …)". |
| gloss · __broaden__ तेन, तं, युद्धं (new) | minor | The known entries did not cover the uses here. tena cakreṇa (v. 29) is instr. n. "that". prahāraṃ tam (v. 33) is "that" with a noun. yuddhaṃ kṛtvā (v. 7) is acc., but the entry is "nom. sg. n." only. | Added general senses: "also instr. sg. n.; with a noun, 'with / by that …'"; "with a masculine noun, 'that'"; "also acc. sg. n.". |
| gloss · __broaden__ स (new) | minor | The known entry gives only "-aḥ lost before h-". Here sa stands before d-, g-, c- and bh- (vv. 18, 19, 28, 33). | Added: "saḥ loses its visarga before any consonant (sa)". |
| gloss · __broaden__ तथा | minor | "in that case" fits none of the uses here (vv. 14, 21: "then"; v. 26: "likewise", already covered). | "then, and so (a connective)". |
| gloss · महोत्साहाश्शिवसद्दृष्टिलोकिताः | style | A participle was lemmatised as its stem `lokita`. | Lemma `lok` (verbs by root, as 002 pass 2). The sat sandhi was written in the house form (-t + d- → -d d-). |
| gloss · तद्गतिम्, एकतस्तन्मुखं, एतदंतरमासाद्य, त्वद्वाचा | style | Readings kept the sandhi forms tad-, tan-, etad-, tvad- (and `ekatas`). 002 pass 2 and the published forms use pausal first members (tat-līlayā, mat-vākyam). | `tat-gatim`, `ekataḥ tat-mukham`, `etat-antaram`, `tvat-vācā`, with the sandhi given in the morph. |
| gloss · तेजोरूपशौर्यगुणादिभिः, शंभुर्मनोगतिकरो | style | The readings `tejas-` and `mano-` were not uniform with the file's own `śiraḥ-chedana` (colophon), and mano- is not sandhi undone. | `tejaḥ-`, `manaḥ-`, with "-aḥ → -o before r- / g-". |
| gloss · संब्रुवतेऽमुष्मै | style | The reading hyphenated the preverb of a participle (`saṃ-bruvate`), unlike every other participle here (vyavasthita, saṃlīne). "(printed saṃbruvate)" said nothing. | `saṃbruvate`; the remark was removed. |
| gloss · संमंत्र्य, सुसंमंत्र्य, संजातमधुना, संलीने, शंकरोप्याजगाम, शक्तिदत्तबलान्वितः | style | Lemmas did not follow the published glossary: `saṃ-` for the preverb (published: sam-ci, sam-krudh, sam-ā-gam), the stem `saṃ-mantraya` for the root, `Śaṃkara` (published: Śaṅkara), `anv-i`. | `sam-mantr` (the gloss names the denominative stem mantraya, so it still agrees with v. 2 n), `sam-jan`, `sam-lī`, `Śaṅkara`, `anu-i`. |
| gloss · महेशानो | style | "-o before voiced b-": the next word begins with bh-. | "before bh-". |
| gloss · __broaden__ गता | style | The added text repeated "gone" in front of the old entry's "gone". | "also nom. pl. m. gatāḥ (-āḥ lost before a voiced sound)". |

### The glosser's flags, decided
- **Periphrastic perfects:** two morphs, following the pilot and 003 (above).
- **पिनाकं gender:** masculine here (above).
- **सदूतिकस्तं:** the gloss (obscure; perhaps the bahuvrīhi sa- + dūtikā; unresolved) agrees with v. 20 n and with l "(?)". Kept. Only tam was corrected.

### Checked and left as they are
- **नारद broadening** (voc. sg. m.): correct and needed. The known entry's reading `nāradaḥ` remains a nominative, and the broaden format cannot change that. The main session may want to look at it when it builds.
- **punar in readings** (भवेत्पुनर्गणानां, पुनर्वीर…): the published glossary writes `punar` (पुनरागत्य, पुनर्वदेत्). Kept.
- **Gaṇeśa unsplit** (गणेशायाभवन्मुने, गणेशो): the published glossary treats Gaṇeśa as one name (गणेशं, गणेश). Kept.
- **निरकृंतत "imperfect middle":** the form is middle (-ta), and kṛt has epic middle forms. This agrees with v. 34 n. Kept.
- **दशदिशो as a compound** (n writes daśa diśaḥ): both are possible, and l hyphenates. Kept.
- **balavattara, duḥkhatara as lemmas:** comparatives that MW lists. Kept.
- **known सर्वे "nom. pl. m."** in v. 36, where it is a misprint for sarvam: n and l give that. A broadening would pin the entry to a misprint, so none was added.
- All other entries: the readings, lemmas and labels hold against the endings, l and n.

### units.json
Re-read once: every l/i/n, the labels in the notes, and the quotation marks. Nothing was found that pass 1 missed. No change.

### Findings refused
- **Normalise 002's ताडयामास to two morphs.** Refused: it is another part's file. It is left for the main session.
