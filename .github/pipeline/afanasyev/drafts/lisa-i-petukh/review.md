# lisa-i-petukh — review (two passes)

Reviewer, 2026-12-09. Read: runbook §2, conventions.md, source/lisa-i-petukh.txt, emend.json (no entry for this
tale), mt-overrides.json, afa_lib.py, QUESTIONS.md, units.json, mt-add.json. Scan PDF p. 30 looked at (150 dpi)
for the «Ахъ.» stop, the dots and the closing dash. Edits to units.json made by script (`t` untouched; asserted
equal before and after, and `t` joined = the emended source text). No published translation consulted.

## Changes (pass 1)

### Medium (a grammatical claim not true)
- **#9 n** — «разуму научить»: the note called научить + dative of the thing taught "the older construction".
  It is the normal modern construction (научить кого чему). Now: "научить takes the dative of what is taught
  (научить кого чему ‘teach someone something’)".

### Minor (imprecise note; `l` not matching the form or its own note)
- **#10 n** — бывалъ was called "the … form of быть"; it is the past of бывать, the iterative partner of быть.
  Reworded.
- **#6 n** — "Two dative constructions": захотѣлось has no dative of its own here; both lean on лисѣ. Now
  "Two impersonal constructions …, both resting on the dative лисѣ".
- **#8 n** — занести glossed ‘to carry off somewhere’ (that is унести); now ‘to carry, bring (somewhere, often
  unbidden)’.
- **#1 l** — прибѣжала ‘ran-up’ → ‘came-running’ (при- = arrival, not approach).
- **#2 l** — «во все горло» ‘at all throat’ → ‘into the-whole throat’ (во + accusative; matches the note).
- **#3 l** — полетѣла ‘flew’ → ‘went-flying’ (perfective по- of starting off; the `i` already says it).
- **#14 l** — ѣла ‘had-eaten’ → ‘ate’ (simple imperfective past; matches the note’s ‘nothing not ate’).
- **#15 i** — "… ............... and good fame will go abroad" → "… ............... good fame will go abroad": the
  added "and" joins the two sides of an omission whose content is unknown.
- **#15 n** — the omission note now also says the print’s 7 + 8 spaced dots are given as one run in `t`.

## Drafter’s doubts, settled
- **«Ахъ.» full stop** (#15): confirmed on the scan (and by both readers at 1600 dpi). Kept in `t` and in `l`
  (‘Ah.’); `i` uses the comma the sense wants; the note says so in one neutral sentence. Not an emendation
  (punctuation, and the run’s rule keeps such stops: cf. kolobok «пряжонъ.»). No change.
- **15-dot omission**: kept as printed. Note checked: it says only what the page shows (two lines of spaced
  dots, something left out, the print does not say what); it does not guess at content or reason. Neutral and
  accurate; clarified as above.
- **Unit 14 length**: 30 tokens, well under ~60; the cut after «дѣла!» is the print’s own punctuation. Kept.
- **Unit 16 (the 17th) dash**: on the scan «— Лиса распустила лапы» follows «добрая.» on a new line flush
  left, in the same paragraph; the dash ends the cock’s speech (opened by «— Ахъ») and returns to the
  narrator. The note’s reading is right; `i` rightly drops the dash. No change.
- **Dialect forms kept** in `t` and in `mt`: зорѣ (зоря, folk for заря), здоровкаться, подыму, лукавой (-ой
  for -ый), Петинька (the pun of footnote 2 depends on the и), насѣсть/насѣсти (feminine for насест),
  съ своими. All explained in notes where it matters. Correct per conventions ("spelling only").

## mt-add.json (checked, no change)
занесъ→занёс, ласковыя→ласковые (neut. pl. with словеса), подойдетъ→подойдёт, пойдетъ→пойдёт,
стережетъ→стережёт, темную→тёмную, худыя→худые (neut. pl. with дѣла): all right. **пойдти→пойти is
spelling, not grammar**: пойдти was an accepted 19th-century spelling of the same infinitive (same
pronunciation); the modern norm writes пойти. Allowed as an override. Already global and correct here:
ее→её (accusative ‘her’), все→всё (во всё горло, за всё), ужь→уж. всѣ (plural) → все by rule: right.
курёнкомъ has a printed ё. Caveat for QUESTIONS (not this tale): ласковыя/худыя are global keys; an older
fem. gen. sg. in -ыя would be mis-modernised, but none is printed in this run so far.

## Findings refused (with reason)
- **#16 i** "and the cock, flutter! up into a little oak": a little abrupt, but it keeps порхъ as a bare
  interjection with no verb, which is the point; left.
- **#6 i** "By now" for «Въ то время» (lit. ‘at that time’, ‘meanwhile’): an idiomatic choice, sense intact; left.
- **#14 i** "that dark autumn night" (no "that" in Russian): the fox points back to the night of unit 0; left.
- **#14 n** "The one hungry night has grown into three days in the telling": interpretive, but true of the
  text (unit 0 vs her complaint) and useful; left.
- **#4 l** ‘the vixen’ for лисица: keeps лиса/лисица apart in the literal line; `i` has the house ‘the fox’; left.
- **Title footnote in #0**: placed in the first unit, as volk-i-koza and others; the note’s rendering
  ‘See Part I, p. 5; Part II, p. 111; Part III, no. 21’ is exact; left.
- **about**: its spelling sentence names і, which this tale does not print; it is the pilot’s fixed sentence
  (runbook), so left.
- Bowdlerising: none. блудникъ и пакостникъ ‘lecher, dirty rogue’, ‘fifty wives’, the mock confession and the
  devil all stand. House renderings: лиса ‘the fox’ (she) throughout; пѣтухъ ‘cock’ as in zimovye-zverey and
  kot-petukh-i-lisa; Петя ‘Petya’ as there. No phrase felt like a borrowed version; nothing rebuilt.

## Pass 2
Re-read all 17 units after the edits: Russian → `l` word by word, `l` ↔ `i`, every note claim, footnotes
(fn 1 on the title in #0; fn 2 on «Петинька» in #7, the first unit holding it, attributed and translated
correctly; markers absent from `t`), mt. No further change. Agreements checked: genders (лиса/она feminine,
пѣтухъ masculine) and tenses (the present/past switches in #4, #5, #7 are the print’s and are glossed).
The glossary parses are not yet written (glosser follows); they are for the glosser’s check, not this pass.

Totals: 1 medium, 9 minor changes; 0 serious. 7 findings refused.

## Pass 2 — glossary

Checked every new entry against every occurrence in the four tales, and every published entry this tale uses. Merge simulated by script (/tmp/gc4/work/sim.py, build_afanasyev.py's own rules) in build order volk-i-koza → snegurushka-i-lisa → kot-i-lisa → lisa-i-petukh onto the published afanasyev-glossary.json: no key redefined, every `__broaden__` key exists and begins with the then-current entry + " · " (то chains kot-i-lisa → lisa-i-petukh), every token (`afa_lib.tokens`/`word_key`) of each tale covered at its own part, every entry has " — " and is ≤260 characters, no straight apostrophes. Backups of the glosser's files: /tmp/gc4/<id>/gloss.json.

Corrected: зорѣ (folk зоря́ = заря́ named); ку́рамъ (lemma ку́ры, the plural of курица: курица's own dat. pl. would be курицам); затопалъ (stress зато́пать); недѣли (general: gen. sg. after 2–4, also nom./acc. pl.; inverted numeral = approximate); здоровкаться (lemma здоро́вкаться, folk for здороваться); премудрая (stress прему́дрый); худыя, ласковыя (-ыя is the pre-1918 ending of fem./neut. plurals, not a folk ending; matches the mt -ые); задамъ ("here" removed).
Broadened: ногами (published entry labelled it Ukrainian), дѣла (nom./acc. pl., худыя дѣла). The то broaden chains on kot-i-lisa's.
Doubts settled: насѣсть = насе́сть, folk fem. of насест (gen. насѣсти), right; недѣли fixed as above; подыму = подниму (colloquial future of поднять), right; лукавой = лукавый 'the Evil One' as a noun with -ой, right.
