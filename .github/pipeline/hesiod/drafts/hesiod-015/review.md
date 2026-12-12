# hesiod-015 (WD 405–503) — review

## Pass 1

Checked: every grammatical label and every claim about where a word stands, in the 64 notes, against the line;
every cross-reference against the published hesiod-, iliad- and odyssey- files, and against the archived edition
(`source/hesiod-evelyn-white1914.json`) for lines not yet published (WD 32, 96, 216, 231, 301, 303, 307, 316, 317,
352, 370, 374, 380, 384, 392; WD 504, 587, 609, 618, 695–705; Th. 30, 211, 296, 564, 639; Il. 1.594, 2.309, 2.436,
2.675, 3.3–5, 4.109, 4.218, 4.316, 5.838, 9.360, 9.390, 9.457, 9.579, 11.546, 13.703, 14.347, 15.242, 16.392,
17.176, 18.542, 20.466; Od. 5.485, 9.312, 11.317, 13.32, 18.328–329, 21.178, 22.298). All were found where the notes
put them, with the English they claim, except those listed below. Also checked: Greek → `l` word by word; `l` ↔ `i`;
`i` against remembered published English, Evelyn-White's above all (rebuilt from the grammar, nothing opened); house
renderings in the Iliad, Odyssey and Hesiod tables, by grep; the paragraph flags (`p` at 405, 414, 448, 458, 465, 479,
493, 502, as the packet's ¶, and nowhere else); quotation marks and `mark`; the two doubtful breathings (473, 476)
under README rule 5b. No line is flagged in the packet; 431, 462, 473, 476 and 503 were scanned by hand and are
regular (431 needs προσαρήρεται with the short ε the note gives; 503 needs καλιάς with long ι, as at 301 and 411).
`t` was not touched. A script checked that every `t`, `ln`, `p`, `mark` and `v` is the same as before, that every
`l` has the same line count as its `t`, and that every note is 20–130 words. 51 fields changed in 35 units.

### Changes

| line | field | severity | what was wrong | what was done |
|---|---|---|---|---|
| 500 | l, i, n | major | The first line is WD 317 with ἐλπίς for αἰδώς (αἰδὼς δ’ οὐκ ἀγαθὴ κεχρημένον ἄνδρα κομίζει), published in hesiod-014 as `l` "And a shame not good takes care of the needy man," / `i` "It is no good kind of shame that takes care of a man in need". The draft did not reuse it ("And hope not good takes care of a needy man"; "Hope is no good at taking care of …"), and the note cited 317 only for κεχρημένον ἄνδρα | `l` "And a hope not good takes care of the needy man, / sitting in the place of idle talk, who has no sufficient livelihood."; `i` "It is no good kind of hope that takes care of a man in need who sits in the place where idlers talk and has no ample livelihood."; the note opens "The first line is 317 with ἐλπίς ‘hope’ in place of αἰδώς ‘shame’, and keeps its English." and cites κομίζω "take care of" (Iliad 1.594) |
| 475 | n | major | 476 αἰρεύμενον: the smooth breathing is a clear misprint under README rule 5b. The form can only be αἱρέω, and the edition prints that verb with the rough breathing everywhere else (αἱρεῖ WD 618, ἑλέσθαι 287 and 366, εἷλε 155), so it is not the edition's habit. The draft kept it and said so mid-note | The note opens "The print has αἰρεύμενον, a misprint for αἱρεύμενον, corrected here."; the parse names αἱρεύμενον and cites αἱρεῖ (618); the old sentence about the breathing is removed. `t` stays as printed; `l`/`i` are unaffected. misprints.md updated |
| 417 | n | major | "Hesiod names it again for the heat of summer (587, 609)": 609 (εὖτ’ ἂν δ’ Ὠαρίων καὶ Σείριος ἐς μέσον ἔλθῃ) is the sign for the vintage, not the heat | "Hesiod names it again at 587, for the heat of summer, and at 609, for the vintage." ("the brightest of the fixed stars" shortened to "the brightest fixed star" to keep the note within 130 words) |
| 405, 407 | i | minor | The two `i` did not join: "First of all, get a house, … (…), and to get all the gear …" is not a sentence. "First of all, get a house, a woman and an ox for the plough" was also a published version's opening | 405 `i` "Provide yourself first of all with a house, a woman and an ox to plough with (a woman you have acquired, not one you have married, one who could walk behind the oxen as well),"; 407 `i` "and make all the gear in the house ready for use, so that …". The 405 note now says "the English supplies it" for ποιήσασθαι |
| 414 | i, n | minor | "men's skin changes and grows much lighter" reads in English as a change of colour; the note says the body feels lighter. "the piercing sun … lets up from the heat" followed a published sentence's opening | `i` "When the might of the keen sun lets up from the heat that makes men sweat, … and men’s skin changes and feels much lighter;" ("keen" is the Iliad's `i` for ὀξύς at 2.440); the note gives ὀξύς "‘sharp’, ‘keen’, of its biting heat" |
| 443 | l, i, n | minor | παπταίνων "peering after" / "looking round after": the house παπταίνω is "glance about" (Iliad 11.546, 13.649). The draft's `i` "a man who would attend to his work and drive a straight furrow" was a published version's clause | `l` "no longer glancing about after those of his age"; `i` "a man to mind his work and drive a straight furrow, no longer glancing about after men of his own age, but with his heart on the work;"; note "‘glancing about’, as in the Iliad (11.546)" |
| 455 | l, n | minor | νήπιος, οὐδὲ τὸ οἶδ’ is Homer's νήπιος, οὐδὲ τὸ ᾔδη (Iliad 20.466, `l` "foolish, nor did he know this") in the present; the draft's `l` "foolish, and he does not know this" left the house wording and the note said only "as in Homer". The note also called πήξασθαι an infinitive without saying that an aorist after φησί can look back as well as forward | `l` "foolish, nor does he know this:"; the note names Iliad 20.466 and adds that the aorist infinitive "may look forward, as the English takes it, or back: that the wagon is already made" |
| 458 | l, i, n | minor | ἐφορμηθῆναι "set out" / "set to it eagerly": the house ἐφορμάομαι is "rush upon / rush at" (Iliad 6.410, 16.313), and new-renderings did not list a departure | `l` "then indeed rush to it, alike servants and yourself,"; `i` "then rush to the work, servants and yourself alike, …"; note "‘to rush at’ (the Iliad’s ἐφορμάομαι ‘rush upon’, 6.410) …; here with no object, of falling to the work" |
| 447 | n | minor | "the Iliad’s κουρότεροι, 4.316": Iliad 4.316 has the dative κουροτέροισι | "(the Iliad’s κουροτέροισι ‘the younger’, 4.316)" |
| 469 | i, n | minor | τυτθός can go with ὄπισθε ("a little way behind") as well as with δμῷος; the note gave one reading only. `i` "And let a small servant boy come behind with a mattock and make work for the birds by covering up the seed" followed a published sentence's frame | `i` "And behind you a small servant boy with a mattock should make hard work for the birds, covering the seed over;"; note adds "it can also be taken with ὄπισθε, ‘a little way behind’" |
| 473 | i, n | minor | `i` "In this way your ears of grain would nod to the ground in their fullness, if the Olympian himself should grant a good end hereafter" followed a published sentence's frame. The note gave ἁδρός with a rough breathing beside the printed ἀδροσύνῃ and said nothing of the difference | `i` "In this way, should the Olympian himself grant a good end hereafter, your ears of grain would nod to the ground in their fullness, and you would drive the cobwebs out of your vessels;"; note adds "it is found only here, and the smooth breathing the edition prints is kept" (see refused, below) |
| 413 | i | minor | "a man who puts off his work is always wrestling with ruin" was a published version's clause with one verb changed | "and a man who puts off his work wrestles with ruin all his days." |
| 417 | i | minor | "the star Sirius passes over the heads of men … only a little while by day" followed a published sentence | "for at that season the star Sirius travels only briefly by day above the heads of men reared for their death-fate, and has the benefit of more of the night;" |
| 420 | i | minor | "the wood you cut with iron is least eaten by worms" had a published sentence's frame | "then wood that iron has cut is least eaten by worms, and the trees shed their leaves to the ground and cease putting out shoots;" |
| 425 | i | minor | "you could cut a mallet off it as well" was a published version's clause | "but if it is eight feet long, you could cut off the end for a mallet as well." |
| 429 | i | minor | "for that is the strongest for ploughing with oxen, once a servant of Athena has fixed it in the share-beam … and fitted it to the pole" followed a published sentence clause by clause | "for this wood is the firmest there is for ploughing with oxen, once a servant of Athena has set it in the share-beam, drawn it close with pegs and fitted it to the pole." |
| 432 | i | minor | "And make two ploughs, working on them at home" was a published version's wording | "And have two ploughs, made with your own labour at home, one self-treed and one jointed, since that is much the better way;" |
| 435 | i | minor | "Poles of laurel or elm are the least eaten by worms" was a published sentence's frame | "Laurel or elm makes the poles that worms eat least; oak makes the share-beam, and holm-oak the plough-tree;" |
| 439 | i | minor | "They would not fight each other in the furrow and break the plough, and leave the work there" was a published sentence | "These two would not fall to fighting in the furrow, smash the plough, and leave the work there, wasted." |
| 441 | i | minor | "And let a vigorous man of forty follow them" had a published sentence's frame | "And along with them should come a vigorous man of forty, who has made his meal of a loaf broken in four, of eight morsels," |
| 445 | i | minor | "no younger man is any better than he is at scattering the seed and avoiding sowing it twice over" was a published sentence almost word for word | "no younger man can do better than he at sharing out the seed and keeping from sowing the same ground twice." |
| 452 | i | minor | "then is the time to feed up your cattle … while they are indoors" opened with a published sentence's words | "that is when to keep your cattle of crumpled horn indoors and feed them up with fodder;" |
| 453 | i | minor | "Give me a pair of oxen and a wagon" was a published version's "a yoke of oxen" with one word changed | "“Give me two oxen and a wagon”;" (as `l`) |
| 456 | i | minor | "there are a hundred timbers in a wagon, and you must take care to lay them by at home beforehand" followed a published sentence | "a wagon has a hundred timbers, and you should see to it ahead of time that they are stored at home." |
| 463 | i | minor | "Sow the fallow while the soil is still light" was a published sentence with one word left out | "And while the plough-land is still light, sow the fallow;" |
| 464 | i | minor | "a soother of children" closed a published sentence of the same shape | "Fallow wards off curses and soothes children." (`l` keeps the nouns "curse-warder", "soother") |
| 465 | i | minor | "that Demeter’s sacred meal may grow full and heavy" followed a published sentence's frame | "… that the sacred meal of Demeter may ripen full and weigh heavy," (the house "the meal of Demeter") |
| 467 | i | minor | "bring the goad down on the backs of the oxen as they strain at …" was a published version's clause | "when, gripping the top of the plough-handle, you reach the oxen’s backs with the goad as they pull at the pin of the yoke-straps." |
| 477 | i | minor | "You will come to grey spring with plenty, and you will not look to other men" ran on a published sentence | "Well supplied, you will reach grey spring and have no need to look to other men;" |
| 485 | i | minor | "this may be your remedy" was a published version's clause turned round | "But if you plough late, here is what might serve you as a remedy:" |
| 491 | i | minor | "Keep all this well in your heart" was a published sentence with one word changed | "Guard all this well in your heart;" (φυλάσσω "guard", Iliad 3.280) |
| 493 | i | minor | "when the cold keeps a man from his work" was a published clause; the house ἰσχάνω is "hold back" (Iliad 17.750), as `l` has | "when the cold holds a man back from his work" |
| 498 | i | minor | "The idle man who waits on empty hope, lacking a livelihood, gathers many evils to his heart" was a published sentence's frame, clause for clause | "Many are the evils the idle man gathers to his heart, as he waits on an empty hope and goes short of a livelihood." |
| 441 | l, n | style | δειπνήσας "having dined on": the house δειπνέω is "having eaten his meal" (Odyssey 9.312) | `l` "having made his meal of a loaf, four-broken, eight-morselled,"; `i` likewise; the note cites Odyssey 9.312 |
| 477 | l, n | style | αὐγάσεαι "will you gaze" in `l` made one English word for two Greek verbs in four lines (θηήσονται "will gaze at", 482) | `l` "nor towards others / will you look;"; the note follows |
| 412 | n | style | "the noun of μελετάω ‘attend to’ (316, 380)": 380 has the noun μελέτη, not the verb | "(316), as at 380" |
| 483 | n | style | "as in the Iliad (15.242, 17.176)": the Iliad's phrase is Διὸς νόος αἰγιόχοιο, not Ζηνός | "the Iliad’s Διὸς νόος αἰγιόχοιο (15.242, 17.176)" |

Counts: major 3 · minor 31 · style 4 (38 rows; 51 fields in 35 units). misprints.md updated (476 corrected; 473 kept,
with the reason; the speech marks accepted).

For the run (files this pass does not touch): new-renderings.md should be brought in line — μένος ὀξέος ἠελίοιο `i`
"the might of the keen sun" (not "piercing"); ἀλεξιάρη · εὐκηλήτειρα `i` now verbs ("wards off curses", "soothes
children"); ἐλπὶς οὐκ ἀγαθή (WD 500) `i` "no good kind of hope", not new: WD 317's αἰδὼς δ’ οὐκ ἀγαθή. The misprint at
476 goes into QUESTIONS.md as the earlier Hesiod ones did, and the glossary key αἰρεύμενον should say what it stands
for.

### Flags from the drafter, judged

- **476 αἰρεύμενον.** Corrected (above). The edition's own habit is the rough breathing on this verb.
- **473 ἀδροσύνῃ.** Kept as printed. The noun occurs only here, the edition prints no other word of the ἁδρός
  family, and the breathing of a word known from one place cannot be called a slip with certainty: under rule 5b a
  doubtful reading stays as printed, and the note says so.
- **Speech marks at 453, 454, 503.** Accepted. hesiod-011 (Zeus, WD 54–58) and hesiod-013 (the hawk, WD 207–211)
  put direct words in “ ” with a `mark` on the first unit, and those are the only marks in hesiod-011 to -014; the three short speeches here are direct words (an imperative to a neighbour, his reply, and a command to
  the servants in the second person plural), so they take the same treatment. Each is a one-unit speech, opening “
  and closing ” in both layers, with its `mark`. 454 is the weakest (πάρα ἔργα βόεσσιν could be the poet's reason),
  and its note gives both readings. Neighbours: hesiod-014 ends with no open quotation, and 504 begins a new period.
- **406 unbracketed.** Confirmed against the archive; the note says so.
- **431 προσαρήρεται as a short-vowel subjunctive.** Kept; the scansion needs the short ε, and the note says "taken
  as".

### Considered and refused

- 410 `i` "do not put things off till tomorrow or the day after": "put off till tomorrow" is the English idiom and
  the Greek's own words; no published sentence's frame beyond that. Kept.
- 423, 426 `i` (the measures), 448 `i` "take heed when you hear the voice of the crane", 450 `i`, 458 `i` "so that
  your plough-lands may be full", 471–472 `l`/`i` "good management is best … bad management worst", 479 `i` "you will
  reap sitting down", 486 `i` (the cuckoo): these share words with a published version only because the Greek allows
  no other plain English, and the frame follows the Greek order. Kept.
- 471 ἐυθημοσύνη "good management": the new-renderings choice; "order" would merge it with κόσμος. Kept.
- 483 `l` "men liable to death" against the Iliad's 5.402 `l` "subject to death": the Iliad's own 10.440 row and
  the published Th. 903 (hesiod-009, καταθνητοῖσι βροτοῖσι "mortals liable to death") use "liable to death" in `l`.
  Kept.
- 414 note "Lines 414–422 are one sentence" although the edition prints a stop after 421: τῆμος at 422 answers ἦμος
  as 420 does, and the note says so. Kept.
- 488 ὕοι "optative of wish": the optative could also be read as a condition without εἰ; the note's reading is the
  plain one and `l`/`i` follow it. Kept.
- 420/435 `i` "least eaten by worms" for both ἀδηκτοτάτη and ἀκιώτατοι: the new-renderings row keeps `l` apart and
  `i` the same, with a reason. Kept.
- 451 `i` "it bites the heart of the man who has no oxen": `l` and `i` follow δάκνω; a published version has another
  verb. Kept.
- 464 `l` "curse-warder … soother": literal nouns for nouns; only `i` was changed. Kept.
- 405 note, Aristotle Politics 1252b quoting 405 alone: true, and the note says what the edition prints. Kept.
- 493 χάλκειος θῶκος "the bronze-worker’s seat", against the table's θῶκος "council-seat": the departure is listed
  in new-renderings with its reason, and the note gives it. Kept.
- 503 `l` "make yourselves granaries": ποιεῖσθε is middle, and καλιή is "granary" at 301, 307, 374, 411. Kept.

## Pass 2

I re-read `units.json` in full after the pass-1 changes. I checked the note labels again, Greek → `l`, `l` ↔ `i`, and
remembered English, and I looked for anything the pass-1 edits had broken. Nothing was broken: 405 and 407 `i` join as
one sentence; 500 keeps 317's English line for line; the 475 note opens with the misprint sentence; 455 and 458 match the
house wording they cite. Five fields in four units were changed (below). `t`, `ln`, `p`, `mark` and `v` were not touched; a script
confirmed it, and confirmed that every `l` has its `t`'s line count and every note is 20–130 words.

I then checked `gloss.json`. Every novel-form parse was checked against each line where the form occurs, and every entry
against the format rules (under 230 characters, typographic ’ only, no line numbers, no "here"). For each `__broaden__`
entry a script confirmed that it is the old `hesiod-glossary.json` entry whole, then " · ", then the new reading. All 27
of the glosser's broadens passed that check. I also checked the 335 known forms against their use in this part and added
19 broadens the glosser had missed. Both checks were run again on the final file: 173 novel entries (keys = the novel
forms) and 46 broadens pass.

### Changes — units.json

| line | field | severity | what was wrong | what was done |
|---|---|---|---|---|
| 434 | n | major | "ἄξαις …, the Aeolic form of the aorist optative of ἄγνυμι (= ἄξειας)" has it the wrong way round. The forms in -ειας, -ειε, -ειαν are the ones called "Aeolic", and Homer mostly uses them. -αις is the other ending | "aorist optative of ἄγνυμι with the ending -αις, where Homer mostly has -ειας (as ἐλάσειας, 475)" |
| 479 | n | minor | "χθόνα δῖαν …, the Homeric formula (Iliad 14.347)": 14.347 has the nominative χθὼν δῖα. The accusative is published at Iliad 24.532 (ἐπὶ χθόνα δῖαν, "over the heavenly earth") | "as the Iliad’s ἐπὶ χθόνα δῖαν (24.532)" |
| 491 | l, n | style | `l` "keep all things well" disagreed with the pass-1 `i` "Guard", which follows the house φυλάσσω "guard" (Iliad 3.280) | `l` "And in your heart guard all things well;"; the note gives "‘guard, keep’" |
| 503 | n | style | ἐσσεῖται was described only as a form "also found in Doric". It is Homeric (Iliad 2.393, 13.317), and the Hesiod conventions ask notes to say when a form is not Homeric | "a future of εἰμί, as in the Iliad (2.393), with the -εῖται ending also found in Doric (Attic ἔσται)" |

### Changes — gloss.json

| form | severity | what was wrong | what was done |
|---|---|---|---|
| μεσάβων | major | "in a genitive absolute": the participle ἑλκόντων agrees with βοῶν, and μεσάβων depends on ἔνδρυον ("the pin of the yoke-straps"), as the 467 note and `l` take it | "with ἔνδρυον: ’(the pin) of the yoke-straps’" |
| αἰρεύμενον | minor | the key did not say that it stands for a misprint (README rule 5b; pass 1) | "misprint for αἱρεύμενον: αἱρέω — …", the format of the earlier misprint keys (εὐρυνομη, ἡφαιστου); "Ionic -εύ- for -εό- (= Attic αἱρούμενον)" |
| αἰτῇς, ἀρνῆται, τητᾷ, παραμείβηται, πιέζῃς; μινύθῃ (broaden) | minor | "in a fear clause after μή": 408–409 and 496–497 have no verb of fearing. The μή-clause gives the purpose of 407 and 493–495 ("lest", as the notes say) | "in a negative purpose clause after μή" |
| βάλοιο, τάμοιο | minor | the tmesis was not mentioned (ἐπὶ … βάλοιο, ἀπὸ … τάμοιο), although the notes give it | "with ἐπί in tmesis (= ἐπιβάλοιο)"; "with ἀπό in tmesis (= ἀποτάμοιο)" |
| δμῷος | minor | "used of a carpenter" applies only to 430. At 470 the δμῷος is the slave boy | "of a craftsman (’a servant of Athena’) or of a farm slave" |
| κενεὴν | minor | "(= Attic κενός)" gave the masculine nominative for a feminine accusative | "epic and Ionic κενεός (= Attic κενήν)" |
| λέσχῃ, μακέλην, ἀδροσύνῃ | minor | "Ionic -ῃ / -η" were false dialect labels: Attic keeps η after σχ, λ and ν. λέσχῃ also had "’in the lounge’", against `l`/`i` "the place of idle talk" | labels removed; λέσχῃ "after ἐν: ’in the place of idle talk’"; ἀδροσύνῃ adds "printed with a smooth breathing" (pass 1 keeps the print) |
| πρῳηρότῃ | minor | lemma accented πρῳηροτής: the dative πρῳηρότῃ and its pair ὀψαρότης need πρῳηρότης | "πρῳηρότης"; "with ἰσοφαρίζοι" in place of "object of" |
| ἀγγέων | minor | "(= Attic ἄγγων)": the Attic genitive plural is ἀγγῶν | "(= Attic ἀγγῶν)" |
| ἀρόων | minor | "contracted-epic -όων": ἀρόων is the open form | "uncontracted (= Attic ἀρῶν)" |
| ἰδαλίμου | minor | lemma ἰδαλίμος | ἰδάλιμος |
| ἱστοβοῆες, ἱστοβοῆι | minor | epic forms whose Attic equivalent was not given | "epic -ῆες (= Attic ἱστοβοεῖς)"; "epic -ῆι (= Attic ἱστοβοεῖ)" |
| προσελέξατο | minor | the gnomic aorist and the second reading that the 498 note gives ("says to his heart") were both missing | "aor. 3 sg. mid., gnomic …: ’gathers to’; or from λέγω ’say’: ’says to’" |
| ἔνηφιν | minor | stated the meaning "the day after tomorrow" as certain; the 410 note says it is not | "(the usual explanation, not certain); with the old ending -φιν" |
| ἀρότοιο (broaden) | minor | new reading "dependent on σῆμα after ὥρην" is garbled: at 460 the genitive depends on ὥρην | "dependent on ὥρην: ’(season) of ploughing’" |
| ἐφορμηθῆναι (broaden) | minor | new reading "’set to, rouse yourselves to a task’" is the draft's English, which pass 1 replaced with the house "rush" | "with no object: ’rush to (the work)’" |
| 19 known forms (new broadens) | minor | the existing entries do not cover how these forms are used in this part: ἱερὸν (fem., two endings, with ἀκτήν; the entry says masc.), χάλκειον (masc. with θῶκον; the entry says neut.), δούρατ (nom. pl., "timbers"), ἐόντος (attributive with βιότου; gen. abs. with θέρευς), ἑλκόντων (agreeing with βοῶν, not a gen. abs.), ἀρίστω (predicate with τώ, of oxen), νεώτερος (with ἄλλος, not predicate), φράζεσθαι (inf. as imperative), ἀντία (no genitive), ἀπανήνασθαι (with ῥηίδιον), ἄτῃσι (with παλαίει), καταμάρψῃ (after μή, no κεν), μηκέτι (with a participle), ἀράχνια (acc. object), δῖαν (of the earth), οἶκον (plain object), ἕποιτο (relative clause of kind, 406), μὴ (relative clause + opt., 501), πὰρ (preverb in tmesis with ἴθι) | each broadened: old entry whole + " · also " + the reading |
| αὐγάσεαι | style | "gaze at … ’you will gaze’" against the pass-1 `l` "look" (kept apart from θηήσονται "gaze at") | "look, look at … ’you will look’" |
| δείκνυε | style | did not say what its sister δεικνύει says | "formed as if from δεικνύω" |
| καλιὴν, καλιάς | style | lemma καλιά, where the glossary's καλιήν/καλιαί have καλιή | "καλιή — hut, shed, store-house (granary)", as the existing entries |
| ἀμάξης, ἀμάξῃ | style | lemma ἅμαξα with the Attic rough breathing, beside the glossary's ἄμαξαν "ἄμαξα" and the edition's smooth breathing | "ἄμαξα (Attic ἅμαξα)" |
| ὀξέος | style | "sharp, piercing" against `l` "sharp" and the pass-1 `i` "keen" | "sharp, keen" |
| ἀλεξιάρη | style | glossed as a participle ("warding off") though `l` and the note take it as a noun | "one who wards off curse or ruin … ’a curse-warder’" |
| ἐυθημοσύνη | style | lemma εὐθημοσύνη with no word on the printed ἐυ- | "εὐθημοσύνη (epic ἐυ-)" |
| μεμνημένος (broaden) | style | example English "’mindful of the works of the season’" against `l` "remembering the works in season" | the `l` wording |

### new-renderings.md

Brought into line with the units: μένος ὀξέος ἠελίοιο `i` "the might of the keen sun" (with the Iliad's 2.440 as the
reason; "piercing" moved to avoided); ἀλεξιάρη · εὐκηλήτειρα `i` "wards off curses" · "soothes (children)"; κενεὴ ἐλπίς
and ἐλπὶς οὐκ ἀγαθή split into two rows, with the second marked not new: it is WD 317's line with ἐλπίς for αἰδώς, and
it keeps 317's English ("a hope not good" / "no good kind of hope"). Also: βοῦν ἀροτῆρα `i` "an ox to plough with",
ἐπισπορίη `i` "sowing the same ground twice", Δημήτερος ἱερὸν ἀκτήν `i` "the sacred meal of Demeter", and κομίζω `i`
"takes care of". Each now matches its unit.

### Considered and refused

- 496 `i` "rubbing a swollen foot" for πιέζῃς, where `l` has "squeeze": to press a sore foot with the hand is rubbing it,
  so the picture and the sense are the same. Kept.
- 445 note: νεώτερος "in apposition to ἄλλος" could be called attributive, but the note's description is not false, and
  `l` "another, younger" shows how it is taken. Kept.
- ἐπαλέα, glossed under its own form: the lemma may be an adjective ἐπαλής (accusative -έα). I cannot settle that
  without a lexicon, so the entry is kept. 493 scans only if the α of ἐπαλέα is long. The packet does not flag the line,
  and no note was added.
- δημήτερί "epic Δημήτερι (= Attic Δήμητρι)": Attic prose has Δήμητρι, and the open form is the poetic one. Kept.
- Known forms whose entries already cover their use here, where only the example differs: ἑπταπόδην (with θρῆνυν in
  the entry), ἕτερόν (accented before γε/τοι; here before κ’), λίποιεν (potential with κεν; here with ἄν), παχὺν
  ("thick" covers the swollen foot), θῶκον ("seat"), κεχρημένον (without a genitive, as in pass 2 of hesiod-014),
  ἀγαθὴ (hesiod-014's broaden for οὐκ ἀγαθή covers 500). No broaden.
- Broadens of more than 230 characters (περὶ, τῷ, καθ, etc.): the old entries were already longer than that, and the rule
  for broadens is old entry whole + reading. Kept.

For the run (files this pass does not touch): `misprints.md` still lists "434 ἄξαις (Aeolic aorist optative)", which is
wrong for the reason in the 434 row above. Pass 1's note on QUESTIONS.md and the αἰρεύμενον key still applies, and the key
now says what the form stands for.

Counts, pass 2: units.json — major 1 · minor 1 · style 2 (5 fields in 4 units). gloss.json — major 1 · minor 43 · style
10 (31 novel entries changed, 4 of the glosser's broadens corrected, 19 broadens added; 173 novel entries and 46
broadens in all, each checked by script).
