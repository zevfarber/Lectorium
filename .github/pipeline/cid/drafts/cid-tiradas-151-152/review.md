# Review: cid-tiradas-151-152 (vv. 3646–3730; tiradas 151–152, the end of the poem)

**Counts.** Pass 1 (units.json): 4 error · 7 weak · 4 style (15 units changed). Pass 2 (gloss.json): 4 error · 10 weak ·
5 style (19 entries changed). Of these, 5 broaden entries were added (tornasse, metiól, adobó, vençudo, razón) and 1
existing broaden entry (por) was corrected. No entry was removed.

**What was checked.** I checked all 35 units against the pinned packet, conventions.md, the pilot and the published
parts. The published parts were searched for Colada (v. 3191), the bracket practice in `l` (Martin[o], Dí[a]g, R[o]y,
s[o]s, su[e]s, fi[d]eles, mu[o]rt, el[le], o[d]imos), cab/cabo (v. 56), cofia, guarnizón, encamar, ensayar, Valençia la
mayor, a guisa de menbrado, prísos a la barba and arrancado. On the scan I read PDF pp. 356–362 (printed 352–358) whole
at zoom 1.4. p. 356 ends at v. 3645, so the rubric of 151 is on p. 357, as the drafter says. I made clips at zoom
2.5–8 of these: the margin label and footnote "3662" (both clearly 3662), crebanto (no accent), falssó[l]e, alçanca
(printed so: ç then c), the colophon lines of the 3730 note, leído (accented), salía (accented) and decían (an accent
is probable but faint). I compared both rubrics and every footnote quoted in the notes letter by letter with the print:
3651, 3652, 3655, 3659, 3662, 3666, 3672, 3685, 3689, 3691, 3693-94, 3707, 3709, 3715, 3721, 3724, 3727 and 3730. The
Spanish quotations are exact. Two English renderings of them were wrong (see 1 and 4 below). The paragraph indents at
3657, 3668, 3693, 3698, 3708, 3717 and 3726 are as the notes say. I also read PDF p. 282 (printed 278) for Pidal's note
on v. 2376, which is printed against 2367. These cross-references were checked in source/established: 56, 102, 579,
789, 1162, 1154, 1373, 1513, 1663, 1862, 2376, 2437, 2476, 2500, 2563, 2669, 2829, 3009, 3185, 3191, 3280, 3398–99,
3420, 3535, 3607, 3629, 3631, 3636, 3641, 3642 and 3644.

The `t` fields joined by "\n" equal the packet's 83 verses, in print order (3662 between 3659 and 3660). This was
checked by script (`rev151/check.py`) before and after every edit. Every `l` has as many lines as its `t`. The text is
NFC, and no `i` or `n` contains a newline. The keys of gloss.json are the keys of novel-forms.json plus `__broaden__`.
Every broaden entry starts with its known-forms.json entry whole + " · also " (asserted). Every token of the text
(brackets stripped, lowercased, apostrophes split) is covered by known-forms.json or gloss.json. The scripts are in the
scratchpad `rev151/`: `edit_units.py` and `edit_gloss.py`, and the originals are kept as `units.orig.json` and
`gloss.orig.json`.

## The colophon (3730) and conventions.md

Pidal's footnote to 3730 (PDF 362, printed 358) prints the explicit as "Per Abbat le escrivió en el mes de mayo, / en
era de 1345 años." followed by "Es decir, año de Cristo 1307." I read it at zoom 4. The page says nothing about the date
being doubtful, read otherwise, or erased. conventions.md ("The manuscript and honesty") gives "era de mill e CC XLV",
AD 1207. That is not what Pidal prints on this page, and this page is the only allowed source for the date. The
drafter's note quoted Pidal correctly but added "(the date as Pidal prints it here)". That phrase hints at a rival date
which the page does not support, so it was removed (change 3). The conventions.md line is outside this part's files and
was left alone. **For the owner:** that line contradicts the only Pidal page in our sources that gives the date. Either
it should say "era de 1345 = AD 1307 (Pidal 1923, note to 3730)", or it needs a source that we are allowed to use.

## Pass 1: units.json

Errors:
1. 3657–3662 (unit 5) · n · error (source + structure) · The note said Pidal's 2376 sense was 'try'. His note on v. 2376
   (p. 278, printed against "2367") reads "ensayar 'probar, usar un arma', 2414, 3663". So it gives 'try, use a
   weapon', and it cites this very line as **3663**. The margin and the footnote here print 3662. Pidal's
   cross-reference and his margin therefore disagree about which number of the 3660–3664 slot is the empty one · the
   note now quotes the 2376 gloss correctly, reports the 3663 cross-reference, says the point is uncertain, and keeps
   the printed 3662 (print followed, per conventions).
2. 3671–72 (unit 10) · n · error · The rubric "El padre de los infantes declara vencida la lid" was translated "declares
   the combat lost". vencida la lid means 'the combat won/decided' · now "declares the combat decided".
3. 3730 (unit 34) · n · error (honesty) · "(the date as Pidal prints it here)" suggested that the date is disputed, which
   Pidal's page does not say · now "(the Spanish era runs 38 years ahead of the year of Christ)". The quotation and the
   English for 1345/1307 are unchanged and exact.
4. 3688–89 (unit 17) · n · error · The English of Pidal's 3689 note gave "(volvió a usarla)" as "(he made ready to use
   it again)". It means 'he used it again' · corrected.

Weak:
5. 3673–75 (unit 11) · l/i/n · weak · Firiénsse is firién + se, the imperfect (firién = herían), but `l` had
   "They-strike-each-other" and the note gave no tense · `l` is now "They-were-striking-each-other", `i` is now "They
   were striking each other such great blows upon their shields", and the note names the imperfect. This matches the
   150-150b review's handling of firiensse at v. 3623.
6. 3681–82 (unit 14) · n · weak (honesty) · que non cab el coraçón was given as settled. Pidal has no note, and the half-line
   is elliptical (the glosser raised a caber reading) · the note now says that 'not near the heart' is the likelier
   reading but not certain.
7. 3685–87 (unit 16) · n · weak · tuerta 'twist, wrench' did not say that Pidal's paraphrase has tirón; la lança = the
   iron head was stated as fact · Pidal's tirón is added with the source of 'twist' (tuerto), and the head reading is
   now marked "apparently".
8. 3702–04 (unit 23) · n · weak · fo was called "the ó-assonance form". It stands mid-line, not at the assonance · now "the
   old form, printed in roman here (elsewhere Pidal often restores its o in italics, f[o])".
9. 3714–16 (unit 27) · n · weak (honesty) · "we follow Pidal" did not say what Pidal's reading is · the note now says that
   his note takes the estates from the daughters' side, which makes them the ironic holders, that the Infantes are also
   possible, and that the reading is uncertain.
10. 3724–25 (unit 31) · n · weak · "alçanca = alcança" passed over the printed form · now "alçanca, so printed (the ç and
    the c apparently changed places), = alcança". The scan shows alçanca. The pinned text is right and was not touched.
11. 3666–67 (unit 8) · n · weak (consistency) · sacól and mesurándol were analysed as + le, while Pidal paraphrases 'lo
    sacó', 'apartándolo' (the horse), and the glosses have l(o) · the notes now read "+ l (Pidal 'lo sacó')" and "+ l, the
    horse (Pidal 'apartándolo')".

Style:
12. 3650–52 (unit 2) · i · style · moncluras was "laces" in `i` but "straps" in `l` and in the note (Pidal 'correas') · `i`
    is now "straps".
13. 3678/3680 (unit 13) · n · style · [cr]ebanto read as crebantó · the note now adds that the accented form crebantó is
    printed at v. 3631.
14. 3711–13 (unit 26) · n · style · "prenderse a la barba … as at vv. 1663, 2476, 2829, 3185, 3280". Three of those lines
    have a la barba se tomó · now split: prísos a la barba at 1663 and 3280, a la barba se tomó at 2476, 2829 and 3185.
15. 3719–21 (unit 29) · l · style · "th[e]ir" put a bracket in `l` for a letter restoration (s[o]s). The house practice,
    and the drafter's own, is to write such letters plain in `l` · now "their".

Verified and left:
- Both rubrics, letter by letter. The tirada 151 rubric is on PDF 357 (p. 356 ends at 3645).
- The 3662 transposition and the absent 3663, with the addition in 1. The absent 3679 (3680 follows 3678 across the turn
  from p. 354 to p. 355). The full stop after 3674. The lower-case "por" opening 3702. The wholly italic second half of
  3726, bracketed as [mio Çid de Valençia señor] in `t` and `l`.
- Every grammatical label I checked against its form: escaparie (conditional), ráxol (strong preterite of raer),
  vençida avedes (participle agreeing), Otórgangelo, nol firgades (present subjunctive as a negative command),
  el[le] (paragogic -e), Dexémonos, Andidieron, contesca (optative subjunctive), Passado es, Prísos.
- Names follow the house: Dí[a]g Gonçal[v]ez "Diego González", A[n]ssu[o]r "Asur González", Gonçal[v]o A[n]ssu[ó]rez
  "Gonzalo Ansúrez" (as at v. 3009), R[o]y Díaz "Ruy Díaz", don Elvira "Doña Elvira", fi[d]eles "judges", Valençia la
  mayor "Valencia the great", and the en buen ora formula with buen[a].
- The note at 3646–47 says the Çid gave Colada to Martín Antolínez at the court. This is right (v. 3191, published
  137-137b).

Findings refused:
- unit 8 `i` mixes present and preterite ("reins in … takes … stayed"). This was kept: it follows the epic tense-mixing
  of the line (asorrienda, present; sacól, preterite), and the note says so.
- unit 7 "deste espada … apparently on the pattern of el espada". This was kept: it is already hedged, and Pidal is silent.
- unit 8: the English of Pidal's 3666 note leaves out "3644, 3697". This was kept: the Spanish is quoted whole. Note that
  3697 ("Grandes son los pesares …") does not fit Pidal's point; this may be a slip in his print, and it is not ours to
  correct.
- unit 32 `i` "So may we all fare". This was kept: ffagamos is a stand-in verb (house: fazer as stand-in), and the note
  gives the literal sense.
- No `i` reads as a remembered translation. "Two of them have won", "Like prudent men they travel day and night" and
  "whether anyone likes it or not" all follow the grammar.

## Pass 2: gloss.json

Errors:
1. crebaron · error · "los colpes que les crebaron 'the blows that broke them'" misread the line. The subject is amas, the
   lances · now "tales foron los colpes que les crebaron amas 'such were the blows that both (lances) broke on them'".
   "with the r restored" is now "with the cr restored".
2. ráxol · error · "raxó, preterite" gave the wrong stress and form. Pidal prints ráxo, a strong preterite · now "ráxo,
   strong preterite 3rd sg. of raer, stressed on the stem", and "= le rayó, Pidal" replaces "= le raspó".
3. firiénsse · error · "perhaps a preterite, the sense is the same" cannot be right, because the preterite is firieron.
   "ferién" did not match the printed stem · now "firién", imperfect, "they were striking each other".
4. tornasse · error (coverage) · The known entry covers only the imperfect subjunctive (ques tornasse cada uno). Here it is
   tornar + se, an infinitive (Pidal 'tornarse') · broaden added: old entry whole + " · also tornar + se — to turn
   (oneself) (infinitive …; por tornasse de cara 'to turn about', Pidal 'tornarse'; = tornarse)".

Weak:
5. ensayava · weak · "v. 2376, where he glosses 'try'" · now "where his note (printed against 2367) has 'probar, usar
   un arma', 'try, use a weapon'".
6. asorrienda · weak (invented form) · "perhaps from a rein-word like sobrerienda" brought in a form that is not in our
   sources. "asorrendar (perhaps)" is now in the house style for a guessed lemma: "asorrendar (?)", with ie as in rienda,
   and the infinitive is said to be a guess.
7. cab · weak · "apocopated cabe, Latin capud" · now "apocopated cabo/cabe 'beside', from Latin caput, as cabo Burgos",
   which matches the units note (v. 56). The glosser's "perhaps rather a form of caber" is kept as the doubt.
8. alçanca · weak · "printed with c for ç" · now "so printed, the ç and the c apparently changed places, for alcança".
9. reçibiól · weak (consistency) · l(o) is now l(e), to match the units (a person, met with the sword).
10. metiól · weak (coverage) · The known entry is l(o) 'it, the horse', driven into the line. Here l is the dative 'into
    him' and the object is the lance · broaden added.
11. adobó · weak (coverage) · The known entry has 'prepared himself'. Here, with con, Pidal has 'como se arregló con Asur' ·
    broaden added: "adobarse con — he dealt with, settled matters with".
12. vençudo · weak (coverage) · The known entry has 'beaten (vençudo so)'. In vençudo es el campo the field is 'won,
    decided' · broaden added.
13. razón · weak (coverage) · No sense in the known entry covers esta razón 'this tale' at the poem's last line · broaden
    added: "account, tale".
14. por (__broaden__) · weak · "'in' of place after a verb of motion (por tierras de Carrión …)". The line (3697) has no
    verb of motion · now "'throughout' of place (grandes son los pesares por tierras de Carrión …)". The old entry is
    still whole.

Style:
15. crebanto · "with the r restored" is now "with the cr restored" (Pidal italicizes cr).
16. falssóle · "falsó" is now "falssó", as printed. "fittings" is now "harness", the house `i` word.
17. escarneçe · the lemma "escarnecer" (modern spelling) is now "escarneçer".
18. dexémonos · "dexémos + nos" is now "dexemos, its final s dropped before the enclitic nos".
19. cinquaesma · "= cincuesma" is now "= Pentecostés" (Pidal's gloss).

Glosser's doubts, checked and left (each is hedged in its entry):
- traviéssol: the split of the enclitic is a reading.
- tuerta: a noun from tuerto, a guess, with Pidal's tirón given.
- falssóle: the sense comes from the line; there is no note.
- ffagamos: a stand-in verb.
- mesurándol: Pidal's 'apartándolo' is given.
- señoras: 'queens' rests on v. 3399, reinas de Navarra e de Aragón.
- otórgangelo: ge 'to him'.
- odimos: preterite. A present reading is possible, and the sense is the same.

Findings refused:
- The known-forms entry fo says "of this part's three occurrences …", which pins it to a part. It is not in this part's
  files, so it is left for a glossary clean-up.
- The cid-glossary ensayar entry ('to try, use (a weapon)') is consistent with Pidal's 'probar, usar un arma'. No
  conflict exists, so nothing was changed there. The glosser had asked whether the two needed reconciling.

## Proposed for conventions.md (one line)
- firiénsse/firiensse imperfect "were-striking-each-other" (vv. 3623, 3673); guarnizón pierced by a lance "fitting" in `l`,
  "harness" in `i` (vv. 3636, 3676, 3681); mesurar "draw away" (Pidal 'apartándolo', v. 3666), kept apart from mesurar
  "scout" (v. 1513); encamar with an object "dislodge" (Pidal 'lo removió de la silla', v. 3685); biltança "disgrace";
  heredad quita "estate free of charges" (Pidal's note to 3715); cinquaesma "Pentecost"; razón (v. 3730) "tale";
  Gonçal[v]o A[n]ssu[ó]rez "Gonzalo Ansúrez" in `i`, father of the Infantes ("Count Don Gonzalo" kept where he is
  co[m]de don Gonçal[v]o); Pidal's own note to v. 2376 numbers the transposed "espada tiene en mano" line 3663 (margin
  3662: print kept), from cid-tiradas-151-152.
