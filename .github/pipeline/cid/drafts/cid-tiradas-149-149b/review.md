# Review — cid-tiradas-149-149b (vv. 3409–3507; tirada 149, second part)

**Counts.** Pass 1 (units.json): 6 error · 7 weak · 4 style (17 changes, the length trim included). Pass 2 (gloss.json): 4 error ·
6 weak · 4 style (14 entries changed, 3 broaden entries added).

Checked: all 43 units (`t`/`l`/`i`/`n`) against the pinned packet, conventions.md, the pilot and the published parts
(grep of cid-tiradas-*.json for caboso, vagar, Aosadas, afarto, ocasión, rencura, De natura, Cras, plazo, guarnizones,
cofia, cordón, galardón, dexadas, mañas, tollió, respuso, yaquanto, dandos, lo so / lo s[o], and "ifantes de Carrión" in
`l`). The scan, PDF pp. 342–349 (printed 338–345), was read whole at zoom 1.4, with clips at zoom 4–8 of the footnotes to
3410, 3420 (last line), 3425, 3449, 3478 (tenia), 3485 and 3505 (negocies, así). The rubric of 149 (p. 338), every
footnote quoted (3410, 3413, 3420, 3425, 3443, 3449, 3460, 3469, 3477, 3478, 3483–84, 3485, 3493, 3494, 3500, 3502,
3505, the Zocodover footnote) and the cross-quoted 3394 and 3400 notes were compared letter by letter with the print.
The lost-folio prose (PDF 348–349), the heading of tirada 150, and the resumption at 3508 (labels 3510 and footnote 3509
printed) were checked against the last note. Cross-references checked in source/established: 120, 183, 226, 445, 887,
908, 963, 1356–57, 1365, 1643, 2133, 2231, 2618, 2728, 2761, 2846, 2994, 3002, 3029, 3094–3099, 3123, 3135, 3202,
3231–32, 3242–48, 3296, 3331, 3404.

The `t` fields joined by "\n" equal the packet's 99 verses in order (script, before and after editing). The packet also
equals source/established. No `t` changed, and every `l` has as many lines as its `t`. The keys of gloss.json are
novel-forms.json plus `__broaden__`. Every `__broaden__` key is in known-forms.json, and every value starts with the known
entry whole + " · " (asserted).

Edit scripts: scratchpad `rev149b/fix_units.py`, `rev149b/fix_gloss.py` (both rebuild from `rev149b/*.orig.json`);
`rev149b/check_t.py`.

## Pass 1: units.json

Errors:
1. 3425–3426 · n · error · Pidal's note was quoted with "que recibía juramento". The print (PDF 345, zoom 4) has
   "recibia", unaccented, while "hacía" is accented · now quoted as printed, and the parenthesis says so.
2. 3485 · n · error · Pidal's headword was quoted as "judizio". The print has "judisio": the letter is the same italic s
   as in prisieron, and the italic z of fuerzas and infanzones in the note to 3478 has a different shape (zoom 4).
   Precedent: "das pas" at 3385 · now "judisio (so printed, for judizio …)".
3. 3438–3439 · n · error · the cross-reference "(as at v. 2845)" for Minaya's primas was wrong: 2845 is "A Sant Estevan el
   mandado llegó" · now v. 2846 (que vinie Minaya por sus primas).
4. 3459–3460 · n · error · afarto was cited at v. 1642. It is at v. 1643 (afarto verán por los ojos) · corrected.
5. 3463–3464 · n · error · "Fine, present subjunctive of finir" is wrong: the present subjunctive of finir would be fina.
   Fine is from finar · corrected (and the gloss agrees).
6. 3419–3421 · n · error · the summary of Pidal's note to 3420 said "nephew of the Berenguer Ramón II whom the Cid
   defeated (the Poem alludes to him: firióm el sobrino, v. 963)". firióm el sobrino ('he wounded my nephew') refers to
   the nephew, Ramón Berenguer III, not to Berenguer Ramón II · now "the Poem alludes to this nephew".

Weak:
7. 3419–3421 · n · weak · que vos las dé was given with "the Çid its subject" as fact. dé is third or first person, so the
   king himself ('that I give them to you') is possible · now marked as our reading, with the alternative given.
8. 3473–3474 · i · weak · "I would rather go to Valencia than to the lands of Carrión" added a verb of motion that the line
   does not have (más quiero a Valençia) · now "Valencia is dearer to me than the lands of Carrión". The note keeps the
   reading that he will go home.
9. 3492–3494 · i/n · weak · `i` made the capiello and the cofia two garments ("his cap, and the coif"). The line sets la
   cofia de rançal in apposition with no e, and at v. 3094 the poem puts only the coif on his head · `i` is now "took off
   his cap — the coif of linen, white as the sun —". The note gives the apposition and keeps a separate cap as possible
   (uncertain).
10. 3489–3490 · n · weak · todo lo so was left without its parallels · now cites todo lo s[o] at v. 3098 and lo s[o] at
    v. 3248 ('what is his/their own'). The reading is still ours.
11. 3459–3460 · n · weak · the note did not say what part of speech afarto[s] is · it now says that afarto[s] is plural,
    used as a pronoun ('enough men'), and an adverb without the -s.
12. 3452–3453 · i · weak · "and to King Alfonso here": "here" was added, and âquel is 'to that' · now "and to that King
    Alfonso".
13. 3410–3413 · n · weak · v. 226 was described as the Çid's leave-taking "from Burgos". There he takes his leave of
    Santa María in Burgos · corrected.

Style:
14. 3410 · l · style · caboso was "accomplished". The published `l` has "excellent(-one)" (vv. 226, 908, …) · now
    "excellent". The note was aligned to match.
15. 3427–3428, 3436–3437, 3467–3468, 3485 · l · style · "infantes of Carrión" was lower case. The published parts write
    "Infantes" in `l` · capitalized.
16. 3449–3451 · l/n · style · señor[es] was rendered "ladies" in `l` with no bracket. That hid both the literal 'lord'
    (señor used of women) and Pidal's restored ending, and it did not match afarto[s] "enough[-men]" in this same part
    · `l` is now "lord[s]", and `i` keeps "ladies". The note explains this.
17. 3419–3421, 3504–3507 · n · style (length) · the validator WARNed that n was over 1600 characters (1737 and 1804) · both
    notes are trimmed with no loss of substance. The 3505 parenthesis now reads "(the label prints only '05; negocios is
    blotted and looks like negocies)".

Verified and left (no change):
- The rubric remainder (first note), letter by letter: "a todos" ends the quoted part; the cited page is p. 338.
- The lost-folio note. The rubric's "(Laguna. Prosa de la Crónica de Veinte Reyes.) El rey sale de Toledo con el Cid.
  Manda a éste correr su caballo" is exact. The prose summary matches PDF 348–349, the Zocodover footnote is
  paraphrased correctly, and the verse resumes at v. 3508 in tirada 150.
- The quotations of the notes to 3410 ("v. 226", clipped at zoom 6), 3413, 3420 (first sentence and last clause), 3443,
  3449 (teníais accented, legitimas apparently not), 3460, 3469, 3477, 3478 (tenia unaccented, confirmed at zoom 6),
  3483–84, 3493, 3494, 3500, 3502.
- 3505: "así" is accented (zoom 8). The "negocios" reading is kept, because the letter is a blot (see Refused).
- The Çd misprint, the —“Yo dash, Pidal's indents (3429, 3457, 3463, 3467, 3492), the full stops after [dos] and
  Alfons, the small a of assí and s of sea, and "razón?" with only the closing mark.

Refused:
- 3505 "negocies": not quoted as printed. At zoom 8 the letter is a filled blot, not a clean e (unlike the clear s of
  judisio), so the drafter's "negocios … looks like negocies" stands.
- 3400 "legítima": kept accented. At zoom 6 the second i appears to carry an accent.
- 3449 parejas "equals" in `l`: kept. Pidal's paraphrase ('como mujeres legítimas') is in the note, and `i` gives both.
- The Latin etymologies (intentio, cras, cappellum): kept. They are harmless, and none is offered as Pidal's.
- 3430 "as of king and of lord" in `l` (commo a rey e a señor): kept. pido vos takes a dative, and the English "of" reads.
- 3499–3501 `i` "who were on his side" (son, present): kept. It is ordinary epic tense-mixing in `i`.

## Pass 2: gloss.json

Errors:
1. diémoslos · this was given as a present ("we give them over"), with a subjunctive flagged as possible. diemos is the
  preterite (= dimos), Pidal's restoration, and his note points to the payment already made (vv. 3242–48) · now "we gave
  them", and the "(uncertain)" is settled.
2. ximenones · the etymology "'son of Jimeno'" is invented (the same fault was corrected at Simen[ones] in 144-149a) ·
  replaced by Pidal's note to 3394 (Enneco Semenones 'o Iñigo Jiménez').
3. rebtaron · "with syncope rebtar" misnamed the change. rebtar and reptar differ only in b/p spelling · now "spelt with b,
  rebtar = reptar".
4. vani-gómez · "Arabic beni 'sons of'" and the modern form "= Beni-Gómez" are not from Pidal · replaced by Pidal's note
  to 3443, with "= Vani-Gómez".

Weak:
5. afartos · "adverb" with a plural -s is self-contradictory · now plural, used as a pronoun 'men enough', with the
  adverb afarto (v. 1643) set apart. The "(uncertain)" is settled by Pidal's restored -s.
6. peláyet · the "(uncertain)" about his kinship is beside the point for a gloss · it now cites Pidal's rubric 'Gómez
  Peláez', and the flag is removed.
7. capiello · "the covering over the coif" was stated as fact, and "closest caperuza" was added · it now gives the
  apposition with la cofia and is marked uncertain, matching the unit.
8. ifançón · "fuerzas against vassals" misreported Pidal · now "the fuerzas o violencias of condes and infanzones 'que
  abusaban de su poder'".
9. __broaden__ parte · "of good standing" contradicted the unit's primary reading · now "on the good side, well disposed
  (a reading; 'of good family' possible)", still uncertain.
10. __broaden__ mano · "through King Alfonso's doing" is now "by King Alfonso's hand, on his behalf" (v. 3438, as v. 2231).

Style:
11. créçevos · the lemma "crecer" is now "creçer" (the text's spelling).
12. gómez · "'Beni-Gómez'" is now "also in Vani-Gómez".
13. fine · "of finar" is now named in the grammar.
14. __broaden__ pesar · a pesar de nos is now "to our grief, against our will", matching the unit.

Added to `__broaden__` (senses of known forms used here and not covered):
- señores: 'ladies' (señor used of women, with Pidal's restored -es, v. 3450).
- aosadas: the king's assent 'very well, by all means' (v. 3475; a reading).
- parejas: aver parejas 'to have as wives' (v. 3449, Pidal 'antes las teníais como mujeres legitimas').

Left as they were: ruégovos, otorgue, çd, otórgolo, otórgovosle (le 'it', leísmo, which is correct), metieron,
oviéredes, oyades, riébtoles, besaredes, llamar, responda, quissiere, salgamos, dixiestes, diga, entençión (still
uncertain, since Pidal gives no note), saliere, fablaron, contral, curiador, sobrelievo, pongo, begas, fagan, escape,
judizio, cumplir, enbiad, soltava, sacóla, fartan, catarle, anric, abraçólos, ruégalos, irme; broaden dé, mal, quiero,
fuerça, razón, tollió, soltó.

## Build and validate
`r3.py build` wrote cid-tiradas-149-149b.json and updated cid-glossary.json and stories.json. The first validate PASSed
with two WARNs (n over 1600 characters in units 4 and 42). The notes were trimmed (Pass 1, item 17), and after a rebuild,
validate gave PASS with no WARN.

## Readings left uncertain
- 3421: the subject of dé (the Çid, or the king, 'that I give').
- 3432: bien vos di vagar, read as 'I have held my peace through this court' (Pidal gives no note).
- 3433: mio at the line-end is counted as stressed mió for the ó assonance. This is our account.
- 3456: pora tod el mejor, read as 'a match for the best of them'.
- 3462: qué dixiestes o qué no, read as a threat.
- 3464: entençión 'dispute' (no note from Pidal).
- 3473–74: the Çid declines to name the place and prefers Valencia.
- 3475: Aosadas as assent ('very well'), against 'boldly' at v. 445.
- 3481: begas de Carrión, 'the meadowlands of Carrión'. The place is not identified, and there is no note.
- 3489: todo lo so, 'their whole part/duty' ('each his own' possible).
- 3492: capiello, the coif itself (apposition) or a cap over it.
- 3499: de buena parte, 'on his side' ('of good family' possible).
- 3503: the subject of priso is taken to be the king.
- 3505: the footnote word is negocios, printed as a blot.

## House renderings (proposed)
- caboso "excellent" in `l` (adj.; "excellent-one" as a noun), "worthy" in `i`. This is already the published practice.
- señor of a woman: "lord" in `l` ("lord[s]" for señor[es]), "lady/ladies" in `i` (v. 3450).
- más quiero A que B "A is dearer to me than B" in `i`, with no verb of motion supplied (v. 3474).
- tierra e onor "lands and lordship" in `i` (Pidal 'feudos', v. 3413), with onor "estate" kept in `l`.
- sobrelevar "stand surety, guarantee" (Pidal 'garantir, ser fiador', v. 3478); curiador "guardian" (Pidal 'guardador,
  protector', v. 3477).
- Gómez Peláyet "Gómez Peláez" in `i` (Pidal's rubric), with the manuscript form kept in `l`.
