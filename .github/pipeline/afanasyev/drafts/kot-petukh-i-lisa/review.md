# Review: kot-petukh-i-lisa (Котъ, пѣтухъ и лиса, variants а and б, 57 units)

Adversarial review, two passes, 2026-12-09. Read: runbook.md, conventions.md (incl. house renderings), drafts/kolobok/units.json,
the morozko-a and vasilisa-prekrasnaya-b reviews, source/kot-petukh-i-lisa.txt, emend.json (пѣень, стотри), mt-overrides.json
(drafters' additions merged), units.json. Edits by script (/tmp/ar7/fix.py); `t` asserted unchanged and checked identical to
`afa_lib.emended` apart from whitespace; all five verse blocks are single units with matching line counts in `l` and `i`.
No published translation was opened.

## Changes to units.json

| Unit | Field | Severity | What | Done |
|---|---|---|---|---|
| 7 | n | major | «отыми» called "the imperative of отнять (folk отымать)": отымать is the imperfective, not a folk form of отнять; отыми is the older/folk imperative of отнять | "the older, folk imperative of отнять … (standard отними)" |
| 7 | n | minor | "Котонаевичъ … ‘Cat son of Cat’": asserts a name *Котонай = cat that the text does not give | "a mock patronymic built on котъ, something like ‘Cat Catson’" |
| 7 | n | minor | First і of the tale (далекія, чужія) not said to be read и | Added |
| 3 | n | minor | Footnote quoted «Смятанный лобокъ» rendered ‘sour-cream little brow’ without saying the reading is inferred | "(it seems for сметанный)" |
| 9 | n | minor | "Пётръ" mixes modern ё with old final ъ | "Пётр (old spelling Петръ)" |
| 34 | n | minor | "with the diminutive -ичекъ": the suffix is -екъ (ельникъ → ельничекъ) | "and ельничекъ its diminutive" |
| 36 | n | minor | "hence the northern words мотри and завтря": causal claim; мотри is widespread | "the tale's folk forms мотри and завтря fit the region's speech" |
| 44 | n | minor | пѣснь "the more song-like form": vague | "the older form of пѣсня, kept in folk and poetic speech" |

## Emendations

- Unit 44: «пѣень» → «пѣснь». Note opens with the convention's sentence. Accepted: one wrong sort (е for с), same length; the
  alternative «пѣсню» (variant а: «ту-же пѣсню запѣлъ») would need two changes. «ту-же» + feminine accusative fits both.
- Unit 46: «стотри» → «смотри». Note opens with the convention's sentence. Accepted: стотри is no word or dialect form (the dialect
  form is мотри, variant а), and the day before reads «смотри же».

## mt-overrides.json

No change. Checked right: ушелъ → ушёл, у(по)нёсъ → понёс and ки(у)ке(у)реку-пѣтушокъ → кукуреку-петушок (bracketed readings, as
the house rule and the notes say), темные → тёмные, далекія → далёкие, чужія/высокія → чужие/высокие, зернышковъ → зёрнышков,
мое → моё, пойдемъ/уйдемъ → пойдём/уйдём, ту-же → ту же, ужь → уж, лепешка → лепёшка, своемъ → своём, четвертая → четвёртая,
нея/ее → неё/её, еще → ещё, живаго → живого, поетъ → поёт. Printed ё (поётъ, унёсъ, принёсъ, несётъ, придётъ) kept by rule.
No token found needing ё without one (пѣснь, перья, сѣмячкомъ, Мети-шестокъ, ельничкомъ checked).

## Checked and left as drafted

- Footnotes: 1 (on the title) → unit 0; 2 (two other forms of the song) → unit 3, first горошку; 3 (Мотри = Смотри) → unit 9;
  4 (the manuscript continuation) → unit 13, first зернышковъ; 5 (the other ending) → unit 35, first слушаться. All attributed.
  The paraphrase of footnote 5 checked against the source: three sons, four daughters named, cut down with the sabre, the cat's
  song, «изъ нея и духъ вонъ» — complete and not softened.
- Collector's line (unit 36) last of variant а, translated, with place; says no collector is named. Right.
- Grammar checked: достигъ лису (acc. where standard has gen.), съѣсти/оставити full infinitives, лихимъ матомъ (old sense of матъ,
  with the obscene modern sense excluded), было + семь, Жилъ-былъ котъ да баранъ (singular verb first), Масляна/красна clipped,
  «и была такова», impersonal вѣтромъ разнесло.
- Cruelty kept: the cock eaten (variant а), the seven daughters and the fox clubbed «въ лобокъ да въ коробокъ».
- Echo check of the cockerel's song: `i` "Kikereku, little rooster, / With your comb of gold! / Peep out of the window, / And I'll
  give you some peas" and (variant б) "Little rooster, little rooster, / With your comb of gold, / With your little buttery head!"
  avoid the familiar English "Cockerel, cockerel, golden comb / butter-head" shape; the remaining words (peas, window) are the bare
  Russian. Kept. The cock's cry («понесла меня лиса…») and the "thrice-nine lands … thrice-tenth" formula are standard calques; kept.

## Refused / not done

- Unit 12 `i` "gobble up" for скушать (a dainty word): the fox's appetite justifies it; left.
- Unit 51 `l` "Sweep-the-hearth-ledge" vs `i` "Sweep-the-Stove-Ledge": both fair for шестокъ; left.
- gloss.json does not exist yet.

## Owner questions

None blocking. (The voice reading bracketed alternatives, у(по)нёсъ → понёс, Ки(у)ке(у)реку → кукуреку, follows the house practice
already queried in morozko-a's review.)

## Proposed house renderings

- Cockerel's song: «Пѣтушокъ, пѣтушокъ, / Золотой гребешокъ, / Масляная головка!» "Little rooster, little rooster, / With your comb
  of gold, / With your little buttery head!"; «Кикереку-пѣтушокъ» "Kikereku, little rooster"; «Выгляни въ окошко, / Дамъ тебѣ
  горошку» "Peep out of the window, / And I'll give you some peas".
- «понесла меня лиса, понесла пѣтуха, за темные лѣса» "The fox is carrying me off, she's carrying off the cock, beyond the dark forests".
- «и косточекъ не оставитъ» "and leave not a bone" (unit 9: "not so much as a bone"); «и была такова» "and was gone".
- Петя-пѣтушокъ "Petya my cockerel".
