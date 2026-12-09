# Review: vasilisa-prekrasnaya-b (Василиса прекрасная, part 2), adversarial, two passes, 2026-12-09

Checked: `t` against `afa_lib.emended('vasilisa-prekrasnaya-b')` (identical apart from whitespace between units; 82 units); `l` word by word (case, aspect, tense, particles); `l` against `i`; every grammatical claim in `n`; the four emendations; the `mt` of every token; the shared formulas against part 1 (`drafts/vasilisa-prekrasnaya-a/units.json`); `about`. No published translation was opened.

Overrides used here, all checked right: ее/ея/нея/нее→её/неё, онѣ→они, мое→моё, все→всё (every «все» in this half is neuter singular ‘everything’ or adverbial ‘all the time’; the plural is printed всѣ, so the key is safe), всемъ→всём («во всемъ», «объ всемъ»: singular), еще→ещё, черной/черный→чёрной/чёрный, темная→тёмная, трехъ→трёх, зернышку→зёрнышку, пріемыша→приёмыша, ждетъ/живетъ/ведетъ/идетъ/вошелъ/сошьетъ/берется/житье (ё), самаго/хорошаго/лучшаго/другаго (-ого/-его), послѣднія/бѣлыя/царскія (-ие/-ые), разсвѣло/разсердиться/разсказали/разсказала/разстанусь (рас-), что-жъ/сама-жъ (что ж, сама ж), кой-о-чемъ→кой о чём, ужь→уж. Every other token goes by the rules; no token needing ё was found without an override. No change to `mt-overrides.json`.

## Changes (all by script, `t` untouched)

| unit | field | severity | what | done |
|---|---|---|---|---|
| 0 | l | low | «выглянула въ окно» glossed "looked-out into the window": въ окно with выглянуть is out through it | "looked-out through the window" |
| 0 | i | low | past «мелькнулъ … разсвѣло» rendered in the present ("flashes past, and it is broad day"); «выглянула» (perfective) rendered "was … looking out" | "was already up, and she looked out of the window: the eyes in the skulls are going out; now the white horseman flashed by, and it was full daylight" (the one Russian present, потухаютъ, stays present) |
| 1 | i | low | явилась ‘appeared’ rendered "stood" | "and before her appeared the mortar" |
| 6 | i | low | «Ахъ ты, избавительница моя!» is an exclamatory address, not a statement ("Oh, you are my deliverer!") | "Oh, you deliverer of mine!" |
| 15, 21 | i | medium | the summons «вѣрные мои слуги, сердечные други» as "My faithful servants, my heart’s friends" reads like a familiar English version of this famous line (echo rule) | rebuilt from the Russian: "Faithful servants of mine, my bosom friends" (сердечный другъ ≈ bosom friend), identical in both units |
| 28 | i | low | «день мой ясной» "my bright day": the trio of answers is the most quoted passage of the tale; ясный is ‘clear’ | "That is my clear day!" (red sun, dark night kept: they are the bare words) |
| 32 | n | medium | "the dawn, the sun and the night all serve the witch": the white rider is the day («день мой ясной»), not the dawn | "the day, the sun and the night" |
| 36 | n | low | "the old saying turns literal": it does not (nobody carries rubbish); the menace is in the next clause | "In the witch’s mouth it is a warning, and the next words say what she does with the curious." |
| 44 | n | low | "understood from the first half" is ambiguous in a two-part tale | "understood from the first command" |
| 48 | n | medium | "жечь is transitive here: the eyes burn them": false of this form, «такъ и жгутъ» has no object | "жгутъ ‘(they) burn’, from жечь, stands here without an object: the eyes simply burn, and the next sentence shows what they burn" |
| 49 | i | low | «сожгло ихъ въ уголь» as "burned them all to cinders": "all" added, «въ уголь» is ‘to coal’; also a common English phrasing | "by morning it had burned them clean down to charcoal" (not softened: completely, to charcoal) |
| 49 | n | low | to match | "‘to coal’, to charcoal" |
| 53 | n | medium | "-то on сдѣлать-то adds ‘even, so much as’": the ‘even’ is the и of «и сдѣлать-то»; -то only gives weight | "«и сдѣлать-то» ‘even to make one’: и means ‘even’ here, and -то gives the verb weight" |
| 54 | l | low | «та и говоритъ» "that-one also says": this и is the narrative ‘and so, then’, not ‘also’ | "that-one then says" |
| 61 | l | low | "Your tsarish majesty": out of line with "tsar’s" for царскій in units 59, 75, 76 | "Your tsar’s majesty" |
| 66 | n | low | "вскроили … an older form of выкроили": not a form of that verb but a separate (old, folk) verb | "an old, folk verb where the standard language says выкроили" |
| 70 | i | low | «Воротилась … домой» ‘came back home’ rendered "went home" | "went back home" |

No shared formula was changed. The ones shared with part 1 were checked identical: Baba Yaga’s «пестомъ погоняетъ, помеломъ слѣдъ заметаетъ» (`l` "with-the-pestle drives-on, with-the-broom the track sweeps-away"; `i` "drives it on with the pestle, and sweeps away her track with a broom"); «утро … мудренѣе» "the morning is wiser than the evening"; «молись Богу да ложись спать» "say your prayers, and lie down to sleep"; куколка "little doll"; бабушка "granny"; горница "room"; поѣла `l` "ate-a-little"; -ка "-come-on"; Василиса прекрасная "Vasilisa the Fair". The summons in 15/21 occurs only in this half.

## Checked and left as they are (findings refused, with reasons)

- **Emendations**: units 31 (котоый → который), 43 (себѣ. ужь → себѣ, ужь), 48 (черена → черепа), 73 (окиомъ → окномъ): `t` carries the reading, and each `n` opens with "The print has «X», a misprint for «Y», corrected here." Right.
- **Not emended, rightly**: «замо́къ пошла» (no comma; unit 50 note says it is kept as printed), «по конецъ», «вздивовался», «вскроили», «объ всемъ», «мачиха» (folk forms, not misprints), «а́ вся» (doubtful accent, kept and noted).
- **No footnotes** in this half; the чернушка note (unit 5) refers back correctly to Afanasyev’s footnote in part 1 («родъ полеваго дикаго гороха» ‘a kind of wild field pea’).
- Cross-references checked against `source/vasilisa-prekrasnaya-a.txt`: «деревья трещали, сухіе листья хрустѣли» (unit 10), «вмѣстѣ съ родительскимъ благословеніемъ» (unit 38), «вытолкали Василису изъ горницы» (unit 40), «утро мудренѣй вечера» (unit 19: "another order … standard comparative"). All true.
- «со́ двора» (unit 3): the note’s "the stress jumps onto the preposition" is what the printer marks; kept.
- «Тѣ было прятаться» (unit 49) "было with a bare infinitive means an attempt that failed": right for this elliptical use. Kept.
- "My red sun", "my dark night", "Know too much, and you’ll soon grow old", "Don’t throw me away! Carry me to your stepmother!": these are the Russian word for word; no distinctive wording to remove. Kept.
- Nothing softened: the skulls on the fence, the witch eating the curious, the stepmother and daughters burned to charcoal, the father’s silence about them (unit 80 note) are all there.
- `i` mixes past and the lively present (units 8, 43, 52, 75) exactly where the Russian does. Kept.
- `mt`: «по вчерашнему» (modern по-вчерашнему) and «кой-о-чемъ» are tokens the override mechanism cannot join or split further; the notes give the modern form. Kept.

## Glossary (gloss.json): parses checked, not edited (brief says do not touch it)

Errors for the glosser or the owner to fix before the build:
- ранёшенько: headword "ра́нёшенько" carries two stress marks; should be ранёшенько.
- пары: "nom. pl." — after три it is the genitive singular (три па́ры).
- изволь: "here a gruff ‘just you …’" — Vasilisa is being respectful; it is ‘be pleased to, kindly’.
- дворомъ: "за дворомъ ‘outside in the yard’" — it is ‘outside the yard’ (as against во дворѣ).
- благословенныхъ: a Russian word "здесь" stands in the English parse ("здесь gen.").
- нитки: "acc. pl." — «вмѣсто нитки» is genitive singular after вмѣсто.
- такихъ: "‘no such looms’" — бердъ are reeds, not looms.
- царское: "‘Your Imperial Majesty’" while ваше has "‘Your Royal Majesty’"; pick one.
- лошадиной, безродной: "older -ой" — gen./dat. fem. -ой is the standard ending, not an old one (only the masc. nominative -ой of славной, царской, ясной is the folk spelling).
- состарѣешься: lemma соста́риться gives состаришься; this form belongs to состарѣть(ся) (‘grow old’, modern spelling состареть), the older verb.
- судьбѣ: "dat. sg." — after объ it is prepositional.
- диковинный: headword stress дико́винный contradicts its own "modern дикови́нный" (the standard is дикови́нный).
- мачиху: lemma stress мачи́ха doubtful (ма́чеха; dialect ма́чиха).
- бѣды: example "изъ бѣды" — the text has «отъ бѣды».
- одной: "homeless" for безродной — ‘without kin’.

## Owner questions

None blocking. Note for `conventions.md` at publication: house rendering of the summons «вѣрные мои слуги, сердечные други» = "Faithful servants of mine, my bosom friends" (`l` "faithful my servants, heartfelt friends").


## Pass 2 — glossary (2026-12-09)

Every entry of `gloss.json` checked against each use of its key in `units.json` (lemma, stress, meaning, case/number, aspect/tense). Edits by script (`/tmp/agc/fix.py`); no `t` touched. `__broaden__` entries rebuilt as a chain in build order (repka → lisa-i-zhuravl → kurochka → terem-mukhi → morozko-a → morozko-b → vasilisa-prekrasnaya-a → vasilisa-prekrasnaya-b): each part's broaden is the entry exactly as it stands after the earlier parts are built, + " · " + only the reading this part adds (the build overwrites with the broaden value, so an unchained broaden would silently drop earlier readings). Simulated build of all eight parts in order (the build's own code, pointed at a scratch copy of the glossary and stories.json): every token covered, no redefinition, every entry under 260 characters.

| form | severity | what | done |
|---|---|---|---|
| пары | major | "nom. pl.": after три it is the gen. sg. | corrected |
| изволь | major | "a gruff ‘just you …’": Vasilisa is being polite; изволь + inf. is ‘kindly, please’ | corrected |
| дворомъ | major | за дворомъ ‘outside in the yard’: it is ‘outside the yard’ (as against во дворѣ) | corrected |
| нитки | major | "acc. pl.": after вмѣсто it is gen. sg. | corrected |
| ранёшенько | minor | headword ра́нёшенько carried two stresses | ранёшенько |
| благословенныхъ | minor | Russian «здесь» inside the English parse | "gen. after не нужно" |
| состарѣешься | major | lemma соста́риться gives состаришься; this form belongs to the older состаре́ться | corrected |
| судьбѣ | major | "dat. sg.": after объ it is prepositional | prep. sg. |
| такихъ | minor | ‘no such looms’: бердо is the reed of a loom | ‘no such reeds’ |
| ваше, царское | minor | ‘Your Royal Majesty’ against ‘Your Imperial Majesty’ | both: ‘Your Majesty’, lit. ‘your tsar’s majesty’ (as `l` unit 61) |
| лошадиной, безродной | minor | "older -ой": -ой is the standard fem. gen./dat. ending | removed |
| царской, славной | minor | "older -ой = -ой" | folk -ой for masc. nom./acc. |
| одной | minor | ‘homeless’ for безродной, and two passages pinned | gen./dat. sg. fem.; безро́дный ‘without kin’ |
| диковинный | minor | headword дико́винный contradicts its own "modern дикови́нный" | дикови́нный |
| мачиху | minor | headword мачи́ха | ма́чеха (folk ма́чиха), as in morozko |
| бѣды | minor | example изъ бѣды; the text has отъ бѣды | corrected |
| черепъ, черепомъ, похаживаетъ | minor | headwords written with a Latin é / á | че́реп, поха́живать; черепъ: junk "modern gen. pl." removed |
| закрома, тотчасъ, погасъ, подлѣ, напрясть, соткать, соткала, порадовался | minor | headword or stress wrong (закро́ма as headword, тотчас, погасну́ть, подле́, unstressed) | закро́м, тотча́с, пога́снуть, по́дле, напря́сть, сотка́ть, пора́доваться |
| ясной | minor | ‘my bright day’; the units render ясный ‘clear’ | ‘my clear day’ |
| сдѣлать-то | minor | ‘even’ credited to -то | -то gives weight; и is ‘even’ (as the unit 53 note) |
| вскроили | minor | stated as plain ‘cut out’ | old folk verb for вы́кроить (as the unit 66 note) |
| дома, было, будетъ, всё, то, нѣтъ (broaden, new) | major (sense not covered) | «вѣрно дома» (adv. ‘at home’), «хотѣла было» (‘was about to’), «Будетъ съ меня» (‘enough’), «всё мои слуги», «если …, то», «Нѣтъ» (answer) were not covered by the earlier entries | broadened |
| по, на, за (broaden) | major (build) | started from the base entry; rebased on the chain, only new readings kept | done |
| себѣ, стала (broaden) | major (build) | readings already in the chain (живетъ себѣ, возьми себѣ; стала + inf.) | dropped |
| units 3 `i` | minor (consistency) | Baba Yaga's formula differed from part a unit 50 | "… rode out of the yard: with the pestle she urges it on, with the broom she sweeps her trail away." (`l` was already identical; no other occurrence in this half; `t` untouched). The pass-1 line above quoting the old `i` is superseded. |
