# Review: sobaka-i-dyatel (reviewer, two passes, 2026-12-09)

All edits are made by script (/tmp/rv-ms/edit.py) on `l`, `i` and `n` only. `t` was checked unchanged after the edits. mt-add.json is correct: every ё form (дёготь, дёгтю, ребёнок/ребёнка, льётся, отвёл, выклёвывать) and эту-же→эту же are checked. The other forms (её, неё, ещё, всё, пойдём, идёт, клюёт, бьёт, пошёл, мёртвая, уж, тут же) are already in mt-overrides.json. Not touched.

## Changes
### Major
- u68 «улетѣлъ съ лѣсъ»: `l` said “flew-away from the forest” while `i` and the note said “into the forest”, so `l` and `i` disagreed. **Settled:** `l` now reads “flew-away to the forest”. The note also claimed that съ takes only the genitive or the instrumental. That was wrong: съ + accusative is standard, meaning ‘about the size of’ (съ гору). The note is rewritten: that sense makes no sense here; the line is a dialect съ for въ or a slip for въ лѣсъ; and the woodpecker is in the fields, so ‘to the woods’ is the sense. The note stays neutral (“kept as printed”), with no emendation.
### Accuracy (aspect/tense in `l`)
- u37 `l`: отгонитъ / бросится / сядетъ are perfective futures (the note says so). `l` had “drives-away / rushes / sits” and now has “will-drive-away / will-rush / will-sit”. долбитъ stays as the present “pecks”.
- u38 `l`: Сгонитъ is now “Will-drive-off” (it was “Drives-off”).
- u40, u65 `l`: «какъ хватитъ» is now “how he-will-strike” (it was “how he-strikes”), as the note describes it. u43 «какъ ударитъ» is now “how she-will-strike”.
### Grammar claim
- u45 `n`: «въ товарищи» was described as “a plural noun that looks like an accusative”. The point is the reverse: the form is the nominative (not the animate accusative товарищей). Corrected.
### Bowdlerizing / consistency
- u56 `i`: пьяна “tipsy” is now “drunk”. It is the plain word, and the `l` and the note have ‘drunk’.
- u64 `i`: “pecking out its eyes” is now “her eyes”. The horse is ‘she’ (note u37, `i` u37 “her ears”, and the dative ей here).

## Settled / refused
- u43 «ребенка зашибла»: **killed.** `i` “struck the child dead” and the note (зашибить ‘hurt badly or kill’; set beside the horse just killed, and the promised ‘great grief’) are right. `l` “she-struck-down” is acceptable as literal for зашибить. Kept.
- u35, u43, u48 notes on full stops before lower-case words: neutral, none opens with “The print has”, and there is no emendation (the source file says these stay out of emend.json). Kept.
- u0 `i` “for they had a dog” (а as ‘for’): a light causal reading of а, which the sense supports. Kept.
- u42 note “the great brick stove” vs medved u1 “clay stove”: both occur in peasant huts. Not a factual error here. Kept.
- u15 note «пущай» folk imperative of пускать (modern пускай): true. Kept.
- House renderings: лиса/лисица ‘the fox’ (she) are applied. No other fixed epithets occur. Nothing is bowdlerized after the u56 fix (the child’s death and the killings are rendered plainly). No echo of a published translation found.

## Pass 2 — glossary (2026-12-09)

Checked all 184 new entries and 13 broadens against every use. Edits were made by script (/tmp/gc9/edit.py; backups are in /tmp/gc9/).
- горшечками / горшечки / горшечкамъ-то / горшечкахъ: the lemma «горше́чка» does not exist. It is now **горшо́чек (older горше́чек)**.
- сыта, сыта-то: the lemma was сыто́й. It is now **сы́тый**. сыта also covers «до сыта» (= до́сыта ‘to one’s fill’, u21), which had no gloss before.
- пущай: settled as **пуща́й**, the colloquial imperative of пуска́ть/пусти́ть (= пуска́й). It had been filed under пусти́ть as a "dialect imperative".
- постановятъ: the lemma is now **постанови́ть** (folk = поста́вить), not поста́вить.
- подымется: the parse is kept (perf. fut. of подня́ться). The confused "folk подыма́ться" was removed: colloquial поды́мется = подни́мется.
- вываляюсь, вывалялся: the example «въ пескѣ» was replaced by «въ песку», the form the text actually prints.
- Stress and spelling: боится → бои́тся, воешь → во́ешь, льется → ли́ться, брюхѣ → брю́хо, увернулся → уверну́ться, перебросали → переброса́ть, промежду → проме́жду, выклевывать → выклёвывать. малый: an ё/ъ hybrid in the example was fixed.
- Passage-bound wording: ударитъ ‘and she strikes’ became ‘and wham, strikes’. товарищи: the въ товарищи construction is now explained correctly (nominative-form plural after въ ‘as’).
- дѣтушекъ: kept, with ‘of young animals too’ added (the woodpecker’s nestlings). воро́нкой: kept (funnel, instr.), and the entry notes the printed accent.
- New broadens: **съ** (dialect for въ + acc., u68 «улетѣлъ съ лѣсъ», following pass 1's note). **дно** (the published entry is pinned to "the floor of the sledge"; the broaden adds barrel bottom, u36/u53). Both start with the published entry whole.
- Merge simulation (published → medved → sobaka, using build_afanasyev.py's rules): no redefinitions, broadens chained, 0 missing tokens, all ≤260, no straight apostrophes.
