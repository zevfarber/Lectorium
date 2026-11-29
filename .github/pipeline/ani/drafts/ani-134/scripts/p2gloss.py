import json
P='/home/user/Lectorium/.github/pipeline/ani/drafts/ani-134/'
K=json.load(open(P+'known-lemmas.json'))
G={
 "ḫmi": "ḫmi — to destroy (?) (verb; written with a ticked upright of doubtful shape, perhaps the sign of ḫm, and the classifier of enemies; reading and sense uncertain, the sense taken from Budge: χemi)",
 "ꜣpd": "ꜣpd — bird, fowl, duck (noun m.; plural ꜣpdw; written with a duck as classifier; Budge: apṭ)",
 "m-ꜥb": "m-ꜥb — together with, in the company of (compound preposition, from m 'in'; Budge: em āb)",
 "inrty": "inrty — Inerty, a place (?) written with two house signs as classifiers; perhaps 'the Two Rocks', from inr 'stone' with the dual ending (?) (place name; not otherwise known; Budge: Ànreti)",
 "idn": "idn — deputy, one who stands in for another (noun m.; also written idnw; from the verb idn 'stand in for' (?); written with the ear sign; Budge: àṭen)",
 "bnꜥnꜥn": "bnꜥnꜥn — to bathe (?) (verb, reduplicated; written with water as classifier; not otherwise known, the sense taken from Budge: benānān)",
 "dšrw": "dšrw — redness, the red; blood (noun m.; from dšr 'be red'; written with the flamingo dšr; Budge: ṭeśe[r]u)",
 "bik": "bik — falcon (noun m.; the bird of Horus and of the sun-god; Budge: bàk)",
 "ꜣšr": "ꜣšr — to roast (verb 3-lit.); ꜣšrt, roast meat, a roast (noun f.) (Budge: aśert)",
}
B={
 "ḫpd": "also hindquarters (?) (noun; plural ḫpdw; compare ḫpdt 'hindquarters, rump (?)'; Budge: χepṭu, read by him as a verb)",
 "ḥknw": "a second word of the same spelling: ḥknw-oil, one of the sacred oils used for anointing (noun m.)",
 "smꜣyw": "also smꜣyt, gang, band of confederates (noun f., collective; Budge: samait)",
 "psḏ": "also psḏt, radiance, shining (?) (noun f.; written with the sun as classifier; not the Ennead psḏt)",
 "ḏꜣyw": "also ḏꜣyt, female opponents (noun f. plural; Budge: t'ait)",
 "st": "also sy, she, her, it (3rd person feminine singular dependent pronoun; written s with two strokes y)",
 "ḥsi": "also ḥswt, favour, praise (noun f.; also written ḥs, without its ending)",
}
G["__broaden__"]={k:K[k]+" · "+v for k,v in B.items()}
U=json.load(open(P+'units.json'))
lem={m['lemma'] for s in U['sentences'] for w in s['words'] for m in w['morph']}
for l in lem: assert l in K or l in G, l
for l in G:
    if l!='__broaden__': assert l in lem and l not in K, l
for l in G['__broaden__']: assert l in K and l in lem, l
open(P+'gloss.json','w').write(json.dumps(G,indent=1,ensure_ascii=False))
print(len(G)-1, len(B))
