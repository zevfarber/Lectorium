# Review: vasilisa-prekrasnaya-a (64 units), 2026-12-09

Adversarial reviewer, two passes. All edits were made in place by script (`/tmp/ar5/edit.py` plus a second-pass patch).
The script checks that `t` is unchanged and keeps the file's JSON layout. Severity: **major** means wrong grammar,
a wrong claim or a published echo; **minor** means accuracy or clarity; **style** means wording only.

## Changes

| unit | field | sev | what | done |
|---|---|---|---|---|
| 9 | n | major | The note called однолѣтокъ a "genitive plural (after двухъ)". It is in apposition to «своихъ двухъ дочерей»: animate accusative plural, with the form of the genitive. | Rewritten. |
| 9 | l | minor | «стало быть» was given as "so to-be", which is meaningless. | Now "it-follows". |
| 10 | l | minor | "not found" reads as a participle. | Now "did-not find". |
| 14 | n | minor | The note said "the name she goes by for the rest of the tale", but кукла returns (units 37, 61, 63). | Now "mostly … (кукла returns now and then)". |
| 15 | i | minor | «Безъ этого» ("without this", meaning the help) was rendered "Without her". | Now "Without that". |
| 24 | n | minor | The case of меньшой was not explained (feminine genitive after the negated verb; the accusative would be меньшую). | Added. |
| 29 | l | minor | "one made lace to-weave" reads as "one girl made lace". | Now "one she-made lace to-weave". |
| 30 | n | major | The note said "всѣмъ with ѣ [is] the plural". In the old spelling всѣмъ is also the instrumental singular; всемъ is the prepositional singular. | Corrected. |
| 45 | i | major (echo) | "The fence around the house was made of human bones, and on the fence stood…" is close to a familiar published opening of this description, and "stood" undersold торчатъ. | Rebuilt: "Round the house ran a fence of human bones, and stuck up along the fence were human skulls, with eyes in them;". The rest (for gateposts / for bolts / for a lock) is kept: it follows вмѣсто. |
| 45 | n | minor | "set after the noun" was too general: «человѣчьихъ костей» in the same unit stands before its noun. | Narrowed. |
| 50 | i | major (echo) | The mortar formula "rides in a mortar, drives it on with the pestle, and sweeps away her track with a broom" is the familiar English wording. | Rebuilt in the Russian order: "in a mortar she rides, with the pestle she urges it on, with the broom she sweeps her trail away." **Shared formula: see below.** |
| 50 | n | major | The note called ѣдетъ / погоняетъ / заметаетъ a rhyme. Only the last two rhyme (е́детъ does not). | Corrected. |
| 51 | i | major (echo) | "There's a smell of Russian here" is close to the familiar renderings. | Now "Phoo, phoo! It smells of Russian breath! Who is here?" (духъ is 'smell, breath', as the note says; «кто здѣсь?» means 'who is here'). |
| 54 | n | minor | The note called вороты "a folk plural of ворота", but ворота is itself plural. | Now "a folk form of ворота 'gate', itself a plural". |
| 59 | l | minor | «уѣду» is a perfective future. | Now "I will-ride-away". |
| 59 | n | major (conventions) | The footnote was cut: «ягель» was dropped from the gloss and the citation was paraphrased, and the note did not say that the footnote glosses черну́ха, not чернушка. | Now gives the footnote whole as printed, attributed "Afanasyev's own footnote:", with the translation "chernukha: yagel, a kind of wild field pea". It says that чернушка is the diminutive and that ягель (now 'reindeer moss') is left untranslated. |
| 61 | l | minor | «залилась слезами» was "poured-out in-tears". | Now "flooded-herself with-tears", matching the note. |
| 62 | l | minor | «исполню» is a perfective future, and всего is genitive. | Now "if of-all not I-will-fulfil". |
| 63 | i | major (echo) | "Eat your supper, say your prayers, and lie down to sleep" is a near-verbatim echo of a familiar published line. | Now "Have your supper, say a prayer, and lie down to sleep: the morning is wiser than the evening." The proverb is kept identical to part b, unit 19. |

## Checked and passed
- **Emendations.** Unit 42 (бѣлей→бѣлой) and unit 55 (занерлось→заперлось): `t` carries the reading, and `n` opens exactly "The print has «X», a misprint for «Y», corrected here."
- **Footnote placement.** The footnote sits in unit 59, the first unit with чернушки.
- **mt-overrides.** Every override this tale uses is correct: ее/ея/нея→её/неё, онѣ→они, все→всё (in the 1860 spelling все is never the plural, which is всѣ), всемъ→всём, нашелъ, идетъ, бѣлье, житье, меду→мёду, черной/черномъ, тяжелую, тремъ, напередъ, огнемъ, днемъ, даетъ, запрется→запрётся, бѣлаго/прежняго, послѣднія/вечернія/широкія, разсвѣтать, какъ-бы, какъ-же, ужь, еще. No values were changed.
- **Fixed renderings shared with part b.** Baba Yaga; Vasilisa the Fair; granny (бабушка); black-seed (чернушка); "the morning is wiser than the evening"; the white, red and black horsemen.
- **Nothing softened.** The eating of people, the beatings, and the bones and skulls are all rendered in full.

## Refused / left as drafted
- **The doll's charm** "Here, little doll, have a bite, and hear my trouble!" (units 17, 37, 62). It is not a familiar wording, and it is consistent across the three units. Kept.
- **"stood rooted to the spot"** (unit 46) and **"the morning is wiser than the evening"** (unit 63). These are stock English idioms, or the plain literal rendering, not a translator's distinctive wording. Kept.
- **«не смотря на то»** (unit 12) and **«За то»** (unit 16). These are joined in modern spelling (несмотря, зато), but `mt` works per token and cannot join two printed tokens. The notes give the modern forms. Left as is.

## Owner questions
1. **Shared formula changed (mortar).** Part b, unit 3 currently has "she drives it on with the pestle, and sweeps away her track with a broom". To stay identical with part a, unit 50, it should read "with the pestle she urges it on, with the broom she sweeps her trail away". I did not edit part b. Part b's reviewer or the owner must align it before the build.
2. **«сестры» (unit 11, nominative plural) has no override.** Its modern spelling is сёстры, but `mt` will give сестры. A global key «сестры»→«сёстры» would be wrong for the genitive singular (сестры́) in other tales; morozko-a has the same nominative plural. `mt-overrides.json` is context-free, so I added nothing. Should overrides allow a per-tale or per-unit key?


## Pass 2 — glossary (2026-12-09)

Every entry of `gloss.json` checked against each use of its key in `units.json` (lemma, stress, meaning, case/number, aspect/tense). Edits by script (`/tmp/agc/fix.py`); no `t` touched. `__broaden__` entries rebuilt as a chain in build order (repka → lisa-i-zhuravl → kurochka → terem-mukhi → morozko-a → morozko-b → vasilisa-prekrasnaya-a → vasilisa-prekrasnaya-b): each part's broaden is the entry exactly as it stands after the earlier parts are built, + " · " + only the reading this part adds (the build overwrites with the broaden value, so an unchained broaden would silently drop earlier readings). Simulated build of all eight parts in order (the build's own code, pointed at a scratch copy of the glossary and stories.json): every token covered, no redefinition, every entry under 260 characters.

| form | severity | what | done |
|---|---|---|---|
| ступѣ | minor | stress ступа́ / в ступе́ | сту́па, в сту́пе |
| пестомъ | minor | "modern пе́стом": пест is end-stressed (пестом) | corrected |
| хрустѣли | major | lemma хруста́ть | хрусте́ть |
| оборотилась | major | lemma оберну́ться for a form of обороти́ться | обороти́ться (folk/older for оберну́ться) |
| станется | minor | lemma стать | ста́ться |
| кружева, кружево | minor | headword stress кружево́ | кру́жево, pl. кружева́ |
| меньшой | minor | "acc. sg. fem.": after the negated не выдамъ it is gen. sg. fem. | corrected |
| обѣ | minor | headword обе́ | о́бе (masc. о́ба) |
| погреба, ужаса, раздала, зажгла, залилась | minor | wrong or missing stress (погреба́, ужас …) | по́греба, у́жас, разда́ть, заже́чь, зали́ться |
| чернушки | minor | ‘nigella, cockle’ — Afanasyev's own footnote says a wild field pea | follows the footnote |
| мудренѣй | minor | headword мудрене́е and a stray gloss ‘it is a tricky thing’ | мудрёный, comparative |
| стало (broaden, new) | major (sense not covered) | «стало разсвѣтать», «стало быть», «дѣло не стало» were glossed under стала (another key); стало (terem) had only ‘become’ | moved to a broaden of стало |
| стала (broaden) | major (build) | rebased on terem's broaden; only ‘stood’ added | done |
| всѣхъ, то (broaden, new) | minor | «больше всѣхъ», «у всѣхъ» (gen. pl.); «а не то», «то и дѣло» not covered by earlier entries | broadened |
| за, по, на, себѣ (broaden) | major (build) | started from the base entry; rebased, merged, shortened | done |
| ворота (broaden) | major (build) | duplicate of kurochka's nom. pl. reading | dropped (covered) |
