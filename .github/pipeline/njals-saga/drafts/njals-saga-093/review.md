# njals-saga-093 — review of units.json, 2026-12-27

One reviewer, an AI helper, not the drafter. No human has checked this part. The glossary was checked by another helper (review-gloss.md).

## What was done
- Pass 1: all 112 units (`l`, `i`, note) and the about, against the packet and the editor's notes on pp. 368–374 as page images. The references to parts 008, 011, 023, 024, 031, 034, 038, 045, 053, 054, 055, 057, 059, 060, 061, 066, 067, 074, 077–087, 089, 091 and 092 were looked up in those parts.
- The glossary reviewer's settled points (vágfǫllin, snúm, búðardurunum, á sjáz, atgǫngu, allmikil, mjǫk svá, hann Skapti, harðara) were checked and agreed with; the notes now say the same.
- Pass 2: the idiomatic English alone, from start to finish.
- By script, after the changes: valid JSON; the units together equal the packet's text; no `t` changed; no empty t, l, i or n. 112 units, no cut moved.

## Not done
- No dictionary, translation or other edition was opened. Grammar beyond the editor's notes and the published parts rests on general knowledge.
- The validator and the build were not run. No audio was made. gloss.json was read, not edited.

## Decided (units counted from 1)
- **hvat þeir skyldu at gera** (3): at is an adverb, as in parts 025 and 088 (gera at).
- **á sjáz** (68): `l` “at each-other look”; `i` “face each other”; “fight” stays in the note as the editor's reading.
- **vígi** (50, 63): “a place easy to defend”, as in part 085.
- **Skapti** (100): the saga leaves his return unexplained, and the note now says only that.
- **fótr** (6, 20, 40): foot or leg by the sense; the wound is made in “his own foot”, though the swelling is above the ankle.

## Changed
| unit | field | pass | severity | what was wrong | what was done |
|---|---|---|---|---|---|
| about | – | 1 | medium | “the language is that of the saga's fights … a blow” told beforehand what happens | the grammar kept, the fight left out |
| 2 | n | 1 | small | part 085 names Almannagjá, not the spot by Hlaðbúð | says what 085 does say |
| 4 | l | 1 | small | dative ǫllu vígsmálinu not shown; part 089 has “laid-waste with-the-case” | “with-all” |
| 6 | n | 1 | medium | part 081 says fyrir ofan ǫkkla, above the ankle, not at it | corrected |
| 8 | n | 1 | small | singular verb with a plural second subject unexplained (the glossary explains it) | added |
| 8 | i | 2 | small | “with the pus” limps | recast |
| 13 | n | 1 | small | a comment that teaches nothing | removed |
| 16 | n | 1 | medium | missed that the form is contracted; disagreed with the glossary | “contracted from snúum” |
| 17 | l | 1 | small | an article that heróp does not have | “a-war-shout” |
| 18 | l | 1 | small | hvárirtveggju is the nominative subject, not “on both sides”; “fast” misleads | corrected |
| 18 | n | 1 | small | “nearly every sentence” is untrue | reworded |
| 24 | i | 2 | small | “he” follows a sentence about Árni | Kári named |
| 33 | i | 2 | small | “ended with their attacking” clumsy | recast |
| 38 | n | 1 | small | verb not named | kippa |
| 47 | i | 2 | medium | “hit in the arm by a throw or a shot” put the note into the story | recast from the Norse; the note keeps the two senses of skjóta |
| 50 | n | 1 | small | reference missing | added |
| 53 | i | 2 | small | “turning very ugly” is modern colour; hér lost | rebuilt from slær í allmikil óefni |
| 57 | n | 1 | small | the drafter's reading, and he has just given one (skalt þú bíða) | removed |
| 63 | l | 1 | small | an article that vígis does not have (part 085: “a-defence-place”) | corrected |
| 63 | i | 1 | small | “the safe ground”: vígi is a place to defend, so rendered in part 085 | as there |
| 68 | i | 1 | medium | “see to each other” suggests taking care; it does not say what the note says | “face each other”, as in the glossary |
| 69 | l | 1 | small | an article that bardaga does not have | removed |
| 69 | i | 2 | small | “battle with” can be read as “against” | “on the side of” |
| 74 | n | 1 | small | in 087 he speaks of Þórhallr, not to him | corrected |
| 75 | l | 1 | small | “from” is not in fyrir neðan here | removed |
| 77 | i | 1 | small | “could think of”: fá … tekit is “manage to take” | “could manage” |
| 77 | n | 1 | medium | “Remember it” points ahead to part 094 | removed |
| 78 | n | 1 | small | whose enemies was unclear | reworded |
| 82 | l | 1 | small | er is not “when” here | “that” |
| 82 | i | 1 | small | en nú is “but now”, not “for now”; margir lost | corrected |
| 85 | n | 1 | small | a comment that teaches nothing | removed |
| 86 | l | 1 | small | leita is “seek” | corrected |
| 93 | n | 1 | medium | a claim about the law that neither the text, the editor nor a published part gives | removed |
| 96 | n | 1 | small | wordy | cut |
| 100 | n | 1 | medium | “perhaps two stories have been joined” is the drafter's own guess; the editor says nothing of it | removed |
| 107 | n | 1 | small | in 086 Guðmundr says it of himself, too; “a reproach” misleads | corrected |
| 108 | n | 1 | medium | stated as a fact: only Eyjólfr has declared the judgment void | removed |
| 110 | i | 1 | small | því at “because” lost | “for” |
| 112 | n | 1 | medium | gives away the answer that comes in part 094 | removed |

Count, by row: major 0, medium 10, small 29.

## Refused
- 1, 4, 10, 58, presents turned to past in `i`: the convention.
- 7, `i` “cut it out”: skar has no object, but English needs one; the note says so.
- 34, Reykjadalr “north-east”: so in part 081.
- 45, `i` “a great shout”: the Norse has only óp; the scorn is the editor's and stands in the note.
- 54, the note on what the reproach would be: it is marked as our reading.
- 91, that Ljótr waited: marked “it seems”.
- about, the recall of Snorri, Guðmundr and the ring: all told in earlier parts, and nothing is said of what comes of them.

## Not certain
- Which spear Kári takes up in 42; what þat is in 96 (the payment or the chance of it). The notes say so.

## Compounds with a second element in f-
By script, every word with an f after its first letter was listed with its reading. Added to LEXICON: **blóðfossinn**, **vágfǫllin** (both were read with [v]). Already there: sigfússynir. Read rightly without an entry, because a voiceless sound stands before the f: austfirðingar, austfirðingarnir, øxfirðingar, vatnsfirðingabúð, vatnsfirðingabúðar. Not such compounds: blóðrefillinn, hafliðasonar, óefni, ákǫfust.

## The source text
No transcription error found on pp. 368–374, read on the images at reading speed.
