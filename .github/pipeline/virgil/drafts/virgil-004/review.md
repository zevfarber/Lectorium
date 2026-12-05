# virgil-004 (Ecl. IV) — adversarial review, 2026-12-05

Two full passes over all 27 units (grammar and claims in `n`; `t`→`l` word by word; `l`↔`i`; remembered English;
speech marks; scansion of all 63 lines by hand against the scanner). Edits made by script (`virgil_lib.jdump`), applied
to `units.json` and, with the same substitutions, to `draft.py`; `make_units.py` re-run regenerates a byte-identical
`units.json` (checked with `cmp`). No `t`, `ln`, `p` or `v` touched (verified field by field against a copy taken
before editing); every `l` has as many line breaks as its `t`; no `sc` key; `title`/`titleEn`/`part`/`about` unchanged.
With the new scan fixes, `build_virgil.py virgil-004` builds (all seven fixes applied; scanner report: none) and
`validate_virgil.py virgil-004` prints PASS with no WARNs (the 4.62–63 note is now 139 words); the build outputs
(`virgil-004.json`, `stories.json`, `virgil-glossary.json`) were reverted afterwards and `git status` shows only
`drafts/virgil-004/` and `scan-fixes.json`.

## Changes to units.json — pass 1

| ln | field | before → after | severity |
|---|---|---|---|
| 18 (l. 20) | l | "and mixed with smiling colocasia will pour out acanthus." made *colocasia* the smiling thing and *acantho* the object, against the Latin and the note (*ridenti* agrees with *acantho*, ablative with *mixta*; *colocasia* is the object of *fundet*) → "and colocasia mixed with smiling acanthus will pour out." | major |
| 2 | l | "Not all people do orchards please" → "Not all do orchards please" ("people" added) | minor |
| 15 | n | added to *heroas*: "three syllables, hē-rō-ăs, the last short as in Greek" (matches new fix E4.16) | minor |
| 18 | n | "'colocasia' — neuter plural, a water plant of Egypt" → "the Egyptian bean … (the form may be neuter plural or feminine singular; 'mixta' agrees with it)" — the label could not be confirmed; both *colocasium* n. and *colocasia* f. are attested | minor |
| 23 | l | "will die also the serpent" → "will die both the serpent" (the note, rightly, reads *et… et* "both… and") | minor |
| 23 | n | "'veneni' is a genitive of description" → "the plant that looks harmless and is poisonous; 'veneni' goes with 'herba' ('the poison plant') or with 'fallax' ('treacherous in its poison')" (the single label is disputed) | minor |
| 26 | n | *heroum* "(hē-rō-um)" added (matches new fix E4.26) | minor |
| 29 | n | "'incultis… sentibus' … frames the line" (the line ends *uva*) → "frames 'rubens pendebit'" | minor |
| 31 | n | "'Pauca… vestigia' … frames the line" (*fraudis* follows) → "is spread across the line" | minor |
| 37 | l | "when now strengthened a man you will have made age" read *te* as the subject → "a man has made you age" | minor |
| 46 | n | "Greenough prints their two words here" (the speech is three words, *Talia saecla … currite*) → "their words" | minor |
| 46 | n | "'talia saecla' its object" → "is usually taken as its object" (*saecla* has also been read as a vocative) | minor |
| 50 | n | "'nutantem… mundum' … frames the line" (*Aspice convexo* stand before it) → "'convexo… pondere' … interlocks with 'nutantem… mundum'" | minor |
| 55–57 | l | "to this one his mother although and to this one his father stand by" → "the mother … the father" ("his" ×2 added) | minor |
| 55 | n | "'adsit' is Greenough's spelling of 'assit'" cut: *adsit* is the ordinary spelling, not an oddity of Greenough's | minor |
| 58–59 | i | "should Pan himself compete … Pan himself would own" (*etiam* is "even", as `l` and `n` say) → "should even Pan compete … even Pan would admit" ("own … defeated/lost" also a familiar wording) | minor |
| 62–63 | l | "with his table … with her bed" → "with a table … with a bed" (possessives added) | minor |
| 8–10 | i | "under whom the iron breed will first give way, and a golden race spring up across the whole world: your own Apollo is king now" → "in whose time the iron breed will first come to an end and a race of gold rise up over all the earth: it is your own Apollo who reigns now" (close echo of a familiar version) | style |
| 11–12 | i | "in your consulship, Pollio, yours … the great months begin their march" → "under you, Pollio — with you as consul — … will come in, and the great months set out on their course" (near-verbatim echo) | style |
| 15–17 | i | "a world his father's virtues have brought to peace" → "with his father's virtues he will govern a world at peace" (echo; the other construal the note gives) | style |
| 21–22 | i | "The goats will come home of their own accord with udders swollen with milk" → "The she-goats will make their own way home, their udders stretched with milk" (echo) | style |
| 23–25 | i | "Assyrian spice will grow on every side" → "and everywhere the balm of Assyria will spring up" (echo) | style |
| 26–28 | i | "to read of the glories of heroes and your father's deeds, and to understand what true worth is" → "read the praises of heroes and what your father has done, and come to know what true worth is" (near-verbatim echo) | style |
| 29–30 | i | "the reddening grape will hang from untended brambles, and hard oak-trees will ooze a dew of honey" → "grapes will hang red from brambles no one tends, and the hard oaks will sweat honey like dew" (echo) | style |
| 31–33 | i | "Yet a few traces of the old wickedness will lurk beneath, to bid men test … in ships, gird their towns with walls, and cut furrows into the earth" → "Still, some few remnants of the ancient wrongdoing will lie hidden underneath, and they will drive men to try … with their ships, to ring their towns with walls, to cut furrows in the ground" (structure and wording echo) | style |
| 34–36 | i | "a second Tiphys, and a second Argo to carry a chosen band of heroes … great Achilles will be sent to Troy once more" → "another Tiphys, and another Argo bearing a picked crew of heroes … once again great Achilles will be dispatched to Troy" (echo) | style |
| 37–39 | i | "when the strength of your years has made you a man, even the merchant will give up the sea, and no ship of pine … every land will bring forth every thing" → "when age has hardened you and made a man of you, the seafarer himself will turn his back on the sea, and no pine-built vessel will trade its cargo any more: all things will grow in every land" (near-verbatim echo) | style |
| 40–41 | i | "the sturdy ploughman too will now take the yokes off his bulls" → "the strong ploughman as well will now free his bulls from the yoke" (echo) | style |
| 42–45 | i | "and of its own accord scarlet will clothe the lambs as they graze" → "and the lambs, as they graze, will be dressed in scarlet unbidden" (echo) | style |
| 48–49 | i | "the time will soon be here" → "the time is close at hand" (echo) | style |
| 55–57 | i | "by Linus fair Apollo" → "by Linus beautiful Apollo" (echo; *formosus* as at 2.17) | style |
| 62–63 | i | "one whom his parents have not smiled on, no god has thought fit for his table, nor any goddess for her bed" → "one who has had no smile from his parents is not thought worthy by any god to share his table, or by any goddess to share her bed" (close echo); `new-renderings.md` row updated | style |
| 62 | n | trimmed from 153 to 139 words without loss: "most famous textual problem" → "famous crux"; "Quintilian, quoting the passage, appears to have read" → "Quintilian's quotation suggests he read" (still hedged); "Which Virgil wrote is still debated" cut (said by the editors' disagreement); the *hunc* sentence and the Hercules sentence tightened | style |

## Changes to units.json — pass 2

Pass 2 re-read every unit after the edits: every `l` against its `t` word by word, every `l`↔`i` pair, every framing,
elision and metre claim, the speech marks, and the new `i` wordings for fresh echo. Nothing further found; no edits.

**Totals (findings): major 1, minor 16, style 16.**

## scan-fixes.json (7 lines added: E4.10, E4.16, E4.26, E4.35, E4.49, E4.55, E4.57)

All 63 lines scanned by hand against the scanner. The packet flagged 49, 55, 57; **four of the five wrong scansions
were not flagged** (cost 0.0–0.3).
- **Scanner wrong, fixed (5):** E4.10 (*cāstă făvē Lūcīna*: scanner had ta and fa long, ve and Lu short; the main
  pause is after *Lucina*); E4.16 (*hērōăs ĕt*: scanner had he, ro short and as, et long — *et* before *ipse* cannot
  be long); E4.26 (*āt sĭmŭl hērōum*: scanner had si, mul long and he, ro short); E4.35 (*Hērōăs ĕrunt*: as 4.16,
  with the e of *erunt* made long); E4.57 (*Ōrphēi Cāllĭŏpēă Lĭnō*: scanner made *Orphei* three syllables, ran
  *-pea* into one and made the Li of *Lino* long).
- **Scanner right, entered as "confirmed by hand" to clear the COSTLY flag:** E4.49 (spondaic line, *īncrē|mēntum*),
  E4.55 (*Ōr|pheus* two syllables).
- Drafter's metre claims checked and confirmed: 4.4 *vēnit* perfect (the third foot *ī vē* needs it long, and *nit*
  is long before *iam*); 4.43 *suāve* two syllables (sua-, consonantal u; *ărĭēs* three); 4.49 fifth-foot spondee with
  a four-syllable close; 4.51 *terrasquē* lengthened in arsis before *tr*; 4.55 *Orpheus* two syllables; 4.57 *Orphei*
  two syllables by synizesis (now matched by E4.57); 4.58–59 *etiam* elided before *Arcadiā* (ablative, long final a,
  in both lines); 4.61 *tulĕrunt* with short e. 4.1 *Sīcelides* needs its first syllable long (scanner right; the note
  makes no claim).
- Checked and left to the scanner (correct): every other line, among them 11 (*Tequ(e) adeo*, *consul(e) inibit*),
  12 (*Polli(o) et*), 15 (*vit(am) accipiet*, *deum* two syllables), 27 (*leger(e) et*), 33 (*tellur(i) infindere*),
  34 (*Tīphy̆s ĕt*), 36 (*atqu(e) iter(um) ad*, *Troiam* with consonantal i), 43 (cost 1.5, correct), 48 (*Adgreder(e) o*),
  56 (*huic* monosyllable twice), 62 (*cui* monosyllable), 63 (*cubil(i) est*). No initial *Ae-* in the poem; no
  consonantal i after a prefix; no hiatus.

## Refused / not changed

- Ancient-source claims the drafter flagged, checked from memory and kept: **Servius** on 4.4 (the Cumaean Sibyl
  divided the ages by metals, said who ruled each, and gave the last, the tenth, to the Sun; on 4.10 he ties *tuus iam
  regnat Apollo* to it); **Pliny**, *NH* 35.40, quoting 4.45 and remarking that Virgil seems to have thought sandyx a
  plant; **Quintilian** 9.3.8 on 4.62–63 (he cites the passage for the change from plural *qui* to singular *hunc*;
  the note keeps "suggests he read"); **Hesiod**, *Works and Days* 232–233 (in the just city the oak bears acorns at
  the top, bees in the middle); **4.51 = Georgics 4.222**; **Pollio and Brundisium** (consul 40 BCE; with Maecenas
  he negotiated the treaty, Appian *BC* 5.64); the **4.62–63 crux** (Greenough *cui … parentes*; *qui … parenti*
  printed by many editors on the strength of Quintilian) — accurate and fairly hedged.
- Other attributions kept: Aratus, *Phaen.* 96–136 (Dike/the Maiden); Astraea (Ovid, *Met.* 1.150); Catullus 64
  (gods once visiting men, 384–408; the Parcae's refrain *currite … fusi*); Ecl. 7.27–28 (baccar against the evil
  tongue); Isaiah 11.6–7; the candidates for the child (Pollio's son; Antony and Octavia's; Octavian and Scribonia's
  — Julia, 39 BCE); Christian reading from late antiquity.
- 8–10 `l` "with whom" against the note's "under whom": both render the ablative *quo*; kept.
- 11–12 *magni menses* as months of the Great Year: the usual reading; kept.
- 34–36 the note's "Greenough gives 'Heroas' a capital here, as a name for that band": a reasonable account of the
  print (16 is lower-case); kept.
- 11–12 *Teque … te consule*: the note's "repeats the 'te' in advance" is loose but not wrong; kept.
- Speech marks: correct as drafted — the Parcae's words (46–47) have no marks in `t`/`l` and “ ” in `i` only, per
  QUESTIONS.md (2.6–73 practice). One voice, no speaker prefixes; the build agrees.
- **4.5 house rendering**: `l` and `i` exactly as in the conventions table (closing colon added, as the drafter
  recorded). Not touched.
- `i` checked for echo and kept: 1 ("a loftier strain"/"somewhat loftier strain" avoided), 2–3, 4–5, 6–7 (the
  familiar "the Virgin returns, the reign of Saturn returns … descends from heaven on high" avoided), 13–14, 18–20
  ("Egyptian bean" is the plant's name and the note's term), 46–47, 50–51, 52, 53–54, 60–61. `new-renderings.md`
  rows 4.1, 4.4, 4.6–7, 4.46–47, 4.60 checked and kept; 4.62 updated.
- 60–61 `i` "start knowing your mother by a smile": a little stiff, but clear and free of echo; kept.
- Advisory: none, agreed (nothing in the poem triggers one).
- Note lengths: none now over 140 (largest: 8–10 at 138, 4–5 at 137, 18–20 at 137).

## Unresolved — for the orchestrator / owner

- **Glossary `heroum`** (existing entry, `known-forms.json`): "(gen. pl., Greek form -ōn)" — *heroum* is the Latin
  genitive in -um; the Greek is -ōn (ἡρώων). The glosser may want to broaden/correct it; not edited here.
- `gloss.json` *colocasia* parses it as "n. acc. pl." (from *colocasium*); the note now allows either form. Consistent,
  no change needed unless the glosser wants to add the feminine.
- Scanner heads-up (as in 003): unflagged errors again dominate — Greek *hērōăs/hērōum* (long e, o; short -ăs) misread
  three times, *simul* and *fave/Lucina* quantities, *Calliopea*/*Orphei*. Later parts with *heros* should be hand-checked.
