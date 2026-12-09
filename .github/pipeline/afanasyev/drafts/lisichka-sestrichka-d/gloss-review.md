## Pass 2 — glossary

Second-pass glossary check, 2026-12-09. Read: runbook.md (Glosser, Reviewer), conventions.md "Glossary", build_afanasyev.py (merge of gloss.json and "__broaden__"), units.json, gloss.json. Every entry of gloss.json was read against each of its uses (lemma and stress, meaning, case/aspect/person); tokens already in the glossary were also read against their entries, and a broaden added where the existing entry does not cover the use here. The units.json of this part was not edited (a reviewer is working on it); unit points are listed at the end. Fixes made by script (/tmp/agc8/tools/apply.py, addbr.py). Broaden chain checked in build order (zimovye-zverey, lisichka-sestrichka-b, -c, -d, -a, kot-petukh-i-lisa, sestritsa-alenushka) from the current afanasyev-glossary.json: every broaden starts with the entry as it stands at that point; the real build_afanasyev.py run in order on a copy of the repository (/tmp/agc8/repo) built all seven parts (4024 keys at the end) and validate_afanasyev.py printed PASS for each. The real glossary was not touched.

Corrected entries (gloss.json), as they now stand:
- ж: ж — a letter labelling a tale’s seventh variant (printed ж.); read ‘zhe’
- з: з — a letter labelling a tale’s eighth variant (printed з.); read ‘ze’
- деревушки: дереву́шка — little village (gen. sg.; diminutive of дере́вня; возлѣ деревушки ‘beside the village’)
- ку̀му: кум — kinsman, gossip (dat. sg.; printed with a grave accent; и ку̀му говоритъ ‘and says to the kinsman’)
- голичкомъ: голичко́м — plain, on its own, without bread (adv., folk, instr. of a fond form of го́лый ‘bare’, as го́ликом; отвѣдать маслеца голичкомъ ‘taste the butter neat’)
- боку: бок — side (gen. sg.; съ боку на бокъ ‘from one side to the other’)
- брызгнула: бры́згнуть — spring away, dart (perf. past fem.; older form of бры́знуть ‘splash, spurt’; брызгнула отъ крынки ‘sprang away from the crock’)
- ѣвши: есть — eat (impf. past adverbial participle; не ѣвши ‘without having eaten’, still said не е́вши; ѣ = е)
- повивушки: пови́вушка — midwife, dear granny-woman (acc. pl. in the old form equal to the nominative, fond diminutive from повива́ть ‘swaddle’; въ повивушки ‘as a midwife’)
- послѣдышекъ: Последы́шек — ‘Last-one’, a name made up by the fox for the last baby (nom. sg.; from после́дний; ѣ = е)
- сподобить: сподо́бить — grace, favour with; here in fun ‘grace (the dish) with butter’ (perf. infinitive; a churchly verb used jokingly)
- ротиться: роти́ться — swear an oath, vow (impf. infinitive, dialect; the footnote glosses it ‘to swear’; rhymes with сердиться)
- спознаемъ: спозна́ть — find out, learn (perf. 1st pl. fut.; ‘we shall find out’; modern спозна́ем)
- полдовку: по́лдовка — loft, attic (acc. sg.; dialect; footnote: ‘a loft’)
- кадушки: каду́шка — little wooden tub (gen. sg.; половину кадушки ‘half the tub’)
- кадушкѣ: каду́шка — little wooden tub (prep. sg.; въ кадушкѣ ‘in the tub’; ѣ = е)
- медокъ: медо́к — a little honey (acc. sg.; diminutive of мёд; весь медокъ ‘all the honey’)

Broadens added (existing entry + " · " + the reading needed here):
- того: … · gen. sg. masc. (у того оно вытопится ‘it will melt out of that one’)
- вологодской: … · prep. sg. fem. (въ вологодской губерніи ‘in Vologda province’)

Unit points for the units reviewer (not edited here):
- «сподобить»: the unit note says it 'seems to mean finish off'; the gloss now reads 'grace (the dish) with butter' (сподо́бить 'make fit, favour'), which fits the use. Consider aligning the note.
- No other unit errors seen.
