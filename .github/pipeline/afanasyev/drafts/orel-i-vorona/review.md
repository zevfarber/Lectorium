# Review: orel-i-vorona (two passes, 2026-12-09)

Edited by script (/tmp/rv-op/fix.py); `t` untouched. mt-add.json checked, no change needed (орелъ→орёл, легкаго→лёгкого right; еще, ее, привелъ already in mt-overrides).

## Changes
**Major**
- u2 `l`: "the crow of-big birds wrongs" → "the crow big birds wrongs". большихъ птицъ is the object of забижаетъ: an animate accusative plural that has the genitive form, not a genitive. Added a sentence on this to the note.
- u7 `n`: "most likely говённый" → "probably говённый". The guess is now hedged as required.

**Minor**
- u2 `n`: "(house rendering ‘blue-grey eagle’)" was false, because conventions.md has no such entry. It now reads "(rendered ‘blue-grey eagle’ every time)". Proposed for the coordinator: add сизой орелъ ‘blue-grey eagle’ to the house renderings.
- u2 `n`: "dative of the person" → "dative of the one it happens to" (the dative here is сычъ, an owl).
- u5 `n`: "давай + instrumental" was not accurate. It now says давай takes an object and an instrumental, with the verb of beating or driving left out.
- u7 `n`: "(Afanasyev’s printer hid the word)" claimed who censored it, which we do not know. It now reads "(the word is suppressed in the print)".

## Checked, no change
- The emend note on u13 opens exactly «The print has «носадить», a misprint for «посадить», corrected here», as the validator requires.
- The шалавая footnote is in u7, the first unit with the word, and is attributed ("Afanasyev’s own footnote"). Its dictionary date of 1852 matches kot-i-lisa and the other drafts.
- House rendering Жила-была ‘Once there lived’ is applied.
- The censored word: `l` and `i` both keep the print's dots after "sh" ("sh...... tail"). That is not bowdlerized: the print itself censors the word.
- Aspect and tense: the generic future perfectives (выйдетъ, выскочишь, станутъ, нажнутъ) and their notes are right. So are была + infinitive, ну + infinitive, and осудили + infinitive.

## Refused / not acted on
- u0 `i` "neighbour-wives": kept. сосѣдки is feminine, and the gloss is defensible.
- The note gives the dictionary title in English (*Attempt at a Regional Great-Russian Dictionary*), where the other drafts give it in Russian. Both forms give the year 1852, so this was left as a style choice.
- Gloss parses: gloss.json did not exist at review time, so pass-2 parse checking is still to do.

## Glossary
- gloss.json is written: 52 new keys, one for each form in new-forms.json, plus 7 `__broaden__` entries. Each broadened entry is the published entry exactly + " · " + the addition:
  - ворона: now also воро́на ‘crow’, nom. sg. (the published entry had only воро́н ‘raven’, acc.)
  - г: the г...... of the print, dots hiding a coarse word, probably говённый
  - всѣмъ: instr. sg. (со всѣмъ)
  - была: + infinitive, folk ‘made to’ (была упираться)
  - давай: + instr. ‘set to with’. The entry is now 259 chars, so it can take no further broadening.
  - посадить: въ острогъ
  - руси: prep. sg. (на Руси)
- Folk -ой adjectives (сизой, праведной, непотребной): parsed as masc. nom./acc., with a note that the same ending also serves fem. oblique cases.
- Merge simulated onto the published glossary (6184 keys): no key is redefined, every token is covered, and every entry is ≤260 chars and contains " — ".
