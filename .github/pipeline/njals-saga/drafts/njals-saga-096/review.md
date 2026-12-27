# njals-saga-096 — review of units.json, 2026-12-27

One reviewer, an AI helper (not a human scholar), not the drafter. No human has checked this part. The glossary is checked by another helper (review-gloss.md).

## What was done
- Pass 1: all 87 units (`l`, `i`, note) and the about, against the packet. The editor's notes on pp. 384–388 were read in the scan's text layer (not on the page images). References to earlier parts were looked up in those parts' units.
- Pass 2: the idiomatic English alone.
- By script, after the changes: valid JSON; the joined `t` equals the packet text in all 24 paragraphs; no `t` changed; t, l, i and n filled on all 87 units; quotation marks balanced across units in t, l and i. No cut moved.
- Compounds with f at a boundary were run through `norse_g2p.py` (below).

## Not done
- No dictionary, translation or other edition was opened. Grammar beyond the editor's notes rests on general knowledge.
- The validator and the build were not run. No audio was made. gloss.json was not edited.

## Decided (units counted from 1)
- **sagði þeim fyrir sættina** (36): segja fyrir, “laid down”. The words can also be divided as fyrir sættina, “before” or “as a condition for the settlement” (part 057 has skilja … fyrir sættina). The note gives both; the sense hardly changes.
- **eignir ykkr Helgu** (55): dual dative, “to you two, you and Helga”. Right as drafted.
- **ǫnnur** (26): accusative neuter plural with grið, the verb left out. Right; `i` now says “another”.
- **ætla ek mér þat einum** (23): “for myself alone”, as the editor. `i` rebuilt, because “see to that” did not say that he claims it.
- **stórvirki** (46): the house row, “mighty deed”. In part 075 Flosi himself set the word beside illvirki; the note now says so.
- **heimta at sér hverjum þeira** (38), **varðir einn við mik** (39): right as drafted (sér “separately”; einn belongs to þú).
- **þér verði at ǫðru** (80), **því at leita fáir … at engir** (82): right as drafted (því … at, “for this reason, that”); the English of 80 made plain.
- **mæla ykkr tál báðum** (78): “talk the two of you into a delusion”, on the editor's word for mæla; marked as uncertain.
- **heraðsekðir** (43): part 094 was read through, in the units and in the text layer of pp. 377–378. It names exile and full outlawry, never outlawry from the district. The claim stands. The penalty itself was spoken of in part 070, now referred to.
- **Hedged inferences:** Kaðall = Cathal kept (“presumably”); why Kári goes to Bjǫrn kept (“perhaps … the saga does not say so”), now resting on part 023; Mǫrk and Ketill's farm kept as not said; óskerðan kept (“presumably”), resting on what Hallr expected in part 095.

## Changed
| unit | field | severity | what was wrong | what was done |
|---|---|---|---|---|
| about | – | medium | Kári “alone came alive out of the burning”: women, children and servants were let out | “broke out of the burning house and got away” |
| about | – | small | “was married” sounds as if Helga were dead; “no payment was fixed”, but the text says no settlement; “stand outside every settlement” read as a statement about later | corrected; “have so far stood” |
| 9 | n | small | remark on a worn letter, of no use to the reader; padding | cut |
| 11 | l | small | pall and hásæti have no article; “into the-room in” | corrected (house row for hásæti) |
| 11 | i | small | “all his news” for margra tíðenda | “news of many things” |
| 11 | n | small | “will accept no settlement” told what is to come | “has refused” |
| 14, 69, 82, 86 | n | small | padding | cut |
| 17 | n | small | manndráp called plural; the form does not show it | corrected |
| 19 | n | small | guess about what Hallr expects | cut |
| 20 | i | small | “your part” unclear; the verb sættiz and “become” lost | rebuilt |
| 20 | n | small | interpretation given as fact | marked |
| 21 | i | small | too flat for a refusal still open | “should not like” |
| 23 | l, i | medium | mér … einum: the claim “for myself alone” was lost in “see to that” | rebuilt |
| 23 | n | small | “no payment was fixed” | “no settlement was made” |
| 24 | n | small | “the first hann”, but there is one; earlier use not given | corrected; part 081 referred to |
| 26 | i, n | small | ǫnnur “another” lost | restored |
| 32 | i | medium | “There are few men like Kári” is a stock English phrase and close to a ready-made sentence; the rest was clumsy | rebuilt from líkr and skapfarinn |
| 36 | l | small | order hid segja fyrir | house order |
| 36 | i | small | “allowed to live with him”; vera is “be, stay” (cf. 53) | “free to stay there with him” |
| 36 | n | small | second reading too brief | parts 038 and 057 added |
| 37 | i | small | “there at my home” | “at my home” |
| 40 | n | small | “terms he has against others” unclear, and anticipates 41 | replaced by a fact from part 094 |
| 41 | n | small | ground for the inference not given | part 095 referred to |
| 43 | i | medium | “would not waive” is a refusal; gaf is a plain past | “did not waive” |
| 43 | n | small | difference from part 094 left hanging | part 070 added; “the saga does not explain” |
| 46 | l | small | “valiant”, where rǫskr is “brisk” in parts 038, 061, 083 | “brisk” |
| 46 | i | medium | house row for stórvirki not followed; “gallant … gallantly” stilted; “you owe” added | rebuilt |
| 46 | n | small | “a word that does not accuse” was an opinion | replaced by the pair of words in part 075 |
| 48 | i, n | small | “from then on” says too much; padding | “after that”; cut |
| 52 | i | small | vildi is “wanted to” | corrected |
| 52 | n | medium | “has to be asked” for his reason: nobody asks | cut |
| 54 | n | small | “would break” | “could break” |
| 55 | i | small | construction hard to follow | “make it over to yourself and Helga …” |
| 55 | n | small | Helga not placed | part 074 added |
| 60 | n | small | Þórr is Thor in English here | corrected |
| 61 | n | small | reference made exact | “east of Markarfljót” |
| 62 | n | medium | the editor's remark on cowardice told the reader what to think of Bjǫrn before he had said a word | moved to 80, after the wife's warning |
| 63 | n | small | tie of a freedman's family stated without support | part 023 referred to |
| 65 | n | small | said hon or hennar comes “three times: first … then …”, not which is which | made clear |
| 66 | n | small | “This explains” is an inference | “may explain” |
| 67, 68 | i | small | “well provided for”, “sang his own praises”: idioms with more colour than the text | plain words |
| 73 | i | small | en is not “for”; enda lost | “I think besides” |
| 74 | i | small | “cannot” added | “do not” |
| 78 | i | medium | “talk the two of you into delusion and folly in this” was hard to read | rebuilt; who the two are is said |
| 78 | n | small | uncertainty not marked | marked |
| 80 | i | small | “hardihood”, “otherwise for you than” stilted | rebuilt |
| 84 | n | small | “the same mistake”, by whom not said | “Flosi's men made much the same mistake” |

## Pronunciation
Compounds in the part with f at a boundary: útanferð, útanferðir, lausafé, svínafells, sigfússsonum, sáttarfundarins, sáttarfundinum, skapfarinn, silfrmen, silfrrekna, markarfljóti, sjálfhœlinn, óhefnt.
- **Missing in LEXICON, need an entry:** sáttarfundarins and sáttarfundinum (the converter gives [v] for the f of fundr). Proposed: "sáttarfundarins": "ˈsaːtarfʊndarɪns", "sáttarfundinum": "ˈsaːtarfʊndɪnʊm".
- Already there: útanferð, útanferðir, lausafé, svínafells, sigfússsonum.
- Right without an entry ([f] before a consonant or after p): skapfarinn, silfrmen, silfrrekna, markarfljóti, sjálfhœlinn, óhefnt.
The script was not edited.

## Findings refused
- **“May the trolls have your boasting”** (78): the same words as in part 021; kept.
- **“with open arms”** (70), **“on the road”** (85), **“only a few people knew”** (83): house renderings.
- **“in-law” / “son-in-law”** for mágr (54, 45): both as in earlier parts.
- **“in the plot with me”** (54): í ráðum is plain enough so.
- **þykki** (21) for þykkir before mér: right.
- **sættiz** (31) as a past in reported speech: right.

## Not certain
- **segja … fyrir sættina** (36) and **mæla ykkr tál** (78): see above.
- **heraðsekðir** (43): not explained by the saga or, on p. 385, by the editor.
- **sér hverjum þeira** (38): taken as Flosi's companions.

## Count (rows of the table)
Major 0, medium 8, small 39.

After the review, by the run: unit 76, note: hversdagsmaðr is from hvers dags, not hverr + dagr. The two missing forms were added to norse_g2p.py.
