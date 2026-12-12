"""Build drafts/sinuhe-06/gloss.json and check it against units.json / known-lemmas.json.
Run from drafts/sinuhe-06: python3 scripts/gloss.py
Adapted from sinuhe-05's scripts/gloss.py. Senses checked against units.json after review pass 1 (review-1a.md,
review-1b.md) and Maspero's Glossaire French as the packet gives it. Where the Book of the Dead of Ani (the published
ani-*.json glossaries) already has the key, its entry is taken over whole and widened for this part, so the two works
read alike."""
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
 # --- the household handed on and the journey north (units 0-12)
 "bnr": "sweet (adjective; ḫt bnr 'sweet tree', a fruit tree, the date-palm (?); written with the fruit sign as classifier; Maspero bounirai 'doux (des arbres fruitiers, de préférence des dattiers)'; the root of bnrt 'sweetness')",
 "ḥdb": "to halt, make a stop on a journey (verb; ḥdb ḥr 'halt at'; with the walking legs as classifier; Maspero ḥadabou 'arriver à ... (avec ḥar), faire étape')",
 "wꜣwt-ḥr": "the Ways of Horus, the frontier post on the eastern edge of Egypt (place name; wꜣwt 'roads' with the god's name ḥr written first by honour; Maspero 'les Chemins d'Horus, localité sur la frontière orientale de l'Égypte')",
 "pẖrt": "the patrol, the men who go the rounds (?) (noun f., collective; from pẖr 'go round'; with an archer and a man as classifiers; Maspero pakhouraatiou 'les garde-frontières, les garde-côtes, litt. les hommes qui font la ronde')",
 "imy-r": "overseer, 'he who is in the mouth' (title, noun m.; the nisba imy of the preposition m with rꜣ 'mouth'; stands before the thing overseen; also written with the owl m and the mouth r alone; imy-r sḫtyw 'overseer of the field-workers'; Maspero mirou 'directeur, administrateur')",
 "sḫty": "field-worker, peasant (noun m.; plural sḫtyw; nisba of sḫt 'field'; Maspero sakhâitiou 'paysans, fellahs')",
 "ꜣtp": "to load, be laden (verb; with the man carrying a load as classifier; Maspero âtpouît 'charger')",
 "dm": "to be sharp; to pierce, cut (verb; Budge: ṭemu) · to pronounce, utter (a name) (dm rn 'pronounce the name', call by name; Maspero doumou 'couper, aiguiser (doumouît rinou-k, énonce ton nom)', 'interpeller')",
 "fꜣi": "to lift, carry (verb; Budge: fa) · to carry off, bear along (of the wind; Maspero fâou 'porter, emporter')",
 "šbb": "to mix, knead (?) (verb; Maspero shâboubou 'mêler, changer (?), plutôt approvisionner'; sense uncertain)",
 "ꜥtḫ": "to press out, brew (beer) (?) (verb; with a working man as classifier; Maspero âtoukhou 'pétrir, brasser, masser'; sense uncertain)",
 "iṯ-tꜣwy": "Itj-tawy, 'Seizer of the Two Lands', the royal residence of the Twelfth Dynasty (place name; from iṯi 'seize' and tꜣwy 'the Two Lands'; Maspero Taitou-tâouî 'celle où sont saisies les deux terres, résidence des Pharaons de la XIIe dynastie')",
 "dwꜣ": "to adore, praise, worship (verb; of a god) · also dwꜣw, adoration, praise (noun from it) · dwꜣt, adoration (?) (noun f. from the verb; Maspero dâouît 'adorer') · a second word of the same spelling: morning, the early morning (noun m.; with the sun as classifier; Maspero dâouî 'le matin')",
 "iꜣš": "to call, summon (verb; iꜣš n 'call to'; with the man with hand to mouth as classifier; Maspero iâshou 'appeler à voix haute, convoquer')",
 "fdw": "four (numeral; written with four strokes; Maspero fadouou 'quatre')",
 # --- the palace and the audience (units 13-25)
 "dhn": "to touch with the brow, bow down (?) (verb; the reading and sense are not sure; Budge: ṭehen) · dhn tꜣ 'touch the ground with the forehead' (with the head as classifier; Maspero dahânou 'saluer du front, toucher du front')",
 "wmtt": "a thick-walled place in the palace: gateway, recess (?) (noun f.; from wmt 'thick'; with the house as classifier; Maspero oumaitit 'l'épaisseur, la salle épaisse (salle du palais royal)'; sense uncertain)",
 "wꜣḫ": "columned hall (noun m.; with a clump of papyrus and the house as classifiers; Maspero ouâkhou 'salle à colonnes, salle d'audience')",
 "ḏꜥm": "fine gold, electrum (noun m.; with the collar of gold as classifier; also written with the was-sceptre (?); Maspero ouâsemou 'or, peut-être électrum, vermeil')",
 "dwn": "to stretch out, straighten; to raise up (?) (verb 3-lit.; Budge: ṭunu 'stretch out', 'make to rise') · stative, stretched out, lying at full length (Maspero dâounou 's'étendre, s'allonger')",
 "bꜣḥ": "presence (noun; m-bꜣḥ 'in the presence of'; imyw-bꜣḥ 'those who are in the presence'; with the phallus as classifier; Budge: baḥ; Maspero bahou 'en présence de, devant') · a second word of the same spelling: phallus (noun m.; whence bꜣḥwt 'virility')",
 "wšd": "to address, speak to, greet (verb; with the man with hand to mouth as classifier; Maspero ouâshadou 'interpeller')",
 "ꜥḫḫw": "dusk, darkness (noun m.; with the sky of night as classifier; Maspero âkhoukhou 'nuit, obscurité; aveuglement, vertige')",
 "bꜣ": "ba, soul; the Ram, the ba-ram of Mendes (noun) · of a living person, the ba, his power to act and move (Maspero baî 'l'âme')",
 # --- the king's words and Sinuhe's answer (units 26-38)
 "iꜣwt": "office, rank, dignity (noun f.) · a second word of the same spelling: old age (noun f.; written with the bent old man as classifier; pḥ iꜣwt 'reach old age'; Budge: àaut, 'the old man'; Maspero iâouît 'vieillesse')",
 "šrr": "to be small, little (adjective-verb; with the small bird as classifier; Maspero sharaou 'petit')",
 "sḫpr": "to bring into being, create; to bring about (verb; causative of ḫpr; Maspero sakhopir 'faire être, produire')",
 "m-bꜣḥ": "in the presence of, before (compound preposition: m 'in' + bꜣḥ 'presence', written with the phallus sign bꜣḥ; Maspero me-bahou 'en présence de, devant')",
 "qmꜣ": "to create, produce, bring forth (verb) · a creation, a thing formed (?) (noun from the verb; Maspero qâmamou 'forme')",
 # --- the queen and the king's children (units 39-47)
 "mḏyt": "a cry, outcry (?) (noun f.; with the man with hand to mouth as classifier; Maspero gives no reading, 'cri, clameur (lecture incertaine)'; reading and sense uncertain)",
 "mꜣꜥt": "truth, right order (maꜥat) · also Maat, the goddess of truth and right order (god's name; the seated goddess with the feather) · m mꜣꜥt 'in truth, truly' (Maspero mââît 'vérité, exactitude, justice')",
 "mnit": "menit, the bead necklace with a counterpoise, shaken as a rattle in the cult of Hathor (noun f.; with the counterpoise as classifier; Maspero manaît 'les crotales, le fouet magique')",
 "sššt": "sistrum, the sacred rattle of Hathor (noun f.; also written sšš, without t; with the sistrum as classifier; Maspero sashashou 'sistre', sashashouît 'jouer du sistre')",
 "mꜥs": "to bring forward, present; to pass, file past (?) (verb; with the walking legs as classifier; Maspero maâsi 'passer, défiler, faire passer devant quelqu'un, amener, apporter'; reading and sense rest on him)",
 # --- the children's song (units 48-63)
 "ḫkr": "to adorn, deck (verb); ḫkrw 'ornaments, insignia' (noun m. plural; Budge: χakeru, 'splendours') · also ḫkryt (?), ornaments (noun f. plural (?); also written with ẖ for ḫ; Maspero khakarouîtou 'ornements, parures')",
 "nbwt": "the Golden One, a name of Hathor (goddess's name; from nbw 'gold'; Maspero noubouît 'une des formes d'Hathor')",
 "sbꜣ": "door, gate (noun) · a second word of the same spelling: star (noun m.; written with the star sign; plural sbꜣw; nbt sbꜣw 'the Lady of the Stars'; Maspero sibâou 'étoile')",
 "šmꜥs": "the White Crown, the crown of the South (?) (noun; Maspero qâmâousi (?), shâmâousi (?) 'la couronne du Midi, la couronne blanche'; reading and word uncertain)",
 "mḥs": "the Red Crown, the crown of the North (?) (noun; with the water and a seated figure as classifiers; Maspero mahousi 'la couronne du Nord, la couronne rouge'; reading and word uncertain)",
 "wꜣḏyt": "Wadjet, 'the Green One' (from wꜣḏ 'green'), the cobra goddess of Lower Egypt (goddess's name; Budge: Uat'it) · the uraeus on the king's brow (also written with the papyrus stem alone, the ending not written (?); Maspero ouâzou 'l'uræus royal')",
 "pwt": "harm, misfortune (?) (noun f.; with the bad bird as classifier; Maspero mâpouît 'peut-être un événement fâcheux, un désastre', read with the owl; reading and sense uncertain)",
 "hꜣy": "cries of joy, jubilation (noun; Budge: hai) · also written hy, without ꜣ (with the man with hand to mouth as classifier; Maspero hâî 'crier, pousser des acclamations')",
 "šsr": "arrow (noun m.; with the arrow as classifier; Maspero shasarou 'javeline, lance')",
 "itmw": "lack of breath, being at an end (?) (noun; from tm 'be complete, come to an end' (?); with the bad bird as classifier; Maspero atoumouou 'ceux qui sont en perdition', from atoumou 's'achever, s'anéantir, se perdre'; sense uncertain)",
 "·n": "we, us, our (1st person plural suffix pronoun; water sign with plural strokes)",
 "ḫnt": "a dwelling or building (?) (noun; written with the nose sign ḫnt, t and the house plan; reading and sense doubtful; Budge: χent, 'dwelling-place') · a second word of the same spelling: gift, favour (?) (noun f.; with an arrow, a flat sign and strokes as classifiers; Maspero khounouîtou 'grâce'; reading and sense rest on him)",
 "sꜣ-mḥy": "Simehi (personal name; 'son of the North (?)', a name made on the pattern of sꜣ-nht; Maspero Samahaî, Simahî 'le fils du Nord, variante du nom de Sinouhît')",
 "ṯꜣyt": "paleness, blanching (?) (noun f.; with the bad bird as classifier; Maspero tâît 'blêmissement, tristesse (?)'; reading and sense rest on him)",
 "dgi": "to look, look at, behold (verb; also written dgg, and dg; with the eye as classifier; Maspero dagâou 'voir, apercevoir')",
 # --- the king's order (units 64-67)
 "mm": "among, between (preposition; the doubled m; also written with the arm after each owl; Maspero maâ-maâ 'forme redoublée de la préposition maâ: entre, parmi')",
 "·tn": "you, your (2nd person plural suffix pronoun)",
}

B = {  # new senses appended to the whole known entry
 "ir": "irt, task, duty, what one has to do (?) (noun f., from iri; Maspero araît 'métier, fonction, occupation, devoir')",
 "m": "a further word of the same spelling: do not! (the negative imperative, the imperative of the negative verb imi) (?)",
 "ꜥḥꜥw": "a third word of the same spelling: cargo ship, transport ship (noun m.; plural ꜥḥꜥw; with the boat as classifier; Maspero âḥâouou 'chaland, navire de charge')",
 "ḥmw": "a second word of the same spelling: craftsman, artisan (noun m.; plural ḥmww; written with the drill ḥm; Maspero ḥamouou 'artisans, gens de métier')",
 "šsp": "a second word of the same spelling: image, statue (noun m.; plural šspw; Maspero shapou 'image, figure, peut-être les sphinx')",
 "mꜣꜥ": "a second word of the same spelling: side, edge (noun m.; tp mꜣꜥ 'at the head of the side', beside; Maspero mââou 'côté')",
 "ḫsf": "to meet, go to meet (ir ḫsfw 'make the meeting of', go to meet; Maspero khasfou 'faire rencontre de, aller à la rencontre de') · to rebuff, punish (?)",
 "stꜣ": "to lead, conduct, usher in (a person) (Maspero satâou 'conduire') · of the ba, to be drawn away, fail, faint (?) (Maspero satâouît 'passer, défaillir')",
 "ꜣd": "of the limbs, to fail (?)",
 "st": "st wrt 'the great seat', the throne (Maspero 'isâît ouêrît, le grand siège: le trône')",
 "ꜥ": "a second word of the same spelling: to cry out, complain (?) (verb; with the man with hand to mouth as classifier; Maspero âou 'crier, se plaindre'; reading and sense rest on him)",
 "n": "not, there is no (?) (before a noun, or denying an adjectival or nominal sentence: n šrr 'it is not small'; n … pw 'it is not …')",
 "mk": "mṯ, its form when a woman is spoken to (Maspero maâ-ît 'voici pour toi (fém.)')",
 "snḏ": "snḏw, a fearful man, coward (noun m.; Maspero sanadoui 'peureux, lâche')",
 "wšb": "answer, reply (noun m.; Maspero ouâshabou 'réponse')",
 "mri": "mrt, wish, pleasure (the infinitive used as a noun; m mrt·f 'according to his wish'; Maspero marouît 'bon plaisir')",
 "sbḥ": "a cry, shriek (noun, from the verb)",
 "·k": "also written ·ky after a dual noun (ꜥwy·ky 'your two arms')",
 "twt": "a second word of the same spelling: to be gathered, assembled; to be alike (?) (verb; with the standing mummy as classifier; Maspero taoutou 'être établi')",
 "sfḫ": "a second word of the same spelling: to loosen, release, let go (verb; causative of fḫ 'loosen'; Maspero sâfakhou 'délier, lâcher')",
 "rwi": "with an object, to leave (a place)",
 "tni": "the infinitive tni used as a noun, old age (Maspero teni 'le vieillir, la vieillesse')",
 "r": "until (r + infinitive with its subject: r pḥt·i 'until I reached') · because of, for (?) (of the cause)",
 "sḏm·tw·f": "also written t alone (?)",
 "rḫ": "to tell apart (rḫ X r Y 'know X from Y')",
}

D = {
 "bꜣḥ": "sinuhe-05's 'virility' is published under bꜣḥwt (known-lemmas.json); bꜣḥ is now the Ani key, 'presence' (m bꜣḥ·f, unit 17), with Ani's entry taken over whole, Maspero's bahou added, and the phallus (from the bꜣḥwt entry) as a second word of the same spelling.",
 "dwꜣ": "The drafter keys both 'morning' (unit 11, Maspero dâouî) and dwꜣt 'adoration (?)' (unit 67) under dwꜣ, Ani's key for 'adore'. Ani keys 'tomorrow, the morning' as dwꜣw and dwꜣt as the Duat. The entry gives morning as a second word of dwꜣ; if the coordinator rekeys unit 11 to dwꜣw, that sense leaves this entry.",
 "mm": "Ani has mmꜥ for a group 'written with two owls and the arm', taken there as 'since (?)'. Here the arm follows each owl (unit 65) and Maspero has maâ-maâ 'entre, parmi'; the drafter keys mm, which keeps it apart from Ani's word.",
 "šrr": "Ani has šri 'little, small'. The drafter keys šrr (Maspero sharaou, the second r not written); kept as a separate key, as the units have it.",
 "fdw": "Ani has ifdw 'the four quarters', from ifd 'four'. The numeral here is keyed fdw after Maspero's fadouou and the say `fedu`; whether the numeral should be keyed ifd is for the coordinator.",
 "ḫnt": "Ani's ḫnt is 'a dwelling (?)'; this part's word (Maspero khounouîtou 'grâce') is added as a second word of the same spelling, both doubtful.",
 "dm": "Ani's dm is 'be sharp; cut'. 'Pronounce (a name)' rests on dm rn and Maspero's own gloss of the second place ('énonce ton nom'); the unit 7 reading of the stick as the knife stays (?) in the unit, not in the entry.",
 "itmw": "'Lack of breath' is the units' sense (unit 59, after nfw 'breath'); Maspero has 'ceux qui sont en perdition'. Both are in the entry, with (?).",
 "wꜣḏyt": "Unit 54 writes the papyrus stem alone (Maspero ouâzou 'l'uræus royal'); the drafter keys it to Ani's goddess Wadjet. The entry keeps Ani's whole and adds the uraeus.",
 "ḫkr": "Unit 49's ẖkryt is written with F32 ẖ for ḫ and a feminine plural ending; the entry gives ḫkryt (?) beside Ani's ḫkrw.",
 "pwt": "The split of Maspero's one word mâpouît into m + pwt is the drafter's, accepted by review 1b; the reading pwt rests on it.",
 "n": "(known lemma) The broadening for n before a noun or a nominal sentence is marked (?): the D35 N35 group is read n pending the owner's ruling (QUESTIONS 2026-12-12).",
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
