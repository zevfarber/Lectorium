# virgil-006 (Ecl. VI) — adversarial review, 2026-12-06

Two full passes over all 40 units (grammar, quantity, scansion and attribution claims in `n`; `t`→`l` word by word;
`l`↔`i`; remembered English; speech marks; the advisory), and every one of the 86 lines scanned by hand against the
scanner. Edits made by script (`virgil_lib.jdump`), applied to `units.json` and, with the same substitutions, to
`draft.py`; `make_units.py` re-run regenerates a byte-identical `units.json` (checked with `cmp`). No `t`, `ln`, `p` or
`v` touched (asserted field by field against a copy taken before editing); every `l` has as many line breaks as its
`t`; no `sc` key; `title`/`titleEn`/`part`/`about` unchanged. No speaker headings: Greenough prints none for Ecl. VI
(make_units reports none missing). The build was **not** run (`gloss.json` was being written in parallel). Instead the
build's scansion step was reproduced exactly in a scratch script (scanner on the units, then `scan-fixes.json` applied
line by line with the build's word check, then the validator's six-foot check over every line): all 14 new fixes apply,
every line passes. No build output was written; `git status` shows only `drafts/virgil-006/` and `scan-fixes.json`.

## Changes to units.json — pass 1

| ln | field | before → after | severity |
|---|---|---|---|
| 39–40 | i | "how the woods first begin to rise, and a few scattered animals roam over mountains that have never known them" read *cum primum* ("when first") as another "how" → "when the woods are first beginning to rise, and a few scattered animals roam over mountains that have never yet known a living thing" (also an echo of "mountains that know them not") | major |
| 62–63 | l | "then the daughters of Phaethon" — *Phaethontiades* are his sisters (as `i` and `n` say) → "then the sisters of Phaethon" | major |
| 39–40 | n | "'incipiant… errent' — subjunctives, still part of the indirect question ('how…')" → "subjunctives in 'cum' clauses inside the reported song: 'when the woods first begin…, and when…'" | minor |
| 39–40 | n | "'rara… animalia' … framing the line's end with 'montis'" (garbled) → "enclosing 'per ignaros errent'" | minor |
| 6–8 | n | "Varus is usually identified as Publius Alfenus Varus, a commander … ancient commentators say he helped Virgil, but the details are uncertain" → "Varus is probably Publius Alfenus Varus, who, ancient commentators say, held a command in northern Italy at the time of the land confiscations and helped Virgil; neither the identification nor the details are certain" (the command itself rests on the commentators too) | minor |
| 9–11 | n | Ecl. 4.2 quoted as "('humiles myricae')" → "('humilesque myricae')" as printed | minor |
| 11–12 | l | "than which for itself of Varus" (*quam sibi quae*, order changed for no gain) → "than for itself which of Varus" | minor |
| 13 | n | "a Greek form, nominative plural used as a vocative" → "a Greek form, here vocative plural, of four syllables, Pī-ĕ-rĭ-dēs" (it is the vocative; the syllable count supports fix E6.13) | minor |
| 13–15 | n | "Chromis and Mnasyllos are names from Greek pastoral" (a Chromis is in Theocritus 1.24; no Mnasyllos is known to me there) → "Greek names (a herdsman Chromis appears in Theocritus)" | minor |
| 13–15 | n | "'hesterno' … and 'Iaccho' … the two frame the line" (*inflatum* stands first) → "the two enclosing 'venas, ut semper'"; "Iacchus (three syllables, I-ac-chus)" added (fix E6.15) | minor |
| 16–17 | n | "'capiti' … may be a dative with the compound verb, or an old ablative" (no ablative *capitī* to offer) → "a dative with the compound verb 'delapsa'" | minor |
| 27–28 | l | "then the stiff to toss their tops oaks" ("their" added) → "then the stiff to toss tops oaks" | minor |
| 33–34 | n | "The construction is disputed. Most read 'his… primis' as an ablative…" ("most" not checkable) → "The construction is disputed; the English takes 'his… primis' as an ablative…" | minor |
| 33–34 | l | "how from these first beginnings / all" (read *his… primis exordia* together, against the note) → "how from these the beginnings first / all" | minor |
| 33–34 | i | "how from these first elements all things took their beginning, and the young globe of the world itself grew firm" (not the note's construction) → "how from these first elements all the beginnings of things, and the young globe of the world itself, grew firm" | minor |
| 41–42 | n | "'Promethei' — Greek genitive" (the Greek is Προμηθέως; -ei is the Latin second-declension genitive) → "genitive of 'Prometheus' (the Latin second-declension form), its '-ei' sounded as one syllable" | minor |
| 43–44 | n | added: "Neither 'Hyla' is elided: the first keeps its long final a, the second is shortened before 'omne' (hiatus), often heard as the echo." (fix E6.44) | minor |
| 53–55 | n | added after 'molli… hyacintho': "whose last syllable is lengthened in the strong place of the fifth foot, before the Greek word" (*fultūs hyacintho*; otherwise the reader cannot scan the line) | minor |
| 62–63 | n | "'Phaethontiades' — a Greek form made from Phaethon's name: his sisters." → "…'the Phaethon-sisters'; the a and e of 'Phaethon' are sounded apart (Pha-e-thon)" (fix E6.62) | minor |
| 64–66 | n | Gallus "the founder of Latin love elegy" (Catullus wrote elegy before him) → "counted the first of the Latin love elegists" | minor |
| 67–71 | l | "look, take them, the Muses" ("them" added) → "look, take, the Muses" | minor |
| 74–78 | n | "Homer's sea-monster, ringed with dogs" (Homer gives her six heads and a puppy's voice; the dogs at her waist are later) → "the sea-monster of the Odyssey, who snatched six of Odysseus's men, girt with dogs as later poets picture her" | minor |
| 74–78 | n | "Dulichium, an island of Odysseus's kingdom" (in the Iliad it is Meges's) → "an island near Ithaca: the ships are Odysseus's" | minor |
| 74–78 | n | "'Terei' — Greek genitive of 'Tereus'" → "genitive of 'Tereus', its '-ei' one syllable" (fix E6.78) | minor |
| 79–81 | n | "Virgil names Philomela here; in most versions it is Procne who kills the child." → "Virgil gives the feast to Philomela; in most versions it is Procne, the wife, who kills the child, and Latin poets sometimes exchange the sisters' parts." | minor |
| 82–84 | l | "bade to learn by heart its laurels" ("its" added) → "the laurels" | minor |
| 1–2 | n | "'our Thalia'" → "'our Thalia' (three syllables, Tha-li-a)" (fix E6.2) | style |
| 9 | n | added: "'iniussa' has three syllables, in-ius-sa: the i after 'in' is a consonant." (fix E6.9) | style |
| 18–19 | n | "'iniciunt' — 'throw on', from 'in' and 'iacio'." + ": the single i stands for 'ji' (in-ji-ci-unt), so 'in-' is long" (fix E6.19) | style |
| 20–22 | n | "'Naiadum' — genitive plural." + ", four syllables, Na-i-a-dum" (fix E6.21) | style |
| 45–46 | n | "'Pasiphaen' — Greek accusative" + ", four syllables, Pa-si-pha-en" (fix E6.46) | style |
| 64–66 | n | "'Aonas' is a Greek accusative plural" + " of three syllables, A-o-nas" (fix E6.65) | style |
| 72–73 | n | "'Grynei' — genitive" + ", three long syllables," (fix E6.72) | style |
| 13–15 | i | "his veins swollen, as they always were, with yesterday's wine" → "the wine of the day before still puffing out his veins, as it always did" (near-verbatim echo) | style |
| 16–17 | i | "and his heavy tankard hung by its well-worn handle" → "and the heavy tankard dangled from its handle, rubbed thin with use" (echo) | style |
| 18–19 | i | "and tie him up with bonds made from his own garlands" → "and use the garlands themselves to bind him" (echo of "fetters made from his own garlands") | style |
| 20–22 | i | "she paints his forehead and temples with blood-red mulberries" → "she stains his forehead and temples with mulberries the colour of blood" (near-verbatim echo) | style |
| 24–26 | i | "Hear the songs you want: the songs will be for you; for her there will be another kind of payment." → "Learn the songs you are after: you shall have the songs; she shall be paid in other coin." (echo of "the songs for you, for her another kind of reward"; 6.24's house phrase kept) | style |
| 27–28 | i | "you could have watched Fauns and wild beasts sporting in time to the music, and stiff oaks swaying their crowns" → "you could have watched the Fauns and the wild creatures at play to the beat, and the unbending oaks rocking their heads to and fro" (echo) | style |
| 35–36 | i | "and little by little to take on the shapes of things" → "and by slow degrees to put on the shapes of things" (echo) | style |
| 41–42 | i | "From there he tells of the stones Pyrrha threw, of Saturn's reign, of the birds of the Caucasus and the theft of Prometheus" → "Next he goes on to the stones thrown by Pyrrha, the reign of Saturn, the Caucasus and its birds, and what Prometheus stole" (near-verbatim echo) | style |
| 43–44 | i | "and to these he adds the spring where" → "and he joins to these the spring where" (echo of the opening; 6.44's house wording kept) | style |
| 48 | i | "The daughters of Proetus filled the fields with their false lowing," → "Proetus's daughters made the fields ring with a lowing that was not a cow's," (near-verbatim echo) | style |
| 49–51 | i | "though she had feared the plough for her neck and often felt her smooth forehead for horns" → "though each had dreaded the plough on her neck and many a time searched her smooth forehead for horns" (echo) | style |
| 53–55 | i | "he, his snowy flank pillowed on soft hyacinth, lies chewing the cud of pale grass under a dark holm-oak, or follows some heifer in a great herd" → "he lies with his snow-white side propped on soft hyacinth, chewing pale grasses over again in the shade of a dark holm-oak, or goes after some cow or other in a great herd" (close echo) | style |
| 61 | i | "Then he sings of the girl who wondered at the apples of the Hesperides" → "…who could not take her eyes from the apples of the Hesperides" (near-verbatim echo) | style |
| 62–63 | i | "then he wraps the sisters of Phaethon in the bitter moss of bark, and raises them up from the ground as tall alders" → "then he closes Phaethon's sisters in bark furred with bitter moss and makes them shoot up from the earth as lofty alders" (close echo) | style |
| 67–71 | i | "“The Muses give you these reeds — here, take them — which they gave long ago to the old man of Ascra, the reeds with which he used to sing…" → "“The Muses make you a present of these reeds — here, they are yours — the same that the old man of Ascra had from them once, whose music used to draw…" (close echo) | style |
| 74–78 | i | "and, down in the deep whirlpool — ah! — tore the terrified sailors with her sea-dogs" → "and — ah! — in the depths of the whirlpool set her hounds of the sea to tear the frightened sailors apart" (near-verbatim echo) | style |
| 79–81 | i | "and on what wings, poor creature, she had first fluttered over her own home?" → "and on what wings the unhappy one had hovered, before that, over her own roof?" (echo) | style |

## Changes — pass 2

Pass 2 re-read every unit after the edits: every `l` against its `t` word by word, every `l`↔`i` pair (39–40 now reads
on from 37–38's "how…;" as a "when" clause; 33–34 `l`/`i`/`n` now agree), every new `i` for fresh echo, every metre and
attribution claim, speech marks, and the note lengths.

| ln | field | before → after | severity |
|---|---|---|---|
| 74–78 | n | 142 words after pass 1 → 138 ("Here, as other…" → "As other…"; "from their ship" cut) | style |
| — | new-renderings.md | 6.31–34 row: `l`/`i` brought into line with 33–34 and a review note added; 6.82–84 row: `l` "its laurels" → "the laurels", noted | style |

**Totals (findings): major 2, minor 24, style 26.** All notes now ≤ 140 words (largest 138 at 74–78).

## scan-fixes.json (14 lines added: E6.2, E6.9, E6.13, E6.15, E6.19, E6.21, E6.30, E6.43, E6.44, E6.46, E6.62, E6.65, E6.72, E6.78)

All 86 lines scanned by hand against the scanner. The packet flagged 13 and 15 (both wrong); **eleven further lines
were wrong without a flag** (2, 9, 21, 30, 43, 44, 46, 62, 65, 72, 78) and one (19) had the right quantities with the
wrong syllable division, entered as the Aeneid file does for *inicit*/*subiciunt*.

| line | scanner | hand | verdict |
|---|---|---|---|
| 2 | …sil–4vas– ha–5bi–ta⏑re⏑ 6Tha–lia× | …īt sīl \| vās hă-bĭ \| tā-rĕ Thă \| lī-a | **wrong, fixed**: *hăbĭtāre*; *Thălīa* three syllables |
| 9 | 1Non– i⏑ni⏑2us–sa⏑… | Nōn īn \| iūs-să că \| nō sī \| … | **wrong, fixed**: consonantal i in *iniussa* (in + iubeo), as Aen. 6.375 |
| 13 | 2Pie–ri–3des–… (COSTLY 2.5) | Pēr-gĭ-tĕ \| Pī-ĕ-rĭ \| dēs Chrŏ-mĭs \| ēt Mnā \| syl-lŏs ĭn \| an-tro | **wrong, fixed**: *Pierides* four syllables (as E3.85); *Mnā-* long |
| 15 | …5sem–per– 6Iac–cho× (COSTLY 2.0) | īn-flā(tum) \| hēs-tēr \| nō vē \| nās ūt \| sēm-pĕr Ĭ \| āc-cho | **wrong, fixed**: *Ĭacchō* three syllables (cf. 7.61 *vitis Iaccho*) |
| 19 | 2i–ni⏑ci⏑3unt–… | lū-sĕ-răt \| in-ĭ-cĭ \| unt ip \| … | **syllabification fixed**, quantities unchanged (in + iacio, as Aen. 9.553) |
| 21 | 2Na–ia–3dum–… (14 syll.) | Ae-glē \| Nā-ĭ-ă \| dum pul \| cher-rĭ-mă \| iam-quĕ vĭ \| den-ti | **wrong, fixed**: *Nāĭădum* four syllables (as *Nāĭs*, E2.46) |
| 30 | 2tum– Rho–3do–pe⏑‖ mi⏑4ra–… | nēc tān \| tūm Rhŏ-dŏ \| pē mī \| rā-tŭr ĕt \| Īs-mă-rŭs \| Or-phea | **wrong, fixed**: *Rhŏdŏpē*, *mīrātur*; *Orphea* synizesis confirmed |
| 43 | 1his– a⏑di⏑2un–git⏑… | hīs ād \| iūn-gĭt Hy̆ \| lān nau \| tae quō \| fon-tĕ rĕ \| lic-tum | **wrong, fixed**: consonantal i in *adiungit* |
| 44 | …3li–tus– 4Hy–la Hy–la 5om–… | clā-mās \| sēnt ūt \| lī-tŭs Hy̆ \| lā Hy̆-lă \| ōm-nĕ sŏ \| nā-ret | **wrong, fixed**: double hiatus (long *Hylā*, then *Hylă* shortened before *omne*) |
| 46 | 1Pa–si–2phaen–… | Pā-sĭ-phă \| ēn nĭ-vĕ \| ī sō \| lā-tŭr ă \| mō-rĕ iŭ \| ven-ci | **wrong, fixed**: *Pāsĭphăēn* four syllables, as Aen. 6.25 and 6.447 |
| 62 | 1tum– Phae–2thon–… | tūm Phă-ĕ \| thōn-tĭ-ă \| dēs mūs \| cō cīr \| cūm-dăt ă \| mā-ro | **wrong, fixed**: *Phăĕthōn* three syllables, as Aen. 5.105 and 10.189 |
| 65 | 1Ao–nas– 2in–… | Ā-ŏ-năs \| īn mōn \| tīs ūt \| dū-xĕ-rĭt \| ū-nă sŏ \| rō-rum | **wrong, fixed**: *Āŏnas* three syllables, short Greek -ăs |
| 72 | 1his– ti–2bi– Gry⏑ne⏑3i–… | hīs tĭ-bĭ \| Grȳ-nē \| ī nĕ-mŏ \| rīs dī \| cā-tŭr ŏ \| rī-go | **wrong, fixed**: *Grȳnēī* (cf. Aen. 4.345 *Grȳnēus*), *tĭbĭ* |
| 78 | …3tos–‖ Te⏑re⏑4i– nar–… | aut ūt \| mū-tā \| tōs Tē \| rei nār \| rā-vĕ-rĭt \| ar-tus | **wrong, fixed**: *Tē-* long (Τηρεύς), *-ei* one syllable |

- Drafter's metre claims checked: synizesis in *Orphea* (30) and *Promethei* (42) — **right**; elisions noted at 1
  (*dignata 'st*), 11 (*ulla 'st*), 34, 35, 45, 47, 49, 51, 52, 55, 59, 76, 83 — all right.
- Checked and left to the scanner (correct): every other line, among them 1 (*Sy̆rācŏsĭō*), 6 (*tib(i) erunt*), 8
  (*ā-grestem*, a before *gr*), 14 (*Sīlēnum*, *vīdēre*), 16 (*capitī*), 20 (*Aeglē*), 26 (*huic* one syllable), 35
  (*Nērĕă* three syllables), 36 (*coe-*), 42 (*Cau-cā-*… *Prŏmē-thei*), 51 (*lēvī*), 53 (*fultūs* lengthened in arsis
  before *hyacintho*; now in the note), 56 (*Dictaeae* three syllables), 57 (*quā*), 59 (*herbā*), 60 (*Gortȳnia*), 70
  (*Ascraeo*), 75 (*inguina* three syllables), 79 (*Phĭlŏmēla*), 83 (*Eurōtas*, Greek eu one syllable). The packet's
  watch list: no initial *Ae-* word except *Aegle* (right), *iamque* (21, 37) and *iacentem*/*iacebant* read with
  consonantal i (right).

## Refused / not changed

- **Varus (6–8)**: kept as Alfenus Varus, now explicitly hedged; the alternative identification with Quintilius Varus
  is not added (I cannot confirm which commentator proposes it for this poem).
- **Gallus and Euphorion (72–73)**: kept. Servius (on 6.72 and 10.50) says Gallus translated Euphorion; the note
  credits "ancient commentators" and says nothing of the poem survives, which is true.
- **Procne/Philomela (79–81)**: kept the drafter's point, refined (see table).
- **33–34**: kept as disputed, the claim "most read" removed; the second reading is not spelled out (I could not state
  it with confidence).
- **37–38** *altius* with *submotis* (note) rather than with *cadant*: kept; both give the same English.
- `l` additions kept for coherence: 53 "his side", 74–75 "girt about at the groin" (order of *inguina* moved), 31
  "through the great void" (*magnum per inane*), 18 "Having set upon him".
- 24–26 "the old satyr's joke": Silenus is commonly reckoned with the satyrs; kept.
- 47 and 52: house rendering of Ecl. 2.69 and the drafter's refrain "Ah, ill-starred girl" kept.
- Other `i` checked for echo and kept: 1–2, 3–5, 6–8, 9, 9–11, 11–12, 13, 23, 29–30, 31–33, 37–38, 45–46, 55–57,
  58–60, 64–66, 72–73, 82–84, 85–86. `new-renderings.md` rows 6.3–4, 4–5, 8, 9, 24, 44, 47, 85–86 checked and kept.
- **Misprints (rule 5b)**: none. Small letters after a full stop at 45, 47, 52 are Greenough's habit.
- **Speech marks**: correct as drafted. Printed “ ” at 4–5, 23, 24–26, 44, 55–60, 69–73 stay in `t`/`l`; `i` opens “ on
  each speech's first unit and closes ” on its last (6 pairs in each layer, balanced); Silenus's reported song (31–81)
  carries no marks, as the note at 31–33 explains.

## Advisory — decision: none

Virgil's lines do not narrate sexual violence: Pasiphae's passion for the bull (45–60) is a myth of madness, with
nothing beyond the word *concubitus* (49), and the house published the fuller Aen. 6.24–26 and 6.447 without advisory;
Scylla tearing sailors (77) is one line naming the act. The note at 79–81 names Tereus's rape of Philomela in one plain
clause. That mention is **right and stays**: the feast (*dapes*) Virgil does narrate is revenge for it, and leaving it
out (or writing "wronged") would bowdlerize the myth. It does not by itself call for an advisory: the advisory flags
what the poem presents (the Sabine advisory at Aen. 8.635 was for Virgil's own words), and a single factual clause of
background in a note, with no detail, is not the poem presenting sexual violence. If the owner reads "sexual violence
always" as covering a note's background, this part needs one; `make_units.py` writes no `advisory` key, so it would
be added there and in `draft.py` (suggested: lede "Mentions sexual violence", more "A note on lines 79–81 names
Tereus's rape of Philomela, the background to the feast the poem describes.").

## Unresolved — for the orchestrator / owner

- The advisory reading above (note-only mention of rape): decided "none"; the owner may rule otherwise.
- E6.62 and E6.65 follow Lewis & Short / Greek quantities (*Phăĕthōn*, *Āŏnas*) where the diphthong readings also fit
  the metre; same practice as the Aeneid fixes at 5.105 and 10.189.
- Scanner blind spots to add to the watch list: Greek names with vowels in hiatus inside the word (*Naiades*, *Aonas*,
  *Phaethon*, *Pasiphae*, *Pierides*), *Iacchus* (vocalic I), *Grynēus*, *Rhodopē*, consonantal i in *iniussus* and
  *adiungo*, and double hiatus (*Hyla, Hyla*) — all but 13 and 15 unflagged.
