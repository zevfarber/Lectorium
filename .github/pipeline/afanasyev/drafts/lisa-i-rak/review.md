# Review: lisa-i-rak (Лиса и ракъ, 8 units, Tambov dialect spelling)

Adversarial review, two passes, 2026-12-09. Read: runbook.md §2, conventions.md, QUESTIONS.md, source/lisa-i-rak.txt,
emend.json (no entry), mt-overrides.json, afa_lib.py, units.json; drafts/sestritsa-alenushka (the reviewed Tambov passage) for
house practice. Edits by script (/tmp/rv3/fix.py, fix2.py); `t` asserted unchanged and identical to `afa_lib.emended`. Every
dialect word read against its standard form. No published translation was opened or recalled.

## Changes to units.json

| Unit | Field | Severity | Finding | Done |
|---|---|---|---|---|
| 6 | i | major | "Here you are at last!" is not in the Russian (the crayfish says only «а я давно ужъ жду тибя тутъ») | "“And I’ve been waiting for you here this long while.”" |
| 6 | n | major | "вернуть is ‘to turn’": in the standard language вернуть is ‘to give back, return’; here it is the once-only verb of вертѣть (вертнуть, вернуть ‘give a twist’) | "вернуть here is not the modern ‘to give back’ but the once-only verb of вертѣть ‘to turn, twirl’ (also вертнуть)" |
| 6 | n | major | "the dialect says я for unstressed е after a soft consonant" contradicts unit 0 ("unstressed е and я are written и", сибя, тибя) | Explained: the choice depends on the following stressed vowel, и before stressed а (сибя́, тибя́), я before stressed у (абярну́лась, вярну́ла) — the pattern this text shows |
| 0 | n | minor | The task (and unit 7) use аканье; unit 0 named neither аканье nor иканье, and said е/я are always и (unit 6 shows not) | "the аканье of the southern dialects"; "unstressed е and я are often written и, the иканье" |
| 1 | l | minor | «пирганятца» is an infinitive; `l` had "let’s-race" (the "let’s" is in давай) | "come-on with you to-race" |
| 5 | l | minor | "ran-up" reads as ‘ran upwards’; да- = до- ‘as far as’ | "to the-place ran-all-the-way" |

## Drafter's doubts settled

- **«дабѣгла. а ракъ»**: kept as printed, no emendation (house practice for punctuation only: lisa-i-petukh «Ахъ. лиса!»,
  kozma «садъ. и стали»). The note says the stop is printed and kept; the "In standard spelling" line gives a comma, which is a
  normalisation, clearly labelled. Fine.
- **«вярнула хвастомъ»**: reading ‘gave her tail a swing’ kept; the note’s etymology corrected (above).
- **«Зачили»** = зачали ‘began’: right. Unstressed а after the always-soft ч written и is the same иканье; the note is true.

## mt

No mt-add.json, and none is needed: the dialect spellings stay as printed (spelling only, never dialect), прамёшъ has a printed ё,
and no other token needs ё or an ending change (checked through `afa_lib.modern`).

## Checked and left as drafted

- Standard equivalents: стаятъ, гыварятъ (о → ы two syllables before the stress), прамёшъ (final ж devoiced), сибя, гваритъ, табой,
  пирганятца (-тца for -ться), штошъ = что жъ, пабѣгла (folk past of побѣжать), уцыпилси (ц + ы; -си for -ся), лисѣ за хвостъ,
  атцыпляитца, пысматрѣть, атцыпилси, тибя: all right.
- `about`, collector’s line (no collector named, Tambov in the black-earth south).

## Refused

- Unit 0 / 6: going further and naming the dialect type (dissimilative яканье etc.): not needed by this reader, and I could not
  confirm the Tambov sub-type without a dialect atlas. The note states only the pattern visible in this text.
- Unit 6 "flings the crayfish over the finish": interpretation, but the only reading that makes the joke work. Kept.
- Unit 5 `i` "ran … and still the crayfish does not let go": past and present side by side as in the Russian. Kept.
- Unit 0 `about` says twice that the button changes only old letters (once for dialect, once in the standard closing sentence):
  repetitive but each sentence says something different. Kept.

## Second pass

Re-read every unit after the edits; `l` ↔ `i` agree; the two notes on и/я no longer contradict each other. gloss.json not yet
written; nothing to check.

## Pass 2 — glossary

Second-pass check of drafts/lisa-i-rak/gloss.json (2026-12-09): every new entry and broaden read against every occurrence of its form
in all five parts of this batch (t/l/i/n), and every published entry the part uses checked for coverage here. Edits by script
(/tmp/gc5/fix.py; backups in /tmp/gc5/lisa-i-rak/). new-forms.json predates the merge of four tales: re-checked, no key of this
gloss.json is now in the published glossary, so nothing is refused as a redefinition. Merge simulated 1→5 on the current
afanasyev-glossary.json exactly as build_afanasyev.py does: no redefinition, every broaden = current entry + " · " + addition
(chained), every entry has " — " and ≤260 chars, no straight apostrophes, every token covered at its own part.

Tambov dialect spelling: every entry names the standard form (lemma in modern spelling, plus "dialect spelling of …").
Changed:
- прамёшъ: lemma was проме́жъ (old spelling); now проме́ж.
- штошъ: lemma was что жъ; now что ж, and the spelling note names both sound-spellings (шт for чт, ш for final ж).
Checked and left: ни (257 chars, cannot grow) already has "dialect for не", which covers «ни атцыпляитца»; да broaden (dialect да = до) right;
вярнула (вернуть as the once-only verb of вертеть, as in the reviewed note), зачили, пабѣгла, тибя, сибя and the rest right.
