# njals-saga-089 — review of units.json, 2026-12-26

One reviewer, an AI helper, not the drafter. No human has checked this part. The glossary is being checked by another helper.

## What was done
- A translation of my own from the packet, in outline (in my head, not saved), before units.json was opened.
- Pass 1: all 56 units (`l`, `i`, note) and the about, with the editor's notes on pp. 356–359 as page images. The formulas were set beside parts 032, 081, 087 and 088; other phrases beside parts 006, 021, 022, 075 and 086.
- Pass 2: the idiomatic English alone, from start to finish.
- By script, after the changes: valid JSON; the units together equal the packet's text exactly; no empty field. 56 units, no cut moved.

## Not done
- No dictionary, translation or other edition was opened. Grammar and word meanings beyond the editor's notes and the published parts rest on general knowledge.
- The validator and the build were not run. No audio was made. gloss.json was not reviewed.

## Decided (units counted from 0)
- **váttorð komit fyrir** (38): changed to “come in the place of”. fyrir has the accusative; koma fyrir + accusative is ‘be given for, in return for’ in parts 021 and 022 (koma fyrir Kol); and the next clause follows well from it. The editor has „hat verhindert“. The note calls the place uncertain and gives the editor's view.
- **kviðar þegna níu** (37): þegna níu with oss, accusative, most likely. The genitive plural is possible (compare níu búa kvið, 44) and stands in the note.
- **beitt** (41): from beiða, as in part 081 (47, 51), where the note gives the editor's ‘shall have asked’. Not beita.
- **um at skilja** (41): ‘decide about’; part 081 has um at bera at the same place.
- **þá Flosa** (26): “them” kept in `l`; ‘then’ is as good, the sense is the same. The note says so.
- **Three marks** (21): the text says it for each man; the editor doubts whether that is right in law. The note now keeps the two apart.
- **hrakit** (1): ‘driven back’, to the loss of Flosi's side (fyrir þeim).
- **Fannz þat á í ǫllu** (13): finnaz á, ‘be noticeable’, and í ǫllu, ‘in everything’. Kept.
- **kynni** (5): 3rd person plural, past subjunctive of kunna. Kept.
- **bergr þessu við** (12): bjarga e-u við, as the editor explains it. Kept.
- **af ǫðru hafa metnað** (24): ‘pride oneself on something else’; the same shape as Flosi's own words in part 075.
- **En þér til at segja** (30): no verb; the note says what must be supplied.
- **skylda nú til lǫg** (38): plural verb, lǫg its subject, ‘us’ understood. Kept.
- **bera sannan at sǫkinni** (43, 47, 48), **neyta eða njóta** (49): as in parts 032 and 087. Kept.
- **þá kýs ek sókn undir mik** (53): ‘reserve to myself’, the editor's sense. Kept.
- **The last speech** (55): í hug mér ‘inwardly’. bregða í brún is sure (part 006, “taken aback”). ofarliga kleyja rests on the editor alone, and the note says that it is uncertain.
- **sóknargǫgn** (52): the note opens with the print's reading sǫ́knargǫgn. Confirmed on the image.

## Changed
| unit | field | pass | severity | what was wrong | what was done |
|---|---|---|---|---|---|
| 38 | l, i, n | 1 | major | “has prevented the four”: goes against the accusative and against koma fyrir elsewhere in the saga | “come in the place of”; the note gives both views and the reasons |
| 16 | n | 1 | medium | “the second hann … the third”: there are only two | first Njáll, second Þórhallr |
| 21 | n | 1 | medium | the note made the text look unclear; it is the law that the editor doubts | the two kept apart |
| 36 | n | 1 | medium | the verdict was said to follow Mǫrðr's statement in part 087; it follows his call in part 081 | corrected |
| about | – | 1 | medium | the same mistake about the source of the formulas | corrected |
| 37 | n | 1 | medium | the other construction glossed ‘nine jurymen’, which the form does not give | ‘for the verdict of nine men’ |
| 41 | l, i | 1 | medium | `l` “this case ought to accompany” made the case the subject; `i` “called on us for all the words … asked for before the court” hard to follow and unlike part 081 | set to part 081 |
| 42 | l, i | 1 | medium | lǫgkvǫð as accusative, against part 081 and the editor; `i` “He called in the case” reads wrongly | set to part 081 |
| 52 | l | 1 | medium | “which the-charge ought to accompany”: dative not shown, subject and object turned round | “to-the-charge” |
| 55 | l, i, n | 1, 2 | medium | “their brows will twitch”: the idiom was not recognized, though part 006 has it; the uncertainty of the second idiom not stated | “how taken aback they will be”; note rebuilt |
| 15 | i | 1 | medium | “what they have to boast of”: the Norse is ‘what they are boasting of’ | corrected |
| 1 | i | 1 | small | “had gone very badly” loses hrakit | “had been badly driven back in the case” |
| 11 | n | 1 | small | ‘you have (to be) nine’ for þér eiguð níu at bera | corrected |
| 14 | n | 1 | small | “burners”, not the house wording | “those who were at the burning” |
| 20 | l | 1 | small | “the-court” for í dóm, no article | “into court” |
| 26, 30, 39, 42 | n | 1 | small | reason or part number missing, or an unclear explanation | made plain |
| 41 | n | 1 | small | beitt “most likely” without a reason | part 081 given |
| 43 | n | 1 | small | the remark on English ‘have’ explains nothing | the three participles named |
| 24 | n | 1 | small | hafa metnað af not explained | added |
| 3, 12, 29 | n | 1 | small | closing remarks that only colour, or (29) guess at Skapti's thoughts | cut |
| 54 | n | 1 | small | “the other side has the word” | “is called on to answer” |
| 3 | i | 2 | small | “did not have the understanding to know” | “was not wise enough to know” |
| 5 | i | 2 | small | word order | “sent word back” |
| 12 | i | 2 | small | “will be able to win” | “can win” |
| 13 | i | 2 | small | “were boasting greatly now” | “were now boasting a great deal” |
| 14, 17 | i | 2 | small | “finished” too weak for eytt, and in 17 ambiguous; ‘now’ twice in 14 | “come to nothing” |
| 24 | i | 2 | small | “take pride in something other than our having done” stilted | rebuilt |
| 25, 26 | i | 2 | small | one sentence hanging over two units, the second only a fragment | two sentences |
| 29, 35, 37, 39, 43 | i | 2 | small | stiff order, or punctuation | smoothed |
| about | – | 2 | small | “lying in his booth with a bad foot” | “whom a bad foot keeps in his booth” |

Count, by row: major 1, medium 10, small 19.

## Refused
- 4/5, 7/8, 13/14, 20/21, 25/26: each pair is under 35 words and could be one unit; the cuts fall at a semicolon or a change of clause, as in the published parts. Not joined.
- 8, `i` “for men who lived nearer”: því at would also bear “because”; “for” is right in speech.
- 18, “That is all very well”: fits Vel er þat … en.
- 31, “the only man I knew of who knew it”: clumsy to count, but it is what hann einn vissa ek kunna says.
- 44: “nine neighbours” kept, though five speak; the note explains it.

## Not certain
- váttorð komit fyrir (38); þegna níu (37); ofarliga kleyja (55).

## Compounds with a second element in f-
Only Sigfússonu (Sig- + fúss); it is in LEXICON (ˈsɪgfusɔnʊ). No entry is needed. (frumhlaup and framburðar begin with f; Austfirðingadóm has f after a voiceless t, so the rule for [v] does not touch it.)

## The source text
No transcription error found on pp. 356–359, read on the images at reading speed.
