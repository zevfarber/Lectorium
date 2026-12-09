# Review: kozma-skorobogatoy-b (О Козьмѣ Скоробогатомъ, part 2)

Reviewed together with kozma-skorobogatoy-a as one tale (runbook §2, two passes). All edits made by script
(/tmp/rvk/edit1.py); `t` untouched (checked: the units' `t` joined = `afa_lib.emended` text, unchanged). Title
kept as printed, «О Козьмѣ Скоробогатомъ».

## Pass 1: changes

### Errors (translation / fact)
- u4 `i`: «for Kozma Quick-rich» – the `l` form had leaked into `i`. Now "for Kozma Get-Rich-Quick".
- u0 note: «Козьма is the older, church spelling» – wrong (church form Косма); now "an older, more formal form"
  (as part a). «its ending -ой is the folk spelling of -ый (modern Скоробогатый)»: `mt` keeps -ой (conventions:
  spelling only), so "modern" misled; now "the folk form of -ый (standard Скоробогатый)".
- u11 (footnote 4, the variant tale), quotations checked one by one against the source footnote; all verbatim
  except two, now fixed: «…Грозная Маланья» dropped the printed acute (now «Маланья́»); «…твое царство…» had a
  single-character ellipsis where the print (as transcribed) has «...». Summary checked against the source:
  - "They saw through the posts": in the source Nikita alone saws («подпилилъ столбы»), at the fox's word; now
    "At her word he saws through the posts of a little bridge and down it goes; then he strips".
  - "A vixen runs in": house rendering of лисица is "the fox"; now "A fox runs in".
  - "the young wife says": the print has «Молодая княгиня», house "the young princess"; changed.
  - «у царя не пиво варить, не вино курить» ‘a tsar has no beer to brew …’ read as if the tsar lacked beer; now
    ‘at a tsar’s there is no beer to be brewed, no spirit to be distilled’ (all is ready at once).
  - «про васъ» gloss clarified: ‘for you’ (про is also ‘about’: the joke is that the dinner is to be made of them).
  - «какъ и о Козьмѣ Скоробогатомъ» now ‘the same as the one about Kozma Get-Rich-Quick’ (title rendering "About").
- u17 note: «He is the rich, monstrous king» – nothing in the text makes Zmiulan monstrous; now "the rich king";
  «is a serpent’s name, built on змій» softened to "sounds like a serpent’s name, built on змій" (etymology not
  stated by the text).
- u18 `l` «if (you) do-not tell them» → "if (you) will-not tell them" (скажете is perfective future); u22 `l`
  «if (you) start to-mention» → "if (you) will-start to-mention" (станете, future).

### Alignment with part a
- `about`: «‘Of Kozma Get-Rich-Quick’» → "‘About Kozma Get-Rich-Quick’" (as part a); u58 the 1804 title «О лисицѣ и
  дуракѣ» likewise "About the Fox and the Fool".
- u0 `l` «On the other day» → "On the next day" (part a u3 for the same На другой день).

## Facts the drafter added, checked
- Опытъ областнаго великорусскаго словаря, St Petersburg 1852 (2nd Department of the Academy of Sciences): the
  date is right; kept. Full title spelled correctly for the abbreviation «Опытъ обл. великорус. словаря».
- pood ≈ 16 kg (16.38): right. четверикъ ≈ 26 litres (26.24 l, ⅛ of a четверть): right. "Словарь Академіи
  Россійской" for «Словарь Акад. Росс.»: right expansion. "croze" for the утор groove: right coopering term.
- Tale no. 10 of Part IV = Бухтанъ Бухтановичъ (parts.json): right.
- Footnotes 1, 2, 3 (u0, u0, u3) and 5 (u58) are in the first unit holding the word, attributed, quoted
  verbatim (fn 5's inner «» given as „“ inside the outer quotation: acceptable typography). Footnote 4 in u11,
  first unit with «царевнѣ» (u4 has царевну): right.

## Checked and left (findings refused)
- u0 `i` "Your Majesty!" for «ваше царское величество»: the note gives ‘your tsarly majesty’; idiomatic, kept.
- u11 ‘there’ll be little sense in our son’ for «мало толку будетъ»: acceptable, kept.
- u35 «подѣваюсь» ‘shall I put myself’: подеваться is perfective; future sense right.
- u36 «пока … ни проѣдутъ», u58 «докуда … не»: expletive negation correctly explained.
- u32 «Ѣдетъ» singular with two subjects, agreeing with the nearer: correct.
- u40 «пастушкѝ» "the fond diminutive of пастухи": loose (plural of пастушокъ) but not wrong; kept.
- sayNames includes «Лисанька, Лисаньку» (common nouns): harmless for audio QC; kept.
- mt-add.json: all 14 entries right (ё in чьё, пасёте, пасётся, зелёный; -ого/-его, -ые/-ие, расстреляйте,
  куда же); none duplicates mt-overrides.json. живетъ, пойдемъ, вошелъ, пошелъ, все→всё are already overridden.
  Folk forms (серебрены, старой, всякой, Скоробогатой, неминучее) correctly left as printed.
- Nothing bowdlerized (Nikita naked, Zmiulan shot "stone dead"). No echo found needing rebuilding.

## Pass 2
Re-read every unit after the edits, and re-ran the quotation check on the u11 and u58 notes against the
footnotes as transcribed: all Russian quotations of the footnotes now verbatim. No further changes.

## Pass 2 — glossary

Second-pass check of drafts/kozma-skorobogatoy-b/gloss.json (2026-12-09): every new entry and broaden read against every occurrence of its form
in all five parts of this batch (t/l/i/n), and every published entry the part uses checked for coverage here. Edits by script
(/tmp/gc5/fix.py; backups in /tmp/gc5/kozma-skorobogatoy-b/). new-forms.json predates the merge of four tales: re-checked, no key of this
gloss.json is now in the published glossary, so nothing is refused as a redefinition. Merge simulated 1→5 on the current
afanasyev-glossary.json exactly as build_afanasyev.py does: no redefinition, every broaden = current entry + " · " + addition
(chained), every entry has " — " and ≤260 chars, no straight apostrophes, every token covered at its own part.

Changed:
- неминучее: lemma was "неминуче́й" (not a word); now немину́чий.
- запростаны (glosser’s doubt): "sense from context" removed: Afanasyev’s own footnote glosses it «Заняты, наполнены» ‘taken up, filled’; now cited.
- средина: was "середи́на … folk средина"; средина is its own (older/folk) word, now lemma среди́на.
- писанному: modern spelling of the idiom is по пи́саному; lemma пи́саный.
- Зміула́н forms: "the rival tsar of the tale" was passage-bound; now "a tsar’s name in the tales, recalling змей" (the reviewer had already softened the
  etymology in the note); і = и added to all four forms. маланьѝца: "the made-up name of the fiery tsaritsa" made general.
- козьма: "the name the fox gave Kuzinka" replaced by "an older, more formal form of Кузьма́" (as the reviewed notes say).
- нарядное, прижгли: stress added to the lemma (наря́дный, приже́чь). чье, пасете, пасется: modern ё forms named.
- пудовкою, царевною: "folk -ою" → the fuller ending.
- зять: "the tsar’s address to Kozma" → "also in address".
- Glosser’s doubts: серебрены kept (folk form for серебряные; the unit note calls it a short form, the entry stays neutral); зауторы kept (the groove,
  = у́тор, croze), which matches Afanasyev’s footnote on уторъ; ни (257 chars) covers «пока … ни проѣдутъ» under "dialect for не", no broaden needed.
Broadened: княгиня (молодая княгиня ‘the young bride’), коровье (acc., standing for the herd), тотъ (acc. sg. masc.), всякой (acc. sg. masc.), дѣло (acc. sg.).
Checked and left: the five glosser broadens (ней, бочокъ, впередъ, то, огонь) chain correctly.
