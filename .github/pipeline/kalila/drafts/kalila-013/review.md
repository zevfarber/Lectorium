# Review — kalila-013 (61.1–65.15)

The two passes below were made in scratch; what a third helper did at publishing stands at the end. Drafted by one helper; both passes made by a second helper, the same one for both, on 24 Dec, one straight after the other. Units are numbered from 0, 70 units. The draft before review is kept in draft/.

## Checked
- The reviewer translated the whole part (a plain running version, rv13/own.txt) before opening the draft's English for the units. It was made from the draft's vocalised Arabic, so the draft's vowels were before the reviewer; the drafter's NOTES had been seen too.
- Pages 61–65 (at whole-page size) looked at once beside the Arabic: no other difference noticed. Enlarged: 61.10.
- 61.10 امرت: a bare alif, no madda and no sign. The print also leaves out the madda in اخر (62.7), لافاتٍ (63.7) and اخرون (64.1), so āmartu, “I took counsel with”, is open to us and fits what follows (he gives his soul a choice). Kept; the note says that amartu is spelled the same.
- By script: every vowel sign of the established text is in t; hooks.py fix PASS. tr against t by script (trchk.py; what was left after filtering were its usual false alarms) and by eye.
- Pass 1: tr, l, i and n of every unit read, with t; every new gloss entry of the draft read once; the published entries of forms already known read once, cut at about 150 characters (some in full), against their use here.
- Gloss: 263 entries, 18 broadened; 16 dropped because main (with 011 and 012 of the scratch copy) has them. The draft's broadenings were made again on the present entries.
- Pass 2: t, l and i of all units read again after pass 1; four small changes. Notes were not read again.
- Build done and validator PASS in a scratch copy of main at 9ca10387d5 (001–007 published, 008–010 not; 011, 012 and 013 built one after another) before this record was written.

## Not checked
- The images were not read blind and not letter by letter.
- No dictionary or old translation was opened; senses, Qurʾān references and general remarks in the notes rest on the helpers' knowledge.
- The gloss and the notes were read once. 008–010 were not in the glossary used.

## Doubts weighed, kept
- 3 inna; 7 ʿilma or ʿilmu; 8 سددت; 12 the accusatives; 20–21 the two illā; 25 loose; 36 baʿḍuhu baʿḍan; 45 “them” without antecedent; 61 the vowels of shawlam.

## Pass 1 (t unchanged)
| unit / form | field | severity | was | now | why |
|---|---|---|---|---|---|
| about | about | low | When he began to envy men who were richer than he, he argued with his soul, | When his soul began to long for the company and the rank of richer men, he argued with it, | he says that he envied none of them (24) |
| 5 | i | low | gave me over to a teacher. | gave me over to the teacher. | al-muʾaddib |
| 18 | i | low | yet every kind of grass is sure to grow there too, along with the ripening corn. | yet various kinds of grass are sure to grow there too, along with the ripe crop. | “every” is not in the Arabic; zarʿ is “crop” in 17 |
| 37 | i | low | the joints all fall apart. | the joints fall apart. | “all” is added |
| 37 | n | low | The nail is life, which holds the humours together. | The nail seems to stand for life, which holds the humours together. | an inference given as fact |
| 50 | n | low | “O man”, is how a wife speaks to her husband in such tales. A thing to be said is quoted inside his own speech. | “O man”, is here the wife to her husband. What she is to say is quoted inside his own speech. | a general claim not checked |
| 57 | n | low |  all through this book; here it calls for a lie. |  all through this book. | a comment on the scene |
| بِتِلْكَ | gloss (new) | low | that, those (dem. pron., f.); 'by those' | that, those (dem. pron., f.); 'by that' | one charm |
| أُمِّ | gloss (known) | low | sense used here missing | added: umm al-raʾs, 'the crown of the head' | old entry kept whole |
| أَىَّ | gloss (known) | low | sense used here missing | added: in a question, 'which?' | old entry kept whole |
| عَلَا | gloss (known) | low | sense used here missing | added: of a person, with a place as object, 'he climbed upon' | old entry kept whole |
| أَرْضِ | gloss (known) | low | sense used here missing | added: of a house, 'the floor of' | old entry kept whole |
| يَعُودُ | gloss (known) | low | sense used here missing | added: with bi- alone, 'he brings, he yields' | old entry kept whole |

## Pass 2 (t unchanged)
| unit / form | field | severity | was | now | why |
|---|---|---|---|---|---|
| 20 | l | low | except that I longed that | except that I hoped that | aṭmaʿu, as the gloss has it |
| 20 | i | low | but only wished to ease his sickness a little, | but only hoped that some of his sickness might be lightened, | aṭmaʿu; closer |
| 51 | i | low | go on pressing me with your question.” | press me with your question.” | “go on” is added |
| 64 | i | low | “Tonight we have got all the wealth we want.” | “Tonight we have got the wealth we want.” | “all” is added |

## At publishing (a third helper, 24 Dec)
- The whole English (i), with t, l and n, read once more against the Arabic; tr not read again. No change. Eleven lines of pages 61–65 enlarged on the page image, among them those with ابتدأت, سددت, امرت, اىّ هذه الخلال, لآخرة, نظراى, لافاتٍ, وطيهم, الرقية and شولم: as settled; امرت has no madda. Whole pages not looked at again.
- Gloss: 2 entries that main has had since were dropped (جَمْعِ in the same words; for بِتِلْكَ, “by that” was added to main's entry); يَعُودُ had been reworded on main, and our sense was added to it as it now stands. One new entry changed, low: الْخِلَالِ “the qualities” → “the qualities, here the things”. Now 261 new entries, 19 broadened. The new entries read once more.
- norm.py run (it changed nothing), hooks.py fix PASS, need 0 forms, build done, validator PASS, on main with 001–012.
