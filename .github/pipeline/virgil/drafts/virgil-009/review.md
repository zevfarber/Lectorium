# virgil-009 (Ecl. IX) — adversarial review, 2026-12-06

Two full passes over all 39 units (grammar, quantity, scansion and attribution claims in `n`; `t`→`l` word by word;
`l`↔`i`; remembered English; speakers and speech marks; misprints; advisory), and every one of the 67 lines scanned by
hand against the scanner's output. Edits made by script (load, change `about`/`l`/`i`/`n` by exact replacement, write with
`virgil_lib.jdump`), never by retyping; the script asserted that every unit's `t`, `ln`, `p`, `v` are unchanged and that every
`l` has as many line breaks as its `t`. No `sc` written. The twelve turns' first `i` still open with the speaker's name
(Lycidas 1, 7, 17, 30, 44, 56; Moeris 2, 11, 26, 37, 51, 66). “ ” balance in every layer (`t` 3/3, `l` 3/3, `i` 5/5).
18 of 39 units changed, and `about`.

**`draft.py` predates this review** and was not updated; `make_units.py` must not be re-run (it would overwrite these edits).
`units.json` is the source of record for this part.

The build's scansion step was reproduced in a scratch script (scanner on the units, `scan-fixes.json` applied with the build's
word check, then the validator's six-feet / 12–17 syllables / foot-pattern check): all 5 new fixes apply, all 67 lines pass.

## Changes to units.json

| ln | field | before → after | severity |
|---|---|---|---|
| 40–42 | n | "'populus', the tree, has a short o" (false: the poplar is *pōpulus*; the line scans *pō-pŭ-lŭs*) → "has a long o (the 'people' is 'populus' with a short one)" | minor |
| 7–10 | l | "all by his songs your had saved Menalcas" ("his" not in the Latin) → "all with songs your had saved Menalcas" | minor |
| 2–4 | l | "alive we have come through" (suggests "survived"; the note and `i` read *pervenimus… ut* as "have come (to the point) that") → "alive we have arrived" | minor |
| 11–13 | n | "Chaonia, in Epirus, held Jupiter's oracle at Dodona" (Dodona was not in Chaonia proper; "Chaonian" is the poets' word for Epirote/Dodonian) → "'Chaonian' is the poets' word for Epirus, where Jupiter's oracle at Dodona was famous for its doves" | minor |
| 14–16 | n | "Ecl. 1.18, which Greenough marks there as copied in from this one" (Greenough marks it spurious; where it came from is an inference) → "which Greenough marks there as spurious (it is thought to have been copied in from this one)" | minor |
| 17–18 | n | "'tua… solatia' … framing the line and a half" (they enclose only *nobis paene simul tecum*; *rapta, Menalca* follow) → "the two words enclosing 'nobis paene simul tecum'" | minor |
| 23–25 | l | "Tityrus, while I return" (the note: *dum redeo* "until I return"; `i` "till I am back") → "until I return" | minor |
| 27–29 | n | "Cremona had taken the losing side in the civil war and its land was confiscated" (a from-memory historical claim the commentators do not plainly support) → "Cremona's land was confiscated for the veterans" (the rest — Mantua's land taken when that was not enough, "the commentators say" — kept) | minor |
| 35–36 | l | "For neither yet worthy of Varius I seem, nor to speak of Cinna / worthy things" (*digna* given twice, once moved up a line) → "For neither yet of Varius do I seem, nor to speak, of Cinna / worthy things" | minor |
| 37–38 | n | "'si valeam' — 'in case I may be able, to see whether', a subjunctive of trying" (no such grammatical category) → "'to see whether I can': 'si' in the sense 'in the hope that', with the subjunctive" | minor |
| 47–49 | l | "should rejoice in their fruits … should draw on sunny on hills the grape colour" ("their" added; "on" given twice for one *in*) → "should rejoice in fruits … should draw, sunny on hills, the grape colour" (new-renderings.md row updated) | minor |
| 56 | n | "'nostros' for 'meos', framing the line" (the line opens *Causando*) → "the two words enclose 'in longum ducis'" | minor |
| 57–58 | n | "'tibi' — 'for you', for your singing: an ethic dative" (the sense given is advantage, not the ethic dative's "look you") → "a dative of advantage" | minor |
| about | — | "walking into town with a pair of young goats" (*hos haedos*: the number is not given) → "with some young goats" | minor |
| 1 | i | "Moeris, where are your feet taking you?" (a likely stock wording) → "Moeris, where are those feet of yours carrying you?" ("carrying" follows the note's understood *ferunt*; new-renderings.md row updated) | style |
| 23–25 | i | "and when they have grazed, Tityrus, drive them to water, and while you are driving them, mind you don't get in the way of the billy-goat: he butts." (close in shape to a familiar prose version; "mind you don't" too casual) → "and once they have grazed, Tityrus, take them to water, and as you drive them, keep out of the billy-goat's path: that one uses his horn." | style |
| 23–25 | n | "the English marks them" → adds "so that they are not taken for Lycidas speaking to a Tityrus of his own" (the reason for the marks; see below) | style |
| 32 (Incipe) | n | added "'quid' is short before 'habes', since h does not lengthen a syllable" (fix E9.32) | style |
| 32–34 | n | added "'poetam' has three syllables, po-e-tam (as at Ecl. 7.25)" (fix E9.32) | style |
| 37–38 | l | "with myself myself I turn over" (reads as a typo) → "with myself, myself, I turn over" | style |
| 39 | n | added "'quis' is short before 'est'" and the line's scansion (fix E9.39) | style |
| 53 | n | added "'oblita' has a long i, and 'mihi' its final i long here: nunc ob \| lita mi \| hi tot \| carmina…" (fix E9.53) | style |
| 66–67 | n | added that *puer*'s short final syllable counts long at the third-foot pause (the scanner reads this right; the reader needs it to scan the line) | style |

Counts: **0 major, 14 minor, 9 style** (23 changes).

## Refused or kept findings (checked, no change)

- **9.1 dropped *Quo* (rule 5b)**: kept as the run decided — `t` as printed, `l`/`i` read *Quo*, the note opens "The print has
  'te, Moeri, pedes?' without its opening 'Quo', a dropped word; corrected here", and its metrical claim (Quo te \| Moeri pe \|
  des an \| quo via…) is right. The glossary needs nothing for it. Scan fix E9.1 written on the printed letters (below).
- **9.39 stray backtick** kept in `t` (one clause in the note); the question mark after *undis* is in the source. Agreed.
- **9.15 capital *Sinistra*** kept as printed, the note calls it the ordinary adjective. Agreed. The `i` follows the published
  1.18 wording (virgil-001) on purpose; checked against `virgil-001.json`.
- **Speech marks at 23–25 (unmarked in Greenough): kept.** Lycidas announces them as songs he overheard (*vel quae sublegi…
  carmina*, 21–22) and then gives them; without marks the English would read as Lycidas giving orders to a Tityrus of his own.
  This is the house practice for unmarked quoted songs (QUESTIONS, virgil-002) and matches 39–43 in this part; `t` and `l`
  carry no marks there; the note now says why the English marks them. Recorded for QUESTIONS.md.
- Printed “ ” at 4, 27–29, 46–50 stay in `t`/`l` and are given as “ ” inside the turns in `i` (no outer turn marks, as Ecl.
  5.86–87). Balanced.
- **Speakers**: all twelve turns as Greenough prints them; no unit crosses a change of speaker. Agreed.
- **Advisory: none, agreed.** The near-killing (14–16) is one clause; no violence described.
- 2–4 n "'advena' … and 'nostri… agelli' … frame 'possessor'": true of the order (*advena nostri … possessor agelli*). Kept.
- 7–10 n "the bounds of the land, as in a deed": an analogy, not a historical claim. Kept.
- 19–20 `l` gives "?" where `t` has ";" after *nymphas*: `l` keeps the question the sense asks. Kept.
- 21–22: who *tibi* / *te* is (Moeris or the absent Menalcas) is disputed; `n` and `i` leave it open. Kept.
- 43 n "a fragment: Moeris remembers no more"; 65 n "What the load is Virgil does not say" (commentators often take it as the
  kids of 62): both true as worded. Kept.
- 66–67 n "Lycidas is the younger man": what *puer* implies. Kept.
- **Remembered English**, checked again for every row of new-renderings.md and for 7–10 ("as far as the water and the old
  beeches"), 9.5 ("turns everything over"), 11–13, 32–34, 53–54, 57–58, 66–67: the structure is the Latin's own and no
  distinctive borrowed wording was found beyond the two reworded above.
- **From-memory claims checked and kept**: Theocritus 7 (the road, Lycidas; 37–41 the poet not yet a match for his betters and
  the frog among crickets; 10–11 the tomb of Brasilas not yet in sight); Theocritus 3.3–5 (the goatherd's orders to Tityrus);
  Theocritus 11 (the Cyclops's call to Galatea, around line 42); Callimachus's Heraclitus epigram (talking the sun down);
  Pliny NH 8.80 and Plato Rep. 336d on the wolf's look; the comet of July 44 BCE; Alfenus Varus (hedged "ancient commentators
  identify"); Anser (hedged "Servius saw"); Bianor as founder of Mantua (hedged "the commentators say"); Varius as an editor of
  the Aeneid; Cinna's *Zmyrna*; Ecl. 1.17, 3.52, 5.10, 5.40 (checked in the archive).

## Scansion (all 67 lines hand-scanned)

Scanner errors, all entered in `scan-fixes.json` with reasons — **5 added, 4 of them unflagged**:

| key | flagged? | error |
|---|---|---|
| E9.1 | no (0.6) | print drops *Quo*: 14 printed syllables. Scanned as written, *Quō tē \| Moerĭ pĕ \| dēs ān \| quō vĭă \| dūcĭt ĭn \| urbem*, the first foot's two longs shown on the printed letters of *te* (t–e), as E8.44/E8.71 do for misprints. The scanner made *Moeri*'s -ri and *pe* long to fit 14 syllables |
| E9.32 | no (0.9) | *pŏēta* three syllables (as E7.25); *quĭd* short before *habes*; *hăbēs* short a. Scanner ran *poe* together and made quid and ha long |
| E9.33 | COSTLY 2.1 | *Pīĕrĭdes* four syllables (as E3.85, E6.13, E8.63); scanner ran *Pie* together, made ri long |
| E9.39 | no (1.8) | *Gălătēă* four syllables; *quĭs* short before *est*; pause after *Galatea*. Scanner read *tea* as one syllable and made quis long |
| E9.53 | no (0.0) | *oblītă* (long i, *ob* long), *mihī* long final i: *nunc ob \| lī-tă mĭ \| hī tot \| car-mĭ-nă \| vōx quŏ-quĕ \| Moerim*. Scanner had o, bli short, ta long, mihi both short, and -mi-, -na of carmina long |

Confirmed correct by hand (no entry): every other line, including the flagged **E9.13** (*Chāŏnĭās* four syllables; COSTLY 2.0
fit is right) and **E9.30** (*Cyrnēās* three syllables, e long; *ex-* long by the double consonant x; COSTLY 2.0 fit is right),
and the watch-list points: *Lycidā* vocative with long final a (2, 12, 37); *Moerĭ* vocative short i (61); three elisions at
37 (*quid' ag' et*, *mec' ipse*); *usqu' ad aqu' et* (9); *Tītyre et* elided (24); *Dĭōnaeī* four syllables (47); *Bĭānŏris*
(60); *Vărio* (35); *incīdere* (14); *sublēgi* (21); *vīdēre* (54); *vēnerit* (67); *pōpulus* (41, long o — the note was wrong,
the scanner right); *puer* at 66 lengthened at the third-foot pause (scanner right). No Greek *eu*, no initial *Ae-*, no
consonantal i after a prefix in this Eclogue. Where the scanner's ‖ sits at the hephthemimeral rather than a weaker
third-foot break (8, 14, 59, 62, 64) the quantities are right and no entry was made.

## For QUESTIONS.md

- **Ecl. 9.1 dropped *Quo* (rule 5b)**: `t` as printed, `l`/`i` read *Quo te*, the note opens with the print's reading. The
  scan fix E9.1 carries the missing long syllable on the printed letters of *te* (t–e), like E8.44/E8.71. How the audio voices
  this has not been checked; an emend list for the Eclogues would settle it (it would restore *Quo* to the text itself).
- **Speech marks at 9.23–25** (unmarked in Greenough): kept in `i` as a quoted song, extending the virgil-002 practice for unmarked
  monologues to a short quotation inside a turn; owner may prefer no marks there.
- `draft.py` is stale against the reviewed `units.json`. Do not re-run `make_units.py` for this part.
- Scanner watch list, added: *poēta* again (E9.32, as E7.25); *Galatēa* read with synizesis (E9.39); a short *quis*/*quid* before
  a vowel or h read long (E9.32, E9.39); *oblītus*/*mihī* (E9.53); a line short of a syllable through a dropped word (E9.1),
  which the scanner silently fits by lengthening shorts. 4 of Ecl. IX's 5 scanner errors were unflagged.
