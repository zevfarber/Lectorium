## Pass 1

Reviewer, pass 1, hesiod-007 (Th. 613–712). I checked every note's grammatical labels and cross-references against the line and against the published Iliad, Odyssey and Hesiod parts in the repository root. I then went through Greek → `l` word by word, then `l` ↔ `i`, then remembered English, then quotation marks and `mark`, then the house renderings and `new-renderings.md`. I also scanned the Greek by hand for misprints. I made the edits by script on `units.json`, and `t`, `ln`, `p`, `v` and `mark` are untouched. `l` line counts still equal `t`, `i` is one line, only typographic quotation marks are used, and no translator's name appears in `n`/`i`.

### Changes

| line | field | severity | what was wrong | what was done |
|---|---|---|---|---|
| 614–616 | i | major | "For not even the son of Iapetus, Prometheus the Harmless, escaped his heavy anger" was a published version's clause word for word, apart from the epithet | `i` rebuilt: "For even Prometheus the Harmless, son of Iapetus, did not slip out from under his heavy anger: for all his many skills, a great bond holds him down under compulsion." |
| 639–641 | i | major | "But when he had provided those three with everything fitting, … the proud spirit grew in the breasts of them all" was a published version's sentence almost word for word | `i` rebuilt: "But once he had furnished the three with all that was fitting, nectar and ambrosia, which the gods themselves eat, the proud spirit grew in the breast of every one of them."; ἄρμενα πάντα row changed |
| 639–641 | n | minor | "θυμὸς ἀγήνωρ … the house rendering (Iliad 4.548)": Iliad 4 has 544 lines; the formula is at 2.276 (iliad-009, "manly spirit" / "proud spirit") and 9.398 | corrected to 2.276 |
| 639 | n | minor | παρέσχεθεν: "some read it as plural, ‘the gods provided’". A third plural active of the σχεθ- aorist would be -σχεθον, so -θεν cannot be that. The real alternative is the aorist passive third plural in -θεν (as κατέσταθεν, 674) | the note now gives that alternative, "all fitting things were provided", with the same sense; Zeus as subject kept |
| 627–628 | n | minor | "νίκην τε καὶ ἀγλαὸν εὖχος ἀρέσθαι is the Iliad’s half-line (7.203)": 7.203 has νίκην Αἴαντι καί, so only ἀγλαὸν εὖχος ἀρέσθαι is shared | "ἀγλαὸν εὖχος ἀρέσθαι is the Iliad’s line-end (7.203, where νίκην also stands before it)"; English already matches iliad-043 ("a splendid boast to win" / "a splendid triumph") |
| 637 | n | minor | οὐδετέροις "dative after the negative" is not a construction | "a dative of the possessor with ἦν; English needs ‘either’ after the negatives" |
| 635–636 | i | minor | συνεχέως was "without a break" in `i`, which `new-renderings.md` reserves for συνωχαδόν (690); "continuously" is kept for συνεχέως there and is this unit's `l` | `i` "they fought then continuously for ten full years" |
| 644 | n | minor | κέκλυτε μευ lacks the second accent the enclitic brings (κέκλυτέ μευ). This is a clear misprint, but the note blamed "the edition" mid-note; rule 5b and the QUESTIONS.md precedents want the note to open with it and say "the digital text has" | note opens "The digital text has κέκλυτε μευ, a misprint for κέκλυτέ μευ … the Greek is shown as printed."; the mid-note mention is removed |
| 667 (unit 666) | n | minor | θήλειαι τε for θήλειαί τε, the same kind of misprint, handled the same way in the draft | note opens with it as at 644; the mid-note mention is removed |
| 664–665 | i | minor | "the gods, givers of good things, approved when they heard his word" was a published version's clause, with one verb changed | `i` "So he spoke, and the gods, givers of good things, heard what he said and approved it;" |
| 665–666 | i | minor | "and their heart longed for war still more than before" was a published version's clause, with one noun changed | `i` "and the longing of their heart for war was greater still than before;" |
| 669 | n | minor | "Ἐρέβευσφιν is the genitive of Ἔρεβος … with the old ending -φι(ν)": a -φι form is not a genitive, it only does a genitive's work | "a form of Ἔρεβος … with the old case-ending -φι(ν), here with the sense of a genitive" |
| 676–678 | i | minor | "both sides at once showed the work of hands and of might" was a published version's clause, with one word changed (the first clause is the Iliad's 11.215 `i` and stays) | `i` "and together both sides put on show the work of hands and of might;" |
| 680 | l, i, n | minor | τινάσσετο "was swung", called "the house rendering of τινάσσω". The only table row is τινάσσων φάσγανον "swinging his sharp sword" (22.311), which is about a weapon in the hand, and "Olympus was swung" is not English. The Iliad's battle of the gods has Ποσειδάων ἐτίναξε "shook" (20.57, iliad-127), with σείω "were shaken" / "shook" beside it (20.59) | `l` "and from its base shook tall Olympus"; `i` "tall Olympus shook from its base"; note cites 20.57; row changed |
| 678–681 | i | minor | "the boundless sea rang round dreadfully, and the earth crashed loudly" followed a published version; "the earth crashed loudly" is its clause exactly | `i` "and the boundless sea rang dreadfully all round, and the earth gave a loud crash, …"; σμαραγέω row notes it |
| 681–683 | i | minor | "and a heavy quaking reached misty Tartarus" was a published version's clause, with one epithet changed. Also, "the steep roar of feet in the boundless press of the fight" turned a genitive into "in", against `l` | `i` "and a heavy quaking went down to misty Tartarus, and so did the steep roar of feet, of the boundless press of the fight and of the strong throwing of missiles;" |
| 687–689 | n | minor | "πλῆντο, aorist passive of πίμπλημι": it is the athematic aorist middle (πλῆτο, πλῆντο), passive in sense | corrected |
| 687–689 | i | minor | "Then Zeus no longer held back his fury … and he showed forth all his might" followed a published version's frame | `i` "Then Zeus held back his fury no longer: at once his wits were filled with it, and he displayed the whole of his might;" |
| 690–693 | l, i, n | minor | ἴκταρ "close by" is the Odyssey table's ἀγχίμολον (14.410). In `i`, "flew thick and close from his stout hand, together with thunder and lightning, swirling a … flame" followed a published version's sentence | `l` "close on one another"; `i` "and from his stout hand the thunderbolts flew thick, close on one another, with thunder and lightning together, sending a sacred flame swirling;"; note and row changed |
| 693–694 | i | minor | "the boundless forest crackled loudly with fire on every side" followed a published version's clause | `i` "… and all around the boundless forest gave a great crackle in the fire." |
| 697 | l, i | minor | Τιτῆνας χθονίους "the earth-born Titans": -born is not in χθόνιος (the note itself says "of the earth"), and the pair is a published version's words | `l`/`i` "the Titans of the earth"; row changed |
| 696–699 | i | style | "the sparkling glare of the thunderbolt and the lightning dazzled their eyes, mighty though they were" had a published version's order | `i` "and their eyes, mighty though they were, were dazzled by the sparkling glare of thunderbolt and lightning." |
| 700–703 | i | minor | "to see … with the eyes and to hear its sound with the ears, it seemed just as if Earth and broad Heaven above were drawing close together" followed a published version's sentence | `i` "and face to face, to eyes that looked on it and to ears that heard its sound, it seemed just as though Earth and broad Heaven above were closing in on each other;" |
| 705 | i | minor | the note says the half-line keeps the Iliad's English (20.66), but `i` "So great was the crash that arose" departed from the shipped `i` "Such was the din that arose …" further than the change of noun requires | `i` "Such was the crash that arose as the gods came together in strife." |
| 617–620 | i | style | "When first their father grew angry in his heart with Briareos, Cottus and Gyes, he bound them" had a published version's opening | `i` "As soon as their father grew angry …" (ὡς πρῶτα) |
| 658–660 | i | style | "Through your presence of mind we have come back again from beneath the misty gloom, from under … bonds" followed a published version's order | `i` "It is through your presence of mind, lord son of Cronus, that we have returned once more out of the misty gloom, back from under unyielding bonds, having met with what we never hoped for." |
| 674–675 | i | style | "They then took their stand against the Titans in the grievous fray, holding towering rocks in their stout hands" had a published version's shape | `i` "Then, with towering rocks in their stout hands, they took their stand against the Titans in the grievous fray." |
| 674–675 | n | style | "-ῃς, beside Homer’s -ῃσι" implies Homer lacks -ῃς; he has both | "beside the longer -ῃσι" |
| 706–709 | i | style | "carried … into the midst of both sides" echoed a published version's phrase; `l` has "middle" | `i` "into the middle of both sides" |

### Checked and found right (no change)

- **Cross-references checked in the published parts:**
  - Iliad: 1.132 (κλέπτε νόῳ, οὐ παρελεύσεαι), 5.386 (κρατερῷ ἐνὶ δεσμῷ), 3.298, 2.40, 3.268 (row only), 9.260, 12.436 (μάχη τέτατο "the fighting was stretched"), 19.347, 7.68 (= packet, `l`/`i` identical), 2.871, 13.286, 21.56, 18.100, 7.40, 11.215 (`l`/`i` kept), 8.13, 16.127, 8.89, 8.159, 14.393, 1.103, 2.353, 11.156, 2.455, 23.205, 1.53, 3.360, 20.66.
  - Odyssey: 7.241, 24.10 and Iliad 16.185 (ἀκάκητα "Akakêta" / "the Harmless"), Odyssey 19.540 (αἰθέρα δῖαν "the heavenly air").
  - Hesiod: 45, 46, 110, 111, 119, 149–152 (= packet; 671/673 `l`/`i` identical to hesiod-002, 672 changed only for πᾶσιν ὁμῶς), 498, 516, 518, 542, 610.
  - House rows checked: ἐπιφροσύνη, ἀμείλικτος, ἀμέγαρτος, ἀάπτους, δυσηλεγής, ἠλίβατος, σμερδαλέος, δοῦπος, προφρονέως, ἠύκομος, ἀλαλητός, δαιμόνιε, ἐνοπή, ἰαχή, κρυερός, ἄσπετος, στιβαρός, θυμαλγής, πραπίδες.
- **Quotation marks and `mark`:** Zeus' speech runs 644–653 (“ on 644, ” on 653, `mark` "Zeus speaks"), and Cottus' runs 655–663 (“ on 655, ” on 663, `mark` "Cottus answers"). No speech runs in from hesiod-006 (it ends in narrative at 612) or out to hesiod-008.
- **Misprints:** I scanned all 100 lines by hand for breathings, accents and iota subscripts. Apart from 644 and 667 (above), I found none. 701 οὔασι before ὄσσαν without movable ν is a hiatus, not a misprint. The † at 659 is the edition's own crux, and the note explains it.

### Drafter's flagged doubts

- **686 ξύνισαν:** kept. The form can only be the imperfect of ξύνειμι (εἶμι), ξυν- + ἴσαν "they went", like ξυνιόντων at 705. The aorist of ξυνίημι would be ξύνεσαν. The `l` departure from the Iliad's "brought themselves together" (14.393) is right, and `i` keeps the Iliad's "met". **For the glosser / pass 2:** the seeded glossary entry for ξύνισαν (hesiod-glossary.json) gives only ξυνίημι, aor. 3 pl. Entries are only broadened, so it needs a `__broaden__` adding the ξύνειμι (εἶμι) imperfect reading. The run should also record in QUESTIONS.md that the Iliad's shipped `l` at 14.393 and that seeded entry take the form from ξυνίημι.
- **655 Δαιμόνι’ "Strange one":** kept. The table gives "Strange man", with a note glossing it as "strange one", and the word is said here to a god; the note says the force is uncertain.
- **614 ἀκάκητα:** kept. "Akakêta" / "the Harmless" are the tables' renderings (Od. 24.10, Il. 16.185), and the note says the meaning is not known. Only `i` was rebuilt (above).
- **701 ὄσσα "the sound":** kept. There is no speaker, and the note sends the reader to the Muses' "voice" (10, 43).
- **639 παρέσχεθεν:** subject Zeus kept; the alternative in the note is corrected (above).
- **636 δέκα πλείους ἐνιαυτούς:** kept. πλείους is the regular accusative plural of epic πλεῖος, and the note gives the comparative reading too.
- **617 πατήρ = Heaven:** kept, since it fits 154–158 and 644 ("children of Earth and Heaven"). The note says "taken to be".
- **687–688 μένος "fury":** kept. It is right beside μένεος … πλῆντο φρένες (Iliad 1.103 `l` "filled with fury"), and βίη keeps "might" in 689.
- **706 ἐσφαράγιζον:** kept. The note says the sense is not certain, and the tmesis σὺν … "made roar together" is a fair literal reading.
- **New renderings:** ὄτοβος "tumult", συνωχαδόν "without a break", φερέσβιος "life-bearing" and ἔνοσις "quaking" are all kept. None is reserved in the tables. ἴκταρ was changed (above).

### Scansion (packet flags)

The packet flags no lines, so I added no note sentence.

### Considered and refused

| line | finding | why refused |
|---|---|---|
| 685 | οὐρανὸν ἀστερόεντα: the Iliad table keeps "the starry sky" for the accusative formula (15.371, Odyssey too) | the Hesiod conventions make οὐρανός as the place "heaven" in lower case (hesiod-001 row), and hesiod-002/004/006 follow that; "the starry heaven" kept |
| 679 / 702 | οὐρανὸς εὐρύς "the wide heaven" at 679 but Οὐρανὸς εὐρύς "broad Heaven" at 702: inconsistent? | no: the sky is "the wide heaven" (hesiod-002 at 110, hesiod-004 at 373, hesiod-006 at 517), and the god is "broad Heaven" (hesiod-001 at 45). The note at 700 cites 45 |
| 681 | ἔνοσις "quaking" is also the word in a published version's sentence | the word is the plain sense and is not reserved. The sentence shape was rebuilt instead (above), which is enough |
| 636 | `i` "continuously … ten full years" is still near a published version's "continually … ten full years" | both words are fixed: "continuously" is συνεχέως's rendering in `l`, and "ten full years" is the chosen reading of πλείους |
| 644 | "splendid children of Earth and Heaven" in `i` is near a published version's "bright children of Earth and Heaven" | ἀγλαὰ τέκνα keeps the Iliad's shipped "splendid children" (2.871), and the second line is a shipped Iliad line |
| 649 | `i` opens "Now you must show": "Now" is not in the Greek (δέ) | the hortatory imperative needs some English marker, and the change of addressee from "we" to "you" is clear; kept as style |
| 656 | τοι "a dative of the possessor": it could also be an ethic dative or the particle | possessor fits περὶ … πραπίδες best and the English follows it; kept |
| 662 | ῥυσόμεθα could also be an aorist subjunctive with a short vowel | the future fits the promise; not worth a sentence |
| 703 | `l` "would have risen" but `i` "would rise" | κε with the pluperfect is a past potential that English can give either way; the note explains it. Kept |
| 659 | the note's guess at why the † stands ("a second δέ cannot stand…") is speculative | it says "probably" and does not change the reading; kept |
| about | checked for remembered English | no published version's sentence found; unchanged |

## Pass 2

Reviewer, pass 2, hesiod-007. I checked every entry of `gloss.json` against the line(s) where its form stands, every `__broaden__` against `known-forms.json`, and the existing entries for all 394 of this part's known forms. I then made a second pass over `units.json`, covering labels, cross-references, Greek → `l`, `l` ↔ `i` and speech marks. I re-read and kept pass 1's changes, and spot-checked its new cross-references (Iliad 2.276, 20.57) in the published parts. I made the edits by script, and `t`, `ln`, `l`, `i`, `p`, `v` and `mark` are untouched. I then checked by script that `l` line counts still equal `t`, that the gloss keys equal `novel-forms.json` (plus `__broaden__`), that new entries are under 230 characters with no ASCII quotation marks, and that every broadened entry keeps its old entry whole. `build_hesiod.py` has no dry-run, so it was not run.

### Changes: units.json and new-renderings.md

| line | field | severity | what was wrong | what was done |
|---|---|---|---|---|
| 696 | n | minor | θερμὸς ἀυτμή, a masculine ending with a feminine noun, was left unexplained. The reader needs it, and the glossary now says it | one sentence added: "θερμός ‘hot’ has the masculine ending but goes with the feminine ἀυτμή, as if it were an adjective of two endings." |
| 655 | n | minor | "πιφαύσκεαι, present of πιφαύσκω … with the epic second-person ending -εαι" hid that the form is middle | "present middle of πιφαύσκω" |
| new-renderings, Th. 703 row | i | minor | πίλνατο `i` "were drawing close together", but `i` (pass 1) has "were closing in on each other" | row corrected |
| new-renderings, Th. 705 row | i | minor | `i` "So great was the crash that arose …", but `i` (pass 1) has "Such was the crash that arose …" | row corrected |
| new-renderings, Th. 678 row | i | style | περίαχε `i` "rang round", but `i` (pass 1) has "rang dreadfully all round" | "rang … all round" |

### Changes: gloss.json

| form | severity | what was wrong | what was done |
|---|---|---|---|
| παρέσχεθεν | major | "aor. 3 pl. act. … ’they supplied’": a 3 pl. active of the σχεθ- aorist would be -σχεθον, as pass 1 found. The note reads 3 sg. (Zeus) or aor. pass. 3 pl. | "aor. 3 sg. act. from the lengthened stem σχεθ- (ἔσχεθον), ν-movable (= Attic παρέσχε): ’he provided’ · or aor. 3 pl. pass., epic -θεν (= Attic παρεσχέθησαν): ’were provided’" |
| ἐρέβευσφιν | major | "neut. gen. sg. with epic -φιν": a -φι form is not a genitive (pass 1's correction to the note) | "form with the old case-ending -φι(ν) (stem Ἐρεβεσ-, -ευ- lengthened), with genitive force, of separation: ’out of Erebus’" |
| ἐσφαράγιζον | major | intransitive "burst, crackle, roar … ’were roaring’", against the note and `l` ("made to roar", with ἔνοσιν, κονίην … as objects) | "make roar, make crackle (rare; sense uncertain; cf. σφαραγέομαι ’crackle, hiss’); impf. 3 pl. act., augmented, transitive: ’made roar’" |
| θερμὸς | minor | "masc. nom. sg., agreeing (irregularly) with fem. ἀυτμή": it cannot be masculine and agree with a feminine noun, and the entry was pinned to the line | "nom. sg., masc. ending, also used with a fem. noun as if of two endings (θερμὸς ἀυτμή ’the hot blast’)" |
| περίαχε | minor | "aor. 3 sg." against the note's "imperfect", and "accent thrown back from the preverb" is false: περιΐαχε would carry the same recessive accent | "impf. 3 sg. (sometimes taken as aor.), unaugmented, περι- + ἴαχε with one ι (= περιΐαχε): ’rang round’". "Sometimes taken as aor." is there because the shipped ἴαχε entry calls it an aorist |
| ποτέοντο | minor | lemma ποτάομαι with "-έοντο" called epic, against the note's ποτέομαι | "ποτέομαι (= ποτάομαι) … unaugmented, epic uncontracted (= Attic ἐποτῶντο)" |
| βριάρεῳ | minor | "epic -εῳ (= Attic -ῳ)": -ε- belongs to the stem, as in the Attic declension; "after ὠδύσσατο" was pinned to the line | "masc. dat. sg. (declined like νεώς, dat. -εῳ)" |
| τιτῆσιν | minor | "short epic -ῆσιν (= -ήνεσσιν …)" | "Ionic -ῆσιν (beside epic Τιτήνεσσιν; = Attic Τιτᾶσι)" |
| ἐκγενόμεσθα | minor | given as "= Attic ἐξεγενόμεθα" without saying that the form is unaugmented | "unaugmented" added |
| ἀγώμενος | style | no Attic form named for the participle | "(= Attic ἀγάμενος)"; the meanings regrouped "wonder at, be awed by; resent, begrudge" |
| γύῃ | style | "epic -ῃ": Attic has the same form | removed |
| τιτήνεσσι | style | "’against the Titans’" was pinned to 674 | removed |
| συνεχέως · συνωχαδόν | style | συνεχέως had "without a break", which new-renderings keeps for συνωχαδόν, and συνωχαδόν lacked it | συνεχέως "’continuously’"; συνωχαδόν "without a break, in close succession (rare; exact sense uncertain …)" |
| ἴκταρ | style | "close by, hard by", the `l` the draft had before pass 1 | "close, close by; of things in a series, ’close on one another’ (rare)" |
| φερέσβιος · φραδμοσύνῃσιν · ῥυσόμεθα | style | the meanings did not include the note's and `l`'s words ("life-bearing", "shrewdness", "guard") | added first |
| ἔγεντο · ἐπέστενε | style | "(= ἐγένετο)" did not say Attic; ἐπέστενε had no voice and did not say how it is augmented | "(= Attic ἐγένετο)"; "impf. 3 sg. act., augmented after the preverb" |
| φαίνετε | style | the indicative has the same form | "· also pres. indic. 2 pl. act. (same form)" |
| ἀμφὶ (broaden) | minor | the new reading "prep. + dat. … ’amid fire’" contradicts the note ("ἀμφί ‘all around’, an adverb, twice") and `l`. The old entry's "adv." already covers both places | broadening removed |
| ὡς (broaden) | minor | the second added reading, "ὡς + indic., temporal: ’when’", repeats the old entry's "also temporal, ’when’" | removed; ὡς πρῶτα "as soon as" kept |
| πλείους (broaden) | minor | added "’(ten) more (years)’", the comparative, which the note, `l` and `i` do not take ("ten full years", epic πλεῖος) | "· also πλεῖος (epic, = Attic πλέως) — full; masc. acc. pl. (δέκα πλείους ἐνιαυτούς ’ten full years’), though the comparative ’more (than ten)’ is also read" |
| τινάσσετο (broaden) | minor | "impf. 3 sg. pass. … ’was shaken’" is the draft's sense, which pass 1 changed to "shook" | "· also impf. 3 sg. mid./pass., of a mountain: ’shook’" |
| ἀφίκεσθε (broaden) | minor | "unaugmented": the augment of ἱκ- only lengthens the ι, so it cannot be seen in the spelling | "aor. indic. 2 pl. mid." |
| δῖαν · κάρτος · βουλῇ (broaden) | style | the quoted English differs from the note and `l`: "’bright sky’" for "the heavenly air", "’might’" for "strength", "’with (prudent) counsel’" for "thoughtful planning" | "’the heavenly air’", "’strength’", "’with (thoughtful) planning’ (ἐπίφρονι βουλῇ)" |
| ξύνισαν (new broaden) | major | the seeded entry has only "ξυνίημι … aor. 3 pl.", but the note (rightly, pass 1) reads the imperfect of ξύνειμι (εἶμι) | old entry whole + " · also ξύνειμι (εἶμι, = Attic σύνειμι) — come together, meet; impf. 3 pl., epic ξυν- for συν- (= Attic συνῇσαν): ’they came together’" |
| ἔφαινον (new broaden) | minor | the old entry has only "’were granting (the birth of)’" and a potential use, which would mislead at 677 | + " · also impf. 3 pl. act., ’showed, displayed’ (ἔργον ἔφαινον ’showed the work’)" |
| αἰπεῖα (new broaden) | minor | the old entry is "agreeing with κολώνη" only, and here the word is of a sound (the note says so) | + " · also fem. nom. sg., of a sound: ’steep, high’ (αἰπεῖα ἰωή ’the steep roar’)" |
| ἀντίον (new broaden) | minor | the old entry has "+ gen." only, but the note says it takes the dative ἀλλήλοισι | + " · also + dat.: ’against’ (ἀντίον ἀλλήλοισι ’against one another’)" |
| θεσπέσιον (new broaden) | minor | the old entry is masc. acc. / neut. acc., and here the form is neut. nom. with καῦμα | + " · also neut. nom. sg., agreeing with καῦμα: ’wondrous’" |
| ἄμφεπε (new broaden) | minor | the old entry "busy oneself about, tend, play about" does not cover the blast encompassing the Titans (note: "go round, encompass") | + " · also of fire or heat: ’encompassed, enveloped’" |
| ἐξαῦτις (new broaden) | minor | the old entry has "again" only, but the note at 654 says it marks the reply, "in return" (`l`/`i`) | + " · also of a reply: ’in return’" |
| ὄσσαν (new broaden) | minor | the old entry "voice, rumour, report (personified, from Zeus)", but the note gives "the sound" of the battle | + " · also acc. sg., of any sound: ’sound’" |
| μέγεθος (new broaden) | minor | the old entry gives "after ἐς" and the accusative of respect, but here it is an object of ἀγώμενος (the note's "three objects") | + " · also neut. acc. sg., object: ’size’ (εἶδος καὶ μέγεθος ’form and size’)" |
| ἅπαντα (new broaden) | style | every old reading agrees with a noun, but here it stands alone as the object of κατέλεξε | + " · also neut. acc. pl. as a noun: ’everything’" |
| κῆλα (new broaden) | style | the old entry has "neut. nom. pl." only, but here it is accusative in apposition to βροντήν … κεραυνόν | + " · also neut. acc. pl., in apposition: ’shafts’" |
| ῥιπῇ (new broaden) | style | the old entry has "of means: ’by the onset’" only, but here it stands with ὕπ’ after it, "under the rush" | + " · also fem. dat. sg. with ὑπό after it: ’under the rush’ (ῥιπῇ ὕπ’)" |

Glosser's doubts checked: κεκλομένων is right, a reduplicated aor. part. agreeing with ἀμφοτέρων, and matches the shipped κεκλόμενος / κεκλόμενοι. ἀγώμενος is right apart from the Attic form, added above. The rest are fixed above. All other new entries were checked against their lines and found right. The other broadenings (ἀκάκητα, εἰ, εἴσατο, ἀστεροπῇ, πολέμου, τοῦ, ἠύκομος, ἐνηέος, ἶσον, ἄσπετος, ἄπλητος, ἀμέγαρτον, μαρνάμεθ, στεροπῆς, δεσμῶν, ὑπέροπλον) keep the old entry whole and add a reading the old one lacks. Misprints: κέκλυτε, μευ and θήλειαι are all existing known keys with correct entries, so the misprints at 644 and 667 create no novel key. As with no other misprint key, nothing is added (the ἀλίη, χρυσαωρ and εσπερίδων precedent applies only to novel keys).

### Considered and refused (pass 2)

| place | finding | why refused |
|---|---|---|
| πολέμου (broaden) | "after ἐλιλαίετο" may be unneeded, since the old entry already has "after ἔραται" and "after ἐσσυμένους" for the genitive of desire | the old entry lists each governing verb, and this one is new; it is harmless, so kept |
| εὐνηθεῖσα (known) | the entry's lemma is εὐνάζω, but the note (rightly) has εὐνάω (aor. pass. εὐνήθην) | the parse and meaning are right, and an entry is only broadened, never rewritten; not a reading the part lacks |
| ἀνεφαίνετο (known) | the entry has mid. "’was coming into view’", but the note has the passive of ἀναφαίνω, "was shown forth" | the same form, and "appear" ≈ "be shown forth"; not misleading |
| ὑψηλῆς, ἑὸν, εἶδος (known) | pinned to other nouns (Ἴδης, δῶμα …) | the parse and meaning are right for this part |
| broadened entries over 230 characters (δῖαν, εἰ, εἴσατο, ὡς, πολέμου, βουλῇ, τοῦ, ἶσον …) | length | the old entries alone are that long; the limit is for new entries (hesiod-006 precedent) |
| 681 n | "ἔνοσις, the noun of ἐνοσίχθων" is loose wording, since ἐνοσίχθων is built from it | the meaning is clear; style only, not changed |
| 659 n | the guess at the † | pass 1's reason stands |

Counts (pass 2): major 4 · minor 23 · style 19 (46 changes: 5 in units.json / new-renderings.md (minor 4, style 1), 41 in gloss.json (major 4, minor 19, style 18), of which 12 are new broadenings and 2 are broadenings removed or cut); refused 7.

For QUESTIONS.md (pass 1 already asked for both; still open): (1) ξύνισαν: the Iliad's shipped `l` at 14.393 and the seeded glossary entry take the form from ξυνίημι, but it is the imperfect of ξύνειμι (εἶμι). It is now broadened here, and the Iliad part is not touched. (2) The misprints κέκλυτε μευ (644) and θήλειαι τε (667), where an enclitic accent is missing, are noted in the units, and no glossary keys are affected.
