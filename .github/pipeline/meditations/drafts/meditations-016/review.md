# meditations-016 — review (6.16–29), passes 1 and 2: units only

This is an adversarial review under runbook §2. Files read: runbook.md, conventions.md (the house table),
README rule 5b, packet.md, units.json, new-renderings.md, and the 010 and 012 reviews as models. Published
001–012 were searched only to check this part's cross-references and earlier renderings, and the archived source
only to test the rule-5b claim. No translation was opened. Memory of known English versions served only as a
red-flag filter on `i`.

All edits were made by script (/tmp/mr016/pass1.py, pass2.py, pass2b.py through edit.py). Each run asserted that
`t` was unchanged against the drafter's file (41 units). The units still tile the packet's 14 blocks exactly. The
file format is kept (indent 1, no trailing newline). gloss.json was not opened or touched; the glossary check is
for a later pass. Unit numbers are 0-based indices into `sentences`.

Severity: **major** = wrong sense, a false claim that misleads, or a distinctive echo of a known translation.
**minor** = an inexact label, cross-reference or agreement, or a house-rule slip. **style** = everything else.

## Pass 1: notes, Greek → l, l ↔ i, remembered English

| # | Chapter (unit) | Field | Sev. | What was wrong | Done |
|---|---|---|---|---|---|
| 1 | 6.16 (5) | n | minor | The rule-5b reason cited "ὅ τε, two units on" as the relative keeping its acute before an enclitic. That ὅ τε is the article ὁ, which takes an accent from τε; it is not the relative. | The reason now reads: "a final acute turns grave before a following word and stays acute only before an enclitic or a stop, and καί is neither." |
| 2 | 6.16 (1) | i | minor | "the leftovers of what we eat": in English, "leftovers" means uneaten food. περιττώματα is the residue, the waste (as the note says). | "the residue of what we eat" |
| 3 | 6.16 (5) | i | style | "to hold still" for ἴσχεσθαι. The note has "be held back … to refrain". | "to hold back" |
| 4 | 6.16 (12) | i | minor | καί 'even' (καὶ τοῖς θεοῖς) was dropped from `i`, though `l` has it. | "and besides to find a good deal of fault even with the gods." |
| 5 | 6.16 (13) | i | style | "But if you respect and honour your own mind, it will make you…": "it" had no antecedent. The Greek subject is the noun pair αἰδὼς καὶ τιμή. | "But respect and honour for your own mind will make you…" |
| 6 | 6.17 (14) | n | style | "as the source usually does" made a claim about the rest of the work. (The source in fact never prints the diaeresis on προι-.) | Cut to "printed without the diaeresis (προϊοῦσα)." |
| 7 | 6.18 (17) | n | minor | ἄν + aorist infinitive was flatly called "a potential optative". It may equally represent an aorist indicative with ἄν. | "keeps the force of a verb with ἄν, most likely a potential optative" |
| 8 | 6.20 (19) | i | minor | "In the wrestling school": γυμνάσιον is the exercise ground (the note says so), not the παλαίστρα. "butts us with his head and deals us a blow" also made two acts of one (ἐρραγεὶς πληγὴν ἐποίησεν). | "At the gymnasium someone claws at us with his nails and butts us with his head, dealing us a blow;" (the καὶ … καί pair is kept; an interim "or" was reverted in pass 2) |
| 9 | 6.22 (25) | i | style | "nothing else … for everything else": "else" twice. | "for all the rest is either lifeless…" |
| 10 | 6.23 (27) | n | minor | The note glossed πόσῳ χρόνῳ as "in how much time" against `l` "for how much time" and `i` "how long". | "'(for) how much time you will do (these things)'; the dative of time here gives how long, as the three hours show." |
| 11 | 6.23 (27) | i | minor | γάρ was dropped (only a colon carried it). | "; for even three hours lived like that are enough." |
| 12 | 6.24 (28) | i | minor | "scattered in the same way among the atoms": "among the atoms" is the shape of a well-known older version, and the Greek is εἰς, 'into'. | "or both were scattered alike into atoms." |
| 13 | 6.26 (31) | n | minor | Antoninus. "which of the two is meant hardly matters" floated a speculative choice between Marcus and Pius that the Greek does not raise. | It now keeps only the secure facts: "Antoninus was Marcus's own name as emperor (Marcus Aurelius Antoninus), as it had been his adoptive father's; here it serves as any name to be spelt." |
| 14 | 6.28 (39) | i | style | "the mind's roving to and fro" adds aimlessness. διέξοδος is a going-through (the note: "going over things"). | "the mind's ranging over things" |
| 15 | 6.29 (40) | i | major | This chapter is much anthologised. The drafted "…your body holds out, it is a disgrace for your soul to give out first" has the familiar shape and paired "give out / holds out" of remembered versions. | Rebuilt from the grammar, with αἰσχρόν first, as in the Greek: "It is disgraceful that, in a life in which your body does not flag, your soul should flag first." (The house αἰσχρόν `i` is "disgraceful"; ἀπαυδάω is 'flag, be worn out'.) |
| 16 | new-renderings.md | ἀρετή | minor | The row's boundary ("mind's or daimon's excellence") missed 004 (2.13) δι’ ἀρετήν, where the absolute ἀρετή of the gods is "excellence". | The row now reads "absolute, no virtue named and no bearer", and the house "excellence" stays for a named bearer: the mind or daimon (006, 3.7) or the gods (004, 2.13). 006 (3.11) τίνος ἀρετῆς "what virtue" fits the house "virtue" for named virtues. |

Pass 1: **1 major, 10 minor, 5 style** (16 changes: 15 in units.json, 1 in new-renderings.md).

### Special points: checked
- **Rule-5b, 6.16 ὅ → ὃ twice (units 5, 6).** This is a clear misprint, and the correction is accepted. In the
  whole archived text, the acute ὅ before a following word stands only before an enclitic (ὅ ἐστιν, ὅ με), in
  the edition's spelling ὅ τι, or as the article before τε. The two places in 6.16 (ἐφ’ ὅ καὶ, πρὸς ὅ
  κατεσκεύασται) are the only exceptions. The same phrase πρὸς ὃ κατεσκεύασται is printed with the grave twice
  elsewhere. There is only one reading (the relative, neuter), so this is not a doubtful case. Both notes open in
  the house form ("The print has ὅ, a misprint for ὃ, corrected here…"), and `t` is untouched. The reason given
  in unit 5 is fixed (#1).
- **⟨καὶ⟩ (unit 7).** It is explained where it stands (Leopold's supplement, absent from the manuscripts, and why
  the sense wants it). `l` keeps "⟨and⟩"; `i` reads it. Accepted.
- **ἀρετή "virtue" row (6.17).** Accepted, with its boundary refined (#16). The 6.17 note ("virtue, excellence of
  character, without a particular virtue named") agrees.
- **Famous passages.** These were tested against remembered English: 6.19 (hard for you / possible for man),
  6.21 (refute me … truth harms no one), 6.24 (Alexander and his muleteer), 6.28 (death a rest), and 6.29
  (rebuilt, #15). 6.21's `i` ("put me to the test … shift my ground … no one has ever been harmed by that …
  stays on in his own delusion") and 6.19's `i` follow the Greek's own order and words and share no distinctive
  phrasing with the known versions, so they were kept. 6.24 was changed only in its last phrase (#12).

### Cross-references checked (all in published parts)
3.1 διαπνεῖσθαι "breathing" (005) ✓; 2.2 and 3.16 νευροσπαστέω (003, 006) ✓; δοξάριον 4.3 and 5.1 "scrap of
renown/glory" (007, 011) ✓; περισπάω 4.3 (007) ✓; εὐάρμοστος 1.9 (001) ✓; ὁδῷ 1.9 and 3.11 (001, 006) ✓;
σπερματικὸς λόγος 4.14 (008) ✓; "providence or atoms" and Epicurus, 4.3 (007) ✓; ἀκαριαῖος 3.10 and 4.48 (006,
010) ✓; συμπληροῦται 5.8 (012) ✓; εὐοδία 5.8 (012) ✓; ἀπέχθομαι 2.1, i "turn hostile" (003) ✓; ἀγανακτέω 2.1
(003) ✓; εὐφημέω 4.3 l "speak-well" (007) ✓; 6.21 πράσσω (this part) ✓. No reference points to unpublished
013–015.

### Findings considered and refused
- 6.16 (9) περιποιήσεις: the note says "a plain future"; some would take it as a jussive future. `l` and `i`
  read naturally as a consequence ("if this is in order, you will not set out to secure the rest"). Kept.
- 6.16 (10, 11): the note calls οὐ + future an impatient command, while `i` 11 "If not" treats it as a question
  whose answer is conditional. The two are compatible (Smyth's use of οὐ + future in questions), and the note to
  11 says what οὖν refers to. Kept.
- 6.17 (14) n "and the heavens round in a circle": the elements' circular motion is that of the heavenly fire in
  the physics Marcus assumes. It is ordinary doctrine, and the note does not attribute it to a school. Kept.
- 6.20 (19) n: ἐρραγείς is "unusual … its verb uncertain … perhaps compounded with ἐν-". This is right to hedge:
  an augment cannot stand on a participle, so ἐρρ- is most likely ἐν- assimilated before ρ. Kept as drafted.
- 6.21 (23) i "put me to the test" for ἐλέγξαι ('refute'): it is weaker than "refute", but "refute me" is a
  known version's wording. `l` keeps "refute", and the note gives both senses. Kept.
- 6.21 (24) n "the deceit a man practises on himself": τῆς ἑαυτοῦ ἀπάτης can mean the deceit he is under. The
  two come to the same thing (self-deception), and `i` "delusion" covers both. Kept.
- 6.26 (31) i "shout … at the top of your voice": this commits to the voice, which the note calls "most likely".
  The picture the passage needs is clear, so it was kept.
- 6.29 (40) n "μή … because the relative clause states a condition": defensible (a conditional relative), and
  later Greek favours μή there. Kept.
- 6.16 (0) note at 99 words and (5) at 99: both are within the band and carry real matter. Kept.

## Pass 2: units.json re-read in full

| # | Chapter (unit) | Field | Sev. | What was wrong | Done |
|---|---|---|---|---|---|
| 17 | 6.20 (19) | i | minor | The pass-1 interim "or butts us" broke the καὶ … καί pair (both acts are done) | "claws at us with his nails and butts us with his head, dealing us a blow;" |
| 18 | 6.18 (17) | n | style | Pass 1 wrote "that one would be pained", against `l` "(as you would be)" | Back to "'that you would be pained'" |
| 19 | 6.29 (40) | n | style | The note's glosses lacked the new `i` word | "'give up, fail, flag, be worn out'" |
| 20 | 6.20 (22) | n | style | "in the wrestling school" in the note, after #8 changed `i` | "at the exercise ground" |
| 21 | 6.27 (38) | n | minor | The note said the objection was "in another voice", while `i` gives it to "you say". These pull against each other | "an objection, put in the mouth of the 'you' addressed" |
| — | 6.23 (27) | n | style | Two colons in a row after #10 | The second is now a semicolon |

Pass 2 (units): **0 major, 2 minor, 4 style** (6 changes). Every pass-1 edit was re-read in place. `t` was
re-asserted identical (41 units), and the units tile the packet. Every note is 32–99 words. There is no `\n` in
`i`, and no translator is named.

## Totals
- Pass 1: 1 major, 10 minor, 5 style (16).
- Pass 2, units: 0 major, 2 minor, 4 style (6).
- gloss.json: not checked here, left for the glossary pass.

## For the owner / the run
1. The 6.16 ὅ → ὃ (twice) is a rule-5b correction. README rule 5b wants it recorded in QUESTIONS.md with the
   place, so the run should add that line (this review did not touch QUESTIONS.md). Because the archived text has
   πρὸς ὃ κατεσκεύασται with the grave elsewhere, the slip is likely the digitisation's, not Leopold's.
2. The glosser should be told that ὅ in this part is the relative ὃ, so the entry for ὅ should cover it in the
   house misprint form (as 012's G1 did for ἤ).

## Pass 2 — glossary

Every entry of gloss.json (new forms and __broaden__) read against every occurrence of its form in this part (lemma, meaning, parse; general to the form; typographic ’; new entries under 230 characters; homographs joined by “ · ”). gloss.json edited by script; units.json not changed (no gloss check exposed an outright error in it).

ὅ for ὃ (units 5, 6) in house form, with ὅ τε (unit 7, article before enclitic) kept as a separate reading. All four parses flagged “doubtful” settled from the grammar.

| Form | Where | Sev. | What was wrong | Done |
|---|---|---|---|---|
| κατεντεινόμενος | new | minor | doubt settled: κατ-εν-τεινόμενος analyses cleanly as κατά + ἐντείνω, pres. mid./pass. part.; “lemma doubtful” dropped | κατεντείνω (κατά + ἐντείνω) — strain hard; mid. strain oneself, of the voice, raise it; pres. mid./pass. part. masc. nom. sg. |
| παρενθυμώμεθα | new | minor | doubt settled: -ώμεθα can only be subj. (ind. -ούμεθα); hortatory; lemma παρενθυμέομαι, as the unit note says | παρενθυμέομαι — disregard, let pass, overlook; pres. mid. subj. 1 pl. (hortatory, ’let us overlook’) |
| ἀντοργιῇ | new | minor | doubt settled: Attic future of -ίζομαι in -ιοῦμαι, 2 sg. -ιῇ; parallel with προοίσῃ (fut.) in the same run of questions | ἀντοργίζομαι — be angry in return; fut. mid. 2 sg. (Attic contracted future in -ιοῦμαι) |
| ἐξαριθμήσῃ | new | minor | doubt settled: subject is “you” (προιών nom. sg. masc., parallel προοίσῃ fut. mid. 2 sg.), so fut. mid. 2 sg.; the other possible parses of the form listed as such | ἐξαριθμέω — count out, go through one by one; fut. mid. 2 sg. (the form can also be aor. mid. subj. 2 sg. or aor. act. subj. 3 sg.) |
| ἐρραγεὶς | new | minor | doubt settled as far as grammar goes: a participle takes no augment, so ἐρρ- must be ἐν- assimilated before ρ (ἐν + ῥαγείς), as the unit note suggests; sense kept uncertain | ἐρρήγνυμι (ἐν + ῥήγνυμι) — break against; pass. burst upon, dash at; aor. 2 pass. part. masc. nom. sg. (ἐν- assimilated before ρ; sense uncertain) |
| δυσεπινοήτῳ | new | style | “agreeing with ὁδῷ” pins it to the passage; two-termination adj.: all genders | δυσεπινόητος, -ον — hard to conceive, hard to think out; masc./fem./neut. dat. sg. |
| ὅ | __broaden__ | minor | misprint reading put in house form (lemma, then “printed ὅ for ὃ”); the article reading given its lemma ὁ, ἡ, τό as in the ἥ entry | ὅς — who, which; neut. acc. sg. (here with τι, ὅ τι ’whatever’) · ὅς — printed ὅ for ὃ: which; neut. nom./acc. sg. (ἐφ’ ὅ, πρὸς ὅ) · ὁ, ἡ, τό — the; masc. nom. sg., acute before the enclitic τε (ὅ τε) |
| ἐφ | __broaden__ | major | CHAIN: did not start with the entry as 015 leaves it (015 adds ἐφ’ οὗ); rebuilt as 015’s broadened entry + ἐφ’ ἅπασι | ἐπί (elided ἐφ’ before rough breathing) — on, upon · ἐπί + acc. — toward, directed at (ἐφ’ ὃν ’at which’) · ἐπί — also ἐπί + dat., depending on (ὅσον ἐφ’ ἑαυτῇ ’as far as lies with itself’) · ἐπί + gen. — in the case of (ἐφ’ ἑκάστου) · ἐπί — also + dat., at, because of · ἐπί + acc. — to, in (ἐφ’ ἑαυτό, ’back into itself’) · ἐπί + dat. — on the footing of (ἐφ’ ὑποθέσει, ’on the supposition’) · ἐπί + gen. — upon (ἐφ’ οὗ στῆναι, ’to stand on which’) · ἐπί + dat. — over, in all (ἐφ’ ἅπασι, ’over all things’) |
| πῶς | __broaden__ | major | CHAIN: did not start with the entry as 015 leaves it (015 adds indirect “how”); the indirect use is now covered by 015, so only the exclamatory reading (πῶς ὠμόν ἐστι) is added | πῶς — how? · πῶς — also indirect ’how’ (οἶδε πῶς διακείμενος, ’knows how he stands’) · πῶς — also exclamatory, ’how …!’ (πῶς ὠμόν ἐστι, ’how cruel it is’) |
| ὧδε | __broaden__ | major | CHAIN: did not start with the entry as 014/015 leave it; its only new reading, “here” (ὧδε … τὸ τίμιον), is already 014’s “also here, in this place”, so the broadening is dropped rather than duplicated | (dropped: covered by 014’s broadened ’here, in this place’) |
| ἂν | __broaden__ | major | COVERAGE: unit 9 ἂν εὖ ἔχῃ is ἂν = ἐάν, “if” (so the unit note); the entry (“would”, with subj. “-ever”) did not cover it; broadened | ἄν — untranslatable particle of possibility/unreality (with subjunctive, or with past tenses: ’would’) · ἄν — also with the optative, potential ’would’ (ἂν ἀποκρίναιο ’you would answer’) · ἄν — also ὡς ἄν + participle, ’as if’ · ἄν — also ὡς ἂν εἰ, ’just as if’ · ἄν — also = ἐάν, ’if’, with the subjunctive (ἂν εὖ ἔχῃ, ’if it is well’) |

Chain check: the four gloss.json files were run, in order 013 → 016, through a copy of the build (build_meditations.py, unchanged, on a copy of the repository files under /tmp/mgc2/repo) and through a stricter replica of its glossary checks (every __broaden__ entry must START with the entry as the earlier parts leave it; no form added twice; every token covered). All four BUILT and validate_meditations.py printed PASS for each; nothing written outside drafts/.
