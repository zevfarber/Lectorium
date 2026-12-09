# Review: kozma-skorobogatoy-a (О Козьмѣ Скоробогатомъ, part 1)

Reviewed together with kozma-skorobogatoy-b as one tale (runbook §2, two passes). All edits made by script
(/tmp/rvk/edit1.py); `t` untouched (checked: the units' `t` joined = `afa_lib.emended` text, unchanged after the
edits). Title kept as printed, «О Козьмѣ Скоробогатомъ» (parts.json `titleRu` still reads «Козьма Скоробогатой»
and is to be aligned by the coordinator).

## Pass 1: changes

### Errors of fact (notes)
- u0, u16: «Козьма … the church spelling/form of the name» is wrong: the church form is Косма (Greek Kosmas);
  Козьма and Кузьма are both Russian forms of it. Now "an older, more formal form of the same name (Greek
  Cosmas)" (u0) and "the older, more formal form of the name behind Кузинька (everyday Кузьма)" (u16). Same fix
  in part b u0, so both halves say the same.
- u20: «with a few short verbs the negation takes the stress in the past (не́ былъ, не́ звали)» gave не́ звали as
  the standard pattern; it is the printer's/teller's stress, not the standard one. Now "the printer marks the
  stress on не́, as standard Russian does in не́ былъ ‘was not’ and the past of a few other short verbs".
- u34: «радъ … used only after the noun as a predicate»: радъ can stand first (радъ тебя видѣть). Now "радъ exists
  only as a short adjective and is used only as a predicate".

### Minor
- u45: «end as furs in the tsar’s treasury»: no treasury in the text. Now "end as furs for the tsar".

## Cross-part alignment (both halves checked)
- Names and epithets agree: Kuzinka; Kozma Get-Rich-Quick (`l` Kozma Quick-rich); лисичка `l` little-fox / `i`
  the little fox; лисанька `l` foxie / `i` the fox (narration), fox dear (address); любезный "my good";
  бѣлокаменныя палаты "the white-stone palace"; крѣпко-накрѣпко / скоро-наскоро explained the same way.
- `about`: part a «‘About Kozma …’», part b had «‘Of Kozma …’»: part b aligned to "About" (also in its footnote
  quotations). На другой день: `l` aligned to "On the next day" in part b (as a u3).

## Checked and left (findings refused)
- u0 «Жилъ-проживалъ» `i` "Once there lived": house formula for Жилъ-былъ, kept for the fuller form; note explains.
- u15 «жѝву» as the old short-form accusative feminine (жива → живу), agreeing with тебя: correct.
- u20 «насъ … было … видимо-невидимо» genitive of quantity: correct.
- u23 «волко́въ» gen. pl. stress: matches the modern stress; note correct.
- u30 «царской» -ой for -ій in the accusative (= nominative) of an inanimate noun: correct.
- u37 singular verbs with «соболь съ куницею»: correct.
- u42 «своди» as imperative of perfective сводить ‘take there (and back)’: correct.
- u29 "my good dear kinsman" is heavy but follows the two house renderings (любезный "my good", куманёкъ "dear
  kinsman"); left.
- Footnote 1 (обтрескалась) is in u18, the first unit with the word, attributed "Afanasyev’s own footnote",
  quoted verbatim («Объѣлась»): correct.
- mt-add.json: all 11 entries right (тёмном, тут же, жирного, сведёшь, белокаменные, скоробогатого, беспокоиться,
  чёрных, зелёной, почёте, косолапого); none duplicates mt-overrides.json; every other е→ё form in the part
  (пошелъ, идешь, пришелъ, еще, ужь, все …) is already covered. Dialect forms (неужли, неоткуль, потуль, дышетъ,
  царской) correctly left to the notes.
- Nothing bowdlerized (проклятая "damned", обтрескалась "stuffed yourself", the skinning). No English found that
  needed rebuilding for echo.

## Pass 2
Re-read every unit after the edits (Russian → `l` word by word, `l`↔`i`, notes). No further changes. sayNames
checked against the tokens of the part (all present; used only by audio QC).
