# virgil-001 (Ecl. I) — adversarial review, 2026-12-05

Two full passes over all 47 units (grammar and claims in `n`; `t`→`l` word by word; `l`↔`i`; remembered English;
speech marks; scansion of all 84 lines by hand against the scanner; register). Edits made by script; no `t`
touched (verified against a copy of the draft taken before editing). No `sc` key in units.

## Changes to units.json (24 fields)

| ln | field | before → after | severity |
|---|---|---|---|
| 18 | n | "missing from some of the oldest manuscripts and is identical with Eclogue 9.15 … Greenough prints it without brackets" → Greenough marks the line as spurious (the TEI has it in `<del>`); it closely repeats Ecl. 9.15 (*ante sinistra cava monuisset ab ilice cornix* — not identical) and is thought copied from there; kept as part of his text. Manuscript claim cut (could not be verified from a PD source). | major |
| 58 | n | *aëria* "a-ē-ri-a" → "ā-ĕ-ri-ā" (first a long, e short, ablative -ā long; the scansion agrees) | major |
| 16 | n | "colon and dash … the next line adds a second omen" → "mark a break in the thought; on the line that follows, see its note" (follows from the 18 finding) | minor |
| 6 | n | "in lines 42–45" → "in lines 43–46" (the meeting is *hic illum vidi…*, 43, and the reply is 46) | minor |
| 9 | n | "Greenough prints no stop …: Meliboeus breaks in" → "… though the sentence is complete; the turn ends here" (the interruption was an inference) | minor |
| 11 | l | "do I envy you" → "do I envy" (*invideo* has no object; "you" was added in `l`) | minor |
| 19 | n | "'qui' rather than 'quis' asks what sort of god he is" → "'qui' stands where prose would more often have 'quis'" (the "what sort" reading is doubtful as stated) | minor |
| 43 | n | "the young man is Octavian" (asserted) → "taken (see line 6) to be Octavian, who was about twenty-two in 41 BCE" (consistent with the hedge at line 6) | minor |
| 46 | n | "it is addressed to the petitioners as a group" → "the plural suggests the petitioners as a group" | minor |
| 54 | n | added: *suadebit* is three syllables, swā-dē-bit (matches the new scan fix) | minor |
| 71 | n | "many of the legionaries were recruited in Gaul and other provinces" → "some of the veterans had been recruited outside Italy" (softened) | minor |
| 71 | n | "'haec… novalia' frames the line, with 'impius… miles' around it" (self-contradictory) → "'impius… miles' encloses 'haec tam culta novalia'" | minor |
| 1 | n | names "are Greek, out of that tradition" → "in keeping with that tradition (Tityrus and Amaryllis are Theocritus's own)" — Meliboeus is not a Theocritean name | minor |
| 12 | n | "'duco' (lead, by a rope)" → "(lead, going in front)" (the rope was a guess) | style |
| 4 (2nd unit) | i | "idle in the shade, teach the woods to ring with the name of" → "at leisure in the shade, teach the woods to sound back the name of" (echo) | style |
| 28 | i | "She came late, but she did turn and look my way, idle as I was, when my beard had begun to fall whiter under the shears" → "Late though she was, she did turn her eyes to me in my idleness, when the beard that dropped as I trimmed it was already whiter" (echo of a familiar version; *venit* belongs to line 30) | style |
| 47 | i | "How fortunate you are in your old age! So your land will stay yours … slimy rushes cover" → "Old man, how fortunate you are! So the farm is still to be yours … muddy rushes spread over" (echo; *limoso* = muddy) | style |
| 52 | i | "Fortunate old man, here … you will look for the cool" → "Old man, how fortunate you are! Here … you will seek out the cool" (echo, and now repeats 47 as the Latin does) | style |
| 60 | i | "than his face will fade from my heart" → "will slip from my heart" (echo; closer to *labatur*) | style |
| 65 | i | "set apart beyond all the rest of the world" → "far away and shut off from the whole world" (closer to *penitus toto divisos orbe*) | style |
| 72 | i | "See where strife has brought us, citizens in misery! These are the men for whom…" → "Look at the pass that civil strife has brought our wretched countrymen to! And it was for these men that we sowed our fields!" (verbatim echo of a familiar version) | style |
| 74 | i | "Go on, Meliboeus, graft your pear trees now, plant your vines out in rows." → "Now graft your pear trees, Meliboeus; set your vines out in their rows!" (echo) | style |
| 75 | i | "Move on, my goats, move on — a flock that was content, once." → "Off you go, my goats, a flock that throve once — off you go." (echo) | style |
| 78 | i | "I shall sing no songs; no more, my goats, with me to tend you, will you crop…" → "There will be no more songs from me; and you, my goats, will not graze with me as your herdsman on…" (close to a familiar version) | style |
| 83 | i | "smoke is rising from the rooftops of the farms, and the shadows reach longer down from the high hills" → "the ridges of the farmhouse roofs are smoking, and the shadows falling from the tall mountains grow longer" (echo) | style |

Totals: major 2, minor 12, style 10. `new-renderings.md` updated for 1.47/1.52 and 1.83–84.

## scan-fixes.json (6 lines added)

All 84 lines were scanned by hand against the scanner's output.
- **Scanner wrong, fixed:** E1.15 (scanner had *gre*, *gis*, *li* long and *ah*, *nūdā*, *cō-* short — the fit was metrical but every quantity in feet 1–4 was wrong); E1.56 (*suādēbit*: consonantal u, as Aen. 2.9; scanner read su-ă-); E1.80 (*requiēscere*: scanner made the i consonantal, *requ-jes-*).
- **Scanner right, entered as "confirmed by hand" to clear the COSTLY flag** (the Aeneid's practice, e.g. 2.41): E1.31, E1.32 (*Galatēa*, long e), E1.64 (*nostr(o) illīus*, long i).
- Checked and left to the scanner (correct): 7 (*illĭus*, *mihī*), 38 and 44 (*cui* one syllable; line 8 has no *cui*), 50 (*insuēta*, consonantal u), 53 (*fontīs*; *sacros* with *sa* long by mute + liquid), 59 (*gemer(e) āĕriā*: elision, no hiatus; ë marks a and e as separate vowels), 76 (*prō-iec-tus*, consonantal i after prefix), 84 (*mai-ō-rēs*). The poem has no Greek *eu* and no initial *Ae-* name.

## Refused / not changed

- Ecl. 1.1–2 house rendering: used as written (closing ";" accepted).
- Line 46 speech marks: already right (single-unit speech, “ and ” both on the one unit, in `t`, `l` and `i`); Greenough's TEI does print them here.
- Line 6 `i` ("this ease of ours is a god's doing") and line 30 `i` ("now that Amaryllis has me"): checked for echo; not distinctive. Kept.
- "teach the woods" (line 5): the construction *doces … silvas* forces it; only the surrounding wording was changed.
- Line 18 augury sentence (left favourable at Rome, unfavourable in Greek usage; here bad): a standard commentary point; kept.
- Line 7 note on Caesar's deification (42 BCE) and *divi filius*: accurate; kept.
- "Galatea, it seems, was expensive" (32): light, but true to the passage; kept.
- Note length: mean 73.5 words against the Aeneid pilot's 66.5; within range, no cuts made.

## Unresolved — for the orchestrator / owner

- **Greenough brackets Ecl. 1.18 (and Ecl. 5.49) as spurious** (`<del>` in the TEI), but `archive_virgil.py` applies the `<del>` → `[ ]` normalisation only in the Georgics branch, so the archive (and this part's `t`) prints 1.18 without brackets, against the Aeneid rule that bracketed lines are printed in `[ ]`. Fixing it means changing the archiver's Eclogues branch, re-archiving, and updating `parts.json` sha256 for virgil-001 (and the part with Ecl. 5.49); conventions.md also says only "Five lines Greenough brackets" (Georgics) — it should mention the two Eclogue lines. Outside this reviewer's remit (no `t` changes); the 1.18 note is written so it stays true either way.
