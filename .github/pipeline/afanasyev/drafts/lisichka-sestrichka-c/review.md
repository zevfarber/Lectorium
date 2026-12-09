# Review: lisichka-sestrichka-c (Лисичка-сестричка, variants г, д, е, 118 units)

Adversarial review, two passes, 2026-12-09. Read: runbook.md, conventions.md (incl. house renderings), drafts/kolobok/units.json,
the morozko-a and sestritsa-alenushka reviews, the four source files of the tale, emend.json, mt-overrides.json, units.json of all
four parts (recurring formulas checked across a–d). Edits by script (/tmp/ar8/fix.py, /tmp/ar8/mt_fix.py); `t` asserted unchanged
and checked word-for-word identical to `afa_lib.emended`; the validator's footnote and correction checks simulated on the draft
units: all pass. No published translation was opened.

Severity: **major** = wrong claim or wrong sense / convention breach; **minor** = imprecise, inconsistent or misleading wording.

## Changes to units.json

| Unit | Field | Severity | What | Done |
|---|---|---|---|---|
| 72, 113 | i | major | The fox’s charm "Clear, clear, … sky … wolf’s tail" stood close to the familiar English shape of this famous charm, and its second half differed from part a ("tail of the wolf"). Rebuilt from ясни ‘clear up!’ and unified | 72 "Clear up, clear up, in the sky! Freeze hard, freeze hard, tail of the wolf!"; 113 (halves turned, as printed) "In the sky, clear up, clear up! Tail of the wolf, freeze hard, freeze hard!" |
| 73 | n | major | Note derived учулъ from учуять; учулъ is the past of folk учуть (= учуять) | Corrected |
| 14, 66 | n | minor | First і of this part is чужіе (14); the note on і stood at 66 | Moved to 14; 66 keeps only привёз |
| 21 | n | minor | кумъ "properly the godparent of one’s child, or one’s child’s godparent" (muddled) | "properly co-godparents: the godparent of one’s child, or the parent of one’s godchild" |

## Corrections (emend.json)

- хозяйзкимъ → хозяйскимъ (unit 7) and са нее → за нее (unit 8): both notes open exactly "The print has «X», a misprint for «Y»,
  corrected here." `t` carries the corrected words. Both are plain letter slips (з/с), the right word confirmed by «хозяйскимъ» a
  few lines later and by «за него» in the parallel sentence. Agreed.

## mt-overrides.json (keys of this part only)

- **мерзни → мёрзни** (added; see part a).
- **поперегъ → поперёг** (added; minor): folk form of поперёк with the same stress; only use in the sources.
- Checked right: выпре(я)глось/выпре(я)жится → выпряглось/выпряжится, е(я)сни → ясни, какъ(бы → как бы (the tokenizer keeps the open
  bracket), какъ-бы → как бы, ро(а)зсердилась/ро(а)зсыпала → рассердилась/рассыпала, рогоз(ж)у → рогожу, си(ѣ)нцы-те → сенцы-те,
  сми(ѣ)яться → смеяться, ѐя → её, чемъ → чём (ни объ чемъ, ни въ чемъ), нѣту → нету, другаго → другого, всё (все и сзобала), живёт,
  переживёт, лизнёт, найдёшь, умрём, побрёл, привёз, пошёл/пришёл, идёт, йдёт, её/неё, ещё, уж. Серёдышка, Заскрёбышка, примёрзъ,
  замёрзъ, идётъ are printed with ё.

## Checked and left as drafted

- Footnotes: 1 (бычка, the "Вар." summary) → 11; 2 → 21; 3 → 23; 4 → 36; 5 → 48; 6 → 50; 7 → 59; 8 → 64; 9 → 68; 10 → 73; 11 (the
  two stories joined, summer/winter) → 75; 12 → 81; 13 → 95; 14 → 96; 15 → 97; 16 → 112; 17 → 115. All attributed; the variant
  summary in footnote 1 translated faithfully, with its breaking-off.
- Fake babies (д): Початышка "Just-Broached", Серёдышка "Halfway-Down", Заскрёбышка "Scraped-Clean"; the first two identical with
  part d (Початышекъ, Середышекъ). Kept.
- Kinsman/kinswoman, "dear kinsman" for куманёкъ (110), the northern particles -те/-отъ/-ко, пушшу, лизь инно, the голбецъ/полати/
  шестокъ notes: right. Hedges on шню-шню, выпрежится, избица, на Русь, ясни, (бы): adequate.
- Unit 115: the priest’s daughters beat the wolf to death and make a coat of his hide; kept whole.

## Refused / not done

- Unit 68 i "Look, kinsman, look how much I’ve caught!" doubles ‘look’ (лѝ-ко once); idiomatic, kept.
- Unit 81 «поди, лиса» rendered "Come in, fox": поди can be ‘go away’, but she climbs a step after each answer, so leave is meant;
  the note says so. Kept.
- titleEn "The Fox (part 3)": see part a.

## Owner questions

- None beyond part a’s titleEn question.

## House renderings (proposed)

- е(я)сни, есни на небѣ / на небѣ ясни, ясни "Clear up, clear up, in the sky!" / "In the sky, clear up, clear up!"
- The fake babies: Початышка/Початышекъ "Just-Broached", Серёдышка/Середышекъ "Halfway-Down", Заскрёбышка "Scraped-Clean",
  Послѣдышекъ "Last-of-All", Починочекъ "Just-Begun", Поскрёбышекъ "Scrapings".
- кого Богъ далъ? "What did God send?"; волченёкъ-голубокъ "Wolfie, my dove"; Пусти, кумъ! / Нѣтъ, кума, не пушшу. "Let me,
  kinsman!" / "No, kinswoman, I won’t."
