# meditations-011 — review (5.1–7), pass 1 on units only

Adversarial review per runbook §2. Read: runbook.md, conventions.md (house table), packet.md, units.json,
new-renderings.md, meditations-008/review.md (model); published 001–008 grepped only to check cross-references
(ἐνέργεια 005/007, πρόχειρος 006, ἀπαρακολουθήτως 004). No translation opened; memory of known versions used
only as a red-flag filter for `i`. All edits by script (/tmp/mr011/edit1.py, edit2.py), `t` asserted unchanged
against the drafter's file (39 units). Unit numbers are 0-based indices into `sentences`. gloss.json not read or
touched (glossary check is a later pass).

Severity: **major** = wrong sense, false claim, or distinctive echo of a known translation; **minor** = inexact
label/cross-reference/agreement, or house-rule slip; **style**.

## Pass 1 — notes, Greek → l, l ↔ i, remembered English

| # | Chapter (unit) | Field | Sev. | What was wrong | Done |
|---|---|---|---|---|---|
| 1 | 5.1 (0) | i | minor | "have this thought ready:" in the most-quoted opening of Book 5 follows a well-known modern version's wording | "keep this at hand:" (πρόχειρον ἔστω; new-renderings row for πρόχειρος) |
| 2 | 5.1 (0) | n | minor | ἐξεγείρῃ labelled only "present middle-passive"; after ὅταν it is subjunctive | "present middle-passive subjunctive after ὅταν" |
| 3 | 5.1 (1) | i | style | εἰ πορεύομαι rendered "when I am setting out" | "if I am setting out" |
| 4 | 5.1 (4) | i | minor | ὅλως "taken as a whole" reads as qualifying "you"; the note (rightly) has 'on the whole, in general'. Also "born" / "made" for the one γέγονας understood in both clauses | "In a word, were you born to be acted upon, or to act?" |
| 5 | 5.1 (5) | l, i, n | minor | τὸ καθ’ αὑτάς … κόσμον: `l` "the (share) according to themselves of the world-order" makes κόσμον a genitive; the note offered only 'their own share of the world-order', which the cases do not give. τὸ καθ’ αὑτάς is the adverbial idiom 'for their part' (cf. τὸ κατ’ ἐμέ), κόσμον the object of συγκροτούσας | l "welding-together, for (the part) according to themselves, the world-order"; i "doing the work that is theirs and, for their own part, helping to fit the world together"; note gives the idiom and the object, keeps 'order' as a possible sense |
| 6 | 5.1 (6) | n | minor | "θέλεις is the later form of ἐθέλεις": θέλω is not purely later (it is found in Attic, mostly poetry) | "from θέλω, the form of ἐθέλω 'wish' usual in later Greek" |
| 7 | 5.1 (9) | i | minor | γάρ dropped; "else you would … have love for your nature" leans on a well-known version's "or else you would love your own nature" | "For you do not love yourself; if you did, you would surely love your nature as well, and what it wills." |
| 8 | 5.1 (10) | i | style | ἀλλ’ (the note's 'yet') not rendered | "Yet those who love their crafts, at any rate, …" |
| 9 | 5.1 (13) | i | minor | δέ adversative given as "And"; "less worth your effort" is close to a well-known version's "Not worth your effort?" | "But to you, do actions that serve the community seem cheaper, and deserving of less zeal?" (σπουδή 'zeal') |
| 10 | 5.1 (13) | n | style | "against the craftsmen and the misers": the list is engraver, dancer, money-lover, vain man | "against the craftsmen, the money-lover and the vain man" |
| 11 | 5.3 (15) | n | minor | "ἑαυτόν … for 'yourself', as later Greek allows": the third-person reflexive for the second person is found in classical Attic too | "as Greek allows, more often in later writers" |
| 12 | 5.4 (18) | n | minor | "the earth, from which his parents' bodies drew their substance": the nurse is in the list and is not a parent | "from which father, mother and nurse drew what they gave him" |
| 13 | 5.5 (23) | l, i | minor | τὸ μεγαλεῖον `l` "the great-spirited" is the calque of μεγαλόψυχος, not μεγαλεῖος ('magnificent, lofty', as the note says) | l "the lofty"; i "loftiness of mind" |
| 14 | 5.5 (27) | i | style | ἐμφιληδονοῦντι 'taking delight in' softened to "take comfort in being slow" | "do not take delight in your own sluggishness" |
| 15 | 5.6 (28) | i | minor | "One man, when he has done someone a good turn, is quick to …" follows the shape of the familiar older version of this much-quoted chapter | "There is the sort who, whenever he does someone a good turn, is quick to enter it against him as a favour owed." (λογίσασθαι a bookkeeping word, as the note says) |
| 16 | 5.6 (33) | n | minor | "αὐτὸ τοῦτο … is the object of παρακολουθεῖν": the verb normally takes a dative; an accusative object is possible but not the only parse | "is most likely the object … (the verb more often takes a dative; the accusative may also be adverbial, 'in this very point')" |
| 17 | 5.6 (35) | i | minor | "one of those I spoke of first" contradicts the note ("the first two benefactors") and over-reads πρότερον 'before' | "one of those I spoke of earlier" |
| 18 | 5.6 (35) | n | minor | Rule-5b note: ὦν is itself a Greek word ('being'), so "clear misprint" needs the reason it cannot stand; the identification of "those mentioned before" was stated as fact | Added "ὦν, 'being', makes no sense, and ἐπεμνήσθην requires the genitive relative"; "most likely the first two benefactors" |

Pass 1: **0 major, 13 minor, 5 style** (18 findings; 22 field edits in units.json).

### Rule-5b corrections — checked and accepted
- **5.4 (18) ἐξ οὖ → οὗ**: οὖ with circumflex is no Greek word; the same phrase stands twice more (18, 19) as
  ἐξ οὗ. Note opens "The print has ἐξ οὖ, a misprint for ἐξ οὗ, 'from which', corrected here", gives the reason,
  and says the Greek is left as printed. `t` keeps οὖ. Accepted.
- **5.6 (32) οὗν → οὖν**: οὗν is no Greek word. Note in house form; `t` keeps οὗν. Accepted.
- **5.6 (35) ὦν → ὧν**: ὦν is a real form (participle of εἰμί) but cannot stand: nominative 'being' has no
  construction with ἔσῃ εἶς ἐκείνων … ἐπεμνήσθην, and ἐπεμνήσθην needs a genitive. Clear misprint; note now says so
  (#18). `t` keeps ὦν. Accepted.

### Editorial signs — checked
[ἔδωκε μέντοι] (8), [τὴν] (14), [ἡ] (17): each kept in [ ] in `l`, left out of `i`, explained where it stands.
8 gives the visible reason (repetition of the words just before); 14 and 17 say the reason cannot be seen from
the Greek. No ⟨ ⟩ or † in the part.

### Findings considered and refused
- 5.1 (0) i "it is to a human being's work that I am waking": checked against memory of the familiar versions
  ("I am rising to the work of a human being", "getting up for a man's work"); the word order and verb differ. Kept.
- 5.1 (2) i "Or is it for this that I was fashioned, to lie among the blankets": not the wording of any version
  remembered. Kept.
- 5.2 (14) i "How easy it is to push away and wipe out …": the exclamation and the two infinitives are forced by
  the Greek; no distinctive echo. Kept.
- 5.2 (14) [τὴν]: one could argue the article after an anarthrous πᾶσαν φαντασίαν is the editor's reason, but
  that order is acceptable Greek (Smyth's attributive "noun … article + adjective"), so the drafter's "cannot be
  seen from the Greek alone" is fair. Kept.
- 5.4 (19) i "fed and given drink" for ἀρδεύομαι 'be watered': the note explains the crop image and `l` has
  "watered"; "fed and watered" would be smoother but is a common stock phrase. Kept.
- 5.4 (20) i "as I use it, and use it up": awkward, but it carries both senses of ἀποχράομαι, as the note says. Kept.
- 5.5 (21) σου: could go with θαυμάσαι ('admire you for sharpness') as well as with δριμύτητα; `i` "admire in
  you" serves both, so no note change needed. Kept.
- 5.5 (26) i "not quick to follow" vs new-renderings "slow to follow": kept in the unit (βραδύτερος already has
  "slow"); the new-renderings row was brought into line instead (pass 2).
- 5.6 (29–31) i: the vine, the horse, dog and bee were checked against memory of the familiar versions; the
  drafter's "looks for nothing further, its own fruit once borne" and "raises no shout over it" are not their
  wording. Kept.
- 5.6 (34) φησί 'he says': might be the objector's authority rather than the objector; the note's "reports the
  objector" is the plain reading of diatribe style. Kept.
- 5.7 (38) i "Either there should be no praying at all, or it should be like this, plain and free": not a
  remembered version's wording. Kept.
- Notes 5 and 8 run to 96 words, a little over the 25–90 guide; both carry needed matter (an uncertain
  construction; a deletion and a missing stop). Kept.
- Every other grammatical label checked true (Ὄρθρου gen. of time; γέγονα, προῆγμαι, κατεσκεύασμαι perfects; θάλπω
  subj. with ἵνα; ἥδιον; ἄν + imperfect ἐφίλεις unreal present; συγκατατήκονται; ἔλασσον/ἥσσονος -σσ-;
  προσπαθῶσιν subj.; κοιμηθῆναι aor. pass.; ἀπώσασθαι, ἀπαλεῖψαι; περισπάτω, ἔστω 3rd-person imperatives;
  πεπρᾶχθαι, εἰρῆσθαι; περιβλέπου, πέραινε; μέχρι + fut. ἀναπαύσομαι; ὅ neuter for the earth, resumptive αὐτῷ;
  ἔχουσι + inf.; πέφυκα; παρέχου; δυνάμενος with μένεις; ἀναγκάζῃ pass.; ἀπηλλάχθαι; ἐδύνασο (Attic ἐδύνω);
  ἀσκητέον with dative agent; πράξῃ; ἐνεγκούσῃ, ἐνηνοχέναι; ἐπιβοᾶται; συνεῖναι from συνίημι; μή + subj. after
  φοβοῦ; ὗσον aor. imper.). Cross-references (3→4, 7→8, 16→17, 18→19, 32→33, 35→28–29, 38→37) checked.

## Pass 2 — units.json again

All 39 units re-read with the pass-1 edits in place; `t` re-asserted identical to the drafter's file; no `\n` in
`l`/`i`; no translator named; house renderings (ἡγεμονικόν, φαντασία, ὁρμή, κόσμος, φύσις, καλόν moral,
κοινωνικός, παρακολουθέω, πόνος in φερέπονον) checked.

| # | Chapter (unit) | Field | Sev. | What was wrong | Done |
|---|---|---|---|---|---|
| 19 | 5.6 (29) | i | style | ὃ πεποίηκεν, repeated word for word in 29 and 30, was "what he did" in 29 and "what he has done" in 30 | 29 now "what he has done" |
| 20 | new-renderings.md | — | style | δυσπαρακολούθητος row gave i "slow to follow"; the unit has "not quick to follow" beside βραδύτερος "slow" | Row now "not quick to follow" (beside βραδύτερος "slow", 5.5) |

Pass 2: **0 major, 0 minor, 2 style**.

## Totals
- Pass 1: 0 major, 13 minor, 5 style (18).
- Pass 2: 0 major, 0 minor, 2 style (2).
- gloss.json: not reviewed in this pass (left for the later glossary pass).

## For the owner
1. The three rule-5b corrections (5.4 οὖ, 5.6 οὗν, 5.6 ὦν) are unverified against Leopold's printed page; like
   002's and 008's, they may be digitisation artefacts (accent/breathing confusions) rather than Leopold's own
   slips. If the page prints οὗ / οὖν / ὧν, correct the source (rule 5) and re-pin 011.
2. 5.1 (5) τὸ καθ’ αὑτάς: the review prefers the adverbial idiom ('for their part') over the drafter's 'their own
   share of the world-order'; the note still hedges with κόσμος 'order'. Flagged in case the owner wants the
   other reading kept as an alternative in the note.

## Pass 2 — glossary

gloss.json read in full: 165 new forms and 15 `__broaden__` entries. Each parse was checked against every
place the form occurs in this part's `t`. Six forms come in from earlier parts' gloss.json: σεαυτὸν and
κοινωνικαὶ (009); βούλημα, ὁρμῇ, ὅλα and διαφέρονται (010). The entry for διαφέρονται did not cover 5.1; it was
broadened in 010's gloss.json (010 Pass 2, G8). The same shape and prefix checks pass. Each prefix is checked against the entry as it will stand after the earlier parts are built. Edits to gloss.json were
made by script.

| # | Form | Sev. | What was wrong | Done |
|---|---|---|---|---|
| G1 | οὖ | minor | "(printed οὖ for the usual οὗ)": "the usual" makes the misprint sound like a variant | House form: "ὅς, ἥ, ὅ — printed οὖ for οὗ: who, which; … (ἐξ οὗ, ’from which’)" |
| G2 | οὗν | style | The misprint was given in a parenthesis, not in house form | "οὖν — printed οὗν for οὖν: then, accordingly; particle" |
| G3 | ὦν | minor | "printed ὦν for the usual ὧν" | House form: "ὅς, ἥ, ὅ — printed ὦν for ὧν: …" |
| G4 | εἶς | minor | In 5.6 the print has ἔσῃ εἶς ἐκείνων, smooth breathing. The entry glossed εἷς 'one' without saying the form is misprinted, and pass 1 did not flag it either. The source has εἶς five times (5.6, 6.30, 7.46, 7.70, 11.21) and εἷς seven times, so the slip recurs in the transcription | Now "εἷς, μία, ἕν — printed εἶς for εἷς: one; …". The entry is general, so it will serve the later places |
| G5 | οἵ (`__broaden__`) | minor | The new reading called οἵ in οἵ γε … φιλοῦντες a demonstrative. It is the article οἱ with the participle, given an acute because the enclitic γε follows. 5.1's note says the same: "participle with the article" | Now "ὁ, ἡ, τό — the article οἱ, accented before an enclitic (…)". The old entry is kept whole |
| G6 | ἀναγκάζῃ | style | Gave only "pres. pass. 2 sg.". The form is also pres. act. subj. 3 sg. | Added |
| G7 | καθ (`__broaden__`) | major | 010 also broadens καθ (καθ’ ἡμέραν). Once 010 is built, 011's entry, built on the old seeded entry, no longer contains the current entry, and the build would stop ("__broaden__ must keep the old entry whole") | Rebuilt on 010's broadened entry, adding only the new reading: "κατά + acc. — καθ’ αὑτόν, -ήν, -ούς, -άς, ’by oneself’; τὸ καθ’ αὑτάς, ’for their own part’" |
| G8 | χάριν (`__broaden__`) | major | The same collision: 009 broadens χάριν (λόγου χάριν) | Rebuilt on 009's broadened entry, adding "χάρις — also a favour done or owed (λογίσασθαι τὴν χάριν …); ὧν χάριν, ’for whose sake’" |
| U1 | 5.6 (35) n | minor | The rule-5b note said "ὦν, 'being', makes no sense". ὦν with the circumflex is not the participle (that is ὤν/ὢν). It is the Ionic form of οὖν. The note also did not mention εἶς (G4) | The note's opening is rewritten: "The print has ὦν, a misprint for ὧν, 'whom', and εἶς, a misprint for εἷς, 'one', both corrected here: ὦν, an Ionic form of οὖν, 'then', makes no sense …". The rest of the note is unchanged. `t` was re-asserted identical; the note is 87 words |

Checked and kept:
- δυσόκνως: the adverb of δύσοκνος, 'very reluctant'. Right.
- συνεῖναι: both readings are real forms, the aorist infinitive of συνίημι and the present infinitive of σύνειμι.
  The context (θελήσῃς συνεῖναι τί ποτέ ἐστι) wants the first. Kept as a homograph.
- ἐφίλεις "(with ἄν, unreal)": ἄν stands earlier in the sentence (τὴν φύσιν ἄν σου). Right.
- ποιοῦσι, δραμών, πέφυκα, ἀσκητέον and ὗσον: the parses are right.

Pass 2, gloss.json and units: **2 major, 5 minor, 2 style** (9 changes). A simulated sequential merge of 009 → 012 into the glossary (the build's own checks, nothing written) now passes for all four parts.

For the owner: εἶς for εἷς recurs in the source in later books (6.30, 7.46, 7.70, 11.21). Each needs the same rule-5b note
and a QUESTIONS.md line when its part is drafted, unless the printed page shows Leopold had it and the source is
corrected under rule 5.
