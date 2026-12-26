# njals-saga-091 — review of units.json, 2026-12-26

One reviewer, an AI helper, not the drafter. No human has checked this part. The glossary was checked by another helper (review-gloss.md).

## What was done
- A rendering of my own from the packet, in outline (in my head, not saved), before units.json was opened.
- Pass 1: all 57 units (`l`, `i`, note) and the about, with the editor's notes on pp. 361–365 as page images. Formulas set beside parts 032, 040, 055, 081, 085, 086, 087, 089 and 090. Most references to earlier parts were looked up; a few general ones (such as the messenger and the bad foot) rest on the neighbouring parts.
- Pass 2: the idiomatic English alone, from start to finish.
- By script, after the changes: valid JSON; the units together equal the packet's text; no empty field. 57 units, no cut moved.

## Not done
- No dictionary, translation or other edition was opened. Grammar beyond the editor's notes and the published parts rests on general knowledge.
- The validator and the build were not run. No audio was made. gloss.json was not edited.

## Decided (units counted from 0)
- **láta varða** (4): an infinitive that does not fit stefni; láti is expected. Probably skal is in the speaker's mind, as in his next words (Þá skal hann stefna). The editor says nothing.
- **því at eins ferjanda né festum helganda, nema** (12): the phrase has a negative in it (the editor, part 085, ‘in no other case’), so né and nema follow it. festum: dative plural of festr, the ship's mooring ropes, as the editor says; not ‘pledges’. ferjanda, helganda: accusatives with hann.
- **alaðsfestr** (12): Gíslason's conjecture for aðal-; the note says so.
- **til sekðar fullrar** (15): parts 040, 086 and 087 have “full outlawry”, there rightly. Here the charge is for the lesser outlawry, and “full outlawry” would say the opposite of the sentence before. `l` unchanged; `i` “the full penalty of outlawry”, which fits either degree.
- **lǫgstefnu** (15): dative, most likely, as slíkri stefnu and annarri stefnu; the form alone would also bear the accusative.
- **svá guð hjálpa … at** (33, 38–39): ‘so … that’; `i` “as truly as” kept, since the help is asked on the condition that the oath holds. “In such a way as” does not give that force.
- **finna fé** (36, 41): ‘pay, give’, the editor's sense. Kept.
- **munat, bera** (40): the edition's corrections of munkat and bjóða; the note agrees with the image, also on the three manuscripts.
- **gátu hvergi rengðan** (48): hvergi is the adverb. The pronoun would have another form in the accusative. rengðan goes with an understood kvið. The glossary's reviewer came to the same.
- **yfir hǫfði þeim manni, er** (52): er ‘(over) whom’. The man is presumably the judge who sums up, as the editor explains yfir hǫfði Jóni at part 087; he has no note here, and ours says “presumably”.
- **lá þeim þar ok allt við** (25): ‘everything was at stake for them in that’; allt is the subject. Kept.
- **kvadda** (42, 49, 55): participle, accusative plural, twice; 1st person singular past in 55. The notes are right.
- **illu heilli** (23): dative of the neuter heill.

## Changed
| unit | field | pass | severity | what was wrong | what was done |
|---|---|---|---|---|---|
| 15 | i, n | 1 | medium | “for full outlawry” contradicts the charge, which is for the lesser | “for the full penalty of outlawry”; note rebuilt |
| 10 | n | 1 | medium | the summons “goes straight to the man summoned”: Flosi is not there and hears of it only in 22 | cut to the grammar |
| 12 | n | 1 | medium | “literally ‘not unless’” is not what því at eins says | ‘only in that case’ and the editor's explanation; the case of ferjanda, helganda added |
| 48 | n | 1 | medium | hvergi offered as a pronoun, which the form does not allow | taken out |
| 52 | l, i, n | 1 | medium | svá skapaðan lost in `i`; “the same man” is not in the Norse; er as “which”; the reader not told who the man is | “In this form …”; “(over) whom”; the judge named, with “presumably” |
| 5, 17 | l | 1 | small | “witness that” hides the plural vætti þau | “testimonies those” |
| 5 | n | 1 | small | “the other side” unclear | “Mǫrðr's side” |
| 4 | n | 1 | small | láta: the reason barely given | made plain |
| 13 | n | 1 | small | “word for word”, but the tense differs | corrected |
| 15 | l, n | 1 | small | lǫgstefnu as accusative, against the other two datives | “with-a-lawful-summons”; note |
| 23 | l, n | 1 | small | orðit as “come”; the gender of heill missing | “become”; “neuter” |
| 24, 25 | i | 1 | small | nú, ok lost | “now”, “indeed” |
| 33 | n | 1 | small | at glossed ‘as’ | ‘so … that’ |
| 46 | n | 1 | small | a guess about how the formula came here | cut |
| 20 | i | 1 | small | því at lost | “for some of them” |
| 3 | i | 2 | small | “shrink from nothing bad” | “shrink from no evil” |
| 7 | i | 2 | small | “for this reason, that you are to be” stiff | rebuilt |
| 36, 41 | i | 2 | small | “not … neither”: a double negative in plain English | “either … or” |
| 45 | i | 2 | small | tense | “had spoken” |
| 54 | i | 2 | small | “on the watch for something to refute” | “waiting for a chance to refute something” |

Count, by row: major 0, medium 5, small 15.

## Refused
- 4, `i` “to claim the lesser outlawry for it”: freer than ‘let it be punishable with’, but that is what láta varða does; so also 18.
- 11, “a guilty man, under sentence of lesser outlawry”: mann is missing in the Norse, but sekjan cannot stand alone in English.
- 14, “rightly”: the editor doubts the rule about money for support (part 055), but in the saga's own law the court is the right one.
- 50, 51: allir includes the man who speaks, strictly not; the house wording of part 089 is kept.
- 56, “for himself”: kept, as in part 089.
- about: nothing given away beyond what the chapter's parts already tell; the statements on the Fifth Court and the two outlawries agree with part 055 and the editor.

## Not certain
- láta (4); who the man in yfir hǫfði þeim manni is (52); lǫgstefnu dative or accusative (15).

## Compounds with a second element in f-
sekðarfé and vefengja: both are in LEXICON. atferð, atfǫr and alaðsfestr have f after a voiceless sound, so the rule for [v] does not touch them. No entry is missing.

## The source text
No transcription error found on pp. 361–365, read on the images at reading speed.
