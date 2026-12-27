# njals-saga-095 — review of units.json, 2026-12-27

One reviewer, an AI helper (not a human scholar), not the drafter. No human has checked this part. The glossary was checked by another helper (review-gloss.md).

## What was done
- Pass 1: all 80 units (`l`, `i`, note) and the about, against the packet. The editor's notes on pp. 379–383 were read in the scan's OCR, and p. 380 also as a page image. References to earlier parts were looked up in those parts' units.
- Pass 2: the idiomatic English alone.
- By script, after the changes: valid JSON; the joined `t` equals the packet text in all 30 paragraphs; no `t` changed; t, l, i and n filled on all 80 units; quotation marks balanced across units in t, l and i. No cut moved.

## Not done
- No dictionary, translation or other edition was opened. Grammar beyond the editor's notes rests on general knowledge.
- The validator and the build were not run. No audio was made. gloss.json was read, not edited.

## Decided (units counted from 1)
- **hitt mun ek ekki á kveða** (8): “say outright”, as the editor. That kveða á elsewhere means “lay down, fix” stands in the note.
- **báru … út á ána** (22): `i` now “carried”, the plain word; the editor's “threw” is in the note.
- **ofan frá þeim** (22): “below them”, by the pattern of ofan frá Dal (part 053); marked as uncertain.
- **í þessu hljóp maðr at baki honum** (28): honum is Þorgeirr; the man is not named.
- **Hann** (33): Lambi, the last named (the editor); (36) Kári.
- **tók hana í sundr** (39): impersonal, hana = mjǫðmina. Right as drafted.
- **en en fremri hyrnan** (43): conjunction and article. Right as drafted.
- **gerðiz** (14): past subjunctive, as in the glossary; the form is the same in the indicative.
- **því at eins … nema** (68): “only if”, as in part 085.

## Changed
| unit | field | severity | what was wrong | what was done |
|---|---|---|---|---|
| about | – | small | “asleep by day” is not said in part 094 | cut |
| 1 | l | small | þenna is “this” | corrected |
| 2 | i | medium | farið “go, travel” was lost, and gemsið made only a matter of noise (editor: less boisterous) | rebuilt |
| 2 | n | small | closing remark explains the obvious | cut |
| 5 | i | small | “see” added; okkr is dual | “it pleased us both” |
| 7 | l | small | skapi has no article | corrected |
| 7 | i | small | ætla, which Kári takes up, was lost | rebuilt, pointed out in the note |
| 7 | n | small | repeated the about | cut |
| 8 | i | small | order close to a stock English proverb | rebuilt from kann at verða and lifa langan aldr |
| 8 | n | small | other sense of kveða á not said | added |
| 11 | i | medium | clumsy, and missed gera sér allt til ágætis | rebuilt |
| 11 | n | small | the construction was not explained | added |
| 13 | i, n | small | ætlat is “intended”, not “decided”; the remark on it was interpretation | corrected; cut |
| 14 | l | medium | brœðrum is dative, the blame is laid on them; “charge … with” made them the object | corrected |
| 14 | l, i, n | medium | gerðiz taken as a plain past, against the glossary | subjunctive; note says so |
| 15 | l, n | small | “basket” against “crate” in `i`; padding | “turf-crate”; cut |
| 16 | i, n | small | félagi has the house word “partner”; that the man knows Þorgeirr personally is a guess | corrected |
| 18 | l | small | sjá is “this one” | corrected |
| 18 | i | small | “for the taking” is a stock phrase; conditional lost | rebuilt from bæri í hendr |
| 19 | l | small | “sleep to all day” is not English | reworded |
| 20 | l | small | “sooner than” unreadable | “before” |
| 21 | n | small | padding; “at grass” is not in the text | cut |
| 22 | i | medium | “a little” is not in the text; “threw” is not what the word says | “below”, “carried” |
| 22 | n | medium | ofan frá stated as certain, though the glossary has the opposite; “stuck in the ground” not in the text | uncertainty stated |
| 24 | i | medium | the double negative was unreadable | rebuilt |
| 24 | n | **major** | said the editor finds a killing in Gísla saga shameful because the man lay unprepared; he says that of the killing of Sigurðr (Norna-Gests þáttr, Brot) and only refers to Gísla saga | corrected |
| 26 | i | small | “them … they” unclear | “the men” |
| 26 | n | small | guess about their weapons; Lambi has a spear soon after | cut |
| 27 | l | small | fyrir var is “was before (him)” | corrected |
| 28 | n | small | “never named” reaches beyond this part | “not named” |
| 29 | l, n | small | þeim is the possessor; the last remark repeated unit 31's | corrected; cut |
| 30 | n | small | vague claim | replaced by a countable one |
| 31 | l, n | medium | frá “off” (klauf frá) was left out | added |
| 33 | i, n | small | “He” after three names did not say who | “Lambi”; note reworded |
| 36 | i | small | the same: “He” | “Kári” |
| 37 | n | small | padding | cut |
| 38 | n | small | “almost like a refrain … each of these fights” is not so | cut |
| 41 | l | small | hǫgg has no article here; two pronouns for one | corrected |
| 42 | i | small | whose shield was unclear | “Leiðólfr's shield” |
| 44 | i | medium | “struck his leg from under him” reads as a knock; the leg is cut off (editor: schlug ab) | “struck off” |
| 48 | i | medium | því at and þó were left out; málum is not “quarrels” | corrected |
| 48 | n | small | Ketill did not “call” his place hard; part 054 says he felt it so | corrected; þó explained |
| 49 | n | small | padding | cut |
| 51 | l | small | mannmart is “many men” | corrected |
| 52 | i | small | framit sik was “won himself a name” in part 067 | house word, with the reference |
| 53 | i | small | “long” is not in the text | “well remembered” |
| 55 | i | small | a statement was made a wish | corrected |
| 56 | i | small | “no one was a better host” is a stock phrase | rebuilt from beztr heima at hitta |
| 63 | l | small | “ended with” unclear | reworded |
| 64 | n | small | padding | cut |
| 67 | i | small | hard to read; mun lost | reworded |
| 68 | n | small | reference missing | part 085 added |
| 69 | l | small | sínum is “his own” | corrected |
| 69 | i | medium | “a third of it, as his share” clumsy, and en “but” lost | rebuilt |
| 72 | l | small | ná is “reach” | corrected |
| 73 | i | small | verðr is a plain future here | “will be” |
| 74 | l | small | verb added without need | cut |
| 76 | n | small | tala um fyrir not explained | added, as in the glossary |
| 80 | n | small | padding | cut |

Added to `.github/scripts/norse_g2p.py`: raufarfelli, sigfússsonar (the converter gave [v] for the f of the second part). Already there and right: markarfljót, málaferlin, svínafells and the other forms of Sigfúss- in this part. ofreflismǫnnum comes out right without an entry ([f] before r); so do óvarliga and áfram.

## Findings refused
- **statt** (3): the note has staddr “placed”; the glossary calls it a participle of standa, whose participle is staðinn. The note stands.
- **þá sjau** (10): “those seven” and not “then seven”: til þeira follows.
- **eigi óhræddari** (77): “no less afraid” is right.
- **spurred** (6) for keyra: as in part 022.
- **the Kolr who fell at the Althing** (58): right, part 093 has him dead in the battle.
- **killed five** (53): the count in the note is right.

## Not certain
- **ofan frá þeim** (22): below or above.
- **báru** (22): carried, or threw as the editor has it.
- **et øfra** (14): the editor himself thinks it inexact; the note says so.
- **þriðjungi** (69): why a third is not said; the note has “presumably”.
- For the glossary, not changed here: **statt** should go under staddr, and **ofan** should allow “down from, below” for ofan frá.

## Count (rows of the table)
Major 1, medium 11, small 47.
