# njals-saga-086 — review, 2026-12-25

One reviewer (one helper, an AI), not the drafter.

## What was done
- A working reading of the Norse was made from the packet before the draft was opened.
- Pass 1: pp. 344–347 as whole page images, the foot of p. 343 and the head of p. 348, with the editor's notes; all 64 units (`l`, `i`, note) and the about. The law formulas were set beside parts 040 and 081.
- Pass 2: the 35 new entries, the broadened ones, the known entries of the part's words; then the idiomatic English by itself.
- By script, after the changes: the units together equal the packet's text (spaces apart); `t` is unchanged; no empty field; every novel form and every form of the text has an entry; no "[from" mark; every broadened entry (now 26) begins with the old one; both files are valid JSON.
- Back-references looked up in parts 006, 011, 013, 028, 040, 054, 055, 061, 067, 068, 069, 071, 074, 075, 079, 081, 082, 083, 084, 085.

## Not done
- No dictionary, translation or other edition was opened; meanings rest on the editor's notes, the published parts and general knowledge.
- The validator and the build were not run. No audio was made.

## Decided (the places flagged)
- **holmuðr** (10): “Hollow-Mouth” stands. The editor writes „hohlmund“ on p. 344, takes it as a sign of a cleft palate (palatum fissum) and compares Icelandic holgómr. The glossary's link with holmr “islet” had no support and is gone; note and glossary now agree.
- **fóstra** (1): “foster-son” kept, marked as not certain. The editor does not explain the word; he says only that Einarr's father was married to Guðmundr's sister.
- **erfiðri** (8): comparative, nominative singular masculine, with ek. því skemr …, sem … erfiðri: “the less …, the more …”. Right in the draft.
- **segz** (54): imperative, with þú before it. This edition writes the plain form segiz (part 055), so segz is not a present; “seems to be” and “perhaps present” taken out.
- **Áskell** (54): by the editor a son of Þorkell Áskelsson, so brother of the Eyvindr of part 083 and grandson of the older Áskell goði. The note was right; it now says that Þorketill is the full form of Þorkell, since the text has Þorketilssyni.
- **austr um búðina** (49): “round to the east of it” kept, as norðr um húsin in part 011. The other possibility, through the booth to its east end, is in the note.
- **ef hann sæi** (50): past subjunctive in a reported question, “whether he could see”; right.
- **treystaz ǫðru en gera** (11): “dare to do anything but”; right. ǫðru is the dative that treystaz takes.
- **The last sentence of the note on “En ef þeir vitu”** (55): cut. It told the reader that Mǫrðr had left out the question and that the plan hung on it, which the saga has not yet said.

## Changed
| unit | field | pass | severity | what |
|---|---|---|---|---|
| glossary | holmuðr | 1 | major | “perhaps connected with holmr ‘islet’”: wrong, and against the note; now hol- + muðr |
| 55 | n | 1 | medium | the sentence that gave the story away cut |
| 24 | i | 1 | medium | hljóp til twice in the Norse, rendered in two ways: “attacked” both times |
| 32, 40 | i | 1 | medium | “a charge … that he”: “in that he”, the wording of part 040 for the same um þat, er |
| 9 | l, i | 1 | medium | þó at is “even if”; `l` “though that (one) that should need” was not readable: “though of-that (it) should need”, as in part 083 |
| 55 | i | 1 | medium | “it may well do them harm” made má vera too strong: “they may come to harm by it” |
| 54 | n | 1 | medium | segz an imperative; which Reykjardalr is meant; Þorketill = Þorkell |
| about | – | 1 | medium | “They were here once before”: it was Ásgrímr with Njáll's sons, not Gizurr |
| glossary | einar | 1 | medium | “a man of Guðmundr's household” is not in the text: his foster-son |
| glossary | segz | 1 | medium | “perhaps present used as a command” taken out |
| about | – | 2 | small | “his goði decided to which assembly” could be read as a free choice by the goði |
| 1 | n | 1 | small | fóstri: that the saga does not say which, and that ours is a choice |
| 10 | n | 1 | small | the editor's “hohlmund” and holgómr |
| 13 | i | 1 | small | heyrðu is a fact, not “could hear” |
| 14 | n | 1 | small | Guðmundr used the adverb, not the adjective |
| 15 | i | 1 | small | munu is “will”, not “must” |
| 29, 37, 44 | l | 1 | small | “in the-summer”: í sumar has no article |
| 36 | n | 1 | small | why vígsǫk becomes sǫk is a guess: “perhaps” |
| 40 | i | 2 | small | word order (“burned in their house Njáll …”) |
| 40 | n | 1 | small | reference to kveykva in part 074 |
| 49 | l, n | 1 | small | um “round”; the second possibility |
| 54 | i | 1 | small | Nú was missing |
| 56 | n | 1 | small | sésk is not this edition's spelling: sjáz |
| 57 | l | 1 | small | “(it)” supplied |
| 61 | i | 2 | small | an opening quotation mark inside a speech still running from 60 |
| 62 | i | 2 | small | “took over the authority over”: rebuilt |
| 64 | i | 1 | small | nú was missing |
| glossary | kveykði | 1 | small | headword kveykva, the infinitive this edition prints |
| glossary | øruggrar, austfirðingadóm, norðlendingadóm | 1 | small | made to agree with the entries and names already in use |
| glossary | mein, hljóp, þorsteinn | 1 | small | known forms, newly widened: nominative; hlaupa til “attack”; Skapti's son |

## Refused
- 24: the third wound (heilundarsár) is not supplied, though the editor thinks the two manuscripts that have it are right: the page does not have it, and the note says so.
- 25 against 34: “a guilty man, a full outlaw” and “a full outlaw” stay different, because the Norse differs (mann sekjan, skógarmann / sekjan skógarmann).
- 8, `l`: “the-courts” for dóma without an article stays, as in parts 066, 068, 069, 084 and 085; so does “before the-knee” (14, part 079).
- 46: the editor's word that Leiðólfr is known only from this saga is kept; no place where the published parts name him earlier was found.
- 54: the editor's surprise that Áskell is not named beside Eyvindr in the earlier chapter is left out; it helps no reader here.
- 55: the editor points forward to what Mǫrðr will forget; left out, as it would give the story away.

## Audio
The part's words with f after another sound were gone through and the compounds run through norse_g2p.py: austfirðingadóm and Austfirðingar come out right by rule; óferjanda, sekðarfé and Sigfússsonu are already in the LEXICON. Nothing was added.

## The source text
No problem found on reading the page images at reading speed. The missing opening mark at 347.3 and the stop outside the mark at 346.9 are as the log says.
