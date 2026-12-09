# Marcus Aurelius, *Meditations* (Τὰ εἰς ἑαυτόν) — conventions (set up 2026-11-21)

Added to the text pipeline at the owner's request ("I want to add Marcus Aurelius to the list"). Greek prose; the
build is Hesiod's adapted for prose (no scansion). The shape of a unit is the Aesop fables' (`aesop-001.json`):
prose sense-units, a note on each, two English layers.

## Edition of record
J. H. Leopold, *M. Antoninus Imperator Ad se ipsum* (1908), the Greek text. Public domain everywhere. Perseus TEI
`tlg0562.tlg001.perseus-grc2`, kept in `source/`; the archive is `source/meditations-leopold1908.json`
(`archive_meditations.py`). Older English versions (Casaubon 1634, Long 1862, Haines's Loeb 1916) are in copyright
nowhere but are published translations: the copyright policy treats them like the KJV — a silent meaning check
on a hard passage, never for wording, never quoted, never named.

What the edition does that the text keeps:
- `⟨ ⟩` — words Leopold supplies (41). The note says the word is the editor's and what the manuscripts have
  (nothing) where it matters to the sense.
- `[ ]` — words Leopold deletes (18), kept as printed. Translate them inside [ ] in `l` and leave them out of `i`;
  the note says why an editor would cut them if the reason can be seen from the Greek.
- `†` — two places (3.4, 4.18) where Leopold judges the text corrupt. The note says plainly
  that the text is damaged here and the English is a guess at the sense.
- Verse quotations (Homer, Hesiod, Euripides, Empedocles…) set as verse: their units are `v: true` (the build sets
  it) and `l` keeps the line breaks. The note names the poet where Marcus does or where it is certain, and says
  the line is quoted, not Marcus's own.
- The two book subscriptions Leopold prints (end of Book 1: Τὰ ἐν Κουάδοις πρὸς τῷ Γρανούᾳ; end of Book 2: Τὰ ἐν
  Καρνούντῳ) are one unit each. The note: these are headings in the manuscripts naming where the notes were
  written (among the Quadi on the river Gran/Hron; at Carnuntum on the Danube), and whether they belong to the
  book before or after is disputed.

## Sectioning, library, numbering
Parts end only at a chapter's end and never cross a book, ~800 Greek words (651–1014): 38 parts (`parts.json`,
`plan.md`). Library: language Ancient Greek; work **Τὰ εἰς ἑαυτόν — Meditations (Marcus Aurelius)**; group
`Book N`. `cite` is `4.11–24`; `part` = `<English name> (<cite>)`, `titleEn` = `<English name> — <cite>`.
The English name is ours, from the content of the stretch ("Debts to Family and Teachers", "Morning Thoughts").
Numbering: the build puts the standard book.chapter number (`ln`, e.g. "4.3") on each chapter's first unit and
starts a paragraph there; the reader shows it in the margin. The drafter writes none of `ln`, `p`, `v`, `tr`.

## Segmentation
The unit is the punctuated sense-unit: a sentence, or a colon ending at `·` where Marcus strings maxims together.
Book 1 is lists ("From X: …; …; …") — a unit may be one item or a few short ones, ending at `·` or `;`. No unit over
70 Greek words (the build refuses); cut long periods at a `·`, `;`, or a comma that closes a clause. A unit never
crosses from one chapter, or from prose into a verse quotation, to the next.

## The two English layers
- `l` follows the Greek order as far as English can bear. Coherence wins ties. Marcus's articular infinitives and
  neuter adjectives used as nouns (τὸ καλόηθες, τὸ μὴ φοιτῆσαι) are kept visible in `l` ("the good-charactered",
  "the not going") and made into natural English in `i`.
- `i` is real English prose: plain, compressed, serious — Marcus writing to himself, not a sermon. Not archaic,
  not modern self-help idiom. No `\n`.
- Second person: Marcus addresses himself as "you" (σύ, imperatives). Keep "you"; never turn it into "one" or "we".
- **The same Greek gets the same English.** Marcus repeats his maxims across books; the packet shows where a
  sentence already stands in a published part, and the validator enforces identical English for an identical unit.
- Proper names in their familiar English forms (Verus, Rusticus, Epictetus, Apollonius, Sextus, Fronto,
  Alexander the Platonist, Severus, Maximus, Antoninus [Pius], Hadrian, Augustus, Heraclitus, Democritus,
  Socrates, Chrysippus, Epicurus, the Quadi, Carnuntum). `tr` carries the Greek form.
- Never bowdlerize; never soften his bleak passages on death, decay and the body.

## Sole-source rule
Draft from Leopold's Greek plus, from your own knowledge, the public-domain aids: **LSJ 8th ed. (1897)**,
**Smyth (1920)**, **Goodwin's *Greek Grammar***. Modern translations of the *Meditations* are in copyright and
distinctive — Hays, Hammond, Hard, Waterfield, Staniforth, Farquharson, Hicks & Hicks, and others. Never consult
them, never name them. Marcus is among the most-translated and most-quoted ancient authors: an English sentence
that arrives fully formed and sounds familiar is very likely someone's translation — rebuild it from the grammar.
Check every famous passage (2.1, 4.3, 4.49, 5.1, 6.6, 7.69, and any other chapter that turns up in anthologies) for
verbatim overlap with the well-known modern versions before delivering, and rephrase any distinctive echo.

## House renderings (use as written; a note on first occurrence in a part, then a nudge)

| Greek | `l` | `i` |
|---|---|---|
| Παρὰ τοῦ X (Book 1, opening each debt) | "From X:" | "From X:" followed by the qualities as nouns or "-ing" phrases ("From my grandfather Verus: good character and an even temper.") |
| τὸ ἡγεμονικόν | "the ruling-part" | "the ruling part (of the mind)" — note: the Stoic term for the mind's command centre, where judgment happens |
| λόγος (cosmic or human reason) | "reason" | "reason" — note says logos when it is the reason running through the whole; never "the Word", never left as "logos" in `i` |
| φύσις / ἡ τῶν ὅλων φύσις | "nature" / "the nature of the wholes" | "nature" / "the nature of the universe" |
| τὸ ὅλον / τὰ ὅλα | "the whole" / "the wholes" | "the whole" / "the universe" |
| ὁ κόσμος | "the world-order" | "the world" — note on first use: an ordered whole, not just "the world" |
| ὑπόληψις | "supposition" | "judgment" (or "opinion" where it means what someone else thinks) |
| φαντασία | "impression" | "impression" (what presents itself to the mind; never "fantasy", "imagination" only where the context forces it) |
| δόγμα, -ατα | "doctrine(s)" | "principle(s)" |
| ὁρμή / ἀφορμή | "impulse" / "repulsion" | "impulse" / "aversion" |
| ὄρεξις / ἔκκλισις | "desire" / "avoidance" | "desire" / "avoidance" |
| πάθος | "passion" | "passion" (a disordered emotion, in the Stoic sense — note on first use) |
| ἀπάθεια | "passionlessness" | "freedom from passion" |
| ἀταραξία / ἀτάραχος | "undisturbedness" / "undisturbed" | "calm" / "calm" |
| ὁ δαίμων (the one within) | "the daimon" | "the guardian spirit within you" — note: the divine element in each person; never "demon" |
| κοινωνικός / τὸ κοινωνικόν | "community-minded" | "made for community" / "the social good" by context |
| τὰ ἀδιάφορα | "the indifferent things" | "things that make no difference (to the good life)" — note: the Stoic technical term |
| τὸ κατὰ φύσιν / παρὰ φύσιν | "the according-to-nature" / "against nature" | "what accords with nature" / "against nature" |
| προαίρεσις | "choice" | "will" or "choice" by context |
| εἱμαρμένη | "fate" | "fate" |
| πρόνοια | "providence" | "providence" |
| ἄτομοι | "atoms" | "atoms" — Marcus's "providence or atoms" dilemma: note on first occurrence |
| σύ (self-address) | "you" | "you" |
| τὸ καθῆκον, τὰ καθήκοντα | "the befitting (thing/things)" | "duty, duties" — note on first use: the Stoic term for an act fitting one's nature and relations |
| θεώρημα, -ατα | "theory, theories" | "(philosophical) theory, points of theory" — the propositions of a system, as distinct from δόγματα, the principles one lives by |
| συγκατατίθεμαι / συγκατάθεσις | "assent" (vb. and noun) | "agree, assent" / "assent" — note on first use: the Stoic mind's yes to an impression |
| καταληπτικός, -ῶς / κατάληψις | "grasping" / "graspingly" / "grasp" | "with a firm grasp" / "firm grasp, secure understanding" — note: Stoic knowledge that has seized its object |
| περίστασις | "circumstance" | "circumstance(s)", "situation" — what stands round a person, often trying |
| τῦφος / ἀτύφως | "conceit" / "without conceit" | "vanity" / "without vanity" — note on first use: literally smoke or vapour, hence puffed-up pride |
| σοφιστής | "sophist" | "sophist" — note on first use: a professional speaker who performs for fees and fame, not a philosopher |
| τὰ κοινά | "the common affairs" | "public affairs" / "the public good" by context |
| ἀκοινώνητος | "unfit-for-community" | "unfit for community" / "with no regard for community" (of an impulse) — the opposite of κοινωνικός |
| ἐπιθυμία | "appetite" | "appetite" (or "craving" where a verb reads better) — one of the four Stoic passions; kept apart from ὄρεξις "desire" |
| θυμός / θυμόομαι | "anger" / "be angered" | "anger" / "be angry" |
| λύπη | "pain" | "pain" (the Stoic passion of distress, a "contraction" of the soul — note on first use) |
| ἡδονή | "pleasure" | "pleasure" |
| ἁμαρτάνω / ἁμάρτημα, ἁμαρτία | "do-wrong" / "wrongdoing" | "do wrong" / "wrong", "wrongdoing" — note: literally "miss the mark"; where the failure is of skill, not character (nature in 2.11), "err" / "blunder", with a note |
| καλόν / αἰσχρόν (moral) | "fine" / "shameful" | "honourable" / "disgraceful" |
| κακοδαιμονέω | "be wretched" | "be wretched" (note: literally "have an ill daimon", opposite of εὐδαιμονέω) |
| ἀδικέω / ἀδικία | "do-injustice" / "injustice" | "act unjustly", "do injustice" / "injustice" — kept apart from ἁμαρτάνω "do wrong" |
| οὐσία (of things, of a life) | "substance" | "substance" — the material being of a thing |
| σύγκρισις / λύσις, διάλυσις | "compounding" / "loosing", "dissolution" | "make-up", "putting together" / "setting free", "dissolution" — the Stoic pair: things are compounded of elements and dissolve back into them |
| τὰ στοιχεῖα | "the elements" | "the elements" (earth, water, air, fire) |
| ὑβρίζω ἑαυτήν / ἀνύβριστος | "outrage itself" / "unoutraged" | "wrong itself" / "unwronged" |
| εἰκῇ / εἰκαιότης | "at random" / "randomness" | "at random" / "aimlessness" |
| πόνος | "toil" | "pain" where it is set against pleasure as what masters or frightens the soul; "toil", "hardship" elsewhere — bodily pain and hardship, kept apart from λύπη (the passion of distress) |
| τέλος (of a life) | "the end" | "the end" — note: the Stoic goal at which a whole life aims |
| αἰών | "eternity" | "endless time" |
| θεραπεύω / θεραπεία (the daimon) | "tend" / "tending" | "serve", "tend" / "to tend" |
| φαντάζομαι | "have-impressions" (the faculty) / "picture" (of an object) | "have impressions" / "picture", "have in mind" — the verb of φαντασία: something presents itself to the mind |
| φάντασμα, -ατα | "imagining(s)" | "fancies", "images" — the picture formed in the mind, kept apart from φαντασία "impression" |
| διάνοια / διανοέομαι | "the understanding" / "think" | "mind" / "think, have in mind" — the thinking faculty; kept apart from νοῦς in `l` ("mind" there) and from τὸ ἡγεμονικόν "the ruling part" (agreed with the 006/007 drafts) |
| νοῦς | "mind" | "mind" — reason itself, the highest part (with δαίμων in 3.3); the idiom ἐν νῷ ἔχειν is "have in mind" |
| θεωρία | "contemplation" | "study", "contemplation" — the activity of viewing and studying, kept apart from θεώρημα "theory" |
| λογικός / τὸ λογικόν | "rational" / "the rational" | "rational", "endowed with reason" / "everything rational" |
| κοινωφελής | "of common benefit" | "common good", "serving the common good" |
| ὁμολογουμένως τῇ φύσει (ζῆν) | "agreeingly with nature" | "in agreement with nature" — note: the Stoic formula for the goal of life |
| οἰκειόω, -ομαι (πρός) / οἰκείωσις | "be made-at-home (with)" | "be at home (with)" — note: the Stoic term for coming to treat something as one's own |
| ἐξάγειν ἑαυτόν | "lead oneself out" | "take oneself out of life" — the Stoic phrase for suicide; never softened |
| ἐκπύρωσις | "conflagration" | "the world ending in fire" / "conflagration" — note: the Stoic doctrine that the world-order periodically turns to fire |
| ὁ ἐν σοὶ θεός | "the god in you" | "the god within you" — lower-case; note: most likely the δαίμων under another name |
| τὰ συμβαίνοντα (καὶ ἀπονεμόμενα) | "the things befalling (and allotted)" | "what befalls (him) (and is dealt out to him)" — as in 2.17 |
| παρακολουθέω / παρακολούθησις | "follow-along" / "following-along" | "follow closely" / "the power to follow closely", "attention" |
| πάθος (non-technical, 3.2) | "feeling" | "feeling" — only where the Stoic sense is impossible (in 3.2 Marcus commends having πάθος for nature's works, and a Stoic πάθος is a vice); the note says so. The house "passion" stands for the technical use (3.4). |
| λογικός / τὸ λογικὸν ζῷον | "rational" / "the rational living-being" | "rational" / "a creature endowed with reason" (as 004's 2.16) |
| πολιτικός (of a living being, of the good) | "civic" | "civic" — of the πόλις: made to live with others in a city; never "political" in the modern sense |
| τὸ συμφέρον | "the advantageous" | "what is advantageous", "to your advantage", "benefit" by context |
| ὁ ὀρθὸς λόγος | "the right reason" | "right reason" |
| διάνοια | "the understanding" | "mind" — kept apart from νοῦς in `l` ("mind" there) |
| κατασκευή (of a living being) | "constitution" | "make-up", "constitution" |
| τὰ μέσα | "the middle things" | "things that are neither good nor bad" — note: another Stoic name for the indifferent things |
| εὔλυτος / εὐλύτως | "easily-loosed" | "ready to be released" / "readily" — note: untied without struggle, of leaving life |
| ἵλεως (of the soul or daimon) | "gracious" | "at peace" (as 003's 2.3) |
| ἀρετή | "excellence" (of the mind or daimon), "virtue" (of the virtues listed by name) | "excellence" / "virtue" by the same rule |
| νευροσπαστέομαι (by impulse) | "be string-pulled" | "dangle and twitch on the strings (of impulse)" (as 003's 2.2) — note: worked like a puppet |
| κακία | "vice" | "wickedness" (of people's conduct), "vice" (set against ἀρετή) — note: badness of character, the opposite of ἀρετή |
| ἡ διάνοια | "the understanding" | "the mind" — the thinking faculty; kept apart from τὸ ἡγεμονικόν "the ruling part"; νοῦς is "mind" in both layers (003), so `l` "the understanding" is what keeps διάνοια apart from it |
| τὸ νοερόν / νοερός | "the thinking (part)" / "thinking" | "intelligence" / "thinking" (τὸ νοερὸν ζῷον "a thinking creature") |
| ὑπεξαίρεσις (μεθ’ ὑπεξαιρέσεως) | "reservation" ("with reservation") | "with a reservation" — note: the Stoic reserve clause, aiming at a thing on condition that nothing prevents it |
| τὸ ἑξῆς (κατὰ τὸ ἑξῆς) | "the sequence" | "the order of things", "in due order" — the orderly chain in which one event follows another |
| ὕλη | "material" | "material" — what an action works on, as timber is a builder's (not "matter" unless the physics is meant) |
| δυσχεραίνω | "be vexed (at)" | "chafe (at)" — as in 004 (2.16); 003 (2.2) has "be displeased" / "resent", published before this row |
| τὰ λογικὰ ζῷα | "rational living-beings" | "creatures endowed with reason" — as in 004 (2.16) |
| ἀναχώρησις / ἀναχωρέω, ὑποχώρησις | "retreat" / "retreat", "withdrawal" | "withdrawal", "retreat" / "withdraw" — the mind's turning into itself |
| ἀλλοίωσις | "alteration" | "alteration" — change of quality; kept apart from μεταβολή "change" |
| μεταβολή / μεταβάλλω (intr.) | "change" / "change" | "change" / "change" — any change, of place, state or being; the general word beside ἀλλοίωσις |
| τὸ συμφέρον | "the advantageous" | "what is beneficial", "what benefits" (of the whole) |
| ὁ σπερματικὸς λόγος | "seed-reason" | "generative reason" — note on first use: logos spermatikos, the reason in the whole that holds the seeds (shaping principles) of all things and takes them back |
| μεταβολή | "change" | "change" — kept apart from ἀλλοίωσις "alteration" |
| ὑστεροφημία | "after-fame" | "fame after death" — already so in 004 (2.17); listed here so it enters the table |
| εὐθυμία / εὐθυμέω | "good-spirits" / "be in good-spirits" | "contentment" / "be content" — Democritus's word for a cheerful, settled mind; kept apart from ἀταραξία "calm" |
| εὐσχολία / εὔσχολος | "leisure" / "at leisure" | "leisure" / "with more leisure", "free" — time free for what matters |
| ἀτάρακτος | "undisturbed" | "calm" — as ἀτάραχος |
| τὸ ὑλικόν / τὸ αἰτιῶδες | "the material" / "the causal" | "matter" / "cause" — note: the Stoic two principles, passive matter and the active cause (god, reason) that shapes it |
| πολιτικός (ζῷον) | "civic" | "made (by nature) for the city" — note: recalls Aristotle's πολιτικὸν ζῷον |
| καλόν (of things and acts alike, beauty) | "fine" | "beautiful" — where the examples are mostly things (4.20); the moral sense keeps "honourable" |
| διάθεσις | "disposition" | "disposition" — the settled state of the soul (4.25, 4.33); 002 (1.17) has i "temperament" for a person's natural bent |
| τὸ πᾶν | "the all" | "the whole" — everything there is; set against ἐν σοί (4.27); kept apart from τὸ ὅλον only in `l` |
| τὸ περιέχον | "what surrounds (you)" | "what surrounds you", "your surroundings" — the air and world about you (4.39); the note says some take it as the body |
| εὐλογιστία | "good-reckoning" | "sound reasoning" — reasoning well about what to do (4.26) |
| ἐπιστροφή | "attention" | "attention" — a turning towards a thing (4.32) |
| δυσαρεστέω | "be displeased (with)" | "be displeased (with)" — kept apart from δυσχεραίνω "be vexed" / "chafe" (4.29); 003 (2.2) has i "be displeased" for δυσχεραίνω, published before that row, and 004 (2.13) has the noun δυσαρέστησις as "discontent" |
| ἵλεως πρός (of a person towards others) | "gracious toward" | "kindly to" — the house "at peace" stays for the soul or daimon (4.37) |
| σωμάτιον | "little-body" | "this little body" — belittling diminutive; never softened (4.39); 002 (1.17) has i "body" of children |
| ἐφήμερος | "for-a-day" | "lasting a day" — never "ephemeral" (4.35) |
| ἰδιωτικός | "layman-like" | "the layman’s (way, view)" — as 007 (4.3) |
| ἑτεροίωσις | "othering" | "alteration" — becoming other; `l` keeps it apart from ἀλλοίωσις "alteration" (4.39) |
| ἀτυχής / εὐτυχής; ἀτύχημα / εὐτύχημα | "unfortunate" / "fortunate"; "misfortune" / "good-fortune" | "unfortunate" / "fortunate"; "misfortune" / "good fortune" — the family of τύχη; kept apart from κακόν / ἀγαθόν "bad" / "good" (4.49) |
| ἀπότευγμα (τῆς φύσεως) | "failure" | "failure (of a man's nature)" — from ἀποτυγχάνω, 'miss the mark'; plays on ἀτύχημα in 4.49 |
| ἄλυπος | "free-from-pain" | "free from pain" — the absence of λύπη (house "pain"), so the same English |
| τὸ βούλημα (τῆς φύσεως) | "the intent" | "what (his) nature intends", "intent" — nature's purpose for a thing (4.49); `l` "intent", not "will", so it is not confused with προαίρεσις (`i` "will") |
| οἰκείως / οἰκειότης (of events) | "in-a-kindred-way" / "kinship" | "as something akin" / "kinship" — the relatedness of one event to the next; same root as οἰκειόω "be made-at-home", kept apart from it (4.45) |
| αἴσθησις (of the world or a body) | "perception" | "perception", "power of perception" — as 004 (2.17); 006 (3.16) has "sensations" for the plural |
| κόπος | "labour" | "weariness" — kept apart from πόνος "toil" (4.51) |
| κομψεία | "elegance" | "cleverness of style" (005, 3.5), "elegance for show" (4.51) by context — refinement put on for display |
| ἐπινοέω / ἐννοέω (infinitive as self-command) | "to conceive (of)" / "to reflect" | "hold in your thoughts" / "keep in mind" — kept apart from φαντάζομαι "picture" and διανοέομαι "think" |
| πρόχειρος (πρόχειρον ἔστω, πρόχειρα ἔχειν) | "at hand" | "ready", "at hand" (of a thought kept ready for use); with an infinitive "quick to" — as 006 "at hand" |
| ἐνέργεια / πεῖσις | "activity" / "being-acted-upon" | "acting", "action" / "being acted upon" — the pair of doing and undergoing (5.1); ἐνέργεια "activity" as 005, 007 |
| ἐνεργέω (κοινωνικῶς) | "act" ("act community-mindedly") | "act" ("act for the community") |
| ἐπὶ σοί | "upon you" | "in your power", "rests with you" — what depends on you alone |
| ἡ κοινὴ φύσις (beside ἡ ἰδία φύσις) | "the common (nature)" | "the common nature" — the nature of the whole, set beside each one's own nature |
| ἀσκέω / ἀσκητέον | "train" / "must be trained" | "work on", "practise" / "has to be worked on" — the Stoic discipline of training oneself |
| ἀπαρακολουθήτως / δυσπαρακολούθητος | "without-following-along" / "hard-at-following-along" | "without attending to it" / "not quick to follow" (beside βραδύτερος "slow", 5.5) — from παρακολουθέω "follow closely"; 004 (2.16) has i "without attention" |
| κοινωνικαὶ πράξεις / ἔργον κοινωνικόν | "community-minded actions" / "community-minded work" | "actions that serve the community" / "work done for the community" — by the house κοινωνικός row |
| συντάσσω (of a doctor, of nature) | "prescribe" | "prescribe" — the doctor's word for ordering a course of treatment; 5.8 builds its picture of fate on it |
| ἡ κοινὴ φύσις | "the common nature" | "the common nature" — the nature shared by the whole, the nature of the universe under another name |
| στέργω | "be content with" | "be content with" — love, acquiesce in what is given |
| ἀσπάζομαι (what happens) | "welcome" | "embrace" — as 006 (3.16) |
| δυσαρεστέω | "be discontented" | "be discontented" — the verb of δυσαρέστησις "discontent" (004, 2.13) |
| ἀκατάληπτος / δυσκατάληπτος | "ungraspable" / "hard-to-grasp" | "beyond our grasp" / "hard to grasp" — the negatives of κατάληψις "grasp" |
| μεταπτωτός / ἀμετάπτωτος | "changeable" / "unchanging" | "liable to change" / "never changes" — of assent; the unchanging one is the Stoic wise man |
| φρόνησις | "wisdom" | "wisdom" — practical wisdom, one of the four Stoic virtues (with σωφροσύνη "temperance" as 006, δικαιοσύνη "justice", ἀνδρεία "courage") |
| τὰ ὑποκείμενα | "the underlying things" | "the objects themselves" — the things as they are, apart from what we think of them |
| ὁ ἐμὸς θεὸς καὶ δαίμων | "my god and daimon" | "the god and guardian spirit within me" — one being under two names (cf. ὁ ἐν σοὶ θεός) |
| ἰδιώτης | "layman" / "private man" by context | "unlearned people" / "a private man" by context — one without philosophy, or without office (002, 1.17, has "a private man" in both layers) |
| παιδαγωγός | "tutor" | "a boy's tutor" — the slave who took a boy to school and kept him in order; never "pedagogue" |
| προσαναπαύομαι | "rest in" | "rest in", "take one's rest in" (5.9, 5.10) |
| εὐοδία | "good-journeying" | "smooth course" — of the whole's or Zeus's prosperous going |
| κοινωνία | "fellowship" | "fellowship" — sharing, partnership with others; the noun of κοινωνικός "made for community"; as 006 (3.11, "the natural law of fellowship") (5.16) |
| κατόρθωσις (κατόρθωμα) | "right-doing" | "right action" — the Stoic act done rightly, from κατορθόω "set straight"; ὀρθός is both "straight" and "right", which 5.14 plays on (ὀρθότης "straightness" of the road) |
| ἡ λογικὴ τέχνη | "the rational art" | "the art of using reason" — the skill of reason; whether the branch called "logic" is meant is uncertain (5.14) |
| περιτροπή / περιτρέπω | "turning-round" / "turn-round" | "turning things round" / "turn round" — the mind's turning an obstacle into material for its work (5.20; cf. 4.1) |
| κρίμα, -ατα | "verdict(s)" | "verdict(s)" — a decision passed (κρίνω); kept apart from ὑπόληψις (house `i` "judgment") (5.19) |
| φαῦλος, οἱ φαῦλοι | "the base" | "the base" — in the Stoic sense everyone who is not wise; set against the good man (5.17) |
| ἀρέσκεια | "the wish-to-please" | "the wish to please" — obsequiousness, acting for others' approval (5.18) |
| ἐνθυμέομαι (imperative, of a thought to keep) | "take to heart" | "reflect (on)" — as 012 (5.9); 005 (3.4) has i "have in mind" of other people's thoughts, 008 (4.21) "consider" |
| πόλις / πολίτης | "city" / "citizen" | "city" / "citizen" — never "state"; the community one belongs to, for the Stoics finally the world as the highest city (3.11) (5.22) |
| ἀχανής | "yawning" | "gaping (wide)" — of the boundless of past and future (5.23) |
| συμπάθεια | "sympathy" | "sympathy" — the Stoic co-feeling by which one part of a whole is affected by another (5.26, of body and mind) |
| ἀναθυμίασις | "exhalation" | "vapour" — the soul as a vapour rising from the blood, a Stoic account (5.33) |
| σβέσις / μετάστασις (of the soul at death) | "quenching" / "removal" | "being put out" / "being moved elsewhere" — Marcus's two outcomes of death, the soul put out like a flame or moved on (5.33) |
| ψυχάριον | "little-soul" | "little soul" — belittling diminutive, as 010 (4.41) |
| ἀπόσπασμα (of the divine in man) | "piece-torn-off" | "fragment broken off" — each person's reason as a fragment of god (5.27) |
| εὔμοιρος | "well-portioned" | "of good fortune" — having a good μοῖρα, portion or lot; 5.36 redefines it as the portion one deals oneself |
| ὀργίζομαι / ὀργή | "be angry" / "anger" | "be angry" / "anger" — as 001 (1.9, ὀργή) and 003 (2.1, ὀργίζομαι); kept apart from θυμός / θυμόομαι only by the Greek, since both are "anger" in `i` |
| ὁ διοικῶν λόγος / ὁ διοικῶν (τὰ ὅλα) | "the managing reason" / "the (one) managing" | "the reason that governs (it)" / "the one who governs" — as 010 (4.46) "the reason that governs the universe"; 012 (5.8) has `l` "the one governing" and `i` "the power that governs", published before this row |
| τὸ πρέπον | "the fitting (thing)" | "what is fitting" — what suits the occasion; kept apart from τὸ καθῆκον "duty" (6.2) |
| ποιότης (ἡ ἰδία ποιότης) | "quality" ("its own quality") | "quality" ("the quality proper to a thing") — what makes a thing the very thing it is (6.3) |
| σκεδασμός / σκεδάννυμι | "scattering" / "scatter" | "scattering" / "be scattered" — the atomists' end of things, set against ἕνωσις "unity" (6.4, 6.10) |
| ἕνωσις / ἑνόω | "unity" / "make one" | "unity" / "be a single whole" — the Stoic world held together (6.4, 6.10) |
| ἕξις (Stoic physics) | "holding" | "cohesion" — the lowest of the Stoic grades of what holds a thing together (stones, wood), below φύσις "nature" (plants), soul (animals), rational soul (man) (6.14); in ethics ἕξις "state" would need its own row |
| καθολικός (of the rational soul) | "universal" | "universal" — the rational soul as such, sharing in the reason of the whole (6.14) |
| αὐλή | "the court" | "the court" — the emperor's palace and household, set against philosophy (6.12) |
| ῥύσις | "flowing" | "flux" — the ceaseless flow of things, paired with ἀλλοίωσις "alteration" (6.15) |
| ἀναθυμίασις | "exhalation" | "the vapour (that rises from the blood)" — the Stoic account of the soul as a vapour given off by the blood (6.15) |
| ἐπιστρέφομαι (+ gen.) | "turn-towards" | "pay attention to" — the verb of ἐπιστροφή "attention" (6.14) |
| τὸ ὁμογενές | "the kindred" | "those of one's own kind" — whatever shares one's rational nature (6.14) |
| τίμιος / τιμάω (what is worth valuing) | "valuable" / "value" | "worth prizing" / "prize" — the key word of 6.16; τιμή beside αἰδώς stays "honour" |
| ἀρετή (absolute, no virtue named and no bearer) | "virtue" | "virtue" — excellence of character as such (6.17); the house "excellence" stays for the excellence of a named bearer: the mind or daimon (006, 3.7), the gods (004, 2.13, δι’ ἀρετήν) |
| εὐοδέω | "journey-well" | "travel well", "go on its way smoothly" — the verb of εὐοδία "good-journeying" / "smooth course" (5.8) |
| ἀπαθής | "passionless" | "free from passion" — the adjective of ἀπάθεια (house "passionlessness" / "freedom from passion") |
| εὐφημέω / εὐφημία | "speak-well-of" / "praise" | "speak well of", "praise" / "praise" — as 007 (4.3) "speak-well" |
| ὑπολαμβάνω | "suppose" | "suppose", "judge" — the verb of ὑπόληψις "supposition" / "judgment" |
| ἐκκλίνω / ἔκκλισις (of stepping aside from a person) | "avoid" / "avoidance" | "keep out of the way", "steer clear of" — the Stoic pair term (ὄρεξις / ἔκκλισις) in its plain everyday use (6.20) |
| ἀγανακτέω | "be indignant" | "be indignant" — as 003 (2.1) |
| νευροσπαστία | "string-pulling" | "dangling and twitching on the strings (of impulse)" — the noun of νευροσπαστέομαι, same house English (6.28) |
| στοιχεῖα (of writing) | "letters" | "letters" — the word for the physical elements, used of the alphabet (6.26); γράμματα is "letters" too |
| ἐνέργημα, -ατα | "working(s)" | "working", "own act(s)" — the thing done when the mind is active (its judgments, impulses, assents); kept apart from ἐνέργεια "activity" (6.32); 007 (4.2) has `l` "act", `i` "action", published before this row |
| ἀπροαίρετος, τὰ ἀπροαίρετα | "outside-choice" | "outside your will" — what does not depend on προαίρεσις (house "will" / "choice") (6.41) |
| τὰ ἐφ’ ἡμῖν | "the (things) upon us" | "what is in our power" — Epictetus's division; by the house ἐπὶ σοί row (6.41) |
| κατ’ ἐπακολούθησιν | "by way of consequence" | "as a consequence", "follow on (from)" — as 005 (3.2); things that come with what is intended (6.36, 6.44) |
| ἐπιγέννημα | "after-growth" | "by-product" — what is produced along with the main work of nature (6.36) |
| συνεργέω / συνεργός | "work-together" / "fellow-worker" | "work together" / "fellow-worker" (6.42; συνεργά 6.43) |
| σύμπνοια | "breathing-together" | "breathing-together" — note: the Stoic shared breath (πνεῦμα) by which the parts of the world feel one another (6.38) |
| τονικὴ κίνησις | "tensile motion" | "movement of tension" — note: the Stoic outward-and-back motion of breath that holds bodies together (6.38) |
| κρίσις, -εις (of the mind) | "judging(s)" | "judgment(s)" — the mind's act of judging (κρίνω); `l` keeps it apart from ὑπόληψις "supposition", which shares `i` "judgment", and from κρίμα "verdict"; 006 (3.6) has `l` and `i` "judgment", published before this row (6.52) |
| τὸ κοινόν (singular, of the whole) | "the common" | "the common good" — the community of the whole that the gods provide for (6.44); τὰ κοινά in the same chapter keeps the house `l` "the common affairs" and takes `i` "the common good" rather than the house "the public good", since the gods' care for the whole is meant, not the Roman state |
| ὁμοίωμα (τῶν ἀρετῶν) | "likeness" | "likeness" — the image of a virtue in someone not wise (6.48) |
| μέλος, -η / μέρος | "limb(s)" / "part" | "limb(s)" / "part" — a living member of a body set against a mere piece of a whole; 7.13 plays on the one-letter difference (ρ for λ), and 7.19 has τὰ ἡμέτερα μέλη "our limbs" |
| σύνδεσις | "binding-together" | "tie" — what binds all things together (7.9); `l` as 006 (3.13), which has `i` "how ... are bound", and as 017's ἐπισύνδεσις (6.38) |
| πταίω | "stumble" | "stumble" — trip, so go wrong; kept apart from ἁμαρτάνω "do wrong" (7.22) |
| συγγενής | "kin" | "kin" — of other people as one's kindred by reason (7.22); 003 (2.1) has `l` "the kinsman", `i` "one who is my kin", and 005 (3.4) `l` "akin", published before this row |
| νόησις | "thinking" | "the thought (of)", "thinking" — the act of grasping a thought (7.13, 7.30); kept apart from διάνοια "the understanding" and νοῦς "mind" |
| γαλήνη | "calm-of-sea" | "stillness" — the calm of a windless sea, of the mind at rest (7.28, 7.33); as 011 (5.2), both layers; kept apart from ἀταραξία / ἀτάραχος, house `i` "calm" |
| αἰδώς | "modesty" | "self-respect" — as 006 (3.7) and 014 (5.33), with `l` "modesty" as 006; 016 (6.16) has `i` "respect"; listed so it enters the table |
| ἀπαθής (physics, of atoms or elements) | "unaffected" | "unaffected" — not acted upon, suffering no change (7.50); the house "passionless" / "free from passion" stays for the ethical sense |
| σύμβασις | "occurrence" | "what is happening (now)" — what has come about (7.54); kept apart from περίστασις "circumstance" |
| περιορίζω (ἑαυτόν) | "bound-off (itself)" | "mark out its own bounds" — the mind drawing a line round itself (7.55, 7.67; 8.36); 014 (5.26) has `l` "bound-off" for περιοριζέτω (of the body's states, `i` "keep … shut up") and `i` "mark out its own bounds" for περιγραφέτω αὑτό (`l` "circumscribe itself"), so `l` keeps the two verbs apart |
| ἀπρόπτωτος, τὸ ἀπρόπτωτον | "not-falling-forward" | "slow to rush to judgment" — as 010 (4.49); the Stoic caution of not assenting before an impression is tested (7.55) |
| τὸ ἑξῆς τῇ κατασκευῇ (with the dative) | "the (thing) in-sequence with the constitution" | "what follows from (one's) make-up" — the house τὸ ἑξῆς row with a dative of the thing followed (7.55) |
| σύμβαμα | "happening" | "what happens" — what befalls; kept apart from σύμβασις "occurrence" (7.58) |
| ξενίζομαι | "be-surprised" | "be surprised", "find strange" — from ξένος 'stranger' (7.58; 8.15) |
| σαρκίδιον | "little-flesh" | "paltry flesh" — belittling diminutive of σάρξ; cf. σαρκία "bits-of-flesh" (003, 2.2) (7.66) |
| αἰδήμων / αἰδημόνως | "modest" / "modestly" | "modest" / "with modesty" — as 020 (7.52); kept apart from αἰδώς "self-respect" (7.67) |
| κήδομαι (+ gen.) | "care-for" | "care for" — of the gods for men, and of a man for the ungrateful (7.70; 8.8); as 005 (3.4) "to care for" |
| μετάνοια / μετανοέω | "repentance" / "repent" | "regret" / "regret" — a change of mind about something done; Marcus defines it in 8.10 (8.2, 8.10) |
| δοξάριον | "little-reputation" | "scrap of renown" — belittling diminutive of δόξα; as 007 (4.3) and 016 (6.16), listed so it enters the table (8.8) |
| ἐμποδίζω / ἐμποδισμός / ἀνεμπόδιστος | "hinder" / "hindering" / "unhindered" | "hinder" / "hindrance" / "unhindered" — as 013 (5.20), 014 and 019; kept apart from κωλύω "prevent" (8.7; 8.41) |
| κωλύω / κώλυμα | "prevent" / "hindrance" | "prevent", "stop" / "obstacle" — 013 (5.20) has `l` and `i` "hindrance" for κώλυμα, published before this row; 018 (6.50) has the same `l` "the hindrance" / `i` "the obstacle" for the related κώλυσις; published parts vary between "hinder" and "prevent" for κωλύω (014, 5.29; 018, 6.58) (7.68; 8.32, 8.35) |
| πρόνοια (human care of affairs) | "forethought" | "looking after", "care" — only where divine providence cannot be meant; the house "providence" stands otherwise (8.3) |
| ὁ καλὸς καὶ ἀγαθὸς ἀνήρ | "the fine and good man" | "a truly good man" — the Greek phrase for a man of real worth (8.10) |
| ἀπονέμησις | "allotment" | "what is dealt out", "portion" — the noun of ἀπονέμω, house "allotted" / "dealt out" (8.6) |
| σύγκριμα / συγκριμάτιον | "compound" / "little-compound" | "compound" / "little compound" — the compound of soul and body; as 015 (6.10) `l` "compound" (7.67; 8.25) |
| πνευμάτιον | "little-breath" | "wisp of breath" — belittling diminutive of πνεῦμα; as 003 (2.2), listed so it enters the table (8.25) |
| αἰθρία | "clear-sky" | "clear sky" — fair weather of the soul, paired with γαλήνη "calm-of-sea" / "stillness" (8.28) |
| σχέσις | "rest" (of the body) / "relation" | "at rest" / "relation" — the way a thing is held: a posture set against motion (7.60), or how one stands towards something (8.27); as 017 (6.38) and 001 (1.12) "relation(s)" |
| εὐαρέστησις | "being-well-pleased" | "accepting gladly" — the noun of εὐαρεστέω (020, 7.54 "be-well-pleased" / "welcome") (8.32) |
| σύνθεσις / συντίθημι (of a life) | "composition" / "compose" | "building of a life" / "build" — a life put together one action at a time (8.32) |
| τὸ σημαινόμενον | "the (thing) signified" | "what is meant" — the Stoic term for the meaning of a word (8.22); as 019 (7.4), `l` "the (thing) signified", `i` "what they mean" |
| πονηρία | "badness" | "badness" — kept apart from κακία "vice" / "wickedness" (8.29); 005 (3.4) has "wickedness" in both layers, published before this row |
| ἐνίσταμαι (τὸ ἐνιστάμενον) / ἔνστημα | "stand-in-the-way" / "obstacle" | "stand in the way" / "something that blocks" — as 013 (5.20) and 018 (6.50); ἔνστημα `l` "obstacle" is kept apart from κώλυμα `l` "hindrance" (8.32, 8.35, 8.41, 8.47) |
| λυπέω / λυποῦμαι | "pain" / "be pained" | "cause pain" / "be pained" — the verb of λύπη, house "pain" (8.40, 8.42, 8.47) |
| ἵλεως (dying; towards what stands in the way) | "gracious" | "at peace (with)" — as 003 (2.3) and 010 (4.48) of dying (8.47); the house "kindly to" stays for a living man's dealings with others |
| σύμπτωμα | "falling-together" | "occurrence" — what happens to a thing; `l` keeps it apart from σύμβασις "occurrence" (8.46) |
| εὐφραίνω / εὐφροσύνη | "gladden" / "gladness" | "gladden" / "gladness" (8.26, 8.43) — as 019 (7.13); 002 (1.17) has `i` "cheered", 010 (4.44) `i` "delights", 018 (6.48) `l` "cheer", published before this row |
| ἐγκράτεια | "self-control" | "self-control" — mastery of oneself, the virtue set against pleasure (8.39); 015 (6.11) has the adjective ἐγκρατής in its other sense, "in command (of)" |
| τὸ προαιρετικόν | "the choosing-faculty" | "will" — the faculty of choice, the neuter adjective of προαίρεσις (house "choice" / "will") used as a noun (8.56) |
| ἀσεβέω / ἀσεβής | "be-impious" / "impious" | "be impious", "be guilty of impiety" / "impious" — failure in reverence towards the gods; 9.1 argues that injustice, lying and treating pleasure and pain as good and bad are all impiety towards nature, "the eldest of the gods" |
| οἱ σπουδαῖοι (set against οἱ φαῦλοι) | "the serious" | "the good" — the Stoic good man, set against the house φαῦλοι "the base" (9.1); 015 (6.13) has τὰ σπουδαῖα "the serious (things)" / "serious matters" in the everyday sense |
| ἀφορμαί (given by nature or reason) | "starting-points" | "the means (to)" — the resources a man is given to start from (9.1; 9.42); not the house ἀφορμή "repulsion" / "aversion", the Stoic opposite of ὁρμή |
| εὐμένεια / εὐμενής / εὐμενῶς | "kindliness" / "kindly" / "kindly" | "kindliness" / "kind", "kinder" / "with good will" — good will towards others (9.11; 8.51, 9.42); as published before this row: εὐμένεια 021 (7.63) "kindliness" in both layers, τὸ εὐμενές 001 (1.9) and 011 (5.5) "the kindly" / "kindliness"; εὐμενής `l` "kindly" throughout, `i` "kind" 017 (6.30), "kinder" 020 (7.52), but also "kindly" 005 (3.4), 009 (4.25), 024 (8.43), "well-disposed" 018 (6.47), "bear goodwill" 020 (7.26), "with good will" 024 (8.47); εὐμενῶς `l` "kindly", `i` "with good will" 006 (3.12), 019 (7.3), 022 (8.5); 016 (6.20) has εὐμενοῦς `l` "well-meaning" |
| τὸ αἴτιον (beside ἡ ὕλη or τὸ ὑλικόν) | "the cause" | "the cause" — the active principle that shapes matter (9.25, 9.37); by the house τὸ αἰτιῶδες row ("the causal" / "cause") |
| τὸ ἰδίως ποιόν | "the individually-qualified (thing)" | "the individual thing" — the Stoic term for a particular, a thing with its own quality (9.25); beside the house ποιότης "quality" |
| σεμνοτυφία | "solemn-conceit" | "pompous vanity" — the house τῦφος ("conceit" / "vanity") with σεμνός "solemn" (9.29) |
| οἴησις | "presumption" | "presumption" — a man's opinion of himself and of his own power; kept apart from τῦφος "conceit" / "vanity" (9.34) |
| πάθη (of the body) | "sufferings" | "what (the body) is suffering" — the body's ailments, not passions in the Stoic sense (Epicurus in 9.41); the house "passion" stays for the technical use, "feeling" for 3.2 |
| ἀταρακτέω | "be-undisturbed" | "stay calm" — the verb of ἀτάρακτος, house "undisturbed" / "calm" (9.41) |
| ἐπιθυμέω | "crave" | "crave" — the verb of ἐπιθυμία "appetite" / "craving"; as 015 (6.10) "crave"; 006 (3.7) has `l` "have-appetite for" / `i` "crave"; 001 (1.6) has "desiring" / "longing for" and 002 (1.17) "desire" / "want" in the everyday sense, published before this row (9.40) |
| αἵρεσις (of philosophy) | "school" | "school" — a choice, so a school of philosophy (9.41) |
| εὐροέω / εὔρους | "flow-well" / "flowing-well" | "flow smoothly" / "flowing smoothly" — the Stoic good flow of life (εὔροια, Zeno's word for happiness) (10.6); as 003 (2.5) `l` "well-flowing", `i` "runs smoothly"; 014 (5.34) has `i` "have a life that flows well", published before this row |
| συγκλώθω / ἐπιπλοκή (τῶν αἰτίων) | "spin-together" / "interweaving" | "spin into one thread", "spin" / "web" — fate pictured as the Fates' spinning and weaving (10.5); as 003 (2.3) `l` "spinning-together and interweaving", 005 (3.4) and 012 (5.8) `l` "spun(-together)", `i` "spun (into one's thread)"; 003 (2.3) has `i` "intertwining" for ἐπιπλοκή |
| ὑπόστασις | "existence" | "being", "existence" — what has real being (10.5); kept apart from οὐσία "substance"; 028 (9.42) has `l` "substance", `i` "being", published before this row |
| δυσαρεστέω (with what is allotted or befalls) | "be discontented (with)" | "be discontented (with)" — the table holds two rows for this verb, "be displeased (with)" (4.29) and "be discontented" (5.8); this part (and 031, 10.28) follows the later one, which matches the noun δυσαρέστησις "discontent" (003, 2.5; 004, 2.13); 009 (4.29) and 021 (7.64) have "be displeased", published before this row (10.6) |
| μεγαλοφροσύνη | "greatness-of-mind" | "greatness of mind" — the mind rising above small things; as 006 (3.11) and 013 (5.18), listed so it enters the table (10.11) |
| ἔξειμι (τοῦ βίου, τοῦ ζῆν) | "go-out of life" | "leave life" — taking one's own life, the Stoic open door; never softened (10.8); as 014 (5.29) `l` "go out also from living", `i` "leave life"; 003 (2.11) has ἐξιέναι τοῦ βίου `l` "depart from life", `i` "the way out of life", published before this row; beside the house ἐξάγειν ἑαυτόν "take oneself out of life" |
| δραπέτης | "runaway" | "runaway (slave)" — a slave who has fled his master; Marcus's image for whoever resists the law that governs all (10.25) |
| ἐξοικειόω | "make-at-home" | "make (one's) own" — a strengthened οἰκειόω (house "be made-at-home (with)" / "be at home (with)"); of the mind taking every hardship as its food (10.31); 021 (7.68) has `l` and `i` "made at home (with)" for the passive, published before this row |
| ῥᾳστώνη | "ease" | "ease", "relief" — the ease with which reason moves through all things (10.33); the relief others hope for from a man's death (10.36) |
| ἀκλήρημα | "mischance" | "mischance" — from ἄκληρος, 'without a lot'; kept apart from the house ἀτύχημα "misfortune" (10.33) |
| ὕλη (in Homer's leaves, 10.34) | "the wood" | "the forest" — Homer's word for the woodland that puts out new leaves; the house "material" stays for the philosophers' sense, and the note says both may be heard |
| τεκνίον, τεκνία | "little-child(ren)" | "little child(ren)" — affectionate diminutive, kept in both layers; as 028 (9.40) (10.34, 10.35) |
| ἀτυφία | "freedom-from-conceit" | "not being vain", "freedom from vanity" — the noun of ἀτύφως; by the house τῦφος row ("conceit" / "vanity") (11.6) |
| πολίτευμα | "polity" | "body politic" — the body of citizens, here the community of all rational beings; as 007 (4.4); beside the house πόλις / πολίτης "city" / "citizen" (11.8) |
| ὑπόθεσις (βίου) | "groundwork (of life)" | "station in life" — what a life is set on; as 022 (8.1) `l` "groundwork", `i` "station in life"; 031 (10.31) has "subject" for the material of an exercise (11.7) |
| σύμπνους | "breathing-together" | "breathing together (with)" — the adjective of the house σύμπνοια, of a branch that shares the tree's life (11.8) |
| παλιγγενεσία (ἡ περιοδική) | "(periodic) rebirth" | "(periodic) rebirth" — note: the Stoic doctrine that after each conflagration the world-order comes into being again, the same (11.1) |
| σχέσις (of a dancer, beside κίνησις) | "rest" | "moment of rest" — by the house σχέσις row ("rest" / "at rest", 7.60) (11.2) |
| ἕξις (ethics, of the soul) | "state" | "bent of mind" — a settled condition of the soul (11.18); the house ἕξις row ("holding" / "cohesion") is for Stoic physics and says ethics needs its own row |
| ἀδιαφορέω | "be-indifferent" | "be indifferent" — the verb of τὰ ἀδιάφορα (house "the indifferent things" / "things that make no difference") (11.16); 020 (7.31) has the noun ἀδιαφορία `l` "indifference", `i` "not caring either way" |
| ἁπλότης / ἁπλοῦς / ἁπλῶς | "simplicity" / "simple" / "simply" | "simplicity" / "simple" / "straight", "simply" — openness without guile; as 012 (5.9), 020 (7.31), 030 (10.9) "simplicity" (11.15) |
| κεφάλαιον, -α | "heading(s)" | "heading(s)" — the main points of an argument, Marcus's nine on anger (11.18) |
| κατ’ οἰκονομίαν | "by management" | "as part of some plan" — done for a purpose not seen (11.18) |
| εὔνους | "well-disposed" | "well-disposed" — beside εὐμενής "kindly" / "kind" (11.13); 032 (10.36) has `i` "well-meaning", published before this row |
| σκοπός | "target" | "target" — the mark a life or an act is aimed at; as 003 (2.7) and 019 (7.4); 004 (2.16) has `i` "mark", published before this row (11.21; 033's 11.6) |
| θεοσέβεια / θεοσεβῶς | "god-reverence" / "god-reveringly" | "reverence towards the gods" / "with reverence for the gods" — as 020 (7.54) for the adverb; the adjective θεοσεβής is `l` "god-revering" in 001 (1.3) and 017 (6.30) (11.20) |
| ὁσιότης | "holiness" | "holiness" — rightness in what is owed to the gods; as 012 (5.9) (11.20) |
| χώρα (of the mind's or an element's place) | "place" | "post" — the station a soldier is posted to; 11.20 builds its picture on κατατάσσω "post"; 025 (8.50) has `i` "room" for a thing's own place, published before this row |
| τόπος (of Epictetus's fields of training) | "field" | "field" — one of the three departments of training (desire, impulse, assent) (11.37) |
| ἀναφορά | "reference" | "what (it) is directed to", "an end in view" — what an act or thing is carried back to, the end it serves; with ὕλη and αἴτιον one of the heads into which a thing is divided (12.8; 037's 12.10, 12.17, 12.20); as 019 (7.4) `l` "the reference"; published `i` varies: 004 (2.16) "with the end in view", 005 (3.4) "referring them to", 019 (7.4) "aimed at", 027 (9.23) "directed towards" |
| ἀσχολία / ἀσχολέομαι | "lack-of-leisure" / "be-without-leisure" | "busyness", "too busy for" / "be taken up with" — the opposite of the house εὐσχολία "leisure" (12.2, 12.8); as 025 (8.51) `l` "be without-leisure"; 030 (10.11) has `l` "busy-occupations", `i` "busyness" |
| τὸ ἐν σοὶ θεῖον | "the divine in you" | "the divine within you" — beside the house ὁ ἐν σοὶ θεός "the god within you"; most likely the mind or daimon under another name (12.1) |
| αἰδέομαι (persons, gods) | "revere" | "revere", "hold in awe" (gods), "respect" (people and what they think) — as 017 (6.30 "Hold the gods in awe"; 6.40 "revere"; 6.35 "respect"); kept apart from the noun αἰδώς, house "modesty" / "self-respect" (12.4; 038's 12.28) |
| θεραπεύω (a state of soul, a doctor's word) | "cure" | "cure" — of curing the base man's state (ἕξις) instead of resenting what it produces (12.16); the house "tend" / "serve" stays for the daimon |
| ἀναγωγή | "leading-back" | "refer (to)" — tracing an act back to what it is for; beside ἀναφορά "reference" (036's row) (12.20) |
| ἐπιτυχία | "chance" | "chance" — what happens as it happens to happen, set against πρόνοια "providence" in Marcus's dilemma (12.24); kept apart from τύχη, the house "fortune" family |
| τὸ κοινωνικὸν πάθος | "the community-minded feeling" | "feeling for community" — πάθος non-technical, by the house row for 3.2: a Stoic passion would be a vice (12.30) |
| ἵλεως (of the one who releases, 12.36) | "gracious" | "at peace (with you)" — the Greek uses one word for the dying man and for the one who dismisses him, and the English keeps one, the house "at peace" for the dying (8.47); of a god the word means 'gracious, favourable', which the note says |
| στρατηγός (Roman) | "praetor" | "magistrate" — the Greek name for a Roman praetor, who put on the public games (12.36) |
| τὰ ὑποκείμενα (Stoic physics, beside πνεύματα) | "underlying (things)" | "the underlying matter" — the material substrate of bodies (12.30); the house "the objects themselves" stays for things as they are apart from what we think of them |

New recurring terms: choose a rendering with the same care, list it in `drafts/meditations-NNN/new-renderings.md`,
and the run copies it into this table at publish.

## Notes (`n`)
What a tutor would point at, for a reader who may have little Greek: the construction (articular infinitive,
genitive absolute, the verbal adjective in -τέον, optative of wish, the neuter adjective as an abstract noun), the
Stoic term and what it means in the system, the person named and who they were (only what is securely known), the
editorial sign and what it means. Second-century forms that differ from classical Attic (γίνομαι for γίγνομαι,
-σσ- for -ττ-) get a one-line flag the first few times. Quote Greek bare (no backticks), English glosses in single
quotes. A note makes no claim about the rest of the work that the part cannot show. Most units carry a note of
25–90 words; a unit whose words have all been explained in the part may have a short one.

## Glossary entries
One shared file, `meditations-glossary.json` (repository root). Keys are lowercased word forms exactly as printed
(an elided form without its apostrophe: `δ`, `ἀλλ`, `ἐφ`). One entry per form, general to the form, never pinned
to a line: `<dictionary form as LSJ lemmatises it> — <terse meaning>; <parse>`, e.g.
`"ἡγεμονικὸν": "ἡγεμονικός, -ή, -όν — able to command; as noun τὸ ἡγεμονικόν, the ruling part of the soul (Stoic); neut. nom./acc. sg."`.
Typographic ’ only, under 230 characters. A genuine homograph gets both readings joined by " · ".
**Seeded entries:** at setup the Aesop glossary's entries were copied in for the 1,667 forms the two texts share.
Before a seeded entry is relied on, check it covers Marcus's use (Aesop's meanings are the everyday ones; Marcus
uses many of the same words as Stoic terms) and broaden it under `__broaden__` where it does not. Additions
only: an entry may be broadened (old entry whole, then " · " and the new reading), never replaced.
