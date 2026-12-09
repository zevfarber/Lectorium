# Review: bukhtan-bukhtanovich (2026-12-09, adversarial reviewer, two passes)

Checked: every unit's Russian against `l` word by word, `l` against `i`, every grammatical and dialect claim
in the notes, all 15 footnotes (placement per `validate_afanasyev.py`; quotations against
`source/bukhtan-bukhtanovich.txt`), `mt-add.json`, house renderings against kozma-skorobogatoy-a/-b (same tale
type) and conventions.md. `t` untouched (the script asserts it); tokens still match the source. Edited by
script (/tmp/rv-lb/edit.py).

## Changes

### Major
- 15 `n`: «the dialect всё ‘all’ written with its ё»: всё is the standard word. What is unusual is that this
  print, which seldom writes ё, writes it. Corrected. (The source file's comment lists всё among the dialect ё
  forms too; the other forms there are dialect.)
- 46 `i`: the fox's speech («Молчи…; стыдно!») ends here (unit 47 opens with the dash that closes it), but `i`
  had no closing ”. Added.

### Minor
- 0 `i`: «had a stove built for himself» made Bukhtan the builder; the Russian is a passive with no agent («у
  Бухтана … была выстроена … печь»). Now «Bukhtan Bukhtanovich had a stove, built out in the middle of a field on
  posts.» Opening now «…, once upon a time there lived one Bukhtan Bukhtanovich» (decision below; «one» for нѣкто,
  avoiding a second «a certain»).
- 0 `n`: «a fuller form of жилъ-былъ» → «a variant of жилъ-былъ» (made from the iterative verbs, as the note says).
- 1 `n`: «he did not understand it either» claimed more than the (?) shows. Now «marking it as doubtful». «lying
  in filth» was an interpretation of the nonsense phrase. Dropped. Added that the print sets the phrase in italics
  (source comment). `i`: «up to half his elbow» → «half-elbow deep».
- 9 `n`: «each bigger than the last»: the sizes of the мѣра and полмѣра varied from region to region, so a
  half-measure is not surely bigger than a chetverik. Now «each, as the fox makes out, bigger than the last (the
  sizes of these measures varied from place to place)». Also обручь: the note now says the print writes a soft
  sign after the ч, dropped in the modern обруч.
- 14 `n`: «смѣрять is the perfective»: in the standard language смѣрять is the imperfective of смѣрить. Here
  it is the perfective of the everyday мѣрять. Now says so.
- 33 `n`: «the print sets its ending in italics, marking the dialect form»: the italics cover the last five
  letters, -иться (source comment), and why the printer used them is a guess. Now «… -иться, in italics, perhaps
  to mark the dialect form».
- 36 `i`: «now looks» lost опять. Now «Again Bukhtan Bukhtanovich looks at nothing but the chair».
- 40 `n`: ѝнуды: the note said Afanasyev's «И туда, и сюда» «glosses the whole turn». The gloss is on ѝнуды alone.
  Now: with туды the turn «seems to mean ‘this way and that’», and ѝнуды «seems to be» an old word for ‘in
  another direction’ (cf. иной). Both points are hedged, as the brief asks.
- 45 `n`: эводе was stated as a fact. Now «seems to be a northern dialect pointing word, ‘look, there!’ (perhaps
  from эво, the northern вотъ, and гдѣ)».

### Small
- 3 `n`: «The print sets the fox’s words in «», Bukhtan’s after a dash»: true only of the opening exchange (the
  tsar is later in «» and in dashes, the fox in dashes at 33, 38). Now «In this first exchange…».
- 5 `i`: «I have, at that» → «Well, I have» (Да есть).
- 19 `n`: оболокчись «(also оболочься)»; лисою: «(standard лисой)» → «(today usually лисой)». -ою is also literary.
- 20 `n`/`i`: «по ряду» was stated as ‘along the village street’. Now «seems to be a row of houses or of market
  stalls», and `i` «along the row of houses».
- 49 `n`: «coming up the river»: the tale says ships along a shore, no river named. Now «coming by water».
- 53 `n`: nested ‘…‘…’…’ quotation marks in the fn 13 translation untangled (inner glosses in brackets).

## Checked and found right (no change)
- Footnotes 1–15 all in the first unit with their word (fn 1 on the title in unit 0), each naming Afanasyev.
  Fn 3: each quotation in the summary is verbatim («отъ работы не будешь богатъ, а развѣ горбатъ!», «что,
  сколько четвериковъ?», «двадцать», «и впрямь онъ деньги мѣрялъ!», «веселымъ пиркомъ да за свадебку!» (the
  established reading, not ппркомъ), «Я у нихъ на свадьбѣ былъ, … выхватилъ да съѣлъ», «Ишь гремитъ! … по
  ночамъ деньги мѣряетъ», with the omitted «думаетъ купецъ, вѣрь послѣ людямъ,» marked by …). The summary of
  both variants follows the source; the translations are right. Fn 13 quotation verbatim.
- `mt-add.json`: перевезъ→перевёз (ё); жонкою→жёнкою (ё after ж is spelling only: the sound is the print's о,
  and the folk word and its -ою ending stay); обручь→обруч (the noun is masculine, and the print's ь after ч is a
  spelling, not a different word, so dropping it is spelling only). Dialect ё forms (ёму, платьё, обру̀чьё,
  ижидёнова, Змѣёвичъ, маланьёй, житейскоё) are left as printed, as conventions require. Every other token's
  modern form checked; nothing missed.
- Dialect notes: -ова for the genitive ending spelled -аго/-ого (ижидёнова, эково, дряннова, никово) is said as
  pronunciation spelled out, which it is. ёму, хошь, середи, побѣгла/прибѣгла/забѣгла, моргонулъ, у ихъ,
  некуды/никуды/туды, што, нѣту, поди, казакъ ‘farmhand’, угоръ, вызняться, улка, кажиться are right as stated. The
  Shenkursk district placing is right.
- Grammar: genitive of temporary loan (дай четверика́), genitive after мало / нѣтъ / the negative (33), dative of
  the person (стыдно, привелось), the iterative видалъ / нашивалъ, the semelfactive шепнуть, the short participle
  нала́жено, the interjection-verbs хлопъ, по + accusative of extent (по полу-локоть): all true here.
- Nothing bowdlerized: the drowning of the three owners is translated plainly.

## Refused / left
- titleEn «The Tale of Bukhtan Bukhtanovich»: conventions list О … in a title ‘About …’, but here the title is
  «Сказка о …», and «The Tale of …» is the natural English. Kozma (О Козьмѣ …) dropped the preposition
  altogether. Kept.
- 2 `l` «Came» for the imperfective приходила (‘came (and went)’): English cannot show it without clutter; kept.
- 38 `n` «-та is a northern dialect form of the particle -то»: true as far as it goes. Northern dialects can
  change the form of this particle, but its agreement with стулья (plural) is unclear here, so the note was not
  extended.
- 43 `n` «the dowry and the gifts»: a fair inference. Kept.
- 7 `i` «farthings» for полушки: an English coin name for a quarter-kopeck, with «quarter-kopecks» in `l` and
  the note. Kept.

## Decisions
- Кокотъ Кокотовичъ: `l` keeps «Kokot Kokotovich», which shows the word is not the ordinary кочетъ, and `i`
  gives «Rooster Roosterovich». The English follows Afanasyev's own guess (fn 11 «Кочетъ Кочетовичъ?»), and that
  guess is set out in the note. This keeps the trio Serpent Serpentovich / Raven Ravenovich / Rooster
  Roosterovich in one style. Kozma's trio (Zmiulan, etc.) differs, so it gives no precedent.
- живалъ-бывалъ: «once upon a time there lived», the same as бывалъ-живалъ in lisa-lekarka. «In a certain kingdom,
  in a certain realm» is the same as vasilisa-prekrasnaya-a's «In a certain kingdom».
- лиска: «the fox» in narration and «fox dear» in address, as drafted.

## Second pass
I re-read every unit after the edits and found nothing new. The token check and the validator's footnote rule
both pass. The only unclosed quotation in `i` is unit 33, whose speech runs on into unit 34, as the print does.

## Pass 2 — glossary
Checked every entry against all its uses in the four tales and every published entry used here (script
/tmp/gc6/s/edit.py; merge 1→4 simulated clean). лиска, шенкурскомъ, одно now covered by the lekarka entries.
- полмѣры: «the genitive form, used also as acc.» → nom./acc. of the compound полме́ры (пол- + gen. of ме́ра).
- смѣрять/смѣряла: lemma was сме́рить with «folk смѣрять»; now сме́рять, perfective of colloquial ме́рять
  (= standard сме́рить), as the reviewer's note 14 says.
- бухтана/бухтановича: also acc. (за Бухтана Бухтановича, unit 15).
- обру̀чьё: collective, so acc. sg. (was «acc. pl.»).
- кокотъ/кокотовичъ/кокота: «Cock Cockovich» → «Kokot Kokotovich» (`l`) / «Roosterovich» (`i`), the house decision.
- скончалъ: stress сконча́ть. вольный: «the fox’s address to the tsar» → «as a form of address». берегу, ряду:
  dropped the misleading «-у form».
- какъ broaden re-chained on lekarka's (now: … · ‘when, whenever’ … · after a negative ‘but’ (не глядитъ, какъ
  на себя)); постой covers medved 11, 31. живалъ-бывалъ accepted.
