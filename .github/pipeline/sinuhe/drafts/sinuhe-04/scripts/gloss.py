"""Build drafts/sinuhe-04/gloss.json and check it against units.json / known-lemmas.json.
Run from drafts/sinuhe-04: python3 scripts/gloss.py"""
import json, sys
import json,sys
from collections import OrderedDict
u=json.load(open('units.json'));k=json.load(open('known-lemmas.json'))
def collect():
  need=OrderedDict(); used=OrderedDict()
  for si,s in enumerate(u['sentences']):
    gl=s['l'].split(' · ')
    for wi,w in enumerate(s['words']):
      for m in w.get('morph',[]):
        L=m['lemma']
        d=need if L not in k else used
        d.setdefault(L,[]).append((si+1,w['reading'],gl[wi] if wi<len(gl) else '?', {x:y for x,y in m.items() if x not in('lemma','g')}))
  return need,used
KNOWN = k

E = {
 "kꜣ": "ka, the life-force that receives offerings (noun m.); plural kꜣw, perhaps also 'food, sustenance' · a second word of the same spelling: bull (noun m.; written with the bull; Maspero 'taureau, mâle') · a third word of the same spelling: then, so (particle, looking to the future)",
 "ꜥnḫw": "the living, living beings; of animals, livestock, domestic beasts (?) (noun m. pl.; from ꜥnḫ 'live'; with the bull as classifier; Maspero 'le petit bétail domestique')",
 "ḥr-ib": "the middle, the midst (noun m.; literally 'the face of the heart'; m ḥr-ib 'in the midst of')",
 "kꜣt": "work, labour, a task (noun f.; with the man carrying a load as classifier) · a second word of the same spelling: cow; cattle (?) (noun f.; plural kꜣwt; the feminine of kꜣ 'bull'; also written without its ꜣ, kt (?); Maspero 'vache, tout animal femelle')",
 "ngꜣw": "long-horned bull, long-horned cattle (?) (noun m.; with the bull as classifier; read so where only gꜣw is written, the n taken as unwritten (?)); Maspero has no entry",
 "ꜣmꜥ": "to seize, grasp (?) (verb; infinitive ꜣmꜥt; Maspero 'âmou, iâmou, empoigner, saisir')",
 "twꜣ": "humble man, poor man, a man of low estate (noun m.; Maspero 'mendiant, misérable, peut-être vantard')",
 "sḥw": "wise man, counsellor (?) (noun m.; perhaps a man of the council, sḥ; Maspero 'habile, sage (?)'; reading and sense uncertain)",
 "ptr": "what?, who? (interrogative pronoun; pty 'what?' with the enclitic tr; ptr irt·n·k 'what is it that you have done?') · in exclamations, how …! (ptr wrt 'how great a thing …!') (?); Maspero 'particule adverbiale qui attire l'attention sur ce qui suit'",
 "smn": "to make firm, establish, settle (verb; causative of mn 'be firm, remain') · a second word of the same spelling: the smn-goose (noun m.; with the goose as classifier)",
 "dyt": "dispute, case at law (?) (noun f.; Maspero's dâouît 'plaidoirie (?), jugement (?)'; reading and sense uncertain)",
 "gr": "to be silent, still (verb) · also the particle gr, grt: moreover, also, indeed (enclitic particle; Maspero 'or, mais, donc, ainsi') (?)",
 "mꜥḫꜣ": "to weigh, measure, match (oneself against) (?) (verb; Maspero 'peser, juger, mettre à l'épreuve')",
 "sḏr": "to lie down, sleep, spend the night (verb; Maspero 'passer la nuit, se coucher')",
 "qꜣs": "to bind, tie up (verb; stative 'bound'); of a bow, to string it (Maspero 'lier; mettre la corde à un arc, bander') · also qꜣsw, bonds, fetters (noun m. pl.)",
 "bꜣgsw": "dagger (noun m.; Maspero 'poignard')",
 "sḫkr": "to adorn, deck out; to equip, fit out (verb; causative of ḫkr 'be adorned'; also written with ẖ, sẖkr; Maspero 'faire orner, décorer')",
 "ḏdb": "to stir up, gather (?) (verb; Maspero's zadabou 'assembler (lecture incertaine)'; reading and sense uncertain)",
 "sḥwi": "to gather, assemble, collect (verb; Maspero 'assembler, convoquer, réunir')",
 "mꜣḫ": "to burn (verb; usually written with ḫ, also with ẖ; Maspero 'brûler, incendier')",
 "ꜥꜥi": "to cry out, shout (?) (verb; Maspero's âouâouî 'crier')",
 "mr": "to be ill, sick; to be pained, grieve (verb; mr n 'be sick for, grieve for, pity'; Maspero 'être malade, avoir pitié de'); sickness (noun) · a second word of the same spelling: canal, channel, pool (noun m.)",
 "minb": "axe (?) (noun m.; spelled mnb, with the blade as classifier; Maspero reads the group anebou 'lance, zagaie')",
 "ḥpt": "embrace; armful, what the arms hold (noun f.; written with the embracing arms; r ḥpt·f 'into his embrace', ḥpt nt nsywt 'an armful of javelins'; Maspero 'embrassade, brassée d'objets') · to embrace, clasp (verb) · a second word of the same spelling: oar (noun; plural ḥptw) · another: door-post, jamb (?) (noun; sense not secure)",
 "nsywt": "javelins, darts (?) (noun f. pl.; with the horn as classifier; the y not always written; Maspero nasouîtou 'flèches, dards, javelines')",
 "spri": "to make go out, bring out (?) (verb; causative of pri 'go out'; Maspero 'sâparou, faire sortir'; not spr 'reach')",
 "swꜣ": "to pass, pass by (verb; swꜣ ḥr 'pass by'; written with the crossed sticks and the walking legs, or with the lasso wꜣ, ꜣ and the road; Maspero takes it as a causative, 'faire passer, faire s'éloigner')",
 "iwtt": "what is not, that which does not exist; there being none (negative relative adjective used as a noun, the feminine of iwty 'who has not'; Maspero 'antît-oudou, pas un, aucun')",
 "ẖn": "to approach, come near to (verb; ẖn m 'approach'; Maspero 'entrer dans, s'approcher, joindre')",
 "ꜥwn": "greed, rapacity (?) (noun; ꜥwn ib 'greed of heart'; Maspero restored the word in a damaged passage of the Ramesseum papyrus, so it rests on him; reading and sense uncertain)",
 "sṯi": "to shoot, pierce (verb; Maspero 'lancer une flèche ou une javeline, percer')",
 "mn": "to be firm, established, to endure, remain (verb; stative mn 'is established, lasting'; of an arrow, to stick fast; Maspero 'être stable, demeurer, rester, durer') · a second word of the same spelling: to suffer, be ill; ailment, suffering (verb, noun; written with the bird of bad things)",
 "nḥbt": "neck, nape (noun f.; written with the guinea-fowl nḥ, b and t, and the body-part curl as classifier; Maspero 'cou')",
 "sbḥ": "to cry out, shriek (verb; Maspero 'crier, pousser un cri')",
 "fnḏ": "nose (noun m.; also written fnd, with d for ḏ; Maspero 'le nez')",
 "išnn": "war-cry, shout of triumph (noun; wd išnn 'utter a war-cry'; Maspero 'pousser un cri de victoire')",
 "iꜣt": "standard, the pole or perch carrying a god's emblem; mound (noun f.) · a second word of the same spelling: a place of slaughter (?) (noun f.) · a third word of the same spelling: back, spine (noun f.; with the backbone as classifier; Maspero 'dos, épine dorsale')",
 "ꜥꜣm": "Asiatic (noun m.; written with the throw-stick; Maspero 'le fellah; l'Asiatique sédentaire')",
 "ḥknw": "praise, hymns of praise (noun m.; from ḥkn 'praise'; rdi ḥknw n 'give praise to'; Maspero 'louer, acclamer') · a second word of the same spelling: ḥknw-oil, one of the sacred oils used for anointing (noun m.)",
 "mnṯw": "Montu, the god of war, lord of Hermonthis (god's name; Maspero 'nom du dieu d'Hermonthis')",
 "mniw": "herdsman (noun m.; plural mniw) (?)",
 "ḥb": "festival, feast (noun m.) · to mourn (?) (verb; written with the festival bowl, so also 'to hold a feast, celebrate (?)'; Maspero 'être en deuil de')",
 "kfꜥ": "to plunder, strip, take as booty (verb; Maspero 'arracher, dépouiller, piller')",
 "wsḫ": "to be broad, wide (verb); broad (adjective; wsḫ šnbt 'broad of breast') · to grow broad, prosper, grow rich (?) (verb; Maspero 's'élargir, s'enrichir') · breadth (noun m.) · also wsḫt, breadth (?) (noun f.)",
 "ꜥḥꜥw": "lifetime, length of life (noun m.; from ꜥḥꜥ 'stand') · a second word of the same spelling: wealth, riches, possessions (noun m. pl.; written with the mast ꜥḥꜥ; Maspero 'trésors, richesses, fortune')",
 "ḥtp": "to be content, at peace, to rest (verb) · to be at peace with, be gracious to (ḥtp n; Maspero 'être en paix avec, être favorable à') · peace; grace, favour (noun m.; m ḥtp 'in peace'; Maspero 'grâce, faveur, paix') · offering (noun) · also, of the sun, to set (verb; ḥtp·f 'his setting') · also Hetep, a god of the Field of Offerings (god's name)",
 "th": "to transgress, overstep; to stray, go astray (?) (verb; Maspero 'passer, transgresser, violer')",
 "min": "today (adverb; written with the sun as classifier; m min 'today'; Maspero 'aujourd'hui')",
 "wꜥr": "to flee (verb; the infinitive as a noun, wꜥrw, wꜥrt 'flight'; Maspero 'fuir, s'enfuir, s'exiler') · wꜥr, fugitive (noun m.; Maspero 'fuyard, fugitif, transfuge, exilé')",
 "sꜣꜣ": "to go off, wander, roam (?) (verb; Maspero 'sââ, fuir, cheminer') · sꜣꜣy, wanderer, vagrant (?) (noun m.; Maspero 'transfuge, chemineau')",
 "ḥqr": "to be hungry (verb) · hungry; the hungry man (adjective, noun) · hunger (noun m.; Maspero 'faim, affamé')",
 "t": "bread, loaf (noun m.; Maspero 'pain, miche de pain')",
 "gsy": "neighbour, the one beside (noun m.; nisba of gs 'side'; Maspero 'le voisin')",
 "ḥꜣyt": "nakedness (noun f.; with the cloth as classifier; Maspero 'nudité') · a second word of the same spelling: some plant or thicket (noun; sense uncertain)",
 "pꜣqt": "fine linen (noun f.; with the cloth as classifier; Maspero 'étoffes de fin lin')",
 "stꜣ": "to drag, draw, haul (verb; of hauling a sledge or towing a boat); of oneself, to drag oneself along, go laboriously (?) (Maspero 'aller ou tirer à la cordelle, passer, conduire')",
 "mrt": "dependants, serfs, the people attached to a household or an estate (noun f., collective; written with the hoe mr, r, t and a man and a woman as classifiers) · a second word of the same spelling: Meret, a goddess (goddess's name)",
 "pr": "house; household, estate, domain (noun m.; Maspero 'maison, palais') · as a participle, pr 'who comes forth' belongs to pri 'go out'",
 "sḫꜣ": "to remember, call to mind, mention (verb; Maspero 'se souvenir; (passif) être commémoré, rester dans le souvenir de') · sḫꜣw, remembrance, memory (noun m.)",
 "smwn": "surely, presumably, probably (enclitic particle, normally after the first word of its clause) (?); Maspero takes the word as a verb, 'accorder une faveur, favoriser (?)'",
 "dꜥbt": "cleansing, purification (?) (noun f.; Maspero's dââbouît 'purifier, nettoyer'; reading and sense rest on him)",
 "ẖꜣt": "corpse, dead body; body (noun f.; also written with the leaf ḫꜣ; Maspero 'corps, cadavre')",
 "m-sꜣ": "behind, after (compound preposition: m 'in' + sꜣ 'back'; m-sꜣ pw 'after this' (?); Maspero 'par la suite')",
 "smnḫ": "to make excellent, set in order, endow; to make good (verb; causative of mnḫ 'be excellent'; Maspero 'consolider, confirmer')",
 "sfn": "to afflict, treat harshly (?) (verb; with the bird of bad things as classifier; Maspero 'être orphelin, exilé, ou bien s'essouffler, se fatiguer (sens douteux)'; sense uncertain)",
 "dqr": "to drive away, send off (?) (verb; Maspero 's'enfuir, s'éloigner (avec r)'; sense uncertain)",
 "nḥ": "prayer, petition (noun; with the man with hand to mouth as classifier); to pray, entreat (verb; Maspero 'prier, supplier')",
 "wdb": "to turn, turn back, turn over, revert (verb; wdb ꜥ r 'turn the hand to'; Maspero 'tourner, retourner, renvoyer'); wdb ḫt 'the reversion of offerings' (noun) · a second word of the same spelling: shore, riverbank (noun)",
 "ḥtpt": "food, provisions; offering, food-offering (noun f.; plural ḥtpwt; Maspero 'mets, rations, provisions, litt. ce qu'on pose devant quelqu'un')",
 "nḏ": "to protect, guard (verb) · in the compound nḏ-ḥr 'to protect, take care of' (verb; with ḥr 'face') · a second word of the same spelling: to ask, inquire (verb; nḏ ḫrt 'ask after (someone's) welfare', greet; with m-ꜥ 'ask from'; Maspero 'discuter')",
 "ḫrt": "condition, state, affairs; what belongs to one (noun f.; nḏ ḫrt 'ask after the condition of', greet; Maspero 'ce qui est sous, condition, qualités, besoins')",
 "ḥnwt": "mistress, lady (noun f.; a title of goddesses and queens: ḥnwt tꜣwy 'mistress of the Two Lands', ḥnwt-tꜣ 'mistress of the land', of a queen; Maspero 'la maîtresse de la Terre, appliqué à la reine') · a second word of the same spelling: horn (noun f.; dual ḥnwty 'the two horns')",
 "iḫ": "so, then (particle bringing in a wish or a consequence, usually before a sḏm·f; Maspero 'particule interrogative et exclamative: quoi! que? ah!')",
 "rnpi": "to be young, become young again (verb; with the child as classifier; Maspero 'se rajeunir, être jeune')",
 "iꜣw": "old age (noun m.; written with the bent man leaning on a staff; Maspero 'vieillesse') · also old man, the aged one (noun m.) · a second word of the same spelling: praise, adoration (noun)",
 "wgg": "feebleness, weakness (noun m.; with the bird of bad things as classifier; Maspero 'usure, débilité sénile, faiblesse')",
 "irt": "eye (noun f.; dual irty 'the two eyes'; Maspero 'œil')",
 "nni": "to be weary, inert, slack (verb; stative 'weary'; the state of the dead before they are raised; participle nnw 'the inert'; written with the weary man as classifier)",
 "wrd": "to be weary, tired (verb; Maspero 'reposer, se reposer, être immobile'); wrd-ib 'Weary of heart', a name of the dead Osiris · also weariness (noun, the infinitive)",
 "tkn": "to approach, draw near; to be near (verb; tkn m 'come near to'; Maspero 's'approcher de, assaillir')",
 "nḥḥ": "eternity, endless recurrence of time (noun m.; paired with ḏt: ḏt r nḥḥ 'for ever and ever'; niwwt nḥḥ 'the towns of eternity', the necropolis; Maspero 'la durée, le toujours')",
 "ḫpr-kꜣ-rꜥ": "Kheperkare, 'the ka of Ra comes into being' (the throne name of King Senwosret I; written in a cartouche with rꜥ first by honour; Maspero's Khapirkérîya 'le double du Soleil existe')",
 "ꜣwt": "fullness, abundance, bounty (noun f.; from ꜣw 'be long, wide'; ꜣwt-ꜥ 'fullness of the arm', gifts; Maspero 'largeur, plénitude, abondance', 'plénitude de main, dons, cadeaux')",
 "sꜣw": "to lengthen, widen (verb; causative of ꜣw 'be long, wide'; sꜣw ib 'widen the heart', gladden; Maspero 'rendre large; sâou-iâbou, élargir le cœur, réjouir') · a second word of the same spelling: to guard, keep watch (verb)",
 "mitt": "likeness, copy; the like, a like thing (noun f.; mitt n 'copy of'; Maspero 'reproduction, copie, image') · likewise (adverb)",
 "ꜥnḫ-mswt": "Ankhmesut, 'living of births' (?) (the Horus name and the Two Ladies name of King Senwosret I; Maspero 'vie des naissances, nom d'Horus du Pharaon')",
 "nbty": "the Two Ladies, the vulture and cobra goddesses of Upper and Lower Egypt; 'He of the Two Ladies', the title before the king's second name (royal title; Maspero 'l'homme des deux dames, c'est-à-dire le roi')",
 "rꜥ": "Ra, the sun-god (god's name; sꜣ-rꜥ 'son of Ra', a royal title) · also the sun; day (noun m.; rꜥ nb 'every day')",
 "ḏt": "everlastingness, time as unchanging permanence (noun f.; paired with nḥḥ: ꜥnḫ ḏt r nḥḥ 'living for ever and ever'; Maspero 'toujours') · a second word of the same spelling: body, person (noun f.)",
 "wꜥꜣ": "to curse, revile, blaspheme (verb; Maspero 'crier, prononcer une conjuration, calomnier, blasphémer')",
 "sr": "official, magistrate, noble (noun m.; plural srw; Maspero 'nobles, barons') · a second word of the same spelling: to foretell, make known (verb)",
 "iṯn": "to oppose, thrust aside (?) (verb; Maspero 'écarter, repousser')",
 "ṯꜣst": "utterance, sentence, decision (?) (noun f.; Maspero's taâsouît 'disposer, ordonner, commander'; reading and sense uncertain)",
 "tfi": "to leap, start up, start away (verb; Maspero 'tressauter, sauter; hésiter, vaciller')",
 "dpw": "band, diadem (?) (noun m.; Maspero's dapou 'bandelette, diadème', a word he restored by conjecture; reading and sense uncertain)",
 "nswyt": "kingship, royalty (noun f.; from nswt 'king')",
 "špss": "riches, costly things, wealth (noun m. pl. špssw; from špss 'be noble, rich'; Maspero 'richesses, biens (subst. plur.)')",
 "sn": "to smell, kiss (verb; sn tꜣ 'kiss the ground', do obeisance; written with the nose as classifier; Maspero 'flairer, sentir, baiser') · a second word of the same spelling: brother; companion, fellow (noun m.) · a third word: two (numeral; sp sn 'twice') · a fourth word: they, them (3rd person plural dependent pronoun)",
}

B = {  # new senses appended to the whole known entry
 "m": "because of, out of, for (of the cause) · to (after a verb of approaching: ẖn m 'come near to') · on (of what one lives on: ꜥnḫ m 'live on') · among (ẖnm m 'join with, be among') · as (the m of predication: 'X is as Y') · written im before a suffix (im·f 'in it')",
 "ḥr": "past, by (swꜣ ḥr 'pass by') · over (ḥr·i 'over me') · about, concerning · a second word of the same spelling: Horus, the falcon god (god's name; the Horus name, the first of the king's names)",
 "n": "of, belonging to (with a suffix after a noun or as a predicate: n·k 'yours, your own')",
 "r": "with an infinitive after a subject, the future: 'X r sḏm' 'X will hear'",
 "ir": "to act against (ir r) · a second word of the same spelling: if (particle opening a condition)",
 "im": "thereby, by it · here (bꜣk im 'the servant here', a writer speaking of himself)",
 "pw": "also this, as a noun after a preposition (m-sꜣ pw 'after this') (?)",
 "ẖr": "with, bearing (of what one is sent with: hꜣb ẖr 'send with') · in (a state: ẖr sšmw 'in a condition') · at, under (ẖr sḥ 'at the counsel of')",
 "wꜣi": "wꜣ, one who is far, one far off (participle used as a noun)",
 "iwi": "mi, come! (the imperative that serves for iwi; Maspero 'forme impérative: viens, allons, que …')",
 "ḫr": "a third word of the same spelling: from, from beside (preposition, of persons: ḫr nswt 'from the king'; Maspero 'de la part de')",
 "gꜣw": "a second word of the same spelling: lack, want (noun; with the bird of bad things as classifier; n gꜣw 'for lack of'; Maspero 'être à l'étroit, être privé de')",
 "pḏtyw": "singular pḏty, a bowman, foreign archer (noun m.; Maspero 'archer')",
 "pry": "of a bull, the champion bull of a herd (Maspero 'un maître-taureau')",
 "wḥm": "wḥm sꜣ 'repeat the back', turn back, retreat (?) (Maspero 'contredire, s'opposer à')",
 "ḥryt": "a second word of the same spelling: fear, dread, terror (noun f.; Maspero 'crainte, effroi, terreur')",
 "ẖrt": "with ib, ẖrt ib 'what belongs to the heart', its wish, intent (?) (Maspero 'l'intention de son cœur'; also written ḫrt)",
 "wdi": "to shoot, let fly (arrows); to utter, let out (a cry) (Maspero 'lancer, jeter, émettre un son')",
 "sš": "to loosen, free, draw out (a blade) (?) (Maspero 'déployer, dégager, ouvrir')",
 "ḫꜥw": "a second word of the same spelling: weapons, fighting gear (noun m. pl.; Maspero 'engins de combat, armes')",
 "ḥḏ": "white cloth, white linen (noun; Maspero 'étoffes blanches')",
 "ḥwi": "ḥwi tꜣ 'strike the ground', set foot on (?)",
 "sḫr": "a second word of the same spelling: to fell, overthrow (verb; causative of ḫr 'fall'; Maspero 'faire tomber, renverser')",
 "nmi": "to shout, roar (verb; Maspero 'hurler, pousser un hurlement de victoire')",
 "ini": "to carry off (plunder, or a person's heart) (?)",
 "ꜥꜣ": "to be great, become great (verb; Maspero 'agrandir, devenir grand')",
 "ꜥšꜣ": "to be many, become numerous (verb; Maspero 'se multiplier') · ink ꜥšꜣ X 'I am many of X', rich in X",
 "ṯs": "ṯs im 'raise (a charge) against', find fault with (?) (Maspero 'lever, soulever, relever')",
 "iꜥi": "iꜥ ib 'the heart is washed', be content, refreshed (Maspero 'réjouir, contenter, satisfaire')",
 "mtr": "mtrw, witnesses; testimony, good report (?) (noun m. pl.; Maspero 'témoignages')",
 "nfr": "nfrt, good things, what is good (noun f.; the feminine of nfr used as a noun)",
 "fḫ": "to leave off, give up (doing) (Maspero 'détacher, dépouiller'; fḫ šms 'give up following')",
 "sbi": "to conduct, escort (?) (Maspero 'conduire, envoyer, amener') · to pass, spend (time: sbi nḥḥ 'pass eternity') (?)",
 "niwt": "plural niwwt; niwwt nḥḥ 'the towns of eternity', the necropolis",
 "nbt": "nbt-r-ḏr 'the Lady of All', of a queen (Maspero 'la dame universelle')",
 "sšmw": "condition, state (Maspero 'condition, état, manière')",
 "mdw": "mdt, speech, words (noun f.)",
 "wꜣḥ": "to lay aside, leave behind (?) (Maspero 'laisser, abandonner')",
}

D = {
 "ḫrt": "The same signs (the ring ḫ, r, t and the roll) are filed under the known lemma ẖrt at unit 8 (ḫrt ib·f 'the wish of his heart', read as ẖrt written with ḫ) and under a new lemma ḫrt at unit 61 (nḏ·i ḫrt 'ask after the condition of'). Maspero has one word, kharouît, for both. One lemma or the other should probably be used for both.",
 "smwn": "Unit 51 has smwn at the head of its clause with the suffix ·k (smwn·k r rdit …), where the particle is enclitic and takes no suffix; and the print's s-w-wn is read as smwn by the misprint rule. Maspero's verb 'favoriser (?)' would fit the place better; the gloss gives both.",
 "dqr": "Maspero gives dqr as intransitive 's'enfuir, s'éloigner (avec r)'; unit 55 makes it transitive in a relative form with a god as subject ('the one he drove away'). The sense 'drive away' is not Maspero's and rests on the construction.",
 "sfn": "'Afflict' (unit 54) rests on the classifier of bad things only; Maspero offers 'être orphelin, exilé' or 's'essouffler, se fatiguer', both marked doubtful.",
 "ṯꜣst": "Unit 83 reads ṯꜣst 'utterance' (S24 with z, t and the roll); Maspero's taâsouît is 'disposer, ordonner, commander' ('ce que tu avais ordonné'). The gloss keeps both with (?).",
 "kꜣt": "At unit 1 the feminine kꜣt 'cows' follows the masculine ky 'other' (not kt); the unit's note itself calls the pair odd and perhaps corrupt.",
 "imn-m-ḥꜣt": "(known lemma) Unit 76 has Amenemhat in the son-of-Ra cartouche of a decree whose other names are those of Senwosret I; the known entry's 'here Amenemhat I' does not fit there. The unit's note discusses this; the entry is not broadened.",
}

need, used = collect()
out = {}
for L in need:
    if L not in E:
        sys.exit('missing entry: ' + L)
    out[L] = f"{L} — {E[L]}"
extra = set(E) - set(need)
if extra:
    sys.exit('entries not needed: %s' % extra)
out["__broaden__"] = {}
for L, s in B.items():
    assert L in KNOWN and L in used, L
    out["__broaden__"][L] = f"{KNOWN[L]} · {s}"
for L in D:
    assert L in need or L in used, L
out["__doubts__"] = D

# checks
for L in need:
    assert out[L].startswith(L + " — "), L
for L, v in out["__broaden__"].items():
    assert v.startswith(L + " — "), L
json.dump(out, open('gloss.json', 'w'), ensure_ascii=False, indent=1)
print('new entries', len(need), 'broadenings', len(B), 'doubts', len(D))
