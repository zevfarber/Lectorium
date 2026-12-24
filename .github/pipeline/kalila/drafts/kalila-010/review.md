# Review — kalila-010 (45.5–49.15)

The two passes below were made in scratch; what a third helper did at publishing stands at the end. Drafted by one helper; both passes made by a second helper, the same one for both, on 24 Dec, one straight after the other. Units are numbered from 0, 64 units. The draft before review is kept in draft/.

## Checked
- The reviewer translated the whole part (a plain running version, rv10/own.txt) before opening the draft's English for the units. It was made from the draft's vocalised Arabic, so the draft's vowels were before the reviewer; the drafter's NOTES had been seen too.
- Pages 45–49 looked at once on whole-page images beside the settled text: no difference noticed. Lines enlarged: 45.14, 46.7, 46.11, 47.4, 47.8 (one dot only, that of the ن: لنعسه, as settled), 48.4, 49.2, 49.5.
- By script: every vowel sign printed on the page is in t; hooks.py fix PASS (letters of t against the settled text). tr against t by script (trchk.py; only its usual false alarms seen) and by eye.
- Pass 1: tr, l, i and n of every unit read, with t; every new gloss entry of the draft read once; the published entries of forms already known read once, cut at about 215–260 characters, against their use here.
- Gloss: 9 entries main has published since the draft were dropped, and 2 (أَخْطَأْتَ, نَائِمٌ) put back because need lists them; the draft's broadenings were made again on main's present entries. Now 236 entries, 16 broadened.
- Pass 2: t, l and i of all units read again after pass 1; three small changes, listed below.
- Build done and validator PASS, no warnings, in a scratch copy of main at 67b41f2219 (glossary with 001–004, without 005–007; 008, 009 and 010 built one after another) before this record was written.

## Not checked
- The images were not read blind and not letter by letter.
- No dictionary or old translation was opened; senses, dates, Qurʾān references and general remarks in the notes rest on the helpers' knowledge.
- The gloss and the notes were read once.

## Doubts weighed, kept
- 8 munshaṭ; 12 where the likeness ends; 15 al-ajʿāl; 16 wa-anna or wa-inna; 52 yuʿarraḍu bi-; 54–56 hard syntax (all said in the notes).

## Pass 1 (t unchanged)
| unit / form | field | severity | was | now | why |
|---|---|---|---|---|---|
| about | about | low | and the man who lay awake and watched a thief rob him. | and the man who knew that a thief was in his house, kept quiet, and fell asleep while he was robbed. | the man fell asleep before the theft was done (48) |
| 21 | i | low | when he saw a place with signs of buried treasure. | when he saw a place with traces of treasure. | “buried” is not in the Arabic |
| 21 | i | low | and came upon a store of gold and silver coin. | and came upon some gold and silver coin. | shayʾ min is “some” |
| 24 | i | low | No, I will hire | But I will hire | lākin is “but” |
| 26 | n | low |  The man thinks of everything but the porters. |  | a comment on the scene, not on the words |
| 34 | i | low | who wished to learn correct and elegant speech, | who wished to learn what is correct and elegant in the way people speak, | min kalām al-nās was left out |
| 37 | i | low | but never came to grasp what it meant. | but did not come to grasp what it meant. | “never” is stronger than lā |
| 43 | i | low | from which he never turns aside. | from which he does not turn aside. | “never” is stronger than lā |
| 48 | i | low | finished what he had come to do, | finished what he wanted, | mimmā arāda |
| 48 | n | low | marks both endings so that no one mistakes them. | marks both endings, which shows which is which. | a purpose given as fact |
| 49 | i | low | and got clean away with them. | and got away with them. | “clean” is added |
| الْعِلَلِ | gloss (known) | low | sense used here missing | added: also 'the pretexts, the occasions' | old entry kept whole |

## Pass 2 (t unchanged)
| unit / form | field | severity | was | now | why |
|---|---|---|---|---|---|
| 9 | i | low | got hold of something written down. | got hold of something written and inscribed. | marqūm was left out |
| 47 | i | low | So he left him alone. The thief | Then he held back from him. The thief | amsaka ʿanhu; closer |
| 49 | i | low | had taken his goods and | had taken the goods and | al-matāʿ |

## At publishing (a third helper, 24 Dec)
- The whole English (i), with t, l and n, read once more against the Arabic; tr not read again. One change, low: `about`, “Knowledge is a tree, he says, and action is its fruit.” → “Knowledge, as the saying goes, is like a tree, and action like its fruit.” (the text has “it is said” and a comparison). Nine lines enlarged on the page image (45.14, 46.7, 46.8, 47.3, 47.8, 48.4, 49.2, 49.4, 49.5): as settled. Whole pages not looked at again.
- Gloss: 11 entries that main has had since were dropped; no broadened entry had changed on main. Now 225 new entries, 16 broadened. The new entries read once more; one changed, low: أَخْطَأْتَ “you have missed” → “you have made a mistake”, the sense here.
- norm.py run (it changed nothing), hooks.py fix PASS, need 0 forms, build done, validator PASS, on main with 001–009.
