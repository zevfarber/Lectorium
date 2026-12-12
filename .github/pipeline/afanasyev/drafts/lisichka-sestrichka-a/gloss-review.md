## Pass 2 — glossary

Second-pass glossary check, 2026-12-09. Read: runbook.md (Glosser, Reviewer), conventions.md "Glossary", build_afanasyev.py (merge of gloss.json and "__broaden__"), units.json, gloss.json. Every entry of gloss.json was read against each of its uses (lemma and stress, meaning, case/aspect/person); tokens already in the glossary were also read against their entries, and a broaden added where the existing entry does not cover the use here. The units.json of this part was not edited (a reviewer is working on it); unit points are listed at the end. Fixes made by script (/tmp/agc8/tools/apply.py, addbr.py). Broaden chain checked in build order (zimovye-zverey, lisichka-sestrichka-b, -c, -d, -a, kot-petukh-i-lisa, sestritsa-alenushka) from the current afanasyev-glossary.json: every broaden starts with the entry as it stands at that point; the real build_afanasyev.py run in order on a copy of the repository (/tmp/agc8/repo) built all seven parts (4024 keys at the end) and validate_afanasyev.py printed PASS for each. The real glossary was not touched.

Corrected entries (gloss.json), as they now stand:
- дѣдовой: де́дов — the old man’s, grandfather’s (possessive adj., gen. sg. fem.; съ дѣдовой муки ‘from the old man’s flour’; modern де́довой)
- позавтракаемъ: поза́втракать — have breakfast (perf. 1st pl. fut.; ‘we shall have our breakfast’)
- разломила: разломи́ть — break open (perf. past fem.)
- сладкую: сла́дкий — sweet (acc. sg. fem.; сладкую начинку ‘the sweet filling’)
- подфунивать: подфу́нивать — stink, give off a stench (impf. infinitive; Ukrainian-flavoured dialect, cf. фу ‘phew’; the footnote glosses it ‘to stink’)
- мочи: мочь — strength, might (noun, gen. sg. fem.; изо всей мочи ‘with all one’s might’)
- воня̀: воня́ — stench, stink (Ukrainian noun, nom. sg.; якъ воня ‘what a stink’; printed with a grave accent)
- взявъ: взять — take (perf. adverbial participle, взяв ‘having taken’; взявъ ее положили ‘they took her and laid her’)
- голодна: голо́дный — hungry (short fem. sg., голодна́)
- дниищам: дни́ще — bottom board of a spinning-wheel, the board in which the comb is set (instr. pl. with the folk ending -ам for -ами; the print shows дни(и)щам; footnote ‘донце’)
- третьей: тре́тий — third (prep. sg. fem. after о; о другой, третьей, четвертой ‘for a second, a third, a fourth (paw)’)
- четвертой: четвёртый — fourth (prep. sg. fem. after о; modern четвёртой)
- больною: больно́й — sick, ill (instr. sg. fem.; the fuller ending -ою; притворяясь больною ‘pretending to be ill’)
- битый: бить — beat; би́тый ‘beaten one’ (past passive participle, nom. sg. masc.; the saying битый битую везетъ ‘a beaten one carries a beaten one’)
- битую: бить — beat; би́тая ‘beaten one’ (past passive participle, acc. sg. fem.)
- небитую: неби́тый — unbeaten, not beaten (past passive participle with не-, acc. sg. fem.; небитую везетъ ‘carries an unbeaten one’)

Broadens added (existing entry + " · " + the reading needed here):
- мала: … · Russian short fem. мала́ of ма́лый (ловись рыбка и мала и велика ‘little and big’)
- велика: … · Russian short fem. велика́ of вели́кий (ловись рыбка и мала и велика)
- нихъ: … · acc. pl. after a preposition (на нихъ ‘onto them’)
- г: … · also an initial in a name (Г. Ѳ. Квиткою ‘by G. F. Kvitka’)

Unit points for the units reviewer (not edited here):
- «дниищам»: the unit note calls the ending odd; it is the dialect instr. pl. in -ам for -ами (днища́ми), glossed so.
- «мочи»: the gloss had моча́ 'urine'; the uses need мочь 'strength, might' (gen.), now so.
- No other unit errors seen.
