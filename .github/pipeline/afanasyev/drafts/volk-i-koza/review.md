# Review: volk-i-koza (Волкъ и коза), adversarial, two passes, 2026-12-09

Checked: every `t` is a cut of `afa_lib.emended('volk-i-koza')` (no emendations for this tale); `l` word by word (case, aspect, tense, particles); `l` against `i`; every grammatical claim in `n`; the two footnotes; the `mt` of every token with `mt-add.json` merged (запоетъ→запоёт, подошелъ→подошёл, придетъ→придёт, уйдетъ→уйдёт: all right; поетъ, ушелъ, пойдемъ, еще, все→всё already global and right here, все being neuter 'all/everything' each time; поѣлъ, улѣзъ, переберётъ (printed ё), козлёночекъ (printed ё) need nothing). House renderings: кумъ/кума "kinsman/kinswoman" applied; Жила-была "Once there lived" applied. No published translation was opened or recalled; the song and the lament were checked for echoes and are built from the Russian.

Scan checked (PDF pp. 62 and 64, 200 dpi, /tmp/rev-vs/): footnote 2's marker stands after the closing » of the goat's first song (p. 57), so the variant belongs with the whole song, unit 2: the drafter's placement is right (it is the first and only unit holding «землю» before the marker, and the variant replaces the song, not the word). The collector's line prints «г. А. Гуськовымъ» plainly, as transcribed.

## Changes (all by script, `t` untouched)

| unit | field | severity | what | done |
|---|---|---|---|---|
| 14 | n | medium | "accusative дѣтища, like the genitive, since it is a living being": untrue as stated, a neuter singular does not take the animate accusative in standard Russian (одно дѣтище) | the note now says the accusative is shaped like the genitive as for a living masculine noun; дѣтище is neuter, and the tale treats it as animate because it names a child |
| 14 | l | medium | "found one little-child": дѣтище is not a diminutive, and `l` shows diminutives with little- | "found one offspring" |
| 23 | n | low | "the four infinitives rhyme": жить does not rhyme with the three in -вать | "the three infinitives in -вать (поживать, наживать, избывать) rhyme" |
| 1 | n | low | «корму» as "the 'some' of food": after искать the genitive is the verb's own case, the -у is the partitive ending | "искать takes the genitive here, and корму is the genitive of кормъ in -у, the ending used for food and other stuff" |
| 9 | n | low | "the kids use the country name": the sentence is the narrator's report, not the kids' words | "the tale slips into the country name here, in the kids' report" |
| 0 | n | low | footnote 1 «См. II-й, № 4» glossed "another telling printed earlier": what Part II no. 4 is cannot be checked from this scan | "a cross-reference to a related tale in the second part of the collection" |
| 19 | l | low | таки missing from `l` («довольно таки огня») | "still enough indeed of-fire" |
| 10 | i | low | "begged to be let in in a thick voice" (in in) | "begged in a thick voice to be let in" |

## Drafter's doubts, settled

- Unmarked шелковую, студеную (units 8, 11): no ё, as drafted. The only stress the tale gives these words is the printer's mark on the ending (шелкову̀ю, студену̀ю, unit 2): the song's folk stress, under which the е of шелк-/студ- is unstressed and no ё is said. The repetitions are the same song and are read the same way; a global override шелковую→шёлковую would also be wrong for this tale. Left; unit 8's note already says the print marks no stresses this time.
- А./К. Гуськовъ: the scan has А. here, and lisichka-sestrichka-d (variant з) has К.; keep А. as printed, no emendation (one initial may be a misprint, but which cannot be told from the book). The note's cross-reference to K. Guskov is accurate (variant з, Saratov) and neutral. Kept.
- Footnote placement on «землю»: right; see the scan check above.

## Checked and left as they are (findings refused, with reasons)

- `l` for бирюкъ is "the wolf": the note explains the dialect word; a hybrid like "wolf-biryuk" would be gibberish. Kept.
- «копытечка» (unit 8) beside «копытичка» elsewhere: a spelling variant of the unstressed vowel, not a clear misprint; kept as printed with the drafter's note, not added to emend.json (a doubtful reading is not a misprint).
- «станетъ проситься» rendered "will-start to-beg" in `l`: стать here is close to a future auxiliary, but the literal line is entitled to show the verb; `i` gives the sense. Kept.
- The reading that the wolf's first song resembles the footnote variant (unit 5 note): true (вы, дѣтушки! вы, батюшки! … ваша мать пришла, молока принесла, полны копытцы водицы). Kept.
- "gruff" added in unit 5 `i` for толстымъ: fair colour for a толстый голосъ, which the note explains. Kept.
- «сдѣлаю» "would I (ever) do" for a perfective future in an indignant question: right. «неужли таки» notes right.
- Saratov "on the lower Volga, in the south-east": acceptable for a reader's note. Kept.

## For the glosser / build

- The initial «А.» (unit 24) will meet the existing glossary key for the conjunction а; it needs a "__broaden__" for the initial (the existing «к» entry is pinned to "г. К. Гуськовымъ"; the А. reading should be general).
- titleEn "The Wolf and the Goat" matches parts.json.

## Pass 2 — glossary

Checked every new entry against every occurrence in the four tales, and every published entry this tale uses. Merge simulated by script (/tmp/gc4/work/sim.py, build_afanasyev.py's own rules) in build order volk-i-koza → snegurushka-i-lisa → kot-i-lisa → lisa-i-petukh onto the published afanasyev-glossary.json: no key redefined, every `__broaden__` key exists and begins with the then-current entry + " · " (то chains kot-i-lisa → lisa-i-petukh), every token (`afa_lib.tokens`/`word_key`) of each tale covered at its own part, every entry has " — " and is ≤260 characters, no straight apostrophes. Backups of the glosser's files: /tmp/gc4/<id>/gloss.json.

Corrected (new entries): отопритеся (lemma was a non-existent отоприться → отпере́ться); покормитъ (modern поко́рмит, stress added); шелковую, студеную (no longer "modern шёлковую/студёную" flat: standard form given, with the song's folk stress, matching the review's mt decision); улѣзъ (stress уле́зть); одного (not "masc.": here it agrees with neuter дѣтище; now gen. sg. masc./neut., animate acc.); дѣтища (stress **де́тище**, not дети́ще; parse made general); великимъ (masc./neut.).
Removed: the `__broaden__` for а: the published entry already has "an initial in a name", which covers А. Гуськовъ.
Broadened (published entries that did not cover this tale): **яму** (published only as dialect ему; here acc. of я́ма 'pit', three times); **оттуда** (published with a Ukrainian lemma звідти; here plain Russian отту́да); мать (nom.), своей (prep.), того (animate acc.), только ('as soon as', только что, только было), гуськовымъ (entry pinned to a footnote).
Doubts settled: бирюкъ бирю́к, кручиной кручи́на, отворено отворено́ (all right as drafted); дѣтище is де́тище (fixed). Known gap: таки and постучался are defined here and cover kot-i-lisa (на самую таки макушку; постучался) — verified.
