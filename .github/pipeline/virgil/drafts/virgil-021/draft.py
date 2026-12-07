# Draft for virgil-021 (Georgics III.1-94): each unit names where it ENDS (line, closing text); t is cut from the source by make_units.py.
# Paragraphs: Perseus's sense sections begin at 1, 49 and 72; each starts a unit at the head of its line, and no unit crosses one.
# No speakers, no speeches, no quotation marks: the whole part is the poet's own voice.
# Cuts: 1-48 cut at 2 'Lycaei.', 4 'volgata:', 5 'aras?', 8 'equis?', 9 'ora.', 11 'Musas;', 15 'ripas.' (12-15, four lines: the print's
# stop at 14 'aquam.' is not used, see print issues), 16 'tenebit:', 18 'currus.', 20 'caestu.', 22 'feram.', 25 'Britanni.', 29
# 'columnas.', 33 'gentes.', 36 'auctor.', 39 'saxum.', 41 'iussa.', 43 'moras;' (42-43; the semicolon at 42 'incohat;' is not used, so
# the half-line does not stand alone), 45 'remugit.', 48 'Caesar.'. 49-71 cut at 51 'legat.', 53 'pendent;', 55 'aures.', 59 'cauda,'
# (56-59, four lines; see print issues), 62 'aratris.', 65 'prolem.', 68 'mortis.', 71 'quotannis.'. 72-94 cut at 72 'equino.', 74
# 'laborem.', 76 'reponit;', 79 'strepitus.', 81 'pectus.', 83 'gilvo.', 85 'ignem.', 86 'armo;', 88 'cornu.', 91 'Achilli.', 94 'acuto.'.
# Every unit ends at a mark in the print (a comma at 59); none is longer than five lines.
# Print issues:
#   14 'propter aquam. Tardis' -- FULL STOP AND CAPITAL where the sense runs on: the 'ubi' clause (14-15) has no main clause of its own
#     and can only describe the place by the water (15 ends with a full stop, and 16 'In medio...' is a new sentence). Not treated as a
#     rule-5b misprint: two marks (stop and capital) are involved, the TEI is unambiguous, and Greenough's page cannot be confirmed.
#     t as archived; l/i run on with a comma; the 12 note says so. The unit runs 12-15 so that the clause stays with its sentence.
#     (Reviewer: if the owner wants it, this is a candidate for rule 5b "stop for comma", like Ecl. 3.74 in virgil-003.)
#   59 'cauda,' / 60 'Aetas' -- COMMA where the sentence ends: 'Aetas' (60), capitalised, begins a new sentence with its own verb
#     'desinit'. Same treatment: t as archived, l/i end the sentence with a full stop, the 56 note says so. (Also a possible 5b case.)
#   83 'dedere' -- NO COMMA where the 'si' clause ends before the main verb 'nescit' (84). Not added under rule 5 (page not
#     confirmable). l/i supply it; the 83 note says so.
#   Small letters after a stop: none in this part.
# Not misprints (the edition's spellings): 'volgata' (4), 'inlaudati' (5), 'adsensu' (45), 'incohat' (42), 'Optuma' (51, 66), 'dilectus'
#   (72, = delectus), 'arundine' (15, as Ecl. 7.12); -is accusative plurals 'sollemnis' (22), 'anguis' (38), 'segnis' (42), 'ardentis' (46),
#   'fortis' (50); '-ere' perfects 'dedere' (83), 'meminere' (90); old genitive plural 'virum' (9); Greek forms 'Eurysthea' (4),
#   'Hippodame' (7), 'Niphaten' (30), 'Pelion' (94), 'Achilli' genitive (91).
# Outside references from memory (hedged in the notes): Ennius' epitaph 'volito vivus per ora virum' (9, "is said to have written");
#   Pales and the Parilia (1); Apollo as Admetus' shepherd by the Amphrysus (2); Molorchus and Nemea (19); the Gangarides and Actium
#   (27, "probably"); rostral columns (29); Cyllarus usually Castor's horse (89); Homer's Terror and Rout yoking Ares' horses (91, no line
#   number); Saturn, Philyra and Chiron (92-94). Cross-references checked in the archive: Ecl. 7.12-13 (15), Aen. 4.303 (43), Aen.
#   6.650 (36), 'Taygeti' as at G. 2.488 (44).
# Scansion (for the reviewer and scan-fixes.json; not written here):
#   19 (FLAGGED): 'mihi Alpheum' elided: Cunc-ta mi | h(i) Al-phe | um lin | quens lu | cos-que Mo | lor-chi.
#   38 (FLAGGED): 'tortosque Ixionis' elided, I long: Co-cy | ti me-tu | et tor | tos-qu(e) I | xi-o-nis | an-guis.
#   11 (FLAGGED): 'Aonio' four syllables, no elision: A-o-ni | o re-di | ens de | du-cam | ver-ti-ce | Mu-sas.
#   90 (FLAGGED): 'Grai' two syllables, 'poetae' three: Cyl-la-rus | et quo | rum Gra | i me-mi | ne-re po | e-tae.
#   60: HIATUS at 'pati hymenaeos' (long i kept): Ae-tas | Lu-ci | nam ius | tos-que pa | ti hy-me | nae-os.
#   74: elisions 'iam inde', 'inde a': prae-ci-pu | um i(am) in | d(e) a te-ne | ris im | pen-de la | bo-rem.
#   44: 'Taygeti' four syllables, short y (as G. 2.488 in review). 4: 'Eurysthea', eu one syllable.
#   18 'quadriiugos', 91 'biiuges': consonantal i after the prefix (quad-ri-iu-gos, bi-iu-ges).

TITLE = "Templum carminis. Delectus armentorum"
TITLE_EN = "The Poet's Temple and the Choice of Breeding Stock — G. III.1–94"
PART = "The Poet's Temple and the Choice of Breeding Stock (G. III.1–94)"
ABOUT = ("Book III of the Georgics is about livestock: cattle and horses in its first half, sheep and goats in its second. It opens by "
         "calling on Pales, goddess of flocks, on Apollo, who once kept sheep by the Amphrysus, and on the woods of Arcadia. The old "
         "subjects of poetry, Virgil says, are worn out; he must find a new road to fame. He pictures himself coming home from Helicon "
         "with the Muses as a victor, bringing the palm to Mantua and building a marble temple by the river Mincius with Caesar in the "
         "middle, where he will hold games to which all Greece will come, lead processions and sacrifices, and stage plays. The doors "
         "will show Caesar's victories in the East, the Nile and the Parthians; statues of the Trojan ancestors will stand round, and Envy "
         "will cower before the punishments of the underworld. Meanwhile he will follow the task Maecenas has set him, the woods and "
         "pastures, and later he will sing of Caesar's battles. At 49 the teaching begins: whoever breeds horses or cattle must choose the "
         "mothers well. Virgil describes the best cow and the ages for breeding, and urges the farmer to breed early and renew the herd "
         "every year, since for every living thing the best days are the first to go. At 72 he turns to horses: the signs of a foal of good "
         "stock, its build and colours, its excitement at the sound of arms, and the great horses of legend, ending with Saturn, who "
         "turned himself into a horse and fled neighing over Mount Pelion. The text is divided into three of Perseus's sense sections, at "
         "lines 1, 49 and 72.")

U = [
((2, 'Lycaei.'),
"You too, great Pales, and you, one to be remembered, we shall sing,\nshepherd from Amphrysus, you, woods and rivers of Lycaeus.",
"You too, great Pales, will be in our song, and you, shepherd from the Amphrysus, whose name deserves remembering, and you, the woods and rivers of Lycaeus.",
"The opening of Book III, on livestock: cattle and horses, then sheep and goats. 'Te quoque' — 'you too', a new theme added to the crops and trees of Books I and II. 'Pales' — vocative, the Roman goddess of shepherds and flocks, whose festival, the Parilia, fell on Rome's birthday. 'memorande' — vocative of the gerundive, 'you who must be remembered'. 'pastor ab Amphryso' — 'shepherd from the Amphrysus': Apollo, who kept the flocks of King Admetus beside that river in Thessaly. 'canemus' — 'we shall sing', the poet's plural for 'I', with the person sung of in the accusative. 'Lycaei' — Mount Lycaeus in Arcadia, Pan's country. Elision: 'silvae amnesque'."),

((4, 'volgata:'),
"The other things, which idle would have held with song minds,\nall now are made common:",
"All the other subjects that would once have caught the attention of idle minds with their song are common property now:",
"'Cetera' — 'the other things', the subjects the poet might have taken, run through as questions in 4–8. 'quae… tenuissent' — 'which would have held', pluperfect subjunctive in a condition whose 'if' is left out: they would have held readers, had not every poet already taken them up. 'vacuas… mentes' — 'idle, unoccupied minds', with 'carmine', 'by song', between. 'omnia… volgata' — 'all (are) made common', Greenough's spelling of 'vulgata', with 'sunt' understood. No elision."),

((5, 'aras?'),
"who either Eurystheus harsh\nor of unpraised does not know Busiris the altars?",
"who has not heard of hard-hearted Eurystheus, or of the altars of Busiris, whom no one has a word of praise for?",
"'quis… nescit' — 'who does not know?', a rhetorical question: everybody does. 'aut… aut' — 'either… or'. 'Eurysthea' — Greek accusative of 'Eurystheus', the king who set Hercules his labours; 'eu' is one syllable. 'inlaudati… Busiridis' — 'of unpraised Busiris', Greenough's spelling of 'illaudati': the Egyptian king who sacrificed strangers at his altars until Hercules killed him. 'Unpraised' is understatement for 'detestable'. Both stories belong to the cycle of Hercules, much handled by the poets. No elision."),

((8, 'acer equis?'),
"By whom not told of is the boy Hylas, and Latonian Delos,\nand Hippodame, and for a shoulder Pelops conspicuous, ivory,\nkeen with horses?",
"Who has not told the tale of the boy Hylas, and of Delos, Latona's island, of Hippodame, and of Pelops, marked out by his ivory shoulder, a fierce horseman?",
"'Cui non dictus' — 'by whom (has he) not been told of?', with 'est' left out: 'cui' is a dative of the agent, common with a perfect participle. 'Cui' is one syllable. 'Hylas' — the boy loved by Hercules, drawn into a spring by the nymphs. 'Latonia Delos' — 'Latona's Delos', the island where she gave birth to Apollo and Diana. 'Hippodame' — Greek form of Hippodamia, won by Pelops in a chariot race against her father; hence 'acer equis', 'fierce with horses'. 'umero… eburno' — 'by an ivory shoulder', ablative with 'insignis', 'conspicuous': when Tantalus served his son to the gods, Ceres ate a shoulder, which was replaced in ivory. Elision: 'Hippodameque umeroque'."),

((9, 'ora.'),
"Must be tried a road, by which me too I may be able\nto raise from the ground, and victorious of men to fly through the mouths.",
"I must try out a road by which I too can lift myself off the ground and go flying, a victor, from mouth to mouth among men.",
"'Temptanda via est' — 'a road must be tried', the gerundive of obligation. 'qua… possim' — 'by which I may be able', a relative clause of purpose. 'me… tollere humo' — 'to raise myself from the ground'. 'virum' — old genitive plural, '= virorum' ('of men'), with 'ora': you have seen this ending often. 'volitare per ora' — 'to flit through the mouths (of men)', to be talked of everywhere: the phrase recalls the epitaph the early Roman poet Ennius is said to have written for himself, 'volito vivus per ora virum', 'I fly alive through the mouths of men'. 'victor' — the poet pictures himself as a winner at the games, as 10–20 go on to show. Elisions: 'via est', 'tollere humo'."),

((11, 'Musas;'),
"First I into the homeland with me, if only life remain,\nfrom the Aonian returning shall lead down peak the Muses;",
"I shall be the first, if only I live long enough, to come back from the peak of Aonian Helicon and lead the Muses down with me into my own country;",
"'Primus ego' — 'I first', 'I shall be the first to…': a claim Roman poets liked to make for bringing Greek poetry home to Italy. 'modo… supersit' — 'provided only (my) life lasts', a proviso with the subjunctive. 'Aonio… vertice' — 'from the Aonian peak', Helicon in Boeotia (Aonia), the Muses' mountain; ablative with 'rediens', 'returning'. 'deducam' — 'I shall lead down', perhaps with the picture of a general leading captives home in triumph, which runs through 10–20 ('victor', 'palmas'). 'in patriam' — 'into my homeland', Italy and Mantua. 'Aonio' has four syllables, A-o-ni-o. Elision: 'ego in'."),

((15, 'ripas.'),
"first Idumaean I shall bring back to you, Mantua, palms,\nand on a green plain a temple of marble I shall set up\nbeside the water, where in slow windings, huge, wanders\nthe Mincius, and with tender fringes reed the banks.",
"I shall be the first to bring palms from Idumaea home to you, Mantua, and on the green plain I shall set up a temple of marble beside the water, where the broad Mincius wanders in slow bends and edges its banks with a border of soft reeds.",
"'Idumaeas… palmas' — 'Idumaean palms': Idumaea, south of Judaea, was known for its palm trees, and the palm was the victor's prize; the poet brings it home like a winning athlete. 'Mantua' — vocative, Virgil's home town. 'templum… ponam' — 'I shall set up a temple', a picture of the poem he means to build. 'propter aquam' — 'beside the water'. Greenough prints a full stop after 'aquam' and a capital 'Tardis', but the 'ubi' clause, 'where…', has no main verb of its own and can only describe the place by the water; the English runs it on. 'ingens' — 'huge', with 'Mincius', the river past Mantua. Line 15 reuses the words of Ecl. 7.12–13; 'praetexit' — 'fringes', present. Elision: 'viridi in'."),

((16, 'tenebit:'),
"In the middle for me Caesar will be, and the temple will hold:",
"In the middle, in my temple, will stand Caesar, and the shrine will be his:",
"'In medio' — 'in the middle', the place of the god's statue in a shrine: Octavian, Caesar, is to be the temple's god. 'mihi' — 'for me', a dative of the person concerned: 'in my temple', with a note of pride. 'templum… tenebit' — 'will occupy the temple', as the god who lives there. No elision."),

((18, 'currus.'),
"for him I, victorious, and in Tyrian conspicuous purple,\na hundred four-horse will drive by the rivers chariots.",
"In his honour I, the victor, a figure to be stared at in Tyrian purple, shall drive a hundred four-horse chariots beside the river.",
"'illi' — 'for him', in Caesar's honour. 'victor' — 'as victor', in apposition to 'ego'. 'Tyrio… in ostro' — 'in Tyrian purple', the costly dye of Tyre, the dress of a man presiding at games. 'conspectus' — 'gazed at, conspicuous'. 'centum… currus' — 'a hundred chariots', framing the line. 'quadriiugos' — 'yoked four together', with consonantal i: quad-ri-iu-gos. 'agitabo' — 'I shall drive', the giver of the games pictured as their driver. 'ad flumina' — 'by the river', the poetic plural, the Mincius again. Elisions: 'ego et', 'agitabo ad'."),

((20, 'caestu.'),
"All, for me, the Alpheus leaving and the groves of Molorchus,\nin races and with the raw will contend Greece boxing-glove.",
"All Greece will leave the Alpheus and the groves of Molorchus to compete at my games, in the races and with the rawhide boxing-glove.",
"'Cuncta… Graecia' — 'all Greece', the adjective at the head of 19, the noun late in 20. 'Alpheum' — the river Alpheus at Olympia. 'lucos… Molorchi' — 'the groves of Molorchus', that is Nemea, where the poor countryman Molorchus took in Hercules when he came to kill the lion: the games of Olympia and Nemea will move to Mantua. 'mihi' — 'for me, at my games'. 'decernet' — 'will contend', compete for the decision. 'cursibus' — 'in races'. 'crudo… caestu' — 'with the rawhide glove', the caestus, thongs of leather bound round a boxer's hands. Elision: 'mihi Alpheum'."),

((22, 'feram.'),
"I myself, as to the head, with of clipped leaves adorned olive,\ngifts shall bring.",
"I myself, my head crowned with leaves of trimmed olive, shall bring the offerings.",
"'Ipse' — 'I myself', now as priest of the temple. 'caput… ornatus' — 'adorned as to the head': the accusative names the part, with a passive participle used like a Greek middle, 'having decked my head'. You will meet this construction often in Virgil. 'tonsae… olivae' — 'of the trimmed olive', with 'foliis', 'leaves', between: a neat wreath. 'dona feram' — 'I shall bring gifts', offerings to the god. No elision."),

((25, 'Britanni.'),
"Already now the solemn to lead processions\nto the shrines it pleases, and slaughtered to see bullocks,\nor the scene how, with turned fronts, withdraws, and how\nthe purple, woven in, raise curtains the Britons.",
"Even now I take delight in leading the solemn processions to the shrines and in seeing the bullocks slaughtered, or watching how the scenery parts as its faces turn, and how the Britons woven into the purple curtain lift it up.",
"'Iam nunc' — 'even now', in imagination. 'sollemnis… pompas' — 'the solemn processions', 'sollemnis' accusative plural in -is. 'iuvat' — 'it delights (me)', impersonal, with the infinitives 'ducere' and 'videre'. 'vel… ut… discedat… utque… tollant' — 'or (to see) how… and how…', indirect questions after 'videre'. 'scaena… versis… frontibus' — 'the stage-set with its faces turned', painted panels that revolved to change the scene. 'aulaea' — the theatre curtain: at Rome it was raised from a slot in the stage floor, so the Britons woven on it seem to lift it themselves, as captives of Caesar's power. 'intexti' — 'woven in'. Elisions: 'scaena ut', 'purpurea intexti'."),

((29, 'columnas.'),
"On the doors the battle, out of gold and solid ivory,\nof the Gangarides I shall make, and of the victorious the arms of Quirinus,\nand here surging with war and mightily flowing\nthe Nile, and with naval rising bronze columns.",
"On the doors I shall make, in gold and solid ivory, the battle with the Gangarides and the arms of Quirinus the conqueror, and here the Nile, heaving with war and running in full flood, and columns rising tall with the bronze of ships.",
"'In foribus' — 'on the doors' of the temple, worked in relief. 'elephanto' — 'ivory', literally 'elephant'. 'Gangaridum' — genitive plural, the Gangarides, a people of the Ganges, standing for the far East: probably the eastern allies of Antony and Cleopatra, beaten at Actium (31 BC). 'victoris… Quirini' — 'of conquering Quirinus', the deified Romulus, here probably Octavian himself. 'undantem bello' — 'surging with war', the Nile standing for Egypt. 'magnum fluentem' — 'flowing greatly', 'magnum' an adverbial accusative. 'navali… aere' — 'with naval bronze': the bronze rams of captured ships, set on columns as victory monuments. Elisions: 'pugnam ex', 'solidoque elephanto', 'victorisque arma', 'atque hic', 'Nilum ac'."),

((33, 'gentes.'),
"I shall add the cities of Asia subdued, and driven back Niphates,\nand trusting in flight the Parthian and in turned arrows,\nand two, snatched by hand from different foe, trophies,\nand twice triumphed over, from either shore, nations.",
"I shall add the conquered cities of Asia, Niphates beaten back, the Parthian who trusts in flight and in arrows shot behind him, two trophies taken by force from enemies at opposite ends of the world, and peoples from either shore over whom two triumphs have been held.",
"'Addam' — 'I shall add' to the carvings. 'Niphaten' — Greek accusative of Niphates, a mountain range in Armenia; 'pulsum' — 'driven back', the place standing for its people. 'fidentem… fuga… versisque sagittis' — 'trusting in flight and in turned arrows': the Parthian horseman shot backwards as he galloped away. 'duo… tropaea' — 'two trophies'; 'diverso ex hoste' — 'from foes in opposite quarters', perhaps East and West. 'triumphatas' — 'triumphed over', the passive of 'triumpho' used as a transitive verb. 'utroque ab litore' — 'from either shore', perhaps of the Ocean at the world's two ends. Which campaigns are meant is uncertain, and some may still lie in the future. Elisions: 'Addam urbes', 'diverso ex', 'utroque ab'."),

((36, 'auctor.'),
"Will stand also Parian stones, breathing statues,\nof Assaracus the offspring and of the sent-down-from-Jupiter race\nthe names, and Tros the father, and of Troy the Cynthian founder.",
"There will stand, too, figures of Parian marble that seem to breathe: the descendants of Assaracus, the great names of the race that came down from Jupiter, Tros their forefather, and the god of Cynthus who founded Troy.",
"'Parii lapides' — 'Parian stones', the fine marble of Paros; 'spirantia signa' — 'breathing statues', in apposition: so lifelike they seem alive. 'Assaraci proles' — 'the offspring of Assaracus', the Trojan king from whom Aeneas, and so the Julii, descended. 'demissae ab Iove gentis' — 'of the race sent down from Jupiter', through his son Dardanus. 'nomina' — 'the names', the famous men themselves. 'Tros' — the king who gave Troy its name. 'Cynthius' — Apollo, born under Mount Cynthus on Delos, who built Troy's walls with Neptune: 'auctor', 'founder'. Compare Aen. 6.650, 'Troiae Dardanus auctor'. Elision: 'demissaeque ab'."),

((39, 'saxum.'),
"Envy unhappy the Furies and the river stern\nof Cocytus will fear, and the twisted of Ixion snakes\nand the monstrous wheel and the not-to-be-surmounted stone.",
"Wretched Envy will be afraid of the Furies and the grim river of Cocytus, of the coiled snakes that bind Ixion, and of his monstrous wheel, and of the rock that can never be pushed over the top.",
"'Invidia infelix' — 'wretched Envy', personified, and perhaps shown on the temple: whoever begrudges Caesar his glory will be cowed by the punishments of the underworld. 'amnem… severum / Cocyti' — 'the stern river of Cocytus', running across the line: Cocytus is the underworld's river of wailing. 'tortos… Ixionis anguis' — 'the twisted snakes of Ixion', 'anguis' accusative plural in -is: Ixion, who tried to seduce Juno, is bound with snakes to a turning wheel. 'non exsuperabile saxum' — 'the stone that cannot be surmounted', Sisyphus' rock, which he pushes uphill for ever and never brings over the top. Elisions: 'Invidia infelix', 'tortosque Ixionis', 'rotam et'."),

((41, 'iussa.'),
"Meanwhile the Dryads' woods and glades let us follow,\nuntouched, your, Maecenas, by no means soft commands.",
"Meanwhile let us make for the woods of the Dryads and the glades no one has entered, as you, Maecenas, have bidden me, and your bidding is not easy.",
"'Interea' — 'meanwhile', before the greater poem promised in 46–48. 'Dryadum' — 'of the Dryads', tree-nymphs: the woods and pastures of the herds, this book's subject. 'sequamur' — 'let us pursue', hortatory subjunctive. 'saltus… intactos' — 'untouched glades', the adjective carried over to the head of 41: perhaps ground no poet has yet entered. 'tua… haud mollia iussa' — 'your by no means easy commands', in apposition to the whole sentence; Maecenas, Virgil's patron, is said to have asked for the poem. 'Maecenas' — vocative. No elision."),

((43, 'moras;'),
"You without nothing lofty the mind begins; come, sluggish\nbreak off delays;",
"Without you my mind begins nothing of any height; come, then, break off this idle delay;",
"'Te sine' — 'without you', the preposition placed after its noun. 'nil altum' — 'nothing lofty'. 'mens' — 'the mind', the poet's own. 'incohat' — 'begins, embarks on', Greenough's spelling of 'inchoat'. 'en age' — 'come now!', a call to action, most naturally to Maecenas, to come along with the poet. 'segnis… moras' — 'sluggish delays', split across the line, 'segnis' accusative plural in -is. 'rumpe' — 'break off'. No elision."),

((45, 'remugit.'),
"calls with huge clamour Cithaeron,\nand of Taygetus the hounds, and the tamer Epidaurus of horses,\nand the voice, by the assent of the groves redoubled, bellows back.",
"Cithaeron is calling with a mighty shout, and the hounds of Taygetus, and Epidaurus that breaks in horses, and the cry comes booming back, doubled as the woods take it up.",
"'vocat' — 'calls', singular with the first of its three subjects. 'Cithaeron' — the mountain between Boeotia and Attica, a place of herds and hunting (compare Aen. 4.303, 'vocat clamore Cithaeron'). 'Taygeti canes' — 'the hounds of Taygetus', the mountain above Sparta, whose hunting dogs were prized; 'Taygeti' has four syllables, Ta-y-ge-ti. 'domitrix… Epidaurus equorum' — 'Epidaurus, tamer of horses', in the Argolid, horse country. 'adsensu nemorum' — 'with the agreement of the groves', the echo; 'adsensu' is Greenough's spelling of 'assensu'. 'ingeminata' — 'redoubled'. 'remugit' — 'bellows back', a word for lowing cattle. Elisions: 'domitrixque Epidaurus', 'nemorum ingeminata'."),

((48, 'Caesar.'),
"Soon, however, the burning I shall gird myself to tell battles\nof Caesar, and the name in fame so many to carry through years\nas Caesar is distant from the first origin of Tithonus.",
"Soon, though, I shall gird myself to tell of Caesar's blazing battles, and to carry his name in story through as many years as lie between Caesar and the first beginnings of Tithonus.",
"'accingar' — 'I shall gird myself', the future of 'accingo' used as a middle, with the infinitives 'dicere' and 'ferre'. 'ardentis… pugnas' — 'burning battles', 'ardentis' accusative plural in -is, with 'accingar dicere' between. 'fama' — 'in fame, by report', ablative. 'tot… per annos… quot' — 'through as many years as'. 'Tithoni… ab origine' — 'from the first beginning of Tithonus', the son of Laomedon, brother of Priam and husband of the Dawn: the Trojan royal house from which the Julii claimed descent. Caesar's fame is to last forward as long as his line reaches back. 'abest' — 'is distant'. No elision."),

((51, 'legat.'),
"Whether anyone, of the Olympic admiring the prizes palm,\nfeeds horses, or anyone strong for the ploughs bullocks,\nthe bodies above all of the mothers let him choose.",
"Whether a man breeds horses with his eye on the prize of the Olympic palm, or bullocks strong enough for the plough, let him above all choose the mothers' bodies with care.",
"A new section: the choice of breeding stock, cows first (49–71), then horses (72–94). 'Seu quis… seu quis' — 'whether anyone… or anyone', 'quis' = 'aliquis' after 'si' and its compounds. 'miratus' — 'admiring', the perfect participle of a deponent with present sense. 'Olympiacae… palmae' — 'of the Olympic palm', the victor's prize at Olympia. 'pascit' — 'feeds, keeps'. 'fortis… iuvencos' — 'strong bullocks', 'fortis' accusative plural; 'ad aratra' — 'for the ploughs'. 'praecipue' — 'above all'. 'legat' — 'let him choose', jussive subjunctive. No elision."),

((53, 'pendent;'),
"Best, of the grim-looking,\nthe form cow, whose ugly the head, whose very large the neck,\nand to the legs, from the chin, the dewlaps hang;",
"The best shape is that of a fierce-looking cow, with a coarse head and a massive neck, and dewlaps that hang from her chin right down to her legs;",
"'Optuma' — Greenough's spelling of 'optima', 'best', going with 'forma', with 'est' understood. 'torvae… bovis' — 'of a grim-looking cow', split across the line; 'bos' is feminine here. 'cui… cui' — 'whose… whose', datives of possession with 'est' understood. 'turpe caput' — 'an ugly head', here big and coarse, a sign of strength. 'plurima cervix' — 'a very large neck'. 'crurum tenus' — 'as far as the legs', 'tenus' following its genitive. 'a mento' — 'from the chin'. 'palearia' — 'dewlaps', the folds of skin that hang from the throat. No elision."),

((55, 'aures.'),
"then to the long no flank limit; all things large,\nthe foot too; and, shaggy, under crooked horns the ears.",
"then there should be no limit to the length of her flank; everything about her should be big, even the foot; and she should have shaggy ears under horns that curve inward.",
"'longo… lateri' — dative: 'to her long flank (let there be) no limit', the longer the better. 'modus' — 'measure, limit'. 'omnia magna' — 'everything large', with 'sint' understood. 'pes etiam' — 'the foot too', added as an afterthought. 'camuris… sub cornibus' — 'under in-curving horns'; 'camurus' is a rare word. 'hirtae… aures' — 'shaggy ears', the adjective separated from its noun by the phrase about the horns. Elision: 'etiam et'."),

((59, 'cauda,'),
"Nor to me would she displease, with spots marked and with white,\nor yokes refusing, and at times rough with the horn,\nand in face to a bull nearer, and who tall all over,\nand walking the lowest sweeps tracks with her tail.",
"Nor should I be displeased with one marked with patches of white, or one who shakes off the yoke and is sometimes quick with her horns, whose face is more like a bull's, who is tall all over, and whose tail, as she walks, sweeps the ground where her feet have trodden.",
"'Nec mihi displiceat' — 'nor would (she) displease me', potential subjunctive; the subject is a cow of each kind that follows. 'maculis… et albo' — 'with spots and white', that is with white patches. 'iuga detractans' — 'refusing the yokes'. 'aspera cornu' — 'rough with her horn', quick to butt. 'faciem' — accusative of respect, 'in face'; 'tauro propior' — 'nearer to a bull'. 'ardua tota' — 'tall all over'. 'ima… vestigia' — 'the lowest tracks', her footprints on the ground. The print ends 59 with a comma, though 'Aetas' (60), with its capital, begins a new sentence with its own verb; the English ends the sentence here. Elisions: 'interdumque aspera', 'quaeque ardua'."),

((62, 'aratris.'),
"The age Lucina and lawful to undergo matings\nends before ten, after four begins, years;\nfor the rest neither for breeding fit nor strong for ploughs.",
"The age for enduring Lucina's work and lawful mating ends before ten years and begins after four; at other times she is neither fit for breeding nor strong enough to plough.",
"'Aetas… pati' — 'the age for undergoing', the infinitive filling out 'aetas'. 'Lucinam' — Lucina, goddess of childbirth: 'to undergo Lucina' is to give birth. 'iustos… hymenaeos' — 'lawful matings', the Greek word for a wedding used of cattle. There is no elision at 'pati hymenaeos': the long i of 'pati' stands in hiatus before the Greek word. 'ante decem… post quattuor… annos' — 'before ten, after four years', one noun serving both numbers. 'cetera' — 'for the rest', an adverbial accusative: at other ages. 'habilis' — 'fit', with the dative 'feturae', 'for breeding'; 'fortis aratris' — 'strong for ploughs'. Elision: 'feturae habilis'."),

((65, 'prolem.'),
"Meanwhile, abounds in the herds while glad youth,\nloose the males; send into Venus the cattle first,\nand another from another by breeding supply offspring.",
"Meanwhile, while the herds still have the vigour of youth to spare, let the bulls loose; be the first to send your cattle to mate, and by breeding keep up the young, one generation after another.",
"'Interea' — 'meanwhile', while the right years last. 'superat… dum' — 'while (it) is in abundance', 'dum' placed late; 'laeta iuventas' — 'glad youth', the subject. 'gregibus' — 'in the herds', dative. 'solve mares' — 'set the males loose' among the cows. 'mitte in Venerem' — 'send into love', Venus standing for mating. 'pecuaria' — 'herds of cattle'. 'primus' — 'first', early, before the stock ages. 'aliam ex alia… prolem' — 'one offspring after another'. 'generando' — 'by breeding', ablative of the gerund. 'suffice' — 'supply, keep up'. Elisions: 'mitte in', 'atque aliam', 'aliam ex'."),

((68, 'mortis.'),
"Each best day for wretched mortals of life\nfirst flees; come on diseases and gloomy old age\nand toil, and of hard snatches away the unmercifulness death.",
"For us unhappy mortals the finest days of life are always the soonest gone; illness comes on, and dreary old age, and hardship, and the pitiless harshness of death carries us off.",
"A general truth set in the middle of the advice, and among the best-known lines of the poem: the herd's prime passes as ours does. 'Optuma quaeque dies' — 'each best day', 'quisque' with a superlative, 'all the best days in turn'; 'dies' is feminine here. 'aevi' — 'of life', genitive with 'dies'. 'miseris mortalibus' — dative, 'for wretched mortals'. 'prima fugit' — 'flees first', 'prima' agreeing with 'dies'. 'subeunt' — 'come on, steal up'. 'tristis… senectus' — 'gloomy old age', nominative. 'labor' — 'toil, suffering'. 'durae… inclementia mortis' — 'the mercilessness of hard death', the subject of 'rapit', 'snatches away', which has no object expressed. No elision."),

((71, 'quotannis.'),
"Always there will be ones whose, to be changed, bodies you would prefer:\nalways, then, renew, and, lest afterwards lost ones you look for,\nbeforehand come and offspring for the herd choose yearly.",
"There will always be some whose bodies you would rather exchange for others: so keep renewing the herd, and, so as not to be looking too late for what you have lost, get in first and choose new young stock for the herd every year.",
"'Semper erunt, quarum…' — 'there will always be (cows) whose…', the antecedent left out. 'mutari… malis' — 'you would prefer (their bodies) to be changed', 'malis' from 'malo', a potential subjunctive. 'refice' — 'renew, restock'. 'enim' — here it presses the command, 'so, then', rather than giving a reason. 'ne… requiras' — 'so that you do not afterwards miss', a negative purpose clause; 'amissa' — 'the lost (ones)', neuter plural. 'ante veni' — 'come beforehand', anticipate the loss. 'subolem' — 'offspring'; 'armento' — dative, 'for the herd'. 'sortire' — imperative of the deponent 'sortior', 'choose'. Elisions: 'refice ac', 'veni et', 'subolem armento'."),

((72, 'equino.'),
"And also for the stock is the same selection, the equine.",
"With horses, too, the same care in choosing holds.",
"A new section: horses. 'Nec non et' — 'and also', the two negatives cancelling out; Virgil uses this run of words often. 'pecori… equino' — 'for the horse stock', dative, the adjective last in the line. 'dilectus' — 'choosing, selection', Greenough's spelling of 'delectus', a fourth-declension noun. 'idem' — 'the same'. Elision: 'pecori est'."),

((74, 'laborem.'),
"You only, those whom for the hope you resolve to rear of the race,\nspecial, right from then, from tender youth, spend effort.",
"Only, on those you decide to rear in the hope of carrying on the breed, spend special effort from the moment they are still tender young things.",
"'Tu modo' — 'you, only…': 'modo' with the command, 'only be sure to…'. 'quos… statues' — 'those whom you will decide', future; the antecedent ('on them') is left out. 'submittere' — 'to rear, keep back for breeding'. 'in spem… gentis' — 'for the hope of the stock', to carry on the line, with 'statues submittere' between. 'praecipuum… laborem' — 'special effort', framing the line. 'iam inde a teneris' — 'right from their tender years'. 'impende' — 'spend, devote'. Elisions: 'iam inde', 'inde a'."),

((76, 'reponit;'),
"From the start, of the stock well-bred the foal in the fields\nhigher steps and the supple legs sets down again;",
"From the very first, the foal of a well-bred stock walks the fields with a higher step and sets his supple legs down again in turn;",
"'Continuo' — 'from the start, at once': the signs show straight away. 'pecoris generosi' — 'of a well-bred stock', genitive of origin with 'pullus', 'foal'. 'altius ingreditur' — 'steps higher', comparative adverb: he lifts his feet well. 'mollia crura' — 'supple legs', pliant at the joints. 'reponit' — 'sets down again', step after step. No elision."),

((79, 'strepitus.'),
"first both to go the road and rivers to try threatening\ndares, and to an unknown himself to entrust bridge,\nnor empty does he shudder at noises.",
"He is the first to dare to take the road and to try threatening rivers, and to trust himself to a bridge he does not know, and he does not shy at noises that mean nothing.",
"'primus… audet' — 'he is the first to dare', ahead of the herd, with three infinitives: 'ire', 'temptare', 'committere'. 'et… et' — 'both… and'. 'ire viam' — 'to go the road'. 'fluvios… minaces' — 'threatening rivers', the adjective at the end of the line. 'ignoto… ponti' — 'to an unknown bridge', dative with 'committere', 'to entrust (himself)', 'sese' between. 'vanos… strepitus' — 'empty noises', sounds that hold no danger; 'horret' — 'shudders at'. Elision: 'viam et'."),

((81, 'pectus.'),
"To him a lofty neck\nand a clean-cut head, a short belly and plump back,\nand luxuriates with muscles the spirited chest.",
"He has a neck carried high and a finely cut head, a short belly and a well-filled back, and his spirited chest swells with a wealth of muscle.",
"'Illi' — 'to him', dative of possession with 'est' understood: 'he has'. 'ardua cervix' — 'a lofty neck', held high. 'argutum caput' — 'a clean-cut head', small and sharply shaped. 'brevis alvus' — 'a short belly'. 'obesa… terga' — 'a well-fleshed back', the plural used for the singular. 'luxuriat… toris' — 'is lavish with muscles', a 'torus' being a bulging muscle; its subject is 'animosum pectus', 'the spirited chest'. Elision: 'Illi ardua'."),

((83, 'gilvo.'),
"Handsome\nthe bays and greys; colour the worst for whites\nand dun.",
"Bays and greys are the handsome ones; the worst colour is that of the white and the dun.",
"'Honesti' — 'handsome, creditable', with 'sunt' understood. 'spadices' — 'bays', the colour of dates: 'spadix' is a palm branch with its fruit. 'glauci' — usually taken as 'grey', a bluish or greenish grey. 'color deterrimus' — 'the worst colour (is)', with the datives 'albis et gilvo', 'for whites and dun': white horses and dun ones have the worst colour. 'gilvo' — 'dun', a pale yellow; it is singular after the plural 'albis'. No elision."),

((85, 'ignem.'),
"Then, if any sound far off arms have given\nto stand in place he does not know, flickers with his ears and trembles in his limbs,\nand the gathered, pressing in, he rolls under his nostrils fire.",
"Then, if the sound of weapons comes from anywhere far off, he cannot keep still; his ears twitch, his limbs quiver, and, holding it in, he churns the gathered fire beneath his nostrils.",
"'si qua… arma' — 'if any arms', 'qua' = 'aliqua' after 'si'. 'sonum… dedere' — 'have given out a sound', '= dederunt'. The print has no comma after 'dedere', where the 'si' clause ends; the English supplies one. 'stare loco nescit' — 'he cannot stand still in his place', 'nescio' with the infinitive, 'not know how to'. 'micat auribus' — 'quivers with his ears'. 'tremit artus' — 'trembles in his limbs', accusative of respect. 'collectum… ignem' — 'the gathered fire', his hot breath, framing the line. 'premens' — 'pressing (it) in', holding it back; 'volvit' — 'rolls'. No elision."),

((86, 'armo;'),
"Thick the mane, and, tossed, it settles back on the right shoulder;",
"His mane is thick, and when he tosses it, it falls back over his right shoulder;",
"'Densa iuba' — '(his) mane (is) thick', 'est' left out. 'iactata' — 'tossed', when he throws up his head. 'dextro… in armo' — 'on the right shoulder', 'armus' being the shoulder of an animal. 'recumbit' — 'lies back, settles'. Elision: 'iuba et'."),

((88, 'cornu.'),
"but double runs along the loins the spine, and hollows\nthe earth, and with solid heavily rings the hoof horn.",
"and a double spine runs along his loins; his hoof digs into the ground and rings heavily with its solid horn.",
"'at' — 'and then', moving on to a new point. 'duplex… spina' — 'a double spine': a broad back with a groove down the middle, the flesh rising on either side of the backbone. 'agitur' — 'is drawn, runs'. 'cavat… tellurem' — 'hollows the earth', as he paws and stamps; 'ungula' — 'the hoof', the subject of both 'cavat' and 'sonat'. 'solido… cornu' — 'with its solid horn', ablative, set around 'graviter sonat ungula'. Elision: 'tellurem et'."),

((91, 'Achilli.'),
"Such, tamed by the reins of Amyclaean Pollux,\nCyllarus, and, whom the Greek have remembered poets,\nthe horses of Mars, yoked in pairs, and of great the team Achilles.",
"Such was Cyllarus, broken to the reins of Pollux of Amyclae, and such the horses the Greek poets remember, Mars' yoked pair and the team of great Achilles.",
"'Talis' — 'such', with 'fuit' understood. 'Amyclaei… Pollucis' — 'of Amyclaean Pollux', from Amyclae near Sparta, home of the twins Castor and Pollux; in most stories Cyllarus was Castor's horse. 'domitus… habenis' — 'tamed by the reins'. 'quorum… meminere' — 'whom (the poets) have remembered', '= meminerunt', 'memini' taking the genitive. 'Grai' has two syllables. 'Martis equi biiuges' — 'the paired horses of Mars', which in Homer Terror and Rout yoke for him; 'biiuges' — 'yoked two together', with consonantal i, bi-iu-ges. 'Achilli' — genitive of 'Achilles', like 'Ulixi'; his horses were the immortal Xanthus and Balius. No elision."),

((94, 'acuto.'),
"Such also himself the mane on his neck poured out, a horse's,\nat his wife's coming, swift Saturn, and high\nPelion, fleeing, with neighing filled, shrill.",
"Such too was Saturn himself when his wife came upon him: swiftly he shook out a mane over a horse's neck, and as he fled he filled high Pelion with shrill neighing.",
"'Talis… Saturnus' — 'such (was) Saturn', the adjective at the head of 92, the name at the end of 93. The usual story: surprised by his wife with the nymph Philyra, Saturn turned himself into a horse and galloped off; their son was the centaur Chiron. 'iubam… effundit' — 'pours out a mane', shakes it loose, the vivid present beside the perfect 'implevit'. 'cervice… equina' — 'on a horse's neck', framing 'effundit'. 'coniugis adventu' — 'at his wife's arrival', ablative of time. 'pernix' — 'swift'. 'altum / Pelion' — 'high Pelion', split across the line, a Greek neuter: the mountain in Thessaly. 'hinnitu… acuto' — 'with shrill neighing', around 'fugiens implevit'. Elision: 'cervice effundit'."),
]
