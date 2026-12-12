# hesiod-017 (WD 609–716) — review

No source change is proposed. The stray full stop after ἄξονα (693) stays in the source and in `t`, as the drafter
decided (see "The drafter's decisions, adjudicated").

## Pass 1

What was checked:
- In all 64 notes, every grammatical label and every claim about where a word stands, checked against its line.
- Every cross-reference. Hesiod lines outside this part were checked against the archived edition: WD 31, 32, 45, 137,
  183, 196, 281, 286, 315–316, 320, 359, 384, 392, 397, 407, 417, 431, 479, 497, 507–508, 513, 519, 543, 564–566,
  580, 584, 598, 600, 601; Th. 1, 22, 222, 440, 608, 638, 651, 869, 872, 886, 941.
- Homer and published Hesiod by script against the root JSON and the three conventions tables: Il. 1.171, 2.670,
  2.683, 5.243, 6.82, 6.291, 9.72, 11.405, 11.700, 13.278, 14.160, 14.252, 14.254, 15.626, 16.388, 18.486, 18.562,
  19.354, 22.31, 23.259, 23.264, 24.105; Od. 5.103, 5.268, 5.478, 7.273, 8.429, 9.279, 11.125, 11.272, 12.410, 15.357,
  24.118; hesiod-009 (Th. 869), hesiod-013 (WD 286), hesiod-014 (WD 359, 397), hesiod-016 (WD 507).
- Greek → `l` word by word, then `l` ↔ `i`, then `i` against remembered published English. Each clause was rebuilt
  from the grammar, and nothing was opened.
- House renderings, grepped in the Hesiod, Iliad and Odyssey tables.
- Paragraph flags: `p` at 609, 618, 641, 646, 663, 678, 695, 706, 715, which are the packet's ¶, and nowhere else.
- Quotation marks.
- Line-end marks, by script: every unpunctuated line end in 609–716 runs on in grammar.
- Scansion of 656 (the packet's flag), 693, 666, 680, 683, 698, 701 and 713, all by hand.

A script checked the edited file:
- every `t` is byte-identical to the draft's (the `t` lists compared, and the file re-serialised the same way);
- `title`, `titleEn` and `part` are unchanged;
- every `l` has its `t`'s line count;
- no `l`, `i` or `n` contains a straight quote;
- every note is 20–130 words.

50 fields changed in 39 of the 64 units, plus `about`.

### Changes

| line | field | severity | what was wrong | what was done |
|---|---|---|---|---|
| 674 | n | major | "οἶνον νέον ‘the new wine’ of the vintage (609–614): do not stay ashore for it". This reads the warning backwards. 673 has just said to hurry home, and 674–677 lists what must not catch you abroad: new wine, late-summer rain, winter, the south wind's blasts. Waiting ashore for storms makes no sense of the list | "… of the vintage (609–614): do not linger abroad until it comes, but be home before." |
| 674 | n | minor | "ὤρινε at 507": the verb stands in 508 (the 507 unit runs on into it) | "as ὤρινε at 508" |
| 674 | i | minor | "Do not wait for the new wine and the late-summer rain … which stirs up the sea, keeping company with the heavy late-summer rain of Zeus, and makes the sea hard" kept a published sentence's frame clause by clause | "Do not wait on into the time of new wine and late-summer rain, of winter coming on and the dread blasts of the south wind, which, keeping company with the heavy late-summer rain of Zeus, stirs up the sea and makes the sea hard." This also carries the corrected sense |
| 655–656 | l, n | minor | ἄεθλα as prizes: the Iliad table's 23.259 row is `l` "contest-prizes", `i` "prizes" (the Odyssey's ἀέθλια row too). The draft had "prizes" in `l` | `l` "and many contest-prizes, proclaimed beforehand,"; note "here ‘contest-prizes’ … as in the Iliad’s funeral games (23.259)"; `i` already "prizes". new-renderings row corrected |
| 655–656 | n | minor | 656 is flagged UNRESOLVED and the note said nothing. By hand: ᾰ-ε-θλ’ἔ-θε-σαν gives ∪ ∪ ∪ ∪ —, and the first foot cannot be filled however θλ is treated (metrical lengthening of ἀ still leaves θε short at the head of the second foot). It scans — ∪ ∪ \| — — \| — ∪ ∪ \| — ∪ ∪ \| — ∪ ∪ \| — × only if αε is one long syllable, as in the contracted ἆθλα. This is the same case as ἄεθλος at Th. 799 (hesiod-008) | Sentence added: "Line 656 is metrically irregular as transmitted, in the first foot: the α and ε of ἄεθλ’ have to be run together into one long syllable, as in the contracted ἆθλα." The sentence goes in the 655–656 unit because ἄεθλ’ stands there |
| 698 | n | minor | "τέτορ’ (τέτορα) ‘four’, an Aeolic form of τέσσαρα": τέτορες is Doric. The Aeolic form is πέσσυρες (Homer's πίσυρες) | "a Doric form (Homer has τέσσαρα)". misprints.md line added |
| 670 | n | minor | "τῆμος ‘at that time’, answering ἦμος ‘when’": there is no ἦμος in this sentence or the one before; τῆμος points back to the season of 663–664 (ἦμος comes only at 679) | "τῆμος ‘at that time’, the demonstrative beside ἦμος ‘when’, here the season of 663–664." |
| 670 | i | minor | "and the sea is harmless" was a published version's clause | "The breezes then are settled, and the sea does no harm;" |
| 682 (οὔ μιν) | n | minor | "the final ι is elided before the stop": elision is before a vowel; the stop prints between αἴνημ’ and the οὐ that causes it | "the final ι is elided before οὐ, across the stop." |
| 695 | n | minor | "ὡραῖος … as of a crop or a voyage (617, 630)": at 617 ὡραίου is said of the ploughing, not a crop (the crop is 32) | "as of ploughing or a voyage (617, 630)" |
| 715 | n | minor | "καλέεσθαι … epic middle infinitive": it is passive in sense ("be called"), and what is epic about it is only that it is uncontracted | "uncontracted present passive infinitive of καλέω" |
| 609 | n | minor | "ἀποδρέπεν … epic infinitive (= ἀποδρέπειν)": the thematic infinitive in short -εν is not Homeric (Homer has -ειν, -έμεν(αι)). The conventions want a note to say where a form is not Homeric | "an infinitive as a command, with the short ending -εν (Attic ἀποδρέπειν), a form not found in Homer" |
| 646 | n | minor | ἀεσίφρων: the house row (WD 315, 335; Od. 21.302) is "senseless heart" + note "meaning not known". The note gave only "as at 315" | "as at 315–316; the meaning of ἀεσίφρων is not known, and ‘senseless’ is the old guess." |
| 709 (εἰ δὲ) | l | minor | "or else having done it": "it" has nothing to refer to, since ἔρξας has no object of its own | "or else having acted," |
| 622 | i | minor | "work the land, remembering what I bid you" makes ὥς σε κελεύω the object of remembering. It is "as I bid you", as `l` and the note have it | "and then keep your ships no longer on the sea that has the look of wine, but remember to work the land, as I bid you." |
| 617 | i | minor | "will go fittingly into the earth": `l` and the note have κατὰ χθονός "beneath the earth" | "and the year will go down beneath the earth, as is fitting." |
| 609 | i | minor | "When Orion and Sirius have come into the middle of the heaven … then, Perses, pick all the grape-clusters and bring them home" kept a published sentence's frame | "Once Orion and Sirius have reached the middle of heaven and rose-fingered Dawn looks upon Arcturus, then, Perses, pluck off all the grape-clusters and carry them home;" (ἀποδρέπω "pluck off", as `l`) |
| 612 | i | minor | "Show them to the sun for ten days and ten nights, shade them over for five, and on the sixth draw off into vessels …" followed a published sentence clause by clause | "Ten days and ten nights show them to the sun, five days keep them shaded over, and on the sixth draw off into vessels the gifts of Dionysus, who brings much gladness." |
| 624 | i | minor | "pack it round with stones on all sides … and draw out the plug, so that the rain … does not rot it" had a published sentence's frame | "Drag the ship up on to the dry land and pack stones round it on every side, to hold off the moist force of the winds as they blow, once you have pulled out the plug, so that the rain of Zeus cannot rot it." This also keeps ἐξερύσας as a participle |
| 627 | i | minor | "Lay away all the gear … in your house, and furl the wings of the sea-crossing ship in good order" had a published sentence's frame | "All the gear, ready for use, store away in your own house, with the wings of the sea-crossing ship furled in good order;" |
| 629 | i | minor | "Hang the well-made steering-oar up above the smoke" was a published clause with one noun changed | "Above the smoke hang up the well-made steering-oar." |
| 631 | i | minor | "drag the swift ship down to the sea and make a fitting cargo ready in it, so that you may win gain and bring it home, just as my father and yours … used to sail in ships" followed a published sentence | "and then is the time to drag the swift ship down to the sea and get a fitting cargo ready in it, to win gain and bring it home, as my father and yours, very foolish Perses, used to do, sailing in ships for want of a good livelihood;" |
| 635 | i | minor | "across a great stretch of sea" was a published version's phrase | "He once came here too, in a black ship, leaving Aeolian Cyme behind and making his way across a great deal of sea;" |
| 639 | i | minor | "settled near Helicon in a sorrowful village, Ascra, evil in winter, grievous in summer, and never good" had a published sentence's frame | "He made his home near Helicon, in a sorrowful village, Ascra: evil in winter, grievous in summer, and never a good place at all." |
| 641 | i | minor | "keep in mind every work in its season, and seafaring above all" was a published sentence's frame | "But you, Perses, be mindful of all the works, each in its season, and most of all of seafaring." (μεμνημένος εἶναι "be mindful", as 616) |
| 643 | i | minor | "Praise a small ship, but put your freight in a big one" was a published sentence with one word changed | "Give praise to a small ship, but load your freight into a big one." |
| 644 | i | minor | "… gain piled on gain, if only the winds hold off …" had a published version's words ("piled", "if only the winds") | "A greater cargo, and there will be greater gain upon gain, so long as the winds hold back their evil blasts." |
| 646 | i | minor | "When you turn your senseless heart to trading and wish to escape your debts … though I have no skill at all in seafaring or in ships" followed a published sentence clause by clause | "Once you have turned your senseless heart toward trading and want to get clear of debts and joyless hunger, I will show you the measures of the loud-roaring sea, I who am not skilled at all in seafaring, nor at all in ships." |
| 650 | i | minor | "For I have never yet sailed over the broad sea in a ship, except to Euboea from Aulis, where once the Achaeans …" had a published sentence's frame | "For I have not yet once sailed over the broad sea in a ship, other than to Euboea from Aulis, where the Achaeans once waited out a great storm and gathered together a host out of sacred Hellas to go to Troy of the fair women." |
| 654 | i | minor | "From there I crossed over to Chalcis for the contests of …" was a published clause | "From there I went across to Chalcis, to the contests of wise-hearted Amphidamas;" |
| 658 | i | minor | "in the place where they first set me upon the way of clear song" was a published version's clause | "That tripod I dedicated to the Muses of Helicon, on the spot where they first started me on clear song." |
| 660 | i | minor | "That is all the experience I have of many-pegged ships" was a published sentence with one word changed | "That much, you see, is what I have tried of many-pegged ships;" (τοι as `l` "you know") |
| 669 | i | minor | "the outcome of good and evil alike" was a published version's phrase | "for it is in them that good and evil both reach their end." |
| 687 (ἀλλά) | i | minor | "But I bid you think over all these things in your wits, as I …" had a published sentence's frame | "Turn all these things over in your wits, I bid you, as I tell them." |
| 689 | i | minor | "Do not put all your livelihood in hollow ships" was a published clause with one noun changed | "Do not put the whole of your livelihood into hollow ships;" |
| 690 | i | minor | "leave the greater part behind" was a published version's words | "leave the larger share behind and ship the smaller as freight." |
| 691 | i | minor | "For it is a dread thing to meet with woe among the waves of the sea" had a published sentence's frame | "For to meet with woe among the sea’s waves is a dread thing." |
| 692 | i | minor | "if you lift an exceeding burden onto a wagon and shatter the axle, and the freight is lost" followed a published sentence | "A dread thing too, if after lifting an exceeding burden onto a wagon you should shatter the axle and the freight be lost." (keeps the optatives) |
| 694 (καιρός) | i | minor | "the right proportion is the best thing in everything" had the frame of a published proverb | "the right proportion is best, whatever the matter." |
| 695 | i | minor | "bring a wife home to your house, neither falling far short of thirty years nor going far beyond them" had a published sentence's frame | "When you are in your season, take home a wife to your house: your years should not fall far short of thirty, nor go much beyond;" |
| 699 | i | minor | "Marry a maiden, so that you can teach her trusty ways" was a published sentence with one word changed | "Make a maiden your wife, so that you may teach her trusty ways." |
| 700 | i | minor | "Above all marry one who lives near you, after looking round …" had a published sentence's frame | "Most of all, the one to marry is a girl who lives near you; look carefully round at everything first, so as not to marry a joy for your neighbours." |
| 702 | i | minor | "For a man wins no prize better than a good wife, and again nothing more dreadful than a bad one" was a published sentence nearly word for word | "For there is no prize a man takes that is better than a good wife, nor, on the other side, anything more dreadful than a bad one, a woman who lies in wait for dinner;" |
| 704 | i | minor | "mighty though he may be, and hands him over to a raw old age" kept a published version's concessive clause | "she singes a man without a brand, however mighty he is, and gives him over to a raw old age." |
| 708 | i | minor | "But if you do, do not be the first to do him wrong" was a published sentence's frame | "But if you do so, never be the first to do him evil." (κακόν "evil", as `l`) |
| 709 (μηδὲ) | i | minor | "for the mere pleasure of the tongue" settled a sense the note itself calls not quite certain, and it echoed a published phrase | "Do not lie for the tongue’s sake;" |
| 709 (εἰ δὲ) | i | minor | "… remember to make him pay twice as much" had a published sentence's frame | "But if he starts it against you, either with some word he says that displeases you or with something he does, make him pay twice as much, and do not forget;" |
| 713 | i | minor | "It is a miserable man who makes now one friend and now another; but do not let your looks put your mind to shame" had a published sentence's frame in both clauses | "A miserable man takes up now one friend and now another; as for you, never let your looks put your mind to shame." |
| 671 | l, i, n | style | "trusting the winds": with πιθήσας the published "trusting" is always "trusting in" (WD 359, hesiod-014; Il. 11.235, 13.369, 17.48, and 22.107 in `i`; Od. 21.315). The `i` also kept a published frame ("put all your cargo aboard, and hasten …") | `l` "trusting in the winds"; `i` "Untroubled then, with trust in the winds, drag the swift ship into the sea and stow the cargo in it, all of it, and be quick to make your way back home as fast as may be;"; note "‘trusting in the winds’, as πιθήσας at 359," |
| — | about | style | "the autumn rains": the unit renders ὀπωρινός "late-summer", and the tables turn down "autumn" for it (Od. 5.328) | "the late-summer rains" |
| — | new-renderings.md | style | Σείριος and Ἀρκτοῦρος were listed as new. Both have rows already (WD 417, WD 566), which give "the star …" where ἀστήρ stands | Row says so |

Counts (one per row): major 1; minor 47; style 3.

### The drafter's decisions, adjudicated

- **633 Πέρσῃ → Πέρση (rule 5b)**: confirmed. In the archive the name in the vocative is Πέρση every time: WD 10, 27,
  213, 274, 286, 299, 397, 611 and 641, with μέγα νήπιε Πέρση at 286 in the same phrase. Πέρσῃ occurs only here. A
  dative cannot construe between commas after μέγα νήπιε, so the sense allows one reading. The note opens with the
  established form ("The print has Πέρσῃ, a misprint for Πέρση, corrected here"), and `l`/`i` follow hesiod-013's 286
  ("greatly foolish Perses" / "very foolish Perses").
- **693 stray stop after ἄξονα, kept in `t`, unit not cut**: confirmed. ἄξονα is the object of καυάξαις inside εἴ κ’ …,
  and nothing before the stop is a sentence. Two precedents agree: the Th. 1003 decision (hesiod-010), and hesiod-006's
  Th. 565 and 585, where a stray full stop was kept as printed and read through, with the note saying so. README rule 5
  adds marks and never removes them, so no source change is proposed. The coordinator may add a QUESTIONS.md entry as
  misprints.md suggests. The note's wording is plain and true, and was kept.
- **617 εἶσιν**: kept. "Will go" construes, and the note says the sense is not certain and that an optative would read
  more easily. The optative is a different word and cannot be corrected under 5b. `i` was brought into line with
  "beneath" (above).
- **652 πολὺν with χειμῶνα**: kept. The word stands next to χειμῶνα and agrees with it. λαόν is also masculine
  accusative, and the note gives that construction and "a long winter" as alternatives.
- **ἀήτης "blasts"**: kept. The Iliad ships "blasts" at 14.254 (ἀήτας, `l` and `i`) and "blast" at 15.626 (ἀήτη). The
  Odyssey's "breezes" (4.567, 9.139) is said of gentle western winds, and Hesiod's ἀῆται here are storms (θυίουσιν,
  κακάς, δεινάς). No table row conflicts.
- **εὐρέα πόντον (650) "the broad open-sea" / "the broad sea"**: kept, although Il. 6.291 has the same verb
  (ἐπιπλὼς εὐρέα πόντον), shipped as "having sailed over the wide sea" (also 9.72). Hesiod's own row (εὐρέι πόντῳ, WD
  507, hesiod-016) and the Odyssey (24.118, odyssey-116) both give "broad (open-)sea", and one English for the phrase
  within Hesiod outweighs the Iliad's. The new-renderings row states the departure. Noted for the coordinator as a
  standing two-way split between Iliad and Odyssey, not something this part can settle.
- **New renderings, row by row**: each was checked against the three tables. Only the ἄεθλα (prizes) row conflicted, and
  it is corrected. Two rows were annotated as not new (Σείριος, Ἀρκτοῦρος). The others are sound and match their
  sources: ὅπλα (Od. 12.410), ὠμὸν γῆρας (Od. 15.357), κεχαρισμένος (Il. 5.243), μετὰ φρεσίν (Il. 24.105), δειλὸς ἀνήρ
  (Il. 13.278), ὀιζυρός (Od. 11.182), πρόφρων, δαΐφρων, ἐυεργής, ἵμερος, ἀθέσφατος, ὑπέρβιος, ὄβριμος, ῥίγιον, κεδνός,
  ἤθεα, ὄπις, ὀπωρινός, ἀπήμων of a thing, πολυγηθής, ποντοπόρος, πολύφλοισβος, ἠεροειδής and οἶνοψ.
  - καιρός "the right proportion" was kept. It shares one word with a published version's rendering, but it is the
    word's sense, and the sentence round it was rebuilt.
  - βότρυες "grape-clusters" against the Iliad's shipped "clusters" (18.562) was kept. No table row exists, and there
    σταφυλῇσι in the same sentence supplies the grapes; here nothing does.

### Considered and refused

- Quotation marks: none, rightly. ὥς σε κελεύω (623), φημι (656) and ἄνωγα … ὡς ἀγορεύω (687–688) are the poet's own
  voice. hesiod-016's last unit has no quotation.
- Line-end punctuation: no missing mark. Every unpunctuated line end in 609–716 (listed by script) runs on in grammar
  into the next line.
- Other misprints: a script listed every unaccented word in the `t`s and found only enclitics and elisions. μεγάλῃ δ’
  ἐνί (643), with the preposition after its noun, would usually be accented ἔνι. Editions differ and the sense is not
  affected, so this is not a clear misprint; left.
- Scansion of other lines: 666 and 693 (καυάξαις), 680, 683 (αἴνημ’, θῡμῷ), 698, 701 (ἀμφιιδών) and 713 (δέξασθαι …
  ἄλλοτε ἄλλον, hiatus) are all regular.
- 654 note "the funeral games held for Amphidamas": an inference from παῖδες … ἔθεσαν (the sons set the prizes), and a
  sound one; left.
- 650 note "the poet is joking at his own expense": an interpretation of a crossing of a few hundred yards. It is
  offered as the point of the remark, not as a fact about a word; left.
- 639 note χεῖμα "an accusative of respect": an accusative of time is equally defensible beside the dative θέρει, but
  the label is not false; left.
- 697 note τοι "for you", the dative, not the particle: both are possible, and `l` follows the note; left.
- 661 note "the Homeric phrase (Odyssey 5.103), with Ζηνός": Homer has Διὸς νόον αἰγιόχοιο, and the note says Ζηνός
  replaces Διός; true; left.
- 687 δεινὸν δ’ ἐστὶ θανεῖν μετὰ κύμασιν `i` "It is a dread thing to die among the waves": the Greek forces the words,
  and there is no frame beyond them; left.
- 614, 618, 630, 637, 641 (`l`), 663, 665, 678–686, 706, 707, 711, 715 `i`: checked against remembered wording; no
  echo beyond what single Greek words force; left.

## Pass 2

Re-read units.json from the top (after pass 1): labels, cross-references, Greek → `l` → `i`, house renderings,
remembered English, including every pass-1 rewrite. Then every `gloss.json` entry (121 novel, 20 glosser broadens) against
each line where the form stands and against how the units take it, and the 403 known forms whose entries were not
broadened, for whether the existing entry covers the use here (an entry pinned to another noun was counted as covering
when case, number, gender and sense still fit). Verified by script afterwards: every `t` unchanged (against the original
draft); `title`/`titleEn`/`part` unchanged; every `l` keeps its line count; no straight quotes; notes 20–130 words; the
novel keys are exactly `novel-forms.json` (121); every novel entry under 230 characters, with no ASCII apostrophe, backtick
or "here"; every broaden is the `known-forms.json` entry whole, then " · " (25 now).

### Changes — units.json

| line | field | severity | what was wrong | what was done |
|---|---|---|---|---|
| 679 | n | major | "φανείῃ … an aorist passive optative": with the iota subscript it is the epic subjunctive (= φανῇ), as the glossary entry says; the optative is φανείη | "an aorist passive subjunctive (epic for φανῇ; the optative would be φανείη), its mood unusual after ἦμος, which normally takes the indicative" |
| 702 | n | minor | δειπνολόχης: the note did not say how the word construes; the only nominatives are ἀνήρ and ἄλλο, so it is a genitive in apposition to κακῆς (fem. -ης, first declension) | "…, only here, a feminine genitive in apposition to κακῆς:" |
| 665 | n | minor | "ἀποφθείσειε, aorist optative of ἀποφθίνω, transitive": the transitive aorist ἔφθισα belongs to φθίω; ἀποφθίνω is the intransitive present | "aorist optative of ἀποφθίω (aorist ἔφθισα, here spelt with ει), transitive" |

Counts, units.json: major 1 · minor 2 (3 notes). `l` and `i` were not changed; the pass-1 rewrites were re-read and stand.

### Changes — gloss.json

| form | severity | what was wrong | what was done |
|---|---|---|---|
| πύθῃ | major | "intransitive (after ἵνα μή): ’lest it rot’": Διὸς ὄμβρος is the subject and the ship the understood object; the units read "so that the rain of Zeus may not rot it" | "pres. subj. 3 sg. act., transitive, after ἵνα μή: ’(that the rain) may not rot (it)’" |
| πέρσῃ | minor | "misprint in the print for Πέρση" set inside the entry; the house form (αἰρεύμενον, ἡφαιστου, ἀφροδιτης) opens "misprint for X:" | "misprint for Πέρση: Πέρσης — Perses, the poet’s brother; masc. voc. sg., in address" |
| δειπνολόχης | minor | lemma δειπνολόχος with a fem. gen. in -ης (needs a feminine in -η); "a glutton", "’a dinner-prowler’" against the units' "dinner-lurker"; "in apposition to the woman" vague. The case is right: genitive, in apposition to κακῆς | "δειπνολόχος, -η — lying in wait for dinner (δεῖπνον + λοχάω), of a greedy wife; fem. gen. sg., in apposition to a genitive (κακῆς ’the bad one’): ’a dinner-lurker’" |
| καυάξαις | minor | "(= Attic κατεάξαις)": the augment of κατέαξα does not stand in the optative | "Aeolic, with κατ- become καυ- before ϝ (= Attic κατάξαις)" |
| ἀποφθείσειε | minor | lemma ἀποφθίνω (intransitive); "as printed -φθείσειε" reads as a misprint, which it is not | "ἀποφθίω — destroy …; aor. opt. 3 sg. act., transitive, from the aor. ἔφθισα, spelt with ει (= ἀποφθίσειε)" |
| χείμαρον | minor | lemma "χείμαρος (χείμαρρος) — winter-flowing": joins the rare ship's word to χείμαρρος "torrent", which new-renderings keeps apart; no doubt stated | "χείμαρος — a plug in a ship’s hull, drawn out to drain it (rare, sense not certain; not χείμαρρος ’winter torrent’)" |
| πλειὼν | minor | "perhaps ’the full year’ or ’fullness’": not the ancient explanation the units give | "a rare word, explained in antiquity as ’the year’ (sense not certain; perhaps the year’s seed)" |
| τέτορ | minor | "epic τέτορες": Doric (pass 1 fixed the same in the note) | "Doric τέτορες … Doric (= Attic τέτταρα)" |
| μούσῃς | minor | "Aeolic -ῃς": the short dative -ῃς is epic/Ionic (Aeolic -αις) | "epic and Ionic -ῃς" |
| διωνύσου | minor | "Ionic Δ- for Attic Διονύσου": the difference is ω/ο | "epic Διώ- (= Attic Διονύσου)" |
| ληίζετ | minor | "(= Attic λῃίζεται)": not an Attic form | "(= Attic λῄζεται)" |
| ἐπέπλων | minor | "aor./impf. … epic ω-stem": the imperfect of ἐπιπλώω would be ἐπέπλωον; this is the root aorist | "root aor. 1 sg. act. (ἔπλων)" |
| ἀμφιιδών | minor | "uncontracted ἀμφι-ιδών": nothing is contracted; ἀμφι- is left unelided before the once-digammated ἰδών | said so |
| ἀφύσσαι | minor | "(ἀφύσσαι = ἀφῦσσαι)": no such form | "epic -σσ- (aor. ἤφυσα)" |
| τριηκόντων | minor | "gen. pl. as declined here": "here" | "the numeral declined (usually indeclinable)" |
| νεικεστῆρα, πολύξεινον, ἄξεινον | minor | "object of καλέεσθαι" / "pred. of the object of καλέεσθαι": καλέεσθαι is passive, and the accusatives are predicates of its understood subject; νεικεστῆρα glossed "quarreller, railer, reviler" against the units' "rebuker" | "predicate after an infinitive such as καλέεσθαι"; νεικεστήρ "rebuker, one who reviles (νεικέω)" (3 entries, one row) |
| νάσσατο | minor | did not say it is unaugmented | "unaugmented (= ἐνάσσατο …)" |
| μαυρωθείη | minor | "’may be ruined’" reads as a wish; it is the optative of the condition εἴ κ’ … | "’(if) … should be lost’" |
| ἀποδρέπεν | minor | "epic -εν": the short -εν infinitive is not Homeric | "short ending -εν, not Homeric (= Attic ἀποδρέπειν)" |
| πενίην | minor | lemma Attic πενία, "Ionic -ίη (= Attic πενία)" for an accusative | "πενίη …; Ionic -ίην (= Attic πενίαν)" |
| ἄσκρῃ, κώμῃ, ἀγαθῆς, αἰολίδα | style | "(= Attic -ῃ)", "(= Attic κώμῃ)", "(= Attic -ῆς)": an Attic "equivalent" identical to the form; αἰολίδα "epic/Ionic -ίδα" (the Attic ending too) | Ἄσκρῃ "(= Attic Ἄσκρᾳ)"; the empty comparisons removed |
| πολυγόμφων, ὀπωρινὸν, ὕμνῳ | minor | glosses used renderings the tables turn down: "many-bolted" (new-renderings: "many-pegged"), "autumn (rain)" (ὀπωρινός "late-summer", Od. 5.328 row), "’with a hymn’" (ὕμνος "strain of song", Od. 8.429 row) | "many-pegged, fastened with many pegs"; "of late summer … ’late-summer (rain)’"; "strain of song … ’with a strain (of song)’" (3 entries, one row) |
| χαλεπὸν (broaden) | minor | "masc. acc. sg., agreeing with πόντον: ’rough’": χαλεπὸν … πόντον ἔθηκεν is a predicate, "makes the sea hard" | "predicate with ἔθηκεν: ’(made the sea) hard’" |
| ἀμφιδάμαντος (broaden) | minor | "the warrior-king of Chalcis": nothing in the text makes him a king or a warrior (δαΐφρων is disputed) | "a lord of Chalcis in Euboea, at whose funeral games Hesiod won a tripod" |
| 5 known forms (new broadens) | minor | the existing entries do not cover the use here: ἄεθλα (only "prizes"; 654 is "contests"), ὡραῖος (only "of the stored livelihood"; here of a voyage and of a man), μείζων ("fem. nom. sg."; here masc. with φόρτος), εἶσιν ("goes"; the units take it as future), ἄγεσθαι ("carry off"; here of bringing home a wife) | broadened, each as the old entry whole + " · also …" |

Counts, gloss.json (one per row): major 1 · minor 23 · style 1. In all 29 novel entries changed, 2 glosser broadens
corrected, 5 broadens added; 121 novel entries and 25 broadens now.

### Considered and refused

- δειπνολόχης as a nominative (masc. -ης agent noun) in apposition: there is no nominative it could stand beside but ἀνήρ
  and ἄλλο, and the sense is the bad wife; the genitive with κακῆς stands (above).
- κορώνη broaden ("also the crow, the bird"): correct; the existing entry (door-ring) is kept whole as required.
- Glosser's other broadens (βίου, γήραϊ, γυναικὸς, δεινὸν, δίκην, θέρεος, κέρδος, μηκέτι, νέον, πέμπτῳ, πυκάσαι, τῇδ,
  χάρματα, ἀρότου, ἄρηαι, ἄρχῃ, ἔλθῃ): each parse checked against its line; right.
- Eight broadens (γυναικὸς, δεινὸν, δίκην, θέρεος, μηκέτι, νέον, χαλεπὸν, ἔλθῃ) are 230 characters or longer. Each is
  the old entry whole (already 160–390 characters) plus one short reading; the build's 230 limit applies to new entries,
  not broadens, and shortening would mean rewriting the old entry, which is not allowed. Left.
- Known-form entries pinned to another noun (κακὰς "with κῆρας", τεῷ "with κόλπῳ", πολλῷ "with ὁμάδῳ", ἀθέσφατον "with
  ὄμβρον", ἀκροτάτῃ, μεγάλῃ, πέντε, ὡραίου, ὥριος, ἴφθιμόν, ἀήτας "object of ὄρσασα", etc.): case, number, gender and
  sense fit the use here; not broadened (house practice in the published glossary).
- κατὰ χθονός: the χθονὸς entry gives "down upon the ground", but its ὑπό reading "beneath the earth" and the κατά entry
  (+ gen. "down into") together cover the units' "beneath the earth"; left.
- φανείῃ (known form, "aor. pass. subj. … with εὖτ’ ἄν"): the parse is right (the unit note was wrong, above); "with εὖτ’
  ἄν" is a pin, not a false parse; left.
- καιρὸς entry "due measure, right moment, proportion": a dictionary range, not the line's English; left.
- εὕει "(without fire, i.e. ages a man before his time)", ὅστ "τε marks a general fact": interpretive but true; left.
