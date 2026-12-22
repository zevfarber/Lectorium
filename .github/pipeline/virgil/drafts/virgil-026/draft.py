# Draft for virgil-026 (Georgics III.478-566): each unit names where it ENDS (line, closing text); t is cut from the source by make_units.py.
# The cattle plague in Noricum, ending Book III. Continues virgil-025, whose last unit (474-477, 'Tum sciat…') leaves the object of
# 'sciat' to these lines.
# Paragraphs: Perseus's sense sections begin at 478 and 525; each starts a unit at the head of its line, and no unit crosses one.
# No speakers, no speeches, no quotation marks: the whole part is the poet's own voice (513 is his own prayer, in brackets in l/i).
# Cuts: 478-524 cut at 481 'tabo.', 485 'trahebat.', 488 'ministros.', 491 'vates,', 493 'harena.', 495 'reddunt;', 497 'obesis.',
#   500 'ferit;', 502 'resistit.', 503 'diebus;', 507 'tendunt,', 508 'lingua.', 510 'una;', 514 'artus.', 517 'gemitus.',
#   519 'aratra.', 522 'amnis;', 524 'cervix.'.
# 525-566 cut at 526 'gravis?', 527 'repostae:', 530 'salubris.', 533 'currus.', 536 'plaustra.', 539 'domat;', 540 'vagantur.',
#   543 'phocae.', 545 'hydri.', 547 'relinquunt.', 550 'Melampus.', 553 'effert:', 555 'supini:', 558 'discunt.', 560 'flamma;',
#   562 'putris;', 566 'edebat.'.
# Every unit ends at a mark in the print; none is longer than five lines (all are 1-4). 35 units.
# Corrected reading (emend.json): 549 'quaesitaeque nocent artes;' for the print's 'artes nocent quaesitaeque;' -- cut applies it;
#   548-550 is one unit so that only one note has to open "The print has".
# Print issues, t as printed:
#   489 'sacerdos' / 490 'inde': no comma where the 'si' clause ends; l/i supply the pause, the 489 note says so.
#   548 'refert' / 549: no mark; none is needed in the Latin ('-que' joins the clauses); l/i add a comma; the 548 note says so.
#   557 'tabo' / 558 'donec': no comma; none needed; not noted.
#   553 'effert:' and 555 'supini:' are colons before capitals (Balatu, Iamque): Greenough's habit, mentioned in the 554 note.
# Not misprints (the edition's spellings): 'volgo' (494), 'tinguntur' (492), 'urguet' (523), 'adstantibus' (545), 'inluvie' (561),
#   'Phillyrides' (550, double l), 'repostae' (527, = repositae), 'cessere' (549), 'nocuere' (527), 'temptarat' (563).
# House renderings: none of the conventions table falls in this part. New: see new-renderings.md.
# Outside references (kept general): Lucretius ending his poem with a plague (about only, one general clause); Lenaeus = Bacchus;
#   Massic wine; the urus as a wild ox; amber; Chiron and Melampus as healers; Tisiphone a Fury; 'sacer ignis' a name for a skin disease.
#   Virgil cross-references checked in source/virgil-greenough.json and aeneid-*.json: G. 3.459 (profuit), G. 3.474, G. 2.4/2.7/2.529
#   (Lenaee), G. 2.143 (Bacchi Massicus humor), G. 2.374 (silvestres uri), Ecl. 8.54 (electra), Ecl. 8.28 (timidi… dammae),
#   Aen. 6.555, 6.571 and 10.761 (Tisiphone; 'pallida Tisiphone… saevit' at 10.761).
# Advisory: none (see drafter-notes.md, which has a ready lede/more).

TITLE = "Pestis Norica"
TITLE_EN = "The Cattle Plague in Noricum — G. III.478–566"
PART = "The Cattle Plague in Noricum (G. III.478–566)"
ABOUT = ("Book III of the Georgics ends with a plague. Long ago, Virgil says, in the Alpine country of Noricum and round the Timavus, "
         "a sickness of the air blazed up in the heat of autumn, killed every kind of beast, tame and wild, and fouled the water and the "
         "pasture. Death came in stages: a burning thirst that shrivelled the body, then a fluid that dissolved the bones. Victims dropped "
         "at the altar before the knife fell, and the entrails of those already killed would neither burn nor give an omen. Calves died in "
         "the grass, dogs went mad, pigs choked; the racehorse wasted away, and wine poured down its throat, the one hope at first, drove "
         "the horses to tear their own flesh. A bull collapses at the plough, and the ploughman leads its yoke-mate away. At 525 Virgil "
         "asks what the ox's labour and plain living have earned it, and widens the picture to the whole land: no cows for Juno's "
         "procession, men dragging the hoes and wagons themselves, wolves and deer forgetting their habits, sea creatures washed ashore, "
         "snakes and birds dying, remedies doing harm, and the great healers Chiron and Melampus giving up. The Fury Tisiphone drives "
         "Sickness and Fear before her; the carcasses pile up in the stalls until men learn to bury them, and the hides and wool are "
         "useless, for anyone who wore the infected cloth broke out in sores. Virgil ends the book, as Lucretius ended his poem On the "
         "Nature of Things, with a plague. The text is divided into two of Perseus's sense sections, at lines 478 and 525.")

U = [
((481, 'tabo.'),
"Here once, from a sickness of the sky, a pitiable arose\nspell of weather, and with all autumn's heat grew white-hot,\nand the whole race over to death of the herds gave, the whole of wild beasts,\nand fouled the lakes, infected the fodder with rot.",
"It was here, long ago, that the air fell sick and brought on a season to be pitied: it glowed white-hot with the full heat of autumn, handed over to death every kind of farm beast and every kind of wild one, poisoned the lakes, and tainted the grazing with corruption.",
"The plague promised by 'Tum sciat' (474): 'Hic', 'here', is the Alpine country just named. 'morbo caeli' — 'through a sickness of the sky', ablative of cause: the air itself is diseased. 'miseranda… tempestas' — 'a pitiable season, spell of weather', framing a line-break; 'miseranda' is a gerundive, 'to be pitied'. 'coorta est' — perfect of the deponent 'coorior', 'arose'. 'incanduit' — perfect of 'incandesco', 'grew white-hot'. 'neci… dedit' — 'gave to death', 'neci' dative of 'nex'. 'genus omne… pecudum… omne ferarum' — the repeated 'omne' sets tame beside wild. 'tabo' — 'with rot', ablative of 'tabum'. Elisions: 'coorta est', 'totoque autumni', 'autumni incanduit'."),

((485, 'trahebat.'),
"Nor the road of death was single, but when fiery, through the veins\nall driven, thirst the wretched had drawn tight limbs,\nin turn there welled up a flowing liquid, and all into itself\nthe bones, little by little by the disease broken down, it drew.",
"Nor did death come by one road only: when a fiery thirst, driven through every vein, had shrivelled the poor limbs, a watery humour would well up in its turn and draw into itself all the bones, as the sickness broke them down bit by bit.",
"'Nec via mortis erat simplex' — 'nor was the way of death single': it came in two stages. 'ubi… adduxerat' — 'whenever (thirst) had drawn together', a pluperfect in a clause of repeated action, followed by the imperfects 'abundabat' and 'trahebat', 'would overflow, would draw'. 'ignea… sitis' — 'fiery thirst', framing; 'venis omnibus acta' — 'driven through all the veins', ablative of the way. 'rursus' — 'in turn'. 'fluidus liquor' — 'a flowing liquid'. 'minutatim' — 'little by little'. 'collapsa' — from 'collabor', 'fallen apart'. Elision: 'omniaque in'."),

((488, 'ministros.'),
"Often in the honour of the gods, in the midst, standing, a victim at the altar,\nwhile the woollen headband is put round with a snowy ribbon,\namong the hesitating fell dying attendants.",
"Often, in the very middle of a rite in the gods' honour, a victim standing at the altar, while the woollen band with its snow-white ribbon was being tied about its head, dropped down dying among the attendants before they had struck.",
"'Saepe… cecidit' — 'often (a victim) has fallen', a perfect of what has repeatedly happened. 'in honore deum medio' — 'in the middle of the gods' honour', the sacrifice; 'deum' is the old genitive plural, = 'deorum'. 'dum circumdatur' — 'while (it) is being put round', 'dum' with the present even in past narrative. 'lanea… infula' — nominative, the woollen band, subject of 'circumdatur'; 'nivea… vitta' — ablative, 'with a snowy ribbon' (the final a of 'nivea' is long). 'inter cunctantis… ministros' — 'among the attendants as they delayed', 'cunctantis' accusative plural in -is: they had not yet struck. 'moribunda' — 'dying'. Elisions: 'Saepe in', 'hostia ad'."),

((491, 'vates,'),
"Or if one with the iron had slaughtered beforehand the priest,\nfrom it neither, laid on them, do blaze the altars, the entrails,\nnor answers can, when consulted, give back the seer,",
"Or if the priest had managed to slaughter one with the knife before that, the altars will not blaze when its entrails are laid on them, and the seer, when he is consulted, can give no answer from them;",
"'si quam' — 'if any (victim)', 'quam' the indefinite after 'si', = 'aliquam'. 'ferro mactaverat' — 'had slain with the iron (knife)'. The print has no comma after 'sacerdos', where the 'si' clause ends and the main clause begins with 'inde'; the English supplies the pause. 'inde' — 'from it, as a result'. 'impositis… fibris' — ablative absolute, 'when the entrails had been laid on (the altar)'; 'fibrae' are properly the lobes of the liver, read for omens. 'responsa… reddere' — 'to give back answers'. 'consultus… vates' — 'the seer, when consulted'. The present tenses after a pluperfect make the scene vivid. Elision: 'neque impositis'."),

((493, 'harena.'),
"and scarcely, placed beneath, are stained with blood the knives,\nand the top with thin gore is darkened, the sand.",
"the knives held to the throat are hardly wet with blood, and only a little thin, watery gore darkens the surface of the sand.",
"'suppositi… cultri' — 'the knives placed beneath', held under the victim's throat. 'tinguntur' — 'are stained, dipped', from 'tinguo', the form Greenough prints (also spelt 'tingo'). The blood of a diseased beast is too scanty for a proper sacrifice. 'summa… harena' — 'the top of the sand', the sand strewn on the ground by the altar, with 'ieiuna sanie infuscatur' between. 'ieiuna' — 'hungry, meagre', here 'thin'; both its i's are consonants, so it is three syllables, ie-iu-na. 'sanies' — 'bloody matter, gore'. Elision: 'sanie infuscatur'."),

((495, 'reddunt;'),
"Hence in lush grass calves everywhere die\nand their sweet lives by full mangers give back;",
"From this, calves are dying all over the place in the rich grass, and breathing out the life that was dear to them beside mangers still full;",
"'Hinc' — 'from this', the plague; it is repeated at 496 to open the next clause (anaphora). 'laetis… in herbis' — 'in the glad (lush) grass', with 'vituli volgo moriuntur' between; 'volgo' — 'everywhere, commonly', Greenough's spelling of 'vulgo'. 'dulcis animas' — 'sweet lives', 'dulcis' accusative plural in -is. 'reddunt' — 'give back', 'yield up'. 'plena ad praesepia' — 'at full mangers': the pity is that they die with food in front of them, not of want. Elision: 'plena ad'."),

((497, 'obesis.'),
"hence on dogs, the gentle, madness comes, and shakes the ailing\na panting cough, the swine, and in the throats chokes swollen.",
"from this, madness comes upon the dogs that used to fawn on their masters, and a wheezing cough racks the sick pigs and throttles them, their throats swollen.",
"'hinc' — again 'from this', the second of the pair. 'canibus blandis' — 'to the fawning dogs', dative with 'venit'; 'blandus' is coaxing, friendly. 'rabies' — 'madness', the word that gives 'rabies'; it is three syllables, ra-bi-es. 'quatit aegros… sues' — 'shakes the sick pigs', with 'tussis anhela', 'panting cough', the subject; 'sues' is the accusative plural of 'sus', two syllables. 'faucibus angit obesis' — 'chokes (them) in their swollen throats', ablative of place; 'obesus' is literally 'fat', here 'swollen'. No elision."),

((500, 'ferit;'),
"Sinks, unlucky, his old pursuits and forgetful of grass,\nthe victor horse, and from the springs turns away, and with his hoof the earth\nrepeatedly strikes;",
"The horse that used to win his races wastes away, poor beast, with no thought now for his contests or for his grass; he turns from the springs and keeps striking the ground with his hoof;",
"'Labitur' — 'slips, sinks', here 'wastes away'. 'infelix' — 'unlucky, ill-fated'. 'studiorum atque… herbae' — genitives with 'immemor', 'forgetful of his pursuits and of the grass': the racing or warfare he was trained for. 'victor equus' — 'the victorious horse', held back to the start of the next line. 'fontis' — accusative plural in -is with 'avertitur', 'turns himself away from', a passive used in a middle sense. 'crebra' — neuter plural used as an adverb, 'again and again'. Elisions: 'studiorum atque', 'atque immemor', 'fontisque avertitur'."),

((502, 'resistit.'),
"drooping the ears; fitful in the same place\nthe sweat, and that one, for those about to die, cold; dry is\nthe hide, and to the touch, to the one handling it, hard it resists.",
"his ears hang down; a fitful sweat breaks out about them, and in those that are going to die it is cold; the hide is dry, and stiff to the touch, pushing back against the hand that strokes it.",
"Short clauses with 'sunt' and 'est' left out: 'demissae (sunt) aures' — 'his ears (are) lowered'. 'incertus ibidem sudor' — 'there (comes) a sweat, now on, now off'; 'ibidem' — 'in the same place', about the ears. 'et ille quidem… frigidus' — 'and that, too, cold', 'ille' picking up 'sudor'. 'morituris' — future participle, dative, 'for those that are going to die'. 'aret pellis' — 'the hide is dry'. 'ad tactum' — 'to the touch'; 'tractanti' — present participle, dative, 'to the one handling it'. 'dura resistit' — 'resists, hard'. Elision: 'demissae aures'."),

((503, 'diebus;'),
"These before the end in the first give signs days;",
"These are the signs they give in the first days, before the end;",
"'Haec… signa' — 'these signs', framing the line, with 'ante exitium', 'before death', between. 'primis… diebus' — ablative of time, 'in the first days' of the disease. The subject of 'dant', 'they give', is the sick horses. The line closes the first stage of the horse's illness; the next unit gives the later, worse one. Elision: 'ante exitium'."),

((507, 'tendunt,'),
"but if in its progress has begun to grow fierce the disease,\nthen indeed burning the eyes, and drawn from deep\nthe breath, at times with a groan heavy, and the lowest, with long\nflanks, with sobbing, they strain,",
"but if, as it goes on, the disease begins to turn savage, then indeed their eyes are on fire, their breath is dragged up from deep inside, at times weighed down with a groan, and they strain the bottom of their flanks with long, sobbing gasps;",
"'sin' — 'but if'. 'in processu' — 'in its course'. 'coepit' — perfect, 'has begun'; 'crudescere' — 'to grow raw, fierce', an inceptive verb in -sco. 'tum vero' — 'then indeed'. The verbs are left out: 'ardentes (sunt) oculi', 'the eyes (are) burning', and 'attractus (est)… spiritus', 'the breath (is) drawn'. 'ab alto' — 'from deep'. 'gemitu gravis' — 'heavy with a groan'. 'ima… ilia' — 'the lowest flanks', neuter plural, with 'longo… singultu', 'with long sobbing (gasping)', woven between. 'tendunt' — 'they strain'. Elisions: 'vero ardentes', 'oculi atque', 'atque attractus'."),

((508, 'lingua.'),
"goes from the nostrils black\nblood, and the beset throat presses a rough tongue.",
"black blood runs from the nostrils, and a roughened tongue presses on the choked throat.",
"'it' — 'goes', from 'eo', of blood flowing. 'naribus' — 'from (by way of) the nostrils', ablative. 'ater… sanguis' — 'black blood', across the line-break. 'obsessas fauces' — 'the beset, blocked throat', 'fauces' plural for one throat; 'obsessus' is a word for a besieged town. 'premit' — 'presses'; 'aspera lingua' — 'a rough tongue', the subject, standing last. This is the end of the horse's symptoms. No elision."),

((510, 'una;'),
"It helped, with a horn inserted, liquids to pour in,\nLenaean; this seemed the salvation for the dying, the only one;",
"It did help to pour in the juice of the wine-god through a horn pushed into the mouth; this seemed the one way of saving the dying;",
"'Profuit' — 'it has helped', an impersonal perfect with the infinitive 'infundere' as subject, as at 459 'profuit… avertere'. 'inserto… cornu' — ablative absolute, 'a horn having been put in', a drenching horn. 'latices… Lenaeos' — 'Lenaean liquids', wine, 'Lenaeus' being a title of Bacchus (G. 2.4, 2.7). 'ea' — 'that', feminine to agree with 'salus'. 'visa (est)' — 'seemed'. 'morientibus' — 'for the dying', dative. 'una' — 'only', 'sole'. No elision."),

((514, 'artus.'),
"soon was this very thing for ruin, and, revived by frenzies,\nthey burned, and they themselves, now close to a sick death, their own\n(gods, better things to the dutiful, and that delusion to enemies!)\nlimbs, torn apart, with bare teeth were mangling.",
"but soon this very thing proved fatal: given new strength by frenzy, they blazed with rage, and, already in the grip of a wretched death (may the gods keep kinder things for the god-fearing, and save that madness for our enemies!), they tore at their own limbs with bare teeth and ripped them apart.",
"'erat… exitio' — 'was for destruction', a predicative dative: 'proved fatal'. 'furiis refecti' — 'restored by frenzies'; the subject is still the horses. 'ardebant' — 'burned' with fever and rage. 'iam morte sub aegra' — 'now close upon a sick death', 'sub' with the ablative. Line 513 is the poet's own prayer, with the verb left out: 'di meliora (dent) piis' — 'may the gods (give) better things to the good', a set formula for warding off an evil; 'errorem… illum (dent) hostibus' — 'and that madness to our enemies'. 'ipsi suos… artus' — 'they themselves (tore) their own limbs'. 'discissos' — 'torn apart', proleptic: torn until they were in pieces. Elisions: 'ipsum exitio', 'erroremque hostibus'."),

((517, 'gemitus.'),
"But see, steaming under the hard ploughshare, a bull\ncollapses, and mixed with froth vomits from his mouth gore,\nand his last calls up groans.",
"And now, look: a bull, steam rising off him under the hard ploughshare, goes down, brings up a froth of gore from his mouth, and groans his last.",
"'Ecce autem' — 'but look', a sudden turn to something seen. 'duro… sub vomere' — 'under the hard ploughshare', i.e. at the plough, with 'fumans', 'steaming', between: he is at work when it strikes. 'concidit' — 'falls down', present (the perfect has the same form). 'mixtum spumis… cruorem' — 'gore mixed with foam', framing the clause; 'vomit' — 'vomits', a grim echo of 'vomere' in the line before. 'extremos… gemitus' — 'last groans'; 'ciet' — 'stirs, calls up', from 'cieo', two syllables. Elision: 'Ecce autem'."),

((519, 'aratra.'),
"Goes, gloomy, the ploughman,\nthe grieving unyoking, at his brother's death, steer,\nand in the middle of the work stuck fast leaves the ploughs.",
"Downcast, the ploughman goes off, taking the yoke from the other bullock, which is grieving for the death of its brother, and leaves the plough planted in the furrow with the work half done.",
"'It' — 'goes', from 'eo', standing first. 'tristis arator' — 'the gloomy ploughman'. 'maerentem… iuvencum' — 'the grieving young bullock', framing the line: the yoke-fellow of the dead bull. 'abiungens' — 'unyoking', present participle; the i is a consonant after the prefix 'ab-', so the word is three syllables. 'fraterna morte' — ablative of cause, 'at the brother's death', the partner of the yoke. 'opere in medio' — 'in the middle of the work'. 'defixa… aratra' — 'the plough(s) fixed fast', the poetic plural. Elisions: 'maerentem abiungens', 'atque opere', 'opere in'."),

((522, 'amnis;'),
"Not the shades of high groves, not soft can\nmeadows move his spirit, not, which over rocks rolling,\npurer than amber, the plain seeks, the river;",
"Nothing can stir his heart now: not the shade of the tall woods, not the soft meadows, not the river that tumbles over its rocks, clearer than amber, on its way down to the plain;",
"The stricken ox again, the one that has fallen at the plough. Three subjects, each with 'non' (anaphora): 'umbrae', 'prata', 'amnis'. 'movere animum' — 'to move his spirit'. 'qui… amnis' — 'the river which', the antecedent held inside its own clause, at the end; 'per saxa volutus' — 'rolling over rocks', a passive participle in a middle sense. 'purior electro' — 'purer than amber', ablative of comparison; 'electrum' is amber (as at Ecl. 8.54) or a pale alloy of gold and silver. 'campum petit' — 'heads for the plain'. Elision: 'umbrae altorum'."),

((524, 'cervix.'),
"but the lowest\nare loosened flanks, and the eyes a stupor weighs on, sluggish,\nand to the ground flows, with downward weight, the neck.",
"instead, his flanks go slack low down, a numbness bears on his dull eyes, and his neck slides down to the earth, sagging under its own weight.",
"'at' — 'but', against the pleasures of 520–522. 'ima… latera' — 'the lowest parts of the sides', across the line-break; 'solvuntur' — 'are loosened', go slack. 'oculos… inertis' — 'the sluggish, lifeless eyes', 'inertis' accusative plural in -is; 'stupor' — 'numbness'. 'urguet' — Greenough's spelling of 'urget', 'presses'; the u after g is a consonant, so it is two syllables. 'ad terramque' — '-que' on the first word after the preposition. 'devexo pondere' — 'with sinking weight'. 'fluit' — 'flows', droops. Elisions: 'latera atque', 'atque oculos'."),

((526, 'gravis?'),
"What use labour or good services? What, with the ploughshare, the lands\nto have turned over, heavy?",
"What good to him now are his toil and his faithful service? What has he gained by breaking up the stiff ground with the ploughshare?",
"A new section: the poet asks what the dead ox's life has earned it. 'Quid… iuvant?' — 'what do (they) help?', 'quid' the adverbial accusative, 'in what way'. 'benefacta' — 'good deeds, services'. 'Quid… invertisse (iuvat)' — 'what (does it help) to have turned over', a perfect infinitive as the subject of the verb understood. 'terras… gravis' — 'the heavy lands', 'gravis' accusative plural in -is, split by 'vomere… invertisse'. 'vomere' — ablative of instrument, 'with the share'. No elision."),

((527, 'repostae:'),
"And yet not the Massic of Bacchus\ngifts, not to them banquets did harm laid out:",
"And yet it was no Massic wine, no present from Bacchus, that did them harm, nor any feasts served up course on course:",
"'Atqui' — 'and yet'. 'Massica Bacchi / munera' — 'the Massic gifts of Bacchus', wine from Mount Massicus in Campania, famous for its vintages (G. 2.143 'Bacchi Massicus humor'). 'illis' — dative with 'nocuere', 'harmed them', the oxen. 'nocuere' = 'nocuerunt', the -ere perfect. 'epulae… repostae' — 'feasts laid out', 'repostae' a shortened form of 'repositae', of dishes set out again and again. Men's diseases, it is implied, come from rich food and drink; the oxen lived plainly and die all the same. No elision."),

((530, 'salubris.'),
"on leaves and the fare they feed of plain grass;\ntheir cups are springs clear, and, worked by running,\nrivers, nor their sleep breaks off care, wholesome.",
"they feed on leaves and a diet of plain grass; what they drink is clear spring water and rivers kept lively by their own running, and no worry breaks in on their sleep, which does them good.",
"'frondibus et victu… simplicis herbae' — 'on leaves and the fare of simple grass', ablatives with 'pascuntur', 'they feed (on)', a passive with middle sense. 'pocula' — 'cups', their drink. 'fontes liquidi' — 'clear springs'. 'exercita cursu / flumina' — 'rivers kept busy by their running', streams that never stand still. 'salubris' is best taken as accusative plural with 'somnos', 'health-giving sleep' (in form it could also be nominative with 'cura'). 'abrumpit' — 'breaks off'. Elision: 'liquidi atque'."),

((533, 'currus.'),
"At time no other they say in those regions\nwere sought for the rites cows of Juno, and by wild oxen\nunmatched drawn to the high shrines the carriages.",
"At that time and no other, they say, cows for Juno's rites had to be hunted for in that country and could not be found, and the carriages went up to her lofty temple drawn by wild oxen badly matched.",
"'Tempore non alio' — 'at no other time', i.e. then and only then. 'dicunt' — 'they say', with the accusative and infinitive, 'esse' left out: 'quaesitas (esse)… boves' — 'cows were sought', and by implication not found. 'ad sacra… Iunonis' — 'for the rites of Juno'. 'uris… imparibus' — 'by ill-matched wild oxen', ablative; 'urus' is the wild ox (G. 2.374 'silvestres uri'). The rite seems to have called for a pair of cows to draw the carriages; untamed and unequal beasts had to serve. 'ductos… currus' — 'the cars drawn'. 'donaria' — properly a temple's treasure-rooms, here the temple. Elision: 'alta ad'."),

((536, 'plaustra.'),
"Therefore with difficulty with hoes the earth they search, and with their very\nnails they bury the seed, and over the mountains high,\nwith straining neck, they drag creaking wagons.",
"So the men themselves grub at the soil with hoes, hard work as it is, press the seed in with their own fingernails, and haul the creaking wagons over the high hills with their necks straining.",
"'Ergo' — 'therefore': with no cattle, the farmers do the oxen's work. 'aegre' — 'with difficulty' (not 'sick'). 'rastris' — 'with hoes, mattocks'. 'rimantur' — 'search, rake over', deponent. 'ipsis / unguibus' — 'with their very nails', across the line. 'infodiunt fruges' — 'dig in the seed-grain'. 'montis… per altos' — 'over the high mountains', 'montis' accusative plural in -is. 'contenta cervice' — 'with straining neck', from 'contendo': they wear the yoke themselves. 'stridentia plaustra' — 'creaking wagons'. Elision: 'Ergo aegre'."),

((539, 'domat;'),
"Not the wolf ambushes tries out the sheepfolds around,\nnor round the flocks by night prowls; a keener him\ncare tames;",
"The wolf lays no traps around the sheepfolds and does not prowl round the flocks at night: a sharper worry keeps him tame;",
"'insidias explorat' — 'tries out ambushes'. 'ovilia circum' — 'around the sheepfolds', the preposition placed after its noun (anastrophe). 'nocturnus' — an adjective where English uses an adverb, 'by night'. 'gregibus… obambulat' — 'walks about round the flocks', 'gregibus' dative with the compound verb. 'acrior… cura' — 'a keener care', framing 'illum domat', 'tames him': he has his own sickness to think of. No elision."),

((540, 'vagantur.'),
"timid deer and stags quick to flee\nnow both among the dogs and around the houses wander.",
"timid deer and fleet-footed stags now roam among the hounds and about the houses.",
"'timidi dammae' — 'timid deer'; 'damma' is masculine here, as 'timidi' shows (so too at Ecl. 8.28 'timidi… dammae'). 'cervi… fugaces' — 'stags given to flight', the -que joining them to 'dammae'. 'interque canes et circum tecta' — 'both among the dogs and round the houses', '-que… et' for 'both… and', the '-que' fixed to the preposition. 'vagantur' — 'wander'. The wild animals lose their fear, as the wolf loses its fierceness. No elision."),

((543, 'phocae.'),
"Now of the sea boundless the offspring and the race all of swimmers\non the shore's edge, like shipwrecked bodies, the wave\nwashes out; unaccustomed flee into the rivers the seals.",
"Now the waves wash the offspring of the boundless sea, every kind of creature that swims, up on the edge of the shore like corpses from a wreck, and the seals, against all their habit, take refuge in the rivers.",
"The plague reaches the sea. 'maris immensi prolem' — 'the brood of the boundless sea'. 'genus omne natantum' — 'the whole race of swimmers', 'natantum' genitive plural of the participle 'natans'. 'litore in extremo' — 'on the edge of the shore'. 'ceu' — 'as, like', one syllable. 'fluctus' — nominative singular, the subject of 'proluit', 'washes out, flushes up'. 'insolitae' — 'unaccustomed', i.e. going where they never go. 'phocae' — 'seals', a Greek word. Elisions: 'prolem et', 'litore in'."),

((545, 'hydri.'),
"Perishes too, in its winding, in vain protected, hiding-places,\nthe viper, and, stunned, with scales standing on end, the water-snakes.",
"The viper dies too, for all the shelter of its twisting holes, and so do the water-snakes, dazed, their scales standing on end.",
"'Interit' — 'perishes', singular, agreeing with the nearer subject 'vipera' though 'hydri' is joined to it. 'et' — 'also'. 'curvis… latebris' — 'in its winding hiding-places', with 'frustra defensa', 'defended in vain', between. 'attoniti' — 'thunderstruck, dazed'. 'squamis adstantibus' — ablative absolute, 'with scales standing up'; 'adstantibus' is Greenough's spelling of 'astantibus'. 'hydri' — 'water-snakes', a Greek word. Elision: 'vipera et'."),

((547, 'relinquunt.'),
"To the birds themselves is the air not kind, and they\nheadlong, high under the cloud, their life leave.",
"Even to the birds the air is no friend; they leave their lives behind high up under the clouds and fall headlong.",
"'Ipsis… avibus' — 'to the birds themselves', dative with 'aequus', 'fair, kindly'; they live in the air that has become diseased (478 'morbo caeli'). 'aer' — two syllables, a-er, from the Greek. 'illae' — 'they', the birds. 'praecipites' — 'headlong', an adjective used of how they fall. 'alta… sub nube' — 'beneath a high cloud', with 'vitam' between. 'vitam relinquunt' — 'leave their life'. No elision."),

((550, 'Melampus.'),
"Besides, now neither to be changed the fodder matters,\nand the sought-out do harm, arts; have given up the masters,\nPhilyra's son Chiron and Amythaon's Melampus.",
"Besides, it is no use now to change the fodder, and the cures people go looking for only do harm; the masters of healing have given up, Chiron, born of Philyra, and Melampus, Amythaon's son.",
"The print has 'artes nocent quaesitaeque', a transposition no hexameter fits, for 'quaesitaeque nocent artes', corrected here. 'nec… refert' — 'nor does it matter', the impersonal 'refert' with long re- (from 'res'), with the passive infinitive 'mutari'. The print has no mark after 'refert'; none is needed, since the '-que' of 'quaesitaeque' joins the clauses; the English adds a comma. 'quaesitae… artes' — 'skills sought out', the remedies. 'cessere' = 'cesserunt', 'have given way'. 'Phillyrides' — Greek patronymic, 'son of Philyra'; Greenough's double the literal line makes the first syllable long. Chiron, the wise centaur, and Melampus, a seer, were the great healers of legend; 'Amythaonius' — 'son of Amythaon', an adjective. No elision."),

((553, 'effert:'),
"Rages, and into the light, from Stygian let out darkness,\npale Tisiphone Sicknesses drives before her, and Fear,\nand day by day her greedy, rising, head higher lifts:",
"Released from the black of the Styx into the light of day, pale Tisiphone storms abroad, herding the Sicknesses and Fear in front of her, and lifts her hungry head higher with every day that passes:",
"'Saevit' — 'rages', with 'agit' and 'effert' as further verbs, 'et' joining the first two. 'in lucem Stygiis emissa tenebris' — 'sent out from the darkness of the Styx into the light', 'Stygiis… tenebris' ablative of separation. 'pallida Tisiphone' — one of the Furies, as at Aen. 6.555 and 6.571; the same words, with 'saevit', recur at Aen. 10.761. Greenough prints 'Morbos' and 'Metum' with capitals as persons: Sicknesses and Fear, driven ahead of her like a herd ('agit' is the drover's word). 'inque dies' — 'day by day'. 'avidum… caput' — 'her greedy head', framing. 'surgens' — 'rising'. No elision."),

((555, 'supini:'),
"With the bleating of the flocks and frequent lowings the rivers\nand the drying sound, banks, and the hills sloping:",
"the rivers, their drying banks and the gently sloping hills ring with the bleating of the flocks and the constant lowing of the herds:",
"'Balatu… et crebris mugitibus' — 'with the bleating and the frequent lowings', ablatives of cause: the sounds of the sick animals. 'sonant' — 'resound', with three subjects, 'amnes', 'ripae' and 'colles'. 'arentes' — 'drying up', with 'ripae', the plague's heat. 'supini' — 'lying back', sloping gently. The print sets a colon before a capital here and at 553 'effert: Balatu', as Greenough sometimes does; each colon leads on to what follows. Elision: 'pecorum et'."),

((558, 'discunt.'),
"And now in droves she deals slaughter, and heaps up in the very\nstalls, with foul melting gore, the carcasses,\nuntil with earth to cover and in pits to hide them they learn.",
"And now she is killing them by the herd, piling up the carcasses inside the stalls themselves, coming apart in their own filthy decay, until people find out that they must bury them under soil and hide them in trenches.",
"'Iamque' — 'and now'. The subject is still Tisiphone. 'catervatim' — 'in troops, by the herd'. 'dat stragem' — 'makes a slaughter'. 'aggerat' — 'heaps up', from 'agger', a mound. 'ipsis / in stabulis' — 'in the very stalls'. 'turpi… tabo' — 'with foul rot', ablative, framing 'dilapsa cadavera', 'the dissolving carcasses'; 'dilapsa' from 'dilabor', 'fall apart'. 'donec… discunt' — 'until they learn'; the subject is now the people. 'humo' — 'with earth'; 'foveis' — 'in pits'. Elisions: 'stragem atque', 'atque aggerat', 'tegere ac'."),

((560, 'flamma;'),
"For neither was there of the hides use, nor the flesh anyone\neither with waters to cleanse can or to overcome with flame;",
"For the hides were good for nothing, and no one could make the flesh clean by washing it in water, or get the better of it with fire;",
"'Nam' — 'for': why they had to bury the bodies. 'erat… usus' — 'there was use', with the dative 'coriis', 'for the hides'. 'neque… nec' — 'neither… nor'. 'viscera' — 'flesh', the whole body under the hide, not only the inner organs. 'aut… aut' — 'either… or'. 'undis abolere' — 'to purge with waters', by boiling or washing; 'vincere flamma' — 'to overcome with flame', by roasting or burning. The past 'erat' and the present 'potest' sit side by side. Elision: 'neque erat'."),

((562, 'putris;'),
"not to shear even, by disease and filth eaten through,\nthe fleeces, nor the cloth can they touch, rotten;",
"they could not even shear the fleeces, eaten through by sickness and filth, or lay a hand on the cloth woven from them, for it was rotten;",
"'ne… quidem' — 'not even', round the word it stresses, 'tondere', 'to shear'. 'morbo inluvieque peresa' — 'eaten through by disease and filth', 'peresa' from 'peredo'; 'inluvies' is Greenough's spelling of 'illuvies', 'dirt'. 'vellera' — 'fleeces', held over to the next line. 'telas… putris' — 'the rotten webs', 'putris' accusative plural in -is, cloth already woven from the wool. 'possunt' — 'they can', the people. Elision: 'morbo inluvieque'."),

((566, 'edebat.'),
"but indeed, if anyone had tried on the hateful garments,\nburning blisters and a filthy over the stinking sweat\nlimbs followed, and, not long then for him waiting\ntime, the infected limbs the sacred fire was eating.",
"Worse still, if anyone had so much as tried on the hated clothes, burning blisters and a filthy sweat would break out over his reeking limbs, and he did not have long to wait before the disease they call the holy fire was eating away the limbs it had touched.",
"'verum etiam' — 'but even, indeed'. 'temptarat' = 'temptaverat', 'had tried (on)'. 'invisos… amictus' — 'the hated garments', framing. 'papulae' — 'blisters, pustules'. 'olentia… membra' — 'the stinking limbs', across the line, object of 'sequebatur', 'followed (over)', singular with two subjects, agreeing with the nearer, 'sudor'. 'nec longo deinde moranti / tempore' — 'and then for him, waiting no long time', 'moranti' a participle in the dative; 'deinde' is two syllables. 'contactos' — 'infected'. 'sacer ignis' — 'the holy (or accursed) fire', a name for an inflamed, spreading disease of the skin. The book ends here. Elisions: 'verum etiam', 'etiam invisos', 'papulae atque', 'atque immundus'."),
]
