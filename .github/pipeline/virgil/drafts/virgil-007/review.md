# virgil-007 (Ecl. VII) — adversarial review, 2026-12-06

Two full passes over all 36 units (grammar, quantity, scansion and attribution claims in `n`; `t`→`l` word by word;
`l`↔`i`; remembered English; speakers and speech marks; misprint; advisory), and every one of the 70 lines scanned by
hand against the scanner's output. Edits made by script (load, change `l`/`i`/`n`, `json.dumps(…, ensure_ascii=False,
indent=1)` as `virgil_lib.jdump`), never by retyping. Checked against a copy of the drafter's `units.json` taken before
editing: `title`/`titleEn`/`part`/`about` unchanged; every unit's `t`, `ln`, `p`, `v` unchanged; every `l` has as many
line breaks as its `t`; every speaker turn's first `i` still opens with the speaker's name. 28 of 36 units changed.
`make_units.py` was **not** re-run, and `draft.py` was **not** updated: re-running it would overwrite this review's
edits, so `units.json` is now the source of record for this part. The build's scansion step was reproduced in a
scratch script (scanner on the units, `scan-fixes.json` applied with the build's word check, then the validator's
six-feet / 12–17 syllables / foot-pattern check): all 9 new fixes apply, all 70 lines pass.

## Changes to units.json

| ln | field | before → after | severity |
|---|---|---|---|
| 11–13 | l, i, n | *praetexit* is **present** (perfect *praetexuit*), not perfect: `l` "has fringed" → "fringes"; `i` "the Mincius has edged" → "the Mincius edges"; `n` "'praetexit' — 'has fringed', literally 'woven a border on'" → "'fringes', present tense (the perfect would be 'praetexuit'), literally 'weaves a border on'" | major |
| 53–54 | n | "and 'castaneae' elided before 'hirsutae', giving a slow spondaic fifth foot" — with *castaneae* elided the line will not scan → "read with two hiatuses: 'iuniperi' keeps its long final i before 'et', and 'castaneae' keeps its final ae before 'hirsutae' (cas-ta-ne-ae hir-), giving a slow spondaic fifth foot" (fix E7.53) | major |
| 59–60 | l | "at Phyllis's coming our grove all will be green" — *nostrae* is genitive with *Phyllidis*, not with *nemus* → "at our Phyllis's coming the grove all will be green" (`i` and `n` already right) | major |
| 1–3 | l | "had driven together their flocks" ("their" added) → "had driven together flocks" | minor |
| 1–3 | n | "Line 3 is chiastic: Thyrsis… sheep, Corydon… goats" (that is parallel, not chiasmus) → "Lines 2–3 are chiastic: Corydon… Thyrsis, then Thyrsis… Corydon." | minor |
| 1–3 | n | "the name is used again for a different man" (not checkable) → "names recur from Eclogue to Eclogue, and nothing ties him to the exile of Eclogue I" | minor |
| 1–3 | n | Daphnis "is here a living man, an older herdsman whose presence makes him, in effect, the judge" ("older" not in the text; the poem never names a judge) → "bears the name of the legendary herdsman … but here he is a living man, and seems to sit as judge, though the poem never says so" | minor |
| 1–3 | n | "'distentas lacte' … ablative of cause" (means rather than cause) → "ablative" | minor |
| 4–5 | n | "so 'Arcades' means Arcadians in their art" → "is usually taken to mean" | minor |
| 6–8 | n | "'defendo a frigore' — 'ward off the cold from', with 'a'" (that is the other construction: here *myrtos* is the thing protected) → "'protect (the myrtles) from the cold': the thing protected in the accusative, the danger with 'a'. So the weather is still cold, probably early spring." (the 45–47 note's cross-reference to line 6 now contrasts correctly) | minor |
| 14–16 | n | "'certamen… magnum' frames the line" (the line opens with *et*) → "spans the line after 'et'" | minor |
| 21–22 | i | "such as you grant my friend Codrus" (the note supplies *concessistis*) → "such as you have granted my friend Codrus" | minor |
| 21–22 | n | "'Libethrides' has its first syllable long" → "its first two syllables long, from the Greek diphthong and eta, and its Greek ending '-es' short: Li-be-thri-des" (fix E7.21) | minor |
| 22–24 | n | "'arguta… fistula' … framing the line with 'sacra… pinu'" (the two pairs interlock, abab; neither frames the line) → "interlaced with 'sacra… pinu'" | minor |
| 22–24 | n | added "'facit' has its short last syllable lengthened at the pause in the third foot" — otherwise the reader cannot scan *ille facit; aut* (scanner right here) | minor |
| 22–24 | n | "the pine was Pan's tree" → "the pine was held sacred to Pan" | minor |
| 25–26 | n | "Thyrsis means himself, framing line 25" (*crescentem… poetam* enclose only *ornate*) → "the two words enclose 'ornate'" | minor |
| 27–28 | l | "with baccar my forehead" (no possessive in the Latin) → "with baccar the forehead" | minor |
| 31–32 | n | "Aen. 1.337, where Venus … describes the same crimson boot" (Aen. 1.337 has *purpureo*, not *puniceo*) → "describes the same boot laced high on the calves ('suras vincire cothurno')" | minor |
| 33–34 | n | "'Sinum' — a wide bowl, an old word kept in country use" (source unchecked) → "a wide bowl (sīnum, long i)" | minor |
| 34 | n | "'pauperis horti' … the adjective is transferred from the owner to his plot" (*pauper* with things is ordinary Latin) → "'of a poor garden', i.e. a poor man's" | minor |
| 41–43 | n | "ancient writers derived the word 'sardonic' from the grimace it caused" → "some ancient writers connected the 'sardonic' grin with the grimace it was said to cause" | minor |
| 51–52 | n | "'numerum' … a proverb" → "probably proverbial" | minor |
| 53–54 | l | "strewn lie everywhere each under its own tree fruits" (*sua* is short-a neuter plural with *poma*, not ablative with *arbore*) → "strewn lie everywhere their own under each tree fruits" | minor |
| 53–54 | n | "'sua quaque sub arbore' … 'sua' refers to it" → "'sua quaque sub arbore… poma' — 'its own fruit under each tree': … 'sua' (short final a, so neuter plural) agrees with 'poma' and refers back to the tree" | minor |
| 59–60 | n | "Phyllis, named in line 14 as a girl who might have penned the lambs, is Thyrsis's love here" (same girl not stated) → "Phyllis, the name of line 14, is Thyrsis's love here" | minor |
| 63–64 | n | "'corylos' — 'hazels', a Greek-derived name" (*corylus*/*corulus* is a native Latin word with a Greek-looking spelling) → "'corylos' — 'hazels'" | minor |
| 67–68 | n | "Daphnis's verdict is not reported" (presumes Daphnis judged) → "no verdict is reported" | minor |
| 6–8 | n | added "its o is elided before 'Ille' in line 8" (*aspicio*) | style |
| 18–19 | n | added *coepere* elided before *alternos* | style |
| 25–26 | n | added *hedera* ablative (long a), *crescentem* elided, *poetam* three syllables (fix E7.25) | style |
| 29–30 | n | added "its a and o long; 'Micon' has a short i" (fix E7.30) | style |
| 35–36 | n | added *fetura* "with long e and u" (fix E7.36) | style |
| 37–40 | n | added "'Nerine' has all three vowels long, as the metre requires" (fix E7.37) | style |
| 41–43 | n | *proiecta… alga* "ablative of comparison" added | style |
| 45–47 | n | *rara… umbra* "ablative (both a's of 'rara' long)" added (fix E7.46) | style |
| 65–66 | n | *abiēs* "as the metre shows before 'in'" added (the drafter's from-memory claim is confirmed by the scansion) | style |
| 69–70 | n | *memini* "takes the present infinitive for what one saw oneself" added | style |
| 22–24 | i | "here, on this holy pine, my tuneful pipe will hang" → "my clear-voiced pipe will hang up here on the holy pine, its work done" (near-verbatim echo of a familiar version) | style |
| 25–26 | i | "Shepherds of Arcadia, crown your rising poet with ivy, so that jealousy may burst Codrus's belly" → "Arcadian shepherds, deck the young poet growing up among you with ivy, so that Codrus may burst his insides with envy" (echo of "Shepherds of Arcady, crown with ivy your rising poet") | style |
| 29–30 | i | "This head of a bristling boar is yours, Delia, a gift from young Micon, and these branching antlers of a long-lived stag" → "Delia, little Micon gives you this boar's head, bristles and all, and the many-pointed antlers of a stag that lived long" (echo) | style |
| 37–40 | i | "more beautiful than pale ivy" → "more beautiful than ivy of the lightest green" (echo of "lovelier than pale ivy"; new-renderings.md updated) | style |
| 41–43 | i | "if this day is not already longer to me than a whole year" → "if today has not already lasted longer for me than a whole year" (verbatim echo) | style |
| 55–56 | i | "you would see even the rivers run dry" → "the very rivers, you would find, would dry up" (echo of "you would see even the rivers dry") | style |
| 57–58 | i | "Liber has grudged the hills the shade of their vine-leaves" → "Liber has refused the hills their shade of vine-leaves" (near-verbatim echo) | style |
| 61–62 | i | "the myrtle to lovely Venus, and his own laurel to Phoebus" → "the myrtle to Venus in her beauty, and to Phoebus the laurel that is his own" (verbatim echo) | style |

Counts: **3 major, 25 minor, 18 style** (46 changes).

## Refused or kept findings (checked, no change)

- **69–70 speaker prefix.** Greenough prints no name at 69, so the archive runs 65–70 as one Thyrsis turn. *Haec memini… Thyrsim* cannot be Thyrsis speaking, and the reader shows speakers only through the `i` prefix, so without "Meliboeus: " the English would put Meliboeus's verdict in Thyrsis's mouth. Kept the drafter's choice (the unit breaks at the full stop after 68, no `p`, the note says the print gives no name; the build's checks pass). Raised for the owner in QUESTIONS (below).
- `l` "Here"/"here" for *huc* (6, 9, 11): kept; English "come here" carries the motion, and the notes give "hither".
- `l` 31 "If my own this shall be": kept; *proprium* needs a possessor in English, and the note marks "(my)".
- `i` 1–3 "Thyrsis his sheep, Corydon his she-goats", 33 "A bowl of milk and these cakes, Priapus", 65–66 the tree list: the structure is the Latin's own; no distinctive wording borrowed.
- `i` 45 "grass gentler than sleep", 4–5 "Arcadians each of them", 69–70 "only one Corydon, and no one can touch him": the drafter's avoidance of the famous phrasings holds; kept. *Arcades ambo* is not reproduced in `l` either.
- `i` 45–47 addresses the arbutus as "you" and the springs/grass as "them" (*vos*): kept; the arbutus is among the addressees and English cannot keep both as "you".
- From-memory claims checked and kept: *vir gregis* from Theocritus (Id. 8.49, the he-goat "husband of the white goats"); *somno mollior* from Theocritus (Id. 5.51, "softer than sleep"); Galatea and the Cyclops in Theocritus (Id. 11); the proverb quoted in Ecl. VIII (8.63 *non omnia possumus omnes*); Codrus's *iurgia* at Ecl. 5.11; Ecl. 3.59 *amant alterna Camenae*; Aen. 1.337 *purpureoque alte suras vincire cothurno* (line number right; "crimson" changed, above); Alcides from Alcaeus; Libethra in Pieria or near Helicon; *abiēs* (confirmed by the metre).
- Misprint 7.3 *Trhyrsis*: handled per rule 5b (t as printed, `l`/`i` read Thyrsis, note opens with the print's reading). Small letters after a full stop at 11 (*huc*) and 17 (*posthabui*) are Greenough's habit, not misprints: agreed.
- Speech marks: “ opens in the 8–9 unit (*“Ocius” inquit / “huc ades…*), ” closes the 11–13 unit; `t`, `l` and `i` balanced. The contest stanzas are whole turns under the singers' names: no “ ” in `i`, correct.
- No unit crosses a speaker change; every turn's first unit opens with the speaker's name.
- Advisory: none, agreed (Priapus named only as a garden guardian; nothing sexual, violent or graphic).

## Scansion (all 70 lines hand-scanned)

Scanner errors, all entered in `scan-fixes.json` with reasons — **9 added, 7 of them unflagged**:

| key | flagged? | error |
|---|---|---|
| E7.10 | no | *requiesce* read with consonantal i (requ-jes-ce); it is re-qui-ēs-ce, as E1.80 |
| E7.21 | no | *Lībēthrĭdĕs*: scanner had Lĭ-bĕ-thrī-dēs |
| E7.25 | no (cost 0.0) | *hĕdĕrā*, *ornāte*, *pŏēta* three syllables: scanner had he-/de- long, na- short, poe- a diphthong |
| E7.30 | no | *rāmōsa*, *Mĭcōn*: scanner had ra-/mo- short, Mi- long |
| E7.36 | no | *fētūra*, *grĕgem*: scanner had fe-/tu- short, gre- long |
| E7.37 | no (cost 0.0) | *Nērīnē Gălătēa*: scanner had -ri-/-ne short and Galatea's e short |
| E7.46 | no | *rārā* (ablative) and *vĭrĭdis*: scanner had rara two shorts, vi-/ri- long |
| E7.53 | COSTLY 3.2 | double hiatus (*iuniperī et*, *castaneae hirsutae*), spondaic fifth foot; scanner elided -ri and split *ae* |
| E7.61 | COSTLY 2.0 | *Ĭacchō* three syllables (as E6.15, which cites this line); scanner made the I consonantal |

Confirmed correct by hand (no entry): every other line, including the watch-list points — *deerraverat* synizesis (7),
*Meliboee* four syllables (9), *Mincius* three (13), the double elision *Neque ego Alcippen* (14), *Cōdrus* by
position (22, 26), *facit* lengthened at the caesura (23), *āpri* by position (29), *Sīnum*, *Prĭāpe* (33),
*Corydōn*/*Corydōnis* (2, 3, 16, 20, 40, 70), *āĕris* (57), *Līber* (58), *abiēs* (66), *Lycidā* (67), *Thyrsim*
(69). No Greek *eu*, no initial *Ae-*, no consonantal i after a prefix other than *proiecta* (42, scanned right).

## For QUESTIONS.md

- **Ecl. 7.69–70 speaker.** Greenough prints no speaker at 69, so the archive (and the build) count 65–70 as Thyrsis's
  turn; the `i` of the 69–70 unit opens "Meliboeus: " (the build allows it: it requires the prefix only where the archive
  marks a speaker). Owner may prefer no prefix, or a `speaker` added at 69 in the archive (which would add a `p` there and
  change the pinned source's paragraphing).
- `draft.py` is stale against the reviewed `units.json` (the review edited `units.json` only). Do not re-run
  `make_units.py` for this part.
- Scanner watch list, added: *requiesco* again (E7.10, as E1.80), *poeta* run into a diphthong (E7.25), Greek names with
  long vowels (*Nērīnē*, *Lībēthrides*), double hiatus with a spondaic fifth foot (E7.53). 7 of Ecl. VII's 9 scanner
  errors were unflagged.
