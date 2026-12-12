# Review: medved-i-petukh (reviewer, two passes, 2026-12-09)

All edits are made by script (/tmp/rv-ms/edit.py) on `l`, `i` and `n` only. `t` was checked unchanged after the edits. mt-add.json is correct (пристаетъ→пристаёт; пришёл/пошёл/нашёл are already in mt-overrides.json). Not touched.

## Changes
### Accuracy (`l`↔`i`, grammar)
- u15 `l`: «да подайте» was rendered “but give”. Here да is the urging particle before an imperative, not ‘but’, so it now reads “just give” (matching `i` “Just bring”). The note now says this too.
- u15 `i`: “the rope is here” changed to “the strap is here”. гужишко is a harness strap: the `l` and the note already say so.
- u16 `n`: «отъ страху» was called “the folk form after отъ”. The -у genitive is ordinary in this phrase, even today. The note now reads “usual in this phrase and in talk”.
- u18 `n`: «изъ лѣсу» said “again with its folk genitive in -у”, but the earlier -у form of лѣсъ (u13 въ лѣсу) is the locative, not the genitive. The note is reworded.
### Consistency
- u3 and u10 `l`: «» changed to “” in the English line, as in every other `l`.
- u3 `i`: dropped the added “maybe” (“No money, maybe, but…”). It is not in the Russian, and the refrain should match u7 and u11 word for word.
### Minor
- u15 `n`: added that куда means ‘whither’, so the reader knows why it is ‘where’.

## Settled / refused
- u15 (about 45 words: the cock’s cry is run on in prose, as printed): **fine as one unit.** It is under the ~60-word limit, and the print starts no new speaker, so no split is required.
- u0 note on the title «МѢДВѢДЬ»: neutral, and it does not open with “The print has”. No emendation applies (the transcription keeps the print and the drafter’s title is «Медвѣдь и пѣтухъ»). Kept.
- u12 «улеталъ» (imperfective where the refrain leads one to expect a perfective): the `l` “was-flying-off” is faithful, the `i` “off he flew” is fine, and the note is neutral. Kept.
- u2 note “женю is the future of perfective женить here”: женить is two-aspect, and “here” makes the claim true. Kept.
- u11 note “here one with the cock inside it”: this is implied by заколи … испеки пирогъ. Kept.
- No house renderings apply beyond those used. Nothing is bowdlerized (the slaughter, the hanging and the throat-cutting are all rendered). No echo of a published translation found.

## Pass 2 — glossary (2026-12-09)

Checked all 34 new entries and 2 broadens against every use. Edits were made by script (/tmp/gc9/edit.py; backups are in /tmp/gc9/).
- женишь: the modern stress was wrong (жени́шь). It is now **же́нишь**.
- разломаю: the stress was missing. It is now разлома́ю.
- ножишко, гужишко: the entries said "neut." The -ишко diminutive of a masculine noun stays **masculine**. гужишко is glossed ‘poor little harness strap’, with гуж as the leather loop joining shaft and yoke-bow.
- насѣсти: settled as the feminine noun насе́сть, a dialect variant of насе́ст. The form is dat./prep. sg. after по. The entry now marks it as a noun and says it is not the verb.
- The broadens of только (258 chars) and лѣсу each begin with the published entry whole. Published entries used in this tale cover their uses.
- Merge simulation (published → medved → sobaka, using build_afanasyev.py's rules): no redefinitions, all broadens chained, every token covered, all entries ≤260, no straight apostrophes.
