# virgil-005 (Ecl. V) — adversarial review, 2026-12-05

Two full passes over all 40 units (grammar, quantity and attribution claims in `n`; `t`→`l` word by word; `l`↔`i`;
speaker headings; remembered English; speech marks; scansion of all 90 lines by hand against the scanner). Edits made by
script (`virgil_lib.jdump`), applied to `units.json` and, with the same substitutions, to `draft.py`; `make_units.py`
re-run regenerates a byte-identical `units.json` (checked with `cmp`). No `t`, `ln`, `p` or `v` touched (asserted field
by field against a copy taken before editing); every `l` has as many line breaks as its `t`; no `sc` key;
`title`/`titleEn`/`part`/`about` unchanged. Speaker headings correct on all 14 turns (make_units reports none missing).
The build was **not** run: `gloss.json` was being written in parallel by another agent. Instead the build's scansion
step was reproduced exactly (scanner on the units, then `scan-fixes.json` applied line by line, then the validator's
six-foot check over every line): all six new fixes apply, scanner report after fixes: none, every line passes. No build
output was written; `git status` shows only `drafts/virgil-005/` and `scan-fixes.json`.

## Changes to units.json — pass 1

| ln | field | before → after | severity |
|---|---|---|---|
| 38–39 | n | "The final a of 'viola', short by nature, is long here before the 'pr' of 'pro'" — false: *viola* is ablative after *pro*, so -ā is long by nature (and *pr* across a word boundary does not make position) → "'viola' is ablative after 'pro', so its final a is long by nature." The spondaic-fifth-foot claim is right and kept (fix E5.38) | major |
| 79–80 | l | "will bind you also by vows" made *tu* the object; it is the subject (*damnabis tu quoque*, "you too will bind [them]"), as the note says → "will bind, you also, by vows." | major |
| 1–3 | n | "'quoniam' … stands third in its clause, after 'boni'" → "comes second in its clause" (*boni quoniam convenimus ambo*) | minor |
| 4–6 | l | "You are older" → "You older" (*Tu maior*, no verb; the house keeps such ellipses in `l`, cf. 3.1 "whose the flock?") | minor |
| 4–6 | l | "zephyrs stirring them" → "with zephyrs stirring" ("them" added) | minor |
| 6–7 | n | "The line is framed by the adjective 'silvestris' and the ablative 'racemis'" (two words that do not belong together) → line 7 is a golden line, *silvestris raris sparsit labrusca racemis* (two adjectives, verb, their two nouns in the same order) | minor |
| 8 | l | "On mountains in our" (two prepositions for one *in*) → "In our mountains" | minor |
| 9 | n | added: "'si idem' is read 's' idem' (elision), the masculine 'īdem' having a long i". The brief's "hiatus at 5.9" does not hold: *Quīd s(i) ī|dēm*; hiatus with shortening (*sĭ ĭdem*) would need neuter *ĭdem* and does not scan with masculine *īdem*. The scanner reads it correctly | minor |
| 13–15 | l | "setting them to the pipe" ("them", "to the pipe" added) → "setting to music" (as the note) | minor |
| 20–23 | l | "you, hazels, are witnesses" → "you, hazels, witnesses" (*testes*, no verb; the note supplies *estis*) | minor |
| 20–23 | n | "'Daphnim', the Greek accusative in '-im' (line 52 has '-in')" → "an accusative in the Latin form '-im' (line 52 has the Greek '-in')" (Greek Δάφνιν; -im is the Latin i-stem ending) | minor |
| 24–26 | l | "to the cool, Daphnis, oxen, to the rivers" (one *ad*, two "to") → "cool, Daphnis, oxen, to the rivers" | minor |
| 27–28 | n | "'tuum… interitum' … frames line 27 with line 28" (it does not frame anything; the noun is held over) → "the noun held over to the start of line 28" | minor |
| 36–37 | n | "'Grandia… hordea' … framing the line" (the line ends *sulcis*) → "the adjective at the head of the line" | minor |
| 48 | n | "ancient readers disagreed about whom Menalcas means" (not confirmable) → "who is meant is uncertain" | minor |
| 49 | n | "It is kept here as part of his text" → "It is kept here, without brackets, as part of his text" (QUESTIONS.md: Eclogue spurious lines are archived unbracketed; the note now says so) | minor |
| 50–52 | n | "'Daphnimque… Daphnin' — two Greek accusative endings" → "two accusative endings, the Latin '-im' and the Greek '-in'" | minor |
| 54–55 | n | "'ista… carmina' … framing line 55" (*ista* ends line 54) → "split across the line-end" | minor |
| 81 | l | "what for such will I give back a song gifts" (*pro* moved) → "what such will I give back for a song, gifts" | minor |
| 82–84 | l | "of the coming whistling south wind" read *sibilus* (noun, the subject) as an adjective → "the whistle of the coming south wind" | minor |
| 82–84 | n | "'percussa… litora' … framing 'fluctu'" (it frames *iuvant fluctu tam*) → "with 'iuvant fluctu tam' set between" | minor |
| 10–12 | i | "if you have any song of love for Phyllis, or of Alcon's praises, or of Codrus's quarrels. Begin; Tityrus will keep an eye on the kids while they graze" → "if you know any songs of the fire Phyllis kindles, or in praise of Alcon, or of Codrus and his quarrels. Begin; Tityrus will see to the kids as they graze" (echo of a familiar version's run of the three themes) | style |
| 16–18 | i | "As far as … as far as … so far, in my judgement, does Amyntas fall short of you" → "The bending willow falls short of the pale-leaved olive, the lowly wild nard of the crimson rose-beds — and by that same distance, to my mind, Amyntas falls short of you" (structure echo) | style |
| 27–28 | i | "the wild mountains and the woods tell how even the lions of Africa groaned over your death" → "even the lions of Africa mourned aloud at your death: the untamed mountains and the forests speak of it" (near-verbatim echo) | style |
| 29–31 | i | "who taught men to yoke Armenian tigers to a chariot" → "who began the yoking of Armenian tigers to a chariot" (verbatim echo) | style |
| 32–34 | i | "As the vine is the glory of the trees, and grapes of the vines … so you were the whole glory of your people" → "The vine sets off the trees it climbs, and grapes the vine; bulls are the pride of the herds … and you were all the pride your people had" (near-verbatim echo) | style |
| 34–35 | i | "Since the fates carried you off, Pales herself has left the fields, and Apollo himself" → "Once the fates had taken you, Pales herself abandoned the fields, and so did Apollo himself" (echo) | style |
| 40–42 | i | "these are the honours Daphnis asks to be paid him" → "this is what Daphnis orders done for him" (echo) | style |
| 50–52 | i | "as best I can" → "in whatever fashion I can manage" (familiar wording) | style |
| 58–59 | i | "all the countryside … the Dryad maidens" → "the rest of the countryside … the young Dryads" (echo; also closer to *cetera rura*) | style |
| 60–61 | i | "no net plots any deceit against the deer: Daphnis is kind, and he loves peace" → "no net is laid to trick the deer: Daphnis is good, and peace is what he loves" (near-verbatim echo) | style |
| 65–66 | i | "See, here are four altars: look, two for you, Daphnis, and two high altars for Phoebus" → "Look — four altars: two of them for you, Daphnis, and for Phoebus two altars of the taller kind" (verbatim echo) | style |
| 67–71 | i | "two bowls of rich olive oil; and above all, cheering the feast with plenty of wine — by the hearth if it is winter, in the shade if it is harvest-time — I will pour … the wine of Ariusia, a new nectar" → "two mixing-bowls of thick oil; and, first of all, making the feast merry with wine in plenty — before the fire if the weather is cold, out of the sun if it is harvest — I will pour from my cups the vintage of Ariusia, a nectar never tasted before" (close echo throughout) | style |
| 74–75 | i | "These rites will always be yours, both when we pay the Nymphs our yearly vows" → "This worship will be yours for ever — when we render the Nymphs the vows we owe each year, and when we lead the victims round the fields to cleanse them" (near-verbatim echo) | style |
| 79–80 | i | "you too will hold them to their vows" → "and you, like those gods, will grant their prayers and hold them to what they promised" (verbatim echo; also spells out *damnabis votis* as the note does) | style |
| 81 | i | "What gifts can I give you, what gifts, in return for such a song?" → "What can I give you for a song like that — what present could ever repay it?" (verbatim echo) | style |
| 1–3 | n | trimmed 155 → 135 words ("— Mopsus his death, Menalcas his becoming a god" cut; *boni* sentence tightened) | style |
| 10–12 | n | trimmed 146 → 139 (Tityrus sentence shortened) | style |
| 13–15 | n | trimmed 170 → 133 (carving-on-trees aside, *experior* deponent label, *Amyntas* word-order remark cut) | style |
| 20–23 | n | trimmed 164 → 134 (*flebant*, *sui nati* glosses cut; Theocritus sentence tightened) | style |
| 43–44 | n | trimmed 146 → 139 without loss | style |
| 67–71 | n | trimmed 178 → 137 (repeated glosses cut; the small-letter remark moved to the end) | style |
| 88–90 | n | trimmed 163 → 137 (*sume*, "token of friendship in song" cut; *paribus nodis… aere* merged) | style |

## Changes to units.json — pass 2

Pass 2 re-read every unit after the edits: every `l` against its `t` word by word, every `l`↔`i` pair, the new `i`
wordings for fresh echo, every metre and attribution claim, speech marks and headings. Nothing further found; no edits.

**Totals (findings): major 2, minor 19, style 22.**

## scan-fixes.json (6 lines added: E5.29, E5.38, E5.43, E5.44, E5.56, E5.69)

All 90 lines scanned by hand against the scanner. The packet flagged 38 and 43; **three of the five wrong scansions
were not flagged** (29, 44, 69 at cost 0.0; 56 at 0.0).

| line | scanner | hand | verdict |
|---|---|---|---|
| 29 | …rū sŭ-bĭ \| ŭn-gĕ-rĕ… (*subiungere* five syllables) | Dāph-nĭs ĕt \| Ār-mĕ-nĭ \| ās cūr \| rū sūb \| iūn-gĕ-rĕ \| tī-gres | **wrong, fixed**: consonantal i after a prefix |
| 38 | prō mōl \| lī vĭ-ŏ \| lā prō \| pūr-pŭ-rĕ \| ō nār \| cīs-so (COSTLY 2.0) | the same | **confirmed**, entered for the record (spondaic fifth foot; *violā* ablative) |
| 43 | DAPH–NIS– \| E–GO IN– \| SIL–VIS– \| HINC– VSQUE AD– \| SI–DE– \| RA– NOTVS (COSTLY 2.0; V read as consonant) | Dāph-nĭs ĕ \| g(o) īn sīl \| vīs hīnc \| ūs-qu(e) ād \| sī-dĕ-ră \| nō-tus | **wrong, fixed**; the drafter's elisions EGO IN, VSQUE AD confirmed |
| 44 | FOR–MON– \| SI– PE– \| CO–RIS– \| CVSTOS– FOR– \| MON–SI⏑OR⏑ \| IP–SE (cost 0.0; CVSTOS one syllable) | fōr-mōn \| sī pĕ-cŏ \| rĭs cūs \| tōs fōr \| mōn-sĭ-ŏr \| īp-se | **wrong, fixed** |
| 56 | Cān-dĭ-dŭs \| īn-sŭ-ē \| tūm mī… (*insuetum* four syllables) | Cān-dĭ-dŭs \| īn-suē \| tūm mī \| rā-tur \| lī-mĕn Ŏ \| lym-pi | **fixed** (judgement call, see below): consonantal u in *suesco*, as E1.56 *suādēbit* |
| 69 | ēt mūl \| t(o) īn prĭ-mĭs \| hī-lā \| rāns cōn… (cost 0.0) | ēt mūl \| t(o) īn prī \| mīs hĭ-lă \| rāns cōn \| vī-vĭ-ă \| Bāc-cho | **wrong, fixed**: *prīmis* long, *hĭlărans* short |

- Drafter's metre claims checked: 5.38 spondaic fifth foot — **right**; 5.38 *viola* "short by nature, lengthened
  before *pr*" — **wrong** (ablative -ā; corrected in `n`); 5.43 EGO IN and VSQUE AD elided — **right**; 5.34 *tulērunt*
  with long e (*fā-tă tŭ \| lē-runt*) — **right**, and 4.61 *tulĕrunt* short — right; elisions noted at 6 (*siv' antro*),
  13, 14, 27 (*eti' ingemuisse*), 32 (*decor' est*), 37, 40 (*Spargit' humum*), 48, 58, 69 — all right.
- 5.9 *si idem*: elision, not hiatus (masculine *īdem*); scanner right; noted in `n`.
- Checked and left to the scanner (correct): every other line, among them 4 (*tibi m(e) est*, *pārēre*), 15 (*dein-de*
  synizesis, *iubet(o) ut*), 23 (*atqu(e) astra*), 25 (*nequ(e) amnem*), 35 (*āgros* by position), 45 (cost 1.7), 52,
  59 (*Pāna*), 64 (*de-us* two syllables), 65 (*O* not elided), 68 (*crātēras*, *duō* before *st*), 71 (*Ariūsia*),
  72 (*Dāmoetas*), 79 (*tibī* in arsis), 87 (*cūium*), 89. No initial *Ae-* word, no Greek *eu*, no *hērōs* form.

## Refused / not changed

- **Attributions checked from memory and kept**: Servius on 5.29 (Caesar first brought the rites of Liber to Rome —
  "hoc aperte ad Caesarem pertinet"); Servius among those reading Daphnis as Caesar (5.56; deified 42 BCE); Alcon the
  Cretan archer (5.11; already hedged "who is meant is uncertain"); Menalcas = Virgil at 5.85–87 ("ancient readers
  took him"); **5.78 = Aen. 1.609** word for word, and its `l`/`i` match the published aeneid-007 rendering exactly;
  Theocritus *Id.* 1 (Thyrsis's song of Daphnis; the song compared to water from a rock, 1.7–8) and *Id.* 7 (Lycidas's
  staff); Ecl. 4.52 *aspice … ut laetentur* (subjunctive); Aen. 6.46 *deus, ecce deus*; the Parilia on 21 April;
  Apollo and Admetus; Ariusian wine of Chios; Codrus in Ecl. VII, Alphesiboeus in VIII, Amyntas/Damoetas/Aegon/Phyllis
  in II–III.
- 56–57 `l` "under his feet": "his" is an addition, but "under feet" is not English; coherence wins. Kept.
- 85 `l` "hemlock pipe" for *cicuta*: the word means the pipe here; kept.
- 76–78 `i` "So long as … your praise will abide": 78 is the house rendering of Aen. 1.609 (kept on purpose so the
  repetition shows); 76–77 follow the same "So long as" frame. Kept.
- Other `i` checked for echo and kept: 1–3, 4–6, 6–7, 8, 9, 13–15, 19, 20–23, 24–26, 36–37, 38–39, 43–44, 45–47, 48,
  49, 53, 54–55, 56–57, 62–64, 65, 72–73, 82–84, 85–87, 88–90. `new-renderings.md` rows (5.43–44, 49, 56–57, 62–64,
  78, 86–87, 89) checked and kept.
- **Misprints (rule 5b)**: none. *VSQUE* (U after Q in the capitals) is a printing inconsistency, not a misprint — the
  reading is not in doubt; the note mentions it. The small letters after a full stop at 19, 58, 62, 67 are Greenough's
  habit (QUESTIONS.md, virgil-003) and stay. Line 53's "?" (added by the run) is in `t`.
- Speech marks: correct as drafted — printed “ ” at 64 and 86–87 kept in `t`/`l`/`i` (3 pairs in each layer, balanced);
  the two songs carry no marks, each being a whole turn under its speaker heading.
- 5.49: Greenough's spurious line, printed unbracketed per QUESTIONS.md; the note now says "without brackets".
- Advisory: none, agreed.
- Note lengths: none now over 140 (largest 139 at 10–12 and 43–44).

## Unresolved — for the orchestrator / owner

- **E5.56 *insuetum***: both three syllables (*īn-suē-tum*, consonantal u, as A&G treat *suesco*/*suadeo*/*suavis* and
  as E1.56 *suādēbit*) and four (*īn-sŭ-ē-tum*) fit the metre; the fix takes the former. Change it if the owner prefers.
- **Glossary**: `virgil-glossary.json` `daphnim` says "Greek form in -im", and the parallel `gloss.json` `daphnimque`
  says the same; the Greek accusative is -in (Δάφνιν), -im the Latin i-stem form. The notes now say so; the glosser may
  want to broaden/correct (not touched here).
- Scanner heads-up: it reads capital V as a consonant (Ecl. 5.43–44 inscription), misses consonantal i in *subiungo*,
  and gets *prīmus*/*hĭlaris* wrong — all but 43 unflagged.
