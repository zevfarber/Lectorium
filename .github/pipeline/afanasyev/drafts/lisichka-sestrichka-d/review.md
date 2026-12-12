# Review: lisichka-sestrichka-d (Лисичка-сестричка, variants ж and з, 87 units)

Adversarial review, two passes, 2026-12-09. Read: runbook.md, conventions.md (incl. house renderings), drafts/kolobok/units.json,
the morozko-a and sestritsa-alenushka reviews, the four source files of the tale, emend.json, mt-overrides.json, units.json of all
four parts (recurring formulas checked across a–d). Edits by script (/tmp/ar8/fix.py, /tmp/ar8/mt_fix.py); `t` asserted unchanged
and checked word-for-word identical to `afa_lib.emended`; the validator's footnote and correction checks simulated on the draft
units: all pass. No published translation was opened.

Severity: **major** = wrong claim or wrong sense / convention breach; **minor** = imprecise, inconsistent or misleading wording.

## Changes to units.json

| Unit | Field | Severity | What | Done |
|---|---|---|---|---|
| 10 | n | major | «собаки, запертой въ избѣ»: запертой called "a participle with the folk ending -ой"; it is the regular genitive feminine, agreeing with собаки | Corrected |
| 20 | n | minor | "The printer set a turned sort, э for о": э is not a turned о; the claim is unfounded (the opening sentence is kept exactly) | "The printer set э for о." |
| 0 | n | minor | кумъ "properly the godparent of one’s child, or one’s child’s godparent" (muddled) | As in b and c |
| 9 | n | minor | уду́шила: the folk stress was not marked as such | "(standard удуши́ла)" |
| 18 | n | minor | і (Патрѝкіевна) not explained on first meeting | Added |
| 22 | i | minor | "The rabbit is calling me to midwife for them": no article in Russian, "for them" added | "A rabbit is calling me to be midwife." |

## Correction (emend.json)

- гэрю → горю (unit 20): note opens exactly "The print has «гэрю», a misprint for «горю», corrected here." «пособи горю» is the
  expected phrase. Agreed. (emend.json’s own note also says "a turned sort"; I did not touch emend.json.)

## mt-overrides.json (keys of this part only)

- **побережемъ → побережём** (added, major for voice): perfective future 1st pl.; only use in the sources.
- Checked right: вперёд, всё (Все приготовлено, все пріумолкло), глядеть, даёт, ещё, зовёт, изумился, как же, лёг, лёжа, мёд/мёду,
  нашёл, они, пойдём, пришёл, провёл, рассердился, рассказывал, серёдышек, скорёхонько, ту же, ухитриться, ушёл, ягнёнка.

## Checked and left as drafted

- Footnotes: 1 → 9; 2 → 15; 3 → 38; 4 → 45; 5 → 48; 6 → 70 (first полдовку). All attributed.
- Formulas: Fox Patrikeyevna (house; the Patrikei link hedged), kinsman/kinswoman with "dear" for the fond forms, "The deed is slowly
  done, the tale is quickly told" (the house saying in the print’s reversed order), the fake babies identical with part c
  (Just-Broached, Halfway-Down), Last-of-All, Just-Begun, Scrapings.
- Unit 59: Nikolsk district is also the place of Морозко a (no. 42): confirmed from source/morozko-a.txt and parts.json.
- Hedges: голичкомъ, сподобить, жаловалеся (kept as printed, not emended), нынѣ ‘tonight’: adequate.

## Refused / not done

- titleEn "The Fox (part 4)": see part a.

## Glossary notes for the whole tale (gloss.json not touched, by instruction)

- c: поперегъ headword "попёрек" should be поперёк. a: сотъ headword "соты́" — stress со́ты; воня̀ entry has Cyrillic "ном." for
  "nom.". d: запертой entry fine. These should be fixed in the glossary pass.

## House renderings (proposed)

- Не скоро дѣло дѣлается, скоро сказка сказывается "The deed is slowly done, the tale is quickly told" (reversed house saying).
- куманёкъ / кумушка "dear kinsman / dear kinswoman"; лебёдушка "my little swan".
