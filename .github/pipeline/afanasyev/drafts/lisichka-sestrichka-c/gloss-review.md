## Pass 2 — glossary

Second-pass glossary check, 2026-12-09. Read: runbook.md (Glosser, Reviewer), conventions.md "Glossary", build_afanasyev.py (merge of gloss.json and "__broaden__"), units.json, gloss.json. Every entry of gloss.json was read against each of its uses (lemma and stress, meaning, case/aspect/person); tokens already in the glossary were also read against their entries, and a broaden added where the existing entry does not cover the use here. The units.json of this part was not edited (a reviewer is working on it); unit points are listed at the end. Fixes made by script (/tmp/agc8/tools/apply.py, addbr.py). Broaden chain checked in build order (zimovye-zverey, lisichka-sestrichka-b, -c, -d, -a, kot-petukh-i-lisa, sestritsa-alenushka) from the current afanasyev-glossary.json: every broaden starts with the entry as it stands at that point; the real build_afanasyev.py run in order on a copy of the repository (/tmp/agc8/repo) built all seven parts (4024 keys at the end) and validate_afanasyev.py printed PASS for each. The real glossary was not touched.

Corrected entries (gloss.json), as they now stand:
- ла́потокъ: ла́поток — little bast shoe (nom./acc. sg.; diminutive of ла́поть; the print marks the stress ла́-)
- ла̀потокъ: ла́поток — little bast shoe (nom./acc. sg.; printed with a grave accent on ла-; see ла́потокъ)
- хозяева: хозя́ин — master, householder; хозя́ева ‘the owners, the household’ (nom. pl.)
- новой: но́вый — new (acc. sg. masc., with the folk ending -ой for -ый; въ новой домъ ‘to a new house’)
- растаяла: раста́ять — melt, thaw (perf. past fem.; растаяла ‘melted away’)
- растаялъ: раста́ять — melt, thaw (perf. past masc.; modern растаял)
- сиѣнцы-те: се́нцы — little entry, lobby (acc. pl. tantum; diminutive of се́ни; the print writes си(ѣ)нцы; -те = the emphatic -то in the plural: въ сенцы-те ‘into the entry’)
- постукиваетъ: посту́кивать — tap now and then, tap lightly (impf. 3rd sg. pres.; modern постукивает)
- выпреяжится: вы́прежиться — be rendered out by heat, melt out (perf. 3rd sg. fut.; the print shows выпре(я)жится; kin of dialect пря́жить ‘fry in fat’)
- выпреяглось: вы́пречься, вы́прячься — be rendered out by heat, melt out (perf. past neut.; from old пречь, прячь ‘fry, render in fat’, kin of пря́жить; the print shows выпре(я)глось; of the butter)
- учулъ: учу́ть — catch the sound of, hear (perf. past masc., folk; = учу́ял; не учулъ ‘did not catch it’)
- пермской: Пе́рмский — of Perm (prep. sg. fem.; пермской губерніи ‘in Perm province’)
- хитра: хи́трый — cunning, sly (short fem. sg., modern хитра́; лиса хитра ‘the fox is sly’)
- волченёкъ-голубокъ: волченёк-голубо́к — dear little wolf, wolfie dear (nom./voc. sg.; two fond forms, of волк and го́лубь ‘dove’; an address)
- приступочекъ: приступо́чек — little step (acc. sg.; diminutive of при́ступок ‘step’; на приступочекъ ‘onto the step’)
- ку̀мы: кум — godfather, gossip (acc. pl. in the old form equal to the nominative: звать въ кумы ‘to ask to stand godparent’; printed with a grave accent)
- сзобала: сзо́бать — gobble up (perf. past fem., dialect; from зо́бать ‘peck, eat’, cf. зоб ‘crop’)
- сзобалъ: сзо́бать — gobble up (perf. past masc., dialect; сзобалъ ‘gobbled up’)
- тащи: тащи́ть — drag, haul (impf. imperative sg.; что найдешь, то и тащи ‘whatever you find, drag it home’)
- какъбы: как бы — as if (particle; the print has какъ(бы, with an unclosed bracket; какъ бы умерла ‘as if she were dead’)
- наѣхалъ: нае́хать — come upon, run into (perf. past masc.; ѣ = е; modern наехал)
- ухваткѣ: ухва́тка — knack, dexterity, trick (dat. sg.; надивоваться ухваткѣ ‘marvel at the skill’; ѣ = е)
- кумы: кума́ — kinswoman, gossip (gen. sg.; ухваткѣ своей кумы ‘at his kinswoman’s skill’)
- д: д — a letter labelling a tale’s fifth variant (printed д.); read ‘de’
- е: е — a letter labelling a tale’s sixth variant (printed е.); read ‘ye’

Broadens added (existing entry + " · " + the reading needed here):
- тожъ: … · то же ‘the same’ (въ тожъ время ‘at the same time’)

Unit points for the units reviewer (not edited here):
- «выпреяжится» / «выпреяглось»: the unit note says the voice reads выпряжится; the gloss treats the verb as kin to пря́жить / пречь 'bake, fry', which fits the dish. Consider aligning the note.
- No other unit errors seen.
