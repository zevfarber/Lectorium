# meditations-033 — review (11.1–12), passes 1 and 2: units only

Adversarial review under runbook §2. Files read: runbook.md, conventions.md (the house table), README rule 5b,
packet.md, units.json, new-renderings.md, and 031's and 032's reviews as the model. Published 001–032 were searched
only to check cross-references and earlier renderings. No translation was opened. Memory of known English versions
was used only as a red-flag filter on `i`.

All edits were made by script (/tmp/mr033/scripts/pass1.py, pass2.py, rend.py). The drafter's files are backed up in
/tmp/mr033/033/. Each run asserted that `t` was unchanged (54 units), that title/titleEn/part were unchanged, and that
`l`/`i` hold no ASCII apostrophe. The file format (indent 1, no final newline) is kept. Unit numbers are 0-based.

Severity: **major** = wrong sense, a false claim that misleads, or a distinctive echo of a known translation.
**minor** = an inexact label, cross-reference or agreement, or a house-rule slip. **style** = everything else.

## Pass 1: notes, Greek → l, l ↔ i, remembered English

| # | Chapter (unit) | Field | Sev. | What was wrong | Done |
|---|---|---|---|---|---|
| 1 | 11.1 (2) | n | minor | ἐπιστῇ "aorist subjunctive … from ἐφίσταμαι": the form is the intransitive second aorist of ἐφίστημι | "the intransitive second aorist of ἐφίστημι" |
| 2 | 11.1 (6) | i | minor | "has seen everything that has been and everything that will be" is the familiar wording of a well-known older version | "has seen all that has come to be and all that is to come, so alike in form is it all" (τὰ γεγονότα / τὰ ἐσόμενα) |
| 3 | 11.8 (36) | l, i, n; new-renderings | minor | πολίτευμα: the new row ("commonwealth" / "civic body") clashed with published 007 (4.4), which has `l` "polity", `i` "body politic" for the same word | Aligned to 4.4: `l` "the whole polity", `i` "the whole body politic", note "(as 4.4)"; the row now reads "polity" / "body politic", as 007 (4.4) |
| 4 | 11.8 (40) | n | style | gloss "'whatever the planters say'" against `l` "gardeners" | "'whatever the gardeners say'" |
| 5 | 11.9 (42) | i | minor | "…sound action; then do not let them…" lost ὥσπερ … οὕτως, which `l` and the note keep | "…sound action; just so, do not let them…" |
| 6 | 11.10 (46) | i | style | "No nature falls short of art" used the English of ἀπολείποιτο (next unit) for χείρων | "‘No nature is inferior to art’" |
| 7 | 11.10 (47) | n | minor | τελεωτάτη "superlative of τέλειος": the form is from τέλεος | "superlative of τέλεος (τέλειος)" |

Pass 1: **0 major, 5 minor, 2 style** (7 findings, 9 field edits plus one new-renderings row).

### Special points: checked

- **Misprints (rule 5b).** `t` untouched.
  - 11.5 (18) ὴ (no breathing) for ἢ: note opens "The print has ὴ, a misprint for ἢ, … corrected here." and closes
    "The Greek above is left as printed." ✓; `l`/`i` read "except" ✓.
  - Scan of all forms (breathings, double/missing accents, grave before punctuation): nothing else. Ὠιδῆς (11.2) is
    ᾠδῆς with capital and iota adscript, explained ✓. προιόντι (11.9) without diaeresis: noted as the source's
    printing, as 029 (10.6) and 030 (10.12) did; not a 5b correction ✓.
- **Editorial signs.** ⟨τὸ⟩ (11.8, 39) said to be Leopold's, and what the article does ✓. [Εἰ μὲν] (11.11, 51)
  explained as Leopold's deletion, kept in `l` in brackets, out of `i` ✓. The parenthesis in 11.1 (1) noted as an
  aside ✓. Quotation marks in 11.10 (46) explained ✓.
- **11.6 verse lines vs 020 (7.38–41).** (22) `l` and `i` are identical to 020's 7.41 ✓ (the Greek differs only in the
  capital and the final stop, so the validator will not enforce it, but the English matches). (24) `i` "One must not
  be angry with things" = 7.38's first clause ✓; `l` drops "one ought" because χρεών is not quoted, and the note says
  so ✓. (26) `l` "To reap life like a fruitful ear (of grain)" and `i` "Life has to be harvested like a ripe ear of
  grain" = 7.40's first line ✓. Attributions (Antiope; Euripides, Bellerophon; Hypsipyle) agree with 020's notes ✓.
- **Source claims.** 11.6 (20) ἰὼ Κιθαιρών: Oedipus' cry in Sophocles' Oedipus the King (1391), the mountain where
  he was exposed ✓. Old Comedy "Aristophanes", New "Menander", Diogenes of Sinope: standard ✓. 11.10 saying: "where it
  comes from is not known for certain" ✓.
- **Drafter's doubts.**
  - 11.3 (14) ὡς οἱ Χριστιανοί: the note says some editors think it a reader's gloss and that Leopold prints it; the
    Greek cannot settle it ✓. `i` "mere combativeness, like that of the Christians" is our own, not the familiar
    "sheer obstinacy" ✓.
  - 11.8 (40) ὅ τι ποτὲ λέγουσιν οἱ φυτουργοί hedged ✓; (41) Ὁμοθαμνεῖν … hedged, "perhaps a separate jotting" ✓.
  - 11.10 (50) διαφερώμεθα πρὸς τὰ μέσα hedged ✓.
  - 11.12 (53) σπειρᾶται: the note's grammar is right (an -άω verb has -ᾶται in indicative and subjunctive alike), the
    variant σπείρηται is given and the sense called uncertain. Not a 5b case (a doubtful reading) ✓.
- **Famous passages re-tested.**
  - Changed: 11.1 (6).
  - Kept: 11.1 (1) "gathers for itself the fruit it bears"; (4) "I have received all that is mine" (ἀπέχω, the receipt
    word, given its own English); (5) "will see nothing newer"; 11.3 (13–14) built from the grammar, exclamation at the
    end; 11.4 (15) "I have done something for the community; then I have been benefited" (Leopold has no question
    mark); 11.7 (32) "lends itself to philosophy like the one you happen to hold now"; 11.8 (33–36) "cannot help being
    severed", "split off from a single man", "at the same stroke"; 11.12 (53) "keeps its own form as a sphere".
- **New renderings vs the table.** ἀτυφία by τῦφος ✓; ὑπόθεσις = 022 (8.1) ✓ (031, 10.31 "subject" checked) ✓;
  σύμπνους by σύμπνοια ✓; παλιγγενεσία no earlier use ✓; σχέσις (of a dancer) by 7.60 ✓; πολίτευμα changed (#3).
- **House rows checked.** τὰ ἴδια / λογικός ✓; τέλος ✓; ὁ κόσμος "world-order" / "world" ✓; αἰών "eternity" /
  "endless time" ✓; τὰ ὅλα ✓; νοῦς ✓; αἰδώς "modesty" / "self-respect" ✓; ὁ ὀρθὸς λόγος ✓; ἀρετή absolute "virtue"
  (11.2) ✓; σβέσις family "be quenched" / "be put out", σκεδάννυμι ✓; κρίσις "judging" / "judgment" ✓; κοινωνικῶς ✓;
  πρόχειρος ✓; θεώρημα "theories" / "points of theory" ✓; κατασκευή ✓; τὰ συμβαίνοντα ✓; παιδαγωγός "a boy's tutor" ✓;
  σκοπός "target" ✓; κοινωνία "fellowship" ✓; ἐνίσταμαι ✓; εὐμένεια ✓; κωλύω "prevent" ✓; δυσχεραίνω "be vexed" /
  "chafe" ✓; συγγενής "kin" ✓; ἡ κοινὴ φύσις ✓; τὰ μέσα ✓; ἀπρόπτωτος family ✓; μεταπτωτός family ✓; κρῖμα "verdict" ✓.

### Cross-references checked
- 11.1 (6) "as 6.37" ✓ (017, unit 31: πάντα γὰρ ὁμογενῆ καὶ ὁμοειδῆ).
- 11.2 (11) "as 7.60" ✓ (021, unit 17: σχέσις set against κίνησις).
- 11.3 (13) "as 5.33" ✓ (014, unit 33: σβέσις).
- 11.4 (16) "as in 11.3" ✓.
- 11.6 (21–26) 7.38, 7.40, 7.41 ✓ (020, units 32, 34, 35).
- 11.7 (32) "as 8.1" ✓ (022, unit 1: ἡ ὑπόθεσις, `i` "station in life").
- 11.8 (38) "as 9.23" ✓ (027, unit 22: συμπληρωτικός).
- 11.10 (49) "5.16 and 5.30" ✓ (013 unit 15; 014 unit 20).
- 11.12 (53) "Empedocles' sphere, quoted in 8.41" ✓ (024, unit 30).

### Findings considered and refused
- 11.1 (8) διήνεγκε called gnomic, `l` present "differ": ἄρα with a past tense can also mean "turns out to have
  differed"; either way the English holds. Kept.
- 11.2 (10) `i` "you will be ashamed to say yes" for διατραπήσῃ: interpretive but what the note explains. Kept.
- 11.6 (28) `i` "with a boy’s tutor’s frankness": awkward, but the house παιδαγωγός row. Kept.
- 11.6 (30) `i` "since little by little it slipped down": ἥ is relative, but the causal colour is what the question
  implies. Kept.
- 11.8 (41) `i` "Grow on the same stock, yes, but do not share the same principles": one guess among several, and the
  note says so. Kept.

## Pass 2: units.json and new-renderings.md re-read in full

Every edit was re-read in place; `t`, title, titleEn and part re-asserted identical to the backup. No further change.
Pass 2: **0 major, 0 minor, 0 style**.

## Totals
- Pass 1: 0 major, 5 minor, 2 style (7).
- Pass 2: none.

## For the owner / the run
1. Rule-5b correction for QUESTIONS.md: 11.5 ὴ for ἢ (t kept as the source).
2. For the glosser: ὴ is a misprint form (gloss as ἤ, 'or, than'); ὠιδῆς and the like key with the iota adscript as
   printed; προιόντι (no diaeresis); σπειρᾶται (σπειράομαι, ind. or subj.; reading doubted); ὁμοθαμνεῖν,
   ὁμοδογματεῖν very rare.
3. Open doubts: 11.3 ὡς οἱ Χριστιανοί (gloss?); 11.8 ὅ τι ποτὲ λέγουσιν οἱ φυτουργοί and Ὁμοθαμνεῖν …; 11.10 the
   source of the saying, and διαφερώμεθα πρὸς τὰ μέσα; 11.12 σπειρᾶται.

## Pass 2 — glossary

Checked against conventions.md "Glossary entries", runbook §2 and the errors found in 029–032. All 162 new entries in `gloss.json` were checked
against every occurrence of the form in the units of 033–038, and all known forms used here against all their
occurrences, in full sentences. Every `__broaden__` starts with the then-current entry exactly (chained in part order
033→035). Shape, ’-only and the 230-character limit hold for every new entry. Edits by script (/tmp/mgc033/fix.py),
with assertions; `t` untouched. The merge was simulated (033, 034, then 035, onto the published glossary, tokenised as
med_lib does): no key is redefined, every broaden keeps the old entry whole at its start, and every form is covered
at its own part's build.

| Form | What was wrong | Done |
|---|---|---|
| πλῆρες | '(or masc./fem. acc. sg.)' wrong: that is πλήρη | dropped |
| σπειρᾶται | 'or from σπείρω … the note says doubtful': σπείρω cannot give this form (it would be σπείρεται/σπείρηται), and the entry quoted the note | 'σπειράομαι — be coiled, roll oneself up; pres. mid./pass. 3 sg. (indic. and subj. alike)'; the note keeps the doubt and the variant σπείρηται |
| λέγεται (glosser's broaden) | example 'λέγεται τινα' not the text's words, and the enclitic accent wrong | 'λέγεται … τινὰ χρήσιμα, ’some useful things are said’' |

Broadened (10, all the glosser's, checked and kept, λέγεται reworded): οἷόν, ποτὲ, κατ, κατὰ, δῶρον, λέγεται, ἵνα,
ἐπιτήδειον, μὴ, ἐκ. No further broadens needed.

Doubts checked and kept: ὁποσονοῦν (masc. acc. with νοῦν, or neut. adverbial; both given); ἀποτρέψαι (aor. inf.; 'or
opt. 3 sg.' is the same spelling and accent, so a true reading of the form); ὴ ('misprint for ἢ', as the unit 18
note); ὑπερρύη (aor. pass. of ὑπορρέω, as the note); προιόντι (no diaeresis, flagged). Notes v. glossary: no
disagreement; no note was changed. The published ὁμοειδές entry wrongly adds '(or masc./fem. acc. sg.)'; additions
only, so left (for the owner).

Pass 2 glossary: 2 new entries corrected (2 rows) and 1 broaden reworded, 0 broadens added, 0 notes changed.
