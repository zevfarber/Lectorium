"""Merge the ani-086-077 readers: A as base, B's 'unsure' appended, decisions.json applied word by word."""
import json
D=json.load(open('decisions.json'))
FIX={(1,"t'et - à"):"t'eṭ - à",(1,'ertāu - nef'):'erṭāu - nef',(2,'àp'):'ap',(4,'em-baḥ - à'):'em - baḥ - à'}
out=[]
for st in (1,2,3,4):
    A=json.load(open(f'A{st}.json'))['words'];B=json.load(open(f'B{st}.json'))['words']
    seen={}
    for a,b in zip(A,B):
        w={k:a[k] for k in ('page','plate','line','signs','q','budge','gloss','rubric','restored','approx','unsure') if k in a}
        w['budge']=FIX.get((st,a['budge']),a['budge'])
        key=w['budge']; seen[(key,a['page'])]=seen.get((key,a['page']),0)+1
        if a['signs']!=b['signs']:
            nm=key+'*3' if (st==3 and key=='bàk' and a['page']==153 and seen[(key,153)]==2) else key
            hits=[d for d in D if d['stretch']==st and d['page']==a['page'] and d['budge']==nm]
            assert hits,(st,key)
            d=hits[0]
            signs=d.get('signs') or (a['signs'] if d['decision']=='A' else b['signs'])
            w['signs']=signs
            src=a if signs==a['signs'] else b if signs==b['signs'] else None
            if src and 'q' in src: w['q']=src['q']
            elif not src: w.pop('q',None)
            ap=set(x for x in a.get('approx',[])+b.get('approx',[])+d.get('approx',[]) if x in signs)
            if ap: w['approx']=sorted(ap)
            else: w.pop('approx',None)
            w['unsure']=(w.get('unsure','')+' · lead: '+d['why']).strip(' ·')
        else:
            ap=sorted(set(x for x in a.get('approx',[])+b.get('approx',[]) if x in a['signs']))
            if ap: w['approx']=ap
        if st==3 and key=='àu' and a['page']==153: w['line']=5
        if b.get('unsure') and b.get('unsure')!=a.get('unsure'):
            w['unsure']=(w.get('unsure','')+' · B: '+b['unsure']).strip(' ·')
        out.append(w)
json.dump(out,open('merged.json','w'),ensure_ascii=False,indent=1)
print(len(out))
