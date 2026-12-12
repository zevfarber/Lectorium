# Review: puzyr-solominka-i-lapot (two passes, 2026-12-09)

Edited by script (/tmp/rv-op/fix.py); `t` untouched. mt-add.json checked, no change needed (переплывемъ→переплывём, перейдемъ→перейдём, перейтти→перейти; пошелъ already in mt-overrides). The tale has no emendations.

## Changes
**Major**
- u4 `l`: "and also burst!." → "and-then burst!.". Here да и marks the sudden outcome, not "also". The new wording also matches the note's ‘and then burst’.

**Minor**
- u4 `n`: "the folk пыхнула" → "the plain пыхнула ‘blazed up, puffed into flame’". пыхнуть is standard Russian, not a folk form.

## Checked, no change
- The footnote (a variant of the tale, on лопнулъ) is in u4, the first unit with the word. It is attributed, and given in full with a translation.
- The «лопнулъ!.» punctuation is explained, and agrees with the source comment.
- House rendering Жили-были ‘Once there lived’ is applied.
- The cases are right: пузырю is dative, «на тебѣ» is prepositional, and «по ней» is dative. давай + 1st person plural future ‘let’s’ is right, as is и ‘sure enough’.

## Refused / not acted on
- соломинка ‘little-straw’ in `l`: kept. The note explains it as a singulative (‘a single straw’), and the hyphenated literal is house style.
- Gloss parses: gloss.json did not exist at review time, so pass-2 parse checking is still to do.

## Glossary
- gloss.json is written: 14 new keys, one for each form in new-forms.json, plus 2 `__broaden__` entries:
  - тебѣ: prep. sg. (на тебѣ); the published entry gave only the dative
  - лучше: ‘rather’ (пусть лучше)
- No key is shared with orel-i-vorona's broadens, so no chaining was needed.
- Merge simulated after orel-i-vorona (6184 → 6250 keys): no key is redefined, every token is covered, and every entry is valid.
