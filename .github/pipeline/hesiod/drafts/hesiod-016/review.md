# hesiod-016 (WD 504–608) — review

## SOURCE CORRECTION PROPOSED

**WD 547: add the high stop `·` (U+00B7) at the end of the line, after πεσόντος.**
Source now: `ψυχρὴ γάρ τ’ ἠὼς πέλεται Βορέαο πεσόντος` → proposed: `ψυχρὴ γάρ τ’ ἠὼς πέλεται Βορέαο πεσόντος·`

Why this is a dropped mark (README rule 5) and not a run-on the editor meant:
- 548 begins ἠώιος δ’ …. δ’ is postpositive, so ἠώιος is the first word of the new clause and cannot be taken with what
  precedes; 547 is a complete clause (ψυχρὴ … πέλεται with its genitive absolute). Two main clauses meet at the line-end.
- The edition's own practice, counted over the whole archive (Th. and WD): where the next line's second word is δ’/δέ, the
  line ends with a mark 349 times (`.` 222, `·` 67, `,` 59, the dash at Th. 599 once). Only two lines have none: WD 547
  and WD 150 (see "Noted outside this part", below). The edition does not run a clause into a following δ’-clause.
- Which mark: the archive gives no other witness for this line. `·` is proposed because the edition uses it where a δ’-clause
  continues a γάρ-explanation inside one run of advice (WD 101 πλείη δὲ θάλασσα· / νοῦσοι δ’ …; WD 424, 453), and because
  549 itself ends in `·`. A full stop would make no difference to the cut or to the English.
- Done in the draft: the old unit 547–549 is split into 547 (alone) and 548–549, each `t` still exactly the present source
  text. When the coordinator adds the mark, only the 547 `t` changes (`πεσόντος` → `πεσόντος·`); `l` already ends in ";".
  The 547–549 note's sentence "The edition prints no mark after πεσόντος …" is removed, since a rule-5 correction is
  recorded in LOG.md, not in a note. Re-pin the part's `sha256` in `parts.json` after the fix. misprints.md is updated.

## Pass 1

Checked: every grammatical label and every claim about where a word stands, in all 53 drafted notes, against its line;
every cross-reference against the published hesiod-, iliad- and odyssey- files by script, and against the archived
edition for lines not yet published (WD 7, 383, 384, 387, 417, 423, 452, 466, 475, 479, 491, 493, 500, 501, 502, 609;
Th. 5, 129–130, 175, 180, 332, 422, 703, 980; Il. 1.475, 2.219, 2.530, 2.779, 3.24, 3.151, 3.375, 4.122, 4.137, 4.390,
5.749, 5.751, 6.511, 7.235, 9.122, 9.610, 10.265, 10.360, 10.575, 11.678, 11.726, 12.460, 13.557, 14.123–124, 14.394,
18.486, 19.398, 20.154, 21.417, 24.30; Od. 6.3, 6.86, 6.96, 7.99, 10.54, 10.283, 12.183, 12.401, 13.109, 14.253,
19.202, 19.242, 19.519, 23.189). All stand where the notes put them, with the English claimed, except those listed below.
Also checked: Greek → `l` word by word; `l` ↔ `i`; `i` against remembered published English, Evelyn-White's above all
(rebuilt from the grammar, nothing opened); house renderings in the Iliad, Odyssey and Hesiod tables, by grep; the
paragraph flags (`p` at 504, 536, 564, 571, 582, 597 = the packet's ¶, nowhere else); quotation marks (none, rightly:
ὥς σε κελεύω 536 and κέλομαι 603 are the poet's own voice, and hesiod-015 closes its last quotation); the comma cuts
(504, 584, 589, 594: each in a period of more than four lines, as the Odyssey rule allows). 607 (packet flag) was scanned by
hand; 517, 518 and 547 were scanned as well and are regular. A script checked that the `t` values, joined, are exactly the
draft's, that every `l` has the line count of its `t`, that `title`/`titleEn`/`part` are unchanged, that no `l`/`i`/`n`
has a straight quote, and that every note is 20–130 words. 54 units now (one split); 52 fields changed in 39 of the 52 unsplit
units, plus the two new units and `about`.

### Changes

| line | field | severity | what was wrong | what was done |
|---|---|---|---|---|
| 547–549 | split; l, i, n | major | The edition plainly prints a mark after πεσόντος (see above); the draft kept one unit over two main clauses and said in the note that the edition prints no mark | Split into 547 and 548–549 (`t` untouched). 547: `l` "For cold is the dawn when the north wind has fallen;", `i` "For dawn comes cold after the north wind has fallen;" (the draft's "For the dawn is cold once the north wind has fallen" was a published version's clause in frame), new note with ἄνεμος πέσε "the wind fell" (Od. 19.202) for the two senses of πίπτω. 548: `l` "… a wheat-bearing mist is stretched over the works of the blessed;" (τέταται "is stretched", the house τείνω, Th. 638), `i` "and at dawn, from the starry heaven down to the earth, a wheat-bearing mist lies stretched over the works of the blessed;" (the draft's "at dawn a … mist spreads from the starry heaven over the earth, over the …" followed a published sentence clause by clause), note adds Il. 14.123–124 ἄρουραι πυροφόροι "wheat-bearing fields" |
| 516 (goat) | n | major | "here διά takes the accusative, which … is unusual (515 and 517 have the genitive)": 517 has no διά and no genitive (πώεα is accusative) | "(514, 515 and 519 have the genitive)" |
| 606 | n | minor | 607 is flagged UNRESOLVED and the note said nothing. By hand: βουσὶ καὶ ἡμιόνοισιν ἐπηετανόν gives — ∪ ∪ \| — ∪ ∪ \| — ∪ ∪ \| — ∪ ∪ \| ∪ before αὐτὰρ ἔπειτα, one syllable too many; it scans only with synizesis of ηε in ἐπηετανόν, which 517 does not have | Sentence added: "Line 607 has one syllable too many as transmitted: it scans only if ηε in ἐπηετανόν is run together into one syllable, as it is not at 517." |
| 553 (550 unit) | l, i, n | minor | πυκνὰ νέφεα "thick clouds": the Iliad table already has clouds, πυκινὸν νέφος "solid cloud" (5.751) and πυκινὴν νεφέλην "a solid cloud" / "a dense cloud" (16.298), and treats πυκνός as the short form of πυκινός (3.202). The draft's reason (a cloud is not a built thing) is the reason the Iliad weighed and set aside | `l` "the solid clouds", `i` "the dense clouds", note cites 5.751. new-renderings row rewritten (drafter's doubt adjudicated) |
| 567 (564 unit) | l, i, n | minor | ἀκροκνέφαιος "at the edge of dusk", with κνέφας glossed "dusk": the tables have κνέφας "darkness" and turn down "dusk" (Il. 1.475, 8.500; Od. 9.168) | "at the edge of darkness" in both layers; note "κνέφας ‘darkness’, Iliad 1.475 … at nightfall" |
| 564 | i | minor | "When Zeus has brought to an end sixty wintry days after the turning of the sun, then the star Arcturus leaves the sacred stream … and first rises …" followed a published sentence clause by clause | "Sixty wintry days after the turning of the sun, when Zeus has brought them to an end, the star Arcturus leaves the sacred stream of Oceanus and rises for the first time, shining all over, at the edge of darkness." |
| 526 | i, n | minor | `i` began lower case after the full stop of 525 ("and the sun shows him no pasture …"), and "shows him no pasture to set out for" was a published version's clause. The note's "(as δείκνυε, 502)" stood as a parallel for an imperfect, but δείκνυε at 502 is an imperative | `i` "Nor does the sun show him a pasture he could set out for;"; note "(the imperative δείκνυε at 502 is of the same -ύω verb)" |
| 536 | l, i, n | minor | ἔρυμα χροός: the note says "as the Iliad says of Menelaus’ belt (4.137)", but 4.137 is the μίτρη, which the Iliad ships as "belly-guard", with `l` "protection for his skin"; the draft's `l` "a protection of the skin" left the shipped wording. `i` "Then, as I bid you, put on a protection for your skin" kept a published frame | note "belly-guard"; `l` "And then put on a protection for your skin, as I bid you,"; `i` "At that time put on a protection for your skin, as I bid you: a soft cloak and a bordered tunic;"; new-renderings row updated |
| 533, 557 | n | minor | "ἀλευόμενοι ‘avoiding’ (504)" and "the verb of 504 and 535": ἀλεύασθαι stands in line 505 | "(505)", "the verb of 505 and 535" |
| 529 | n | minor | "βησσήεντα ‘full of glens’ (Th. 129)": the word is in Th. 130 (the published unit begins at 129; the hesiod-002 table row says Th. 130) | "(Th. 130)" |
| 550 | n | minor | "(ἀήρ is masculine)": in Homer ἀήρ is mostly feminine; here it is masculine, as the participles show | "ἀήρ is masculine here, as ἀρυσάμενος and ἀρθείς show, though in Homer it is mostly feminine" |
| 550 | i | minor | "drawn up from ever-flowing rivers and lifted high above the earth by …, sometimes falls as rain towards evening and sometimes …" followed a published sentence clause by clause | "It draws its water from the ever-flowing rivers and, lifted high above the earth by the storm-blast of the wind, at one time rains towards evening and at another blows, while the Thracian north wind throws the dense clouds into confusion." |
| 597 | n | minor | "Ὠαρίων being the epic form of Ὠρίων": the Iliad prints Ὠρίωνος in the same formula (18.486), so "the epic form" misleads | "Ὠαρίων being an older form of the name (the Iliad prints Ὠρίωνος)" |
| 568 | n | minor | ὀρθογόη was derived from ὄρθρος as a fact; new-renderings itself names ὀρθός as the other derivation | "; some take the first part from ὀρθός, ‘shrill’." |
| 522 | n | minor | The note did not say that τε joins λοεσσαμένη … καταλέξεται to the relative clause of 520, which is what makes a subjunctive without ἄν possible there; the `l` reads as a new sentence | Sentence added at the head: "τε joins this to the relative clause begun by ἥτε (520), so the girl is still the subject." |
| 522 | i | minor | "on a wintry day, when the boneless one gnaws his own foot in his fireless house and his pitiful haunts" was a published version's clause | "…, on a wintry day, the day when the boneless one gnaws at his own foot, both in his fireless house and in his pitiful haunts." |
| 504 | i, n | minor | "evil days, every one of them fit to flay an ox" had a published version's frame ("… fit to skin an ox") | `i` "And the month of Lenaion, its evil days, ox-flaying every one of them: avoid it,"; the note says the English keeps the compound; new-renderings row updated |
| 505 | i | minor | "blows upon the broad sea and stirs it up" was a published version's clause | "… the wind that comes through horse-rearing Thrace and, blowing on the broad sea, stirs it;" (ὀρίνω "stir", the Iliad table) |
| 509 | i | minor | "It falls on many high-crowned oaks and thick firs … and brings them …, and then the whole … forest roars" had a published sentence's frame | "Many high-crowned oaks and thick firs in the glens of the mountain it falls upon and brings close to the earth that feeds so many, and then the whole numberless forest roars." |
| 515 | i | minor | "It goes right through an ox’s hide" was a published version's clause | "Through the hide of an ox it passes too, and the hide does not hold it back;" |
| 519 | i | minor | "Nor does it blow through the soft-skinned maiden who stays indoors beside her dear mother" was a published version's clause with one word changed | "Nor does it blow its way through a soft-skinned maiden, one who remains inside the house at her dear mother’s side and does not yet know the works of Aphrodite rich in gold;" |
| 531 | i | minor | "all of them have this one care" was a published version's words | "and in the wits of all of them this is what matters: how, as they look for shelter, they may find solid hiding-places and a rocky hollow;" |
| 533 | i | minor | "whose back is broken and whose head looks down at the ground, like him they …" was a published version's clause | "Then they are like a three-footed mortal with a broken back and a head that looks to the ground; like him they go to and fro, avoiding the white snow." |
| 539 | i | minor | "so that your hair keeps still and does not bristle … all over your body" followed a published purpose clause | "Wrap this round you, for your hairs to lie quiet instead of rising upright and bristling all over your body." |
| 541 | i | minor | "bind well-fitting sandals of the hide of an ox …, lining them inside with felt" had a published sentence's frame | "Round your feet bind sandals that fit, made from an ox killed by force, and pack them inside with felt." (πυκάσσας as `l` "packed") |
| 543 | i | minor | "And when the cold comes in its season, stitch together the skins of first-born kids with the sinew of an ox" was a published sentence's frame | "Take the skins of first-born kids, when the cold comes in its season, and stitch them together with the sinew of an ox, so that …" |
| 545 | i | minor | "on your head wear an … felt cap" was a published version's clause | "and keep an artfully fashioned felt cap up on your head, so that the rain does not wet your ears through;" |
| 554 | l, i, n | minor (l: style) | `l` "darkness-filled": the tables give -όεις adjectives "full of" (στονόεις, ἱμερόεις, μητιόεις); "-filled" was made for ζοφερός, an -ερός word. `i` "… never wraps you round from heaven, soaks your skin and drenches your clothes" followed a published sentence | `l` "a cloud full of darkness"; `i` "Be ahead of it, with your work done, and go home, for fear that a cloud full of darkness from heaven may some day cover you over, leave your skin dripping and drench your clothes."; note: "an -όεις adjective, not in Homer" |
| 557 (μεὶς) | i | minor | "for this is the hardest month, the month of winter, hard on the flocks and hard on men" was a published sentence nearly word for word | "for no month is harder than this one: a winter month, hard on the flocks, hard on men." |
| 559 | i | minor | "At that season let the oxen have half their ration, but the man more" was a published sentence's frame | "Then give the oxen half, and let more of the ration go to the man;" |
| 561 | i | minor | "until the year is complete, until earth, the mother of all, brings forth again her fruits" followed a published sentence | "Keep watch on these things to the year’s end and balance the nights and the days, until earth, the mother of all, once more brings in her fruit of every kind together." |
| 570 | i | minor | "Prune your vines before she comes" was a published version's clause | "Be beforehand with her and prune your vines;" |
| 571 | i | minor | "climbs up the plants from the ground" was a published version's clause | "But when the house-carrier leaves the ground and climbs the plants, fleeing the Pleiades, the digging of vines is over;" |
| 574 | i | minor | "keep away from shady seats and from lying in bed till dawn in the harvest season, when the sun …" followed a published sentence | "and at harvest-time, when the sun shrivels the skin, keep away from shady seats and from lying in bed till dawn." |
| 576 | i | minor | "make haste and bring the crop home, getting up at daybreak" followed a published sentence | "That is the time to hurry and carry the crop home, up at daybreak, so that your livelihood may be ample." |
| 578 | i | minor | "dawn, whose appearing sets many men on their way and puts the yoke on many oxen" followed a published clause | "… dawn, who at her appearing starts many men on their way and lays the yoke on many oxen." |
| 582 | i | minor | "sits on a tree and pours down its clear song again and again from under its wings, in the season of wearying summer" followed a published sentence | "But when the golden thistle blossoms and the sounding cicada, perched on a tree, pours its clear song down again and again from beneath its wings, at the time of wearying summer," |
| 585 | i | minor | "goats are at their fattest …, since Sirius parches their heads and knees, and their skin is dry with the heat" followed a published sentence | "that is when goats are at their fattest and wine at its best, when women are most lustful and men at their weakest, because Sirius parches heads and knees and the heat leaves the skin dry;" |
| 588 | i | minor | "but at that time let there be the shade of a rock and …" had a published sentence's frame | "but by that time let there be shade under a rock, and Bibline wine," |
| 592 | i | minor | "drink the wine …, sitting in the shade with your heart sated with food, your face turned towards the fresh west wind" followed a published sentence | "and afterwards drink the wine that has the look of fire as you sit in the shade, your heart sated with food, your face turned to meet the fresh west wind," |
| 600 (μέτρῳ) | i | minor | "Measure it, and take good care of it in vessels" had a published sentence's frame | "And take good care of it in vessels, by measure;" |
| 600 (αὐτὰρ ἐπήν) | i | minor | "And when you have laid up all your livelihood within the house, …, I urge you to … and to look for a hired woman with no children" followed a published sentence clause by clause | "Once all your livelihood is laid up ready within the house, find yourself, I urge you, a hired man who has no house of his own, and seek out a childless hired woman;" |
| 606 | i | minor | "And bring in fodder and litter, so that your oxen and mules may have …" had a published sentence's frame | "Bring in fodder, and litter too, so that you have a never-failing supply for oxen and mules." |
| 607 | i | minor | "unyoke your pair of oxen" was a published version's words exactly | "And after that, refresh the knees of your servants and take the yoke off the two oxen." |
| 518, 597 | n | style | τροχαλός (518, "running") and ἐυτρόχαλος (599, "well-rounded") are given different English and each note gives the other derivation, but neither pointed to the other | 518: "ἐυτρόχαλος (599) is built on the same stem."; 597: "on the stem of τροχαλός (518)" |
| — | about | style | "a soft cloak and a long tunic": the unit renders τερμιόεις "bordered", and "long" decides the uncertain sense | "a soft cloak and a bordered tunic" |

Counts: major 2; minor 42; style 3 (the 554 `l` change counted under style).

### The drafter's doubts, adjudicated

- **σθένος Ὠαρίωνος (598) "the strength of Orion"**: kept. It is the Homeric formula, shipped in the Iliad as "the
  strength of Orion" (18.486), and the Iliad table gives σθένος + name "the strength of" (σθένος Ἰδομενῆος, 13.248). The
  Hesiod "power" for σθένος (WD 61–62, Th. 384 row) is for the bare noun; a formula takes its shipped English.
- **πυκνὰ νέφεα (553) "thick"**: changed to "solid" / "dense" (above).
- **τροχαλός (518) "running" · ἐυτρόχαλος (599) "well-rounded"**: kept. Two words; τροχαλός "running" is the plain sense of
  τρέχω, ἐυτρόχαλος of a threshing-floor is most often explained from τροχός; each note gives the other reading, and they now
  point to each other. Making them match would decide two cruxes at once.
- **θῆτ’ ἄοικον ποιεῖσθαι (602)**: kept. `l` "a hired man without a house to make" keeps both readings open (take on a
  houseless man / make your man houseless); `i` takes the first, and the note gives the second.
- **βουδόρα (504), ἰσοῦσθαι (562), ἀμολγαίη (590)**: the uncertainty statements are true and sufficient; kept. At 562 a
  passive reading of ἰσοῦσθαι was considered and refused: ταῦτα φυλασσόμενος needs a command infinitive, and ἰσοῦσθαι is the
  only one.
- **Βορέαο πεσόντος (547)**: kept "fallen"; the note now cites the Odyssey's ἄνεμος πέσε "the wind fell" / "dropped"
  (19.202), the Homeric use, and still leaves the sense open; English "fallen" carries the same ambiguity.
- **ἄπυρος (525) "fireless"**: kept. The tables' "unfired" is of a vessel never set on the fire (Il. 9.122, 23.267); of a
  dwelling it would mean unbaked. The note gives the Iliad's word.
- **σκοτόεν (555) "darkness-filled"**: `l` changed to "full of darkness" (above); `i` already had it.

### Considered and refused

- Capital letters in `i`/`l` after a unit ending in ";" (509, 533, 539, 547, 550, 600, 604): the edition's `·` often ends a
  sentence, and the published parts begin a new English sentence with a capital there; left.
- 508 note "agreeing with the nearer": γαῖα does stand next to the verb; true, if slight; left.
- 590 note "when it is richest" (milk of goats going dry): an inference, but stated as the reason for the choice, not as a
  fact about the word; left.
- 504 cut at the comma after ἀλεύασθαι: the period runs 504–508 (five lines), so the Odyssey rule allows it; left.
- 512 `i` "even those whose skin is …" and 513 "shaggy-breasted though they are": forced by τῶν καὶ … and περ with the
  participle; the rest of each sentence differs from any published wording; left.
- 527 `i` "the land and city of the dark men": the Odyssey's shipped `i` for δῆμόν τε πόλιν τε (6.3); left.
- 538, 590, 595, 597, 603, 604 `i`: checked against remembered wording; no echo beyond what single Greek words force; left.
- 547 a full stop instead of `·`: equally possible on the archive's evidence; `·` proposed for the reasons above. Either
  gives the same cut and the same English.

### Noted outside this part (not acted on)

- WD 150 (published, hesiod-012) ends χάλκεοι δέ τε οἶκοι with no mark before χαλκῷ δ’ εἰργάζοντο, the one other line in
  the archive where a δ’-clause follows without a mark. Two coordinate clauses meet there too; the coordinator may wish to
  record it in QUESTIONS.md under README rule 5. Nothing in this part depends on it.

## Pass 2

I read `units.json` in full after pass 1 and the 547 source fix. I checked again every grammatical label, every claim
about where a word stands, and every cross-reference. Homeric and Hesiodic references were checked by script against the
published files and the archived edition, including every reference pass 1 added. I also checked Greek → `l` → `i`,
remembered English, the house renderings, the split at 547/548, and the 606/607 metre sentence. The split is sound.
The 547 `t` ends πεσόντος·, its `l`/`i` end ";", and 548 opens with lower-case "and". 547 scans regularly. The 606 note on
607 is right: the line has 18 syllables as printed and needs 17. With ηε run together in ἐπηετανόν, the line scans
— ∪ ∪ | — ∪ ∪ | — ∪ ∪ | — ∪ ∪ | — ∪ ∪ | — —, with the ο of -νόν short because its ν carries over to αὐτάρ. 517 scans the
word with five syllables.

I then checked every `gloss.json` entry against each line where the form occurs and against how the units take it:
all 180 novel entries and every `__broaden__`, and the 355 known forms for whether their existing entries cover this part.
A script confirmed the following after the edits:
- every `t` and every field other than `l`/`i`/`n` is unchanged;
- every `l` keeps its `t`'s line count, and every note is 20–130 words;
- there are no straight quotes;
- the novel keys are exactly the `novel-forms.json` set (180);
- every novel entry is under 230 characters and has no "here" and no line number;
- every broaden is the `known-forms.json` entry whole, then " · ", then the new reading (44 in all).

### Changes — units.json

| line | field | severity | what was wrong | what was done |
|---|---|---|---|---|
| 526 | n | major | "δείκνυ …, an unaugmented imperfect of δείκνυμι in the -ύω form (the imperative δείκνυε at 502 is of the same -ύω verb)": δείκνυ has the athematic ending of δείκνυμι (Attic ἐδείκνυ). The thematic -ύω imperfect would be δείκνυε, which is the form of 502 | "an unaugmented imperfect of δείκνυμι with the athematic ending (Attic ἐδείκνυ; the imperative δείκνυε at 502 is formed as if from δεικνύω)" |
| 548 | n | minor | "ἄρουραι πυροφόροι (14.123–124)": in the published Iliad ἄρουραι ends 14.122 and πυροφόροι begins 14.123 (14.124 is πρόβατ’, cited correctly at 557). Pass 1 added the reference | "(14.122–123)" |
| 538 | n | minor | "κρόκη ‘weft’ … (κρόκα, accusative)": κρόκα is not an accusative of κρόκη (that is κρόκην). It belongs to the by-form κρόξ | "(κρόκα is the accusative of its by-form κρόξ)" |
| 550 | n | minor | "αἰεναόντων ‘ever-flowing’ (ἀέναος, …)" gave the adjective as the source of a participle | "participle of ἀενάω, the verb beside the adjective ἀέναος (595), as the Odyssey’s ὕδατ’ ἀενάοντα (13.109)" |
| 536 | n | style | the note glossed ἔρυμα χροός "a protection of the skin", while pass 1 changed `l` (and the Iliad ships) "protection for … skin" | "‘a protection for the skin’" |

Counts, units.json: major 1 · minor 3 · style 1 (5 notes in 5 units). `l` and `i` were not changed.

### Changes — gloss.json

| form | severity | what was wrong | what was done |
|---|---|---|---|
| δασυστέρνων | major | "in a genitive absolute with ἐόντων": τῶν … δασυστέρνων περ ἐόντων is the genitive governed by διάησι "blows through", as the 513 note and `l` take it | "genitive after διάησι ’blows through’, with ἐόντων and περ: ’shaggy-breasted though they are’" |
| δείκνυ | major | "from a -ύω form (= Attic ἐδείκνυ)": the parse contradicts its own Attic equivalent. The form is athematic (see the 526 row above) | "unaugmented, athematic (= Attic ἐδείκνυ)" |
| πάντα (broaden) | major | "neut. nom. pl., in apposition": βουδόρα πάντα is in apposition with κάκ’ ἤματα and μῆνα, so it is accusative, as the glosser's own κάκ and ἤματα broadens say. The example "’every one fit to flay an ox’" also kept the frame pass 1 removed from 504 `i` | "neut. acc. pl., …: ’every one’ (βουδόρα πάντα ’ox-flaying every one’)" |
| κρόκα | minor | lemma κρόκη with "acc. sg. κρόκα (also κρόξ)": κρόκα is the accusative of κρόξ | "κρόξ (= κρόκη) — …; fem. acc. sg. (Attic κρόκην, from κρόκη)" |
| ἀκροκνέφαιος | minor | "at the edge of dusk": pass 1 changed the units to "darkness", following the tables' κνέφας "darkness" (they turn down "dusk") | "at the edge of darkness, at nightfall (ἄκρος + κνέφας ’darkness’)" |
| ὠαρίωνος | minor | "epic Ὠαρίων (= Attic Ὠρίων)": the Iliad prints Ὠρίωνος in the same formula, so "epic" misleads (the reason pass 1 changed the 597 note) | "an older form of the name (= Ὠρίων, as Homer and Attic)" |
| μάζα | minor | "(epic μάζα)": the accent is the edition's, not an epic form. Scansion cannot tell them apart before ζ | "printed μάζα (Attic μᾶζα)" |
| τὤμισυ | minor | "(the article as pronoun + ἥμισυ)": in τὸ ἥμισυ the article goes with its noun ("the half"). It is not a pronoun | "(the article + ἥμισυ)" |
| ἔριθον, ἔριθος | minor | "here a woman": "here" is barred in entries | "hired worker (of a woman: hired woman)" |
| ἀμφιβάλῃ | minor | a genuine homograph (aor. subj. 2 sg. mid. = 3 sg. act.) given only one reading. The 543 note says "is taken as" | 2 sg. mid. "(= ἀμφιβάληαι)" kept first · "also aor. subj. 3 sg. act.: ’(he) may throw round’" |
| ποιεῖσθαι | minor | gave only "take on", but the 600 note and `l` keep the second reading open ("turn your hired man out of the house") | adds "or with a predicate: ’to make (someone) houseless’, turn out" |
| ζυγὰ (broaden) | minor | "also ζυγόν — yoke; … after ἐπί with τίθησιν … ’puts to the yoke’" repeated the lemma. ζυγά is the object of ἐπὶ … τίθησιν in tmesis, and "puts to the yoke" is not how `l`/`i` take it ("puts yokes" / "lays the yoke on") | "also neut. acc. pl., object of ἐπὶ … τίθησιν in tmesis: ’yokes’ (ἐπὶ ζυγὰ … τίθησιν ’puts yokes on’)" |
| 14 known forms (new broadens) | minor | the existing entries do not cover how these forms are used in this part: ἀὴρ (the entry says fem.; here masc. with ἠώιος, πυροφόρος, ὅστε), θέρεος and ἀμήτου (gen. depending on ὥρῃ; the entries give gen. of time / after ἄρχεσθαι), μακάρων (as a noun, perhaps of men; the entry says epithet of gods), ἔργοις (tilled fields), ἰδυῖα ("knowing" + acc.; the entry says "skilled, wise"), ὁρμηθῆναι ("set out (for)"; the entry says "rush"), ἐνιαυτὸν (εἰς of the limit; the entry says duration), τετελεσμένον (masc. acc. agreeing with ἐνιαυτόν; the entry has only periphrastic neut. nom.), σείριος (alone as a name; the entry says adj. with ἀστήρ), ἡμιόνοισιν (dat. of the one who has, with βουσί, whose broaden says so), σίτου (gen. after φείδεο), ὄφρα and ἵνα (+ opt. after a command; the entries say after a past tense) | each broadened: old entry whole + " · also " + the reading |
| σκέπα | style | did not say that σκέπα is a short form of σκέπας | "in the short form σκέπα (= σκέπας)" |
| μυχίη | style | Attic equivalent missing (the rule for epic/Ionic forms) | "Ionic -η (= Attic μυχία)" |
| ὀρθογόη | style | gave ὄρθρος as certain. Pass 1 added the ὀρθός derivation to the 568 note | "(ὄρθρος + γόος; or from ὀρθός ’shrill’; sense not certain)" |
| τίθησιν | style | did not cover ἐπὶ … τίθησιν (581) | adds "with ἐπί in tmesis: ’puts on’" |
| μή (broaden) | style | "the negative of a participle, of a kind of beast" | "the negative of a participle of kind" |

Counts, gloss.json: major 3 · minor 22 (9 novel-entry rows covering 10 entries, the ζυγὰ broaden, and 14 new broadens,
counted one each) · style 5. In all, 15 novel entries were changed, 3 of the glosser's broadens were corrected and 14
broadens were added. There are now 180 novel entries and 44 broadens.

### new-renderings.md and misprints.md

new-renderings.md: παρθενική is cited "as the Iliad (11.39)", but the line is the Odyssey's (παρθενικαί τ’ ἀταλαί,
odyssey-051). That is corrected, and the row's `i` is now "a soft-skinned maiden", as in the unit. βησσήεις "Th. 129" is
now Th. 130, as in the 529 note after pass 1. The καρπὸς σύμμικτος `i` is now "her fruit of every kind together", as in
the unit. misprints.md: the δείκνυ line is corrected as in the 526 row. The 547 entry now records that the source fix has
been applied.

### Considered and refused

- 516 note, ἲς ἀνέμου "(ἲς ‘force’, Th. 332)": the Iliad has the very phrase ἲς ἀνέμου (15.383). The note is not wrong,
  only less exact than it could be. Left.
- 512 note, "ὑπὸ … ἔθεντο, aorist of ὑποτίθημι" without "middle": true as it stands, and the glossary's ἔθεντο broaden
  gives the voice. Left.
- Capital or lower case at the head of `i` after a ";" unit (522 "she bathes", 548 "and at dawn" beside 509, 533 and
  others with capitals): pass 1 refused this already. Left.
- `about` "Arcturus rises at dusk": the summary is not a translation layer, and the tables' refusal of "dusk" is for
  rendering κνέφας. Left.
- ἕσσασθαι "(= Attic ἐνδύσασθαι)": an Attic verb with the same meaning rather than the Attic form of ἕννυμι. It is not
  wrong as a gloss. Left.
- Known forms whose entries already cover their use here, where only the example differs: κεφαλὴν (object of ἄζει),
  μέτρῳ (dat. of manner), πρωτογόνων (with ἐρίφων for ἀρνῶν), φανῇ (after εὖτ’ ἄν for ἐπεί κε), ὦρτο ("started up"
  covers the swallow's rising), ἄρμενα, πολλὴν, γούνατα, εἴη (ὄφρα … εἴη is a purpose clause, which the entry has).
  No broaden.
- βορέου "Boreas, the North Wind" with capitals beside the units' lower-case "the north wind": the glossary's βορέαο,
  βορέω and βορέην have the same wording. Left, for consistency with the shared glossary.
