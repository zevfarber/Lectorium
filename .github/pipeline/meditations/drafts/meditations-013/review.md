# meditations-013 — review (5.13–24), pass 1 and pass 2: units only

Adversarial review per runbook §2. Read: runbook.md, conventions.md (house table, README rule 5b), packet.md,
units.json, new-renderings.md, 010's and 012's review.md as models; published 005–012 opened only to check
cross-references. No translation opened; memory of known English versions used only as a red-flag filter on `i`.
gloss.json not opened (the glossary check belongs to a later pass). All edits to units.json by script
(/tmp/mr013/pass1.py, pass2.py); `t` asserted identical to the drafter's file each time; 39 units; no `\n` in
`l`/`i`; every note 15–110 words (longest 100); file format (indent 1, no trailing newline) kept. Unit numbers
are 0-based indices into `sentences`.

Severity: **major** = wrong sense, false claim that misleads, or distinctive echo of a known translation;
**minor** = inexact label/cross-reference/agreement, house-rule slip, dropped word; **style**.

## Pass 1 — notes, Greek → l, l ↔ i, remembered English

| # | Chapter (unit) | Field | Sev. | What was wrong | Done |
|---|---|---|---|---|---|
| 1 | 5.15 (7) | i, n | minor | ἀπαιτήματα ἀνθρώπου: note "what is asked of a man as his due" and i "not required of a man" made them duties laid on a man; the argument (with ἐπαγγέλλεται, τελειότητες) is that they are not what a man as man requires | i "A man as such does not require them, …"; n "'demands, requirements': ἀνθρώπου is most likely the man who makes the demand, so things a man as a man requires, not things asked of him" |
| 2 | 5.15 (9) | i | style | "would not be praised" for ἐπαινετὸς ἦν ('praiseworthy') | "would not deserve praise" |
| 3 | 5.16 (15) | n | minor | χείρω, κρείττω called "contracted" from -ονα: false — the short forms are not contractions of -ονα | "the short neuter plurals of χείρων … κρείττων, beside χείρονα and κρείττονα" |
| 4 | 5.19 (22) | l, n | minor | αὐτή (intensive, answering τὰ πράγματα αὐτά) dropped in `l` and the note's gloss | l "but it itself alone turns …"; n "'it itself alone', the soul, set against the things themselves (τὰ πράγματα αὐτά)" |
| 5 | 5.20 (26) | n | minor | "πρὸ ὁδοῦ is made on it (πρὸ ἔργου)": stated as fact, but πρὸ ὁδοῦ is an old phrase in its own right (Homer, 'forward on the way') | "πρὸ ὁδοῦ, an old phrase (already in Homer) for 'forward on the way', is set beside it" |
| 6 | 5.23 (35) | n | minor | ἑστώς with neuter οὐδέν left unexplained; a reader with the Attic paradigm would take it for masculine or a slip | Added: neuter here with οὐδέν; ἑστώς serves as a neuter beside Attic ἑστός, so the print is not a slip |
| 7 | 5.23 (35) | i | style | "hardly anything stands still" is the familiar wording of this anthologised sentence (forced in sense, not in words) | "almost nothing holds still" |
| 8 | 5.23 (36) | l | style | "(is) a-yawning (gulf)": supplied noun and odd hyphen; ἀχανές is a predicate adjective (new-renderings has l "yawning") | "(is) yawning" |

Pass 1: **0 major, 5 minor, 3 style** (8 changes, all in units.json).

### Points the task named — checked
- **Rule-5b, 5.16 οὐν → οὖν (unit 12)**: a clear misprint (οὐν is no Greek word; the sense allows only the
  particle). Note opens "The print has οὐν, a misprint for οὖν, 'then', corrected here", gives the reason, then
  "The Greek above is left as printed"; `t` has οὐν as printed; `l`/`i` read 'then'/'So'. Accepted.
- **Rule-5b, 5.23 ἤ τε → ἥ τε (unit 35)**: clear — ἤ 'or' cannot open a τε … καί series before οὐσία; the
  article before the enclitic takes an acute and keeps its rough breathing. Note opens in the house form; `t`
  untouched. Accepted.
- **Breathing/accent scan of all 39 `t`**: no further slip. ἑστὼς with οὐδέν is a legitimate later/neuter form
  (Smyth gives ἑστός or ἑστώς), not a misprint — explained in the note (#6), not corrected. ζῆν ἐστιν (enclitic)
  in the 'it is possible' sense is the print's accentuation; not a clear misprint; left.
- **⟨ἀλλὰ δεικτέον⟩ (5.22, unit 33)**: explained where it stands (Leopold's supplement, the manuscripts lack it,
  and what the text would be without it); kept in `l`, read in `i`. Accepted.
- **5.16 "the soul dyed by its thoughts" (unit 11)**: `i` "for the soul is steeped in its impressions as cloth is
  steeped in dye" — built from βάπτεται ὑπὸ τῶν φαντασιῶν with the house "impressions", not the familiar
  "dyed by the thoughts"/"colour of its thoughts". Kept.
- **5.20 "the obstacle becomes the way" (unit 26)**: `i` "what checks this task is made to serve the task, and
  what bars this road is made to carry the journey forward" — rebuilt from πρὸ ἔργου γίνεται … ἐφεκτικόν; no echo
  of the famous compressed form. Kept.
- Other anthologised lines checked for echoes: 5.17 (17), 5.18 (18), 5.19 (21), 5.20 (23), 5.21 (27), 5.23 (34–35,
  #7), 5.24 (38). No distinctive overlap left.

### Cross-references checked (against published meditations-0NN.json)
4.21 τὸ ὑλικόν / τὸ αἰτιῶδες (008) ✓; 3.9 ἐπαγγέλλεται (006) ✓; 3.4 'dyed with justice' (005) ✓; 3.11 'the
natural law of fellowship' and 'citizen of the highest city … households' (006) ✓; 5.8 μή in a like relative
clause (012) ✓; 4.1 τὰ προηγούμενα 'first aims', material made of what is put in their place (007) ✓; 4.43
παραφέρω of things carried past (010) ✓; new-renderings: ἐνθυμέομαι as 012 (5.9) 'take to heart'/'reflect', 005
(3.4) 'have in mind', 008 (4.21) 'consider' ✓; κοινωνία as 006 (3.11) ✓.

### Findings considered and refused
- 5.14 (5) l "rightness of the road" vs n/i "straightness": ὀρθότης is both; `l` keeps the play on κατορθώσεις
  'right-doings', `i` and the note give the road image. Kept.
- 5.14 (4) n "present passive participle" of ἀρκούμεναι: LSJ lists the sense under the passive; true. Kept.
- 5.16 (11) n φαντασθῇς "aorist subjunctive of φαντάζομαι": passive in form, but the label is true. Kept.
- 5.16 (14) i repeats "that" before each step where the Greek has one ὅτι: needed to keep the chain readable as
  the content of the impression. Kept.
- 5.18 (20) n "the wise man should bear as well as these do": interpretive but what δεινόν … ἰσχυροτέρας says. Kept.
- 5.20 (25) i "my impulse or my disposition", "my power of turning things round": 'my' supplied from μοι in the unit
  before; sense unchanged. Kept.
- 5.20 (26) l "a forwarding of the work/road" for πρὸ ἔργου / πρὸ ὁδοῦ: idiomatic, not word-for-word, but the
  note gives the literal 'before the work'. Kept.
- 5.22 (33) i "you must not be angry" for impersonal ὀργιστέον: self-address 'you' is the house rule; `l` keeps
  "one must". Kept.
- 5.23 (37) n ἐνοχλήσαντι "most likely '(over a thing) that has troubled'": the construction is genuinely
  compressed and the note says so. Kept.
- 5.21 (29) n "what he elsewhere calls the ruling part": the term stands in published parts (2.2, 3.4); hedged
  "most likely". Kept.
- Every other grammatical label checked true (συνέστηκα, φθαρήσεται, ὑπέστη/ὑπέστην, καταταχθήσεται, μεταβαλεῖ,
  κἀγώ, ἐπανιόντι dat. of reference, κἄν + διοικῆται, πεπερασμένας, ῥητέον, ἐπιβάλλει + dat., οὐ τοίνυν οὐδέ,
  unreal condition with ἦν, ἀπροσδεῆ acc., ὅσῳπερ … τοσῷδε, ἀνέχηται without ἄν, βάπτε, dat. of means,
  ἔστι + inf., κατεσκεύασται, γεγόναμεν, philosophical imperfect ἦν, gen. of comparison, articular infinitives in
  5.17, πέφυκε, οὐχί, ἤτοι … ἤ, δεινόν + acc. & inf., neuter pl. with sing. verb, καταξιώσῃ, προσυφεστῶτα,
  -τέον adjectives, ad sensum αὐτούς, ἧσσον, ἐμποδισθείη ἄν, τίμα, ὁμογενές + dat., ἐπὶ σοῦ, τοῦ βεβλάφθαι,
  ἔπαγε, βέβλαμμαι, ἐνθυμοῦ, παρῳχηκότος, ᾧ with ἐναφανίζεται, φυσώμενος/σπώμενος, μέμνησο, ὀλίγιστον,
  ἀφώρισται, πόστον).

## Pass 2 — units.json again (gloss.json not checked)

Every unit re-read (l, i, n against t), with a particle-by-particle check of `l` ↔ `i`.

| # | Chapter (unit) | Field | Sev. | What was wrong | Done |
|---|---|---|---|---|---|
| 9 | 5.20 (25) | i | style | Connective δέ, kept in `l` ("And by these"), dropped in `i` | "And by these some particular action might be hindered, …" |

Every pass-1 edit re-read in place; no new findings. `t` re-asserted identical (39 units).

## Totals
- Pass 1: 0 major, 5 minor, 3 style (8).
- Pass 2, units: 0 major, 0 minor, 1 style (1).
- Pass 2, gloss.json: to follow.
- new-renderings.md: checked, no change (ἀχανής l "yawning" now matches unit 36).

## For the owner / the run
1. Two rule-5b corrections (5.16 οὐν → οὖν; 5.23 ἤ τε → ἥ τε): README rule 5b wants each recorded in QUESTIONS.md
   with its place; this review did not touch QUESTIONS.md. Not known whether the slips are Leopold's or the
   transcription's. The glosser should give οὐν and ἤ (5.23) the house "printed X for Y" entry form.
2. ἑστὼς (5.23) is kept as printed and explained as a neuter by-form; if Leopold's page prints ἑστός, the source
   would need fixing under rule 5 and the note's last clause changing.

## Pass 2 — glossary

Every entry of gloss.json (new forms and __broaden__) read against every occurrence of its form in this part (lemma, meaning, parse; general to the form; typographic ’; new entries under 230 characters; homographs joined by “ · ”). gloss.json edited by script; units.json not changed (no gloss check exposed an outright error in it).

οὐν (5.16) and ἤ for ἥ (5.23) now in the house “printed X for Y” form; flagged doubtful parses (προσυφεστῶτα, ἑστώς) checked: προσυφεστῶτα stays “sense uncertain”, ἑστὼς broadening (as printed, agreeing with neut. οὐδέν) consistent with unit 35.

| Form | Where | Sev. | What was wrong | Done |
|---|---|---|---|---|
| οὐν | new | minor | misprint entry put in the house form for rule-5b readings (lemma first, then “printed X for Y”), as οὗν, ὦν, εἶς | οὖν — printed οὐν for οὖν: then, accordingly; particle |
| κρείττω | new | style | form is also masc./fem. acc. sg.; entry must be general to the form | κρείττων, -ον — better, stronger; neut. nom./acc. pl. or masc./fem. acc. sg. (contracted from κρείττονα) |
| σπώμενος | new | style | -όμενος is mid./pass.; “pass.” alone too narrow | σπάω — pull, drag; mid./pass. be pulled, convulsed; pres. mid./pass. part. masc. nom. sg. |
| ἀφαιρούμενός | new | style | -όμενος is mid./pass.; the gloss itself gives a middle sense | ἀφαιρέω — take away; mid. take from oneself; pass. be deprived of; pres. mid./pass. part. masc. nom. sg. (accent from enclitic τι) |
| προσυφεστῶτα | new | style | -ῶτα is also masc. acc. sg. | προσυφίσταμαι — subsist besides, be present to (rare, sense uncertain); perf. act. part. neut. nom./acc. pl. or masc. acc. sg. |
| μακρὸν | new | style | -όν adj. is also masc. acc.; and neut. nom. | μακρός — long; masc. acc. or neut. nom./acc. sg. (ἐπὶ μακρόν, ’for a long time’) |
| οὐδέτερον | new | style | also neut. acc. / masc. acc. | οὐδέτερος — neither of two; neut. nom./acc. or masc. acc. sg. (as pronoun) |
| ὑπέστην | new | style | name the tense (root aorist, intrans.) | ὑφίστημι — come to a stand; intrans. aor., come to subsist, come into being; aor. 2 act. 1 sg. |
| βλαβερόν | new | style | -όν adj.: neut. nom./acc. or masc. acc.; entry must be general to the form | βλαβερός, -ά, -όν — harmful; neut. nom./acc. or masc. acc. sg. |
| μανικόν | new | style | -όν adj.: neut. nom./acc. or masc. acc.; entry must be general to the form | μανικός — mad, frenzied; neut. nom./acc. or masc. acc. sg. |
| ἐνστατικόν | new | style | -όν adj.: neut. nom./acc. or masc. acc.; entry must be general to the form | ἐνστατικός — apt to obstruct, obstructive; neut. nom./acc. or masc. acc. sg. (τὸ ἐνστατικόν, ’what obstructs’) |
| ἐφεκτικὸν | new | style | -όν adj.: neut. nom./acc. or masc. acc.; entry must be general to the form | ἐφεκτικός — apt to hold back, checking (ἐπέχω); neut. nom./acc. or masc. acc. sg. (τὸ ἐφεκτικόν, ’what holds back’) |
| ἀκαριαῖόν | new | style | -όν adj.: neut. nom./acc. or masc. acc.; entry must be general to the form | ἀκαριαῖος — momentary, extremely brief; neut. nom./acc. or masc. acc. sg. (accent from the following enclitic σοι) |
| οἰκειότατον | new | style | -όν adj.: neut. nom./acc. or masc. acc.; entry must be general to the form | οἰκεῖος — one’s own, akin; superlative οἰκειότατος, nearest to oneself; neut. nom./acc. or masc. acc. sg. |
| ἀχανές | new | style | neut. -ές is nom. or acc. | ἀχανής, -ές — gaping, yawning, vast; neut. nom./acc. sg. |
| ὁμογενές | new | style | neut. -ές is nom. or acc. | ὁμογενής, -ές — of the same kind, akin (+ dat.); neut. nom./acc. sg. |
| ἐναργὲς | new | style | neut. -ές is nom. or acc. | ἐναργής, -ές — plain, evident, clear; neut. nom./acc. sg. |
| ἐπιβάλλον | new | style | neut. participle is nom. or acc. | ἐπιβάλλω + dat. — fall to, belong to; pres. act. part. neut. nom./acc. sg. |
| ἤ | __broaden__ | minor | added reading put in the house form for a misprint, matching the existing ἥ entry (ὁ, ἡ, τό — … acute before the enclitic τε) | ἤ — printed ἤ for ἢ: or; than (disjunctive and comparative particle) · ὁ, ἡ, τό — printed ἤ for ἥ: the; fem. nom. sg., acute before the enclitic τε (ἥ τε οὐσία) |

Chain check: the four gloss.json files were run, in order 013 → 016, through a copy of the build (build_meditations.py, unchanged, on a copy of the repository files under /tmp/mgc2/repo) and through a stricter replica of its glossary checks (every __broaden__ entry must START with the entry as the earlier parts leave it; no form added twice; every token covered). All four BUILT and validate_meditations.py printed PASS for each; nothing written outside drafts/.
