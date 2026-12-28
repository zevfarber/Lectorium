# njals-saga-099 — review of units.json, 2026-12-28

One reviewer, an AI helper (not a human scholar), not the drafter. No human has checked this part. The glossary was not reviewed here.

## What was done
- Pass 1: all 40 units (`l`, `i`, note) and the about, against the packet. The editor's notes on pp. 396–398 were read in the scan's text layer (ocr.txt) and in the packet's digest, not on the page images. Parts named in the notes were looked up in those parts' units.
- Pass 2: the idiomatic English alone.
- By script, after the changes: valid JSON; the joined `t` equals the packet's 16 paragraphs; no `t` changed; t, l, i and n filled on all 40 units; quotation marks balanced across units in t, l and i. No cut moved.
- All words with f were run through `norse_g2p.py` (below).

## Not done
- No dictionary, translation or other edition was opened. Grammar beyond the editor's notes rests on general knowledge.
- The validator and the build were not run. No audio was made. gloss.json was only looked at, not edited.

## Decided (units counted from 1)
- **hǫfu vit þá drepit fimtán menn** (17): “we two” is Kári and Þorgeirr. The five killed together (part 095): the man behind Þorgeirr, Þorkell, Sigurðr Lambason, Mǫrðr, Leiðólfr. Part 098, without Þorgeirr: Móðólfr, the unnamed man, Lambi, Þorsteinn and Gunnarr of Skál, then Glúmr, Vébrandr and Ásbrandr (both his legs cut off; his death is not stated). 5 + 8 = 13; Gunnarr and Kolr make 15. So þá is “then, when those two are dead”. With Bjǫrn as the second of the two, “the five” would fit the first fight of part 098, but fifteen would not come out, and he is speaking to Þorgeirr.
- **alsáttum sáttan** (27): dative plural, more likely of a noun alsátt (compare heilum sáttum) than of the adjective alsáttr, which the saga has in part 044. The note keeps the doubt; the editor gives only the sense.
- **við þá** (27): no antecedent in the text. Those with claims for the killings; “the other side” in `i`, “them” in `l`.
- **vera vinr minn mikill** (4): a request to speak well of him; “a great friend to me” kept, the editor's sense in the note.
- **hjón Bjarnar** (26): his household, not “man and wife”.
- **sitja svá at þeim** (32): “lie in wait”, after the editor; the force of svá stays open in the note.
- **spurði þá tíðenda** (8): þá “them”, the person asked, in step with þeim in the next clause; “then” is possible and noted.
- **eigi** (12): present subjunctive of eiga after nema; right as drafted.
- **veitta** (5): participle, accusative singular feminine, with fylgð; not a past tense.
- **tók við búi í Mǫrk** (25): Þorgeirr takes over the farm that was Bjǫrn's, the other half of the exchange asked for in 21.
- **Required notes:** 7 (bœinu) and 31 (Asgrímr) open with the misprint.
- **The editor's doubts** (which Sandr, which Ásólfsskáli) are hedged and given as his.

## Changed
| unit | field | severity | what was wrong | what was done |
|---|---|---|---|---|
| about | about | medium | the search told as still going on after Flosi had heard of it; by the end of part 098 the searchers had gone home | order put right; the chapter steps back |
| 1 | i | small | “they cut the grass for them, so that they”: three unclear pronouns | “for the horses” |
| 2 | i | small | “guessed so closely” is not natural; part 095 has “close to guessing” | rebuilt |
| 4 | l | small | því in the dative not shown | “to-that which” |
| 5 | n | small | er called feminine; it does not inflect | explained by fylgð |
| 8 | i | small | “The wife” | “Bjǫrn's wife” |
| 9 | i | small | “have rather grown” is not natural | “If anything, the troubles have grown” |
| 10 | n | medium | fá called accusative plural; svara takes the dative (parts 022 and 098, which the note cites) | neuter dative |
| 13 | l | small | “all that as” | “all that which” |
| 13 | i | medium | “and … besides” for en … þó; the rest clumsy | “though he is wounded himself”; rebuilt |
| 16 | i | small | “what there then was still undone of what” | rebuilt |
| 17 | l | medium | fœri made the subject, against the note | “if (it) gives a-chance at (it)” |
| 17 | i | small | opening not natural in English; “we two” unclear after the talk of Bjǫrn | “I mean to kill …”; “you and I” |
| 17 | n | small | á not explained; Bjǫrn not excluded | added |
| 19 | l, n | small | “to-grant him to-be-going” cannot be read | “to-grant him would”; note to match |
| 20 | i | small | two “who” clauses piled up; the killings are known ones | rebuilt |
| 25 | l | small | article where there is none | brackets |
| 25 | n | small | whose farm was not said | added |
| 26 | i | medium | “everything they had to bring” can mean “were obliged to”; hans lost | “all his goods and livestock” |
| 27 | i | small | “them” has nothing to point to | “the other side” |
| 27 | n | small | missing antecedent not said; part 044 not named | added |
| 30 | i | small | “everything that had happened in” | “all that had happened in” |
| 32 | n | small | “sit around them” is sitja um | “sit at them” |
| 37 | n | medium | mundi called subjunctive; the edition mostly has myndi for that | “past of munu”, difference noted |
| 39 | i | small | three clauses with “and”; “friend of Kári” | rebuilt |
| 40 | n | small | two of the five places for the set phrase left out; case of eitt half explained | parts 066 and 074 added; “as its subject” |

## Pronunciation
Checked: búferli, húsfreyja, sjálfrátt, hǫfðingsskapar, ásólfsskála, hefnð, fylgð, fimtán, óunnit. All come out right. búferli, the only compound with f at the start of its second part between voiced sounds, was already in LEXICON; **nothing was added.**

## Findings refused
- **“there was no one like him”** (33) for engum manni líkr: “like no man” is in `l`, and the note points to Flosi's words in part 098.
- **“with open arms”** (35, 40), **“did not stop until”** (3, 29), **“received him very warmly”** (29), **“the same thing should happen to them both”** (40): house renderings.
- **“old woman”** (9) for kerling: kept; the note says that the tone is not certain.
- **“Every man's back is bare”** (12): built from the Norse; the proverb is not given in a ready-made English form.

## Not certain
- 8 (þá), 27 (alsáttum, þá), 32 (svá): see above.
- For the glossary: alsáttum is entered as the adjective alsáttr only; the note prefers a noun and leaves both open. The entry might say so too.

## Count (rows of the table)
Major 0, medium 6, small 20.
