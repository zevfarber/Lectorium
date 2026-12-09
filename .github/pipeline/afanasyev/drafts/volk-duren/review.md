# Review: volk-duren (adversarial, two passes, 2026-12-09)

Edits made by script (`/tmp/rv-vf/edit.py`, `edit2.py`); `t` untouched (checked against the draft copy).

## Pass 1

### Changed
- **Moderate (mt).** `mt-add.json`: added «слезы» → «слёзы» (unit 1, «горькія слезы», nom. pl.) and «песье» → «пёсье» (unit 7; the modern dictionary form is пёсий, пёсья, пёсье). Both were missing, so the modern line had е where ё is said. Watch: «слезы» as a global key is wrong for a genitive singular слезы́ (rare in the tales), like the сестры key in QUESTIONS.md.
- **Moderate (note claim false).** Unit 30 `n` called «къ тебѣ въ ротъ» "the dative of the person affected": тебѣ there is governed by the preposition къ, not a bare dative. Now: "Russian names the person first and then the part (compare «ударилъ волка въ лобъ» below)".
- **Moderate (`l`↔`i`, repetition).** Unit 13 `i`: "A little;" dropped поправился, the tale's refrain word; now "I’ve fattened up a little; …".
- **Minor.** Units 0–1 `l`: the dog as она was "it" there but "her/herself" in units 17 and 23; made "she/her" throughout `l`, so the literal line shows the grammatical gender the unit 0 note explains. Unit 0 `n` now says the idiomatic English keeps "he" and the literal line follows the Russian gender.
- **Minor.** Unit 21 `n` («я съ тобою поправлюсь»): the drafter's reading ‘I'll deal with you’ (поправиться съ кѣмъ ≈ справиться) is kept as the main one; added that it can also be heard as ‘I'll fatten up on you’, the fight that follows favouring the first.
- **Minor.** Unit 26 `n`: что̀ — the printer's mark marks the stressed pronoun as against the unstressed conjunction что, which is why it is there; said so.

### Checked, no change
- Russian → `l` word by word in all 56 units: aspect pairs (зализывать/зализалъ, стать + infinitive as a future), бы/бъ conditionals, было with past (хотѣлъ было, бросился было), impersonal ломитъ ему, genitive after наѣсться / нѣту, instrumental of means; `l` ↔ `i` agree.
- Dog as "he" in `i`: right. The wolf addresses him as кобель and the tale calls him песъ (masc.); собака is only the grammatical gender. `i` has no stray "she" for the dog.
- House renderings: сѣрой волкъ ‘grey wolf’ every time (сѣрой волчокъ ‘little grey wolf’, глупой сѣрой волкъ ‘silly grey wolf’); любезный кумъ ‘my good kinsman’; жилъ-былъ ‘there once lived’; и былъ таковъ ‘and … was gone’.
- Footnotes: fn 1 (брехать) in unit 0, fn 2 (орѣховъ) in unit 54, both attributed to Afanasyev, first unit holding the word. Blot note in unit 48 worded as the second reader asked.
- mt additions: all spelling only and right (стараго→старого, горькія→горькие nom. pl., сѣраго→серого, тяжелая, веревку, повелъ, привелъ, пестрой→пёстрой, козелъ, полнехонько→полнёхонько, поросенка, попадетъ). колибъ / коли-бъ / когда-бъ are one token each (WORD_RE), modern «коли б» / «когда б»; say_token joins the space with a hyphen (коли-б), so the token count holds. прійду→приду: the modern spelling of the same word (прийду is now a misspelling), spelling only.
- Nothing bowdlerized (жрать, свиная харя, падла, the strangling and the shooting all kept). No English echoing a published version (none consulted).

### Refused
- «съ молоду», «по волчьи» are one word today (смолоду, по-волчьи) but two tokens here; an override cannot join tokens. Notes already say so.
- Unit 40 note calls недавно̀ "a folk stress": it may be a printer's habit, but the mark is on the last syllable as printed; kept.
- Unit 7 note "говядина ‘beef’ is used in these tales for any meat": fits here (говядинка is horseflesh in unit 10); kept.
- Unit 21 `i` "I’ll deal with you" loses the pun on поправиться; English has no word that does both; the note carries it.

## Pass 2
Re-read all units and every changed field. Two small follow-ups: unit 0 `n` wording (above) and unit 7 `n` now gives «песье (said пёсье)» to match the new override. Checked t intact, l/i line counts (no verse). No further findings.
