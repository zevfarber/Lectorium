#!/usr/bin/env python3
"""Review pass 2 for ani-078-c: exact-string edits to spec078c.py (each old string must occur exactly once),
then the matching edits to gloss.json. No sign code or sign order is touched.
Afterwards: python3 build078c.py spec078c.py && python3 check078c.py"""
import json, sys

D = '/home/user/Lectorium/.github/pipeline/ani/drafts/ani-078-c'
SPEC = f'{D}/scripts/spec078c.py'
src = open(SPEC, encoding='utf-8').read()

E = []  # (old, new)

# --- TOP about: Horus 'ennobled' him as his ba (the words of line 47), not 'made'
E.append(("says again that Horus made him his ba to carry his affairs to Osiris",
          "says again that Horus has ennobled him as his ba to carry his affairs to Osiris"))

# --- hints / broadens
E.append(("""'ispw': "a word not identified, perhaps a wound or sore (?) (noun; written i-s-p-w with no classifier; Budge: àspu, 'a wound')",""",
          """'ispw': "a word not identified, taken as 'wound' (?) after Budge (noun?; written i-s-p-w with no classifier; Budge: àspu, 'a wound')","""))
E.append(("""'sṯni': "to distinguish, raise up, make great (verb; causative of ṯni 'be distinguished'; written with t; Budge: s-teni, 'magnify')",""",
          """'sṯni': "to distinguish, make great, honour (causative verb of ṯni 'be distinguished'; written with t for ṯ, as ṯni is; Budge: s-teni, 'magnify')","""))
E.append((""" 'wi': "also written kwi, with the basket k, like the stative ending ·kwi (m·tn kwi 'see, I …')",""",
          """ 'wi': "also written kwi (?), with the basket k, like the stative ending ·kwi (m·tn kwi 'see, I …'; doubtful)","""))
E.append((""" 'swꜣ': "also written with the lasso wꜣ, the road and the walking legs; swꜣ nfr 'pass happily!' (?)",""",
          """ 'swꜣ': "also written with the lasso wꜣ and the vulture ꜣ, with the road and the walking legs as classifiers",\n 'nfr': "also well, happily (adverb, after a verb: swꜣ nfr 'pass happily!' (?))","""))
E.append((""" 'ḥnwt': "also written ḥnty, with the horn and horn-like strips as classifiers, the same signs as ḥnty 'far end' (dual: spd ḥnwty 'sharp of horns'; Budge: ḥenti, 'horns')",""",
          """ 'ḥnwt': "the horn also written without its w, with the horn and horn-like strips as classifiers: the same signs as ḥnty 'far end' (spd ḥnwty 'sharp of horns'; Budge: ḥenti)","""))

# --- U0 note: what links 'you' to part 2
E.append(("'You' are the gods of the Duat of the end of part 2, whose lord the speaker served.",
          "'You' are the gods of the Duat addressed at the end of part 2, for whose lord the speaker has made the holy ways."))

# --- U7 note: nfr as an adverb is a sense the glossary now carries
E.append(("with nfr 'well, happily' (the heart and windpipe nfr with f and r) as an adverb after it",
          "with nfr 'well, happily' (the heart and windpipe nfr with f and r) as an adverb after it, the adjective used of the manner of the verb"))

# --- U10: 'gather together your powers' is Budge's English word for word
E.append(("'i': \"I have bound up (?) and gathered together your powers.\",",
          "'i': \"I have bound up (?) and gathered your powers.\","))
E.append(("water n and ·i: 'I have joined, gathered together', as in part 1.",
          "water n and ·i: 'I have gathered', the verb 'join' of part 1 (line 11)."))

# --- U12 note: wḏt is now singular
E.append(("The commands are those of Horus in line 46.",
          "The command is the one Horus gave in line 46."))

# --- U20 note: ꜥbꜣ here is not part 1's ꜥbꜣ 'fight' (?)
E.append(("here a sḏm·f; the sense is doubtful.",
          "here a sḏm·f; the sense is doubtful. It is not the ꜥbꜣ 'fight' (?) of the gods at their gates in part 1, which is written with the stela."))

bad = 0
for old, new in E:
    n = src.count(old)
    if n != 1:
        print('NOT ONCE', n, old[:90]); bad += 1
        continue
    src = src.replace(old, new)
if bad:
    sys.exit('nothing written')
open(SPEC, 'w', encoding='utf-8').write(src)
print('spec: applied', len(E), 'edits')

# --- gloss.json
K = json.load(open(f'{D}/known-lemmas.json', encoding='utf-8'))
G = json.load(open(f'{D}/gloss.json', encoding='utf-8'))
G['ispw'] = "ispw — a word not identified, taken as 'wound' (?) after Budge (noun?; written i-s-p-w with no classifier; Budge: àspu, 'a wound')"
G['sṯni'] = "sṯni — to distinguish, make great, honour (causative verb of ṯni 'be distinguished'; written with t for ṯ, as ṯni is; Budge: s-teni, 'magnify')"
B = G['__broaden__']
add = {
    'wi': "also written kwi (?), with the basket k, like the stative ending ·kwi (m·tn kwi 'see, I …'; doubtful)",
    'swꜣ': "also written with the lasso wꜣ and the vulture ꜣ, with the road and the walking legs as classifiers",
    'nfr': "also well, happily (adverb, after a verb: swꜣ nfr 'pass happily!' (?))",
    'ḥnwt': "the horn also written without its w, with the horn and horn-like strips as classifiers: the same signs as ḥnty 'far end' (spd ḥnwty 'sharp of horns'; Budge: ḥenti)",
    'ḫnty': "also ḫntyw, those who are in (a place) (plural nisba used as a noun: ḫntyw tpḥwt·sn 'those who are in their caverns'; Budge: χentiu)",
}
for k, v in add.items():
    B[k] = K[k] + ' · ' + v
G['__broaden__'] = {k: B[k] for k in ['wi', 'swꜣ', 'nfr', 'ḥnwt', 'ḫnty']}
json.dump(G, open(f'{D}/gloss.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('gloss.json written')
