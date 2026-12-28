# njals-saga-100 — review of units.json, 2026-12-28

One reviewer, an AI helper (not a human scholar), not the drafter. No human has checked this part. The glossary was only compared, not reviewed again.

## What was done
- Pass 1: all 59 units (`l`, `i`, note) and the about, against the packet. The editor's notes were read in the packet's digest and in the scan's text layer (ocr.txt); those on pp. 401 and 403 also on the page images. Parts named in the notes were looked up by script in those parts' units.
- Pass 2: the idiomatic English alone.
- By script, after the changes: see the end.

## Not done
- No dictionary, translation or other edition was opened. Grammar beyond the editor's notes rests on general knowledge.
- The validator and the build were not run. No audio was made. gloss.json was not edited.

## Decided (units counted from 1)
- **þrjú nǫkkur** (4): “three” in `i`, after the editor's “probably three in number”. That nǫkkur can hardly make the number vague was the draft's own inference beside the editor's name; the note now leaves “some three” open.
- **hundvillir** (3): right as drafted, and the editor's explanation is given as his.
- **oss gerir ekki annat** (16): the editor's sense, “nothing else is left to us”, now stands in `i`; the literal sense is marked “perhaps”.
- **at líku** (16): “in any case”, after the editor; the form is now explained.
- **Hafði jarl á því ríkra manna hátt** (32): hátt is the accusative of háttr, ríkra manna genitive plural; right.
- **illa gefit** (42): “showed herself bad”, after the editor; “did badly” could be read as failure.
- **hafði átta** (43): the participle of eiga, not “eight”; right.
- **settiz í stein** (45): “entered a monastery”, after the editor; the accusative now shows in `l`.
- **gekk suðr** (46): a pilgrimage to Rome, the usual sense and the editor's; the note says that the saga has only “south”.
- **Tann** (48): probably accusative, of Taðr; hedged.
- **barna Brjáns** (49): the note says plainly that the saga is wrong about Donnchad and right about Murchadh. The three Irish names are matched to the Norse ones in 48.
- **vildi hann gjarna feigan** (50): “death-bound” in `l`, as in the table; “have him dead” in `i`, in the sense of part 053.
- **gaf upp … ena sǫmu sǫk** (51): persons in the dative, offence in the accusative; right.
- **til sinnar handar … hvárr jarlanna** (56), **innar / útar frá** (57): right, and as in parts 007, 020 and 052.
- **Given away:** nothing. Neither the battle nor Brjánn's death is mentioned; the about stops before the jarl's hall.

## Changed
| unit | field | severity | what was wrong | what was done |
|---|---|---|---|---|
| 2 | i | small | “everything for the voyage”: “everything” is not in the text | rebuilt |
| 4 | l | small | dative einu hverju sinni not shown | “at-one certain time” |
| 4 | n | medium | the draft's inference about nǫkkur read as the editor's, and too sure | “some three” left open |
| 6 | i | small | “until” for svá at | “so much that” |
| 7 | l | small | um nótt eina as “on night one”; article added without brackets | “during night one”; “(the-)ship” |
| 10 | n | small | “Four words after the storm” is unclear | reworded |
| 12 | l | small | við and í blurred, accusative not shown | “by Orkney into Hrossey” |
| 12 | n | small | the editor marks only the case; the reason was given as his | separated |
| 16 | l | small | “does not other” cannot be read | “does nothing other” |
| 16 | i | medium | “Nothing else will help us” is not the editor's sense, and the first því at was lost | “for nothing else is left to us” |
| 16 | n | small | the literal sense given as certain; líku not explained | hedged; dative of líkr |
| 24 | i | small | “This much” adds colour | “This” |
| 30 | l | small | “with” twice, for við and for með | “through persuasions” |
| 32 | i | small | “great men”; the note has “powerful” | “powerful men” |
| 33 | l | small | dative sér not shown | “brought he himself” |
| 33 | i | small | “won the jarl's warm friendship” adds colour | “came into great favour with the jarl” |
| 35 | n | small | “Fair hill” given as an explanation of the name; the editor only identifies the island | “calls it” |
| 41 | n | medium | read as if the father too was king from 989 | “had been king there before him” |
| 42 | i | medium | “did badly” misleading; the sentence ran like a ready-made version | rebuilt from the grammar and the editor's note |
| 45 | l, n | small | í stein (accusative) as “in” | “into” |
| 46 | i | medium | “his son” could be Brjánn's; “his pilgrimage” as if already known | “Kylfir's son”; “went on a pilgrimage” |
| 46 | n | small | Rome is not in the text | said |
| 48 | n | medium | Tann called accusative without doubt | “probably”; Taðr, the editor's other spelling, named |
| 48 | n | small | “probably two men have been mixed up”: the editor speaks of a confusion or misunderstanding | “there is some mix-up here” |
| 50 | i | small | sounded ready-made | rebuilt |
| 52 | i | small | “kept urging” for mjǫk | “urged … hard” |
| 52 | n | small | “the part played by her brother”: in what? | “in the quarrel” |
| 56 | l | small | konungi as “by-the-king” reads as “beside” | “for-the-king” |
| 59 | i | small | “was chosen”: nobody chooses | “they got Gunnarr … to tell” |

## Pronunciation
Compounds in f-: áfǫll, grunnfǫll and hornafirði are in LEXICON; hornafjarðar is read rightly without it (see review-gloss.md). **Nothing to add.**

## Findings refused
- **“three great waves”** (4) without “some”: the editor's sense; the doubt is in the note.
- **gaf þeim vel byri** (34), “fair-wind” in the singular: byri is plural, as the note says; `l` keeps the wording of part 052.
- **“the-jarl”** for jarl without the article: so in `l` in earlier parts; the note on 20 mentions it.
- **“full-grown”** (48, `l`) for frumvaxta: as in part 041; `i` and the note have “just grown up”.
- **“whole hall was full”** (57): “filled” in `l`, and “manned” in the note.
- **Gunnarr, son of Lambi** (59): that he mocked Skarpheðinn at the fire (part 075) could be recalled; left out, so as not to point ahead to how he tells the story.
- **“Boru”** (43): not from the editor, and the note does not say that it is.

## Conflicts with gloss.json
None. gerir (“nothing else will do for us”) is a freer wording of the same sense as unit 16.

## Not certain
- 4 (nǫkkur), 16 (gerir), 35 (origin of the name Friðarey), 44 (hreða), 46 (suðr), 48 (Tann).

## Count (rows of the table)
Major 0, medium 6, small 23.

By script: valid JSON; 59 units; every `t` the same as before the review, and joined they equal the packet's text; t, l, i and n filled on all units; quotation marks balanced in t, l and i. No cut moved, and the about was not changed.
