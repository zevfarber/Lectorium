# Hesiod, *Theogony* and *Works and Days* — conventions (set up 2026-11-20)

An "easy win" reserve on the text pipeline, at the owner's request: Greek hexameter on the Iliad's machinery.
Everything in `../iliad/conventions.md` (and through it `../odyssey/conventions.md`) applies — the two English
layers, notes, romanization, scansion, the glossary-entry format, the house-renderings tables, sharing English
with Homer, advisories — except what is said here.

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
