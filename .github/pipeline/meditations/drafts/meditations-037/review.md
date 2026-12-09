# meditations-037 — review (12.9–24), passes 1 and 2: units only

This is an adversarial review under runbook §2. Files read: runbook.md, conventions.md (the house table),
README rule 5b, packet.md, units.json, new-renderings.md, and 031's and 032's reviews as the model.
Published 001–032, and the 033–035 drafts, were searched only to check cross-references and earlier renderings.
No translation was opened. Memory of known English versions was used only as a red-flag filter on `i`.

All edits were made by script (/tmp/mr036/scripts/pass1.py). The drafter's files are backed up in /tmp/mr036/037/.
The run asserted that `t` was unchanged (48 units) and that `l`/`i` hold no ASCII apostrophe. The file format is
kept. Unit numbers are 0-based.

Severity: **major** = wrong sense, a false claim that misleads, or a distinctive echo of a known translation.
**minor** = an inexact label, cross-reference or agreement, or a house-rule slip. **style** = everything else.

## Pass 1: notes, Greek → l, l ↔ i, remembered English

| # | Chapter (unit) | Field | Sev. | What was wrong | Done |
|---|---|---|---|---|---|
| 1 | 12.9 (0) | n | minor | "ὅμοιον in the neuter with no subject named, as in 4.49": ὅμοιον is masculine accusative, agreeing with the unexpressed subject of εἶναι; 010's note on 4.49 says the same | Note corrected |
| 2 | 12.9 (1) | n | minor | "ᾧ χρῆται … χράομαι with the dative, attracted from τὸ ξίφος": there is no attraction; ᾧ is dative by its own verb | "the relative is dative because χράομαι takes the dative; its antecedent is τὸ ξίφος" |
| 3 | 12.9 (1) | i | style | "has to take it up again": nothing in ἀναιρεῖται says 'has to' | "picks it up again" |
| 4 | 12.15 (14) | l, n | minor | προαποσβήσεται called future passive 'will be quenched beforehand': it is the future middle, intransitive, 'will go out' (the passive would be -σβεσθήσεται); `i` already had "go out" | `l` "will go-out beforehand"; note "future middle …, intransitive, 'will go out beforehand'" |
| 5 | 12.16 (17) | n | style | "as often in these notes" could be read as the notes of this edition | "as often in Marcus's jottings" |
| 6 | 12.24 (45) | i | style | καταφρονήσεις "think little of": the same verb is "despise" in 12.34 (038) and in the note here | "you would despise them" |

Pass 1: **0 major, 3 minor, 3 style** (6 findings, 7 field edits).

### Special points: checked

- **Misprints (rule 5b).** **`t` untouched.** The drafter listed none here, and the scan found none.
  - 12.15 opens with lower-case ἢ: not a slip but the editor's choice to make it follow on from 12.14; the note says so
    and lets it stand as a question of its own ✓.
  - 12.16 Ὅτι with a capital mid-chapter: a new heading, as printed ✓.
  - 12.11 πᾶν ὃν νέμῃ is a doubtful reading (ὃν for ὃ ἄν, or a slip), not a clear misprint: rule 5b says keep the print
    and say so. The note does ✓.
- **Editorial signs.**
  - 12.11 [τὸ ἑξῆς τῇ φύσει.]: kept in `l` inside [ ], left out of `i`; the note says Leopold deletes it and why an
    editor would (it reads like a heading copied into the text), hedged with "looks like" ✓. `l` follows the house
    τὸ ἑξῆς row ✓.
  - 12.17 [ιη′]: not a deletion but the numeral 18 printed where the usual numbering begins 12.18. The note says so,
    `l` keeps "[18]", `i` leaves it out ✓. The claim that, where 12.18 is printed apart, it opens εἰς τὸ πᾶν and 12.17
    ends at ἔστω is accurate. **Build:** checked against build_meditations.py / med_lib.py — see "For the owner".
- **Drafter's doubts.**
  - 12.10 τοιαῦτα: both readings given ✓.
  - 12.11 πᾶν ὃν νέμῃ: above ✓.
  - 12.16 γοργός: 'fierce, spirited, keen', tone hedged ✓. `i` "so fierce about it" is an interpretation the note
    owns. Kept.
  - 12.23 the argument (units 32–40): checked step by step. ὁ καταπαύσας hedged ✓; συμφερόμενον hedged ✓; κακῶς
    διετέθη aorist passive ✓; θεοφόρητος ✓; φερόμενος twice ✓.
- **Remembered English re-tested** (12.14, 12.17, 12.19, 12.21, 12.22 are anthologised).
  - Changed: none needed beyond the grammar fixes.
  - Kept:
    - 12.17 (21) "If it is not your duty, do not do it; if it is not true, do not say it.": the second half is the bare
      grammar of εἰ μὴ ἀληθές ἐστι, μὴ εἴπῃς, which no rendering can avoid; the first half takes the house καθῆκον
      "duty", not the familiar wording. Refused as an echo.
    - 12.14 (8) "a muddle of aimlessness with no one in charge" (house εἰκαιότης); "be glad that in such a heaving sea …"
    - 12.19 (24) "something better and more divine": the grammar of κρεῖττόν τι καὶ δαιμονιώτερον; the rest is the house
      νευροσπαστέω ("dangle and twitch on its strings").
    - 12.21 (28) "you will be no one, in no place": not the familiar "nobody and nowhere".
    - 12.22 (31) "as for one whose ship has turned the cape, there is stillness: everything steady, the bay without a
      ripple": house γαλήνη "stillness"; our own.
    - 12.10 (3) "See things as they are": a plain phrase, not a known version's wording.
- **New renderings vs the table.** θεραπεύω "cure" (scoped to a state of soul; house "tend" stays for the daimon) ✓;
  ἀναγωγή ✓; ἐπιτυχία ✓. ἕξις (ethics) "state" / "bent of mind" follows 035's new row (11.18) ✓.
- **House rows checked.** δόγματα "doctrines" / "principles" ✓; ὕλη, αἴτιον, ἀναφορά ✓; ἁμαρτάνω / ἁμάρτημα ✓;
  μεμπτέον ✓; εἱμαρμένη, πρόνοια ✓; εἰκαιότης ✓; τὸ ἡγεμονικόν / νοῦς ἡγεμονικός ✓; σαρκίδιον, πνευμάτιον ✓;
  σωφροσύνη "temperance" ✓; φαντασία ✓; φαῦλος "the base" ✓; καθήκει / τὸ καθῆκον "duty" ✓; ὁρμή ✓; τὸ ὑλικόν
  "matter" ✓; πάθη "passions" ✓; νευροσπαστέω ✓; διάνοια ✓; ἐπιθυμία ✓; εἰκῇ ✓; κοινωνικός / τέλος ✓; μεταβάλλω
  "change" ✓; ὑπόληψις ✓; ἐπὶ σοί "rests with you" ✓; γαλήνη ✓; ἐνέργεια `i` "activity" (see refused); ἡ τῶν ὅλων
  φύσις ✓; κόσμος ✓; καλόν "beautiful" (of what benefits the whole) ✓; τὸ συμφέρον `i` "benefits" ✓; αἰσχρόν
  "disgraceful" ✓; ἀπροαίρετον ✓; ἀκοινώνητος ✓; πρόχειρος "ready to hand" ✓; σύγκρισις / λύσις ✓; τῦφος ✓.

### Cross-references checked
- 12.9 (0) "as in 4.49" ✓ (010, unit 27: Ὅμοιον εἶναι τῇ ἄκρᾳ), with the label now matching 010's note.
- 12.13 (7) "as in 12.1" ✓ (036, unit 7). 12.16 (18) "as 4.6" ✓ (007, unit 38: τὴν συκῆν ὀπὸν μὴ ἔχειν).
- 12.20 (27) "as in 9.23" ✓ (027, unit 23: ἐπὶ τὸ κοινωνικὸν τέλος). 12.22 (30) "as in 2.15 and 12.8" ✓.
- 12.22 (31) "as in 4.49" ✓ (010, unit 27: τῇ ἄκρᾳ). 12.17 (23) "the division of 12.10" ✓.
- 12.24 (42) "as in 12.14" ✓; 12.24 (43) "as in 12.12" ✓.

### Findings considered and refused
- 12.23 (32) ἐνέργεια `i` "activity" where the house `i` is "acting", "action": πρᾶξις takes "action" in the next unit,
  and the two must stay apart. Kept.
- 12.14 (11) `i` "a mind fit to rule" for νοῦν ἡγεμονικόν, `l` "a ruling mind": fair. Kept.
- 12.9 (0) `i` "pancratiast": explained in the note. Kept.
- 12.16 (15) `i` "gives you the impression that he has done wrong": the idiom fits φαντασίαν παρασχόντος. Kept.
- 12.24 (45) the spirits of air and ether: hedged by "thought to". Kept.

## Pass 2: units.json and new-renderings.md re-read in full

Every edit was re-read in place against `l` and the note; the whole file and new-renderings.md were re-read. No new
finding. `t` re-asserted identical (48 units). Pass 2: **0 major, 0 minor, 0 style**.

## Totals
- Pass 1: 0 major, 3 minor, 3 style (6).
- Pass 2: none.

## For the owner / the run
1. Rule-5b corrections: none in this part.
2. **Build and the missing 12.18.** The source has no chapter 12.18 (Book 12's chapters run …16, 17, 19…): Leopold
   prints [ιη′] inside 12.17. `med_lib.chapters_of` takes the chapters that exist between fromCh and toCh, so 037 has
   15 chapters (parts.json says 15), the build sets `ln` 12.17 then 12.19, and the validator's chapter list comes from
   the same source, so it agrees. Tiling was simulated: all three parts reproduce their blocks exactly and the sha256
   pins match. One thing the glosser must do: `med_lib.WORD` takes ι and η as Greek letters, so **ιη** (from [ιη′]) is
   a form that needs a glossary entry or the build refuses (it is in novel-forms.json). Suggested: "ιη — Greek numeral
   18 (ι 10 + η 8); in [ιη′], the chapter number 12.18 printed in the text". translit gives "iē′", harmless.
3. For the glosser: προαποσβήσεται fut. mid. (intransitive); ὃν (12.11) needs a broaden: perhaps for ὃ ἄν with
   νέμῃ, 'whatever'; ὅμοιον masc. acc. sg. here (the entry already has both).
4. Open doubts: 12.10 τοιαῦτα; 12.11 πᾶν ὃν νέμῃ; 12.16 γοργός; 12.23 συμφερόμενον and ὁ καταπαύσας.

## Pass 2 — glossary

Checked against conventions.md "Glossary entries" and runbook §2. All 97 new entries in `gloss.json` were checked
against every occurrence of the form in the units of 033–038, and all known forms used here against all their
occurrences. Every `__broaden__` starts with the then-current entry exactly (chained in part order 036→038, written
against the published 001–032 entry; overlaps with 033–035 broadens, here only μὴ, are left to the reconcile step).
Shape, ’-only and the 230-character limit hold for every new entry. Edits by script (/tmp/mgc036/fix.py), with
assertions; `t` untouched; originals in /tmp/mgc036/. The merge was simulated (036, 037, then 038, onto the published
glossary, tokenised as med_lib does, with the forms in 033–035's gloss-assign.json counted as covered): no key is
redefined, every broaden keeps the old entry whole, and every form is covered at its own part's build.

| Form | What was wrong | Done |
|---|---|---|
| κλαυθμυρίζεσθαι | called deponent: LSJ has active κλαυθμυρίζω, 'make cry', mid. 'cry' | 'κλαυθμυρίζω — make (a child) cry; mid. κλαυθμυρίζομαι, cry, whimper …; pres. mid. inf.' |
| ἐναερίων | lemma misaccented ἐνάέριος | ἐναέριος |
| ἱλάσκεσθαι | passive sense of τὸ ἱλάσκεσθαι ('the being appeased', as `l` and the note) missing | added |
| ἐπιτυχίαν | κατ’ ἐπιτυχίαν, 'by chance' (12.24), not given (glosser's doubt) | added; κατ needs no broaden ('according to, out of, from') |
| ἀναιρεῖται | pass. reading of the same form missing | '(or pass., is taken away, destroyed)' added |
| παύσηται | parse order 'aor. subj. mid.' | 'aor. mid. subj.' |
| ιη | wording tied to one passage | 'the Greek numeral 18 (ι = 10, η = 8); printed [ιη′], a chapter number (12.18) set into the text, not read' |

Broadened (2): τό (standing alone, pointing ahead, 'the (following)': δεύτερον τό· 12.24, ἢ τό 12.32), δίκη (Δίκη
personified, ἡ Δίκη 12.24). μὴ re-chained on 036's broaden, keeping only the question reading (μὴ φόβος;) as new.

Checked and left as they are: the glosser's broadens ὃν (ὃν for ὃ ἄν, as the note), ὅμοιον, ὅσον, all correct.
Doubts checked and kept: νέμῃ and παραφέρῃ (act. subj. 3 sg. · mid./pass. 2 sg., genuine homographs), προαποσβήσεται
(fut. mid., intransitive, as the note), κατέκρινεν (aor./impf. same spelling). Notes v. glossary: no disagreement;
no note was changed.

Pass 2 glossary: 7 new entries corrected (7 rows), 2 broadens added, 0 notes changed.
