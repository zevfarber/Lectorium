# virgil-016 (G. II.1–108): adversarial review, 2026-12-07

I made two full passes over all 45 units and `about`. Each pass checked:
- every grammatical label, quantity, elision, attribution, citation, plant/place identification and realia claim in `n` and `about`;
- `t`→`l` word by word (Latin order, nothing added that the Latin lacks), and `l`↔`i`↔`n` on the construction;
- remembered English in `i`, above all at 2.1–8, 42–44, 80–82, 93–96 and 101–108, and the drafter's new house renderings;
- speech marks, paragraphs and the print.

All 108 lines were also scanned by hand against the scanner's output (`scan016-short.txt` / `scan016.txt`).

No modern translation was opened. Checks for remembered English were made against memory only.

I edited `units.json` by script (`/tmp/claude-0/-home-user-Lectorium/1fee4fbc-dade-59a5-a90d-8276329bc761/scratchpad/edit016.py`). The script loads the JSON, changes `l`/`i`/`n` by exact replacement (each old string asserted to occur once) and writes with `virgil_lib.jdump`. Nothing was retyped. The script asserted that:
- every unit's `t`, `ln`, `p` and `v` are unchanged, and so are `title`/`titleEn`/`part`/`about` (`about` was checked and left alone);
- every `l` has as many line breaks as its `t`, and no `i` has a line break;
- every note is at most 140 words (the longest is now 118);
- no `sc` exists.

25 of 45 units changed (33 changes). There are no speech marks in `t` or `i`: the calls to Bacchus (4–8), to Maecenas (39–46) and to the vines (95–96, 101–102) are the poet's own voice. `p` is right at 1, 9, 35, 47, 73 and 83, and on nothing else.

**`draft.py` predates this review** and was not updated. `make_units.py` must not be re-run, because it would overwrite these edits. `units.json` is the source of record for this part.

I reproduced the build's scansion step in a scratch script (`/tmp/claude-0/-home-user-Lectorium/1fee4fbc-dade-59a5-a90d-8276329bc761/scratchpad/scan016check.py`). It:
- runs `scan_latin.scan_story` on the units;
- applies `scan-fixes.json` with the build's own word check (the same `strip` and comparison as `build_virgil.py`);
- applies the validator's check (six feet, 12–17 syllables, one `×`, dactyl or spondee in each foot).

Results:
- all 12 new entries pass the word check and apply;
- all 108 lines pass;
- no UNRESOLVED/MISMATCH is left. The report keeps three COSTLY lines (5, 67, 93), which are confirmed correct below; the build does not stop on COSTLY.

`build_virgil.py` has no dry-run mode, so the build itself was not run.

## Print issues (checked; `t` kept as printed)

- **9–10 *creandis. namque***: lower-case after a full stop. This is Greenough's habit (as at G. 1.488–489), not a misprint, and the 10 note says so. Right.
- **86 *amara pausia baca* / 87 *pomaque***: no mark at the line-end. It is not a unit boundary and the sense is clear. No note needed. Right.
- **Readings that are Greenough's, not misprints**:
  - 22 *aliae, quas*
  - 69 *et fetu*
  - 81 *exsilit*
  - 95 *preciae*
  - 97 *Amineae*
  - 12 *genestae*
  - the *in-*/*con-* spellings (*inpune*, *inpendendus*, *inponere*, *inmittuntur*, *conprendere*)
  - *arbos*
  - the -is accusatives

  Each is noted where the sense needs it.
- **Genuine misprints (README rule 5b): none.** I checked every form against the standard text as I know it. Missing punctuation: none found.

## Changes to units.json

| ln | field | before → after | severity |
|---|---|---|---|
| 4 | n | "the cothurnus being a high laced boot that Bacchus wears" (stated as fact) → "a high laced boot in which Bacchus is often shown" | minor |
| 17 | l | "under the huge of its mother lifts itself up shade" (no possessive in the Latin, *matris*) → "of the mother" | minor |
| 20 | n | "'viret'… stands between the genitives it governs through 'genus'" (wrong: the genitives depend on *genus*, not *viret*) → "between the genitives, which depend on 'genus'". Added "'natura' has long a and u (nātūră)" (supports fix G2.20) | minor |
| 23 | l | "has set them in trenches" (no pronoun in the Latin; *plantas* is the object) → "has set down in trenches" | minor |
| 26 | n | "No elision." (**false**: *silvarumque aliae* elides) → "Elision: 'silvarumque aliae'." | minor |
| 39 | l | "and the begun with me run through labour" (*una* is "together"; "with me" is not in the Latin) → "the begun together run through". Row updated | minor |
| 39 | n | "'pelago… patenti' — dative, 'to the open sea'; 'da vela' — 'give (your) sails (to the wind)'" (the two glosses disagree on what the sails are given to) → "dative with 'da vela', 'give (your) sails to the open sea', i.e. set sail" | minor |
| 49 | l | "should graft them, or to trenches entrust them … will have put off their woodland spirit" (pronouns and possessive not in the Latin; "trenches" against the note's and `i`'s "pits" for *scrobibus*) → "should graft, or to pits entrust … will have put off the woodland spirit" | minor |
| 57 | l | "their juices having forgotten" (no possessive) → "the juices having forgotten" | minor |
| 63 | l | "from the solid Paphian wood myrtles" (read as "Paphian wood"; *Paphiae* agrees with *myrtus*, as the note says) → "from the solid, Paphian, wood, myrtles" (the house comma style, as G. 1.474) | minor |
| 65 | i | "the acorns of the father of Chaonia" (reads as Jupiter fathering Chaonia; *Chaonii patris* is the Father worshipped there) → "the acorns of the Father worshipped in Chaonia" | minor |
| 69 | n | "'fetu nucis'… a shoot of the walnut" (*nux* identified without hedge) → "a shoot of the nut-tree, probably the walnut" | minor |
| 73 | i | "Grafting and budding, too, can be done in more than one way." (says each has several methods; the sense, and the section's own structure 74–77 budding / 78–82 cleft-grafting, is that the two are different methods) → "Nor is there one single method: grafting is one thing, and putting in buds another." | minor |
| 73 | n | "'nor (is it) single', 'est' understood;" → added ": grafting and budding are not one and the same method;" | minor |
| 93 | n | "'preciae'… is connected with 'praecox'" (the etymology is a guess) → "is probably connected with" | minor |
| 96 | l | "Nor with the cellars on that account compete, Falernian." (reads as a vocative to a Falernian vine; *Falernis* goes with *cellis*) → "compete, Falernian ones." Row updated | minor |
| 1 | i | "the olive's offspring, so long in growing" (familiar "offspring of the slow-growing olive") → "the olive's new stock, so many years in the growing". Row updated | style |
| 4 | l | "Here, father O Lenaeus … / here, father O Lenaeus, come" (*huc* is motion towards; "Here" reads as the *hic* in the same line) → "Hither … hither" (as in virgil-002). Row updated | style |
| 4 | i | "for you the field is in flower …, and the vintage froths in vats filled to the lip — … pull off your boots, and plunge your bare legs with me into the new juice" (followed a familiar version clause by clause, incl. "with me plunge thy bared legs in the new must") → "it is for you that the land blossoms …, and the vats are full, with the vintage frothing at their lips — … drag off your boots, and steep your bare shins with me in the new juice of the grape". Row updated | style |
| 22 | l | "which itself by the way for itself has found" ("by the way" reads as the English idiom "incidentally") → "along the way" (matches `i` "as it went along") | style |
| 26 | i | "for slips set in the ground while still alive in their own soil" (muddled; "set in the ground" is not in the Latin) → "for slips that live on in their own soil" | style |
| 28 | n | added "(rādīcis, long a and i)" and "(short e)" for *egent* (supports fix G2.28) | style |
| 35 | i | "tame wild fruit by cultivating it" (familiar "tame the wild fruits by tillage"; *mollite* is "soften") → "soften the wild fruit by tending it". Row updated | style |
| 39 | i | "spread your sails as you speed out over the open sea" (near-verbatim "spread thy sails to speed over the open sea") → "crowd on sail, flying out onto the open sea". Row updated | style |
| 47 | n | added "'nātūra' has long a and u, 'sŭbest' a short u" (supports fix G2.49) | style |
| 55 | n | added "'ădĭmunt' has two short syllables, 'ūrunt' a long u" (supports fix G2.56) | style |
| 80 | i | "a huge tree has shot up into the sky" (familiar "shoots up skyward") → "is leaping up into the sky" (*exsilit* present). Row updated | style |
| 85 | n | added "(amārā bācā, long final a's)" (supports fix G2.86) | style |
| 97 | n | added "the metre, with 'et' short before it, needs Ă-mī-nē-ae" (supports fix G2.97, stated as inference from the metre) | style |
| 101 | i | "Nor would I leave you out, vine of Rhodes, … nor you, Bumastus, with your swelling bunches" (follows a familiar version: "vine of Rhodes", "nor thee, Bumastus, with swelling clusters") → "I would not leave you unsung, Rhodian vine, welcome to the gods and at the dessert-table, nor you, Bumastus, with your bunches swelling plump". Row updated | style |
| 101 | n | added "one long syllable; 'ĕgŏ' two short" (supports fix G2.101) | style |
| 105 | i | "how many grains of sand the West Wind sends whirling …, how many waves of the Ionian Sea roll in to the shore" (near-verbatim) → "the number of the sands that the West Wind sends whirling …, how many breakers come rolling in from the Ionian Sea onto the beach". Row updated | style |
| 105 | n | added "four syllables, Ī-ŏ-nĭ-ī, the I a vowel" (supports fix G2.108) | style |

Counts: **0 major, 16 minor, 17 style** (33 changes) in `units.json`. **12 entries** were added to `scan-fixes.json` (below). In `new-renderings.md`, the rows for 2.1–3, 2.4–8, 2.35–38, 2.39–41, 2.80–82, 2.93–96, 2.101–102 and 2.103–108 were updated, each row's avoided list now carries the drafted wording, and a "Reworded in review" table was added with the reason for each change.

## Refused or kept findings (checked, no change)

- **22 *aliae… quas*** (the drafter was unsure). The reading is Greenough's (packet, l. 22), and the note already hedges: "as if a word like 'viae' were understood" and "many editions read 'alii… quos'". The sense is unaffected. Kept.
- **92 *hae… illae*** (the drafter was unsure). The note gives the usual rule (*hae* the nearer, Mareotic) and says the assignment "has been disputed". `i` keeps the ambiguity ("the one kind… the other"). Kept.
- **Plant and vine names, all hedged where uncertain, kept**:
  - *siler* ("probably a kind of willow or osier");
  - *aesculus* ("perhaps the Italian oak");
  - *lotus* ("probably the nettle-tree");
  - *orchades* ("apparently" round), *radii*, *pausia*;
  - *volema* ("said in antiquity");
  - *Lageos* ("uncertain (perhaps 'hare-coloured')");
  - *Amineae* ("of uncertain origin");
  - *Argitis* ("apparently from 'argos'"; *minor* "probably of its grapes").
- **Sure identifications, kept**: *ornus* (manna-ash), *arbutus* (strawberry-tree), *Herculeae arbos* (poplar), *genesta* (broom), cornel.
- **Places and realia, all right**:
  - Lenaeus from *lēnos*;
  - Parnassus above Delphi; Dodona and the speaking oak; Chaonia in Epirus;
  - Ismarus and Maron (Odyssey 9); Taburnus in Samnium;
  - Paphos and Venus's myrtle;
  - Alcinous (Odyssey 7); Crustumerium on the Sabine border;
  - Methymna on Lesbos; Thasos; Lake Mareotis by Alexandria;
  - Tmolus in Lydia; Phanae on Chios; Rhaetia; the Falernian district in Campania;
  - the libation at the *mensae secundae*;
  - *bumastus* "ox-breast";
  - vines trained on trees in Italy; olive billets rooting; layering; cleft-grafting; *liber* "inner bark"/"book";
  - Eurus E/SE; the Ionian Sea.
- **Citations**: *luminis oras* (Ennius, Lucretius); Iliad 2.489 and Aen. 6.625–627 for the hundred tongues (6.625–627 repeats 2.43–44 almost word for word). All right.
- **Construction labels, all right**:
  - gnomic perfects (24);
  - *pars* with plural verb (14);
  - *Grais* dative of agent (16);
  - *crescenti* dative of separation (56);
  - *exuerint* future perfect (51);
  - *neu iaceant* (37);
  - *nec contende* (96);
  - potential perfect subjunctives *certaverit*, *transierim*;
  - connecting relative *quem* (105);
  - *adsurgit* agreeing with the nearer subject (98);
  - *myrtus* nominative plural, fourth declension (64);
  - *sterilis* nominative singular (53);
  - *nec non* (2, 53).
- **13 (32) `l` "of one tree… of another"**: "tree" is understood, not in the Latin, but bare "of one the branches" does not read. The note gives "(tree)" in brackets. Kept.
- **55 `l` "overshadow it… from it growing… blight it bearing"**: the pronouns supply the object the note says is understood. Kept.
- **96 `i` "the cellars of Falernum"**: *Falernum* is the wine, and these are the cellars that hold it. That is accurate, and it keeps clear of the familiar "Falernian cellars". Kept.
- **39 `n` *una decurre* "a figure from racing"**: *decurro* is used of running a course. The sailing figure that follows is noted separately. Kept.
- **1 `l` ";" for the comma after *caeli***: English punctuation for the break in sense. Kept.
- **`about`**: checked against the text. "Campania" stands, for the Falernian cellars. Kept.
- **Elisions**: I checked each note's list against the hand scansion of every line. The only error was 26 ("No elision", now corrected). Units with no elision statement have none: 4–8, 20–21, 22, 28–29, 30–31, 42–44, 44–45, 53–54, 57–60, 63–64, 80–82, 91–92, 96, 97–98, 105–108.
- **Remembered English**, checked for every unit. Rephrased where listed above. Kept as drafted:
  - 9, 10–13, 14–16, 17–19, 20–21, 23–25, 28–34, 42–44 (the hundred tongues: "tongues by the hundred and as many mouths, and a voice forged out of iron" does not follow any version I remember), 44–46, 47–60, 61–64, 69–72, 74–79, 83–92, 93–96 (the drafted `i` is already distinct from "try the feet and tie the tongue"), 97–100, 103–104.
  - The names, and "a hundred", are unavoidable.
- **Advisory: none, agreed.**

## Scansion (all 108 lines hand-scanned)

I added entries to `scan-fixes.json`, each with its reason ("why"). The format is the existing one: one string per word, an elided syllable unmarked, a hiatus vowel marked, and a hypermetric syllable left unmarked after `×` (as G1.295).

**12 added.** The scanner was wrong on 11 lines: 1 of them flagged (69, UNRESOLVED) and 10 unflagged. The twelfth entry (G2.70) is needed for the build.

| key | flagged? | error |
|---|---|---|
| G2.16 | no | *Grāīs* two long syllables, *habitae* three: aes-cŭ-lŭs \| at-qu(e) hă-bĭ \| tae Grā \| īs ō \| rā-cŭ-lă \| quer-cus (15). The scanner split *habitae* into four and made *Gra* short. Drafter's reading confirmed |
| G2.20 | no | Right count, wrong quantities. *nātūră*, *mŏdōs*: Hōs nā \| tū-ră mŏ \| dōs prī \| mum dĕ-dĭt \| hīs gĕ-nŭs \| om-ne (15). The scanner had *na*, *tu* short and *ra*, *mo* long. **Missed by the drafter** |
| G2.28 | no | Right count, wrong quantities. *rādīcĭs*, *ĕgent*: nīl rā \| dī-cĭs ĕ \| gent ă-lĭ \| ae sum \| mum-quĕ pŭ \| tā-tor (15). The scanner had *ra*, *di* short and *cis*, *e* long. **Missed by the drafter** |
| G2.49 | no | Right count, wrong quantities (*nātūra* again): quip-pĕ sŏ \| lō nā \| tū-ră sŭ \| bēst tă-mĕn \| haec quŏ-quĕ \| sī quis (16). **Missed by the drafter** |
| G2.56 | no | Right count, wrong quantities. *ădĭmunt*, *fētūs*, *ūrunt*: S D S S D S. Drafter's reading confirmed |
| G2.69 | yes (UNRESOLVED) | Hypermetric. *horrida*'s -a elides into *et* (70), and *vero et* elides: In-sĕ-rĭ \| tūr vē \| r(o) et fē \| tū nŭ-cĭ \| s ar-bŭ-tŭ \| s hor-rĭ(da). `×` on *ri*, *da* unmarked. Drafter's reading confirmed |
| G2.70 | — | The scanner's own reading of 70 is right, but because 69 cannot be fitted, `scan_story` gives the whole unit 69–70 no `sc`. Without this entry, line 70 would fail the validator. As G1.296 beside G1.295 |
| G2.86 | no | Hiatus *radiī et*, with the long ī kept in the arsis of the third foot; *orchădĕs*; *amārā bācā*: or-chă-dĕ \| s et ră-dĭ \| ī ĕ-t ă \| mā-rā \| pau-sĭ-ă \| bā-cā (16). The scanner elided *radii* and misplaced every quantity in the line. Drafter's reading confirmed |
| G2.94 | no | Right count, wrong quantities. *temptātūră*: temp-tā \| tū-ră pĕ \| dēs ō \| lim vinc \| tū-ră-quĕ \| lin-guam (14). The scanner had *ta*, *tu* short and *ra* long. **Missed by the drafter** |
| G2.97 | no | *et* is short before *Amineae*, so the name must be Ă-mī-nē-ae: sun-t ĕ-t Ă \| mī-nē \| ae vī \| tēs fir \| mis-sĭ-mă \| vī-na (14). The scanner made *et* long before a vowel. Drafter's reading confirmed. The name's quantities are inferred from the metre |
| G2.101 | no | Right count, wrong quantities. *ĕgŏ*, *tē*, *Dīs*: Nōn ĕ-gŏ \| tē Dīs \| ēt men \| sīs ac \| cep-tă sĕ \| cun-dis (14). Drafter's reading confirmed |
| G2.108 | no | *Īŏnĭī* four syllables with a vowel I; *quŏt*, *nossĕ* short: nos-sĕ quŏ \| t Ī-ŏ-nĭ \| ī vĕ-nĭ \| ant ad \| lī-tŏ-ră \| fluc-tus (16). The scanner read *Io-* as consonantal i. Drafter's reading confirmed |

Summary of scanner errors:
- **11 lines wrong, 1 of them flagged (69), 10 unflagged.**
- The drafter caught 7 (16, 56, 69, 86, 97, 101, 108) and missed 4 (20, 28, 49, 94). All four missed lines have the right syllable count with wrong quantities.

Confirmed correct by hand (no entry), including the drafter's doubts and the packet's flags:
- **5** (COSTLY 2.8): *gravidūs autumno*, the -us lengthened in the arsis of the fifth foot; *pampineo* four syllables. The scanner is right, and so is the note.
- **67** (COSTLY 2.0): *Chāŏnĭī*, with *etiam* elided.
- **93** (COSTLY 2.0): *Psithi(a) ūtilior*, *tenuis* three syllables, *Lagēos*.
- **71**: *fagūs* lengthened at the third-foot caesura. The note is right.
- Also right:
  - 15 *Iovi* (consonantal I);
  - 19 *subicit*;
  - 32–33 *altĕrĭus*;
  - 37 *iaceant*, *Iuvat*;
  - 38 *oleā*;
  - 44 *ferrea*;
  - 68 *abies* three syllables;
  - 79 *deinde* and *cuneis*;
  - 84 *lōtō*, *Īdaeis*;
  - 87 *Alcinoi* four syllables;
  - 88 *Crustumiis*, *Syriis*;
  - 90 *Mēthymnaeo*;
  - 95 *prĕciae*;
  - 99 *Argītis*, *cui* one syllable;
  - 102 *Rhodi(a) et*;
  - 107 *Eurus* (Eu- one long syllable).
- No other hiatus. The only hypermetric line is 69. Lines 44, 51, 77, 85, 92, 98, 99 and 106 end in a vowel or -m before a vowel, and each scans complete.

## For QUESTIONS.md

- **`draft.py` is stale** against the reviewed `units.json`. Do not re-run `make_units.py` for this part without first carrying these edits into `draft.py`.
- **Decided in review, for the owner to overrule if he wishes**:
  - 5 *gravidus* is lengthened in arsis in the fifth foot;
  - 71 *fagus* is lengthened at the caesura;
  - 86 *radii et* is a hiatus;
  - 97 *Amineae* is scanned Ă-mī-nē-ae on the metre's evidence alone.
- **22 *aliae… quas*** is kept as Greenough prints it (most texts *alii… quos*). The owner may want to know that the reading is unusual.
- **Scanner watch list, added**:
  - *nātūra* is mis-scanned with short a and u whenever it falls across a foot boundary (20, 49; right at 9);
  - *temptātūra* (94) and *rādīcis* (28) also have long vowels read short;
  - all four of these lines are unflagged and have the right count.
- **Build note**: a hypermetric line leaves its whole unit without `sc`, so the next line in the same unit needs an entry too (G2.70 here, as G1.296). The three remaining COSTLY report lines (5, 67, 93) are correct.
