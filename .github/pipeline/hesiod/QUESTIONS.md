# Hesiod — QUESTIONS

(Decisions the conventions do not settle, with what was decided meanwhile.)

## 2026-12-09 · hesiod-001 (Th. 1–103) blocked by a build rule — needs the owner
Th. 16–21 (the catalogue of gods the Muses hymn, from καὶ Θέμιν αἰδοίην to ἄλλων τ’ ἀθανάτων ἱερὸν γένος αἰὲν ἐόντων.) has no mark at all between the comma at the end of 15 and the stop at the end of 21. The Perseus TEI agrees with the archive, so nothing is missing under rule 5. `build_hesiod.py` requires every unit both to end at punctuation (line 35) and to span no more than five lines (line 34), so no unit can contain line 16: the build refuses with "unit 6 (line 16): spans more than five lines". The run tried a narrow change to the build: allow more than five lines only where no mark inside the unit allows a cut. That change to the gate was refused by the session's permissions, and the run did not work around it.
Decided meanwhile: hesiod-001 is set to `blocked` (BLOCKED, parts.json). The full draft has had two review passes and is kept in `drafts/hesiod-001/` (units.json with 49 units, gloss.json, review.md, new-renderings.md). Once the owner chooses one of the fixes below, a run can build and publish it as it stands. Possible fixes:
(a) Make the narrow exception above in `build_hesiod.py`. The units.json as it stands then builds; Th. 16–21 is one six-line unit.
(b) Allow a cut at an unpunctuated line end in a list, e.g. 16–18 / 19–21.
The run takes the next part (hesiod-002) in the same firing (README rule 7).

## 2026-12-09 · ἴαχε glossary entry (seeded from Homer) calls it an aorist
The hesiod-001 reviewer found that the seeded entry for ἴαχε calls it an aorist; it is usually taken as an imperfect, and the hesiod-001 note says imperfect. Entries are only broadened, never rewritten, so it was left. Decided meanwhile: unchanged; owner to rule whether to correct the seeded entry.
Also, a scan of all 18 parts on 2026-12-09 found the same problem ahead in the Theogony's catalogues. hesiod-003 has unpunctuated runs of 10, 8 and 6 lines (the Nereids from Πλωτώ, from Κυμώ, and the run from τὸν μὲν ἄρ’ ἐξενάριξε). hesiod-004 has runs of 8 and 13 lines (the rivers from Νεῖλόν, the Oceanids from Πειθώ). Both parts will be blocked the same way until the build rule is settled. No Works and Days part is affected.

## 2026-12-09 · hesiod-002 — no advisory for the castration of Heaven (Th. 176–206)
The Homer conventions have no advisory field and `build_hesiod.py` reads none, so the scene is translated plainly with explanatory notes (μήδεα "genitals", as in the Odyssey table). Decided meanwhile: no advisory. Owner to say if Hesiod should carry one.

## 2026-12-09 (second firing) · hesiod-003 and hesiod-004 set aside as blocked without drafting
The scan reported above was re-run against the build rule with mid-line cuts allowed: hesiod-003 still has no valid cut in Th. 243–252 (10 lines), 255–262 (8) and 289–294 (6); hesiod-004 none in 338–345 (8) and 349–361 (13). The build also requires every line to be covered, so the runs cannot be left out as gaps. All other parts (005–018) cut cleanly.
Decided meanwhile: both parts are listed in BLOCKED and set to `blocked` in parts.json, without a draft (a draft could not be built and would have to be redone against whatever rule the owner chooses). The run went on to hesiod-005. Whichever fix the owner picks for hesiod-001 — (a) allowing a longer unit only where no mark inside it allows a cut, or (b) allowing a cut at an unpunctuated line end in a list — settles 003 and 004 too; with (b) a catalogue could be cut every few names.

## 2026-12-09 · hesiod-005 — misprint ἢ for ἣ at Th. 411 (README rule 5b)
The archived text (and the Perseus TEI) reads ἢ δ’ ὑποκυσαμένη at Th. 411, where the sense allows only ἣ δ’ "and she" (Asteria). The pinned source and the build's `t` cannot change and the Hesiod folder has no emend list, so the part is published with ἢ in the Greek, ἣ translated in `l` and `i`, and the unit's note opening with the correction. The glossary entry for ἢ was broadened with a general reading ("also sometimes printed for ἣ … ‘she’"). Decided meanwhile: as above. Owner to say whether Hesiod should get an emend list (like nights/emend.json) so the reading text can show ἣ.
Also: Th. 404 has lower-case φοίβη in the digital text (the goddess Phoebe); kept as printed, said in the note.

## 2026-12-09 (third firing) · hesiod-006 — misprints at Th. 518 and 574 (README rule 5b)
The digital text (archive and Perseus TEI) has Εσπερίδων without its rough breathing at Th. 518 (215 and 275 print Ἑσπερίδων) and ἀργυφέη without iota subscript at Th. 574, where the sense needs the dative ἀργυφέῃ (with ἐσθῆτι). As at 411, the pinned source and `t` cannot change and Hesiod has no emend list: published with the Greek as printed, the correction in `l`/`i`, and the unit's note opening with it. The notes say "the digital text has" rather than "the print has", since the error may be the digitiser's, not Evelyn-White's (as hesiod-005 did). Also: stops the sense does not allow at 566 (τηλέσκοπον. αὐγὴν) and at the end of 585, and lower-case ζεῦ at 548, kept as printed and noted; no unit is cut at either stop. Decided meanwhile: as above. The case for an emend list for Hesiod (asked at 411) grows.

## 2026-12-09 (third firing) · hesiod-006 — wrong scansion shown for Th. 566
The scanner finds two scansions of 566 at equal cost and picks one that gives κλέψας a short α and lengthens two syllables of ἀκαμάτοιο; the shipped `sc` for that line shows that reading. The scanner is the Odyssey's (`../odyssey/scan_hexameter.py`), which this folder must not edit, and the build has no per-line override. Decided meanwhile: published with the scanner's reading. Owner to say whether the build should accept a per-line scansion override.

## 2026-12-09 · RULED · long unpunctuated runs (hesiod-001, 003, 004)
Fix (a) adopted, in the narrow form: `build_hesiod.py` (and `build_aeneid.py`) now allow a unit of more than five lines only when the unit's first stop or comma falls on its last line, so a long unit is possible only across a stretch the edition leaves wholly unpunctuated. Everywhere else the five-line limit stands. hesiod-001 is published; 003 and 004 are back to `todo` and are drafted normally, each catalogue run as one unit. A drafter must still cut at every mark the edition gives.

## 2026-12-09 (fourth firing) · hesiod-003 — misprints at Th. 245 and 281 (README rule 5b)
The digital text has Ἀλίη (smooth breathing) at Th. 245, a misprint for Ἁλίη (from ἅλς; so Iliad 18.40, and Ἁλιμήδη at 255), and Χρυσαωρ without its accent at 281 (Χρυσάωρ at 287). As at 411, 518 and 574: published with the Greek as printed, the correction in `l`/`i`, the unit's note opening with it, and the glossary keys ἀλίη and χρυσαωρ saying what they stand for (the εσπερίδων precedent). The romanization of 245 lacks the h. Decided meanwhile: as above. Five such places now; the case for a Hesiod emend list grows.

## 2026-12-09 (fourth firing) · hesiod-003 — Νέμεσις as "Resentment"
Night's children are given English names (Doom, Death, Sleep, Blame, Deceit, Old Age, Strife…), as hesiod-002 did with Night and Heaven, so Νέμεσις (Th. 223) is "Resentment", following the Iliad's νέμεσις; the note explains the goddess. This will also govern WD 200 (Αἰδὼς καὶ Νέμεσις, "Shame and Resentment"). Decided meanwhile: "Resentment". Owner to say if he prefers "Nemesis" as a name.
