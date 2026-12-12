# Hesiod, *Theogony* and *Works and Days* — conventions (set up 2026-11-20)

An "easy win" reserve on the text pipeline, at the owner's request: Greek hexameter on the Iliad's machinery.
Everything in `../iliad/conventions.md` (and through it `../odyssey/conventions.md`) applies — the two English
layers, notes, romanization, scansion, the glossary-entry format, the house-renderings tables, sharing English
with Homer, advisories — except what is said here.

**Unit length (owner ruling 2026-12-09).** The five-line limit stands, with one exception: where the edition prints
no mark at all for more than five lines (Th. 16–21 and the catalogues of Nereids, rivers and Oceanids), the unit runs
on to the first mark. The build allows a longer unit only when its first stop or comma falls on its last line, so cut
at every mark the edition does give.

## Edition of record
H. G. Evelyn-White, *Hesiod, the Homeric Hymns and Homerica* (Loeb Classical Library; London: Heinemann, 1914), the
Greek text only. Public domain everywhere. Perseus TEI `tlg0020.tlg001` (Theogony) and `tlg0020.tlg002` (Works and
Days), `perseus-grc2`, kept in `source/`; the archive is `source/hesiod-evelyn-white1914.json` (`archive_hesiod.py`).
Evelyn-White's own English translation is in copyright nowhere (1914) but is a published translation: the
copyright policy treats it like the KJV — a silent meaning check on a hard passage, never for wording, never
quoted.

What the edition does that the text keeps:
- Lines he brackets as spurious are kept in `[ ]` (12 in the Theogony, 14 in the Works and Days). A unit containing
  one says so in its note.
- Theogony 929a–t: after line 929 he prints, from Chrysippus as quoted by Galen, a different version of the births
  of Hephaestus and Athena. The archive keeps it in `⟨ ⟩`, labelled 929a–t (all `ln` 929), with the ellipsis the
  edition marks inside it recorded, not printed. The first unit of the passage says plainly in its note what it is.
- Transposed lines (Th. 212–214, 425–434; WD 168–173, 360–363, 767–769) and the omitted WD 310 follow the edition;
  the unit says so in its note.

## Sectioning and library
Parts end only where Evelyn-White begins a paragraph, ~100 lines (91–113): 10 Theogony parts, then 8 Works and Days
parts (`parts.json`, `plan.md`). Library: language Ancient Greek; works **Θεογονία — Theogony (Hesiod)** and
**Ἔργα καὶ Ἡμέραι — Works and Days (Hesiod)**; `group` Theogony / Works and Days. `cite` is `Th. 1–103`,
`WD 1–105`; `part` = `<English name> (<cite>)`, `titleEn` = `<English name> — <cite>`.

## Dialect and glossary
Hesiod's language is the epic Kunstsprache with Boeotian/Aeolic touches; a note says where a form is not Homeric.
`hesiod-glossary.json` (repository root) was seeded at setup with the Iliad's, then the Odyssey's, entries for the
3,291 forms Hesiod shares with Homer (of 5,519); check a seeded entry against the use here and broaden it where
Hesiod uses the form differently.

## House renderings (use as written)

| Greek | `l` | `i` |
|---|---|---|
| Th. 1 Μουσάων Ἑλικωνιάδων ἀρχώμεθ’ ἀείδειν | "With the Muses of-Helicon let us begin to sing" | "Let us begin our song with the Muses of Helicon" |
| Th. 116 ἤτοι μὲν πρώτιστα Χάος γένετ’ | "Truly first of all Chaos came into being" | "First of all, Chaos came to be" (Chaos untranslated; the note: a yawning gap, not disorder) |
| Th. 27–28 ἴδμεν ψεύδεα πολλὰ λέγειν ἐτύμοισιν ὁμοῖα, / ἴδμεν δ’, εὖτ’ ἐθέλωμεν, ἀληθέα γηρύσασθαι | "we know how to say many false things like to true ones, / and we know, whenever we wish, how true things to proclaim" | "We know how to tell many lies that sound like the truth, and we know how to speak the truth when we choose." |
| WD 1 Μοῦσαι Πιερίηθεν | "Muses from-Pieria" | "Muses of Pieria" |
| WD 289 τῆς δ’ ἀρετῆς ἱδρῶτα θεοὶ προπάροιθεν ἔθηκαν | "but before excellence sweat the gods have set" | "But in front of excellence the gods have put sweat" |
| ἀρετή (WD) | "excellence" | "excellence" / "success" by context (+ note) |
| ἔρις | "Strife" (the goddess) / "strife" | the same |

Check each against memory of the well-known modern versions for verbatim echo, as the Iliad's rule says.

### hesiod-001 (Th. 1–103)

| Greek | `l` | `i` | avoided on purpose |
|---|---|---|---|
| Μοῦσαι Ὀλυμπιάδες, κοῦραι Διὸς αἰγιόχοιο (Th. 25 = 52) | "the Olympian Muses, the daughters of aegis-bearing Zeus" | same | "Muses of Olympus", "maidens", "girls"; joins the Iliad's Ὀλυμπιάδες Μοῦσαι (2.491) to its κοῦραι Διὸς αἰγιόχοιο (2.598) |
| Ἑλικωνιάδες (Μοῦσαι) (Th. 1) | "of-Helicon" | "of Helicon" | "Heliconian", "Heliconian Muses"; the house rendering of Th. 1 |
| κοῦραι μεγάλου Διός / Διὸς κοῦραι μεγάλοιο (Th. 29, 81) | "the daughters of great Zeus" | same | "maidens", "girls of great Zeus" |
| ὄσσαν ἱεῖσαι (Th. 10, 43, 65, 67) with its adjective (περικαλλέα, ἄμβροτον, ἐρατήν, ἐπήρατον) | "a [adj.] voice sending forth" | "sending forth a [adj.] voice" | "uttering", "raising their voices", "lifting", "singing out"; ὄσσα is "voice" here, not the Iliad's "rumour" (2.93), and ἵημι keeps "send forth" |
| ὑμνέω (ὑμνεῦσαι, ὑμνεῦσι, ὑμνεῖν, ὑμνεύσαις, ὑμνήσῃ) | "hymn" / "hymning" | "hymn" / "hymning" | "sing the praises of", "celebrate" (kept for κλείω), "sing" (kept for ἀείδω); the Odyssey turns down "hymn" for the noun ὕμνος (8.429) because that song is not a god's praise, but here the verb is precisely that |
| κλείω (Th. 32, 44, 67) | "make famous" / "celebrate" | "celebrate" | "glorify", "praise", "hymn" (kept for ὑμνέω) |
| ἀρτιέπεια (Th. 29) | "ready-of-speech" | "ready of speech" (+ note: sense uncertain) | "glib" (the Iliad's rendering of ἀρτιεπής at 22.281, where the word is an insult; here it is praise of the Muses, so a departure), "fair-speaking", "of perfect speech", "sweet-voiced" |
| ὁμηρεῦσαι (φωνῇ) (Th. 39) | "with voice agreeing" | "their voices in accord" (+ note: sense uncertain) | "in unison", "harmonising", "joining voices" (each picks one guess) |
| θέσπις (αὐδή) (Th. 32) | "god-spoken" | "an inspired voice" | "divine" (kept for θεῖος), "wondrous" (kept for θεσπέσιος), "prophetic"; follows the Odyssey table’s θέσπις ἀοιδή (8.498), `l` "god-spoken", `i` "inspired" |
| ἑλικοβλέφαρος (Ἀφροδίτη) (Th. 16) | "quick-lidded" | "quick-lidded" (+ note: first part shared with ἑλικῶπις, sense disputed) | "curly-lashed", "glancing-eyed", "with fluttering eyelids", "dark-eyed"; ἑλικ- follows the Iliad's ἑλικῶπις "quick-eyed" (1.98) |
| χρυσοστέφανος (Ἥβη) (Th. 17) | "golden-crowned" | "golden-crowned" | "gold-wreathed", "golden-garlanded", "with a crown of gold" |
| γεήοχος (Th. 15) | "earth-holder" | "earth-holder" | treats the Hesiodic by-form (γε- for γαι-, not a contraction) as the Homeric γαιήοχος, with the table's rendering |
| Πότνιαν Ἥρην Ἀργεΐην (Th. 11–12) | "the lady Hera, Argive one" | "Argive Hera, the lady" | "Hera of Argos", "Hera the Argive", "queenly Hera"; joins πότνια Ἥρη "lady Hera" to Ἀργείη Ἥρη "Argive Hera" (Iliad 4.8) |
| χρυσέοισι πεδίλοις ἐμβεβαυῖα (Th. 12) | "in golden sandals walking" | "who walks in golden sandals" | "golden-sandalled" (that is the compound χρυσοπέδιλος), "shod in gold" |
| Γαῖα · Οὐρανός (as persons, Th. 20, 45) | "Earth" · "Heaven" | "Earth" · "Heaven" | "Gaia", "Gaea", "Uranus", "Ouranos", "Sky"; the English names as in the Odyssey's Οὐρανίωνες "children of Heaven"; οὐρανός as the place (Th. 71) is "heaven" in lower case |
| Ἠώς · Ἠέλιος · Σελήνη · Νύξ (as persons, Th. 19–20) | "Dawn" · "Sun" · "Moon" · "Night" | same | "Eos", "Helios", "Selene", "Nyx" |
| Νύκτα μέλαιναν (as a person, Th. 20) | "black Night" | "dark Night" | follows the Odyssey's νὺξ μέλαινα ("black night" / "dark night") |
| Μνημοσύνη (Th. 54) | "Mnemosyne" | "Mnemosyne" (+ note: Memory) | "Memory" as the name (the note explains it) |
| Ἵμερος (as a person, Th. 64) · Χάριτες | "Longing" · "the Graces" | same | "Desire", "Himeros"; ἵμερος is "longing" in the table (ἱμερόεις "full of longing") |
| Ἵππου κρήνη (Th. 6) | "the Horse’s Spring" | "the Horse’s Spring" (+ note: later Hippocrene) | "Hippocrene" (the edition prints two words) |
| ἐπιρρώομαι (ἐπερρώσαντο ποσσίν, Th. 8) | "moved-vigorously" | "moved with vigour" | "streamed forward" (the Iliad's rendering of the same verb of hair, 1.529, which does not suit feet), "pounded", "stamped", "danced nimbly" |
| θηητός (Th. 31) | "a marvel to look at" | "a marvel to look at" | "wondrous" (kept for θεσπέσιος), "beautiful", "admirable" |
| σκῆπτρον (the Muses’ laurel, Th. 30) | "staff" | "staff" | "sceptre" (kept for the king's χρύσεον σκῆπτρον); follows the Odyssey's σκῆπτρον "staff" (13.437) |
| ἀκηδής (active, ἀκηδέα θυμὸν ἔχουσαι, Th. 61) | "uncaring" | "uncaring" (+ note: free of trouble) | "carefree", "free from care" (turned down for the same use at Iliad 24.526); the Iliad's active ἀκηδής row |
| ἐρατός (Th. 65, 70) | "lovely" | "lovely" | "delightful" (kept for ἐραννός), "charming", "desirable"; shares "lovely" with ἐρατεινός and ἐπήρατος, all from ἔραμαι |
| λιπαροὶ χοροί (Th. 63) | "sleek dancing-floors" | "sleek dancing-floors" | "shining", "gleaming", "smooth dancing-places"; λιπαρός keeps the table's "sleek" |
| ἰθείῃσι δίκῃσιν (Th. 86) | "with straight judgments" | "with straight judgments" | "just verdicts", "righteous judgments", "fair decisions" |
| διακρίνοντα θέμιστας (Th. 85) | "decides the rules of right" | "decides the rules of right" | "gives judgment", "settles the laws"; θέμιστες keeps "rules of right" |
| μετάτροπα ἔργα τελεῦσι (Th. 89) | "turned-about deeds they accomplish" | "they set matters right again" (+ note: usually taken as redress) | "make restitution", "reverse the wrongs", "restore their losses" |
| ἀοιδὸς Μουσάων θεράπων (Th. 99–100) | "a minstrel, attendant of the Muses" | same | "servant of the Muses" ("servant" kept for δμώς), "bard", "singer" |
| κλέεα προτέρων ἀνθρώπων (Th. 100) | "the glories of earlier men" | "the glories of earlier men" | "the famous deeds of men of old" (adds "deeds"); follows the Odyssey's κλέα ἀνδρῶν "the glories of men" |
| δῶρα θεάων (Th. 103) | "the gifts of the goddesses" | same | "the goddesses’ gifts", "the gifts of the Muses" (the Greek does not name them) |
| ἱλάσκομαι of men honouring a king (θεὸν ὣς ἱλάσκονται, Th. 91) | "like a god they appease" | "they court his favour as if he were a god" | "propitiate", "worship"; `l` keeps the Iliad's "appease" (1.386, 6.380); `i` departs, because "appease" of a king the people approve of reads as fear in English, and the note gives the literal sense |

## Shared lines with Homer: what was kept and what was not

- Th. 58–59 (Odyssey): both lines' `l` are the Odyssey's word for word; `i` joins the two Odyssey sentences ("but when at last a year had come, and the seasons had turned as the months waned, and many days had run their course").
- Th. 92 (Odyssey 8.172): `l` keeps "with gentle modesty, and … is conspicuous among those assembling", with "he" supplied because in Hesiod the subject of the previous line is the people, not the king; `l` line 91 has no comma at its end, so that "with gentle modesty" can go with "appease"; `i` "they court his favour as if he were a god, with gentle modesty, and he stands out among those who gather": in Hesiod αἰδοῖ μειλιχίῃ goes with ἱλάσκονται (comma after it, then μετὰ δέ) and is the people’s manner, not the king’s, as the note says.
- Th. 87 ὃ δ’ ἀσφαλέως ἀγορεύων: "securely speaking", the participle of the Odyssey's "and he speaks securely".
- Th. 38 (Iliad 1.70 with εἰρεῦσαι for ὃς ᾔδη): "the things that are and the things that will be and the things before that were", as in iliad-001; Th. 32 has its second half the same way.
- Th. 80 (cf. Odyssey 7.165 ἅμ’ αἰδοίοισιν ὀπηδεῖ): "keeps company with revered …", as in the Odyssey table.
- Th. 26 κάκ’ ἐλέγχεα: "base disgraces", as in the Iliad (5.787).
- Th. 75 Ὀλύμπια δώματ’ ἔχουσαι: "who hold the Olympian halls" / "who hold the halls of Olympus", as in the Iliad (2.484).

### hesiod-002 (Th. 104–206)

| Greek | `l` | `i` | avoided on purpose |
|---|---|---|---|
| χαίρετε (closing salute of a hymn, Th. 104) | "Be glad" | "Be glad" | "Hail" (the table turns it down), "Farewell" (the poet is not leaving; he goes on to ask for song), "Rejoice", "Welcome"; follows the Odyssey table's `l` "be glad" for χαῖρε / χαίρετε |
| τέκνα Διός (the Muses, Th. 104) | "children of Zeus" | same | "daughters" (kept for κοῦραι Διός), "offspring" |
| Γαῖα πελώρη (Th. 159, 173) | "huge Earth" | same | "monstrous" (πέλωρ "monster" is fixed in δεινὸν πέλωρ), "vast", "mighty" (ὄβριμος); πέλωρος is a by-form of πελώριος, which the table has as "huge" |
| Οὐρανὸς ἀστερόεις (person, Th. 106, 127) | "starry Heaven" | same | "starry Sky", "Uranus"; ἀστερόεις keeps the table's "starry", Οὐρανός the hesiod-001 "Heaven" |
| μέγας Οὐρανός · μέγας Κρόνος (Th. 168, 176) | "great Heaven" · "great Cronus" | same | "mighty" |
| Νὺξ δνοφερή (person, Th. 107) | "gloomy Night" | same | "dark Night" (kept for μέλαινα Νύξ, Th. 20, 123); the Odyssey's νὺξ δνοφερή "the gloomy night" |
| Πόντος (person, Th. 107, 132) · ἁλμυρὸς Πόντος | "the Sea" · "the salt Sea" | same | "Pontus", "the Deep"; persons have English names, as Earth, Heaven, Night in hesiod-001; πόντος as a thing keeps the table's "open-sea" / "sea" |
| πέλαγος (Th. 131, 190) | "the open sea" | same | "open-sea" (hyphenated, kept for πόντος), "the deep", "the main"; the Odyssey table's πέλαγος row |
| Χάος (Th. 116, 123) | "Chaos" | "Chaos" | the house rendering of Th. 116; the note says: a yawning gap, not disorder |
| Ἔρος (god, Th. 120, 201) | "Eros" | "Eros" | "Love" (kept for φιλότης), "Desire" (turned down for Ἵμερος in hesiod-001); the note says what the word means |
| Ἔρεβος · Αἰθήρ · Ἡμέρη (persons, Th. 123–124) | "Erebus" · "Aether" · "Day" | same | "Darkness", "Upper Air", "Bright Air", "Hemera"; Erebus is the Iliad's name, Aether is kept as an English word, the note says it is the bright upper air |
| Τάρταρα ἠερόεντα (Th. 119) | "misty Tartarus" | same | the Iliad's Τάρταρον ἠερόεντα (8.13), unchanged for the plural form |
| εὐρύστερνος (Γαῖα, Th. 117) | "broad-breasted" | same | "broad-bosomed", "wide-chested" |
| ἕδος ἀσφαλὲς αἰεί (Th. 117, 128) | "a seat secure always" | "a seat secure for ever" | the Odyssey's English for 6.42 (odyssey-027) |
| λυσιμελής (of Eros, Th. 121) | "limb-loosening" | "who loosens the limbs" | "limb-loosener" (a noun), "relaxing", "melting"; the Odyssey's `l` for 20.57 |
| ἐπίφρων βουλή (Th. 122) | "thoughtful planning" | same | "prudent counsel" ("prudent" kept for πεπνυμένος, "counsels" for μήδεα); ἐπίφρων keeps the table's "thoughtful", βουλή the family of "plan" |
| Οὔρεα μακρά (persons, Th. 129) | "the tall Mountains" | same | "long", "high"; μακρός of a mountain is "tall", as μακρὸν Ὄλυμπον |
| ἔναυλοι (Th. 129) | "haunts" | same | "dwellings", "stream-beds" (the Iliad sense, which does not fit here) |
| οὔρεα βησσήεντα (Th. 130) | "the mountains full of glens" | "the mountains with their glens" | "wooded", "deep-valleyed", "with their dells" |
| ἄτερ φιλότητος ἐφιμέρου (Th. 132) | "without longed-for love" | same | "desirable love", "love full of longing" (kept for ἱμερόεις) |
| Κοῖος, Κρῖος, Ὑπερίων, Ἰαπετός, Θεία, Ῥεία, Θέμις, Μνημοσύνη, Φοίβη, Τηθύς (Th. 134–136) | "Coeus", "Crius", "Hyperion", "Iapetus", "Theia", "Rhea", "Themis", "Mnemosyne", "Phoebe", "Tethys" | same | "Koios", "Kreios", "Rheia"; familiar Latinised forms, as the Odyssey |
| Φοίβη χρυσοστέφανος · Τηθὺς ἐρατεινή | "golden-crowned Phoebe" · "lovely Tethys" | same | as hesiod-001's χρυσοστέφανος (Hebe) and the table's ἐρατεινός |
| ὁπλότατος (Th. 137) | "youngest" | "the youngest" | the Odyssey's ὁπλοτάτην κούρην "the youngest daughter" |
| θαλερὸς τοκεύς (Th. 138) | "his parent, the flourishing one" | "his flourishing father" | "lusty", "blooming" (kept for θαλερὸς γάμος); the Iliad's θαλερός of persons, "flourishing" |
| Κύκλωπες (of Hesiod, Th. 139, 144) | "the Cyclopes" | same | "Cyclops" as a plural |
| ὑπέρβιον ἦτορ ἔχοντες (Th. 139) | "an exceeding heart having" | "exceeding in heart" | "overbearing", "violent"; ὑπέρβιος keeps the table's "exceeding" |
| Βρόντης, Στερόπης, Ἄργης ὀβριμόθυμος (Th. 140) | "Brontes", "Steropes", "Arges, mighty-hearted" | "Brontes", "Steropes", "mighty-hearted Arges" | "Thunderer", "Lightner", "Flasher" (the note gives the meanings); ὀβριμόθυμος "mighty-hearted" from ὄβριμος "mighty", "great-hearted" being kept for μεγάθυμος |
| ἰσχύς (Th. 146, 153) | "strength" | "strength" | "might" (the table's βίη, which stands beside it at Th. 146), "force" (reserved for ἶφι), "vigour" (kept for κῖκυς), "power" (kept for σθένος); shares "strength" with κράτος (hesiod-001) as the table already lets κράτος and σθένος share it; decided at review: kept |
| βίη (Th. 146, ἰσχὺς δ’ ἠδὲ βίη) | "might" | "might" | "force" (the draft; reserved for ἶφι), "strength" (reserved for κράτος); not new: the Iliad table's βίη (3.431, 9.498) |
| μηχαναί (Th. 146) | "devices" | "skill in devising" | "machines", "contrivances"; the noun of πολυμήχανος "many-devising" |
| Κόττος, Βριάρεως, Γύης (Th. 149) | "Cottus", "Briareos", "Gyes" | same | "Kottos", "Gyges", "the Hundred-Handers" (Hesiod does not use the name) |
| οὐκ ὀνομαστοί (Th. 148) | "not to be named" | same | "unspeakable", "nameless" |
| ὑπερήφανος (Th. 149) | "overbearing" | same | "arrogant" (kept for ὑπερφίαλος), "proud", "haughty"; the Iliad's ὑπερηφανέοντες "behaving overbearingly" |
| ἄπλαστος (Th. 151) · ἄπλητος (Th. 153) | "unshaped" · "unapproachable" | same (+ note: both uncertain) | "shapeless", "monstrous", "dreadful", "immense" |
| πολιὸς ἀδάμας (Th. 161) · ἀδάμας (Th. 188) | "grey adamant" · "the adamant" | same | "steel", "flint", "grey iron" (πολιὸς σίδηρος); the note says the metal is not identified |
| δολίην … ἐφράσσατο τέχνην (Th. 160) | "a guileful … device she devised" | "she devised a guileful … device" | "thought out" (the draft); the Odyssey's English for 4.529, the same half-line |
| δρέπανον (Th. 162) | "sickle" | "sickle" | "scythe", "pruning-knife"; as in the Odyssey (18.368) |
| ἅρπη καρχαρόδους (Th. 175, 179–180) | "the sharp-toothed reaping-hook" | same | "sickle" (kept for δρέπανον, so the two words stay apart), "harpe", "falchion", "jagged sickle", "toothed sickle"; καρχαρόδους keeps the Iliad's "sharp-toothed" |
| φίλον τετιημένη ἦτορ (Th. 163) | "her dear heart grieving" | "grieving in her heart" | the Odyssey's English for 4.804 |
| ἀτάσθαλος πατήρ (Th. 164) | "a wanton father" | same | "reckless", "wicked"; the table's ἀτάσθαλος |
| κακὴ λώβη (Th. 165) | "the evil outrage" | same | "insult" (the table's "heart-paining insult" belongs to λώβη θυμαλγής), "abuse" |
| ἀεικέα μήσατο ἔργα (Th. 166 = 172) | "first devised unseemly deeds" | "was the first to devise unseemly deeds" | "shameful", "contrived" (kept for τεύχω); the half-line repeats in Cronus' answer with the same English |
| ὣς φάτο· (followed by the hearers' reaction in the same unit, Th. 167, 173) | "So she spoke;" / "So he spoke;" | "So she spoke," / "So he spoke," | a separate unit for ὣς φάτο· alone (iliad-002 has one at 1.188): here the two would have the same Greek with different English (she / he), which validate_hesiod.py refuses, so each is joined to its reaction, which ends at the next stop |
| δυσώνυμος (Th. 171) | "ill-named" | same | "hateful", "of evil name"; the table's δυσώνυμος |
| μύθοισι προσηύδα (Th. 169, with ἂψ αὖτις) | "back again with words addressed" | "spoke to … in return" | "answered" (kept for ἠμείβετο) |
| μήδεα (genitals, Th. 180, 188, 200) | "the genitals" | "genitals" | "manhood", "parts", "member"; the Odyssey table's μήδεα φωτός "the genitals of the man" |
| φιλομμηδής (Th. 200) | "genital-loving" | same | "lover of laughter" or "smile-loving" (that is Homer's φιλομμειδής; the note explains the pun), "member-loving" |
| Ἐρινύες κρατεραί (Th. 185) | "the strong Erinyes" | same | "the Furies" (the Latin name, turned down in the Odyssey and Iliad tables) |
| Γίγαντες μεγάλοι (Th. 185) | "the great Giants" | same | follows the Odyssey's ἄγρια φῦλα Γιγάντων "the Giants" |
| τεύχεσι λαμπόμενοι (Th. 186) | "shining in their armour" | same | "gleaming" (reserved for γλαυκῶπις), "glittering"; λάμπομαι "shining" as shipped at Iliad 16.70 |
| Νύμφαι … Μελίαι (Th. 187) | "the Nymphs whom they call Meliae" | "the Nymphs whom men call the Meliae" | "Ash-nymphs", "Melian nymphs"; the note gives μελίη "ash-tree" |
| περιπλομένων ἐνιαυτῶν (Th. 184) | "as the years rolled round" | "as the years came round" | "as the seasons turned", "in the course of time"; the Odyssey's English for the same phrase (1.16, odyssey-001) |
| λευκὸς ἀφρός (Th. 190–191) | "white foam" | same | "spume", "froth" |
| κούρη (of the newborn Aphrodite, Th. 191) | "a maiden" | "a maiden" | "girl", "daughter" (no parent is named) |
| περίρρυτος Κύπρος (Th. 193) | "flowed-around Cyprus" | "Cyprus, with the sea running all round it" | "sea-girt" (a ready-made English phrase), "wave-washed" (kept for πολύκλυστος); the Odyssey's English for περίρρυτος of Crete (19.173) |
| αἰδοίη καλὴ θεός (Th. 194) | "the revered, fine goddess" | "the revered and beautiful goddess" | "modest", "lovely" (kept for ἐρατεινός); καλός as of Dione in hesiod-001 |
| ἀφρογενής (Th. 196) | "foam-born" | same | "sprung from the foam" |
| ἐυστέφανος Κυθέρεια (Th. 196) | "fair-crowned Cytherea" | same | the table's ἐυστέφανος and Κυθέρεια |
| Κυπρογενής (Th. 199) | "Cyprus-born" | same | "the Cyprian", "Kyprogeneia" |
| προσέκυρσε Κυθήροις (Th. 198) | "she touched at Cythera" | same | "landed on", "reached" |
| Ἵμερος καλός (Th. 201) | "Longing, the fine one" | "beautiful Longing" | "fair Desire" |
| θεῶν φῦλον (Th. 202) | "the tribe of the gods" | same | "race" (kept for γένος); the table's φῦλον "tribe" |
| παρθένιοι ὄαροι (Th. 205) | "the intimate talk of maidens" | same | "maidens' whisperings", "girlish chatter", "sweet nothings" |
| μειδήματα · ἐξαπάται (Th. 205) | "smiles" · "deceptions" | same | "laughter", "wiles", "tricks" (kept for δόλος) |
| τέρψις γλυκερή · φιλότης μειλιχίη (Th. 206) | "sweet delight" · "love and gentleness" | same (+ note: μειλιχίη may be an adjective, "gentle love") | "pleasure", "tenderness" |

### hesiod-003 (Th. 207–305)

| Greek | `l` | `i` | avoided on purpose |
|---|---|---|---|
| Τιτῆνες · ἐπίκλησιν καλέεσκε (Th. 207) | "Titans" · "used to call … by surname" | same | "Strainers" as the name (the note gives the puns on τιταίνω and τίσις); ἐπίκλησιν keeps the Iliad table's "by surname" (7.138) |
| ἀτασθαλίῃ (Th. 209) | "in wanton folly" | "in their wanton folly" | "recklessness", "presumption"; the house ἀτασθαλίαι "wanton folly" in the singular |
| νὺξ / Νὺξ ἐρεβεννή (person, Th. 211, 213) | "Night" · "murky Night" | same | "dark Night" (kept for μέλαινα Νύξ), "gloomy Night" (kept for δνοφερή); the Iliad's ἐρεβεννὴ νύξ "murky night" (5.659), capitalised as the goddess |
| Νὺξ ὀλοή (Th. 224) | "baneful Night" | same | "deadly" (the Odyssey's ὀλοός; the Iliad table and hesiod-006 have "baneful"), "ruinous" (kept for οὐλόμενος) |
| Μόρος · Κήρ / Κῆρες · Θάνατος · Ὕπνος · Ὄνειροι (persons, Th. 211–212, 217) | "Doom" · "the Death-spirit" / "the Death-spirits" · "Death" · "Sleep" · "Dreams" | same | "Moros", "Ker", "Keres", "Thanatos", "Hypnos", "Fate" (kept for μοῖρα), "Doom" for Κήρ (kept for μόρος); Κῆρα μέλαιναν "the black Death-spirit" joins the Iliad's κῆρα μέλαιναν "the black death-fate" to its person ὀλοὴ Κήρ "baleful Death-spirit" (18.535); μόρος keeps the table's "doom" |
| φῦλον Ὀνείρων (Th. 212) | "the tribe of Dreams" | same | "race" (kept for γένος), "brood"; φῦλον keeps the table's "tribe", Dream capitalised as the Iliad's sent Dream (2.6) |
| Μῶμος · Ὀιζύς (persons, Th. 214) | "Blame" · "Distress" | same | "Momus", "Reproach", "Misery" (δύη), "Woe" (kept for πῆμα); ὀϊζύς keeps the Iliad table's "distress" |
| ἀλγινόεις (Th. 214, 226) | "painful" | "painful" | "grievous" (kept for ἀλεγεινός, λυγρός), "woeful", "sorrowful" (kept for ὀϊζυρός); built on ἄλγος "pain", like δακρυόεις "tearful" |
| Ἑσπερίδες (Th. 215; with λιγύφωνοι at 275 as in hesiod-006) | "the Hesperides" | same (+ note: daughters of evening) | "the Daughters of Evening", "the Evening Maidens" |
| μῆλα (apples, Th. 215) | "the apples" | "the apples" | "fruit" (kept for καρπός in the same line); the note says it is the word for flocks too |
| κλυτὸς Ὠκεανός (πέρην κλυτοῦ Ὠκεανοῖο, Th. 215, 274, 294; κούρῃ κλυτοῦ Ὠκεανοῖο, 288) | "famous Oceanus" | same | "glorious", "renowned" (kept for ἀγακλυτός), "far-famed"; κλυτός keeps the table's "famous" |
| Μοῖραι · Κλωθώ, Λάχεσις, Ἄτροπος (Th. 217–218) | "the Fates" · "Clotho", "Lachesis", "Atropos" | same | "the Moirai", "the Destinies", "the Spinner" etc. as names (the note gives the meanings); μοῖρα is "portion" / "fate" in the tables |
| νηλεόποινος (Th. 217) | "pitiless in vengeance" | same | "ruthless avengers", "merciless", "relentless"; νηλεής keeps the table's "pitiless", ποινή "vengeance" |
| παραιβασίαι … ἐφέπουσιν (Th. 220) | "the transgressions pursue" | "track down the transgressions" | "punish the sins", "trespasses", "offences", "pursue the transgressions" in `i` (the draft; with the rest of the sentence it gave a published version's wording); decided at review |
| κακὴ ὄπις (Th. 222) | "an evil retribution" | same (+ note: sense of ὄπις not certain) | "vengeance", "punishment"; the Odyssey table's ὄπις "retribution" (14.82) |
| Νέμεσις (person, Th. 223) | "Resentment" | same (+ note: the English name Nemesis now means inescapable punishment) | "Nemesis", "Indignation", "Retribution" (kept for ὄπις); the Iliad table's νέμεσις "resentment" (3.156) — **reviewer: look at this one**; it is the one person of the passage whose Greek name has a current English meaning of its own |
| πῆμα θνητοῖσι βροτοῖσι (Th. 223) | "a woe to mortal men" | same | "bane", "plague"; πῆμα "woe" (table), θνητοὶ βροτοί "mortal men" as shipped |
| Ἀπάτη · Φιλότης · Γῆρας οὐλόμενον (persons, Th. 224–225) | "Deceit" · "Love" · "ruinous Old Age" | same | "Apate", "Philotes", "Geras", "Fraud", "Affection", "Friendship"; ἀπάτη "deceit" (Iliad 4.168), φιλότης "love" (hesiod-002), οὐλόμενος "ruinous" (table) |
| Ἔρις καρτερόθυμος · Ἔρις στυγερή (Th. 225–226) | "Strife, strong-hearted" / "strong-hearted Strife" · "hateful Strife" | "strong-hearted Strife" · "hateful Strife" | "stout-hearted", "Eris"; the table's ἔρις "Strife" (the goddess), καρτερόθυμος "strong-hearted", στυγερός "hateful" |
| Πόνος · Λήθη · Λιμός · Ἄλγεα δακρυόεντα (Th. 226–227) | "Toil" · "Forgetfulness" · "Hunger" · "tearful Pains" | same | "Labour", "Oblivion", "Famine", "Sorrows" (κήδεα); πόνος "toil", ἄλγεα "pains", δακρυόεις "tearful" as in the tables |
| Ὑσμῖναι · Μάχαι · Φόνοι · Ἀνδροκτασίαι (Th. 228) | "Battles" · "Fightings" · "Slaughters" · "Man-slayings" | same | "Fights", "Combats", "Murders", "Manslaughters"; the tables' ὑσμίνη "battle", μάχη "fighting", φόνος "slaughter", ἀνδροκτασίαι "man-slayings" kept apart as they are there |
| Νείκεα · ψευδέες Λόγοι · Ἀμφιλλογίαι (Th. 229) | "Quarrels" · "false Words" · "Disputes" | same | "Lies" (that is ψεύδεα), "Tales", "Arguments", "Wranglings"; νεῖκος "quarrel" as in the Iliad table (2.376) |
| Δυσνομίη (Th. 230) | "Misrule" | "Misrule" | "Lawlessness" ("lawless" is kept for ἀθέμιστος), "Anarchy", "Disorder" |
| Ἄτη (person, Th. 230) | "Ate" | "Ate" | "Ruin", "Folly", "Delusion"; follows the shipped Ἄτη "Ate" (Iliad 19.91); the note gives ἄτη "bewilderment" |
| συνήθεας ἀλλήλῃσιν (Th. 230) | "familiar with one another" | "who keep close company with each other" | "companions", "of one mind", "akin to each other" |
| Ὅρκος (person, Th. 231) | "Oath" | same | "Horkos", "Perjury"; ἐπίορκον ὀμόσσῃ keeps the Iliad's "swears a false oath" (3.279) |
| ἑκών (Th. 232) | "willingly" | "willingly" | "knowingly", "wilfully", "deliberately" |
| ἀψευδὴς καὶ ἀληθής (Nereus, Th. 233) | "unlying and true" | "who does not lie and is true" | "truthful" (one word for the pair; the Iliad keeps the Nereid's name Ἀψευδής as "Apseudes", 18.46), "never-lying", "infallible" |
| καλέουσι γέροντα (Nereus, Th. 234) | "they call him the Old Man" | same | "the Old One", "the old man of the sea" (that is ἅλιος γέρων, Proteus' title in the Odyssey) |
| δίκαια καὶ ἤπια δήνεα οἶδεν (Th. 236) | "just and kindly designs he knows" | "is just and kindly in his designs" | "has just and gentle thoughts", "counsels"; extends the Iliad's ἤπια δήνεα οἶδε "knows kindly designs" (4.361) |
| Θαύμας μέγας · ἀγήνωρ Φόρκυς · Κητὼ καλλιπάρῃος · Εὐρυβίη (Th. 237–239) | "great Thaumas" · "manly Phorcys" · "fair-cheeked Ceto" · "Eurybia" | "great Thaumas" · "proud Phorcys" · "fair-cheeked Ceto" · "Eurybia" | "Phorkys", "Keto"; ἀγήνωρ "manly" / "proud" (the Iliad table) |
| ἀδάμαντος ἐνὶ φρεσὶ θυμὸν ἔχουσα (Th. 239) | "having in her wits a heart of adamant" | "who has a heart of adamant in her wits" | "a heart of flint", "of steel", "in her breast"; ἀδάμας "adamant" (hesiod-002), φρένες "wits" as shipped (Iliad 15.232, Th. 549) |
| μεγήρατος (Th. 240) | "very-lovely" | "most lovely" | "much-beloved" (reads ἐράω "love" as a passive), "lovely" alone (loses μέγα), "charming"; ἐρατός keeps the table's "lovely" |
| πόντῳ ἐν ἀτρυγέτῳ (Th. 241) | "in the unharvested open-sea" | "in the sea that yields no harvest" | the table's ἀτρύγετον πόντον (Odyssey 7.79), unchanged |
| τελήεις ποταμός (Oceanus, Th. 242) | "the complete river" | "the complete river" (+ note: sense not certain) | "perfect", "unfailing", "that flows back into itself" (each decides the sense); τελήεις keeps the shipped τεληέσσας ἑκατόμβας "complete hecatombs" |
| Nereid names (Th. 243–262) | Latinised familiar forms, as iliad-116: "Ploto", "Eucrante", "Sao", "Amphitrite", "Eudore", "Thetis", "Galene", "Glauce", "Cymothoe", "Speio", "Thoe", "Halia", "Pasithea", "Erato", "Eunice", "Melite", "Eulimene", "Agave", "Doto", "Proto", "Pherusa", "Dynamene", "Nesaea", "Actaea", "Protomedea", "Doris", "Panopea", "Galatea", "Hippothoe", "Hipponoe", "Cymodoce", "Cymatolege", "Cymo", "Eione", "Halimede", "Glauconome", "Pontoporea", "Leagore", "Euagore", "Laomedea", "Polynoe", "Autonoe", "Lysianassa", "Euarne", "Psamathe", "Menippe", "Neso", "Eupompe", "Themisto", "Pronoe", "Nemertes" | same | translated names ("Calm", "Wave-receiver"…): the notes give the meanings, as iliad-116 does; Ἀλίη is "Halia": the digital text's smooth breathing is a misprint for Ἁλίη (README rule 5b; the Iliad has Ἁλίη, 18.40), corrected in the English and said at the head of the note; decided at review; Πουλυνόη is "Polynoe" (epic Πουλυ- = Πολυ-) |
| ἐρόεις (ἐρόεσσα, Th. 245, 251) | "desirable" | "desirable" | "lovely" (kept for ἐρατός, ἐρατεινός, ἐπήρατος), "charming", "full of longing" (kept for ἱμερόεις), "lovesome"; from ἔρος "desire" |
| ῥοδόπηχυς (Th. 246, 251) | "rose-armed" | "rose-armed" | "rosy-armed" (ready-made English), "rose-fingered" (kept for ῥοδοδάκτυλος); πῆχυς "forearm" |
| χαρίεις (χαρίεσσα, Th. 247, 260) | "graceful" | "graceful" | "lovely", "charming", "gracious"; the Odyssey table's χαρίεσσα ἀοιδή "a graceful song" (24.198) |
| εὐειδής (Th. 250) | "fair-formed" | "fair-formed" | "fair", "beautiful", "comely"; εἶδος "form" |
| ἐν ἠεροειδέι πόντῳ (Th. 252) | "in the misty-looking sea" | same | the shipped English of the half-line in the Odyssey (three places) |
| πνοιαὶ ζαέων ἀνέμων · ἀνέμων πνοιαί (Th. 253, 268) | "the breaths of the hard-blowing winds" · "the breaths of the winds" | same | "blasts" (kept for ἄελλα), "gusts", "gales"; πνοιή "breath" as shipped (Iliad 5.526, 5.697); ζαής "hard-blowing" (table) |
| ἐύσφυρος (Amphitrite, Th. 254) | "well-ankled" | "well-ankled" | "fair-ankled" (kept for καλλίσφυρος, Th. 507), "trim-ankled", "slender-ankled" |
| φυήν τ’ ἐρατὴ καὶ εἶδος ἄμωμος (Th. 259) | "lovely in stature and faultless in form" | same | "beautiful", "blameless" (kept for ἀμύμων), "flawless"; φυή "stature", εἶδος "form" (tables), ἄμωμος as the Iliad's ἀμώμητος "faultless" (12.109) |
| χαρίεσσα δέμας · δίη (Th. 260) | "graceful in body" · "heavenly" | same | "in build" (the Iliad's for a man, 5.801); δῖος "heavenly" (table) |
| ὠκεῖα Ἶρις (Th. 266) | "swift Iris" | "swift Iris" | "fleet", "swift-footed"; the Iliad's ὠκέα Ἶρις alone "swift Iris" (2.786 row) |
| Ἅρπυιαι ἠύκομοι · Ἀελλώ · Ὠκυπέτη (Th. 267) | "the fine-haired Harpies" · "Aello" · "Ocypete" | same | "snatchers", "Storm", "Swift-flyer" as names; Harpies capitalised as in the Odyssey and Iliad (16.150) |
| ὠκείῃς πτερύγεσσι (Th. 269) | "on swift wings" | "on their swift wings" | "with rapid wings", "fleet wings" |
| μεταχρόνιαι … ἴαλλον (Th. 269) | "aloft they sped" | "they sped on high" (+ note: sense of μεταχρόνιος not certain) | "they swooped", "they darted swiftly", "they hurled themselves" |
| Γραῖαι (Th. 270–271) · ἐκ γενετῆς πολιαί | "the Graeae" · "from birth grey" | "the Graeae" · "grey from the day they were born" | "the Grey Ones", "the Old Women" (the note gives the meaning), "grey-haired from birth", "grey from their birth" (the draft; a published version's words exactly); decided at review |
| Πεμφρηδὼ ἐύπεπλος · Ἐνυὼ κροκόπεπλος (Th. 273) | "Pemphredo, fair-robed" · "Enyo, saffron-robed" | "fair-robed Pemphredo" · "saffron-robed Enyo" | "well-robed", "yellow-robed"; the tables' ἐύπεπλος and κροκόπεπλος |
| ἀθάνατοί τε θεοὶ χαμαὶ ἐρχόμενοί τ’ ἄνθρωποι (Th. 272) | "both the immortal gods and men going upon the ground" | "the immortal gods and men who walk on the ground" | follows the shipped Iliad 5.442 ("of immortal gods and of men going upon the ground" / "men who walk on the ground") |
| Γοργόνες · Σθεννώ, Εὐρυάλη, Μέδουσα · λυγρὰ παθοῦσα (Th. 274–276) | "the Gorgons" · "Sthenno", "Euryale", "Medusa" · "who suffered grievous things" | same | "Stheno" (the edition has double ν), "met a sad fate", "woeful"; λυγρός "grievous" (table) |
| ἐσχατιῇ πρὸς Νυκτός (Th. 275) | "at the edge, towards Night" | same | "at the world's end", "near Night"; the table's ἐσχατιῇ "at the edge" |
| Κυανοχαίτης (Poseidon unnamed, Th. 278) | "the dark-haired one" | "the dark-haired god" | "Poseidon" (withheld), "the Dark-haired one" with a capital (the edition's capital is noted, the English follows the shipped lower case, Iliad 20.144, Odyssey 9.536) |
| ἐν μαλακῷ λειμῶνι καὶ ἄνθεσιν εἰαρινοῖσιν (Th. 279) | "in a soft meadow and among spring flowers" | "in a soft meadow among the flowers of spring" | "meadows of springtime", "vernal flowers" |
| ἀπεδειροτόμησεν (Th. 280) | "cut off … at the neck" | same | "beheaded", "decapitated", "slit the throat" |
| Χρυσάωρ μέγας · Πήγασος ἵππος (Th. 281) | "great Chrysaor" · "the horse Pegasus" | same | "Golden Sword" as a name; the note explains both names |
| ἐπώνυμον (Th. 282) | "a name given for a reason" | "a name with a reason" | the hesiod-002 English (Th. 144) |
| μετὰ χερσὶ φίλῃσιν (Th. 283) | "in his dear hands" | "in his hands" | "own hands" in `l` (φίλος as possessive is said in the note) |
| μητέρα μήλων (of the earth, Th. 284) | "mother of flocks" | same | the Iliad's (2.696) |
| Ζηνὸς ἐν δώμασι (Th. 285) | "in the halls of Zeus" | same | "house", "palace" |
| τρικέφαλος Γηρυονεύς (Th. 287) | "three-headed Geryoneus" | same | "Geryon" (a later Greek form; the note says so), "triple-headed" — **reviewer: the familiar English is Geryon; Hesiod's form is kept** |
| Καλλιρόη (Th. 288) | "Callirrhoe" | same | "Callirhoe", "Kallirhoe"; the familiar spelling |
| πόρος Ὠκεανοῖο (Th. 292) | "the ford of Oceanus" | same | "the stream", "the crossing" in `l`; πόρος "ford" as the Iliad's Ἀλφειοῖο πόρον (2.592) |
| Τίρυνς ἱερή · Ἐρύθεια περίρρυτος (Th. 290, 292) | "sacred Tiryns" · "flowed-around Erytheia" | "sacred Tiryns" · "Erytheia, with the sea running all round it" | the tables' ἱερός and περίρρυτος |
| Ὄρθος · βουκόλος Εὐρυτίων · σταθμὸς ἠερόεις (Th. 293–294) | "Orthus" · "the cowherd Eurytion" · "the misty steading" | same | "Orthos", "herdsman" (kept for ἐπιβουκόλος), "stall", "farmstead"; σταθμός "steading" (table) |
| πέλωρον ἀμήχανον (Th. 295) | "a monster, past all dealing with" | "a monster, impossible to deal with" | "irresistible", "helpless" (the Odyssey's ἀμήχανος); follows the Iliad table's ἀμήχανος of persons (10.167) |
| σπῆι ἔνι γλαφυρῷ (Th. 297) | "in a hollow cave" | same | the shipped English (Iliad 18.402, 24.83) |
| θείη κρατερόφρων Ἔχιδνα (Th. 297) | "the divine, strong-minded Echidna" | "the divine Echidna, of strong mind" | "Viper" as a name (the note gives it), "stout-hearted"; θεῖος "divine", κρατερόφρων "strong-minded" / "of strong mind" (Odyssey 11.299) |
| νύμφη ἑλικῶπις καλλιπάρῃος (Th. 298) | "a nymph, quick-eyed, fair-cheeked" | "a nymph, quick-eyed and fair-cheeked" | "maiden", "bride", "bright-eyed"; the tables' ἑλικῶπις and καλλιπάρῃος |
| πέλωρος ὄφις αἰόλος ὠμηστής (Th. 299–300) | "a huge serpent, … glancing, raw-feeding" | same | "monstrous snake" (πέλωρος keeps hesiod-002's "huge"), "speckled", "flesh-eating"; the Iliad's αἰόλον ὄφιν "the glancing serpent" (12.208) |
| κοίλη ὑπὸ πέτρῃ (Th. 301) | "beneath a hollow rock" | same | "hollow crag", "cliff" |
| ἔρυτ’ (Echidna, Th. 304) | "kept guard" | "kept guard" (+ note: or "was held fast", from εἴρυμαι) | "lurked", "was confined"; the Iliad's ἔρυτο "guarded" (5.23) |
| ἀγήραος ἤματα πάντα (Th. 305) | "ageless for all her days" | same | "forever", "unageing"; ἀγήρως "ageless" and ἤματα πάντα "for all my days" (Iliad 8.539) |

### hesiod-004 (Th. 306–403)

| Greek | `l` | `i` | avoided on purpose |
|---|---|---|---|
| Τυφάων (Th. 306) | "Typhaon" | same (+ note: a form of Typhoeus) | "Typhon", "Typhoeus" (the edition's form here is Τυφάων; Th. 821 has Τυφωεύς) |
| ἄνομος (Th. 307) | "without law" | "knowing no law" | "lawless" (kept for ἀθέμιστος, hesiod-003's Δυσνομίη row), "unruly"; νόμος keeps hesiod-005's "law" |
| ὑποδμηθεῖσα (a female yielding to a male, Th. 327, 374) | "subdued" (to X / in the love of X) | "yielding" (to X / in love to X) | "mated with", "tamed by", "overpowered"; ὑποδάμνημι "subdue under", δαμάζω keeping the table's "subdue"; the note says the verb is of a female yielding |
| ἀμήχανον (as a noun, Cerberus, Th. 310) | "one past all dealing with" | "one impossible to deal with" | follows hesiod-003's πέλωρον ἀμήχανον (Th. 295) without the noun |
| οὔ τι φατειός (Th. 310) | "not at all to be spoken of" | "not to be spoken of" | "unspeakable" (turned down for οὐκ ὀνομαστοί, hesiod-002), "ineffable", "unutterable" |
| Κέρβερος · Ἀίδεω κύων χαλκεόφωνος · πεντηκοντακέφαλος (Th. 311–312) | "Cerberus" · "the dog of Hades, bronze-voiced" · "fifty-headed" | "Cerberus" · "the bronze-voiced dog of Hades" · "fifty-headed" | "Kerberos", "Hell-hound", "brazen-voiced"; χαλκεόφωνος keeps the Iliad's "bronze-voiced" (Stentor, 5.785) |
| Ὕδρη Λερναίη (Th. 313–314) | "the Hydra … of Lerna" | "the Hydra of Lerna" | "the Lernaean Hydra" (a set English phrase), "the Water-snake" (the note gives the meaning) |
| ἄπλητον κοτέουσα (Th. 315) | "an unapproachable grudge bearing" | "bearing an unapproachable grudge" | "terribly angry", "with implacable hatred"; ἄπλητος keeps hesiod-002's "unapproachable" (Th. 153) and κοτέω the Iliad's "bear a grudge" (1.181) |
| Ἀμφιτρυωνιάδης (Heracles, Th. 317) | "the son-of-Amphitryon" | "the son of Amphitryon" | "Amphitryoniades"; a patronymic like Ἰαπετιονίδης (hesiod-006) |
| ἀρηίφιλος Ἰόλαος (Th. 317) | "Ares-loved Iolaus" | "Iolaus, dear to Ares" | the Iliad table's ἀρηΐφιλος (2.778), unchanged |
| Ἀθηναίη ἀγελείη (Th. 318) | "Athena the spoil-driver" | "Athena, the driver of spoil" | the Iliad table's row (5.765), unchanged; the note says the sense is not certain |
| ἀμαιμάκετον πῦρ (Th. 319) | "huge fire" | "huge fire" (+ note: meaning not known) | "irresistible", "raging", "unquenchable"; the Iliad table's ἀμαιμάκετος "huge" (6.179, 14.311) |
| Φίξ ὀλοή · Καδμεῖοι (Th. 326) | "the baneful Phix" · "the Cadmeans" | same (+ note: the Sphinx; the Thebans) | "the Sphinx" (the edition's Boeotian form is kept), "deadly"; ὀλοός keeps hesiod-003's "baneful"; Καδμεῖοι the Iliad's "Cadmeans" (4.388) |
| Νεμειαῖος λέων (Th. 327) | "the Nemean lion" | same | "the lion of Nemea" |
| γουνοῖσιν … Νεμείης (Th. 329) | "on the rich ground of Nemea" | same (+ note: sense of γουνός uncertain) | "the hills of Nemea", "the uplands" (each picks one guess); the Iliad table's γουνῷ ἀλωῆς "on the rich ground" (9.534) |
| ἐλεφαίρετο (of the lion, Th. 330) | "was ravaging" | "ravaged" (+ note: elsewhere "cheat"; sense here not certain) | "was cheating" (the Iliad's ἐλεφηράμενος, 23.388, which does not suit a lion), "preyed on", "deluded" |
| ἲς βίης Ἡρακληείης (Th. 332) | "the force of the might of Heracles" | same | "mighty Heracles" (erases the periphrasis), "Heracles’ strength", "the strength of the might of Heracles" in `i` (the draft; with "subdued him" it was close to a published version's clause); ἲς keeps the Odyssey's `l` "force" (11.393) in both layers; decided at review, βίη Ἡρακληείη the Iliad's "the might of Heracles" (2.658) |
| Ποταμοί (gods, Th. 337, 348) · ποταμοί (Th. 367) | "the Rivers" · "rivers" | same | the edition's capital is followed |
| River names (Th. 338–345) | "Nile", "Alpheus", "Eridanus", "Strymon", "Maeander", "Ister", "Phasis", "Rhesus", "Achelous", "Nessus", "Rhodius", "Haliacmon", "Heptaporus", "Granicus", "Aesepus", "Simois", "Peneus", "Hermus", "Caicus", "Sangarius", "Ladon", "Parthenius", "Evenus", "Ardescus", "Scamander" | the same, with "the" before the unqualified names, as the Iliad's `i` at 12.20–22 | "Danube" for Ister (the note says so), "Grenicus" (the edition's Γρήνικος; the Iliad ships "Granicus"), "Simoeis", "Acheloüs" |
| καλλιρέεθρος (Ister, Th. 339) | "fair-streamed" | "fair-streamed" | "fair-flowing" (kept for ἐυρρείτης, the Iliad's ἐϋρρείτης, and καλλίρροος), "beautifully flowing"; καλλι- "fair" + ῥέεθρον "stream" |
| θεῖος (of a river, θεῖον Σιμοῦντα, θεῖον Σκάμανδρον, Th. 342, 345) | "divine" | "divine" | "heavenly" (kept for δῖος, as the Iliad's δῖος Σκάμανδρος "heavenly Scamander", 12.21) |
| κουρίζουσι (transitive, Th. 347) | "rear … in their youth" | "bring up young men" (ἄνδρας as object) | "nurse", "raise boys to manhood"; the Odyssey's intransitive κουρίζων "as a youth" (22.185) does not fit a transitive use |
| Oceanid names (Th. 349–361) | Latinised familiar forms: "Peitho", "Admete", "Ianthe", "Electra", "Doris", "Prymno", "Urania", "Hippo", "Clymene", "Rhodea", "Callirrhoe", "Zeuxo", "Clytia", "Idyia", "Pasithoe", "Plexaura", "Galaxaura", "Dione", "Melobosis", "Phoe", "Polydora", "Cerceis", "Pluto", "Perseis", "Ianeira", "Acaste", "Xanthe", "Petraea", "Menestho", "Europa", "Metis", "Eurynome", "Telesto", "Chryseis", "Asia", "Calypso", "Eudore", "Tyche", "Amphiro", "Ocyrhoe", "Styx" | same | translated names ("Persuasion", "Fortune"…): the note gives the meanings, as hesiod-003 for the Nereids; "Eudore" as hesiod-003's Nereid Εὐδώρη, "Polydora" and "Ianeira" as the Iliad ships them (16.175, 18.47); "Callirrhoe" as hesiod-003; Φόη is kept as printed, "Phoe" (the draft read Θόη "Thoe": a doubtful correction of a name in a list, refused under README rule 5b; the note says Θόη may be meant); Κροκοπεπλος is read as the epithet κροκόπεπλος, the dropped accent corrected and the capital noted; decided at review |
| θεοειδής (of a goddess, Th. 350) | "godlike in form" | same | the Iliad table's θεοειδής (2.862), unchanged |
| ἱμερόεσσα Καλυψώ (Th. 359) | "Calypso, full of longing" | same | "lovely Calypso" (ἱμερόεις keeps the table's "full of longing", "lovely" being ἐρατός's) |
| Τελεστὼ κροκόπεπλος (Th. 358) | "Telesto, saffron-robed" | "saffron-robed Telesto" | "yellow-robed"; κροκόπεπλος as hesiod-003 (Enyo, Th. 273) |
| προφερεστάτη … ἁπασέων (Th. 361) | "the foremost of all" | "the foremost of them all" | "the most excellent", "the eldest"; the Odyssey's προφερέστατος "the foremost" (8.128) |
| τανύσφυροι Ὠκεανῖναι (Th. 364) | "the slender-ankled daughters-of-Oceanus" | "slender-ankled daughters of Oceanus" | "fair-ankled" (καλλίσφυρος), "well-ankled" (ἐύσφυρος), "long-ankled" (literal but not English), "Oceanids" (kept for the note); "slender-ankled" was turned down for ἐύσφυρος only to keep it apart from this word; Ὠκεανίνη keeps hesiod-006's "daughter-of-Oceanus" |
| θεάων ἀγλαὰ τέκνα (Th. 366) | "splendid children of goddesses" | same | "glorious offspring", "bright daughters"; ἀγλαὰ τέκνα keeps the Iliad's "splendid children" (2.871) |
| καναχηδὰ ῥέοντες (Th. 367) | "flowing with a din" | "that flow with a loud din" | "with a clang" (καναχή of metal in the Iliad, 16.104–105, which does not suit water), "noisily", "roaring", "babbling" |
| πότνια Τηθύς (Th. 368) | "lady Tethys" | same | "queenly Tethys"; πότνια "lady" as the table |
| οἳ περιναιετάουσι(ν) / περιναιετάωσιν (Th. 370) | "as many as dwell around" | "those who dwell around them" | "the neighbours", "the people who live nearby"; the Odyssey's περιναιετάουσιν "who dwell around" (odyssey-005, odyssey-038) |
| Ἠέλιος μέγας · λαμπρὴ Σελήνη (Th. 371, = Th. 19) | "the great Sun" · "the bright Moon" | same | follows hesiod-001's English for Th. 19 |
| ἐπιχθόνιοι (persons, Th. 372) | "those upon the earth" | "those who live on earth" | "mortals" (kept for βροτοί), "earth-dwellers"; the Iliad table's ἐπιχθονίων (24.220) |
| Ἀστραῖος μέγας · Πάλλας · Πέρσης (Th. 376–377) | "great Astraeus" · "Pallas" · "Perses" | same | "Astraios"; the note says this Perses is not the brother of the Works and Days |
| ἰδμοσύναι (Th. 377) | "knowledge" | "knowledge" | "skill", "wisdom", "cleverness"; from the stem of οἶδα |
| ἄνεμοι καρτερόθυμοι (Th. 378) | "the winds, strong-hearted" | "the strong-hearted winds" | the Iliad's καρτερόθυμος "strong-hearted" (5.277), unchanged |
| ἀργέστης Ζέφυρος · Βορέης αἰψηροκέλευθος · Νότος (persons, Th. 379–380) | "bright west wind" · "north wind, quick-pathed" · "south wind" | "the bright west wind" · "the quick-pathed north wind" · "the south wind" | "Zephyrus", "Boreas", "Notus" (the tables' English names of the winds are kept for the gods, in lower case here only because validate_hesiod.py reads "West" as a translator's name: QUESTIONS.md); ἀργέστης keeps the Iliad's "bright" (11.306, + note: meaning not known); αἰψηροκέλευθος "quick-pathed" (αἰψηρός "quick" + κέλευθος "path"), "swift" being kept for ὠκύς and θοός |
| ἐν φιλότητι θεὰ θεῷ εὐνηθεῖσα (Th. 380) | "in love, goddess with god, having lain" | "lying in love, goddess with god" | "a goddess bedded with a god"; εὐνηθεῖσα keeps the Iliad's "having lain with" (2.821) |
| Ἠριγένεια (alone, as Dawn's name, Th. 381) | "the Early-born" | "the Early-born" | "Erigeneia", "Dawn" (the note says who she is); the tables' ἠριγένεια "early-born", capitalised as a name |
| ἀστὴρ Ἑωσφόρος (Th. 381) | "the star Eosphorus" | same (+ note: "Dawn-bringer", the morning star) | "the Morning Star", "Phosphorus", "Lucifer" |
| ἄστρα λαμπετόωντα (Th. 382) | "the blazing stars" | same | "shining" (kept for λάμπομαι, hesiod-002), "gleaming" (γλαυκῶπις), "glittering"; follows hesiod-002's ἄστρα … λαμπετόωντα "the stars blazing" (Th. 110) |
| τά τ’ οὐρανὸς ἐστεφάνωται (Th. 382) | "with which the heaven is wreathed" | same | "crowned", "with which heaven is wreathed" (the draft: it dropped the Iliad's article as if this were the god Οὐρανός, but the word is lower case, the sky); the Iliad's English for 18.485 unchanged; decided at review |
| Ζῆλος · Νίκη καλλίσφυρος · Κράτος · Βίη (persons, Th. 384–385) | "Rivalry" · "fair-ankled Victory" · "Strength" · "Might" | same | "Zelus", "Nike", "Kratos", "Bia", "Emulation", "Zeal", "Envy" (ζῆλος is the zeal to match another, not grudging), "Power" (kept for σθένος), "Force" (kept for ἶφι); κράτος "strength" and βίη "might" as the house tables |
| ἀριδείκετα τέκνα (Th. 385) | "most conspicuous children" | "most distinguished children" | the Iliad table's ἀριδείκετος (8.382), unchanged |
| Ζεὺς βαρύκτυπος (Th. 388) | "deep-thundering Zeus" | same | "loud-thundering" (kept for ἐρίκτυπος, hesiod-005), "high-thundering" (kept for ὑψιβρεμέτης), "heavy-thundering", "loud-crashing" (ἐρίγδουπος); βαρύς "heavy, deep" + κτυπέω "thunder" |
| Στὺξ ἄφθιτος (Ὠκεανίνη) (Th. 389, 397) | "unfailing Styx" / "Styx, the unfailing daughter-of-Oceanus" | "unfailing Styx" / "Styx, the unfailing daughter of Oceanus" | "imperishable", "undying" (the tables keep these off ἄφθιτος, Iliad 2.46) |
| γέρας · τιμή · ἄτιμος · ἀγέραστος (Th. 393–396) | "prize" · "honour" · "dishonoured" · "prizeless" | "prize of honour" · "honour" · "dishonoured" · "left without a prize of honour" | "privilege", "office", "rank"; the Iliad table's γέρας (1.118), ἀγέραστος (1.119), ἄτιμος (16.431), τιμή (9.605) |
| ἀπορραίσειν (Th. 393) | "would … strip" | "would strip … of" | "rob", "deprive"; the Odyssey's ἀπορραίσει "shall strip away" (odyssey-004, the unit at 1.403) |
| ἐπιβησέμεν (causative, τιμῆς καὶ γεράων, Th. 396) | "would set upon" | "would raise to" | "would restore", "would grant"; ἐπιβαίνω causative "make to go upon" |
| ἧ θέμις ἐστίν (Th. 396) | "as is the custom" | same | the Iliad table's ἣ θέμις ἐστί (2.73), unchanged; the digital text's ἧ is a misprint for ᾗ (dropped iota subscript), said in the note |
| μέγας ὅρκος θεῶν (Styx, Th. 400) | "the great oath of the gods" | same | "solemn" (kept for καρτερὸς ὅρκος), "mighty"; the Iliad's μέγαν ὅρκον "a great oath" |
| μεταναιέται (Th. 401) | "fellow-dwellers" | "to dwell with him" | "housemates", "companions", "co-residents"; μετά "with" + ναίω "dwell" |
| μέγα κρατεῖ ἠδὲ ἀνάσσει (Th. 403) | "greatly rules and is lord" | "rules mightily and is lord" | "reigns", "is king"; follows the Iliad's μέγα κρατέων ἤνασσε (16.172) "greatly ruling, was lord" / "ruling mightily, was lord" |

### hesiod-005 (Th. 404–506)

| Greek | `l` | `i` | avoided on purpose |
|---|---|---|---|
| κυανόπεπλος (Λητώ, Th. 406) | "dark-robed" | "dark-robed" | "blue-robed", "dark-veiled", "sable-robed"; κυανο- is "dark" as in the Iliad table's κυανόπεζα (11.629) and the Odyssey table's κυανόπρῳρος (3.299); πέπλος "robe" |
| μείλιχος · ἤπιος · ἀγανώτατος (of Leto, Th. 406–408) | "gentle" · "kind" · "the gentlest" | same | "mild", "soothing", "sweet"; the tables' μείλιχος / μειλίχιος "gentle", ἤπιος "kind", ἀγανός "gentle" (so the superlative is "gentlest"); "gentle" stands three times and the note says so; μείλιχον αἰεί "always gentle", the Iliad’s English (19.300) |
| ἐυώνυμος (Asteria, Th. 409) | "well-named" | "well-named" | "of good name", "famous", "renowned"; the opposite of the hesiod-002 δυσώνυμος "ill-named" |
| φίλην κεκλῆσθαι ἄκοιτιν (Th. 410) | "to be called his dear wife" | same | "spouse", "consort", "bedfellow"; follows the Iliad's κεκλήσῃ ἄκοιτις (3.138) and σὴν κεκλῆσθαι ἄκοιτιν (14.268) |
| μοῖρα (a god's share, Th. 413) beside αἶσα (Th. 422) | "a share" · "a portion" | same | "fate", "lot" (αἶσα's `i` in the Iliad table, refused here so that the two words stay apart in one passage); ἔμμορε τιμῆς keeps the Odyssey's "has a share of honour" |
| κατὰ νόμον (Th. 417) | "according to law" | "as the law requires" | "according to custom" (kept for θέμις), "duly", "rightly"; the Odyssey table reserves "law" for νόμος (14.130, in its θέμις row); the note says it is the usage of worship, not a written law |
| μουνογενής (Th. 426, 448) | "an only child" | same | "only-begotten", "single-born", "only daughter" |
| νίκην … ὀπάσαι (Th. 433) | "to bestow victory" | same | "grant" (kept in the same line for the Iliad's κῦδος ὀρέξαι "grant glory"); ὀπάζω has "bestowing" in the Odyssey table (24.283); κῦδος ὀπάζει (Th. 438) keeps the table's "grants glory" |
| βίῃ καὶ κάρτεϊ (Th. 437) | "by might and strength" | "through might and strength" | "by force and might" (the draft, following the Odyssey’s shipped English for the pair, odyssey-063, odyssey-089): departed from because βίη is "might" in the Iliad table (3.431) and the hesiod-002 table, and stands as "might" in this part at Th. 490 and 496, while κάρτος is "strength" beside σθένος "power" in the Iliad table (15.108); decided at review |
| ἀγών (of the games, Th. 435) | "the gathering" | "contests at the gathering" | "games" (the Iliad table refuses it for ἀεθλεύειν, 4.389), "the arena", "the lists"; the Iliad's θεῖος ἀγών "the divine gathering" |
| ἐρίκτυπος Ἐννοσίγαιος (Poseidon, Th. 441, 456) | "the loud-thundering earth-shaker" | same | "loud-crashing" (kept for ἐρίγδουπος), "loud-roaring", "deep-sounding"; κτυπέω is "thunder" in the Iliad table (7.479, 8.75); "Earth-shaker" with a capital (the draft, after the edition’s capital): the Homeric tables have lower-case "earth-shaker", and in Hesiod "Earth" with a capital is the goddess; decided at review |
| γλαυκὴ δυσπέμφελος (the sea, Th. 440) | "the gleaming, rough sea" | same (+ note: δυσπέμφελος uncertain) | "stormy" (the draft), "grey", "the stormy grey sea"; δυσπέμφελος keeps the Iliad’s "rough" (16.748, of the sea); γλαυκή follows the Iliad’s γλαυκὴ θάλασσα "the gleaming sea" (16.34); "sea" is supplied for the noun-less adjective |
| κυδρὴ θεός (Th. 442) | "the glorious goddess" | same | "august", "honoured"; the table's κυδρός |
| θυμῷ (γ’) ἐθέλουσα · ἐθέλουσά γε θυμῷ (Th. 443, 446) | "wishing it in her heart" | "as she wishes in her heart" | "if she so wishes in her heart" (the draft; its shape echoed a published version), "at will", "as she pleases" (lose θυμός) |
| εἰροπόκων ὀίων (Th. 446) | "fleecy sheep" | same | "wool-bearing" (the Odyssey's shipped 9.443, refused by the Iliad table at 5.137); follows the Iliad table |
| κουροτρόφος (of Hecate, Th. 450, 452) | "nurse-of-youths" | "nurse of youths" | "the nurse of the young" (the draft; a published version’s words exactly), "nurse of young men" (the Odyssey’s `i` for Ithaca, 9.27, too narrow for a goddess of all who come after her), "rearer of children", "child-nurturer"; the `l` is the Odyssey’s |
| πολυδερκὴς Ἠώς (Th. 451) | "much-seeing Dawn" | same | "far-seeing", "all-seeing", "bright-eyed"; πολυ- + δέρκομαι "look" |
| φαίδιμα τέκνα (Th. 453) | "glorious children" | same | "splendid" (kept for ἀγλαός); the table's φαίδιμος |
| Ζεὺς μητιόεις (Th. 457) | "Zeus full of cunning" | same | "counsellor" (kept for μητίετα), "wise", "of the counsels" (kept for πολύφρων); the -όεις adjective "full of", μῆτις "cunning" as in the table and in the Odyssey's φάρμακα μητιόεντα "cunning drugs" |
| θεῶν πατὴρ ἠδὲ καὶ ἀνδρῶν (Th. 457, 468) | "the father of gods and of men" | same | "the father of men and of gods" (the Homeric order of πατὴρ ἀνδρῶν τε θεῶν τε, kept for that phrase); the English follows Hesiod's order |
| Οὐρανίωνες (Th. 461) · Οὐρανίδης (Cronus, Th. 486) · Οὐρανίδαι (the Cyclopes, Th. 502) | "the children-of-Heaven" · "the son-of-Heaven" · "the sons-of-Heaven" | "the children of Heaven" · "the son of Heaven" · "the sons of Heaven" | "the Uranians" / "the gods of heaven" (the Iliad table, 5.373), "the sons of Uranus", "the heavenly ones" (δῖος), "sons-of-Heaven" for Οὐρανίωνες (the draft: it merged two words, and Cronus’ children at 461 include daughters); Οὐρανίωνες keeps the shipped "the children of Heaven" (Iliad 1.570, Odyssey 7.242); Οὐρανίδης is a patronymic like Κρονίδης "son-of-Cronus"; in Hesiod Οὐρανός is "Heaven" (hesiod-002) |
| πένθος ἄλαστον (Th. 467) | "an unforgettable grief" | "a grief she could not forget" | follows the Iliad table (24.105) in `l` and the Odyssey table (24.423) in `i` |
| μῆτιν συμφράσσασθαι (Th. 471) | "to devise cunning with her" | "to devise cunning together with her" | "a plan", "a scheme", "counsel", "to devise some cunning with her" (the draft’s `i`; its shape echoed a published version); μῆτις keeps the table’s "cunning" |
| ἐρινῦς (lower case, the vengeance owed, Th. 472) | "the Erinyes" | same (+ note) | "the Furies" (the tables refuse the Latin name), "curses", "avenging spirits" |
| Αἰγαῖον ὄρος (Th. 484) | "the Aegaean mountain" | same (+ note: place unknown) | "Mount Aegaeum", "Mount Aigaion", "the Aegean mountain" (suggests the sea) |
| ἀκηδής (of the infant Zeus, Th. 489) | "free from care" | "free from care" | "untroubled" (the draft; with ἀνίκητος it gave a published version’s pair exactly), "uncaring" (the Iliad’s active sense, 21.123), "uncared for" (the Odyssey’s passive sense), "carefree"; here: no harm has touched him |
| ἐπιπλομένων ἐνιαυτῶν (Th. 493) | "as the years came on" | same | "as the years rolled round" (kept for περιπλομένων ἐνιαυτῶν, hesiod-002), "in the course of time" |
| ἐννεσίαι πολυφραδέες (Th. 494) | "the very shrewd promptings" | same | "counsels", "much-devising" (close to πολυμήχανος "many-devising"), "cunning" (kept for μῆτις); ἐννεσίαι keeps the Iliad's "promptings" (5.894) |
| τέχναι (Th. 496) | "the craft" | "craft" | "the arts" (the draft; with the rest of the line it gave a published version’s wording), "devices" (kept for μηχαναί), "wiles", "tricks" (kept for δόλος); τέχνη "craft" as in the Iliad’s κακότεχνος (15.14) and κλυτοτέχνης |
| δολωθείς (Th. 494) | "tricked" | same | "beguiled", "deceived"; δολόω from δόλος |
| αἰθαλόεις κεραυνός (Th. 504) | "the sooty thunderbolt" | same | "smoking", "blazing", "lurid"; αἰθαλόεις keeps the Odyssey table's "sooty" |
| στεροπή · βροντή (Th. 504–505) | "the lightning" · "the thunder" | same | "flash", "thunderclap" |
| οὐκ ἀλαὸς σκοπιὴν ἔχεν (Th. 466) | "not blind, kept watch" | "kept no blind man’s watch" | "kept no blind watch" (the draft); `i` follows the shipped οὐδ’ ἀλαοσκοπιὴν εἶχε (Iliad 10.515, 13.10, 14.135; Odyssey 8.285) |
| Κρήτη εὐρεῖα (Th. 480) | "broad Crete" | same | "wide Crete" (the draft); the Iliad’s English (13.453) |

### hesiod-006 (Th. 507–612)

| Greek | `l` | `i` | avoided on purpose |
|---|---|---|---|
| Ὠκεανίνη (Clymene, Th. 507) | "a daughter-of-Oceanus" | "a daughter of Oceanus" | "an Oceanid" (kept for the note), "Ocean's daughter"; Ὠκεανός is "Oceanus" in hesiod-002 |
| Ἰαπετιονίδης (Prometheus, Th. 528, 543, 559) | "the son-of-Iapetus" (vocative "Son-of-Iapetus") | "the son of Iapetus" | "Iapetionides", "Iapetides"; a patronymic like Κρονίδης "son-of-Cronus" |
| ἐὺς πάις Ἰαπετοῖο (Th. 565) | "the good son of Iapetus" | same | "noble", "brave"; the Iliad table's ἐῢς πάϊς Ἀγχίσαο |
| ὑπερκύδας (Menoetius, Th. 510) | "exceeding-glorious" | "of exceeding glory" | "very famous" (περικλυτός), "most glorious" (κύδιστος); ὑπερ- "exceeding" as in ὑπερμενής, ὑπέρβιος |
| ποικίλος αἰολόμητις (Prometheus, Th. 511) | "intricate, of nimble cunning" | "intricate and nimble in cunning" | "wily", "crafty", "shifty", "of shifting cunning" ("shifting" is the Iliad table's for ποικιλομήτης), "of many wiles" (πολύμητις); ποικίλος keeps the table's "intricate", αἰόλος "quick-moving" |
| ποικιλόβουλος (Th. 521) | "of intricate plans" | "of the intricate plans" | "crafty-minded", "of subtle counsel"; ποικίλος "intricate" + βουλή "plan" |
| ἁμαρτίνοος (Epimetheus, Th. 511) | "of erring mind" | "whose mind misses the mark" | "scatterbrained", "foolish", "witless" (kept for ἀεσιφροσύνη, hesiod-005); ἁμαρτάνω "miss" + νόος "mind" |
| ἀγκυλομήτης (of Prometheus, Th. 546) | "of crooked cunning" | same | unchanged from Cronus (Th. 137, 168) |
| ἠνορέη ὑπέροπλος (Th. 516) | "arrogant manliness" | same | "overweening" (turned down in the Iliad table for ὑπερηνορέοντες), "excessive strength"; ἠνορέη keeps "manliness", ὑπέροπλος the Iliad's ὑπέροπλον "arrogantly" (15.185) |
| κρατερῆς ὑπ’ ἀνάγκης (Th. 517) | "under strong compulsion" | same | "by hard constraint", "perforce"; the Odyssey's ὑπ’ ἀνάγκης "under compulsion" with κρατερός "strong" |
| πείρασιν ἐν γαίης (Th. 518) | "at the ends of the earth" | same | "at the limits of the earth" (the draft; the Odyssey table has πείρατα γαίης "the ends of the earth", 4.563, which is followed), "at the borders" (the Odyssey's "borders of your land", 9.284, is of a country); decided at review |
| Ἑσπερίδες λιγύφωνοι (Th. 518; recurs Th. 275) | "the clear-voiced Hesperides" | "the Hesperides with their clear voices" | "shrill-voiced" ("shrill" turned down for λιγυρός), "sweet-voiced", "clear-sounding" (λιγυρός); `l` shares "clear-voiced" with λιγύφθογγοι (heralds, Iliad 2.50), as both compounds are λιγυ- "clear" + a word for voice; in `i` the bare pair "the clear-voiced Hesperides" (the draft) is avoided as a published version's wording; decided at review |
| ἀλυκτοπέδαι (Th. 521) | "inescapable fetters" | same | "unbreakable chains", "bonds" (kept for δεσμοί, the next line); the note gives the usual etymology |
| αἰετὸς τανύπτερος · τανυσίπτερος ὄρνις (Th. 523, 525) | "an eagle, long-winged" · "the long-winged bird" | "a long-winged eagle" · "the long-winged bird" | "broad-winged", "wide-winged"; the Odyssey's τανυσίπτεροι "long-winged" (5.65), and the by-form τανύπτερος given the same English |
| Ζεὺς Ὀλύμπιος ὑψιμέδων (Th. 529) | "Zeus the Olympian, high-ruling" | "Zeus the Olympian, who rules on high" | "high-thundering" (kept for ὑψιβρεμέτης), "lord on high", "ruling from on high"; ὑψι- "on high" + μέδω "rule" |
| Θηβαγενής (Heracles, Th. 530) | "Thebes-born" | same | "Theban" (loses -γενής) |
| ἄλκιμος υἱός (Heracles, Th. 526) | "the sturdy son" | same | "the valiant son" (the draft; "valiant" is ἄλκιμος of a man alone, Iliad 22.138); not new: the Iliad table's line-end Μενοιτίου ἄλκιμος υἱός "Menoetius’ sturdy son" (11.605) and Διώρεος ἄλκιμος υἱός (17.429); decided at review |
| ἑτεροζήλως διεδάσσαο μοίρας (Th. 544) | "how one-sidedly you have divided the portions" | same | "unfairly", "with partiality", "invidiously"; μοῖραι of meat "portions" as the Odyssey's μοίρας δασσάμενοι (3.66) |
| ἄλειφαρ (the fat on the bones, Th. 553) | "the white grease" | same | "ointment" (the Iliad's ἀλείφατος, 18.351, where it is an unguent; here it is the fat of 541), "fat" (kept for δημός in the same passage), "oil"; a departure, noted |
| Μελίαι (Μελίῃσι, Th. 563) | "the Meliae" | same (+ note: men of the ash-tree, or the ash-trees themselves) | "the ash-tree men", "the ash-trees" (each decides a disputed reading); follows hesiod-002's Νύμφαι … Μελίαι "the Meliae" |
| πυρὸς μένος ἀκαμάτοιο (Th. 563) | "the might of untiring fire" | same | "unwearying", "tireless"; the Iliad's πυρὸς μένος "the might of the fire" (23.238) and ἀκάματον πῦρ "untiring fire" |
| ἀκαμάτοιο πυρὸς τηλέσκοπος αὐγή (Th. 566, 569) | "the far-seen gleam of (untiring) fire" | "the gleam of (untiring) fire, seen from afar" | "far-shining", "far-seen glow", "beam" (αὐγή is the gleam or ray of light); in `i` the draft's "stole the far-seen gleam of untiring fire in a hollow fennel-stalk" was a published version's sentence almost word for word, so `i` is rebuilt; decided at review |
| νάρθηξ κοῖλος (Th. 567) | "a hollow fennel-stalk" | same | "reed", "stalk of giant fennel" |
| δάκεν … θυμόν (Th. 567) | "bit him … in the heart" | "bit deep into the heart of …" | "stung" (the draft; with the rest of the sentence it echoed a published version), "galled", "vexed"; δάκνω "bite" in both layers; decided at review |
| κοσμέω (of dressing the woman, Th. 573) · κόσμος (Th. 587) | "adorned" · "adornment" | same | "decked out", "arrayed"; the Iliad table's "set in order" / "marshal" is for ranks of men |
| ἀργυφέη ἐσθής (Th. 574) | "silver-white clothing" | same | "silvery raiment", "white robe"; ἀργύφεος keeps the Odyssey's "silver-white" (5.230), ἐσθής "clothing" (Odyssey 6.74) |
| καλύπτρη δαιδαλέη (Th. 574–575) | "a veil, wrought" | "a finely wrought veil" | "embroidered", "intricate" (kept for ποικίλος); the table's δαιδαλέος |
| στέφανος · στεφάνη (Th. 576, 578) | "garland" · "crown" | same | "wreath", "diadem", "circlet"; kept apart: στέφανος of flowers, στεφάνη of metal |
| καλὸν κακόν (Th. 585) | "the fine evil" | "the fine-looking evil" | "the beautiful evil" (the draft; a published version's words), "the lovely evil", "the fair evil"; καλός "fine" as in `l`, "-looking" because the beauty is the trap; decided at review |
| ἀντ’ ἀγαθοῖο (Th. 585, 602) | "in return for a good" | same | "instead of a blessing", "as the price of"; ἀντὶ πυρός (570) "in return for fire" |
| δόλος αἰπύς · ἀμήχανος ἀνθρώποισιν (Th. 589) | "the steep trick" · "past help for men" | "the steep trick" · "against which men have no help" | "sheer guile", "utter deceit", "irresistible"; αἰπύς keeps "steep" (the Odyssey's αἰπὺς ὄλεθρος "steep destruction"), ἀμήχανος the Iliad's ἀμήχανα ἔργα "past help" (8.130) |
| σύμφορος (Th. 593) | "companion" | "companion" | "helpmate", "fit partner" (ready-made English); one who bears along with another |
| κηφῆνες · ξυνήονες ἔργων (Th. 595, 601) | "drones" · "partners in works" | same | "sharers", "accomplices"; ξυνήων "partner" |
| σμῆνος · σίμβλος (Th. 594, 598) | "hive" · "hive" | same | "skep" for σίμβλος (the draft; with the rest of the line it gave a published version's wording); the note gives both Greek words; decided at review |
| μέρμερα ἔργα γυναικῶν (Th. 603) | "the troublesome works of women" | same | "baneful deeds" (the Iliad table, 8.453): departed from because ἔργα is "works" through this passage (595, 601) and "baneful" stands for ὀλοός in the next line (604); "mischievous"; μέρμερος "causing anxiety, troublesome"; the note says so |
| γηροκόμος (Th. 605) | "one to tend his old age" | "no one to look after him" (with χήτεϊ) | "a nurse for his old age", "carer" |
| κεδνὴ ἄκοιτις ἀρηρυῖα πραπίδεσσι (Th. 608) | "a trusty wife, sound in her wits" | same | "fitted to his wits" / "suited to his wits" (the draft: the wits are the wife's own, a dative of respect, and "suited to his mind" is a published version's phrase), "of good understanding", "sensible"; follows the Odyssey's φρεσὶν ᾗσιν ἀρηρώς "sound in his own wits" (10.553); κεδνός "trusty", πραπίδες "wits"; decided at review |
| ἀταρτηροῖο γενέθλης (Th. 610) | "a harsh breed" | same (+ note: meaning not known) | "mischievous", "baneful"; the Iliad table's ἀταρτηρός "harsh" (1.223) |
| θυμῷ καὶ κραδίῃ (Th. 612) | "in spirit and in heart" | "in his spirit and his heart" | "heart and soul" (ready-made English), "in heart and heart"; θυμός takes "spirit" here, as the Iliad table allows, only so that the pair stays two words |

### hesiod-007 (Th. 613–712)

| Greek | `l` | `i` | avoided on purpose |
|---|---|---|---|
| ἀκάκητα (Prometheus, Th. 614) | "Akakêta" | "the Harmless" (+ note: meaning not known) | "guileless", "innocent", "kindly"; not new: the tables' ἀκάκητα row (Odyssey 24.10, Iliad 16.185), Hermes' epithet given here to Prometheus |
| πολύιδρις (Th. 616) | "of many skills" | "for all his many skills" | "much-knowing", "very cunning", "resourceful", "shrewd"; πολυ- + ἴδρις "knowing" |
| ἀγώμενος (ἄγαμαι, with ἠνορέην … εἶδος … μέγεθος, Th. 619) | "resenting" | "resenting" | "admiring", "marvelling at" (the other sense of ἄγαμαι, which the context rules out), "jealous of", "envying"; follows the Odyssey's ἀγάασθαι "be resentful of" (8.565) and the Iliad's ἀγάσσατο "begrudged" (17.71) |
| κατένασσε (Th. 620) | "settled" | "made … dwell" | "imprisoned", "banished", "lodged"; καταναίω "make to dwell" |
| Γαίης φραδμοσύνῃσιν (Th. 626) | "by the shrewdness of Earth" | "through the shrewdness of Earth" | "counsels" (kept for μήδεα), "advice", "devices" (kept for μηχαναί), "wisdom"; φραδμοσύνη from φράζομαι "consider, devise" |
| Τιτῆνές τε θεοὶ καὶ ὅσοι Κρόνου ἐξεγένοντο (Th. 630 = 668; 648 with ἐκγενόμεσθα) | "both the Titan gods and as many as were born from Cronus" | "the Titan gods and all who were born from Cronus" (648: "the Titan gods and all of us who were born from Cronus") | "the Titans and the children of Cronus" (loses θεοί and the relative), "Cronus' offspring", "Kronids" |
| Τιτῆνες ἀγαυοί (Th. 632) | "the Titans, noble ones" | "the noble Titans" | "proud", "illustrious", "lordly"; follows the Iliad's κήρυκες ἀγαυοί (3.268) |
| ὑψηλὴ Ὄθρυς (Th. 632) | "high Othrys" | "high Othrys" | "lofty Othrys", "Mount Othrys" (the note says it is a mountain range) |
| δέκα πλείους ἐνιαυτούς (Th. 636) | "ten full years" | "for ten full years" | "more than ten years" (the comparative reading, which the note gives), "ten years and more" |
| ἶσον δὲ τέλος τέτατο πτολέμοιο (Th. 638) | "and equal the end of the war was stretched" | "and the outcome of the war was stretched evenly between them" | "hung in the balance", "was evenly poised", "was undecided" (each drops the verb's picture); τείνω "stretch" as the Iliad's μάχη τέτατο (12.436) |
| ἄρμενα πάντα (Th. 639) | "all fitting things" | "all that was fitting" ("everything fitting", the draft: with "when he had provided those three" it gave a published version's clause; decided at review) | "everything they needed", "all that was due"; ἄρμενος from ἀραρίσκω "fit" |
| Γαίης τε καὶ Οὐρανοῦ ἀγλαὰ τέκνα (Th. 644) | "of Earth and of Heaven splendid children" | "splendid children of Earth and Heaven" | "glorious offspring"; ἀγλαὰ τέκνα keeps the Iliad's "splendid children" (2.871), as hesiod-004's θεάων ἀγλαὰ τέκνα |
| φιλότης ἐνηής (Th. 651) | "kindly friendship" | "kindly friendship" | "kindly love" (φιλότης is "love" at 625 and in the hesiod-002 table, but here it is the bond between allies; the note says so), "goodwill", "kindness" (kept for ἐνηείη); ἐνηής keeps the tables' "kindly" (8.200) |
| ὣς φάτο· τὸν δ’ ἐξαῦτις ἀμείβετο Κόττος ἀμύμων (Th. 654, whole-line reply-formula) | "So he spoke; and him in return answered blameless Cottus:" | "So he spoke, and blameless Cottus answered him in return:" | "again" (the tables' ἐξαῦτις, 5.134: Cottus has not spoken before), "replied" (reserved for other verbs), "noble Cottus"; ἀμύμων keeps "blameless" (+ note: meaning not known); ὣς φάτο joined to the reply in one unit, as the hesiod-002 row |
| Δαιμόνι’ (addressed to Zeus, Th. 655) | "Strange one" | "Strange one" (+ note: force uncertain) | "Strange man" (the tables' δαιμόνιε, said there to men; here to a god), "my lord", "good sir", "divine one" (each picks a force the word may not have) |
| οὐκ ἀδάητα πιφαύσκεαι (Th. 655) | "not unknown things do you make known" | "what you tell us is not unknown to us" | "you tell us nothing new" (ready-made English), "you speak of things we know"; πιφαύσκω keeps the Iliad's "make known" (10.478, 10.502) |
| περὶ μὲν πραπίδες, περὶ δ’ ἐστὶ νόημα (Th. 656) | "yours are surpassing wits, and surpassing is your thought" | "you are surpassing in wits and surpassing in thought" | "excel in wisdom and understanding", "your mind is beyond all others"; πραπίδες keeps "wits", νόημα "thought" (Iliad 7.456) |
| Κρόνου υἱὲ ἄναξ (vocative, Th. 660) | "son of Cronus, lord" | "lord son of Cronus" | "Lord Zeus" (the Greek withholds the name), "King", "Kronides" |
| ἀνάελπτα παθόντες (Th. 660) | "having suffered things unhoped-for" | "having met with what we never hoped for" | "having endured the unexpected", "rescued beyond hope"; πάσχω "suffer" in `l` as at 651, "meet with" in `i` because the thing undergone is the rescue (the note says πάσχω is of good or bad) |
| ἀτενὴς νόος (Th. 661) | "intent mind" | "intent mind" | "steadfast", "stubborn", "unswerving", "resolute"; ἀτενής "stretched tight" (τείνω) |
| ῥυσόμεθα κράτος ὑμόν (Th. 662) | "we shall guard your strength" | same | "rescue your power", "defend your rule", "save your sovereignty"; κράτος keeps "strength", ῥύομαι "guard, protect" |
| θήλειαι τε καὶ ἄρσενες (Th. 667) | "both female and male" | "female and male alike" | "goddesses and gods" (the Greek has adjectives, not nouns), "women and men"; follows the Iliad's θήλεια … ἄρσην "female … male" (8.7–8) |
| δεινοί τε κρατεροί τε (Th. 670) | "dread and strong" | "dread and strong" | "terrible and mighty", "fearsome" (kept for αἰνός); δεινός "dread", κρατερός "strong" as the tables |
| Ἐρέβευσφιν … φόωσδε (Th. 669) | "out of Erebus … to the light" | "up to the light out of Erebus" | "from the darkness", "into the daylight" |
| ἔνοσις (Th. 681, 706) | "quaking" | "quaking" | "shaking" (kept for σείω, 680), "earthquake", "tremor"; the noun of ἐνοσίχθων "earth-shaker" |
| περίαχε (Th. 678) | "rang round" | "rang … all round" | "roared", "echoed", "resounded" |
| σμαραγέω · σμαραγίζω (Th. 679, 693) | "crashed" | "crashed" / "gave a … crash" (679, where "the earth crashed loudly" is a published version's clause) | "thundered" (kept for κτυπέω), "roared", "rumbled", "resounded" |
| ἐπέστενε (Th. 679) | "groaned" | "groaned" | "moaned", "sighed"; στένω "groan" as στονόεις "full of groaning" |
| τινάσσετο (Olympus, Th. 680) | "shook" | "shook" | "was swung" (the draft, from the Iliad's τινάσσων φάσγανον "swinging his sharp sword", 22.311, which is of a weapon in the hand; of a mountain it is not English), "quaked" (kept for ἔνοσις), "tottered", "reeled"; follows the Iliad's battle of the gods, Ποσειδάων ἐτίναξε γαῖαν "Poseidon shook the earth" (20.57), where σείω beside it is "were shaken" / "shook" (20.59), as σειόμενος "being shaken" here (679); decided at review |
| πεδόθεν (Th. 680) | "from its base" | "from its base" | "from its foundations", "to its roots" |
| ποδῶν αἰπεῖα ἰωή (Th. 682) | "of feet the steep roar" | "the steep roar of feet" | "thunder of feet", "loud tramp", "sheer din"; αἰπύς keeps "steep" (hesiod-006's δόλος αἰπύς), ἰωή the Iliad's "roar" (16.127) |
| ἰωχμός (Th. 683) | "press-of-the-fight" | "the press of the fight" | "onset", "charge", "tumult"; the Iliad's ἀν’ ἰωχμόν "through the press of the fight" (8.89) |
| βολαί (Th. 683) | "throwings" | "the throwing of missiles" | "volleys", "shots", "blows"; from βάλλω "throw" |
| ἑὸν μένος (Zeus, Th. 687) beside μένεος πλῆντο φρένες (688) | "his fury" · "with fury were filled the wits" | "his fury" · "his wits were filled with fury" | "might" (the tables' μένος elsewhere; here βίη in 689 keeps "might"), "rage", "wrath" (kept for μῆνις); follows the Iliad's μένεος … πίμπλαντ’ "filled with fury" (1.103) |
| συνωχαδόν (Th. 690) | "without a break" | "without a break" | "continuously" (kept for συνεχέως, 636), "in close succession", "incessantly"; from the root of συνέχω |
| ἴκταρ (Th. 691) | "close on one another" | "close on one another" | "close by" (the draft; the Odyssey table's ἀγχίμολον, 14.410), "one close upon another" (kept for ἐπασσύτεροι), "thick and close" / "thick and fast" (with ταρφέες, the draft's `i`; a published version's pair), "rapidly", "swiftly", "together"; a rare adverb "close, near"; decided at review |
| ἱερὴ φλόξ (Th. 692) | "a sacred flame" | "a sacred flame" | "holy" (reserved for ἠγάθεος, ζάθεος), "divine fire"; ἱερός keeps "sacred" |
| γαῖα φερέσβιος (Th. 693) | "the life-bearing earth" | "the life-bearing earth" | "life-giving", "fruitful", "nourishing" ("much-nourishing" is πουλυβότειρα), "bountiful"; φέρω "bear" + βίος "life" |
| λάκε (Th. 694) | "crackled" | "crackled" | "roared", "screamed", "cried out"; λάσκω of a sharp, loud sound |
| θερμὸς ἀυτμή (Th. 696) | "the hot blast" | "the hot blast" | "hot breath", "scorching vapour"; ἀυτμή keeps the Odyssey's "blast" (11.400) |
| Τιτῆνες χθόνιοι (Th. 697) | "the Titans of the earth" | "the Titans of the earth" | "the earth-born Titans" (the draft: -born is not in χθόνιος, and the pair is a published version's words), "chthonian", "of the underworld", "earthy"; the note gives "beneath the earth" as another reading; decided at review |
| αὐγὴ μαρμαίρουσα (Th. 699) | "the sparkling glare" | "the sparkling glare" | "flashing" (reserved for ἀστεροπητής), "gleam" (hesiod-006's τηλέσκοπος αὐγή of fire seen from afar; here it is the blinding light of the bolt, the Iliad's αὐγή "glare", 2.456), "dazzling brightness" |
| καῦμα θεσπέσιον (Th. 700) | "a wondrous heat" | "a wondrous heat" | "awful", "unspeakable", "terrible"; θεσπέσιος keeps "wondrous" |
| ὄσσα (a sound, Th. 701) | "the sound" | "its sound" | "voice" (hesiod-001's ὄσσα of the Muses: here there is no speaker), "rumour" (the Iliad, 2.93), "din" (κτύπος) |
| πίλνατο (Th. 703) | "were drawing near" | "were closing in on each other" | "were crashing together", "collided", "met"; πίλναμαι keeps the Iliad's "draw near" (19.93, 23.368) |
| ὄτοβος ἄπλητος (Th. 709) | "an unapproachable tumult" | same | "din" (kept for ὅμαδος and κτύπος), "clamour" (κλαγγή), "uproar" (κυδοιμός), "clatter"; ἄπλητος keeps "unapproachable" (hesiod-002) |
| κάρτος … ἔργων (Th. 710) | "strength … of deeds" | "the strength of their deeds" | "mighty deeds were done", "prowess"; κάρτος "strength" as the Iliad's κάρτεϊ (15.108) |
| ἐκλίνθη δὲ μάχη (Th. 711) | "And the fighting leaned" | "Then the fighting leaned to one side" | "the battle turned" (decides which way), "the tide turned" (adds a picture), "the fight swayed"; κλίνω keeps the Iliad's "lean" (3.360), μάχη "fighting" |
| ἐμμενέως (Th. 712) | "constantly" | "constantly" | "steadfastly", "unceasingly", "stubbornly"; follows hesiod-006's ἐμμενές "constantly" (610) |
| οἳ δὲ ξύνισαν μεγάλῳ ἀλαλητῷ (Th. 686) | "and they came together with a great outcry" | "and they met with a great outcry" | "brought themselves together" (the Iliad's `l` at 14.393, which takes ξύνισαν from ξυνίημι; it is the imperfect of ξύνειμι "come together", from εἶμι, like ξυνιόντων at 705): a departure in `l` only, `i` kept — **reviewer: look at this one** |
| τόσσος δοῦπος ἔγεντο θεῶν ἔριδι ξυνιόντων (Th. 705) | "So great a crash arose, as the gods in strife came together." | "Such was the crash that arose as the gods came together in strife." | the Iliad's English for 20.66, with δοῦπος "crash" (the table, 4.455) for κτύπος "din" |
| κῆλα Διὸς μεγάλοιο (Th. 708) | "the shafts of great Zeus" | same | "arrows", "darts", "weapons"; the Iliad's κῆλα θεοῖο "the shafts of the god" (1.53) |

### hesiod-008 (Th. 713–819)

| Greek | `l` | `i` | avoided on purpose |
|---|---|---|---|
| Ὀβριάρεως (Th. 734) | "Obriareos" | same | "Briareos" (the edition's by-form is kept, as Τυφάων "Typhaon"); the note says it is Briareos |
| χάλκεος ἄκμων (Th. 722, 724) | "a bronze anvil" | same | "brazen anvil", "anvil of bronze" |
| τριστοιχεί (Th. 727) | "in three rows" | "in three layers" | "threefold", "in a triple line"; τρι- + στοῖχος "row" |
| ὑπέρθυμοι (the Titans, Th. 719) | "high-hearted" | "high-hearted" | "high-spirited" (the Iliad's for a man praised, 4.365), "overweening", "proud"; follows the Iliad's neutral ὑπέρθυμος (20.88) |
| θεὸς χθόνιος (Hades, Th. 767) | "the god of the earth" | "the god below the earth" | "the underworld god", "chthonian", "infernal"; χθόνιος keeps hesiod-007's "of the earth" in `l`; `i` says which earth, as the Iliad's Ζεὺς καταχθόνιος (9.457) |
| δόμοι ἠχήεντες (Th. 767) | "resounding halls" | same | "echoing halls"; ἠχήεις keeps the Iliad's θάλασσα ἠχήεσσα "the resounding sea" (1.157) |
| Νὺξ ἐρεμνή (person, Th. 758) | "dusky Night" | same | "dark Night" (μέλαινα), "gloomy Night" (δνοφερή), "murky Night" (ἐρεβεννή); the Odyssey's ἐρεμνὴ νύξ "dusky night", capitalised as the goddess |
| Ἠέλιος φαέθων (person, Th. 760) | "the shining Sun" | same | "radiant", "bright"; the Iliad's φαέθων ἠέλιος "the shining sun" (11.16), capitalised as the god |
| φάος πολυδερκές (Th. 755) | "much-seeing light" | same | "all-seeing", "far-seeing", "bright light"; follows hesiod-005's πολυδερκὴς Ἠώς "much-seeing Dawn" |
| Ὕπνος … κασίγνητος Θανάτοιο (Th. 756) | "Sleep … the brother of Death" | same | "twin" (that is διδυμάων, Iliad 16.672) |
| ἀστεμφέως (Th. 748) | "unshakenly" | "unshaken" | "steadfastly", "firmly", "without moving"; adverb of the Iliad's ἀστεμφής "unshaken" (2.344), which stands at Th. 812 |
| δεινὴ Στύξ · στυγερὴ θεός (Th. 775–776) | "dread Styx" · "a goddess hateful" | "dread Styx" · "a goddess … hate" | "terrible Styx", "loathsome", "abhorred"; δεινός "dread", στυγερός "hateful" as the tables |
| Θαύμαντος θυγάτηρ πόδας ὠκέα Ἶρις (Th. 780) | "the daughter of Thaumas, swift-in-feet Iris" | "the daughter of Thaumas, Iris, swift of foot" | "swift-footed" (ποδάρκης); the Iliad's πόδας ὠκέα Ἶρις (2.790) |
| πολυώνυμον ὕδωρ (Th. 785) | "the much-named water" | same (+ note: "of many names" or "much spoken of", not certain) | "famous water", "renowned", "of many names" (each decides the sense) |
| Ὠκεανοῖο κέρας (Th. 789) | "a horn of Oceanus" | "an arm of Oceanus" | "arm", "stream", "tributary" in `l`; "branch" in `i` (the draft; reviewer, pass 2: a published version's phrase) |
| νήυτμος · ἀνάπνευστος · ἄναυδος (Th. 795, 797) | "breathless" · "unbreathing" · "voiceless" | same | "without breath" (blurs the two words), "speechless", "dumb", "mute"; νη- "not" + ἀυτμή, ἀ- + ἀναπνέω |
| στρωτοῖς ἐν λεχέεσσι (Th. 798) | "on spread beds" | "on a spread bed" | "on strewn couches", "on his bed"; στρωτός "spread (with coverings)", λέχος "bed" as the Iliad (18.233) |
| ἄεθλος (a god's penalty, Th. 800) | "contest" | "contest" | "ordeal", "trial", "labour", "suffering"; the Odyssey table's ἄεθλος "contest", the note saying it is a hardship here |
| θεῶν … αἰὲν ἐόντων … εἴρας ἐς ἀθανάτων (Th. 801, 804) | "the gods who are forever" · "the assembly-places" | "the gods who are forever" · "the meeting-places" (+ note: sense not known) | not new: the tables' θεοὶ αἰὲν ἐόντες and εἰράων (Iliad 18.531) |
| Στυγὸς ἄφθιτον ὕδωρ (Th. 805) | "the unfailing water of Styx" | same | "imperishable", "undying" (the tables keep these off ἄφθιτος); "the Styx" with the article (the Iliad's river, 8.369) is not used, Styx being a goddess here as at Th. 389 |
| ὠγύγιος (Th. 806) | "primeval" | "primeval" (+ note: exact sense not certain) | "ancient", "Ogygian", "everlasting" |
| καταστυφέλου διὰ χώρου (Th. 806) | "through a rugged place" | "through rough and rugged ground" (reviewer: `i` "through a rugged place" was a published version's phrase) | "very rough", "stony", "craggy"; στυφελός "hard, rough", κατα- strengthening |
| μαρμάρεαι πύλαι (Th. 811) | "gleaming gates" | same | "marble gates" (μαρμάρεος is from μαρμαίρω "gleam"), "sparkling" (kept for μαρμαίρω, hesiod-007); follows the Iliad's μαρμαρέη "gleaming" (14.273) |
| αὐτοφυής (Th. 813) | "self-grown" | "self-grown" (reviewer: "grown of itself" was a published version's phrase) | "natural", "unwrought", "self-made" |
| Χάος ζοφερόν (Th. 814) | "gloom-filled Chaos" | same | "gloomy" (kept for δνοφερός), "murky" (ἐρεβεννός), "dusky" (ἐρεμνός), "dark" (μέλας), "shadowy" (σκιόεις); from ζόφος "gloom". Reviewer: kept; every plain English word for dark is reserved, and the -filled says no more than the suffix -ερός |
| ἐρισμάραγος (Zeus, Th. 815) | "mighty-crashing" | same | "loud-crashing" (kept for ἐρίγδουπος), "loud-thundering" (ἐρίκτυπος), "deep-thundering" (βαρύκτυπος), "loud-roaring", "rumbling"; ἐρι- "very" + σμαραγέω "crash" (hesiod-007). Reviewer: kept; every "loud-" and "-thundering" compound is taken, and "mighty-" as a compound element collides with nothing; the note says it is kept apart from ἐρίγδουπος |
| κλειτοὶ ἐπίκουροι (Th. 815) | "famous allies" | same | not new: the Iliad's κλειτῶν ἐπικούρων (3.451) |
| βαρύκτυπος Ἐννοσίγαιος (Th. 818) | "the deep-thundering earth-shaker" | same | joins hesiod-004's βαρύκτυπος "deep-thundering" to hesiod-005's lower-case "earth-shaker" |
| ὀπυίειν (Th. 819) | "to wed" | "to marry" | "to have to wife", "to take as bride" |
| Γύης ἄατος πολέμοιο (Th. 714; ἄατος, the uncontracted ἆτος) | "Gyes, insatiate of war" | "Gyes, who never has enough of war" | "insatiable" (the draft; the Iliad's 22.218 row for ἄατόν περ without πολέμοιο); not new: the table's Ἄρης ἆτος πολέμοιο (5.388), the formula with πολέμοιο, set at the reviewer's pass |
| ἑξείης (Th. 738, 809) | "in order" | "in order" | "one after another" (the draft; kept for ἐπασσύτεροι, 1.383); not new: the table's ἑξείης (1.448), set at the reviewer's pass |
| βελέεσσι (the hurled rocks, Th. 716) | "missiles" | "missiles" | "shafts" (the draft; the Iliad's βέλος of an arrow or spear); not new: the 8.159 and 12.159 rows and hesiod-007 (684) for thrown stones, set at the reviewer's pass |

### hesiod-009 (Th. 820–929)

| Greek | `l` | `i` | avoided on purpose |
|---|---|---|---|
| Τυφωεύς (Th. 821, 869) | "Typhoeus" | same | "Typhon", "Typhaon" (kept for the edition's Τυφάων at Th. 306); the Iliad's name (2.782–783), as shipped in iliad-015 |
| ἐριβρύχης (ταύρου ἐριβρύχεω, Th. 832) | "loud-bellowing" | "loud-bellowing" | "loud-roaring", "deep-bellowing", "bellowing" alone (loses ἐρι-); ἐρι- "very" + βρυχάομαι "bellow" |
| μένος ἀσχέτου · ὄσσαν ἀγαύρου (Th. 832) | "unrestrainable in might" · "proud in voice" | "unrestrainable in might and proud in voice" | "irresistible", "untamed", "haughty", "stately"; ἄσχετος as the Iliad's ἀάσχετος "unrestrainable" (5.892), μένος "might", ὄσσα "voice" (hesiod-001) |
| ἀνέμων μένος ὑγρὸν ἀέντων (Th. 869) | "the wet force of winds, of them blowing" | "the moist force of blowing winds" | not new: the Odyssey's English (5.478, 19.440), unchanged |
| μαψαῦραι (Th. 872) | "random breezes" | "random breezes" | "idle winds", "wanton winds", "fitful breezes"; μάψ "at random, to no purpose" + αὔρη "breeze" |
| χαμαιγενεῖς ἄνθρωποι (Th. 879) | "ground-born men" | "men born on the ground" | "earth-born" (turned down for χθόνιος in hesiod-007, and the Earth of this poem is a goddess), "mortals" (kept for βροτοί); χαμαί "on the ground", as in χαμαὶ ἐρχόμενοι "who walk on the ground" |
| πρηστήρων ἀνέμων (Th. 846) | "the fire-blowing winds" | same (+ note: what storm is meant is not certain) | "scorching winds" (the draft; with "and blazing thunderbolt" it is a published version’s phrase; decided at review), "hurricanes", "whirlwinds", "fire-winds", "waterspouts" (each decides the sense); πρηστήρ from πρήθω, both "blow" and "burn" |
| ἀιδνός (ἀιδνῇς … βήσσῃσιν, Th. 860) | "unseen" | "unseen" (+ note: meaning not known; the ancient guess, from ἀ- + ἰδεῖν; some read Αἴτνης "of Etna") | "dark" (the draft; kept for μέλας and κυάνεος; decided at review), "dim" (a published version’s word), "hidden", "murky" (ἐρεβεννός), "gloomy" (δνοφερός) |
| ἀτμή (Th. 862) | "vapour" | "vapour" | "blast" (kept for ἀυτμή, hesiod-007), "steam", "breath", "heat" (kept for καῦμα) |
| κορθύνω (κόρθυνεν ἑὸν μένος, Th. 853) | "raised high" | "raised … to its crest" | "gathered", "summoned up", "roused"; the Iliad's κορθύεται of a wave "rears itself up" (9.7) |
| θυμῷ ἀκαχών (Zeus, Th. 868) | "grieved in his heart" | "vexed at heart" | "in sorrow", "angered", "furious"; ἀκαχίζω "grieve, distress" keeps the Iliad's ἀκαχήμενος "grieved" in `l`; `i` departs because grief does not suit the victor, and the note says so |
| ὑφ’ Ἡφαίστου παλάμῃσιν (Th. 866) | "under the palms of Hephaestus" | "under the hands of Hephaestus" | "at the hands of Hephaestus" (the Iliad's ὑπ’ Ἄρηος παλαμάων "at the hands of Ares", 3.128, in both layers): a departure, because ὑπό here is "under" the smith's working hands, and `l` keeps παλάμη "palm" as the Iliad's 3.338 |
| θεῶν βασιλεύς (Th. 886) · θεῶν βασιλεὺς καὶ ἀνδρῶν (Th. 897, 923) | "king of the gods" · "king of gods and of men" | same | "king of men and of gods" (the Homeric order is kept for πατὴρ ἀνδρῶν τε θεῶν τε); follows hesiod-005's θεῶν πατὴρ ἠδὲ καὶ ἀνδρῶν in Hesiod's order |
| ἄλοχον θέτο (Th. 886) · ἠγάγετο (of a wife, Th. 901) · ποιήσατ’ ἄκοιτιν (Th. 921) | "made his wife" · "led home" · "made his wife" | "made … his wife" · "took … as his wife" · "made … his wife" | "married", "wedded" (kept for ὀπυίω, hesiod-008), "espoused" |
| Ὧραι (Th. 901) | "the Hours" | same (+ note: ὥρη "season, due time") | "the Seasons", "the Horae"; the Iliad's Ὧραι (5.749) |
| Εὐνομίη · Δίκη · Εἰρήνη τεθαλυῖα (Th. 902) | "Good Rule" · "Justice" · "flourishing Peace" | same | "Eunomia", "Dike", "Eirene", "Order", "Lawfulness" ("lawless" is kept for ἀθέμιστος), "Good Order"; Εὐνομίη is the opposite of hesiod-003's Δυσνομίη "Misrule"; δίκη "justice" as the Iliad (16.388); τεθαλυῖα "flourishing" as the Odyssey (13.410) |
| ὠρεύουσι (Th. 903) | "watch over" | "watch over" (+ note: meaning not known; perhaps "bring on in season", a play on Ὧραι) | "tend", "ripen", "guard", "mind" |
| λιπαρὴ Θέμις (Th. 901) | "sleek Themis" | same | "bright", "shining", "radiant", "fair"; λιπαρός keeps the tables' "sleek" |
| Χάριτες · Ἀγλαΐη, Εὐφροσύνη, Θαλίη ἐρατεινή (Th. 907–909) | "the Graces" · "Aglaea", "Euphrosyne", "lovely Thalia" | same | "Splendour", "Good Cheer", "Festivity" as names (the note gives the meanings), "Aglaia", "Thaleia"; kept as names, as the Nereids and Oceanids |
| πολυήρατον εἶδος ἔχουσα (Th. 908) | "having a much-loved form" | "with a beloved form" | "lovely" (kept for ἐρατεινός), "very lovely", "most desirable"; the Iliad table's πολυήρατος ("much-loved" / "beloved", 11.275) |
| ἔρος λυσιμελής (Th. 910–911) | "desire, limb-loosening" | "desire that loosens the limbs" | "love" (kept for φιλότης), "Eros" (the god's name, capitalised, Th. 120); λυσιμελής as hesiod-002 |
| Δημήτηρ πολυφόρβη (Th. 912) | "much-nourishing Demeter" | same | "bountiful", "all-feeding", "grain-giving" (kept for ζείδωρος); the Iliad's γαῖα πολυφόρβη (9.568) |
| Μοῦσαι χρυσάμπυκες (Th. 916) | "the gold-frontleted Muses" | "the Muses with their golden frontlets" | "golden-filleted", "gold-crowned", "with golden headbands"; the Iliad's χρυσάμπυκας ἵππους (5.358, 5.363), with the note that the ἄμπυξ is a band across the forehead |
| θαλίαι (Th. 917) | "festivities" | "festivities" | "feasts" (kept for δαῖτες), "banquets", "abundance" (the Iliad's θαλίη, 9.143, singular) |
| ἐγρεκύδοιμος · ἀγέστρατος (Athena, Th. 925) | "uproar-rousing" · "army-leading" | same | "battle-rousing", "din-rousing", "host-leading", "driver of armies"; ἐγείρω + κυδοιμός "uproar" (the Iliad's word), ἄγω + στρατός |
| ζαμενέω (ζαμένησε, Th. 928) | "raged" | "raged" | "was angry" (kept for χολόομαι), "was furious", "fumed"; ζα- "very" + μένος "fury" |

### hesiod-010 (Th. 929a–1022)

| Greek | `l` | `i` | avoided on purpose |
|---|---|---|---|
| παλάμῃσι / παλάμαις κεκασμένος (Th. 929d, 929q) | "outstanding in the work of his (her) hands" | "excels in the skill of his (her) hands" | "palms" (hesiod-009 keeps it in `l` for ὑφ’ Ἡφαίστου παλάμῃσιν, the smith's hands at work under the metal; "outstanding in palms" is not English), "handiwork", "craftsmanship" (τέχναι, 929, is "crafts"); a dative of respect, the note gives παλάμη "palm, hand" |
| πολυδηνής (Metis, Th. 929g) | "of many designs" | "of many designs" | "very wise", "of many counsels", "much-knowing"; δήνεα keeps "designs" (Iliad 4.361, hesiod-003 Th. 236) |
| ἐξαπαφών (Th. 929g) | "having beguiled" | "having beguiled" | "deceived" (kept for ἐξαπατάω, hesiod-006 and 889), "tricked" (δολόω, hesiod-005) |
| τέκταινα δικαίων (Metis, Th. 929o) | "craftswoman of just things" | "she who crafts what is just" | "contriver of justice", "builder of right", "deviser of just counsels"; τέκτων keeps the Odyssey's "builder" family; the note says the sense is not certain |
| φοβέστρατος (the aegis, Th. 929s) | "army-routing" | "that puts armies to flight" | "army-scaring", "host-routing", "terror of armies"; φόβος in battle is "flight" (Iliad table, 5.252) |
| ἔντος (singular, Th. 929s) | "gear" | "gear" | "armour" (kept for τεύχεα, 929t); the Iliad's ἔντεα "gear" |
| πολεμήια τεύχεα (Th. 929t) | "the armour of war" | "the armour of war" | "warlike armour", "war-gear", "arms"; τεύχεα keeps "armour" |
| Τρίτων εὐρυβίης (Th. 931) | "Triton, wide-mighty" | "Triton, of wide might" | "mighty", "far-ruling", "widely powerful"; εὐρύς "wide" + βίη "might" (the house βίη) |
| χρύσεα δῶ (Th. 933) | "golden halls" | "golden halls" | "a golden house" (χρύσεα is plural); δῶ, short for δῶμα |
| Φόβος καὶ Δεῖμος (sons of Ares, Th. 934) | "Terror and Dread" | same | not new: the Iliad table (4.440) |
| ἐν πολέμῳ κρυόεντι (Th. 936) | "in chilling war" | "in chilling war" | "icy", "dreadful", "horrid"; κρυόεις keeps the Iliad's "chilling" (9.2) |
| Ἀτλαντὶς Μαίη (Th. 938) | "Maia, daughter-of-Atlas" | "Maia, the daughter of Atlas" | "Atlantid Maia", "Atlas' Maia"; a feminine patronymic, hyphenated in `l` like Ὠκεανίνη "daughter-of-Oceanus" |
| κύδιμος Ἑρμῆς (Th. 938) | "glorious Hermes" | same | "renowned" (ἀγακλυτός), "famous" (κλυτός), "illustrious" (refused for ἀγαυός); κῦδος "glory", the same English as its kin κυδρός and ἐρικυδής ("glorious"), which the tables let share it with φαίδιμος |
| κῆρυξ ἀθανάτων (Hermes, Th. 939) | "herald of the immortals" | same | "messenger of the gods" (ἄγγελος, θεῶν for ἀθανάτων) |
| Διώνυσος πολυγηθής (Th. 941) | "Dionysus, much-gladdening" | "Dionysus, who brings much gladness" | "joyful", "merry", "of many joys"; the Iliad's πολυγηθέες ὧραι "much-gladdening" (21.450) |
| χρυσοκόμης Διώνυσος (Th. 947) | "golden-haired Dionysus" | same | "golden-tressed", "of the golden locks"; κόμη "hair" as in καλλίκομος "of the fair hair" |
| ξανθὴ Ἀριάδνη (Th. 947) | "fair-haired Ariadne" | same | "blonde", "golden" (kept for χρυσο-); ξανθός of persons "fair-haired" (the tables, ξανθὸς Μενέλαος) |
| στονόεντες ἄεθλοι (Heracles, Jason, Th. 951, 994) | "the labours full of groaning" | same | "contests" (the tables' ἄεθλος, here a departure: of the tasks laid on Heracles the Odyssey ships "labours", 11.622, and Jason's are the same kind), "grievous toils", "groaning labours" (the labours do not groan); στονόεις "full of groaning" as shipped |
| ὄλβιος (Heracles on Olympus, Th. 954) | "prosperous one" | "a prosperous one" | "blessed" (kept for μάκαρ), "happy", "fortunate"; not new: the table's ὄλβιος and hesiod-001 (Th. 96) |
| ἀπήμαντος (Th. 955) | "unharmed" | "unharmed" | "free from pain", "untroubled"; the Odyssey's ἀπήμαντον "unharmed" |
| ἠέλιος ἀκάμας (the god, Th. 956) | "the untiring Sun" | same | "tireless", "unwearied" (kept for ἀτειρής); ἀκάμας as ἀκάματος "untiring" (the tables' ἀκάματον πῦρ) |
| κλυτὸς Ὠκεανίνη (Th. 956) | "the famous daughter-of-Oceanus" | "the famous daughter of Oceanus" | "renowned" (ἀγακλυτός); κλυτός "famous", Ὠκεανίνη as hesiod-006 |
| θεῶν βουλῇσι(ν) (Th. 960, 993) | "by the plans of the gods" | same | "by the will of the gods", "by the counsels"; follows hesiod-008's βουλῇσι Διός "by the plans of Zeus" (730) |
| γαμέω (γῆμε, γῆμεν, Th. 960, 977) | "married" | "married" | "wedded" (ὀπυίω has `l` "to wed", hesiod-008), "took to wife"; not new: the shipped γῆμεν "married" (Iliad 13.433; Odyssey 11.274, 11.282) |
| ἡδυέπειαι (Μοῦσαι, Th. 965, 1021) | "sweet-of-speech" | "sweet of speech" | "sweet-voiced", "sweet-singing", "honey-tongued"; the Iliad's ἡδυεπής "sweet-of-speech" (1.248), feminine |
| θεάων φῦλον · γυναικῶν φῦλον (Th. 965, 1021) | "the tribe of goddesses" · "the tribe of women" | same | "race" (kept for γένος); φῦλον "tribe" as hesiod-002's θεῶν φῦλον |
| ὅσσαι / αὗται … θνητοῖσι παρ’ ἀνδράσιν εὐνηθεῖσαι / ἀθάναται γείναντο θεοῖς ἐπιείκελα τέκνα (Th. 967–968 = 1019–1020) | "(all those who / These,) having lain beside mortal men, / immortal themselves, bore children resembling the gods" | "(all those who / These,) immortal themselves, shared a bed with mortal men and gave birth to children like the gods" | "godlike children" (ἀντίθεος), "lay with mortal men and bore children like the gods" (the draft; a published version's clause with one word changed; decided at review); εὐνηθεῖσα "having lain with" (Iliad 2.821), θεοῖς ἐπιείκελος "resembling" / "like the gods" (Iliad 9.485) |
| Πλοῦτος (son of Demeter, Th. 969) | "Wealth" | "Wealth" (+ note: Plutus) | "Plutus" as the name (the note gives it), "Riches"; wealth as a person, like Strife's children Toil and Hunger (hesiod-003) |
| μιγεῖσ’ ἐρατῇ φιλότητι (Th. 970, 1009, 1018) | "having mingled in lovely love" | "having lain in lovely love" | "in sweet love", "in desirable love" (ἐρόεις is "desirable"); ἐρατός "lovely" and μίγνυμι as the tables ("mingled" / "lain") |
| ἐσθλός (Wealth, Th. 972) | "a good one" | "a good god" | "noble", "kindly"; ἐσθλός "good" as the tables |
| βαθυχαίτης (Aristaeus, Th. 977) | "deep-haired" | "deep-haired" | "long-haired", "thick-haired", "flowing-haired"; βαθύς "deep" (as βαθύζωνος "deep-girdled") + χαίτη "hair" |
| ἐυστεφάνῳ ἐνὶ Θήβῃ (Th. 978) | "in fair-crowned Thebe" | same | "Thebes"; not new: the Iliad's English for 19.99 |
| πολύχρυσος Ἀφροδίτη (Th. 980) | "Aphrodite rich in gold" | same | "golden" (kept for χρυσέη), "very golden", "gold-decked"; the Iliad's πολυχρύσοιο Μυκήνης "Mycenae rich in gold" (7.180) and the Odyssey's πολύχρυσος (3.305) |
| Μέμνων χαλκοκορυστής (Th. 984) | "Memnon, bronze-armed" | "Memnon, armed in bronze" | "bronze-helmeted"; not new: the Iliad's χαλκοκορυστής (5.699, 6.199) |
| ὑπαί + dative of the father (ὑπαὶ Κεφάλῳ φιτύσατο, Th. 986) · δμηθεῖσ’ ὑπ’ Ἰήσονι (Th. 1000) | "to Cephalus" · "subdued under Jason" | "to Cephalus" · "yielding to Jason" | "by" (reads as an agent); the Iliad's ὑπ’ Ἀγχίσῃ τέκε "bore to Anchises" (2.820) and ὑπ’ Ἰήσονι "to Jason" (7.469); at 1000 `l` keeps "under" because the participle δμηθεῖσα "subdued" governs it |
| φιτύσατο (Th. 986) | "begot" | "bore" | "planted", "engendered"; φιτύω "beget", said here of the mother, so `i` has "bore" |
| νηοπόλος νύχιος (Th. 991) | "a temple-keeper by night" | "a temple-keeper by night" (+ note: office not known) | "temple-servant", "sacristan", "priest of the night", "nightly minister" |
| δαίμων δῖος (Th. 991) | "a heavenly divinity" | same | "god" (kept for θεός), "spirit"; δαίμων "divinity" (Iliad 3.420), δῖος "heavenly" |
| ὑπερήνωρ (Pelias, Th. 995) | "over-bold" | "overbearing" | "overweening" (kept for ὑπερφίαλος), "arrogant"; follows the tables' ὑπερηνορέων (Iliad 4.176, Odyssey 6.5) |
| δμηθεῖσα (a goddess or woman yielding to a man, Th. 1000, 1006) | "subdued" (under / to X) | "yielding" (to X) | "tamed", "mated with", "overpowered"; follows hesiod-004's ὑποδμηθεῖσα, and the Iliad's ἀνδρὶ δάμασσεν "subdued to a man" (18.432) |
| Χείρων Φιλυρίδης (Th. 1001–1002) | "Chiron, the son-of-Philyra" | "Chiron, the son of Philyra" | "Philyrides"; a patronymic from the mother, hyphenated in `l` as Αἰσονίδης "son-of-Aeson" (993, 999) |
| μεγάλου Διὸς νόος ἐξετελεῖτο (Th. 1002) | "of great Zeus the mind was being fulfilled" | "the mind of great Zeus was being fulfilled" | "will", "purpose", "plan" (kept for βουλή); shaped on the Iliad's Διὸς δ’ ἐτελείετο βουλή (1.5), with νόος "mind" |
| μυχῷ νήσων ἱεράων (Th. 1015) | "in the innermost part of the sacred islands" | same | "in a recess", "far within", "holy islands" (ἱερός keeps "sacred"); μυχός as the Odyssey's μυχῷ ἄντρου (13.363) |
| Τυρσηνοὶ ἀγακλειτοί (Th. 1016) | "the renowned Tyrsenians" | same | "Etruscans", "Tyrrhenians" (the note says who they are); ἀγακλειτός keeps the Iliad's "renowned" |

### hesiod-011 (WD 1–105)

| Greek | `l` | `i` | avoided on purpose |
|---|---|---|---|
| ἄφατοί τε φατοί τε, / ῥητοί τ’ ἄρρητοί τε (WD 3–4) | "untalked-of and talked-of, / named and unnamed" | "go untalked of or are talked of, go unnamed or are named" | "famous and obscure" (decides the sense and loses the four verbal adjectives), "spoken and unspoken" (the same English for both pairs); φατός from φημί, ῥητός from the stem of ἐρῶ, kept apart |
| Διὸς μεγάλοιο ἕκητι (WD 4) | "by the will of great Zeus" | same | "as great Zeus wills" (reviewer: a published translation’s wording), "by the grace of", "thanks to" (that is διά, the line before); ἕκητι from the root of ἑκών "willing" |
| βριάω (WD 5, transitive and intransitive) · χαλέπτω · κάρφω (WD 7) | "makes strong" / "the strong" · "oppresses" · "shrivels" | "gives strength" / "the strong" · "oppresses" · "shrivels" | "exalts", "humbles", "crushes", "blasts", "withers" (κάρφω is "dry up"); each verb by its plain sense |
| ἄδηλος (WD 6) | "the obscure" | "the obscure" | "the unseen", "the humble", "the unknown"; set against ἀρίζηλος "conspicuous" (Iliad table) |
| ἐτήτυμα (neuter plural as a noun, WD 10) | "true things" | "things that are true" | "the truth" (one abstract noun for a plural), "truly" (the Iliad's adverb ἐτήτυμον "in truth" is kept for the adverb) |
| Ἐρίδων γένος (WD 11) | "the race of Strifes" | same | "kind of Strife" (γένος keeps "race"), "Erides"; Ἔρις keeps the house "Strife" in the plural |
| ἐπιμωμητή (WD 13) | "blameworthy" | "deserves blame" | "blamable", "to be censured"; from μῶμος "blame" (Th. 214, "Blame") |
| ζηλόω (ζηλοῖ … γείτονα γείτων, WD 23) | "rivals" | "rivals" | "envies" (kept for φθονέω "begrudge", 26), "emulates", "vies with"; the verb of Ζῆλος "Rivalry" (hesiod-004, Th. 384) |
| τέκτων (WD 25) | "builder" | "builder" | "carpenter", "craftsman" (the Iliad's κεραοξόος τέκτων is a compound); hesiod-010's τέκτων "builder" family |
| Ἔρις κακόχαρτος (WD 28) | "Strife, delighting-in-evil" | "Strife who delights in evil" | "mischief-loving", "malicious", "gloating"; κακός + χαίρω, hyphenated in `l` like τερπικέραυνος "delighting-in-the-thunderbolt" |
| ὤρη (care, WD 30) | "concern" | "concern" | "care" (kept for μελεδῶνες, 66, and μελεδήματα), "time", "business"; the note keeps it apart from ὥρη "season" |
| βίος (livelihood, WD 31, 42) | "livelihood" | "livelihood" | "life" (the other sense, not meant here), "living", "substance", "food"; shares "livelihood" with βίοτος (Iliad table, 5.544) |
| ὡραῖος (WD 32) | "seasonable" | "gathered in its season" | "ripe", "timely", "of the year" |
| κλῆρος (inheritance, WD 37) | "the allotment" | "our allotment" | "the inheritance", "the estate", "the lot" (the Iliad's κλῆρος of a lot cast, 7.175); the Odyssey's ἄκληρος "without allotment" (11.490) |
| βασιλῆες δωροφάγοι (WD 38–39, recurs 221, 264) | "the kings, gift-devouring ones" | "the kings who devour gifts" | "bribe-swallowing", "bribe-eating", "greedy lords" (each hides the word's own picture of eating gifts); the note says the gifts are bribes |
| κυδαίνω of flattering a judge (WD 38) | "giving glory to" | "giving great glory to" | "flattering", "courting" (decide the sense); not new: the Iliad table's κυδαίνω "giving glory to" (10.69), set here so the next use keeps it |
| μαλάχη · ἀσφόδελος (WD 41) | "mallow" · "asphodel" | same | "marshmallow", "lily"; the plants by their English names |
| πηδάλιον (WD 45) | "steering-oar" | "steering-oar" | "rudder", "helm", "tiller" (a Greek ship was steered by an oar at the stern) |
| ἔργα βοῶν … καὶ ἡμιόνων ταλαεργῶν (WD 46) | "the works of oxen … and of mules, toil-enduring" | "the work of oxen and of toil-enduring mules" | "labour", "toil" (kept for πόνος); ἔργον "work"; ταλαεργός "toil-enduring" as the Iliad table (23.654) |
| τὸν δὲ χολωσάμενος προσέφη νεφεληγερέτα Ζεύς (WD 53, whole-line speech introduction) | "And him, enraged, addressed cloud-gatherer Zeus:" | "Then Zeus who gathers the clouds, enraged, spoke to him:" | "angered", "in anger" (χόλος "anger"); joins the Iliad's τὸν δὲ χολωσάμενος … (23.482, "And him, enraged, …") to its whole-line προσέφη νεφεληγερέτα Ζεύς (1.517, "addressed cloud-gatherer Zeus:") |
| ἠπεροπεύω (ἐμὰς φρένας ἠπεροπεύσας, WD 55) | "having cheated" | "cheated" | "deceived" (kept for ἐξαπατάω, 48), "beguiled" (kept for ἐξαπαφών, hesiod-010), "tricked" (δολόω); the verb of ἠπεροπευτής "deceiver" |
| ὣς ἔφατ’· ἐκ δ’ ἐγέλασσε πατὴρ ἀνδρῶν τε θεῶν τε (WD 59, whole line) | "So he spoke; and aloud laughed the father of men and of gods." | "So he spoke, and the father of men and of gods laughed aloud." | "burst out laughing", "laughed out loud"; joins the Iliad's ἐκ δ’ ἐγέλασσε (6.471, "And aloud laughed" / "laughed aloud") to the house πατὴρ ἀνδρῶν τε θεῶν τε |
| ὕδει φύρειν (WD 61) | "with water to mix" | "to mix … with water" | "knead", "moisten", "wet"; φύρω "mix" |
| ἀνθρώπου … αὐδὴν καὶ σθένος (WD 61–62) · φωνή (WD 79) | "of a human … the voice and power" · "a voice" | "a human voice and power" · "a voice" | "speech" for αὐδή (the Iliad's 1.249 row keeps "voice"), "strength" for σθένος (kept for κράτος, ἰσχύς); both αὐδή and φωνή are "voice", the note at 79 says which is which |
| εἰς ὦπα ἐίσκειν (WD 62) | "in face to liken" | "like … in face" | "in looks", "in appearance"; ὦψ "face", ἐίσκω "liken" |
| πόθος (WD 66) | "yearning" | "yearning" | "longing" (kept for ἵμερος, Th. 64), "desire" (kept for ἔρος, Th. 910), "regret" |
| γυιοκόροι μελεδῶνες (WD 66) | "limb-wearying cares" | "cares that wear out the limbs" (+ note: sense not certain) | "limb-gnawing", "limb-devouring", "body-wasting", "worries"; γυῖα "limbs" + κορέννυμι "sate"; μελεδῶνες "cares" as the Odyssey's μελεδήματα |
| κύνεος νόος (WD 67) | "a dog’s mind" | "the mind of a dog" | "a shameless mind" (the sense, which the note gives), "doglike", "bitch's"; κύνεος "of a dog", as the tables keep κυνῶπις "dog-faced" in `l` |
| ἐπίκλοπον ἦθος (WD 67, 78) | "a thievish nature" | "a thievish nature" | "deceitful nature", "a trickster's character", "habits" (ἤθεα "haunts" in the Iliad table is of animals' places); ἐπίκλοπος keeps the tables' "thievish" (Odyssey 11.364), ἦθος "nature" |
| ὣς ἔφαθ’· οἳ δ’ ἐπίθοντο Διὶ Κρονίωνι ἄνακτι (WD 69, whole line) | "So he spoke; and they obeyed Zeus, the son of Cronus, the lord." | "So he spoke, and they obeyed lord Zeus, the son of Cronus." | not new in its parts: the Iliad's ὣς ἔφαθ’, οἳ δ’ ἐπίθοντο (23.249) and Διὶ Κρονίωνι ἄνακτι (2.102, 7.200) with their English |
| κλυτὸς Ἀμφιγυήεις (Hephaestus, WD 70) | "the famous both-limbed one" | "the famous both-limbed god" | "very famous" (kept for περικλυτός, Th. 571, 579), "lame one"; κλυτός "famous", Ἀμφιγυήεις as the tables |
| πότνια Πειθώ (WD 73) | "lady Persuasion" | "lady Persuasion" | "Peitho" (hesiod-004 keeps it for the Oceanid in the list of names; here she is the power of persuasion, given an English name like Strife and Rivalry), "queenly", "divine Persuasion" |
| ὅρμοι χρύσειοι (WD 74) | "golden necklaces" | "golden necklaces" | "chains", "collars", "gold chains" |
| Ὧραι καλλίκομοι (WD 75) | "the Hours of the fair hair" | "the Hours, with their fair hair" | "fair-haired" (kept for ξανθός), "fine-haired" (kept for ἠύκομος), "lovely-haired", "rich-tressed"; καλλι- "fair" as in καλλιπάρῃος, κόμη "hair"; Ὧραι "the Hours" as Th. 901 |
| στέφω (WD 75) | "wreathed" | "wreathed … round" | "crowned" (στεφάνη is "crown", hesiod-006), "garlanded" (στέφανος "garland") |
| θεῶν κῆρυξ (Hermes, WD 80) | "the herald of the gods" | same | "messenger" (kept for ἄγγελος, 85); as hesiod-010's κῆρυξ ἀθανάτων "herald of the immortals" |
| Πανδώρη (WD 81) | "Pandora" | "Pandora" (+ note: πᾶν "all" + δῶρον "gift") | "All-gift", "All-endowed" as the name |
| κλυτὸς Ἀργεϊφόντης · θεῶν ταχὺς ἄγγελος (WD 84–85) | "famous Argeïphontes" · "the swift messenger of the gods" | "the famous slayer of Argus" · same | "fleet", "quick" (ταχύς "swift"); the tables' ἀργεϊφόντης row with κλυτός "famous", and the Iliad's ταχὺν ἄγγελον (24.292) |
| πίθος (WD 94, 97, 98) | "the jar" | "the jar" | "box" (a later mistake, the note says so), "urn", "cask", "vessel"; the large clay storage jar of a farmhouse |
| Ἐλπίς (WD 96) | "Hope" | "Hope" | "Expectation", "Elpis"; capitalised as in the edition, a power like the evils; the note gives "expectation, of good or ill" |
| ἐν ἀρρήκτοισι δόμοισιν (the jar, WD 96) | "in an unbreakable house" | "in her unbreakable house" | "dwelling", "home", "prison"; ἄρρηκτος "unbreakable" (the Odyssey's 8.275 line), δόμοι plural for one house |
| πίθου ὑπὸ χείλεσιν (WD 97) | "under the lips of the jar" | "under the lip of the jar" | "rim", "brim", "mouth"; χεῖλος "lip, edge" as the Iliad's 12.51 |
| νοῦσοι … αὐτόματοι (WD 102–103) | "sicknesses … of themselves" | "sicknesses … of their own accord" | "diseases", "spontaneously", "unbidden" (the Iliad table's `i` for a man, 2.408); follows the Iliad's αὐτόμαται … πύλαι (5.749) |
| Διὸς νόον ἐξαλέασθαι (WD 105) | "the mind of Zeus to escape" | "to escape the mind of Zeus" | "will", "purpose" (νόος keeps "mind", hesiod-010 Th. 1002), "avoid" (the tables' ἀλέομαι where a blow is dodged) |

### hesiod-012 (WD 106–201)

| Greek | `l` | `i` | avoided on purpose |
|---|---|---|---|
| ἐκκορυφόω (WD 106) | "outline" | "outline" (+ note: sense not certain) | "sum up" (a published translation's word here), "bring to a head" (an English idiom for a crisis), "tell in full"; κορυφή "top, crown" |
| εὖ καὶ ἐπισταμένως (WD 107) | "well and skilfully" | "well and with skill" | `l` keeps the Homeric English (Iliad 10.265, Odyssey 23.197); `i` departs from the Homeric `i` "well and skilfully" because beside "another account" it is a published translation's wording here |
| σὺ δ’ ἐνὶ φρεσὶ βάλλεο σῇσιν (WD 107, half-line) | "and you, in your own mind lay it." | "Store it away in your own mind." | `l` is the Iliad's (1.297); `i` departs from the Iliad's "lay it up in your own mind" because "lay it up in your heart" is a published translation's clause at this place |
| ὁμόθεν γεγάασι (WD 108) | "from the same place … have come into being" | "came into being from the same beginning" | "sprang from one source" (a published translation's wording), "have a common origin" |
| ἀκηδέα θυμὸν ἔχοντες (WD 112, 170) | "an uncaring heart having" | "with uncaring hearts" / "their hearts uncaring" | "carefree", "free from care" (hesiod-005's ἀκηδής of the infant Zeus, where there is no formula), "without sorrow of heart" (published); follows Th. 61's formula; the note says: free of trouble, not unfeeling |
| δειλὸν γῆρας (WD 113) | "wretched old age" | same | "miserable" (the Iliad's δειλοῖσι βροτοῖσι "miserable mortals", 22.31: departed from because "miserable age" is a published translation's phrase at this line), "cowardly" |
| ὥσθ’ ὕπνῳ δεδμημένοι (WD 116) | "as if by sleep overcome" | "as men do whom sleep has overcome" | "as though overcome by sleep" (a published translation's clause); δεδμημένοι ὕπνῳ "overcome by sleep" as the Iliad (10.2) |
| ἄφθονος (WD 118) | "ungrudging" | "ungrudged" | "abundant", "plentiful" (kept for πολλός beside it), "without stint" (published), "unstinted" (the Iliad's ἀπερείσια) |
| ἐθελημός · ἥσυχος (WD 118–119) | "willing" · "at peace" | "of their own free will" · "at peace" | "in ease", "contented", "gladly" |
| ἔργα ἐνέμοντο (WD 119) | "had the enjoyment of their works" | "enjoyed the fruits of their works" | "dwelt upon their lands" (published), "tended", "shared out"; νέμομαι "have for one's own, live on" |
| ἀφνειοὶ μήλοισι (WD 120) | "rich in flocks" | same | "wealthy in sheep"; ἀφνειός "rich" (Iliad 2.825) |
| δαίμονες ἁγνοὶ ἐπιχθόνιοι (WD 122) | "pure divinities upon the earth" | "the pure divinities upon the earth" | "pure spirits dwelling on the earth" (published), "holy spirits", "daemons"; δαίμων "divinity" (Iliad 1.222), ἁγνός "pure" (the Odyssey's Artemis), ἐπιχθόνιος "upon the earth" |
| ἀλεξίκακοι · φύλακες (WD 123) | "evil-warding" · "guardians" | "keeping evil away" · "the guardians" | "delivering from harm" (published), "averters", "keepers"; the Iliad's ἀλεξίκακος "evil-warding" (10.20) |
| ἠέρα ἑσσάμενοι (WD 125) | "clothed in mist" | same | "wrapped in air", "invisible"; not new: the Iliad's ἠέρα ἑσσαμένω (14.282) |
| πλουτοδόται (WD 126) | "wealth-givers" | "bringers of wealth" | "givers of wealth" in `i` (published), "bestowers of riches" |
| γέρας βασιλήιον (WD 126) | "kingly prize" | "kingly prize of honour" | "royal right" (published), "privilege"; γέρας as the tables |
| μέγα νήπιος (WD 131) | "greatly foolish" | "very foolish" | "an utter simpleton" (published), "a big baby", "overgrown child"; not new: the Iliad's 16.46; the note says νήπιος is also "infant" |
| ἀτάλλω (WD 131) | "frolicking" | "frolicking" | "playing childishly" (published), "pampered", "nursed" |
| παυρίδιον ἐπὶ χρόνον (WD 133) | "for a little while" | "for a short while only" | "only a little time" (published) |
| ὕβρις ἀτάσθαλος (WD 134) | "wanton insolence" | same | "sinning" (published), "reckless violence", "outrage"; ὕβρις "insolence", ἀτάσθαλος "wanton" (tables) |
| θεραπεύω (WD 135) | "serve" | "serve" | "worship", "tend" |
| ἤθεα (WD 137 κατὰ ἤθεα · WD 167) | "ways" · "abodes" | "ways of life" · "places to live" | "haunts" (the Iliad table's ἤθεα of animals' places), "wherever they dwell" (published, at 137), "customs"; the notes give both senses of the word |
| χολούμενος (WD 138) | "being angry" | "angry" | "enraged" (kept for the aorist χολωσάμενος, WD 47, 53) |
| ὑποχθόνιοι μάκαρες (WD 141) | "the blessed ones beneath the earth" | same | "blessed spirits of the underworld" (published), "the blest below" |
| ἐκ μελιᾶν (WD 145) | "out of ash-trees" | same (+ note: or the nymphs, the Meliae) | "from ash-wood", "from the Meliae" (decides the sense) |
| Ἄρηος ἔργα στονόεντα (WD 145–146) | "of Ares the works … full of groaning" | "the works of Ares, full of groaning" | "lamentable works" (published), "grievous deeds of war"; στονόεις as hesiod-010 |
| ὕβριες (plural, WD 146) | "acts of insolence" | same | "deeds of violence" (published) |
| σῖτος (WD 146) | "bread" | "bread" | "grain", "food" |
| ἀδάμαντος … κρατερόφρονα θυμόν (WD 147) | "of adamant … a strong-minded heart" | "their hearts were strong-minded and of adamant" | "hard of heart like adamant" (published); ἀδάμας and κρατερόφρων as the hesiod tables |
| χεῖρες ἄαπτοι (WD 148) | "hands untouchable" | "irresistible hands" | "unconquerable" (published); not new: the Iliad's χεῖρας ἀάπτους (1.567) |
| μέλας σίδηρος (WD 151) | "black iron" | "black iron" | "dark iron" (μέλας is "dark" of wine, water and earth in the tables; iron goes with "black", as of ships and night), "grey iron" (that is πολιὸς σίδηρος) |
| εὐρώεις δόμος κρυεροῦ Ἀίδαο (WD 153) | "the mouldy house of chilling Hades" | "the dank house of chilling Hades" | not new: the Odyssey's εὐρώεντα δόμον (10.512) and κρυερός "chilling" (Iliad 13.48) |
| νώνυμνος (WD 154) | "nameless" | "nameless" | not new: the Odyssey's 1.222 |
| ἔκπαγλος (WD 154) | "terrible" | "terrible" | "fearsome" (kept for αἰνός), "dreadful"; the adjective of the Iliad's ἐκπάγλως "terribly" |
| ἀνδρῶν ἡρώων θεῖον γένος (WD 159) | "a divine race of men, heroes" | "a divine race of men who were heroes" | "god-like race of hero-men" (published) |
| ἡμίθεοι (WD 160) | "demigods" | "demigods" | "half-gods" (not English), "heroes" (that is ἥρωες, beside it) |
| προτέρη γενεή (WD 160) | "the earlier generation" | "the earlier generation" | "the race before our own" (published) |
| ὑφ’ ἑπταπύλῳ Θήβῃ (WD 162) | "below seven-gated Thebes" | "beneath seven-gated Thebes" | "Thebe" (hesiod-010's Th. 978 follows the Iliad's 19.99 for ἐυστεφάνῳ ἐνὶ Θήβῃ; here the pair with ἑπτάπυλος follows the Iliad's "seven-gated Thebes", 4.406) |
| Καδμηὶς γαῖα (WD 162) | "the Cadmean land" | "the Cadmean country" | "the land of Cadmus" (published), "Cadmeian"; Καδμεῖοι "Cadmeans" (hesiod-004) |
| μήλων ἕνεκ’ Οἰδιπόδαο (WD 163) | "for the sake of the flocks of Oedipus" | "over Oedipus' flocks" | "for the flocks of Oedipus" (published), "herds" |
| μακάρων νῆσοι (WD 171) | "the islands of the blessed" | same | "the Isles of the Blest" (a set English phrase), "the happy isles" |
| ὄλβιοι ἥρωες (WD 172) | "prosperous heroes" | same | "happy heroes" (published), "blessed" (kept for μάκαρ) |
| νέατοι (WD 169b) | "the last" | "the last" (+ note: sense not certain) | "lowest", "newest", "furthest" |
| ὤφελλον + infinitive (WD 174) | "Would that" | "If only" | "would that I were not among the men of the fifth generation" (published) |
| κάματος · ὀιζύς (WD 177) | "weariness" · "distress" | same | "labour", "toil" (kept for πόνος, WD 113), "sorrow"; κάματος "weariness" (Iliad 4.230), ὀιζύς "distress" (tables) |
| φθείρομαι (WD 178) | "wasting away" | same | "perishing" (published), "being ruined" |
| μέριμνα (WD 178) | "anxiety" | same | "care" (kept for μελεδών, WD 66), "trouble" (published), "worry" |
| πολιοκρόταφος (WD 181) | "grey-templed" | "grey at the temples" | "with grey hair on the temples" (published), "hoary" |
| ὁμοίιος (of persons, WD 182) | "in accord" | "accord" | "like", "the same for all" (the Odyssey's of death, 3.236), "agree with" (published) |
| ξεῖνος · ξεινοδόκος · ἑταῖρος · κασίγνητος (WD 183–184) | "guest" · "host" · "companion" · "brother" | same | "comrade" (published), "stranger", "friend"; ξεινοδόκος "host" (Iliad 3.354) |
| θρεπτήρια (WD 188) | "the cost of rearing" | "repay … for their rearing" | "the cost of their nurture" (published), "nurture-fee" |
| χειροδίκαι (WD 189) | "hand-justice men" | "men whose justice is the strength of their hands" | "might shall be their right" (published), "who take the law into their own hands" (an English idiom with another sense), "fist-law men" |
| ἐξαλαπάζω (WD 189) | "plunder utterly" | "plunder" | not new: the Iliad (1.129) |
| εὔορκος (WD 190) | "the man true to his oath" | "one who is true to his oath" | "the man who keeps his oath" (published), "the oath-keeper" |
| χάρις (WD 190) | "gratitude" | "thanks" | "favour" (published); not new: the Iliad's 9.316 row ("gratitude" in both layers; `i` varies to "thanks" only to avoid "no favour") |
| κακῶν ῥεκτήρ (WD 191) | "the doer of evils" | "the doer of evil deeds" | "the evil-doer" (published) |
| δίκη δ’ ἐν χερσί (WD 192) | "and justice in hands" | "justice will lie in men's hands" | "strength will be right" (published), "might makes right" (a proverb with its own picture) |
| αἰδώς · Αἰδώς (WD 192, 200) | "shame" · "Shame" | same | "Aidos", "Reverence", "Modesty"; the tables' αἰδώς "shame" (24.44) |
| Νέμεσις (WD 200) | "Resentment" | same | not new: Th. 223 |
| ζῆλος (lower case, WD 195) | "rivalry" | "Rivalry" (sentence-initial) | "envy" (published; the note gives the bad sense), "jealousy", "Zeal"; the house Ζῆλος "Rivalry" (Th. 384) |
| δυσκέλαδος · στυγερώπης (WD 196) | "ill-sounding" · "hateful-faced" | "ill-sounding" · "with a hateful face" | "foul-mouthed", "with scowling face" (published), "of hateful look" |
| ὁμαρτέω (WD 196) | "will keep company" | "will keep company with" | "will go along with" (published), "accompany", "attend" (kept for ὀπηδέω) |
| λευκοῖσιν φάρεσσι (WD 198) | "with white cloaks" | "in white cloaks" | "white robes" (published), "mantles"; φᾶρος "cloak" as the Iliad (2.43) |
| ἀλκή with the genitive of what is warded off (WD 201) | "might" | "defence" | "help" (published), "remedy"; `l` keeps the tables' "might", `i` gives the sense with the genitive |

### hesiod-013 (WD 202–292)

| Greek | `l` | `i` | avoided on purpose |
|---|---|---|---|
| αἶνος (fable, WD 202) | "a fable" | "a fable" | "parable", "story", "tale" (μῦθος / λόγος); the Iliad's αἶνος "praise" (23.651) is the word's other sense, and the note gives it |
| ἴρηξ · ἀηδών ποικιλόδειρος (WD 203) | "a hawk" · "a nightingale, dapple-necked" | "a hawk" · "a dapple-necked nightingale" | "falcon" (the Odyssey's ἴρηκες at 5.66; the Iliad's ἴρηξ is "hawk", 13.62), "speckle-necked", "with mottled throat", "many-coloured"; ποικίλος "dappled" + δειρή "neck" |
| ὄνυξ (of a bird, WD 204–205) | "talons" | "talons" | "claws", "nails" |
| γναμπτοῖσι … ὀνύχεσσι (WD 205) | "the bent talons" | "the curved talons" | "crooked", "hooked"; follows the Iliad's γναμπτῇσι γένυσσιν "bent jaws" / "curved jaws" (11.416) |
| ἐπικρατέως … πρὸς μῦθον ἔειπεν (WD 206) | "mightily spoke a word" | "spoke … mightily" | "masterfully", "with authority"; not new in its parts: ἐπικρατέως "mightily" (Iliad 16.67) and πρὸς μῦθον ἔειπεν "spoke a word to" (Iliad 2.59) |
| δαιμονίη (to a bird, WD 207) | "Strange one" | "Strange one" | "Strange woman" (the Iliad's for a woman, 1.561, 6.486; here the hearer is a nightingale), "Poor thing", "Silly creature"; follows hesiod-007's Δαιμόνι’ "Strange one" (Th. 655) |
| ἀοιδός (of the nightingale, WD 208) | "minstrel" | "minstrel" | "singer", "songstress"; keeps the word Hesiod uses of the poet (Th. 99), so the reader hears that the hawk calls her a poet |
| ὠκυπέτης ἴρηξ, τανυσίπτερος ὄρνις (WD 212) | "the swift-flying hawk, the long-winged bird" | "the hawk, swift of flight, the long-winged bird" | "swift-winged" (that is ὠκύπτερος, Iliad 13.62), "wide-winged"; ὠκυπέτης as the Iliad's horses (8.42), τανυσίπτερος as the Odyssey (5.65) |
| Ὕβρις (person, WD 217) · ὕβρις | "Insolence" · "insolence" | same | "Hybris", "Outrage", "Violence", "Pride"; the house ὕβρις "insolence" (hesiod-012), capitalised as the edition prints it |
| Δίκη (person, WD 217, 220, 256) · δίκη · δίκαι | "Justice" · "justice" · "judgments" | same | "Dike", "Right"; the house words (Th. 902, WD 9, 36, 124, 192); δίκη of the penalty that falls on the guilty (WD 239) keeps "justice", with a note |
| σκολιαὶ δίκαι (σκολιῇσι δίκῃσιν, σκολιῇς δίκῃς, σκολιέων δικέων, WD 219, 221, 250, 264) | "crooked judgments" | "crooked judgments" | "crooked verdicts", "unjust decisions", "perverse judgments"; the opposite of the house ἰθείῃσι δίκῃσιν "straight judgments" (Th. 86, WD 36) |
| σκολιῶς (WD 258, 262) | "crookedly" | "crookedly" | "unjustly", "dishonestly"; the adverb of σκολιός "crooked" |
| ῥόθος (WD 220) | "an uproar" | "an uproar" (+ note: sense here not certain) | "a clamour", "a murmur", "rushing"; Homer has only the adjective, of surf (ῥόθιον, Odyssey 5.412); here the noise as Justice is dragged |
| ἄνδρες δωροφάγοι (WD 220–221) · βασιλῆς … δωροφάγοι (vocative, WD 263–264) | "men, gift-devouring ones" · "kings, … gift-devouring ones" | "men who devour gifts" · "you kings who devour gifts" | not new: the house βασιλῆες δωροφάγοι (WD 38–39) |
| σκολιῇς … δίκῃς κρίνωσι θέμιστας (WD 221) | "with crooked judgments decide the rules of right" | "decide the rules of right with crooked judgments" | "pass crooked judgments" (the Iliad's `i` for σκολιὰς … θέμιστας, 16.387, where θέμιστες carry the crookedness; here δίκαι do, and θέμιστες keep "rules of right" as Th. 85) |
| ξεῖνοι · ἔνδημοι (WD 225) | "strangers" · "their own people" | same | "guests" (hesiod-012's ξεῖνος at 183, where the pair is guest and host), "foreigners", "citizens", "natives" |
| τέθηλε · θάλλουσιν · ἀνθεῦσιν (WD 227, 236) | "flourishes" · "flourish" · "blossom" | same | "prospers", "thrives", "bloom"; θάλλω keeps "flourish" (θαλερός "flourishing"), ἀνθέω "blossom" |
| εἰρήνη κουροτρόφος (WD 228) | "peace, nurse-of-youths" | "peace, the nurse of youths" | "Peace" with a capital (the edition prints lower case), "who rears children", "nurse of the young"; κουροτρόφος as hesiod-005 (Th. 450) and the Iliad table |
| ἰθυδίκαι (ἰθυδίκῃσι … ἀνδράσι, WD 230) | "straight-judging men" | "men who judge straight" | "just-dealing", "righteous", "honest judges"; ἰθύς "straight" + δίκη |
| θαλίῃς … ἔργα νέμονται (WD 231) | "in festivities … they have the enjoyment of the works" | "in festivities they enjoy the fruits of the works" | "feasts" (kept for δαῖτες), "abundance" (the draft; the Iliad's singular θαλίη, 9.143, which the hesiod-009 row for the plural θαλίαι, Th. 917, turns down); ἔργα νέμονται as WD 119 |
| εἰροπόκοι ὄιες · μαλλοί (WD 234) | "the fleecy sheep" · "wool" | same | "woolly", "fleeces" (beside "fleecy"); the Iliad's εἰροπόκοις ὀΐεσσι "fleecy sheep" (5.137) |
| ἐπὶ νηῶν νίσσονται (WD 236–237) | "on ships do they go" | "go to sea on ships" | "sail", "voyage" |
| ἀπηύρα with the genitive (WD 240) | "reaps the fruit of" | "reaps the fruit of" | "suffers for", "pays for" (each decides how bitter the phrase is), "takes away" (ἀπαυράω's sense with an accusative, Iliad 15.462, which does not fit here); the note gives the construction |
| ἀλιτραίνω (WD 241) | "sins" | "sins" | "offends", "transgresses", "does wrong"; ἀλιτρός "sinful" (Iliad 8.361) |
| λιμὸς … καὶ λοιμός (WD 243) | "hunger … with plague" | "hunger and plague" | "famine and pestilence" (loses the near-rhyme less than it adds Latin), "famine" (λιμός is "Hunger" at Th. 227) |
| φραδμοσύναι (Ζηνὸς φραδμοσύνῃσιν, WD 245) | "the shrewdness of Zeus" | same | "devising", "counsel", "contrivance"; not new: Th. 626 Γαίης φραδμοσύνῃσιν "by the shrewdness of Earth" |
| τήνδε δίκην (WD 249, 269) | "this judgment" | "this judgment" | "this punishment", "this justice" (the note gives the other sense); as WD 39's `l` (its `i` there is "this case", which would narrow 249 and 269 to the lawsuit) |
| τρὶς μύριοι (WD 252) | "thrice ten thousand" | "three times ten thousand" | "thirty thousand" (loses the Greek's way of counting), "countless" (that is μυρίοι) |
| Ζηνὸς φύλακες θνητῶν ἀνθρώπων (WD 253) | "Zeus’ guardians of mortal men" | same | "watchers", "spirits"; φύλακες "guardians" as WD 123 |
| παρθένος Δίκη, Διὸς ἐκγεγαυῖα (WD 256) | "a maiden, born of Zeus" | "a maiden, the daughter of Zeus" | "virgin", "sprung from Zeus"; παρθένος "maiden" as Th. 514, WD 71 |
| ὀνοτάζω (WD 258) | "making light of" | "making light of" | "slighting", "scorning", "blaming"; follows the Odyssey's ὄνομαι "make light of" (17.378) |
| γηρύομαι (Dike to Zeus, WD 260) | "proclaims" | "proclaims" | "tells of", "denounces", "reports"; the verb of Th. 28 γηρύσασθαι "proclaim" |
| παρκλίνωσι δίκας (WD 262) | "bend judgments aside" | "bend judgments aside" | "pervert justice", "twist the verdicts" |
| Διὸς ὀφθαλμός (WD 267) | "the eye of Zeus" | "the eye of Zeus" | "Zeus’ all-seeing eye" (adds a word) |
| νόμος (WD 276) | "law" | "law" | "ordinance", "rule" (kept for θέμιστες "rules of right"), "custom"; the note: from νέμω "deal out", not in Homer |
| ὄλβος (WD 281) | "prosperity" | "prosperity" | "happiness", "wealth" (πλοῦτος); the hesiod tables' ὄλβος (Th. 420, 974) |
| μαρτυρίαι (WD 282) | "testimony" | "testimony" | "witness-bearing", "evidence" |
| νήκεστον ἀασθῇ (WD 283) | "is incurably bewildered" | "is bewildered past cure" | "is hopelessly blinded", "is ruined beyond healing"; νήκεστος "incurable", as the Iliad's ἀνήκεστος (5.394) and ἀάω "bewilder" (Iliad 19.113) |
| ἀμαυροτέρη γενεὴ μετόπισθε (WD 284) | "the generation is left dimmer hereafter" | "leaves a dimmer generation after him" | "his family is obscure", "his offspring fade"; ἀμαυρός "dim" (Odyssey 4.824), γενεή "generation" as WD 160 |
| κακότης (against ἀρετή, WD 287) | "baseness" | "baseness" | "badness", "wickedness", "misery" (the note says it is both worthlessness and poverty); the Iliad table's κακότης "baseness" (2.368) |
| ἰλαδόν (WD 287) | "in troops" | "even in plenty" | `l` keeps the Iliad's "in troops" (2.93, from ἴλη "troop"); `i` departs because a troop of baseness is not English, and the note gives the sense "in quantity"; "in heaps", "in droves" (each a new picture) |
| λείη ὁδός (WD 288) · οἶμος (WD 290) | "the road … smooth" · "the path" | same | "way" for both; ὁδός keeps "road" (WD 216), οἶμος is kept apart as "path" |
| μακρὸς … καὶ ὄρθιος … καὶ τρηχύς (WD 290–291) | "long and steep … and rough" | same | "uphill", "rugged" (τρηχύς keeps the Iliad's "rough") |
| μύρομαι (μύρετο, WD 206) | "was mourning" | "mourned" | "wept" (the draft; "weep" is kept for κλαίω, WD 222), "wailed" (kept for οἰμώζω); not new: the Iliad's μυρομένη "mourning" (6.373) |
| λάσκω (λέληκας, WD 207) | "have you screamed" | "are you screaming" | "shrieked" (the draft; turned down at Iliad 22.141), "cried out"; not new: the Iliad's λεληκώς "having screamed", of a falcon (22.141) |
| ἄτη of the ruin itself (ἄτῃσιν WD 216, ἄτη WD 231) | "bewilderments" · "bewilderment" | "ruin" | `l` keeps the house "bewilderment" (Iliad 1.412, Odyssey 21.302) for the family with ἀάω (WD 283); `i` gives "ruin", as the Odyssey does where the word names the disaster (12.372): "bewilderment" beside hunger (231) does not read as a calamity; the notes say so |
| ἐπὶ … πάγχυ λάθεσθε (WD 264) | "utterly forget" | "forget … utterly" | "put away all memory" (the draft; a paraphrase in `l`), "altogether" (kept for πάμπαν, WD 275 βίης δ’ ἐπιλήθεο πάμπαν "forget might altogether") |
| καλιή (WD 301, 307, 374) | "granary" | "granary" | "barn" (a building for hay and beasts as well), "hut", "cabin" (the word's first sense, which the note gives), "store-house" |
| Πέρση, δῖον γένος (WD 299) | "Perses, heavenly race" | "Perses, of heavenly race" | "divine offspring", "noble stock", "god-born"; follows the Iliad's δῖον γένος "the heavenly race" (9.538) and the house γένος "race"; the note says the force (claim, courtesy or irony) is not known |
| νήπιε Πέρση (WD 397) | "foolish Perses" | "foolish Perses" | "fool", "simpleton"; not new: the Iliad's νήπιε "foolish one" (18.295) and WD 286 μέγα νήπιε Πέρση "greatly foolish Perses" without μέγα |
| ἐργάζομαι · ἀεργός · ἀεργίη (WD 299–316, 397) | "work" · "idle" · "idleness" | same | "labour", "toil" (kept for πόνος), "lazy", "sloth"; ἀεργίη as the Odyssey's 24.251; the note at 302 gives ἀ- + ἔργον |
| κηφῆνες κόθουροι (WD 304) | "the docked-tailed drones" | "the docked-tailed drones" (+ note: κόθουρος only here, sense not certain; long explained as "stingless") | "stingless" (the old explanation, not the word's build; also a published version's wording; decided at review, the draft had it in `i`), "stub-tailed", "lazy drones"; κηφήν "drone" as Th. 595 |
| ὀργή (temper, WD 304) | "temper" | "temper" | "anger", "wrath" (the later sense, not yet the word's), "nature", "disposition" |
| μελετάω · μελέτη (WD 316, 380) | "attend to" · "attention" | same | "care for", "care" (kept for μελεδῶνες, WD 66), "practice", "diligence" |
| δαίμονι δ’ οἷος ἔησθα (WD 314) | "whatever you were by a divinity" | "whatever lot a divinity has dealt you" (+ note: sense not certain) | "whatever your fortune", "as you are by fortune" (each decides the crux and drops δαίμων); δαίμων "divinity" as the Iliad table (1.222) |
| ἀεσίφρων θυμός (WD 315, 335) | "senseless heart" | same (+ note: meaning not known) | not new: the Odyssey's ἀεσίφρων "senseless" (21.302) |
| αἰδώς … ἥ τ’ ἄνδρας μέγα σίνεται ἠδ’ ὀνίνησιν (WD 318 = Iliad 24.45) | "shame, which greatly harms men and also helps them" | "shame that does men great harm and also good" | the published English of Iliad 24.45, reused |
| κεχρημένος ἀνήρ (WD 317) | "the needy man" | "a man in need" | "the poor man", "the beggar"; follows the Odyssey's κεχρημένῳ ἀνδρί "a needy man" / "a man in need" (17.347) |
| θάρσος (WD 319) | "courage" | "courage" | "boldness", "confidence" (the note gives it); the Iliad's μένος καὶ θάρσος "force and courage" (5.2) |
| χαλεποῖσι καθαπτόμενος ἐπέεσσιν (WD 332) | "accosting him with harsh words" | "addressing him directly with harsh words" | "accosting" in `i` (the draft; the house `i` is "addressing directly" with words of any kind: soft, Iliad 1.582; hostile, Odyssey 18.414, 20.322; decided at review), "reviling", "railing at"; not new: the table's καθαπτόμενος row with χαλεπὰ ἔπεα "harsh words" (Iliad 23.489) |
| κακῷ ἐπὶ γήραος οὐδῷ (WD 331) | "on the evil threshold of old age" | same | "baneful" (kept for ὀλοός, Iliad 24.487); the table's γήραος οὐδός "the threshold of old age" with κακός "evil" |
| ἀγαίομαι (WD 333) | "is indignant" | "is indignant" | "is angry" (χολόομαι), "resents" (νεμεσάω, 303); the Odyssey's ἀγαιομένου "being indignant" (20.16) |
| ἀμοιβή (WD 334) | "recompense" | "recompense" | "requital", "return", "punishment"; the Odyssey's ἐπιεικέα ἀμοιβήν "a fitting recompense" (12.382) |
| φάος ἱερόν (dawn, WD 339) | "the sacred light" | "the sacred light" | "holy light", "daylight"; ἱερός "sacred" as ἱερὸν ἦμαρ "the sacred day" (Iliad 8.66) |
| σπονδαί · θύεα (WD 338) | "libations" · "offerings" | same | "incense", "burnt offerings" (the note says θύος is something burnt); the Iliad's θυέεσσιν "offerings" (6.270) |
| ἵλαος κραδίη καὶ θυμός (WD 340) | "a gracious heart and spirit" | same | the Iliad's ἵλαος "gracious" (1.583) and κραδίην καὶ θυμόν "heart and spirit" (2.171) |
| γείτων (WD 343–349, 400) | "neighbour" | "neighbour" | not new in sense (WD 23); fixed here for the run of sayings |
| πηοί (WD 345) | "kinsmen" | "kinsmen" (+ note: by marriage) | not new: the Iliad's πηούς (3.163) |
| ἄζωστοι · ζώσαντο (WD 345) | "ungirt" · "gird themselves" | "ungirt" · "are still girding themselves" ("stop to gird themselves", the draft, is a published version's wording; decided at review) | "without their belts", "in haste", "half-dressed" |
| πῆμα (WD 346, 366) | "a woe" | "a woe" | "bane", "plague", "curse"; the Iliad's πῆμα "woe" (3.160) |
| ὄνειαρ (WD 346) | "a help" | "a help" | not new: the Iliad's 22.433 |
| ἔμμορέ τοι τιμῆς (WD 347) | "he has a share of honour" | same | not new: the Odyssey's ἔμμορε τιμῆς (11.338) |
| ἄρκιος (WD 351, 370) | "sure" (351) · "sufficient" (370) | "sure" · "ample" | 351 follows the Iliad's ἄρκιον (15.502), `i` "sure", and takes "sure" for `l` too, because the Iliad's `l` "assured" is impersonal there and of a man would read as "self-confident"; 370 follows the Iliad's μισθὸς ἄρκιος "the wage … sufficient" / "the pay … ample" (10.304), with a note giving the other sense |
| κακὰ κέρδεα ἶσ’ ἀάτῃσιν (WD 352) | "evil gains are equal to bewilderments" | "evil gains are as good as ruin" | the hesiod-013 ἄτη row: `l` "bewilderment", `i` "ruin" where the disaster is meant |
| δώς · ἅρπαξ · δότειρα (WD 356) | "giving" · "snatching" · "a giver" | same | "Gift", "Robbery" (personifications the edition does not print), "theft", "bestower" |
| αἴθοπα λιμόν (WD 363) | "fire-faced hunger" | "fire-faced hunger" (+ note: the burning of an empty belly) | "hunger that has the look of fire" (the table's `i` for wine, bronze and smoke, which is not sense with hunger), "burning hunger", "fiery hunger"; `i` departs from the table for that reason and keeps the `l` word, so the epithet stays the same English |
| φίλον ἦτορ (WD 360) | "the dear heart" | "the dear heart" | not new: the house φίλον ἦτορ "dear heart"; the article, not "his", because the Greek does not say whose (the note) |
| πίθος ἀρχόμενος καὶ λήγων (WD 368) | "the jar beginning and ending" | "when the jar is beginning and when it is ending" | "first opened … running low" (the note's sense), "full … empty"; πίθος "jar" as WD 94 |
| πυγοστόλος (WD 373) | "rump-decking" | "who decks out her rump" (+ note: only here, sense not certain) | "with a trailing gown", "flaunting her hips", "bum-tricking", "shapely" |
| αἱμύλα κωτίλλουσα (WD 374) | "wheedling things chattering" | "with wheedling chatter" | "coaxing", "flattering words", "prattling sweet nothings" |
| φηλήτης (WD 375) | "cheats" | "cheats" | "thieves", "deceivers", "robbers" |
| μουνογενὴς πάις (WD 376) | "the son … an only child" | "the son … an only child" | not new: the hesiod-005 μουνογενής "an only child" (Th. 426, 448), with πάις "the son" as subject; "an only-born son" / "an only son" (the draft, which did not use the table row; decided at review), "only-begotten" (a Biblical echo) |
| Πληιάδες Ἀτλαγενεῖς (WD 383) | "the Pleiades, Atlas-born" | "the Pleiades, born of Atlas" | "daughters of Atlas" (adds a word the compound does not have; the note gives it), "the Seven Sisters"; capitalised although the edition prints πληιάδων |
| ἐπιτέλλομαι · δύομαι (of stars, WD 383–384) | "are rising" · "are about to set" | same | "appear", "go down", "sink" |
| ἄμητος · ἄροτος (WD 384) | "the harvest" · "the ploughing" | same | "reaping", "tillage", "sowing" (that is σπείρειν, 391) |
| περιπλομένου ἐνιαυτοῦ (WD 386) | "as the year rolls round" | "as the year comes round" | the Odyssey's περιπλομένων ἐνιαυτῶν (1.16, hesiod-002) in the singular |
| χαρασσομένοιο σιδήρου (WD 387) | "when the iron is being sharpened" | same | "when sickles are whetted" (names the tool), "when the blade is honed" |
| ἄγκεα βησσήεντα (WD 389) | "valleys full of glens" | "valleys full of glens" | the Iliad's ἄγκεα "valleys" (22.190) with hesiod-002's βησσήεις "full of glens" (Th. 129) |
| πόντος κυμαίνων (WD 390) | "the swelling sea" | same | "billowing", "surging" (the Odyssey's `l` and `i` in odyssey-017, which differ from each other); the published Iliad's ἐπὶ πόντον … κυμαίνοντα "the swelling sea" (iliad-088) |
| γυμνὸν σπείρειν … βοωτεῖν … ἀμάειν (WD 391–392) | "naked sow … plough … reap" | "sow naked, plough naked, and reap naked" | "lightly clad", "stripped" (the sense, which the note gives) |
| ἔργα Δημήτερος (WD 393) | "the works of Demeter" | same | "Demeter's crops", "the fruits of Demeter"; ἔργα keeps "works" |
| διετεκμήραντο (WD 398) | "have fixed" | "have fixed" | "ordained", "appointed", "marked out" (the δια- the note explains); the Iliad table's τεκμαίρομαι "fix" |
| θυμὸν ἀχεύων (WD 399) | "grieving in heart" | "grieving at heart" | not new: the Iliad's 5.869 |
| ἐπέων νομός (WD 403) | "the pasture of words" | "pasture of words" | "range", "store", "flow of words"; the published Iliad's ἐπέων δὲ πολὺς νομός "of words wide is the pasture" (20.249) |
| λιμοῦ ἀλεωρή (WD 404) | "the defence from hunger" | "defended from hunger" | "protection", "escape"; the Iliad's ἀλεωρή "defence" (12.57) |

### hesiod-015 (WD 405–503)

| Greek | `l` | `i` | avoided on purpose |
|---|---|---|---|
| βοῦν ἀροτῆρα (WD 405) | "an ox, a ploughing one" | "an ox to plough with" | "plough-ox" in `l` (hides that ἀροτήρ is the Iliad's "ploughman", 18.542, used here like an adjective), "draught-ox" |
| κτητήν, οὐ γαμετήν (WD 406) | "an acquired one, not a wedded one" | "a woman you have acquired, not one you have married" | "bought" (decides that κτητός means purchase), "a slave", "a concubine"; κτάομαι "acquire", γαμέω "marry"; the note says what the edition prints (no brackets) |
| ἐτωσιοεργός · ἀμβολιεργός (WD 411, 413) | "vain-working" · "work-delaying" | "who works to no purpose" · "who puts off his work" | "idler", "sluggard", "procrastinator" (Latin, and loses ἔργον); ἐτώσιος keeps the tables' "in vain", ἀναβάλλομαι "put off" (Iliad 2.436) |
| ἀναβάλλομαι (WD 410, 412) | "put off" | "put off" | "delay", "postpone"; not new: the Iliad's ἀμβαλλώμεθα (2.436) |
| μένος ὀξέος ἠελίοιο (WD 414) | "the might of the sharp sun" | "the might of the keen sun" | "the piercing sun", "the fierce sun", "the scorching sun", "the strength"; μένος "might" as πυρὸς μένος (Th. 563); ὀξύς keeps the tables' "sharp" in `l`; `i` takes "keen", the Iliad's `i` for ὀξύς (2.440), because "sharp sun" is not English of heat |
| καῦμα ἰδάλιμον (WD 415) | "sweat-bringing heat" | "the heat that makes men sweat" | "sweltering", "oppressive heat" (each loses ἰδίω "sweat") |
| μετοπωρινόν (WD 415) | "in autumn" | "the autumn (rain)" | "in the fall", "after harvest" |
| βρότεος χρώς (WD 416) | "the skin of mortals" | "men's skin" | "mortal flesh" ("flesh" is kept for σάρξ), "the body"; χρώς keeps the tables' "skin", βρότεος the adjective of βροτός |
| Σείριος ἀστήρ (WD 417) | "Sirius, the star" | "the star Sirius" | "the Dog Star" (the note gives it), "the scorching star" |
| κηριτρεφής (κηριτρεφέων ἀνθρώπων, WD 418) | "death-fate-reared" | "reared for their death-fate" (+ note: sense not quite certain) | "doomed", "born to die", "short-lived", "Doom-nurtured" ("Doom" is kept for μόρος); κήρ keeps the Iliad's "death-fate", τρέφω "rear" |
| ἀδηκτοτάτη (WD 420) · ἀκιώτατοι (WD 435) | "least worm-bitten" · "least worm-eaten" | "least eaten by worms" (both) | "soundest", "least rotten"; `l` keeps the two words apart (δάκνω "bite"; κίς "wood-worm"); the notes say both are rare and the second uncertain |
| ὕλη (cut wood, WD 421) | "the wood" | "the wood" / "the trees" | "forest" (the tables' word for standing woodland, which does not suit "cut with iron"), "timber" in the text (kept for the note) |
| ὥρια ἔργα (WD 422) | "the works in season" | "that each work has its season" | "seasonable tasks", "timely work"; ὥριος "in season" as WD 392 |
| ὄλμος · ὕπερον · ἄξων · σφῦρα · ἄψις (WD 423–426) | "mortar" · "pestle" · "axle" · "mallet" · "felloe" | same | "trough", "beetle", "hammer" (σφῦρα of a smith in Homer; here of wood, the note says so), "wheel-rim", "arch"; ἄξων "axle" as the Iliad (5.838) |
| τριπόδης · τρίπηχυς · ἑπταπόδης · ὀκταπόδης · τρισπίθαμος · δεκάδωρος (WD 423–426) | "of three feet" · "of three cubits" · "of seven feet" · "of eight feet" · "of three spans" · "of ten palms" | "three feet long" etc.; "for a wagon of ten palms" | "three-footed" (reads as a tripod), "ten-handbreadth"; δῶρον "palm" as the Iliad's ἑκκαιδεκάδωρα (4.109) |
| κᾶλα (WD 427) | "timbers" | "pieces of wood" | "logs", "staves", "beams" (kept for δοῦρα) |
| γύης (part of the plough, WD 427, 436) | "plough-tree" | "plough-tree" (+ note: the curved timber; also a land measure in the Iliad) | "plough-knee", "stilt", "share-beam" (kept for ἔλυμα); the Iliad's γύης as a land measure (9.579) is the other sense, and the note says so |
| ἔλυμα (WD 430, 436) | "share-beam" | "share-beam" | "stock", "sole", "share-holder", "plough-body" |
| ἱστοβοεύς (WD 431, 435) | "pole" | "pole" | "beam" (ambiguous beside "share-beam"), "draught-pole", "plough-beam" |
| ἐχέτλη (WD 467) | "handle" | "plough-handle" | "stilt", "plough-tail", "hilt" |
| ἄροτρον αὐτόγυον καὶ πηκτόν (WD 433) | "self-treed and jointed" | "one self-treed and one jointed" | "of one piece", "natural" (each gives the sense instead of the compound αὐτός + γύης; the note gives it); πηκτὸν ἄροτρον keeps the tables' "jointed plough" |
| Ἀθηναίης δμῷος (WD 430) | "a servant of Athena" | "a servant of Athena" | "Athena's craftsman", "the carpenter" (the note gives it), "slave"; δμῷος is a by-form of δμώς "servant" |
| γόμφοι (WD 431) | "pegs" | "pegs" | "dowels", "nails", "bolts" |
| δάφνη · πτελέη · δρῦς · πρῖνος / πρίνινος (WD 428–436) | "laurel" · "elm" · "oak" · "holm-oak" / "of holm-oak" | same | "bay" (hesiod-001 has "laurel", Th. 30), "ilex", "evergreen oak" (the note gives it) |
| βόε … ἐνναετήρω ἄρσενε (WD 436–437) | "two oxen of nine years, males" | "two male oxen nine years old" | "bullocks", "a pair of steers"; the dual shown by "two" |
| τεσσαρακονταετὴς αἰζηός (WD 441) | "a forty-year-old vigorous man" | "a vigorous man of forty" | "a lusty fellow", "a man in his prime"; αἰζηός keeps the Iliad's "vigorous" (16.716 row) |
| ἄρτος τετράτρυφος, ὀκτάβλωμος (WD 442) | "a loaf, four-broken, eight-morselled" | "a loaf broken in four, of eight morsels" (+ note: sense disputed) | "quartered", "eight-slice", "of four quarters and eight portions" (each decides the crux) |
| ἐπισπορίη (WD 446) | "over-sowing" | "sowing the same ground twice" | "waste of seed", "double sowing" |
| ἐπτοίηται (WD 447) | "is in a flutter" | "is all in a flutter" | "is terrified" (the Odyssey's "were terrified" for the aorist, 22.298, is of fear; here the perfect is of restless eagerness), "is distracted", "gets excited" |
| γέρανος · κεκληγυίης (WD 448–449) | "the crane" · "shrieking" | "the crane" · "giving its shrill cry" | "clamouring", "calling"; κεκλήγων keeps the Iliad's "shrieking" / "with a shrill cry" (5.591) |
| ἀρότοιο σῆμα (WD 450) | "the sign of ploughing" | "the sign for ploughing" | "signal", "token", "omen"; σῆμα "sign" as the tables |
| ἀβούτης (WD 451) | "oxless" | "who has no oxen" | "without cattle", "poor"; ἀ- + βοῦς |
| ἀπαναίνομαι (WD 454) | "reject" | "say no" | "refuse" (the Iliad keeps it for ἀποείπῃ, 1.515); ἀναίνομαι keeps the Iliad's "reject" (9.510) |
| φρένας ἀφνειός (WD 455) | "rich in his wits" | "rich only in his own wits" | "rich in imagination", "a dreamer"; ἀφνειός keeps "rich", φρένες "wits" as the tables; `i` adds "only" for the irony the note explains |
| δούρατα (of a wagon, WD 456) | "timbers" | "timbers" | "pieces", "planks", "spears" (the battle sense) |
| αὔην καὶ διερήν (WD 460) | "dry and wet" | "dry ground and wet" | "in drought or rain"; διερός here plainly "wet" (the Odyssey's διερός at 6.201 and 9.43 is uncertain) |
| ἦρι (WD 462) | "in spring" | "in spring" (+ note: in Homer ‘early in the day’) | "early" (the Iliad's ἦρι μάλ’ "very early", 9.360, which the note gives) |
| νειός (WD 463–464) | "fallow" | "fallow" | "fallow land" (the Iliad's `l` for ἐν νειῷ, 13.703, kept where the noun needs it), "new land", "tilth" |
| ἀλεξιάρη · εὐκηλήτειρα (WD 464) | "curse-warder" · "soother" | "wards off curses" · "soothes (children)", nouns turned to verbs (+ note: both uncertain) | "protector from harm", "children's comforter", "averter of famine" (each decides the crux) |
| Ζεὺς χθόνιος (WD 465) | "Zeus of-the-earth" | "Zeus of the earth" (+ note: sense uncertain) | "Zeus of the underworld" (that is the Iliad's καταχθόνιος, 9.457), "Chthonian Zeus", "infernal Zeus" |
| Δημήτηρ ἁγνή (WD 465) | "Demeter, the pure" | "pure Demeter" | "holy", "chaste"; ἁγνός keeps the tables' "pure" (Ἄρτεμις ἁγνή) |
| Δημήτερος ἱερὸν ἀκτήν (WD 466) | "Demeter's sacred meal" | "the sacred meal of Demeter" | "holy grain", "corn"; Δημήτερος ἀκτή keeps the tables' "the meal of Demeter", ἱερός "sacred" |
| ὅρπηξ (goad, WD 468) · ἔνδρυον · μέσαβα (WD 469) | "goad" · "pin" · "yoke-straps" | same (+ note: ἔνδρυον and μέσαβα uncertain) | "rod", "switch", "peg" (kept for γόμφοι), "strap-pin", "yoke-band" |
| μακέλη (WD 470) | "mattock" | "mattock" | "hoe", "spade" |
| ἐυθημοσύνη · κακοθημοσύνη (WD 471–472) | "good management" · "bad management" | same | "good husbandry", "order", "orderliness", "mismanagement" |
| ἀδροσύνη (WD 473) · στάχυες | "fullness" · "the ears" | "fullness" · "ears of grain" | "ripeness", "heaviness", "corn-ears" |
| ἄγγεα (WD 475) · ἀράχνια | "vessels" · "cobwebs" | same | "jars" (the Iliad's ἄγγεα are "vessels", 2.471), "spiders' webs" |
| πολιὸν ἔαρ (WD 477, 492) | "grey spring" | "grey spring" (+ note: why grey is not certain) | "early spring", "bright spring", "white spring" (each decides); πολιός keeps the tables' "grey" |
| ἠελίοιο τροπαί (WD 479) | "the sun's turnings" | "the turning of the sun" (+ note: the winter solstice) | "the solstice" in the text (the note gives it), "midwinter" |
| ἀντία δεσμεύων (WD 481) | "binding it opposite-ways" | "binding it crosswise" (+ note: sense not certain) | "binding the sheaves end to end", "tying it the wrong way" |
| φορμός (WD 482) | "basket" | "basket" | "hamper", "pannier", "sack" |
| φάρμακον (remedy, WD 485) | "a remedy" | "remedy" | "drug" (the tables' word in the medical sense, Iliad 4.218, which the note gives), "cure", "charm" |
| κόκκυξ κοκκύζει (WD 486) | "the cuckoo cuckoos" | "the cuckoo first calls ‘cuckoo’" | "sings", "calls" alone (loses the imitation of the cry) |
| ὀψαρότης · πρῳηρότης (WD 490) | "the late-plougher" · "the early-plougher" | "the man who ploughs late" · "the man who ploughs early" | "laggard", "early bird"; ἰσοφαρίζω keeps the Iliad's "match" (9.390) |
| ὥριος ὄμβρος (WD 492) | "rain in season" | "the rain that falls in its season" | "seasonable rain", "timely showers" |
| χάλκειος θῶκος (WD 493) | "the bronze-worker's seat" | "the bench at the smithy" | "the bronze seat" (χάλκειος is "of bronze", but the note gives the sense), "the forge", "council-seat" (the Odyssey's θῶκος, 15.468, which does not fit here); follows the Odyssey's χαλκήιος δόμος "a bronze-worker's house" (18.328) |
| ἐπαλὴς λέσχη (λέσχῃ, WD 493, 501) | "the warm place of idle talk" | "the warm place where idlers talk" | "club", "lounge", "gossip-shop"; not new: the Odyssey's λέσχη "a place of idle talk" / "some place where idlers talk" (18.329) |
| ἄοκνος (WD 495) | "unshrinking" | "who does not shrink from work" | "diligent", "unhesitating", "tireless"; ὄκνος keeps the Iliad's "hesitation" (5.817) in the note |
| ἀμηχανίη (WD 496) · πενίη (WD 497) | "helplessness" · "poverty" | same | "want", "distress", "need" (kept for χρεώ / κεχρημένος) |
| κενεὴ ἐλπίς (WD 498) | "empty hope" | "an empty hope" | "idle hope", "vain hope", "false hope"; κενεός keeps the tables' "empty", ἐλπίς "hope" as WD 96 |
| ἐλπὶς οὐκ ἀγαθή (WD 500) | "a hope not good" | "no good kind of hope" | not new: WD 317's αἰδὼς δ’ οὐκ ἀγαθή ("a shame not good" / "no good kind of shame", hesiod-014), with ἐλπίς for αἰδώς; the whole line keeps 317's English |
| προσελέξατο θυμῷ (WD 499) | "gathers to his heart" | "gathers … to his heart" (+ note: or ‘says to his heart’) | "broods over", "thinks of", "lays up" |
| κομίζω (hope, WD 500) | "takes care of" | "takes care of" | "escorts", "attends", "provides for"; not new: the Iliad's κομίσαντο "took care of" (1.594) |

### hesiod-016 (WD 504–608)

| Greek | `l` | `i` | avoided on purpose |
|---|---|---|---|
| Ληναιών (WD 504) | "Lenaion" | "the month of Lenaion" | "January" (the note gives the season), "Lenaeon", "the Lenaean month" |
| βουδόρος (βουδόρα, WD 504) | "ox-flaying" | "ox-flaying" (+ note: sense not certain) | "ox-skinning", "cruel", "biting", "fit to flay an ox" (the draft’s `i`; reviewer, pass 1: a published version’s frame); βοῦς + δέρω "flay" |
| πηγάς (πηγάδας, WD 505) | "frosts" | "frosts" | "ice", "hoar-frost"; from πήγνυμι "make solid" |
| δυσηλεγής (WD 506) | "painful" | "painful" (+ note: sense not certain) | not new: the tables' δυσηλεγής (Iliad 20.154, Odyssey 22.325) |
| Βορέης / Βορέας (WD 506, 518, 547, 553) | "the north wind" | "the north wind" | "Boreas", "the North Wind" with capitals (the Homeric English; lower case here as in hesiod-004 and -009, because validate_hesiod.py reads "West" as a translator's name and the winds are kept alike) |
| Θρῄκη ἱπποτρόφος (WD 507) · Θρηίκιος Βορέης (WD 553) | "Thrace, horse-rearing" · "the Thracian north wind" | "horse-rearing Thrace" · "the Thracian north wind" | "horse-breeding" (kept apart from ἱππόβοτος "horse-pasturing" and ἱππόπολος "horse-herding"); ἵππος + τρέφω "rear", as κηριτρεφής "reared" (hesiod-015) |
| εὐρέι πόντῳ (WD 507) | "on the broad open-sea" | "on the broad sea" | not new: the Odyssey's English (odyssey-061, unit at line 399: "the broad open-sea" / "the broad sea") |
| μέμυκε (earth and forest, WD 508) | "bellows" | "bellow" | "groans", "roars" (kept for βοάω, 511), "moans"; not new: the Iliad's μυκάομαι "bellowed" of gates (5.749, 12.460) |
| πιλνάω (WD 510) | "brings near" | "brings close" | "crushes", "flattens", "bows"; the active of πίλναμαι "draw near" (hesiod-007, Th. 703) |
| βοάω of a forest (WD 511) | "roars" | "roars" | "shouts", "cries"; the Iliad's κῦμα … βοάᾳ "the wave … roars" (14.394) |
| νήριτος ὕλη (WD 511) | "the numberless forest" | "the whole numberless forest" (+ note: meaning not certain) | "countless" (kept for μυρίος), "boundless" (kept for ἀπείρων, ἄσπετος), "vast", "immense" |
| φρίσσω (WD 512, 540) | "bristle" | "bristle" | "shiver", "shudder" (each decides that the word is of trembling, not of the hair standing up); not new: the Iliad's φρίσσουσιν ἄρουραι "the plough-lands bristle" (23.599) |
| μέζεα (WD 512) | "genitals" | "genitals" | "parts", "bellies", "hind-quarters"; the Aeolic form of μήδεα, so hesiod-002's μήδεα "the genitals" |
| λάχνη (of beasts, WD 513) | "woolly hair" | "woolly hair" | "down" (the Iliad’s for the hair on Thersites’ head, 2.219; the Odyssey’s 11.319–320 row says the word is properly "woolly hair"), "fur", "fleece" |
| δασύστερνος (WD 514) | "shaggy-breasted" | "shaggy-breasted" | "hairy-chested", "thick-coated" |
| τανύθριξ (αἶγα τανύτριχα, WD 516) | "the long-haired one" | "long-haired" | "shaggy" (kept for δασύς), "long-fleeced"; τανυ- "long" as τανυσίπτερος "long-winged" |
| πώεα (WD 516) | "the flocks" | "the flocks" | "sheep" (named in the note); the Iliad's πώεα οἰῶν "flocks of sheep" (11.678) |
| ἐπηετανός (WD 517, 607) | "never-failing" · (607, as a noun) "a never-failing supply" | same | "plentiful", "abundant", "thick"; not new: the Odyssey table's ἐπηετανός (6.86, 7.99) |
| ἲς ἀνέμου Βορέου (WD 518) | "the force of the wind, the north wind" | "the force of the north wind" | "the might" (kept for βίη, μένος), "strength" (κράτος); ἲς "force" as hesiod-004 (Th. 332) |
| τροχαλός (γέροντα, WD 518) | "running" | "running" (+ note: or "bent round"; sense not certain) | "bent", "bowed", "round-shouldered" (from τροχός "wheel"; the note gives it), "trotting", "hobbling" (reviewer, pass 1: kept; ἐυτρόχαλος, 599, is a different word, and each note now points to the other) |
| παρθενικὴ ἁπαλόχροος (WD 519) | "a maiden, soft-skinned" | "a soft-skinned maiden" | "tender-skinned" (τέρην is "tender", 522), "girl", "virgin"; παρθενική "maiden" as the Odyssey (11.39) |
| ἔργα πολυχρύσου Ἀφροδίτης (WD 521) | "the works of Aphrodite rich in gold" | same | "golden Aphrodite" (kept for χρυσέη), "the deeds of love"; πολύχρυσος as hesiod-010 (Th. 980), ἔργα "works" |
| λοεσσαμένη τέρενα χρόα … λίπ’ ἐλαίῳ χρισαμένη (WD 522–523) | "having bathed her tender skin … richly with oil having anointed herself" | "bathes her tender skin … anoints herself richly with oil" | not new: hesiod-001 (Th. 5) and the Odyssey (6.96) |
| riddling names: ἀνόστεος (WD 524) · τρίπους βροτός (WD 533) · φερέοικος (WD 571) · ἡμερόκοιτος ἀνήρ (WD 605) | "the boneless one" · "a three-footed mortal" · "the house-carrier" · "a day-sleeping man" | "the boneless one" · "a three-footed mortal" · "the house-carrier" · "a man who sleeps by day" | "the octopus", "an old man with a stick", "the snail", "the thief" (each solves the riddle in the text; the notes solve it); lower case, as the edition prints them |
| ἄπυρος οἶκος (WD 525) | "fireless house" | "fireless house" | "unfired" (the Iliad's ἄπυρος of a cauldron never set on the fire, 9.122, which does not suit a dwelling): a departure, said in the note |
| ἤθεα λευγαλέα (of the octopus, WD 525) | "pitiful haunts" | "pitiful haunts" | "abodes" (hesiod-012, WD 167, of men); ἤθεα of an animal's places "haunts" (Iliad 6.511), λευγαλέος "pitiful" (tables) |
| κυάνεοι ἄνδρες (WD 527) | "the dark men" | "the dark men" | "black men", "Ethiopians" (named in the note only as dark-skinned peoples of the south); κυάνεος "dark" as the tables |
| δῆμόν τε πόλιν τε (WD 527) | "land and city both" | "the land and city" | not new: the Odyssey's 6.3 |
| Πανέλληνες (WD 528) | "the Hellenes all together" | "all the Hellenes" | not new: the Iliad table (2.530) |
| κεραοὶ καὶ νήκεροι (WD 529) | "the horned and hornless" | "horned and hornless" | "antlered"; κεραός "horned" as the Iliad (3.24) |
| ὑληκοῖται (WD 529) | "forest-bedded ones" | "the creatures that make their beds in the forest" | "forest-dwellers" (ναίω is "dwell"), "woodland beasts", "forest-sleepers" (κοῖτος is lying down, not sleep); ὕλη "forest" + κοῖτος "bed" |
| λυγρὸν μυλιόωντες (WD 530) | "grievously grinding their teeth" | "grinding their teeth grievously" | "chattering", "miserably" (λυγρός keeps the tables' "grievous") |
| δρία βησσήεντα (WD 530) | "the thickets full of glens" | same | "copses" ("coppices" is kept for δρυμά), "wooded glens"; βησσήεις as hesiod-002 (Th. 130) |
| πυκινοὶ κευθμῶνες (WD 532) | "solid hiding-places" | "solid hiding-places" | not new: the Odyssey's `l` (10.283); its `i` "sties" is the pigs' sense |
| γλάφυ πετρῆεν (WD 533) | "a rocky hollow" | "a rocky hollow" | "rocky cave" (σπέος / ἄντρον), "cleft" |
| νίφα λευκήν (WD 535) | "the white snow" | "the white snow" | "snowflakes" (kept for νιφάδες) |
| ἔρυμα χροός (WD 536) | "a protection for your skin" | "a protection for your skin" | not new: the Iliad’s 4.137 ("protection for his skin"; the draft’s `l` "of the skin" left it) |
| χλαῖνα μαλακή · τερμιόεις χιτών (WD 537) | "a cloak, a soft one" · "a tunic with a border" | "a soft cloak" · "a bordered tunic" | "mantle", "shirt", "fringed", "long tunic" (the note gives "reaching to the feet" as a guess); τερμιόεις not new (Odyssey 19.242) |
| στήμων · κρόκη · μηρύομαι (WD 538) | "warp" · "weft" · "draw in" | "warp" · "weft" · "have … woven into" | "woof" (archaic beside "weft"), "spin", "weave" for μηρύομαι in `l` |
| σῶμα of the living (WD 540) | "body" | "body" | "corpse" (the Homeric sense, given in the note) |
| βοὸς ἶφι κταμένοιο (WD 541) | "of an ox slain with force" | "of an ox killed by force" | not new: the Iliad's 3.375 |
| πῖλος (WD 542, 546) | "felts" · "a felt" | "felt" · "a felt cap" | "padding", "hat", "bonnet"; πῖλος "felt" as the Iliad (10.265) |
| πρωτόγονοι ἔριφοι (WD 543, 592) | "first-born kids" | "first-born kids" | "firstling kids" (a Biblical echo), "early kids"; ἔριφος "kid" as the Odyssey (19.398) |
| κρύος ὥριον (WD 543) | "the cold … in its season" | "the cold … in its season" | "seasonable cold", "the winter cold"; ὥριος "in season" as WD 392, 422 |
| νεῦρον βοός (WD 544) | "the sinew of an ox" | "the sinew of an ox" | "ox-gut", "thong"; νεῦρον "sinew" (Iliad 4.122, 4.151) |
| ὑετοῦ ἀλέη (WD 545) | "a shelter from the rain" | "a shelter from the rain" | "rain-cape", "protection" |
| πῖλος ἀσκητός (WD 546) | "a felt, artfully-fashioned" | "an artfully fashioned felt cap" | "well-made", "neatly made"; ἀσκητός as the Odyssey table (23.189) |
| Βορέαο πεσόντος (WD 547) | "when the north wind has fallen" | "after the north wind has fallen" (+ note: swooped or dropped, not certain; the Odyssey’s ἄνεμος πέσε "the wind fell", 19.202) | "has fallen upon us", "has died down" (each decides the sense) |
| ἀὴρ πυροφόρος (WD 549) | "a wheat-bearing mist" | "a wheat-bearing mist" | "fruitful mist", "corn-bringing", "air" (ἀήρ is "mist" in the tables); πυρός "wheat" |
| μακάρων ἔργα (WD 549) | "the works of the blessed" | "the works of the blessed" | "the fields of the rich", "the gods' fields" (each decides; the note gives both); ἔργα "works", μάκαρες "the blessed" |
| ποταμοὶ αἰενάοντες (WD 550) · κρήνη αἰέναος (WD 595) | "rivers ever-flowing" · "a spring, ever-flowing" | "ever-flowing rivers" · "a spring that is ever-flowing" | not new: the tables' ἀέναος (Odyssey 13.109) |
| ἀνέμοιο θυέλλη (WD 551) | "the storm-blast of wind" | "the storm-blast of the wind" | not new: the Odyssey's 10.54 |
| πυκνὰ νέφεα (WD 553) | "the solid clouds" | "the dense clouds" | "thick" (the draft, after the Odyssey’s πυκνός of growth and cloth, 14.473, 14.521; reviewer, pass 1: the Iliad table has clouds already, πυκινὸν νέφος "solid cloud", 5.751, and πυκινὴν νεφέλην "a solid cloud" / "a dense cloud", 16.298, and treats πυκνός as the short form of πυκινός, 3.202); not new |
| σκοτόεις (σκοτόεν νέφος, WD 555) | "full of darkness" | "full of darkness" | "dark" (μέλας, κυάνεος), "gloomy" (δνοφερός), "murky" (ἐρεβεννός), "dusky" (ἐρεμνός), "shadowy" (σκιόεις), "gloom-filled" (ζοφερός, hesiod-008), "darkness-filled" (the draft’s `l`; reviewer, pass 1: -όεις adjectives take "full of" in the tables, στονόεις, ἱμερόεις, μητιόεις) |
| φθάμενος with an object (τόν WD 554, τήν WD 570) | "being beforehand with it / her" | "be ahead of it" / "be beforehand with her" ("get ahead of it", "before she comes", the draft; reviewer, pass 1: the second a published version’s clause) | "anticipating", "forestalling" (Latin), "outstrip" |
| μείς (WD 557) | "month" | "month" | the Ionic form of μήν (504) |
| ἁρμαλιή (WD 560) | "the ration" | "ration" | "allowance", "provisions", "food" |
| εὐφρόνη (WD 560) | "the nights" | "the nights" | "the kindly time" in the text (the note gives the build); a way of naming the night without its name |
| ἐπίρροθοι (WD 560) | "helpers" | "they help" | not new: the Iliad table's ἐπίρροθος "helper" (4.390) |
| ἰσοῦσθαι νύκτας τε καὶ ἤματα (WD 562) | "make equal the nights and the days" | "balance the nights and the days" (+ note: sense not certain) | "equalise", "even up the rations" (decides the crux) |
| γῆ πάντων μήτηρ (WD 563) | "earth, mother of all" | "earth, the mother of all" | "Earth" with a capital (the edition prints lower case, and γῆ is not the goddess's name Γαῖα), "mother earth" |
| καρπὸς σύμμικτος (WD 563) | "her fruit, mixed together" | "her fruit of every kind together" | "mingled harvest", "all manner of crops" |
| Ἀρκτοῦρος (WD 566) | "Arcturus" | "the star Arcturus" | "the Bear-guard" (the note gives it) |
| ἱερὸς ῥόος Ὠκεανοῖο (WD 566) | "the sacred stream of Oceanus" | same | "holy", "the streams of Ocean"; the Iliad's ἱερὸν ῥόον (11.726) with Oceanus as hesiod-002 |
| παμφαίνων (WD 567) | "all-shining" | "shining all over" | not new: the Iliad's 19.398 |
| ἀκροκνέφαιος (WD 567) | "at the edge of darkness" | "at the edge of darkness" | "at twilight", "at nightfall", "in the evening" (each loses ἄκρος), "at the edge of dusk" (the draft; reviewer, pass 1: κνέφας is "darkness" in the tables, Iliad 1.475, Odyssey 9.168, which turn down "dusk") |
| ὀρθογόη Πανδιονὶς … χελιδών (WD 568) | "the dawn-wailing daughter-of-Pandion … the swallow" | "the swallow, Pandion’s daughter, who laments at dawn" | "early-crying", "high-wailing" (ὀρθός "upright"; the note takes ὄρθρος), "Procne" (the Greek does not name her) |
| ἔαρος νέον ἱσταμένοιο (WD 569) | "when spring is newly beginning" | "with spring just beginning" | not new: the Odyssey's 19.519 |
| οἴνη (WD 570, 572) · σκάφος (WD 572) | "vines" · "digging" | same | "vineyard" (ἀλωή), "hoeing"; οἴνη is not Homer's word for the vine |
| ἅρπαι (the farmer's, WD 573) | "the reaping-hooks" | same | "sickles" (kept for δρέπανον); not new: hesiod-002's ἅρπη "reaping-hook" (Th. 175) |
| σκιεροὶ θῶκοι (WD 574) | "shady seats" | "shady seats" | "shaded benches"; θῶκος "seat" as WD 493 |
| ἐπ’ ἠόα κοῖτος (WD 574) | "lying abed till dawn" | "lying in bed till dawn" | "sleeping late", "a lie-in" |
| ὄρθρου (WD 577) | "at daybreak" | "at daybreak" | "at dawn" (kept for ἠώς, which follows in 578–580), "early" (kept for πρωί, ἦρι) |
| ἠὼς … τρίτην ἀπομείρεται αἶσαν (WD 578) | "dawn takes as her share a third portion of the work" | "dawn claims a third share of the work as her own" | "allots", "a third of the labour"; αἶσα "portion" as hesiod-005 (Th. 422) |
| προφέρει ὁδοῦ … ἔργου (WD 579) | "brings you forward on the road … in the work" | "puts you forward on your road … in your work" | "advances", "speeds" |
| ἐπέβησε κελεύθου (WD 580) | "sets upon their way" | "sets on their way" | "puts on the road" (ὁδός is "road", 579); κέλευθος "way" as the tables |
| σκόλυμος (WD 582) | "the golden thistle" | "the golden thistle" | "artichoke", "thistle" alone (kept for ἄκανθαι) |
| ἠχέτα τέττιξ (WD 582) | "the sounding cicada" | "the sounding cicada" | "shrill", "chirping", "loud-voiced", "grasshopper"; ἠχή "sound"; τέττιξ "cicada" as the Iliad (3.151) |
| λιγυρὴ ἀοιδή (WD 583) | "clear song" | "clear song" | not new: the Odyssey's 12.183 |
| πυκνόν (adverb, WD 584) | "thickly" | "again and again" | not new: the Iliad's πυκνὰ μάλα στενάχοντα "groaning very thickly" / "again and again" (21.417); "thick and fast" was turned down there |
| θέρος καματῶδες (WD 584) | "wearying summer" | "wearying summer" | "toilsome", "exhausting"; κάματος "weariness" as hesiod-012 |
| μάχλος · ἀφαυρός (WD 586) | "lustful" · "weak" | same | "wanton", "feeble"; the Iliad's μαχλοσύνη "lust" (24.30) and ἀφαυρός "weak" (7.235) |
| πετραίη σκιή (WD 589) | "a rock’s shade" | "the shade of a rock" | "rocky shade" |
| βίβλινος οἶνος (WD 589) | "Bibline wine" | "Bibline wine" (+ note: not known) | "Biblian", "Byblian", "papyrus wine" (each decides the origin) |
| μάζα ἀμολγαίη (WD 590) | "a barley-cake of the milking" | "a barley-cake made with milk" (+ note: sense not certain) | "milk-cake", "the best barley-bread" |
| αἶγες σβεννύμεναι (WD 590) | "goats going dry" | "goats that are going dry" | "quenched goats", "goats that have stopped milking" |
| βοῦς ὑλοφάγος (WD 591) | "a forest-feeding cow" | "a cow that feeds in the forest" | "wood-grazing", "browsing" |
| αἴθοπα οἶνον (WD 592) | "the fire-faced wine" | "the wine that has the look of fire" | not new: the table's αἶθοψ οἶνος |
| ἀκραὴς Ζέφυρος (WD 594) | "the fresh west wind" | "the fresh west wind" | "brisk", "keen"; ἀκραής "fresh" as the Odyssey's Βορέῃ … ἀκραέϊ (14.253), lower case as the winds above |
| κρήνη ἀπόρρυτος · ἀθόλωτος (WD 595) | "running off" · "unmuddied" | "runs off" · "never muddied" | "flowing", "clear", "pure", "untroubled" |
| σθένος Ὠαρίωνος (WD 598) | "the strength of Orion" | "the strength of Orion" | "the might of Orion", "the power of Orion" (σθένος is "power" in hesiod-011 and -015): kept as the Iliad’s shipped 18.486, the same formula, which the Iliad table’s σθένος Ἰδομενῆος "the strength of Idomeneus" (13.248) also has (reviewer, pass 1: kept) |
| δινέω (grain, WD 598) | "to whirl" | "to thresh" | "winnow" (that is λικμάω), "tread out"; the note says how threshing was done |
| χῶρος εὐαής · ἐυτρόχαλος ἀλωή (WD 599) | "a well-aired place" · "a well-rounded threshing-floor" | same | "breezy", "windy", "smooth", "level"; ἀλωή "threshing-floor" (the Iliad's "vineyard" row, 18.561, is the other sense) |
| θὴς ἄοικος (WD 602) | "a hired man without a house" | "a hired man who has no house of his own" (+ note: or "turn your hired man out of the house") | "labourer", "serf", "a homeless man"; reviewer, pass 1: kept; `l` "a hired man without a house to make" keeps both readings open, `i` takes the one the note gives first |
| ἔριθος (WD 602–603) · ὑπόπορτις (WD 603) | "hired woman" · "with a calf beneath her" | "hired woman" · "with a calf at her side" | "maid", "servant-girl" (δμῳή), "with a child at the breast" (solves the figure in the text); ἔριθοι "hired labourers" as the Iliad table (18.550) |
| κύων καρχαρόδους (WD 604) | "a dog, sharp-toothed" | "a sharp-toothed dog" | not new: the Iliad's κύνε καρχαρόδοντε (10.360) |
| χόρτος · συρφετός (WD 606) | "fodder" · "litter" | same | "hay", "straw", "chaff", "bedding" |
| ἀναψῦξαι φίλα γούνατα (WD 608) | "refresh … their dear knees" | "refresh … knees" | "rest", "ease"; ἀναψύχω as the Iliad (10.575), φίλα γούνατα "dear knees" as the Iliad (9.610) |

### hesiod-017 (WD 609–716)

| Greek | `l` | `i` | avoided on purpose |
|---|---|---|---|
| Ὠαρίων (alone, WD 609) · Σείριος (WD 609) · Ἀρκτοῦρος (WD 610) | "Orion" · "Sirius" · "Arcturus" | same | "Oarion" (the note says Ὠαρίων is an older form of the name), "the Dog Star"; σθένος Ὠαρίωνος keeps "the strength of Orion" (Iliad 18.486, hesiod-016); Σείριος and Ἀρκτοῦρος are not new (hesiod-015 WD 417, hesiod-016 WD 566: "the star …" where ἀστήρ stands, the bare name here) |
| Πληιάδες θ’ Ὑάδες τε τό τε σθένος Ὠαρίωνος (WD 615) | "the Pleiades and the Hyades and the strength of Orion" | same | not new: the Iliad's line (18.486), there in the accusative |
| σθένος ὄβριμον Ὠαρίωνος (WD 619) | "the mighty strength of Orion" | same | "the stout might"; ὄβριμος keeps the Odyssey's "mighty" (9.233) |
| βότρυες (WD 611) | "grape-clusters" | "grape-clusters" | "bunches", "grapes" alone; the Iliad's βότρυες "clusters" (18.562) on the vine |
| δῶρα Διωνύσου πολυγηθέος (WD 614) | "the gifts of Dionysus, much-gladdening" | "the gifts of Dionysus, who brings much gladness" | "wine" in the text (the note says it); πολυγηθής as Th. 941 |
| πλειών (WD 617) | "the year" | "the year" (+ note: rare, sense not certain; perhaps the year's seed) | "the seed", "the season's crop" (each decides the crux) |
| ναυτιλίη (WD 618, 642, 649) · ναυτιλίη δυσπέμφελος (WD 618) | "seafaring" · "seafaring that is rough" | "seafaring" · "rough seafaring" | "navigation", "sailing" (kept for πλόος), "stormy"; δυσπέμφελος keeps "rough" (Th. 440, + note) |
| πλόος (WD 630, 665, 678, 682) · ὡραῖος πλόος (WD 630, 665) · εἰαρινὸς πλόος (WD 678, 682) | "sailing" · "the seasonable sailing" · "the spring sailing" | "sailing" · "the sailing in its season" · "the spring sailing" / "another sailing, in spring" | "voyage" (one trip), "the sailing season" (a set English phrase), "navigation"; ὡραῖος keeps the house "seasonable" in `l` |
| ἀῆται / ἀήτας (ἀήτης, WD 621, 645, 675) | "blasts" | "blasts" | "breezes" (kept for αὖραι, 670), "gusts"; not new: the published Iliad 14.254 ("the blasts of grievous winds") and 15.626 ("the dread blast of the wind"), although hesiod-003 turned "blasts" down for πνοιαί in favour of ἄελλα: the shipped Iliad English for this word is followed |
| θυίω (θυίουσιν, WD 621) | "storm" | "storm" | "rage" (kept for ζαμενέω, Th. 928), "rush", "seethe" |
| χείμαρος (WD 626) | "plug" | "plug" (+ note: rare; taken as the drain-plug of the hull) | "bilge-plug" in the text, "drain", "winter torrent" (that is χείμαρρος, Iliad 4.452) |
| νηὸς πτερά (WD 628) | "the wings of the ship" | same (+ note: the sails) | "sails" in the text (solves the figure), "oars" (the Odyssey's figure, 11.125, given in the note) |
| ὅπλα (a ship's, WD 627) | "gear" | "gear" | not new: the Odyssey's ὅπλα of a ship's tackle (12.410) |
| φόρτος (WD 631, 644, 672) · φορτία (WD 643, 693) · φορτίζομαι (WD 690) | "cargo" · "freight" · "load as freight" | "cargo" · "freight" · "ship as freight" | "load", "goods", "wares"; φόρτος "cargo" as the Odyssey (8.163, 14.296); φορτία kept apart as "freight" |
| κέρδος (WD 632, 644) | "gain" | "gain" | "profit"; the house κέρδεα "gains" (WD 352) |
| Κύμη Αἰολίς (WD 636) | "Aeolian Cyme" | "Aeolian Cyme" | "Cyme in Aeolis", "Kyme", "Cumae" (the Italian colony) |
| ἐν νηὶ μελαίνῃ (WD 636) | "in a black ship" | "in a black ship" | not new: the Odyssey’s (8.443–445, odyssey-037) |
| ἄφενος · πλοῦτος · ὄλβος (WD 637) | "wealth" · "riches" · "prosperity" | same | not new: the Iliad (1.171, 2.670) and hesiod-013 (WD 281) |
| ἐμπορίη (WD 646) | "trading" | "trading" | "commerce", "merchant-venture", "business" |
| μέτρα (θαλάσσης, WD 648; φυλάσσεσθαι, WD 694) | "measures" | "measures" / "measure" | "rules", "limits", "the ways of the sea"; μέτρα "measures" as the Iliad (12.422) |
| καιρός (WD 694) | "the right proportion" | "the right proportion" (+ note: the later sense "the right moment") | "due measure" (a set English proverb with this saying), "moderation", "the right time" |
| εὐρέα πόντον (WD 650) | "the broad open-sea" | "the broad sea" | "the wide sea" (the Iliad's `l`/`i` at 6.291, 9.72): hesiod-016's εὐρέι πόντῳ (507), after the Odyssey, is followed so that Hesiod keeps one English for the phrase |
| Ἑλλάδος ἐξ ἱερῆς · Τροίην ἐς καλλιγύναικα (WD 653) | "out of sacred Hellas" · "for Troy of the fair women" | same | "Greece"; καλλιγύναιξ as the Iliad's Ἑλλάδα καλλιγύναικα "Hellas of the fair women" (2.683) |
| δαΐφρων Ἀμφιδάμας (WD 654) · παῖδες μεγαλήτορος (WD 656) | "wise-minded Amphidamas" · "the sons of the great-spirited man" | "wise-hearted Amphidamas" · same | not new: the Iliad's δαΐφρων (4.252, + note) and μεγαλήτωρ "great-spirited" (9.109) |
| ἄεθλα (WD 654 contests, 656 prizes) | "the contests" · "contest-prizes" | "the contests" · "prizes" | "games" (the tables turn it down); not new: the Iliad's 11.700 row for the contests and its 23.259 row ("contest-prizes" / "prizes") for the prizes (reviewer, pass 1: the draft had "prizes" in `l` at 656) |
| ὕμνος (WD 657, 662) | "strain" | "strain of song" | "hymn" (the poem at the games need not be a god's praise; ὑμνέω keeps "hymn"), "song" alone (kept for ἀοιδή); not new: the Odyssey's ὕμνος (8.429) |
| τρίποδ’ ὠτώεντα (WD 657) | "an eared tripod" | same | not new: the Iliad (23.264) |
| ἀνατίθημι (ἀνέθηκα, WD 658) | "dedicated" | "dedicated" | "offered up", "set up" (the note gives the build) |
| νῆες πολύγομφοι (WD 660) | "many-pegged ships" | same | "well-built", "many-bolted", "many-nailed"; γόμφοι "pegs" as WD 431 |
| Ζηνὸς νόον αἰγιόχοιο (WD 661) | "the mind of aegis-bearing Zeus" | same | not new: the Iliad's Διὸς νόον αἰγιόχοιο (14.160, 14.252) and the Odyssey's (5.103) |
| ἀθέσφατος ὕμνος (WD 662) | "an immense strain" | "an immense strain of song" (+ note: sense of ἀθέσφατος here not certain) | "wondrous", "divine", "unutterable" (each decides the crux); ἀθέσφατος keeps the Odyssey's "immense" (7.273) |
| ἠελίοιο τροπαί (summer, WD 663) | "the turnings of the sun" | "the turning of the sun" | not new: hesiod-015 (WD 479) and hesiod-016 (WD 564), the winter solstice there |
| θέρεος καματώδεος (WD 664) | "wearying summer" | same | not new: WD 584 |
| Ποσειδάων ἐνοσίχθων (WD 667) | "Poseidon earth-shaker" | same | not new: the Iliad's shipped English (7.445 and passim) |
| Ζεὺς ἀθανάτων βασιλεύς (WD 668) | "Zeus, king of the immortals" | same | "king of the gods" (kept for θεῶν βασιλεύς, Th. 886), "lord of the immortals" |
| εὐκρινέες αὖραι (WD 670) | "well-defined breezes" | "the breezes are settled" (+ note: sense not certain) | "clear", "steady", "favourable" (each decides) |
| πόντος ἀπήμων (WD 670) | "harmless" | "harmless" | "calm", "safe"; ἀπήμων of a thing "harmless" as the Odyssey's fair wind (5.268) and the Iliad's word (12.80) |
| ἐπιβᾶσα κορώνη (WD 679) · κράδη ἀκροτάτη (WD 681) | "a crow, stepping" · "the topmost branch" | same | "raven", "sea-crow" (κορῶναι εἰνάλιαι in the Odyssey), "fig-branch" in the text (the note says the word is used of the fig) |
| ἄμβατος (θάλασσα, WD 681) | "passable" | "can be sailed upon" | "navigable" (Latin), "open" |
| ἁρπακτός (WD 684) | "snatched" | "a snatched thing" | not new: hesiod-014's ἁρπακτά "to be snatched" (WD 320) |
| ἀιδρείῃσι νόοιο (WD 685) | "in the ignorance of their mind" | "in the ignorance of their minds" | not new: the Odyssey (11.272) |
| χρήματα … ψυχή (WD 686) | "goods … the soul" | "goods … their very soul" | "life" for ψυχή (the note says so), "property … breath"; ψυχή "soul" as the tables; δειλοῖσι βροτοῖσιν "miserable mortals" as the Iliad (22.31) |
| ὑπέρβιον ἄχθος (WD 692) | "an exceeding burden" | same | "excessive load", "overweight"; ὑπέρβιος "exceeding" and ἄχθος "burden" as the tables |
| μαυρόω (μαυρωθείη, WD 693) | "be lost" | "is lost" | "be darkened" (the build of the word, given in the note), "be spoiled" |
| ὡραῖος (of a man ripe for marriage, WD 695) · γάμος ὥριος (WD 697) | "seasonable" · "marriage … in season" | "when you are in your season" · "marriage in its season" | "of marriageable age", "in your prime"; the house ὡραῖος / ὥριος |
| ἡβάω (ἡβώοι, WD 698) | "be in youth" | "have … years of youth" | "be grown", "be nubile"; ἥβη "youth" as the tables |
| ἤθεα κεδνά (WD 699) | "trusty ways" | "trusty ways" | "good habits", "careful ways"; ἤθεα "ways" (WD 137), κεδνός "trusty" |
| γείτοσι χάρματα (WD 701) | "joys for your neighbours" | "a joy for your neighbours" | "a laughing-stock" (the sense, in the note); χάρμα "joy" as the Iliad (6.82) |
| δειπνολόχης (WD 704) | "dinner-lurker" | "who lies in wait for dinner" | "supper-snatcher", "glutton", "sponger" |
| ὠμῷ γήραϊ (WD 705) | "to raw old age" | "to a raw old age" | not new: the Odyssey's ὠμὸν γῆρας (15.357, + note) |
| ὄπις ἀθανάτων μακάρων (WD 706) | "the retribution of the immortal blessed ones" | "the retribution of the blessed immortals" | "vengeance", "wrath", "regard"; ὄπις as Th. 222 and the Iliad's θεῶν ὄπιν (16.388) |
| ἀποθύμιος (WD 710) | "displeasing" | "that displeases" | "offensive", "hurtful", "unpleasant" |
| τίνυμαι (τίνυσθαι, WD 711) | "exact" | "make him pay" | "punish", "avenge", "repay" |
| δίκην παρασχεῖν (WD 712) | "justice … to offer" | "offer amends" | "make restitution", "give satisfaction"; δίκη keeps "justice" in `l`, the note gives the sense |
| δειλὸς ἀνήρ (fickle, WD 713) | "a miserable man" | "a miserable man" | "a worthless man" (in the note), "a coward"; not new: the Iliad's 13.278 row |
| κατελέγχω (WD 714) | "put to shame" | "put to shame" | "belie", "betray", "disgrace" |
| πολύξεινος · ἄξεινος (WD 715) | "many-guested" · "guestless" | "a host to many guests" · "a host to none" | "hospitable", "inhospitable", "friend of all"; ξεῖνος "guest" (WD 183) |
| νεικεστήρ (WD 716) | "a rebuker" | "a man who rebukes" | "reviler", "quarreller", "scold"; νεικέω "rebuke" (Iliad 1.521) |

### hesiod-018 (WD 717–828)

| Greek | `l` | `i` | avoided on purpose |
|---|---|---|---|
| χάρις (pleasure of speech or company, WD 720, 723) | "grace" | "grace" | "gratitude" / "thanks" (the house χάρις of WD 190, a debt owed), "favour" (Iliad 5.211), "charm", "delight"; Χάριτες "the Graces" |
| γλώσσης … θησαυρός … φειδωλῆς (WD 719–720) | "of a tongue … a treasure … a sparing one" | "a sparing tongue is the best treasure" | "thrifty", "frugal", "store" |
| ἀράς (ἀρή, prayer, WD 726) | "the prayers" | "your prayers" | "curses" (the word's other sense, given in the note), "ruin" (the Iliad's ἀρή row, a different use) |
| ἀποπτύω (WD 726) | "spit out" | "spit out" | "reject", "scorn", "spurn" |
| ὀμιχέω (WD 727) · οὐρέω (WD 729, 758) | "make water" · "pass water" | same | "urinate" (clinical), "piss"; two verbs, two English phrases |
| θεῖος ἀνήρ (WD 731) | "the divine man" | "the godly man" | "pious", "god-fearing"; `l` keeps the tables' θεῖος "divine", `i` gives the sense here (a man the gods favour because he keeps their rules), as the note says |
| πεπνυμένα εἰδώς (WD 731) | "prudent counsels knowing" | "a man versed in prudent counsels" | not new: the Odyssey's Medon (4.696) |
| ἐυερκέος αὐλῆς (WD 732) | "of the well-fenced court" | "of the well-fenced courtyard" | not new: the Iliad's εὐερκέος αὐλῆς (9.472) |
| αἰδοῖα (WD 733) | "private parts" | "private parts" | "genitals", "shame" |
| ἱστίη (hearth, WD 734) | "the hearth" | "the hearth" | "Hestia" (the goddess; the note gives it), "fireside" |
| δύσφημος τάφος (WD 735) | "an ill-omened burial" | "an ill-omened funeral" | "ill-sounding", "unhallowed"; τάφος the rite, not the tomb |
| σπερμαίνειν γενεήν (WD 736) | "sow a lineage" | "beget children" | "seed a family", "sow offspring"; γενεή keeps the Iliad's "lineage" in `l` |
| ποταμοὶ αἰέναοι · καλλίρροον ὕδωρ · καλὰ ῥέεθρα (WD 737–738) | "ever-flowing rivers" · "the fair-flowing water" · "the fair streams" | same | the tables' ἀέναος and καλλίρροος; ῥέεθρον "stream" as in καλλιρέεθρος "fair-streamed" |
| πολυήρατον ὕδωρ λευκόν (WD 739) | "the much-loved water, white" | "the beloved, clear water" | not new: πολυήρατος "much-loved" / "beloved" and ὕδατι λευκῷ "white water" / "clear water" (Iliad 23.282) |
| κακότης (moral, WD 740) | "baseness" | "baseness" | not new: the WD 287 row |
| πεντόζος (WD 742) | "the five-branched" | "the five-branched thing" (+ note: the hand, by an ancient reading; not certain) | "the hand" in the text, "five-fingered", "five-twigged" |
| αὖον ἀπὸ χλωροῦ (WD 743) | "the dry from the green" | same | "nails" in the text (the note gives the sense), "the dead from the living" |
| θεῶν ἐν δαιτὶ θαλείῃ (WD 742) | "at the gods' abundant feast" | same | not new: the Odyssey's 8.76 |
| οἰνοχόη · κρητήρ (WD 744) | "the wine-jug" · "the mixing-bowl" | same | "ladle", "ewer", "cup"; κρητήρ as the tables |
| ὀλοὴ μοῖρα (WD 745) | "a baneful portion" | "a baneful fate" | the tables' ὀλοός and μοῖρα (l "portion", i "fate") |
| ἀνεπίξεστος (WD 746) | "unplaned" | "unplaned" | "unfinished" (the sense, given in the note), "rough-hewn" |
| λακέρυζα κορώνη · κρώζω (WD 747) | "the chattering crow" · "caw" | same | "cawing crow" (doubles the verb), "noisy", "raven", "croak" |
| χυτρόποδες ἀνεπίρρεκτοι (WD 748) | "footed pots unhallowed" | "footed pots from which no offering has been made" | "tripods", "cauldrons", "unconsecrated" |
| ποινή (WD 749, 755) | "requital" | "requital" | not new: the Iliad's 3.290 |
| ἐπ’ ἀκινήτοισι (WD 750) | "on immovable things" | "on immovable things" (+ note: sense not known) | "on tombs", "on sacred things" (each picks a guess) |
| οὐ γὰρ ἄμεινον (WD 750) · οὐ … λώιον (WD 759) | "for it is not better" · "is not better" | "for it is not good" · "is not the better way" | "it is wrong", "unwise"; the litotes kept in `l` |
| ἀνήνωρ (WD 751) | "unmanned" | "unmanned" | not new: the Odyssey's 10.301 |
| γυναικεῖον λουτρόν (WD 753) | "a woman's bath" | same | "bath-water of women", "women's washing" |
| ἀίδηλα (WD 756) | "the unseen things" | "the unseen things" (+ note: sense not certain) | "destroying" / "destructive", the tables' ἀίδηλος (Iliad 2.455, 5.897; Odyssey 8.309), departed from because here the word is a neuter plural object of μωμεύειν and is usually taken in its other guessed sense, 'unseen', the hidden things of the rite; the note gives both; "mysteries" (decides the crux) |
| μωμεύω (WD 756) | "find fault with" | same | "mock", "blame" (kept for the noun μῶμος, Th. 214) |
| ἐξαλέομαι (ἐξαλέασθαι, WD 758, 802) | "keep clear of" | "keep clear of" | "escape" (hesiod-011's ἐξαλέασθαι at WD 105, where the mind of Zeus is escaped; here a thing is shunned beforehand), "avoid" (kept for ἀλέομαι / ἀλεύομαι, 734, 780, 798), "shun" (kept for ἀλεείνω, 828) |
| ἐναποψύχειν (WD 759) | "cool off in them" | "relieve yourself in them" (+ note: sense not certain) | "bathe", "ease oneself"; `l` keeps the literal verb, `i` the ancient explanation, the note gives both |
| φήμη (WD 760–764) · φημίζω | "talk" · "spread abroad" | same | "rumour" (a single false report), "report", "Fame", "reputation" |
| θεός νύ τίς ἐστι καὶ αὐτή (WD 764) | "a god, you see, of a kind, is she too" | "she too is a goddess of a kind" | "a goddess herself", "divine" |
| Ἤματα ἐκ Διόθεν (WD 765) | "the days from Zeus" | same | "the days that come from Zeus" (the draft; changed at review, a published version's phrase), "the days of Zeus", "Zeus-given days" |
| μήν ἱστάμενος · μὴν ἀεξόμενος · μὴν φθίνων · μέσση (WD 772, 780, 798, 782 etc.) | "the month as it begins" · "the month as it waxes" · "the month waning" · "the middle one" | "the beginning month" / "as the month begins" · "the waxing month" · "the waning month" · "the middle" | "rising", "standing" (the literal sense, given in the note at 780), "the first decade", "the last third"; ἱστάμενος and φθίνων follow the Odyssey's 14.162 "as the one month wanes and the other begins" |
| Day-names (WD 766–821): ἔνη · τετράς / τετάρτη · πέμπται · ἕκτη · ἑβδόμη / ἑβδομάτη · ὀγδοάτη · ἐνάτη / εἰνάς · δεκάτη · ἑνδεκάτη · δυωδεκάτη · τρισκαιδεκάτη · εἰκάς · τρισεινάς · τριηκάς | "the new-moon day" (+ note: sense disputed) · "the fourth" · "the fifths" · "the sixth" · "the seventh" · "the eighth" · "the ninth" · "the tenth" · "the eleventh" · "the twelfth" · "the thirteenth" · "the twentieth" (εἰκὰς μεγάλη "the great twentieth") · "the thrice-ninth" (+ note: the twenty-seventh, by the ancient explanation; disputed) · "the thirtieth" | same; with μέσση "the middle sixth / fourth / seventh / ninth" (the note gives the day of the month: sixteenth, fourteenth, seventeenth, nineteenth); πρώτη / πρωτίστη "the first sixth" / "the very first ninth" | "the 4th", "the fourteenth" etc. in the text (the English keeps Hesiod's own way of counting by tens, the notes do the sum), "the new moon" (decides ἔνη), "the twenty-seventh" in the text for τρισεινάς, "the 'old-and-new' day" in the text |
| ἱερὸν ἦμαρ (WD 770, 819) | "a sacred day" | "a sacred day" | not new: the tables' "the sacred day" (Iliad 8.66) |
| Ἀπόλλωνα χρυσάορα (WD 771) | "Apollo of the golden sword" | same | not new: the Iliad's χρυσάορον (15.256) |
| βροτήσια ἔργα · πένομαι (WD 773) | "mortal works" · "busy oneself with" | "the works of mortals" · "busying oneself with" | "human tasks", "toil at"; πένομαι as the Odyssey's |
| εὔφρων καρπός (WD 775) | "the cheering fruit" | "the cheering fruit" | "gladdening" (kept for πολυγηθής "much-gladdening"), "joyous harvest", "kindly fruit" |
| ἀερσιπότης ἀράχνη (WD 777) | "the high-flying spider" | same | "air-borne", "soaring", "gossamer spider" |
| ἴδρις (the ant, WD 778) | "the skilled one" | "the skilled one" (+ note: the ant, by the ancient reading) | "the wise one", "the ant" in the text; the Odyssey's ἴδρις "skilled" |
| ἀνδρογόνος (WD 783, 788, 794) | "man-begetting" | "good for begetting males" (+ note: or for a boy's birth; not certain) | "for the birth of sons", "male-producing" |
| ἀσύμφορος · σύμφορος (WD 782–783) | "unprofitable" · "profitable" | same | "unsuitable", "harmful", "useful" |
| τάμνω of gelding (WD 786, 791) | "cut" | "geld" | "castrate", "cut" in `i` (unclear in English) |
| ἤπιον ἦμαρ (WD 787) | "a kind day" | "a kind day" | "a gentle day", "favourable" |
| κέρτομα βάζειν (WD 788) | "taunts to speak" | "speaking taunts" | "mocking words", "jests"; the tables' κερτομέω "taunt" |
| κρύφιοι ὀαρισμοί (WD 789) | "secret intimate talk" | same | "whisperings", "love-talk", "dalliance"; the Iliad's ὀαριστύς "intimate talk" (14.216); ψεύδεά θ’ αἱμυλίους τε λόγους as WD 78 |
| βοῦς ἐρίμυκος (WD 790) | "a loud-bellowing bull" | same | "ox" (a beast still to be gelded), "lowing" |
| ἵστωρ φώς (WD 792) | "a knowing man" | "a man who knows" | "a wise man" ("wise" kept for σοφός), "a learned man", "an arbiter" (the Iliad's 18.501, of a judge) |
| νόον πεπυκασμένος (WD 793) | "in mind close-covered" | "close and shrewd in mind" | "prudent", "of a sound mind"; πυκάζω "cover thickly" (hesiod-005, Th. 484) |
| πρηΰνω … ἐπὶ χεῖρα τιθείς (WD 797) | "tame, laying your hand on them" | same | "gentle", "break in", "domesticate" |
| ἄλγε’ ἃ θυμοβορῆ (WD 799, doubtful print) | "pains which devour the heart" | "pains that devour the heart" | the tables' θυμοβόρος "heart-devouring" (Iliad 7.210) turned into a relative clause; "grief that gnaws the heart", "heart-eating" |
| τετελεσμένον ἦμαρ (WD 799) | "a fulfilled day" | "a day of great fulfilment" (+ note: sense not certain) | "a fateful day", "a perfect day", "a holy day"; τελέω "fulfil" |
| ἄγεσθαι οἶκον ἄκοιτιν (WD 800) | "lead home a wife" | "take a wife home" | "marry", "wed"; the tables' ἄγεσθαι and ἄκοιτις |
| οἰωνοὺς κρίνας · ὄρνιθας κρίνων (WD 801, 828) · ἀληθείην κρίνοντες (WD 768) | "having judged the birds" · "the birds judging" · "judging the truth" | "when you have judged the birds" · "judging the birds" · "judging the truth" | "reading the omens", "consulting", "discerning"; κρίνω kept as "judge" in all three places |
| Ἐρινύες ἀμφιπολεύουσι (WD 803) | "the Erinyes attended" | same | "the Furies", "served", "nursed", "waited on" |
| ἐπίορκοι (WD 804) | "the false-swearers" | "those who swear false oaths" | "perjurers", "oath-breakers"; the tables' ἐπίορκον ὀμόσσαι "swear a false oath" |
| θαλαμήια δοῦρα · νήια ξύλα (WD 807–808) | "timbers for chambers" · "ship's wood" | "timbers for chambers" · "wood for ships" | "beams for the bedroom", "house-timber", "ship-timber" |
| ὑλοτόμος (WD 807) | "the woodcutter" | "the woodcutter" | not new: the Iliad's ὑλοτόμοι (23.123) |
| νῆας πήγνυσθαι ἀραιάς (WD 809) | "ships to fasten together, slender" | "fasten together slender ships" | "build", "lay the keels of", "light ships"; ἀραιός "slender" as the tables |
| παναπήμων · πάγκακος (WD 811, 813) | "all-harmless" · "all-bad" | "wholly harmless" · "wholly bad" | "utterly", "perfectly safe", "evil" |
| ἄρξασθαι πίθου (WD 815) · οἶγε πίθον (WD 819) | "to begin on a jar" · "open a jar" | "beginning on a jar" · "open a jar" | "broach the cask"; πίθος "jar" as WD 94 |
| νῆα πολυκλήιδα θοήν (WD 817) | "a many-thwarted swift ship" | "a swift ship of many thwarts" | not new: the tables' πολυκλήις and νηῦς θοή |
| ἀληθέα κικλῄσκουσιν (WD 818) | "call things truly" | "call the days truly" (+ note: sense not certain) | "call them aright", "know the truth" |
| μετάδουποι · ἀκήριοι (WD 823) | "fall between" · "doomless" | "fall in between" · "without doom" (+ note: both senses uncertain) | "changeable", "harmless", "insignificant", "neutral" (each decides a crux); "spiritless", the Iliad table's ἀκήριος (5.812, 7.100, from κῆρ "heart"), departed from because of days the word is taken from κήρ "death-fate", as the Odyssey's ἀκήριος "uninjured" (12.98) is; the note gives both |
| μητρυιή · μήτηρ (WD 825) | "a stepmother" · "a mother" | same | not new: the Iliad's μητρυιή "stepmother" (5.389) |
| εὐδαίμων τε καὶ ὄλβιος (WD 826) | "happy and prosperous" | same | "blessed" (kept for μάκαρ), "fortunate", "lucky"; εὐδαίμων "happy" (the note gives 'with a good divinity'), ὄλβιος "prosperous" as the tables |
| ὑπερβασίας ἀλεείνων (WD 828) | "oversteppings shunning" | "shunning transgressions" | not new: the Odyssey's ὑπερβασίη (l "overstepping", i "transgression") and the Iliad's ἀλεείνω "shun" |
