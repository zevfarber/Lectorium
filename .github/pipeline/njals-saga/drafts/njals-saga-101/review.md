# njals-saga-101 — review of units.json, 2026-12-28

One reviewer, an AI helper (not a human scholar), not the drafter. No human has checked this part. The glossary was only compared at the doubtful words, not reviewed.

## What was done
- Pass 1: all 78 units (`l`, `i`, note) and the about, against the packet. The editor's notes were read in the packet's digest and in the text layer of the scan (PDF pages 456–460). The parts named in the notes were looked up by script in those parts' units.
- Pass 2: the idiomatic English alone.
- By script, after the changes: see the end.

## Not done
- No dictionary, translation or other edition was opened. Grammar beyond the editor's notes rests on general knowledge. The page images were not looked at again.
- The validator and the build were not run. No audio was made. gloss.json was not edited.

## Decided (units counted from 1)
- **at at segja** (4): vera at + at with the infinitive, as in part 007. **Bar þat saman ok**: the editor's sense; right.
- **lauk svá at** (7): “in the end he wept”; right, no subject.
- **hallaði til** (8): the editor's “told it with bias”; mjǫk was missing in `i`.
- **hrósa … brenno** (10): the editor's order is followed. By its form brenno could also go with rǫ́kom (“avenged the burning”); the note now says so.
- **gerði hann þat at, sem hann átti** (17): at is an adverb, sem … átti “what he had a right to”; right.
- **stóð engi upp at heldr** (15), **sáz ekki fyrir** (22), **gerði á kost** (26), **Mælti hann þat til** (27), **týði ekki** (27), **lát ekki at skorta** (34): right, and as the editor has them.
- **herðimaðr mikill fyrir sér** (22): two things, “a hard man” and “one to reckon with” (as in part 008).
- **hét** (28, 36, 65, 73): “promised, vowed” with the dative or an infinitive; **hét** in 19 is “was named”; right.
- **messudjákn at vígslu** (43), **drap undir belti sér** (45), **maðr hafði látiz** (49, “one man”, the editor), **varp … ǫndunni** (61), **fyrir hann hafði borit** (63), **seldi honum grið** (64, past subjunctive): right.
- **skjóta útan báti** (61): “put out a boat”; what útan adds is left open.
- **mun yðr sýndr heimsbrestr** (68): future, since vera is left out and the clauses on both sides are future. “Must have been shown” would need hafa verit. The other possibility is in the note.
- **er þér trúið á ok yðr munu draga** (70): er is first governed by á, then subject; right.
- **lét þá þat ráðs taka** (74): taka þat ráðs “decide”, as in part 056, with lét.
- **Tók þá at reiða saman** (75): no subject, skipin accusative. Whose ships, and who sleeps, stays hedged.
- **fal sik konungi á hendi** (77): right.
- **Ásbjǫrn Selsbani** (4): the editor only names the saga for comparison. What happens in it was the draft's addition, and is cut.
- **Killing by night** (66): “in other sagas” was too wide. Egils saga has it in so many words (náttvíg eru morðvíg, in this library's egils-saga-036); only that is now said.
- **Given away:** the about gives nothing away. The note on 73 hinted at a death; cut.

## Changed
| unit | field | severity | what was wrong | what was done |
|---|---|---|---|---|
| 1 | n | small | “took them in”: part 100 says it of Kári | “took Kári in” |
| 4 | l, n | small | vera at not shown | “at (it) to say”; part 007 named |
| 4 | n | medium | the plot of another saga told as if it stood in the editor's note | only the comparison is kept |
| 6 | i | small | “bear himself” is about behaviour; þola is “endure” | “hold out” |
| 6 | n | small | “even in Ireland and Orkney” claims too much | reworded |
| 7 | n | small | smoke is not in Skarpheðinn's answer | “his eyes were smarting” |
| 8 | l | small | did not agree with the note on ljúga frá | “lied about (it)” |
| 8 | i | medium | mjǫk left out | “a strong slant” |
| 10 | l | medium | read as “we avenged the drivers of the burning”; the two statements could not be told apart | dashes, commas and a question mark; the lines stay |
| 10 | n | medium | the second possibility for brenno not mentioned; “has to follow” unclear; “probably Kári himself” too sure | added; reworded; “perhaps” |
| 11 | n | small | “must be scornful”; a derivation not from the editor; his “could be felt” missing | hedged; cut; added |
| 15 | n | small | mood of rœddi not named | past subjunctive |
| 16 | n | small | “can sting” unclear | reworded |
| 22 | l, i, n | small | mikill fyrir sér lost in “very tough”; the editor derives the first part from herði | two phrases; herði added |
| 24 | i | small | “took over” is not in tók til | “began” |
| 27 | l | small | “from in to go” cannot be read | “to go in (to it)” |
| 28, 36 | l | small | konungdómi “kingdom”, but “kingship” in `i` | “kingship” |
| 30 | i | medium | “what he had given for it”: nothing has been given; the editor, “promised” | “what he had promised to win him” |
| 31 | l | small | past infinitive as “should” | “to-have-to” |
| 31 | n | small | gave a reason for her pleasure that the saga does not give | only the fact |
| 33 | l, n | small | “hard-getting” misleading; “outside the saga” not quite the editor's words | “hard-fighting”; “otherwise quite unknown” |
| 34 | n | small | “promise her” to what? | “in marriage” |
| 36 | i | small | “held back” weak for skarz undan | “would not agree” |
| 39 | n | medium | “the secret has been told to one man”: it was to be kept from the jarl, and Óspakr was meant to be asked | cut |
| 40 | n | small | “name” | “good name” |
| 42 | n | small | “the position matters” points ahead | only the position |
| 43 | l, n | small | “god-” for the Christian God; Óspakr is called wise, not good; the editor's judgment too weak | corrected |
| 45 | n | small | “left out as its object” clumsy | reworded |
| 49, 53, 59 | i | small | “died from each ship” reads oddly | “on every ship one man” |
| 52 | n | small | which renna not said | the weak renna, renndi |
| 56 | i | small | “their” could be the men's | “the birds'” |
| 61 | n | small | mœðiliga: origin differed from the glossary | “related to móðr” |
| 63 | i | small | “asked him to tell him” stiff; “come upon” for bera fyrir | “appeared”; rebuilt |
| 66 | n | medium | “in other sagas” from general knowledge; the promise “not trusted” as a fact | Egils saga only; “seems” |
| 67 | i, n | small | “that is because” turns a sign into a cause; the phrase is not quite the same each time | “that means that”; “nearly” |
| 68 | i, n | medium | past “you were shown”; “must have been” is not in the form | future; the note rewritten |
| 69 | i | small | “sign of” stiff | “stand for” |
| 71 | i, n | small | “them all” could be his own men | “Óspakr and all his men” |
| 73 | n | medium | “his own or the king's” death: points ahead | cut |
| 74 | l, i, n | small | “the plan he had them follow” stiff; ráðs not as in part 056 | rebuilt |
| 75 | i | small | “the men” could be Óspakr's | “the men on them” |
| 76 | n | small | misprint formula not in the agreed words | corrected |
| 78 | n | small | “all the parties … the same place” too wide | only what has been told |

## Findings refused
- **Níall** in `l` (10): so in the verses of the earlier parts.
- **“But”** for en in `l` where English has “and”: house use.
- **“those givers of gold”** (11), “battle-eager men” without the ships (10): the editor takes both kennings as “men”; the notes unpack them.
- **“scalded”** for brunnu (48): boiling blood; the plain sense is in the note.
- **“his hair was so long”** for hár svá mikit (45): what the belt shows; “so much” stands in `l`.
- **“who will drag you”** (70), “his dying day” (73): right as they are.

## Conflicts with gloss.json
None found at the words compared.

## Not certain
- 10 (brenno; “we”), 11 (víþeims), 42 (the sound), 61 (útan), 68 (heimsbrestr, mun), 74 (what covered the ships, and why), 75 (whose ships).

## Count (rows of the table)
Major 0, medium 9, small 34.

By script: valid JSON; 78 units; every `t` the same as before the review, and joined they equal the packet's text; t, l, i and n filled on all units; the verses keep 4 lines each in `l`; quotation marks balanced in t, l and i. No cut moved, and the about was not changed.
