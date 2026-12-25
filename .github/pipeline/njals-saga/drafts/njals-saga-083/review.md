# njals-saga-083 — review, 2026-12-25

One reviewer (one helper, an AI), not the drafter.

## What was done
- Before opening the draft, the reviewer wrote a quick running translation from the packet (kept outside the repository).
- Pass 1: the page images of pp. 333–336 with the editor's notes (whole pages, no larger crops); all 47 units (`l`, `i`, note) and the about; the 53 new entries, the 33 broadened ones and the known ones (286 in all; the longest known entries read only in part).
- Pass 2: the idiomatic English alone, in sequence.
- By script: the units together equal the packet's text; `t` is unchanged; both JSON files parse; every novel form and every form of the text has an entry; no "[from" mark; every broadened entry (now 37) begins with the old one.
- Back-references looked up in the published parts: 001, 011, 013, 014, 029, 031, 036, 037, 041, 049, 056, 060, 061, 063, 066, 067, 068, 071, 078, 080, 081, 082. All hold; one was worded too loosely (44).
- Audio: every form with f after the first letter was run through norse_g2p.py. Vestfirðingafjórðungi, Austfirðinga and Miðfjarðar-Skeggja have [f]; ofrhugi and ofstopa have [f] by rule, before a consonant. Nothing had to be added to the LEXICON.

## Not done
- No dictionary, translation or other edition was opened; meanings rest on the editor's notes, the published parts and general knowledge.
- The changed places were not read again as a whole. The validator and the build were not run. No audio was made.

## Decided
- **skerr lítt af manni** (37): unit and glossary agree, with the editor: probably without a subject, ‘little is cut away from (such) a man’, he lacks nothing; marked uncertain. Kept.
- **hrakningar** (34): “ill-treatments” in `l` (house rendering), “insults” in `i`, after the editor's ‘verhöhnungen’. The glossary had only ill-treatment; widened.
- **munið** (34): muna ‘remember’, 2nd person plural present, in unit and glossary; the published entry had only munu. The note now says so.
- **þeir tóku til þrjár merkr** (29): the accusative is the object of tóku, til an adverb, ‘for it’. The unit was right; the glossary made til govern the accusative; corrected.
- **þeir báðu þá** (28, 46): þá is ‘them’ both times: Kolr and Eyvindr (with the genitive liðveizlu), then the followers (with an infinitive). Not ‘then’.
- **enni øfri gjánni** (47): dative singular feminine after af; øfri is the same in the weak cases. “the upper rift” in `l`, “the upper edge of the rift” in `i`, after the editor, and the note says what the words alone say.
- **ofstopa** (13): dative singular after með; the offered Grettis saga entry was a genitive. Sense “arrogance, overbearing behaviour”, as for ofstopamaðr in part 080.
- **Þorkels Geitissonar** (15): genitive after ván, with frænda þíns; unit and glossary agree.
- **beiddi Ljósvetninga** (31): accusative plural of the people asked, liðveizlu genitive; unit and glossary agree.

## Changed
| unit | field | pass | severity | what |
|---|---|---|---|---|
| 16 | i | 1 | medium | “We must not count on him” could mean he is unreliable, against the next sentence; telja is ‘reckon in’: “We will not count him in” |
| 34 | i | 1 | medium | allmjǫk was lost and the sentence was hard to follow; rebuilt |
| glossary | á | 1 | medium | took á with annars staðar; it belongs to leita (á at leita), as the note says |
| glossary | tóku | 1 | medium | see above |
| 17 | n | 1 | minor | skotspónn, spónn → skotspánn, spánn, as in the glossary and the published entry for spánn |
| 33 | n | 1 | minor | the editor's ‘habsüchtig’ is ‘grasping’, not only for money |
| 44 | n | 1 | minor | Gizurr called Gunnarr's enemies there, not “his men” |
| 34, 36 | n | 1 | minor | munið not munu; þó at ‘even if’ with þyrfti |
| glossary | ofstopa, skyn, hlaðbúðar, sjáz | 1 | minor | vague second part; wrong second case; made to agree with the editor and the note; sjá um given a sense it does not have |
| glossary | hrakningar, stað, gengit, liggr (new), farit | 1 | minor | known forms widened for this text |
| 18 | i | 1 | minor | ofrhugi as in part 082 |
| 28 | i | 1 | minor | “Áskell the goði”, as Geirr the goði |
| 3, 10, 24, 36, 37 | i | 2 | minor | stiff or unclear English |

## Refused
- 3: “the third greatest” beside Þórhallr, who has the same rank in parts 061 and 081: that is the saga's own statement.
- 32: “You are a bad lot” for Illa er yðr farit: free, but the force is right and `l` and the note show the words.
- 22: “the West Quarter”, not “the quarter of the Vestfirðir”: matches “the East Quarter” (013) and “the South Quarter”.
- The about says that Bjarni and Þorkell “matter here”: it tells nothing of what they do.

## The source text
No problem found on reading the page images at reading speed. The semicolon after Skeggja (2), the two forms ér and þér, and tórsóttir in the editor's note are in the print as the notes say.
