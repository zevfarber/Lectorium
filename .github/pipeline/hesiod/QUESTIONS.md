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
