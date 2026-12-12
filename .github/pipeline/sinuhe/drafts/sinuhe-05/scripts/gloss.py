"""Build drafts/sinuhe-05/gloss.json and check it against units.json / known-lemmas.json.
Run from drafts/sinuhe-05: python3 scripts/gloss.py
Adapted from sinuhe-04's scripts/gloss.py. Senses checked against units.json after review pass 1 (review-1a.md,
review-1b.md) and Maspero's Glossaire French as the packet gives it."""
import json, sys
from collections import OrderedDict
u = json.load(open('units.json')); k = json.load(open('known-lemmas.json'))


def collect():
    need = OrderedDict(); used = OrderedDict()
    for si, s in enumerate(u['sentences']):
        for w in s['words']:
            for m in w.get('morph', []):
                L = m['lemma']
                d = need if L not in k else used
                d.setdefault(L, []).append((si, w['reading'], m.get('gloss', '')))
    return need, used


KNOWN = k

E = {
 # --- the decree (units 0-14)
 "is": "indeed (enclitic particle that stresses what goes before it; iw min is 'today, indeed'; ntk is 'it is you'; n ink is 'I am not'; Maspero iasou 'certes, mais') · a second word of the same spelling: tomb (noun m.; Maspero iâsou 'tombeau, syringe')",
 "šꜣꜥ": "to begin (verb; šꜣꜥ + infinitive 'begin to …'; Maspero shââ 'commencer') · also beginning (noun; m šꜣꜥ 'at the beginning')",
 "tni": "to be old, grow old (verb; with the bent old man leaning on a stick as classifier; also written ṯni, with ṯ; Maspero teni 'être vieux, vieillir') · a second word of the same spelling: Teni, Thinis, the old town near Abydos (place name)",
 "bꜣḥ": "phallus (noun m.); bꜣḥwt, virility, potency (?) (noun f., derived from it; with the phallus as classifier; Maspero bââhouît 'virilité', 'dérivé de bahou, phallus') · a second word of the same spelling: presence (noun; m-bꜣḥ 'in the presence of')",
 "qrs": "to bury (verb; the infinitive qrs used as a noun, 'burial'; Maspero qârasou 'enterrer, mettre au tombeau')",
 "wḏꜥ": "to separate, set apart; to judge (verb; Maspero ouâzâou 'peser, décider, juger')",
 "sfṯ": "sefet-oil, one of the sacred oils used on the dead (noun m.; also written sft, with t; Maspero safâouîtou 'les huiles parfumées dont on enduisait les momies') · a second word of the same spelling: to slaughter (verb; with the knife as classifier; also written sfꜣ (?); Maspero sâfaou 'tuer, égorger')",
 "wnḫw": "clothing, linen; of the dead, their wrappings (?) (noun; from wnḫ 'clothe'; with the cloth as classifier; also written with the guinea-fowl nḥ, wnḥt (?); Maspero ouîtou 'bandelettes funéraires, maillot', which reads only w and t; reading uncertain)",
 "tꜣyt": "Tayt, the goddess of weaving, who dresses the dead in their linen (goddess's name; Maspero Tâît 'litt. l'habilleuse')",
 "smꜣ-tꜣ": "burial (noun m.; literally 'joining the earth'; hrw smꜣ-tꜣ 'the day of burial'; Maspero samâ-tâou 'litt. rejoindre la terre, enterrer; enterrement')",
 "nbw": "gold (noun m.; Maspero noubou 'l'or')",
 "ḫsbḏ": "lapis lazuli, the blue stone (noun m.; also written ḫsbd, with d; Maspero khasboudou 'le lapis-lazuli, l'outremer, la couleur bleue')",
 "msgt": "a sledge or bier for the coffin (?) (noun f.; the sense from the oxen that draw it; Maspero masgâît 'sapin (?), cyprès (?)'; reading and sense uncertain)",
 "šmꜥ": "musician, singer (noun m.; plural šmꜥw; from šmꜥ 'make music'; Maspero reads the sign qâmâou (?) 'chanteurs') · a second word of the same spelling: the South, Upper Egypt (noun m.)",
 "ḫbb": "to dance; dance (verb; the infinitive used as a noun; with the dancing man as classifier; Maspero khâboubou 'sauter d'un pied sur l'autre, cabrioler, danser')",
 "nwyw": "mourners (?) (noun m. pl.; with a man and a woman as classifiers; Maspero nouîou 'pleureurs'; reading and sense uncertain)",
 "dbḥt": "requirements, what is needed (noun f.; dbḥt-ḥtp 'the requirements of offering', the offering list; Maspero doubâhouîtou 'provisions, offrandes')",
 "ꜥbꜣ": "offering-stone, altar (noun m.; plural ꜥbꜣw; with the sceptre ꜥbꜣ as classifier; Maspero âbâouou 'tables d'offrandes') · a second word of the same spelling: to pass through (?) (verb)",
 "iwn": "pillar, column (noun m.; plural iwnw; written with the pillar as word-sign; Maspero anouou 'colonnes, stèles')",
 "ḫws": "to build (verb; also written ḫꜥs, with ꜥ where the word has w (?); Maspero khâousou 'bâtir, ériger')",
 "inr": "stone (noun m.; inr ḥḏ 'white stone'; Maspero anîrou 'pierre')",
 "qꜣb": "midst, middle (noun m.; m qꜣb 'in the midst of'; Maspero qâbou 'cercle, enceinte')",
 "bs": "to bring in, introduce; of the dead, to inter (?) (verb; Maspero besou 'introduire quelqu'un dans..., entrer') · a second word of the same spelling: flame (noun)",
 "inm": "skin, hide, fleece (noun m.; inmw, plural or collective; with the hide as classifier; Maspero anoumou 'peau, toison')",
 "nꜣ": "this, these (demonstrative; standing alone as a noun, 'this, this state of things') (?); Maspero reads the group with the next sign as one word, nâîou 'largesse (?)'",
 "ꜣw": "to be long, extended (verb ꜣwi; stative ꜣw 'is long, has lasted long'; the root of ꜣwt 'fullness')",
 "mḥꜥ": "to be concerned, take thought (for) (?) (verb; with the man with hand to mouth as classifier; Maspero maḥaâou 'se chagriner, être triste; chagrin, souci, tristesse, deuil'; perhaps the verb mḥ(i) 'be concerned for', with the arm not read (?); reading and sense uncertain)",
 # --- the narrative and Sinuhe's words (units 15-21)
 "šd": "to take, take away; to rescue (verb; šd m 'rescue from'; Maspero shadou 'prendre, enlever, délivrer') · to read out, recite (verb; of a letter or decree) (?)",
 "sꜣṯw": "ground, earth, soil (noun m.; also written with t, sꜣtw; Maspero sââouît 'sol')",
 "šnbt": "breast, chest (noun f.; Maspero shonbît 'buste, poitrine')",
 "nhm": "to rejoice, shout for joy (verb; Maspero nahâmou 'se réjouir, pousser des cris de joie') · a shout of joy (noun)",
 "ḏrḏry": "strange, foreign (adjective; f. ḏrḏryt; with the child with hand to mouth as classifier; Maspero zarzarouîtou 'litt. balbutiants, par suite barbares')",
 "m-ꜥ": "from, from the hand of (compound preposition: m 'in' + ꜥ 'arm'; nḥm m-ꜥ 'rescue from'; Maspero maâ 'de') · in the hand of, in the keeping of; with (m-ꜥ·f 'in his hand'; Maspero maâ-f 'avec lui')",
 # --- the letter: titles and gods (units 22-34)
 "ḥsi": "to praise, favour (verb); ḥsy, ḥsw 'favoured one', 'favoured of' (passive participle; Maspero hosouî Montou 'litt. celui que Montou chante, le favori de Montou')",
 "wꜣst": "Thebes (place name; Waset; nb wꜣst 'lord of Thebes', of Montu; Maspero ouâsouît 'le nome et la ville de Thèbes')",
 "imn": "Amun, the god of Thebes (god's name; 'the Hidden One'; nb nst tꜣwy 'lord of the throne of the Two Lands'; Maspero Amânou 'le dieu Amon') · a second word of the same spelling: to hide, conceal (verb)",
 "sbk": "Sobek, the crocodile god (god's name; sbk-rꜥ 'Sobek-Ra'; Maspero Sabqou 'à l'origine le crocodile, ici le dieu crocodile du Fayoum')",
 "ḥwt-ḥr": "Hathor, the goddess; literally 'the house of Horus' (goddess's name; Maspero Hâthor 'nom de déesse')",
 "itm": "Atum, the creator god of Heliopolis (god's name; also written tm, without the reed; Maspero Toumou 'nom du dieu d'Héliopolis qui représente le Soleil avant la création')",
 "psḏt": "the Ennead, the company of nine gods (noun f.; from psḏ 'nine'; Maspero pesit noutîrou 'la neuvaine des dieux, l'Ennéade')",
 "spdw": "Sopdu, the god of the East (god's name; 'the sharp one' (?); Maspero Sapdou 'nom du dieu adoré dans le nome Arabique, le dieu de l'Est')",
 "nfr-bꜣw": "Neferbau, a god (god's name; 'good of might' (?); Maspero nofir-bâiou 'bon par les âmes, nom d'un dieu')",
 "iꜣbty": "eastern; the Easterner (nisba adjective of iꜣbt 'east'; ḥr iꜣbty 'Horus the Easterner'; Maspero iâbiti 'l'Est, l'Orient', Har-iâbiti 'Horus l'Oriental')",
 "imḥt": "the Imhet (?), a cavern or region of the world below (place name; nbt imḥt 'the Lady of the Imhet', the uraeus (?); Maspero amamhît 'grotte, caverne', nabît amamhît 'la dame de la grotte')",
 "ḏꜣḏꜣt": "council, assembly of gods or magistrates (noun f.; Maspero zazânouîtou 'l'ensemble, l'assemblée des notables, des dieux')",
 "tpy": "first, foremost (adjective; nisba of tp 'head') · who is upon, over (f. tpt; ḏꜣḏꜣt tpt nwy 'the council which is over the flood'; Maspero tapouît nouî 'qui est sur l'inondation, qui préside à l'inondation')",
 "nwy": "flood water, the waters of the inundation (noun; Maspero nouî 'l'eau courante, l'eau de l'inondation')",
 "mnw": "Min, the god of Coptos and of the desert roads (god's name; Maspero Mînou 'le dieu Mînou du désert, adoré à Coptos et à Panopolis') · a second word of the same spelling: monument(s) (noun m.)",
 "ḥry-ib": "who dwells in, who is in the midst of (nisba adjective of ḥr-ib 'midst'; said of a god dwelling in a place; Maspero harouî-iâbou 'en parlant des dieux, celui qui réside dans une localité')",
 "wrrt": "Wereret, 'the Great One', a goddess, lady of Punt (goddess's name; Maspero Ouârourit 'nom d'une déesse du pays de Pouanît') · a second word of the same spelling: the Great Crown (noun f.)",
 "pwnt": "Punt, the land of incense on the Red Sea coast (place name; Maspero Pouanît 'la côte africaine de la mer Rouge')",
 "nwt": "Nut, the sky goddess (goddess's name; Maspero Nouît 'nom de la déesse du ciel')",
 "ḥr-wr": "Haroeris, 'Horus the Great', a god of the sky (god's name; ḥr-wr-rꜥ 'Haroeris-Ra'; Maspero Harouêrou 'Haroèris, Horus le Grand, dieu du ciel, adoré à Ombos')",
 "tꜣ-mri": "Egypt (place name; Maspero Tamouraî 'le Delta de la Basse-Égypte')",
 "wꜣḏ-wr": "the Great Green, the sea (noun m.; literally 'the great green'; iww nw wꜣḏ-wr 'the islands of the Great Green'; Maspero ouâz-ouêrît 'litt. le Très-Vert, la mer, plus spécialement la Méditerranée')",
 "wꜣs": "dominion, power (noun m.; ꜥnḫ wꜣs 'life and dominion'; written with the was-sceptre, which has the same name; Maspero ouâsou 'la puissance, la richesse, le bonheur') · also the was-sceptre (noun)",
 "ḥnty": "end, limit (noun m.; n ḥnty·s 'with no end to it'; Maspero ḥouanîti 'limite, extrémité, borne') · also a span of time, an age (?)",
 # --- the letter: the plea (units 35-62)
 "rḫyt": "common folk, subjects (noun f., collective; written with the lapwing; Maspero rakhouîtiou 'les sujets (de Pharaon)')",
 "sšsꜣ": "to make wise, instruct (verb; causative of šsꜣ 'be skilled, wise'; Maspero sâshsâou 'habileté')",
 "ḏs": "self (noun; with a suffix, ḏs·f 'himself, his own self'; Maspero zasou-f 'lui-même')",
 "mki": "Meki, an Asiatic chief of Qedem (personal name; Maspero Maâkouî 'nom d'un Asiatique, cheikh de Qadimâ') · a second word of the same spelling: to protect, guard (verb)",
 "ḫnty-ꜣiꜥwš": "Khenti-aiaush, a prince of Khent-kashu (personal name; 'he of Khent-' (?), the y of ḫnty not written; Maspero Khounti-iâoushou 'nom d'un prince de Khounti-kaoushou')",
 "ḫnt-kꜣšw": "Khent-kashu, a land or district of Syria (place name; Maspero Khounti-kaoushou 'nom d'un canton du Tonou Supérieur')",
 "mnws": "Menus, a chief from the lands of the Fenkhu (personal name; Maspero manousi 'nom de l'un des chefs que Sinouhît prend à témoin')",
 "fnḫw": "the Fenkhu, peoples of Syria (name of a people; Maspero fenoukhouîou 'nom donné à des peuples de la Syrie')",
 "tnw": "number, count; each, every (?) (noun; also written with the rope ṯ for t; Maspero tounouou 'comptes, nombres: tout ce qui'; sense uncertain) · a second word of the same spelling: where? (interrogative adverb)",
 "qmd": "to devise, contrive (?) (verb; with the man with hand to mouth as classifier; Maspero qâmadou 's'affliger, prendre le deuil'; reading and sense uncertain)",
 "rwd": "to go away, depart (?) (verb; written with the lion rw and the walking legs; perhaps akin to rwi 'go away'; Maspero reads the group aoudou 'se séparer, s'écarter de'; reading and sense uncertain) · a second word of the same spelling: to be firm, strong (verb; a spelling of rwḏ)",
 "rswt": "dream (noun f.; from rs 'wake'; Maspero rasouît 'rêve, songe')",
 "idḥy": "man of the Delta marshes, Delta-man (noun m.; nisba of idḥw 'the Delta marshes'; Maspero adḥouî 'l'homme d'Adḥou, l'homme du Delta')",
 "ꜣbw": "Elephantine, the town and island at the First Cataract (place name; Maspero Abou 'la ville et l'île d'Éléphantine')",
 "ḫꜣt": "marsh, marshland (?) (noun f.; s n ḫꜣt 'a man of the marsh'; the sense follows Maspero khâît 'le marais, la partie marécageuse de l'Égypte')",
 "tꜣ-ḫnty": "the Southern Land, Nubia (?) (place name; tꜣ 'land' with ḫnty 'southern'; Maspero ta-khonouîti 'le pays de Nubie')",
 "sḫs": "to run, hasten (verb; with the walking legs as classifier; Maspero's Glossaire has no entry)",
 "wpw-ḥr": "except, apart from; except that (compound preposition, also before an infinitive; from wpi 'part, separate' + ḥr 'face'; Maspero ouâpou ḥar 'excepté, mais')",
 "htht": "to run (?) (verb; reduplicated, with the walking legs as classifier; Maspero ḥéthâîtou 'courir')",
 "ḫrp": "to lead, direct; to be first, take charge (verb; Maspero kharpou 'être le premier, dominer, conduire') · director, one in charge (noun m.)",
 "qꜣ": "high, exalted (adjective; verb qꜣi 'be high'); qꜣ sꜣ 'high of back', haughty (Maspero qâouî-sâ 'orgueilleux')",
 "ntk": "you (2nd masc. sg. independent pronoun; ntk + participle 'it is you who …'; ntk N 'you are N'; Maspero naîtouk 'toi, tu (pronom absolu)')",
 "ḥbs": "to clothe, cover (verb); clothing, cloth (noun; with the cloth as classifier; Maspero ḥabousou 'étoffe, vêtement, voile')",
 "wbn": "to rise, shine forth (verb; of the sun; Maspero oubenou 'se lever, briller (soleil)')",
 "itrw": "river; the Nile (noun; Maspero iâtourouou 'cours d'eau, fleuves, canaux')",
 "swri": "to drink (verb; the final i sometimes written before the endings; Maspero sâouârît 'boire')",
 "ḫnm": "to smell, breathe in (verb; written with the nose; Maspero khanoumou 'respirer, flairer, souffler fortement')",
 "swḏ": "to hand over, bequeath (verb; infinitive swḏt; Maspero sâouâzît 'léguer')",
 "ḏꜣtyw": "dependants, retainers (?) (noun m. pl.; with a man and a woman as classifiers; Maspero zaâtiou (?) 'compagnons, hommes-liges, comtes'; the reading is his, the bird printed first does not itself give ḏꜣ; reading and sense uncertain)",
}

B = {  # new senses appended to the whole known entry
 "m": "of (of the material: m nbw 'of gold') · according to (m mrwt·f 'according to his wish')",
 "fḫ": "to cast off, lose (Maspero 'fakhou-nak bââhouît, tu as dépouillé la virilité')",
 "sbi": "to pass on, go over (to a new state) (?) (sbi r imꜣḫt 'pass on to the honoured state'; Maspero 'tu as passé à l'état de féal')",
 "imꜣḫ": "also written imꜣḫt, the honoured state of the blessed dead (Maspero amâkhouît 'féauté, état du féal')",
 "·ti": "also written t alone; perhaps also with a plural subject (?)",
 "wi": "a second word of the same spelling: mummy-case, coffin (noun m.; with the mummy as classifier; Maspero ouî 'cercueil en forme de gaine, gaine de momie')",
 "wḏꜣ": "the going, the funeral procession (the infinitive used as a noun; Maspero ouâzâou 'convoi funèbre, trépas')",
 "rꜣ": "opening, door (r rꜣ 'at the door of'; Maspero ra 'ouverture, porte')",
 "nis": "to call out, read out (a list) (Maspero naîsou 'appeler à haute voix, faire l'appel, proclamer, annoncer')",
 "wnn": "the form of wn that makes a noun clause, 'that … is' (Maspero ouânounou 'être (tandis que)')",
 "sr": "a third word of the same spelling: ram (noun m.; with the ram as classifier; Maspero saraî 'bélier')",
 "ḏr": "a second word of the same spelling: to wrap, swathe (?) (verb; with a looped cord as classifier; Maspero zarou (?) 'envelopper, ensevelir'; reading and sense uncertain)",
 "ḥwi": "ḥwt tꜣ 'striking the earth', tramping the land, roaming (?)",
 "sw": "also himself (of the subject, after the verb: mꜣꜣ sw 'sees himself')",
 "th": "also written thꜣ (Maspero tahâou)",
 "bꜣk": "to work, serve (verb; participle bꜣk 'one who works', bꜣk n·f 'one who works for him'; Maspero bâoukou 'travailler, fabriquer')",
 "wꜣḥ": "wꜣḥ-ib 'patient of heart', kindly, forbearing (Maspero ouâhou-iâbou 'litt. posé de cœur, gracieux, amical')",
 "mitt": "also written mitw; an equal (mitw rꜥ 'the likeness of Ra')",
 "smi": "report; answer, reply to a letter (noun m.; smi n wḏ 'the answer to the decree')",
 "wr": "greatly, very (the adjective used as an adverb: nfr wr 'very good'; Maspero nofir-ouêrou 'très bon')",
 "smsw": "the Eldest, Semsu, a name given to several gods, Thoth above all (god's name; Maspero sâmsouou 'le vieux, l'aîné')",
 "ẖnm": "ẖnm X m 'join X with', give X a share in (?)",
 "ḏt": "ḏt alone as an adverb, for ever (Maspero zâît 'éternellement, à jamais')",
 "wꜥf": "to subdue (Maspero ouâfou 'frapper, châtier, soumettre')",
 "šni": "a second word of the same spelling: to encircle, go round (verb; šnnt itn 'what the sun-disk encircles'; Maspero shanounouît 'cercle, parcours en cercle')",
 "imntt": "also written imnt; the West as the land of the dead (Maspero Amentit 'l'Occident, l'Ouest (lecture incertaine)')",
 "siꜣ": "perception, understanding (noun m.; nb siꜣ 'lord of perception'; Maspero sâî 'connaissance, sagesse')",
 "ꜥꜣ": "to make oneself great, boast (?) (verb; with the man with hand to mouth as classifier)",
 "nḏ": "nḏ rꜣ 'consult, take counsel' (?) (Maspero nazou-ra 'discuter, délibérer')",
 "mrwt": "wish, pleasure (m mrwt·f 'according to his wish'; Maspero 'me marouîte-f, à son bon plaisir')",
 "ist": "also written is, without t",
 "sšmw": "also written sšm; manner (mi sšm 'after the manner of')",
 "m-sꜣ": "over, in charge of (?) (of one set at the back of a group as its head)",
 "ꜣḫt": "of the king's court (?) (Maspero 'horizon; ici la cour')",
 "nftft": "to quiver, twitch (?) (Maspero 'ramper; ici tressauter')",
 "st": "also written ist, with the reed-bundle is (Maspero isît 'siège, place, habitation')",
 "špss": "noble, august (adjective; from špss 'be noble'; Maspero shapsousou 'auguste, vénérable')",
}

D = {
 "mḥꜥ": "Review 1a asks the glosser and coordinator to choose the key: mḥꜥ (the drafter's, after Maspero's maḥaâou, but not confirmed as a word) or mḥi 'be concerned for' with the arm not read. units.json keeps mḥꜥ and the glosser may not change it; the entry gives both with (?). If the coordinator rekeys to mḥi, the entry moves with it.",
 "iwn": "The sense 'pillar, column' is the word's; the doubt is the reading of the sign (coded O26 approx, the stela) at unit 9, read as the pillar O28 by review 1a after the readers' description and Maspero's anouou. The (?) stays in the unit, not in the entry.",
 "tnw": "Review 1b lists tnw as a known key (Ani 'where?') that needs broadening; it is not in this part's known-lemmas.json, so it is a new entry here, with 'number; each (?)' first and Ani's 'where?' as a second word of the same spelling.",
 "ḫmt": "(known lemma) Review 1b flags ḫmt 'think' beside the numeral 'three'. The known entry already has both ('three (numeral) · a second word of the same spelling: to think, expect, intend (verb)'), so it is not broadened.",
 "rwd": "rwd 'go away (?)' (unit 45) rests on the drafter's reading of the lion E23 as rw against Maspero's aoudou; Ani has the same key rwd for 'be firm' (a spelling of rwḏ), kept here as a second word.",
 "qmd": "'Contrive (?)' rests on the classifier and the object s; Maspero's qâmadou is 's'affliger, prendre le deuil'. Both are in the entry.",
 "ḏꜣtyw": "The reading is Maspero's zaâtiou (?), with a question mark of his own; the bird (coded G41) does not give ḏꜣ. Reading and sense both rest on him and on the classifiers of people.",
 "šd": "'Read out' (unit 15) rests on the construction (sḏm·n·tw·f of a decree, n·i 'to me'); Maspero has 'délivrer, remettre' there. The entry gives it with (?).",
 "nꜣ": "The split of Maspero's one word nâîou 'largesse (?)' into nꜣ + ꜣw (unit 13) is the drafter's, accepted by review 1a; the entry marks it (?).",
 "ḫꜣt": "'Marsh' follows Maspero's khâît only; the word is printed from the Ramesseum papyrus (his note 2).",
 "bꜣḥ": "The reading bꜣḥwt 'virility' is filed under the key bꜣḥ, which Ani uses for 'presence'; the entry gives 'phallus' and bꜣḥwt with Ani's word as a second word of the same spelling.",
 "sfṯ": "Unit 8's sfꜣ 'slaughter' (Maspero sâfaou) is filed under the same key as unit 2's sft 'sefet-oil'; the entry gives both as two words of the same spelling, the verb's spelling sfꜣ with (?).",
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
