# virgil-015 (G. I.424–514): adversarial review, 2026-12-07

I made two full passes over all 40 units and `about`. Each pass checked:
- every grammatical label, quantity, elision, attribution, citation and realia claim in `n`;
- `t`→`l` word by word, and `l`↔`i`↔`n` on the construction;
- remembered English in `i`, and the drafter's new house renderings;
- the print issues.

All 91 lines were also scanned by hand against the scanner's output.

I edited `units.json` by script: load the JSON, change `about`/`l`/`i`/`n` by exact replacement (each old string asserted to occur once), write with `virgil_lib.jdump`. Nothing was retyped. The script asserted that:
- every unit's `t`, `ln`, `p` and `v` are unchanged, and so are `title`/`titleEn`/`part`;
- every `l` has as many line breaks as its `t`, and no `i` has a line break;
- every note is at most 140 words (the longest is now 120);
- no `sc` exists.

15 of 40 units changed, plus `about`. There are no speech marks in `t` or `i`: this is the Georgics TEI, and the closing prayer is the poet's own voice. There are two sections (424, 466), and `p` is right on both.

**`draft.py` predates this review** and was not updated. `make_units.py` must not be re-run, because it would overwrite these edits. `units.json` is the source of record for this part. Also, `draft.py`'s header scansion of 498 (*Dī pā | tr(ii) Īn-dĭ-gĕ…*) is wrong. The scanner's reading *Dī pă-trĭ(i) | Īn-dĭ-gĕ | tēs et…* is correct, and the note makes no quantity claim on *patrii*.

I reproduced the build's scansion step in a scratch script (`/tmp/claude-0/-home-user-Lectorium/c7f0c6f5-89dd-5814-9e5a-a72cd327083f/scratchpad/scan015.py`). It runs the scanner on the units, applies `scan-fixes.json` with the build's own word check (the same `strip` and comparison), and then applies the validator's check: six feet, 12–17 syllables, one `×`, dactyl or spondee in each foot. Results:
- all 6 new entries pass the word check and apply;
- the scanner report is empty after them;
- all 91 lines pass.

`build_virgil.py` has no dry-run mode, so the build itself was not run.

## Print issues (checked; `t` kept as printed)

- **463–464 *Solem quis dicere falsum / audeat.***: the TEI (`phi0690.phi002`, l. 464) has a full stop where the sense is a rhetorical question (potential subjunctive). `l` and `i` end with "?", and the note says Greenough prints a full stop. This is the same treatment as G. 1.311–315 in virgil-014. Right.
- **488–489 *cometae. ergo***: the TEI has a lower-case *ergo* after a full stop. This is Greenough's habit (see QUESTIONS.md, virgil-003), not a misprint. The 489 note says so. Right.
- **Missed by the drafter: none.** No other lower-case start follows a mark that ends a sentence, except *sistunt* after *infandum!* (479). That exclamation sits inside the sentence, and the unit boundary there is sound. No missing marks.
- **Genuine misprints (README rule 5b): none.** I checked every form against the standard text as I know it. Greenough's spellings, listed in the `draft.py` header, are all his normal ones.

## Changes to units.json

| ln | field | before → after | severity |
|---|---|---|---|
| about | about | "and at evening a dark blue face means rain, …, and a clear disc fair weather" (the clear-disc sign, 458–460, is for both rising and setting, as the 440 note says; the list put it under "evening") → "…and a disc clear both at rising and at setting means fair weather…" | minor |
| 427 | n | "'conprendo' (Greenough's spelling of 'comprehendo')" (*conprendo* is the short form *comprendo*, spelled with n, not a spelling of the long form) → "(Greenough's spelling of 'comprendo', the short form of 'comprehendo')" | minor |
| 453 | n | "'Euros' — Greek accusative plural of 'Eurus'" (**false**: *Eurōs* is the ordinary Latin second-declension accusative plural) → "accusative plural of 'Eurus' (the ordinary Latin ending)" | minor |
| 466 | n | "a dimming of the sun in the months after the murder" (the time span cannot be checked from the repository's sources; the drafter left the ancient reports out) → "a dimming of the sun that followed the murder"; also added "'obscūrā' has a long u and its ablative -ā, and 'nĭtĭdum' two short syllables" (supports fix G1.467) | minor |
| 474 | l | "Of arms the sound over all Germany the sky" (reads as "all Germany"; *toto* goes with *caelo*, as the note says) → "Of arms the sound over the whole, Germany, sky". House-rendering row updated | minor |
| 476 | n | "'pecudes locutae' … one of the gravest Roman prodigies" (a ranking that cannot be checked) → "a prodigy the Roman records report more than once" | minor |
| 487 | n | "'dread comets', among them the comet seen in July 44 BCE, taken as a sign of Julius Caesar's welcome among the gods" (asserts that Virgil's *diri* comets include the Julian star, which was read as a happy sign; this is an interpretation) → "'dread comets'; Romans also remembered the comet seen in July 44 BCE, taken as…" | minor |
| 505 | n | "'quippe' gives the reason why heaven should spare him to earth" (one reading of a disputed connection, stated as fact) → "'quippe' gives a reason (the world of men is in chaos), 'ubi' points to that world" | minor |
| about | about | "voices and pale phantoms were abroad" (*Vox* is one voice) → "a huge voice was heard and pale phantoms were abroad" | style |
| 424 | l | "If indeed the sun" (the note glosses *Si vero* "but if", and `i` has "But if") → "But if the sun". Row updated | style |
| 424 | i | "tomorrow's hour will never cheat you, and you will never be trapped by the treachery of a cloudless night" (familiar verb) → "tomorrow's hour will never catch you out, and a cloudless night will never lay a trap that you fall into". Row updated | style |
| 427 | i | "When the Moon first gathers in her returning fires" (familiar) → "As soon as the Moon starts gathering in the fires that come back to her" | style |
| 445 | i | "the vine-leaves will do little to shield the ripening grapes" (familiar) → "the vine's leaves will be a poor protection for the soft, ripe grapes" (closer to *mitis*) | style |
| 463 | i | "Who would be so bold as to call the sun a liar?" ("call the sun a liar" is in the drafter's own avoided list) → "Who would venture to charge the sun with falsehood?" Row updated | style |
| 469 | i | "dogs of foul omen and birds that boded ill" (the familiar pairing) → "dogs of foul omen, and birds that came out of their season" (as *inportunae*, 'ill-timed') | style |
| 476 | i | "A voice, too, was heard everywhere through the silent groves, a huge voice, and phantoms, pale in uncanny ways" (follows a familiar version's shape) → "Everywhere, too, in the hushed groves, people heard a voice, an enormous one, and ghostly shapes of an unearthly pallor". Row updated | style |
| 481 | i | "swept the forests away … bore the cattle away … with the very sheds they stood in" (familiar "swept away forests"; "away" twice) → "washed the forests out, wrenching them round in his wild eddies, and carried the herds off across all the plains, sheds and all". Row updated | style |
| 489 | n | added "('sēsē' two long syllables, 'păribus' two short)" (supports fix G1.489) | style |
| 498 | n | added "(Rōmāna, Pălātia)" (supports fix G1.499) | style |
| 512 | i | "gather speed lap after lap" (familiar) → "pick up pace with every circuit". Row updated | style |

Counts: **0 major, 8 minor, 12 style** (20 changes) in `units.json`. **6 entries** were added to `scan-fixes.json` (below). In new-renderings.md, the rows for 424–426, 463–464, 474–475, 476–479, 481–483 and 512–514 were updated, and a "Reworded in review" table was added with the drafted wording and the reason for each change.

## Refused or kept findings (checked, no change)

- **Construction labels, all right**:
  - 424: anastrophe *solem ad*, and *capiere* = *capieris*.
  - 427: *revertentis… ignis* accusative plural; *aera* Greek accusative, three syllables.
  - 430: *vento* ablative of cause.
  - 432: *ortu quarto* ablative of time; *carebunt* plural for both subjects.
  - 441: future perfects; *conditus in nubem* (accusative of motion); *tibi* dative of agent with *suspecti*.
  - 450: *emenso* passive sense of the deponent; *profuerit* future perfect.
  - 454: *inmiscerier* -ier infinitive; *fervere* third conjugation.
  - 456: *non… moneat* jussive, with potential named.
  - 458: *cum* + futures.
  - 461: three indirect questions.
  - 469: *canes* feminine; *quamquam* corrective.
  - 483: *cessavit* agreeing with the nearest subject *cruor*.
  - 489: *videre* = *vīdērunt*.
  - 491: infinitive clause as subject of *fuit indignum*.
  - 493: *scabra* ablative; *molitus* deponent participle.
  - 498: *ne prohibete* (*ne* + imperative); *quae… servas* to Vesta; *Tiberim* -im.
  - 503: *invidet* with dative and accusative; *te* understood with *curare*.
  - 505: *versum* agreeing with the nearer *fas*.
  - 512: *currus* nominative singular; *addunt* with object left out.
- **Position and count claims, all true**:
  - *crastina… hora* split by *fallet* and the line-end (425–426).
  - *virgineum… ruborem* spread across 430.
  - *quamquam* second in its clause (469).
  - *toto* third word of 474 and *caelo* last.
  - *ingens* held over to the head of 477.
  - *altae* ends 485 and *urbes* ends 486.
  - *vicinae… urbes* open and close 510.
  - *Solem* picking up *sol* at the head of 463.
  - "morning signs (441–449), evening (450–457), both (458–460)".
  - "three indirect questions" (461–462).
- **Realia and citations, all right**:
  - Glaucus, Panopea (a Nereid), Melicertes/Palaemon son of Ino.
  - Tithonus, husband of Dawn.
  - Caesar murdered 44 BCE.
  - Philippi 42 BCE, Antony and Octavian against Brutus and Cassius.
  - Pharsalus 48 BCE in Thessaly, counted by Virgil as the same lands.
  - Emathia (poetic Macedonia/Thessaly) and Haemus (Thrace).
  - Eridanus = Po.
  - Laomedon cheating Apollo and Neptune.
  - "Caesar … as at 1.24–42" (the invocation of Octavian, G. 1.24–42).
  - Ecl. 9.47 for the Julian star.
  - The Cyclopes at Etna (Virgil's own association, G. 4.170–175).
  - "ripe grapes", "ivory statues".
  - The -ere perfect flag (487).
- **`p`/units**: the cuts, the five-line limit, and the unit 483 that starts mid-line are all right.
- **Elisions**: I checked each note's list against the hand scansion of every line. All complete: 437 has none, which is right, since its two vowel meetings are hiatus.
- **Remembered English**: checked for every unit. Rephrased where listed above. Kept as drafted:
  - 430–431, 432–435, 436–437, 438–444, 449–460, 461–462, 464–465, 466–468, 471–475, 479–480, 483–493, 498–511.
  - In these the English is distinct, or any closeness is only the literal sense: "king of rivers", "empty helmets", "the days born from it", "you will see the woods stirring under a clear north wind".
- **Advisory: none, agreed.**
- **Hypermetric lines: none.** Several lines end in a vowel or -m before a line that starts with a vowel or h: 434, 443, 449, 469, 476, 493, 500, 505, 506, 510, 512. Every one scans complete with its last syllable counted.

## Scansion (all 91 lines hand-scanned)

I added entries to `scan-fixes.json`, each with its reason ("why"). **6 added: 2 flagged, 4 unflagged.** The format is the existing one: one string per word, an elided syllable unmarked, and a hiatus vowel marked long or short.

| key | flagged? | error |
|---|---|---|
| G1.437 | yes (COSTLY 3.5) | Two hiatuses, the second with shortening: Glau-cō \| ēt Pă-nŏ \| pē-ă ĕt \| Ī-nō \| ō Mĕ-lĭ \| cer-tae (15, S D D S D S). The scanner elided *Glauco*, made *Pa-* long and split *-ae* in two. Drafter's reading confirmed |
| G1.467 | no | *obscūrā* (long ū, ablative ā), *nĭtĭdum*: cum că-pŭt \| ob-scū \| rā nĭ-tĭ \| dum fer \| rū-gĭ-nĕ \| tē-xit (15). The scanner had *cu*, *ra* short and *ni*, *ti* long (right count, wrong quantities) |
| G1.482 | no | *fluviorum* with synizesis, consonantal i, three syllables (flŭ- long by position before *vy*): flu-vyō \| rum rex \| Ē-rĭ-dă \| nus cam \| pōs-quĕ pĕr \| om-nis (14, S S D S D S). The scanner read four syllables with a long *flū-* by nature. Drafter's reading confirmed |
| G1.489 | no | *sēsē*, *păribus*: er-g(o) in \| ter sē \| sē pă-rĭ \| bus con \| cur-rĕ-rĕ \| tē-lis (14). The scanner had *se-se* short and *pa*, *ri* long (right count, wrong quantities) |
| G1.499 | no | *Rōmāna*, *Pălātia*: quae Tus \| cum Tĭ-bĕ(rim) \| et Rō \| mā-nă Pă \| lā-tĭ-ă \| ser-vas (15). The scanner had *Ro* short and *na*, *Pa* long (right count, wrong quantities) |
| G1.502 | yes (COSTLY 3.5) | No synizesis in *Laomedontēae*; *periuria* with consonantal i after the prefix: Lā-ŏ-mĕ \| dōn-tē \| ae lŭ-ĭ \| mus per \| iū-rĭ-ă \| Trō-iae (15, D S D S D S). Drafter's reading confirmed |

Confirmed correct by hand (no entry), including the watch list:
- 453 *Euros* and 509 *Euphrates* (Eu- one long syllable);
- 428 *āĕra* (three syllables) against 480 *aeraque* (diphthong);
- 452 *ipsĭus*; 454 *incipient* (four syllables) and *immiscērier*;
- 456 *fervĕre* and 471 *effervĕre*; 471 *Cȳclōpum* (Cy- long by position);
- 488 *totiens*; 490 *vīdēre*; 492 *Ēmathiam*; 495 *scabrā*;
- 498 *Dī pă-trĭ(i) Indĭgĕtēs* (the scanner is right; the `draft.py` header is wrong);
- 500 *iuvenem*, 501 *Satis iam*, 503 *iam* (initial consonantal i);
- 512 *quadrīgae*; 513 *frūstrā*; 514 *currŭs* (nominative singular, short);
- 429 and 494 *ăgricola* with a- long by position before gr;
- 470 *volucres* (lu long by position at the line-end).

No other hiatus in this part, and no hypermetric line.

## For QUESTIONS.md

- `draft.py` is stale against the reviewed `units.json`. Do not re-run `make_units.py` for this part without first carrying these edits into `draft.py`. Its header's scansion of 498 is wrong, as noted above.
- **Decided in review, for the owner to overrule if he wishes**:
  - 482 *fluviorum* scanned with synizesis and consonantal i (three syllables). Four syllables fit the metre only with a long *flū-*, against the word's short u.
  - 437 Glauco kept long in hiatus, with Panopeae shortened.
- **463–464**: Greenough's punctuation of the rhetorical question as a statement is left alone, with `l`/`i` reading "?", as at G. 1.311–315 (virgil-014). The owner may want question marks in the source.
- **Glossary**: the drafted 453 note called *Euros* a Greek accusative. It is the ordinary Latin accusative plural, and the glosser should not copy the old wording.
- **Scanner watch list, added**: 4 of the 6 errors were unflagged.
  - Three were right counts with wrong quantities: 467 *obscura/nitidum*, 489 *sese/paribus*, 499 *Romana/Palatia*.
  - One was a missed synizesis that the scanner fitted without cost by lengthening a short vowel: 482 *fluviorum*.
