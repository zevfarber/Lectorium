# Draft for virgil-031 (Georgics IV.453-566), the last part of the Georgics: each unit names where it ENDS (line, closing text);
# t is cut from the source by make_units.py.
# Proteus's tale of Orpheus and Eurydice (453-527); Proteus leaves, Cyrene's instructions (528-547); the sacrifice and the bees born
# from the carcasses (548-558); Virgil's closing seal (559-566).
# Paragraphs: Perseus's sense sections begin at 453, 494, 528, 548 and 559; each starts a unit at the head of its line, and no unit
# crosses one.
# Speeches (all printed with “ ” in the archive; t as printed):
#   Proteus 453-527: “ on the 453 unit, ” on the 527 unit (the archive closes it after 'ripae.').
#   Eurydice 494-498, inside Proteus's speech: printed “Quis et me,” inquit, “miseram ... palmas!”. l mirrors t's marks; i shows it
#     with single marks ‘ ’ (opens in the 494 unit, closes in the 497 unit), since Proteus's speech is still open.
#   The head's cry 526 “ah miseram Eurydicen!” and the banks' echo 527 “Eurydicen”: l as t; i with ‘ ’ inside Proteus's speech.
#   Cyrene 531-547: “ on the 531 unit, ” on the 547 unit.
#   Counts: t, l and i each have 6/6, 6/6 and 2/2 double marks (validator check 5); single marks balance in i.
# Cuts: 453-493 at 454 'commissa:', 456 'saevit.', 459 'herba.', 461 'montes;', 463 'Orithyia.', 466 'canebat.', 470 'corda.',
#   472 'carentum,', 474 'imber,', 477 'parentum,', 480 'coercet.', 484 'orbis.', 485 'omnes;', 489 'manes.', 491 'respexit.',
#   493 'Avernis.'. 494-527 at 495 'furor?', 496 'somnus.', 498 'palmas!”', 500 'diversa,', 503 'paludem.', 505 'moveret?',
#   506 'cumba.', 510 'quercus;', 513 'detraxit;', 515 'implet.', 516 'hymenaei.', 520 'querens;', 522 'agros.', 526 'vocabat:',
#   527 'ripae.”'. 528-547 at 529 'torsit.', 530 'timentem:', 531 'curas.', 534 'apibus.', 536 'remittent.', 537 'dicam.',
#   540 'iuvencas.', 543 'luco.', 546 'revises:', 547 'caesa.”'. 548-558 at 548 'facessit;', 551 'iuvencas.', 553 'revisit.',
#   556 'costis,', 558 'ramis.'. 559-566 at 562 'Olympo.', 566 'fagi.'.
#   453 (ends ';') is kept with 454 'magna luis commissa:' (the charge and its first statement); the period 471-480 is split at the
#   commas after 'carentum' (472), 'imber' (474) and 'parentum' (477); 499-503 at 'diversa,' (500); 523-527 at 'vocabat:' (526), so
#   that the echo of the name stands alone; 554-558 at 'costis,' (556).
# 48 units; none longer than five lines (the longest are four: 467, 481, 486, 507, 517, 523, 559, 563).
# Print issues: none found. No misprint, no missing mark; Greenough's spellings kept (noviens, adfata, adfectat, adspiciunt, inrita,
#   Vergilium, tartara in lower case, philomela in lower case as a common noun). See drafter-notes.md.
# House renderings: G. 4.566 quotes Ecl. 1.1 ('Tityre, tu patulae recubans sub tegmine fagi') with 'te... cecini' for
#   'tu... recubans'; l and i reuse the house wording for the shared words ("Tityrus, you, of a spreading ... under the cover of
#   beech"; "in the shade of a broad beech"); the note says so. No other row of the conventions table falls in this part.
#   New: see new-renderings.md.
# Shared with the Aeneid: 475-477 = Aen. 6.306-308 and 480 = Aen. 6.439 (aeneid-043, aeneid-044): l and i here are worded apart
#   from our published English. 548 'Haud mora; continuo' ~ Aen. 3.548 (aeneid-022); 554 'dictu mirabile monstrum' ~ Aen. 2.680
#   (aeneid-015); 496 'natantia lumina' ~ Aen. 5.856 (aeneid-039); 500-502 ~ Aen. 2.790-791 and 5.740 (aeneid-016, aeneid-038).
# Advisory: none (see drafter-notes.md).

TITLE = "Orpheus et Eurydice. Apes renatae"
TITLE_EN = "Orpheus and Eurydice, and the Bees Reborn — G. IV.453–566"
PART = "Orpheus and Eurydice, and the Bees Reborn (G. IV.453–566)"
ABOUT = ("Proteus, forced at last to prophesy, tells Aristaeus why his bees have died. Orpheus is punishing him: Eurydice, "
         "Orpheus's wife, was running from Aristaeus along a river when a water-snake in the grass bit her, and she died. Orpheus "
         "mourned her with his lyre, then went down to the underworld, and his song so moved the dead and their rulers that "
         "Proserpina gave her back, on condition that she follow behind him. At the very edge of the light he looked back, and at "
         "494 Eurydice speaks her farewell as she is drawn away a second time. Orpheus grieved alone in the frozen north, turned "
         "from every thought of love, and was torn apart by the women of Thrace at the rites of Bacchus; even then his head, carried "
         "down the river Hebrus, called her name. At 528 Proteus plunges back into the sea, and Cyrene tells her son what to do: "
         "sacrifice four bulls and four heifers to the Nymphs, leave the bodies in the grove, and on the ninth day make offerings to "
         "Orpheus and Eurydice. At 548 Aristaeus obeys, and bees are seen swarming out of the dissolving carcasses. At 559 Virgil "
         "closes the poem with his own name: he wrote it at Naples while Caesar was at war on the Euphrates, he who once sang of "
         "Tityrus under the beech. This is the last part of the Georgics. The text is divided into five of Perseus's sense "
         "sections, at lines 453, 494, 528, 548 and 559.")

U = [
((454, 'commissa:'),
"“Not you of no godhead harass the angers;\ngreat wrongs you are paying for:",
"“The anger that hounds you is not without a god behind it: you are paying for a great wrong:",
"A new section, and Proteus's prophecy, which runs to 527. 'Non te nullius… numinis irae' — 'not the anger of no god', a negative that asserts: some god's anger is behind it (litotes). 'exercent' — 'harass, keep at work', with the plural 'irae', 'angers', for one anger. 'magna… commissa' — 'great offences', the neuter plural of the perfect participle of 'committo' used as a noun, 'things committed'. 'luis' — 'you are paying for, atoning for', from 'luo'. In the metre 'nullīus' keeps the genitive's long i, and its last syllable is lengthened at the main pause of the line. No elision."),

((456, 'saevit.'),
"against you these pitiable Orpheus\nnot at all according to desert penalties, unless the fates resist,\nstirs up, and for his snatched-away wife heavily rages.",
"it is pitiable Orpheus who is stirring up this punishment against you — by no means what you deserve — unless the fates oppose him, and he rages bitterly for the wife who was torn from him.",
"'tibi' — 'against you', a dative with 'suscitat', 'rouses'. 'has… poenas' — 'these penalties', the death of the bees, enclosing 'miserabilis Orpheus haudquaquam ob meritum'. 'Orpheus' — two syllables, Or-pheus, with the Greek diphthong eu. 'haudquaquam ob meritum' — 'by no means in proportion to desert': taken with 'poenas', the penalty falls far short of your guilt; some join it with 'miserabilis', 'pitiable through no fault of his own'. 'ni fata resistant' — 'unless the fates resist', present subjunctive, perhaps meaning that he would do more if fate did not hold him back. 'rapta… pro coniuge' — 'for his wife snatched away', 'pro' 'on behalf of', 'raptā' ablative with 'coniuge', which has a consonantal i, con-iu-ge. 'graviter… saevit' — 'rages heavily'. Elisions: 'tibi has', 'haudquaquam ob'."),

((459, 'herba.'),
"She indeed, while from you she was fleeing along the river headlong,\na monstrous before her feet water-snake, the girl doomed to die,\nkeeping to the banks, in the tall did not see grass.",
"She, as she fled from you headlong along the stream, a girl with death before her, never noticed the huge water-snake that kept to the banks, lying right at her feet in the long grass.",
"Proteus tells the story of Eurydice, Orpheus's wife. 'Illa quidem' — 'she, for her part'. 'dum te fugeret' — 'while she was running from you': Aristaeus was chasing her. 'dum', 'while', takes the subjunctive here, as 'cum' does in narrative. 'per flumina' — 'along the river', plural for singular. 'praeceps' — 'headlong'. 'immanem… hydrum' — 'a huge water-snake' (Greek hydros), enclosing 'ante pedes'. 'moritura puella' — 'the girl about to die', the future participle, in apposition to 'illa'. 'servantem ripas' — 'keeping to the banks', its haunt. 'alta… in herba' — 'in the tall grass', enclosing 'non vidit'. Elision: 'immanem ante'."),

((461, 'montes;'),
"But the band, of her age, of Dryads with their cry the topmost\nfilled mountains;",
"But the company of Dryads, girls of her own years, made the summits of the mountains ring with their lament;",
"'At' — 'but', turning to the mourning. 'chorus aequalis Dryadum' — 'the band of Dryads of her age', 'aequalis', 'of equal age', agreeing with 'chorus'; the Dryads are tree-nymphs, her companions. 'clamore' — 'with their outcry', the cry of mourning. 'supremos… montes' — 'the highest mountains', the mountain-tops, divided by the line-end and 'implerunt'. 'implerunt' — 'filled', short for 'impleverunt', plural with the collective 'chorus', agreement by sense. No elision."),

((463, 'Orithyia.'),
"wept the Rhodopean heights\nand lofty Pangaea and of Rhesus the land of Mars\nand the Getae and the Hebrus and Actian Orithyia.",
"the crags of Rhodope shed tears, and Pangaea on high, and Rhesus's country, the land of Mars; the Getae wept, and the Hebrus, and Orithyia, daughter of Attica.",
"'flerunt' — 'wept', short for 'fleverunt'. The places belong to Thrace and its borders, Orpheus's country. 'Rhodopeiae arces' — 'the Rhodopean heights', the Rhodope range; the -ae is not elided but kept in hiatus and shortened. 'Pangaea' — neuter plural, Mount Pangaeus. 'Rhesi mavortia tellus' — 'the land of Mars belonging to Rhesus', Thrace: Rhesus was the Thracian king killed at Troy (Aen. 1.469), and Mars (old 'Mavors') was at home there. 'Getae' — a people of the lower Danube; 'Hebrus' — Thrace's chief river. 'Actias Orithyia' — 'Attic Orithyia' ('Acte', an old name of Attica), the Athenian princess carried off to Thrace by the North Wind. Hiatus at 'Getae atque'. Elisions: 'Pangaea et', 'atque Hebrus'."),

((466, 'canebat.'),
"He himself, with the hollow soothing his sick tortoise-shell love,\nyou, sweet wife, you on the lonely shore to himself,\nyou at the coming of day, you at its going, was singing.",
"Orpheus himself, comforting his heartsick love on the hollow shell of his lyre, sang of you, his dear wife, sang of you to himself on the empty beach, of you when the day came up, of you when it ebbed away.",
"'Ipse' — Orpheus. 'cava… testudine' — 'with the hollow tortoise-shell', the lyre, whose sounding-box was a shell; the pair encloses 'solans aegrum'. 'solans aegrum… amorem' — 'consoling his sick love'. Then Proteus turns to Eurydice herself: 'te… te… te… te', 'you', four times, each at the head of its phrase (anaphora), all objects of 'canebat', 'he kept singing (of)'. 'dulcis coniunx' — 'sweet wife', vocative; 'coniunx' has a consonantal i, con-iunx. 'solo in litore' — 'on the lonely shore'; 'secum' — 'with himself', alone. 'veniente die… decedente' — ablatives absolute, 'as day came, as it departed'. Elisions: 'testudine amorem', 'solo in'."),

((470, 'corda.'),
"The Taenarian even jaws, the deep entrance of Dis,\nand the gloomy with black dread grove\nhaving entered, both the shades he approached and the king to be trembled at\nand not knowing how at human prayers to grow gentle hearts.",
"He passed even through the gorge of Taenarus, the deep doorway of Dis, and into the wood where the gloom is black with fear; he made his way to the dead and to their king, at whom all tremble, and to hearts that no human pleading has ever softened.",
"'Taenarias… fauces' — 'the jaws of Taenarus', the cape in the south of the Peloponnese where a cave was held to lead down to the dead. 'alta ostia Ditis' — 'the deep entrance of Dis', in apposition; Dis is the king of the dead. 'caligantem nigra formidine lucum' — 'the grove gloomy with black dread', 'formidine' an ablative of cause. 'ingressus' — 'having entered', the perfect participle of the deponent 'ingredior', governing 'fauces' and 'lucum'. 'adiit' — 'approached', the perfect of 'adeo', three syllables, a-di-it. 'regem… tremendum' — 'the king to be trembled at', a gerundive. 'nescia… mansuescere corda' — 'hearts that do not know how to grow gentle', 'humanis precibus', 'at human prayers'. Elisions: 'alta ostia', 'manesque adiit', 'nesciaque humanis'."),

((472, 'carentum,'),
"But by the song stirred, of Erebus from the abodes lowest,\nthe shades came, thin, and the phantoms of those lacking the light,",
"And moved by the music, up from the deepest places of Erebus the thin shades came drifting, the images of those cut off from the light,",
"The sentence runs to 480. 'cantu commotae' — 'stirred by the song', agreeing with 'umbrae'. 'Erebi de sedibus imis' — 'from the lowest seats of Erebus', the darkness under the earth, 'de' placed after 'Erebi'. 'ibant' — 'were going, came', the imperfect of a moving crowd. 'tenues' — 'thin', without body. 'simulacra… luce carentum' — 'the images of those lacking light', 'carentum' the genitive plural of the present participle 'carens', which takes the ablative 'luce': the dead. Elisions: 'commotae Erebi', 'umbrae ibant'."),

((474, 'imber,'),
"as many as in the leaves of birds hide themselves thousands,\nwhen evening or wintry drives them from the mountains rain,",
"in numbers like the countless birds that tuck themselves away among the leaves when evening, or a winter rainstorm, sends them down off the mountains,",
"A simile for their numbers. 'quam multa… avium… milia' — 'as many as the thousands of birds', 'quam' 'as', answering an unexpressed 'tam', 'so many'. 'in foliis… se… condunt' — 'hide themselves among the leaves'. 'vesper ubi' — 'when evening', 'ubi' placed second; 'vesper' is the evening (star). 'hibernus… imber' — 'winter rain', enclosing 'agit de montibus', 'drives (them) from the mountains'. Virgil reworks the comparison in the double simile of leaves and birds at Aen. 6.309–312. Elisions: 'multa in', 'ubi aut'."),

((477, 'parentum,'),
"mothers and husbands, and bodies discharged of life\nof high-souled heroes, boys and unwed girls,\nand, set upon pyres, young men in front of the faces of parents,",
"mothers and grown men, the bodies of brave-spirited heroes whose life was spent, boys, girls who died unwed, and young men laid on the pyre in front of their parents' eyes,",
"The shades are listed. These three lines return word for word at Aen. 6.306–308, the crowd on the bank of the river of the dead. 'viri' — 'men', husbands beside the mothers. 'defuncta… corpora vita' — 'bodies that have finished with life', 'defungor' taking the ablative 'vita'. 'magnanimum heroum' — 'of great-souled heroes', 'magnanimum' the old genitive plural in -um; 'hērōum' has long hē- and -rō-. 'innuptae' — 'unmarried'. 'impositi rogis' — 'placed on pyres'. 'ante ora parentum' — 'before the faces of their parents', who outlived them. Elisions: 'magnanimum heroum', 'pueri innuptaeque', 'ante ora'."),

((480, 'coercet.'),
"whom around the mud black and the misshapen reed\nof Cocytus and the marsh, unlovely with its slow water,\nties, and nine-fold Styx, flowing between, hems in.",
"and round them the black mire and the shapeless reed-beds of Cocytus and the hateful marsh with its unmoving water hold them tied, and the Styx, coiled nine times about, keeps them shut in.",
"'quos circum' — 'around whom', the preposition after its pronoun. 'limus niger' — 'black mud'; 'deformis harundo' — 'ugly reed'. 'Cocyti' — 'of Cocytus', the underworld river of wailing. 'tarda… unda' — 'with its slow water', an ablative with 'inamabilis', 'unlovely': the metre makes 'tardā' long, so it goes with 'unda', not with 'palus'. 'alligat… coercet' — 'binds… confines', singular verbs with several subjects. 'noviens' — Greenough's spelling of 'novies', 'nine times'; 'interfusa' — 'poured between'. 480 returns word for word at Aen. 6.439, after a line (6.438) with 'tristis… palus inamabilis undae'. No elision."),

((484, 'orbis.'),
"Why, the very were struck dumb halls and the innermost of Death\ndepths, and with dark-blue twined in their hair snakes\nthe Eumenides, and held, gaping, his three Cerberus mouths,\nand of Ixion's in the wind the wheel stood still circle.",
"Why, the very halls of Death were struck still, and Tartarus at its heart, and the Furies with dark snakes woven through their hair; Cerberus kept his three mouths hanging open, and the wheel on which Ixion turns stopped dead in the wind.",
"'Quin' — 'why, indeed', capping what has gone before. 'stupuere' — 'were dumbfounded', short for 'stupuerunt'. 'ipsae… domus… Leti' — 'the very house of Death', plural for singular; 'intima… tartara' — 'innermost Tartarus', the deepest pit, a neuter plural, in lower case in the print. 'caeruleos… implexae crinibus angues' — 'having dark snakes twined in their hair': 'implexae' agrees with 'Eumenides', the Furies, and 'angues' is an accusative after a passive participle, a Greek construction. 'inhians' — 'gaping'; 'tria… ora' — 'three mouths'. 'Ixionii… orbis' — 'of Ixion's circle', a genitive with 'rota'; Ixion turns on a wheel in the underworld (G. 3.38). 'vento' — 'in the wind' that whirls it. Elisions: 'atque intima', 'caeruleosque implexae', 'tenuitque inhians', 'atque Ixionii'."),

((485, 'omnes;'),
"And now, his foot bringing back, the mishaps he had escaped all;",
"And now, on the way back, he had come safely past every danger;",
"'Iamque' — 'and now'. 'pedem referens' — 'carrying his foot back', returning the way he came. 'casus… omnes' — 'all mishaps', accusative plural, 'cāsūs', enclosing 'evaserat'. 'evaserat' — 'had escaped', the pluperfect: the dangers are behind him. No elision."),

((489, 'manes.'),
"and given back Eurydice to the upper was coming airs,\nbehind following, for this had Proserpina given condition,\nwhen a sudden the unwary madness seized lover,\none to be forgiven indeed, if knew how to forgive the shades.",
"and Eurydice, restored to him, was coming up into the air above, walking behind him — that was the condition Proserpina had set — when a sudden fit of madness laid hold of the lover, off his guard: a madness one could forgive, surely, if the dead knew what forgiveness was.",
"'reddita' — 'given back'. 'Eurydice' — Eu-ry-di-ce, the Greek eu one syllable. 'superas… ad auras' — 'to the upper air'. 'pone sequens' — 'following behind', 'pone' an adverb. 'hanc… legem' — 'this condition', set by Proserpina, queen of the dead; that he must not look back is left to be understood. 'cum… cepit' — 'when… seized', 'cum' with the indicative for the sudden turn after the main clause (inverted 'cum'); compare 'quae te dementia cepit', Ecl. 2.69. 'subita… dementia' and 'incautum… amantem' interlock. 'ignoscenda' — 'to be forgiven', gerundive. 'scirent si' — 'if… knew', imperfect subjunctive of an unreal present. Elisions: 'redditaque Eurydice', 'namque hanc', 'subita incautum', 'si ignoscere'."),

((491, 'respexit.'),
"He stopped, and at Eurydice his own, now the light right under,\nforgetful, alas! and overcome in mind, looked back.",
"He stood still, and with the daylight itself now close above them he forgot — alas! — and, mastered by his heart, turned round to look at his Eurydice.",
"'Restitit' — 'he stopped', from 'resisto'. 'Eurydicen' — the Greek accusative in -ēn; 'suam' — 'his own', the wife now given back to him. 'luce sub ipsa' — 'right under the light', at the very edge of the upper world. 'immemor' — 'forgetful' of the condition. 'heu' — 'alas', Proteus's own cry. 'victus… animi' — 'overcome in his mind', 'animi' a genitive of the kind used with adjectives and participles of feeling, locative in origin. 'respexit' — 'looked back', the forbidden act, put last. Elision: 'victusque animi'."),

((493, 'Avernis.'),
"There all\npoured away the labour, and of the pitiless were broken tyrant\nthe terms, and three times a crash at the pools was heard of Avernus.",
"With that, all his labour drained away to nothing, the bargain made with the merciless tyrant was broken off, and a great crash sounded three times over the pools of Avernus.",
"'Ibi' — 'there, at that moment'. 'effusus (est)' — 'was poured out', wasted like spilled water; 'rupta (sunt)' — 'were broken'. 'immitis… tyranni' — 'of the pitiless tyrant', Dis, enclosing 'rupta'; 'foedera' — 'the compact', plural for singular, carried over to the next line. 'ter' — 'three times'. 'fragor' — 'a crash'. 'stagnis… Avernis' — 'at the pools of Avernus', 'Avernus' here an adjective: the lake near Cumae, an entrance to the underworld, stands for the underworld itself. 'auditus (est)' — 'was heard'. Elisions: 'Ibi omnis', 'atque immitis'."),

((495, 'furor?'),
"She, “What both me,” says, “wretched, and you has ruined, Orpheus,\nwhat so great madness?",
"She said, ‘What has ruined us both, Orpheus — me in my misery, and you? What frenzy could go so far?",
"A new section: Eurydice speaks, a speech inside Proteus's speech, shown in the English with single marks. 'Illa… inquit' — 'she says', the verb set inside the words quoted. 'Quis… perdidit' — 'what has destroyed', 'quis' taken up by 'quis tantus furor', 'what madness so great', which names the culprit. 'et me miseram et te' — 'both wretched me and you', 'et… et'. 'Orpheu' — the Greek vocative, two syllables, Or-pheu. Elisions: 'me inquit', 'miseram et'."),

((496, 'somnus.'),
"Look, a second time the cruel back\nFates call me, and buries my swimming eyes sleep.",
"See, the cruel Fates are calling me back a second time, and sleep is closing over my unsteady eyes.",
"'En' — 'look!'. 'iterum' — 'a second time'. 'crudelia… Fata' — 'the cruel Fates', capitalised in the print as powers, enclosing 'retro', 'back', which goes with 'vocant', 'call'. 'condit' — 'hides, buries', of the eyes closing in death. 'natantia lumina' — 'swimming eyes', blurred and unsteady, the phrase used of the helmsman overcome by sleep at Aen. 5.856. 'somnus' — 'sleep', here the sleep of death. No elision."),

((498, 'palmas!”'),
"And now farewell: I am carried, by vast surrounded night,\nand powerless to you stretching, alas not yours, my hands!”",
"Goodbye now: I am being carried away, with an immense darkness all round me, holding out to you hands that have no strength in them — and I am not yours any longer, alas!’",
"'Iamque vale' — 'and now farewell', 'vale' the imperative of 'valeo', 'be well'. 'feror' — 'I am borne away', passive. 'ingenti… nocte' — 'by vast night', enclosing 'circumdata', 'surrounded', feminine with the speaker. 'invalidas… palmas' — 'powerless hands', framing the line. 'tibi tendens' — 'stretching out to you'. 'heu non tua' — 'alas, not yours', feminine nominative with the speaker: she no longer belongs to him. Her speech ends here. No elision."),

((500, 'diversa,'),
"She spoke, and from his eyes suddenly, like smoke into the airs\nmingled thin, fled the other way,",
"So she spoke, and all at once she was gone from his sight in the other direction, like smoke that loses itself in the airy breezes;",
"A new sentence with a small letter after Greenough's exclamation mark. 'dixit' — 'she spoke'. 'ex oculis' — 'from his sight'. 'ceu fumus… commixtus' — 'like smoke mingled', 'ceu' a poetic 'as'; 'in auras… tenues' — 'into the thin air', enclosing 'commixtus'. 'fūgit' — 'fled', the perfect: the metre needs the long u. 'diversa' — 'in the other direction', an adjective doing the work of an adverb. Anchises's ghost goes the same way at Aen. 5.740, 'tenuis fugit, ceu fumus, in auras'. No elision."),

((503, 'paludem.'),
"nor him,\ngrasping in vain at shadows and many things wishing\nto say, afterwards did she see, nor the ferryman of Orcus\nany more the barring allowed him to cross marsh.",
"and she saw him no more, as he snatched at nothing but shadows, with so much more he wanted to say; and the ferryman of Orcus would not let him cross the marsh that lay between a second time.",
"'neque illum… praeterea vidit' — 'nor did she see him any more', 'illum' Orpheus. 'prensantem' — 'grasping at', from 'prenso', a strengthened form of 'prendo'. 'nequiquam' — 'in vain'. 'multa volentem dicere' — 'wanting to say many things', run over into the next line; the words are used of Aeneas as Creusa's ghost leaves him at Aen. 2.790–791. 'portitor Orci' — 'the ferryman of Orcus', Charon; Orcus is the underworld. 'passus (est)' — 'allowed', from the deponent 'patior', with 'transire', 'to cross'. 'obiectam… paludem' — 'the marsh set in the way', enclosing 'passus transire'; 'obiectam' has a consonantal i, ob-iec-tam. Elisions: 'neque illum', 'nequiquam umbras'."),

((505, 'moveret?'),
"What was he to do? Where himself, snatched twice his wife, should he take?\nWith what weeping the Manes, what powers with his voice could he move?",
"What could he do? Where could he go, with his wife torn from him twice over? What tears could sway the dead now, what pleading voice the powers below?",
"Questions in the imperfect subjunctive, the deliberative kind put in the past: 'Quid faceret?' — 'what was he to do?'. 'Quo se… ferret?' — 'where was he to take himself?'. 'rapta bis coniuge' — 'his wife snatched away twice', an ablative absolute, 'raptā' long by the metre; 'coniuge' has a consonantal i. 'Quo fletu… quae… voce' — 'with what weeping… with what voice', two parallel questions sharing 'moveret', 'could he move'. 'Manis' — 'the Manes', the spirits of the dead, accusative plural in -is. 'numina' — 'powers', the gods below. No elision."),

((506, 'cumba.'),
"She, for her part, in the Stygian was floating, already cold, boat.",
"She meanwhile, cold already, was being carried in the skiff across the Styx.",
"'Illa quidem' — 'she, for her part', as at 457. 'Stygia… cumba' — 'in the Stygian boat', Charon's, an ablative, enclosing 'nabat iam frigida'. 'nabat' — 'was swimming, floating', from 'no'. 'frigida' — 'cold', with 'illa': she is dead again. No elision."),

((510, 'quercus;'),
"Seven him whole they say, one after another, months\nbeneath a cliff airy by the lonely Strymon's water\nto have wept to himself, and in cold these things to have unrolled caves,\nsoothing tigers and moving with his song oaks;",
"They say that for seven whole months, one after another, he wept to himself under a towering crag beside the waters of the desolate Strymon, and went over his story in icy caves, calming tigers and making the oak trees follow his song;",
"'perhibent' — 'they say', with the accusative 'illum' and the infinitives 'flesse', short for 'flevisse', and 'evolvisse'. 'Septem… totos… menses' — 'seven whole months', accusative of duration; 'ex ordine' — 'in succession'. 'rupe sub aeria' — 'under an airy cliff', high in the air; 'āeria' has four syllables. 'deserti… Strymonis' — 'of the lonely Strymon', a Thracian river. 'sibi' — 'to himself'. 'gelidis… sub antris' — 'in cold caves', enclosing 'haec evolvisse', 'unrolled these things', as one unrolls a book. 'mulcentem tigres' — 'soothing tigers'; 'agentem… quercus' — 'moving the oaks': his music draws even trees. Elisions: 'Septem illum', 'deserti ad', 'sibi et'."),

((513, 'detraxit;'),
"as the poplar mourning nightingale beneath shade\nher lost laments young, which the hard ploughman,\nwatching, from the nest unfledged has pulled;",
"just as a nightingale, grieving in the shadow of a poplar, cries out for her lost young, which a hard-hearted ploughman has watched for and pulled from the nest while they were still bare of feathers;",
"A simile. 'qualis… philomela' — 'as a nightingale', a common noun here, in lower case: Philomela of the myth was turned into the bird (Ecl. 6.79). 'populea… sub umbra' — 'under the shade of a poplar', enclosing 'maerens philomela'. 'amissos… fetus' — 'her lost young', enclosing 'queritur', 'laments'. 'durus arator' — 'the hard ploughman'. 'observans' — 'watching for them'. 'nido' — 'from the nest', ablative of separation. 'implumes' — 'featherless'. 'detraxit' — 'has pulled down'. Elision: 'nido implumes'."),

((515, 'implet.'),
"but she\nweeps the night, and on a bough sitting her pitiful song\nrenews, and with sad far and wide the places laments fills.",
"and she weeps the whole night through, and perched on a branch starts her pitiful song over and over, and fills the country far and wide with her grieving cries.",
"'at illa' — 'but she', turning from the ploughman back to the bird. 'flet noctem' — 'weeps the night', an accusative of duration, 'all night long'. 'ramo… sedens' — 'sitting on a branch', 'rāmo' with a long a. 'miserabile carmen integrat' — 'renews her pitiful song', begins it again and again. 'maestis… questibus' — 'with sad laments', enclosing 'late loca', 'places far and wide'; 'lātē' has both syllables long. No elision."),

((516, 'hymenaei.'),
"No Venus, not any his mind bent weddings.",
"Desire meant nothing to him, and no thought of marriage could turn his heart.",
"'Nulla Venus' — 'no Venus', love or desire, the goddess for what she gives. 'non ulli… hymenaei' — 'no weddings', literally wedding-songs, from Hymenaeus, the god of the marriage cry; 'hymenaei' has four syllables, hy-me-nae-i. 'flexere' — 'bent', short for 'flexerunt', plural with both subjects. 'animum' — 'his mind'. Elisions: 'ulli animum', 'flexere hymenaei'."),

((520, 'querens;'),
"Alone the Hyperborean ices and the Tanais snowy\nand the fields by Rhipaean never widowed frosts\nhe roamed, his snatched-away Eurydice and the made-void of Dis\ngifts lamenting;",
"Alone he wandered the ice of the far North, the snow-bound Tanais and the plains that the Rhipaean frosts never leave, mourning his stolen Eurydice and the gift of Dis that had come to nothing;",
"'Solus' — 'alone'. 'Hyperboreas glacies' — 'the Hyperborean ice', the land of the legendary people beyond the North Wind. 'Tanaim' — 'the Tanais', the Don, accusative in -im; 'nivalem' — 'snowy'. 'Rhipaeis… pruinis' — 'of Rhipaean frosts', from the fabled mountains of the far north, an ablative of separation with 'viduata', 'widowed, bereft': fields never free of frost. 'lustrabat' — 'he roamed through'. 'raptam Eurydicen' — 'Eurydice taken from him'. 'inrita Ditis dona' — 'the gifts of Dis made void', her return, given and lost. 'querens' — 'lamenting'. Elisions: 'raptam Eurydicen', 'atque inrita'."),

((522, 'agros.'),
"scorned by which devotion the Cicones' women,\namid the rites of the gods and the night orgies of Bacchus,\nthe young man, torn apart, scattered over the broad fields.",
"the women of the Cicones, slighted by such devotion, tore the young man to pieces in the middle of their holy rites and the night-time revels of Bacchus, and scattered the pieces across the wide fields.",
"'quo munere' — 'by which devotion', a connecting relative, 'by this devotion of his': his faithful service to Eurydice's memory; the sense of 'munus' here is not certain. 'spretae… matres' — 'the women, scorned', 'matres' the grown women; they enclose 'Ciconum quo munere'. 'Ciconum' — 'of the Cicones', a Thracian people. 'inter sacra deum' — 'amid the rites of the gods', 'deum' the old genitive plural. 'nocturni… orgia Bacchi' — 'the night rites of Bacchus', 'orgia' a Greek neuter plural, his frenzied worship. 'discerptum… sparsere' — 'tore apart and scattered', the participle doing the work of a second verb; 'sparsere' is short for 'sparserunt'. 'latos… per agros' — 'over the broad fields'. Elision: 'nocturnique orgia'."),

((526, 'vocabat:'),
"Then too, the head from the marble neck torn away,\nwhen in mid flood carrying it, Oeagrian Hebrus\nwas rolling it, Eurydice the voice itself and the cold tongue,\n“ah wretched Eurydice!” as the life fled, was calling:",
"Even then, while the Hebrus, river of Oeagrus, bore the head, wrenched from its marble-white neck, and rolled it along in mid-current, the voice by itself and the tongue, cold as it was, kept calling for Eurydice as the breath left it — ‘Ah, Eurydice, unhappy Eurydice!’ —",
"'Tum quoque' — 'even then'. 'cum… volveret' — 'when… was rolling (it) along', 'cum' placed late, with the imperfect subjunctive. 'marmorea… cervice' — 'from the marble neck', white as marble, enclosing 'caput a'; 'revulsum' — 'torn off', with 'caput'. 'gurgite… medio' — 'in mid-stream'. 'Oeagrius Hebrus' — 'the Hebrus of Oeagrus', Orpheus's father, a Thracian king; 'Oeagrius' has four syllables, Oe-a-gri-us. 'vox ipsa' — 'the voice of itself'; 'frigida lingua' — 'the cold tongue'. 'Eurydicen… vocabat' — 'was calling Eurydice', the imperfect of repeated cries, singular with two subjects. 'anima fugiente' — 'as the life was fleeing', ablative absolute. Elisions: 'ipsa et', 'miseram Eurydicen'."),

((527, 'ripae.”'),
"“Eurydice” along the whole river gave back the banks.”",
"and the banks sent ‘Eurydice’ back down the whole length of the river.”",
"'Eurydicen' — the Greek accusative again, the name as it is echoed. 'referebant' — 'were giving back', echoing, imperfect. 'toto… flumine' — 'along the whole river', an ablative of the way along which. 'ripae' — 'the banks'. The name comes in each of the last three lines of the tale (525–527). Proteus's speech ends here. No elision."),

((529, 'torsit.'),
"These things Proteus, and himself with a leap gave into the sea deep,\nand where he gave himself, the foaming water under the eddy he twisted.",
"So spoke Proteus, and with a leap he plunged into the deep sea, and where he went in he set the foaming water spinning round in a whirlpool.",
"A new section. 'Haec Proteus' — 'Proteus (said) these things', the verb of speaking left out. 'Proteus' — two syllables, Prō-teus, as at 388. 'se iactu dedit' — 'gave himself with a leap', plunged; 'aequor in altum' — 'into the deep sea', the preposition between noun and adjective. 'quaque dedit' — 'and where he plunged', 'qua', 'by which way', with '-que'. 'spumantem undam' — 'the foaming water'. 'sub vertice' — 'beneath a whirl', in an eddy. 'torsit' — 'twisted'. Elision: 'spumantem undam'."),

((530, 'timentem:'),
"But not Cyrene; for unasked she addressed him, fearing:",
"But Cyrene did not leave him; without waiting to be asked, she spoke to her frightened son:",
"'At non Cyrene' — 'but not Cyrene', the verb left out: she does not vanish as Proteus has. 'Cyrēnē' — all three syllables long. 'ultro' — 'of her own accord', unasked. 'adfata (est)' — 'addressed', from the deponent 'adfor', Greenough's spelling of 'affor'. 'timentem' — '(him) fearing', Aristaeus in his alarm, the pronoun understood. Elisions: 'namque ultro', 'ultro adfata'."),

((531, 'curas.'),
"“Son, it is allowed the gloomy from your mind to lay down cares.",
"“My son, you are free to put those gloomy worries out of your mind.",
"Cyrene's instructions run to 547. 'Nate' — 'son', the vocative of 'natus'. 'licet… deponere' — 'it is permitted to lay down', the impersonal 'licet' with the infinitive. 'tristes… curas' — 'gloomy cares', enclosing 'animo deponere'; 'animo' — 'from your mind', ablative of separation. No elision."),

((534, 'apibus.'),
"This the whole of the sickness cause; hence a pitiable the Nymphs,\nwith whom she dances in the groves used to lead high,\ndestruction have sent on the bees.",
"That is the whole cause of the sickness; this is why the Nymphs, with whom she used to dance in the tall groves, sent this miserable ruin on your bees.",
"'Haec… causa' — 'this (is) the cause', 'est' left out; 'omnis' — 'the whole', agreeing with 'causa'. 'hinc' — 'from this'. 'miserabile… exitium' — 'pitiable destruction', enclosing everything from 'Nymphae' to 'altis'. 'cum quibus… choros… agitabat' — 'with whom she used to lead dances', 'illa' Eurydice. 'lucis… in altis' — 'in the high groves', 'lūcis' from 'lucus'. 'misere' — 'sent', short for 'miserunt', from 'mitto', mī-sē-re: not the adverb 'misere', 'wretchedly'. 'apibus' — 'on the bees', dative. Elisions: 'causa hinc', 'misere apibus'."),

((536, 'remittent.'),
"You gifts as a suppliant\nhold out, asking for peace, and the kindly worship Napaeae;\nfor they will give pardon to your prayers and their angers let go.",
"You must come as a suppliant, hold out your offerings, ask for peace, and pay worship to the Nymphs of the glens, who are easily won; for they will grant forgiveness to your prayers and put their anger aside.",
"'Tu' — 'you', emphatic: now it is your turn. 'munera… tende' — 'hold out gifts'; 'supplex' — 'as a suppliant'. 'petens pacem' — 'asking for peace'. 'faciles… Napaeas' — 'the kindly Napaeae', nymphs of the glens (Greek nape, a wooded valley), enclosing 'venerare', the imperative of the deponent 'veneror', 'worship'. 'dabunt veniam votis' — 'they will grant pardon to your prayers'. 'remittent' — 'will let go'. Elision: 'pacem et'."),

((537, 'dicam.'),
"But the manner of praying what it is, first in order I will tell.",
"But first I shall tell you, step by step, how the prayer is to be made.",
"'modus orandi' — 'the way of praying', 'orandi' the genitive of the gerund. 'qui sit' — 'what it is', an indirect question in the subjunctive, with its subject 'modus' drawn forward before it. 'prius' — 'first'. 'ordine' — 'in order', step by step. No elision."),

((540, 'iuvencas.'),
"Four choice of outstanding body bulls,\nwhich for you now of green graze the heights of Lycaeus,\npick out, and with untouched as many neck heifers.",
"Pick out four fine bulls, splendid in build, from those of yours now grazing the summits of green Lycaeus, and as many heifers whose necks have never felt the yoke.",
"'Quattuor… tauros' — 'four bulls', framing the line; 'eximios' — 'choice', picked out; 'praestanti corpore' — 'of outstanding build', ablative of description. 'qui tibi… depascunt' — 'which graze for you', 'tibi' a dative of the owner's interest: your herd. 'viridis… Lycaei' — 'of green Lycaeus', a genitive singular, the mountain in Arcadia; 'summa' — 'the heights'. 'delige' — 'choose'. 'intacta… cervice' — 'with untouched neck', never yoked, an ablative of description with 'iuvencas', 'heifers'; 'totidem' — 'as many'. Elision: 'delige et'."),

((543, 'luco.'),
"Four for these altars by the high shrines of the goddesses\nset up, and the sacred from their throats let down blood,\nand the bodies themselves of the cattle in the leafy leave grove.",
"Set up four altars for them by the lofty shrines of the goddesses, let the holy blood run down from their throats, and leave the carcasses themselves where they lie in the thick-leaved grove.",
"'his' — 'for these', a dative, most naturally the victims just named. 'alta ad delubra dearum' — 'by the high shrines of the goddesses', the Nymphs. 'constitue' — 'set up'. 'sacrum… cruorem' — 'the sacred blood', enclosing 'iugulis demitte'; 'iugulis' — 'from their throats', ablative of separation; 'demitte' — 'let down, let flow'. 'corpora… ipsa boum' — 'the bodies of the cattle themselves', 'boum' the genitive plural of 'bos'. 'frondoso… luco' — 'in the leafy grove', ablative of place. 'desere' — 'leave behind'. Elisions: 'alta ad', 'constitue et', 'corporaque ipsa'."),

((546, 'revises:'),
"Afterwards, when the ninth her risings Dawn shall have shown,\nas offerings to the dead to Orpheus Lethe's poppies you will send,\nand a black you will sacrifice ewe, and the grove revisit:",
"Then, when the ninth Dawn has shown her rising light, you will send Orpheus poppies of Lethe as an offering for the dead, sacrifice a black ewe, and go back to the grove;",
"'Post' — 'afterwards', an adverb. 'ubi… ostenderit' — 'when… shall have shown', the future perfect. 'nona… Aurora' — 'the ninth Dawn', on the ninth day, enclosing 'suos', with 'ortus', 'her risings'. 'inferias' — 'offerings to the dead', in apposition with 'Lethaea papavera', 'poppies of Lethe', the river of forgetting: sleep-bringing poppies, as at G. 1.78. 'Orphei' — 'to Orpheus', a Greek dative, two syllables, Or-phei. 'mittes… mactabis… revises' — futures giving instructions. 'nigram… ovem' — 'a black ewe', the colour of victims for the dead. Elision: 'Aurora ostenderit'."),

((547, 'caesa.”'),
"appeased Eurydice with a calf you will worship, slain.”",
"and you will honour Eurydice, her anger soothed, with the sacrifice of a calf.”",
"'placatam Eurydicen' — 'Eurydice appeased', the participle looking ahead (prolepsis): the sacrifice will appease her. 'vitula… caesa' — 'with a calf slain', ablative, enclosing 'venerabere'. 'venerabere' — 'you will worship', the future of the deponent 'veneror', with '-re' for '-ris'. Cyrene's speech ends here. Elision: 'placatam Eurydicen'."),

((548, 'facessit;'),
"No delay; at once his mother's instructions he carries out;",
"He loses no time, but sets about his mother's instructions at once;",
"A new section: Aristaeus obeys. 'Haud mora' — 'no delay', 'est' understood; Aen. 3.548 begins 'Haud mora, continuo' in the same way. 'continuo' — 'immediately', an adverb. 'praecepta' — 'instructions'. 'facessit' — 'carries out with zeal', from 'facesso', a strengthened form of 'facio'. No elision."),

((551, 'iuvencas.'),
"to the shrines he comes, the pointed-out raises altars,\nfour choice of outstanding body bulls\nleads, and with untouched as many neck heifers.",
"he goes to the shrines, builds the altars he was shown, and brings four fine bulls, splendid in build, and as many heifers whose necks have never felt the yoke.",
"'venit' — 'he comes', the present, vĕnit, as the metre shows, with 'excitat' and 'ducit'. 'delubra' — 'shrines', dē-lū-bra. 'monstratas… aras' — 'the altars (he was) shown', enclosing 'excitat', 'raises up'. 550 repeats 538 word for word, and 551 repeats 540 with 'ducit', 'leads', for 'delige', 'choose': the instructions are carried out to the letter, and the English repeats its own wording. No elision."),

((553, 'revisit.'),
"Afterwards, when the ninth her risings Dawn had brought on,\nofferings to the dead to Orpheus he sends, and the grove revisits.",
"Then, once the ninth Dawn has brought in her rising light, he sends Orpheus his offering for the dead and goes back to the grove.",
"552 repeats 544 with the pluperfect 'induxerat', 'had brought on', for 'ostenderit'. 553 shortens Cyrene's 545–546: the poppies and the black ewe go unmentioned, and 'mittit… revisit', 'sends… revisits', are presents of the narrative. 'Orphei' — dative, two syllables, as at 545. Elision: 'Aurora induxerat'."),

((556, 'costis,'),
"Here indeed a sudden and to tell wonderful portent\nthey see: through the cattle's melted flesh, in all\nthe belly, bees buzzing, and from the burst ribs seething out,",
"And here they see a sudden portent, astonishing to speak of: all through the bellies of the cattle, out of the flesh gone to liquid, bees are humming, and pouring in a seething mass from the split ribs,",
"'Hic vero' — 'and here indeed'. 'subitum… monstrum' — 'a sudden portent', a sign from the gods; 'dictu mirabile' — 'wonderful to tell', 'dictu' the supine; the words come also at Aen. 2.680. 'adspiciunt' — 'they behold', Greenough's spelling of 'aspiciunt', with the accusative 'apes' and infinitives. 'liquefacta… per viscera' — 'through the melted flesh', enclosing 'boum'. 'toto… utero' — 'in all the belly'. 'stridere' — 'buzz', and 'effervere' — 'seethe out', third-conjugation forms with short e of verbs usually 'stridēre', 'fervēre'. 'ruptis… costis' — 'from the burst ribs'. Elisions: 'subitum ac', 'stridere apes', 'utero et'."),

((558, 'ramis.'),
"and huge trailing clouds, and now at the top of a tree\nflowing together and from the pliant a cluster letting down branches.",
"and huge clouds of them drawn out across the sky, and now flowing together at the top of a tree and letting a bunch, like a grape-cluster, droop from the swaying branches.",
"The infinitives still depend on 'adspiciunt'. 'immensas… nubes' — 'huge clouds', of bees, enclosing 'trahi', 'to be drawn along', a passive with the sense of 'trail'. 'arbore summa' — 'at the top of a tree'. 'confluere' — 'to flow together'. 'uvam' — 'a cluster', literally 'a bunch of grapes': the hanging swarm. 'lentis… ramis' — 'from the pliant branches', enclosing 'uvam demittere', 'let down'. Elisions: 'iamque arbore', 'confluere et'."),

((562, 'Olympo.'),
"These things about the care of fields and of herds I was singing\nand about trees, while Caesar the great at the deep\nthunders Euphrates in war, and as victor among willing\npeoples gives laws and the road aims at to Olympus.",
"This was my song of the care of fields and herds, and of trees, while mighty Caesar was striking like a thunderbolt in war at the deep Euphrates, and as conqueror was giving laws to peoples who accepted them, and setting out on the road to Olympus.",
"A new section: Virgil's closing seal, in his own voice. 'Haec… canebam' — 'these things I was singing', the imperfect looking back on the whole poem. 'super' — 'about', with the ablatives 'cultu', 'care', and 'arboribus': the subjects of Books I, III and II ('pecorum' sharing 'cultu'). 'Caesar dum' — 'while Caesar', 'dum' placed second, with the present 'fulminat' for time going on. 'fulminat' — 'hurls thunderbolts', as Jupiter does. 'ad altum… Euphraten' — 'at the deep Euphrates', a Greek accusative in -ēn. 'volentes per populos' — 'among willing peoples'. 'viam… adfectat Olympo' — 'aims at the road to Olympus', the way to divine honours; 'Olympo' dative. Octavian was settling the East after Actium. Elision: 'viamque adfectat'."),

((566, 'fagi.'),
"At that Virgil me time sweet was nourishing\nParthenope, in the pursuits flourishing of unrenowned leisure,\nwho songs played at of shepherds, and, bold with youth,\nTityrus, you, of a spreading I sang under the cover of beech.",
"In those days sweet Parthenope was nursing me, Virgil, as I flourished in the pursuits of a leisure that won no fame — I who played at shepherds' songs and, with a young man's daring, sang of you, Tityrus, in the shade of a broad beech.",
"'Illo… tempore' — 'at that time', enclosing 'Vergilium me', 'me, Virgil': the poet names himself, in the spelling Greenough prints. 'dulcis… Parthenope' — 'sweet Parthenope', Naples, called after a Siren. 'alebat' — 'was nourishing'. 'florentem' — 'flourishing', with 'me'; 'studiis… ignobilis oti' — 'in the pursuits of an unrenowned leisure', 'oti' the genitive of 'otium' in -i. 'carmina… lusi pastorum' — 'played at songs of shepherds', the Eclogues. 'audax… iuventa' — 'bold with youth', ablative of cause. 566 is the first line of the Eclogues (Ecl. 1.1) with 'te… cecini', 'I sang of you', for 'tu… recubans'; the translations keep the usual wording of 1.1 for the shared words. Elisions: 'florentem ignobilis', 'pastorum audaxque'."),
]
