# njals-saga-103 — review of units.json, 2026-12-29

One reviewer, an AI helper (not a human scholar), not the drafter. No human has checked this part. The glossary was not reviewed.

## What was done
- Pass 1: all 38 units (`l`, `i`, note) and the about, against the packet and reader A's report of the editor's notes. The scans of pp. 412, 413 and 415 were looked at for the editor's German; for the other pages reader A's report was used.
- The parts named in the notes were checked for 046, 051, 054, 057, 096, 100 (by unit) and 102 (text and translation). The handling of verse names was compared with every earlier part that has a verse in this spelling.
- Pass 2: the idiomatic English alone. No translation was opened. Phrases that I remembered, or half remembered, from published versions of the song were rebuilt from the grammar.

## Not done
- No dictionary or other edition was opened; grammar beyond the editor's notes rests on general knowledge. The validator and the build were not run. No audio was made. gloss.json was not edited; about forty of its entries were read.

## Decided (units counted from 1)
- **Verse names:** in earlier parts `l` has the ordinary spelling (Vetrliði, Skapti, Þorkell, Hǫskuldr for Vetrliþe, Skapte, Þórketell, Hǫskuld-; parts 058, 075, 094). So here too, in `l` and `i`: Hjǫrþrimul, Sanngríðr, Svipul, Gǫndul, Sigurðr. The one exception there is the two-syllable Níall in `l`, Njáll in `i` (075, 078, 081, 094); Bríann in `l`, Brjánn in `i` follows it.
- **Randvés bana** (7): genitives; who is meant stays uncertain.
- **grár fyr geirom** (7): with vefr; obscure, and said to be.
- **sigrvef** (8): “victory” kept as the word stands; the editor's “battle” is in the note.
- **Darraþar** (10–12): the name kept in `l` and `i`, the editor's Odin and the other reading in the note.
- **vindom** (10): statement, after the editor (seen on the scan: indicative, not imperative); the other possibility is in the note. **Ríþom** (17) has the same ending, but is “let us”.
- **vals of kosti** (12): kosti is accusative plural either way; that `of` is uncertain is said.
- **dregr … ský** (15): the construction is not uncertain: a singular verb with a neuter plural can only be the subjectless “(it) draws”. No warning needed; the reason is now given.
- **syngom heilar** (16): uncertain, and said to be.
- **berom** (17): with hestom; sverþom already has brugþnom.
- **ok sá þar í** (22): without a subject, after the editor; the other possibility now in the note.
- **téþe ben blœþa** (31): singular verb, so ben is singular in `l`; “wounds” in `i` after the editor; said to be not quite certain.
- **vask / frák** (30–31): he was there, yet he “heard”: left as it is, and the note says so.
- **Facts:** the Friday before Easter, the deaths, the fifteen men, the pilgrimage, Þorsteinn as the brother of Flosi's wife, Þváttá, Svínafell, Wales: right, and agreeing with the parts named. Nothing is given away ahead.

## Changed
| unit | field | severity | what was wrong | what was done |
|---|---|---|---|---|
| 1 | i | small | the event was only that a man went out | “this happened at Katanes: …” |
| 1 | n | medium | “a misunderstanding of the song” credited to the editor, who says only “a misunderstanding” | corrected |
| 2 | n | small | “a building of its own” told as fact | “it seems” |
| 4 | i | small | “a window that was there” clumsy | rebuilt |
| 7 | i | medium | “the hanging cloud” could not be understood without the note; “the women who are friends / of men will fill” broken badly | the warp named; sentences rebuilt |
| 7 | n | medium | “probably Odin” without the other view, or that the editor calls the text itself uncertain | both added |
| 8 | l | medium | “That is a-web set-up”: vefr goes with sá, so it is definite | “That is set-up, the-web” |
| 8 | i | medium | wording too close to what I remember of a published translation | rebuilt |
| 8 | n | small | the editor's one guess at yllir missing | added |
| 9, 11, 31 | l | medium | verse spelling of names, against earlier parts | ordinary spelling; the notes give both |
| 9 | i | small | “get through to the shield” is not í hlíf koma | “go into the shield” |
| 9 | n | medium | a play on skapt told as fact | marked as only a suggestion, not the editor's |
| 10 | i, n | small | “meeting weapon with weapon” forced; folk is here the battle | “into the fight”, “trading blows” |
| 11 | i | small | “men covered in blood”: it is the shields | “men's shields / covered in blood” |
| 12 | i | medium | last four lines stiff, and close to a remembered phrase | rebuilt |
| 12 | n | small | hans “the king's” as fact | “no doubt the young king's” |
| 13 | i, n | small | the relative clause hung loose; “of before byggþo” misreads | rebuilt; “the small word of” |
| 14 | i | major | the first half was all but word for word a well-known published translation | rebuilt; “will never forget” for aldre fyrnask |
| 14 | n | small | the editor's “with blood” missing | added |
| 15 | i | small | stiff, partly remembered | rebuilt |
| 15 | n | small | why “it draws” was not explained | added |
| 16 | l, n | small | hljóþ as singular against the editor's plural, not said | plural; the note says both are possible |
| 16 | i | medium | “May good luck be with our singing!” clumsy; the end close to a remembered phrase | rebuilt |
| 17 | i | small | “on bareback horses” is not English | “our horses unsaddled” |
| 17 | n | small | “let us” not explained beside vindom | added |
| 18, 19 | i | small | “tore the web down and into pieces”; “went away from the window and home” | smoothed |
| 21 | l | small | prests has no article | “a-priest's” |
| 22 | l, n | small | “(he)” against the note's “one could see” | “(one)”; the other reading named |
| 28 | i | small | “he asked him” unclear | “In the dream the jarl asked him” |
| 28 | n | small | “the usual verb” too strong | “a usual verb” |
| 31 | i, n | small | “before that” clumsy; the editor's “probably” missing | “but first”; “thinks that it probably describes” |

## Findings refused
- **“We wind, we wind”** (10–12): the plain sense of the repeated verb; anything else would be a detour.
- **“the skies … coloured”**, **“the web of Dǫrruðr”**: straight from the words, kept in substance.
- **es “when”** in `l` (15) beside “as” in `i`: the note gives both.
- **“fierce”** for snarpa (31), **“held the field”** (31): plain sense.
- **“said”, “told”** for the present segir (35, 36): house use.

## Not certain
- 7 (Randvér and his killer; the spears), 8 (yllir), 10 (Darraþar; lines 3 and 4), 12 (of), 16 (syngom heilar), 31 (ben).
- That no other phrase of the song agrees with a published translation cannot be promised: none was opened to compare.

## Count (rows of the table)
Major 1, medium 9, small 21.

By script: valid JSON; 38 units; every `t` the same as before the review, and joined they equal the packet's text; t, l, i and n filled on all units; quotation marks balanced; verse `l` and `i` have the line count of `t`. No cut moved.
