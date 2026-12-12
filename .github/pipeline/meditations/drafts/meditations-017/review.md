# meditations-017 — review (6.30–42), passes 1 and 2: units only

This is an adversarial review under runbook §2. Files read: runbook.md, conventions.md (the house table),
README rule 5b, QUESTIONS.md, packet.md, units.json, new-renderings.md, and 016's review as the model. Published
001–016 were searched only to check cross-references and earlier renderings. The archived source (JSON and the
Perseus TEI) was read only to test the misprints. No translation was opened. Memory of known English versions was
used only as a red-flag filter on `i`.

All edits were made by script (/tmp/mr017/edit.py, pass1_017.py, pass1b.py, pass2.py). Each run asserted that
`t` was unchanged against the drafter's file (48 units). The units still tile the packet's 13 blocks exactly, and
the source sha matches parts.json. The file format is kept (indent 1, no trailing newline). No gloss.json exists
yet, so the glossary check is left for the second-pass glossary review. Unit numbers are 0-based indices into
`sentences`.

Severity: **major** = wrong sense, a false claim that misleads, or a distinctive echo of a known translation.
**minor** = an inexact label, cross-reference or agreement, or a house-rule slip. **style** = everything else.

## Pass 1: notes, Greek → l, l ↔ i, remembered English

| # | Chapter (unit) | Field | Sev. | What was wrong | Done |
|---|---|---|---|---|---|
| 1 | 6.30 (0) | i | minor | γίνεται γάρ: `i` dropped the γάρ ("; it does happen") | "; for that does happen." |
| 2 | 6.30 (2) | i | minor | "to remain, to the end": nothing in the Greek says "to the end". συμμένω is "hold together, last" (so the note) | "Strive to stay whole, …" (reworded again in pass 2, #34) |
| 3 | 6.30 (2) | n | style | "φιλοσοφία has no article: philosophy is spoken of almost as a person". Abstract nouns often go without the article, so the missing article proves nothing | "φιλοσοφία, the subject of ἠθέλησε, is almost a person here, the maker who meant to shape you." |
| 4 | 6.30 (4) | n | minor | εἶς καρπός: the print has εἶς ('you are') for εἷς ('one'). QUESTIONS.md (third wave) already lists 6.30 as needing this note, and 011 corrected the same slip at 5.6. The draft said nothing | The note now opens in the house form: "The print has εἶς, a misprint for εἷς, 'one', corrected here … The Greek above is left as printed." |
| 5 | 6.30 (5) | i | minor | "his evenness in all things" has the wording of a well-known older version | "his even temper on every occasion" |
| 6 | 6.30 (6) | i | minor | "…without first looking into it thoroughly and understanding it clearly" is close to the shape of a known version | "how he would never let a thing pass at all until he had first looked well into it and plainly understood it;" |
| 7 | 6.30 (7) | i | minor | "blamed him unjustly, and did not blame them in return" is near-verbatim with a known version | "how he put up with those who found fault with him unfairly, and found none with them in return;" |
| 8 | 6.30 (8) | n | minor | Rule 5b. The misprint ὠς was noted at the end, with "the Greek above is left as printed" and no correction claimed | The note now opens "The print has ὠς, with a smooth breathing, a misprint for ὡς, 'how', corrected here: ὠς is no Greek word … The Greek above is left as printed." |
| 9 | 6.30 (13) | n | minor | False label: "κρεῖττον … with the later -ττ-". -ττ- is the Attic spelling, and -σσ- is the later one (conventions, Notes) | "in the Attic spelling with -ττ-; the later spelling is -σσ-, as ἧσσον in 6.35." |
| 10 | 6.30 (14) | n | minor | Rule 5b, ἠ for ἡ: same fault as #8 | The note opens in the house form; the old closing sentence was removed |
| 11 | 6.31 (15) | i | style | The second πάλιν (πάλιν ἐγρηγορώς) was dropped, though `l` keeps it | "now you are awake again" |
| 12 | 6.32 (18) | i | style | δέ γε marks a contrast, but `i` had "and" | "but whatever is its own working" |
| 13 | 6.32 (19) | i | minor | "only with the present one": τὸ παρόν is the present, not "the present one". ἤδη was rendered "now", against the note's "already" | "…concerned only with the present; … are themselves already among the things that make no difference." |
| 14 | 6.33 (21) | n | minor | Rule 5b, οὗν: same fault as #8 | House form; the closing sentence was removed |
| 15 | 6.34 (23) | i | **major** | Ἡλίκας 'how great' was dropped ("What pleasures …"), and "have been enjoyed by bandits …" has the passive shape of a well-known version | "How great are the pleasures that bandits, catamites, parricides and tyrants have enjoyed!" |
| 16 | 6.34 (23) | n | style | "a man, usually grown," is a claim the note does not need | Cut |
| 17 | 6.36 (26) | i | **major** | This chapter is much anthologised. The drafted list of colon headings ("Asia and Europe: corners … Every sea: a drop … Athos: …") has the distinctive layout of a well-known modern version | Rebuilt as in the Greek: the predicates are nouns, and the genitive is repeated. "Asia and Europe are corners of the world; every sea, a drop of the world; Athos, a little clod of the world; the whole of present time, a pinprick of endless time." |
| 18 | 6.36 (28) | n | minor | Rule 5b, ἣ for ἢ: same fault as #8 | The note now opens "The print has ἣ, a misprint for ἢ, 'or', corrected here: the relative ἥ has nothing to refer to …" |
| 19 | 6.36 (29) | i | minor | "the lion's gaping jaws … everything that does harm" echoes a known version. καί 'even' was dropped. κακουργία is 'mischief, evil-doing' (so the note) | "So even the lion’s open maw, and poison, and every kind of mischief, …" |
| 20 | 6.38 (34) | l | minor | `l` had "for this too is", but the note has καὶ γάρ, 'for indeed'. The two contradicted each other | "for indeed this is in-sequence to another" |
| 21 | 6.38 (34) | n | style | The note glossed 'tensional motion' against `l` and the new row's "tensile motion" | 'tensile motion' |
| 22 | 6.39 (35) | i | minor | "…but love them truly" is close to a well-known version's close | "Fit yourself to the things that were allotted along with you, and love the people who drew their lot with yours, but love them genuinely." (`l` keeps "but truly") |
| 23 | 6.40 (36) | i | minor | "and yet … the one who made it is not there" is close to a known version | "and yet with these the maker is gone, out of the way." (ἐκποδών) |
| 24 | 6.40 (36) | n | minor | "πᾶν goes with all three", while `l` and `i` attach it to σκεῦος ("every / any implement") | "πᾶν, 'every', agrees with σκεῦος and gathers up the list." |
| 25 | 6.40 (37) | n | minor | Rule 5b, κατασκευάσοσα: same fault as #8 | House form, with the reason (only the feminine aorist participle κατασκευάσασα agrees with δύναμις) |
| 26 | 6.40 (38) | i | style | "if you are and live as it intends" is not English | "if you keep yourself and conduct your life as it intends" |
| 27 | 6.41 (40) | i | style | "the missing or the falling" | "the missing or the falling into it" |
| 28 | 6.42 (43) | i | minor | παρακολουθητικῶς: the house `i` for παρακολουθέω is "follow closely", but `i` had "following what they do" | "some knowingly and following closely what they do" |
| 29 | 6.42 (43) | n | style | "οἶμαι … marks a quotation from memory" states as fact what is an inference | "suggests he is quoting from memory" |
| 30 | 6.42 (44) | i | minor | The Greek has two subjects (καὶ ὁ μεμφόμενος καὶ ὁ ἀντιβαίνειν πειρώμενος), as `l` has. `i` made them one man by apposition | "…and the grumbler too does more than his share, and so does the man who tries to resist what happens and undo it; …" |
| 31 | 6.42 (47) | i | style | "do not you become" is archaic word order | "but you, for your part, must not become a part like the cheap, silly line in the play that Chrysippus mentions." |
| 32 | new-renderings.md | ἐνέργημα | minor | The row did not say that 007 (4.2) already published ἐνέργημα as `l` "act", `i` "action" | Added "007 (4.2) has `l` "act", `i` "action", published before this row" |
| 33 | 6.30, 6.33, 6.41 (9, 20, 21, 42) | l, i | style | ASCII apostrophes inside words (QUESTIONS: align to ’) | Changed to ’ in `l`/`i`. Notes keep ASCII quote marks for glosses, as 016 does |

Pass 1: **2 major, 21 minor, 10 style** (33 changes: 32 in units.json, 1 in new-renderings.md).

### Special points: checked

- **The five misprints left as printed by the drafter (ὠς, ἠ 6.30; οὗν 6.33; ἣ 6.36; κατασκευάσοσα 6.40), plus εἶς
  at 6.30.** The archived JSON and the Perseus TEI both have all six. Neither carries an apparatus, so whether a
  slip is Leopold's or the digitisation's cannot be settled from `source/`. Rule 5b applies all the same: it
  covers the printed source, whoever made the slip. Each slip has only one possible reading. ὠς and ἠ, unaccented
  and with the smooth breathing, are not Greek words. οὗν does not exist. ἥ has no antecedent and the sense is
  'or'. κατασκευάσοσα is not a form. εἶς 'you are' makes no sense before καρπός. All six are of classes already
  corrected in this work: ἣ/ἢ at 4.20, 4.36, 4.44 and 6.14; οὗν at 5.6 and 6.10; εἶς at 5.6. This pipeline's
  practice (002–016) is to keep `t` exactly as the source, read the correction in `l` and `i`, and open the note
  "The print has X, a misprint for Y, corrected here … The Greek above is left as printed." `l` and `i` already
  read the corrections, so only the notes were changed (#4, 8, 10, 14, 18, 25). **`t` was not touched.**
- **Factual claims in 6.42.** Heraclitus's saying that sleepers are workers and fellow-workers is known only from
  this passage, so "not known from any other source" stands. Chrysippus headed the Stoa in the later third
  century BC. The comedy-verse comparison is reported by Plutarch (in his polemic against the Stoics on common
  conceptions), and the note's account of it is right. Kept.
- **Famous passages re-tested against remembered English:** 6.30 (#1, 5–7, and see refused), 6.36 (#17, 19),
  6.37 (pass 2, #36), 6.39 (#22), 6.40 (#23), 6.42 (#28, 30). The rest of 6.30 and 6.42 follow the Greek's own
  order and words and were kept.
- **Editorial signs.** ⟨αὐτῷ⟩ (unit 11), ⟨τῶν⟩ and ⟨τι⟩ (unit 13) are each explained where they stand. `l` keeps
  the brackets and `i` reads the words. Accepted.
- **New renderings vs the table.** ἀπροαίρετος "outside-choice" / "outside your will" agrees with the house
  προαίρεσις row. τὰ ἐφ’ ἡμῖν agrees with ἐπὶ σοί. κατ’ ἐπακολούθησιν agrees with 005 (3.2): `l` "by way of
  consequence", `i` "follow as consequences". ἐπιγέννημα, συνεργέω, σύμπνοια and τονικὴ κίνησις clash with no
  existing row. ἐνέργημα: see #32.

### Cross-references checked
6.16 περιττώματα (016, `i` "residue") ✓. 6.41 θεοῖς with μέμφομαι, cited from unit 7 ✓. 6.35 ἧσσον, cited in #9 ✓.
House rows used in the notes (πράξεις κοινωνικαί, σοφιστής, κατάληψις, κόσμος, ἐπὶ σοί) ✓. No reference points to
an unpublished part except this one.

### Findings considered and refused
- 6.30 (5) i "Do everything as a pupil of Antoninus" matches known versions. It is the bare Greek (πάντα ὡς
  Ἀντωνίνου μαθητής), and the part's title rests on it. Kept.
- 6.30 (4) i "Life is brief": the proverbial wording is avoided ("brief", not "short"). The two "Life …" sentences
  keep βίος and ζωή apart, as the note explains. Kept.
- 6.32 (17) n: διαφέρεσθαι is hedged ("exact sense … uncertain"). That is right: the middle usually means
  'differ, quarrel'. Kept.
- 6.37 (31) n: ἀιδίου "printed without its diaeresis" is the edition's habit (cf. 016's προι-), not a misprint.
  It is noted without a correction. Kept.
- 6.38 (33) i "in a manner of speaking" for τρόπον τινά: an older version has "in a manner", but the phrase is
  ordinary English and softens as the note says. Kept.
- 6.38 (34) i "breathing-together" is hyphenated in `i`, as the new row prescribes. It is odd English, but it marks
  a technical term. Left for the owner.
- 6.41 (40) n: ὑποστήσῃ is called an "aorist subjunctive … in the middle". It is aorist middle subjunctive, 2nd
  singular. The note is not wrong, only brief. Kept.
- 6.35 (25) i "reasoning of their craft" against "his own reason": the λόγος pun is weakened, but the shared root
  stays visible and the note spells it out. Kept.
- 6.42 (44) n ἐκ περιουσίας: the two readings are given and the English takes "abundantly". Defensible. Kept.

## Pass 2: units.json re-read in full

| # | Chapter (unit) | Field | Sev. | What was wrong | Done |
|---|---|---|---|---|---|
| 34 | 6.30 (2) | i | style | Pass 1's "Strive to stay whole, the kind of man …" read awkwardly | "Strive to stay all of a piece, just such a man as philosophy wanted to make of you." |
| 35 | 6.30 (8) | n | minor | Pass 1's reason "ὡς opens every item of the list" is untrue: τὸ βέβαιον and οἷος μένειν open items too | "ὡς opens the items on either side." |
| 36 | 6.37 (31) | i | minor | "See what is now, and you have seen it all" turned Marcus's third person into a command, and "you have seen it all" has the shape of a known version | Back to the Greek's person: "Whoever has seen what is now has seen everything: …" (the note's 'the one who has seen' now agrees) |
| 37 | 6.40 (37) | n | style | "gives a form" | "gives a Greek form" |

Pass 2: **0 major, 2 minor, 2 style** (4 changes). Every pass-1 edit was re-read in place. `t` was re-asserted
identical (48 units), and the units tile the packet. Every note is 36–100 words. There is no `\n` in `i`, and no
translator is named.

## Totals
- Pass 1: 2 major, 21 minor, 10 style (33).
- Pass 2: 0 major, 2 minor, 2 style (4).
- gloss.json: not yet written, so not checked.

## For the owner / the run
1. Rule-5b corrections in this part, to add to QUESTIONS.md (this review did not touch it): 6.30 εἶς → εἷς, ὠς →
   ὡς, ἠ → ἡ; 6.33 οὗν → οὖν; 6.36 ἣ → ἢ; 6.40 κατασκευάσοσα → κατασκευάσασα. Check them against Leopold's page as
   before.
2. Tell the glosser that ὠς, ἠ, οὗν, ἣ, εἶς and κατασκευάσοσα are misprints. Their entries should be in the house
   misprint form ("printed X for Y"), with a reading added to the existing entries where the form already exists.

## Pass 2 — glossary

Checked against conventions.md "Glossary entries" and runbook §2. All 160 new entries in `gloss.json` were checked
against every occurrence of the form in the units of 017 and 018 (ζωῆς also occurs at 6.47). All 310 known
forms used in 017/018 were checked against all their occurrences, not just the first few. Every `__broaden__`
starts with the current published entry exactly. Shape, ’-only and the 230-character limit hold for every new entry.
None of the new forms is already in the glossary, and none is also defined in 018's gloss. Edits by script
(/tmp/mgc017/fix.py), with assertions.

| Form | What was wrong | Done |
|---|---|---|
| παρῆκε | "aor. act. 3 sg. (or impf.)": the imperfect is παρίει, so it can't be read as one; the note (6.30) rightly says aorist | "aor. act. 3 sg." |
| ἠνώχλουν | lemma ἐνοχλέω right; did not give 1 sg. as a possible reading or say where the double augment falls | "impf. act. 3 pl. (or 1 sg.), augmented in both prefix and stem" |
| μέμψασθαί | accent from the enclitic σε not explained (its siblings παραδέξεταί, ὄνειροί explain theirs) | added |
| οἰκήσει | genuine homograph, fut. of οἰκέω, missing | "· οἰκέω — dwell, inhabit; fut. act. 3 sg. (or fut. mid. 2 sg.)" |
| πολεμίου | στάσιν πολεμίου 'an enemy’s stance': noun use missing | "as noun ὁ πολέμιος, the enemy" |
| πατραλοῖαι | right; Attic by-form added for the lemma | "πατραλοίας (= πατρολῴας)" |
| βωλάριον | "neut. nom. sg." only | "neut. nom./acc. sg."; diminutive of βῶλος |
| ἀνάνηφε | present imperative confirmed (the aorist would be ἀνάνηψον) | that added to the entry |

Broadened (known forms whose entry did not cover the use here):
αὐτῷ (ἐν τῷ αὐτῷ, 'the same', 6.30), πέλαγος (entry acc. only; nom. at 6.36), οἷος (οἷος μένειν, + inf.),
οἷόν (masc. acc. correlative, τοιοῦτος … οἷόν σε, 6.30), ἀγαθόν and σεμνόν (masc. acc. with σεαυτόν, 6.30),
κατ (ἄλλος κατ’ ἄλλο, 6.42). 018 also broadens κατ (κατ’ ἰδίαν), so both parts now carry the same combined entry. That way the 018 build still finds the 017 entry inside its own.

Checked and left as they are: the glosser's six broadens (δίαιταν, λόγον, λόγου, παρὰ, ἀναιρεῖν, ἔφερεν), all
correct. The misprints ὠς, ἠ and κατασκευάσοσα each say what they are misprints for. The published entries for
εἶς, οὗν and ἣ already say "printed … for …". Notes v. glossary: no contradictions in 017. The 6.30 note on
παρῆκε agrees with the corrected entry.

Pass 2 glossary: 8 new entries corrected, 7 broadens added or extended, 0 notes changed.
