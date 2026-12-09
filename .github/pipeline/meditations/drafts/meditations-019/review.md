# meditations-019 — review (7.1–22), passes 1 and 2: units only

This is an adversarial review under runbook §2. Files read: runbook.md, conventions.md (the house table, with the
rows from 017's and 018's new-renderings.md), README rule 5b, QUESTIONS.md, packet.md, units.json,
new-renderings.md, and 017's and 018's reviews as the model. Published 001–016 (and the 017/018 drafts) were
searched only to check cross-references and earlier renderings. The archived source (JSON and Perseus TEI) was
read only to test the misprints. No translation was opened. Memory of known English versions was used only as a
red-flag filter on `i`.

All edits were made by script (/tmp/mr019/pass1.py, pass2c.py, pass2d.py). Each run asserted that `t` was
unchanged against the drafter's file (65 units). The units still tile the packet's blocks exactly. The file format
is kept (indent 1, no trailing newline). No gloss.json exists yet, so the glossary check is left for the
second-pass glossary review. Unit numbers are 0-based indices into `sentences`.

Severity: **major** = wrong sense, a false claim that misleads, or a distinctive echo of a known translation.
**minor** = an inexact label, cross-reference or agreement, or a house-rule slip. **style** = everything else.

## Pass 1: notes, Greek → l, l ↔ i, remembered English

| # | Chapter (unit) | Field | Sev. | What was wrong | Done |
|---|---|---|---|---|---|
| 1 | 7.2 (5) | n | style | "The print closes with a full stop; the sense is a question" left open whether this is a rule-5b correction | The note now says the English reads a question, but no misprint is claimed: the question could end after σβεσθῶσιν or at the close, so the correction is not certain. Trimmed to 95 words in pass 2 (#19) |
| 2 | 7.2 (9) | n | minor | "the dead principles of the first sentence can be brought back": ἀναβιῶναί σοι is about you coming back to life, not the principles. This disagreed with `l` and `i` | "Leopold's capital marks a fresh start within the chapter. As the principles can be kindled again, so you yourself can come back to life." |
| 3 | 7.3 (11) | i | minor | "flocks of sheep, herds of cattle": "of sheep" is the wording of a known older version of this anthologised list, and "of cattle" is not in the Greek | "flocks and herds," |
| 4 | 7.3 (12) | i | style | "but follow closely this:" is not English word order | "but follow this closely:" |
| 5 | 7.4 (13) | n | minor | False count: "Δεῖ … governs all four infinitives". There are three (παρακολουθεῖν, ὁρᾶν, παραφυλάσσειν) | "all three" |
| 6 | 7.5 (16) | n | style | "subjunctive of καθήκει" gives a 3 sg. form as the lemma | "subjunctive of καθήκω, used impersonally (καθήκει, 'it is befitting')" |
| 7 | 7.8 (21) | i | minor | "Do not be troubled by what lies ahead: you will reach it, if reach it you must…" turns the third-person imperative μὴ ταρασσέτω into a second-person passive. That is the shape of the widely quoted modern version of this chapter | Rebuilt from the grammar: "Let what is to come not trouble you; you will arrive at it, if there is need, bringing the same reason you now bring to bear on what is before you." |
| 8 | 7.9 (22) | l | minor | σύνδεσις `l` "binding" disagreed with 006 (3.13), whose `l` is "binding-together", and with 017's ἐπισύνδεσις (6.38). The note itself glosses 'binding together' | `l` "the binding-together (is) holy". The new-renderings row now has `l` "binding-together" and cites 3.13 and 6.38 |
| 9 | 7.9 (24) | i, n | minor | `i` dropped the γάρ that `l` keeps ("For (there is)…"). It also made λόγος κοινός a separate item ("one law, one reason"). In the Greek, λόγος κοινός stands in apposition to νόμος εἷς with no καί and no εἷς: the one law is the common reason. The note was silent on this | `i` "For there is one world … one substance and one law, the reason common to every thinking creature; and one truth; …". The note now says "λόγος κοινός stands beside νόμος εἷς without καί: the one law is the reason shared by all." |
| 10 | 7.13 (29) | l | minor | νόησις: `l` "conception" here, but 020's 7.30 has `l` "the thinking". The new row (019) claimed both places with `l` "conception" | Unified on `l` "thinking": "And the thinking of this will strike you more". The row now has `l` "thinking" (020 already agreed) |
| 11 | 7.14 (33) | i | style | "Let anything that will fall on you from outside fall on those parts…": "on you" is not in the Greek, and the doubled "fall on" reads awkwardly | "Let whatever will strike from outside strike those parts that can be affected by the blow." |
| 12 | 7.14 (34) | i | minor | μέμψεται is future ("will blame", as in `l` and the note), but `i` had "can find fault" | "will find fault, if they choose" |
| 13 | 7.15 (37) | i | minor | "and keep my own colour": a known older version has "keep my colour". Also ἔχειν is 'have', as in `l` | "my part is to be emerald and have a colour of my own." |
| 14 | 7.16 (40) | n | minor | False label: "with the cognate accusative τροπάς". τροπάς is governed by εἰς and is not an accusative object of τρέψει. It is only a noun of the same root | "τρέψει, future of τρέπω, 'turn'; εἰς … τροπάς, 'into turnings', uses a noun of the same root as the verb" |
| 15 | 7.17 (49) | i | minor | The note says δέ is 'but' here, and `l` has "But", but `i` dropped it. `i` also added "your" to "the old custom" | "But you have come by the old habit." |
| 16 | 7.18 (56) | i | minor | μεταβαλεῖν is intransitive ("you-changing" in `l`), but `i` had "to be changed". "for you, too, to be changed is …" also follows the clause shape of a known older version | "Do you not see, then, that your own changing, too, is of the same kind, and just as necessary to the nature of the universe?" |
| 17 | 7.18 (56) | n | style | "Marcus means above all death" states an inference as fact | "Marcus probably means above all death." |
| 18 | new-renderings.md | συγγενής | style | The row did not cite earlier published renderings: 003 (2.1) `l` "the kinsman", `i` "one who is my kin"; 005 (3.4) `l` "akin" | Added "…published before this row" |

Pass 1: **0 major, 12 minor, 6 style** (18 items: 17 in units.json, plus #18 and the row parts of #8 and #10 in new-renderings.md).

### Special points: checked

- **Misprints (rule 5b).** σύνὸεσις (7.9) and λογικῶ (7.11) are in both the archived JSON and the Perseus TEI. Each
  can be read only one way. σύνὸεσις is no word (δ has become ὸ, and a grave sits mid-word). λογικῶ must be the
  dative λογικῷ to agree with τῷ … ζῴῳ. Both notes already open in the house form and end "The Greek above is left
  as printed." `l` and `i` read the corrections. Accepted. **`t` was not touched.**
- **Other misprints.** A script flagged every word with two accents, two breathings, a grave not on the last
  syllable, or a final -ῶ/-ῆ/-ᾶ with no iota subscript. All other hits are regular enclitic accents (τοῦτό ἐστιν,
  Φοβεῖταί τις, ἔβλαψέ σε …) or real forms (παραχωρῶ, ποιῶ, ῥῶ). No further misprint was found in 7.1–22.
- **καταληκτικῶς (7.13): settled as not a misprint.** The form exists (from καταλήγω), and the sense
  'conclusively, as complete in itself' is possible though rare. καταληπτικῶς is a conjecture, not the only
  possible reading, so rule 5b does not apply. The note keeps the print, says the sense is uncertain and gives the
  alternative, with the house gloss for καταληπτικῶς ('with a firm grasp'). Kept.
- **7.2 full stop.** See #1. This is not treated as a misprint because the place of the question mark is not
  certain.
- **Editorial signs.** ⟨αἱ⟩ (7.1, unit 3) and ⟨ἡγεμονικὸν⟩ (7.17, unit 46) are each explained where they stand.
  `l` keeps the brackets and `i` reads the words. There is no [ ] or † in this part.
- **Factual claims.** Chrysippus headed the Stoa in the later third century BC. Socrates was executed in 399 BC.
  Epictetus taught in the late first and early second century AD. All three are right (7.19). σιγιλλάρια is the
  Latin sigillaria. Kept.
- **Famous passages re-tested** (drafter's list): 7.2 (unit 9–10: "Coming back to life is open to you…" was
  rebuilt from ἀναβιῶναι; kept), 7.3 (#3), 7.8 (#7), 7.9 (#9), 7.10 (kept: "heaped over and buried by endless
  time" is ours), 7.15 (#13), 7.18 (#16), 7.19 (kept), 7.20 (kept: "draws my mind off … man’s make-up"), 7.21
  (kept: "Close at hand is your forgetting of all things", not the familiar "soon you will have forgotten"), 7.22
  (kept: "It belongs to a human being…").
- **New renderings vs the table.** μέλος/μέρος, πταίω: no clash. σύνδεσις: #8. συγγενής: #18. νόησις: #10, and
  kept apart from διάνοια and νοῦς as the row says.

### Cross-references checked
7.12 → 3.5: 005 has ὀρθὸν … οὐχὶ ὀρθούμενον, `i` "So you must be upright, not set upright", in chapter 3.5 ✓.
ἐπὶ σοί (7.16 note) is the house row ✓. House rows used (ἡγεμονικόν, κόσμος, κακία, κοινωνία, καθῆκον, αἰών,
σωμάτιον, ψυχάριον, κρίσις from 018, νευροσπαστέομαι, κατασκευή, ἁμαρτάνω, τὸ πρέπον) ✓.

### Findings considered and refused
- 7.1 (0) `i` "wickedness" for κακία: the house allows it for people's conduct, and that is what is meant. Kept.
- 7.3 (11) n: μυίδιον, 'little mouse (or little fly)'. The hedge is honest. Kept.
- 7.4 (13) n: "the pair is taken in reverse order" (chiasmus) is an interpretation, but the Greek allows it and `i`
  follows it openly. Kept.
- 7.16 (38): εἰς ἐπιθυμίαν after φοβεῖ, with the hedge that words may have dropped out, and `i` supplying "drive
  itself". The hedge is said. Kept.
- 7.18 (51) n: "φοβεῖται, middle of φοβέω". φοβέομαι is middle-passive. The label is loose but not false. Kept.
- 7.18 (53) n: δύνασαι "the uncontracted second singular" is said against δύνᾳ/δύνῃ. Defensible. Kept.
- 7.19 (58) `i` "gulped down": the l "drunk-down" and the note's 'gulp down' agree in sense. Kept.
- 7.22 (63) n: "συμπροσπίπτῃ, subjunctive" (present). Brief, not wrong. Kept.

## Pass 2: units.json and new-renderings.md re-read in full

| # | Chapter (unit) | Field | Sev. | What was wrong | Done |
|---|---|---|---|---|---|
| 19 | 7.2 (5) | n | style | After #1 the note ran to 117 words, over the house range | The incidental "δύναται is singular…" was cut and the rekindling gloss shortened: 95 words |

Pass 2: **0 major, 0 minor, 1 style**. Every pass-1 edit was re-read in place, `t` was re-asserted identical
(65 units), and the units tile the packet. There is no `\n` in `i`, no ASCII apostrophe in `l`/`i`, and no
translator named. Notes are 25–100 words (7.9, unit 24, reaches 100 after #9).

## Totals
- Pass 1: 0 major, 12 minor, 6 style (18).
- Pass 2: 0 major, 0 minor, 1 style (1).
- gloss.json: not yet written, so not checked.

## For the owner / the run
1. Rule-5b corrections in this part, for QUESTIONS.md (this review did not touch it): 7.9 σύνὸεσις → σύνδεσις;
   7.11 λογικῶ → λογικῷ. Check them against Leopold's page.
2. For the glosser: σύνὸεσις and λογικῶ are misprints, so their entries take the house misprint form. καταληκτικῶς
   is not a misprint. Gloss it from καταλήγω, and give the uncertainty and the conjecture καταληπτικῶς.

## Pass 2 — glossary

Checked against conventions.md "Glossary entries" and runbook §2. All 161 new entries in `gloss.json` were checked
against every occurrence of the form in the units of 019 and 020. All known forms used in 019/020 (562 in all) were
checked against all their occurrences. Every `__broaden__` starts with the current published entry exactly. Shape,
’-only and the 230-character limit hold for every new entry. None of the new forms is already in the glossary, and
none is also defined in 020's gloss. Edits by script (/tmp/mgc019/fix.py), with assertions; `t` untouched. The
merge was simulated (019, then 020, onto the published glossary): no key is redefined, every form has an entry.

| Form | What was wrong | Done |
|---|---|---|
| δύνῃ | "pres. mid. subj." did not say δύναμαι is deponent (middle/passive forms only) | deponent said; subj. 2 sg., and later indic. 2 sg. for δύνασαι |
| δεήσῃ | homograph missing: fut. mid. 2 sg. of δέομαι | added after " · " |
| μετεχόντων | homograph missing: pres. imper. act. 3 pl. | added |
| καταληκτικῶς | kept as printed (not a misprint), but did not say the sense is uncertain or give the conjecture, as the 7.13 note does | "sense uncertain; some read καταληπτικῶς, with a firm grasp" |
| φοβούμενον | masc. acc. sg. missing | added |
| ἄπιθι | ἄπειμι is ambiguous | "ἄπειμι (εἶμι, go)" |

Broadened (known forms whose entry did not cover the use here): ἔστιν (accented after elided τοῦτ’, 7.1, as the
note says), ἔξω (+ gen., τὰ ἔξω τῆς διανοίας, 7.2), οἷόν (neut. nom. correlative, οἷόν ἐστιν … τοῦτον, 7.13),
λόγον ('relation, proportion', τοῦτον ἔχει τὸν λόγον, 7.13), χεῖρον (predicate acc., χεῖρον ἐποίησεν, 7.22), μὴ
('lest' after μεριμνάτω, and οὐδὲν μὴ πάθῃ, 7.16), μή ('lest' after περισπᾷ, 7.20). 020 also broadens λόγον and μὴ;
its entries begin with these, so the 020 build finds the 019 entry inside its own.

Checked and left as they are: the glosser's 9 broadens (αὐτὴ, αὐτὸς, μέλος, ποιήσω, στοιχείου, συνήθη, ἐμοῦ,
ἐποίησεν, ὀλίγον), all correct. The misprints σύνὸεσις and λογικῶ say what they are misprints for; μυιδίων keeps
both 'mouse' and 'fly', as the note does. ἐπὶ, παρὰ, πρὸς, κατὰ checked against every use in 019: covered (πρὸς is
broadened in 020). 2 sg. middle forms (δύνασαι, χρᾷ, φοβεῖ, ταράσσῃ, ἐμποδίζῃ, μεταβάλῃ, τρέψει): right. Notes v.
glossary: no contradictions in 019.

Pass 2 glossary: 6 new entries corrected, 7 broadens added, 0 notes changed.
