# meditations-022 — review (8.1–14), passes 1 and 2: units only

This is an adversarial review under runbook §2. Files read: runbook.md, conventions.md (the house table), README
rule 5b, QUESTIONS.md, packet.md, units.json, new-renderings.md, and 019's and 020's reviews as the model.
Published 001–020 were searched only to check cross-references and earlier renderings. No translation was opened.
Memory of known English versions was used only as a red-flag filter on `i`.

All edits were made by script (/tmp/mr021/pass1.py, pass2.py). Each run asserted that `t` was unchanged against
the drafter's file (35 units). The file format is kept. No gloss.json exists yet. Unit numbers are 0-based.

Severity: **major** = wrong sense, a false claim that misleads, or a distinctive echo of a known translation.
**minor** = an inexact label, cross-reference or agreement, or a house-rule slip. **style** = everything else.

## Pass 1: notes, Greek → l, l ↔ i, remembered English

| # | Chapter (unit) | Field | Sev. | What was wrong | Done |
|---|---|---|---|---|---|
| 1 | 8.1 (0) | i | minor | "you can no longer have lived your whole life, or at least your life since youth, as a philosopher; it has become plain to many others, and to you yourself, that you are far from philosophy" followed the sequence of a well-known older version clause by clause | "This too works against vainglory: there is no longer any way for you to have lived your whole life as a philosopher, or at least your life from youth on. Many others have seen, and you have seen yourself, that you stand far from philosophy." |
| 2 | 8.1 (1) | n | style | ὑπόθεσις: "most take it as his position as emperor" is a claim about scholarship | "probably his position as emperor" |
| 3 | 8.3 (10) | n | style | Σωκράτην was not explained: it has the first-declension ending | Added "Σωκράτην takes the first-declension ending -ην" |
| 4 | 8.5 (13) | i | minor | "First of all, do not be upset" was close to a well-known modern version's opening ("First, don't be upset") | "Before anything else, do not be thrown into turmoil: all things go by the nature of the universe," ("no one, and in no place" kept: it avoids the stock "nobody and nowhere") |
| 5 | 8.8 (22) | n | minor | "Five things that are open to him follow": there are four, each closing with ἔξεστιν (units 23–24) | "Four" |
| 6 | 8.10 (27) | i | style | "take care for" | "take care of" |
| 7 | 8.10 (28) | n | minor | The stray dot was not reported in the rule-5b formula ("a raised dot …, a stray mark") | "The print has ·χρήσιμον, a misprint for χρήσιμον, corrected here:" |
| 8 | 8.13 (32) | n | minor | **Misprint missed by the drafter**: the print has εἰ οἶόν τε, with a smooth breathing. οἷόν τε, 'possible', has the rough one, and οἶος 'alone' makes no sense here. The note silently wrote οἷόν. Same slip as 015's οἶον (6.14) | Note now opens "The print has οἶόν, a misprint for οἷόν, corrected here: …" and contains "The Greek above is left as printed." |
| 9 | 8.14 (33) | i | style | "say to yourself first thing" suggests the morning; εὐθύς πρόλεγε is 'say at once, beforehand' | "say to yourself at once, before anything else:" |
| 10 | 8.14 (34) | n | minor | The dot after θαυμαστόν was reported outside the formula ("a misprint, corrected here") | "The print has θαυμαστὸν· ἢ, a misprint for θαυμαστὸν ἢ, corrected here:" |
| 11 | — | new-renderings | minor | κωλύω / κώλυμα row cited 018 (6.50) "the hindrance" / "the obstacle" as if for κώλυμα. 018 has κώλυσις (τῇ κωλύσει). 013 (5.20) κώλυμα has "hindrance" in both layers | Row corrected. It also notes that published parts vary between "hinder" and "prevent" for κωλύω (014, 5.29; 018, 6.58) |

Pass 1: **0 major, 7 minor, 4 style** (11 items).

### Special points: checked

- **Misprints (rule 5b).**
  - 8.14 οὖτος → οὗτος: accepted.
  - 8.10 stray dot before χρήσιμον: accepted (#7).
  - 8.14 dot after θαυμαστόν: **accepted as a misprint.** With the dot, ἢ ξένον μοι δόξει has nothing to be "or"
    to, and there is no question mark. The only reading is οὐδὲν θαυμαστὸν ἢ ξένον μοι δόξει. Formula fixed (#10).
  - New: 8.13 οἶόν → οἷόν (#8).
  - **`t` untouched.**
- **Editorial signs.** ⟨ὡς⟩ (8.1, unit 2) and ⟨ἓν⟩ (8.7, unit 21) are explained ✓. There is no [ ], †, or gap.
  Ὧι (8.14) is explained as ᾧ with the iota written beside the capital ✓.
- **Drafter's doubts settled.**
  - 8.1: ⟨ὡς⟩ is the only uncertain point, and the note says so. Accepted.
  - 8.3 ταὐτά: the note hedges ("the sense is unclear … may be corrupt"). Accepted.
  - πόνος "pain" in 8.8 and 8.14 is set against pleasure: the house row applies directly.
  - Gaius = Julius Caesar; Hadrian's adoption terms ✓.
- **Famous passages re-tested.**
  - Changed: 8.1 (#1), 8.5 (#4).
  - Kept: 8.2 ("How does this sit with me? Am I going to regret it?"), 8.8 (the anaphora of "is open to you"
    follows ἔξεστιν), 8.10, 8.12.
- **New renderings vs the table.**
  - No row clashes, apart from #11.
  - μετάνοια `i` "regret" is new to the parts.
  - πρόνοια (human): it is limited to places where providence cannot be meant, and 8.3 is one ✓.
  - δοξάριον: 007 and 016 "scrap of renown" ✓.
  - ἐμποδίζω family: 013, 014, 019 ✓.

### Cross-references checked
8.5 (15) "ὑποκρίνομαι … (7.69)" ✓ (021). 8.7 house rows (εὐοδέω, ἀσπάζομαι, τὰ ἐφ’ ἡμῖν, συγκατατίθεμαι, σύμβασις) ✓.
8.11 τὸ ὑλικόν / τὸ αἰτιῶδες row ✓. 8.12 ἀναμιμνῄσκου: 024's 8.36 note now refers back to it ✓.

### Findings considered and refused
- 8.2 (8) "μή with the aorist subjunctive μετανοήσω": the form could also be the future indicative, and the sense is
  the same. Kept.
- 8.4 (12) `i` adds "Remember": the note explains the bare Ὅτι as a heading. Kept.
- 8.12 (30) `i` "render actions": stiff, but it is the note's ἀποδίδωμι 'render what is due'. Kept.
- 8.7 (20) εἴγε `l` "if indeed", `i` "since": the note gives both. Kept.

## Pass 2: units.json and new-renderings.md re-read in full

| # | Chapter (unit) | Field | Sev. | What was wrong | Done |
|---|---|---|---|---|---|
| 12 | 8.6 (17) | i | style | "All is turning and change": "change" is the house word for μεταβολή, which is not in the clause | "All is turning, but …" |

Pass 2: **0 major, 0 minor, 1 style**. `t` was re-asserted identical (35 units). There is no ASCII apostrophe in
`l`/`i`, and notes are 25–99 words.

## Totals
- Pass 1: 0 major, 7 minor, 4 style (11).
- Pass 2: 0 major, 0 minor, 1 style (1).

## For the owner / the run
1. Rule-5b corrections for QUESTIONS.md: 8.10 stray · before χρήσιμον; 8.13 οἶόν → οἷόν; 8.14 οὖτος → οὗτος and the
   stray · after θαυμαστόν.
2. For the glosser: οἶόν and οὖτος are misprint forms and take the house "printed X for Y" form. ὧι is the print's
   ᾧ with the iota written beside the capital.
3. Open doubts: 8.3 ταὐτά.

## Pass 2 — glossary

Checked against conventions.md "Glossary entries" and runbook §2. All 108 new entries in `gloss.json` were checked
against every occurrence of the form in the units of 021–024, and all known forms used here against all their
occurrences. Every `__broaden__` starts with the then-current entry exactly (chained in part order). Shape, ’-only
and the 230-character limit hold for every new entry. Edits by script (/tmp/mgc021/fix.py), with assertions; `t`
untouched. The merge was simulated (021, 022, 023, then 024, onto the published glossary, tokenised as med_lib does):
no key is redefined, every broaden keeps the old entry whole, and every form is covered at its own part's build.

| Form | What was wrong | Done |
|---|---|---|
| αἰτίου | "(here the cause, in a list …)": entries are general to the form | bracket dropped |

Broadened: πρὸς ('in comparison with, beside', τί πρὸς Διογένη, 8.3; also 8.7), κἂν ('even', for καί, 8.1, 8.4), τινὰ
(neut. pl., τάδε τινά, 8.14), πόσον (masc. acc., πόσον χρόνον, 8.11; entry adverb only), τόν (acute before γε, 8.1;
entry has τε only), φέρειν ('carry, bring', 8.6), ἰσονόμου (masc./neut., ζῴου … ἰσονόμου θεῷ, 8.2; entry fem. only)
and ἐπ (+ dat., 'over', μετανοήσω ἐπ’ αὐτῇ, 8.2).

Checked and left as they are: the glosser's 7 broadens (τε, φέρει, ὅσον, πρᾶγμα, δόξῃ, αἰτίας, ὀλίγου), all
correct. Doubts checked and kept: πέφυρσαι (8.1, perf. pass. 2 sg. of φύρω), ἐπίληψίς (8.10, accent from the
enclitic), ὑπόθεσις (8.1), συμβάσεως (8.7). The misprints οἶόν (8.13) and οὖτος (8.14) say what they stand for.
Notes v. glossary: no contradiction found; no note changed.

Pass 2 glossary: 1 new entry corrected, 8 broadens added, 0 notes changed.
