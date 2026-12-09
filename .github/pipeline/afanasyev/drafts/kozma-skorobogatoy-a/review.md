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

## Pass 2 — glossary

Second-pass check of drafts/kozma-skorobogatoy-a/gloss.json (2026-12-09): every new entry and broaden read against every occurrence of its form
in all five parts of this batch (t/l/i/n), and every published entry the part uses checked for coverage here. Edits by script
(/tmp/gc5/fix.py; backups in /tmp/gc5/kozma-skorobogatoy-a/). new-forms.json predates the merge of four tales: re-checked, no key of this
gloss.json is now in the published glossary, so nothing is refused as a redefinition. Merge simulated 1→5 on the current
afanasyev-glossary.json exactly as build_afanasyev.py does: no redefinition, every broaden = current entry + " · " + addition
(chained), every entry has " — " and ≤260 chars, no straight apostrophes, every token covered at its own part.

Changed:
- поворотилъ: stress поворо́тить → повороти́ть.
- своди: was parsed under свести́ (whose imperative is сведи́); it is the perfective своди́ть ‘take there (and back)’, as the unit note says.
- доставало: lemma was недостава́ть; the key is the verb printed apart from не: now достава́ть, with не доставало + gen. ‘was missing’.
- волченёкъ-куманёкъ: lemma was волчонок-куманёк (волчонок is ‘wolf cub’, another word); now волченёк-куманёк.
- согнали: "impersonal ‘they’" was wrong (the subject is the sable and the marten).
- пожирнѣе: "comp. adv." → comparative (it qualifies курочку).
- неоткуль: "folk for не́откуда" (= ‘there is nowhere from which’) was the wrong sense; now ‘out of nowhere’ (= откуда ни возьмись), stress неотку́ль.
- потуль: "like доколь" replaced by "= до тех пор".
- кузинька, кузинькѣ, кузиньки, кузиньку: lemma given its stress (Ку́зинька); "the hero" dropped (passage-bound). жалуетъ, сударушка: "here ironic" → "often ironic".
  сорокъ: "the tale’s" dropped. козьмою, куницею: "folk -ою/-ею" → the fuller ending (it is the older literary ending, not dialect). видимо: "here" dropped.
- Glosser’s doubts: ма́слечко kept (folk fond diminutive of ма́сло; "butter (or oil)"); хвостоме́ля kept as ‘tail-swisher’, now noting that it is formed
  like пустоме́ля ‘chatterbox’; пораде́ть kept (‘take pains, do one’s part’), now with раде́ть named.
Broadened (published entries not covering the use here): поклонилась (+ instr. ‘present with’), насъ (gen. of quantity), царской (acc. sg. masc.),
себя (gen., у себя).
Checked and left: the twelve glosser broadens (окна, взялась, взяла, тѣхъ, кататься, обѣдъ, всё, что̀, о, говорить, согнать, шкуры) chain correctly.
