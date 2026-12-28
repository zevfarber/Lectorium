# njals-saga-097 — review of units.json, 2026-12-28

One reviewer, an AI helper (not a human scholar), not the drafter. No human has checked this part. The glossary is checked by another helper (review-gloss.md).

## What was done
- Pass 1: all 61 units (`l`, `i`, note) and the about, against the packet. The editor's notes on pp. 388–391 were read in the scan's text layer (not on the page images). References to earlier parts were looked up in those parts' units.
- Pass 2: the idiomatic English alone.
- By script, after the changes: valid JSON; the joined `t` equals the packet text in all 15 paragraphs; no `t` changed; t, l, i and n filled on all 61 units; quotation marks balanced across units in t, l and i. No cut moved.
- Words with f at a boundary were run through `norse_g2p.py` (below).

## Not done
- No dictionary, translation or other edition was opened. Grammar beyond the editor's notes rests on general knowledge.
- The validator and the build were not run. No audio was made. gloss.json was not edited.

## Decided (units counted from 1)
- **at þeim skyldi mun í fara** (59): the editor's sense kept, “it would make a difference to him”. hættara is then “less sure”. In part 032 Gunnarr says nearly the same of a harm to be feared, so a gap between promise and deed is possible; the note marks this as not the editor's. mun: “most likely” accusative.
- **Fyrr væri illa, en þú værir dróttinssviki** (60): the editor's sense. The guess that ties “lord” to Bjǫrn's grandfather, a freedman of Njáll's mother, is weak and is cut. The note now says that she does not name the lord, “presumably Kári”.
- **tuttugu hundruð vǫru** (22): genitive singular after hundruð, “most likely”. Ells of homespun kept as “perhaps”: part 001 explains the hundred in that way.
- **kvað þá eigi mundu sjáz optar suma** (40): “he and some of those riding away”, marked as the likely sense; part 031 has nearly the same words of two men parting.
- **mikla trúligleika** (58): accusative plural. Right as drafted.
- **batt** (33): 2nd person singular, past of biðja. Right as drafted; part 079 confirms the sense, since the silence was Ketill's proposal.
- **The ride home told twice** (23, 25): the explanation kept with its “perhaps”.
- **Bjǫrn kømr nú heim** (57): seems to step back a week. Kári then stays six nights more (61), close to the “nearly a week” Bjǫrn was told (53); unit 61 now says so.
- **Required notes:** 57 opens with the misprint; 42 mentions the á that may be missing. Both right as drafted.
- **about**: every statement checked against parts 079, 094, 095 and 096. Nothing changed.

## Changed
| unit | field | severity | what was wrong | what was done |
|---|---|---|---|---|
| 2 | n | small | líkast not explained, though the editor does so | added, with part 095 |
| 5 | n | small | “the goods they take with them” given as fact | “presumably” |
| 7 | n | small | “the same words” as in part 095: Þá for Síðan | “almost the same” |
| 14 | l | small | article where the Norse has none, which the note to 17 relies on | in brackets |
| 14 | n | small | gloss of sér given as fact | “presumably” |
| 16 | l | small | skyldu “to-be-bound”, elsewhere “to-be-going”; subjunctive yrði lost | corrected |
| 16 | i | medium | “steer” puts another picture in place of rowing; wordy | rebuilt with “row” |
| 16 | n | small | “a ship-buyer's picture” read as the editor's; skyldu not explained | cut; explained |
| 18 | n | small | “to the west of Hornafjǫrðr”: part 058 says west of Heinabergssandr | corrected |
| 19 | i | small | “pressed his suit … with … with”: suit is the lawsuit word of this saga | rebuilt |
| 20 | i | small | “added his word”, “came to an agreement”: the bargain lost | rebuilt |
| 20 | n | small | part played by kaupit not said | added |
| 22 | n | small | number of the genitive and ground for the guess not given | added |
| 24 | n | small | þar not explained | added |
| 27 | l | small | um lost | “about” |
| 27 | n | medium | “six infinitives”; there are five | corrected |
| 27 | n | small | huts by the ship given as fact | “presumably” |
| 28 | l | small | subjunctive þyrfti lost | “might-need” |
| 28 | i | small | three “that” clauses in a row | rebuilt |
| 29 | n | small | source of their belief given as fact; case of Kára not said | “presumably”; added |
| 30 | i | small | word order hard to follow | rebuilt |
| 32 | i | small | “travel many together” is not English | rebuilt |
| 33 | l | small | article where there is none | corrected |
| 33 | i | small | two “that” clauses joined by “and” | rebuilt |
| 33 | n | small | batt can also be from binda | said |
| 34 | l | small | sem goes with allt … þat, not “as” | “which” |
| 34 | i | medium | “Everything in men's lives”: the text says all that is appointed | rebuilt |
| 34 | n | small | sem not explained | added |
| 40 | i | small | “held back” for letjaz | “dissuaded” |
| 40 | n | small | the same turn in part 031 not used | added |
| 42 | n | small | part 071 has only the plan; the ride is in part 072 | both named |
| 47 | n | small | -mani said to be from maðr; form called nominative without doubt | “akin to”; doubt stated |
| 50, 54 | n | small | inference as fact; “without a second thought” is an opinion; the meaning of Fjallabaksvegr read as the editor's | marked; reworded; separated |
| 56 | n | small | “the week they told Bjǫrn of”: they said nearly a week | corrected |
| 57 | l | small | article where there is none | corrected |
| 57 | i | small | “movements” is a modern report word | “journey” |
| 59 | i | medium | one tangled sentence, hard to understand | two sentences |
| 59 | n | medium | second reading had no ground and could be taken for the editor's; case of mun stated as certain | part 032 as ground; marked |
| 60 | i | medium | “before you came to be a traitor” said that he had become one | “without your being … as well”, after the editor |
| 60 | n | medium | weak guess about the grandfather | cut; see above |
| 61 | n | small | evidence for the step back in 57 not used | added |

## Pronunciation
Checked: hornafjǫrð, hornafjarðar, útanferðir, svínafells, borgarhǫfn, eyjafjallajǫkul, skógahverfi, húsfreyja, sigfússsona, sigfússsonum, sigfússsynir, rjúfaz. All come out right; **nothing is missing in LEXICON.**

## Findings refused
- **“to be told of”** (28): the formula as in part 095; kept.
- **“put the roofs on the booths”** (27), **“by a handshake”** (21), **“the men who had been at the burning”** (1): house renderings.
- **far in the dative** (2): the attraction is the editor's explanation; right.
- **aurum** (13): “in what goods” (`l`), “what kind of payment” (`i`): right, after the editor.
- **skyldi, þyrfti** (28, 41) as 3rd person plural: this edition's form of the past subjunctive.
- **“And”/“but” for ok** (45): “but” is needed in English after “I did meet Kári”.

## Not certain
- 22, 40, 47, 59, 60: see above. 42: á before fjall.

## Count (rows of the table)
Major 0, medium 7, small 34.
