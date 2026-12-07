# Draft for virgil-016 (Georgics II.1-108): each unit names where it ENDS (line, closing text); t is cut from the source by make_units.py.
# Paragraphs: Perseus's sense sections begin at 1, 9, 35, 47, 73 and 83; each starts a unit at the head of its line, and no unit crosses one.
# No speakers, no speech marks: the call to Bacchus (4-8) and the address to Maecenas (39-46) are the poet's own voice, not quoted
# speeches; the vines addressed at 95-96 and 101-102 likewise. No i carries a prefix or quotation marks.
# Cuts: 4-8 kept whole (5 lines) so that the parenthesis between the dashes (4 'Lenaee—' ... 6 'labris—') stays inside one unit with
# the call it interrupts. 9 is a one-line unit ('creandis.'), 22 likewise ('usus.'), 73 likewise ('simplex.'). 35-38 cut at 37 'terrae.'
# (the next unit starts mid-line at 'Iuvat'). 42-46 cut at 44 'vox;' and 45 'terrae;' (44-45 runs 'ades et ... oram. / In manibus terrae;'
# as one unit, two short clauses of the voyage figure). 47-52 cut at 49 'subest.'. 74-77 cut at 76 'sinus:'. 78-82 cut at 80
# 'inmittuntur:'. 83-88 is one sentence with commas only: cut at the comma after 'cyparissis,' (84), leaving 85-88 (four lines).
# 91-96 cut at the comma after 'illae,' (92) and at 96 'Rhaetica?' (the half-line 'Nec cellis ideo contende Falernis.' is its own unit).
# Every unit ends at a mark in the print; none is longer than five lines.
# Print issues (t kept as printed in every case):
#   9-10 'creandis. namque' -- lower-case 'namque' after a full stop: Greenough's habit (as 'cometae. ergo', G. 1.488-489), not a
#     misprint; the 10 note says so.
#   86 'amara pausia baca' ends the line with no mark, where many texts have a comma before 'pomaque'; not a unit boundary and the
#     sense is clear, so nothing is said in the note. (Minor; reported for completeness.)
#   No genuine misprints found in 1-108 (no README 5b correction made).
# Readings that differ from many modern texts but are Greenough's, not misprints (kept, noted where the sense needs it):
#   22 'Sunt aliae, quas' (feminine; many editions 'alii, quos', agreeing with 'modos' 20) -- the 22 note says so, hedged.
#   69 'et fetu' (some texts 'ex fetu'); 81 'exsilit' (many editions 'exiit') -- the 82 note mentions it; 97 'Amineae' (often
#   'Aminneae') -- the 98 note mentions it; 12 'genestae' (= 'genistae').
# Not misprints (the edition's spellings): 'inpune' (32), 'inpendendus' (61), 'inponere' (73), 'inmittuntur' (80), 'conprendere' (104),
#   'preciae' (95), 'genestae' (12), 'arbos' (57, 66, 81, old nominative); -is accusative plurals 'artis' (52), 'turpis' (60),
#   'valentis' (70), 'tenuis' (75). 'sterilis' (53) is nominative singular, not an -is accusative.
# Scansion (for the reviewer and scan-fixes.json; not drafted here -- every line was run through the scanner and checked by hand):
#   69 (UNRESOLVED): hypermetric. in-se-ri | tur ve | r(o) et fe | tu nu-ci | s ar-bu-tu | s hor-ri + d(a): the final -a of 'horrida' is
#     elided into the 'et' that opens 70 (D S S D D + 6th foot 'hor-ri'). 'vero et' elided. The 69-70 note says so.
#   5 (flagged COSTLY 2.8): mu-ne-ri | bus ti-bi | pam-pi-ne | o gra-vi | dus au | tum-no (D D D D S S): the -us of 'gravidus' has to count
#     long before the vowel of 'autumno' -- apparently lengthening on the beat (in arsis) in the fifth foot. The scanner's fit is this
#     one; it is unusual, so please confirm. 'pampineo' four syllables (no synizesis: with it the line does not scan).
#   71 (not flagged, cost 0.8): cas-ta-ne | ae fa | gus or | nus qu(e) in | ca-nu-it | al-bo: the -us of 'fagus' counts long at the
#     third-foot caesura (lengthening in arsis). Scanner agrees; the 71 note says so.
#   86 (NOT flagged; scanner wrong): hiatus at 'radii et', the long i of nominative plural 'radiī' kept long in the arsis of the third
#     foot; 'amara ... baca' ablative (long final a's): or-chă-dĕ | s et ră-dĭ | ī ĕ(t) ă | mā-rā | pau-sĭ-ă | bā-cā (D D D S D S, 16 syll.).
#     The scanner elided 'radii' and made 'amara' a- long, ma- short. Elision at 'radii et' leaves two shorts where a long is needed.
#     The 85-88 note mentions the hiatus.
#   16 (NOT flagged; scanner wrong): 'Grais' is two long syllables (Grā-īs), 'habitae' three: aes-cu-lus | at-qu(e) ha-bi | tae Grā |
#     īs ō | rā-cu-la | quer-cus (D D S S D S). The scanner split 'habitae' into four (ta-e) and made 'Gra' short.
#   56 (NOT flagged; scanner wrong quantities): 'ădĭmunt', 'fētūs' (acc. pl.), 'ūrunt': cres-cen | ti-qu(e) ă-dĭ | munt fē | tūs ū |
#     runt-quĕ fĕ | ren-tem (S D S S D S). The scanner had a-, di- long and -tus, u- short.
#   101 (NOT flagged; scanner wrong): Non ĕ-gŏ | tē Dīs | ēt men | sīs ac | cep-tă sĕ | cun-dis (D S S S D S). The scanner made e- of 'ego'
#     long and 'te', 'Dis' short. 'Dis' = 'deis', one long syllable.
#   108 (NOT flagged; scanner wrong): 'Ionii' four syllables with vowel I- (Ī-ŏ-nĭ-ī), 'nosse' final e short, 'quot' short before the
#     vowel: nos-sĕ quŏ | t Ī-ŏ-nĭ | ī vĕ-nĭ | ant ad | li-tŏ-ră | fluc-tus (D D D S D S, 16 syll.). The scanner read 'Io-' as consonantal
#     i + o (as in 'Iovi', 15, where that is right).
#   97 (NOT flagged; scanner suspect): the scanner made 'et' long before the vowel of 'Amineae', which cannot be right. Best fit I find:
#     sun-t ĕ-t Ă | mī-nē | ae vī | tēs fir | mis-sĭ-mă | vī-na (D S S S D S), with 'Amineae' read Ă-mī-nē-ae (Greek -αῖος, and the
#     doubled n of the spelling 'Aminneae' making the second syllable long). Please check; the note makes no quantity claim.
#   67, 93 (flagged COSTLY 2.0): the scanner's fits are right: 'Chāŏnĭī', 'etiam' elided before 'ardua'; 93 'Psithia' elided before
#     'utilior', 'tenuis' three syllables, 'Lageos' La-ge-os.
#   Also checked (right): 15 'Iovi' with consonantal I; 19 'subicit' (sub- long, consonantal i); 32-33 'alterius' with short i;
#     38 'olea' ablative with long a; 44 'ferrea' three syllables; 79 'deinde' two syllables; 88 'Crustumiis', 'Syriis' four and three
#     syllables, no synizesis; 90 'Methymnaeo' Mē-; 102 'Rhodia' elided before 'et'; 107 'Eurus' Eu- one long syllable.
#   No other hiatus. Elisions are listed in each note.
# House renderings: no row of the conventions table falls in 1-108. New renderings are in new-renderings.md, each built from the Latin
# and checked against memory of familiar versions for echo; avoided phrasings are listed there.
# Identifications hedged in the notes: siler (12), aesculus (16), lotus (84), orchades/radii/pausia (86), volema (88), Lageos (93),
# preciae (95), Amineae (97), Argitis (99). Attributions kept to what the public-domain references support: Iliad 2.489 and Aen.
# 6.625-627 for the hundred tongues; Odyssey 9 for Ismarian wine (Maron); Odyssey 7 for Alcinous's orchard; Dodona's oak.
# Advisory: NONE. Farming, grafting and wine; nothing in claude/content-advisory.md applies.
TITLE = "Arborum natura. Genera vitium"
TITLE_EN = "Trees, Grafting and the Kinds of Vine — G. II.1–108"
PART = "Trees, Grafting and the Kinds of Vine (G. II.1–108)"
ABOUT = ("Book II of the Georgics is about trees, above all the vine and the olive. It opens by calling Bacchus, god of the vine, to come "
         "and tread the new grape-juice with the poet. Then Virgil sets out how trees come into being. Nature has three ways: some spring "
         "up of their own accord, some grow from seed, and some send up suckers from the root. Experience has found others: planting "
         "suckers, stakes and cuttings, layering, and grafting, by which one tree can be made to bear another's fruit. "
         "He calls on farmers to learn the right care for each kind, and on his patron Maecenas to join him on the voyage of the poem, "
         "though he will keep close to the shore and not try to tell everything. Wild trees, he goes on, come up strong but barren, and "
         "can be tamed by grafting and transplanting; trees from seed grow slowly and lose their quality; each kind has its best method. "
         "He describes the two ways of grafting, budding and cleft-grafting, after which the tree gazes at leaves and fruit that came "
         "from another tree. The part ends with a catalogue of kinds, elms, willows, olives, pears and above all vines, from Lesbos, "
         "Thasos, Egypt, the Alps, Campania and the Greek islands, which, the poet says, would be as hopeless to count as the grains of "
         "sand in the Libyan desert or the waves breaking on the Ionian shore. "
         "The text is divided into six of Perseus's sense sections, at lines 1, 9, 35, 47, 73 and 83.")

U = [
((3,"olivae."),
"So far, of the ploughlands the tilling and the stars of the sky;\nnow you, Bacchus, I shall sing, and also, along with you, the woodland\nsaplings and the offspring of the slowly growing olive.",
"Up to now my song has been the tilling of the fields and the stars in the sky. Now, Bacchus, I will sing of you, and along with you of the young trees of the woods, and of the olive's offspring, so long in growing.",
"The opening of Book II, which turns from crops (Book I) to trees, above all the vine and the olive. 'Hactenus' — 'thus far', summing up Book I, with a verb such as 'cecini', 'I have sung', left out. 'arvorum cultus' — 'the tilling of the ploughlands'; 'sidera caeli' — the stars by which the farmer times his work. 'Bacche' — vocative: the god stands for the vine. 'nec non' — 'and also' (two negatives make a positive). 'silvestria… virgulta' — 'woodland saplings', the wild trees, split by 'tecum' and the line-end. 'prolem… olivae' — 'the offspring of the olive', its young trees; 'tarde crescentis' — 'slowly growing'. Elision: 'virgulta et'."),
((8,"cothurnis."),
"Here, father O Lenaeus—with your here all things are full\ngifts; for you, with a vine-leafed laden autumn,\nblooms the field, foams in full the vintage vats—\nhere, father O Lenaeus, come, and, bared, in the must\nnew dip with me, the boots torn off, the shins.",
"Come here, father of the wine-press — here everything is brimming with your gifts; for you the field is in flower, heavy with an autumn of vine-leaves, and the vintage froths in vats filled to the lip — come here, father of the wine-press, pull off your boots, and plunge your bare legs with me into the new juice of the grape.",
"'Lenaee' — vocative of 'Lenaeus', a title of Bacchus from the Greek 'lēnos', 'wine-press'. 'Huc… veni' — 'come here': the call is broken off by the parenthesis between the dashes (4–6) and taken up again word for word in 7. 'hic omnia plena' — 'all here (is) full', 'sunt' left out. 'pampineo… autumno' — ablative with 'gravidus', 'heavy with a vine-leaf autumn'. 'musto… novo' — 'new must', grape-juice trodden out by foot. 'nudata… crura' — 'bared shins', object of 'tingue'; 'direptis… cothurnis' — ablative absolute, 'the boots torn off', the cothurnus being a high laced boot that Bacchus wears. Scansion: the metre counts the -us of 'gravidus' long, on the beat of the fifth foot."),
((9,"creandis."),
"In the first place, for trees to be produced, varied is nature.",
"First of all, nature has more than one way of bringing trees into being.",
"A new section: how trees come into being. 'Principio' — 'in the first place'. 'arboribus… creandis' — dative of the gerundive, 'for trees being produced', i.e. in producing trees. 'varia est natura' — 'nature is varied': it makes trees in different ways. Virgil first lists nature's own ways (10–21), then the ways men have found by experience (22–34). Elisions: 'Principio arboribus', 'varia est' (read 'varia'st')."),
((13,"salicta;"),
"For some, no men compelling, of themselves,\nof their own accord, come, and the plains and the rivers far and wide,\nthe winding, occupy, like the soft siler and the pliant brooms,\nthe poplar, and, with grey-green whitening foliage, the willow-beds;",
"for some trees come of their own accord, with no human being forcing them, and spread far and wide over the plains and along the winding rivers: the soft siler, for instance, and the bending broom, the poplar, and the willow-thickets that show white with their blue-grey leaves;",
"The print has a full stop before a small 'namque': Greenough's habit, not a misprint. 'aliae' — 'some (trees)', 'arbores' understood; 'pars' in 14 answers it. 'nullis hominum cogentibus' — ablative absolute, 'with no men forcing (them)'. 'ipsae / sponte sua' — 'by themselves, of their own accord'. 'flumina… curva' — 'the winding rivers', split across the line. 'siler' — a waterside shrub, probably a kind of willow or osier; the identification is uncertain. 'genestae' — Greenough's spelling of 'genistae', 'broom'. 'glauca… fronde' — 'with blue-grey foliage'; 'canentia' — 'showing white', as willow leaves do underneath. 'salicta' — 'willow-beds'. Elisions: 'namque aliae', 'camposque et'."),
((16,"quercus."),
"some, on the other hand, rise from seed laid down, like the tall\nchestnuts, and, of the woods, which for Jupiter in greatest leaf stands,\nthe aesculus, and, held by the Greeks to be oracles, the oaks.",
"others grow up from seed that has been set in the ground, like the tall chestnuts, and the aesculus, the greatest tree of the woods, which spreads its leaves for Jupiter, and the oaks that the Greeks counted as oracles.",
"'pars… surgunt' — 'a part (of them) rise': 'pars', a collective singular, takes a plural verb. 'posito… de semine' — 'from seed laid down'. 'nemorum… quae maxima frondet / aesculus' — 'the aesculus, which is in leaf greatest of the woods', the largest forest tree; it was an oak sacred to Jupiter ('Iovi', dative), perhaps the Italian oak, though the exact tree is uncertain. 'habitae Grais oracula' — 'held by the Greeks (to be) oracles', 'Grais' (two long syllables, Grāīs) a dative of agent: at Dodona in Epirus the will of Zeus was read in the rustling of a sacred oak. Elisions: 'semine, ut', 'atque habitae'."),
((19,"umbra."),
"Sprouts from the root for others a very dense wood,\nas for cherries and elms; even the Parnassian laurel,\nsmall, under the huge of its mother lifts itself up shade.",
"Others have a crowded growth of shoots springing up from the root, as cherries and elms do; even the laurel of Parnassus, while it is still small, raises itself up under the enormous shade of its mother.",
"'Pullulat' — 'sprouts', of suckers. 'aliis' — dative of reference, 'for others'. 'densissima silva' — 'a very thick wood' of shoots. 'ut cerasis ulmisque' — 'as (it does) for cherries and elms'. 'Parnasia laurus' — the laurel of Parnassus, the mountain of Apollo and the Muses above Delphi; the laurel is Apollo's tree, and 'laurus', like most tree-names, is feminine. 'parva' — 'while small'. 'se subicit' — 'lifts itself up from below'. 'ingenti… umbra' — 'under the huge shade', split by 'matris'. Elisions: 'radice aliis', 'ulmisque; etiam'."),
((21,"sacrorum."),
"These nature, the ways, first gave; by these the race, all,\nof woods and of shrubs grows green, and of groves sacred.",
"These are the methods nature laid down at the start; by them every sort of forest tree and bush and holy grove keeps its green.",
"'Hos… modos' — 'these ways', the three just named: springing up unsown, growing from seed, and sending up suckers. 'primum' — 'first', before human skill added others. 'his' — ablative, 'by these (ways)'. 'genus omne / silvarum fruticumque… nemorumque sacrorum' — 'the whole kind of woods and shrubs and sacred groves'. 'viret' — 'is green', i.e. flourishes; it stands between the genitives it governs through 'genus'."),
((22,"usus."),
"There are others, which itself by the way for itself has found experience.",
"There are other ways, which practice has worked out for itself as it went along.",
"'aliae… quas' — feminine in Greenough's text, 'other (ways)', as if a word like 'viae' were understood; many editions read 'alii… quos', agreeing with 'modos' (20). The sense is the same: Virgil turns to the methods men have found. 'ipse… usus' — 'experience itself', subject of 'repperit', split across the line. 'via' — ablative, 'by method', or 'along the way'. 'sibi' — 'for itself'."),
((25,"vallos;"),
"This one, suckers from the tender cutting off body of the mothers,\nhas set them in trenches; this one stumps buries in the field,\nboth four-split stakes and, with sharpened wood, poles;",
"One man cuts suckers away from the soft body of the parent trees and lays them in trenches; another buries stumps in the field, stakes split four ways at the foot, and poles with their wood sharpened to a point;",
"'Hic… hic' — 'this man… that man', 'one… another'. 'plantas' — 'suckers', young shoots from the root. 'tenero… de corpore matrum' — 'from the tender body of the mothers', the parent trees. 'deposuit… obruit' — perfects of what is regularly done (the gnomic perfect). 'sulcis' — 'in trenches'. 'stirpes' — 'stocks, stumps' with the root attached. 'quadrifidas… sudes' — 'stakes split crosswise' into four at the lower end; 'acuto robore vallos' — 'poles of sharpened wood', ablative of description. All these are planted to take root. Elision: 'tenero abscindens'."),
((27,"terra;"),
"and of the woods others the pressed-down of the layer arches\nawait, and living in their own slips earth;",
"some forest trees wait for the bent-down arch of the layer, and for slips set in the ground while still alive in their own soil;",
"'aliae' — 'others', with 'silvarum', 'of the woods'. 'pressos propaginis arcus' — 'the pressed-down arches of the layer': in layering, a branch is bent down in an arch and pegged into the earth to root while still joined to its parent, then cut free. 'exspectant' — 'wait for', i.e. need. 'viva… plantaria' — 'living slips', young plants; 'sua… terra' — ablative, 'in their own soil', probably the soil they grew in, though the phrase is variously explained. No elision."),
((29,"cacumen."),
"nothing of a root need others, and the topmost the pruner\ndoes not hesitate, to the earth giving it back, to entrust, tip.",
"others need no root at all, and the pruner thinks nothing of taking the very tip of the tree and handing it back to the earth to look after.",
"'nil radicis' — 'nothing of a root', partitive genitive; 'egent' — 'need'. 'summum… cacumen' — 'the topmost tip', a cutting from the top of the tree; the two words open and close the clause across the line-end. 'putator' — 'the pruner'. 'haud dubitat… mandare' — 'does not hesitate to entrust'. 'terrae referens' — 'giving it back to the earth', as though restoring what came from it. This is planting by cuttings."),
((31,"ligno."),
"Nay even, the trunks cut up—wonderful to say—\nis pushed out from the dry a root, olive, wood.",
"More than that, when the trunk is sawn into lengths — hard as it is to believe — a root of olive comes pushing out of the dry wood.",
"'Quin et' — 'nay even, what is more'. 'caudicibus sectis' — ablative absolute, 'when the trunks have been cut up' into billets. 'mirabile dictu' — 'wonderful to say', with the supine in -u (ablative of respect), set off between dashes in the print. 'truditur' — 'is thrust out'. 'radix oleagina' — 'an olive root'; 'e sicco… ligno' — 'from the dry wood', framing the line. A billet of olive wood, apparently dead, will put out roots when planted."),
((34,"corna."),
"And often of one tree the branches without harm we see\nturn into those of another, and, changed, grafted apples\nbear the pear, and on plums the stony redden cornels.",
"And often we see the boughs of one tree turn, without any harm, into those of another: the pear is transformed and bears the apples grafted onto it, and stony cornel-berries ripen red on plum-trees.",
"Grafting. 'alterius… alterius' — 'of one (tree)… of another'; 'alterius' has a short i, as often in verse. 'inpune' — Greenough's spelling of 'impune', 'without harm'. 'vertere' — intransitive, 'turn'. 'mutatam… pirum' — 'the pear-tree, transformed'; 'pirus', the tree, is feminine. 'insita mala' — 'grafted apples', object of 'ferre'. 'prunis' — 'on plum-trees'. 'lapidosa… corna' — 'stony cornels', the cherry-like fruit of the cornel, with a hard stone; 'rubescere' — 'grow red'. Elisions: 'saepe alterius', 'vertere in', 'mutatamque insita', 'pirum et'."),
((37,"terrae."),
"Therefore come, O, the proper ones, kind by kind, learn, the ways of tending,\nfarmers, and fruits wild soften by tilling,\nand let not idle lie the lands.",
"So come, farmers, learn the care that is right for each kind of tree, one kind at a time; tame wild fruit by cultivating it, and do not leave any ground lying lazy.",
"A new section: the farmer's task, and an appeal to Maecenas. 'agite o… agricolae' — 'come, O farmers'; 'agite', an imperative, is used as an exclamation, 'come on'. 'proprios… cultus' — 'the proper ways of tending', the treatment suited to each tree; 'generatim' — 'kind by kind'. 'fructus… feros' — 'wild fruits'; 'mollite colendo' — 'soften by cultivating', the ablative of the gerund. 'neu… iaceant' — 'and let (the lands) not lie', a negative command in the subjunctive after the imperatives. 'segnes' — 'idle, sluggish'. Elisions: 'Quare agite', 'agite o' (read 'Quar' agit' o')."),
((38,"Taburnum."),
"It pleases Ismarus with Bacchus\nto plant all over, and with olive great to clothe Taburnus.",
"It is a fine thing to set Ismarus thick with vines and to dress great Taburnus in olive.",
"'Iuvat' — 'it delights, it does good', with the infinitives 'conserere' and 'vestire'. 'Ismara' — neuter plural, Mount Ismarus in Thrace, famous for its wine: in the Odyssey (Book 9) the strong wine Odysseus takes to the Cyclops came from Maron of Ismarus. 'Baccho' — ablative, 'with Bacchus', the god's name standing for the vine; 'conserere' — 'to plant all over'. 'olea' — ablative, 'with olive'. 'Taburnum' — Mount Taburnus in Samnium, in Italy: one mountain abroad and one at home. Elisions: 'conserere atque', 'atque olea'."),
((41,"patenti;"),
"And you, be present, and the begun with me run through labour,\nO glory, O of fame deservedly the greatest part of ours,\nMaecenas, and to the sea, flying, give sails, the open one;",
"And you, Maecenas, stand by me and run with me through the task I have begun — you who are my pride, you to whom by right most of whatever name I make belongs — and spread your sails as you speed out over the open sea;",
"'Tuque ades' — 'and you, be at hand', 'ades' imperative of 'adsum', as a god is asked to be present; the 'you' is Maecenas, named in 41. 'inceptum… laborem' — 'the labour begun', the poem; 'una decurre' — 'run through together (with me)', a figure from racing. 'O decus' — 'O (my) glory, my ornament'. 'famae… pars maxima nostrae' — 'the greatest part of my fame', 'nostrae' the poet's 'our' for 'my'; 'merito' — 'deservedly'. 'pelago… patenti' — dative, 'to the open sea'; 'da vela' — 'give (your) sails (to the wind)': the poem is now a voyage. Elisions: 'Tuque ades', 'inceptumque una'."),
((44,"vox;"),
"Not I all things in my to embrace verses wish,\nnot, if to me tongues a hundred were and mouths a hundred,\nan iron voice;",
"I do not hope to take in everything in my verses, no, not if I were given tongues by the hundred and as many mouths, and a voice forged out of iron;",
"'cuncta… amplecti' — 'to embrace everything', to cover the whole subject; 'non… opto' — 'I do not wish'. 'mihi si… sint' — 'if I should have', present subjunctive in a less vivid condition, with the dative of possession ('sunt mihi', 'I have'); 'si' stands after 'mihi'. 'linguae centum… oraque centum, / ferrea vox' — 'a hundred tongues and a hundred mouths, a voice of iron', the epic poet's plea when a list is too long to tell: Homer has a version of it before the Catalogue of Ships (Iliad 2.489), and Virgil uses these words again at Aeneid 6.625–627. The thought to complete is 'I could not tell it all'."),
((45,"terrae;"),
"be present, and of the nearest skirt shore the edge.\nIn hand the lands;",
"Stay beside me and keep in along the rim of the nearest coast: land is within arm's reach;",
"'ades' — 'be with me' again, picking up 39. 'lege' — imperative of 'lego' in its sailor's sense, 'coast along, skirt'. 'primi… litoris oram' — 'the edge of the nearest shore': the poet will not sail out into the whole subject, but keep close in. 'In manibus terrae' — 'the lands (are) in our hands', i.e. near enough to touch, 'sunt' left out; the voyage figure continues."),
((46,"tenebo."),
"not here you with a song invented\nand through windings and long preambles shall I hold.",
"I will not keep you here with a made-up song, with roundabout turns and lengthy openings.",
"'non… tenebo' — 'I will not detain'. 'carmine ficto' — 'with invented song', fable rather than useful teaching. 'per ambages' — 'by roundabout ways', digressions. 'longa exorsa' — 'long beginnings', preludes; 'exorsa' is the neuter plural of the participle of 'exordior', 'begin', used as a noun. Elision: 'longa exorsa'."),
((49,"subest."),
"Of their own accord which raise themselves into the shores of light,\nunfruitful indeed, but glad and strong they rise;\nfor in the soil nature lies beneath.",
"Trees that lift themselves into the daylight of their own accord come up barren, it is true, but thriving and strong, since there is natural power at work in the ground beneath them.",
"A new section: how wild trees are tamed, and which method suits which tree. 'Sponte sua quae…' — '(those) which of their own accord…', the antecedent left out; they are the subject of 'surgunt'. 'in luminis oras' — 'into the shores of light', an old epic phrase (Ennius, Lucretius) for coming to birth. 'infecunda… laeta… fortia' — predicates with 'surgunt', 'they rise unfruitful, but glad and strong'; 'laeta' is the farmer's word for thriving. 'quippe' — 'for, of course'. 'solo natura subest' — 'nature lies beneath in the soil', 'solo' dative with 'subest'. Elision: 'laeta et'."),
((52,"sequentur."),
"Yet these too, if anyone\nshould graft them, or to trenches entrust them, moved, well-worked,\nwill have put off their woodland spirit, and with tending frequent\ninto whatever you wish ways not slow will follow.",
"Yet even these, if someone grafts them, or moves them and plants them in well-dug pits, will lose their forest temper, and with constant tending will be quick to follow wherever you choose to train them.",
"'haec' — neuter plural, 'these (trees)'. 'si quis / inserat aut… mandet' — 'if anyone should graft or entrust', present subjunctives. 'scrobibus… subactis' — 'to well-worked pits', dative; 'subigo' is to break up soil thoroughly. 'mutata' — 'transplanted'. 'exuerint' — future perfect, 'they will have put off' (the change is done at once); 'silvestrem animum' — 'their woodland spirit', as if trees had tempers. 'cultu… frequenti' — 'by constant tending'. 'in quascumque voles artis' — 'into whatever ways you wish'; 'artis' is accusative plural in -is. 'haud tarda' — 'not slow'. Elision: 'silvestrem animum'."),
((54,"agros;"),
"And also the barren one, which from the roots comes out lowest,\nwould do this, if through empty it were set out fields;",
"The barren sucker that comes up from the bottom of the roots would do the same, if it were planted out in open ground;",
"'Nec non et' — 'and also, likewise'. 'sterilis' — nominative singular, '(a) barren (shoot)', the sucker. 'stirpibus… ab imis' — 'from the lowest roots'. 'hoc faciat' — 'would do this', i.e. lose its wildness; 'faciat… si sit digesta' — present subjunctives, a less vivid condition. 'digesta' — 'set out' in rows; 'vacuos… per agros' — 'through open fields', where nothing shades it."),
((56,"ferentem."),
"as it is, the high leaves and branches of the mother overshadow it,\nand from it growing take away the fruits, and blight it bearing.",
"as things are, the tall foliage and branches of its mother keep it in shadow, rob it of fruit as it grows, and parch it when it bears.",
"'nunc' — 'as it is', in contrast with the condition just stated. 'opacant' — 'shade' (the sucker is the understood object). 'crescenti… adimunt fetus' — 'take away the fruit from (it) as it grows', 'crescenti' a dative of separation; 'fetus' is accusative plural (fētūs). 'uruntque ferentem' — 'and scorch it as it bears', 'urere' used of blight and frost as well as heat. Elision: 'crescentique adimunt'."),
((60,"racemos."),
"Again, which from seeds scattered has raised itself, the tree,\nslow comes, to make for late grandchildren shade,\nand the fruits degenerate, their juices having forgotten, former,\nand bears ugly, for the birds a prize, the vine clusters.",
"Again, a tree that has sprung up from seed dropped on the ground is slow in coming, and will give its shade to a generation far off; its fruits fall away from their stock and forget the flavour they once had, and the vine carries mean bunches for the birds to rob.",
"'Iam' — 'again, further', moving to the next case. 'quae… se sustulit arbos' — 'the tree which has raised itself'; 'arbos' is the old nominative of 'arbor'. 'seminibus iactis' — ablative absolute, 'when seeds are scattered'. 'factura' — future participle, 'going to make', so 'to make'. 'seris… nepotibus' — 'for late grandchildren', for later generations. 'degenerant' — 'fall away from their stock'. 'sucos oblita priores' — 'having forgotten their former juices'; 'oblita' takes the accusative. 'turpis… racemos' — 'ugly clusters', 'turpis' accusative plural in -is; 'avibus praedam' — 'a prize for birds', in apposition. 'uva' — here the vine."),
((62,"domandae."),
"Of course, for all must be spent labour, and all\nmust be forced into the trench and at great cost tamed.",
"The truth is that every one of them has to have work spent on it; all of them must be drilled into the trench and broken in at great expense.",
"'Scilicet' — 'of course, you see'. 'est… inpendendus' — passive periphrastic, 'must be spent', with 'omnibus' a dative, 'on all'; 'inpendendus' is Greenough's spelling of 'impendendus'. 'cogendae… domandae' — gerundives with 'sunt' understood, 'must be forced… must be tamed'; 'omnes' (feminine) are the trees. 'in sulcum' — 'into the trench'. 'multa mercede' — 'at great cost', of labour as well as money. Elisions: 'cogendae in', 'sulcum ac'."),
((64,"myrtus;"),
"But from trunks olives better, from layers vines\nrespond, from the solid Paphian wood myrtles;",
"But olives do best when grown from pieces of trunk, vines from layers, and the myrtles of Paphos from the solid wood;",
"'Sed' — now Virgil names the best method for each tree. 'truncis' — ablative, 'from trunks', the billets of 30–31. 'melius… respondent' — 'answer better', meet the farmer's hopes; the verb serves all three clauses. 'propagine' — 'from a layer' (26). 'Paphiae… myrtus' — 'Paphian myrtles', nominative plural (fourth declension); the myrtle was sacred to Venus, whose famous shrine was at Paphos in Cyprus. 'solido… de robore' — 'from the solid wood', a hard cutting."),
((68,"marinos."),
"from suckers both the hard hazels are born and the huge\nash, and of Hercules' crown the shady tree,\nand of the Chaonian father the acorns; also the lofty palm\nis born, and the fir that is to see the mischances of the sea.",
"from suckers come the tough hazels, the enormous ash, the shady tree whose leaves made Hercules' crown, and the acorns of the father of Chaonia; so too the tall palm, and the fir that will one day meet with the sea's misfortunes.",
"'plantis' — 'from suckers'. 'coryli' — 'hazels', feminine. 'Herculeae… arbos… coronae' — 'the tree of Hercules' crown', the poplar, whose leaves Hercules wore. 'Chaonii… patris glandes' — 'the acorns of the Chaonian father', the oak of Jupiter at Dodona in Epirus (see 16), called Chaonian after a people of that region. 'ardua palma' — 'the tall palm'. 'casus… visura marinos' — 'that will see the mishaps of the sea', a future participle: fir was the shipbuilder's wood. Elisions: 'Herculeaeque arbos', 'etiam ardua'."),
((70,"valentis;"),
"Is grafted, though, even with the offspring of the nut the arbutus, rough,\nand barren planes apple-trees have borne, sturdy;",
"But the shaggy arbutus will take a graft from the walnut, and plane-trees that bear no fruit have carried strong apple-trees;",
"Grafting between different kinds, reported as farm lore; several of these unions would not take in practice. 'vero' — 'but, indeed'. 'et' — 'even'. 'fetu nucis' — 'with the offspring of the nut', a shoot of the walnut. 'arbutus' — the strawberry-tree, feminine. 'gessere' — '-ere' for '-erunt', perfect, 'have borne'. 'malos… valentis' — 'sturdy apple-trees', 'valentis' accusative plural in -is. Scansion: line 69 has a syllable too many: the -a of 'horrida' is elided into the 'et' that begins 70 (a hypermetric line). Elision: 'vero et'."),
((72,"ulmis."),
"the chestnut's the beech, and the ash has grown white with the white\nflower of the pear, and acorns swine have cracked under elms.",
"the beech has carried the chestnut's fruit, the manna-ash has turned white with pear-blossom, and pigs have crunched acorns under elms.",
"'castaneae fagus' — 'the beech (has borne the fruit) of the chestnut', the verb carried over from 'gessere' (70). 'ornus' — the manna-ash or flowering ash, a wild mountain tree; 'incanuit' — 'has turned white'. 'albo / flore piri' — 'with the white blossom of the pear'. 'glandem… sues fregere sub ulmis' — 'pigs have cracked acorns under elms': the elm grafted with oak drops acorns. 'fregere' = 'fregerunt'. Scansion: the -us of 'fagus' counts long at the pause in the third foot. Elision: 'ornusque incanuit'."),
((73,"simplex."),
"Nor is the way to graft and buds to set in single.",
"Grafting and budding, too, can be done in more than one way.",
"A new section: two ways of grafting, budding (74–77) and cleft-grafting (78–82). 'Nec… simplex' — 'nor (is it) single', 'est' understood; 'modus' — 'method'. 'inserere' — 'to graft'; 'oculos inponere' — 'to put in eyes', i.e. buds; 'inponere' is Greenough's spelling of 'imponere'. The infinitives depend on 'modus', 'the way to graft'. Elisions: 'inserere atque', 'atque oculos'."),
((76,"sinus:"),
"For where themselves from the middle push out of the bark the buds\nand the thin break sheaths, a narrow in the very\nis made knot slit:",
"Where the buds push their way out from the middle of the bark and break through their thin wrappings, a small slit is cut in the knot itself:",
"Budding. 'qua' — 'where'. 'medio… de cortice' — 'from the middle of the bark'. 'gemmae' — 'buds'. 'tenuis… tunicas' — 'the thin coats', the scales round the bud; 'tenuis' is accusative plural in -is. 'angustus… sinus' — 'a narrow opening', the two words framing 'in ipso / fit nodo' across the line-end; 'fit' — 'is made'. 'nodo' — 'the knot', the swelling where the bud is. No elision."),
((77,"libro."),
"into this, from an alien tree, a bud\nthey shut, and in the moist teach to grow, inner bark.",
"into it they shut a bud from another tree, and teach it to grow into the sappy inner bark.",
"'huc' — 'into this (slit)'. 'aliena ex arbore' — 'from a different tree', 'ex' standing between adjective and noun. 'germen' — 'bud, shoot'. 'includunt' — 'they shut in', the planters as subject. 'docent inolescere' — 'teach (it) to grow into'; the tree is treated as a pupil. 'udo… libro' — 'into the moist inner bark', dative with 'inolescere'; 'liber' is the bast under the bark (once written on, hence 'liber', 'book'). Elision: 'aliena ex'."),
((80,"inmittuntur:"),
"Or again knotless trunks are cut back, and deep\nis split into the solid with wedges a way; then fruitful\nslips are put in:",
"Or else trunks without knots are cut back, and a passage is split with wedges deep into the heart of the wood; then fertile scions are set in:",
"Cleft-grafting. 'rursum' — 'again, on the other hand'. 'enodes trunci' — 'knotless trunks'. 'resecantur' — 'are cut back'. 'alte / finditur… via' — 'a way is split deep'; 'in solidum' — 'into the solid (wood)'; 'cuneis' — 'with wedges'. 'deinde' is two syllables (dein-de). 'feraces / plantae' — 'fruitful slips', the scions; 'inmittuntur' — Greenough's spelling of 'immittuntur', 'are let in'. Elisions: 'rursum enodes', 'plantae inmittuntur'."),
((82,"poma."),
"nor long the time, and huge\nleaps up to the sky with branches fruitful the tree,\nand wonders at new leaves and not its own fruits.",
"and before long a huge tree has shot up into the sky with branches full of fruit, and gazes in surprise at leaves new to it and at fruit that came from another tree.",
"'nec longum tempus, et…' — 'nor (is it) a long time, and…', i.e. 'before long', with 'est' left out. 'exsilit' — 'leaps up', present (many editions read 'exiit', 'has gone up'). 'felicibus' — 'fruitful', the old sense of 'felix'. 'arbos' — old nominative of 'arbor'. 'miratur' — 'wonders at': the tree is surprised by what it now bears. 'novas frondes' — 'new leaves'; 'non sua poma' — 'fruits not its own'."),
((84,"cyparissis,"),
"Besides, the kind not one, neither for strong elms\nnor for willow and lotus nor for Idaean cypresses,",
"Besides, there is more than one kind of sturdy elm, and of willow, of lotus, and of the cypresses of Ida;",
"A new section: the many kinds of tree, and above all of vine. 'genus haud unum' — 'not one kind', 'est' understood, with the datives 'ulmis… salici loto… cyparissis', 'for elms, willow…' (dative of possession). 'lotus' — here a tree, probably the nettle-tree, not the water-lily; the identification is uncertain. 'Idaeis' — 'of Ida', the mountain in Crete (or near Troy), known for cypresses; 'cyparissus' is the Greek form of 'cupressus'. Elision: 'neque Idaeis'."),
((88,"volemis."),
"nor rich into one shape are born olives,\norchads and radii and, with bitter berry, the pausia,\nand fruit-trees and Alcinous's woods; nor the slip the same\nfor Crustumian and Syrian pears and heavy volema.",
"and the oily olives do not all grow in the same shape — there are orchads and radii, and the pausia with its bitter berry — any more than fruit-trees and the orchards of Alcinous do; nor is the cutting the same for Crustumian pears and Syrian pears and the heavy volema.",
"'unam in faciem' — 'in one shape'. 'orchades… radii… pausia' — kinds of olive named by Roman farm-writers: 'orchades' (a Greek name, apparently for a round olive), 'radii' ('shuttles', long ones) and 'pausia', with 'amara baca' an ablative of description, 'with its bitter berry'. 'poma' — 'fruit-trees'; 'Alcinoi silvae' — the orchards of Alcinous, king of the Phaeacians in the Odyssey (Book 7). 'surculus' — 'slip, graft'. 'Crustumiis' — of Crustumerium, a town on the Sabine border; 'volemis' — a large pear, said in antiquity to fill the hollow of the hand ('vola'). Scansion: 'radii' stands in hiatus before 'et', its long ī kept. Elisions: 'unam in', 'pomaque et'."),
((90,"Lesbos;"),
"Not the same on our trees hangs the vintage\nas from the Methymnaean plucks vine-branch Lesbos;",
"The grape harvest that hangs on our trees is not the same as the one Lesbos gathers from the vine-shoots of Methymna;",
"'arboribus… nostris' — 'on our trees': in Italy vines were trained up trees, usually elms. 'vindemia' — 'vintage', the grape crop. 'eadem… quam' — 'the same… as'. 'Methymnaeo… de palmite' — 'from the vine-branch of Methymna', a town on the island of Lesbos famous for its wine. 'carpit' — 'plucks'. Elision: 'eadem arboribus'."),
((92,"illae,"),
"there are Thasian vines, there are also Mareotic, white,\nto rich these soils suited, to lighter those,",
"there are vines from Thasos, and white Mareotic vines as well, the one kind suited to rich soil, the other to lighter ground,",
"'Thasiae' — of Thasos, an island in the northern Aegean known for its wine. 'Mareotides' — of Lake Mareotis near Alexandria in Egypt; a Greek feminine adjective, plural, with 'vites'; 'albae' — 'white', of the grape. 'hae… illae' — 'these… those': by the usual rule 'hae' is the nearer (the Mareotic) and 'illae' the farther (the Thasian), but which is meant for which soil has been disputed. 'habiles' — 'suited', with the datives 'pinguibus… terris' and 'levioribus'."),
((96,"Rhaetica?"),
"and for raisin-wine Psithian more useful, and thin Lageos,\nthat is to try the feet one day and to bind the tongue,\nthe purple and the early, and in what you song shall I tell of,\nRhaetic?",
"and the Psithian, better for raisin-wine, and the thin Lageos, which will in time make the feet stagger and the tongue thick; the purple and the early-ripening; and you, Rhaetic, what verses am I to find for you?",
"'passo' — dative, 'for raisin-wine' ('passum', made from sun-dried grapes); 'utilior' — 'more serviceable'. 'Psithia', 'Lageos' — Greek names of vines, 'vitis' understood; the sense of 'Lageos' is uncertain (perhaps 'hare-coloured'). 'temptatura… vinctura' — future participles, 'that will one day try the feet and bind the tongue'. 'purpureae preciaeque' — 'purple (vines) and early ones'; 'preciae', also written 'praeciae', is connected with 'praecox', 'early-ripening'. 'quo… carmine dicam' — 'in what song shall I tell of (you)', deliberative subjunctive. 'Rhaetica' — vocative, the Rhaetic vine, from the Alpine foothills. Elisions: 'Psithia utilior', 'preciaeque, et'."),
((96,"Falernis."),
"Nor with the cellars on that account compete, Falernian.",
"Yet for all that, do not try to compete with the cellars of Falernum.",
"'Nec… contende' — 'and do not compete', 'nec' with the imperative, a poetic form of prohibition; still addressed to the Rhaetic vine. 'ideo' — 'on that account', because it has been praised. 'cellis… Falernis' — dative, 'with the Falernian cellars', the wine-stores of the Falernian district in Campania, home of the most famous Italian wine."),
((98,"Phanaeus;"),
"There are also Aminean vines, sturdiest wines,\nto which the Tmolian rises, and the king himself, Phanaean;",
"There are the Aminean vines too, whose wines keep best of all, before which the Tmolian rises to its feet, and even the Phanaean, the king of wines;",
"'Amineae' — 'Aminean' (often spelled 'Aminneae'), an old Italian vine, its name of uncertain origin. 'firmissima vina' — 'the sturdiest of wines', in apposition: they keep longest. 'Tmolius' — the wine of Mount Tmolus in Lydia; 'Phanaeus' — the wine of Phanae, a headland of Chios; 'rex ipse' — 'the king himself', the best of Greek wines. 'adsurgit quibus' — 'rises for them', stands up out of respect, as a younger man rises for an elder; the singular verb agrees with the nearer subject."),
((100,"annos."),
"and the Argitis, smaller, with which not would vie any,\neither so much to flow or for so many to last years.",
"and the smaller Argitis, which no other vine could rival either for the quantity it runs to or for the number of years it lasts.",
"'Argitis' — a vine with white grapes, its Greek name apparently from 'argos', 'white, shining'; 'minor' — 'smaller', probably of its grapes. 'cui non certaverit ulla' — 'with which none would vie', a potential perfect subjunctive; 'cui' dative with 'certo'. 'tantum fluere' — 'to flow so much', to yield so much juice; 'totidem durare per annos' — 'to last through as many years'. Elision: 'fluere aut'."),
((102,"racemis."),
"Not I you, to the gods and the second tables welcome,\nwould pass over, Rhodian, and, with swelling, Bumastus, clusters.",
"Nor would I leave you out, vine of Rhodes, dear to the gods and to the dessert-table, nor you, Bumastus, with your swelling bunches.",
"'Non ego te… transierim' — 'I would not pass you over', a potential perfect subjunctive; the poet now speaks to the vines. 'Dis' — dative plural of 'deus' (= 'deis'). 'mensis… secundis' — 'the second tables', the dessert course, at which a libation was poured to the gods. 'Rhodia' — vocative, 'Rhodian (vine)'. 'Bumaste' — vocative of 'bumastus', a Greek name, 'ox-breast', for a grape with very large clusters; 'tumidis… racemis' — ablative of description, 'with swelling clusters'. Elision: 'Rhodia, et'."),
((104,"refert;"),
"But neither how many kinds nor what the names are\nis there a number; nor indeed by number to grasp does it matter;",
"But there is no counting how many kinds there are, or what they are called — nor is there any point in trying to take them in by number;",
"'quam multae species… quae sint' — indirect questions, 'how many kinds (there are) and what their names are', both depending on 'est numerus', 'there is a count'. 'neque enim… refert' — 'for it does not matter'; 'numero conprendere' — 'to grasp in number', to count; 'conprendere' is Greenough's spelling of 'comprendere', the short form of 'comprehendere'. Elision: 'neque enim'."),
((108,"fluctus."),
"and whoever should wish it to know, of the Libyan would wish, the same man, the plain\nto learn how many by the West Wind are whirled sands,\nor, when on ships more violent falls the East Wind,\nto know how many of the Ionian come to the shores waves.",
"Anyone who wanted to know it would want, just as much, to find out how many grains of sand the West Wind sends whirling across the Libyan flats, or, when a gale from the east comes crashing down on the ships, how many waves of the Ionian Sea roll in to the shore.",
"'quem' — connecting relative, 'and this (number)', object of 'scire'. 'velit… velit' — present subjunctives of 'volo', 'whoever should wish… would wish'. 'idem' — 'the same man', i.e. he would also want. 'Libyci… aequoris' — 'of the Libyan plain', the level desert; 'aequor' is any flat expanse, and some take it as the Libyan sea. 'quam multae… harenae' — 'how many sands', indirect question; 'Zephyro' — 'by the West Wind'. 'Eurus' — the East (or south-east) Wind; 'navigiis' — dative with 'incidit', 'falls on the ships'. 'nosse' = 'novisse', 'to know'. 'Ionii' — of the Ionian Sea, west of Greece."),
]
