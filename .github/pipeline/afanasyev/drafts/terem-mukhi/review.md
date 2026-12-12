# terem-mukhi: review (adversarial reviewer, 2026-12-09)

Two passes over all 63 units against `source/terem-mukhi.txt` (emended), `emend.json`, `mt-overrides.json`,
`conventions.md` and the pilot `drafts/kolobok/units.json`. Edits made by script (`/tmp/ar2/edit1.py`,
`edit2.py`); `t` unchanged (checked: the units' `t` joined equals the emended source exactly). No published
translation consulted.

## Changes

| unit | field | severity | what | done |
|---|---|---|---|---|
| 17 | n | major | "Eight have moved in; the ninth…" clashed with unit 18's "nine names long" (nine are inside: the fly plus eight visitors) | "Eight visitors have moved in with the fly; the ninth is too big…" |
| 13 | n | major | Second emendation (missing closing » after «высоко́мъ?») was not given in the convention's form | Now two sentences, each "The print has «X», a misprint for «Y», corrected here." |
| 25, 30, 35, 40, 45, 49, 54 | i | minor | "came … and knocks" in one clause with one subject is not real English | "… and knocked:" (the lively present stays in `l` and in unit 59, where it has its own clause) |
| 25, 30, 35, 40, 45, 49, 54, 59 | l | minor | хоромы/хоромахъ/эти хоромы are plural, and `l` pairs them with the plural "high-ones"; `l` had singular "mansion", "this mansion" | `l`: "in the mansions", "about these mansions", "barely the mansions alive" (the note already explains the plural-only noun; `i` keeps "mansion") |
| 0 | n | minor | "every newcomer has a rhyming nickname joined by a hyphen": not true of the mosquito or the fox | "most newcomers have a rhyming nickname, joined by a hyphen," |
| 0 | n | minor | "(Latin letters)": the log and the other drafts say "Latin-looking" | "in letters that look Latin; … the voice reads them as Russian а, б" |
| 3, 17 | n | minor | "the gnat" where `l`, `i` and every other note say mosquito | "the mosquito" |
| 6 | n | minor | "each lodger names herself with her own «я»" (the mosquito is masculine) | "itself … its own" |
| 5 | n | minor | "the folk spelling you met in сѣрой волкъ": the reader of this tale may not have met it | "the folk spelling of сѣрой волкъ ‘grey wolf’ in other tales" |
| 7 | n | minor (hedge) | "тютюрю́шечка has no dictionary meaning": unsourced | "has, as far as we know, no dictionary meaning" |
| 13 | n | minor (hedge) | заюшко "a northern … form": unsourced | "an affectionate folk form of заяцъ" |
| 21 | n | minor (hedge) | "The northern words of the tale (заюшко, кустышко) fit the place": unsourced | "Forms like заюшко and кустышко may reflect the folk speech of the North." |
| 22 | n | minor (hedge) | "he is a potter carting his wares": the text says only a peasant with pots | "perhaps a potter, or a man taking pots to market." |
| about | about | minor (hedge) | "a jug lost from a potter’s cart" | "a jug lost from a peasant’s cart of pots" |
| 32 | n | minor (hedge) | хмыстень "a rare northern word": variant b has no place line | "a rare regional word" |
| 59 | n | minor (hedge) | Спозналъ "a regional word" | "a colloquial or regional word" |
| mt-overrides.json | "a" | minor | The variant label «a.» is a Latin-looking letter with no override, so `mt`/`say` kept a Latin "a" (morozko-b's drafter had added "b" → "б"; morozko-a has the same Latin "a") | Added `"a": "а"` (Cyrillic); `afa_lib.modern('a')` now gives а. Only this key touched. |

## Checked and left as drafted

- Emendations, all six: units 9, 11, 13 (×2), 31, 59. Units 9, 31, 59 insert a short aside ("without its
  question mark", "with н for п", "with в for д") between «X» and "a misprint for": kept, since the pilot
  does the same (kolobok: «раэокъ», with э for з).
- Afanasyev's footnotes 1–6: 1 (title, See Part III no. 16) in unit 0; 2 попрядуха in unit 3; 3 ящерка in
  unit 9 (first unit holding the word); 4 хмыстень/балагта in unit 37 (the marker is on балагта; unit 32
  points ahead to it); 5 свертень in unit 42; 6 хапъ in unit 56. All attributed, translations checked
  against the source lines. Unit 37 expands the abbreviated dictionary title inside the quotation;
  acceptable in a translation.
- Nicknames: `i` and `l` renderings are the same in every round of each variant (checked by script):
  a: Fly Woe-and-Sigh, Louse Creep-and-Crawl, Flea Hop-and-Leap, Mosquito Long-Legs, Mousie
  Tittle-Tousie, Lizard Scritchy-Scratchy, Fox Patrikeyevna, Little Hare from-under-the-Bush, Great Big
  Wolf, Great Grey Tail, Bear Thick-Legs, Whack-and-Smack; b: Fly Hum-and-Buzz, Mosquito
  Squeak-and-Whine, Snatch-from-round-the-Corner, Babble-on-the-Water, Swerve-in-the-Field,
  Beauty-of-the-Field, Bow-Wow, Snap-from-the-Bushes, the Crushing Weight of the Woods. The printed
  irregularities (no hyphen in units 16, 41; spaced dash in unit 10) are mirrored in `l` and noted.
- Grammar notes verified: терему locative -у; пришла/пришелъ by gender (louse, flea, mouse, lizard, fox
  / mosquito, hare, wolf, bear: correct); заюшко masculine; изъ-подъ/изъ-за + genitive; волчище (к→ч);
  всѣмъ dative; лапой instrumental; по + dative of a blow; Записана short passive participle, fem.;
  Харитоновымъ instrumental of agent; горшками instr. pl.; въ кувшинъ acc. vs въ немъ prep.; стать +
  inf.; трое/четверо/пятеро collective; ихъ genitive; живы short pl.; всѣхъ animate acc.; раз-, при-,
  за-, в- prefixes. All true of the forms here.
- `mt` for every token checked (`afa_lib.modern`): overrides used here (пришелъ, живетъ, немъ, вдвоемъ,
  еще, b, and now a) are right; долгоногой/толстоногой rightly not normalised; всѣ → все (plural) right;
  хмыстѐнь → хмысте́нь, гнётъ/подгнётышъ keep the printed ё.
- Patrikeyevna note (14th-century prince) is hedged ("not certain; often linked"); Kharitonov hedged
  ("evidently"; "we know little more"). Kept.
- Echo check: the refrains ("Who, who, who lives in the tower? Who, who, who lives up high?"; "Who lives in
  the mansion, who lives in the lofty halls?") and the bear's rhyme are plain and not distinctive. Kept.
- Unit 59 `i` keeps "got wind … ; he comes and knocks": the present has its own clause there, as in the
  Russian.

## Refused / not changed

- Unit 1 note "as in the rest of this edition" (dash for one speaker, «» for the other): loose but
  harmless, and the pilot says the same; kept.
- Unit 24 `l` "Day lives, another lives": subject dropped as in the Russian (pilot style); kept.

## Questions for the owner

- свертень: stress and spelling unknown to us (свертень or свёртень?). Left as the rules give it
  (свертень, no ё); if a dictionary shows свёртень, add an override.
- titleEn "The Fly's Tower": the tale type is famous in English as "Teremok"; the printed title is not
  Теремокъ, so no bracketed name was added. Owner may prefer "The Fly's Tower (Teremok)".


## Pass 2 — glossary (2026-12-09)

Every entry of `gloss.json` checked against each use of its key in `units.json` (lemma, stress, meaning, case/number, aspect/tense). Edits by script (`/tmp/agc/fix.py`); no `t` touched. `__broaden__` entries rebuilt as a chain in build order (repka → lisa-i-zhuravl → kurochka → terem-mukhi → morozko-a → morozko-b → vasilisa-prekrasnaya-a → vasilisa-prekrasnaya-b): each part's broaden is the entry exactly as it stands after the earlier parts are built, + " · " + only the reading this part adds (the build overwrites with the broaden value, so an unchained broaden would silently drop earlier readings). Simulated build of all eight parts in order (the build's own code, pointed at a scratch copy of the glossary and stories.json): every token covered, no redefinition, every entry under 260 characters.

| form | severity | what | done |
|---|---|---|---|
| вошь-поползуха | minor | second headword given as ползу́ха | поползу́ха |
| хмыстень, хмыстѐнь | minor | stress хмы́стень contradicts the print's хмыстѐнь; the unmarked form was said to be "printed with a grave" | хмысте́нь in both; grave mentioned only for хмыстѐнь; still doubtful in sense |
| подгнётышъ | minor | headword подгнёт is another word | подгнётыш; still doubtful |
| a | minor | entry form (label of the first variant, Latin-looking a) | "а — label of a tale’s first variant (the print uses a Latin-looking letter)" |
| стала (broaden) | minor | first link of the стала chain | kept, wording tidied |
| свертень, балагта, подгнётышъ, хмыстень | — | nicknames not established | kept "doubtful" |
