#!/usr/bin/env python3
"""Review pass 2: rewrite drafts/ani-124/gloss.json entries (general to the lemma; broaden values start with the known entry)."""
import json
B = '/home/user/Lectorium/.github/pipeline/ani/drafts/ani-124'
G = json.load(open(f'{B}/gloss.json'))
K = json.load(open(f'{B}/known-lemmas.json'))
G.update({
 "ḫnt": "ḫnt — a dwelling or building (?) (noun; written with the nose sign ḫnt, t and the house plan; reading and sense doubtful; Budge: χent, 'dwelling-place')",
 "skꜣ": "skꜣ — to plough, till (verb; written with the plough as classifier; Budge: seka)",
 "mꜣmꜣ": "mꜣmꜣ — dom palm (?) (noun; written with the sickle-and-vulture mꜣ twice and a tree as classifier; Budge: mama, 'palm tree')",
 "iḫmw": "iḫmw — those who do not know, the Unknowing Ones (?) (noun, plural; from ḫm 'not know'; the first part of star names such as iḫmw-sk; sense doubtful; Budge: χemu, 'not destroyed')",
 "dšr": "dšr — red (adjective; follows its noun; written with the flamingo; Budge: ṭeśer)",
 "smꜣmw": "smꜣmw — a kind of tree (?) (noun; written with a plant as classifier; not known in this spelling; Budge: semamu, 'trees')",
 "iḫ": "iḫ — so, then (particle bringing in a wish or a consequence, usually before a sḏm·f; Budge: àχ)",
 "ꜥrꜥt": "ꜥrꜥt — uraeus, the rearing cobra on the brow of a god or king and on the crown (noun f.; plural ꜥrꜥwt; Budge: ārāut)",
 "iḥy": "iḥy — Ihy, the young god of music, son of Hathor (god's name; Budge: Àḥui)",
 "r-mꜣꜥ": "r-mꜣꜥ — beside, next to (?) (compound preposition with r; doubtful; Budge: erma)",
 "tmꜣmw": "tmꜣmw — to proclaim, announce (?) (verb; not otherwise known, the sense is Budge's; Budge: temamu)",
 "mrwt": "mrwt — love (noun f.; from mri 'to love'; with a suffix, the love felt for someone or by someone; Budge: mertu)",
})
br = G['__broaden__']
br.pop('nw', None)    # lemma is now nn
br.pop('ḫrt', None)   # lemma is now ẖrt, whose known entry covers 'what belongs to someone'
br['ꜥḫm'] = K['ꜥḫm'] + " · a second word of the same spelling: image of a god, divine image (noun m.; plural ꜥḫmw; often written with a falcon on a standard; Budge: āχem)"
br['dhn'] = K['dhn'] + " · also brow, forehead (noun; usually dhnt)"
br['rmn'] = K['rmn'] + " · also, with a branch as classifier, the boughs of a tree (?) (plural rmnw; Budge: ermennu, 'branches')"
br['ḥr'] = K['ḥr'] + " · also 'by, through' (of the way by which one goes in or out)"
br['nn'] = K['nn'] + " · the demonstrative also written nw, and standing alone as a noun: nw n X 'those of X'"
for k, v in br.items():
    assert v.startswith(K[k]), k
json.dump(G, open(f'{B}/gloss.json', 'w'), ensure_ascii=False, indent=1)
U = json.load(open(f'{B}/units.json'))
used = {m['lemma'] for u in U['sentences'] for w in u['words'] for m in w['morph']}
new = used - set(K)
keys = set(G) - {'__broaden__'}
print('missing', sorted(new - keys), 'unused', sorted(keys - new), 'broaden unused', sorted(set(br) - used))
