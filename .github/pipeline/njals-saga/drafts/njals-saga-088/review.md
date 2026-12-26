# njals-saga-088 — review of units.json, 2026-12-26

One reviewer (one helper, an AI), not the drafter. The glossary was checked by another helper (review-gloss.md).

## What was done
- A translation of my own from the packet, in outline, before units.json was opened.
- Pass 1: all 47 units (`l`, `i`, note) and the about, with the editor's notes: pp. 353 and 355 as page images, pp. 354 and 356 in the scan's own text. The formulas were set beside parts 005, 032, 040, 081, 084, 086 and 087.
- Pass 2: the idiomatic English alone, from start to finish. Then the new and broadened glossary entries, and the known ones (first part of each entry), against the final text.
- By script, after the changes: valid JSON; the units together equal the packet's text exactly, joined by one space; no empty field. Now 46 units.

## Not done
- No dictionary, translation or other edition was opened; meanings rest on the editor's notes, the published parts and general knowledge.
- The validator and the build were not run. No audio was made.

## Decided (the places flagged; units counted from 0, in the draft's numbering)
- **þrímenningr** (2, 6): “second cousin” stands. The third degree counted from the common forebear gives it, and næsta brœðri, which the editor offers as the older word, is the second cousin. His „geschwisterkind“ alone points to a first cousin, which is brœðrungr (part 077). No earlier part has the word.
- **The cut before fyrir þat er** (43/44): removed.
- **ryðja við aðilja** (20): “base a challenge on kinship with the plaintiff”, as the editor explains it.
- **með oss** (27): “between us”, that is, the two sides: the editor („mit einander“), and þreyta með sér in part 012. The note says “most likely”.
- **The cottagers** (29, 37, 38, 45, 46): a búðsetumaðr keeps house for himself but has no milking animals. The first juror rents his land and has the animals, the second has a third of the land; one is saved by each of the two rules at the end. hafa þeir … ok hinn: the second man and the tenant share one hearth.
- **The supplied quotation mark** (38, 355.13): the note opens with the print's reading. Kept.

## Changed (units in the draft's numbering; from the old 45 on, the number is now one lower)
| unit | field | pass | severity | what was wrong | what was done |
|---|---|---|---|---|---|
| 2 | n | 1 | medium | the note left “second cousin” hanging on a German word that says something else | the degree explained (same great-grandparents); the editor's two statements kept apart; shortened |
| 2 | l | 1 | small | annarr “the-other”, against “another” in `i` | “another” |
| 4, 16 | i | 2 | small | “named witnesses that …” is not English | “named witnesses to it that …” |
| 5 | n | 1 | medium | “leaves the names out, as it did in part 087”: 087 names no jurors at all, it is part 081 that has nefndi þá alla á nafn | part 081 |
| 6 | l | 1 | medium | eigu at ryðja “have to clear”, a duty that the text does not state; 087 has “ought to” for the same verb | “ought to” |
| 6 | n | 1 | small | the law repeated from the about; er … eigu at ryðja not explained | replaced by the sense of the clause |
| 7 | l | 1 | small | “for of-laws sake” unreadable | “for laws' sake” |
| 7 | i | 2 | small | “you two are void as jurors” | “disqualified as jurors” |
| 7 | n | 1 | small | the verb at the head could be read as a question | said that it is a statement |
| 8 | l, i | 1 | medium | handseldu máli Flosa: `i` made Flosi the giver, where the Norse has “the case of Flosi, made over” | `i` rebuilt; `l` “(in) the-handed-over case” |
| 9 | n | 1 | small | alþýða given as all- + þjóð | al- + a word from þjóð |
| 10 | n | 1 | small | “Remember this sentence” points ahead | cut |
| 11 | i | 2 | small | “pushed hard forward now” | rebuilt |
| 13, 35, 40 | n | 1 | small | closing remarks that repeat or only colour | cut |
| 14, 24 | l | 1 | small | gera at “to (it)”; part 084 has “about (it)” | “about (it)” |
| 15 | i | 2 | small | “has now overlooked something” | “has overlooked something this time” |
| 17 | n | 1 | medium | gave away that a fault about fara með sǫk is coming | cut |
| 20 | i | 2 | medium | “make his challenge by kinship with” hard to follow, at the point on which the argument turns | “base his challenge on kinship with … but on kinship with” |
| 20 | n | 1 | small | long; the law said twice | rebuilt, shorter |
| 24 | n | 1 | small | “verdict of the crowd” beside kviðr ‘verdict’ | reworded |
| 29 | n | 1 | major | the búðsetumaðr “merely lodged in a cottage”: by the editor's note he had a household of his own, only no milking animals | corrected; it is now Eyjólfr's claim, not a fact |
| 34 | i | 2 | small | “match his skill in the law with him” ambiguous | “try his skill in the law against him” |
| 34 | n | 1 | small | the noun lǫgkœni given as if it were the adjective | “a noun from” |
| 36 | n | 1 | small | the editor's „an gutem“ given as ‘goods’ | ‘of goods’ |
| 37 | n | 1 | medium | “was no cottager”: decided the question before Þórhallr does | cut |
| 38 | n | 1 | medium | the second man “looks like a lodger, yet he owns land”: not in the text or the editor, and again decides the question early | cut; the guess about who rents the land stays, marked “probably” |
| 40 | i | 2 | small | “used such very big words about its being right” | “had such very big words to say about …” |
| 41 | i | 2 | small | “told … everything …, how” does not join | rebuilt |
| 43+44 | t, l, i, n | 1 | medium | cut before fyrir þat er, where the print has no mark; the whole is 33 words, below the limit of about 35 | joined as one unit (43); “men who by right belong on it” |
| 45 (now 44) | i, n | 1 | small | “owns three hundreds in land”; long note | “land worth three hundreds”; the note shortened |
| about | – | 1 | major | the second ground was “somebody who merely lodges”: wrong, and with it both challenges were told in advance | the two requirements in general terms; “where these lines run is what the two sides will argue about” |
| about | – | 1 | medium | a juror close to “the party that brings the suit” states the very point that is disputed; “not his by birth” misleading | “a party in the suit”; “not his own” |
| about | – | 1 | small | “if enough of the jury falls away” hints at the next part | “a jury that was wrongly made up could cost the plaintiff his case” |

Count, by row: major 2, medium 10, small 21.

## Refused
- gloss.json: no entry found wrong; nothing changed.
- 15 `l`, “to-the-wise-man … has now over seen-itself”: harsh, but it shows the dative and the middle voice, and the note explains it.
- 1 `i`, “how far these men … are lawful neighbours”: stands for hversu réttir.
- 7 and 30: “a correct and lawful challenge” in both, because the Norse is the same (rétt lǫgruðning).
- 11/12 and 37/38 stay cut: each cut falls at a comma and at a change of clause or of tense.
- 28, the second þá: “them”, with the other possibility in the note.

## Not certain
- Who rents the land (38): probably the first juror; the text does not say it outright.
- búakvið (46): accusative, or dative without its ending.
- 1, þeira: Flosi's companions, or the neighbours just named; the note has “it seems”.

## The source text
No transcription error found on pp. 353 and 355, read on the images at reading speed.
