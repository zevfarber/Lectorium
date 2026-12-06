# virgil-008 (Ecl. VIII) — adversarial review, 2026-12-06

Two full passes over all 61 units (grammar, quantity, scansion and attribution claims in `n`; `t`→`l` word by word;
`l`↔`i`; remembered English; speakers and speech marks; misprints; advisory), and every one of the 109 lines scanned by
hand against the scanner's output. Edits made by script (load, change `l`/`i`/`n`, write with `virgil_lib.jdump`, indent 1),
never by retyping. Checked against a copy of the drafter's `units.json` taken before editing (deleted afterwards):
`title`/`titleEn`/`part`/`about` unchanged; every unit's `t`, `ln`, `p`, `v` unchanged; no `sc`; every `l` has as many
line breaks as its `t`; the two speaker turns' first `i` still open "Damon: " (17) and "Alphesiboeus: " (64). 32 of 61 units
changed. `make_units.py` was **not** re-run and `draft.py` was **not** updated: re-running it would overwrite this review's
edits, so `units.json` is now the source of record for this part. The build's scansion step was reproduced in a scratch
script (scanner on the units, `scan-fixes.json` applied with the build's word check, then the validator's six-feet /
12–17 syllables / foot-pattern check): all 14 new fixes apply, all 109 lines pass.

## Changes to units.json

| ln | field | before → after | severity |
|---|---|---|---|
| 14–16 | n, i | The note read line 15 as the *vix… cum* construction ("'vix… decesserat… cum' — 'scarcely had (it) gone… when': the pluperfect, then 'cum' with the event that follows"), and the `i` followed it ("…sweetest to the flock, when Damon… began"). But the *cum* clause has no verb and gives the hour (*cum ros… (est)*); the main event is the separate sentence of line 16 after Greenough's semicolon. → `n` "'vix… decesserat' — 'had scarcely gone', pluperfect. 'cum ros (est)' — 'at the time when the dew (is)': the verb is left out, and the clause tells the hour…; Line 16 then gives the main event, Damon beginning." `i` → "…at the hour when the flock likes the dew on the young grass best; Damon, leaning on his smooth staff of olive-wood, began like this:" (also removes "sweetest to the flock", a familiar wording) | major |
| 6–8 | n | "The Timavus runs out of the rocks… by Aquileia" (it rises some way east of Aquileia) → "not far from Aquileia" | minor |
| 11 | n | Theocritus 17.1 quoted as "and with Zeus end" (the Greek ends with the vocative *Moisai*: "end, Muses") → "and with Zeus, Muses, make an end" | minor |
| 11–13 | n | "'hanc… hederam' … the object of 'sine… serpere'" (it is the subject accusative of *serpere*) → "the subject of 'serpere' with 'sine', 'allow… to creep'" | minor |
| 14–16 | l | "leaning on his smooth Damon thus began olive" ("his" not in the Latin) → "leaning on the smooth…" | minor |
| 17–20 | n | "'diem… almum' … framing the line" (the line opens *Nascere, praeque*) → "its two words far apart" | minor |
| 21 | n | "'Maenalios… versus' … framing the line" (the line opens *Incipe*) → "spanning the line after 'Incipe'" (the later refrain notes say only "The refrain again") | minor |
| 27–28 | n | "'timidi… dammae' … framing line 28" (the line opens *cum canibus*) → "spanning line 28" | minor |
| 29–30 | n | "as in Greek wedding songs (Catullus 62)" (Catullus is Latin) → "as in Catullus's wedding song (poem 62)" | minor |
| 32–35 | l | "and while my she-goats, / and my shaggy eyebrow" (no possessive in the Latin) → "and while the she-goats, / and the shaggy eyebrow" | minor |
| 32–35 | n | "'capellae' — 'my she-goats'" → "'the she-goats' (his own)", to match `l` | minor |
| 41 | n | "The line translates Theocritus's second Idyll (line 82)" (line number from memory; *malus abstulit error* is not in the Greek) → "closely renders a line of Theocritus's second Idyll" | minor |
| 41 | n | "'Ut me' is read with no elision ('ut' ends in a consonant). Greenough's punctuation makes three short cries." (the print has two exclamations; the line cannot be read without knowing its hiatus) → "'malus' here is 'mălus', 'wicked', with a short a. Scansion: 'vidi' is elided before 'ut', but 'perii' keeps its long final i before 'Ut' (hiatus at the pause): Ut vi \| d' ut pe-ri \| i ut \| me ma-lus \| abs-tu-lit \| er-ror. Greenough's punctuation makes two cries." (fix E8.41) | minor |
| 59–60 | n | "'aerii… de montis specula' — … 'de' set in the middle" (misquotes the order *aerii specula de montis*) → "'aerii specula de montis' — …: 'de' governs 'specula' (ablative, its last a long) and stands after it" (fix E8.59) | minor |
| 61 | n | "'Maenalios… versus' still frames the line" (it opens *desine*) → "still spans the line" | minor |
| 62–63 | n | "so they stand under Damon's name, as Meliboeus's close does at Ecl. 7.69–70" (Meliboeus's close stands under Thyrsis's name) → "so in the print they stand under Damon's name, as Meliboeus's closing lines stand under Thyrsis's at Ecl. 7.69–70" | minor |
| 64–67 | l | "so that with magic his sane to turn aside rites" ("his" added) → "the sane" | minor |
| 64–67 | n | "'sanos… sensus' … framing the clause" (the clause opens *coniugis ut magicis*) → "the adjective a line away from its noun" | minor |
| 73–75 | n | "'terna… licia' … framing the clause; 'terna' is a distributive numeral, 'three at a time'" → "the adjective a line away from its noun; 'terna' is a distributive numeral, used in verse for 'three'" | minor |
| 80–81 | i | "so may Daphnis, through his love for me, grow hard…" (the note and `l` read *nostro amore* as "my love") → "through my love" | minor |
| 85–89 | n | "ancient readers say Virgil took this from the poet Varius" → "the late Roman writer Macrobius quotes the whole of line 88, 'perdita nec serae…', from a poem by Virgil's friend Varius" (the source of the claim named) | minor |
| 91–93 | n | "the preposition between adjective and noun" (*limine in ipso*: noun first) → "between noun and adjective, as often" | minor |
| 95–96 | n | "The repeated 'Ponto' closes both halves of line 96" (false: it stands mid-line 95 and at the end of 96) → "'Ponto' is repeated at the end of line 96." | minor |
| 1–5 | n | added *requierunt* "(for 'requieverunt')… four syllables, re-qui-e-runt, the i a vowel" (fix E8.4) | style |
| 6–8 | n | "'oram Illyrici' is read 'or' Illyrici'" → "'sive oram Illyrici' is read 'siv' or' Illyrici' (two elisions)" | style |
| 9–10 | n | "The 'cothurnus'" → "The 'coturnus' (usually spelled 'cothurnus')" (Greenough's spelling first) | style |
| 9–10 | n | added *Sophocleo* "'pho' long by position before 'cl'" and *sola* neuter plural with short a, with the opening scansion (fix E8.10) | style |
| 11 | n | added "'desinam' is not elided before 'accipe': the metre needs a hiatus at the pause" (fix E8.11) | style |
| 17–20 | n | added *coniugis* "three syllables, con-iu-gis, its second i a consonant" (fix E8.18) | style |
| 22–24 | n | "'pastorum ille' is read 'pastor' ille'" → "'pastorum ille audit' is read 'pastor' ill' audit'" | style |
| 32–35 | n | added *coniuncta* "three syllables, con-iunc-ta" (fix E8.32) | style |
| 43–45 | n | added the quantities of *Tmaros*, *Rhodope* and the hiatus *Rhodope aut*, with the scansion (fix E8.44) | style |
| 52–54 | n | added *myricae* long i; *pinguia* three syllables (fix E8.54) | style |
| 55–56 | n | added "the line moves slowly, four spondees before the dactyl of the fifth foot" (fix E8.56) | style |
| 62–63 | n | gloss "'we cannot all do all things'" (the familiar wording new-renderings.md keeps out of `i`) → "'we are not all able to do everything'" | style |
| 64–67 | n | added "'aquam et' is read 'aqu' et'" | style |
| 77–78 | n | added "'modo et' 'mod' et'" | style |
| 107 | n | added "both forms scan alike, 'Hylas' with a long a" | style |
| 6–8 | i | "will the day ever come when I am free to tell of your deeds?" → "shall I ever see the day when I am free to tell of what you have done?" (familiar wording) | style |
| 22–24 | i | "Maenalus always has its tuneful grove and its talking pines; it is always listening to the loves of shepherds, and to Pan, the first who would not let the reeds lie idle" → "Maenalus is never without its grove that rings with sound and its pines that talk; it is forever listening to the loves of shepherds, and to Pan, who was the first to refuse to let the reeds lie idle" (near-verbatim echo) | style |
| 27–28 | i | "the timid deer will go down with the hounds to drink" → "the shy deer and the hounds will go down to drink together" (echo) | style |
| 37–38 | i | "Inside our hedges I saw you … a little girl, picking dewy apples with your mother" → "I saw you inside our hedges when you were small, picking apples wet with dew in your mother's company — I was the one who led the way for you both" (echo) | style |
| 47–48 | i | "Savage Love taught a mother to stain her hands with her children's blood; you were cruel too, mother:" → "It was savage Love who schooled a mother to dye her hands in her own children's blood; and you were cruel too, mother:" (near-verbatim echo; new-renderings.md row added) | style |
| 52–54 | i | "let tamarisks ooze rich amber from their bark" → "let tamarisks sweat thick amber out of their bark" (echo; "sweat" as in `l`) | style |
| 55–56 | i | "let Tityrus be an Orpheus — an Orpheus in the woods, an Arion among the dolphins" → "let Tityrus be an Orpheus — Orpheus in the forest, and among the dolphins, Arion" (echo; Latin order; new-renderings.md row added) | style |
| 59–60 | i | "take this as the last gift of a dying man" → "take this, the last gift I can give before I die" (verbatim echo) | style |
| 64–67 | i | "so that I may try with magic rites to turn my husband's sound mind astray" → "so that I may see whether magic rites can turn my husband's sound mind astray" (echo) | style |
| 69–71 | i | "Spells can even draw the Moon down from the sky; with spells Circe transformed the companions of Ulysses; chanting bursts the cold snake in the meadows" → "Spells have the power even to bring the Moon down from the sky; it was by spells that Circe changed Ulysses' crew; chanting makes the cold snake in the meadows burst apart" (echo) | style |
| 83 | i | "Cruel Daphnis burns me; I burn this laurel over Daphnis" → "Daphnis is cruel, and he sets me on fire; I set this laurel on fire against Daphnis" (verbatim echo; "against" as the note) | style |
| 91–93 | i | "These clothes the faithless man left with me long ago, dear tokens of himself; now, on the very threshold, I give them into your keeping, earth" → "These clothes the faithless man once left behind with me, keepsakes of himself and dear to me; now, here on the very threshold, I commit them to you, earth" (echo; *olim* is "once", not "long ago") | style |
| 95–96 | i | "These herbs and these poisons gathered in Pontus Moeris gave me himself; there are plenty of them growing in Pontus" → "Moeris himself gave me these herbs and these poisons picked in Pontus; Pontus is where they grow thickest" (echo) | style |
| 97–99 | i | "…turn into a wolf and hide himself in the woods, often call up the dead from the depths of their tombs, and draw standing crops away into another field" → "…become a wolf and slink off into the woods, often rouse the dead from the bottom of their graves, and shift the sown crops away to some other place" (echo; *satas* "sown", *alio* "elsewhere") | style |

Counts: **1 major, 22 minor, 29 style** (52 changes).

## Refused or kept findings (checked, no change)

- **Misprints (rule 5b)**, all kept as the drafter handled them (`t` as printed, `l`/`i` corrected, the unit's note opening
  "The print has X, a misprint for Y, corrected here."): 8.1 *Pastorem* → *Pastorum* (an accusative beside *Musam* makes no
  sense; the genitive pairs with *Damonis et Alphesiboei*); 8.5 *Illonis* → *Damonis* (no such word or name; line 5 takes up
  line 1 word for word); 8.44 *extremm* → *extremi*; 8.71 *pratia* → *pratis*. Each correction is the only one the sense
  allows. The 1–5 note carries two misprints in one opening sentence ("The print has Pastorem (line 1) and Illonis (line 5),
  misprints for…"): kept, the shape of the rule is kept.
- **8.107 *Hylas*: kept as printed.** The usual reading is *Hylax*, but *Hylas* yields sense (a dog may bear a hero's name),
  scans identically (*Hylās*, long a; *Hylax*, long by position), and may be a manuscript reading rather than a slip, so the
  sense does not force one correction and rule 5b does not apply. The note says the print has *Hylas*, that most editions read
  *Hylax*, and that the English follows the print; `i` "Hylas, the dog" keeps the reader from taking it for Hercules's boy.
- Small letters after a full stop at 47 (*saevus*), 52 (*nunc*), 59 (*praeceps*), 61 (*desine*), 73 (*terna*): Greenough's
  habit (QUESTIONS, virgil-003), not misprints. Agreed.
- **Speakers.** 1–16 the poet, no prefix (no name in the print); "Damon: " opens 17; 62–63 the poet's bridge, no prefix,
  no `p`, the note says the print gives no new heading (the archive counts 62–63 inside Damon's turn, 17–63); "Alphesiboeus: "
  opens 64. The build allows the 62–63 unit without a prefix (it requires one only where the archive marks a speaker). Kept;
  see QUESTIONS below.
- **Speech marks.** The songs are whole turns under the singers' names: no “ ” in `i`, as in Ecl. VII's match. 8.78's printed
  “Veneris” dic “vincula necto.” stays in `t` and `l` (two pairs each) and is marked once in `i` (“I am tying the bonds of
  Venus.”). Each layer balances.
- **Advisory: none, agreed.** Medea's killing of her children is named in one line (47–48), as Love's lesson, with no
  description; Damon's threatened leap (58–60) is a lover's despair in song, and suicide is not a trigger under the current
  rules (the Aeneid ruled so for Dido); the love magic is ritual, nothing sexual or graphic.
- `l` 59 "headlong of the airy from the look-out mountain": kept; it moves *de* one place to stay readable, the note now
  gives the exact order.
- `l` 17 "by my bride's unworthy, Nisa's, deceived love": "my" kept; *coniugis* needs a possessor in English.
- `i` 1–5 "The Muse of the herdsmen…", 26 "what may we lovers not hope for now?", 49–50, 101–102: structure is the Latin's
  own; no distinctive borrowed wording.
- New house renderings (8.11, 21, 41, 43, 61, 63, 68, 75, 108, 109) checked again for echo: kept as drafted.
- **From-memory claims checked and kept:** Pollio as the ancient identification of the addressee, with the Parthini campaign
  and triumph of 39 BCE, and the modern case for Octavian (left as the drafter hedged it; "probably" in `about`);
  Pollio's tragedies (Horace, Odes 2.1); Theocritus 17.1 (wording sharpened, above); Idyll 3 as the goatherd's serenade, with
  "now I know Love" and the threatened leap into the sea; Idyll 11, the Cyclops leading Galatea and his mother; Idyll 2,
  Simaetha's wheel refrain, wax, laurel, cloak-fringe and the dogs announcing the goddess; Idyll 1's refrain; Ecl. 8.15 ≈
  G. 3.326 (checked in the archive: *et ros in tenera pecori gratissimus herba*); Aen. 4.365–367 (checked in the Aeneid
  archive); Ecl. 2.32–33 (Pan and the reeds, checked); Lucilius for *non omnia possumus omnes* (already hedged "though that
  is not certain"); the Twelve Tables on charming away a neighbour's crops (kept: a well-attested law); the mother of 49–50
  (the note gives Medea and says some have taken her for Venus: hedged, kept); the speaker of *dum ferre moror* (106: the
  note leaves it open, Greenough marks no change: kept); Herodotus for Arion; Lucretius 2 for the searching cow.

## Scansion (all 109 lines hand-scanned)

Scanner errors, all entered in `scan-fixes.json` with reasons — **14 added, 13 of them unflagged**:

| key | flagged? | error |
|---|---|---|
| E8.4 | no | *requierunt* four syllables, re-qui-ē-runt; scanner made the i consonantal (as E1.80, E7.10) |
| E8.10 | no | *sōlă* (neuter plural), *Sŏphŏclēō* with *pho* long by position before *cl*; scanner had sola and So long, cle short |
| E8.11 | no | hiatus *desinam \| accipe* at the pause (*dēsĭno*, short i, as 8.61); scanner elided -am and made si long |
| E8.18 | no | *coniugis* con-iu-gis (consonantal i); scanner read four syllables, shortening *indignō* and *Nīsae* |
| E8.32 | no | *coniuncta* con-iunc-ta; scanner read co-ni-unc-ta |
| E8.41 | no | hiatus *perii \| Ut*, *vidi* elided; *mălus* short; scanner elided perii and made ma long |
| E8.44 | no | hiatus *Rhodopē aut*; *Tmăros*, *Rhŏdŏpē* short first syllables; misprint *extremm* scanned as *extrēmī* (three marks on the printed letters ex–tre–mm); scanner had four wrong quantities and two syllables for extremm |
| E8.54 | no | *pinguia* three syllables (pin-gui-a); scanner ran i-a together |
| E8.56 | COSTLY 3.0 | *Orpheus* two syllables, as at the end of 55; scanner read Or-phe-us |
| E8.59 | no | *spĕcŭlā* (ablative); scanner had spe, cu long and -la short |
| E8.63 | no | *Pīĕrĭdes* four syllables (as E3.85, E6.13); scanner ran Pi-e together |
| E8.71 | no | misprint *pratia* scanned as *prātīs*, two long syllables (marks on the printed letters pra–tia); scanner read pra-ti-a with prā short |
| E8.81 | no | *uno* elided, *eō-* of *eōdem* one syllable by synizesis, *-que* elided (13 syllables); scanner kept e-o apart with o short |
| E8.108 | no | hiatus with shortening *quĭ ămant*; scanner elided qui and made a long |

Confirmed correct by hand (no entry): every other line, including the watch-list points — *Alphesiboei/-boeus* five
syllables with *oe* a diphthong (1, 5, 62); *Illonis* (5) scans as *Dāmōnis* would (Il and lo long, -nis long before M), so
no fix; *Damon*, *Dāmōnis* (1, 16, 62); *grȳpĕs* (27); *Nīsa* (26); *incīde* (29); *tibī* with long final i (93);
*Circē*, *Ŭlīxī* (70); *Amaryllis* (77, 78, 101); *āĕrĭī* four syllables (59, in the E8.59 fix); *fīant* (58: the scanner's
COSTLY 2.0 fit is right, left without an entry); *Hylās* long a (107); *coniugis* in 66 (scanned right there); *adgrediar*
(103); *Orpheus* at line end (55). No Greek *eu* other than Orpheus, no initial *Ae-* beyond Maenalus (a diphthong, right).

## For QUESTIONS.md

- **Ecl. 8.62–63 speaker.** As at 7.69–70: Greenough prints no heading at 62, so the archive counts 62–63 inside Damon's turn;
  the units break at 61/62 and the 62–63 `i` has no prefix (the poet). Owner may prefer a `speaker` added at 62 in the archive
  (a paragraph break and a re-pin).
- **Misprints with a different syllable count (E8.44 *extremm*, E8.71 *pratia*).** `scan-fixes.json` must match the printed
  words, so the corrected quantities are written on the printed letters (ex–tre–mm, pra–tia). How the audio
  (`latin_verse.py`) voices "mm" and "tia" as single syllables has not been checked. An emend list would settle it.
- **8.107 *Hylas* / *Hylax*.** Kept as printed (not a rule-5b correction). Owner may rule otherwise.
- `draft.py` is stale against the reviewed `units.json`. Do not re-run `make_units.py` for this part.
- Scanner watch list, added: hiatus with a final -m at a pause (E8.11 *desinam accipe*); hiatus after a long final vowel at
  the caesura (E8.41 *perii*, E8.44 *Rhodope*); *pinguis* forms with consonantal u; misprints that change the syllable count.
  13 of Ecl. VIII's 14 scanner errors were unflagged.
