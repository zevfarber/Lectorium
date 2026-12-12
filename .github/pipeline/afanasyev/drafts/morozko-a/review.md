# Review: morozko-a (Морозко, first telling, 89 units)

Adversarial review, two passes, 2026-12-09. Read: runbook.md, conventions.md, drafts/kolobok/units.json,
source/morozko-a.txt, emend.json (morozko-a), mt-overrides.json (with the drafters' additions), units.json.
All edits were made by script (/tmp/ar3/fix.py); `t` was asserted unchanged. No published translation was opened.

Severity: **major** = wrong claim or wrong sense / convention breach; **minor** = imprecise, inconsistent or misleading wording.

## Changes to units.json

| Unit | Field | Severity | What | Done |
|---|---|---|---|---|
| 29, 32, 34, 68, 71, 73 | i | major | Frost's refrain "Are you warm, maiden?" is the stock wording of published English versions (sole-source rule: famous refrain). Rebuilt from тепло ли те/вамъ ‘is it warm to you’. | → "Is it warm for you, maiden(s)? … my fair one(s)? … my sweet?"; 68's third question has no вамъ: "Is it warm, my little doves?" |
| 3 | i | major | «обряды творила» rendered "did the women's work", which contradicts Afanasyev's footnote (обряды = women's attire, dresses), which the note quotes. | → "saw to the women's clothes" (the note already says the sense is not quite certain) |
| 74 | n | major | "in five words, the sisters die": «и дѣвушки окостенѣли» is three words. Also "the perfective of окостенѣвать" was unclear: окостенѣли is the past of perfective окостенѣть, partner of imperfective окостенѣвать. | Corrected both |
| 17 | n | major | «нарушалъ» was explained through нарушить; the form is the past of imperfective нарушать. | → "нарушалъ is the past of нарушать, in the north ‘to cut into’ a loaf" |
| 22 | n | major | «уклалъ» called "the dialect past of уложить": it is the past of dialect укласть (= standard уложить). | Corrected |
| 43 | n | major | The note said the stepmother is "sure that she will do as well with her own daughters", which the words «не обманешь меня» do not say. | Rewritten: speaker most likely the stepmother to the girl; what she will not be fooled about is unstated; uncertainty admitted |
| 5 | n | minor | «когда пообѣдаютъ» was called "future-perfective … Russian keeps the tense of the moment described": misleading. It is a perfective present-future used for a repeated past event. | Rewritten |
| 8 | l | minor | «чѣмъ пособить» = ‘with what to help’, not ‘how’. | l → "with-what to-help the grief" (i "how to mend" kept) |
| 8 | n | minor | Footnote 5 (перекорила = «Не поперечила») explanation was muddled. | → his gloss takes in the не of «слова не перекорила» |
| 14 | n | minor | First і of the tale is трескучій here (and пріѣхалъ in 23); the note on і stood at unit 73 (conventions: old letters on first meeting). | Added to 14, removed from 73 |
| 17 | l | minor | «посадилъ» is transitive ‘seated’, not ‘sat-down’. | → "the daughter beside himself seated" |
| 4 | l | minor | «то имъ и любо было»: и is emphatic ‘just’, not ‘and’. | → "that to-them just pleasing was!" |
| 36 | l | minor | «отогрѣлъ» perfective, ‘warmed back up’. | → "warmed-through" |
| 39 | n | minor | "(modern подъѣхав)" mixed old spelling into a modern form. | → подъехав |
| 48 | l, n | minor | «вдругъ обѣихъ замужъ отдавать»: вдругъ is old ‘at once, together’ (i already had "at once"); l had "suddenly". | l → "at-once"; note sentence added |
| 50 | n | minor | ряженый glossed only as ‘the one in finery’; its sense is disputed (рядить ‘arrange, ordain’ or ‘dress up’). | Both given, with the rhyme admitted |
| 52 | n | minor | "(standard возьмётъ)" mixed ё with final ъ; 59 has "возьмёт". | → возьмёт |
| 58 | n | minor | Printer's stress on тресся̀ not mentioned (it is for челпа́нъ, воровѣ̀й). | Added |
| 60 | l | minor | Transliteration ‘khrantsy’ for хранци. | → ‘khrantsi’ |
| 61 | n | minor | "as for the first sister": Marfusha is a stepsister, and named. | → "as for Marfusha" |
| 68 | n | minor | вамъ called "the full form" against clipped те: the contrast is plural vs. clipped singular. | Rewritten |
| 78 | n | minor | свалилъ / закуталъ / закрылъ called a "rhyming chain": they do not rhyme. | → "A chain of three verbs" |
| 82 | n | minor | Diminutives "in the genitive plural": they are objects; added that the animate accusative takes the genitive form. | Added |

## Change to mt-overrides.json (this tale's word only)

- **сестры → сёстры** (added; major for `mt`/voice). «но сестры, глядя на мать» is nominative plural, said сёстры; the drafters
  had not added it. The only other occurrence in the sources (vasilisa-prekrasnaya-a, «мачиха и сестры завидовали») is also
  nominative plural. Caution for later tales: the genitive singular сестры́ (у сестры) has no ё, and one override cannot
  tell them apart (see owner questions).

No other key changed. Checked and found right: её/неё/её (ее, нее, ея), всё (все: all five uses are singular/adverbial;
the plural is printed всѣ), ещё, ёлки/ёлку/ёлке, пощёлкивает/пощёлкивать, живёт, возмёт (dialect form kept), йдёт, путём,
пёс, мёртвыми, замёрзли/отмёрзли, нашёл/пришёл/подвёл, житьё-то, своё, чёрт/чёрту (чертям correctly without ё), суженого,
красные, как бы, тем же, уж, вишь, страшной мороз. Bracketed-reading keys (скота(ину → скотину, очуд(т)ился → очутился,
ци(ы)ганить → цыганить, пре(я)сть → прясть, рогоз(ж)кой → рогожкой) consistently take the bracketed reading, as the notes
say ("the voice reads …"); the tokenizer drops the closing bracket, hence the key «скота(ину».

## Checked and left as drafted

- Emendation нагдядѣлась → наглядѣлась (unit 18): note opens with the convention's sentence. Correct.
- All 20 footnotes: each in the `n` of the first unit holding its word, attributed "Afanasyev's own footnote"
  (1→3; 2,3→4; 4,5→8; 6,7→12; 8→16; 9,10,11→17; 12→21; 13→22; 14→50; 15→51 (first обѣдъ; 5 has пообѣдаютъ, another
  word); 16→56; 17→58; 18→60; 19,20→75). Collector's line is the last unit with a note on place.
- Coarse words kept: сука ‘bitch’ (43, 64), жрите ‘stuff yourselves’, рожа/рыло, старая дрянь. Nothing softened.
- Uncertainty admitted in notes for обряды, мянды, «Неровенъ чортъ», коли (51, 83), тресся̀, хранци, нарохтишься,
  перебирать. Adequate.
- Her answers "Warm, warm, dear father Frost!" etc. are built from батюшко-Морозушко; not changed.

## Refused / not done

- gloss.json does not exist yet in drafts/morozko-a/, so the runbook's second-pass check of every parse could not be made;
  it remains to be done after the glosser runs (and I was told not to touch gloss.json in any case).
- The mt choice of the bracketed reading (скотину for print скота, etc.) is a reading choice rather than spelling; kept,
  since all five such keys follow the same rule and the notes declare it.

## Owner questions

1. mt-overrides.json is keyed by printed form, so homographs such as сестры (nom. pl. сёстры vs gen. sg. сестры́) cannot be
   told apart. I added сёстры because both present occurrences are nominative plural; a later tale with у сестры would be
   mis-voiced. Should overrides allow a per-tale or per-unit exception?
2. For bracketed readings (скота(ину), рогоз(ж)кой …) the voice reads the bracketed form only. Is that the house rule, or
   should the voice read the print's form?
3. Not this tale, left untouched: mt-overrides.json has a key "a" (Latin a → Cyrillic а), apparently for terem-mukhi, whose variant label is typed with a Latin «a.»; morozko-b's label is likewise a Latin «b». Labels in other sources (kurochka, morozko-a) are Cyrillic. Worth fixing in those sources rather than in overrides.


## Pass 2 — glossary (2026-12-09)

Every entry of `gloss.json` checked against each use of its key in `units.json` (lemma, stress, meaning, case/number, aspect/tense). Edits by script (`/tmp/agc/fix.py`); no `t` touched. `__broaden__` entries rebuilt as a chain in build order (repka → lisa-i-zhuravl → kurochka → terem-mukhi → morozko-a → morozko-b → vasilisa-prekrasnaya-a → vasilisa-prekrasnaya-b): each part's broaden is the entry exactly as it stands after the earlier parts are built, + " · " + only the reading this part adds (the build overwrites with the broaden value, so an unchained broaden would silently drop earlier readings). Simulated build of all eight parts in order (the build's own code, pointed at a scratch copy of the glossary and stories.json): every token covered, no redefinition, every entry under 260 characters.

| form | severity | what | done |
|---|---|---|---|
| почасту | minor | headword по́части | по́часту (dial. = ча́сто) |
| поила-кормила | minor | headword пои́ть-накорми́ть | пои́ть-корми́ть |
| мачихѣ | minor | "маче́ха … ѣ = е": stress ма́чеха; the ѣ is the ending | ма́чеха (folk ма́чиха) |
| обижали, любо, нескоро, наутро, зашибу, сѣнца, сѝмячокъ, семячковъ | minor | wrong stress or lemma (оби́жать, любо́, не́скоро, на́утро, заши́бить, се́нце, семячко) | обижа́ть, лю́бо, нескоро́, нау́тро, зашиби́ть, се́нцо, се́мячко |
| садитесь | major | lemma сесть (perf.): садитесь is the imperative of сади́ться (impf.) | corrected |
| убирайся | major | lemma убра́ться (perf.): imperative of убира́ться (impf.) | corrected |
| уклалъ | minor | lemma уложи́ть for a past of the dialect verb | укла́сть (dial. for уложи́ть) |
| суженой-ряженой | major | parsed as fem. gen./dat. «су́женая» and also as nom. sg.: the subject of «не пріѣдетъ» is the bridegroom, nom. sg. masc. with folk -ой | су́женый-ря́женый, nom. sg. masc.; ряженый 'of disputed sense' as in the unit note |
| колокольцомъ | minor | lemma колоко́льчик | колоко́лец |
| большими, облизываться, посинѣла, приготовленной, трескучій, наживать, пріударилъ | minor | headword wrong (больши́е, облиза́ться) or unstressed | corrected |
| мянды | minor (doubtful settled) | flagged doubtful; мянда is a northern word for a kind of pine (dense, slow-grown) | settled |
| циыганить | minor (doubtful settled) | doubtful ‘pester, haggle’; цыганить is ‘wheedle, fib’, which «цыганить да врать» confirms | settled |
| воровѣ̀й | minor (doubtful settled) | the printed ѣ̀й is a comparative ending; dialect воровой ‘quick’ | comparative ‘quicker, look sharp’ |
| старой | minor | "nom. sg. masc." only; later used as acc. (старой челнокъ, vasilisa-b) | nom./acc. sg. masc. |
| ея, него, дочерей, старика | minor | pinned or too narrow for later uses: ея only possessive (вмѣсто ея, morozko-b), него only after у (въ него, за него, vasilisa-b), "here acc. pl." | generalised |
| дорогой (broaden, new) | major (sense not covered) | «прямой дорогой» is the instr. of доро́га; the entry (lisa) has only дорого́й ‘dear’ | broadened |
| стали, дочери, большой, ихъ (broaden, new) | major (sense not covered) | стали большими ‘became’, три/старшей дочери (gen. sg.), къ той большой соснѣ (dat. fem.), ихъ acc. — earlier entries do not cover these uses | broadened |
| за, на, себѣ (broaden) | major (build) | each started from the base entry, not from the entry after repka/lisa; would have silently dropped their readings | rebased and shortened |
| тресся̀, хранци, нарохтишься | — | the grammar does not settle them | kept "doubtful" |
