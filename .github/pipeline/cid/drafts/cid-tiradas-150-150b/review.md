# Review: cid-tiradas-150-150b (vv. 3571–3645; tirada 150, second part)

**Counts.** Pass 1 (units.json): 5 error · 7 weak · 6 style (14 units changed). Pass 2 (gloss.json): 3 error · 7 weak · 3
style (17 entries changed, 2 of them broaden entries). No broaden entries were added or removed.

**What was checked.** I checked all 28 units against the pinned packet, conventions.md, the pilot, 150-150a and the
published parts. The published parts were searched for mojón, velmez/guarnizón, loriga, desmanchar and the `l` of
sabor. On the scan I read PDF pp. 349 and 352–356 (printed 345, 348–352) whole at zoom 1.4, with a clip at zoom 2.5 of
the note to 3610 (debía and conseguiría are accented; "siguiese"). I compared the rest of the rubric of 150 and every
quoted footnote letter by letter with the print: 3575, 3576, 3578, 3580, 3583, 3589, 3590, 3593-94, 3599, 3605, 3606,
3607, 3608, 3610, 3619, 3622, 3625, 3629, 3635, 3636, 3640, 3643 and 3644. All of them are exact. The paragraph
indents at 3571, 3582, 3604, 3610 and 3623 are as the notes say. The italics of [so], [Essora le], [don], [En] el[le],
[çerca del coraçón], mu[o]rt and do[n]d were also checked. These cross-references were checked in source/established:
179, 181, 715–18, 728, 1509, 1671, 1910, 2450, 2985, 2988, 3073, 3188–90, 3301 ff., 3350, 3465–69, 3476–79 and 3488.
v. 3667 was checked in source/ocr, because 151-152 is not yet established. Tirada 3 (vv. 15–22 in the pilot) does have
Pidal's paragogic -e.

The `t` fields joined by "\n" equal the packet's 75 verses, in order. This was checked by script (`rev150b/check_t.py`)
before and after the edits, and the packet also equals source/established. Every `l` has as many lines as its `t`. The
longest note is now 1068 characters. The keys of gloss.json are the keys of novel-forms.json plus `__broaden__`. Every
broaden entry is its known-forms.json entry whole + " · " + the new reading (asserted). The edit scripts are in the
scratchpad: `rev150b/fix_units.py` and `rev150b/fix_gloss.py` (both rebuild from `rev150b/*.orig.json`).

## Pass 1: units.json

Errors:
1–4. 3582–84, 3615–16, 3633–35, 3636–38 · n · error (sources) · four notes quoted Pidal's introduction, p. 105 (PDF 109,
   "Valor arqueológico"). They covered the shield hung at the neck (1509, 2450, 3584), the bloca as "adorno metálico
   en el centro", the shield "embraza[do] … apretándolo contra el corazón (715, 3615)", the three dobleces of the
   loriga, and the belmez as "túnica acolchada". The introduction is not one of the aids named in conventions.md, and
   134-136 declined to use it (QUESTIONS.md, entry of 2026-11-26, item 3). All of this was removed:
   - 3584: a los cuellos now rests on v. 2450 (el escudo trae al cuello). blocados rests on v. 3631, where the bloca is
     smashed and knocked aside, and the note says that Pidal gives no note.
   - 3615: Abraçan rests on the parallel Enbraçan, v. 715.
   - 3634: dobles rests on Pidal's own 'dobleces' in his note to 3635.
   - 3636: Pidal's footnote is still quoted whole, including "Para belmez, v. p. 105". The English now translates that
     sentence as well and says it points to a page of his introduction, not used here. belmez rests on v. 3073 (Velmezes
     vestidos por sufrir las guarnizones), as the published 137-137a does.
5. 3617–19 · n · error · "the tense slides from present to imperfect, as in the charge of v. 717". At v. 717 the line
   has the preterite enclinaron, so it is not an imperfect · the note now says so.

Weak:
6. 3574–76 · i · weak · "help us to what is right, to no wrong at all" did not convey Pidal's 'no pretendemos ninguna
   injusticia' · now "stand by us in what is right; we ask for no wrong at all".
7. 3588–90 · n · weak (honesty) · fos was analysed as the preterite fo + s(e), while `l` and `i` gave the subjunctive
   ("should go"), and the note did not say that these disagree · the note now says the form is a preterite and that
   Pidal's unaccented 'fuese' reads it as a subjunctive after son acordados que. The translation follows him. The
   preterite reading ('so that each went hard at his own') is named as possible, and the point is marked uncertain.
8. 3588–90, 3604–05 · n · weak · mojones 'boundary-markers' was labelled "(house)". No house rendering exists, and the
   published v. 1910 has "boundary-stone" · the false label was removed, and v. 1910 is cited instead.
9. 3623–25 · l/i · weak · firiensse (firién + se, imperfect, as the note says) was "they-strike-each-other" in `l` ·
   now "they-were-striking-each-other". `i` now reads "struck", to go with "came face to face".
10. 3626–28 · i · weak · "caught him on nothing" was not clear English for prísol en vázio · now "the point took him in
    empty space and never reached his flesh".
11. 3631–32 · n · weak · b[l]oca 'boss' rested on "see v. 3584", whose support was the p. 105 quotation · the note now
    says there is no Pidal note and that the sense comes from the line itself.
12. 3636–38 · l/i/n · weak (honesty) · guarnizón was "lining" in `l` and `i`. That is a guess, and it left out the other
    reading, which has better support: guarnizones means 'armour' at v. 3073 (published so), and in Pidal's note it is the
    unbroken hauberk that goes into the flesh · now "fitting" in `l` and "the rest of his harness" in `i`. The note gives
    both readings and calls the point uncertain.

Style:
13. 3588–90 · n · style · "From here to v. 3603" began the run of italic -e one line early (3588 mojones has none), and
    the list left out Alfonss[e] · corrected.
14. 3593–94 · n · style · the reading "the parties may not argue with the judges' ruling" is kept as ours. The note now
    also names the other reading, that neither side is to wrangle with the other.
15. 3600–03 · i · style · "he will find no good savour" · now "he will have no joy of it". "good savour" is kept in
    `l`, as with mal sabor "ill savour" in 128-130.
16. 3604–05 · l · style · librávanse was "were-withdrawing-themselves" in `l` and 'were clearing themselves' in the note
    · `l` is now "were-clearing-themselves".
17. 3620–22 · i · style · "they will fall dead" seemed to refer to those standing around. Pidal's note to 3622 says the
    fighters · now "the fighters will fall dead".
18. 3626–28 · n · style · "Ferrán, the short form of Ferrando; Pidal restores the n and the v" seemed to put the
    restorations in Ferrán · now "in Go[n]çal[v]ez the n and the v are Pidal's".

Verified and left:
- The rubric (p. 345) remainder, letter by letter, and its English. The rubric's "amonesta" falls at 3596–3602, as
  150a's review foresaw.
- The 3608 note with Corominas and its English (the ellipsis stands for the reference). 3590 "fuese" is unaccented.
- comidrán (future, syncopated), qués = qué + se, tenendos (metathesis, house), adux (strong preterite), estido,
  reçibiera (pluperfect -ra), conuvo, vençudo/so, cadrán on cad-, gelo = les + lo at 3606 (with Pidal's 'a todos
  ellos'), Ya les va pesando (as v. 2985), Tizón given to [don Pero] at vv. 3188–89, and the challenge at 3301 ff.
- 3597 fiziérades 'you could have done (it)'. This is the -ra form as a past conditional, with the facts of vv. 3465–69.
  It is left unflagged, and it is the ordinary value of the form.
- 3604 y 'and' (flagged), 3620 tiéne[t] (flagged as our guess), and 3628 el astil le quebró (flagged).
- The house renderings: Per Vermudoz, Fernando González, Don Pero, my Çid, valer 'help', çinchas 'girths', Fevos,
  nos = non + se, the paragogic -e plain in `l`, and names bracketed in `l`.

Refused:
- Rendering the fos line as a preterite in `l`. Pidal's sense is followed, and the note now carries the form honestly.
- Calling 3597 fiziérades uncertain. See above.
- Using p. 105 to confirm "boss" for bloca. Not allowed. The sense stands on the line.

## Pass 2: gloss.json

Errors:
1. movedores · "agent noun … 'from where they had set out'; the sense is not glossed by Pidal". Both claims are wrong:
   Pidal glosses dond eran movedores as 'cuando se pusieron en marcha' · rewritten from his note, with the -dor adjective
   as predicate, as in the unit.
2. prísol · "strong preterite … prisó" invents a stressed form. The strong preterite is priso · corrected. "caught him on
   empty air" is now 'took him in empty space', as in the unit.
3. varagen · the lemma "varagar (infinitive uncertain)" was an invented infinitive, and it disagreed with the unit's
   varajar · now "varajar … g for j before e; cf. varaja 'dispute'".

Weak:
4. cadrán · "syncopated" was the wrong name · now "future on the old stem cad-, Latin cadere" (as cadien in the known
   glossary).
5. sabore · "'he shall have no pleasant stay'" was an invented sense · now 'he will have no good savour', will fare ill
   (no Pidal note), as in the unit.
6. quebró · "'he broke his shaft'" contradicted the unit's reading · now transitive or intransitive, 'the shaft broke on
   him'.
7. copla · "Pidal 'cola', 'ancas'; = ancas" ran Pidal's word together with the Chronicles' word · now Pidal 'cola', the
   Chronicles 'por las ancas', = cola.
8. fideles, dioles, atorgaróngelo, __broaden__ fidel · "umpire(s)" was not the unit's word · now "judge(s) (of the
   field)".
9. __broaden__ fos · "subjunctive sense … 'might go and strike'" · now marked as a reading with a subjunctive sense
   (Pidal 'fuese'). The entry notes that the form is a preterite.
10. bloca · "the central metal knob" carried the p. 105 description · now "boss, the centre of a shield; no note by
    Pidal, sense from the line".

Style:
11. adúzenles, adux · the lemma "aducir" is now "aduzir", the text's form, as in most known entries (adúzenle,
    aduxiestes).
12. prestó · "'this stood him in good stead'" · now 'this helped him'.
13. sedien · the two "= …" were merged into one.

Left as they were: besámosvos, valed, comidrán, tenendos, santiguaron, blocados, fierros, mojones, sove, carrione,
aconpañados, none, alfonsse, fiziérades, vose, aved, querades, vedaré, yove, enseñaron, librávanse, demostraron,
esconbraron, llegassen, sorteávanles, partien, desi, abraçan, enclinavan, batien, tembrar, tiénet, rebtó, ferránt,
juntó, firiensse, escudol, vázio, logares, estido, encamó, reçibiera, crebantó, passógelo, pechos, dobles, tenie,
aquestol, desmanchan, belmez (it rests on v. 3073 and the 3636 footnote), afuera, sángrel, crebáronle, ferido, conuvo,
esperasse, vençudo. Of the broaden entries, sí, non, tiene, so, al, tenien and mano were left.

## Readings left uncertain
- 3590: fos. The form is a preterite; Pidal's subjunctive sense 'fuese' is followed.
- 3593–94: que non varagen con ellos, who is not to dispute with whom.
- 3595: sedien, 'were' (perhaps 'were seated'). There is no note.
- 3604: y, 'and' or 'there'.
- 3620: tiéne[t], the restored -t. There is no note, and 'the old third-person ending' is our guess.
- 3627–28: prísol en vázio, and whose shaft broke (el astil le quebró).
- 3631/3584: bloca, 'boss', from the line only (no Pidal note).
- 3636: guarnizón, either the trimmings of the under-garments or the mail itself.
- 3639: [cr]ebáronle las çinchas, whether çinchas is subject or object. `i` takes it as subject.

## For QUESTIONS.md
- Pidal's introduction p. 105 (PDF 109) was quoted by the drafter for belmez, bloca, loriga and the shield. It was
  removed under the 134-136 decision (introduction not a named aid). Pidal's note to 3636 itself points there ("Para
  belmez, v. p. 105"), as his note to 3073 does. The owner may wish to allow the introduction's pages where a footnote
  sends the reader to them.
