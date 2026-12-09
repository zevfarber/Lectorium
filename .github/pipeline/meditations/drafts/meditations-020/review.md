# meditations-020 — review (7.23–54), passes 1 and 2: units only

This is an adversarial review under runbook §2. Files read: runbook.md, conventions.md (the house table, with the
rows from 017's and 018's new-renderings.md), README rule 5b, QUESTIONS.md, packet.md, units.json,
new-renderings.md, and 017's and 018's reviews as the model. Published 001–016 (and the 017/018 drafts) were
searched only to check cross-references and earlier renderings. The archived source (JSON and Perseus TEI) was
read only to test the misprints and 7.24. No translation was opened. Memory of known English versions was used
only as a red-flag filter on `i`. Sources of quotations were checked from knowledge of the Greek texts quoted
(Plato, Euripides, Aristophanes), not from any translation of Marcus.

All edits were made by script (/tmp/mr019/pass1.py, pass2.py, pass2b.py, pass2c.py). Each run asserted that `t`
was unchanged against the drafter's file (60 units). The units still tile the packet's blocks exactly. The file
format is kept. No gloss.json exists yet. Unit numbers are 0-based indices into `sentences`.

Severity: **major** = wrong sense, a false claim that misleads, or a distinctive echo of a known translation.
**minor** = an inexact label, cross-reference or agreement, or a house-rule slip. **style** = everything else.

## Pass 1: notes, Greek → l, l ↔ i, remembered English

| # | Chapter (unit) | Field | Sev. | What was wrong | Done |
|---|---|---|---|---|---|
| 1 | 7.23 (0) | i | minor | ὕλη: the house `i` is "material", but `i` had "its stuff" | "it has used its material for a little tree;" |
| 2 | 7.24 (4) | i | **major** | "…when it is often worn, the face’s grace dies away …, or in the end is put out, so that it cannot be lit again at all" follows, clause by clause, the shape of a well-known older version ("when it is often assumed … dies away … cannot be again lighted up at all"). λίαν was overstated as "utterly" | Rebuilt from the Greek: "A wrathful cast of face is very much against nature. When it comes often, the face’s grace dies away in it, or is at last quenched, so that it can no longer be kindled at all." (ἐπίκοτον 'wrathful', ἀπεσβέσθη 'quenched', ἐξαφθῆναι 'be kindled', as in the note) |
| 3 | 7.24 (4) | n | minor | Settling the sense: the note said the clause is "hard to construe" but did not say why. Two things fail: ᾖ with the infinitive ἐναποθνῄσκειν has no clear construction, and ἀπεσβέσθη is an aorist indicative after ὅταν, which takes the subjunctive | Both are now named. The note keeps "may be damaged, though Leopold does not mark it" and "The English gives the likely sense". It is **not** a rule-5b misprint: more than one repair is possible (e.g. ἐναποθνῄσκῃ τὸ πρόσχημα … ἀποσβεσθῇ), so the print is kept |
| 4 | 7.25 (7) | i | style | ἄλλα … πάλιν ἄλλα: "new things … yet others" ("yet others" presupposes "others") | "other things" |
| 5 | 7.26 (8) | i | style | "…what he took to be good or bad, that led him to do wrong" is broken syntax | "…what he took to be good or bad when he did wrong." |
| 6 | 7.27 (13) | l | minor | ἐκτιμάω `l` "over-value" overstated the verb. The note has 'value highly' | `l` "to value them highly" |
| 7 | 7.28, 7.33 (14, 25) | l | minor | γαλήνη `l` "calm-weather". Published 011 (5.2) already has `l` "calm-of-sea", `i` "stillness". The same Greek gets the same English | `l` "calm-of-sea" in both units. The row now has `l` "calm-of-sea" and cites 011 (5.2), both layers |
| 8 | 7.31 (20) | i | style | "with treating as no matter whatever lies in the middle" is not English | "and with not caring either way about whatever lies between virtue and vice." (The plain "with indifference towards …" would echo a known older version.) |
| 9 | 7.35 (28) | i | minor | θεωρία: house `i` "study", "contemplation", but `i` had "can survey" | "A mind, then, that has grandeur in it and contemplates all time and all substance:" |
| 10 | 7.36 (30) | n | minor | "Ancient writers give it to Antisthenes" implied they agree. Diogenes Laertius (and Epictetus) give it to Antisthenes, but Plutarch puts it in Alexander's mouth | "(Plutarch puts it in Alexander's mouth); Marcus names no one." |
| 11 | 7.41 (35) | n | style | "where the mother of twin sons speaks" states who speaks the fragment as fact | "probably spoken by Antiope herself, the mother of twin sons." |
| 12 | 7.44 (38) | i | minor | ὦ ἄνθρωπε: the note calls it "blunt", but `i` had the polite "sir" | "my man" |
| 13 | 7.49 (48) | i | style | "all those changes of empire": ἡγεμονία is 'dominion', and τοσαύτας is 'so many' | "so many changes of dominion." |
| 14 | 7.50 (52) | n | minor | "βλάστοντα … from a by-form of βλαστάνω" asserted a lemma. The accent marks a present participle, but the expected form in the line is the aorist βλαστόντα, so the accent may be a slip, though that is not certain. "Chrysippus" (the play) could be confused with the Stoic of 7.19 | "is accented as a present participle; the aorist βλαστόντα, 'sprung', may be meant, but that is unsure, so the print is kept." and "(not the Stoic)" |
| 15 | 7.54 (59) | n | style | "παρεισρυῇ, aorist subjunctive" | "aorist subjunctive, passive in form" (2nd aorist passive ἐρρύην used as active) |

Pass 1: **1 major, 7 minor, 7 style** (15 items: 16 field edits in units.json, plus #7's row in new-renderings.md).

### Special points: checked

- **Misprints (rule 5b): the drafter's three accepted.** All are in both the archived JSON and the Perseus TEI.
  - 7.34 (26): a full stop after φεύγουσαι, though μέν … δέ joins the two participles. It can only be a comma.
  - 7.45 (40): Ὁὕτω, a capital omicron with a rough breathing in place of the opening quotation mark. It can only be
    ‘Οὕτω, and the closing ’ at the end of 7.45 confirms it.
  - 7.46 (43): εἶς for εἷς in οὐδ’ ἂν εἷς ἐκφύγοι. QUESTIONS.md already lists 7.46 for this.

  Each note opens "The print has X, a misprint for Y, corrected here." and contains "The Greek above is left as
  printed." `l`/`i` read the corrections. **`t` was not touched.**
- **Other misprints.** The same script as in 019 found nothing else, apart from #14 (βλάστοντα, doubtful, so not
  corrected) and προιούσης (7.53). The source never prints the diaeresis (cf. 017's ἀιδίου), so the note reads
  προϊούσης without a correction. Accepted.
- **Editorial signs.** ⟨ἀγαθόν⟩ (7.23, unit 3): explained, with the sense without it ✓. ⟨ἔργα⟩ (7.44, unit 39):
  Plato's Apology 28b has ἀνδρὸς ἀγαθοῦ ἔργα ἢ κακοῦ, so "Leopold's supplement from Plato's text" is right ✓.
  ⟨δεῖ⟩ (7.45, unit 41): Apology 28d has ἐνταῦθα δεῖ, ὡς ἐμοὶ δοκεῖ, μένοντα κινδυνεύειν ✓. The row of dots in 7.51
  is explained ✓. There is no [ ] or † in this part.
- **Sources of quotations.** All were verified, and none is overclaimed:
  - 7.31 Democritus: by convention sweet and bitter, in truth atoms and void. The note's version, and its remark
    that Marcus ends with "the elements", are right ✓.
  - 7.33 Epicurus: severe pain is brief and chronic pain mild. Marcus does not name him here ✓.
  - 7.35 Republic Book 6 (486a). The philosophic nature, with ἦ δ’ ὅς and the reply Ἥκιστά γε. "Perhaps from memory"
    is a fair hedge, since the wording differs slightly ✓.
  - 7.36 Antisthenes: #10.
  - 7.38 Euripides, Bellerophon (a fragment) ✓.
  - 7.39: an anonymous hexameter. It scans (–uu|–uu|– –|– –|–uu|– –), and Leopold prints it as prose (the packet does
    not mark it [verse]) ✓.
  - 7.40 Euripides, Hypsipyle. The governing "it is necessary" is not quoted, as the note says ✓.
  - 7.41 Euripides, Antiope (#11) ✓.
  - 7.42 Aristophanes, Acharnians (the parabasis: τὸ γὰρ εὖ μετ’ ἐμοῦ καὶ τὸ δίκαιον ξύμμαχον ἔσται). The note's
    "will fight on his side" is right ✓.
  - 7.44–45 Apology 28b and 28d. The context (the question whether he is not ashamed of a pursuit that endangers
    him) is right ✓.
  - 7.46 Gorgias (512d–e), Socrates to Callicles after the pilot and the engineer ✓.
  - 7.48: "neither is found word for word in Plato" stands, and the hedge is right ✓.
  - 7.50 Euripides, Chrysippus ✓.
  - 7.51 Euripides, Suppliants (Iphis on those who would stretch out life). The second pair of lines is unknown ✓.
- **Famous passages re-tested** (drafter's list): 7.24 (#2, not on the list but the one real echo found), 7.25
  (#4; "ever young" kept), 7.26 (#5; kept otherwise), 7.27 (kept: "in their case remind yourself how much you
  would be looking for them"), 7.36 (kept), 7.37 (kept: "Disgraceful: that the face should do as it is told…"),
  7.47 (kept: "scour away the grime of life down here on the ground"), 7.49 (#13), 7.54 (kept: "work with a
  craftsman’s care on the impression now before you").
- **New renderings vs the table.**
  - γαλήνη: see #7.
  - αἰδώς: verified against 006 (3.7: `l` "modesty", `i` "self-respect"), 014 (5.33) and 016 (6.16: "respect") ✓.
  - ἀπαθής (physics): it is kept apart from the ethical row, as the row says ✓.
  - σύμβασις: no clash ✓.
  - νόησις (7.30, from 019's row): now `l` "thinking" in both parts (019 review #10) ✓.

### Cross-references checked
7.24 (5) παρὰ φύσιν / παρὰ τὸν λόγον within the chapter ✓. 7.32 "a heading, as in the next two chapters": 7.33
Περὶ πόνου and 7.34 Περὶ δόξης ✓. 7.51 "as in the chapter before": 7.50 also opens Καί + verse ✓. 7.53 ἐπὶ σοί,
εὐοδέω, κατασκευή, ἐνέργεια, ἀκατάληπτος: house rows ✓.

### Findings considered and refused
- 7.38 (32) `i` drops the first γάρ. The note explains that it links to a lost context. A bare "For" at the head of
  a stand-alone line in `i` would mislead, and `l` keeps it. Kept.
- 7.52 (56) `i` "no more modest" for αἰδημονέστερος, beside the αἰδώς row's "self-respect". This is the adjective
  in a list, and 006 (3.16) has αἰδημόνως "modestly". Kept.
- 7.29 (16) `i` "Draw a line round the present moment": this is literal for περίγραψον and not the familiar
  wording. Kept.
- 7.31 (22) ἐκεῖνος "has nothing in the text to refer to". It is hedged ("some suppose words have dropped out").
  Kept.
- 7.46 (43) n: μὴ γάρ … ἐατέον as cautious ("perhaps"), "the construction is disputed". Honest. Kept.
- 7.48 (47) διάλυσις "probably divorce": hedged. Kept.
- 7.26 (9) `i` "Once you see that, you will pity him…": the Greek has the same order and words. It is not a
  distinctive echo. Kept.

## Pass 2: units.json and new-renderings.md re-read in full

| # | Chapter (unit) | Field | Sev. | What was wrong | Done |
|---|---|---|---|---|---|
| 16 | 7.24 (4) | n | style | Pass 1's addition repeated "does not construe". At 101 words the note was over the range | Reworded once ("ᾖ with the infinitive … has no clear construction … a second oddity"). The redundant "λίαν, 'very'" was cut, since `i` now has "very much": 99 words |
| 17 | 7.49 (50) | l | minor | τεσσαράκοντα ἔτεσιν: the note glosses the dative of time as 'in forty years', but `l` had "for forty years" (that is ἐπὶ ἔτη, used for the other term) | `l` "in forty years" |
| 18 | 7.50 (52) | n | style | Pass 1's βλάστοντα text pushed the note to 117 words | Shortened to 93 words |

Pass 2: **0 major, 1 minor, 2 style**. Every pass-1 edit was re-read in place, `t` was re-asserted identical (60
units), and the units tile the packet. There is no `\n` in `i`, no ASCII apostrophe in `l`/`i`, and no translator
named. Notes are 25–99 words, except the two bare Καί units (7.50, 7.51), which have short notes as the
conventions allow.

## Totals
- Pass 1: 1 major, 7 minor, 7 style (15).
- Pass 2: 0 major, 1 minor, 2 style (3).
- gloss.json: not yet written, so not checked.

## For the owner / the run
1. Rule-5b corrections in this part, for QUESTIONS.md (this review did not touch it): 7.34 full stop after φεύγουσαι
   → comma; 7.45 Ὁὕτω → ‘Οὕτω; 7.46 εἶς → εἷς. Check them against Leopold's page.
2. For the glosser: ὁὕτω (the key, lowercased) is a misprint and takes the house misprint form. εἶς already has an
   entry, so add the "printed for εἷς" reading if it is not there. These are **not** misprints and are glossed
   as printed: βλάστοντα (present participle as accented; note the aorist βλαστόντα), ἐναποθνῄσκειν, προιούσης
   (= προϊούσης).
3. Open doubts: the text of 7.24 (what Leopold's page has, and whether ἐναποθνῄσκειν ᾖ is a digitisation slip);
   the accent of βλάστοντα (7.50).

## Pass 2 — glossary

Checked against conventions.md "Glossary entries" and runbook §2. All 201 new entries in `gloss.json` were checked
against every occurrence of the form in the units of 019 and 020. All known forms used here were checked against
all their occurrences. Every `__broaden__` starts with the current entry exactly (for λόγον and μὴ, with 019's
broadened entry). Shape, ’-only and the 230-character limit hold for every new entry. Edits by script
(/tmp/mgc019/fix.py), with assertions; `t` untouched. The merge was simulated (019, then 020, onto the published
glossary): no key is redefined, every form has an entry.

| Form | What was wrong | Done |
|---|---|---|
| ἀπόληψιν | "supposition, judgement, opinion" is ὑπόληψις; contradicted the 7.33 note | "taking back; cutting off, separation; of the mind, withdrawal into itself" |
| βλάστοντα | parsed as the aorist βλαστόντα with the accent "drawn back"; the note keeps the print and reads a present | glossed as printed: pres. part. (late βλάστω); "the aor. part. would be βλαστόντα" |
| ὁὕτω | "the article ὁ wrongly run on"; the note (and the source's closing mark) show an opening quotation mark taken for a breathing | said so |
| εὐοδούσης | lemma εὐοδόω; the note and the published εὐοδεῖ/εὐοδεῖν have εὐοδέω, which fits the intransitive sense | εὐοδέω |
| ἀνοδύρτοις | "masc./neut. dat. pl." for a two-ending adjective; passive sense missing | "masc./fem./neut."; "also unlamented"; "= ἀνώδυρτος" |
| συνεχρήσατο | parse repeated the form in brackets | "aor. 3 sg. (deponent; augment after συν-)" |
| παῖδ | elided acc. sg. παῖδα, a genuine homograph, missing | added |
| διαλύσεις | homograph fut. act. 2 sg. of διαλύω missing | added |
| φύντ, ὁποσονδὴ | masc. acc. sg. / neut. nom./acc. sg. missing | added |

Broadened: πρὸς (+ acc. of time, πρὸς ὀλίγιστον, 7.23), ὀλίγιστον (the entry had only 'a very small part'),
αὐτῷ (αὐτῷ … τούτῳ, 'this very', 7.24), ποιοῦντα (neut. pl., τὰ γινόμενα καὶ ποιοῦντα, 7.30, as the note),
ὥστε (poetic 'like', 7.40, as the note), χώρας (acc. pl., ἐρήμους χώρας, 7.48; entry gen. sg. only), ἐναντίων
(neut., τὸ ἐκ τῶν ἐναντίων, 7.48), κακοῦ (masc., ἀνδρὸς … κακοῦ, 7.44; entry neut. only), λόγον (ἔχει λόγον, 7.41)
and μὴ (cautious ὅρα μή, μὴ γάρ, 7.46), both on top of 019's broadens. The glosser's ὡς broaden extended with ὡς
ἀληθῶς (7.46).

Checked and left as they are: the glosser's other 12 broadens (γενναῖον, κοινὸν, μόνα, οἷα, οὗ, ἀνθρώπινον, ἀνὰ,
ἦ, ὑποκείμενον, ὑπολαβὼν, ὕλῃ, οὖρον), all correct. Doubts checked and kept: νευροσπαστίαν, ἀντεμπλοκῶν,
παροράματα, συμβάσει, ἐπίκοτον, προεφορᾶν, ἧι (= ᾗ, both readings), ἐναποθνῄσκειν and προιούσης (glossed as
printed). The misprint εἶς is the published entry ("printed εἶς for εἷς"). 2 sg. middle forms (οἴει, ἔσῃ, πειρῶ,
ἐνθυμοῦ, ὄψει, ὀργισθήσῃ, πράττῃ, τάξῃ): right. ἐπὶ, παρὰ, κατὰ: every use covered. Notes v. glossary: the four
disagreements (ἀπόληψιν, βλάστοντα, ὁὕτω, εὐοδούσης's lemma) were errors in the glossary, not the notes, so no note
was changed.

Pass 2 glossary: 10 new entries corrected (9 rows), 10 broadens added, 1 extended, 0 notes changed.
