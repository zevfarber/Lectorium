# Review: lisichka-sestrichka-b (Лисичка-сестричка, variants б (Ukrainian) and в, 87 units)

Adversarial review, two passes, 2026-12-09. Read: runbook.md, conventions.md (incl. house renderings), drafts/kolobok/units.json,
the morozko-a and sestritsa-alenushka reviews, the four source files of the tale, emend.json, mt-overrides.json, units.json of all
four parts (recurring formulas checked across a–d). Edits by script (/tmp/ar8/fix.py, /tmp/ar8/mt_fix.py); `t` asserted unchanged
and checked word-for-word identical to `afa_lib.emended`; the validator's footnote and correction checks simulated on the draft
units: all pass. No published translation was opened.

Severity: **major** = wrong claim or wrong sense / convention breach; **minor** = imprecise, inconsistent or misleading wording.
Variant б read word by word as Ukrainian against the notes’ modern-Ukrainian equivalents.

## Changes to units.json

| Unit | Field | Severity | What | Done |
|---|---|---|---|---|
| 13 | n | major | «бі(о)йся»: the voice was set to the print’s бийся, against the house rule that the bracketed reading is voiced (зави(е)ду̀ → заведу, си(е)ло → село in this same telling); in Russian бийся is ‘fight!’ | Note rewritten: print = Ukrainian бійся, bracket gives older бойся, voice reads бойся (override changed, below) |
| 11 | n | minor | «положивъ» "= поклав": Ukrainian положив exists; поклав is only the commoner standard word | "= положив ‘put’ (standard Ukrainian more often поклав)" |
| 1 | n | minor | і (солодкій) not explained on first meeting | Added |
| 71 | n | minor | кумъ "properly the godfather of one’s child, or one’s child’s godparent" (muddled; same in c 21, d 0) | "properly co-godparents: the godparent of one’s child, or the parent of one’s godchild" + house rendering named |
| 71, 74, 79, 80, 82 | l | minor | куманёкъ/кумушка as "dear-kinsman/-kinswoman" in l; parts c and d have "little-kinsman/-kinswoman" (l shows diminutives) | Unified to little-kinsman / little-kinswoman; i keeps "dear kinsman" (house) |
| 73 | l | minor | «научи-ка меня» l "teach-me me" | "teach-then me" |
| 68 | l | minor | садки "fish-ponds" in l, "fish-tanks" in i and note | l "fish-tanks" |
| about | — | minor | listed ѳ among the old letters; this part has none | Removed |

## mt-overrides.json (keys of this part only)

- **бі(о)йся: бийся → бойся** (major for voice; reason above). drafts/lisichka-sestrichka-b/mt-add.json still says бийся; the build does
  not read it, but it should not be merged again.
- **примерзъ → примёрз** (added; also part a).
- Checked right: ј → й in выјивъ/выјила/отъјихавши/отъјихали/пројивъ/јиде/јижте/јисть/јишъ/јій (→ выйив, выйила, отъйихавши …,
  йий); зави(е)ду̀ → заведу́, си(е)ло → село; берёшь, вожжами, всё (мясо все съѣдено), дёргать, её, ещё, как бы, найдёт, пошёл,
  принёс, сбруей, тёплая, уж, чёрт.

## Checked and left as drafted

- Footnotes: 1, 2, 3 → 1; 4 → 3; 5 → 8; 6 → 17; 7 → 18; 8 → 24; 9, 10 → 28; 11 → 34; 12 → 36. All attributed.
- Ukrainian (б): every equivalence in the notes checked (соби, тильки, мини, да-й, вишла́ (doubt admitted), прохоловъ, пидгледала,
  нахилилась, заразъ, драла, ёго, выјила, смитья, бичкивъ, третячка, тые, гово̀рить, сёго, акъ, зави(е)ду̀, могилка, не за що не,
  бачите, обманить, у лисъ, на дорози, јиде, здорова була, дѣ, узяла, пидвези-жъ, не можно, нижка, отъјихавши, боюсь щобъ … не
  (expletive не), зломавъ, триснуло, оришо̀къ, дужче, лишечко, зломаишъ, јишъ, нима, я-бъ давъ, послѣдню, щобъ робила, ледащо,
  отошло сердце, тее, чомусь, дивицця, горобцивъ, втикъ, въ середини, сила, не хотячи, одоткнула, побачила́, во́ (doubt admitted),
  во́зму, оцю, обдеру, биля, богато, потихесеньку, слизла, до еи, стильки, наловыла, на думци, штука, ополонка, вбывайте, колья).
  Right. L and i follow the Ukrainian closely.
- Unit 44: variant б has no collector’s line in the print; the note says so. Correct.
- Formulas: "little sister fox / little brother wolf", "Good health to you" for здорова була; the charm "Come and be caught, little fish,
  small and great!" (as in a, without и … и); "squint-eyed hare", "grey wolf"/"grey thief" (сѣрой), "dear kinsman / dear kinswoman"
  (house). The bear dying of pulling ‘guts’ from his own forehead is kept whole.

## Refused / not done

- Unit 29 i flattens «зробила санки да-й сила» (past) into the present ("makes the sledge, sits in it"); the print itself mixes tenses
  (приходить … зробила … сила … стала). Kept.
- Unit 26 note «нужно is a Russian word here (Ukrainian треба)»: нужно also occurs in Ukrainian dialects, but the gloss is fair. Kept.

## Owner questions

1. Bracketed readings in the Ukrainian telling: I applied the house rule (voice reads the bracket) to бі(о)йся as to зави(е)ду̀ and
   си(е)ло. If the owner prefers that the voice read the print’s Ukrainian form in Ukrainian passages, all three keys need changing
   together.
2. titleEn "The Fox (part 2)": see part a.

## House renderings (proposed)

- куманёкъ / кумушка: l "little-kinsman / little-kinswoman", i "dear kinsman / dear kinswoman".
- здорова була (greeting) "Good health to you".
- Лисанька "Fox dear".
