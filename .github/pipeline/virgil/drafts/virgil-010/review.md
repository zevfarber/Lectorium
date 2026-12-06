# virgil-010 (Ecl. X) — adversarial review, 2026-12-06

Two full passes over all 37 units (grammar, quantity, scansion and attribution claims in `n`; `t`→`l` word by word;
`l`↔`i`; remembered English; speech marks; misprints; advisory), and every one of the 77 lines scanned by hand against the
scanner's output. Edits made by script (load, change `about`/`l`/`i`/`n` by exact replacement, write with `virgil_lib.jdump`),
never by retyping; the script asserted that every unit's `t`, `ln`, `p`, `v` are unchanged and that every `l` has as many line
breaks as its `t`. No `sc` written. One paragraph, one turn (no Greenough speaker headings in this Eclogue), so no name prefixes.
“ ” balance in every layer (`t` 8/8, `l` 8/8, `i` 6/6): the shepherds' question (21), Apollo (22–23), Pan (28–30), and
Gallus's speech opening at 31 (unit 31–33) and closing at 69. 16 of 37 units changed, and `about`.

**`draft.py` predates this review** and was not updated; `make_units.py` must not be re-run (it would overwrite these edits).
`units.json` is the source of record for this part.

The build's scansion step was reproduced in a scratch script (scanner on the units, `scan-fixes.json` applied with the build's
word check, then the validator's six-feet / 12–17 syllables / foot-pattern check): all 8 new fixes apply, all 77 lines pass.
`build_virgil.py` has no dry-run mode, so the build was not run.

## Changes to units.json

| ln | field | before → after | severity |
|---|---|---|---|
| about | — | "visitors came to question him: shepherds, Apollo, Silvanus and Pan" (Silvanus asks nothing) → "visitors came to him: herdsmen, Apollo, Silvanus and Pan" | minor |
| 13 | n | "'Illum' … put first, as again at 14" (at 14 *illum* is the second word, after *Pinifer*) → "put first; 'illum' comes again at 14" | minor |
| 24–25 | n | "Priapus, the third god at Daphnis's side in Theocritus (Id. 1.81)" (Priapus comes second, after Hermes; the third is Aphrodite) → "Priapus, who comes to Daphnis after Hermes in Theocritus (Id. 1.81)" | minor |
| 33–34 | n | "Scansion: the interjection 'O' is never elided; here it follows a full pause" (beside the point: *Arcades* ends in a consonant and *O* stands before *mihi*, so no elision is in question) → "nothing is elided here ('Arcades' ends in a consonant, and 'O' stands before 'mihi'), and both syllables of 'mihi' are short: …" | minor |
| 35–36 | n | "'vestri' … agreeing with 'gregis' and understood with 'uvae'" (*vestri* cannot agree with the feminine *uvae*) → "agreeing with 'gregis', 'your flock'; the sense carries over to 'uvae', 'your grapes'" | minor |
| 49 | n | "'teneras… plantas' frames the line round 'glacies… aspera'" (the line opens *ah, tibi ne*) → "encloses 'glacies secet aspera'" | minor |
| 58–60 | l | "to whirl Cretan horn / arrows" (*Cydonia*: `l` keeps the name; the note explains it, `i` says "Cretan") → "to whirl Cydonian horn / arrows" | minor |
| 72–74 | n | "so the first syllable is long (sūb-icit)" (the macron claims a long vowel; the u is short, the syllable long by position) → "long by position, though its u is short (sub-jicit)" | minor |
| 6–8 | i | "Let us tell of the troubled love of Gallus" ("Gallus' troubled loves" is a stock wording) → "Let us tell of the love that gave Gallus no peace" | style |
| 21–23 | i | "“Gallus,” he said, “what is this madness?" (close to the familiar "what madness is this?" / "why this madness?") → "“Gallus,” he said, “why are you raving?" (*insanis*) | style |
| 49 | i | "Ah, may the jagged ice not cut your tender feet!" (close to a familiar prose version, "sharp ice … tender feet") → "Ah, and may the jagged ice not cut the soft soles of your feet!" (*plantas*, as the note and `l` give it) | style |
| 37–40 | n | "The print has 'Phillis', a misprint for 'Phyllis', corrected here: the name …" → "… corrected here. The name …" (the standing form of the opening) | style |
| 11–12 | n | added "'Aoniae' has four syllables, Ā-ŏ-nĭ-ae, and 'ulla' its final a short: ul-la mo- \| ram fe- \| ce-re ne- \| qu(e) A-o-ni- \| ae A-ga- \| nip-pe" (fix E10.12) | style |
| 28–30 | n | added "'crudelis' has its first two syllables long: nec la-cri- \| mis cru- \| de-lis A- \| mor nec \| …" (fix E10.29) | style |
| 46–48 | n | added "'sola' is nominative with 'tu', its a short; 'ah' is long", with the scansions of 47 and 48 (fixes E10.47, E10.48) | style |
| 67–68 | n | "with a short i: not 'liber', 'free'." → adds ", which has a long one" | style |
| 69 | n | added that *Amor*'s short o counts long at the main pause in the third foot (the scanner reads this right; the reader needs it to scan the line) | style |
| 70–72 | n | added "('Pierides' has four syllables, Pī-ĕ-rĭ-des, as at Ecl. 9.33)" (fix E10.72) | style |

Counts: **0 major, 8 minor, 10 style** (18 changes).

## Refused or kept findings (checked, no change)

- **10.37 *Phillis* (rule 5b)**: agreed it is a misprint. The archive spells the name with y everywhere else (*Phyllis* ×3,
  *Phyllida* ×4, *Phyllidis* ×2, 41 among them); *Phillis* occurs once. `t` as printed, `l`/`i` read Phyllis, the note opens
  with the standing formula (punctuation corrected above). Same quantity either way, so no scan consequence.
- **10.61 *ut* kept as printed**: agreed. *ut* gives sense (a result clause after *tamquam… sit medicina*), and a different word
  is not a letter slip; the note gives *aut* as the reading of many editions without claiming more. `l` "so that", `i` "one that
  would make" follow *ut*.
- **10.69** uses the house rendering exactly: `l` "all things conquers Love: let us too yield to Love.”", `i` "Love overcomes
  everything; so let us give way to Love as well.”" (the colon of the house `l` kept against the print's semicolon; the closing ” is
  Gallus's speech ending). Agreed.
- **Advisory: none, agreed.** Love-madness, war, a lover gone off with a soldier; nothing sexual or violent described.
- **Speech marks**: Greenough prints all of them; the unit boundaries respect them (21's question split round *rogant* stays in one
  unit; Apollo opens a unit mid-line). Gallus's speech opens in unit 31–33 and closes at 69 in all three layers. Agreed.
- Small letters after a full stop (3 *neget*, 8 *non*, 52 *certum*) are Greenough's habit; not misprints. Agreed.
- 1–3 `l` "This last" reverses *Extremum hunc*: kept, coherence wins the tie.
- 6–8 n "'tenera… virgulta' frames the verb": it frames *attondent simae*; true as worded. Kept.
- 37–40 `l` "?" after *Amyntas* where `t` has ";": the sense asks a question (as 009 kept at 9.19). Kept.
- 49 `l` "the tender ice may cut sharp soles": the transparent order puts each adjective beside the wrong noun in English; the
  note explains the interlocking order. Kept, as with other split pairs in `l`.
- 55 n "'mixtis… nymphis' — ablative absolute": defensible (Conington's "in company with the nymphs"). Kept.
- 60 n "'haec' … feminine by attraction to 'medicina' (or neuter plural)": both readings hedged. Kept.
- **From-memory claims checked and kept** (all hedged or standard): Theocritus Id. 1.66–69 (where were the Nymphs), 1.67 (Pindus),
  1.71–75 (beasts mourn Daphnis), 1.77 (Hermes first), 1.80–81 (the herdsmen question him), 1.109 (Adonis a shepherd), 10.28
  (the dark violet and hyacinth), 8.50 (snub-nosed goats); Servius on Lycoris = Cytheris, on her following Antony to Gaul ("cannot
  be checked"), on the lines from 46 being Gallus's own ("cannot be checked"); *Amores* as Gallus's title ("by ancient report");
  Euphorion of Chalcis ("is said"); Acontius carving Cydippe's name (Callimachus); Gallus first prefect of Egypt, died 26 BCE;
  *subulci*/*bubulci* variant; Ecl. 1.74, 4.2, 4.58–59, 5.10, 5.45, 6.64, 6.72, 6.86, 7.4, 8.22, 8.43, 9.27–28, 9.30, 9.31, 9.32.
- **Remembered English**, checked again for every row of new-renderings.md and for 4–5, 9–10, 13, 14–15, 16–18, 24–25, 31–33,
  42–43, 46–48, 52–54, 55–57, 62–63, 77: beyond the three reworded above, no distinctive borrowed wording found. None of the three
  reworded units is a row of new-renderings.md, so the table is unchanged.

## Scansion (all 77 lines hand-scanned)

Scanner errors, all entered in `scan-fixes.json` with reasons — **8 added, 7 of them unflagged**:

| key | flagged? | error |
|---|---|---|
| E10.10 | no | *Nāĭdes* three syllables, *-dĕs* short before *indigno*; scanner ran *Nai-* together and made *-des* long (14 syllables) |
| E10.12 | no | hiatus *Aoniae Aganippe*, *Āŏnĭae* four syllables (16 syllables); scanner made *ulla*'s -a, *mo-*, *ne-* long, *-ce-* and *A-* short, and ran *-niae* together |
| E10.13 | COSTLY 2.0 | hiatus *lauri, etiam* at the pause; scanner elided *lauri* and made the second *etiam*'s *e*, *ti* long |
| E10.17 | no | *pŏēta* three syllables (as E7.25, E9.32), *pĕcŏris* short-short, *dīvīne*; scanner made a diphthong and lengthened *pe*, *co* |
| E10.29 | no | *crūdēlis* long-long, *-lĭs* and *Ă-* short; scanner had the reverse (right count, wrong quantities) |
| E10.47 | no | *āh* long (as E1.15), *dūra*; scanner made *ah*, *du* short, *-ra*, *ni* long |
| E10.48 | no | *sōlă* (nominative), *vĭdēs*, *āh*, *tē nē*; scanner made *-la*, *vi* long, *te*, *ne* short |
| E10.72 | no | *Pīĕrĭdes* four syllables (as E3.85, E6.13, E9.33); scanner ran *Pie-* together |

Confirmed correct by hand (no entry): every other line, including the flagged **E10.33** (*Arcades. O mihi*: no elision or hiatus
in question, since *Arcades* ends in a consonant; *Ō* long, *mĭhĭ* short; COSTLY 2.0 fit is right), and the watch-list points:
*hamadryades* five syllables, *ma* long before *dr*, *neque* elided despite the h (62); *spēlaea* long ae (52); *subicit*, *sub*
long by position (74); *poētam* three syllables (70, scanner right here); *Sīthŏnĭās* (66, forced by 17 syllables); *Cydōnia*
(59); *Parthĕnĭōs* four syllables (57); *iūnĭpĕrī* (76); *Hespĕrus* with short *vĕnit* before it (77); *Lycōri* (42); *Arethūsa*
(1); *Sĭcānōs* (4); *Aethĭŏpum* with Ae- one syllable (68); *Amor* lengthened at the third-foot pause (69); *mihī* long at 37 and
41 (*sive mihi Phillis*, *serta mihi Phyllis*); *agrestis* with *a* long before *gr* (24); *vēnit* perfect at 19, 20, 21, 24, 26;
*lābēre* future (4); *altā* ablative (67). No Greek *eu*; consonantal i after a prefix only in *subicit*. Where the scanner's ‖ sits
at a different caesura from the sense pause (e.g. 1, 29 before the fix) the quantities are right and no entry was made.

## For QUESTIONS.md

- **Ecl. 10.37 *Phillis*** (rule 5b, no emend list yet): published with `t` as printed, `l`/`i` reading Phyllis, note opening with
  the print's reading. Same syllables, so no scan or audio consequence.
- **Ecl. 10.61 *ut*** (many editions *aut*): kept as printed, a genuine reading not a misprint; the note gives both.
- `draft.py` is stale against the reviewed `units.json`. Do not re-run `make_units.py` for this part.
- Scanner watch list, added: *Nāĭdes* run together (as *Naias*, E6.21); Greek hiatus with a four-syllable *Āŏnĭae* (E10.12);
  hiatus at the pause after a long i (*lauri*, E10.13); *poēta* again (E10.17); the interjection *ah* read short (E10.47, E10.48);
  *crūdēlis*. 7 of Ecl. X's 8 scanner errors were unflagged, and E10.33, flagged, was right.
