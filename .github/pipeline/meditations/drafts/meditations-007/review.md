# meditations-007 — review (Meditations 4.1–10)

The reviewer ran two passes, as runbook §2 asks. Read for this review: conventions.md (the house table with the Books 1–2 additions), QUESTIONS.md, packet.md, units.json, new-renderings.md, and the published meditations-003 and -004, read for consistency (δυσχεραίνω, τὰ λογικὰ ζῷα, τὸ συμφέρον, ὑπόληψις "a matter of judgment", the ⟨ ⟩ note formula). Pass 2 also read gloss.json, after its mtime had stayed unchanged for more than a minute (11:08:24). No translation was opened. Memory of well-known versions was used only as a red-flag filter: wherever `i` sounded like one, it was rebuilt from the Greek. Every edit to units.json was made by script (/tmp/rev-med007/pass1.py, pass2.py), and a check confirmed that every `t` is unchanged.

Severity: **major** = wrong parse or wrong sense; **minor** = an inaccurate label or claim, a misleading English word or phrase, an echo of a known translation, a broken house rule; **style** = consistency or wording only.

## Pass 1 — units.json and new-renderings.md (0 major · 17 minor · 6 style)

| # | chapter · unit · field | sev. | what was wrong | what was done |
|---|---|---|---|---|
| 1 | 4.1 · u0 · i | minor | "takes such a stand towards" makes the perfect ἕστηκε ('stands', a state) sound like an act. "what is on offer" is too colloquial for διδόμενον | "stands towards events in such a way that it always turns with ease to whatever is possible and given" |
| 2 | 4.1 · u2 · n | style | ἐσβέσθη was labelled "aorist indicative"; `l` has a passive | "aorist passive indicative" |
| 3 | 4.3 · u6 · n | minor | "ἑαυτόν, strictly 'himself', stands here for 'yourself'": with the infinitive ἀναχωρεῖν the generic 'oneself' is just as possible, so the claim went too far | The note now says 'himself, oneself': with the infinitive it can be heard as 'oneself', but you are meant, and later Greek uses it freely for 'yourself' |
| 4 | 4.3 · u7 · i | minor | "there is nowhere a man can withdraw to that is quieter … than his own soul" followed the shape of a well-known modern rendering. It also turned the Greek's adverbs of manner (ἡσυχιώτερον, ἀπραγμονέστερον) into a quality of a *place* | Rebuilt: "For there is no retreat a man can make in greater quiet, or freer of business, than the retreat into his own soul, …" (smoothed again in pass 2, #2) |
| 5 | 4.3 · u8 · i | minor | "And by ease I mean nothing but good order" has the shape of a well-known modern line ("by X I mean … order") | "And that ease, as I use the word, is simply good order." |
| 6 | 4.3 · u12 · n | minor | (taken back in pass 2) A passive reading of διαδορατισθέντες was added | Pass 2 #1 reverted it |
| 7 | 4.3 · u13 · i | minor | καί ('also', 'as well': a second objection) was dropped, and "then" was added, which the Greek does not have | "Or will you chafe at what is dealt out from the universe as well?" |
| 8 | 4.3 · u14 · l, n | minor | The second τό in τὸ διεζευγμένον τό· was explained as "the article as pronoun, 'this one'". It is the article set before a quoted phrase, as with τὸ βέβλαμμαι in 4.7 (Smyth: the article can stand before any quoted word or phrase) | `l`: "the disjunction, the ‘either providence or atoms’". `n`: rewritten, with a cross-reference to 4.7 |
| 9 | 4.3 · u14 · i + 4.4 · u31 · i | style | The same phrase ὁ κόσμος ὡσανεὶ πόλις was "like a city" in 4.3 and "a kind of city" in 4.4. The 4.4 note links the two passages, so the English should match. "a kind of city" may also echo a modern version | Both now read "the world is, as it were, a city" |
| 10 | 4.3 · u16 · l, n | minor | For ἀπολάβῃ ἑαυτήν, "taken itself apart" means *dismantled* in English, which is wrong for either reading | `l`: "drawn itself apart". `n`: "'draws itself apart' (from the body and its movements) or 'recovers itself': which is uncertain" |
| 11 | 4.3 · u18 · i | style | In "the space that hems it in", "it" could refer back to the endless time or the resounding. The note says the subject of περιγράφεται is the renown | "the narrowness of the space your renown is confined to" |
| 12 | 4.3 · u22 · i | minor | "but be free, and look at things as a man, as a human being, as a citizen, as a creature…" was almost word for word the familiar rendering | "but keep yourself free, and see things as a man sees them, as a human being, as a citizen, as a creature that must die." |
| 13 | 4.3 · u22 · n | minor | Calling ἔσο "the later imperative of εἰμί" was misleading: the form is Homeric (ἔσσο) and comes back in later Greek | Now "an imperative of εἰμί with a middle ending, found in Homer (ἔσσο) and again in later Greek, where Attic prose has ἴσθι" |
| 14 | 4.3 · u24 · i | minor | "things do not lay hold of the soul but stand outside it unmoving, and the troubles arise from …" was close in wording and rhythm to a well-known modern version | "the first, that things do not touch the soul; they stand outside it, at rest, and all that troubles you comes from nothing but the judgment within;" |
| 15 | 4.4 · u31 · n | minor | "here is the proof" claimed that 4.4 *is* the proof 4.3 refers to, which the part cannot show | "here Marcus sets out one such proof" |
| 16 | 4.5 · u36 · n | minor | The convention asks the ⟨ ⟩ note to say what the manuscripts have. The note gave only a grammatical reason | Now "because the manuscripts give the second phrase no noun", the same formula as 004 (2.12, ⟨παρέχουσι⟩) |
| 17 | 4.8 · u41 · n | minor | αὐτὸν ἑαυτοῦ was glossed as a single unit, "'than himself', a genitive of comparison". Only ἑαυτοῦ is the genitive of comparison: αὐτός is set beside the reflexive for emphasis | The note now separates the two |
| 18 | 4.10 · u43 · n | minor | "The quotation marks are Leopold's" was asserted, but the source is a Perseus TEI transcription, and the marks may come from its markup | "The quotation marks stand in our text of the edition: the words are set off as a saying, and whose saying is not stated." (owner question 1) |
| 19 | 4.10 · u43 · i | minor | "if you keep careful watch, you will find it is so" echoed the older English versions' "you will find it (to be) so" | "watch carefully, and you will find it true." |
| 20 | 4.10 · u44 · i | style | The note links ἀπονέμω here to 4.3, but `i` had "handing out" here and "dealt out" in 4.3 | "dealing out" |
| 21 | new-renderings · διάνοια | style | νοῦς is "mind" in both layers in 003 (2.1), so only `l` "the understanding" keeps διάνοια apart | Row now says so |
| 22 | new-renderings · μεταβολή | minor | The ἀλλοίωσις row is kept apart from μεταβολή "change", but μεταβολή had no row of its own (it is in 4.3, μεταβολαῖς / μεταβαλεῖ) | Row added: μεταβολή / μεταβάλλω (intr.) "change" in both layers |
| 23 | new-renderings · δυσχεραίνω | style | The row said "as in 004" but did not mention that 003 (2.2) has "be displeased" / "resent" | 003's divergence noted (owner question 3) |

## Pass 2 — units.json again, and every parse in gloss.json (2 major · 7 minor · 2 style)

All 187 novel forms are glossed, and the text has no form that lacks an entry in either file. No new key is already in the glossary. Every entry is under 230 characters and uses typographic ’ only. Each of the 33 `__broaden__` entries begins with the existing entry, whole; pass 2 adds 3 more, giving 36. Each of the 255 known forms was read against its use here.

| # | where · field | sev. | what was wrong | what was done |
|---|---|---|---|---|
| 1 | 4.3 · u12 · n | minor | Pass 1 #6 added that read as a true passive διαδορατισθέντες "would mean 'speared through'". On reflection no active διαδορατίζω 'spear through' is known to me, and the deponent 'fight it out with spears' is the reading the lexicon supports. The addition was speculation | Reverted to the drafter's note, which already says "most likely" |
| 2 | 4.3 · u7 · i | style | The pass 1 rebuild mixed an adverbial phrase ("in greater quiet") with an adjectival one ("freer of business") | "no retreat a man can make that is quieter, or freer of business, than the retreat into his own soul" |
| 3 | gloss · συμβαῖνον | **major** | Parsed as "aor. act. part.". It is the **present** participle (the aorist is συμβάν) | → "pres. act. part." |
| 4 | gloss · ἀνανέου | **major** | Parsed as "pres. mid. imperative". The accent and the object σεαυτόν make it the **active** imperative (ἀνανέε → ἀνανέου; the middle would be ἀνανεοῦ) | → "pres. act. imperative 2 sg." |
| 5 | gloss · ἀπολάβῃ | minor | Gave only 'take back, recover', and so did not cover the other reading the note gives (with ἑαυτήν: 'draw itself apart') | Added "take apart, separate (ἑαυτόν, draw oneself apart)" |
| 6 | gloss · αὑτοῖς | minor | "masc. dat. pl.": the form is masc./neut. | → "masc./neut. dat. pl." |
| 7 | gloss · ἐπανέρχῃ | minor | "pres. 2 sg." did not name voice or mood. The form is also subjunctive | → "pres. mid. ind. or subj. 2 sg." |
| 8 | gloss · ἔσο | minor | Did not say the form is unusual | Added "(middle ending, as Homer’s ἔσσο; Attic ἴσθι)" |
| 9 | known · τό (broaden) | minor | The entry covered only "acute kept before the enclitic τε". Here τό stands before a quoted phrase, ahead of a stop | Broadened: "also neut. sg. set before a quoted word or phrase, ’the (saying)’; acute before a stop" |
| 10 | known · ἑαυτοῦ (broaden) | minor | "of himself, his own" does not cover ἀγρίδιον ἑαυτοῦ, which refers to the second person | Broadened: "also ’yourself, your own’, used for any person" |
| 11 | known · ἐνταῦθα (broaden) | style | "there, then" does not cover the 'here' of 4.3 | Broadened: "also ’here, in this place’" |

## Findings considered and refused

- **ἐπεμπιπτόντων (4.1):** kept as printed. The note says the plainer compound would give the same sense. That is right, and it is not an emendation.
- **τὰ προηγούμενα, τέχνη (4.2), τὸ ἔνδον κυριεῦον, τὸ κρῖμα, κατοίκησις:** each note hedges at the right place ("probably", "most likely … but that is an inference", "which is meant is uncertain"). `l` and `i` follow the reading each note prefers. No change.
- **διαδορατισθέντες:** the drafter's deponent reading stands (see pass 2 #1).
- **New renderings κακία, τὸ νοερόν, ὑπεξαίρεσις, ὕλη, τὸ ἑξῆς, τὸ συμφέρον (`l` "the advantageous", consistent with 003/004), ἀλλοίωσις, ἀναχώρησις, τὰ λογικὰ ζῷα (= 004):** accepted. διάνοια is accepted with `i` "the mind", which clashes with νοῦς "mind" in 003 (owner question 2).
- **4.3 u9 `l` "Continually then give yourself this retreat and renew yourself":** this line is close to familiar versions, but `l` is the word-for-word layer and the Greek forces it. The `i` ("grant yourself this withdrawal again and again, and make yourself new") is distinct. No change.
- **4.3 u19 `i` "For the whole earth is a point":** four Greek words, ὅλη ἡ γῆ στιγμή, with no other honest English. Everything after it in the sentence is the drafter's own. No change.
- **4.6 u39 `i` "before very long you and this man will both be dead":** the wording is the Greek's, and the end of the sentence ("not so much as a name will remain of either of you") is distinct. No change.
- **4.8 u41 `i`:** "no worse a man than he was" is the drafter's own turn of phrase. The rest is forced by the Greek. No change.
- **4.3 u23 `i` "let these two be found":** ἔστω means 'let there be'. "be found" is idiomatic and does not change the sense. No change.
- **4.3 u25 `i` "and will soon not be at all":** οὐκ ἔτι ἔσται, with ὅσον οὐδέπω before it. The doubled "soon" carries ὅσον οὐδέπω. No change.
- **4.4 u33 `l` leaves the first καί untranslated:** it can be heard as 'both' with the following καί … καί. No change.
- **4.3 u27 `i` "life is a matter of judgment":** this matches 004's "That everything is a matter of judgment" (ὑπόληψις). Kept on purpose.
- **Note lengths:** u0 has 91 words and u34 has 92, just over the conventions' 25–90 band and inside the validator's 12–130. Every clause is load-bearing. No change.
- **gloss θεώρημα ("principle, theorem"), χάος ("the primeval void"), διαδορατισθέντες ("against one another"):** these meanings are general to the form and cover the use here. No change.

## Questions for the owner

1. **4.10 quotation marks.** Are “πᾶν τὸ συμβαῖνον δικαίως συμβαίνει” in quotation marks on Leopold's page, or did the Perseus TEI markup add them? The note is now neutral. If Leopold prints them, the note can say so again.
2. **διάνοια and νοῦς.** Both are "mind" in `i` (νοῦς in 003, διάνοια here). Only `l` keeps them apart ("mind" / "the understanding"). Should `i` keep them apart too (for example "understanding", "thought")?
3. **δυσχεραίνω.** 003 (2.2) has "be displeased" / "resent", while 004 and 007 have "be vexed" / "chafe". Should the published 003 be aligned? The reviewer has not touched it.
4. **⟨λύσις⟩ (4.5).** The note says the manuscripts give the second phrase no noun. That follows from Leopold's angle brackets. It has not been checked against an apparatus.
