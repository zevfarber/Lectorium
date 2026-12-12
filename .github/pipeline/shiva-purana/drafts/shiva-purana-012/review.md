# Review, pass 1: shiva-purana-012 (Rudra Saṃhitā, Satī Khaṇḍa 31, नभोवाणीवर्णनं)

I checked all 41 units (37 ślokas, 3 speaker lines, the colophon) against the packet text. For each I checked: Sanskrit → l word by word; l ↔ i in sense and force; the English of i; every grammatical label and claim in every note; every "v. N" cross-reference (all correct); quotation marks (“ at v. 2, ” at v. 35, balanced); line counts. Background claims were checked against the drafts of ch. 27 (008: Dadhīca's walk-out, the Śaivas' curse, 27.62 "the curse on that sacrifice"), ch. 29 (010: vyaramat ends Satī's speech; tāta) and ch. 30 (011: the gaṇas at the gate, Satī's yoga, the Ṛbhus, the gods turning to Viṣṇu). All were confirmed. The colophon follows the published 010 pattern. No published translation was opened.

Edits were made by script (/tmp/rv012/edit.py). It uses string replacements, each asserted unique. It asserts that t is unchanged and that l/i line counts equal t's. It writes with ensure_ascii=False, indent=1. gloss.json was not touched.

Totals: **13 changes: 0 major, 11 minor, 2 style.** Units are cited by śloka (v.).

## Changes

| Unit | Field | Severity | What was wrong | What was done |
|---|---|---|---|---|
| v. 3 | n | minor | The note took tat-kṛte as "the heeding of which". The compound cannot mean that. | tat-kṛte = 'for its sake / on that account' (as l already had). sarvānandakaraṃ śubham stay with pramāṇam. The link is still called uncertain. |
| v. 5 | n | minor | The dual reading of नौ was dismissed only as "hardly fits". | The reason is now given: nau is first person, the speaker is one voice, and Dakṣa with his wife would be vām. So the नो guess stands (still marked a guess from sense). tu is noted as a filler. |
| v. 7 | l, i, n | minor | l and i committed to the merit reading. The note did not weigh the print as spaced, or the weakness of apāpa as "merit". | l shows the printed division first, with the unspaced reading as [or … ?]. i: "who grants, it seems, every fruit of good deeds". n: the print as spaced (she requites sin; cf. duṣṭa-hantrī, v. 13) is possible. The re-division changes no letter and is sound sandhi (a + a → ā), but apāpa for merit is unusual. The translation is tentative. |
| v. 8 | n | minor | "i + e → ye": the vowel of satī is long. | "ī + e → ye". |
| v. 11 | n | minor | The note said "all three" functions (making, keeping, destroying) go to Satī, while i renders dhātrī as "sustains". | It is now conditional: "if dhātrī is taken as 'maker' … (the translation takes it as 'sustainer')". |
| v. 12 | n | minor | viṣṇu-mātā was taken without weighing the obvious alternative. | Added, hedged: Viṣṇumāyā is in general tradition a common name of the Goddess, and viṣṇu-māyā-vilāsinī would be smoother. But the print has ता, read without doubt in the establish log, so the printed reading is kept. Neither is certain. |
| v. 13 | n | style | "This verse and the next lie on the curled line" was imprecise. | "The second line of this verse, all of v. 14 and the first word of v. 15" (per the establish log). |
| v. 16 | n | minor | etad in etad-darśana was labelled "neuter". In a compound it is the bare stem, and its gender is unmarked. | Corrected. |
| v. 20 | i | minor | "though Śivā is the most worthy" reversed yataḥ ('since'). l and n have 'since'. | "and she was not worshipped, and Śivā is the most worthy of worship of all." |
| v. 31 | n | minor | The alternative for te, "'your' (the misfortune of Dakṣa's helpers)", was muddled. | Rewritten: te as the enclitic of tvam, 'to your misfortune', is possible. But the curse falls on the gods, and kariṣyanti wants a subject, so 'they' is likelier. |
| v. 32 | n | minor | स्वोक was explained as "sva-okaḥ … svaukaḥ". The print has -m (स्वोकमेतद्), and the svaṃ lokam option was given without its cost. | sva-okam, acc. of oka (regularly svaukam). svaṃ lokam needs two more letters and would make the line nine syllables against the eight it has. |
| v. 32 | n | style | bhavataḥ as "the refrain" was stated flat. | "probably the refrain … carried over unchanged". |
| v. 36 | n | minor | sarva-kalyāṇa-kāriṇī was called "the feminine of the epithet" of v. 15. That epithet is -kāraka, whose feminine is -kārikā. | It now "echoes" v. 15's sarva-kalyāṇa-kāraka; kāriṇī is the feminine of kārin, a near synonym. |

(The script made 16 string replacements in all; the counts above are over the 13 unit · field rows.)

## Checked and left as drafted
- **v. 3 second line**: the l "for-its-sake" is right. Only the note's gloss of tat-kṛte was wrong.
- **v. 5 नौ → नो**: accepted after checking the dual (see above). Because a single voice speaks, nau ('us two') has no referent, and 'you two' would be vām.
- **v. 7 re-division**: sound as sandhi, and it needs no change of letter. It is kept as the translation's tentative basis, with the print-as-spaced sense set out.
- **v. 26**: yau … tau dangles. The causal sense is supplied in i, and the note says so. No better construal stands on the grammar.
- **v. 31 te**: 'they' is kept. It is the subject of kariṣyanti, and yad = 'if'.
- **v. 32 transposed line**: त्व moved to the front of निर्गच्छं(त्व)मरास्. Restored, it gives nirgacchantv amarāḥ, as in v. 33. Counted: 8 syllables as printed, so the analysis holds. bhavataḥ (sg.) is now hedged.
- **v. 30 भवत्वति** as bhavatv iti (establish log): kept. An adverbial ati ('utterly') is conceivable but rare, so it was not added.
- **v. 18 दशनं** → darśanam, **v. 2 दक्षः** visarga, **v. 36** इत्युक्ता = ityuktvā (as in ch. 29): correct.
- Background (ch. 27 curse, ch. 30 gaṇas at the gate / Ṛbhus / gods to Viṣṇu, ch. 29 vyaramat): verified against drafts 008, 010, 011.

## Refused / not changed
- v. 5 l does not render tu. It is a verse filler, and the note now says so; adding it to l would only clutter.
- v. 34–35 i "You too, Hari/Vidhi": "too" is not in the words, but it renders the emphatic tvam after the general order of vv. 32–33. Kept.
- General lore (Śeṣa thousand-headed; Nārada as Brahmā's son; Ardhanārīśvara image; loka-pālas of the quarters) is already marked as tradition or is standard. Not changed.

## Pass 2

I checked all 185 gloss.json entries in text order against the text as used, and the glosser's 5 `__broaden__` entries. For each I checked the reading (IAST, sandhi undone, hyphenated members, pausal tat-/yat-/etat-), the lemma, every case/number/gender/tense/mood label against the ending, misprint flags, and agreement with l and n as pass 1 left them. The glosser worked from the pre-review draft, so the readings pass 1 changed were checked one by one: tat-kṛte, sarvā pāpa-phala-pradā, nau/no, sva-okam, etad- in compounds and kāriṇī. A script compared every final-sound sandhi note with the token that actually follows at each use (14 notes). I checked all 79 known forms against every use here, and they cover these uses apart from the broadenings below. No gloss key of this part is in source/forms.json, so nothing needed merging. units.json was re-read once (l, i, n, every "v. N" reference, all correct). Edits were made by script (/tmp/rv012b/edit.py, edit2.py), each replacement asserted unique; t unchanged; l/i line counts equal t's; ensure_ascii=False, indent=1.

Totals: **17 changes: 0 major, 9 minor, 8 style.**

### Changes

| File · key / unit | Severity | What was wrong | What was done |
|---|---|---|---|
| gloss · तत्कृते | minor | It still offered "(or 'the heeding of which')", which pass 1 showed the compound cannot mean. | Removed. The entry now gives only 'for the sake of, on account of'. |
| gloss · सर्वा, पापफलप्रदा | minor | Both committed to the merit reading. सर्वा said "the sense wants sarva-apāpa-phala-pradā", and पापफलप्रदा called the print "probably a misprint for puṇya-". | सर्वा is now general: "all, whole (nom. sg. f.)". पापफलप्रदा gives both readings without choosing: as printed, 'giver of the fruit of sin', i.e. requiter of sin; or, with sarva-apāpa- across a spurious space, the fruit of what is sinless, i.e. merit. "Neither reading is certain; a misprint (e.g. for puṇya-) is possible." Reading `pāpa-phala-pradā (or a-pāpa-…)`. |
| gloss · ब्रह्मपुत्र | minor | "nom. sg. m. with the visarga of -putraḥ not printed". The visarga is lost by regular sandhi before iti; nothing is missing from the print. | Reading `brahma-putraḥ (or brahma-putra)`. "-aḥ lost before a vowel other than a-; the same letters are also the voc. sg." |
| gloss · दशनं | minor | "(cf. darśana in v. 16)": a verse number in a gloss. | Removed. The misprint flag stays. |
| gloss · महत्फलमुदाहृतम्; units v. 17 n | minor | `mahat-phalam` was given as a compound with first member mahat-. In a compound that would be mahā-. Here mahat is the nom. sg. n. adjective agreeing with phalam. | Reading `mahat phalam udāhṛtam`; mahat is "nom./acc. sg. n. of mahant, with phalam". The units n now reads "mahat phalam … (mahat agrees with phalam; as a compound it would be mahā-)". |
| gloss · त्वनिर्गच्छंमरास्स्वोकमेतदध्वरमंडपात् | minor | Lemma `sva-okas`, a stem that is not involved here: the print has -m, and pass 1 took it as sva-okam, acc. of oka. The reading `tv-nirgacchaṃ` was not a word. | Reading `tva-nirgacchaṃ (for nirgacchantv) amarāḥ sva-okam …`. nir-gam: "imperative 3rd pl. nirgacchantu … printed with the syllable tva set before the verb". It is split into sva (first member) and oka ("acc. sg. n., of the goal; regularly svaukam, a + o → au · or a slip for svaṃ lokam"). |
| gloss · नाशो | minor | "-aḥ → -o before b-". At all four uses the next word is भविष्यत्यद्य (bh-). | "-aḥ → -o before a voiced consonant". |
| gloss · विष्णुमाताविलासिनी | minor | It did not reflect the doubt in n (viṣṇu-māyā). | Added to mātṛ: "viṣṇu-māyā, 'Viṣṇu's māyā', a common name of the Goddess, would read more smoothly, but the print has mātā". |
| gloss · जगद्धात्री | minor | Only "sustainer, nurse". The v. 11 n turns on the possible sense 'maker'. | "sustainer, nurse, also maker". |
| gloss · __broaden__ नौ, शिव, दक्षः, परं | style | शिव: "also -aḥ lost before e- as well (śivaḥ eva)" repeated itself and pinned the example. नौ: "printed for no" read as if it were a sense. दक्षः and परं were worded loosely. | नौ: "also a likely misprint for no (na + u), 'not at all', where the dual pronoun has no referent" (general, no verse). शिव: "also -aḥ lost before other vowels (any but a-)". दक्षः: "also printed where the vocative dakṣa is meant (a misprint for the voc. sg. m.)". परं: "(nom./acc. sg. n., as an adjective)". देवाः kept. |
| gloss · भागो, विनाशो, शेषो, इन्द्रादयो, श्रेयो, गर्वो, सर्वेशविमुखो, यज्ञध्वंसो, भवतो, मुनिनागादयो; मंगलाया, शलभा, अत | style | Each note was pinned to this line's next sound ("-o before n-", "-āḥ lost before g-", "-aḥ lost before e-"). All were correct for these uses. | Generalised (010 pass 2 house style): "-aḥ → -o before a voiced consonant"; "-āḥ lost before a voiced sound"; "-aḥ lost before a vowel other than a-". |
| gloss · नभोवाणी, नभोवाणीवर्णनं, मनोभीष्टप्रदा, तपोधर्मदानादिफलदायिनी | style | First-member readings were `nabhas-`, `manas-`, `tapas-`, with "-as + v- → -o". The published forms write the visarga form (tapaḥ-dhanāḥ, manaḥ-gati: aḥ- 11 times against 3 as- where s is printed). | `nabhaḥ-`, `manaḥ-`, `tapaḥ-`, with "-aḥ → -o before …". |
| gloss · दुराचार, सुदुस्सहम्, दुर्वारस्स | style | Lemmas `dur` and `duḥ`. The published glossary uses `dus` with "dus → dur before …". | Lemma `dus` ("dus → dur before a vowel / v-"; "the s of dus kept before s-"); reading `su-dus-saham`. |
| gloss · जगद्धाता | style | The reading `jagat dhātā` split the compound that the gloss and n treat as one. | `jagat-dhātā`; "first member; pausal jagat-". |
| gloss · यागादीनां | style | "gen. pl. n.": a bare ādi- compound has no fixed gender here. | "gen. pl. m./n., the same form". |
| gloss · सत्ये, वार्चिता | style | These keys are general, but the entries gave only this text's split-eva analysis. | The split reading is kept first, and the readings add "(or satye)" and "(or vā arcitā)", with the ordinary sense in the gloss ("satye, loc. sg. of satya, 'in truth'"; "vā arcitā, 'or worshipped'"). |
| units · v. 31 n | style | "subject of kariṣyanti, It could": a comma splice. | "… kariṣyanti. It could …". |

### Checked and left as they are
- **Pass-1 readings now followed**: etad-/etat- in compounds carries no gender (सिद्धैरेतद्दर्शन…, योगिभिर्…, शीघ्रमेतदध्वरमंडपात्). सर्वकल्याणकारिणी has lemma kārin, and so do जगद्रक्षणकारिणी and जगत्संहारकारिणी. सर्वकल्याणकारकः has lemma kāraka. किंचिन्नो is no = na + u.
- **Misprint flags** agree with n and the establish log: दशनं (darśanam), भवत्वति (bhavatv iti), इत्युक्ता… (uktvā), त्वयाखल (joined vocative), ततोपि / गर्वितोसि / सत्कारोद्य / गर्वोद्य (avagraha not printed), सुदुस्सहम्, परमेशानस्स…, प्रापुस्स्वं, दुर्वारस्स, हर्यादयस्सुराः (ss).
- **Sandhi**: by script, every final-sound note matches the actual next token at each use (14 notes; नाशो was the only wrong one). Internal notes were checked by eye: -t + ś → cch, ī + e → ye, ī + u → yu, u + ā/a → v, i + a → ya, -eḥ/-iḥ/-uḥ → -r, -aiḥ → -air, -āḥ + t- → -ās t-, -aḥ + s- → -as s-, īdṛś + v- → īdṛg v-.
- **Labels**: te in दत्तस्ते is "by you (instr. sg., enclitic)". It matches the published known ते ("as the doer with a participle"). गर्वितोसि "past participle of the denominative garv" matches the published गर्वितं. यस्मात् abl. sg. n.; सतीभवौ / भवानीशंकरौ nom. dual m. (gender of the last member); पूज्यमाना present passive participle; अकार्षुः sigmatic aorist; अवोचत् reduplicated aorist; प्राप्नुयाम् optative 1st sg.; समाप्स्यंति future of sam-āp; saṃkrāntāḥ nom. pl. f. with āpadaḥ.
- **Known forms** (79) cover every use here, apart from the four broadenings reworded above: ते (instr./gen./dat./nom. pl. all present), सती, शिवा (Satī), सा (adjectival), तं, तात, परे, किं, यदि, च, हि, एव.

### Findings refused
- **Lemma `duṣṭa` → `duṣ` (दुष्टहंत्री).** Refused, as in 010 pass 2: the published glossary uses both, and duṣṭa is lexicalised.
- **Lemma `artha-tas` (यथार्थतः) split into artha + suffix.** Refused. The gloss already names the suffix -tas, and it is harmless.
- **ते in दत्तस्ते relabelled gen. of agent.** Refused. The published known ते uses "enclitic instr." for this function; changing one entry would create a conflict.

### Coverage
A script found every whitespace token of every t in units.json (337 tokens, 264 distinct) as a key in gloss.json, known-forms.json or source/forms.json, with none missing. gloss.json keys equal novel-forms.json exactly (185). Every `__broaden__` key is a known form. l/i line counts equal t's. Build and publish were not run (the main session builds).
