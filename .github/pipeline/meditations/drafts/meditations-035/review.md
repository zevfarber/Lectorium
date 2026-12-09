# meditations-035 — review (11.19–39), passes 1 and 2: units only

Adversarial review under runbook §2. Files read: runbook.md, conventions.md (the house table), README rule 5b,
packet.md, units.json, new-renderings.md, and 031's and 032's reviews as the model. Published 001–032 were searched
only to check cross-references and earlier renderings. No translation was opened. Memory of known English versions
was used only as a red-flag filter on `i`.

All edits were made by script (/tmp/mr033/scripts/pass1.py, pass2.py, rend.py). The drafter's files are backed up in
/tmp/mr033/035/. Each run asserted that `t` was unchanged (38 units), that title/titleEn/part were unchanged, and that
`l`/`i` hold no ASCII apostrophe. The file format is kept. Unit numbers are 0-based.

Severity as in 031: **major** = wrong sense, a false claim, or a distinctive echo of a known translation; **minor** =
an inexact label, cross-reference or agreement, or a house-rule slip; **style** = everything else.

## Pass 1: notes, Greek → l, l ↔ i, remembered English

| # | Chapter (unit) | Field | Sev. | What was wrong | Done |
|---|---|---|---|---|---|
| 1 | — | about | style | "Socrates on bogeys, kindness and his wife" read as if Socrates spoke on his wife | "Socrates on bogeys, on a kindness he could not repay, and in his sheepskin" |
| 2 | 11.30 (27) | i | style | "reason is no part of yours" is not natural English for οὐ μέτεστί σοι λόγου | "you have no share in reason" |
| 3 | 11.33 (30) | i | minor | "To look for a fig in winter is a madman’s act" is nearly word for word a well-known older version | rebuilt from μαινομένου, the genitive of characteristic (pass 2 settled the wording) |
| 4 | 11.36 (33) | i | minor | "No bandit can rob you of your will" is close to the familiar versions of the saying | "There is no such thing as a robber of the will: the saying is Epictetus’." (λῃστὴς … οὐ γίνεται) |
| 5 | 11.38 (36) | i | style | "is not about any chance matter, but about whether to be mad or not" leaned on a familiar shape | "So the contest, he said, is over no trifle: it is over being mad or not." |
| 6 | new-renderings, χώρα | — | minor | 025 (8.50) has χώρᾳ `l` "place", `i` "room" for a thing's own place, published before this row; not said | Row now notes it |
| 7 | new-renderings, θεοσέβεια | — | style | the adjective θεοσεβής, `l` "god-revering" in 001 (1.3) and 017 (6.30), not mentioned | Added to the row |

Pass 1: **0 major, 3 minor, 4 style** (7 findings: 5 field edits, 2 rows).

### Special points: checked

- **Misprints (rule 5b).** `t` untouched.
  - 11.21 (14) εἶς for εἷς 'one': note opens "The print has εἶς, a misprint for εἷς, … corrected here." and closes
    "The Greek above is left as printed." ✓ The second εἷς is printed right ✓. Ὧι is ᾧ with capital and iota adscript,
    explained ✓.
  - Scan of all forms: no others. ἐγέλασσε, ἔπεσσιν are epic forms in quotation, explained ✓; ἀναγινώσκειν, γίνεται
    later spellings, flagged ✓.
- **Editorial signs.** ⟨κινήσεσιν⟩ (11.19, 3): Leopold's supplement; the manuscripts end with the adjectives ✓. The
  quotation marks in 11.21 (14), 11.25 (21) explained ✓. The dashes in 11.34 (31) and 11.39 (37) explained as change
  of speaker ✓.
- **Source claims.**
  - 11.22 (18) town and country mouse, Babrius and Horace ✓; τούτου "which mouse … not certain" ✓.
  - 11.23 (19) Lamias: the bugbears of Plato's Crito and Phaedo "under another name" (μορμολύκεια, Phaedo 77e;
    μορμολύττεσθαι, Crito 46c) ✓; "where Marcus found this saying is not known" ✓.
  - 11.24 (20) Spartans: "not known" ✓.
  - 11.25 (21) the story told of Archelaus by Aristotle (Rhetoric 2.23) among others; Marcus names Perdiccas ✓
    (Archelaus' father was Perdiccas II; the note's "a name borne by several kings of Macedon" is safe).
  - 11.26 (22) Seneca reports the rule as Epicurus's (Letters 11): "keep some good man always before one's eyes" ✓.
  - 11.28 (25) Xanthippe story "not known to us from elsewhere" ✓.
  - 11.30 (27) a trimeter, source unknown, "a lost tragedy, perhaps" ✓; Leopold does not set it as verse, and the
    packet has no [verse] block here, so the unit is prose ✓.
  - 11.31 (28) Odyssey 9 (9.413), after the 'Nobody' trick ✓.
  - 11.32 (29) Hesiod, Works and Days (186), of children who blame their aged parents; ἀρετήν not in Hesiod's line;
    "quoted and, it seems, adapted" ✓.
  - 11.33–35 (30–32) Epictetus, Discourses book 3 (3.24.86–91): the fig, the kiss, the grapes ✓.
  - 11.36 (33) λῃστὴς προαιρέσεως: Epictetus's (Discourses 3.22.105); the note credits it only as Marcus does ✓.
  - 11.37 (34) Epictetus's three fields (desire, impulse, assent; Discourses 3.2.1) ✓. ἔφη "most likely Epictetus" ✓.
  - 11.39 (37) "may come from Epictetus too" ✓.
  - 11.34 (31) "whose notes Marcus was given (1.7)" ✓ (001: τοῖς Ἐπικτητείοις ὑπομνήμασιν from Rusticus).
- **Drafter's doubts.** 11.22 τούτου hedged ✓. 11.21 the quoted saying, author unnamed ✓.
- **Famous passages re-tested** (11.29, 11.34, 11.38, 11.39 flagged by the run; 11.33, 11.36 found here).
  - Changed: 11.33 (30), 11.36 (33), 11.38 (36).
  - Kept: 11.29 (26) "you will not lead others until you have been led yourself; and much more so in living" (ἄρξεις
    / ἀρχθῇς, not the familiar "learn before you teach"); 11.34 (31) "ought to say to himself: ‘Tomorrow, it may be,
    you will die.’ ‘Words of ill omen!’" (ἔνδον ἐπιφθέγγεσθαι, ἴσως); 11.35 (32) "Green grape, ripe bunch, raisin";
    11.39 (37): the drafter's hardest. Checked clause by clause: λογικῶν ψυχὰς … ἀλόγων "the souls of creatures
    endowed with reason, or of creatures without it" (the house τὸ λογικὸν ζῷον), τίνων λογικῶν "Which kind", ὑγιῶν ἢ
    φαύλων "sound or base" (house οἱ φαῦλοι), τί οὖν οὐ ζητεῖτε "Then why are you not looking for them?", ὅτι ἔχομεν
    "Because we have them" (no other English is possible), τί οὖν μάχεσθε καὶ διαφέρεσθε "Then why all your fighting
    and quarrelling?" (our own turn). No sentence matches a known version beyond the unavoidable. Kept.
- **New renderings vs the table.**
  - σκοπός "target": 003 (2.7) and 019 (7.4) "target" ✓, 004 (2.16) `i` "mark" noted ✓; 033 (11.6) agrees ✓.
  - θεοσέβεια / θεοσεβῶς: 020 (7.54) checked ✓; adjective added (#7).
  - ὁσιότης: 012 (5.9) "holiness" ✓.
  - χώρα: limited to the mind's or an element's post; 029 (10.1), 030 (10.9) have "place" in a plain sense, no clash;
    025 (8.50) added (#6).
  - τόπος (Epictetus's fields): no earlier technical use ✓.
- **House rows checked.** τὸ ἡγεμονικόν ✓; φάντασμα "imagining" / "fancy" ✓; κοινωνία ✓; ὁ ἐν σοὶ (θειότερον μέρος)
  — not the house "god within you", a comparative adjective, rendered plainly ✓; πνευμάτιον "little-breath" / "wisp
  of breath" ✓; σύγκριμα "compound" ✓; τὰ ὅλα ✓; τὰ στοιχεῖα ✓; διάλυσις ✓; τὸ νοερόν "the thinking (part)" ✓;
  ἀγανακτέω ✓; κατὰ φύσιν ✓; ὀργή, λύπη ✓; τὰ συμβαίνοντα ✓; δυσχεραίνω ✓; δικαιοσύνη ✓; ὑπόληψις ✓; κοινωνικός,
  πολιτικός ✓; ὁρμή ✓; δόγματα ✓; θεωρία (here 'spectacles', explained against the house 'contemplation') ✓;
  ἀρετή ✓; προαίρεσις "choice" / "will" ✓; συγκατατίθεμαι ✓; ὑπεξαίρεσις ✓; κατ’ ἀξίαν ✓; ὄρεξις / ἔκκλισις ✓;
  τὰ ἐφ’ ἡμῖν ✓; λογικός ✓; φαῦλος ✓.

### Cross-references checked
- 11.19 (3) "as 11.14" ✓ (034, unit 6: ὑποκατακλίνονται).
- 11.20 (7, 11) χώρα / κατατάσσω, within the chapter ✓; κατατάσσω also 023 (8.25) "be posted" ✓.
- 11.34 (31) 1.7 ✓.
- 11.35 (32) "close to the passage behind 11.33–34" ✓.

### Findings considered and refused
- 11.20 (6) `i` "once they are posted somewhere, even by force": "even" interprets σὺν βίᾳ (posted against their
  nature) and the next units' βίαιον depends on it. Kept.
- 11.20 (12) `i` "it was made" for the perfect κατεσκεύασται: natural English; `l` keeps the perfect. Kept.
- 11.25 (21) `i` "so as not to receive kindness he could not repay": the switch from 'I' to 'he' follows Marcus's own
  τουτέστι gloss. Kept.
- 11.37 (34) `i` "keep watchful" for τὸ προσεκτικὸν φυλάσσειν: fair. Kept.

## Pass 2: units.json and new-renderings.md re-read in full

Every edit was re-read in place. In 11.33 (30) the pass-1 wording ("Only a madman seeks a fig in winter; and so does
the man who seeks his little child …") made the second clause say he too seeks a fig; it is now "Seeking a fig in
winter is the mark of a man out of his mind; and such is the man who seeks his little child when it is no longer
given him." (style). `t`, title, titleEn and part re-asserted identical to the backup. Pass 2: **0 major, 0 minor,
1 style**.

## Totals
- Pass 1: 0 major, 3 minor, 4 style (7).
- Pass 2: 1 style.

## For the owner / the run
1. Rule-5b correction for QUESTIONS.md: 11.21 εἶς for εἷς (t kept as the source).
2. For the glosser: εἶς here is a misprint form (gloss εἷς, 'one'; εἶς is also epic/Ionic 'you are', so join the
   readings with " · " if both are given); ὧι (capital Ὧι, iota adscript); ἐγέλασσε, ἔπεσσιν epic; λαμίας (Λάμια, a
   bogey, pl.); εὐκοινωνησίας, δικαιοπραγημάτων rare.
3. Open doubts: 11.22 which mouse; 11.25 Perdiccas for Archelaus; 11.30, 11.21 sources of the quotations; 11.37–39
   whether all three are Epictetus.

## Pass 2 — glossary

Checked against conventions.md "Glossary entries", runbook §2 and the errors found in 029–032. All 133 new entries in `gloss.json` were checked
against every occurrence of the form in the units of 033–038, and all known forms used here against all their
occurrences, in full sentences. Every `__broaden__` starts with the then-current entry exactly (chained in part order
033→035). Shape, ’-only and the 230-character limit hold for every new entry. Edits by script (/tmp/mgc033/fix.py),
with assertions; `t` untouched. The merge was simulated (033, 034, then 035, onto the published glossary, tokenised as
med_lib does): no key is redefined, every broaden keeps the old entry whole at its start, and every form is covered
at its own part's build.

| Form | What was wrong | Done |
|---|---|---|
| ἀποθανῇ | parsed aor. subj. 3 sg. with a claimed misprint for ἀποθάνῃ; the form is right as printed: fut. mid. 2 sg. of ἀποθνῄσκω (ἀποθανοῦμαι), 'tomorrow you will die', as the unit's l (11.34) | 'ἀποθνῄσκω — die; fut. mid. 2 sg. (ἀποθανοῦμαι …)' |
| ἐνδόσιμον | 'giving way' wrong (LSJ: giving the key-note); '(or masc. acc. sg.)' for a two-ending adjective | 'giving the key-note; τὸ ἐνδόσιμον, the key-note, the signal to begin'; 'masc./fem.' |
| παθῶν (glosser's broaden), unit 21 note | 11.25 μὴ εὖ παθῶν οὐ δυνηθῶ: the sense allows only the participle παθών (subject 'I'); a misplaced accent, a clear misprint under rule 5b, which the note did not flag | note now opens "The print has παθῶν, a misprint for παθών, corrected here." and closes "The Greek above is left as printed." (by script, `t` untouched); broaden reading now 'misprint for παθών: πάσχω — …; aor. act. part. masc. nom. sg.' |

Broadened (7): the glosser's μή, φίλον, ἔτυχεν, λογικῶν, παθῶν (reworded as above), checked and kept; added αὐτός
(ὁ αὐτός 'the same', accented before ἐστιν, 11.21: the entry gave only 'he himself') and ἀποδώσει ('render, make'
with a predicate, 11.21: the entry gave only 'give back, repay').

Doubts checked and kept: εἶς (published 'printed εἶς for εἷς', as the unit 14 note); κῆρ, ἐγέλασσε, ἔπεσσιν (epic,
said); Λαμίας; ὧι. Notes v. glossary: one disagreement (παθῶν, above); 1 note changed.

Pass 2 glossary: 2 new entries corrected (2 rows) and 1 broaden reworded, 2 broadens added, 1 note changed. For the
run: add 11.25 παθῶν → παθών to the rule-5b list in QUESTIONS.md with this part's other corrections.
