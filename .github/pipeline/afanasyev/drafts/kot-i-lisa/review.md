# Review: kot-i-lisa (Котъ и лиса, tale 23, 62 units)

Adversarial review, two passes, 2026-12-09. Read: runbook.md §2, conventions.md (incl. house renderings), source/kot-i-lisa.txt,
emend.json (no entry for this tale), mt-overrides.json, afa_lib.py and .github/scripts/wordre.py, QUESTIONS.md,
drafts/kot-i-lisa/units.json and mt-add.json, drafts/kot-petukh-i-lisa/ as the model. Edits by script (/tmp/rev-kot/fix.py,
fix2.py); `t` asserted unchanged; the units' `t` joined is identical to `afa_lib.emended` blocks joined. No published translation
was opened or recalled.

## Changes to units.json

| Unit | Field | Severity | Finding | Done |
|---|---|---|---|---|
| 14 | i, n | major | House rendering: plain кума is "kinswoman" ("dear" only for the fond forms such as кумушка); `i` had "dear" | `i` "…hiding, kinswoman?"; `n` "the wolf uses it here to make up to her: ‘kinswoman’" |
| 18 | n | major | "the mark is no guide to the stress here" asserted the grave is wrong; the print can't tell us that | Now: grave over о against the standard посмотре́ть; may be the teller's stress or a misplaced mark; kept as printed, `mt` shows it as an acute, the voice reads the standard stress |
| 0 | n | minor | Footnote's dictionary title in mixed spelling «Опытъ областного великорусскаго словаря» | «Опытъ областнаго великорусскаго словаря» |
| 9 | n | minor | дичинка called a diminutive of дичь; it is the diminutive of дичина | "a diminutive of дичина ‘game, wild meat’" |
| 16 | n | minor | выйти за кого glossed "go out after someone": за + acc. is "for/behind", not "after" | "‘to go out for someone’" (matches `l` "For whom") |
| 36 | n | minor | не́ взялся: note only said the printer marks не́ | Added: as in не́ былъ, the particle takes the stress, leaving взялся unstressed |
| 37 | n | minor | поди called "a folk imperative of идти"; it is the (colloquial) imperative of пойти | Corrected |
| 39 | n | minor | пострѣлъ "from стрѣла, ‘one struck down’": shaky etymology | "in origin a sudden stroke or seizure, akin to стрѣлять ‘to shoot’, and so once a curse" |
| 49 | n | minor | «межъ тѣмъ» "(modern между тем)", but the `mt` line shows меж тем (spelling only) | "(modern меж тем, more usually между тем)" |
| 19, 27 | l | minor | «барана то» / «быка-то»: `l` "the ram then" read the particle -то as "then"; unit 27 dropped it | "the ram-now", "the bull-now" |
| 8 | l | minor | «не знала … не вѣдала» both "not I-knew" in `l` | second "not I-was-aware" |
| 1 | n | trivial | quotation lower-cased against the print | «Надоѣлъ онъ мужику» |

## Drafter's doubts, settled

- **посмо̀трѣть** (unit 18): grave kept as printed (conventions: keep printed marks); note reworded as above. `mt` gives посмо́треть
  by the rule (printed marks → acute); no override, since mt changes spelling only.
- **за́ него** (unit 24): note true — the acute on the preposition puts the stress there and leaves него unstressed; и = "just
  that one". Kept.
- **не́ взялся** (unit 36): note kept and completed (see table); "today written откуда ни взялся" is right.
- **бурмистръ = "bailiff"**: right for the estate headman set over a landowner's serfs; used consistently in `l`, `i`, `n` and the
  about. Proposed as a house rendering.
- **Folk forms kept**: шкодливой, доброй, сердитой, которой, маленькой (-ой), дичинкою/лисою (-ою), увидала, видали, слыхалъ,
  подчивать, принесть, дожидаю, Вить, пожалуста, листьемъ, замужня, о̀бъ земь — `mt` leaves all as printed, notes explain them. Right.
- **Ending formula** «стали себѣ жить да поживать, и теперь живутъ, хлѣбъ жуютъ»: `i` "settled down to live on and on, and they
  are living still, and chewing their bread" is plain and literal, no rhyme forced, no echo found; note names the rhyme. Kept.
  Proposed as a house rendering.

## Footnotes

- fn 1 (on the title) and fn 2 (шкодливой) → unit 0, attributed, quoted correctly. Right.
- fn 3 (on будемъ, the only unit holding it) → unit 50, attributed. Every «…» quotation in the note was checked by script against
  the footnote text: all present verbatim. Paraphrase checked against the source: variant 1 (Vologda; the old couple, grey cat,
  martens/squirrels/grouse, островъ gloss, Котай, толстопятый bear, стягъ, мышь, bear killed, closing rhyme), variant 2 (five
  beasts, excuses, hare's report «самъ-то котъ бурой…», «(Окончаніе — тоже.)»), variant 3 (Котонайло, duck, boar/bear/wolf, the
  feast, the wolf's report, hiding, the break-off) — complete, nothing softened; translations right.
- Length: 2,827 characters. **Refused to trim**: conventions.md sets no length limit on `n` (the 260-char limit is for glossary
  entries only), and the build/validator check none; the note carries three whole variants, which conventions want handled in
  the note.

## mt additions (drafts/kot-i-lisa/mt-add.json) — no change

All nine correct: понесъ→понёс, набрелъ→набрёл, пойдетъ→пойдёт, зашелъ→зашёл, доберется→доберётся, печенки→печёнки,
пойдемъ-же→пойдём же, что-же→что же, сейчасъ-же→сейчас же. Hyphenated keys: `wordre.WORD_RE` joins hyphenated words into one
token (`[W]+(?:[-\[\]()][W]+)*`), so each is a single key as written (cf. existing ту-же, какъ-бы); `say_token` turns the space
back into a hyphen, so token counts hold (checked: `say` token count = print token count for every unit). Every token of the tale
was run through `modern` with these additions: no missing ё/ending found (existing overrides cover идетъ, живетъ, пошелъ,
пришелъ, принесъ, немъ, чортъ, ужь, какъ-бы; Принёсъ/придётся are printed with ё; всѣ→все correct by rule).

## Checked and left as drafted

- `l` word by word for case, aspect, tense and particles in all 62 units; `l` ↔ `i` agreement; every grammatical claim in every
  note (dative with надоѣсть/захотѣлось/некогда, genitive after negation and after бояться, partitive припасовъ, instrumental of
  role/supply, какъ + perfective future, -ывать frequentatives, -де, X съ Y + plural, possessives бурмистровъ/лисицынъ, short
  forms невеликъ/прожористъ, бы + infinitive, давай Богъ ноги, былъ таковъ).
- House renderings: Жилъ-былъ "Once there lived"; косой "squint-eyed"/"squint-eye"; косолапый "club-foot"; лиса "the fox" (she).
- Echo check: no distinctive phrasing of a known English version noticed in the fox's warnings, the hare's message or the close.

## Refused / not done

- листьемъ: possible stress листьём (folk collective) not given an override — uncertain, and `mt` changes spelling only.
- Unit 2 `l` "carried-off" for понесъ (inceptive "set off carrying"): the note gives the sense; left.
- Unit 53 note's reading that the purr "sounds to the beasts like" мало: interpretive but supported by variant 1 («Котай все
  говоритъ: мало, мало!»); left.

## Proposed house renderings

- бурмистръ "bailiff"; Котофей Ивановичъ "Kotofey Ivanovich"; Михайло Иванычъ "Mikhailo Ivanych"; лисица-дѣвица "fox-maiden".
- «давай Богъ ноги … и былъ таковъ» "ran for dear life, and he was gone".
- «и теперь живутъ, хлѣбъ жуютъ» "and they are living still, and chewing their bread".

## Owner questions

None blocking.

## Pass 2

Second full pass over all units after the pass-1 edits: re-read `l`, `i`, `n` of every unit against `t`; found and fixed the
three `l` items above (units 8, 19, 27). Re-verified by script: `t` untouched and tiling the emended source, note quotations
present in `t` or the footnotes, `say` token counts. gloss.json does not exist yet, so no glossary parses to check.

## Pass 2 — glossary

Checked every new entry against every occurrence in the four tales, and every published entry this tale uses. Merge simulated by script (/tmp/gc4/work/sim.py, build_afanasyev.py's own rules) in build order volk-i-koza → snegurushka-i-lisa → kot-i-lisa → lisa-i-petukh onto the published afanasyev-glossary.json: no key redefined, every `__broaden__` key exists and begins with the then-current entry + " · " (то chains kot-i-lisa → lisa-i-petukh), every token (`afa_lib.tokens`/`word_key`) of each tale covered at its own part, every entry has " — " and is ≤260 characters, no straight apostrophes. Backups of the glosser's files: /tmp/gc4/<id>/gloss.json.

Corrected: кота (also gen.: кота бояться); чердакъ (stress черда́к); имени (gen./dat./prep. sg., по имени dat.); дичинкою (diminutive of дичина, as the review's note); припасовъ (припа́сов, not припасо́в); дожидаю (lemma дожида́ть, the folk verb without -ся); посмѣлѣй (lemma посмеле́й, not смелее); полѣзу (stress поле́зу, not полезу́); взлѣзъ (взле́зть); мурчитъ (colloquial, not dialect); земь (only in о́бъ земь / о́земь 'to the ground', stress on the preposition); жуютъ (жую́т); задастъ ("here" removed); пойдетъ (hybrid spelling пойдётъ in the example fixed). The ивановичъ broaden now adds the address and the cat's name (it had a stray note on the different key Иванычъ).
Broadened: вышла (выйти за 'marry'), немъ ('him': на немъ, не по немъ), посадилъ ('put into'), зовутъ ('my name is'), шерсть, мясо, хлѣбъ (acc. sg.), листья (acc. pl.), дерева (published entry labelled it Ukrainian).
Doubts settled: мурчитъ мурча́ть 'purr, growl' (colloquial, in dictionaries); прожористъ short form of прожо́ристый (= прожорливый), right; земь fixed as above; имени fixed as above. Known gap: мѣшокъ, лисицѣ (snegurushka-i-lisa) and таки, постучался (volk-i-koza) are defined by earlier tales and cover their use here — verified in the simulation.
