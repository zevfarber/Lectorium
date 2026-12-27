# njals-saga-094 — review of units.json, 2026-12-27

One reviewer, an AI helper, not the drafter. No human has checked this part. The glossary was checked by another helper (review-gloss.md).

## What was done
- Pass 1: all 67 units (`l`, `i`, note) and the about, against the packet and the editor's notes on pp. 374–379 as page images. Most references to earlier parts were looked up in those parts' units (012, 027, 042, 058, 059, 063, 069–072, 074, 075, 078, 080, 082, 084–086, 093).
- The glossary reviewer's points on minne, of, unno, rynnem and skjǫldo were checked and agreed with; the notes now say the same.
- Pass 2: the idiomatic English alone.
- By script, after the changes: valid JSON; the units together equal the packet's text; no `t` changed; no empty t, l, i or n; the verse units have the same number of lines in `l` as in `t`. No cut moved.

## Not done
- No dictionary, translation or other edition was opened. Grammar beyond the editor's notes and the published parts rests on general knowledge.
- The validator and the build were not run. No audio was made. gloss.json was neither read nor edited.

## Decided (units counted from 1)
- **fémútur** (38): “bribes” in `l` and `i`, as in part 080. The editor's neutral “money for his wound” stands in the note.
- **fjárheimtur** (55, 56): “money-claims” / “claims for money”, as in parts 006, 012, 013 and 014. That it could mean fetching livestock is said in the note as a possibility.
- **Holmsteinn, Þórketell** (9): Hólmsteinn and Þorkell in `l` and `i`, the forms of parts 080 and 093; the verse's forms are explained in the note.
- **rynnem** (2): 1st plural past subjunctive of the strong renna ‘run’, “we” for “I”.
- **rennendr** (5): plural participle of the weak renna ‘make run’.
- **unno** (5): past plural of vinna ‘do’, not of unna ‘love’.
- **Misprints** (9, 18): the notes open with the print's reading.

## Changed
| unit | field | severity | what was wrong | what was done |
|---|---|---|---|---|
| about | – | small | “All the same” had nothing to contrast with | reworded |
| 1 | n | medium | said that all three verses are addressed to Skapti; the second names him in the third person, the third is about the burners | corrected |
| 2 | n | medium | of sǫk minne, the easiest phrase to misread (“my”), was not explained | parse added, in agreement with the glossary |
| 3 | i | medium | “sang their song” is a stock phrase, not in the verse; mjǫk left out | rebuilt from hátungor and mjǫk |
| 3 | i | small | “red beard and all” adds a jaunty tone the verse has not | plain “with your red beard” |
| 4 | i | medium | fyr skjǫldo is “before the shields” (editor: vor den schilden einher), not “up to” | corrected |
| 4 | i | small | flatan rendered twice | one of the two dropped |
| 4 | n | medium | the case of vilja was not given | added |
| 4 | n | small | subject of the first clause not named | added |
| 4 | n | small | the word on which the closing line turns had no note | added |
| 5 | l | medium | rennendr is from the causative renna ‘make run’ (editor: laufen lassen); “runners” makes the men run | “the-drivers” |
| 5 | n | medium | the same: verb not identified, and rynnem in verse 1 is the other renna | parse added |
| 6 | n | small | “the wind” in i is supplied | said so |
| 9 | n | small | the difference between t and l/i was unexplained | added |
| 10 | i | small | allmjǫk is “very much”; nothing about loudness | corrected |
| 10 | n | medium | not in the text | deleted |
| 11 | i | small | “Then” added; the clause with “that” hung loose | rebuilt |
| 14 | l | small | two “that”s side by side were unreadable | order changed |
| 15 | i | small | “much good feeling” makes a second thing of góðr, which goes with rómr | rebuilt |
| 17 | i | small | unclear English | reworded |
| 19 | n | small | reference missing | added |
| 21 | i | medium | made a general saying (“the fewer … the better”) of a statement about this case; the Norse has því betr, er ek hefi færi | rebuilt from the grammar |
| 24 | n | small | a claim about frequency that cannot be shown here | replaced by what the text shows |
| 38 | n | small | the house sense and the editor's were run together as one gloss | the two kept apart |
| 40 | n | small | part 027 has efndiz þat ok vel síðan | “almost” |
| 42 | n | small | a claim about the whole saga | limited to this passage |
| 46 | n | major | wrong case: bjóða takes the dative of the person invited, as the note on buðu heim says | corrected |
| 51 | i | medium | “rode east with him”: him had no one to refer to | rebuilt |
| 52 | i | small | þá is ‘then’ | corrected |
| 58 | l | small | en after fyrr is ‘than’ | corrected |
| 65 | l | small | “of-all … at themselves” is not English; alls ekki is ‘nothing at all’ | corrected |
| 67 | l | small | “baited” will be misread; æja was “rest” in earlier parts | house word |
| 67 | i | medium | “fell into a deep sleep” is a stock phrase; the editor: a long sleep | rebuilt from taka á sik svefn mikinn |
| 67 | n | small | followed the old wording | adjusted |

## Findings refused
- **þótt rynnem** (2): `i` “because I ran” for “though we ran”: the editor has “weil”, and `l` keeps “though”.
- **hinn es** (3): third person in the Norse, “you” in `i`: it goes on from the address in the first half, as the editor takes it.
- **skyldu eigi** (33): “did not have to”: right (editor: brauchten).
- **enn bezti gripr** (47): “a very fine piece”: right for the superlative with the article.
- **Þeir Kári** (50, 54): “Kári and Þorgeirr”: right, the text names the two.
- **The dashes in verse** (4): kept, as in the verse of part 078.

## Not certain
- **skógs, rógs, bergs**: conjectures of K. Gíslason; the notes say so.
- **víga Njǫrþo** (4) may be Skapti alone; the note says so.
- **svefn mikinn** (67): long or deep; the editor's “long” is followed.

## Count
Major 1, medium 11, small 22.
