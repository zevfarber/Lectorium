# meditations-023 — review (8.15–33), passes 1 and 2: units only

This is an adversarial review under runbook §2. Files read: runbook.md, conventions.md (the house table), README
rule 5b, QUESTIONS.md, packet.md, units.json, new-renderings.md, and 019's and 020's reviews as the model.
Published 001–020 were searched only to check cross-references and earlier renderings. No translation was opened.
Memory of known English versions was used only as a red-flag filter on `i`.

All edits were made by script (/tmp/mr021/pass1.py). Each run asserted that `t` was unchanged against the drafter's
file (48 units). The file format is kept. No gloss.json exists yet. Unit numbers are 0-based.

Severity: **major** = wrong sense, a false claim that misleads, or a distinctive echo of a known translation.
**minor** = an inexact label, cross-reference or agreement, or a house-rule slip. **style** = everything else.

## Pass 1: notes, Greek → l, l ↔ i, remembered English

| # | Chapter (unit) | Field | Sev. | What was wrong | Done |
|---|---|---|---|---|---|
| 1 | 8.17 (3) | n | minor | The stray dot was reported outside the rule-5b formula | "The print has ·σοί, a misprint for σοί, corrected here:" |
| 2 | 8.22 (21) | i | minor | "You deserve what you are getting" is close to a well-known modern version's opening of this chapter | "It serves you right that this happens to you:" (the second half follows μᾶλλον … ἤ and is kept) |
| 3 | 8.24 (24) | i | minor | "oil, sweat, filth, slimy water, all of it disgusting. Every part of life is like that…" kept the shape and word choice of a well-known modern version. τὸ ὑποκείμενον lost its house `i` | "Think how bathing looks to you: oil, sweat, dirt, slimy water, all of it sickening. Such is every part of life, and every object in it." |
| 4 | 8.25 (25) | n | style | Lucilla and Verus were given as Marcus's parents with no hedge. It is the sound reading: the daughter Lucilla outlived Marcus, so "then Lucilla" cannot be her. But the names are common | "Lucilla is most likely Marcus's mother, Verus his father, …" |
| 5 | 8.25 (26) | i | minor | "So it goes with everything": a stock modern catch-phrase | "All things are like this." |
| 6 | 8.25 (29) | n | minor | The note took τούτων as "the dead", while `i` had "Remember this" | The note gives both: "'these (things)', pointing forward to the ὅτι-clause, though it may mean the dead just named". This matches `l` "Of these" and `i` |
| 7 | 8.31 (40) | l, i, n | **major** | πρόγονοι "forebears" in a list of a court's members, between grandsons and sister. πρόγονος regularly means 'stepchild', a child of an earlier marriage (LSJ). Augustus's stepsons Tiberius and Drusus are the obvious members, beside his grandsons | `l` "stepsons", `i` "his stepsons". Note: "πρόγονοι, most likely 'stepsons', a regular sense of the word: Livia's sons Tiberius and Drusus ('forebears' fits a court less well)." |
| 8 | 8.31 (40) | n | style | Arius was left vague | "Arius of Alexandria, a philosopher of his household" (securely attested as Augustus's philosopher friend; the identification with Arius Didymus is not asserted) |
| 9 | 8.32 (44) | i | minor | "build your life one action at a time, and be content if each does its own part as well as it can" was close to a well-known modern version ("action by action … be satisfied if each one achieves its goal, as far as it can"), and "its own part" weakened τὸ ἑαυτῆς | "You must build up your life action by action, and be content if each action yields what is its own, so far as may be;" |
| 10 | — | new-renderings | minor | πονηρία row did not say that 005 (3.4) has "wickedness" in both layers, which is now κακία's `i` | Cited as "published before this row" |
| 11 | — | new-renderings | style | σχέσις row did not cite 017 (6.38) and 001 (1.12) "relation(s)" | Cited |
| 12 | — | new-renderings | style | τὸ σημαινόμενον row did not cite 019 (7.4) | Cited: `l` "the (thing) signified", `i` "what they mean" |

Pass 1: **1 major, 6 minor, 5 style** (12 items).

### Special points: checked

- **Misprints (rule 5b).** The 8.17 stray dot before σοί is accepted (#1). **`t` untouched.** The scan found no
  other slip. οἷόν (8.21, 8.32) and the enclitic accents (ἐνστήσεταί, ἔσχατόν τινα, συγκριμάτιόν σου) are regular.
  εἴς γε is regular: a proclitic takes an acute before an enclitic.
- **Editorial signs.** [εἰ] (8.18, unit 8): explained, and the reason given (an "if" with no main clause) is right ✓.
  The row of dots in 8.31 (unit 41) is explained ✓. The dashes (8.32) are explained ✓.
- **Drafter's doubts settled.**
  - 8.30 περιτράνως: hedged and accepted.
  - 8.24 baths: oil, strigil and the scrapings (γλοιός) are right ✓.
  - Lucilla/Verus: #4.
  - Secunda as Maximus's wife: "probably" ✓.
  - Celer: Caninius Celer, hedged ✓.
  - Epitynchanus, Diotimus, Charax, Demetrius the Platonist, Eudaemon: all "not identified with certainty" ✓.
  - Arius: #8.
  - πόνος "pain" in 8.28: body against soul, with 7.33 cited. Accepted.
- **Famous passages re-tested.**
  - Changed: 8.22 (#2), 8.24 (#3), 8.32 (#9).
  - Kept: 8.15 ("it is a disgrace to be surprised that a fig tree bears figs" follows αἰσχρόν … ξενίζεσθαι, and
    "and as much a disgrace…" is not a known turn); 8.16; 8.21; 8.25 (the buried/died pattern is the Greek's);
    8.33 ("Take without vanity; let go readily").
- **New renderings vs the table.**
  - No clash with a table row.
  - σύγκριμα / συγκριμάτιον: 015 (6.10) "compound" and 003 (2.3) "compounds" ✓.
  - πνευμάτιον: 003 (2.2) "little-breath" / "wisp of breath" ✓.
  - αἰθρία beside γαλήνη ✓.
  - εὐαρέστησις: 020 (7.54) ✓.
  - σύνθεσις ✓.

### Cross-references checked
- 8.15 ξενίζεσθαι "as in 7.58" ✓ (021).
- 8.26 "as in 7.55" αἰσθητικαὶ κινήσεις ✓.
- 8.28 "cf. 7.33" ✓: the parts mastered by pain ἀποφαινέσθω.
- 8.29 "κατ’ ἀξίαν, as in 8.7" ✓ (022).
- 024's 8.37 note now points to the Diotimus of 8.25.

### Findings considered and refused
- 8.29 (37) `i` keeps "but that … I deal with each thing", though the note says the Greek slips into a plain
  statement. `l` shows the slip; `i` may smooth it. Kept.
- 8.25 (25) "The accusative Φαυστῖναν comes first, to vary the order": a mild guess, harmless. Kept.
- 8.31 (41) `i` adds "but" after the gap: the note says how the parts were joined cannot be known. Kept.
- 8.17 (3) "ἀμφότερα μανιώδη" `i` "Either is madness": fair for 'both are mad' (to blame either). Kept.

## Pass 2: units.json and new-renderings.md re-read in full

Every pass-1 edit was re-read in place. The 8.31 note (#7, #8) stays under 100 words. `t` was re-asserted
identical (48 units). There is no ASCII apostrophe in `l`/`i`. Pass 2: **0 major, 0 minor, 0 style**.

## Totals
- Pass 1: 1 major, 6 minor, 5 style (12).
- Pass 2: none.

## For the owner / the run
1. Rule-5b correction for QUESTIONS.md: 8.17 stray · before σοί.
2. For the glosser: no misprinted word-form in this part. πρόγονοι must carry the 'stepchild' reading (broaden if
   the entry has only 'forefathers').
3. Open doubts: 8.30 περιτράνως; Celer's identity.

## Pass 2 — glossary

Checked against conventions.md "Glossary entries" and runbook §2. All 148 new entries in `gloss.json` were checked
against every occurrence of the form in the units of 021–024, and all known forms used here against all their
occurrences. Every `__broaden__` starts with the then-current entry exactly (chained in part order). Shape, ’-only
and the 230-character limit hold for every new entry. Edits by script (/tmp/mgc021/fix.py), with assertions; `t`
untouched. The merge was simulated (021, 022, 023, then 024, onto the published glossary, tokenised as med_lib does):
no key is redefined, every broaden keeps the old entry whole, and every form is covered at its own part's build.

| Form | What was wrong | Done |
|---|---|---|
| ἀγγεῖον | "(here the body)": entries are general to the form | "(of the body, the soul’s vessel)" |
| περιτράνως | "sense uncertain here" | "the sense is uncertain" (doubt kept: no better reading) |
| πρόγονοι | "(here the sons of Livia …)": context in the entry | "stepchild (a wife’s children by an earlier marriage)" |
| χάραξ | "a man of Pergamum"; the 8.25 note says he cannot be identified | "(not securely identified)" |
| ἐπιτύγχανος | lemma accented Ἐπίτυγχανος, against the form | Ἐπιτύγχανος |
| ἱδρώς | gender missing in the parse | "masc. nom. sg." |
| εὐαρεστήσει | only the verb; at 8.32 it is the noun (τῇ … εὐαρεστήσει, as the note) | noun εὐαρέστησις fem. dat. sg. · verb fut. act. 3 sg. |

Broadened: ἵνα (later Greek 'that' after power or worth, 8.29, 8.32), πόνος ('pain', 8.28), αὐτό (intensive 'itself',
8.17), γινόμενα (neut. nom. pl., 8.23), λόγῳ ('speech', ὑγιεῖ λόγῳ, 8.30), σά (neut. nom. pl., 8.18), τό (acute
before γε, 8.17) and καθ’ (+ gen., 'in the case of', 8.31).

Checked and left as they are: the glosser's 6 broadens (οἷόν, σὸν, πρός, οὐδέν, περικείμενον, ἐνεργητικὸν),
all correct. Doubts checked and kept: σικχαντά (8.24, σικχαντός 'loathsome'). Notes v. glossary: the disagreements
(Χάραξ, εὐαρεστήσει) were errors in the glossary, not the notes, so no note was changed.

Pass 2 glossary: 7 new entries corrected, 8 broadens added, 0 notes changed.
