# njals-saga-085 — review, 2026-12-25

One reviewer (one helper, an AI), not the drafter.

## What was done
- Pass 1: the page images of pp. 339–343 with the editor's notes (whole pages; one larger crop, 340.7–10); all 64 units (`l`, `i`, note) and the about; the 47 new entries, the 34 broadened ones and the known entries of the part's words.
- Pass 2: the idiomatic English and the about by themselves.
- By script, after the changes: the units together equal the packet's text (spaces apart); `t` is unchanged; no empty field; every novel form and every form of the text has an entry; no "[from" mark; every broadened entry (now 40) begins with the old one; both files are valid JSON.
- Back-references looked up in parts 008, 015, 031, 032, 035, 041, 042, 054, 055, 065, 066, 067, 068, 075, 078, 081, 082, 083, 084. One was wrong (13), one description was inexact (39); the rest hold.

## Not done
- No dictionary, translation or other edition was opened; meanings rest on the editor's notes, the published parts and general knowledge.
- Five of the changed units were read again in full; the others only as changes. The validator and the build were not run. No audio was made.

## Decided (the places flagged)
- **eigi at liði ok veita** (26): the ‘not’ is taken to go on into the second half, as in the draft; the note marks it as our reading and gives the other. The double negative in `i` is gone.
- **er þér heldr varkunn til** (42): the draft took heldr as ‘rather’ and supplied a second er. It is the verb halda with varkunn as subject, as in part 008 (en þó heldr þik várkunn til) and as the editor's “wozu ein triftiger grund dich bewegt” requires. Nothing is missing from the text.
- **Þágu vér** (43): for þágum; note and glossary now say so. vér stays open between Snorri alone and all.
- **vígis / vígit** (55, 57): both from vígi, not víg; í Almannagjá is accusative, so ‘into’.
- **mér þykki þér mega** (58): either 2nd person plural þykkið without its -ð, or 3rd singular subjunctive; the note gives both, the glossary the first, newly added (the subjunctive was there).
- **nǫkkvi** (58): kept, ‘about so many’, after the editor.
- **øruggastir** (53): “staunch”, as in part 083; headword øruggr, as this edition spells it there.
- **Fár bregðr enu betra …** (35): kept; built from the grammar and explained after the editor.
- **sóttir** (34): 2nd person singular past, ‘attacked’: right.
- **láta slá** (54): with liðinu understood, ‘fall back’, after the editor: right in the unit, wrong in the glossary, corrected.
- **vit → við** (9): vit is plain on the crop; the note opens with the misprint sentence.

## Changed
| unit | field | pass | severity | what |
|---|---|---|---|---|
| 42 | l, i, n | 1 | serious | heldr is the verb ‘hold’, not ‘rather’; the remark about a missing er taken out |
| 35 | l, n | 1 | medium | dræpa is reported speech, ‘that I did not kill’, not ‘would have killed’; nauðr á: ‘I am forced to it’ |
| 53 | l, i, n | 1 | medium | “fearless-est” and “steady”: “staunchest”, “staunch”, as in part 083 |
| 55 | l, i | 1 | medium | vígis has no article, and í with the accusative is ‘into’ |
| 13 | n | 1 | medium | back-reference: liðsbón is in part 083, not 068 |
| 26 | i | 2 | medium | “never want to be no help”: rebuilt |
| 36 | i | 2 | small | “more or less” was not in the text; simpler |
| 59 | i, n | 2 | small | “do that at my word” was obscure: “do as I ask”, as in part 032 |
| 32 | i | 2 | small | “thought of a somewhat mixed nature” was not clear English |
| 14 | i | 2 | small | “that much for them” added a shade |
| 39 | n | 1 | small | what Snorri did in part 066 told exactly |
| 58 | n | 1 | small | the two ways to take þykki made clear; the editor's note given whole |
| 43 | l, n | 1 | small | a doubled “that”; Þágu for þágum |
| 48 | l, n | 1 | small | sá (kostr) einn til; the remark on lát |
| 28 | n | 1 | small | the place named in part 066 mentioned beside the editor's Norway |
| 9 | n | 1 | small | the editor says “mit recht”: “rightly” |
| 1, 2, 21 | l | 1 | small | “the-story”; “of-whom”; an article that is not there |
| 3 | n | 1 | small | vitið set apart from the indicative vituð |
| glossary | dræpa | 1 | medium | “would have killed” is not the use here |
| glossary | slá | 1 | medium | “let (the fight) be swept” is not in the words |
| glossary | øruggastir | 1 | small | headword and sense made to agree with part 083 |
| glossary | eins, ráðið, skiptið | 1 | small | því at eins … nema is ‘not … unless’; an imperative; “yourselves” |
| glossary | flytti, vendræði, blandinn | 1 | small | wording |
| glossary | heldr | 1 | medium | known form, newly widened: halda e-m til |
| glossary | vitið, ætlan, skapta, þágu, þykki | 1 | small | known forms, newly widened: the form or sense used here was missing |

## Refused
- 6: the editor writes Óláfr feilan; the note keeps Óleifr Feilan, the edition's own form in the text and ours.
- 28: whether Eyrar in part 066 is the Icelandic landing place or one in Norway is not settled here; the published note of that part takes it as Icelandic, and the editor's remark on this page speaks against that. For whoever next goes over part 066.
- 37: the editor points to a later chapter; left out, as it would give the story away.
- 42: “in-laws like the ones you had” is flat, but it is what slíka sem þú áttir says.

## Audio
Forms with f inside the word were run through norse_g2p.py. The part has no compound whose second half begins with f that comes out with [v]; nothing was added to the LEXICON.

## The source text
No problem found on reading the page images at reading speed. The second er in 1, the colon after stórmálum (34), higat beside hingat (41, 22), vendræði (23) and Fannz (49) are in the print.
