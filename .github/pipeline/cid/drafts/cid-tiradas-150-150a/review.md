# Review: cid-tiradas-150-150a (vv. 3508–3570; tirada 150, first part)

**Counts.** Pass 1 (units.json): 5 error · 5 weak · 3 style (13 changes). Pass 2 (gloss.json): 5 error · 7 weak · 3 style
(15 entries changed), plus 4 broaden entries added (1 of them for an error of coverage).

**What was checked.** I checked all 25 units against the pinned packet, conventions.md, the pilot, 149-149b and the
published parts. The published parts were searched for f[o] in `l`, the vocative ya, ricos omnes, pleyto, corredor,
acordados, castigar, mancará, pudies, sedie and troçir. On the scan I read PDF pp. 349–352 (printed 345–348) whole at
zoom 1.4, with clips at zoom 3–4 of the footnotes to 3542–3551 and of vv. 3515–3518 (tollies is unaccented and ést is
accented). I also read PDF p. 320 (Pidal's notes to 3049 and 3058–59) and p. 336 (v. 3312). I compared the rubric of 150
and every quoted footnote letter by letter with the print: 3509, 3513, 3514, 3519, 3528, 3542, 3544, 3545 ("día"
accented), 3549, 3550, 3551, 3558, 3559, 3563 and 3566. All of them are exact. These cross-references were checked in
source/established: 145, 212, 229/230, 254, 309, 986, 1342, 1592, 1753, 2073, 2204, 2970, 3049, 3058–59, 3127, 3175,
3311/3312, 3477–78, 3481 and 3571–3602 (from the next part's draft).

The `t` fields joined by "\n" equal the packet's 64 verses, in order. This was checked by script (`rev150a/check_t.py`)
before and after the edits, and the packet also equals source/established. Every `l` has as many lines as its `t`. The
longest note is 1541 characters. The keys of gloss.json are the keys of novel-forms.json plus `__broaden__`. Every
broaden entry is its known-forms.json entry whole + " · also " + the new sense (asserted). The edit scripts are in the
scratchpad: `rev150a/fix_units.py` and `rev150a/fix_gloss.py` (both rebuild from `rev150a/*.orig.json`).

## Pass 1: units.json

Errors:
1. 3545–3547 · l/i/n · error · [cr]ieban was called the "imperfect of crebar" and given as "were-breaking" and "the dawn
   was breaking". It is the present tense (the stressed e becomes ie, = quiebran, and the imperfect would be crebavan),
   and Pidal's note reads 'ya rompe el día'. The glossary's known entry already has the present · now "now break" in
   `l`, "the dawn is breaking" in `i`, and the note says present.
2. 3550–3551 · l/i/n · error · se acuerdan was "themselves agree" in `l` and "of one mind" in `i`, with the claim that
   "the English holds both". It did not hold Pidal's sense ('los tres están preparados', comp. 3058–59, where his note
   gives acordados as 'preparados') · now "themselves make-ready" in `l` and "all three are ready" in `i`. The note
   keeps 'agreed' as possible (uncertain).
3. 3518–3519 · l/n · error · cum ést was "as this-is", with the note "ést = este, the verb understood (or ést = es)". The
   alternative ést = es has no support. Pidal accents ést as a pronoun (the adjective is est, as in est año, v. 254; cf.
   éstol, v. 2970), and "this-is" put a verb into `l` that the line does not have · now "as this-one" in `l`. The note
   says ést = éste, the line has no verb, and it cites con tal cum esto (v. 1753).
4. 3562–3564 · n · error · the parallel por mí non mancará was cited at v. 3311. It is at v. 3312 · corrected (see also
   item 9).
5. 3523 · n · error · castigar was cited "as v. 230". v. 230 is "Si el rey me lo quisiere tomar"; castigar los he is at
   v. 229 · corrected.

Weak:
6. 3508–3510 · n · weak (adjudicated point) · the note said the rest of the rubric is "the combat itself". The rest
   (checked on the scan, p. 345) also includes "Los del Cid piden al rey amparo y salen al campo de la lid.—El rey
   designa fieles del campo y amonesta a los de Carrión". I adjudicated the drafter's choice, and it stands: the
   admonition follows the naming of the fieles, in the rubric and in the text. The king gives the Infantes his fieles at
   v. 3593 and then warns them, beginning "Oíd que vos digo, ifantes de Carrión" (vv. 3596–3602, from the next part's OCR draft, which is not yet
   established). The king's words at 3559–67 are his refusal of the request to exclude the swords, which the rubric
   covers with "pretenden excluir de la lid a Colada y Tizón" · the note now names what the rest covers (the plea, the
   fieles and the warning at vv. 3593–3602, and the first encounter), and says where 3559–67 falls. No more of the rubric
   is quoted.
7. 3517 · n · weak · tollies was read as "the imperfect subjunctive cut short … as fincás, assomas", and the note called
   both the form and the person uncertain. The form is secure: the -ar parallels are not needed, because the poem has the
   same -er/-ir form unaccented, pudies = pudiesse (v. 309, published so in 18-18). Only the person (first or third
   singular) is a reading · the note now cites pudies, gives the first person from context, and keeps 'if one took him'
   as possible.
8. 3527–3529 · l/n · weak · ca de vencidos no was "for of vanquished no" in `l`, and the note gave ca as 'for', "with
   the force 'but not' (our reading)". The house already has ca + negative = 'and not' (ca non yo, v. 2204, from
   109-111; Pidal 'y no que', v. 1839) · `l` is now "and-not of vanquished", and the note cites the house reading. The
   `i` "but not defeated" is kept.
9. 3562–3564 · l/i/n · weak · por los del Campeador was "on-the-part-of" in `l`, and `i` read "nothing will be wanting on
   the Campeador's men's side". It is aligned with the house rendering of v. 3312, por mí non mancará "will not fall
   short through me" (138-143) · now "nothing not will-fail, through those of-the Campeador" in `l`, and "the Campeador's
   men will not fall short in anything" in `i`. It stays a reading.
10. 3562 · n · weak · Levad: the note gave only 'up, rise', and the glosser gave only 'take (them)' · the note now
    supports 'rise' with se levó en pie (v. 3127), names the reading levar = llevar 'carry (your arms)', and stays
    uncertain. The gloss agrees (Pass 2).

Style:
11. 3512, 3530 · l · style · f[o] was rendered "we[nt]" and "wa[s]". Published `l` gives f[o] as plain "was"/"went"
    (131-131, 132-133, 134-136, 137-137a, 138-143, 144-149a) · now plain.
12. 3524–3526 · l/i · style · Ya was explained as "the vocative 'O'" in the note but rendered "Now" in `l` and `i`. The
    published practice is "O king" (ya rey, 134-136, 137-137b, 138-143) · now "O Martín Antolínez" in `l`, and the
    "Now" is dropped from `i`.
13. 3533 · i · style · "the three weeks' term are all run out" did not agree in number · now "the three weeks of the term
    are all run out".

Also changed (counted under item 12 of Pass 2, not here): the note to 3558 now gives conloyó as "of conloar or conloyar"
rather than asserting conloar. The preterite of conloar would be conloó.

Verified and left:
- The rubric, letter by letter: "Ultimos" has no accent (small caps). The quoted portion ends at "Colada y Tizón". The
  page is p. 345.
- The lost-folio summary (PDF 348–349). Under the tirada 150 heading the two prose lines read "El Çid remetió entonces el
  cavallo … del correr que fizo".
- The indents at 3522, 3533 and 3544. "¿Por qué lo dezides, señor!" as printed. vencidos (c) at 3529 and vençidos at
  3566. 3525b. The whole-word restorations [yo], [mio vassallo de pro], [sos], [acordados] and [ningun].
- The note to 3544 paraphrasing Pidal's note to 3049. On the scan, p. 316, it is supported: "era costumbre velar antes de
  la lid judicial; por eso los del Cid velan las armas antes del duelo, 3544 … La vigilia acababa al amanecer".
- The note to 3559 and its summary of Adam and Bertoni ("tenida en cuenta por Adam … y por Bertoni") are fair.
- 3518 seer segudador "ride them down" in `i`, and 3554 "set about pleading their case" in `i` (still uncertain).

Refused:
- Quoting the rubric's "amonesta a los de Carrión" in this part. It belongs after v. 3593, as shown in item 6.
- Changing mandédesle (the scan at zoom 4 shows the accent faintly). The pinned text stands, and `t` is not touched.
- Rendering pleyto 3554 as the house "agreement". Andar en pleyto is negotiating, not a settled covenant, so
  "negotiation" in `l` is kept. It stays a reading.
- Changing ricos omnes "rich men" in `l` (124-125 has the same) or "noblemen" in `i`. Both are kept.

## Pass 2: gloss.json

Errors:
1. ést · this was glossed as the demonstrative adjective "este — this … = este". It is the pronoun éste, cut short and
   accented, 'this one' · rewritten to match the unit.
2. troçida · "= trocida" is an invented modern form · now "= pasada".
3. odir · "with Pidal's od[ir]" put the brackets on the wrong letters. Pidal italicizes od ([od]ir) · corrected. The
   lemma is now odir (= oír).
4. levad · this gave only "take, bear … 'take (them)'" (= llevad), which contradicted the unit · now "up, rise!" (as se
   levó en pie), with 'carry (your arms)' kept as a possible reading, matching the unit.
5. somo (broaden added) · the only known entry is "somo — top, summit". Here somo' = somos, so the reader's token "somo"
   was glossed wrongly · added "· also somo' — we are (= somos …)".

Weak:
6. tollies · "-ies for -iese, singular" did not name the person or the loss of -e · now "1st/3rd sg., tolliesse with its
   -e lost, printed unaccented, as pudies = pudiesse", with the person read from context.
7. mandédesle · "the mood is a reading" was wrong. -edes from mandar can only be present subjunctive, so only its use as
   a polite command is interpretation. "le 'it'" is the horse, and "= mandad que se le tome" is not a modern form · now
   "le 'him', the horse", "= mandadle".
8. enpeçó · the lemma "empeçar" was not the text's spelling · now "enpeçar". The nos = non + se is kept.
9. vencidos · the example gloss "'but not of (our) being beaten'" · now "ca de vencidos no 'and not (of us) beaten'", as
   in the unit.
10. __broaden__ passar · "'to pass, fall (to)' … 'it is to pass to us' … = recaer" did not match the unit · now "a passar
    es por nos 'it is for us to carry through'", with Pidal's note to 3528 and "= nos toca cumplirlo".
11. __broaden__ acuerdan (added) · the known entry gives only "they agree". Pidal's sense here is 'están preparados' ·
    added, with 'agree' kept as possible.
12. conloyó · the placeholder lemma "conloyar" was given as fact · now "conloar (or conloyar)", with Pidal's sense and the
    note that he does not give the infinitive. The unit's note was aligned.

Style:
13. castigó · added the parallel castigar los he (v. 229).
14. rebtedes · added "culpéis" (Pidal) beside "= retéis".
15. sedielos, repintiendo · sedielos now names seer 'sit, be' + gerund. repintiendo now reads 'they begin to repent', as
    in the unit, rather than "are going on repenting". __broaden__ mover now reads 'put Babieca to the run' rather than
    "through his paces", with "= arremeter" from Pidal's arremeterlo.

Added to `__broaden__` (not errors):
- ca: ca … no 'and not' (v. 3529).
- corredor: al corredor 'at the run' (a reading; Pidal gives no note).

Left as they were: mandástesme, havrie, segudador, toller, luégos, firmes, atendieron, apartar, matassen, belaron,
rogaron, juntaron, ningun, metien, arman, castigando, garçi, dixiéronlo, lidiassen, repentidos, dixiérongelo, sacastes,
otrosí, farán, salid, lidiedes, salides (present indicative is correct), fuéredes, vençidos, buscastes, repisos and
querrien. Of the broaden entries, cometer, partió, han, aver, ninguna and andidieron were left. crieban (known, present
indicative) was right; the unit was corrected to match it.

## Readings left uncertain
- 3513: al corredor, 'at the run / at a gallop'. Pidal does not gloss it.
- 3517: tollies, the person. 'If I took him' is read from context; 'if one took him' is possible. The form itself is
  secure.
- 3551: se acuerdan. Pidal's 'are ready' is followed; 'are agreed, of one mind' is possible.
- 3554: Andidieron en pleyto, 'they set about negotiating / pleading'. There is no note.
- 3558: conloyó, the infinitive (conloar or conloyar). The sense is Pidal's.
- 3562: Levad, 'up, rise', against 'carry (your arms)' (levar = llevar). There is no note.
- 3564: nada non mancará, por los del Campeador, 'nothing will fail through the Campeador's men' (on the model of v. 3312).
- 3518–19: seer segudador rendered freely in `i` ("ride them down").
