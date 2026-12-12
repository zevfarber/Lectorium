# Review: medved-sobaka-i-koshka-a (2026-12-09, two passes)

Edits made by script (/tmp/rv-msk/edit.py) on `l`, `i`, `n` only; every `t` asserted unchanged.

## Changes
- All `l`: «» → “ ” around speech, as in the kolobok model and part -b.
- Cross-part alignment (one tale): кобель = "dog" in `l` and `i` in both parts (part -b's "he-dog" dropped; the
  notes already say кобель is a male dog and собака feminine). «Кобель, а кобель!» `l` "Dog, hey dog!" / `i`
  "Dog, hey, dog!" (part -b's cat formula made the same). The question «что …?» `l` "what, …?" in both parts.
- 1 `l`: "to-feed him" → "to-feed her": ее agrees with собака, and unit 0's `l` already shows the feminine
  ("she-grew-old"); `i` keeps "him".
- 5 `l`: "is-lost" → "will-be-lost" (пропадетъ is perfective non-past, like погонятъ "they'll-drive").
  5 `n`: "perfective presents" → "perfective futures" (the claim was wrong as worded).
- 10 `l`: на встрѣчу "toward" → "to-meet".
- 17–20: взъерошиться now "ruffle up" (`l` "has-ruffled-up"; `i` "Is my fur ruffled up?" / "It’s ruffled up,
  bear!"), so that it matches part -b, where the cat's closing «шерсть взъерошилась» ("ruffled") is set against
  her ощетинилась ("bristling"), and its note says this is the bear's word. Note 17 now says so. Tail
  question/answer aligned with part -b: "Is my tail up?" / "It’s up!" (Поднялся). (renderings.md still says
  'bristle up'; not edited: outside the reviewer's files.)
- 29 `n`: footnote 2 «Люльки, колыбели.» now ‘Cradles’ (two everyday words for one thing).
- 33 `n`: the literal gloss of «Откуда не́ взялся» brought in line with `l` (‘from-where not took-himself’).
- 34 `l`: "old-one" → "old-indeed" (shows -то as unit 7 does).
- 40 `l`: "give God … health" (reads as giving God health) → "may-give God … health" (дай Богъ = optative).

## Checked, no change
- Footnote 1 (on медвѣдь, the wolf variant) is in unit 3, the first unit holding медвѣдь, attributed
  "Afanasyev’s own footnote", the whole content given (wolf's words, dog's answer, the closing remark);
  сѣрой волкъ = "grey wolf" (house). Footnote 2 (зыбки) in unit 29, the first holding зыбки. Matches
  validate_afanasyev.py.
- mt-add.json: несетъ/приберешь/пропадетъ/улегся with ё — right. «ни-за̀-что» is one token (afa_lib.tokens /
  wordre joins hyphened parts), so the key is right; the value «ни за́ что» keeps the print's stress (grave →
  acute), as the rule says, and say_token turns the spaces into hyphens, so the token count holds. Other ё
  forms (идетъ, Пришелъ, Живетъ, ребенка, все, чемъ, ея, ее …) are already in mt-overrides.json.
- «на́ земь», «по старому», «не́ взялся» are two tokens each in print: cannot be joined in `mt`; the notes give
  the modern forms. анбаръ, поятъ, старой, первой: folk forms, left as printed (notes explain).
- Nothing bowdlerized (околѣвать/издыхать "die"/"croak" kept; the faked kidnapping told plainly).

## Refused / left
- Not making кобель "he-dog" (part -b's choice): "dog" is plain English, the notes carry the кобель/собака
  difference, and part -a (41 units) already used it.
- 36: the print's stress ни за̀ что (modern usage stresses что́ in 'never') is kept in `mt` as printed; not an error
  to fix (conventions: printed stress marks become acute).
- gloss.json was not yet written at review time: its parses could not be checked in this pass.
