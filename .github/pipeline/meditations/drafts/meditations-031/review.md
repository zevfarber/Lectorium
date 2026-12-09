# meditations-031 — review (10.17–32), passes 1 and 2: units only

This is an adversarial review under runbook §2. Files read: runbook.md, conventions.md (the house table),
README rule 5b, packet.md, units.json, new-renderings.md, and 027's and 028's reviews as the model.
Published 001–028 were searched only to check cross-references and earlier renderings. No translation was opened.
Memory of known English versions was used only as a red-flag filter on `i`.

All edits were made by script (/tmp/mr029/scripts/pass1.py, pass2.py). The drafter's files are backed up in
/tmp/mr029/bak/031/. Each run asserted that `t` was unchanged (40 units) and that `l`/`i` hold no ASCII apostrophe.
The file format is kept. Unit numbers are 0-based.

Severity: **major** = wrong sense, a false claim that misleads, or a distinctive echo of a known translation.
**minor** = an inexact label, cross-reference or agreement, or a house-rule slip. **style** = everything else.

## Pass 1: notes, Greek → l, l ↔ i, remembered English

| # | Chapter (unit) | Field | Sev. | What was wrong | Done |
|---|---|---|---|---|---|
| 1 | 10.20 (4) | i | style | "is to that one’s advantage" read awkwardly | "is to its advantage, and to its advantage just at the time when she brings it." |
| 2 | 10.21 (5) | n | minor | "a line of verse from a lost play of Euripides": Marcus's words are not one line as Euripides wrote it, and the note claimed an exactness it cannot show | "taken, perhaps loosely, from a passage of a lost play of Euripides, which Aristotle quotes too" |
| 3 | 10.23 (10) | i | style | "the country is no more than this" blurred τοιοῦτο ἐκεῖνο, 'that is such (as here)' | "that the country is just like this" |
| 4 | 10.28 (25) | n | style | τὴν ἔνδεσιν ἡμῶν: the reading that takes it with οἰμώζων (with other punctuation) was not mentioned | Added; Leopold's full stop rules it out |
| 5 | 10.31 (33) | i | minor | "what has once changed will never be again in all of boundless time" followed a well-known older version | "that a thing once changed will be no more, through time without limit." (pass 2 settled the tense) |
| 6 | 10.31 (36) | i | minor | "made these things your own … as a bright fire turns whatever you throw into it into flame and light" was close to a well-known modern and an older version | "Stay at it, then, until you have made these too your own, as a strong stomach makes all things its own, as a bright fire, whatever you throw on it, makes flame and radiance out of it." (Greek order) |
| 7 | 10.32 (37) | i | minor | "let whoever thinks any such thing of you be a liar" was close to a well-known older version; ψευδέσθω is 'let him be lying', ὑπολήψεται the house 'judge' | "and if anyone forms such a judgment of you, let him be speaking falsely." |

Pass 1: **0 major, 4 minor, 3 style** (7 field edits).

### Special points: checked

- **Misprints (rule 5b).** **`t` untouched.** The drafter listed none here, and the scan found none.
  - Οἵαν (10.31) is a capital after a question mark; the note says it is as printed. Like Ἤδη (027) and Ἴσον (028),
    it is not treated as a slip ✓.
  - Enclitic accents (ἐστί μοι, ποῖόν τι, ἀληθεύοντι περὶ σοῦ, εἶναί σε) are regular. ἐφιστάνων (10.29) is the late
    present, noted ✓.
- **Editorial signs.**
  - ⟨οὖν⟩ (10.25): said to be Leopold's, and what it does ✓.
  - ⟨ἢ⟩ (10.30): said to be Leopold's, making a list of three ✓.
  - The parenthesis (ὅσα καὶ οἷα;) (10.26): explained as Marcus's aside ✓.
  - Quotation marks in 10.21 and 10.23: explained ✓.
- **Drafter's doubts and source claims settled.**
  - 10.19 ἀνδρονομούμενοι: hedged ("apparently 'lording it over men'; the sense is not certain") ✓.
  - 10.21 Euripides / Aristotle: the lines are a fragment of an unnamed play of Euripides, and Aristotle quotes them
    in the Nicomachean Ethics (8.1). Both claims stand; the wording is now hedged (#2).
  - 10.22 ὑπάγεις: hedged (go elsewhere, or leave life) ✓; 032 (10.36) uses ὑπάγειν of dying, which the note does
    not need to anticipate.
  - 10.23 Theaetetus: the herdsman's fold walled in on a mountain and the milking are in Theaetetus 174d–e, of the
    king or tyrant; "quoted loosely" is right ✓.
  - 10.31 Severus "perhaps the 'brother Severus' of 1.14" ✓ (hedged). Σωκρατικόν, name or 'a follower of
    Socrates', left open ✓. "Most of these names are unknown to us" ✓.
- **Famous passages re-tested** (10.31 flagged).
  - Changed: 10.31 (#5, #6), 10.32 (#7).
  - Kept:
    - 10.17 (0) "every particular thing, set against substance, is a fig seed, and set against time, one turn of a
      drill": κεγχραμίς and τρυπάνου περιστροφή given plainly; no known version's wording.
    - 10.25 (14) "The man who flees his master is a runaway slave. But the law is master, and so the lawbreaker is a
      runaway.": the syllogism is the Greek's; ⟨οὖν⟩ "so" and "runaway slave" are our own.
    - 10.31 (32) "Nowhere, or who knows where.": not the familiar "or anywhere".
    - 10.31 (33) "smoke, as nothingness": kept; the clause after it changed.
    - 10.32 (38–39): built from the grammar (κρῖνον "make up your mind", αἱρεῖ λόγος "reason does not require").
- **New renderings vs the table.**
  - δραπέτης: no earlier use ✓.
  - ἐξοικειόω: a strengthened οἰκειόω; 021 (7.68) `l`/`i` "made at home (with)" checked ✓. `i` "make (one's) own"
    is plain English for assimilating food, not a borrowed phrase; the distinctive fire clause was rebuilt (#6).
- **House rows checked.** αἰών / οὐσία / φαντασία ✓; τὰ ὑποκείμενα "the objects themselves" ✓; ἐπινοέω "hold in
  your thoughts" ✓; σκέδασις beside σκεδασμός ✓; ἡ τῶν ὅλων φύσις ✓; εὐθυμέω "be content" ✓; ἡγεμονικόν ✓;
  νοῦς "mind" ✓; κοινωνία "fellowship" ✓; σαρκίδιον "paltry flesh" ✓; λυποῦμαι "be pained" ✓; ὀργίζομαι ✓;
  ὁ τὰ πάντα διοικῶν ✓; αἴσθησις "perception" ✓; ὁρμή ✓; αὐλή "the court" ✓; δυσαρεστέω "be discontented" (see 029
  #12) ✓; τὸ λογικὸν ζῷον ✓; ἁμαρτία / ἁμαρτάνω ✓; δοξάριον ✓; ὀργή ✓; ὕλη "material" ✓; ἐπὶ σοί "rests with
  you" ✓; κωλύω "prevent" ✓; ὑπολαμβάνω ✓.

### Cross-references checked
- 10.23 (10) "as in 4.3" ✓ (007, unit 5: ἀναχωρήσεις … ἀγροικίας καὶ αἰγιαλοὺς καὶ ὄρη, the retreats people seek).
- 10.31 (31) "1.14" ✓ (001, unit 43: Παρὰ τοῦ ἀδελφοῦ μου Σεουήρου, "From my brother Severus").

### Findings considered and refused
- 10.19 (2) `i` "relieve themselves" for ἀποπατοῦντες: the Greek word is itself a euphemism ('go off the path'), and
  `l` has "defecating"; not bowdlerized. Kept.
- 10.26 (17) `i` "What comes from what?" for ἐξ οἵου οἷον: flat but accurate; the note gives the wonder. Kept.
- 10.28 (23) "piglet at the sacrifice, kicking and squealing": our own. Kept.
- 10.30 (29) `i` "especially when" for a genitive absolute: fair. Kept.
- 10.31 (35) the exclamation ending at "·" given "!" in `l`/`i`: οἵαν is exclamatory. Kept.

## Pass 2: units.json and new-renderings.md re-read in full

Every edit was re-read in place. In 10.31 (33) the pass-1 "exists no longer" lost the future of οὐκέτι ἔσται; it
is now "will be no more" (style). `t` was re-asserted identical (40 units). Pass 2: **0 major, 0 minor, 1 style**.

## Totals
- Pass 1: 0 major, 4 minor, 3 style (7).
- Pass 2: 1 style.

## For the owner / the run
1. Rule-5b corrections: none in this part.
2. For the glosser: οἵαν (capital Οἵαν, 10.31) keys lower-cased as usual; ἐφιστάνων is the late present participle;
   ἀνδρονομούμενοι is uncertain in sense.
3. Open doubts: 10.19 ἀνδρονομούμενοι; 10.22 ὑπάγεις; 10.28 τὴν ἔνδεσιν ἡμῶν; 10.31 Σωκρατικόν.

## Pass 2 — glossary

Checked against conventions.md "Glossary entries" and runbook §2. All 120 new entries in `gloss.json` were checked
against every occurrence of the form in the units of 029–032, and all known forms used here against all their
occurrences. Every `__broaden__` starts with the then-current entry exactly (chained in part order 029→032). Shape,
’-only and the 230-character limit hold for every new entry. Edits by script (/tmp/mgc029/fix.py), with assertions;
`t` untouched. The merge was simulated (029, 030, 031, then 032, onto the published glossary, tokenised as med_lib
does): no key is redefined, every broaden keeps the old entry whole, and every form is covered at its own part's build.

| Form | What was wrong | Done |
|---|---|---|
| προστετηκὸς | '(or masc. acc. sg.)': wrong | dropped |
| σιωπῇ | σιωπάω subj. reading wrong (that would be σιωπᾷ) | removed |
| στέρεσθαι | lemma στερέω (its pres. pass. inf. is στερεῖσθαι) | lemma στέρομαι |

Broadened (3): ὅλον (τὸ ὅλον, 'in sum'), μήτι (tentative, 10.21), ἄντικρυς ('outright, plainly').

Checked and left as they are: the glosser's 2 broadens (κύριος, νέμων), all correct. Doubts checked and kept:
ἰσχούσης, ἐξειλεῖται, καταθρασύνομαι, συνέκρινεν ('impf. the same form' is right), the names (Σωκρατικὸν).
Notes v. glossary: no disagreement; no note was changed.

Pass 2 glossary: 3 new entries corrected (3 rows), 3 broadens added, 0 notes changed.
