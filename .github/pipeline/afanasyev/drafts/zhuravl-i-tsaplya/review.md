# Review: zhuravl-i-tsaplya (Журавль и цапля, 22 units)

Adversarial review, two passes, 2026-12-09. Read: runbook.md §2, conventions.md (incl. house renderings), QUESTIONS.md,
source/zhuravl-i-tsaplya.txt, emend.json (no entry), mt-overrides.json, drafts/zhuravl-i-tsaplya/mt-add.json, afa_lib.py,
units.json. Edits by script (/tmp/rv3/fix.py); `t` asserted unchanged and identical to `afa_lib.emended`. No published
translation was opened or recalled.

## Changes to units.json

| Unit | Field | Severity | Finding | Done |
|---|---|---|---|---|
| 1 | n | major | "присказка ‘what is said before (при-) the tale’": при- does not mean ‘before’ | "built on сказка with при- ‘by, alongside’: what is said alongside the tale" |
| 1 | i | minor | «Это присказка» is present; "That was just the patter" adds "just" and the past | "That’s the patter; the tale is all still to come." |
| 2 | l | minor | «на болотѣ» is ‘on the marsh’ (`l`), `i` may say ‘in’ | "Lived-were on the marsh" |
| 7 | i | minor | «Выдь за меня замужъ» is an imperative; "Will you marry me?" is a modern question-form proposal | "“Come, marry me.”" |
| 8, 16 | l | minor | «за тя замужъ» rendered "behind thee married", against the note (‘for thee’) and units 7, 10, 11 ("behind-a-husband") | "not I-go for thee behind-a-husband" |
| 9 | l | minor | «похлебалъ» is a finite past, not a participle; `l` had "having-supped" | "as-if not salty he-supped" |
| 10 | n | minor | "the woman’s word for marrying again" can be read as ‘remarrying’ | "the woman’s way of saying ‘marry’, as above" |
| 12 | n | minor | тебя called accusative only; after не надо it may equally be genitive (the forms coincide) | "with the thing wanted in the accusative, or after не in the genitive (тебя is either)" |
| 13 | n | minor | "воротиться is the older, folk form of вернуться": a different verb, not a form of it | "an older, folk word for вернуться" |
| 18 | l | minor | «за журавля пойду» "behind the crane", against unit 10 ("for the crane") | "better for the crane I’ll-go!" |
| 21 | n | minor | Nikolsk district "its far eastern corner": the far east of Vologda province was Ust-Sysolsk/Yarensk; Nikolsk lay in the south-east | "Nikolsk district lay in its south-east" |

## Drafter's proposed renderings

- «Это присказка, сказка вся впереди»: adopted with the change above; proposed house rendering "That’s the patter; the tale is
  all still to come." (`l` "This a-patter, the-tale all ahead.").
- «какъ не солоно похлебалъ»: `i` "as though he had supped his broth without salt" kept: it keeps the image, the note gives the
  sense (несолоно хлебавши ‘with nothing for one’s pains’). Modern word joining (несолоно) not applied in `mt`: written apart
  with a finite verb, and an override cannot join two tokens.

## Footnote

Footnote 1 (a variant) is in unit 10, the first unit holding «журавля», attributed ("Afanasyev’s own footnote"), quoted whole and
translated; translation checked sentence by sentence (повадился … въ гости ходить, долбитъ носомъ въ вороты, цаплинька, долгоногой
жульдеба with Afanasyev’s gloss, поплелся, стосковалася, the closing dots): accurate.

## mt (mt-add.json)

сова-веселая → сова-весёлая: right (the hyphenated pair is one token, so the key matches); kept. пошелъ/ушелъ → пошёл/ушёл and
ее → её come from the global file: right here. вить, тя, Выдь, долговязой, сю stay (dialect/folk forms, not spelling).

## Checked and left as drafted

- Notes on дай + 1st-person future, свататься на комъ, верста, мѣсилъ, short-form долги/коротко, нечѣмъ + dat. + inf., то without
  hyphen, -ой in долговязой, одному/одной (dat.), журавля (animate acc.), взять замужъ / за себя, не́ взялъ (printed stress; modern
  не взя́л), вить = ведь, поди, по сю пору, double negative: true of these forms.
- The missing closing guillemet in unit 7 is noted and kept as printed.
- Collector’s line last, translated, no collector named.

## Refused

- Unit 5 note "тяпъ, тяпъ … feet slapping": тяпать is usually ‘to chop’; as a sound-word for steps in mud the note’s reading is
  reasonable. Kept.
- Unit 14 note "не́ взялъ … standard speech today says не взя́л": I believe this is right (взять is not in the не́ был/не́ дал
  group in modern norms); not changed.
- Unit 0 `i` "a merry pate": fine, not a known echo.
- Unit 11/15 `i` "take me for your wife" / "come, be my wife": natural, built from the Russian. Kept.

## Second pass

Re-read every unit after the edits; `l` now renders за + groom and замужъ the same way throughout; `l` ↔ `i` agree. gloss.json not
yet written; nothing to check.

## Pass 2 — glossary

Second-pass check of drafts/zhuravl-i-tsaplya/gloss.json (2026-12-09): every new entry and broaden read against every occurrence of its form
in all five parts of this batch (t/l/i/n), and every published entry the part uses checked for coverage here. Edits by script
(/tmp/gc5/fix.py; backups in /tmp/gc5/zhuravl-i-tsaplya/). new-forms.json predates the merge of four tales: re-checked, no key of this
gloss.json is now in the published glossary, so nothing is refused as a redefinition. Merge simulated 1→5 on the current
afanasyev-glossary.json exactly as build_afanasyev.py does: no redefinition, every broaden = current entry + " · " + addition
(chained), every entry has " — " and ≤260 chars, no straight apostrophes, every token covered at its own part.

Changed:
- долговязой: lemma misspelt долгова́зый; now долговя́зый.
- цапля: "the bride of the tale" was passage-bound; now "also in address".
- отказала: dropped "the heron’s thought" (passage-bound).
Checked and left: the four broadens (на свататься на, избушки acc. pl., платье nom., себя взять за себя) chain correctly; published
за (отдать за), по (по сю пору, по концамъ), то (printed apart), поди, не́, чѣмъ ‘than’, дай + 1st person cover their uses here.
