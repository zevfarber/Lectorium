# Review: lisa-i-zhuravl (Лиса и журавль), adversarial, two passes, 2026-12-09

Checked: `t` against `afa_lib.emended('lisa-i-zhuravl')` (identical apart from whitespace between units; no emendations for this tale); `l` word by word; `l` against `i`; every grammatical claim in `n`; footnotes 1–4; the `mt` of every token. Overrides used here and checked right: ужь→уж, идетъ→идёт, безсудь→бессудь, зайдетъ→зайдёт, лизнетъ→лизнёт, клюетъ→клюёт, все→всё (both uses are 'all of it / still', neuter or adverb, so всё is right). наѣстся→наестся, поѣлъ→поел, съѣдена need no ё and have none. No published translation was opened.

## Changes (all by script, `t` untouched)

| unit | field | severity | what | done |
|---|---|---|---|---|
| 0 | i | medium | "christening feast" for «на родинахъ»: родины is the birth feast (крестины is the christening), as the note itself says | "at the feast for somebody's newborn" |
| 9 | n | low | "-то adds a touch of 'even'": not what the particle does here | "the particle -то here simply leans on the word, 'and sniff it, too'" |
| 10 | n | medium | «пока все поѣлъ» = 'until he had eaten it all' with no не: the note did not say so, and a learner would expect пока не | added: пока means 'until' here without the не standard Russian puts in, as often in folk speech |

## Checked and left as they are (findings refused, with reasons)

- `l` renders кумъ/кума/куманёкъ/кумушка as godfather/godmother (with little- for the diminutives) and `i` as kinsman/kinswoman; the note of unit 0 explains the co-godparent kinship. Strictly кумъ is the co-godparent, but 'godfather' is the dictionary gloss and the note covers it. Kept.
- Footnotes 1–3 (variants яишница) in units 2, 4, 5 and footnote 4 (the other beginning) in unit 14: each at its marked word, attributed, translated; троюродный братъ = 'second cousin' is right.
- «ничего не попадаетъ»: the note's 'nothing comes his way, literally nothing does not get in' reads ничего as subject; the crane may also be the subject ('hits nothing'). Both readings give the same sense and `i` ("he gets nothing") fits both. Kept.
- The proverb (unit 13) and the ending (unit 14) are built from the Russian, not echoes of a published version. Kept.
- Unit 15 geography of Tver province: plain fact. Kept.

## Owner questions

- None beyond the general one: gloss.json was not yet written when this review was done; its parses still need checking before the build.


## Pass 2 — glossary (2026-12-09)

Every entry of `gloss.json` checked against each use of its key in `units.json` (lemma, stress, meaning, case/number, aspect/tense). Edits by script (`/tmp/agc/fix.py`); no `t` touched. `__broaden__` entries rebuilt as a chain in build order (repka → lisa-i-zhuravl → kurochka → terem-mukhi → morozko-a → morozko-b → vasilisa-prekrasnaya-a → vasilisa-prekrasnaya-b): each part's broaden is the entry exactly as it stands after the earlier parts are built, + " · " + only the reading this part adds (the build overwrites with the broaden value, so an unchained broaden would silently drop earlier readings). Simulated build of all eight parts in order (the build's own code, pointed at a scratch copy of the glossary and stories.json): every token covered, no redefinition, every entry under 260 characters.

| form | severity | what | done |
|---|---|---|---|
| журавлёмъ, журавля, журавль | major | headword журавль́ had the stress mark on the soft sign | жура́вль |
| званой | minor | "stressed ending -ой is the older form": зва́ный is stem-stressed; -ой here is the folk spelling of unstressed -ый | corrected |
| безсудь | minor (doubtful settled) | flagged doubtful; не бессудь is the dialect form of не обессудь ‘don’t take it amiss’ | (не) обессу́дь, dialect (не) бессу́дь, perf. imperative |
| тѣмъ | minor | lemma given as то | тот (instr. sg. masc./neut.) |
| несолоно | minor | stress не́солоно | несо́лоно |
| на, себѣ, у, мой, взяла (broaden) | minor | rebased as first links of the chain; на and себѣ shortened to leave room for later parts | done |
