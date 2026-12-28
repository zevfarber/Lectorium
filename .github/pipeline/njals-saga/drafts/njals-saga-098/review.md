# njals-saga-098 — review of units.json, 2026-12-28

One reviewer, an AI helper (not a human scholar), not the drafter. No human has checked this part. The glossary is checked by another helper (review-gloss.md).

## What was done
- Pass 1: all 105 units (`l`, `i`, note) and the about, against the packet. The editor's notes on pp. 391–396 were read in the scan's text layer (ocr.txt), not on the page images; no place in them was unclear enough to need the image. Parts named in the notes were looked up in those parts' units.
- Pass 2: the idiomatic English alone.
- By script, after the changes: valid JSON; the joined `t` equals the packet text in all 29 paragraphs; no `t` changed; t, l, i and n filled on all 105 units; quotation marks balanced across units in t, l and i. No cut moved.
- Words with f inside them were run through `norse_g2p.py` (below).

## Not done
- No dictionary, translation or other edition was opened. Grammar beyond the editor's notes rests on general knowledge.
- The validator and the build were not run. No audio was made. gloss.json was read for contradictions but not edited.

## Decided (units counted from 1)
- **þá mátti ekki sjá** (9): “them”, the object of sjá. `l` now agrees.
- **hafði … í sínu orði hvárt** (13): right as drafted, “in one breath … in the next”.
- **fengu þeir honum engan geig gǫrvan** (38): Bjǫrn. The sentence is about him, and the harm fails because he has slipped back behind Kári. Kári, the last name, is possible in grammar; the note says so.
- **lát húsbúanda ok þeira fimm** (55): five with the farmer. The dead told of are Móðólfr, the unnamed man, Lambi, Þorsteinn and Gunnarr of Skál.
- **fyrir honum** (56): Bjǫrn, after the editor.
- **ill at vera** (58): the editor's explanation kept; what he does not say is marked off.
- **hjátœkr mér** (66): after the editor; the force of mér stays uncertain.
- **Hinn er annarr at ek veit** (82): “the other is that I know”; the guess about the masculine keeps its “perhaps”.
- **hǫllum fœti** (91): not standing firmly, as in part 035. That he is still turning stays in the note as “seems”.
- **þrjú dœgr** (102): a day and a half; the longer sense is in the note.
- **tók lítt á** (104): said little about it; displeasure is the other possibility. The editor is silent.
- **Renderings:** “duped as giants” kept in `l`, made clear in `i`; “the soft part of the belly” kept (the editor: die Weichen); garpr “bold-man” / “bold fighter”, not “champion”; Síðumenn “the people of Síða” in `i`; þeir Kári “Kári and Bjǫrn” kept, the pattern of part 094.
- **Fights:** checked blow by blow: who strikes whom, hand, limb and weapon. Only the wording of 30, 35, 39, 91 and 97 was touched.
- **Required note:** 33 opens with the misprint.
- **about**: every statement checked against parts 071, 072, 094, 096 and 097. One word changed. No spoiler.

## Changed
| unit | field | severity | what was wrong | what was done |
|---|---|---|---|---|
| about | about | small | the dual said to be Kári and Bjǫrn throughout; in 5 and 6 it is Bjǫrn and his wife | “nearly always” |
| 5 | n | medium | fjárskipti said to follow a divorce “as in part 008”; there it follows a husband's death | corrected |
| 6 | i | small | “something else than with this leading to our parting”: hard to follow | rebuilt |
| 7 | i | medium | “champion” is already the word for kappi (part 013), and `l` and note have bold, tough man; “bear witness … what” is not English | “a bold fighter”; rebuilt |
| 8 | i | small | “above all the farms” can be read as “above all” | rebuilt |
| 9 | l, n | medium | `l` had “then”, the note “probably them”, the `i` “they”; sjá needs an object | “them”; reason given |
| 10 | n | small | til called a preposition | adverb |
| 12 | i | small | “see if” is not in the Norse | “in case” |
| 16, 23, 71, 104 | l | small | dash both at the end and at the start of the next unit; the Norse has one | first one taken out |
| 25 | l | small | ráða verða as “counsel become”, though the note has “have to decide” | “decide have-to” |
| 30 | i | small | long “and” chain; whose sword falls was hard to see | two sentences, Móðólfr named |
| 35 | i | small | “hit … hit … went through that” | rebuilt |
| 37 | i | small | “got to the side of him” | “got round to his side” |
| 38 | l, n | small | `l` had a genitive, the note a dative; no ground given for honum | dative in both; ground given |
| 39 | l, i | small | article where there is none; “at the waist” says more than í miðju | brackets; “through the middle” |
| 45 | l | small | “across-(the-) thwart the-shoulders” cannot be read | rebuilt |
| 47 | i, n | small | raun as “danger”; Bjǫrn's own word in part 096 (“proof”) lost | “put him to any test”; noted |
| 48 | i | small | “Nor was he … nor was either … in that fight” said that neither was in the fight | rebuilt |
| 49 | i | small | “nowhere dared to tell” stilted | rebuilt |
| 54 | i | small | house rendering not used | “declared himself the killer of the dead men” |
| 56 | n | small | case and part of fá not said; fyrir honum not tied to part 017 | added |
| 57 | i | small | “the Síða men” against the house pattern | “the people of Síða” |
| 57 | n | medium | fúnaði called singular; it is the 3rd person plural in -i, as skyldi and þyrfti in part 097 | corrected |
| 58 | n | small | ‘in it’ read as the editor's; he says only that at is an adverb | separated, “perhaps” |
| 63 | i | medium | “dupe them all like giants” could mean that the two act like giants; “make as if” stilted | “as if they were giants”; “pretend” |
| 66 | i | small | comma broke the comparison | rebuilt |
| 72 | l | small | dative mér as “me” | “to-me” |
| 79 | i | small | “can be”: the Norse is a plain present | “is” |
| 82 | l, i | medium | veiðr of a man as “catch”; house: hunting / game (parts 057, 087) | “hunting” / “fine game”; two sentences |
| 84 | i | small | “following them” is not in the Norse | “with them” |
| 87 | i | small | “So” for Síðan | “Then” |
| 88 | n | small | “snatched the axe from Ásgrímr's hands”: part 082 says he got hold of it and turned the edge | corrected |
| 91 | l | small | part 035 has “sloping” for the same word | “sloping” |
| 91 | i | medium | “on one foot” is not in the Norse | “without a firm footing” |
| 97 | i | small | “in his arms” is an embrace | “with his hands” |
| 99 | l, i | small | kyrt is neuter; “him” is not in the Norse | “it” |
| 101 | l, n | medium | fá called accusative plural; svara takes the dative (svaraði fá, part 022) | “little”, neuter dative |
| 101 | n | small | guess about who had not heard given as fact | “presumably” |
| 102 | i, n | medium | “three half-days” is easily taken for three mornings | “a day and a half”; the doubt kept in the note |
| 104 | i, n | medium | “made little of” (thought it unimportant) contradicted the note and left þó without sense | “said little about”; note says that the editor is silent |

## Pronunciation
Checked: hættufǫr, afreksmaðr, sigfússsynir, eyjafjǫll, hlífiskildi, klyfjahestar, geirleifsson, skógahverfi, svínafells, svefnhǫfugt, álptafirði, þorfinnssynir, vatnfǫllum, úlfliðinn, umhverfis, ákǫfust. All come out right; **nothing is missing in LEXICON.**

## Findings refused
- **“I shall give Ketill his life”** (99) for grið: the house has mercy, safety; neither is English with “give” here, and lífi follows in the next sentence.
- **“noticed nothing until”** (21), **“did not stop until”** (19, 51, 69): the formulas as in earlier parts.
- **“asked at once for Bjǫrn”** (16), though spyrja at is “ask about” in part 097: at a man's door one asks for him.
- **“head” of the spear** (90): needed in English; the note explains spjót.
- **“wife”** (6) for húsfreyja in address: “housewife” would be a slight in English.

## Not certain
- 38, 58, 66, 91, 102, 104: see above.
- For the glossary: the entry tók explains taka lítt á as “think little of, show small pleasure at”; the text now has “said little about”. gloss.json was not changed here.

## Count (rows of the table)
Major 0, medium 10, small 30.
