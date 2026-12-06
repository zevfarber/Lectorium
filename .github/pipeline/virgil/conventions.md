# Virgil, *Eclogues* and *Georgics* — conventions (set up 2026-11-20)

Everything in `../aeneid/conventions.md` applies (the Latin decisions, edition, segmentation, the two English layers,
notes, glossary shape, scansion, audio, advisories) except what is said here. These are the owner's first "easy win"
reserve texts on the text pipeline: same edition and machinery as the Aeneid.

## Edition
Greenough, *The Bucolics, Aeneid, and Georgics of Virgil* (Boston: Ginn & Company, 1881) — the Aeneid's edition.
Perseus TEI `phi0690.phi001` (Eclogues) and `phi0690.phi002` (Georgics), kept in `source/`; the archive is
`source/virgil-greenough.json` (made by `archive_virgil.py`). No second witness was archived.
These TEI files carry **no paragraph marks and no speech marks** (the Aeneid's do):
- **Eclogues**: Greenough prints the speaker's name over each turn (TEI `<speaker>`); the archive records it as
  `speaker` on the turn's first line, and each turn begins a paragraph. A unit never runs across a change of
  speaker. The first unit of each turn begins its `i` with the speaker's name and a colon (`Meliboeus: …`); the
  build refuses otherwise. A turn may end without punctuation in Greenough (Ecl. 1.10); the unit ends there anyway.
  Ecl. 5.43–44, Daphnis's epitaph, is printed in capitals with V for U, as Greenough prints it.
- **Georgics**: paragraphs are Perseus's sense sections (`card` milestones). Five lines Greenough brackets are kept
  in `[ ]`, as in the Aeneid.
- No “ ” in the text: these TEI files do not mark speeches. Speeches inside a Georgics passage are shown in `i`
  with English quotation marks; `t` stays as printed.

## Sectioning and library
Each Eclogue is one part (63–111 lines); the Georgics are cut at the sense sections, ~100 lines (84–120).
`parts.json` gives each part its `work` (Eclogues | Georgics), `cite` (`Ecl. I`, `G. I.1–117`) and `group`
(`Eclogue I`; `Book I`). Library: language Latin, works **Eclogues (Virgil)** and **Georgics (Virgil)**.
`part` = English name + citation, `titleEn` = `<English name> — <cite>`; `title` a short Latin title of our own.

## Glossary
`virgil-glossary.json` (repository root), seeded on 2026-11-20 with the Aeneid glossary's entries for the
4,379 forms the two works share with it; the other 3,910 forms are new. Same shape and rules as the Aeneid's.

## Scansion
`scan-fixes.json` here is keyed `<book>.<line>` with book `E1`…`E10`, `G1`…`G4`. The Aeneid's file shows the
pattern and the scanner's Virgilian blind spots. The inscription lines (Ecl. 5.43–44, capitals, V for U) will need
hand scansion.

## House renderings (use as written)

| line | Latin | `l` | `i` |
|---|---|---|---|
| Ecl. 1.1–2 | *Tityre, tu patulae recubans sub tegmine fagi / silvestrem tenui Musam meditaris avena* | "Tityrus, you, of a spreading lying-back under the cover of beech, / a woodland Muse on a slender reed are practising" | "Meliboeus: Tityrus, you lie back in the shade of a broad beech and work out a country song on a thin reed pipe" |
| Ecl. 4.5 | *magnus ab integro saeclorum nascitur ordo* | "a great from-the-fresh-start of ages is born order" | "the great procession of the ages is beginning over again" |
| Ecl. 10.69 | *omnia vincit Amor: et nos cedamus Amori* | "all things conquers Love: let us too yield to Love" | "Love overcomes everything; so let us give way to Love as well." |
| Ecl. 1.6 | *O Meliboee, deus nobis haec otia fecit* | "O Meliboeus, a god for us this leisure has made:" | "Meliboeus, this ease of ours is a god's doing:" |
| Ecl. 1.47 (= 1.52) | *Fortunate senex* | "Fortunate old man" | "Old man, how fortunate you are!" (the same at 1.52, so the repetition shows in the English) |
| Ecl. 1.83–84 | *et iam summa procul villarum culmina fumant, / maioresque cadunt altis de montibus umbrae* | "and already the topmost far off of the farmhouses roofs smoke, / and longer fall from the high mountains shadows." | "and already, in the distance, the ridges of the farmhouse roofs are smoking, and the shadows falling from the tall mountains grow longer." |
| Ecl. 2.1–2 | *Formosum pastor Corydon ardebat Alexim, / delicias domini, nec quid speraret habebat* | "A beautiful one the shepherd Corydon was burning for, Alexis, / the darling of his master, nor what he might hope did he have;" | "The shepherd Corydon was on fire for the beautiful Alexis, his master's favourite, and there was nothing he could hope for;" |
| Ecl. 2.17 | *o formose puer, nimium ne crede colori!* | "O beautiful boy, too much do not trust colour!" | "Beautiful boy, do not set too much store by your colouring!" |
| Ecl. 2.18 | *alba ligustra cadunt, vaccinia nigra leguntur* | "white privets fall, hyacinths dark are gathered." | "Privet blossom is white, and it drops to the ground; hyacinths are dark, and it is they that are picked." |
| Ecl. 2.65 | *trahit sua quemque voluptas* | "draws his own each one pleasure." | "Every creature is pulled along by its own particular pleasure." |
| Ecl. 2.68 | *me tamen urit amor; quis enim modus adsit amori?* | "me nevertheless burns love; for what limit could be there for love?" | "but I am burning with love still; and how could love ever know a limit?" |
| Ecl. 2.69 | *Ah, Corydon, Corydon, quae te dementia cepit!* | "Ah, Corydon, Corydon, what madness has seized you!" | "Ah, Corydon, Corydon, what madness has laid hold of you!" |
| Ecl. 2.73 | *Invenies alium, si te hic fastidit, Alexim.* | "You will find another, if you this one scorns, Alexis." | "You will find yourself another Alexis, if this one holds you in contempt." (in this part it closes Corydon's song, so the `i` ends with ”) |
| Ecl. 3.1 | *Dic mihi, Damoeta, cuium pecus, an Meliboei?* | "Tell me, Damoetas, whose the flock? Or Meliboeus's?" | "Menalcas: Tell me, Damoetas — whose is this flock? Does it belong to Meliboeus?" |
| Ecl. 3.60 | *Ab Iove principium, Musae; Iovis omnia plena* | "From Jupiter the beginning, Muses; of Jupiter all things are full:" | "Muses, I begin from Jupiter; there is nothing that Jupiter does not fill." (in this part preceded by "Damoetas: ") |
| Ecl. 3.64–65 | *Malo me Galatea petit, lasciva puella, / et fugit ad salices, et se cupit ante videri* | "With an apple me Galatea aims at, a playful girl, / and runs to the willows, and herself wants first to be seen." | "Galatea throws an apple at me, the little flirt, and runs off into the willows — making sure I catch sight of her before she hides." (in this part preceded by "Damoetas: ") |
| Ecl. 3.93 | *latet anguis in herba* | "lies hidden a snake in the grass." | "there is a cold snake hiding in the grass." (with *frigidus* from the head of the line) |
| Ecl. 3.108 | *Non nostrum inter vos tantas componere lites.* | "Not ours between you such great to settle disputes." | "To decide so great a dispute between the two of you is no task of mine." (in this part preceded by "Palaemon: ") |
| Ecl. 3.111 | *Claudite iam rivos, pueri, sat prata biberunt.* | "Shut now the channels, boys, enough the meadows have drunk." | "Shut off the water-channels now, boys; the meadows have had all the drink they need." |
| Ecl. 4.1 | *Sicelides Musae, paulo maiora canamus!* | "Sicilian Muses, a little greater things let us sing!" | "Muses of Sicily, let our song now reach a little higher!" |
| Ecl. 4.4 | *Ultima Cumaei venit iam carminis aetas* | "Last of the Cumaean has come now song the age;" | "The final age that the song of Cumae told of has now arrived;" (in this part followed by the 4.5 house rendering) |
| Ecl. 4.6–7 | *iam redit et Virgo, redeunt Saturnia regna; / iam nova progenies caelo demittitur alto* | "now returns also the Maiden, return the Saturnian reigns; / now a new offspring from heaven is sent down high." | "Now the Maiden too is coming home, and Saturn's reign is coming home; now a new lineage is being let down from heaven's heights." |
| Ecl. 4.46–47 | *Talia saecla, suis dixerunt, currite, fusis / concordes stabili fatorum numine Parcae* | "Such ages, to their own said, run, spindles, / in concord with the steadfast of the fates will, the Parcae." | "“Run on through ages like these,” said the Fates to their spindles, of one mind with the unshakeable will of destiny." |
| Ecl. 4.60 | *Incipe, parve puer, risu cognoscere matrem* | "Begin, little boy, with a smile to know the mother," | "Small child, now is the time to start knowing your mother by a smile:" (followed by 4.61) |
| Ecl. 4.62 | *Incipe, parve puer, cui non risere parentes* | "Begin, little boy, on whom not have smiled parents," | "Small child, now is the time to start: one who has had no smile from his parents" (followed by 4.63, "is not thought worthy by any god to share his table, or by any goddess to share her bed."; Greenough's reading *cui … parentes*; reworded in review, the drafter's 4.62–63 English echoed a familiar version) |
| Ecl. 5.43–44 | *DAPHNIS EGO IN SILVIS HINC VSQUE AD SIDERA NOTVS / FORMONSI PECORIS CVSTOS FORMONSIOR IPSE.* | "DAPHNIS I, IN THE WOODS, FROM HERE EVEN TO THE STARS KNOWN, / OF A BEAUTIFUL FLOCK THE KEEPER, MORE BEAUTIFUL MYSELF." | "I AM DAPHNIS OF THE WOODS, KNOWN FROM HERE TO THE VERY STARS: THE KEEPER OF A BEAUTIFUL FLOCK, MORE BEAUTIFUL MYSELF." (the familiar "fair … fairer" pair and "Daphnis was I in the woods" / "I was Daphnis"; *formonsus* is "beautiful" as in the house renderings of 2.1 and 2.17. Set in capitals in `l` and `i` as an inscription.) |
| Ecl. 5.49 | *Fortunate puer, tu nunc eris alter ab illo.* | "Fortunate boy, you now will be second from him." | "Boy, how fortunate you are! Now you will be the one who comes next after him." (follows the house *Fortunate senex* (1.47) on purpose; avoided "second only to him" / "now you shall be next to him".) |
| Ecl. 5.56–57 | *Candidus insuetum miratur limen Olympi, / sub pedibusque videt nubes et sidera Daphnis.* | "Shining white the unaccustomed wonders at threshold of Olympus, / and under his feet sees the clouds and the stars, Daphnis." | "Menalcas: Daphnis, gleaming white, stands wondering at the doorway of Olympus, where he has never set foot before, and looks down on the clouds and the stars lying under his feet." ("marvels at the unfamiliar threshold", "in radiant beauty", "beneath his feet beholds the clouds and stars".) |
| Ecl. 5.62–64 | *ipsi laetitia voces ad sidera iactant / intonsi montes; ipsae iam carmina rupes, / ipsa sonant arbusta: “Deus, deus ille, Menalca.”* | "themselves with joy voices to the stars fling / the unshorn mountains; themselves now songs the rocks, / themselves sound the orchards: “A god, a god he, Menalcas.”" | "The mountains themselves, whose woods have never felt the axe, toss their shouts of joy up to the stars; the rocks themselves, the orchards themselves are sounding with song now: “He is a god — a god, Menalcas!”" ("A god, a god is he, Menalcas!", "the very mountains with woods unshorn", "fling their voices starward".) |
| Ecl. 5.78 | *semper honos nomenque tuum laudesque manebunt* | "always your honour and name and praises will remain;" | "your honour and your name and your praise will abide;" (not new: taken from the published rendering of the identical line Aen. I.609 (aeneid-007), so the repetition shows.) |
| Ecl. 5.86–87 | *haec nos, “Formosum Corydon ardebat Alexim,” / haec eadem docuit, “Cuium pecus, an Meliboei?”* | "this us, “A beautiful one Corydon was burning for, Alexis,” / this same taught, “Whose the flock? Or Meliboeus's?”" | "this is the pipe that taught me “Corydon was on fire for the beautiful Alexis”; this same pipe taught me “Whose is this flock? Does it belong to Meliboeus?”" (not new: the house renderings of 2.1 and 3.1, less *pastor* and *Dic mihi, Damoeta*, which Virgil leaves out of the quotation.) |
| Ecl. 5.89 | *et erat tum dignus amari* | "and he was then worthy to be loved" | "and he was well worth loving then." ("and he was then worthy to be loved" kept out of `i` (familiar wording).) |
| Ecl. 6.3–4 | *Cynthius aurem / vellit, et admonuit* | "the Cynthian my ear / plucked, and warned:" | "the god of Cynthus gave my ear a tug and warned me:" ("Cynthius plucked my ear and warned me", "twitched my ear".) |
| Ecl. 6.4–5 | *“Pastorem, Tityre, pinguis / pascere oportet ovis, deductum dicere carmen.”* | "“A shepherd, Tityrus, fat / to pasture it befits sheep, a fine-drawn to speak song.”" | "“Tityrus, a shepherd's business is to graze his sheep till they are plump, and to sing a song drawn out fine.”" ("fine-spun lay/song", the "fat sheep … thin/slender song" antithesis, "a shepherd should feed fat sheep".) |
| Ecl. 6.8 | *agrestem tenui meditabor arundine Musam* | "the rustic on a thin will practise reed Muse." | "I will work out a country song on a thin reed." (not new: follows the house rendering of Ecl. 1.2, which this line rewrites, so the echo shows.) |
| Ecl. 6.9 | *Non iniussa cano* | "Not unordered things I sing:" | "Nothing I sing is sung without a bidding:" ("I sing not unbidden" / "I sing what I am bidden"; "unbidden" kept out.) |
| Ecl. 6.24 | *satis est potuisse videri* | "enough it is to have been able to be seen:" | "it is enough to have been seen to have the power." ("enough that you have shown your power", "it is enough to seem to have had the power".) |
| Ecl. 6.31–34 | *Namque canebat, uti magnum per inane coacta / semina terrarumque animaeque marisque fuissent, / et liquidi simul ignis; ut his exordia primis / omnia et ipse tener mundi concreverit orbis;* | "For he was singing how through the great void gathered / the seeds both of earths and of air and of sea had been, / and of liquid at the same time fire; how from these the beginnings first / all, and itself the young of the world grew firm globe;" | "For he sang how, through the vast emptiness, the seeds of earth and air and sea had been driven together, and of clear-burning fire as well; how from these first elements all the beginnings of things, and the young globe of the world itself, grew firm;" ("through the mighty void", "the seeds of earth and air and sea and streaming fire", "the tender globe of the world"; two units in the draft (31–33, 33–34). Reworded in review (33–34 `l`/`i`) to follow the construction the note gives, *exordia… omnia* a subject beside *orbis*.) |
| Ecl. 6.44 | *ut litus “Hyla, Hyla!” omne sonaret* | "so that the shore “Hylas, Hylas!” all sounded." | "until the whole length of the shore echoed “Hylas! Hylas!”" ("till all the shore rang 'Hylas, Hylas'", "so that all the shore cried". The name itself cannot be avoided.) |
| Ecl. 6.47 (= 6.52 opening) | *ah, virgo infelix, quae te dementia cepit!* | "ah, maiden unhappy, what madness has seized you!" | "Ah, ill-starred girl, what madness has laid hold of you!" (second half not new: the house rendering of Ecl. 2.69, so the repetition shows. "Ah, unhappy maid/maiden" kept out of `i`. 6.52 opens with the same "Ah, ill-starred girl".) |
| Ecl. 6.82–84 | *Omnia, quae Phoebo quondam meditante, beatus / audiit Eurotas, iussitque ediscere laurus, / ille canit: pulsae referunt ad sidera valles;* | "All things which, Phoebus once practising, blessed / heard Eurotas, and bade to learn by heart the laurels, / he sings: struck carry back to the stars the valleys;" | "Every song that Phoebus once practised, which the happy river Eurotas heard and told its laurels to learn by heart, Silenus sings; the valleys take the blow of the sound and send it back up to the stars;" ("the smitten/echoing valleys fling it to the stars", "bade his laurels learn them". `l` "its laurels" → "the laurels" in review (no possessive in the Latin).) |
| Ecl. 6.85–86 | *cogere donec ovis stabulis numerumque referri / iussit, et invito processit Vesper Olympo.* | "to drive until the sheep to the folds and the number to be reported / bade, and, unwilling, came forth Vesper, Olympus." | "until the Evening Star told them to drive the sheep into the folds and make the count, and came out across a sky that was sorry to see him." ("Vesper … stepped forth over an unwilling Olympus/sky", "to fold the sheep and tell their number".) |
| G. 1.145–146 | *labor omnia vicit / improbus* | "toil all things has conquered, / relentless" | "relentless work has won through everything" |
| G. 2.490 | *felix qui potuit rerum cognoscere causas* | "fortunate who has been able of things to come to know the causes" | "Happy the one who has managed to learn why things are as they are" |
| G. 3.284 | *sed fugit interea, fugit irreparabile tempus* | "but flees meanwhile, flees unrecoverable time" | "But meanwhile time is running away, running away past all recovering" |

Check each against memory of the well-known modern versions for verbatim echo when it is reached, as the Aeneid's
rule says; rephrase any distinctive echo and update this table.
