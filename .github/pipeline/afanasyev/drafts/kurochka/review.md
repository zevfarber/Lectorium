# Review: kurochka (Курочка), adversarial, two passes, 2026-12-09

Checked: `t` against `afa_lib.emended('kurochka')` (identical apart from whitespace between units); `l` word by word; `l` against `i`; line counts of the verse units (t = l = i in every unit); every grammatical claim in `n`; the four emendations; footnotes 1–4; the `mt` of every token. Overrides used here and checked right: идетъ→идёт, все→всё (only «Все тѣсто», neuter singular, so всё is right; plural всѣ→все goes by the rules), незнаешь→не знаешь, тотъ-же→тот же, разсказъ→рассказ, разсыпался→рассыпался, b→б (the variant label, as in terem-mukhi). No published translation was opened.

## Changes (all by script, `t` untouched)

| unit | field | severity | what | done |
|---|---|---|---|---|
| 0 | n | low | "кутъ … especially the women's corner by the stove": overstated (that is the бабий кут) | "a corner of the hut, most often the one by the stove" |
| 1 | i | low | "hangs herself" for past «удавилась»; unit 4 has "has hanged herself" | "has hanged herself", as in unit 4 |
| 1 | n | low | возрыдать is perfective, so возрыдаетъ is formally future; not said | added that it is perfective but in the list does the work of a present |
| 2 | n | medium | unsourced "often a widow of the clergy" (просвирня) | cut; the note keeps only what the word means |
| 3 | n | low | "repeated word for word": it is not quite (яичко и разбилось, Я, старикъ, плачу) | "almost word for word" |
| 5 | l | low | "threw-about" for побросала did not match `i` "flung them away" or unit 6 `l` "threw-away" | "threw-away" |
| 6 | n | medium | "дьячокъ is the lowest of the church servants … and rings the bells": rank claim and duty stated as fact (the пономарь rang the bells) | "a church clerk or sexton, one of the minor church servants, who reads and sings at the services; in a village church he might well ring the bells too" |
| 10, 13 | l | high | «Яичко прилома̀ла / приломала» was rendered "The little-egg broke!", making the egg the subject; the mouse is the subject (feminine verb) and яичко the object | "The little-egg [she] cracked!" |
| 10, 13 | i | medium | same line, "And the egg was cracked!" | "And cracked the egg!" |
| 10 | n | low | to support the above | added: «Яичко прилома̀ла» is '[she] cracked the egg', the mouse still the subject |
| 11 | n | low | строй called "a northern word"; the footnote cites a regional dictionary, not a region | "a regional word" |
| 11 | n | low | "скрыпѣть is an old spelling of скрипѣть" contradicts the `mt`, which (rightly) keeps скрыпеть: ы/и is a different vowel, not a spelling | "an old, colloquial form … (a different vowel, not just a spelling, so the modern line keeps it)" |
| 19 | n | high | unsourced "A. Kharitonov sent Afanasyev a number of northern tales" | cut; replaced by what the book shows: the same name stands under Рѣпка (no. 34) in this part |

## Checked and left as they are (findings refused, with reasons)

- **Emendations**: units 1 (stop after удавилась), 3 (нестро → пестро), 13 (задворенкѣ. → ,), 14 (побуту́сились. → ,): each note opens with the required sentence. Right. The «b.» label is kept as printed, no emendation, as in terem-mukhi and morozko.
- **Footnotes**: 1 (variant from Voronezh province) in unit 1; 2 дупёлко in unit 10; 3 строй and 4 побутусились in unit 11: each at its first (marked) occurrence, attributed. The note of unit 1 quotes the footnote's «Дѣдъ билъ» without the doubtful semicolon and says so in brackets. Kept.
- «курочка-татарушка»: the note already hedges ("why Tatar is not clear"). Kept.
- «удавилась» 'hanged herself', the priest tearing the books: register kept, nothing softened.
- матушка as the address to a priest's wife, ушатъ with its two 'ears' for a carrying pole: plain dictionary facts. Kept.
- In variant a the refrain is the tale's own; none of it is the familiar English Ryaba text (that tale is only in footnote 1, translated from the Russian here).

## Owner questions

- gloss.json was not yet written when this review was done; its parses still need checking before the build.


## Pass 2 — glossary (2026-12-09)

Every entry of `gloss.json` checked against each use of its key in `units.json` (lemma, stress, meaning, case/number, aspect/tense). Edits by script (`/tmp/agc/fix.py`); no `t` touched. `__broaden__` entries rebuilt as a chain in build order (repka → lisa-i-zhuravl → kurochka → terem-mukhi → morozko-a → morozko-b → vasilisa-prekrasnaya-a → vasilisa-prekrasnaya-b): each part's broaden is the entry exactly as it stands after the earlier parts are built, + " · " + only the reading this part adds (the build overwrites with the broaden value, so an unchained broaden would silently drop earlier readings). Simulated build of all eight parts in order (the build's own code, pointed at a scratch copy of the glossary and stories.json): every token covered, no redefinition, every entry under 260 characters.

| form | severity | what | done |
|---|---|---|---|
| прилома̀ла, приломала, приломали | major | lemma приломи́ть: these are past forms of прилома́ть (приломить gives приломила) | прилома́ть (dial.) |
| побросала | minor | stress побро́сать | поброса́ть |
| разметала, разметалъ | minor | stress разме́тать | размета́ть |
| старики | minor | headword in the plural | стари́к; pl. old folk |
| колокола | minor | headword колокол without stress | ко́локол |
| вернула | minor (doubtful settled) | flagged doubtful ‘flick’; хвостомъ вернула is dialect вернуть = вертнуть ‘give a twist, swing’ | settled; usual sense noted |
| b | minor | entry form; the label is read б (mt override b→б) | "б — label of a tale’s second variant (the print uses a Latin-looking letter)" |
| у (broaden) | major (build) | broadened from the base entry, but lisa-i-zhuravl (built first) already adds the same reading: the broaden did not start from the entry as it stands | dropped; lisa's entry covers «у нихъ была», «есть у насъ» |
| а (broaden) | major (build) | rebased on repka's broaden (initial) | label of a first variant appended |
| ворота (broaden) | minor | merged into the one nom. pl. reading the later parts also need | done |
| курочка-татарушка, задворенкѣ, дупёлко, строй, побутусились / побуту́сились | — | doubtful in the draft; the grammar does not settle the sense | kept "doubtful" |
