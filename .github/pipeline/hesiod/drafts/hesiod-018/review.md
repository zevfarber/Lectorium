# hesiod-018 (WD 717–828) — review

No source change is proposed. The doubtful ἄλγε’ ἃ θυμοβορῆ (799) stays as printed, and no stop is added before
μάλα γάρ. The drafter's decision is upheld (see "The drafter's flagged points, adjudicated").

## Pass 1

What was checked:
- In all 77 notes, every grammatical label and every claim about where a word stands, checked against its line.
- Every cross-reference. Hesiod lines outside this part were checked against the archived edition: Th. 33, 214, 231–232,
  440, 457, 484; WD 78, 94, 105, 190, 287, 303, 368, 407, 466, 557, 560, 595, 597, 599, 618, 643, 670, 715.
- Homer and published Hesiod, checked by script against the root JSON and the three conventions tables: Il. 1.2, 1.287,
  2.455, 3.290, 5.211, 5.389, 5.880, 5.897, 6.266, 7.210, 8.66, 9.316, 9.472, 14.216, 15.256, 18.501, 23.123, 23.282;
  Od. 4.696, 8.76, 8.309, 9.56, 10.301, 14.162, 16.140, 19.307, 20.78; hesiod-001 (Th. 33), hesiod-005 (Th. 484),
  hesiod-011 (WD 78, 105), hesiod-012 (WD 190), hesiod-013 (WD 287), hesiod-014 (WD 303, 361–363), hesiod-015 (WD 407,
  466), hesiod-016 (WD 557, 560, 595, 597–599), hesiod-017 (WD 715–716).
- Greek → `l` word by word, then `l` ↔ `i`, then `i` against remembered published English. Each clause was rebuilt
  from the grammar, and nothing was opened.
- House renderings, grepped in the Hesiod, Iliad and Odyssey tables for every epithet and formula in the part.
- Paragraph flags, by script: `p` at 717, 722, 724, 727, 733, 737, 742, 744, 746, 748, 750, 760, 769, 782, 792, 802,
  810, 814, 819, 822. These are exactly the packet's ¶.
- Coverage and `ln`, by script: the units' `t` joined is the packet's 112 lines in the edition's order, and every
  `ln` is the line its first `t` line stands on.
- Quotation marks: none needed. φασιν (803) reports a tale, and hesiod-017's last unit (715–716) has no speech
  running on.
- Scansion: the packet flags no lines. 778 (ὅτε ἴδρις) and 814 and 824 (αὖτε ἴσασι, δὲ ἴσασιν) have hiatus before the old
  digamma, which is regular.

A script checked the edited file:
- every `t` is identical to the draft's;
- `title`, `titleEn` and `part` are unchanged;
- every `l` has its `t`'s line count;
- no `l`, `i` or `n` contains a straight quote or a backtick;
- every note is 20–130 words;
- the file is re-serialised as the original was (json.dump, ensure_ascii=False, indent=1).

36 fields changed in 28 of the 77 units, plus `about`. Two rows of new-renderings.md were corrected and three were
brought into line with the changes.

### Changes

| line | field | severity | what was wrong | what was done |
|---|---|---|---|---|
| 724–725 | l, n | minor | χερσὶν ἀνίπτοισιν … Διὶ λειβέμεν αἴθοπα οἶνον is the Iliad's 6.266 (χερσὶ δ’ ἀνίπτοισιν Διὶ λείβειν αἴθοπα οἶνον), where `l` is "With hands unwashed". The draft's `l` had "with unwashed hands", and the note said only, vaguely, "Homer’s men also wash their hands before they pray" | `l` "with hands unwashed, nor to the other immortals;". The last sentence of the note is now "In the Iliad (6.266) Hector will not pour wine to Zeus with unwashed hands, in nearly the same words; the line-by-line English keeps that line’s ‘with hands unwashed’." `i` already matched the Iliad's `i` ("with unwashed hands") |
| 730 | i | minor | "the nights belong to the blessed ones": remembered English, a published version's clause almost word for word | "the nights are the blessed ones’ own;" |
| 735–736 | i | minor | "Do not beget children when you come home from an ill-omened funeral, but after a feast of the immortals." This follows a published version's sentence clause by clause | "When you have come home from an ill-omened funeral, do not beget children; beget them after a feast of the immortals." |
| 737–739 | i | minor | "Never cross the fair-flowing water of ever-flowing rivers on foot until you have prayed, looking into …": a published version's sentence frame | "Do not ever wade through the fair-flowing water of ever-flowing rivers before you have looked into their fair streams and prayed, your hands washed in the beloved, clear water." (The note already gives "wading across" for ποσσὶ περᾶν.) |
| 742–743 | i | minor | "At the gods’ abundant feast, do not cut the dry from the green on the five-branched thing with fire-bright iron": the order and frame of a published version | "Do not take fire-bright iron to the five-branched thing at the gods’ abundant feast, to cut the dry from the green." |
| 746–747 | l, n | minor | τοι in μή τοι was left out of `l`. Every other τοι in the part is "you know" | `l` "lest, you know, settling on it, should caw the chattering crow."; note "μή τοι … κρώξῃ ‘lest it caw’, τοι ‘you know’, …" |
| 746–747 | i | minor | "When you build a house, do not leave it unplaned, or the chattering crow may settle on it and caw": a published version's sentence, frame and close | "If you are making a house, do not leave it unplaned, for fear that the chattering crow should settle on it and caw." |
| 750–752 | i | style | "on things that cannot be moved" is close to a published version's wording, while `l` already has "immovable" | "on immovable things". The new-renderings row now matches |
| 755–756 | i | minor | "When you come upon offerings burning, do not find fault with …": a published version's frame | "Do not find fault with the unseen things when you have come upon offerings as they burn;" |
| 756 | l | minor | The note glosses τι ‘in some way, softening the verb’, but `l` had no word for it | "a god, you see, in some way at these things too feels resentment." |
| 756 | i | style | "for a god feels resentment at these things too": the "for" is not in the Greek, and the clause echoed a published one | "at these things too a god in some way feels resentment." |
| 757–758 | i | minor | "Never pass water in the mouths of rivers that flow on into the sea, nor at springs": a published version's sentence | "Neither in the outflows of rivers running on to the sea nor at springs should you ever pass water; keep well clear of it;" |
| 763–764 | i | style | "ever dies away altogether" echoes a published clause, while `l` has "perishes" | "ever perishes altogether" |
| 765–766 | l, i | minor | "the days that come from Zeus" is a published version's phrase. The Greek ἐκ Διόθεν has no verb | "the days from Zeus" in both. The new-renderings row now has it, with the draft's phrase listed as avoided |
| 766–767 | i | minor | "that the thirtieth of the month is the best day for looking over the work and sharing out the rations" follows a published sentence's frame, and its verbs differed from `l` | "that the thirtieth of the month is the best day for overseeing the works and dividing the ration." |
| 766–767 | n | minor | "ἐποπτεύειν ‘to oversee’, ἐπί + ὀπτεύω ‘look’" gives as a plain verb something that is not secure. The verb belongs with ἐπόπτης | The phrase is now "ἐποπτεύειν ‘to oversee’, as Laertes oversaw the works in the Odyssey (16.140)", checked: ἔργα τ’ ἐποπτεύεσκε, `l` "used to oversee the works". This also confirms `l` "the works to oversee" |
| 769+768 | i | minor | "For these are the days that come from Zeus …" is the opening of a published version's sentence | "For these days are from Zeus full of cunning, when the people keep them, judging the truth." |
| 772–773 | l, n | minor | "two days at least of the month" is a published version's phrase word for word. γε μέν was glossed ‘at least’ here and "indeed" two lines on (774 `l` "both indeed good") | `l` "two days, indeed, of the month"; note "γε μέν ‘indeed’, as in 774." |
| 772–773 | i | minor | "two days of the waxing month that stand out above the rest …" also follows that published clause | "and the eighth and the ninth, two days, indeed, that stand out above the rest while the month waxes, for busying oneself with the works of mortals;" |
| 779 | i | minor | "On that day a woman should set up her loom and lay out her work": a published version's sentence | "That is the day for a woman to set up her loom and lay out her work." |
| 780–781 | i | minor | "avoid the thirteenth for starting to sow; but it is the best day for bedding plants in" follows a published version's two clauses | 780 "As the month begins, avoid starting the sowing on the thirteenth;" and 781 "but for bedding plants in, it is the best." |
| 785–787 | i | minor | "Nor is the first sixth fitting for a girl to be born, but it is a kind day for gelding kids …": a published version's sentence frame | "Nor yet is the first sixth fitting for a girl’s birth, but for gelding kids and flocks of sheep and for putting a fold round the flock it is a kind day;" |
| 788–789 | i | style | "would be fond of" echoes a published version's "will be fond of" | "but one born then would love to speak taunts and lies, coaxing words and secret intimate talk." (φιλέοι, `l` "would love") |
| 790–791 | i | minor | "On the eighth of the month geld the boar and the loud-bellowing bull, and on the twelfth …" is a published version's sentence almost word for word | "The eighth of the month is the day to geld the boar and the loud-bellowing bull, and the twelfth to geld the toil-enduring mules." |
| 805–808 | i | minor | "Demeter’s sacred meal": the house `i` for Δημήτερος ἱερὸν ἀκτήν is "the sacred meal of Demeter" (WD 466 row; hesiod-015 466 and hesiod-016 597 as shipped). "have the woodcutter cut … plenty of wood for ships, such as is fitting for ships" also followed a published version's frame | "… throw the sacred meal of Demeter on to the well-rounded threshing-floor; and the woodcutter is to cut timbers for chambers and much wood for ships, the kind that is fitting for ships." |
| 813 | i | style | "it is never a wholly bad day" is very close to a published clause | "and never is it a day that is wholly bad." (This keeps the row's "wholly bad".) |
| 814–818 | i | minor | "Few, again, know that the thrice-ninth of the month is best for … the necks of oxen, mules and swift-footed horses, and for dragging a swift ship of many thwarts down to the sea …": a published version's sentence, clause by clause | "Again, there are few who know the thrice-ninth of the month as the best day to begin on a jar, to set the yoke on the necks of oxen and mules and swift-footed horses, and to drag a swift ship of many thwarts into the sea that has the look of wine;" |
| 818 | i | style | "call the days by their true names" echoes a published clause | "and few call the days truly." The new-renderings row now matches |
| 822–823 | i | style | "and bring nothing" shared a published clause's close; `l` has the participle | "without doom, bringing nothing." |
| 825 | i | minor | "A day is sometimes a stepmother, sometimes a mother." A published version's sentence almost word for word | "At one time a day is a stepmother, at another a mother." (from `l`) |
| 826–828 | i | minor | "… happy and prosperous is the man who knows all these things and does his work …" follows a published version's sentence frame | "Happy and prosperous in these days is the one who does his work knowing all these things, blameless before the immortals, judging the birds and shunning transgressions." (εἰδὼς ἐργάζηται) |
| — | about | style | The closing sentence, "Happy the man who knows all this and does his work blameless before the gods …", echoed the same published sentence | "The man who works with all this in mind, blameless before the gods, watching the birds and shunning transgression, is happy and prosperous." |
| — | new-renderings.md | minor | The ἀίδηλα row cited the tables' ἀίδηλος as "Iliad 2.455, 8.309". Iliad 8.309 is Teucer's arrow. The 8.309 of the table's row is the Odyssey's (ἀίδηλον Ἄρηα), and the Iliad has the word of Ares at 5.897 | "Iliad 2.455, 5.897; Odyssey 8.309". (The Iliad conventions table carries the same slip; it is not edited here.) |
| — | new-renderings.md | minor | ἀκήριοι (823) "doomless" / "without doom" departs from the Iliad table's ἀκήριος "spiritless" (5.812, 7.100), and the row did not say so | The departure and its reason are added to the row: of days, the word is taken from κήρ, as the Odyssey's "uninjured" (12.98) is. The note already gives both derivations |

Severity: 0 major, 26 minor, 8 style (34 rows; the two new-renderings.md rows are counted as minor).

### The drafter's flagged points, adjudicated

- **799 ἄλγε’ ἃ θυμοβορῆ, kept as printed.** Upheld. Rule 5b covers an error the sense allows to be read only one
  way. Here the candidates differ: θυμοβορῇ (a dropped iota subscript, which makes a subjunctive in a relative clause
  without κε), θυμοβορεῖ (a different spelling), and the other texts' ἄλγεα θυμοβορεῖν (a different construction with
  no relative). They are not one correction, and none is forced. The print is kept. The note opens with the print's
  reading and says why. `l`/`i` give the sense the readings share, which is sound.
- **799, no stop before μάλα γάρ.** Not added. Rule 5 adds a mark only where the printed edition (or a published part)
  has it, and neither can be checked here. The unit ends at the line's full stop in any case, so the cut is not
  affected. I agree with the drafter: one QUESTIONS.md entry should cover both 799 points, asking whether the owner
  will rule θυμοβορῆ a dropped-iota misprint and whether the page prints a mark after it. misprints.md already says
  this and needs no change.
- **756 ἀίδηλα "the unseen things" against the tables' "destroying".** Upheld. With the word as a neuter plural object of
  μωμεύειν, "find fault with destroying things" gives no sense. The Iliad table turned "unseen" down because it
  *silently* picks a guess, and here the note names both senses. The departure is listed in new-renderings.md (its
  reference is corrected above). The note's "the Iliad uses ἀίδηλος of fire and of Ares" is true: 2.455, 9.436, 11.155
  of fire, and 5.897 of Ares.
- **ἐξαλέασθαι "keep clear of" (758, 802) against hesiod-011's "escape" (WD 105).** Upheld. At 105 something already in
  motion (the mind of Zeus) is escaped. At 758 an act is to be avoided before it happens, and "escape it" would be
  wrong English for that. "Avoid" stays free for ἀλέομαι / ἀλεύομαι (734, 780, 798), so the three verbs stay apart.
  The departure is listed.
- **819–820 punctuation.** Upheld. The print has · after πίθον and · after μέσση, and the units cut at each. The 819
  note gives the other way of joining the words without changing the text. The 819–820 note's "περὶ πάντων … as in the
  Iliad’s … (1.287)" is checked: Il. 1.287, `l` "to be above all others".
- **Day-count notes.** All checked. 782 middle sixth = 16th; 785 first sixth = 6th; 794–795 middle fourth = 14th; 798:
  the waning fourth is the 24th counting forward, or the 27th counting back from a 30-day month's last day
  (30, 29, 28, 27); 802 fifths = 5th, 15th, 25th; 805 middle seventh = 17th; 810 middle ninth = 19th; 814 τρισεινάς
  = 3 × 9 = 27th, or the ninth of the third ten = 29th; 820 μετ’ εἰκάδα = 21st. The 770 note's lists of ἱσταμένου
  (780, 798), μέσση (782, 795, 805, 810, 820) and φθίνοντος (798) are each true of the lines named. The 780 note's
  reasoning (a thirteenth counted in the "beginning" month) is fair and is hedged.
- **767–769 transposition and `ln`.** Correct. The source (and the packet) has 767, 769, 768. The unit is 769 + 768, its
  `ln` is 769 (the edition's number for its first line, as the runbook says), and its note opens with the fact. This is
  the same treatment hesiod-014 gave 363 before 361–362. The 766–767 unit stands before the displaced line and needs no
  sentence.

### Considered and refused

- **κρίνω "judge" (768, 801, 828).** The Iliad table renders κρίνω "sort" (2.362) and lists "judge" as avoided, and it has
  ἐκρίνατ’ ὀνείρους "interpret" (5.150). Kept "judge". The 2.362 refusal is about sorting men into ranks, a different
  sense. "Interpret the birds, which are best for this deed" reads worse than "judge". The three places keep one verb,
  and the row says so.
- **803 ἀμφιπολεύειν "attended" against the Odyssey's "tend" (18.254, 24.244) and "serve" (20.78, of daughters handed to
  the Erinyes).** Kept. Neither use is the Erinyes waiting at a birth. "Attended … at his birth" is the plain sense, and
  "serve" would wrongly put the Erinyes under Oath.
- **731 θεῖος ἀνήρ `i` "the godly man".** Kept. `l` keeps the tables' "divine", and the note explains the sense. "The
  divine man" in `i` would suggest a hero of the gods' blood.
- **770, 819 ἱερὸν ἦμαρ "a sacred day" against the tables' "the sacred day".** Kept. Here it is a predicate ("the seventh, a
  sacred day"), and the tables' article belongs to the time phrase of Il. 8.66 / Od. 9.56.
- **797–799 `i` "… the beginning month, and pains that devour the heart".** `l` sets ἄλγε’ in apposition, while `i` joins it
  with "and". Kept. The Greek is asyndetic, and in English a second object needs a link. The note does not depend on the
  construction.
- **717–718 `l` "to a man / dare to reproach him with".** "him" repeats ἀνδρί. Kept: without it the English cannot carry
  ὀνειδίζειν's two objects.
- **728 `i` "and after it has set" for αὐτάρ, which `l` gives as "but".** Kept. In `i` the clause continues the rule
  rather than opposing it.
- **763–764 φημίξωσι with ξ.** No note added. Aorists in -ξ- from verbs in -ίζω are Homeric (πολεμίξω, ἐνάριξε), so the
  form needs no dialect remark.
- **805–808 "ὑλοτόμον ‘the woodcutter’ is the subject of ταμεῖν".** The word could equally agree with the understood
  "you" ("cut, as woodcutter"). Kept: either way it is the accusative subject of the infinitive, and the label is true.
- **724 note gloss "χερσὶν ἀνίπτοισιν ‘with unwashed hands’" beside `l` "with hands unwashed".** Kept, because the note's
  new last sentence explains the order. The gloss matches `i`.
- **823 ἀκήριοι "doomless" / "without doom" against the Iliad's "spiritless".** The departure is kept (the row now gives it,
  above). With "bringing nothing" in the same line, the κήρ sense is the one the context favours, and the note gives the
  κῆρ reading.
- **Remembered English checked and kept, because the Greek fixes the frame:** 719–721 ("a sparing tongue is the best
  treasure", "If you speak evil"), 722–723, 740–741 (the relative clause), 744, 753–755, 760, 761–762 ("light …
  hard to carry … difficult to put down", where each adjective has its infinitive), 774–778, 782–784, 792–793 ("On the
  great twentieth, in the full of the day"), 794–797, 797–799 ("Take care … to avoid"), 800–801 ("On the fourth of the
  month"), 802–804, 809, 810–812, 819, 820–821, 824.
- **The note claims "as at Th. 33", "Th. 440 … 618", "715", "303", "557", "560", "407", "466 and 597", "368", "94 and 815",
  "78", "643", "670", "Th. 457", "Th. 484", "Th. 231", "595", "190", Il. 1.2, 18.501, Od. 4.696, 8.76, 14.162.** All true
  as stated. No change.

## Pass 2

What was checked:
- `units.json` re-read whole after the pass-1 edits: every note against its line, and against the new `l`/`i` (no note
  quotes an English phrase that pass 1 changed), Greek → `l`, `l` ↔ `i`, remembered English, house renderings. A script
  also checked for mixed Latin/Greek letters in `l`, `i`, `n` (none).
- `gloss.json`: all 166 novel entries and all 46 `__broaden__` entries parsed against every line where the form
  stands, and against `units.json`. Format by script: each novel entry is under 230 characters, has typographic ’ only,
  no "here" and no line numbers; each broadened entry begins with the `known-forms.json` entry whole + " · " (all 46
  do); the novel keys match `novel-forms.json` exactly (166/166). A script found one entry with Greek α typed inside
  English words.
- The glosser's points: θυμοβορῆ, the ἀκήριοι broadening, ἴδρις, ποιμνήιον, and the unbroadened κακὴ, κακὸν, καλὰ,
  μεγάλῃ, τι, ἀποθέσθαι, βροτῶν.

Edited by script; `t` unchanged in every unit, both files re-serialised as before. `units.json`: 2 fields in 2 units.
`gloss.json`: 24 novel entries, 7 broadened entries, 1 broadened entry added (τι).

### Changes — units.json

| line | field | severity | what was wrong | what was done |
|---|---|---|---|---|
| 821 | i | style | δέ dropped: `l` "but towards evening it is worse", `i` began "towards evening …" after a semicolon, so the contrast with "best as dawn comes on" was lost | "but towards evening it is worse." |
| 746–747 | n | style | Pass 1's insertion "‘lest it caw’, τοι ‘you know’, μή with the aorist subjunctive …" split the phrase from its explanation | "μή τοι … κρώξῃ ‘lest it caw’, μή with the aorist subjunctive of κρώζω; τοι ‘you know’." |

### Changes — gloss.json

| form | field | severity | what was wrong | what was done |
|---|---|---|---|---|
| αἰενάων | novel | major | "never fαiling; mαsc. … αgreeing": Greek α typed inside three English words (would display and search wrongly) | retyped in Latin letters, otherwise unchanged |
| δατέασθαι | novel | major | "aor. inf. mid.": δατέασθαι is the uncontracted present (the aorist is δάσασθαι); the note says "uncontracted infinitive". "(= Attic διανέμεσθαι)" named a different verb | "pres. inf. mid., uncontracted (= Attic δατεῖσθαι)" |
| εἰρύμεναι | novel | major | "pres. inf. mid. … (= Attic ἐρύεσθαι)": -μεναι is an active ending (ἔμμεναι, δόμεναι) | "pres. inf. act., epic εἰρ- and -μεναι (= Attic ἐρύειν)" |
| πεφύλαξο | novel | major | "(= πεφύλαξαι)": that is the perfect indicative 2 sg., not an equivalent of the imperative | removed |
| πλείου | broaden | major | "also masc. gen. sg., agreeing with ἤματος": ἦμαρ is neuter | "also neut. gen. sg., agreeing with ἤματος" |
| ἴδρις | broaden | major | "of the spider": contradicts the 777–778 note (‘the skilled one’ taken since antiquity as the ant) and the grammar (ὅτε ἴδρις σωρὸν ἀμᾶται is a second creature, gathering a heap) | "also nom. sg. as a noun (common gender): ’the skilled one’, of a creature gathering its store, by the ancient reading the ant" |
| μηνὸς | novel | minor | "Ionic μηνός": μηνός is the Attic genitive too; the Ionic/epic difference is in the nominative (μείς) | "μείς (Attic μήν) — month; masc. gen. sg. (μηνός in both): ’of the month’" |
| ἀράς | novel | minor | lemma ἀρά with "Ionic -άς": the epic/Ionic lemma is ἀρή (Attic ἀρά); ἀράς is the acc. pl. of both | "ἀρή (Attic ἀρά) — prayer (also curse); fem. acc. pl. …" |
| οἰνοχόην · ἀράχνης | novel | minor | "Ionic -ην", "Ionic -ης": after ο and ν Attic has η as well, so nothing is Ionic | the dialect label removed from both |
| ὀμιχεῖν | novel | minor | "’to pass water’": the house keeps "make water" for ὀμιχέω and "pass water" for οὐρέω (new-renderings; `l`/`i` at 727); "urinate" was turned down there | "make water … ’to make water’" |
| ποιμνήιον | novel | minor | "masc. acc. sg., agreeing with σηκόν (or ἦμαρ)": with ἦμαρ it would be neuter | "masc. acc. sg. with σηκόν, or neut. with ἦμαρ (Attic ποίμνιος)" |
| ἵστορα | novel | minor | "epic -ορα": ἵστορα is simply the acc. sg. of ἵστωρ in any dialect | label removed |
| πήγνυσθαι | novel | minor | "as a command": at 809 the command is ἄρχεσθαι; πήγνυσθαι depends on it | "after ἄρχεσθαι" |
| πείκειν | novel | minor | "(Attic κείρω)": a different verb; πείκω is the epic form of πέκω, as the 774 note says | "(epic for πέκω)" |
| ἔνη | novel | minor | "(Attic ἔνη καὶ νέα)": the Attic name has the rough breathing, ἕνη | corrected |
| ἐναποψύχειν | novel | minor | "breathe out in, relieve oneself in" gave the guessed sense as certain; `l` is "cool off in" and the note says the sense is not certain | "cool off in, breathe out in; taken of relieving oneself in water; pres. inf. act., as a command; sense not certain" |
| θυμοβορῆ | novel | minor | "neut. pl. adj. with ἄλγε’, or a misspelt 3 sg. verb": pinned to the line by ἄλγε’ and vague about which verb forms are meant | "a doubtful form: neut. pl. of the adj., or a 3 sg. of the verb misspelt (subj. θυμοβορῇ or indic. θυμοβορεῖ)", matching the 797–799 note |
| ἀκήριοι | broaden | minor | κήρ glossed ’fate’ (the tables' κήρ is "death-fate"), and the uncertainty the note states was missing | "also ἀκήριος (ἀ- + κήρ ’death-fate’) — doomless, without doom; adj. of two endings, fem. nom. pl., of days that bring nothing either way; sense not certain" |
| ἀληθέα | broaden | minor | "’true (names)’": `l` "call things truly", and the 818 note takes the word as an adverb | "also neut. acc. pl. as an adverb, with κικλῄσκω: ’truly’" |
| εἴποις | broaden | minor | "in a future-less condition", not a grammatical term | "in a remote condition after εἰ" |
| λώιον | broaden | minor | the reading covered 810 (with ἦμαρ) but not 759, where λώιον is predicate (τὸ … λώιόν ἐστιν); the old entry has only the adverb | "also neut. nom. sg., predicate or agreeing with ἦμαρ: ’better’ (τὸ … λώιόν ἐστιν; λώιον ἦμαρ ’a better day’)" |
| τι | broaden (added) | minor | not broadened: 756 θεός νύ τι … νεμεσσᾷ is an adverbial τι in a plain positive statement; the entry's adverbial readings all follow a negative, a condition, a question or a comparative | old entry whole + " · also adverbial acc. in a plain statement: ’in some way, somewhat’ (θεός νύ τι … νεμεσσᾷ)" |
| ταμεῖν | novel | style | "’(have him) cut’" followed the draft's `i`, changed in pass 1 | "’to cut’" |
| πέμπτας · πέμπτῃ | novel | style | lemma πέμπτη, while ἕκτη is glossed under ἕκτος | lemma πέμπτος |
| ὀγδοάτη · ὀγδοάτῃ | novel | style | lemma given as the feminine form itself | "ὀγδόατος — eighth (epic, = Attic ὄγδοος)" |
| ἐποπτεύειν | novel | style | "’for looking over’" followed the draft's `i`, changed in pass 1 | "’for overseeing’" |
| νῇ | novel | style | "(= Attic νεῖ)" is not secure for the contracted forms of νέω ‘spin’ | "pres. 3 sg. act., contracted" |
| κακότητ | novel | style | "’wrongdoing’" against `l`/`i` "baseness" (the WD 287 row) | "’baseness’" |
| φιλέοι | broaden | style | "’would be fond of (speaking)’" followed the draft's `i`; `l` and the new `i` have "would love" | "potential without κε, with an infinitive: ’would love (to speak)’" |

Severity: 6 major, 17 minor, 9 style (32 rows; a row covering two forms counts once).

### Considered and refused

- **Unbroadened κακὴ, κακὸν, καλὰ, μεγάλῃ, ἀποθέσθαι, βροτῶν**: each existing entry already has the reading used here —
  κακή fem. nom. sg. ‘bad, evil’ (761, predicate); κακόν neut. acc. sg. (721); καλά neut. acc. pl. (738); μεγάλῃ fem.
  dat. sg. ‘great’ (792); ἀποθέσθαι aor. inf. mid. ‘lay down’ (762); βροτῶν possessive gen. (760, as γλῶσσα βροτῶν). The
  example nouns in those entries (θύελλα, ἰαχῇ) are the old entries' own and are not ours to rewrite. Refused.
- **τι at 823 (οὔ τι φέρουσαι)**: covered by "neut. nom./acc. sg." and by "adverbial acc. with οὐ". Only 756 needed the
  broadening above.
- **πεντόζοιο lemma πέντοζος**: the accent of the nominative cannot be decided from the genitive and is not checkable here;
  the parse is right. Left.
- **βουσὶ, ἵπποις, ἡμιόνοισι "possessive, with αὐχένι"**: a dative of interest would be the more usual label, but
  "(on the necks) of oxen" is what the dative does in the line. Left.
- **τῷ broadening "after ἐπί: ’for this’"** against `l` "upon this": `i` has "for this too"; both are fair. Left.
- **ἤπιον broadening "neut. nom. sg., predicate"**: ἤπιον ἦμαρ at 787 stands after the infinitives as a predicate of the
  first sixth; nominative is right. Left.
- **λόεσθαι "epic uncontracted (= Attic λούεσθαι)"**: λόεσθαι comes from the uncontracted stem λο(ϝ)ε-, so the label
  holds. Left.
- **ἀμφιπολεύειν, κρίνοντες, ἠοῦς, γενέσθαι, ἐπὶ, ἔς, ἤματα and the other broadenings not listed above**: checked against
  every occurrence. Correct and agreeing with `units.json`.
- **Glosses agreeing with the draft's `l` where pass 1 changed only `i`** (e.g. ἀκινήτοισι ’immovable things’,
  χλωροῦ, αὖον): they agree with the current text. No change.
- **units.json, fresh read**: the 797–799 apposition/"and" (`l`/`i`), κρίνω "judge", ἀμφιπολεύειν "attended" and the
  other pass-1 refusals were looked at again and stand. No new grammatical label, cross-reference or house-rendering fault
  was found. The pass-1 rebuilt `i` sentences were re-read against the Greek: each keeps the sense and force of `l`.
