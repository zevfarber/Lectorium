# meditations-034 — review (11.13–18), passes 1 and 2: units only

Adversarial review under runbook §2. Files read: runbook.md, conventions.md (the house table), README rule 5b,
packet.md, units.json, new-renderings.md, and 031's and 032's reviews as the model. Published 001–032 were searched
only to check cross-references and earlier renderings. No translation was opened. Memory of known English versions
was used only as a red-flag filter on `i`.

All edits were made by script (/tmp/mr033/scripts/pass1.py, rend.py). The drafter's files are backed up in
/tmp/mr033/034/. Each run asserted that `t` was unchanged (59 units), that title/titleEn/part were unchanged, and that
`l`/`i` hold no ASCII apostrophe. The file format is kept. Unit numbers are 0-based.

Severity as in 031: **major** = wrong sense, a false claim, or a distinctive echo of a known translation; **minor** =
an inexact label, cross-reference or agreement, or a house-rule slip; **style** = everything else.

## Pass 1: notes, Greek → l, l ↔ i, remembered English

| # | Chapter (unit) | Field | Sev. | What was wrong | Done |
|---|---|---|---|---|---|
| 1 | 11.15 (8) | l | style | "This (one) must not say-beforehand" read as "this person" | "This (thing) one must not say-beforehand." |
| 2 | 11.15 (14) | n | style | "the literal layer keeps the plural, and the other reads a singular": "the other" unclear to a reader | "the literal English keeps the plural, and the reading English a singular" |
| 3 | 11.18 (25) | n | minor | ἀπὸ τοῦ· is one of the drafter's uncertain readings, but the note did not say so | Added: "The construction is unusual and the reading has been doubted; the sense, 'start from this principle', is not in question." |
| 4 | 11.18 (32) | n | minor | "echoes a saying ascribed to Plato": Marcus quotes the same saying at 7.63, and 021's note there says Epictetus gives it as Plato's | "The first half is the saying quoted at 7.63, which Epictetus gives as Plato's: no soul loses the truth willingly." |
| 5 | 11.18 (38) | i | style | "Sixth: when you are too indignant …, that human life …": the ὅτι stood after the clause it governs | "Sixth: that, when you are too indignant or take things too hard, human life is a mere instant, …" |
| 6 | 11.18 (40) | i | minor | "…, and the anger is gone." close to a well-known older version | "Take away, then, your judgment that this is something terrible, be willing to let it go, and already the anger has left." (θέλησον 'will', ἀπῆλθεν the instant aorist) |
| 7 | 11.18 (52) | i | minor | "losing your temper" for τὸ θυμοῦσθαι: house θυμόομαι is `i` "be angry" | "that being angry is not manly" |
| 8 | 11.18 (56) | i | style | "to refuse to allow that the base will do wrong": "allow" could be read as "permit" | "to refuse to accept that …" |
| 9 | new-renderings, εὔνους | — | minor | 032 (10.36) has εὔνους `l` "well-disposed", `i` "well-meaning", published before this row; the row did not say so | Row now notes it |

Pass 1: **0 major, 5 minor, 4 style** (9 findings: 8 field edits, 1 row).

### Special points: checked

- **Misprints (rule 5b).** `t` untouched. Each note opens "The print has X, a misprint for Y, corrected here." and
  closes "The Greek above is left as printed."; `l`/`i` read the correction:
  - 11.13 (1) ἣ for ἢ 'or' ✓.
  - 11.15 (11) οἶον for οἷον 'like' ✓.
  - 11.18 (27) ὲν for ἐν ✓; (31) ὀ for δ’ ✓; (34) εἷ for εἶ 'you are' ✓.
  - Scan of every form (breathings, accents, grave before punctuation): no others. μού τις (0) is regular, and the
    note explains the accent ✓. ἔχουσι (14) is not a 5b case (see below).
- **Editorial signs.** [Καὶ] (11.18, 24): Leopold's deletion, kept in `l` in brackets, out of `i`, reason given ✓.
  Quotation marks in 11.18 (46) explained ✓. The aside between raised dots (39) rendered with brackets in `l` and
  explained ✓.
- **Drafter's doubts.**
  - 11.15 (12) σκάλμη: rare, doubted, the 'crooked' conjecture mentioned, sense uncertain ✓.
  - 11.15 (14) ἔχουσι plural with a singular subject: kept as printed, two explanations offered ✓. Not corrected
    under 5b, since ἔχει is a guess, not the only reading.
  - 11.16 (19) τί μέντοι δύσκολον ἄλλως ἔχειν ταῦτα: two senses given ✓.
  - 11.18 (25) ἀπὸ τοῦ·: hedge added (#3).
  - 11.18 (48) ἤτοι with no ἤ: the note says the text may be faulty and the English guesses ✓.
- **Source claims.**
  - 11.13 (3) Phocion: hedged ("which story Marcus means is not certain"; the dying charge to his son not to bear the
    Athenians a grudge given as "perhaps") ✓.
  - 11.18 (32) Plato ascription: now tied to 7.63 and to 021's wording (#4).
  - 11.18 (56) Μουσηγέτης = Apollo ✓; the Muses nine like the headings ✓.
- **Famous passages re-tested (11.18 headings).**
  - Changed: (40).
  - Kept: (0, 2) "That is his business" (ὄψεται, our own); (24) "that I was born to stand at their head, as a ram
    stands at the head of a flock"; (39) "what troubles us is not their actions … but our own judgments"; (44)
    "kindliness cannot be beaten, … not a fixed grin or a mask"; (46) "I shall come to no harm; it is you who are
    being harmed, child"; (49) "start, at long last, to be a human being while you are still alive"; (53–55).
- **New renderings vs the table.**
  - ἕξις (ethics) "state" / "bent of mind": the house physics row ("holding" / "cohesion", 6.14) asks for a separate
    ethical row; no published ethical use; no clash ✓.
  - ἀδιαφορέω by τὰ ἀδιάφορα, beside 020 (7.31) ἀδιαφορία ✓.
  - ἁπλότης / ἁπλοῦς / ἁπλῶς: 012 (5.9), 020 (7.31), 030 (10.9) checked, all "simplicity" ✓.
  - κεφάλαιον: no earlier use ✓.
  - κατ’ οἰκονομίαν "by management": the `l` "management" of 008 (4.19), 010 (4.51) kept ✓.
  - εὔνους: see #9; εὐνοέω in 027 (9.27) and 030 (10.14) is a different word.
- **House rows checked.** εὐμενής "kindly" / "kind", τὸ εὐμενές "the kindly" / "kindliness" ✓; ἀγανακτέω ✓;
  οἰκεῖος ✓; ἡ τῶν ὅλων φύσις ✓; τὸ συμφέρον ✓; προαιρέομαι by προαίρεσις ✓; τὰ ἀδιάφορα ✓; ὑπόληψις ✓; κρίσις ✓;
  ἄτομοι (dilemma noted) ✓; ὁ διοικῶν "governs" ✓; τὰ χείρονα … ἀλλήλων ✓; σχέσις "relation" ✓; δόγματα ✓; τῦφος ✓;
  δυσχεραίνω ✓; ἁμαρτάνω / ἁμάρτημα ✓; καταληπτικῶς / κατείληφας ✓; τὸ ἡγεμονικόν ✓; ὀργή / ὀργίζομαι ✓; λύπη /
  λυποῦμαι ✓; εὐσχολέω by εὐσχολία ✓; ἀκοινώνητος ✓; πρόχειρος ✓; θυμόομαι (#7) ✓; ἀπάθεια ✓; δυσαρεστέω "be
  discontented" ✓; οἱ φαῦλοι ✓; αἰσχρόν "shameful" / "disgraceful" ✓.

### Cross-references checked
- 11.16 (16) "as 3.11" ✓ (006, unit 22: διῃρημένως); "as in 11.11" ✓ (033, unit 51).
- 11.18 (26) "5.16 and 5.30" ✓ (013 unit 15; 014 unit 20).
- 11.18 (32) 7.63 ✓ (021, unit 23).
- 11.18 (44) "as of the stage in 11.1" ✓ (033, unit 3: ὑποκρίσεως).

### Findings considered and refused
- 11.13 (3) `i` "But I will be kind": the Greek has no verb; the future reads as resolve. Kept.
- 11.15 (13) λυκοφιλία "a wolf’s friendship": proverbial, and the note explains it. Kept.
- 11.18 (45) the question runs on without a question mark, as Leopold prints; the note says so. Kept.
- 11.18 (46) βλάπτῃ taken as passive ('you are being harmed') rather than middle ('harming yourself'): both possible;
  the passive answers βλαβῶ. Kept.
- 11.18 (47) δεικνύναι as an infinitive of command: it might also hang on the ἐάν clause above; the command reading
  is the simpler. Kept.

## Pass 2: units.json and new-renderings.md re-read in full

Every edit was re-read in place; `t`, title, titleEn and part re-asserted identical to the backup. No further change.
Pass 2: **0 major, 0 minor, 0 style**.

## Totals
- Pass 1: 0 major, 5 minor, 4 style (9).
- Pass 2: none.

## For the owner / the run
1. Rule-5b corrections for QUESTIONS.md (t kept as the source): 11.13 ἣ for ἢ; 11.15 οἶον for οἷον; 11.18 ὲν for
   ἐν, ὀ for δ’, εἷ for εἶ.
2. For the glosser: ἣ, οἶον, ὲν, ὀ, εἷ are misprint forms as printed; where a form is also a real word (ἣ, the
   relative; οἶον, from οἶος 'alone'), the entry should be general and may join both readings with " · ". σκάλμη (doubted),
   γράσωνα, ἔχουσι (plural with a singular subject here), ἐποιστικήν (from ἐποίσω, fut. of ἐπιφέρω), σεσηρός (pf.
   of σαίρω), ἄρξαι (aor. imperative middle, or aor. act. infinitive).
3. Open doubts: 11.15 σκάλμη, ἔχουσι; 11.16 τί μέντοι δύσκολον ἄλλως ἔχειν ταῦτα; 11.18 ἀπὸ τοῦ·, ἤτοι with no ἤ;
   which Phocion story is meant.

## Pass 2 — glossary

Checked against conventions.md "Glossary entries", runbook §2 and the errors found in 029–032. All 138 new entries in `gloss.json` were checked
against every occurrence of the form in the units of 033–038, and all known forms used here against all their
occurrences, in full sentences. Every `__broaden__` starts with the then-current entry exactly (chained in part order
033→035). Shape, ’-only and the 230-character limit hold for every new entry. Edits by script (/tmp/mgc033/fix.py),
with assertions; `t` untouched. The merge was simulated (033, 034, then 035, onto the published glossary, tokenised as
med_lib does): no key is redefined, every broaden keeps the old entry whole at its start, and every form is covered
at its own part's build.

| Form | What was wrong | Done |
|---|---|---|
| αἴσχιον | comparative given as 'αἴσχιον'; '(or masc./fem. acc. sg.)' wrong (that is αἰσχίονα/αἰσχίω) | 'comp. αἰσχίων, -ον'; dropped |
| ἄγνωμον | '(or masc./fem. acc. sg.)' wrong (that is ἀγνώμονα) | dropped |
| σεσηρὸς | 'sweep' is the other σαίρω, a false meaning here | 'σαίρω — grin, show the teeth (perf. σέσηρα, present sense)' |
| ἀδιάφορά | enclitic accent not said | '(accented before the enclitic τις)' |
| ἀποφήνηται | 'mid./dep.': not deponent (middle of ἀποφαίνω) | 'aor. mid. subj. 3 sg.'; lemma ἀποφαίνομαι kept, as the note |
| οἶον (glosser's broaden) | the published entry already covers 11.15; the added οἶος 'alone' is not a use here | broaden removed |

Broadened (9): the glosser's αὐτά, δύσκολον, πρᾷον, ἀδυνάτου, ἄξιον, μόνον, ποτὲ (chained on 033's), checked and
kept; added χαῖρε ('rejoice in, take pleasure in' + dat., imper., 11.16: the entry gave only 'hail'/'farewell') and
ἀλλοτρίας (fem. gen. sg., περὶ ἀλλοτρίας πράξεως, 11.18: the entry gave only fem. acc. pl.).

Doubts checked and kept: κατεπιδεικνύμενος (lemma κατεπιδείκνυμι with mid. κατεπιδείκνυμαι, pres. mid. part.: true,
and no deponent claim); εἷ ('misprint for εἶ', as the unit 34 note); ὀ ('misprint for δ’', as the unit 31 note);
σκάλμη (reading doubted, said); γράσωνα; ἄρξαι (imper. mid. and aor. inf. spelled alike). Published entries checked
for the misprint forms here: ὲν (unit 27) and ἣ for ἢ (unit 1) both say what they stand for. Notes v. glossary: no
disagreement; no note was changed.

Pass 2 glossary: 5 new entries corrected (5 rows), 1 broaden removed, 2 broadens added, 0 notes changed.
