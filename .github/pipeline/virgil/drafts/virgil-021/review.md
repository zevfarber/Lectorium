# virgil-021 (G. III.1–94): adversarial review, 2026-12-07

I made two full passes over all 39 units and `about`. Each pass checked:
- every grammatical label, quantity, elision, "split across the line" and "framing" claim (against the line numbers), attribution and realia claim in `n` and `about`;
- `t`→`l` word by word (Latin order, nothing added that the Latin lacks, nothing dropped, the same line breaks), and `l`↔`i`↔`n`;
- remembered English in `i`, above all in the famous lines (1–48 the proem, 66–68, 75–94 the colt and the horse);
- speech marks, paragraphs and the print.

All 94 lines were also scanned by hand and compared with the scanner's output for each line.

No modern translation was opened, and nothing was searched for on the web. Remembered-English checks were made from memory only. Cross-references were checked against the archives (`source/virgil-greenough.json`, `../aeneid/source/aeneid-greenough.json`), `../aeneid/scan-fixes.json` and the published `virgil-007.json`.

I edited `units.json` by script (`/tmp/claude-0/-home-user-Lectorium/527e66fd-82ee-5798-b0c5-00112edaf593/scratchpad/edit021.py`, then `edit021b.py` for the second pass). The scripts change `l`/`i`/`n` by exact replacement (each old string asserted to occur once) and write with `virgil_lib.jdump`. Re-dumping the untouched file gave the same bytes, so the format is unchanged. The scripts asserted that:
- every unit's `t`, `ln`, `p` and `v` are unchanged, and so are `title`/`titleEn`/`part`/`about`;
- every `l` has as many line breaks as its `t`, and no `i` has a line break;
- every note is at most 140 words (the longest is now 56–59 at 135);
- no `sc` exists.

There were 22 replacements in 14 units. `about` is unchanged (checked; every claim is borne out by the text). There are no speeches and no speech marks: the whole part is the poet's own voice. `p` is right at 1, 49 and 72, and on nothing else. Advisory: none, agreed.

**`draft.py` predates this review and was not updated.** Do not re-run `make_units.py`: it would overwrite these edits. `units.json` is the source of record for this part.

## Print decisions

Rulings follow the Georgics precedents (G. 1.144, 1.172, 1.409, 1.463, 2.299, 2.433, 2.436): where Greenough's page cannot be confirmed, no mark is added or changed under rule 5. `t` stays as archived, `l`/`i` read the sense, and the note says so. Rule 5b ("misprint…, corrected here") is kept for errors whose correction is certain and touches one letter or one mark (Ecl. 3.74, G. 2.383).

- **14 *propter aquam. Tardis*, a full stop and a capital where the sense runs on. Agreed with the drafter: kept as printed, not ruled a rule-5b misprint.**
  - The stop plus the capital are two changes, not one.
  - The correction is not the only one possible. The *ubi* clause (14–15) has no main clause of its own, so either the stop at 14 or the stop at 15 has to go. The stop at 14 is the likelier error, but it is not certain.
  - Ecl. 3.74 (one stop for a comma, followed by Greenough's usual small letter) was a single-mark case; this is not.
  - The unit runs 12–15. `l`/`i` run on. The note now says correctly that the *ubi* clause has no main *clause* of its own (the draft said "no main verb", but it has two, *errat* and *praetexit*).
- **59 *cauda,* / 60 *Aetas*, a comma where a new sentence begins. Agreed: kept as printed, `l`/`i` end the sentence, and the 56 note says so.**
  - The capital *Aetas* and the new verb *desinit* show that a full stop is meant. It is a single wrong mark, so it is the best rule-5b candidate in the part.
  - It is still kept as printed, like the change-of-mark case at G. 1.463 (a stop for a question mark). The archive is the TEI, the page cannot be confirmed, and nothing is lost: the unit ends at 59 either way.
  - For the owner: if he wants the Ecl. 3.74 treatment, only the note's sentence changes (to "The print has a comma after 'cauda', a misprint for a full stop, corrected here").
- **83 *dedere*, no comma before *stare loco nescit*. Agreed: not added under rule 5**, because the page cannot be confirmed (as at G. 1.105–106 and 2.433). `l`/`i` supply it, and the 83 note says so.
- **Greenough's spellings, kept** (the drafter's list is right):
  - *volgata*, *inlaudati*, *incohat*, *adsensu*, *Optuma* (51, 66), *dilectus*, *arundine*;
  - the -is accusatives *sollemnis*, *anguis*, *segnis*, *ardentis*, *fortis*;
  - the *-ere* perfects *dedere*, *meminere*; the old genitive *virum*; the genitive *Achilli* (as *Ulixi*, Ecl. 8.70 and Aen. 2.7, checked).
- No small letter after a stop, and no other missing or doubtful mark.

## Changes to units.json

| ln | field | before → after | severity |
|---|---|---|---|
| 56 | l, i, n | **59 *ima* is ablative with *cauda*, not accusative with *vestigia*. The metre forces it:** et gră-dĭ \| ēns ī \| mā vēr \| rīt vēs \| tī-gĭ-ă \| cau-da. After *gradiens*, *ī-* must close the second foot (*ēns ī*), so *-ma* is the long first syllable of the third foot. A neuter plural *īmă* with *vestigia* would put a short syllable there. So it is "with the lowest part of her tail": the tail is long enough to brush her footprints. The scanner had it right (*ma–*); the draft's grammar did not. `l` "and walking the lowest sweeps tracks with her tail." → "and walking with the lowest sweeps the tracks, tail." (the house layout for a held-back noun, as 20 "with the raw will contend Greece boxing-glove"). `i` "and whose tail, as she walks, sweeps the ground where her feet have trodden." → "and who, as she goes, trails the end of her tail across the prints of her hooves." `n` "'ima… vestigia' — 'the lowest tracks', her footprints on the ground." → "'ima… cauda' — 'with the lowest (part of her) tail', ablative, around 'verrit vestigia': the metre needs a long final a in 'ima' (ēns ī \| mā vēr), so it goes with 'cauda', not with 'vestigia', 'her tracks'." To keep the note at 135 words, two glosses were also trimmed ("that is with white patches" → "white patches"; "accusative of respect, 'in face'" → "accusative of respect"). Row added to new-renderings.md | **major** |
| 12 | n | "the 'ubi' clause… has no main verb of its own" (it has two, *errat* and *praetexit*) → "has no main clause of its own" | minor |
| 12 | n | "'templum… ponam' — 'I shall set up a temple', a picture of the poem he means to build." This is an interpretation, stated as fact → "usually read as a picture of the poem he means to build." | minor |
| 3 | n | "'vacuas… mentes'… with 'carmine', 'by song', between": *tenuissent* is between too → "with 'tenuissent carmine', 'would have held by song', between" | minor |
| 6 | l | "and for a shoulder Pelops conspicuous, ivory," → "and by a shoulder…". *umero* is an ablative with *insignis*, as the note says, not a dative | minor |
| 21 | n | "'tonsae… olivae'… with 'foliis', 'leaves', between": *ornatus* is between too → "with 'foliis ornatus', 'adorned with leaves', between" | minor |
| 42 | n | "'en age'… a call to action, most naturally to Maecenas, to come along with the poet." The addressee is disputed, and the poet may be urging himself → "addressed perhaps to Maecenas, perhaps to the poet himself." | minor |
| 77 | n | "'ignoto… ponti'… 'sese' between": *committere* is between too → "with 'sese committere' between" | minor |
| 92 | n | "the name at the end of 93": *Saturnus* is followed by *et altum* → "the name late in 93" | minor |
| 92 | l | "Such also himself the mane on his neck poured out, a horse's," → "pours out". *effundit* is present, and the note itself calls it "the vivid present". Row updated | minor |
| 12 | i | "and on the green plain I shall set up a temple of marble beside the water, where" (a familiar version's sequence with only the verb changed) → "and I shall raise a marble temple in the green fields close by the water, where". Row updated | style |
| 17 | i | "In his honour I, the victor, a figure to be stared at in Tyrian purple, shall drive a hundred four-horse chariots beside the river." (keeps the frame of a familiar version: "In his honour I, a victor … will drive a hundred four-horse chariots beside the stream") → "For him I shall be the victor, a figure all eyes are on in Tyrian purple, and I shall set a hundred four-horse chariots racing along the river." Added to the review table | style |
| 21 | i | "I myself, my head crowned with leaves of trimmed olive, shall bring the offerings." (a familiar "my head decked with leaves of trimmed olive") → "I myself shall carry the gifts, a wreath of clipped olive leaves upon my head." Added to the review table | style |
| 34 | i | "the great names of the race that came down from Jupiter" ("great" is not in the Latin, and it matches a familiar "the great names of the race sprung from Jove") → "the descendants of Assaracus and the names of the race that came down from Jupiter". Added to the review table | style |
| 46 | i | "and to carry his name in story through as many years as lie between…" (a familiar "bear his name in story through as many years as") → "and to keep his name famous for as many years to come as lie between…". Added to the review table | style |
| 73 | l | "you resolve to rear" → "you will resolve to rear". *statues* is future, as the note says | style |
| 73 | i | "Only, on those you decide to rear in the hope of carrying on the breed, spend special effort from the moment they are still tender young things." (the shape of a familiar "Only on those you mean to rear for the hope of the race, spend special pains…", and the ending was awkward) → "Only be sure to give your particular labour, right from their tender first days, to those you mean to keep back in the hope of carrying on the breed." Added to the review table | style |
| 86 | i | "His mane is thick, and when he tosses it, it falls back over his right shoulder;" (very close to a familiar "Thick is his mane, and as he tosses it, it falls back on his right shoulder") → "His mane is dense, and when he flings it up it comes to rest on his right shoulder;". Added to the review table | style |
| 92 | i | "and as he fled he filled high Pelion with shrill neighing." (a familiar clause with "lofty" changed to "high") → "and as he fled, high Pelion rang from end to end with his shrill neighing." Row updated | style |

Counts: **1 major, 9 minor, 9 style** (22 single replacements in 14 units: 56 has four, 12 and 92 three each, 21 and 73 two each).

In `new-renderings.md`, the rows for 3.12–15 and 3.92–94 were updated, each saying what changed in review. A "Reworded in review" table was added for 17–18, 21–22, 34–36, 46–48, 56–59, 73–74 and 86.

## Attributions and realia checked

- **Ennius, *volito vivus per ora virum* (9)**: right, and hedged ("is said to have written"). Kept.
- **Pales and the Parilia on Rome's birthday (1); Apollo as Admetus' herdsman by the Amphrysus (2)**: right.
- **Molorchus and Nemea (19); Alpheus and Olympia; the caestus**: right.
- **The theatre (24–25)**: the revolving scenery and the curtain raised from the floor of the stage are the standard explanations. Kept.
- **The Gangarides/Actium and Quirinus = Octavian (27)**: both hedged with "probably". Kept.
- **Rostral columns (29), Niphates in Armenia, the Parthian shot**: right. The two trophies and the two shores (32–33) are hedged as uncertain. Kept.
- **The Trojan line (35–36)**: Assaracus, Dardanus son of Jupiter, Tros, Apollo of Cynthus and the walls of Troy are right. Aen. 6.650 *Troiae Dardanus auctor* was checked.
- **The underworld (37–39)**: Ixion and his wheel and snakes, and Sisyphus' stone, are right.
- **Mountains (43–44)**: Cithaeron is right. Aen. 4.303 *vocat clamore Cithaeron* was checked. Spartan hounds and Epidaurus in the Argolid are right.
- **Tithonus (48)**: son of Laomedon, Priam's brother, husband of the Dawn. Right.
- ***spadix* (82)**: a palm branch with its fruit, hence date-brown. Right (Lewis & Short). *glauci* is hedged as "usually taken as grey". Kept.
- **The horses of legend (89–91)**: Cyllarus is usually Castor's horse, which the note says. Terror and Rout yoke Ares' horses in Homer (no line number given). Xanthus and Balius are right.
- **Saturn, Philyra and Chiron (92–94)**: "the usual story". Right.
- **Line 15 = Ecl. 7.12–13**: checked in the archive. The `i` reuses the published Ecl. 7.12 wording "edges its banks with a border of soft reeds" (virgil-007, checked).

## Refused or kept findings (checked, no change)

- **14 and 59 as rule-5b misprints**: not adopted (see Print decisions). Both are listed for the owner.
- **Remembered English, kept** (each checked; where it matches a familiar version, it is the plain sense of the Latin, not a distinctive phrasing):
  - 1–2, 3–5, 6–8, 8–9, 10–11 (all already rephrased by the drafter);
  - 19–20 "will leave the Alpheus and the groves of Molorchus… with the rawhide boxing-glove" (literal *Alpheum linquens*, *crudo caestu*);
  - 22–25 "Even now… the solemn processions" (literal *iam nunc*, *sollemnis pompas*);
  - 26–29, 30–33 "the Parthian who trusts in flight" (literal *fidentem fuga Parthum*);
  - 37–39, 40–43, 43–45, 49–51, 51–53, 60–62;
  - 63–65 "be the first to send your cattle to mate" (literal *mitte… primus*);
  - 66–68 (the drafter's rewording keeps clear of "first to flee", "creep on" and "gloom of age");
  - 69–71, 75–76, 77–79 "trust himself to a bridge he does not know" (literal *ignoto sese committere ponti*);
  - 79–81, 81–83, 83–85, 87–88;
  - 89–91 "the team of great Achilles" (literal *magni currus Achilli*).
- **Construction labels, all right**:
  - *memorande*, the vocative gerundive;
  - *tenuissent*, an unreal condition with "if" left out;
  - *cui* (6), dative of the agent;
  - *temptanda via est*, the gerundive of obligation;
  - *qua… possim*, a relative clause of purpose;
  - *virum*, genitive plural;
  - *modo… supersit*, a proviso;
  - *caput… ornatus*, accusative with a middle participle;
  - indirect questions with *ut* (24–25);
  - *magnum fluentem*, adverbial;
  - *triumphatas*, passive of a verb used transitively;
  - *vocat* with the first of its subjects;
  - *accingar*, middle;
  - *fama*, ablative (the metre confirms it: *fā | mā tōt*);
  - *prima… ab origine*, with *prīmā* ablative (the metre confirms it);
  - *quis* = *aliquis* after *seu*/*si*;
  - *miratus* with present sense;
  - *bos* feminine;
  - *cui… cui*, datives of possession;
  - *tenus* placed after its genitive;
  - *displiceat*, potential subjunctive;
  - *faciem*, accusative of respect;
  - *aetas… pati*;
  - *cetera*, adverbial accusative;
  - *habilis* + dative;
  - *superat… dum*;
  - *generando*, ablative gerund;
  - *optuma quaeque*, *quisque* with a superlative, and *dies* feminine;
  - *prima* with *dies*;
  - *rapit* with no object;
  - *quarum*, the antecedent left out;
  - *malis* from *malo*;
  - *enim*, asseverative;
  - *sortire*, deponent imperative;
  - *dilectus*, fourth declension;
  - *statues*, future;
  - *Illi*, dative of possession;
  - *luxuriat* + ablative;
  - *albis et gilvo*, datives;
  - *qua* = *aliqua*;
  - *nescit* + infinitive;
  - *artus*, accusative of respect;
  - *memini* + genitive;
  - *Achilli*, genitive;
  - *effundit*, present;
  - *coniugis adventu*, ablative of time.
- **Split, span and framing claims**, all checked against the line numbers and right, except those corrected above (3, 21, 77, 92):
  - 19/20 *Cuncta… Graecia*;
  - 17–18 *centum… currus*;
  - 37/38 *amnem… severum / Cocyti*;
  - 40/41 *saltus… intactos*;
  - 42/43 *segnis… moras*;
  - 46 *ardentis… pugnas*;
  - 51/52 *torvae… bovis*;
  - 73 *in spem… gentis*;
  - 74 *praecipuum… laborem*;
  - 77 *fluvios… minaces*;
  - 85 *collectum… ignem*;
  - 88 *solido… cornu*;
  - 92 *cervice… equina*;
  - 93/94 *altum / Pelion*;
  - 94 *hinnitu… acuto*.
- **Elision lists**: every unit's list was checked against the hand scansion, and all are right. The units that say "No elision" (3, 4, 16, 21, 40, 42, 46, 49, 51, 66, 75, 81, 83, 89) have none. 66–68 has none: *rapit inclementia* ends in a consonant.
- **74 *iam inde a***: the scanner is right. *praecipuum* is not elided, since *iam* begins with a consonant; then *i(am) in-d(e) ā*. The note's "Elisions: 'iam inde', 'inde a'" is right.
- **11, 19, 38, flagged COSTLY**: the scanner's fit is right in each, and no entry was made (see below).

## Scansion (all 94 lines hand-scanned)

I added 8 entries to `scan-fixes.json`, in the existing format:
- one string per word;
- an elided syllable is unmarked;
- consonantal i after a prefix is written *qua–dri⏑iu⏑*, *bi⏑iu⏑*, as at Aen. 10.571 and 12.162.

The scanner was wrong on 8 lines:
- 1 flagged: 90, COSTLY (wrong fit);
- 7 unflagged: 4, 18, 23, 44, 60, 62 and 91.

No line is UNRESOLVED, so no carrier entries are needed.

I reproduced the build's scansion step in `/tmp/claude-0/-home-user-Lectorium/527e66fd-82ee-5798-b0c5-00112edaf593/scratchpad/scancheck021.py`. It runs `scan_latin.scan_story`, applies the fixes with the build's own word check, and applies the validator's hexameter test. Results:
- all 8 entries pass the word check and apply;
- no UNRESOLVED, MISMATCH or COSTLY line remains;
- all 94 lines pass.

`build_virgil.py` itself was not run (there is no `gloss.json` yet).

| key | flagged? | reading |
|---|---|---|
| G3.4 | no | *Eurysthea*: *Eu-* is one syllable: om-nĭ-ă \| iām vol \| gā-tă quĭs \| aut Eu \| rys-thĕ-ă \| dū-rum (15, D S D S D S). The scanner split E-u (16). Drafter confirmed |
| G3.18 | no | *quadriiugos* has four syllables: cen-tum \| quā-drĭ-jŭ \| gōs ă-gĭ \| tāb(o) ad \| flū-mĭ-nă \| cur-rus (15, S D D S D S), as Aen. 10.571 and 12.162. The scanner ran *quadri-* into one syllable (14). Drafter confirmed |
| G3.23 | no | *dēlūbră* (as Aen. 2.225): ad dē \| lū-bră jŭ \| vat cae \| sōs-quĕ vĭ \| dē-rĕ jŭ \| ven-cos (15, S D S D D S). The scanner had *de-*, *-lu-* short and *-bra*, *iu-* long (D S S D D S) |
| G3.44 | no | *Tā-y̆-gĕ-tī* has four syllables, as G2.488 and G4.232: Tā-y̆-gĕ \| tī-quĕ că \| nēs dŏ-mĭ \| trīx-qu(e) Ĕ-pĭ \| dau-rŭs ĕ \| quō-rum (17, five dactyls). The scanner made *Tay* one syllable and *ge* long (16). Drafter confirmed |
| G3.60 | no | Hiatus *pătī hy̆menaeos*: Ae-tās \| Lū-cī \| nam ius \| tōs-quĕ pă \| tī hy̆-mĕ \| nae-os (14, S S S D D S). With *-ti* elided the line cannot close. The scanner elided it and lengthened *-que* and *pa-* (13). Drafter confirmed |
| G3.62 | no | *fētūrae*, *hăbĭlis*: cē-tĕ-ră \| nec fē \| tū-r(ae) hă-bĭ \| līs nec \| for-tĭs ă \| rā-tris (15, D S D S D S). The scanner had *fe-*, *-tu-* short and *ha-*, *-bi-* long (D D S S D S) |
| G3.90 | COSTLY | *Grāī* has two syllables, *pŏētae* three, and *mĕmĭnēre*: Cyl-lă-rŭs \| et quō \| rum Grā \| ī mĕ-mĭ \| nē-rĕ pŏ \| ē-tae (15, D S S D D S). The scanner contracted *poetae* and reversed the quantities of *meminere* (14). Drafter confirmed |
| G3.91 | no | *biiuges* is bĭ-jŭ-gēs: Mar-tĭs ĕ \| quī bĭ-jŭ \| gēs et \| mag-nī \| cur-rŭs Ă \| chil-li (15, D D S S D S), as Aen. 10.253, 10.399 and 12.355. The scanner ran *bi-iu* together (14). Drafter confirmed |

Confirmed correct by hand (no entry):
- 1–3;
- 5 *Būsīrĭdis*;
- 6 *Cui* (one syllable), *Hylās*;
- 7 *Hippodamē*, with *-que* elided into *umeroque*;
- 8 *via est*;
- 9, 10;
- 11 (COSTLY, fit right: Ā-ŏ-nĭ \| ō rĕ-dĭ \| ēns dē \| dū-cām \| ver-tĭ-cĕ \| Mū-sas; Ā- as at Ecl. 6.65 *Āŏnas*);
- 12 *Ĭdūmaeās*;
- 13–17 (15 *tenerā*; 17 *Tўrio*);
- 19 (COSTLY, fit right: *mih(i) Alphēum*);
- 20–22;
- 24 *scaen(a) ut*;
- 25–37 (33 *ūtroque* lengthened before *tr*; 35 *āb Iove*);
- 38 (COSTLY, fit right: Cō-cȳ \| tī mĕ-tŭ \| ēt tōr \| tōs-qu(e) Ī \| xī-ŏ-nĭs \| an-guis);
- 39–43;
- 45–58 (47 *fāmā* and 48 *prīmā* ablatives; 53 *pălĕāria*; 55 *etiam et*);
- 59 (the scanner's *īmā* is right; it decides the grammar, the major change above);
- 61, 63–89 (72 *īdem* masculine; 74 *iam inde a*; 82 *spādīces*; 87 *dū-* before *pl*; 89 *Amyclaei*);
- 92–94 (93 *con-iugis*, consonantal i after the prefix).

Apart from 60, there is no hiatus in the part, and no line is hypermetric.

## For QUESTIONS.md (for the run; the reviewer may not edit it)

- **G. 3.14 *propter aquam. Tardis*** has a full stop and a capital where the sense runs on (the *ubi* clause 14–15 has no main clause). It is not treated as a rule-5b misprint: there are two marks, and either the stop at 14 or the one at 15 could be the error. `t` is as printed, `l`/`i` run on, and the note says so. The owner may want *aquam, tardis* in the source (re-pinning virgil-021).
- **G. 3.59 *cauda,* / 60 *Aetas***: a comma where a new sentence begins (the capital and the new verb *desinit* show a stop is meant). It is kept as printed, like the change-of-mark case at G. 1.463, and `l`/`i` end the sentence. It is a candidate for rule 5b like Ecl. 3.74; if the owner wants that, only the note's sentence changes.
- **G. 3.83 *dedere***: no comma before *stare loco nescit*. Not added under rule 5 (Greenough's page cannot be confirmed); `l`/`i` supply it, and the note says so.
- **Reading calls, for the owner to overrule**:
  - 59 *ima* is ablative with *cauda*, "with the end of her tail", because the metre needs *īmā* (the drafter had "the lowest tracks");
  - 60 hiatus *pati hymenaeos*;
  - 44 *Taygeti* has four syllables, as at G. 2.488.
- **Scanner watch list, added**:
  - *dēlūbra* given short syllables (G3.23);
  - *fētūrae hăbĭlis* (G3.62);
  - *mĕmĭnēre* and *poētae* (G3.90);
  - *quadriiugos* and *biiuges* run together again (G3.18, 91), as in the Aeneid;
  - *Eurysthea* (G3.4) split.
  - 7 of the 8 errors were unflagged.
- **Drafter watch list, added**:
  - scan before parsing an adjective that could go with either of two nouns (*ima*, 59, the same lesson as *una* at G. 2.535);
  - "between" claims should name every word between the two (3, 21, 77);
  - "at the end of the line" claims should be checked against the line (92).
- **`draft.py` is stale** against the reviewed `units.json`. Do not re-run `make_units.py` for this part.
