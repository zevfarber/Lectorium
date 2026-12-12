# Review: odnobokoy-baran (two passes, 2026-12-09)

All edits were made by script (/tmp/rv-bar/edit1.py, edit2.py), and each script asserts that no `t` changed.
Tiling and the footnote and emendation checks, rerun by hand against `afa_lib.emended`, pass. The unit 7 note
opens with "The print has «шко јетотъ баравъ»", which is what `validate_afanasyev.py` requires for the merged
emend.json entry (first tokens шко→што).

## Pass 1

### Substantive (accuracy)
- u7 n: the draft said «Тольки што» "elsewhere in the tale is ‘no sooner’". That is wrong: it means ‘just’ at the
  opening (u1), ‘only, but’ in u11 and here, and ‘no sooner’ only in u38. Rewritten.
- u8 n: the draft called яны (ены) a "north Russian" form. That is not established, and the -ы/ц/дз features
  point west and north-west. Now "the dialect form яны for они".
- u12 n: the standard-spelling line had «Ушли», which silently changes the grammar the note goes on to explain
  (singular «Ушло» before a list). Restored to «Ушло», which standard Russian also allows.
- u13 n: the draft explained -тцы as "the dialect’s -сы for -ся", which is unsupported. Now: -ться written as it
  is said, тц, with the final vowel heard as ы (cf. праситца).
- u32 n (сро́билъ): the hedged reading сробѣлъ is kept, and a second reading is added. The printed stress fits
  сро́бить ‘to do’ (робить, northern and western) better than сробе́л, so the note gives both and marks them
  uncertain. The translation is unchanged.
- u36 n: "which in Tver meant the wolves" became "which Afanasyev glosses as the wolves". The footnote cites the
  regional dictionary, not Tver usage.

### Hedging / completeness
- u21 n: "it can only be обсеру́" became "almost certainly". The coarse rendering in `l`/`i` is kept: it is not
  bowdlerized.
- u30 n: "surely the cock" became "most likely the cock".
- u31 n: says who the набольшой presumably is (the ram, whose shelter it is).
- u33 n: notes that the и of пиривяжутъ is blotted in the scan (QUESTIONS.md, second reading).
- u45 n: adds that the collector is presumably the novelist I. I. Lazhechnikov, vice-governor of Tver in the
  later 1850s (hedged).

### Literal line (`l`)
- u0: "At one landowner" became "At one master", the house word for барин used in every other unit.
- u1: "had-dressed" became "dressed" (выдзѣлалъ is a plain perfective past).
- u5: "This matter" became "To-this matter" (dative Эвтому дѣлу).
- u30: "a-tailor with scissors" became "a-tailor and with-scissors" (да is ‘and’, ножницами is instrumental).

## Pass 2
- u40 n: the standard line had «ежъ (modern ёж)», but the print already has «ёжъ». Now «ёжъ».
- u37 n: the standard line has наперёдъ (the print has ё), and the note adds "пи for unstressed пе".
- Reread every `l`↔`i` pair: they agree. Reread the five footnotes: units 0, 1, 21, 29 and 36 each hold their
  word and name Afanasyev. The u29 note opens with the footnote, not "The print has", as it should, because
  «штовза шолъ» is not an emendation.
- gloss.json was not yet in the folder when this review was written, so its parses are not checked here.

## mt-add.json (24 entries): accepted unchanged
- The ј→й entries (јонъ, јяны/јяны́/јяны̀, јиму/јиму̀, јимъ, јихъ, јихной, јихныхъ, јиво/јиво̀, јиё, јету,
  јетотъ, је́тыхъ) follow the lisichka-sestrichka-b precedent (јиде→йиде …). A scan of every token's `modern()`
  found no ј left over.
- ё in пайдзём, найдзём (printed acute on е) and уйдзёмтсе: accepted as "ё where it is said". It is spelling
  only: the 1860 print writes plain е for ё (it marks ё only sometimes: напирёдъ, звѣрьё). The ending is
  stressed -ём, as the acute on найдзе́мъ shows, and this matches the house practice (наберется→наберётся). The
  dialect дз is kept.
- Долга-ль/каро̀тка-ль → "долга ль"/"каро́тка ль" (modern ли/ль written apart), полъавчинки → пол-авчинки
  (пол- before a vowel takes a hyphen), Нутка → ну-тка, разсерчалъ → рассерчал: all correct.
- None of these keys collides with mt-overrides.json, and that file was not edited.

## Findings refused (with reasons)
- Standard-spelling lines that normalise dialect grammar or words (они for яны, весь вашъ шалашъ, кинулся for
  скинулся, звѣри for звѣрьё): kept. They are given as the standard equivalent, and each note explains the
  dialect form. Only u12 was changed, because there the line contradicted its own note.
- u7 standard line «Только этотъ баранъ» (без что): kept. «Только что» would read ‘just now’ in standard
  Russian, which is the wrong sense here.
- u18 «вамъ же́»: the note already flags the odd acute (QUESTIONS.md doubt). No change.
- u29 animal identifications (cow = woman with oven fork, gander = lady, horn or beak = awl) and u40 панытаюсь:
  already hedged. No change.
- Published-translation echo: none found, and none was consulted.

## Pass 2 — glossary
Second-pass glossary check (gloss.json edited by script; backup /tmp/gc8/odnobokoy-baran/). I checked the new entries and every published entry against all their uses here. The merge was simulated last in build order, on top of svinya, medved and koza: no new key duplicates one from the first three tales, no redefinitions, the 10 broadens chain, full coverage (including кальни and е́стсяь from the bracketed tokens), all entries ≤260.

Agreement with the reviewed notes:
- `сро́билъ`: now gives both readings, neither certain: сробѣлъ ‘took fright’ and сро́бить ‘did, managed’ (the printed stress). This matches u32.
- `кальни`: the hedge now matches u42: the print's кал(ь)ни offers кални or кальни.
- `лажечниковымъ`: the dates (1792–1869) are removed because they are not sourced in the repo outside the unit note. The entry keeps "presumably the novelist I. I. Lazhechnikov", as u45 says.
- `звѣрьё`: "in Tver … ‘wolves’" is now "Afanasyev's footnote glosses it ‘wolves’", as in u36.

Corrections:
- Headword stress or form: бара́шек (not бараше́к), води́ца, поеда́ть, свороти́ть, таки́, наперёд (not напере́д), и́хний (јихныхъ and јихной now agree), поме́рить (it had a Latin é).
- `бара̀шковъ`: "animate = gen." is replaced by "gen. pl., after пять".
- `аннаво́`: added acc. sg. animate (аннаво́ сваво́ таварища, u23).
- `шалашу̀`: the garbled "gen. вашу шалашу̀" is fixed (both uses are acc.).
- `прѝнилъ`: dropped "here". The entry now reads "take; regionally, of livestock, ‘slaughter and skin’", per the footnote.
- `сродзясь`: the headword is now сро́ду (the print's form is a folk сродясь). The doubtful "сро́дясь" headword is gone.
- `пустсѝтсе`: "the polite plural to the household" (passage-bound) is now "addressed to several".
- `полъавчинки`: the headword is now пол-овчи́нки.

New broadens of published keys (uses the published text did not cover):
- `што`: conj. ‘that’ (видзитъ, што …) and тольки што.
- `барина`: acc. (разсерчалъ на барина).
- `бока`: gen. sg. (аннаво́ бока нѣту).
- `стали`: ‘stood’ (волосы дыбомъ стали).
- `по̀`: ‘by’ (по̀ духу).
