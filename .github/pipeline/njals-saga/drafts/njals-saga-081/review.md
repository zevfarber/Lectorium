# njals-saga-081 — review, 2026-12-25

One reviewer (one helper, an AI), not the drafter.

## What was done
- Before opening the draft, the reviewer wrote a quick running translation of the chapter from the packet (shortened in the repeated formulas; the stanza worked out only as far as a rough prose order; kept outside the repository). The editor's notes were not yet open.
- Pass 1: the page images of pp. 324–329 with the editor's notes (whole pages, reading speed, no larger crops); all 76 units (`l`, `i`, note) and the about; the glossary: the 69 new entries, the 21 broadened ones (28 after the review), and the known ones, read quickly (long known entries cut off at 230 characters, about two dozen looked at whole).
- Pass 2: the idiomatic English alone, read in sequence after the changes.
- By script: the units together equal the packet's text, `t` is unchanged, the stanza has 8 lines in `t`, `l` and `i`, both JSON files parse, every broadened entry begins with the old one.
- Back-references looked up in the published parts: 015, 032, 036, 040, 054, 061, 062, 065, 075, 076, 077, 078, 080. All hold.
- Audio list: compounds with f- in the second part: ófúss, Markarfljót (both in the LEXICON already); Eyjafjǫll, Mosfells, Austfjǫrðum, Vápnafjǫrð, Øxfirðingum come out with [f] by rule. Nothing to add; norse_g2p.py was not changed and runs.

## Not done
- No dictionary, no translation and no other edition was opened. The poetic words of the stanza rest on the editor's note and general knowledge.
- `l`, the notes and the glossary were read once, not again in pass 2, except the changed places.
- The validator and the build were not run by the reviewer. No audio was made.

## Decided
- **elres sveita** (5): the editor's gloss is “der schweifs des (brennenden) baumes”. The print writes fs for ß (dafs, mufs, fufse), so this is Schweiß, ‘sweat’, not Schweif, ‘tail’. The editor and the plain sense of sveiti agree; the note had set them against each other.
- **óþrunnar, tínom** (5): both conjectures, the first printed as such without a name, the second K. Gíslason's.
- **illa at komaz** (15): kept as drafted, after the editor (komaz at = find time for).
- **sína ráðagørð** (18): goes with honum, Gizurr.
- **rivers** (20): Hvítá and Þjórsá as “the great ones” kept; the saga names none.
- **skyldu á leggja** (35): past infinitive of skulu.
- **beitt** (48, 52): from beiða, not beita. vil … beitt hafa is a future perfect (the editor); the English now follows him.
- **hvárn tveggja flokkinn** (55): kept.
- **honum** (63): Gizurr, “presumably”.
- **lǫgkvǫð** dative, **holundar / mergundar** genitives sharing -sár, **skinnslitr** masculine: right as drafted.
- The two misprint notes (50 the stray mark, 64 Asgrímr) open with the print's reading and stay.

## Changed
| unit | field | pass | severity | what |
|---|---|---|---|---|
| 5 | n | 1 | major | “the editor has ‘tail’ here” was a misreading of the German; now ‘sweat’, and no longer called uncertain. The two conjectures stated as such; the sons of Njáll named as the editor does |
| glossary | krák, þorleif | 1 | medium | “Crow” for krákr; the house and the glossary have Raven |
| glossary | óþrunnar, tínom, herþemeiþr, eld-gunnar | 1 | medium | “perhaps a restoration” is a stated conjecture; invented “herðr” is herðir; eld-Gunnar is two words with the parts turned round, not a noun eld-Gunnr |
| 48, 52 | i, n | 1, 2 | medium | “I shall want to have required” is the future perfect “shall have required”; “call on you for all the words” made plain; the note on er made exact |
| 36, 46, 50 | l | 1 | minor | véttvangsbúar: house form “field-of-battle-neighbours” |
| 30 | l, i, n | 1, 2 | minor | “heartless” misled, “gutless” was coloured; the editor's remark on hræddr given correctly |
| 35 | l, n | 1 | minor | unreadable “to-be-going on to lay” |
| 49, 53 | l | 1 | minor | “hear on (it) yourselves” |
| 18, 63 | n | 1 | minor | made more exact |
| 70 | i, n | 1 | minor | vel ‘very’ had been left out |
| 14 | i | 1 | minor | “a single word” was too strong |
| 5, 8, 9, 19, 61, 65, 68, 69, 76 | i | 2 | minor | stiff or unclear English |
| glossary | hjalmskassa, elres, gefnir, fótlami, bráðskapaðr, orðstiltr | 1 | minor | senses and word-building made exact |
| glossary | selr, skylda, komaz | 1 | minor | “also …” for another word of the same form; a noun skylda that does not occur here taken out |
| glossary | | 1 | minor | seven known forms widened (lát, fara, ferr, skilja, undir, um, þorgeirs) |

## Refused
- 44, 47, 51: véttvangr stays “place-of-battle” in `l`, as published in part 040, though véttvangsbúar has “field-of-battle-” by the house list. The two house forms do not match; the list could settle it one day.
- 6, 24: varkunn as “excusable” and as “excuse” in `l`: both show the word, and the note joins them.
- 37 ff.: “to that witness” (`l`) is awkward but shows í þat vætti; `i` has “to witness”.
- 41, 47: the repeated “which proved to be a mortal wound, and from which Helgi died” follows part 040 word for word.
- LEXICON needs nothing for f inside a word (hafa, ofan, þurfa): [v] by rule is right.
