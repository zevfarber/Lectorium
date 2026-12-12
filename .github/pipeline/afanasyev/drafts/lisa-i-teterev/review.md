# Review: lisa-i-teterev (Лиса и тетеревъ, 14 units)

Adversarial review, two passes, 2026-12-09. Read: runbook.md §2, conventions.md (incl. house renderings), QUESTIONS.md,
source/lisa-i-teterev.txt, emend.json (no entry for this tale), mt-overrides.json, drafts/lisa-i-teterev/mt-add.json,
afa_lib.py, units.json; drafts/kolobok and other reviews for house practice. Edits by script (/tmp/rv3/fix.py); `t` asserted
unchanged and identical to `afa_lib.emended` (whitespace aside). No published translation was opened or recalled.

## Changes to units.json

| Unit | Field | Severity | Finding | Done |
|---|---|---|---|---|
| 0 | l | minor | «Бѣжала» is imperfective (the note says ‘was running’); `l` had "Ran" | "Was-running a-fox through the forest" |
| 0 | n | minor | «увидала» called "the folk form of увидѣла": it is the past of увидать, a separate (colloquial) verb | "‘caught sight of’ is from увидать, the colloquial twin of увидѣть" |
| 2 | n | minor | "as the fox’s lines rhyme throughout": her last three speeches (кто тамъ ѣдетъ …) do not rhyme | "as the fox’s first speeches rhyme (была, добыла, then the three rhymes of the decree)" |
| 4 | l | minor | «по деревамъ» given "on the trees" against the note’s ‘about the trees’; бы not shown | "not to-sit about the trees, but all-the-time (would) to-stroll about the green meadows" |
| 13 | n | trivial | Tver province "lies": the province no longer exists | "lay" |

## mt (mt-add.json)

зеленымъ → зелёным: right; kept. All other tokens checked through `afa_lib.modern`: все → всё (global key) is right here
(«а все бы гулять», adverb ‘all the time’); конской kept as printed (dialect/folk ending, not spelling); Жеребёнокъ has a printed ё.
Nothing to add.

## Drafter's doubt: the grouse's "X, такъ X"

Kept: "Been, have you? Well, so you’ve been." / "Brought one, have you? Well, so you’ve brought one." / "Stroll, is it? Well, stroll
it is." The shrug is carried, the three are built alike, the verb repeats as in the Russian, and the shapes come from the Russian,
not from any version I know of. `l` keeps the bare "X, so X". Proposed as a house rendering for the formula.

## Checked and left as drafted

- Refrain spellings: unit 5 «бу бу-бу» (no hyphen) kept in `t` and noted; `i` writes the normal "boo-boo-boo" — fine, `i` is not
  a transcription. The dropped grave on «Бу» (QUESTIONS) is not mentioned in the notes, rightly (nothing in `t` to explain).
- Notes on деревамъ (folk dat. pl. for rhyme), чтобы + dat. + inf., конской (-ой for unstressed -ій), собачій, за нимъ (instr.),
  у него, -то, Крючкомъ (instr. of manner), недосугъ + dat.: true of these forms.
- Collector’s line last, translated, no collector named.
- Old letters (ѣ, і, ъ) explained in unit 0; і repeated in unit 13. Fine.

## Refused

- Unit 2 `i` "I’ve brought back a decree": добыла is ‘got hold of’, "brought back" adds the return; but she has just said she was
  in town, the English is natural, and the next unit’s "Brought one, have you?" depends on it. Kept.
- Unit 10 `l` "the tail-then": "-then" for -то is the usual `l` rendering across the drafts (kot-i-lisa used "-now" once). Kept.
- Unit 6 `i` "for she has heard": a slight causal tint on «услышавъ»; the gerund does give the reason. Kept.
- Unit 3 has an empty `n`: allowed ("not every unit needs one").

## Second pass

Re-read every unit after the edits; `l` ↔ `i` agree; no echo found. gloss.json does not exist yet (glosser not run), so no parse
was checked.

## Pass 2 — glossary

Second-pass check of drafts/lisa-i-teterev/gloss.json (2026-12-09): every new entry and broaden read against every occurrence of its form
in all five parts of this batch (t/l/i/n), and every published entry the part uses checked for coverage here. Edits by script
(/tmp/gc5/fix.py; backups in /tmp/gc5/lisa-i-teterev/). new-forms.json predates the merge of four tales: re-checked, no key of this
gloss.json is now in the published glossary, so nothing is refused as a redefinition. Merge simulated 1→5 on the current
afanasyev-glossary.json exactly as build_afanasyev.py does: no redefinition, every broaden = current entry + " · " + addition
(chained), every entry has " — " and ≤260 chars, no straight apostrophes, every token covered at its own part.

Changed:
- деревамъ: stress of the folk form was де́ревам; the rhyme (тетерева́мъ, лугамъ) puts it on the ending: дерева́м.
- прощай: was parsed "imperative of проща́ться": прощай is the imperative of проща́ть ‘forgive’ (прощайся would be проща́ться); rewritten.
- терентій: "the fox’s pet name for the grouse" was passage-bound; now general (a man’s name, chosen to chime with те́терев; nom. used in address).
- зеленымъ: "dat. pl. masc." → "dat. pl." (no gender in the plural).
- указъ: "acc. sg." → "nom./acc. sg."; бу, бу-бу: wording made general.
Checked and left: all other new entries and the two broadens (чтобы, лай); published по, лѣсу, все, дома, такъ, хвостъ-то cover their uses here.
