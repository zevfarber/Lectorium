# virgil-029 (G. IV.228–332) — drafter's notes

38 units; paragraphs at 228, 251, 281, 315 (p:true on each, made by make_units.py; no unit crosses one). Cuts are listed at the
head of draft.py. `t` cut by virgil_lib.cut; no `sc` written. `titleEn` and `part` carry "G. IV.228–332". make_units.py printed
no SPEAKER / CROSSES / LINE COUNT / TOO LONG warning. Notes 29–163 words (231–235 and 267–270 are the longest; trim if wanted).
231–235, 281–285 and 290–294 are five lines. Long periods split at commas: 242–245 / 246–247 (*armis,*), 287–290 / 291–294
(*urget,*), 308–311 / 312–314 (*carpunt,*). 252 ends at Greenough's dash (*morbo—*): the *Si vero* condition is broken off and
picked up at 264 *hic iam… suadebo*; the 252 note says so. Every unit ends at a mark (the build accepts the dash).

## Print issues (for the reviewer / QUESTIONS.md)
- **268 *Arentesque*** — capital A in mid-sentence (267 ends *saporem* with no mark; the list of things to mix in runs on).
  Proposed as a rule-5b misprint for *arentesque* (the case fix is like G. 2.383 *thesidae* → *Thesidae*). **Not added to
  emend.json** (the drafter may not): if the run adds `{"ref": "G4.268", "part": "virgil-029", "print": "Arentesque", "read":
  "arentesque", "why": "misprint: capital in mid-sentence; the list of things to mix in runs on from 267"}` and re-runs packet.py
  and make_units.py, the 267 note already opens "The print has 'Arentesque', with a capital in the middle of the sentence, a
  misprint for 'arentesque', corrected here." If the run decides instead to keep the print (a capital is not a reading), that
  first sentence must change to say the print has the capital and it carries no meaning. `l`/`i` are unaffected either way.
- **No missing punctuation found.** Every place where the sense breaks has a mark in the archive. No unit ends unpunctuated;
  no section end is unpunctuated (250 *texent.*, 280 *canistris.*, 314 *Parthi.*, 332 *laudis.”*).
- Speech marks: the archive prints “ at 321 and ” at 332 (Aristaeus to Cyrene, wholly inside this part). `l` and `i` open
  with “ in the 321 unit and close with ” in the 329 unit; the units between carry none.
- Bracketed lines (Greenough's, kept in `[ ]`): 276 and 291–293. The 276 and 291 notes say Greenough judged them not Virgil's and
  that other editors keep them, worded as virgil-012 did for G. 1.135. `l` keeps the brackets line by line; `i` brackets the
  matching English.
- Not misprints (the edition's spellings or real forms): *Pleas* (233, short form of *Pleias*), *contunsos* (240), *stridit*
  (262, third-conjugation *strido*; Greenough has it also at Aen. 4.689), *siquem* (281, his usual one-word spelling, as
  *siqua*, *siquando* in the Aeneid), *adpone* (280), *carentum* (255, -um genitive plural of the participle; again at 4.472).

## Reading calls, for the reviewer to check
- 229–230 *haustu sparsus aquarum / ora fove*: *sparsus* middle, "having sprinkled yourself", *ora fove* "freshen your mouth".
- 234 *sidus fugiens… Piscis aquosi*: *sidus* object of *fugiens*, "fleeing the constellation of the Fish"; the note says which
  stars are meant is disputed.
- 239 *parces futuro*: "have a care for the future", *futuro* neuter dative with *parco*.
- 241 *recīdere* (from *caedo*), required by the metre.
- 243 *lucifugis congesta cubilia blattis*: taken as a loose nominative with *sunt* understood (the cells have become beetles'
  nests); note says the construction is loose.
- 244 drone and 246 moth: *adedit* / a verb understood from before.
- 249 *foros* = rows of cells ("gangways").
- 271 *amello* dative attracted to *cui*; amellus = Italian aster (note says so; hedged "usually identified").
- 285 *Arcadii… magistri* = Aristaeus (named at 317).
- 289 *circum… vehitur sua rura*: *circum* with *rura* or with the verb; both given.
- 291–293 subject *amnis* (the Nile); 292 *diversa… in ora* agreeing.
- 300–302 *huic… reluctanti… perempto* dative; *obstruitur* singular with the nearer subject.
- 310 *trunca pedum* genitive with an adjective of lacking.
- 316 *nova* nom. with *experientia*; *ingressus* acc. pl. of the noun.
- 324–325 *aut quo tibi nostri / pulsus amor?* and *quid me caelum sperare iubebas?* kept as two units (two questions).
- 328 *te matre* ablative absolute, bitter ("and you are my mother!").

## Outside claims kept general (no ancient author named)
Taygete one of the Pleiades, daughters of Atlas; Pleiades' dawn rising in May and dawn setting in November (231–235); bees thought
to dislike strong smells (228–230); the honey-bee dying when its barbed sting tears away (236–238); Arachne turned into a spider
after challenging Minerva (247); the Mella near Brescia (278); Canopus at the Nile's western mouth, Pella Alexander's birthplace,
Macedonian rulers of Egypt (287); "Indians" loosely of far southern and eastern peoples (293); Thymbra near Troy with a temple of
Apollo (323); Aristaeus son of Apollo and Cyrene, a country god (317). Aster amellus named from this word (271).

## References checked
In source/virgil-greenough.json: G. 1.133 (*extunderet*), G. 2.93 (*passo Psithia*), G. 4.177 (*Cecropias… apes*), G. 4.333–334
(Cyrene hears him: the 329 note says the next part opens with this), G. 4.355 (*Penei genitoris*: the river of 319 is the
Peneus, as the 317 `i` says). In ../aeneid/source/aeneid-greenough.json: Aen. 1.372 (*prima repetens ab origine*; our
aeneid-004 English read and `i` kept distinct), Aen. 3.85 (*Thymbraee*), Aen. 4.689 (*stridit*).

## Advisory
None. Checked against the Advisories section of ../aeneid/conventions.md (sexual violence always; graphic detail rarely; never
bowdlerize). Bee disease (251–263) is told in a few plain lines, like the cattle plague of virgil-026, which carried none. The
bugonia killing (299–302) is an animal killed for an agricultural rite in two and a half lines: stifled, beaten to death, its
innards pounded through the unbroken hide. It is brief and matter-of-fact, not lingered on, and no person is hurt; I judge it
below the "graphic detail" bar, but **the reviewer should look at 300–302** (`l`/`i`/`n` say plainly what the Latin says; nothing
softened). 308–311 (the bees forming in the decay) is told as wonder, not gore.

## Scansion (for the reviewer; nothing written to scan-fixes.json)
Packet flags 270 (COSTLY 4.0): the scanner's reading is right — *Cēcrŏpĭūmquĕ thy̆m(um) ēt grăv(e) ŏlēntĭă cēntaurēă*, D D D D,
a **spondee in the fifth foot** (*cēn-tau*) and *rē-ă* in the sixth: a spondaic line closing on the four-syllable Greek
*centaurēa* (ē from Greek ει). The 267 note says so.

I ran scan_latin.scan_line (report only) on all 105 lines. Nonzero costs at 232, 233, 243, 248, 268, 269, 270, 273, 284, 297,
311, 316, 317, 320–322, 325, 326, 328, 329, 332. **Unflagged errors I believe the scanner makes:**
- **232** (cost 1.8): it takes *Tay-* as one syllable and lengthens *simul*. Proposed: *Tā-y̆-gĕ | tē sĭ-mŭl | ōs tēr | rīs ōs |
  tēn-dĭt hŏ | nēs-tūm* (D D S S D S, 15 syllables), *Taygete* four syllables (as *Tāÿgeta*, G. 2.488).
- **233** (cost 1.8): it takes *Pleas* as one syllable and lengthens *et* before a vowel. Proposed: *Plē-ăs ĕt | Ō-cĕ-ă | nī sprē |
  tōs pĕ-dĕ | rēp-pŭ-lĭt | ām-nēs* (D D S D D S), *Plēăs* two syllables.
- **264** (cost 0): it reads *sŭ-ă-dēbō* with a short a; *suādeo* has long ā and in verse its u is consonantal. Proposed: *hīc
  iām | gāl-bă-nĕ | ōs swā | dē-b(o) īn | cēn-dĕ-r(e) ŏ | dō-rēs* (S D S S D S, 14 syllables). Same blind spot as virgil-028's
  G4.200 *suavibus*.
Read right by the scanner (check): 243 *stellio et* (i consonantal, o elided: *stēl | lyĕt lū-*), 297 *parietibus* (consonantal
first i, *pār-yĕ-tĭ-*), 241 *rĕcīdĕr(e) ĭnānēs*, 236 *supra est* prodelision, 300 *huic* one syllable, 301 *reluctant(i)
obstruitur*, 311 *āĕră* three syllables, 317 *Aristaeus* four syllables and *Pēnēĭă*, 291 *viridem Aegyptum* elided (initial
*Ae-*), 324 *genuist(i) aut*, 330 four elisions. No Greek *eu* in the part. No hiatus found. My own hand scansion of every line
found a six-foot fit with these readings.
