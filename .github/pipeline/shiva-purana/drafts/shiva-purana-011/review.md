# Review, pass 1: shiva-purana-011 (Rudra Saṃhitā, Satī Khaṇḍa 30, सतीदेहत्यागोपद्रववर्णनं)

I checked all 34 units (31 ślokas, 2 speaker lines, colophon) against the packet text. For each I checked: Sanskrit → l word by word; l ↔ i; the English of i; every grammatical label and claim in every note; the internal cross-references by śloka (vv. 6, 15, 21, 27, 28, 30, all correct); and the quotation marks in i (one speech, vv. 10–14, which opens and closes; the quote in v. 17 is closed). I checked the colophon's claims against the published 010: its colophon has सतीखंडे and no सत्युपाख्याने, so both claims are correct. Bhṛgu's presence at the sacrifice is in drafts 007/008. The Bhāgavata remark at v. 4 is a single hedged sentence with no quotation, and it was kept. No published translation was opened.

Edits were made by a script (/tmp/rv011/edit.py). It uses string replacements, each asserted unique. It asserts that t is unchanged and that l/i line counts equal t's. It writes with ensure_ascii=False, indent=1. gloss.json was not touched.

Totals: **18 changes (rows): 1 major, 13 minor, 4 style.**

## Changes

| Unit | Field | Severity | What was wrong | What was done |
|---|---|---|---|---|
| v. 22 | l, i, n | major | The note "corrected" मुदातिष्ठन् to hantum udatiṣṭhan (claiming m written twice, "the same phrase as v. 15"). But that would also need the print's long ā shortened, and the printed words parse: hantum mudā atiṣṭhan, 'stood gladly to kill'. l/i followed the conjecture ("rose up"). krodhitam was also given an active sense ("who had stirred their wrath"), which a causative past participle does not have. | l: "the-enraged, to-kill gladly stood-[ready]". i: "stood eager, weapons raised, to kill Dakṣa in his wrath." n: the print's reading comes first, the v. 15 slip is given as a possibility with what it needs, and krodhita is labelled as the causative past participle 'enraged' (the active sense only as a loose reading). |
| v. 5 | l, i, n | minor | sthitam (a past participle) was rendered as an action, "fixed [it]" / "held it in her breast". The natural parse is urasi sthitam, '(the breath) standing in the breast', the object of anayat, with dhiyā going with anayat. | l, i, and n were rebuilt on that parse ("led the breath that now rested in her breast up to the space between her brows"). |
| v. 6 | n | minor | jihāsatī was labelled the feminine present participle without noting that the regular form is jihāsantī. | The irregularity is now noted. |
| v. 6 | l, i, n | minor | gātre is singular ('body'), but l/i said "limbs". i also dropped vāyu-śuciḥ entirely. | "body" in l, i, and n. i now has "made pure by the breath". |
| v. 8 | n | minor | The note asserted that tad-agni "is the fire of her yogic concentration, not the sacrificial fire". This is an interpretation. | Hedged: "most naturally … though the text does not say so". |
| v. 10 | n | minor | ahāt was called "an irregular past of hā … of a kind Purāṇic Sanskrit allows". That claim is unsupported. | The note now says it is not a form the grammars give. It would be an analogical root aorist (like adāt, asthāt) and is not found in the aids. The reading is called a judgement on a faint glyph and an unattested form, and the sense is said to be secure from the context. |
| v. 12 | l | minor | satām (genitive) was rendered "from-the-good". | "of-the-good". |
| v. 12 | n | minor | The note said the avagraha "marks the a of abhūt", which implied an elision. In fact the visarga drops and no sound is lost. | Rephrased. |
| v. 14 | l, i, n | minor | i ("it is his offence that brought her to her death") read the printed no as nothing, while l had "not [?]". l and i disagreed. | i: "she went to her death through no fault of her own" (na aparādhataḥ, keeping every printed word). l: "not [?] through-[her]-offence [?]". n: both readings (na / naḥ) are set out plainly, and the convoluted third reading was cut. |
| v. 15 | n | minor | satyāḥ was said to lose its visarga "before the vowel". The next word is dṛṣṭvā (a voiced d). | Corrected. |
| v. 16 | n | minor | rasa = 6 is a numerical-word usage of dates and technical verse. The note did not say that it is rare in narrative, and "That fits v. 21" overstated the case. | Hedge added. Now reads "would agree with". |
| v. 23 | n | minor | yajña-ghna was asserted to be "the name for the demons who wreck sacrifices". That is unsupported. | Reworded to the compound's sense, with the interpretation hedged. |
| v. 27 | n | minor | "the rout is … part of his design" was stated as fact. | "the text presents the rout …". |
| v. 30 | n | minor | "they foresee Śiva's answer" was stated as fact. | "presumably Śiva's answer". |
| v. 11 | n | style | The note wrote prajāḥ and then said the print has the singular. | Now cites prajā as printed. |
| v. 13 | n | style | "whose heart is hard to bear, i.e. intolerant" was a leap. | "of an intolerable heart (durmarṣa, 'hard to bear'), most likely 'harsh, unforgiving'". |
| v. 15 | n | style | tat-pārṣadāḥ: 'her attendants' is also possible. | Alternative added. |
| v. 17 / v. 26 | n / i | style | v. 17: न इति (visarga dropped) was not explained. v. 26: i "driven off without a fight" supplied a verb and a sense that ayatna-yānāḥ does not give. | v. 17: note added. v. 26: i is now "gave way without a struggle". |

## Findings refused (kept as drafted)
- v. 4: the Bhāgavata sentence is already a single hedged line with no quotation or wording.
- v. 9: the note's claim of "eighteen syllables" was counted and is correct.
- v. 10: अहादसून् was kept as ahāt asūn rather than emended to dakṣa-sūḥ. The log's suggestion needs more letters than the print has, and v. 15's asu-tyāga supports asūn.
- v. 11: yat-putrasya was left out of i, with [?] in l. No better parse was found.
- v. 16: "sixty thousand" stays in i. The note carries the doubt.
- v. 23: juhot (the augmentless imperfect of hu, t → n before m) is correct.
- v. 18: prāpan is the a-aorist 3 pl. of āp, which is correct.
- v. 26: uśadbhiḥ (participle of vaś) is correct.
- v. 27: mahāśaktayā is handled correctly. (It could also be a bahuvrīhi describing icchā, which does not change the sense, so it was not added.)

## Doubts the gloss should reflect
- अहादसून्: ahāt (a conjectural analogical aorist of hā, unattested) + asūn. Mark it uncertain.
- रसायुतमिता: rasa as the number word 'six' is a conjecture. daśāyuta is the log's alternative.
- मुदातिष्ठन्नुदायुधाः: mudā + atiṣṭhan + ud-āyudhāḥ, as printed. Do not gloss it as udatiṣṭhan.
- नोऽपराधतः: na (or naḥ) + aparādhataḥ.
- जिहासती: an irregular feminine (regular jihāsantī). क्रोधितं: the causative past participle 'enraged'.
- अनात्म्यं, अयत्नयानाः: rare; the senses are tentative. ब्रह्मधृक्: for brahma-dhruk. महाशक्तया: for mahāśaktyā.

## Pass 2

I checked all 169 gloss.json entries in text order against the text as pass 1 left it, along with the glosser's 6 `__broaden__` entries. For each entry I checked the reading, the lemma, every label against its ending, the misprint flags, and agreement with l and n. The glosser worked from the pre-review draft, so I checked every pass-1 doubt in particular. A script paired every final-sound sandhi note with the token that actually follows at each use (19 notes). I checked all 76 known forms (identical to source/forms.json) against every use here. No gloss key of this part is already in source/forms.json, so nothing needed merging. units.json was re-read once. Edits were made by script (/tmp/rv011b/edit.py), each replacement asserted unique. The script asserts that t is unchanged and that l/i line counts equal t's. It writes with ensure_ascii=False, indent=1.

Totals: **18 changes (rows): 1 major, 9 minor, 8 style.** In all, 22 gloss entries were changed (one rewritten whole), 5 broadenings added and 3 reworded. units.json: 3 notes (vv. 3, 14, 22).

### Changes

| File · key / unit | Severity | What was wrong | What was done |
|---|---|---|---|
| gloss · मुदातिष्ठन्नुदायुधाः (v. 22) | major | It glossed pass 1's rejected conjecture: reading `udatiṣṭhan ud-āyudhāḥ`, with "the printed leading mu- repeats the -m of hantum". That contradicts l, i and n. | Rewritten as printed: mudā atiṣṭhan ud-āyudhāḥ (mud, instr. 'gladly'; sthā impf. 3 pl. with the infinitive). udatiṣṭhan is kept only as a possible slip, with what it needs. |
| gloss · अहादसून् (v. 10) | minor | ahāt was called an "irregular past" as if it were an established form. | The reading now says it is uncertain. The gloss says it is taken as an analogical root aorist (like adāt, asthāt), not given by the grammars (ahāsīt), and marked uncertain. |
| gloss · क्रोधितं; units v. 22 n | minor | The gloss gave "or 'the one who angered them'". n kept the same active sense "taken loosely". A causative past participle cannot have it. | gloss: 'enraged, made angry' only. n: the loose reading is removed, and it now says the form is passive in sense. |
| gloss · नोऽपराधतः; units v. 14 n | minor | The gloss read naḥ, with na only as a "loose" alternative. i/l take na. n did not say that नोऽ is the sandhi of naḥ (na + a- gives nā-). | The reading is now "na aparādhataḥ (or naḥ …)". The gloss gives na as the translation's reading and notes that the printed join belongs to naḥ. n has a clause saying the same. |
| gloss · शुचिः (v. 3), वायुशुचिर्धारणं (v. 6) | minor | शुचिः: "visarga before d-". It stands at the half-verse end, pausal, and -iḥ before d- would be -ir. In वायुशुचिर्धारणं, "visarga before dh-" is said of a printed -r. | "pausal at the half-verse end"; "-iḥ + dh- → -ir dh-". |
| gloss · दृङ्निमील्य; units v. 3 n | minor | dṛk was labelled "nom. sg. f.", but it is the object of nimīlya. The accusative is dṛśam. | Gloss and n: the nominative or bare stem form, standing loosely for the object. |
| gloss · दक्षकोपाज्जिहासती (v. 6) | minor | jihāsatī was given as a regular form. n (pass 1) notes that the regular feminine is jihāsantī. | Irregularity noted. |
| gloss · त्वनात्म्यं, सुमहदस्यदक्षस्य (v. 11) | minor | anātmyam and mahat were "nom. sg. n.". They are the object of paśyata. | "acc. sg. n.". |
| gloss · द्विमनाऽभूत्सा (v. 12) | minor | "-āḥ + a- → -ā 'a-" implied an elision, against n (no sound lost). manas was also labelled "nom. sg. m./f." for Satī. | "-ā a-, the visarga dropped; the avagraha marks no elision"; "nom. sg. f.". |
| gloss · __broaden__ स्थितं, स्थिता, ऋषयो, जातो (new) | minor | The known entries do not cover the uses here. स्थितं is only "impersonal nom. sg. n.", but in v. 5 urasi sthitam agrees with the breath. स्थिता has only "sthitāḥ + a-", but v. 16 has g-. ऋषयो has only "+ h-", but v. 28 has d-. जातो has only "+ g-", but v. 31 has d-. | Added general broadenings: adjectival acc. sg. m. / nom.-acc. n.; "-āḥ lost before any voiced sound"; "-aḥ → -o before any voiced consonant" (×2). |
| gloss · __broaden__ शृण्वतां (new) | style | The known entry says "genitive absolute". In v. 24 it is a plain genitive with roma-harṣaṇam. | Added: "also a plain genitive". |
| gloss · __broaden__ न, भवे, हता | style | न said "the visarga is not printed", but it is dropped by rule before the i of iti. भवे's addition did not name the reading (the known entry's reading is bhavet). हता's "before v-" was pinned to one line. | Reworded to be general and exact. |
| gloss · न्यषेधत्समुद्यताम् | style | Lemma `ni-sidh`. The house form (published) and n use ni-ṣidh. | `ni-ṣidh`. |
| gloss · वृषध्वजप्रियाऽभीक्ष्णं | style | Lemma `priyā`. This file's प्रिया and most published entries use priya. | `priya`, with "nom. sg. f. priyā". |
| gloss · किमभूत्तत्र, केचित्तत्र | style | "-t kept before t-" was put on tatra. | Moved to the word that ends in -t (abhūt, cit). |
| gloss · हतकल्मषतद्देहः | style | The whole compound was called a bahuvrīhi. | hata-kalmaṣa is the bahuvrīhi, and it qualifies tat-deha. |
| gloss · प्रापन् | style | "aorist-type form". | "a-aorist 3rd pl. of āp with pra" (as pass 1). |
| gloss · धिक्धिक् | style | The gloss did not say that the print keeps k before dh- (regularly dhig dhik). The log confirms both virāmas. | Noted. |

### Checked and left as they are
- **Pass-1 doubts**: रसायुतमिता is flagged as unsure, with daśāyuta. The extra rasāyuta-mitāḥ (mā) alternative is harmless and was kept. अनात्म्यं and अयत्नयानाः are tentative. ब्रह्मधृक् is flagged for -dhruk. महाशक्तया is flagged for -śaktyā.
- **Misprint flags**: जलमाचंम्य, संमाविशत्, अंनिंदिता, दंग्धे, योगमार्गंनिविष्टधीः, जुहोन्मुने, विश्वेश्विनौ, सोद्भुत, मुनयोन्येपि, सुरविष्ण्वादयोभूवन्, अहोद्य. Each agrees with n and the establish log.
- **Sandhi**: all 19 final-sound notes now agree with the next token (प्रजा before y-, रसायुतमिता before r-, गणानाशाऽवशिष्टा before y-, प्रमथा before u-, and the rest).
- **The glosser's broadenings** सत्या (gen.), महता (instr. m.) and क्रुद्धा (nom. pl. m., before u-) are correct and general.
- **The other known forms** cover their uses: ते, तं, स (before p-, m-, covered by "before any consonant"), देवा, यज्ञो, महात्मनः, समं, नाम, मुहुर्मुहुः and the rest.

### Findings refused
- **Note that prārthayantaḥ / mantrayantaḥ are active forms of verbs usually middle.** Refused. Both active forms occur in epic usage, and the labels are not wrong.
- **aho adya (अहोद्य): aho is pragṛhya, so elision is irregular.** Refused. The gloss describes the print, and n already deals with the glyph.
- **units.json**: one more full read (l, i, n, the "v. N" references) found nothing beyond the three notes above.

### Coverage
A script found every whitespace token of every t in units.json (266 tokens, 245 distinct) as a key in gloss.json, known-forms.json or source/forms.json, with none missing. gloss.json keys equal novel-forms.json exactly (169). All 11 `__broaden__` keys are known forms used in this text. t is unchanged, and l/i line counts equal t's. Build, validate and publish were not run (the main session builds).
