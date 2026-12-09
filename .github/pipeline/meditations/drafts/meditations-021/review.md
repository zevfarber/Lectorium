# meditations-021 — review (7.55–75), passes 1 and 2: units only

This is an adversarial review under runbook §2. Files read: runbook.md, conventions.md (the house table), README
rule 5b, QUESTIONS.md, packet.md, units.json, new-renderings.md, and 019's and 020's reviews as the model.
Published 001–020 were searched only to check cross-references and earlier renderings. No translation was opened.
Memory of known English versions was used only as a red-flag filter on `i`.

All edits were made by script (/tmp/mr021/pass1.py, pass1b.py, pass2.py). Each run asserted that `t` was
unchanged against the drafter's file (55 units). The units still tile the packet's blocks. The file format is kept.
No gloss.json exists yet. Unit numbers are 0-based indices into `sentences`.

Severity: **major** = wrong sense, a false claim that misleads, or a distinctive echo of a known translation.
**minor** = an inexact label, cross-reference or agreement, or a house-rule slip. **style** = everything else.

## Pass 1: notes, Greek → l, l ↔ i, remembered English

| # | Chapter (unit) | Field | Sev. | What was wrong | Done |
|---|---|---|---|---|---|
| 1 | 7.57 (10) | i | minor | "is spun into your thread; what could suit you better?" followed the turn of a well-known older version ("spun with the thread of thy destiny") | "Love only what befalls you and is spun in with your lot; what could suit you better?" |
| 2 | 7.58 (14) | n | minor | "three infinitives that depend on θέλεις": only καταλιπεῖν and γίνεσθαι do; χρῆσθαι belongs to τὸ πῶς χρῆσθαι | Two depend on θέλεις; "a third, χρῆσθαι, … stands inside the phrase" |
| 3 | 7.58 (14) | i | minor | "those swings of feeling" committed to one reading, though the note says what the τροπαί are "is not quite clear" | "leave other people’s turns and changes to those who cause them and are turned by them" |
| 4 | 7.58 (15) | i, n | minor | `l` set the ὅτι-clause in apposition to ἀμφοτέρων, but `i` added "and that", making a third item | `i` "remember both things: that what the action is concerned with, too, makes a difference." The note adds that καί suggests the clause names the second of the two, the first left unsaid |
| 5 | 7.58 (15) | n | minor | "Leopold keeps the manuscripts' word" and "some editors write ἀδιάφορον" state the apparatus as fact; it cannot be checked from what the run has | "the reading ἀδιάφορον … has also been proposed … The English follows Leopold's text; the sense is uncertain." (ὕλη gloss cut to keep the note under 100 words) |
| 6 | 7.59 (16) | i | **major** | "…and it can go on breaking out, as long as you go on digging" echoed a well-known modern version's closing clause ("as long as you keep digging") | Rebuilt from ἀεί … ἀεί: "and it has the power to well up at every moment, if at every moment you dig." |
| 7 | 7.60 (18) | n | style | "(here a by-form of the neuter συνεστός)" said the opposite of what was meant | "(the neuter is usually συνεστός, but this form serves for it too, as ἑστώς in 5.23)" — as 013's decision in QUESTIONS.md |
| 8 | 7.64 (25) | n | style | πόνος "pain": the house row gives "pain" where πόνος is set against pleasure; here it is not, so the precedent should be named | "as in 7.33" (020's Περὶ πόνου, also Epicurus's dictum) |
| 9 | 7.64 (27) | n | minor | "on pain Marcus borrows from him freely" is a claim about the work that the part cannot show | "Marcus drew on his teaching about pain in 7.33 too." |
| 10 | 7.64 (29) | n | minor | "These are discomforts rather than pains, and that is Marcus's point" contradicts the chapter (they are πόνος unnoticed) | "They pass for mere discomforts; Marcus's point is that they are pain all the same." |
| 11 | 7.66 (32) | n | style | Telauges "a poor Pythagorean" was stated as fact | "an ascetic, perhaps a Pythagorean" |
| 12 | 7.66 (33) | n | minor | "Five feats, each with a comparative adverb": ἐβρενθύετο has none | "the first four each with a comparative adverb" |
| 13 | 7.66 (35) | n | minor | "τῶν ἀπονεμομένων … partitive with τι": τι goes with ξένον; the genitive is the object of δεχόμενος | "'any of the things allotted', a partitive genitive as object of δεχόμενος; τι goes with ξένον" |
| 14 | 7.68 (39) | l, i, n | style | ἀβιάστως: 006 (3.16) has `l` "without-force", `i` "without constraint"; the draft had new English | `l` "Without-force", `i` "without constraint", note "as in 3.16" |
| 15 | 7.68 (40) | n | style | The reason given for Leopold's deletion of [τῇ] ("an article between a noun without one and its adjective is awkward") is not true as Greek | "perhaps because the matching χρήσει … ἑτοίμῃ has no article" |
| 16 | 7.70 (47) | l | minor | ὅσον οὐδέπω `l` "(as) good-as not-yet about to cease" reads as the opposite ("not yet") | `l` "all-but-already about to cease", which matches the note's 'all but' |
| 17 | 7.72 (49) | i | minor | "the power of reason and citizenship": house πολιτικός is "civic" | "the rational and civic faculty" |
| 18 | 7.73 (50) | i | minor | "why look for a third thing besides, like the foolish, … or to get something in return?" kept the clause-shape of a well-known older version of this anthologised chapter | "why go hunting, like the foolish, for some third thing on top of these: to be thought to have done good as well, or to meet with repayment?" |
| 19 | 7.74 (51) | i | minor | "No one tires of being helped … in the very act of helping" sits close to a well-known modern version, and moved off `l` "benefit" | "No one grows weary of receiving benefit, and benefit is action in keeping with nature; so do not grow weary of receiving benefit in the very act of conferring it." |
| 20 | 7.75 (53) | n | style | "If the first is not so, there is no reason anywhere" overstated the dilemma | "If not, even what the world's mind most aims at is without reason." |
| 21 | — | new-renderings | minor | περιορίζω row cited 014 (5.26) for `i` "mark out its own bounds", but there that `i` renders περιγραφέτω αὑτό; περιοριζέτω had `i` "keep … shut up" | Row now says so, and that `l` keeps the two verbs apart; 8.36 added |
| 22 | — | new-renderings | style | κήδομαι row did not cite 005 (3.4) "to care for" | Cited; 8.8 added |

Pass 1: **1 major, 14 minor, 7 style** (22 items).

### Special points: checked

- **Misprints (rule 5b): the drafter's five accepted.** Each note opens "The print has X, a misprint for Y, corrected
  here." and contains "The Greek above is left as printed."; `l`/`i` read the correction; **`t` untouched.**
  - 7.58 (12) οὗν → οὖν (same slip as 011's 5.6 and 015's 6.10).
  - 7.58 (15) οὖ → οὗ, the attracted relative (as 011's 5.4).
  - 7.61 (20) προεγνωσμενα → προεγνωσμένα (no accent).
  - 7.70 (47) εἶς → εἷς (QUESTIONS.md already lists 7.70).
  - 7.74 (51) φύσιν·μὴ → φύσιν· μὴ (missing space). No reading changes; it is noted because the token is fused.
- **Other misprints.** An accent/breathing scan and a check of every novel form found nothing else in this part.
- **Editorial signs.** ⟨τι⟩ and ⟨ἀπ⟩ (7.65): both explained, with what the manuscripts lack ✓. [τῇ] (7.68): #15 ✓.
  No †, no row of dots.
- **Drafter's doubts settled.**
  - 7.58 διάφορον: the print is kept; the note hedges (#4, #5).
  - 7.60 συνεστώς: the neuter by-form, not a misprint (#7).
  - πόνος "pain" (7.64): accepted on 020's 7.33 precedent (#8).
  - 7.66 πάθεσιν "feelings": accepted. The house πάθος "feeling" row allows it where the Stoic sense is impossible,
    and a passion of the flesh is impossible in Stoic terms.
  - 7.68 house stretches: γαλήνη "calm-of-sea" / "stillness", κρίσις "judging" / "judgment", κωλύω "prevent",
    ἀρετή "virtue" (qualified, no bearer) and οἰκειόω "made at home" (ἐξοικειοῦται) all follow the table. Accepted.
  - Telauges (#11): hedged and accepted.
  - 7.63 saying: Epictetus (1.28.4) gives it to Plato; the thought is Plato's (Republic 412e–413a, Sophist
    228c). The note's wording is right ✓.
- **Famous passages re-tested.** 7.59 (#6), 7.73 (#18), 7.74 (#19), 7.57 (#1). Kept: 7.56, 7.61 ("Living is a
  craft nearer to wrestling than to dancing" avoids the stock "art of living is more like wrestling"), 7.67
  ("it can very well happen that a man becomes divine and no one knows him for it"), 7.69 ("A character brought to
  completion has this…"), 7.71, 7.62.
- **New renderings vs the table.** No row duplicates or clashes with a table row. #21 and #22 fixed the
  citations. σαρκίδιον cites 003's σαρκία ✓. ἀπρόπτωτος (010, 4.49 "slow to rush to judgment") ✓. αἰδήμων /
  αἰδημόνως: 010 (4.49) "modest" and 020 (7.52) ✓.

### Cross-references checked
7.55 (7) "as in 4.49" ✓ (010). 7.62 (22) "πηγή, as in 7.59" ✓. 7.64 (26) "by 7.55" ✓. 7.67 (36) περιορίζειν "as in 7.55" ✓.
7.69 ὑποκρίνεσθαι, picked up by 022 at 8.5 ✓.

### Findings considered and refused
- 7.68 (44) `i` "is made at home with god or man": stiff, but it is the house οἰκειόω English, and the note
  explains it. Kept.
- 7.67 (38) `i` "do not … give up on that account the hope of being free, and modest…" follows the Greek order
  (μή … διὰ τοῦτο ἀπογνῷς); the likeness to older versions comes from the grammar. Kept.
- 7.69 (45) `i` "with no feverish pulse, no torpor, and no play-acting": a three-part list is in the Greek
  (μήτε … μήτε … μήτε), and the words are not a known version's. Kept.
- 7.66 (35) "The chapter ends on a raised dot as printed": the sentence is complete; Leopold marks no gap. Kept.
- 7.61 (20) ἕτοιμος with a feminine subject "(the adjective can serve as feminine)": true of the late use. Kept.

## Pass 2: units.json and new-renderings.md re-read in full

| # | Chapter (unit) | Field | Sev. | What was wrong | Done |
|---|---|---|---|---|---|
| 23 | 7.55 (5) | i | style | "Both of those are animal" is not English | "Both of those belong to the animal in us;" |

Pass 2: **0 major, 0 minor, 1 style**. Every pass-1 edit was re-read in place. `t` was re-asserted identical (55 units).
There is no ASCII apostrophe in `l`/`i` and no `\n` in `i`. Notes are 25–99 words.

## Totals
- Pass 1: 1 major, 14 minor, 7 style (22).
- Pass 2: 0 major, 0 minor, 1 style (1).
- gloss.json: not yet written, so not checked.

## For the owner / the run
1. Rule-5b corrections for QUESTIONS.md (this review did not touch it): 7.58 οὗν → οὖν and οὖ → οὗ; 7.61
   προεγνωσμενα → προεγνωσμένα; 7.70 εἶς → εἷς; 7.74 φύσιν·μὴ → φύσιν· μὴ.
2. For the glosser: these misprint forms take the house "printed X for Y" form: προεγνωσμενα (new). οὗν, οὖ and εἶς
   already have such entries. The fused φύσιν·μὴ should split at the dot; if the tokenizer does not split it,
   report it rather than gloss it. Also: άνθρωποι (from ⟨ἀπ⟩άνθρωποι) shows as a novel form; gloss it as the tail of
   ἀπάνθρωποι, or the build may need to read through the bracket.
3. Open doubts: 7.58 διάφορον / ἀδιάφορον and what ἀμφοτέρων refers to; who Telauges is.

## Pass 2 — glossary

Checked against conventions.md "Glossary entries" and runbook §2. All 182 new entries in `gloss.json` were checked
against every occurrence of the form in the units of 021–024, and all known forms used here against all their
occurrences. Every `__broaden__` starts with the then-current entry exactly (chained in part order). Shape, ’-only
and the 230-character limit hold for every new entry. Edits by script (/tmp/mgc021/fix.py), with assertions; `t`
untouched. The merge was simulated (021, 022, 023, then 024, onto the published glossary, tokenised as med_lib does):
no key is redefined, every broaden keeps the old entry whole, and every form is covered at its own part's build.

| Form | What was wrong | Done |
|---|---|---|
| ἀνένδοτον | masc. acc. sg. only for a two-ending adjective | "masc./fem. acc. sg." |
| ζῆσαι | a second reading "aor. opt. act. 3 sg., ζήσαι": that is a different accent, not this form | dropped |
| τρέπουσι | the second reading had no lemma ("· pres. act. 3 pl.") | "· τρέπω — turn; pres. act. 3 pl." |
| συνεστὼς | "used here as": entries are general to the form | "masc. nom. sg.; also serving for the neut. nom./acc. sg. (usual συνεστός)" |
| ἀνεπιτηδεύτῳ | masc./neut. dat. sg. for a two-ending adjective | "masc./fem./neut. dat. sg." |
| μήποτέ | "see whether perhaps"; the 7.65 note has 'take care that … never', and μήποτε also means 'never' | "never; lest ever (ὅρα μήποτε + subj., ’take care that … never’); accented μήποτέ before the enclitic τι" |
| άνθρωποι | garbled: "the form as printed is ἄνθρωπος" (a sg. for a pl.); "unsocial" not wanted | rewritten: rest of ⟨ἀπ⟩άνθρωποι, editor supplies ἀπ-; manuscripts ἄνθρωποι |
| πάγῳ | only 'rock, hill; the Areopagus'; the 7.66 note (Socrates in the frost, *Symposium*) needs 'frost' | "frost; also rock, hill (Ἄρειος πάγος, the Areopagus)" |
| διαζῆσαι | bracketed "(ἐζησα)", wrong breathing/accent and not this verb's aorist | dropped |

Broadened: εἰς (in respect of, εἰς πολλά, 7.75), ταῦτα (καὶ ταῦτα 'and that too', 7.70), αὐτὰ (neut. nom. pl., 7.58,
7.64), ὑφ (+ dat., ὑφ’ ἑαυτῷ, 7.67), δεύτερον ('secondly', 7.55), εὐπειθὴς (masc., 7.67; entry fem. only), κἀκείνου
(neut. 'that too' after μέμνησο, 7.64; the entry's 'genitive absolute' does not fit), ἀπ (the editor's ⟨ἀπ⟩, 7.65,
not the preposition) and ὑπομένων (+ acc., 'endure', 7.66).

Checked and left as they are: the glosser's 5 broadens (θεῖον, τοσούτῳ, ἀπρόπτωτον, μή, κατ), all correct.
Τηλαύγης (7.66, a Pythagorean; identity open, as the doubt says) kept. The misprints προεγνωσμενα (7.61), οὗν and οὖ (7.58) and εἶς
(7.70) all say what they stand for. Notes v. glossary: the disagreements (πάγῳ, μήποτέ, κἀκείνου) were errors in
the glossary, not the notes, so no note was changed.

Pass 2 glossary: 9 new entries corrected, 9 broadens added, 0 notes changed.
