# virgil-011 (G. I.1–117) — adversarial review, 2026-12-06

Two full passes over all 37 units: grammar, quantity, attribution and realia claims in `n`; `t`→`l` word by word; `l`↔`i`;
remembered English; the print's question marks; small letters. All 117 lines were also scanned by hand against the scanner's
output. Edits were made by script: load the JSON, change `about`/`l`/`i`/`n` by exact replacement, write with
`virgil_lib.jdump`. Nothing was retyped. The script asserted that every unit's `t`, `ln`, `p` and `v` are unchanged, that
`title`/`titleEn`/`part` are unchanged, that every `l` has as many line breaks as its `t`, and that no `sc` exists. 27 of 37
units changed, plus `about`. No speech marks in this part (Georgics TEI). There are three sections (1, 43, 71), and `p` is
right on all three.

**`draft.py` predates this review** and was not updated. `make_units.py` must not be re-run, because it would overwrite these
edits. `units.json` is the source of record for this part.

**MAJOR, not fixed here (outside my remit): the build refuses this draft.** Unit 31 (104–106) ends on *sequentis*. The print
has no punctuation after it (Greenough prints no comma at the ends of 105 and 106, as the drafter reported). `build_virgil.py`
fails any unit that "does not end at punctuation". I reproduced the build's tiling check, and this is its only error.
Joining units 31 and 32 would give a six-line unit (104–109), which the five-line limit forbids. The re-cut needs a change
to `t`, which this review may not make. Proposed re-cut, which keeps every word of the current English:

- **unit 31 → 104–107**, `t` ending `…aestuat herbis,` (4 lines, ends at a comma). `l` = the present three lines +
  `\nand, when the scorched field with dying swelters plants,`. `i` = "What need is there to speak of the man who, once his
  seed is thrown, comes to grips with his fields hand to hand and knocks down the mounds of poor, sandy soil, then brings the
  river in over his crops, with runnels that follow where it leads, and, when the field is burnt up and sweltering and its
  plants are dying,". `n` = the present unit-31 note + the present unit-32 note from 'cum exustus' to 'with its plants dying'.
- **unit 32 → 108–109**, `t` = `ecce supercilio clivosi tramitis undam\nelicit.`. `l` = "look, from the brow of a sloping path
  the water\ncoaxes out?". `i` = "look — draws the water out from the brow of a sloping channel to come down to it?". `n` = the
  rest of the present unit-32 note ('ecce' … "Greenough ends the question with a full stop.").

In `draft.py` this is a change to the cut ends: (106, 'sequentis') → (107, 'herbis,') and (109, 'elicit.') stays. The
`l`/`i`/`n` of the two units then need to be carried over from this `units.json`, not from `draft.py`.

The build's scansion step was reproduced in a scratch script: the scanner on the units, `scan-fixes.json` applied with the
build's word check, then the validator's six-feet / 12–17 syllables / foot-pattern check. All 11 new fixes apply and all 117
lines pass. `build_virgil.py` has no dry-run mode, so the build was not run. It would stop at the tiling error above in any
case.

## Changes to units.json

| ln | field | before → after | severity |
|---|---|---|---|
| about | — | "Greenough's text is set in three paragraphs, at lines 1, 43 and 71" (the Georgics TEI has no paragraphs; these are Perseus's sections, per conventions) → "The text is divided into three sections (Perseus's), at lines 1, 43 and 71." | minor |
| about | — | "held together … by commands that arrive only at the end" (*adsis* at 18 is a command in the middle) → "with its verbs held back ('adsis' at 18, the commands to Caesar at 40–42)" | minor |
| 5–9 | n | "Chaonia is the part of Epirus where Jupiter's oracle spoke from an oak at Dodona" (Dodona was not in Chaonia proper; *Chaonius* is the poets' word) → "'Chaonian' is the poets' word for Epirus and for Dodona there, where …" | minor |
| 10–12 | n | "'Dryades' is a Greek nominative plural, its -es short" (here vocative, and the syllable is long before *-que*) → "a Greek plural (vocative here), its -es short, though in 'Dryadesque' the syllable is long by position" | minor |
| 12–14 | n | "'frementem… equum' frames line 12 and runs over" (*frementem* ends 12 and *equum* stands in 13, so nothing is framed) → "'the snorting horse', split over the line-end" | minor |
| 16–20 | n | "'Minerva inventrix' is read 'Minerv' inventrix'" (**false**: *Minerva* ends line 18, and nothing is elided across a line-end; the scanner rightly has 18 end *-ner-va×*) → "nothing is elided between 'Minerva', which ends line 18, and 'inventrix'" | minor |
| 16–20 | n | "the boy who showed … the hooked plough', Triptolemus of Eleusis" (Virgil does not name him; stated as fact) → "most likely Triptolemus of Eleusis, as Servius takes him" | minor |
| 32–35 | n | "the stars later called Libra" (Virgil himself says *Libra* at G. 1.208) → "the stars also called Libra (Virgil uses that name at 208)" | minor |
| 56–59 | n | "'ut Tmolus' — the u is long by position" (the vowel is short; the syllable is long) → "the syllable 'ut' is long by position before Tm, though its u is short" (as virgil-010's *sub-icit* correction) | minor |
| 56–59 | n | "'Eliadum' is a Greek genitive plural" (*-um* is the Latin ending, on a Greek-derived adjective) → "the genitive plural of 'Elias', a Greek adjective, 'of Elis'" | minor |
| 60–63 | l | "Deucalion into the empty stones threw world" (puts *in* before the wrong noun, giving "into the empty stones") → "Deucalion stones threw into the empty world" | minor |
| 67–70 | n | "'illic, officiant' 'ill' officiant' (elision)" (**false**: *illic* ends in a consonant, and the scanner rightly has *il-lic of-*) → "'illic' ends in a consonant, so nothing is elided before 'officiant'" + scansion of 70 (fix G1.70) | minor |
| 97–99 | i | "and so is the man who" (no antecedent: the previous unit's `i` ends "… looks down at him from Olympus on high;") → "and the fields are helped as well by the man who" | minor |
| 111–113 | l | "as soon as the furrows level the sown things?" (reads with the roles reversed; *sata* is the subject, as the note says) → "as soon as the sown things level the furrows?" | minor |
| 115–117 | n | "'cavae… lacunae' frames the line" (the line opens with *unde*) → "frames 'tepido sudant humore'" | minor |
| 1–5 | i | "What makes the cornfields glad;" (listed among the avoided phrasings in new-renderings.md, yet used) → "What gives the cornfields their gladness;" | style |
| 5–9 | i | "the newly found grape" (close to a familiar "new-found grape") → "the grape, a new discovery," | style |
| 14–15 | i | "dweller in the woodlands … crop the rich thickets of Ceos" (near-verbatim a familiar prose version) → "you who keep the woodlands … graze the lush brushwood of Ceos" | style |
| 24–28 | i | "whether you will choose to watch over cities …, so that the great world welcomes you as the giver of its harvests and lord of its seasons, wreathing your temples with your mother's myrtle" (a cluster of a familiar version's wording) → "whether you will wish to visit our cities and take the lands into your keeping, and the whole wide world receive you as the source of its crops and master of its weather, binding your brow with the myrtle of your mother" (also "which company of the gods will soon have you is not yet known" → "no one yet knows which gathering of the gods will soon have you among them") | style |
| 29–31 | i | "god of the boundless sea" (familiar wording) → "god of the measureless sea" (*inmensi*) | style |
| 32–35 | i | "the blazing Scorpion is drawing in his arms for you" → "the fiery Scorpion is pulling in his arms to make room for you" | style |
| 36–39 | i | "whatever you are to be" (the familiar "whate'er thou art to be") → "whatever you become" | style |
| 50–53 | i | "the changing moods of its sky" (familiar "wavering moods of the sky") → "the changing ways of its weather" | style |
| 56–59 | i | "how Tmolus sends us the scent of saffron, India its ivory, the pampered Sabaeans …" (familiar "Tmolus sends us saffron fragrance") → "how the scent of saffron comes to us from Tmolus, ivory from India, from the pampered Sabaeans …" | style |
| 67–70 | i | "so that weeds do not choke the thriving corn" (familiar "lest weeds choke the gladsome crops") → "do not get in the way of the thriving corn" (*officiant*) | style |
| 71–72 | i | "you will let your fields lie fallow once they have been reaped, and leave the idle ground to set firm as it lies unused" (close to a familiar version) → "Every other year, too, you will leave the reaped land to rest as fallow, and let the idle field set firm as it lies unworked" | style |
| 73–76 | i | "the bitter lupin with its brittle stalks and rustling thicket" (familiar "the bitter lupine's brittle stalks and rustling forest") → "the bitter lupin, with its stalks that snap and its thicket that rustles" | style |
| 77–78 | n | added scansion: "'lini' has a long i (līnum), 'seges' two short syllables" (fix G1.77) | style |
| 79–81 | n | "'alternis' — 'by alternation', changing crops, as at 71" (at 71 it is fallowing) → "the word of 71, here taking in the change of crop as well as fallowing" | style |
| 79–81 | i | "only do not be ashamed to glut … rich manure, or to scatter grimy ash over worn-out fields" (familiar "be not ashamed … scatter grimy ashes over exhausted fields") → "only do not think it beneath you to glut the dry ground with rich dung, or to fling dirty ash across fields that are worn out" | style |
| 82–83 | i | "In this way too the fields get their rest, by a change of crop" (familiar "Thus, too, by change of crop the fields find rest") → "So the fields rest in this way too, when the crop is changed" | style |
| 86–88 | n | added "'pinguia' has three syllables, gu as gw (pin-gui-a), as at 14" (fix G1.87) | style |
| 89–93 | i | "opens up more passages and unblocks the hidden pores" (familiar "opens more passages and loosens hidden pores") → "clears more channels and unstops the hidden vents" | style |
| 100–103 | i | "Nothing Mysia does with the plough makes her so proud, and Gargara itself stands amazed at its harvests" (familiar "no tillage makes Mysia so proud") → "Mysia never boasts so loudly of anything her ploughing does, and Gargara itself marvels at its own harvests" | style |
| 104–106 | i | "Why should I tell of the man who" (familiar "Why should I tell of him who") → "What need is there to speak of the man who" | style |
| 113–114 | n | added that Greenough ends this question too with a full stop (as the notes at 59, 109 and 113 say for theirs) | style |
| 115–117 | n | "'late' — 'widely'" → adds "both vowels long (lātē)" (fix G1.116) | style |
| 115–117 | i | "Above all if, in the changeable months, a river in flood breaks out and spreads a coat of mud far and wide …" (familiar "Above all, if in the changeful months … a coat of slime") → "Especially if, in the months when the weather is unsettled, a swollen river leaves its bed and lays a film of mud far and wide over everything, so that the hollows are left sweating warm water." | style |

Counts: **0 major, 15 minor, 23 style** (38 changes) in `units.json`. There is also **1 major finding not fixed here** (the
build refusal at unit 31 above) and **11 scanner errors** fixed in `scan-fixes.json` (below).

## Refused or kept findings (checked, no change)

- **Question marks (rule 5)**: handled consistently. The print ends the questions at 59 (*equarum.*), 109 (*elicit.*), 113
  (*sata.*) and 114 (*harena.*) with full stops. `t` keeps them; `l` and `i` give "?" at each, and in 104–109 only at the end
  (unit 32), with "," in `l`/`i` at the end of unit 31. The notes say so at 59, 109 and 113, and now at 114. Agreed.
- **No comma at the ends of 105 and 106**: agreed that this is the print (verified in `t`). `l` supplies commas for sense, and
  the note at 104 says the print has none. The trouble is structural (see MAJOR above), not one of rendering.
- **Small letters after a full stop** (109 *illa*, 113 *quique*) are Greenough's habit, not misprints. The notes say so. Agreed.
- **Transparent `l` order putting a word beside the wrong noun in English**, kept as in virgil-010 (Ecl. 10.49); the note
  explains each: 8 "the Chaonian for a rich acorn exchanged ear of grain"; 29 "and your sailors / power alone worship" (*tua …
  numina*); 58–59 "rank-smelling Pontus / beaver-musk" (*virosa … castorea*); 78 "with Lethe's steeped sleep, poppies". The two
  that read as a different *construction* (60–63 "into the empty stones", 113 subject and object reversed) were changed above.
- 104 `l` "What shall I say of him who": "of him" is not in the Latin, but the relative needs it to parse in English. The
  note explains *quid dicam* (and 111 *quid qui*). Kept.
- 47–48 note, Servius on *bis… bis* as four ploughings: from memory, but hedged ("Servius takes it as"), with the fallow
  reading given beside it. Kept. Other from-memory claims checked and kept: Servius on Neptune's horse at Athens (12–13),
  Aristaeus on Ceos (14), Servius on Silvanus and Cyparissus (20), Pytheas and Thule (30), Erigone and Icarius (33), Od. 4.563
  (Elysium), the West Wind in February (44), Arcturus in September (68), Lucretius's *foedera naturae* (60), Ovid Met.
  1.313–415 (Deucalion), Macrobius Sat. 5.20 (*hiberno pulvere, verno luto*), Ecl. 1.42–43 (prayers to the living Octavian),
  Ecl. 9.13, Ecl. 10.14–15, 10.24 and 10.74 cross-references.
- 5–6 *clarissima mundi lumina* as sun and moon, separate from Liber and Ceres: the usual reading. The ancient identification
  of Liber and Ceres with the sun and moon was not added; it is a refinement, not a correction.
- **Notes over 140 words** (the validator warns): 14 notes, among them 1–5 (198), 5–9 (205) and 16–20 (213). All were already
  over in the draft, and this review added at most a sentence. Not cut. This is a warning, not a refusal.
- **Advisory: none, agreed.** Erigone's suicide is a one-clause mythological gloss in a note, not narrative.
- **Remembered English**: checked for every unit, especially 1–5, 30, 40–42, 43–46, 63, 99 and 100–103. 1.30 ("farthest
  Thule", proverbial), 40–42, 43–46 and 63 are kept as the drafter left them. 97–99 "laying down the law to his fields" is kept.
  The rewordings above are recorded in new-renderings.md, both in the 1.1–5 row and in a new "Reworded in review" table.

## Scansion (all 117 lines hand-scanned)

Scanner errors, all entered in `scan-fixes.json` with reasons. **11 added, all 11 unflagged.** The one flagged line, G1.8
*Chaoniam* (COSTLY 2.0), is right: *Chā-ŏ-nĭ-ăm*, *pin-guī*, as the drafter's note gives it.

| key | flagged? | error |
|---|---|---|
| G1.2 | no | *ad-iun-gĕ-rĕ*, consonantal i after the prefix; the scanner read *a-di-un*, made *ad-* short and added a syllable (15 for 14) |
| G1.4 | no | hiatus *pecorī, apibus* at the pause; the scanner elided *pecori* and made *ăpĭ-* long |
| G1.9 | no | *Ăchĕlōĭă* five syllables; the scanner ran *-oia* into two long syllables |
| G1.14 | no | *Cē-ae* two syllables, *pin-guĭ-ă* three; the scanner had *pingu-ia* and *Ce-a-e* (short *Ce*) |
| G1.55 | no | *in-iussa* (consonantal i) and *fētūs*; the scanner read *i-ni-us-sa*, *fĕ-*, *ā-lī-* (16 syllables for 15) |
| G1.61 | no | *nātūră lŏcīs*; the scanner made *na*, *tu* short and *-ra*, *lo* long (right count, wrong quantities) |
| G1.70 | no | *nē dēsĕrăt* (and *-rat* short before *humor*); the scanner made *ne*, *de* short and *se*, *rat* long |
| G1.77 | no | *līnī* long (*līnum*, as G. 1.212), *sĕgĕs* short-short; the scanner had the reverse |
| G1.82 | no | *rĕ-quĭ-ēs-cunt* four syllables; the scanner made *requ-* one long syllable (14 for 15) |
| G1.87 | no | *pin-guĭ-ă* three syllables (as 14); the scanner had two long ones (14 for 15) |
| G1.116 | no | *lātē tĕnĕt*; the scanner made *la*, *te* short and *te-net* long |

Confirmed correct by hand (no entry): every other line, including the drafter's watch list. 1.12 and 1.14 *cui* one syllable.
1.18 *Tĕgĕaeĕ* four syllables. 1.33 *Ērĭgŏnēn*. 1.62 *Deu-* one syllable. 1.106 *dein-de* two syllables. 1.89 and 1.91 *seu*
one syllable. 1.81 *inmundum iactare* and 1.104 *dicam iacto* not elided (consonantal i). 1.42 *ad-suēs-cĕ*. 1.49 *illĭus*.
1.109 *lēvia*. 1.71 *īdem* (four spondees). Also: *Tēthȳs ĕmăt* (31), *tĭbī* long at the pause (34), *Ĕlŷsĭōs* (38),
*līquĭtŭr* and *pūtris* (44), *ăgrĭcŏlae* with *a* long before *gr* (48, 101) but short in *ăgrēstis* (41), *Tmōlus* with *ut*
long by position (56), *Ēlĭădum … Ēpīrŏs* (59), *tenuēs* three syllables (92), *ūmĭdă* (100), *Mȳsĭă* (102). Where the scanner's
‖ sits at a different caesura from the sense pause, the quantities are right and no entry was made.

## For QUESTIONS.md

- **virgil-011 cannot build as cut**: unit 31 ends at 106 *sequentis*, which has no punctuation in the print. The proposed
  re-cut (104–107 ending *herbis,* / 108–109) is above. It needs `t` changed, so it goes to the owner or drafter, not to review.
- `draft.py` is stale against the reviewed `units.json`. Do not re-run `make_units.py` for this part without first carrying
  these edits into `draft.py`.
- Scanner watch list, added: all 11 of Georgics I's first part were unflagged. Consonantal i after *ad-* / *in-* again
  (*adiungere*, *iniussa*). Greek *-ōïa* run together (*Acheloia*). *pinguia* read as two syllables (14, 87). *Cēae* split.
  Hiatus after a long dative *-ī* (*pecori*). And four plain quantity reversals with the right syllable count (*natura locis*,
  *ne deserat*, *lini … seges*, *late tenet*), which only a syllable-by-syllable check catches.
