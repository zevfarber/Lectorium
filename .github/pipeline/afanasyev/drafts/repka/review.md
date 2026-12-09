# Review: repka (Рѣпка), adversarial, two passes, 2026-12-09

Checked: `t` against `afa_lib.emended('repka')` (identical apart from whitespace between units); `l` word by word against the Russian; `l` against `i`; every grammatical claim in `n`; the one emendation; footnotes 2–4; the `mt` of every token (`пошелъ→пошёл` is the only override needed, and it is right; the global все→всё and ее→её are not used here); register; unsourced claims; echoes of published English. No published translation was opened.

## Changes (all by script, `t` untouched)

| unit | field | severity | what | done |
|---|---|---|---|---|
| 0 | n | low | «тянетъ-потянетъ»: потянетъ is formally a perfective future; the note called it only "its own perfective" | added the clause that it is formally future but in the pair just carries the pulling on |
| 4 | n | medium | "so a walking leg really is what the teller meant": stated as fact; Afanasyev himself prints (?) | hedged: "which suggests that a walking leg is what the teller meant" |
| 6 | n | low | "drops the -я- of this adjective ending" is loose | "contracts the adjective ending -ая to -а (другая → друга)" |
| 8 | n | medium | "Its little foot explains the strange но́га": overclaim | "may explain" |
| 9 | n | high | unsourced claims about the collector ("sent Afanasyev a number of northern tales"; "usually identified with A. A. Kharitonov of the Shenkursk district") | cut; replaced by what the book itself shows: the line gives only initial and surname, and the same name stands under Курочка variant b (no. 28) |

## Checked and left as they are (findings refused, with reasons)

- **Emendation** (unit 2, «бабка за дѣдка. дѣдко» → comma): the note opens with the required sentence. Right.
- **Footnote 4** (variant from Vologda district) is in unit 8, not in unit 0 (the first unit with «рѣпку»). Kept: the print numbers the markers 2) 3) 4) in order, and 3) is on «дру̀га» in unit 6, so marker 4) stands on the last «рѣпку» (unit 8). The footnote belongs where its marker is; the conventions' "first unit holding that word" means the marked word. Footnote content is attributed ("Afanasyev's own footnote"), its slip «рѣнка» for «рѣпка» and «смотри(ѣ)лъ» are explained in the note, not emended (they are outside `t`).
- **Footnotes 2 (дѣ̀дко) and 3 (дру̀га)** in units 0 and 6, attributed. Right.
- **сучка** rendered "bitch" / "little-bitch": correct register, kept.
- **Refrain** «тянутъ-потянутъ, вытянуть не можутъ» → "they heave and they haul, but they can't get it out!": built from the Russian, does not reproduce the familiar "pulled and pulled" refrain of the English versions. Kept.
- Unit 3 note on the familiar telling with Жучка, the cat and the mouse: common knowledge about the modern standard telling, not a claim about this text's source. Kept.
- Unit 9: "Arkhangelsk province … on the White Sea" is plain geography. Kept.

## Owner questions

- `titleEn` is "The Turnip". The conventions add the Russian name in brackets "where it is famous by that name" (Kolobok). Репка is very well known, but in English it is known by English titles, so no bracket was added. Leave as is?
- conventions.md, "Afanasyev's footnotes": "the first unit holding that word" could say "the unit holding the footnote marker" (here they differ).
- gloss.json was not yet written when this review was done; its parses still need checking before the build.


## Pass 2 — glossary (2026-12-09)

Every entry of `gloss.json` checked against each use of its key in `units.json` (lemma, stress, meaning, case/number, aspect/tense). Edits by script (`/tmp/agc/fix.py`); no `t` touched. `__broaden__` entries rebuilt as a chain in build order (repka → lisa-i-zhuravl → kurochka → terem-mukhi → morozko-a → morozko-b → vasilisa-prekrasnaya-a → vasilisa-prekrasnaya-b): each part's broaden is the entry exactly as it stands after the earlier parts are built, + " · " + only the reading this part adds (the build overwrites with the broaden value, so an unchained broaden would silently drop earlier readings). Simulated build of all eight parts in order (the build's own code, pointed at a scratch copy of the glossary and stories.json): every token covered, no redefinition, every entry under 260 characters.

| form | severity | what | done |
|---|---|---|---|
| но́ги, ноги | minor | "here gen. sg. … also nom. pl.": pinned to the passage, and до пятой но́ги (gen. after до) and the acc. pl. (въ ноги, later tales) not covered | gen. sg. after до and after 2–4; also nom./acc. pl. |
| а | major (coverage of sense) | base entry is only the conjunction; here «г. А. Харитоновымъ» is an initial (the first use of а as a letter in the chain) | broadened: "also an initial in a name" |
| за (broaden) | minor | shortened so that later parts' readings fit under 260 characters | "‘by, holding on to’ (за ре́пку)" |
