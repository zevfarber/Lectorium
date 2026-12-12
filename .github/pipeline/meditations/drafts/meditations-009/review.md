# meditations-009 — review (4.25–39), units only

Adversarial review per runbook §2, units only. gloss.json was not opened or touched; the glosser was still
writing it, and its check comes in a later pass. Read: runbook.md, conventions.md (house table), packet.md,
units.json, new-renderings.md, 008's review.md as the model, and the published 002–008 parts for cross-references
and rule-5b wording. No translation opened. Memory of translations was used only to flag possible echoes in `i`.
All edits to units.json were made by script (/tmp/mr009/edit1.py, edit2.py). `t` was asserted unchanged against a
copy taken before the first edit (46 units). File format kept as before (indent 1, no trailing newline). Unit
numbers are 0-based indices into `sentences`.

Severity: **major** = wrong sense, false claim, an uncorrected misprint left unexplained, or a distinctive echo of a
known translation. **minor** = inexact label, cross-reference or agreement, or a slip in a house rule. **style**.

## Pass 1: notes, Greek → l, l ↔ i, remembered English

| # | Chapter (unit) | Field | Sev. | What was wrong | Done |
|---|---|---|---|---|---|
| 1 | 4.36 (37) | n | major | The draft missed a rule-5b misprint. `t` prints πᾶν τὸ ὃν with a rough breathing (codepoint checked: OMICRON WITH DASIA AND VARIA). That is the relative pronoun, which cannot take the article. The sense needs the participle τὸ ὂν, 'what is', and the `l`/`i` and the note's own τοῦ … ἐσομένου already read it so. The note did not mention it | Note now opens "The print has τὸ ὃν, with a rough breathing, a misprint for τὸ ὂν, 'what is', the participle of εἰμί, and ἣ, a misprint for ἢ, 'or', both corrected here", with the reason for each, then "The Greek above is left as printed." `t` untouched |
| 2 | 4.37 (38) | n | minor | The rule-5b note lacked "The Greek above is left as printed" (house form, as in 002/008 and this part's 28 and 37). It also gave no reason, although ἅν does exist as the crasis of ἃ ἄν | Added: "ἅν would be ἃ ἄν run together, 'whatever', which has no place here. The Greek above is left as printed." |
| 3 | 4.25 (0) | i | minor | "suits you" is not χωρεῖ, which means 'goes, gets on' (the note says so). "just dealing" for πράξει δικαίᾳ makes a pun on "deals out" that the Greek does not have | "Try how the life of the good man goes with you as well: … content with his own just action and kindly disposition." |
| 4 | 4.26 (1) | i | minor | καί, 'too', was dropped (the l has "see these too") and "now" was added | "You have seen those things; look at these too." |
| 5 | 4.26 (3) | i | minor | "It is himself he wrongs" uses the transitive "wrong", which in this house belongs to ἀδικέω. The house rendering for ἁμαρτάνω is "do wrong" | "Someone does wrong? It is to himself he does wrong." |
| 6 | 4.26 (4) | l | minor | συγκαθείμαρτο is pluperfect and συνεκλώθετο imperfect (the note says both), but the l had a flat "was … -together" | "had been fated-together for you and was being spun-together all that befalls." |
| 7 | 4.26 (5) | i | style | The obligation in κερδαντέον was lost, and "make a profit of" is not idiomatic English | "the present must be turned to profit, with sound reasoning and with justice." |
| 8 | 4.29 (12) | n | minor | The note glossed τῷ νοερῷ ὄμματι 'in respect of the thinking eye', while the l has "with the thinking eye" | The note now matches the l: "'with the thinking eye', saying which eye is shut." |
| 9 | 4.29 (14) | n | minor | "ἐκείνη … is the subject … as of the aorist ἤνεγκεν": the subject of ἤνεγκεν is the relative ἥ | "is the subject of φέρει, 'bears', and the antecedent of ἥ, 'which', the subject of the aorist ἤνεγκεν, 'bore'" |
| 10 | 4.31 (18) | i | minor | "Love the small craft you learned, and find your rest in it" is the familiar shape of this often-quoted line. Also, the i ended in "." while the next unit's i begins in lower case ("and go through …"), because the Greek has · | Rebuilt from the Greek order, where the object comes first for emphasis (as the note says): "The small craft you learned: love it, and take your rest in it;" |
| 11 | 4.31 (19) | i | minor | "like a man who has handed over everything that is his": τὰ σεαυτοῦ is 'your own'. The l has "your own", and the house rule keeps the self-address as "you" | "and go through what is left of your life having entrusted to the gods, with your whole soul, everything that is yours, and making yourself no man’s tyrant and no man’s slave." |
| 12 | 4.32 (20) | n | minor | The case of ὑπατείας, βασιλείας was not given. With ἐπιθυμέω they are most naturally genitive singular, but the l/i make them plural | Added: "most likely genitive singular, the case ἐπιθυμέω usually takes; the English makes them plural, as the people are many." |
| 13 | 4.32 (20) | i | style | The i ended ";" but the next unit's i begins with a capital "Well" | Ended with "." |
| 14 | 4.32 (23) | i | style | The i ended ";" but the next unit's i begins with a capital "But above all" | Ended with "." |
| 15 | 4.33 (27) | n | minor | The note said "πάλαι … acts as an adjective". In fact the adverb qualifies συνήθεις, in the attributive position | "πάλαι, 'long ago', is an adverb qualifying συνήθεις inside the article-noun group: 'once customary'." |
| 16 | 4.33 (30) | n | minor | "printed here without the diaeresis of ἀΐστοι": the accent is wrong. Homer's form is ἄϊστος, and the printed form is plural (ἄιστοι), not ἄιστος | "ἄιστοι, 'unseen', is printed without the diaeresis of Homer's ἄϊστος; the accent on the α already shows that the ι is a separate syllable." |
| 17 | 4.34 (34) | i | minor | "let her spin you into whatever affairs she pleases" has the shape and wording of a well-known older version. The dative with συν- is 'together with', not 'into' | "and let her spin you in with whatever affairs she chooses." |
| 18 | 4.36 (37) | i | minor | φαντάζῃ was rendered "you think of", but the house rendering is "picture". "is the seed of" turns the anarthrous predicate σπέρμα into a definite one, and this famous sentence was running close to an older version's shape | "For in a sense everything that exists is a seed of what will come out of it; but you picture as seeds only what is sown in the earth or in a womb, …" |
| 19 | 4.39 (43) | i | style | "is being cut, burned, is festering and rotting": the English series broke its own pattern and drifted from the four parallel subjunctives. "keep still" did not match the note's 'keep quiet' | "is cut, burned, festering, rotting, still let the part that forms judgments about these things keep quiet;" |
| 20 | new-renderings.md | — | style | The δυσαρεστέω row did not say that 003 (2.2) already uses i "be displeased" for δυσχεραίνω, so the i layer does not keep the two verbs apart there. It also did not mention 004's δυσαρέστησις "discontent" | Annotated; rendering unchanged |

Pass 1: **1 major, 13 minor, 6 style** (20 changes: 19 field edits in units.json, 1 in new-renderings.md).

### Drafter's rule-5b corrections: checked
- **4.33 (28) Ἁντωνῖνος → Ἀντωνῖνος**: accepted. The name never has an aspirate. Ἁδριανός with a rough breathing in the
  same line is a normal Greek spelling of Hadrianus, and the note rightly leaves it alone. Opening wording is
  correct, `t` is as printed, and "the Greek above is left as printed" is present.
- **4.36 (37) ἣ → ἢ**: accepted. The relative cannot stand between γῆν and μήτραν, so the misprint is clear. The note
  now also covers τὸ ὃν (#1).
- **4.37 (38) ἃν → ἂν**: accepted. The misprint is clear in context (τοῦ βλαβῆναι ἂν, potential infinitive). The
  note was completed (#2).
- A codepoint scan of every rough-breathing ὃ/ἃ/ἣ in `t` found that the others (ὃ ἔμαθες, περὶ ὃ, ἣ καὶ σὲ, ὃ
  ἐπίσης, ὃ γὰρ) are true relatives.

### Other drafter's points checked and accepted
- ⟨καὶ τῷ παρὰ φύσιν⟩ (45) is explained where it stands, with the reason, and marked in `l`. The dash in 4.30
  (17) and the quotation marks in 4.33 (30) are explained. The space before ";" in 4.26 (4) is noted as the
  print's.
- Cross-references verified against published parts. τὰ ἐκ τῶν ὅλων ἀπονεμόμενα "as in 4.3" (007, 4.3 ✓). The
  world as a city "4.3, 4.4" (007 ✓). μέλαν ἦθος "as in 4.18" (008 ✓; i "dark character" matches 008's "dark
  characters"). ἰδιωτικός "as 007 (4.3)" (✓, "the layman’s way of thinking"). διάθεσις "temperament" and
  σωμάτιον "body" in 002 (1.17) (✓). Clotho "named in 4.34" (✓, within this part).
- Homer *Od.* 1.242 for ἄιστος ἄπυστος (Telemachus of Odysseus) ✓.
- Every other grammatical label was checked and is true of the form here: πείρασον, ἑώρακας, ἴδε, ἅπλωσον, μή +
  present imperative, συγκαθείμαρτο (plpf. pass.), συνεκλώθετο, κερδαντέον, ἀνειμένως < ἀνειμένος, διατεταγμένος,
  συμπεφυρμένος, the genitive absolutes in 4.27 and 4.29, ὁ μὴ γνωρίζων (generic μή), διὰ τοῦ δυσαρεστεῖν,
  φίλει/προσαναπαύου (present imperatives), ἐπιτετροφώς (τέτροφα as perfect of τρέπω), καθιστάς, ὄψει, οὐκοῦν
  (accent), μετάβηθι, τέθνηκε, κἀκεῖνος (crasis), κατενταθέντες, ἀνελύθησαν, ἀναπολητέον, ἀφέντας + 3 infinitives,
  τὸ μεμνῆσθαι, ἀποδυσπετήσεις, καταγίνῃ (subj.), προσῆκε (impf.), κατέχωσεν (gnomic aorist), λαμψάντων, ἅμα τῷ
  ἐκπνεῦσαι, οἷος + infinitive, διαψεύσασθαι, συνεπιδίδου, συννῆσαι, οἷστισι, θεώρει, ἐθίζου, τὸ … μεταβάλλειν,
  ἐσομένου, τεθνήξῃ (fut. pf.), τοῦ βλαβῆναι ἄν, διάβλεπε, ὑφίσταται, σοί ἐστι (possession), ὑπολαμβανέτω,
  κἄν + four present subjunctives, ἡσυχαζέτω, τουτέστι, κρινέτω, βιοῦντι serving both datives.

### Findings considered and refused (pass 1)
- 4.26 (2) i "Do not throw yourself into turmoil": the note's 'do not keep troubling' (habit) is not sharp in the
  English, but the i is good English and not wrong. Kept.
- 4.26 (4) i "spun into your thread": this adds the thread image, but συγκλώθω is literally spinning together and the
  note names Clotho. Kept.
- 4.27 (9) the "concessive" reading (all things distinct and dispersed *yet* in sympathy) is possible. The note
  already says how the three words hang together is not spelled out. Kept.
- 4.32 (23) "most likely the headings under which periods were recorded": an interpretation, but hedged. Kept.
- 4.32 (24) κενὰ σπωμένους: the note gives both voices, and `l`/`i` take the passive consistently. Kept.
- 4.32 (25) note "καθ’ ἑκάστην πρᾶξιν, 'in each action'" vs l "given to each action": not a contradiction. Kept.
- 4.33 (27) i "now need a glossary" vs the next unit's "words that need explaining": both are within γλώσσημα, and the
  variation is harmless. Kept.
- 4.35 (35) i "the one who remembers and the one remembered alike", where the note stresses the participles are
  neuter. English "the one who/the one" is as unmarked as English allows. The obvious neuter rendering ("that
  which remembers and that which is remembered") is a famous older version's wording. Kept.
- 4.36 (36) l follows an older version closely, but every word is forced by the Greek and `l` is a crib. The i is
  rebuilt ("nothing is so dear to the nature of the universe as …"). Kept.
- 4.37 (38) i: checked for echo. It is built clause by clause from the οὔτε-series. Kept.
- 4.38 (39) i takes καὶ τοὺς φρονίμους as 'the wise among them too'. The note gives both readings. Kept.
- 4.31 (19) "no man’s tyrant and no man’s slave" is the natural English for ἀνθρώπων μηδενὸς μήτε τύραννον μήτε
  δοῦλον, not a distinctive echo. Kept.
- 4.29 (11) and 4.33 (29), the γινόμενα/γίνεται spelling flags: these are second-century forms, flagged "the first few
  times" per conventions. Kept.

## Pass 2: units.json read again in full

All 46 units were re-read after the pass-1 edits, Greek → l → i. One further change:

| # | Chapter (unit) | Field | Sev. | What was wrong | Done |
|---|---|---|---|---|---|
| — | 4.26 (4) | l | minor | (Listed above as #6. It was found in this pass and applied by edit2.py) | — |

After the edits:
- The i chain reads as continuous prose across · boundaries.
- Every note is 27–96 words.
- No `\n` appears in `l`/`i`.
- `t` was re-asserted identical (46 units).
- No translator is named.
- Every rule-5b note opens "The print has X, a misprint for Y, corrected here" and says the Greek is left as
  printed.

Pass 2: no further changes beyond #6. The totals above include it.

## Totals
- Pass 1 + 2 (units and new-renderings): **1 major, 13 minor, 6 style** (20 changes).
- gloss.json: not reviewed here (later pass). That pass should check that ὃν and ἃν in this part are glossed with
  "printed for ὂν / ἂν" readings, as 008 did for ἣ.

## For the owner
1. Three new breathing misprints in this part, all unverified against Leopold's printed page: 4.33 Ἁντωνῖνος,
   4.36 τὸ ὃν, 4.37 ἃν. They are likely digitisation slips (a dasia for a psili), as 008's παῤ probably was. If
   the page has the right breathing, correct the source under rule 5 and re-pin 009.
2. Rule-5b scope: should a breathing misprint in a word glossed by form (ὃν, ἃν) also get a glossary reading
   saying it is a misprint? 008 did this for ἣ.

## Pass 2 — glossary

gloss.json read in full: 186 new forms and 14 `__broaden__` entries. Each parse was checked against every
place the form occurs in this part's `t`. Checks run after the edits: every broadened entry starts with the
existing glossary entry exactly, then " · "; every new entry has the shape `lemma — meaning; parse`; no straight
quote or backtick; every new entry is under 230 characters. Edits were made by script.
units.json: no change.

| # | Form | Sev. | What was wrong | Done |
|---|---|---|---|---|
| G1 | ἃν | minor | The entry said "(printed ἃν)" but did not give the misprint in house form | Now "ἄν — printed ἃν for ἂν: modal particle …", in the shape of 008's ἣ |
| G2 | ἁντωνῖνος | minor | The entry gave Ἀντωνῖνος and did not say the print has a rough-breathing misprint | Added "printed Ἁντωνῖνος for Ἀντωνῖνος:" |
| G3 | ὃν (`__broaden__`) | minor | The new reading said only "(printed ὃν)" | Now "εἰμί — printed ὃν for ὂν: be; τὸ ὄν …". The old entry is kept whole |
| G4 | πολυυμνήτων | minor | The lemma was given as "πολύυμνος (πολυύμνητος)", but the form belongs to πολυύμνητος | Lemma is now πολυύμνητος, -ον |
| G5 | σήπηται | minor | "(or aor. pass. subj.)" is impossible: the aorist passive subjunctive is σαπῇ | Removed |
| G6 | περιέχοντος | style | "neut. gen. sg." only, but the form is also masculine | Now "masc./neut. gen. sg." |
| G7 | ἐλάσσω | style | Did not list the masc./fem. acc. sg. (= ἐλάσσονα) | Added |
| G8 | βωμολόχον | style | "(also masc. acc.)" left out the feminine of a two-ending adjective | Now "(also masc./fem. acc. sg.)" |
| G9 | οὐόλεσος | style | "an early Roman name (Valerius)" was unclear | Now "an early Roman, held to be the ancestor of the Valerii" |
| G10 | οἷστισί | style | "(here with ποτε …)" tied the entry to this passage | Now "(with ποτε: …)" |

Checked and kept:
- σπωμένους: σπάω, present middle participle, contracted from σπαόμενος. The parse is right.
- διαπυίσκηται: διαπυΐσκομαι (= διαπυέω), 'suppurate', present middle/passive subjunctive 3 sg. after κἄν. The
  parse is right.
- συγκαθείμαρτο: the pluperfect passive 3 sg. of the perfect (συγ)καθείμαρται, from μείρομαι with the prefixes
  κατά and σύν. The augment is absorbed in ει. The lemma as written is unusual but not wrong. Kept.
- καταγίνῃ: present middle subjunctive 2 sg. (after ἐὰν μή). Kept.
- ἣ (4.36, γῆν ἣ μήτραν): not in gloss.json. The existing glossary entry from 008 already carries "printed ἣ for ἢ".
  Nothing needed.

Pass 2, gloss.json: **0 major, 5 minor, 5 style** (10 changes).
