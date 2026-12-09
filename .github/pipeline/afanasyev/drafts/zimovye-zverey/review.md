# Review: zimovye-zverey (Зимовье звѣрей, 55 units)

Adversarial review, two passes, 2026-12-09. Read: runbook.md, conventions.md (incl. house renderings), drafts/kolobok/units.json,
the morozko-a and vasilisa-prekrasnaya-b reviews as models, source/zimovye-zverey.txt, emend.json (no entries for this tale),
mt-overrides.json (drafters' additions merged), units.json. Edits by script (/tmp/ar7/fix.py); `t` asserted unchanged, and
the joined `t` checked identical to `afa_lib.emended('zimovye-zverey')` apart from whitespace. No published translation was opened.

Severity: **major** = wrong claim or sense / convention breach; **minor** = imprecise, inconsistent or misleading.

## Changes to units.json

| Unit | Field | Severity | What | Done |
|---|---|---|---|---|
| 20 | n | minor | First і of the tale (какіе) not mentioned (conventions: old letters on first meeting) | Added: «какіе» (modern какие) shows і, read и |
| 38 | l | minor | «пустилъ жить къ себѣ» glossed "at himself": къ is ‘to’ | "to himself" |
| 49 | n | minor | ступай called "rather lordly": unsupported colouring of an ordinary brisk imperative | "a brisk imperative (ступать ‘to step’)" |

## mt-overrides.json

No change. Checked right for this tale: шелъ/пошелъ/вошелъ → шёл/пошёл/вошёл, идешь → идёшь, пойдемъ → пойдём, втроемъ → втроём,
путемъ-дорогою → путём-дорогою, возьметъ → возьмёт, живетъ → живёт, напередъ → наперёд, ее → её, какъ-же → как же,
зароешся → зароешься (missing ь, spelling only). позамёрзнемъ has its ё printed. No other token needs ё (тепла, постелю, теплѣ,
сгребу, одѣнешься checked: no ё in these forms).

## Checked and left as drafted

- Footnotes: 1 (variant «и сшибу дверь съ крючьевъ») → unit 28, first бревно; 2 («На чердакъ») → unit 37, first верхъ;
  3 (the other ending) → unit 39, first избушкѣ (25 has избушку, another form). All attributed "Afanasyev's own footnote".
  The paraphrase of footnote 3 checked phrase by phrase against the source (бацнетъ glossed ударитъ by Afanasyev, брусъ, «кажись бы
  и смерть была»): accurate, nothing softened (the pig tears the bear to shreds, the goose plucks at his eyes).
- No emendations, no collector's line (the tale has none; source comment says so). Unit 54's cross-reference "the first sentence of
  this paragraph" is right: unit 39 opens the second paragraph.
- Grammar notes checked true of their forms: instrumental of route (лѣсомъ, путемъ-дорогою), лѣта/тепла genitive after искать,
  short тепла, -ся after vowels (зароюся, одѣнуся, разбѣгуся), по- distributive (позамёрзнемъ, повыщиплю), по два крыла + gen. sg.,
  дай пущу, impersonal заморозитъ/захотѣлось, ну + infinitive, Что = ‘why’, animate accusatives.
- Unit 37: earth-covered peasant ceilings is ordinary ethnographic fact; kept.
- Unit 47 "and the life went out of the fox": not softened; the fox dies.
- Fixed epithets: кумъ/кума/куманьки/кумушка "kinsman/kinswoman", "dear" for the fond forms, as house rule. лиса ‘the fox’ (she).
- Echo check: the refrain «Отъ зимы лѣта ищу» "Away from the winter, looking for summer" and the threats are built from the
  Russian; no distinctive published wording noticed.

## Refused / not done

- Unit 17 `i` "along the highway" for путемъ-дорогою: a shade grand, but acceptable; left.
- gloss.json does not exist yet; its parses remain for the second-pass glossary check.

## Owner questions

None.

## Proposed house renderings

- «Отъ зимы лѣта ищу» "Away from the winter, looking for summer" (`l` "From winter summer I-seek").
- Михайло Ивановичъ (the bear) "Mikhaylo Ivanovich".
- «изъ … и духъ вонъ» "and the life went out of …" (also used for footnote 5 of kot-petukh-i-lisa).
