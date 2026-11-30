# Review pass 2: edits to gloss.json (run once, on the glosser's file; a copy of that file is in the session scratchpad).
import json
B='/home/user/Lectorium/.github/pipeline/ani/drafts/ani-078-b/'
G=json.load(open(B+'gloss.json')); K=json.load(open(B+'known-lemmas.json'))
U=json.load(open(B+'units.json'))
def rep(key,old,new,br=False):
    d=G['__broaden__'] if br else G
    assert d[key].count(old)==1,(key,old); d[key]=d[key].replace(old,new)
rep('ḫbḫb',"with the cross and U15 as classifiers","with a small cross and a low flat sign as classifiers")
rep('db'," (noun; written with an unidentified A-shaped sign, b and Y1a;"," (noun; written with an unidentified A-shaped sign, b and the roll;",True)
rep('rwti'," · also the Double-Lion as a god in his own right, keeper of the nemes in Spell 78 (Budge: Rereti)"," · also the Double-Lion as a god acting in his own right (in Spell 78 the keeper of the nemes)",True)
rep('ꜣḫw'," · with the seated god as classifier, 'the Radiant One' (?)"," · also, with the seated god as classifier, 'the Radiant One' (?) (Budge: χu, 'Khu')",True)
rep('r'," · also written with the eye ir in later copies (Budge prints àr (sic))"," · also written with the eye ir in later copies (ir for r)",True)
G['__broaden__']['sšd']=K['sšd']+" · also to tie on, bind on (a head-cloth or crown: sšd·n·f nms 'he has tied on the nemes')"
G['__broaden__']['wrd']=K['wrd']+" · also weariness (noun, the infinitive; iḫmw wrd 'those who know no weariness', the Unwearying Ones)"
# checks
for k,v in G['__broaden__'].items():
    assert k in K and v.startswith(K[k]+' · '),k
used={m['lemma'] for u in U['sentences'] for w in u['words'] for m in w['morph']}
new={l for l in used if l not in K}
keys={k for k in G if k!='__broaden__'}
assert keys==new,(keys^new)
assert set(G['__broaden__'])<=used
for k in keys: assert G[k].startswith(k+' — ') and k not in K
json.dump(G,open(B+'gloss.json','w'),ensure_ascii=False,indent=1)
print('ok',len(keys),len(G['__broaden__']))
