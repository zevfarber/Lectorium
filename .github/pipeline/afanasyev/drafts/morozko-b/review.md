# morozko-b: adversarial review (2026-12-09)

Reviewer read: runbook.md, conventions.md, drafts/kolobok/units.json, source/morozko-b.txt, emend.json
(no morozko-b entries: correct, there are no misprints to correct), mt-overrides.json, drafts/morozko-b/units.json,
drafts/morozko-a/units.json (consistency only, not edited). No published English translation was opened.
Edits made by script (/tmp/ar4/fix.py); `t` checked unchanged in every unit; the joined `t` matches
`afa_lib.emended('morozko-b')`. Two passes.

Severity: **major** = a false claim, a wrong rendering or a softening; **minor** = imprecision, consistency, wording.

## Changes

| unit | field | sev. | what | done |
|---|---|---|---|---|
| about | about | minor | "the stepmother’s own daughter does not" was vague about a killing (nothing softened) | → "comes home a cold body" |
| U0 | l | minor | сдѣлаетъ is perfective future, угождаетъ is a conative imperfective | "whatever she-will-do"; "however-much she-tries-to-please" |
| U0 | n | minor | "ни with a verb makes ‘-ever’": it is ни after что/какъ that does it | reworded |
| U1 | l | minor | the note (rightly) calls расходится perfective; `l` showed a present | "will-get-going" |
| U1 | n | minor | зубы чесать is idle chatter / wagging the tongue, not specifically "spiteful" | reworded |
| U2 | n | minor | "чтобы мои глаза ее не видали…" is a formula of riddance, not a curse | reworded |
| U3 | l | minor | затужилъ, заплакалъ are inceptive (the note says so); `l` showed plain past | "began-to-grieve, began-to-weep" |
| U3 | i | **major** | свалилъ ‘tipped/dumped’ was softened to "set her down" | "tipped her out onto a snowdrift" |
| U6 | n | minor | footnote 1 given only in English; the house form (morozko-a, kolobok) quotes Afanasyev’s Russian | Russian text of the footnote added before the English; attribution kept |
| U9 | n | major | "word for word … each time she answers the same way": the first round opens differently (Приходитъ Морозъ), and the third time her words are not given (Она его привѣтила) | "almost word for word"; twice in the same words, the third time only "she welcomed him" |
| U14 | l | minor | подарилъ = gave as a gift | "gave-as-a-gift" |
| U19, U21, U22 | i | minor | the dog’s refrain ("is coming home in gold and silver, and nobody will marry the old woman’s") rebuilt from the Russian as a sole-source precaution on the tale’s best-known refrain; also keeps въ златѣ, въ серебрѣ and the suitors (женихи) | "They’re bringing the old man’s daughter home in gold, in silver, and the old woman’s the suitors won’t have!" (U22, возьмутъ: "will never have") |
| U20, U29, U30 | i | minor | the same refrain in its other rounds, made consistent with the above | "the suitors will have"; "they’re bringing … in gold, in silver" |
| U20 | l | minor | `l` "to-the-old-man’s" against `i` "of the old man’s" | `l` "of-the-old-man’s" (l ↔ i) |
| U20 | n | minor | стариковой first appears here but was explained only at U29; "the diminutive is grimly fond" is interpretation, not grammar | case explained here (genitive; dative the same form); the opinion dropped |
| U27 | n | minor | "genitive after a negated verb of waiting": дождаться takes the genitive anyway | reworded |
| U27 | n | major | "her silence is the point": the text says only that he did not get kind words (хорошихъ рѣчей не дождалъ), not that she was silent | "does not report her words at all, only that they were not kind ones" |
| U28 | i | minor | лихихъ коней: "the fast horses" (no article in the Russian; лихой is ‘spirited, dashing’) | "the spirited horses" |
| U28 | n | minor | added: negated perfective imperatives (не повали, не оброни) are warnings | added |
| U29 | n | **major** | false: "со̀бачка … on the first syllable as today". Standard Russian is соба́чка; the print marks со́бачка, the teller’s own stress | corrected; says the voice reads the standard word |
| U31 | n | major | "the dialect infinitive встрѣть … with the standard встрѣчать in brackets" stated as certain; the bracket gives only the ending -чать, and встрѣть may be a clipped infinitive or a slip in the manuscript | rewritten, uncertainty admitted |
| U33 | n | minor | "accounts for хата and панья" stated as certain | "likely accounts" |

## Checked and left as drafted
- Every `l`/`i` unit by unit against the Russian. U10, U13, U18 and U26 have no note, which is fine.
- Footnote 2 (тукнуть: ‘Стукнуть, пришибить’) is in U7, the first unit with the word, and attributed. Footnote 1 is keyed
  to грѣшную; its first occurrence is U6 (not U10), and it is placed correctly there.
- No emendations for this tale; подожмала, дождалъ, кажный, мачиха are folk forms, not misprints, and the notes say so.
- Same formulas as in morozko-a: красная дѣвица/дѣвушка ‘fair maiden’, «Тепло-ль тебѣ, дѣвица? … красная?» = "Are you warm,
  maiden? … my fair one?" (as in A32), трескучій/трескунъ "crackling frost", the variant label (a./b. kept in `l` and `i`),
  the collector’s line "(Taken down in … province.)". Морозъ is ‘Frost’ here (b never says Морозко).
- "Frost Red-Nose" for Морозъ-красной носъ: a plain calque, kept as a house rendering (proposed for conventions.md).
- "rolling in clover" (U0, for какъ сыръ въ маслѣ купалась) is a stock English idiom, not an echo of a translation; the literal
  image is in `l` and the note. Kept.

## mt-overrides.json (this tale’s keys)
All checked against `afa_lib.modern` for every token in the tale: b→б, веселенькая→весёленькая, все→всё (all five uses here
are всё; the other tales’ uses were also checked and all are всё, including «на все село»), встрѣть(чать→встречать,
всякаго→всякого, ее/ея→её, идетъ→идёт, однѣ→одни, приданаго→приданого, пришелъ→пришёл, разсердился→рассердился, свое→своё,
то-же→то же, трясется→трясётся, тяжелой→тяжёлой, уймется→уймётся, умныя→умные. All correct; no missing keys
(высокой, красной, кажный, подожмала, растворилися, мачиха stay as they are, being grammar or dialect). **No change made.**

## gloss.json (second pass: parses checked; not edited, per instructions)
The glosser’s file appeared during the review. Findings for whoever finalizes it:
- **гостью**: lemma given as гость; гостью is the acc. sg. of **гостья** (fem.). Wrong lemma (major).
- **стариковой**: "dat. sg. fem. here"; the form is gen./dat./instr./prep. sg. fem., and the units read it as genitive
  (‘of the old man’s’). It should not be pinned to the dative, or to this passage.
- **курской**: the parse "ending -ой for -ая-prep -ой" is garbled; it is simply prep. sg. fem. of курскій.
- **видали**: lemma видеть, but the unit note (U2) says видать; the form is the past of видать (pair with слыхали → слыхать).
- **тукнуть**: stress тукну́ть is doubtful; by analogy with сту́кнуть it is likely ту́кнуть.
- **встрѣтьчать**: says "dialect встрѣть" as certain; it should match the hedged U31 note.
- **со̀бачка**: should say the print stresses со́бачка (standard соба́чка).
- **кажный**: "acc. sg. masc." is pinned to кажный день; better "nom./acc. sg. masc.". **расходится**: "here perf." is pinned to
  the passage. **то-же**: же here is the identity particle (‘the same’), not "emphatic".

## Refused / not changed
- The global override b→б (added by this tale’s drafter) is right for this tale: the source comment identifies the sort as a
  Latin-looking б. Kept. See question 1.
- sayNames stays empty: Морозъ is an ordinary word here, which the speech recogniser will hear as such.

## Questions for the owner
1. **b→б is global.** kurochka and terem-mukhi also print a Latin-looking «b.», so their mt/say become б on build, while
   terem-mukhi’s Latin «a.» has no override and will stay Latin "a" (morozko-a and kurochka print Cyrillic «а.»). Decided
   meanwhile: keep b→б; suggest adding "a"→"а" so the labels are treated alike.
2. **Stray bracket in mt/say.** The word splitter stops at "(" when a correction ends a word, so встрѣть(чать) gives
   mt "встречать)" (the same as скота(ину) → "скотину)" in morozko-a). Harmless for the voice, but the modern-spelling line
   shows a lone ")". Left as the house treatment.


## Pass 2 — glossary (2026-12-09)

Every entry of `gloss.json` checked against each use of its key in `units.json` (lemma, stress, meaning, case/number, aspect/tense). Edits by script (`/tmp/agc/fix.py`); no `t` touched. `__broaden__` entries rebuilt as a chain in build order (repka → lisa-i-zhuravl → kurochka → terem-mukhi → morozko-a → morozko-b → vasilisa-prekrasnaya-a → vasilisa-prekrasnaya-b): each part's broaden is the entry exactly as it stands after the earlier parts are built, + " · " + only the reading this part adds (the build overwrites with the broaden value, so an unchained broaden would silently drop earlier readings). Simulated build of all eight parts in order (the build's own code, pointed at a scratch copy of the glossary and stories.json): every token covered, no redefinition, every entry under 260 characters.

| form | severity | what | done |
|---|---|---|---|
| гостью | major | lemma гость; гостью is acc. sg. of го́стья | corrected |
| стариковой | minor | "dat. sg. fem. here": pinned; the form is gen./dat./instr./prep. sg. fem. (the units read it as genitive) | corrected |
| курской | minor | garbled parse "ending -ой for -ая-prep -ой" | prep. sg. fem. of ку́рский |
| видали | minor | lemma видеть; the form is the past of вида́ть (as слыхали of слыхать; unit note U2) | corrected |
| тукнуть | minor | stress тукну́ть | ту́кнуть (as сту́кнуть) |
| встрѣтьчать | minor | "dialect встрѣть" stated as certain | hedged as in the U31 note |
| со̀бачка | minor | said only "printed with a stress mark" | the print stresses со́бачка (standard соба́чка) |
| кажный | minor | "acc. sg. masc." pinned to кажный день | nom./acc. sg. masc. |
| расходится | minor | "here perf." pinned | perf. ‘get going, rage’ / impf. ‘disperse’ |
| то-же | minor | же called emphatic: it is the identity particle (‘the same’) | corrected |
| падчерицу | minor | stress падчери́ца | па́дчерица |
| красной | minor | nom. sg. masc. covered only inside the name; vasilisa uses «всадникъ … красной» | gen./dat./instr./prep. sg. fem.; also nom./acc. sg. masc. (folk -ой) |
| добро (broaden, new) | major (sense not covered) | «Добро пожаловать» is not ‘goods’ (morozko-a's entry) | broadened: добро́ пожа́ловать ‘welcome’ |
| по, на (broaden) | major (build) | rebased on the chain | done |
| ворота (broaden) | major (build) | duplicated kurochka's nom. pl. reading from the base entry | dropped (covered) |
