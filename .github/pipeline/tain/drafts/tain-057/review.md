# Review — tain-057 (62 units, 129 new glossary forms, 22 known forms broadened)

One helper, not the drafter, made two passes before publication.

## First pass
- Own rough translation of the seven blocks from the Irish before the draft's English and its NOTES.md were opened. (packet.md and conventions.md had been read; no translation in them.)
- All 62 units, t → l → i, and every note. The phrases used before were looked up by script in parts 001–056.
- Windisch's German and notes, pp. 724–736, and his word-list with its addenda and corrections, in the OCR.
- The words struck out at 733.2–3 are mentioned in unit 44, after leis: the right unit. 735.3 (n before airard and ardmín) in unit 51: right.

## Second pass
- `i` alone with `about`, for clumsy or ready-made English; then all 129 glossary entries and the drafter's 9 broadenings against the text and the units.
- After the edits, by script: units tile the seven blocks, `t` unchanged and no unit over a block; l, i, n present; quotation marks balanced and the same in t, l and i; gloss keys = novel-forms.json; every broadened entry begins with the whole known-forms.json entry; both files valid JSON. The part was not built and the validator not run.

## Corrected in units.json (18 units)
| unit | field | severity | what was wrong | done |
|---|---|---|---|---|
| 40 | l, i, n | wrong | Iss ed mod nar bo thornocht as "this is how it was, that … never bare"; issed mod is "it is scarcely" in 029.80 and 030.11, and two later copies of 029.80 have it with an extra "not", like nar here | "The ground was scarcely bare under them in all that time"; the note says that it is uncertain and gives Windisch's "in this way … not uncovered" |
| 60 | l, i, n | imprecise | "arch-beasts", "curving beasts" against published "animal-shapes" (048.68); note too certain | "animal-shapes"; uncertainty and the earlier place in the note |
| 15 | n | imprecise | the make-up of dunibuali given as fact; "like a beast" rests on it | "taken as"; the Stowe form dunbuaile named |
| 16 | n | imprecise | prisoner / published "victim" left unexplained | "prisoner" kept (gabtar na fir: they are to be taken alive), and the note says why the ford has "victim" |
| 17 | n | imprecise | tress "third" against "one of the three" not explained | explained |
| 12 | n | imprecise | rádit-sium: Windisch's passive not named | "they say"; his reading given |
| 56 | n | imprecise | úr "fresh" possible, only in NOTES.md | in the note |
| 57 | n | imprecise | "the words are those" of Cú Chulainn's mantle; one differs | "nearly" |
| 36 | n | imprecise | "the same question": 056.8 asks who would be the right one | "much the same" |
| 29 | i, n | imprecise | "did not trouble to look" is Windisch's; "in peace or in war" has no support here | "was not looking for its door in particular"; words dropped |
| 31 | i | imprecise | díb "of them" lost; "very midst" added | "eight hundred of them, warriors brave to the full" |
| 32 | i | imprecise | "a drop", "a spot" not in the Irish | "with no blood on him and no red" |
| 30 | i | imprecise | "one soldier": no "one" in the Irish | "a soldier" |
| 50 | i, n | imprecise | "to be a seat"; ba ṡuide is "under the seat"; Barallsat not marked uncertain | "to go under their leader's seat"; marked |
| 49 | i | style | "there were likely three times" | reordered |
| 54 | l, i | style | glan twice ("clean and pure") | "of a clean crimson" |
| 51 | n | style | for- not carried to its sense | "so “very proud”" |
| 33 | n | style | da ḟis for the text's dá ḟis | dá ḟis |

## Corrected in gloss.json
- New forms, wrong: minaig ("breaks"; it is "makes small"); araisein ("meanwhile"; arái sein "for all that", as in 049.1); ṅ-dírecra ("without its length mark"; it has it); rádit-sium (past passive, against the unit).
- New forms, imprecise: dunibuali and dunibualed (etymology now marked uncertain, "so Windisch" for the sense); cimbeda (gen. sg., "prisoner" as in the units); génnu (comparative for the highest degree); hí-sin; rar-fúaberad-ni; ecrait (case); bern (bern chét); n-erriuda, cliathbernadach, ṡlúag (case); fíallach; bhá ("under which"); ṡuide; ardmín, foruallach, urud, úrchass, tuagmilaib, rita-coemnacair, barallsat, mórbrethir, análfadaig, gustráthsa (sense or uncertainty as in the units).
- Broadened besides the drafter's: romór, ḟuligud, ḟordergad, aursloicthi, urslocthi, ursloicthi, midi, findbuide, dessetar, ras, leith, go, mod. The drafter's additions to dán, chostud and tǽt reworded. Old entries copied whole by script.

## Looked at and left
- 30 bern chét "a gap of hundreds": cét can be gen. pl., as in cliathbern chét and in Windisch's German. The Stowe copy's hundred on each side is in the note. "A gap of a hundred" is quite possible.
- 12 narchessi, ro bífad: Windisch's readings, both marked uncertain.
- 40 "all but bare" (trodden bare) would also fit the words. Refused: the later copies and the sentence that follows, throng beside throng, speak for a covered ground.
- 52 rita-coemnacair left in Irish in l, "he was" in i, as in 052; the last four nouns are marked uncertain.
- 55 gossarda left in Irish. 34 "bands of land" with "perhaps".
- 21 ḟorddiglammad: "to waging" stands only on the later copies; the note says so.
- 2, 7 "from the north-east": airthúaid is so in Windisch's list and anairtúaith in 013 and 028.

## Not checked
- No page image was opened for a reading; length marks and dots rest on the establish log.
- The dictionaries of the Royal Irish Academy and Thurneysen's grammar were not consulted. Lemma forms and derivations in the glossary rest on Windisch, the published entries and the form itself.
- What the Stowe and other copies read is taken from the OCR of Windisch's footnotes.
- The 306 known forms were read in their first 330 signs, about 30 of them whole; only those whose entry seemed not to cover this part were broadened.
- Uncertain and marked in the note or the glossary: narchessi, ro bífad (12), dunibuali (15), dán cimbeda (16), ḟorddiglammad (21), irail (27), hacgmi (33, 46), fíallach feraind (34), iss ed mod (40), barallsat (50), rita-coemnacair, urud, chostud (52), tóbach (53), gossarda (55), úrchass (56), dergintliud (59), tuagmilaib (60), intlaissi (61).
- No English translation was opened. One English sentence quoted in Windisch's own footnote on p. 726 (O'Grady, on dán cimbeda) was seen in the OCR; units 16 and 18 do not follow its wording.
