"""Merge the ani-078-b readers: A as base, B's 'unsure' appended, decisions.json applied word by word."""
import json
D=json.load(open('decisions.json'))
out=[];other=[]
for st in (1,2,3,4):
    A=json.load(open(f'A{st}.json'))['words'];B=json.load(open(f'B{st}.json'))['words']
    if st==3 and len(B)==len(A)-1:
        B=B[:68]+[A[68]]+B[68:]   # B3 left out the second àu of p. 161 row 9 (A3 and the crop have it)
    assert len(A)==len(B)
    for a,b in zip(A,B):
        w={k:a[k] for k in ('page','plate','line','signs','q','budge','gloss','rubric','restored','approx','unsure') if k in a}
        for k in ('line','plate','rubric','restored'):
            if a.get(k)!=b.get(k): other.append((st,a['page'],a['budge'],k,a.get(k),b.get(k)))
        if a['signs']!=b['signs'] or a['budge']!=b['budge']:
            hits=[d for d in D if d['stretch']==st and d['budge']==a['budge'] and d['page']==a['page']] or [d for d in D if d['stretch']==st and d['budge']==a['budge']]
            assert hits,(st,a['page'],a['budge'])
            d=hits[0]
            signs=d['signs'] or a['signs']
            w['signs']=signs
            if d.get('budgeFinal'): w['budge']=d['budgeFinal']
            src=a if signs==a['signs'] else b if signs==b['signs'] else None
            if src and 'q' in src: w['q']=src['q']
            elif not src: w.pop('q',None)
            ap=sorted(set(x for x in a.get('approx',[])+b.get('approx',[])+d.get('approx',[]) if x in signs))
            if ap: w['approx']=ap
            else: w.pop('approx',None)
            w['unsure']=(w.get('unsure','')+' · lead: '+d['why']).strip(' ·')
        else:
            ap=sorted(set(x for x in a.get('approx',[])+b.get('approx',[]) if x in a['signs'] and x!='?'))
            if ap: w['approx']=ap
        if b.get('unsure') and b.get('unsure')!=a.get('unsure'):
            w['unsure']=(w.get('unsure','')+' · B: '+b['unsure']).strip(' ·')
        out.append(w)
json.dump(out,open('merged.json','w'),ensure_ascii=False,indent=1)
print(len(out))
for o in other: print('OTHER',o)
bad=[(w['page'],w['budge'],w['signs']) for w in out if '?' in w['signs']]
print('qmarks',bad)
