# Review — kalila-017

Drafted by one helper. The two passes were made by two other helpers, each once, on 24 Dec. Units are numbered from 0 (heading not counted as a unit), 70 units.

## Pass 1

Read: all units and all gloss entries. Pages 83–88 were looked at by eye against the text, not collated letter by letter.

| unit | field | what was done |
|---|---|---|
| 0, 32, 36 | tr | lakin → lākin |
| 0 | n | how the names' final ه is read: reworded |
| 1 | i | "confound his enemies" → "crush his enemies" |
| 7 | n | "the verb imitates" → "the doubled sound seems to imitate" |
| 12 | n | "the brothers fight over this word for the next page" → "argue over this word in what follows" |
| 17 | n | rewritten; it had misstated the turn of the sentence |
| 47 | n | a claim about later parts of the book removed |
| 53 | t, tr | الذياب vocalised with y, dhiyāb, as in 016 |
| 53 | i, n | "lions, leopards and wolves" → "beasts of prey, leopards and wolves"; the spelling dhiyāb explained |
| 54 | n | "seven words" → "six words of Arabic" |
| 55 | i | "will not ride out terrors" → "will not brave terrors" |

Gloss: entries put into the house form of 016 (Arabic lemma first, no joining stroke before suffixes, "final-weak"); entries that the published glossary already has were
dropped; 14 entries rewritten; 12 known entries broadened. Severities were not recorded in this pass.

## Pass 2

### Checked
- Letters and printed marks: pp. 82 (last line), 83–87 whole and 88.1–4, read by eye on crops at about 4x against source/established/kalila-017.txt, line by line. No difference found. The two corrections (85.12, 87.8) were seen on the page. Vocalised text against the established text: by script (hooks.py fix, PASS).
- Units 1–69 were translated in short working form from the Arabic before their English was opened, then compared with l and i. The working file was lost (its folder was cleared); it is not kept.
- All 70 units: t, tr, l, i, n read through. tr against t also by trchk.py: every line it printed is a limit of that script, not an error.
- All 449 new entries and 12 broadenings of gloss.json read, and the already published entries that this part uses.
- Scratch copy: fix PASS, need 0 forms, build 70 units, validate PASS.

### Not checked
- Unit 0 was not translated blind: its English had been seen first.
- No fresh 9x zooms: the UNSURE place 83.15 (fleck on التى) and the settled 83.3 were not re-examined at that size.
- No dictionary (Lane, Hava, Dozy) and no old translation was opened; senses rest on the reviewer's knowledge. The Qurʾān reference in unit 38 (3:134) was checked from memory only.
- The reviewer read the established text before the images, so the reading was not blind.

### Changes (t, tr, i and all keys unchanged)
| unit / form | field | severity | was | now |
|---|---|---|---|---|
| 0 | n | medium | kullu man … laysa, literally “everyone who … does not”, where English says “not everyone who … does”. | kullu man … laysa is literally “everyone who … does not”, which strictly would mean that nobody does; since Dimna goes on to speak of people who are content with little, we take it as “not everyone who … does”. |
| 19 | n | low | are the nouns behind rafīʿ and waḍīʿ above | come from the same roots as rafīʿ and waḍīʿ above |
| 31 | l | low | But the ruler does not | Then indeed the ruler does not |
| 41 | n | medium | “if once I had …”. | “if once I had …”. The answer to law does not usually open with fa-, so fa-rafaqtu may still belong to the “if”, and the sentence would then have no formal answer; we read it as the answer. |
| 66 | n | low | The flattery Dimna promised begins at once. | Dimna begins at once to speak as a courtier. |
| لِيَسُرَّ | gloss | low | (verb I, 3ms) | (verb I, imperf. 3ms, subjunctive) |
| وَتَرَكَ | gloss | low | wa-, 'and' + taraka, to leave (3rd m. sg. perfect); 'and he left' | wa-, and + taraka/yatruku, to leave, let go (verb I, perf. 3ms); 'and leaves, and left' |
| مُتَمَاسِكًا | gloss | low | مُتَمَاسِكًا | مُتَمَاسِك |
| مُرَابِطًا | gloss | low | مُرَابِطًا | مُرَابِط |
| دِمْنَهَ | gloss | low | one of the two jackals (m. name; the print writes it with a plain ه for ة; acc.); 'Dimna' | the name of a jackal (final ه printed for ة, so the acc. is read Dimnata) |
| وَكُلِّ | gloss | low | kull, every/all, genitive; | wa-, and + kull, every, each (m., gen.; first term of an iḍāfa); |
| عَادَتُهُ | gloss | low | 3ms poss. | -hu, his |
| حَاجَتَهُ | gloss | low | 3ms poss. | -hu, his |
| كَلَامَكَ | gloss | low | 2ms suffix | -ka, your |
| مَوْضِعُهُ | gloss | low | (m., nom.); -hu, his | (m., nom.) + -hu, his |
| أَعْرِفُ | gloss | medium | ʿarafa/aʿrifu | ʿarafa/yaʿrifu |
| أَدْنُو | gloss | low | adnū, to approach, draw near (verb I danā, impf. 1s, final-weak, indic.; with مِنْ 'to approach someone') | danā/yadnū, to draw near (verb I, final-weak, imperf. 1s; with min for what is approached) |
| أُرِيدُ | gloss | low | arāda, to want (form IV, impf. 1s) | arāda/yurīdu, to want (verb IV hollow, imperf. 1s) |
| تَرْجُو | gloss | low | tarjū, to hope for (verb I impf. 2 m. sg.) | rajā/yarjū, to hope for (verb I, final-weak, imperf. 2ms) |
| أَرْجُو | gloss | low | rajā, yarjū, to hope; 1st sg. imperfect, | rajā/yarjū, to hope (verb I, final-weak, imperf. 1s); |
| أَجِدُ | gloss | low | wajada, to find (verb, 1cs imperfect) | wajada/yajidu, to find (verb I, first radical weak, imperf. 1s) |
| أَعْلَمُ | gloss | low | aʿlamu, to know (ʿalima, verb I, imperf. indic. 1s) | ʿalima/yaʿlamu, to know (verb I, imperf. 1s) |
| يَتَوَقَّاهُ | gloss | low | imperf. 3ms) | imperf. 3ms; the subjunctive looks the same) |
| فَرَفَقْتُ | gloss | low | fa-, then + | fa-, then, and so + |
| فَرَفَقْتُ | gloss | low | 'then I would be gentle' | 'then I would be gentle', or 'and was gentle' |
| تَكُونُ | gloss | low | 'it (f.) will be' | 'she, it (f.) is' |

### Doubts weighed, kept
- 14, 17 yuḥiṭṭu: form IV because of the printed ḍamma; doubt in the note.
- 24 fa-uṣību: indicative; the subjunctive after laʿalla is also possible.
- 33 bi-akrami al-shajar: against the argument; print kept, noted.
- 36: knotted; noted as uncertain.
- 44 yukhāfu: passive; the active, "he fears", is possible in the letters.
