# meditations-018 — review (6.43–59), passes 1 and 2: units only

This is an adversarial review under runbook §2. Files read: runbook.md, conventions.md (the house table),
README rule 5b, QUESTIONS.md, packet.md, units.json, new-renderings.md, and 016's review as the model. Published
001–016 were searched only to check cross-references and earlier renderings, and the archived source only to look
for misprints. No translation was opened. Memory of known English versions was used only as a red-flag filter on
`i`.

All edits were made by script (/tmp/mr017/edit.py, pass1_018.py, pass1b.py, pass2.py). Each run asserted that
`t` was unchanged against the drafter's file (46 units). The units still tile the packet's 17 blocks exactly, and
the source sha matches parts.json. The file format is kept (indent 1, no trailing newline). No gloss.json exists
yet. Unit numbers are 0-based indices into `sentences`.

Severity: **major** = wrong sense, a false claim that misleads, or a distinctive echo of a known translation.
**minor** = an inexact label, cross-reference or agreement, or a house-rule slip. **style** = everything else.

## Pass 1: notes, Greek → l, l ↔ i, remembered English

| # | Chapter (unit) | Field | Sev. | What was wrong | Done |
|---|---|---|---|---|---|
| 1 | 6.44 (2) | i | minor | The drafter flagged this chapter as close to remembered English. "made their plans … planned well" also lost `l`'s "take counsel", which the chapter repeats five times | "If the gods took counsel about me and about what had to befall me, their counsel was good;" |
| 2 | 6.44 (3) | i | **major** | "a god without forethought is not easy even to imagine" is near-verbatim with a well-known older version | "for a god who takes no counsel is not easy even to conceive of; and what cause could have moved them to do me harm?" (ἐπινοῆσαι 'conceive', ἔμελλον ὁρμᾶν) |
| 3 | 6.44 (4) | i | minor | `i` "would … have gained" contradicted the note: "the aorist without ἄν puts the case bluntly" | "For what gain was there in it for them, or for the common good that they care for most?" |
| 4 | 6.44 (5) | i | style | "made no plans … planned": kept in line with #1 | "But if they took no counsel about me in particular, they certainly took counsel about the common good; …" |
| 5 | 6.44 (6) | i | minor | παρ’ ἕκαστα is 'on each occasion' (so the note), not "one by one" | "all the other things we do on every occasion as to gods …" |
| 6 | 6.44 (9) | n | **major** | False fact: Marcus did not take the name Antoninus "on his adoption by Antoninus Pius". As Caesar he was M. Aelius Aurelius Verus. He became M. Aurelius Antoninus at his accession in 161 | "…Marcus Aurelius Antoninus, the name of his adoptive father, Antoninus Pius, which he took on at his accession." |
| 7 | 6.45 (12) | i | minor | "you will also see this, as a general rule …" has the shape of a known version | "But watch closely and you will see this too, as a rule: what benefits a human being benefits other human beings as well." |
| 8 | 6.46 (14) | i | minor | "so it is to go through the whole of life" is unclear English, and its close echoes a known version | "this is what you undergo over the whole of life as well;" (the statement reading, as the note says) |
| 9 | 6.46 (15) | i | minor | "everything, up and down, is the same and comes from the same things" is close to a known version | "for it is all the same, whichever way you turn it, and made of the same things." (the note's own gloss of ἄνω κάτω) |
| 10 | 6.47 (17) | l | minor | `l` "so as to bring this down" makes κατιέναι transitive. It is from κάτειμι, 'come down', with τοῦτο as subject (so the note) | "so that this comes-down as far as" |
| 11 | 6.47 (17) | n | minor | Factual claim: "Philistion … not otherwise known". A writer of mimes named Philistion is well known. The identification here is uncertain and should be called so | "Who Philistion, Phoebus and Origanion were cannot be made out (a well-known writer of mimes was called Philistion, but nothing ties him to this place); …" |
| 12 | 6.47 (18) | i | style | "heroes of old … generals … after them" | "so many heroes in earlier times, so many generals and tyrants in later ones;" |
| 13 | 6.47 (20) | i | style | "Keep in mind of all of them that …" is not English. "so terrible" added "so", where the Greek has οὖν | "Of all these, keep in mind … What then is terrible in that for them?" |
| 14 | 6.48 (23) | i | minor | "those who live with us" adds "us", and it is a known version's phrase | "…in the characters of the people you live among, crowding in together as thickly as may be." |
| 15 | 6.48 (24) | i | style | The -τέον 'must' and καί were flattened | "That is why you must keep them ready at hand." |
| 16 | 6.49 (25) | i | minor | "at weighing so many pounds and not three hundred" is near-verbatim with a modern version | "Surely you do not chafe at being a man of so many pounds, and not of three hundred?" (μήτι; genitive of measure) |
| 17 | 6.49 (27) | i | minor | "so be content with your share of time" adds an imperative the Greek lacks (στέργεις is understood, indicative), and its wording matches a known version | "…so too with your time." |
| 18 | 6.50 (28) | i | minor | "act even against their will when … points that way" has a known version's shape | "Try to persuade them; but when the reason of justice leads that way, act even without their consent." (λόγος: house "reason") |
| 19 | 6.50 (29) | i | minor | House clash: "contentment" is the house `i` for εὐθυμία. τὸ εὐάρεστον is acceptance (the note's word) | "change course to acceptance and freedom from pain" |
| 20 | 6.50 (30) | i | minor | "always carried a reservation": "always" is not in the Greek | "your impulse was made with a reservation" |
| 21 | 6.50 (31) | i | style | "just this kind" overstates τοιᾶσδέ τινος, which the note says τινος softens | "For an impulse of some such kind." |
| 22 | 6.52 (34) | i | **major** | "things in themselves have no power by nature to produce our judgments" is near-verbatim with a well-known version | Rebuilt from φύσιν ποιητικήν: "It is open to you to judge nothing about this and not be troubled in your soul; for the things themselves are not of a nature to produce our judgments." (ὑπολαμβάνω, house `i` "suppose, judge") |
| 23 | 6.52 (34) | n | style | "the note does not say what" read as if it meant this unit's note | "Marcus does not say what" |
| 24 | 6.52 (34) | n | style | The note's gloss "form no opinion" was left behind by #22 | "judge nothing at all" |
| 25 | 6.53 (35) | i | **major** | "Train yourself to attend to … as far as you can, enter into the soul of the one who is speaking" has the frame of a well-known modern version | "Make it your habit to be wholly with what another man is saying, letting nothing of it slip; and as far as may be, get inside the soul of the one speaking." |
| 26 | 6.55 (37) | n | minor | Overclaim: "προσεῖχον could also be 'they would attend', but the sentence then does not run". The third-person reading does run. The real ground is ἄλλῳ τινὶ … ἤ | "…but ἄλλῳ τινὶ … ἤ, 'to anything other than', runs most naturally on into ἢ πῶς and the first person ἐνεργοίην." |
| 27 | 6.56 (38) | i | minor | "came into the world with me have already left it" is close to a known version | "How many who entered the world along with me have already gone away!" (εἰσ- / ἀπ-, as the note says) |
| 28 | 6.57 (39) | i | minor | "honey tastes bitter", "mad dog" and "a lovely thing" echo a known version. φαίνεται is 'appears' (not 'tastes'). λυσσόδηκτος names no dog. Of things, καλός is house "beautiful" | "To the jaundiced, honey seems bitter; to someone bitten by a rabid animal, water is frightening; to small children, a little ball seems beautiful." |
| 29 | 6.57 (39) | n | style | "here 'lovely'" no longer matched `i` | Cut |
| 30 | 6.57 (41) | i | minor | καί was rendered "or", and "mad dog" (see #28) | "…and venom over someone bitten by a rabid animal?" |
| 31 | 6.58 (42, 43) | i | **major** | Drafter-flagged. Both halves kept the exact frame of a well-known older version ("No one will prevent you from living … nothing will happen to you against …") | "No one will hinder your living by the reason of your own nature;" / "nothing contrary to the reason of the common nature will befall you." (κωλύω 'hinder', as the note says; συμβαίνω 'befall', the house τὰ συμβαίνοντα) |
| 32 | 6.59 (45) | i | **major** | "How soon … will cover everything, and how much it has covered already" is near-verbatim with a modern version. "how much" also disagreed with `l` "how-many" (ὅσα, plural) | "How quickly endless time will cover all things over, and how many it has covered already!" |
| 33 | new-renderings.md | τὸ κοινόν | minor | The row said τὰ κοινά is "the common good" "by the house row". The house row gives `i` "public affairs" / "the public good" | The row now says τὰ κοινά keeps the house `l` and takes `i` "the common good" rather than "the public good", since the gods' care for the whole is meant, not the Roman state |
| 34 | new-renderings.md | κρίσις | minor | The row did not say that 006 (3.6) published κρίσις as "judgment" in both layers | Added "006 (3.6) has `l` and `i` "judgment", published before this row" |
| 35 | 6.43, 6.44, 6.51 (0, 8, 33) | l, i | style | ASCII apostrophes inside words | ’ |

Pass 1: **6 major, 20 minor, 9 style** (35 changes: 33 in units.json, 2 in new-renderings.md).

### Special points: checked
- **Factual claims in 6.43.** Asclepius is the god of healing. Καρποφόρος, 'Fruit-Bearer', is a cult title of
  Demeter (and of Kore). "Most often to Demeter" is right. Kept.
- **Factual claims in 6.47.** Eudoxus of Cnidus (4th c. BC), Hipparchus (2nd c. BC), Archimedes (3rd c. BC),
  Menippus of Gadara (3rd c. BC, Cynic satirist), Heraclitus and Pythagoras (6th or early 5th c.), and Socrates
  (d. 399) are all right. Philistion is fixed (#11).
- **6.44 (flagged).** It was rebuilt where the echo was real (#1–2). The Rome / world sentence (unit 9) keeps
  Marcus's order (city and fatherland first, then ὡς μέν … ὡς δέ). It shares no distinctive wording, so it was
  kept.
- **6.58 (flagged).** Rebuilt (#31).
- **6.47, 6.48, 6.51, 6.54 (asked).** 6.47's "Here one thing is of great worth: …" is the bare Greek (ἓν ὧδε
  πολλοῦ ἄξιον), and its second half is the drafter's own. Kept. 6.48 was changed only in unit 23 (#14). 6.51
  ("supposes his own good lies in what others do; … in what he undergoes; … in what he himself does") shares no
  wording with the versions that come to mind. Kept. 6.54 "If a thing does not benefit the swarm, it does not
  benefit the bee either" avoids the proverbial "What is not good for the hive …". Kept.
- **Misprints.** None were found in 6.43–59. ὥρμας (6.50) is the regular imperfect 2nd singular of ὁρμάω. ἤρκει
  (6.45) is the idiomatic imperfect without ἄν. τοσῶνδέ τινων (6.49) takes the enclitic accent correctly.
- **New rendering ὁμοίωμα** "likeness" clashes with no row. Accepted.

### Cross-references checked
6.44 πράσσω, cited from 6.50 (unit 28) ✓. 6.44 ἀσπάζομαι / στέργω against the house rows ✓. τὰ μέσα house row
(unit 13) ✓. τὸ συμφέρον, two house rows ✓. ὑπεξαίρεσις house row (unit 30) ✓. ἐνέργεια / πεῖσις house row
(unit 33) ✓. δυσχεραίνω "chafe" (unit 25) ✓. αἰών "endless time" (unit 45) ✓. 6.42 συνεργέω (new row in 017) ✓.

### Findings considered and refused
- 6.43 (0) i "Does the sun claim …?" drops μήτι's 'surely not'. The question is plainly rhetorical in English, and
  `l` keeps "Surely … not". Kept.
- 6.46 (16) i "How long, then?" and 6.57 (40) "Why, then, am I angry?" coincide with every version, but they are
  the bare Greek in two and four words. Kept.
- 6.44 (6) n: ἤ 'or else'. Some would read the aside differently, but the note's reading is standard. Kept.
- 6.45 (11) n: ἤρκει without ἄν is called "the idiom for what would have sufficed". This is right (the imperfect
  of verbs of sufficiency and obligation without ἄν). Kept.
- 6.49 (25) n: λίτρα is "about a third of a kilogram". The Roman pound is c. 327 g. Kept.
- 6.50 (32) n: the sense is hedged as uncertain. That is right for ἐφ’ οἷς προήχθημεν, ταῦτα γίνεται. Kept.
- 6.51 (33) i "what he undergoes" for πεῖσις, where the house `i` is "being acted upon". This is the natural
  English in a three-part contrast, `l` keeps the house term, and the note explains it. Kept.
- 6.55 (37) i: the first-person reading is kept, with the note now giving the ground (#26).

## Pass 2: units.json re-read in full

| # | Chapter (unit) | Field | Sev. | What was wrong | Done |
|---|---|---|---|---|---|
| 36 | 6.55 (37) | n | style | Pass 1's sentence repeated the gloss "ἄλλῳ τινὶ … ἤ, 'to anything other than'" that followed it | The duplicate was removed |

Pass 2: **0 major, 0 minor, 1 style** (1 change). Every pass-1 edit was re-read in place, notes against `l`/`i`.
`t` was re-asserted identical (46 units), and the units tile the packet. Every note is 32–101 words. There is no
`\n` in `i`, and no translator is named.

## Totals
- Pass 1: 6 major, 20 minor, 9 style (35).
- Pass 2: 0 major, 0 minor, 1 style (1).
- gloss.json: not yet written, so not checked.

## Pass 2 — glossary

Checked against conventions.md "Glossary entries" and runbook §2. All 150 new entries in `gloss.json` were checked
against every occurrence of the form in the units of 017 and 018. All known forms used here were checked against
all their occurrences. Every `__broaden__` starts with the current published entry exactly. Shape, ’-only and the
230-character limit hold for every new entry. Edits by script (/tmp/mgc017/fix.py), with assertions; `t` untouched.

| Form | What was wrong | Done |
|---|---|---|
| ἀντωνίνῳ | "Marcus’s adoptive father": wrong at 6.44, where ὡς Ἀντωνίνῳ μοι is Marcus himself, and it contradicted the note | "Antoninus Pius, and after him Marcus himself (M. Aurelius Antoninus)" |
| ἐνίστηται | labelled "pres. mid. subj."; the form is indicative (subj. ἐνιστῆται) | "pres. mid. indic. 3 sg. (the subj. would be ἐνιστῆται; later Greek has ἐάν + indic.)" |
| φιλιστίωνος, φοίβου, ὀριγανίωνος | "a man long dead, in a list of the dead": tied to this one passage | general: a man’s name (Philistion the mime-writer noted; Φοῖβος also Apollo’s title) |
| προσεῖχον | meaning given only with νοῦν; here + dat. without it | "(sc. τὸν νοῦν) attend to, heed (+ dat.); impf. act. 1 sg. or 3 pl." (the note's reading, 1 sg., kept first) |
| προσίσταταί | "stand by, press on, beset, vex" missed the sense here and in the note (sticks in the stomach, disgusts); enclitic accent not explained | corrected |
| βουλεύεσθαι, βουλεύονται | called deponent; βουλεύω has an active (and ἐβουλεύσαντο is glossed under it) | "βουλεύω — take counsel; mid. …; pres. mid." |
| καρποφόρου | badly formed parse ("as epithet of Demeter, fem. gen. sg.") | "ἡ Καρποφόρος … cult title of a goddess, most often Demeter; gen. sg." (as the note) |
| κατιέναι | "(also reaches down to)" was a stray gloss | "of a list or line, come down to (μέχρι + gen.)" |
| τοσῶνδέ, τοσῶνδε | inconsistent genders; enclitic accent not explained | both "masc./fem./neut. gen. pl."; accent from τινων |
| τοιᾶσδέ, ἀφώρισταί | enclitic accent not explained / not in the house wording | "accent from the following enclitic …" |
| ἐμπλέουσι, ἰκτεριῶσι | homograph pres. 3 pl. missing | added after " · " |
| ἰὸς | homograph ἰός 'arrow' missing | added |
| ῥώμη | key is lowercased, so ῥώμη 'strength' is a genuine homograph | added |

Broadened: ἐπὶ (ἐπὶ τούτοις, 'besides these', 6.47), μέσων (τὰ μέσα, the Stoic in-betweens, 6.45; the entry had
only 'middle'), παρ (παρ’ ἕκαστα, 'on each occasion', 6.44), περί (the entry had + acc. only; περί γε τῶν κοινῶν
is + gen., 6.44).

Checked and left as they are: the glosser's 10 broadens (κωλύσει, πικρὸν, ῥᾴδιον, ἄξιον, αὐτῶν, καθ, κακῶς,
τυγχάνεις, ἐφ, κατ), all correct. κατ now carries the same combined entry as 017's broaden (κατ’ ἰδίαν + ἄλλος κατ’ ἄλλο), so
the 018 build's containment check passes after 017 is published. The names Eudoxus, Hipparchus, Archimedes, Menippus and Pythagoras are right.

Note fixed (units.json, by script): 6.44 (unit 29). The note called ἐνίστηται "the subjunctive", which is false of
this form. It now says that the form is the present indicative, that the subjunctive would be ἐνιστῆται, and that
later Greek sometimes has ἐάν with the indicative. No other note contradicts the glossary.

Pass 2 glossary: 19 new entries corrected (13 rows), 4 broadens added, 1 note fixed.
