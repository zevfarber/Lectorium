"""Coordinator's edits after pass 2: U26 restores pass 1a's rebuilt wording ('set upon', not the remembered 'fallen upon');
every ·k without a morph gloss gets the plain sense (the entry now has a second spelling ·ky)."""
import json
P='units.json'; d=json.load(open(P)); u=d['sentences']
s=u[26]
assert s['l'].startswith('has-fallen · on-you'); s['l']=s['l'].replace('has-fallen','has-set',1)
assert s['i'].startswith('Old age has fallen upon you;'); s['i']=s['i'].replace('has fallen upon','has set upon',1)
s['n']=s['n'].replace('has fallen upon','has set upon')
n=0
for s in u:
    for w in s['words']:
        for m in w['morph']:
            if m['lemma']=='·k' and not m.get('gloss'):
                m['gloss']='you, your (2nd masc. sg. suffix pronoun)'; n+=1
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('·k glossed', n)
