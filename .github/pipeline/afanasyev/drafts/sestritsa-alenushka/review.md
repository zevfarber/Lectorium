# Review: sestritsa-alenushka (Сестрица Аленушка, братецъ Иванушка, variants а and б, 72 units)

Adversarial review, two passes, 2026-12-09. Read: runbook.md, conventions.md (incl. house renderings), drafts/kolobok/units.json,
the morozko-a and vasilisa-prekrasnaya-b reviews, source/sestritsa-alenushka.txt, emend.json (биралъ), mt-overrides.json
(drafters' additions merged), units.json. Edits by script (/tmp/ar7/fix.py); `t` asserted unchanged and checked identical to
`afa_lib.emended` apart from whitespace; the three verse blocks are single units, line counts equal in `t`, `l`, `i`.
Variant б (Tambov dialect spelling) read word by word against the drafter's standard-spelling glosses. No published translation
was opened.

## Changes to units.json

| Unit | Field | Severity | What | Done |
|---|---|---|---|---|
| 3, 8, 13 | i | major | The refrain «солнце высоко, колодезь далеко» as "the sun is high, the well is far" is the familiar English shape of this famous refrain (brief: rebuild) | "high stands the sun, far lies the well, the heat wears them down, the sweat breaks out!" (identical in all three) |
| 30, 35 | i | major | Alyonushka's lament: "The yellow sands lie heavy on my breast" adds "heavy" (not in «легли») and is the familiar English line | "The yellow sands have settled on my breast!" (both units identical) |
| 23 | n | major | Hedge on the emendation said биралъ would be "built like хаживалъ": хаживалъ has the suffix -ива-, биралъ has none; the analogy is false | Rewritten: folk speech has iterative forms of брать (бирывать) and биралъ could be one, so the correction is not certain. The opening sentence is kept exactly. |
| 15 | n | minor | спросясь "with the folk ending -сь": -ясь is the older verbal-adverb form, not a folk ending | "an older form (modern спросившись)" |
| 4 | n | minor | "the hoofprint, filled with rain": the text says only «полно водицы» | "the little hollow left by a hoof, standing full of water" |
| 22 | n | minor | палаты "a plural-only word": палата exists in the singular | "in this sense used only in the plural" |
| 26 | n | minor | «жена то любила … а то велитъ» read only as то … а то; то may be the particle -то printed without hyphen | Both readings given, то … а то first |
| 31 | n | minor | человѣкъ = "the man sent to catch the ram": an inference | "most likely the man sent …" |
| 0 | n | minor | ѣ not explained on first meeting (захотѣлось, unit 1) | Added to the old-spelling sentence |
| 62, 63 | n | minor | "пошёлъ", "тяжёлъ": modern ё mixed with old final ъ | "пошелъ (modern пошёл)", "тяжелъ (modern тяжёл)" |

## Emendation биралъ → бралъ (unit 23): weighed

The note opens exactly "The print has «биралъ», a misprint for «бралъ», corrected here." For the emendation: variant а is otherwise
in near-standard spelling; an extra и in a common four-letter verb is an ordinary compositor's slip; «не бралъ корму» is the
expected phrase. Against: Russian folk speech forms iteratives of брать (бирывать is in the dictionaries of folk speech), a bare
бирать is possible in southern speech, and «не биралъ корму» (‘would not take his fodder, day after day’) reads well beside
«и утро и вечеръ ходилъ». Conventions say "a doubtful reading is not a misprint: keep the print". I could not settle it without a
dialect dictionary; I kept the emendation (I may not change emend.json) with the hedge in the note, and put it to the owner below.

## mt-overrides.json

No change. Checked right: аленушка/-ушкой/-ушку → алёнушк- (variant б prints Алёнушка), пошелъ/пришелъ → пошёл/пришёл, зоветъ → зовёт,
легъ → лёг, дойдемъ → дойдём, теленочкомъ → телёночком, жеребеночкомъ → жеребёночком, тяжелъ → тяжёл, желты → жёлты, ее/ея/нея →
её/неё, еще → ещё, все → всё (unit 23 «все было вѣдомо», singular), чемъ → чём («о чемъ»), разсказала → рассказала, and the bracketed
readings выс(о)сыла → высосыла, сер(д)ца → сердца, выт(а)щилъ → вытащил, кы(а)къ → как. Dialect spellings of variant б (чижолъ,
пашолъ, шелкава, тваво …) are left by rule (spelling only, never dialect). See owner question 2 on шёлкова/шёлковые.

## Checked and left as drafted

- Footnotes: 1 (on the title) → unit 0; 2 («Отъ „блеять“») → unit 51, first бліётъ; 3 (the Saratov variant) → unit 70, first
  храшо. All attributed. The footnote-3 paraphrase checked against the source sentence by sentence (землянка, яга-баба, the ring,
  козлиное сальце, the kid's lament, «приказалъ растрѣлять»): accurate; nothing softened.
- Collector's lines: unit 40 (Kursk, variant а), unit 71 (Tambov, variant б), each last of its variant, translated, no collector named.
- Variant б: every standard-spelling gloss in the notes checked (пашли, ны дороги, лижить, гварить, каняшка, коровя, авеча, козина,
  казёльчикъ, атвярнулси, ныпилси, абратилси, бліётъ, ѣдить, увёсъ, жинился, дваровыя, большищій, вилѣла, казлиныва, пачуилъ,
  тваей барыни (dat.), ухадись (doubt admitted), тибѣ тошна, а мнѣ ташнѣй тваво, выила, змія, пылижалъ, заслѣдамъ, пывярнулся (doubt
  admitted), пирисѣкъ). Right. The hedges on нимѣцкія, бѣла-рыба, обѣихъ, -ыя endings stand.
- Cruelty kept: the stone round her neck, the fish eating her eyes, the snake sucking her heart, the floggings, «туда и дорога».
- The famous "Don't drink, brother, or you'll turn into a little calf" is the bare Russian; kept. The ram's lament (units 28, 33:
  "The fires they lay are high, / The cauldrons they heat are iron, / The knives they whet are steel") is built from the Russian
  and does not follow the familiar English; kept.

## Refused / not done

- Unit 30/35 "The heavy stone has chafed my neck through": «перетёръ» is ‘has rubbed through’; close and not a known echo; kept.
- Unit 70 `i` "had every one of them flogged": «всѣхъ пирисѣкъ» is ‘flogged them all’; the causative is a fair reading of a
  master's act, and the note gives the literal sense; kept.
- gloss.json does not exist yet.

## Owner questions

1. Emendation биралъ → бралъ: keep (misprint), or restore the print as a possible folk iterative and say so in the note (conventions:
   a doubtful reading is not a misprint)? I lean to keeping the print; I did not change emend.json (outside my brief). If restored,
   unit 23's note must drop its opening sentence and the `t` must be re-cut.
2. шелкова → шёлкова, шелковыя → шёлковые force the voice to шёлкова. In folk verse the stress is often шелко́ва (шелко́вый is a
   recognised variant). Keep ё (dictionary norm) or drop the two overrides so the voice is not forced? Left as drafted.

## Proposed house renderings

- «Солнце высоко, колодезь далеко, жаръ донимаетъ, потъ выступаетъ!» "High stands the sun, far lies the well, the heat wears them
  down, the sweat breaks out!"
- Alyonushka's answer: "Oh, Ivanushka, my brother! / The heavy stone has chafed my neck through, / The silken weed has wound about
  my arms, / The yellow sands have settled on my breast!"
- The ram's lament: "Alyonushka, sister mine! / They mean to cut my throat; / The fires they lay are high, / The cauldrons they heat
  are iron, / The knives they whet are steel."
- «тибѣ тошна, а мнѣ ташнѣй тваво» "it is bitter for you, and bitterer still for me".
- красная дѣвушка "fair maiden".

## Pass 2 — glossary

Second-pass glossary check, 2026-12-09. Read: runbook.md (Glosser, Reviewer), conventions.md "Glossary", build_afanasyev.py (merge of gloss.json and "__broaden__"), units.json, gloss.json. Every entry of gloss.json was read against each of its uses (lemma and stress, meaning, case/aspect/person); tokens already in the glossary were also read against their entries, and a broaden added where the existing entry does not cover the use here. Fixes made by script (/tmp/agc8/tools/apply.py, addbr.py). Broaden chain checked in build order (zimovye-zverey, lisichka-sestrichka-b, -c, -d, -a, kot-petukh-i-lisa, sestritsa-alenushka) from the current afanasyev-glossary.json: every broaden starts with the entry as it stands at that point; the real build_afanasyev.py run in order on a copy of the repository (/tmp/agc8/repo) built all seven parts (4024 keys at the end) and validate_afanasyev.py printed PASS for each. The real glossary was not touched.

Corrected entries (gloss.json):
- дорога: was parsed as short fem. of дорого́й ‘dear’; in «туда и дорога» it is the noun доро́га ‘road’ (as unit 39's note says).
- вадицый: was "gen. sg."; «капытца съ вадицый» is instrumental, dialect -ый for водицей.
- каняшка: was "instr. sg., modern коняшкой"; it is nominative after будишь (unit 43's note agrees).
- казёльчикъ/-а/-у/-амъ: lemma козлёнок → козе́льчик, folk diminutive of козёл (unit 50/51 notes give козельчикъ); казёльчикамъ is instr. sg. with dialect -ам for -ом.
- тошна: was "short adj. fem."; it is the impersonal predicative тошно́ with -а for unstressed -о (тибѣ тошна).
- тваей: gen. → gen./dat.; барыни broaden changed from gen. sg. to dat. sg. (dialect -и for -е), as unit 60's note reads it.
- казлиныва: lemma "кози́ный" → козли́ный. мясца: lemma мясцо́ (not "мясо … modern мяса́"). большищій: "modern здоровенный" → = большу́щий.
- всѣ́хъ: lemma "все" → весь. намѣста: "modern на месте" was wrong; = на ме́сто + gen. ‘in place of’. надоѣла: lemma надое́сть.
- сердца, серца: "acc. pl. or gen. sg." → acc. sg. with dialect final -а for unstressed -е (acc. pl. left as the alternative).
- шелкова, шелковыя, шелкава: lemma now "шёлковый, folk шелко́вый" (the owner question on ё stays open; the gloss no longer takes sides).
- Doubtful forms settled: бирашку (loc. sg. in -у, = на бережку́), бирашкѣ (prep. sg.), заслѣдамъ (за + instr. pl. with dialect -ам for -ами, ‘on his tracks’). ухадись left with its doubt (sense not settleable from the grammar).

Broadens added (existing entries did not cover variant б): будить (dialect будет, unit 60), ходить (dialect ходит, unit 64), приходить (Russian dialect приходит, unit 60), бижить (Russian dialect бежит, unit 51), дѣвушкѣ (prep. sg., «на дѣвушкѣ жинился»), собралась (‘gather’, unit 37).

Units: no outright error found; nothing changed.
