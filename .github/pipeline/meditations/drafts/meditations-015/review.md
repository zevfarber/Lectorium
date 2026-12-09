# meditations-015 — review (6.1–15)

Adversarial review per runbook §2, units only (pass 1 and pass 2; gloss.json not part of this brief). Read:
runbook.md, conventions.md (house table, README rule 5b), packet.md, units.json, new-renderings.md, and 010's and
012's review.md as models. Published 007, 009, 010 and 012 were opened only to check cross-references and earlier
renderings. No translation opened; memory was used only to flag wording in `i` that sounded familiar. All edits to
units.json were made by script (/tmp/mr015/pass1.py, pass2.py). Each run asserted `t` unchanged against the
drafter's file. The 41 units are untouched in number and order. The format is kept (indent 1, no trailing
newline). Notes run 38–108 words. Unit numbers are 0-based indices into `sentences`.

Severity: **major** = wrong sense, a false claim that misleads, or a distinctive echo of a known translation;
**minor** = an inexact label, cross-reference or agreement, or a house-rule slip; **style**.

## Pass 1 — notes, Greek → l, l ↔ i, remembered English

| # | Chapter (unit) | Field | Sev. | What was wrong | Done |
|---|---|---|---|---|---|
| 1 | 6.1 (1) | n | minor | "ἐκεῖνος reaches back past the substance (ταύτην) to the reason": false. In the word order ταύτην comes *before* λόγος, so nothing is reached back past. Marcus simply keeps ταύτην for the substance and ἐκεῖνος for the reason | "'by that (one)', the reason: Marcus keeps ἐκεῖνος for the reason here and in the next line (κατ’ ἐκεῖνον), as he kept ταύτην for the substance" |
| 2 | 6.2 (4) | n | minor | "αὕτη … is the dying just named": αὕτη points forward to the relative καθ’ ἥν, which defines it. It does not point back to ἀποθνῄσκων | "αὕτη, 'this (one)', points forward to the relative καθ’ ἥν …". The separate καθ’ ἥν sentence is merged into it |
| 3 | 6.4 (7) | i, n | minor | τὰ ὑποκείμενα: the house `i` is "the objects themselves", but the draft had "All the objects there are". The note did not refer back to 5.10 | i "All the objects themselves"; n "(as in 5.10)" |
| 4 | 6.8 (11) | l, n | minor | οἷον ἂν καὶ θέλῃ: `l` had "it also wishes". καί after the relative is intensive, not 'also', and the note was silent on it | l "of whatever sort it may indeed wish"; n "'… it may (indeed) wish' … καί stressing the verb" |
| 5 | 6.10 (14) | n | minor | "the dilemma Marcus states in 4.27 and recalls in 4.3" reverses the order: 4.3 comes first, and 4.27's form is world-order/potion, not providence/atoms. Checked against 007 (4.3) and 009 (4.27) | "the dilemma of 4.3, 'either providence or atoms', and of 4.27, 'either a world set in order, or a brew'" (009's `i`) |
| 6 | 6.10 (16) | n | minor | The Homeric echo was hedged ("seem") but did not say that the Iliad line has γαῖα, not αἶα. A reader could take the words as a verbatim quotation | Added "(Homer's line has γαῖα)" |
| 7 | 6.11 (20) | i | style | "the more constantly you return …, the firmer your command" made a proportional comparison that the Greek does not have. The Greek has one comparative plus a dative of means | "for you will be more in command of the harmony by going back to it again and again" |
| 8 | 6.12 (23) | l, i | minor | δι’ ἥν + acc. is 'because of, thanks to', but `l` and `i` had "through", the sense of διά + gen. The note was already right | l "thanks to whom"; i "for it is thanks to her that" |
| 9 | 6.13 (24) | i | minor | "It is like taking in the impression …": "It" had no referent. "meat dishes" was followed at once by a fish, although the note rightly glosses ὄψον as fish or meat | "As, for instance, when cooked dishes and foods of that kind are in front of you, you take in the impression that …". The units that follow (25–28) still read on from it |
| 10 | 6.13 (25) | n | minor | "the most prized of Italian wines" is a superlative the note cannot support | "among the most prized" |
| 11 | 6.13 (26) | n | minor | "ἐντέριον … is contemptuous for the male member" was stated as fact. It is an interpretation | "is most likely a contemptuous word for the male member" (not softened) |
| 12 | 6.13 (28) | n | minor | The note had "'on which it prides itself'", but `l` has "they pride themselves" | "'on which they pride themselves', singular verb again" |
| 13 | 6.15 (35) | n | minor | "aorist of ἀποσβέννυμαι" is not how LSJ lemmatises it: ἀπέσβη is the intransitive root aorist of ἀποσβέννυμι | Relabelled |
| 14 | 6.15 (35) | i | style | The opening of a much-quoted chapter: "in a hurry to come into being … to be over and done; … some part has already gone out" followed the familiar shape ("hurrying into existence / out of it"), and "over and done" goes beyond the perfect γεγονέναι. Rebuilt from the grammar | "Some things hasten to come into being, others hasten to have been; and of what is coming into being, something has already gone out." |
| 15 | new-renderings.md | ὁ διοικῶν | minor | The row cited only 010 (4.46). Published 012 (5.8) has τῷ τὸ ὅλον διοικοῦντι with `l` "the one governing" and `i` "the power that governs", and the row did not mention it | Added: "012 (5.8) has `l` "the one governing" and `i` "the power that governs", published before this row" |

Pass 1: **0 major, 13 minor, 2 style** (15 changes: 14 in units.json, 1 in new-renderings.md; #7 and #14 are style).

### Rule-5b corrections — checked
- **6.10 οὗν → οὖν (15)**: the note opens "The print has οὗν, a misprint for οὖν, 'then', corrected here". The reason
  is given (no such word with the rough breathing), then "The Greek above is left as printed". `t` keeps οὗν, and
  `l`/`i` read 'then'. The correction is clear: one sense only. Accepted.
- **6.14 ὦν → ὧν and ἣ → ἢ (31)**: both are in one opening sentence of the house form. Considered and refused as a
  doubt: ὦν is also the Ionic form of οὖν. But Marcus does not write Ionic, the chapter opens with nothing for
  "then" to follow, the commas mark off a relative clause, and τὰ πλεῖστα must be the subject of ἀνάγεται. Only
  ὧν works. ἣ (relative) cannot stand between two genitives joined as alternatives. Accepted.
- **6.14 οἶον → οἷον (32)**: in the house form. Accepted.
- **Missed slips**: all fifteen chapters of `t` were re-read for breathing and accent errors and none was found.
  παρέκαστον (40) is written as one word, which is a habit of later Greek and not a misprint. The note glosses it
  as παρ’ ἕκαστον, and that is right under rule 5b ("does not cover … an edition's habits").
- Not recorded in QUESTIONS.md / LOG.md by this review. The run should record the four corrections as README rule
  5b asks (see below).

### Other special points — checked
- **6.10 αἶα γίνεσθαι (16)**: the note is hedged ("seem to echo"; "the text here is uncertain"; the English
  "follows the print"). ὅπως with an infinitive is irregular, and that is the reason for the doubt. With #6
  added, accepted.
- **6.6 (9)**: "The best way to hit back at someone is not to grow like him". It avoids the familiar "best
  revenge … not to be like" and the older "avenging … wrong-doer", and is built on ἀμύνεσθαι 'ward off, pay
  back' and ἐξομοιοῦσθαι 'become wholly like'. `l` keeps both articular infinitives. Accepted.
- **6.13 (24–29)**: corpse/fish, grape juice and shellfish blood are forced by the Greek (νεκρός, χυλάριον,
  αἱμάτιον κόγχης). The sex clause is plain and not bowdlerized, and "peel away the tale that gives them their
  dignity" is our own. After #9, accepted.
- **6.15 river (36–40)**: "Flux and alteration renew the world without a break", the river and the sparrow are
  checked against the grammar. After #14 there is no distinctive echo left. "passed out of his sight" (38) is the
  literal ἐξ ὀφθαλμῶν ἀπελήλυθεν. Accepted.
- **House forms**: τὸ ἡγεμονικόν, λόγος, ὁ κόσμος (first-use note in 36), αἰών "eternity"/"endless time", τῦφος
  "conceit"/"vanity" with the smoke note, πολιτικός "civic", ὕλη "material", φαντασία "impression",
  προσαναπαύομαι, ἐπάνιθι, ἀλλοίωσις, μεταβάλλω, κυκεών "potion" (as 009). The new rows ἕξις "holding"/
  "cohesion", ἀναθυμίασις, ἐπιστρέφομαι, τὸ ὁμογενές, τὸ πρέπον, σκεδασμός/ἕνωσις and ποιότης are used as
  listed. τὰ ὑποκείμενα is fixed in #3.

### Cross-references checked
4.3 'either providence or atoms' (007) — corrected (#5). 4.27 κυκεών, `l` "potion" (009) ✓. 4.46 λόγῳ τῷ τὰ ὅλα
διοικοῦντι, `i` "the reason that governs the universe" (010) ✓. 5.8 τῷ τὸ ὅλον διοικοῦντι (012), added to the
row (#15). 5.10 τὰ ὑποκείμενα (012) ✓. The internal references to 6.1 (8, 12), 6.11 (21, 23) and 4.27 (14) are ✓.

### Findings considered and refused
- 6.7 (10) `i` "one thing only": "only" is not in the Greek, but the fronted Ἑνί stresses that the one thing is
  exclusive, and `l` is literal. Kept.
- 6.8 (11) μέν … δέ is not marked in `l` ("and making … and making"). This is a balanced pair with no contrast
  of sense, so a forced "on the one hand" would mislead. Kept.
- 6.15 (36) `i` "boundless though it is": the concessive is not marked in the Greek, but ἄπειρον beside the house
  "endless time" has to go somewhere, and the point (even boundless time is kept new) is the sentence's own.
  Kept.
- 6.14 (34) `i` "fit for community" for κοινωνικῶς: there is no house adverb, and "made for community"
  (adjective) will not go into an adverb phrase. Kept.
- 6.6 (9) n "present passive of ἐξομοιόω": the form is middle/passive, and 'be made like' is a true reading. Kept.
- 6.2 (3) n on Μὴ διαφέρου: hedged ("the exact shade is not certain"). Kept.
- 6.13 (30) n "Crates is most likely the Cynic": hedged. The Academic Crates is possible, so the hedge is right.
  Kept.
- 6.13 (24) "Οἷον δή … οἷαι δή … οὕτως": the note describes the correlation correctly. Kept.
- 6.14 (33) ψιλὸν τὸ … κεκτῆσθαι with πλῆθος as object of the infinitive: a sound reading. Kept (parse of
  κεκτῆσθαι added in pass 2).
- Every other grammatical label was checked and is true: εὐπειθής/εὐτρεπής predicates, τοῦ κακοποιεῖν,
  βλάπτεται, περαίνεται, πότερον … ἤ, ἱκανῶς ὕπνου ἔχων, κακῶς ἀκούων, εὖ θέσθαι (aor. mid. inf.), παρατρεχέτω,
  μεταβαλεῖ, ἐκθυμιαθήσεται, ἥνωται, πῶς διακείμενος, τοῦ ἀμύνεσθαι, τέρπου/προσαναπαύου, τῷ … μεταβαίνειν,
  ἀπηρτημένην, ἐμπεριεχομένην, θάτερα (crasis), θαρρῶ + dat., ἥξει, ὅ τι ἂν ποιῶ, ἀναγκασθῇς, περιεστηκότων,
  ἐπάνιθι, ἐξίστασο, ἔσῃ, τῷ … ἐπανέρχεσθαι, εἶχες … ἂν ἐθεράπευες (contrary to fact), ἐγίνετο without ἄν,
  ἐκείνην = stepmother, δεδευμένα agreeing with τριχία, καθικνούμεναι + gen., διεξιοῦσαι, ὥστε ὁρᾶν, δεῖ with four
  infinitives, καταγοητεύῃ (2 sg. pres. pass.), ὧν (attraction), ὀλίγῳ (measure of difference), ἐπιστρέφεται + gen.,
  τῷ ὁμογενεῖ, ἐκτιμήσειεν (potential opt.), ἄρχοιτο, ἀπελήλυθεν, ἀποτεχθείς, ἐκτήσω, ἔσπασας.

## Pass 2 — units.json again

Every unit was re-read in full after pass 1 (`l`, `i` and `n` against `t`), with each pass-1 edit read in place.
The units 24–28 chain still reads on from the new 24 `i`.

| # | Chapter (unit) | Field | Sev. | What was wrong | Done |
|---|---|---|---|---|---|
| 16 | 6.14 (33) | n | style | κεκτῆσθαι, the verb of the last phrase, was not parsed | Added "perfect of κτάομαι, 'have acquired, possess'" |

Pass 2: **0 major, 0 minor, 1 style** (1 change). `t` was re-asserted identical (41 units). There is no `\n` in
`l`/`i`, and no translator is named.

## Totals
- Pass 1: 0 major, 13 minor, 2 style (15 changes).
- Pass 2: 0 major, 0 minor, 1 style (1 change).

## For the owner / the run
1. Four rule-5b corrections (6.10 οὗν → οὖν; 6.14 ὦν → ὧν, ἣ → ἢ, οἶον → οἷον) need recording where README rule 5b
   asks, in QUESTIONS.md / LOG.md with the place. This review did not touch those files. It is not known whether
   the slips are Leopold's or the transcription's.
2. 6.10 αἶα γίνεσθαι is left as printed and hedged. If a later run checks Leopold's apparatus, the note's
   "editors have tried to mend it" could name the proposals.

## Pass 2 — glossary

Every entry of gloss.json (new forms and __broaden__) read against every occurrence of its form in this part (lemma, meaning, parse; general to the form; typographic ’; new entries under 230 characters; homographs joined by “ · ”). gloss.json edited by script; units.json not changed (no gloss check exposed an outright error in it).

οὗν, ὦν, ἣ need no new entry: the existing glossary entries (printed οὗν for οὖν; printed ὦν for ὧν, gen. pl. relative; ἣ … printed ἣ for ἢ “or”) cover each use here (πλεῖστα ὦν …; ἕξεως ἣ φύσεως). οἶον entry already in house form (οἷος — printed οἶον for οἷον). One wrong parse (τριχία).

| Form | Where | Sev. | What was wrong | Done |
|---|---|---|---|---|
| τριχία | new | major | WRONG PARSE: entry said fem. nom. sg. of “τριχία” with “uncertain formation”; the unit (n, l) takes it as neut. pl. “little hairs” agreeing with δεδευμένα, which the grammar requires (ἡ περιπόρφυρος is the subject, τριχία the predicate). Now τριχίον, neut. nom./acc. pl. | τριχίον — a little hair, bit of hair (diminutive of θρίξ, τριχός); neut. nom./acc. pl.: ’little hairs’ |
| ἐθεράπευες | new | style | impf. + ἄν in a present unreal condition is “would attend”, not “would have been serving” (unit 21 note agrees) | θεραπεύω — serve, attend, tend; impf. act. 2 sg. (with ἄν in an unreal condition, ’you would attend to’) |
| καταγοητεύῃ | new | style | general to the form: ind. or subj. | καταγοητεύω — bewitch, cast a spell over; pass. be bewitched; pres. pass. 2 sg., ind. or subj. |
| παρέκαστον | new | style | “(here …)” pins the entry to a passage | παρέκαστον (παρ’ ἕκαστον) — one by one, at each turn, in each case; adverb |
| προβατίου | new | style | “(here …)” pins the entry to a passage | προβάτιον — little sheep, lamb (diminutive of πρόβατον); neut. gen. sg. |
| καθ | __broaden__ | major | CHAIN: did not start with the entry as 013 leaves it (013 adds καθ’ ὅσον); rebuilt as 013’s broadened entry + this reading | κατά (elided καθ’ before rough breathing) + gen. — against; + acc. — according to · κατά + acc. — distributive, καθ’ ἡμέραν ’day by day, every day’ · κατά + acc. — καθ’ αὑτόν, -ήν, -ούς, -άς, ’by oneself’; τὸ καθ’ αὑτάς, ’for their own part’ · κατά + acc. — καθ’ ὅσον, ’in so far as’; καθ’ ἕτερον λόγον, ’in one respect’ · κατά + acc. — in the course of, in (καθ’ ἣν ἀποθνῄσκομεν, ’in which we die’) |
| ὧδε | __broaden__ | major | CHAIN: did not start with the entry as 014 leaves it (014 adds “here, in this place”); rebuilt as 014’s broadened entry + “hither, to this place” | ὧδε — thus, in this way (ὧδε κἀκεῖσε ’this way and that’) · ὧδε — also here, in this place (οὕτως οὖν καὶ ὧδε, ’so also here’) · ὧδε — also hither, to this place (ὧδε ἐπάνιθι, ’come back here’) |

Chain check: the four gloss.json files were run, in order 013 → 016, through a copy of the build (build_meditations.py, unchanged, on a copy of the repository files under /tmp/mgc2/repo) and through a stricter replica of its glossary checks (every __broaden__ entry must START with the entry as the earlier parts leave it; no form added twice; every token covered). All four BUILT and validate_meditations.py printed PASS for each; nothing written outside drafts/.
