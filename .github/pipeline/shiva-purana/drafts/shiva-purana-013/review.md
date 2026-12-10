# Review: shiva-purana-013 (Rudra Saṃhitā, Satī Khaṇḍa 32, वीरभद्रोत्पत्तिशिवोपदेशवर्णनं)

## Pass 1

I checked all 68 units against the established text: 59 ślokas, 8 speaker lines and the colophon. `t` is identical to source/established/shiva-purana-013.json in every unit, and the script asserted this before writing. For each unit I checked:
- the Sanskrit against l, word by word;
- l against i, in sense and force;
- the English of i, for remembered phrasing;
- every grammatical label and claim in every note;
- every "v. N" cross-reference (all are correct);
- the l/i line counts.

I checked background claims against the published neighbours:
- 010 (ch. 29): no one showed Satī respect, for fear of Dakṣa.
- 011 (ch. 30): Satī's yogic death, the gaṇas wounding themselves, the twenty thousand dead, Bhṛgu's yajus and the Ṛbhus.
- 012 (ch. 31): avocat in v. 1, kiṃcin no in v. 4, maṅgalāyāḥ in v. 5, akārṣuḥ in v. 37, and the saty-upākhyāne colophon.
- 008 (ch. 27): Dadhīca's curse, called "the curse on that sacrifice".

Renderings agree with the published parts: tāta → "my son", gaṇas, pramathas, Ṛbhus, "lord of sages", "divine seer", and the colophon pattern. No translation was opened.

Edits were made by script (/tmp/rv013/edit.py, /tmp/rv013/fix2.py). Each one is a string replacement asserted to be unique. The script also asserts that t is unchanged and that the l/i line counts match t's. The file was written with ensure_ascii=False and indent=1; the round-trip of the original was verified to be byte-identical. gloss.json was not touched.

Totals: **14 changes: 3 major, 7 minor, 4 style.** Units are cited by śloka (v.).

### Changes

v. 12 · l, i, n · minor · i ("the fear that burns in us") made the fear the thing that burns. That matches neither reading in the note. tasmāt was given only as "from that". · l now reads "therefore from-[our]-being-burned-arising fear". i: "therefore free us from the fear born of the burning we suffer". n: tasmāt is 'therefore', or it agrees with bhayāt. The compound is still marked uncertain. **Doubt settled:** the drafter's reading stands, with dahyamāna-bhava as a tatpuruṣa ('arising from being burned') and 'fear of a world on fire' as the alternative.

v. 14 · n · style · Typo "svesām". · Changed to "sveṣām".

v. 10 · n · minor · The note recalled ch. 30's self-wounding gaṇas but not that ch. 30 v. 21 counts the dead as two ayutas (twenty thousand). Here the gaṇas say ten thousand. · Added the comparison.

v. 24 · n · style · "thirteen kinds are reckoned" was a flat general claim about medical lore. · Hedged: "the medical tradition is generally said to reckon thirteen kinds, presumably the count meant here".

v. 25 · n · style · The misprint note was not in house form. "kālī is also 'Time', feminine of kāla" ran two words together. · Now reads "The print has तज्जटापरभा गतः, a misprint for तज्जटापरभागतः". kālī is given as the feminine of kāla, 'black', with kāla also 'Time' as the name's other sense.

v. 26 · l, i, n · major · स्वर was left untranslated. The guesses offered (sarva-, jvarāḥ) each need several letters changed. · **Doubt settled:** read स्वर्लोकभयंकराः, svar-loka-bhayaṃkarāḥ, 'terrifying the world of heaven'. The compositor set र with its vowel and a space where the repha of र्लो belongs, so no other letter changes. The note now leads with this reading and marks it as a guess from the letters. l: "[heaven?]-world-terrifying". i: "a terror to the world of heaven". sarve is hedged: most likely the fevers, but the spirits of v. 25 may be meant too.

v. 30 · n · minor · The note called कुर्याम्सुरान्वा a misprint. Final म् with a virāma before s is a spelling, not a wrong letter (it reads kuryām surān). · Reworded: the final m is kept as म् where the anusvāra is usual. The note that it is not asurān is kept.

v. 31 · n · minor · Only the privative reading of vyāśvāsa ('stopping of breath') was given. vi- can also intensify, giving 'the comforting of all the worlds': a merciful option set against the slaughter in the next line, which fits kim u … kim uta. · Added this as an alternative. **Doubt settled:** the drafter's reading is kept in l and i, marked tentative.

v. 34 · n · style · te was given only as 'your'. · Added that it could also be the nominative plural with kṣudrāḥ, 'those small ones'.

v. 35 · l, i, n · major · The note read मयत्नतः as a misprint for प्रयत्नतः. That needs a changed letter and gives 'with effort', which cuts against kṣaṇena and tṛṇenāpi. i also turned the passive into the grass striving ("can, if it strives, do a great work"). · Read महत्कार्यमयत्नतः, kāryam a-yatnataḥ, 'without effort': only the anusvāra is extra. The note now leads with this, and prayatnataḥ is kept as the alternative. Both are called guesses. l: "[without-effort?]". i follows the passive: "Even by a blade of grass that you send, Śaṃkara, a great work can be done / in a moment, without effort".

v. 41 · n · minor · The omen claim stated general lore flatly ("for a man it is usually the right side whose throbbing promises good"). · Rewritten to say only what the text supports: Vīrabhadra takes the twitching of his savya limbs as a sign of victory today. The general lore is hedged ("commonly said"), and savya is 'left', sometimes also taken as 'right'. **Doubt settled:** l and i keep 'left'.

v. 52 · n · minor · śapatha was glossed 'oath' with no link back to the story. · Added that ch. 27 calls Dadhīci's word a curse (śāpa) on the sacrifice.

v. 53 · i, n · minor · i said "The pramathas will go with you", but āgamiṣyanti says only 'will come'. "with you" was the translator's addition. · i: "And the pramathas will come;". **Doubt settled:** the separate-sentence reading is kept as the main one, because ca after pramathāḥ joins a new clause most naturally. The note says the text does not say where or with whom. The adjectival reading ('as assailants') stays as the alternative.

v. 57 · l, i, n · major · The note called माध्याय… a misprint and said that as printed it "gives none" (no sense). That is wrong. As printed it divides as mā dhyāya adhyāya-pālakam, 'do not think of the guardian of study'. mā with the imperative is a loose but real usage of epic and Purāṇic Sanskrit. The house practice (cf. 011, ahāt asūn) is to read the print when it gives sense. · The note now leads with the doubt and gives the printed reading first. The drafter's मां ध्याय… (a dropped anusvāra) is kept as the alternative. Who the "guardian of study" is, the text does not say. l: "[do-not think-of the-guardian-of-study?]". i: "and give no thought to the guardian of sacred study". Both readings are marked tentative.

### Doubts settled with no change

- v. 21 प्रभोः: **genitive**, 'the Lord's (lock)', with sā jaṭā. This needs no emendation. The establish log's "visarga on the vocative" is unnecessary, and the note already says so. No change.

### Findings refused

- v. 3 नावोचत् with a plural subject: I considered moving the Nag doubt (नावोचन्) out of the note. Refused. The doubt is real and is already stated plainly.
- v. 14 nārada inside the gaṇas' quoted speech in i: I considered taking the vocative out of the quotation. Refused. The text puts it there, and the note explains the frame showing through.
- v. 23 "stood out beyond it by ten fingers' breadth": I checked it as possible remembered Puruṣa Sūkta English. It is built from aty-atiṣṭhad daśāṅgulam word by word, so I refused the change.
- v. 44 sva-iṣṭa 'your own wish': it could be Vīrabhadra's own wish. Refused. The note's rule (sva refers to the logical subject, the 'you' of the imperative) is standard, and the sense is unaffected.
- v. 45 maṅgalā-pati: ch. 31 v. 5 uses maṅgalā of Satī as an adjective ('auspicious'), not as a name. Refused as a change, because the note says only that ch. 31 "calls Satī maṅgalā", which is true.
- v. 59 ity uktaḥ for ity uktvā: checked, and the note is correct. No change.
- Speaker lines, colophon, all other labels (aorists akārṣīt/adhākṣīt/adāt, periphrastic perfects, causatives, gerundives, sandhi statements): checked and correct.

### Still doubtful

v. 12 (the compound), v. 26 (svarloka is a conjecture), v. 31 (vyāśvāsa), v. 35 (a-yatnataḥ vs prayatnataḥ), v. 53 (pramathāḥ), v. 57 (mā dhyāya vs māṃ dhyāya). Each is marked uncertain in its note.

## Pass 2

I checked all 300 entries in gloss.json against the text and the units, and all 138 known forms against how this chapter uses them. I also read units.json through a second time. Edits were made by script (/tmp/rv013/pass2.py). Each one is a replacement asserted to be unique. The script also asserts that t is unchanged and that the l/t line counts match. Both files were written in their original format (indent=1, ensure_ascii=False).

**Merge check against the current glossary.** I re-read source/forms.json (3715 entries; origin/main has no newer commit to it). None of the 300 gloss.json keys is in it yet, so the build's overwrite cannot narrow a published entry. All 10 `__broaden__` keys are in it.

Totals: **27 changes: 4 major, 14 minor, 9 style.**

### Changes

**gloss.json: the readings pass 1 settled**
- स्वर · reading, morph · major · The entry read svara 'sound, tone' and guessed jvarāḥ or sarva-. That contradicted the unit, which reads svar-loka-bhayaṃkarāḥ. · Now: reading svar-, lemma svar 'heaven', first member of svar-loka. The misprint is explained (र and a space where the repha belongs). As printed, the word svara 'sound' is kept as a secondary sense, so the entry still fits that form elsewhere.
- लोकभयंकराः · loka gloss · minor · · Now says that it continues svar- in the misprinted compound.
- मयत्नतः · reading, morph · major · The entry glossed prayatna-tas 'with effort' as a misprint. That contradicted the unit, which reads a-yatnataḥ 'without effort'. · Now: reading a-yatnataḥ, with morphs a- (the m- is kāryam's final m printed twice) and yatna-tas. prayatnataḥ is given as the alternative.
- माध्यायाध्यायपालकम् · reading, morph 0–1 · major · The reading was mām dhyāya with lemma mad/asmad. That contradicted the unit, which follows the print: mā dhyāya. · Now: reading mā dhyāya adhyāya-pālakam, lemma mā 'do not' (prohibitive, loosely with the imperative). mām dhyāya is given as the alternative. dhyai is glossed 'think of, meditate on!'.
- भस्मसात्कुर्याम्सुरान्वा · kṛ gloss · major · The entry called kuryām with a virāma "a misprint". Pass 1 found it is a spelling: the final m is kept where the anusvāra is usual. · Reworded to match, adding "not kuryām asurān".

**gloss.json: other senses from pass 1**
- नस्तस्माद्दह्यमानभवाद्भयात् · tad gloss · minor · Only 'that' was given. The unit takes tasmāt as 'therefore'. · Now: 'that, therefore', or 'from that' with an ablative noun.
- व्याश्वासः · āśvāsa gloss · minor · The intensive-vi reading ('comforting') in the note was missing. · Added.
- सव्यांगानां · savya gloss · minor · · Added "sometimes also taken as 'right'", as in the note.
- प्रमथाश्चागमिष्यंति · pramatha gloss · minor · The note's alternative, pramatha as an adjective 'harassing', was missing. · Added.

**gloss.json: grammar and lemmas (house rules)**
- गर्वितेन, गर्वितः, गर्विता, गर्विताः · lemma · minor · These had lemma garvita. A participle takes its lemma from the root, and the published entries (गर्वितं, गर्वितोऽसि) use garv. · Lemma is now garv, with "past participle garvita of the denominative".
- तथाभूतं · bhūta morph · minor · The participle had lemma bhūta. · Lemma is now bhū.
- स्वेष्टसिद्ध्यर्थं · iṣṭa morph · minor · The participle had lemma iṣṭa. · Lemma is now iṣ.
- वेदमर्यादपालकः · lemma · minor · maryāda is not a stem. · Lemma is now maryādā, the published lemma, shortened in the compound.
- सपत्नीकान्ससाराश्च · sāra gloss · minor · The gloss said the accusative "would agree with tān", but no tān is in the verse. That was wrong and pinned to the line. · Now says it would agree with an accusative sapatnīkān beside it.
- प्रेषयिष्यसि · gloss · minor · The gloss did not say that the future is causative. · Now: "future 2nd sg. of the causative preṣaya-".
- वार्त्ता · gloss · style · The gloss named pṛṣṭavān, which pins it to the line. · Made general: the nominative stands where the object of a verb of asking would want vārttām.
- स्वेषां · gloss · style · "of our own" pinned the entry to this speaker. · Now: "of one's own, reflexive; 'of ourselves, of themselves'".

**gloss.json: pausal readings and where the sandhi note goes**
- तज्जटायास्समुद्भूतो, तज्जटापरभा, तन्मखं, तद्यज्ञं, तदाकर्ण्येश्वरो, तद्द्रुतं, त्वदनुग्रहात्, त्वदाज्ञया · reading · style · These were read tad-/tad /tvad-. The house form is pausal (forms.json has 77 tat to 0 tad, 9 tvat to 1 tvad). · Now tat-/tat /tvat-. Sandhi notes are unchanged.
- तदाकर्ण्येश्वरो · tad gloss · style · "-d + ā- joined" did not fit the pausal reading. · Now "-t + ā- → -d ā-".
- नश्शरणागतान्, ब्रह्मांडमुत · sandhi notes · style · The a + ā / a + a notes sat on the second member, not on the first member whose ending changes. · Moved to the first member.
- सुप्रणम्यादराच्च · ādara gloss · style · · "-āt + c- joined" is now "-āt + c- → -āc c-".
- दक्षाद्यास्तेऽखिला · akhila gloss · style · "lost before d-" pinned the entry to this line. · Now "lost before a voiced sound".
- तज्जटापरभा · bhāga gloss · style · · Wording tidied.

**gloss.json: `__broaden__` entries (known forms used here in a sense they do not cover)**
- गतः · rewritten · minor · The glosser's line named this one passage. · Made general: "the tail -gataḥ of a word in -bhāgataḥ when the print splits it after bhā- (a misprint)".
- New broaden lines for 9 forms · minor ·
  - शिवगणा, वीरा, गणा: the published entries say only "-āḥ lost before ū-/v-/dh-". Here the form stands before bh- and before ū-.
  - परं: 'later, subsequent' (paraṃ ca caritam).
  - विना: also with the ablative (v. 37).
  - कश्चन: 'some, a certain', as an adjective (v. 42).
  - मयि: 'regarding me' (v. 52).
  - त्वयि: in a locative absolute (v. 56).
  - इत्युक्तो: loosely for ity uktvā, of the speaker; -o before any voiced sound (v. 59).

**units.json**
- v. 55 · n · minor · The note did not say that sa-sārāḥ is printed in the nominative, among accusatives (sapatnīkān … sthitān). · Added a sentence: loose grammar or a misprint, and the sense is not in doubt.
- v. 14 · n · style · "yathā icchasi, a + i → e" should be ā + i. · Corrected.

### Second read of units.json: findings refused or with no change
- I checked every "v. N" cross-reference again against the block numbering (for example v. 22 ↔ v. 25 for the two halves of the lock, and v. 49 ↔ v. 51 for the repeated verse). All are correct.
- Every note's grammar label was checked again: aorists, periphrastic perfects of causatives, gerundives, locative absolute, the -vat and -vas participles used as verbs. No further errors.
- Remembered English: I checked i of vv. 23, 32 and 58 again. All are built word by word. No change.
- tvan-mukha (v. 19 note) and mad- readings in gloss: refused as changes. The note shows the sandhi form on purpose. mad-/mat- is mixed in the published glossary (8:6) and is not a house rule.
- "Absolutive" in notes, "gerund" in glosses: this matches every published part. No change.
- gloss sādh (साधयाम्येव): I considered relemmatizing it to sidh as a causative. Refused. sādh is a dictionary root, and the gloss makes no false claim.

### Build and gate
`r3.py build shiva-purana shiva-purana-013`: BUILT, 68 units. `r3.py validate`: **PASS**. The only WARNs are "no note" on the 8 speaker units, which is expected.
