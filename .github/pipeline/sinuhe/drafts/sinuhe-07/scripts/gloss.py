"""Build drafts/sinuhe-07/gloss.json and check it against units.json / known-lemmas.json.
Run from drafts/sinuhe-07: python3 scripts/gloss.py
Adapted from sinuhe-06's scripts/gloss.py. Senses checked against units.json after review pass 1 (review-1.md) and
Maspero's Glossaire French as the packet gives it. Where the Book of the Dead of Ani (the published ani-*.json
glossaries) already has the key, its entry is taken over whole (the fullest published form) and widened for this part
(AW below), so the two works read alike."""
import json, sys, glob, os
from collections import OrderedDict
u = json.load(open('units.json')); k = json.load(open('known-lemmas.json'))
ROOT = os.path.abspath(os.path.join(os.getcwd(), '..', '..', '..', '..', '..'))


def collect():
    need = OrderedDict(); used = OrderedDict()
    for si, s in enumerate(u['sentences']):
        for w in s['words']:
            for m in w.get('morph', []):
                L = m['lemma']
                d = need if L not in k else used
                d.setdefault(L, []).append((si, w['reading'], m.get('gloss', '')))
    return need, used


def ani_entries():
    """The fullest published Ani entry for each key (the later parts widen the earlier)."""
    a = {}
    files = sorted(glob.glob(os.path.join(ROOT, 'ani-*.json')))
    assert files, 'no ani-*.json under ' + ROOT
    for f in files:
        g = json.load(open(f)).get('glossary') or {}
        for L, v in g.items():
            if len(v) > len(a.get(L, '')):
                a[L] = v
    return a


KNOWN = k
ANI = ani_entries()

E = {
 # --- the palace and the prince's house (units 0-6)
 "sqbbwy": "cool room, a pavilion for taking the cool (noun; formed from the causative of qbb 'be cool'; with the water jar, the water and the house as classifiers; Maspero sâqboubouî 'kiosque, pavillon où prendre le frais')",
 "sḏꜣwt": "sealed goods, valuables kept under seal (?) (noun f. pl.; written with the seal on its cord, t and strokes; Maspero sazâouitou (?) 'les choses du sceau, les biens, les approvisionnements enfermés sous le sceau'; the group might also be read ḫtmt, from ḫtm 'seal', with the same sense)",
 "pr-ḥḏ": "the Treasury, 'the White House' (?) (noun m.; the mace ḥḏ written between two houses, the second taken as classifier; Maspero reads a dual, parouî-ḥazouî 'les deux maisons blanches, le trésor'; whether one house or two is meant is uncertain)",
 "sšr": "linen (?) (noun m.; written with the tied linen bag, a stroke, the papyrus roll and strokes; sšr nswt 'the king's linen' (?); Maspero reads the group shasou 'espèces, sortes, qualités'; reading and sense uncertain)",
 "ibꜣ": "servant, a man of a trade (?) (noun m.; written with the jar-shaped heart ib, ꜣ and a seated man; Maspero abou, iâbou 'homme de métier, artisan', 'domestique'; the word is not otherwise met in these parts, and its reading and sense rest on him)",
 # --- the toilet and the bed (units 7-12)
 "ḏꜣꜥ": "to shave (?) (verb; the bird read ḏꜣ after Maspero's letters (his z is ḏ), as in sinuhe-05's ḏꜣtyw, then ꜥ; Maspero zâou 'se raser, s'épiler (?)'; reading and sense rest on him)",
 "ꜥꜥb": "to comb (verb; with the stick and the arm as classifier; Maspero ââbou 'peigner')",
 "sbwt": "dirt, grime (?) (noun f., plural in form (?); written with the bolt on walking legs (sb), t; with the bad bird as classifier; Maspero sibouîtou, sabouîtou 'crasse, saleté')",
 "ḥnkyt": "bed, couch (noun f.; with the bed and the cloth as classifiers; Maspero ḥounkaît 'lit, couche')",
 "mrḥt": "oil, ointment (noun f.; with the oil jar as classifier; mrḥt n ḫt 'oil of wood', oil from trees; Maspero marouḥît 'onguent, huile', marouḥouîtou ne-khaît 'les huiles d'arbre')",
 # --- the house rebuilt and the meals (units 13-18)
 "brwt": "builders, workmen (?) (noun m. pl.; read as printed, the foot b, a lying lion with a bar (rw), t, with grains and a man as classifiers; Maspero bâatiou 'briquetiers', and his own footnote calls the reading of the group uncertain; the sense is taken from qd 'build' after it)",
 "srwḏ": "to make firm, strengthen, restore (verb; causative of rwḏ 'be firm'; written s, r, the hand d for ḏ and the cord on a stick wḏ; Maspero sâroudou 'rendre vigoureux, consolider')",
 "mꜣwt": "what is new (noun f.; from mꜣw 'new'; m mꜣwt 'anew, afresh'; Maspero me-mâouit 'de nouveau, à neuf')",
 # --- the pyramid and its overseers (units 19-26)
 "ṯtḥw": "surveyors (?) (noun m. pl.; read as printed, ṯ, t, ḥ, w, with the arm, a man and strokes as classifiers; imy-r ṯtḥw 'overseer of the surveyors'; Maspero tathouou 'arpenteurs'; reading and sense rest on him)",
 "nꜥꜥ": "to draw, paint, write (?) (verb; written n and two arms ꜥꜥ; with the scribe's palette as classifier; Maspero naââou 'dessiner, peindre, écrire'; the sense rests on him and on the classifier)",
 "ẖrty-nṯr": "stonemason, quarryman, worker of the necropolis (noun m.; 'one of the god's domain' (?), nṯr written first by honour; plural ẖrtyw-nṯr; Maspero kharâtiou-noutir 'carriers, maçons, surtout ceux de la nécropole')",
 "kꜣwty": "workman, porter, labourer (noun m.; plural kꜣwtyw, w and y not written; from kꜣt 'work'; with a man carrying a load as classifier; Maspero kâouâtiou 'travailleurs, ouvriers')",
 "sḫꜥw": "choice materials, fine materials (?) (noun m. pl.; formed with s from ḫꜥ 'appear, shine' (?); with the papyrus roll and strokes as classifiers; Maspero sâkhâouou 'les matériaux de choix (?)'; reading and sense rest on him)",
 "ḫnt-š": "garden, wooded ground, pleasure-ground (?) (noun; written as ḫnt 'front' (the jar, n, t and the nose) followed by the pool š; a reading of all the signs as one word, not otherwise met in these parts; Maspero khounouît, subst. fém., 'terrain boisé, bois'; reading and sense uncertain)",
 # --- the statue and the end (units 27-32)
 "šnḏyt": "kilt, the short skirt worn by men (noun f.; also written with d for ḏ, šndyt; with the kilt as classifier; Maspero shandouît 'la shenti, le jupon court des Égyptiens')",
 "šwꜣ": "poor man, humble man (noun m.; plural šwꜣw; with the bad bird, a man and strokes as classifiers; Maspero shouâou 'pauvre, misérable')",
}

AW = {  # keys the published Ani glossaries already have: Ani's entry whole, then " · " and this part's sense
 "ꜥḫm": "the divine image also written with ẖ for ḫ (ꜥẖmw), with grains and strokes as classifiers; ꜥḫmw nw pt 'images of heaven' (?) (Maspero âkhamouou 'ornements, images surtout des dieux')",
 "ꜥntyw": "masculine; written with the buzzard, with the jar as classifier (Maspero ânaatiou 'myrrhe')",
 "šnw": "a second word of the same spelling: hair (noun m.; with the lock of hair as classifier; Maspero shanou 'poil, cheveu')",
 "sd": "a second word of the same spelling: to be clothed, put on clothing (?) (verb; sd m 'clothe oneself in'; with the cloth as classifier; Maspero sadou 'se revêtir, se vêtir (avec me)')",
 "šꜥy": "also written šꜥ, the y not written, and with the pool of water for š (Maspero shââouî 'sable, et par suite désert')",
 "wrḥ": "the participle wrḥ, 'one who anoints, smears himself' (with the jar as classifier; Maspero ouâraḥou 'oindre, parfumer')",
 "šꜣbw": "a second word of the same spelling: food, choice dishes (?) (noun m.; with a food sign, grains and strokes as classifiers; Maspero shâbou 'mets fins, friandises')",
 "ḥrt": "a second word of the same spelling (?): the necropolis, 'the upper place' (?) (noun f.; with the sky and the hill-land as classifiers, or the sky alone; Maspero Haraouît 'la supérieure, un des noms qu'on donnait aux nécropoles')",
 "ꜣḥt": "plural ꜣḥwt (noun f.; with the hill-land as classifier; Maspero âhouîtou 'champs, terres cultivées')",
}

B = {  # new senses appended to the whole known entry
 "m": "of, with (of the material: m inr 'of stone', m nbw 'with gold'; Maspero 'de, par, avec')",
 "ḥr": "at (of a place or a task: ḥr irt·f 'at his duty'; ntyw ḥr X 'who are at X') · from, off (swꜣ ḥr 'pass from') (?)",
 "n": "in (of time: n hrw 'in a day', a day)",
 "m-ḫt": "afterwards (as an adverb, without a following noun; with the walking legs as classifier; Maspero me-khaîtou 'après')",
 "r": "for, to fetch (of what one goes after) (?)",
 "pr": "the house of a tomb, its chapel (?)",
 "im": "im, the form of the preposition m before a suffix (im·f 'in it', im·s 'with it'; Maspero amou-f 'en lui', amou-s 'avec elle')",
 "tpy": "tpt, finest oil, oil of the first quality (the feminine used as a noun; with the oil jar as classifier; Maspero tapouâtiou 'essences fines, primes essences')",
 "ꜥt": "a second word of the same spelling: room, chamber (noun f.; with the house as classifier; Maspero âît 'maison, chambre')",
 "nb": "owner (nb š 'owner of a garden plot (?)'; Maspero nabou-shâi 'maître d'un domaine')",
 "gs": "a second word of the same spelling: to anoint, rub (verb; with the arm as classifier; Maspero gâsou 'frotter, oindre (avec me)')",
 "ḫt": "a fourth word of the same spelling: to carve, engrave (verb; with the blade and the arm as classifiers; Maspero khaîtou 'graver')",
 "š": "a garden plot, an estate (?) (Maspero shâî 'puits, étang, lac, puis ouady, domaine')",
 "qd": "a second word of the same spelling: to build (verb; with the builder as classifier; Maspero qâdou 'bâtir, construire')",
 "ꜣb": "a second word of the same spelling: to stop, cease (?) (verb); ꜣbw, a stop, pause (noun m.; irt ꜣbw 'make a pause'; with the walking legs as classifier; Maspero âbou 's'arrêter, se poser, cesser')",
 "mr": "a third word of the same spelling: pyramid (noun m.; plural mrw; with the pyramid as classifier; Maspero mirou 'pyramide, mastaba surmonté d'une pyramide')",
 "šsp": "šsp sꜣṯw 'take the ground', lay out a site (?)",
 "sḏꜣwty": "sḏꜣwtyw, sealers, men of the treasury (?) (plural; Maspero 'hommes au collier et au sceau')",
 "ḏꜣi": "to cross, travel through (a land) (?) (ḏꜣt tꜣ; Maspero zâouî 'passer, franchir un cours d'eau, voyager dans un pays')",
 "rwḏ": "r rwḏ 'to make firm' (?), after a verb of giving (Maspero raoudou 'être fort, être vigoureux')",
 "ẖrt": "of a house or tomb, what it needs, its furnishings (?) (Maspero kharouît 'dépendances, propriétés, besoins')",
 "twt": "statue, image (the noun 'likeness' of a figure; with the standing mummy as classifier; Maspero taoutou 'statue, image')",
 "in": "it is … who (particle that puts the subject first before a participle: in X sḏm 'it is X who hears'; Maspero ane 'particule qui introduit le sujet')",
 "iwi": "iw·f pw 'it has come', the formula that ends a book (Maspero éiou-f pou 'il est allé, il a fini, celui-ci')",
 "ḥꜣt": "beginning (ḥꜣt·f r pḥwy·fy 'its beginning to its end'; Maspero ḥâit 'avant, devant, commencement')",
 "sš": "writing, a written copy, book (noun m.; written with the scribe's palette; Maspero reads ânou 'écrit, écriture, livre')",
 "sḫkr": "also written sẖr, without k (?)",
}

D = {
 "ꜥḫm": "Ani's ꜥḫm already gives 'divine image' as a second word; unit 3 writes it with F32 ẖ for ḫ (read as printed, ꜥẖmw), kept under Ani's key. 'Images of heaven' is Maspero's sense; the (?) of the unit stays.",
 "sḏꜣwt": "The seal-on-cord sign is S20 approx (p. 24 fn 2); the entry names ḫtmt as the other possible reading.",
 "pr-ḥḏ": "Maspero reads a dual; the units key a single compound with the second house as classifier. Marked (?).",
 "sšr": "The units read V33 as sšr 'linen'; Maspero reads shasou 'qualités'. The reading departs from Maspero on the sign's value and is marked (?).",
 "ibꜣ": "The key ibꜣ follows the order of the signs (F34 ib, G1 ꜣ); the packet note has iꜣbw. Neither form is attested elsewhere in these parts; the glosser does not vouch for the transliteration, only for Maspero's sense.",
 "ḏꜣꜥ": "Reading rests on Maspero's z and the sinuhe-05 precedent for the bird; no other support for a verb ḏꜣꜥ 'shave'.",
 "šnw": "Ani's šnw is 'circuit'; 'hair' is added as a second word of the same spelling.",
 "sd": "Ani's sd is a writing of sḏ 'break'; 'be clothed' (Maspero sadou) is added as a second word, (?).",
 "šꜥy": "Unit 12 reads šꜥ (no y) and is keyed to Ani's šꜥy 'sand'; the compound nmiw-šꜥ (known) keeps šꜥ. The coordinator may prefer one key.",
 "šꜣbw": "Ani's šꜣbw is a demon's name; 'food, choice dishes' is a second word of the same spelling, after Maspero.",
 "ḥrt": "Ani's ḥrt is 'sky, what is above'; 'necropolis' (Maspero Haraouît) is added as a second word, (?), since it may be the same word used of the tomb.",
 "brwt": "The lion E23 is approx and Maspero doubts his own reading (p. 24 fn 5); sense from the context.",
 "ṯtḥw": "Reading and sense rest on Maspero; the forearm taken as a classifier as in his Glossaire.",
 "nꜥꜥ": "Sense rests on Maspero and the palette classifier.",
 "sḫꜥw": "Reading and sense rest on Maspero, who marks his own sense (?); the derivation from ḫꜥ is the drafter's (?).",
 "ḫnt-š": "New in review pass 1 (U26, w170): a compound reading of the signs to account for the rectangle N37, after Maspero's khounouît 'terrain boisé'. Kept apart from sinuhe-06's ḫnt (dwelling / gift). The compound is not otherwise met; reading and sense (?).",
 "sḏꜣwty": "(known lemma) The plural sḏꜣwtyw rests on p. 25 fn 2 (PB has the sign of sḏꜣwt at p. 24 l. 4; the type prints R7). Broadening marked (?).",
 "sḫkr": "(known lemma) Unit 28 writes s, ẖ, r without k; read as printed and keyed to sinuhe-04's sḫkr. The spelling note is (?).",
 "ꜣb": "(known lemma) 'Stop, cease' (Maspero âbou) is added as a second word beside the known 'rush at'; whether they are one verb is left open.",
 "r": "(known lemma) r 'for, to fetch' (unit 23, r sḫꜥw nbw) is the units' reading, marked (?).",
}

need, used = collect()
out = {}
for L in need:
    if L in AW:
        assert L in ANI and L not in E, L
        body = ANI[L].split(' — ', 1)
        assert body[0] == L, L
        out[L] = f"{ANI[L]} · {AW[L]}"
    elif L in E:
        assert L not in ANI, 'Ani has the key, take it over: ' + L
        out[L] = f"{L} — {E[L]}"
    else:
        sys.exit('missing entry: ' + L)
extra = (set(E) | set(AW)) - set(need)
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
print('new entries', len(need), '(of which Ani keys widened', len(AW), ') broadenings', len(B), 'doubts', len(D))
