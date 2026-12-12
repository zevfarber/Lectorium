# Review: lisichka-sestrichka-a (Лисичка-сестричка, variant а, 75 units)

Adversarial review, two passes, 2026-12-09. Read: runbook.md, conventions.md (incl. house renderings), drafts/kolobok/units.json,
the morozko-a and sestritsa-alenushka reviews, the four source files of the tale, emend.json, mt-overrides.json, units.json of all
four parts (recurring formulas checked across a–d). Edits by script (/tmp/ar8/fix.py, /tmp/ar8/mt_fix.py); `t` asserted unchanged
and checked word-for-word identical to `afa_lib.emended`; the validator's footnote and correction checks simulated on the draft
units: all pass. No published translation was opened.

Severity: **major** = wrong claim or wrong sense / convention breach; **minor** = imprecise, inconsistent or misleading wording.

## Changes to units.json

| Unit | Field | Severity | What | Done |
|---|---|---|---|---|
| 20 | l, i, n | major | «бачъ якъ воня̀» was read as a verb, ‘look how she stinks’; воня is the Ukrainian noun ‘stench’ (the verb is воняє) | l "look what stink!", i "look at the stink of her!"; note says noun most likely, a clipped verb not ruled out |
| 3, 14 | n | minor | First і of the tale is неимѣніемъ (unit 3); the note on і stood at unit 14 | Moved to 3 |
| 16 | n | minor | «сотъ» "is genitive": unclear which; it is the genitive plural of соты | "the genitive plural of соты ‘honeycomb’ (‘some comb’)" |
| 53 | i | minor | «вотъ и я хвоста лишился»: и = ‘I too’ was dropped | "Look, I’ve lost my tail too, but …" |
| 69 | i | minor | "dropped in a heap": «упала» says only ‘fell’ | "the horse’s hide dropped." |

## mt-overrides.json (keys of this part only)

- **мерзни → мёрзни** (added, major for voice): imperative of мёрзнуть, 8× here, 4× in part c; no other source has it.
- **замерзъ → замёрз**, **примерзъ → примёрз** (added): «хвостъ его замерзъ», «примерзъ къ ополонкѣ» (and part b); only uses in the sources.
- Checked right: будто бы, везёт/вёз/повёз, всё (all four «все» in the tale singular/adverbial), допёкся, испёкся, её/неё, ещё, идёт,
  изобличён, клянётся, лёд, мёд/мёдом, мужчины, нашёл, пошёл, продолжительного, разные, рассыпались, растёрла, стёртым, уснём,
  четвёртой, ясного, беспечно.
- Left: запрегъ → plain «запрег». Colloquial speech often says запрёг (cf. впрёг), but I could not confirm the stress of this folk
  form; not forced.

## Checked and left as drafted

- Footnotes: 1 (title) → 0; 2 → 2; 3 → 8; 4 → 13; 5 → 16; 6 → 19; 7 → 20; 8 → 33; 9 → 43; 10 → 46; 11, 12 → 47; 13 → 51. All
  attributed and translated faithfully (Passek’s oath by kissing the earth, the bass/thin voices of the tellers).
- Kvitka (unit 74): hedged — "The initials and the place fit Grigory Fyodorovich Kvitka …; the line itself gives only initials and
  surname". Adequate. The A. S. Afanasyev-Chuzhbinsky suggestion for footnote 11 is marked "perhaps". Adequate.
- Unit 10: the fox’s droppings in the pie: named plainly in the note; the i keeps the recorder’s own coyness, which is in the Russian.
  Not softened. Unit 65 (eating out the horse’s insides) kept whole.
- Formulas: "Freeze hard, freeze hard, tail of the wolf!" (34–37), identical in part c now; "The thrashed one hauls the thrashed one!"
  / "the unthrashed one" (71–73); "little sister fox", "little brother wolf" as in part b; the fishing charm "Come and be caught, little
  fish, both small and great" (built from the Russian order, not the familiar "big and small"). Kept.
- Ukrainian forms in this Russian telling (смитьячко, вовчій, вона здохла, що ажъ скалкы скачутъ, ледва, умостилась, ополонка) all
  explained correctly; the vocatives волчику-братику / лисичко-сестричко correctly called Ukrainian.

## Refused / not done

- Unit 8 i "When they had gone off to one side": «Отошедши» belongs to «она», but both animals plainly go; kept.
- titleEn "The Fox (part 1)" comes from parts.json; not changed (see owner question).

## Owner questions

1. titleEn of all four parts is "The Fox (part N)". The tale is known by its Russian name and the title means ‘Little Sister Fox’.
   Something like "Little Sister Fox (Lisichka-sestrichka), part 1" would follow the conventions’ rule for famous titles. Not changed
   (parts.json and units.json would both need it).

## House renderings (proposed)

- мерзни, мерзни, (вовчій / у волка) хвостъ "Freeze hard, freeze hard, tail of the wolf!"
- битый небитую везетъ "The thrashed one hauls the unthrashed one!" (битый битую: "The thrashed one hauls the thrashed one!")
- лисичко-сестричко / волчику-братику "little sister fox" / "little brother wolf"
- ловись рыбка и мала и велика "Come and be caught, little fish, both small and great!"
