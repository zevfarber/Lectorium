import json
J=lambda f: json.load(open(f))['words']
KEYS=('page','plate','chapter','line','signs','q','budge','gloss','rubric','restored','approx','unsure')
DEC=[]
def pick(w): return {k:w[k] for k in KEYS if k in w}
def dec(w, st, decision, why, **kw):
    for k,v in kw.items():
        if v is None: w.pop(k,None)
        else: w[k]=v
    w['approx']=[c for c in w.get('approx',[]) if c in w['signs']]
    if not w['approx']: w.pop('approx')
    w['unsure']=(w.get('unsure','')+' · ' if w.get('unsure') else '')+'Decision (%s): %s'%(decision,why)
    DEC.append(dict(stretch=st, page=w['page'], budge=w['budge'], decision=decision, why=why, signs=w['signs']))
def fromB(w,b):
    for k in ('signs','q','approx'):
        if k in b: w[k]=b[k]
        else: w.pop(k,None)
def stretch(a,b):
    A=[pick(w) for w in J(a)]; B=J(b); assert len(A)==len(B)
    for x,y in zip(A,B):
        for k in ('page','line','plate'): assert x[k]==y[k],(x['budge'],k)
        assert bool(x.get('rubric'))==bool(y.get('rubric'))
        if y.get('unsure') and y['unsure']!=x.get('unsure'): x['unsure']=(x.get('unsure','')+' · ' if x.get('unsure') else '')+'B: '+y['unsure']
        if 'q' not in x and y.get('q') and y['signs']==x['signs']: x['q']=y['q']
    return A,B
def at(A,i,budge):
    assert A[i]['budge'].replace(' ','')==budge.replace(' ',''), (A[i]['budge'],budge); return A[i]
def drop_q(w): w.pop('q',None)

def stretch4(a,b):
    A=[pick(w) for w in J(a)]; B=J(b)
    B=B[:39]+[None]+B[39:]   # B4 did not record the second "em" before "neter senθer" (p. 142 row 1)
    assert len(A)==len(B)
    for x,y in zip(A,B):
        if y is None: continue
        for k in ('page','line','plate'): assert x[k]==y[k],(x['budge'],k)
        assert bool(x.get('rubric'))==bool(y.get('rubric'))
        if y.get('unsure') and y['unsure']!=x.get('unsure'): x['unsure']=(x.get('unsure','')+' · ' if x.get('unsure') else '')+'B: '+y['unsure']
        if 'q' not in x and y.get('q') and y['signs']==x['signs']: x['q']=y['q']
    return A,B

# ---- stretch 1 (p. 138)
A,B=stretch('A1.json','B1.json')
dec(at(A,2,'àbeṭ'),1,'A',"crescent N11 and the hand D46 side by side above the star N14 and the sun N5: read top row first, ꜣbd + d (zoom 2)")
w=at(A,4,"t'eṭet"); fromB(w,B[4]); dec(w,1,'B',"the first sign is the tall tapering upright U28 approx (house: t' sign), not S43")
w=at(A,27,"set'efau"); fromB(w,B[27]); dec(w,1,'B',"the last bird is a duck with a long raised neck: pintail G39 approx (same bird in seṭau, p. 139)", approx=['G39'])
w=at(A,36,'χut - sen'); fromB(w,B[36]); dec(w,1,'B',"under the hatched disk a long rod with a triangle at one end and a curl at the other: the flail S45 approx (no arm shown)", approx=['S45'])
dec(at(A,44,'reru - f'),1,'A',"a long closed oblong with an inner double line, no tie: V10 approx (house: rer V10 approx)")
w=at(A,50,'nesbu - k'); fromB(w,B[50]); dec(w,1,'B',"after N35 a flat sign bent down at its right end like ⌐; no good code; F20 approx (the tongue, ns: nsb 'lick') as the nearest phonetic fit — shape doubtful", approx=['F20'])
dec(at(A,52,'ām - k'),1,'A',"a small horned animal head on a long neck with a crossed ring at its foot: head and neck of an animal F10 approx")
dec(at(A,54,'sām - k'),1,'A',"the same horned head on a long neck as in ām - k: F10 approx")
w=at(A,60,'peseś - k'); fromB(w,B[60]); dec(w,1,'B',"a flat rectangle with two oblique strokes inside over a small ×: N37 approx (hatched rectangle, house) + Z9", approx=['N37'])
w=at(A,61,'śesu'); fromB(w,B[61]); dec(w,1,'B',"after the follower's sign T18 a tall narrow arch with a folded top: the folded cloth S29 (s complement of šms), approx", approx=['T18','S29'])
S1=A

# ---- stretch 2 (p. 139)
A,B=stretch('A2.json','B2.json')
w=at(A,7,'saaq - k'); w['signs']=['S29','V17','G1','N29','I3','Y1a','V31']
dec(w,2,'A/B',"second sign a small box with a loop on top: V17 approx (B); the long low creature with legs and a ridged back is a crocodile, I3 approx (A); triangle N29 approx", approx=['V17','N29','I3'])
w=at(A,12,'Àmentet'); dec(w,2,'B',"Budge prints 'Amentet' with no accent on the A (zoom 3)", budge='Amentet')
dec(at(A,14,'ūit - k'),2,'A',"Budge's first letter is ū (macron), zoom 3")
dec(at(A,26,'àtennu'),2,'A',"the small plain ring before the strokes: N33 approx")
w=at(A,30,'seṭau'); fromB(w,B[30]); dec(w,2,'B',"under O34 the rounded oblong with a nub at one end: X4 approx (house); the long-necked duck G39 approx as in set'efau; small bird G37 approx", approx=[c for c in ('X4','G39','G37')])
dec(at(A,37,'em'),2,'A',"the owl G17 alone; the reed before it belongs to ḥāi's group, not to em (zoom 3)")
w=at(A,41,'ennuḥ - k'); fromB(w,B[41]); dec(w,2,'B',"after V28 a plain long thin bar with a slightly curled end: Y1 approx (house: plain long bar Y1 approx), the same as in peseḥ - f", approx=['U19','Y1'])
dec(at(A,53,'àaiu'),2,'A',"the standing figure raises both arms: A28 approx (house, not A30)")
dec(at(A,58,'Ani'),2,'A',"Ani's figure holds an object (flail) before him: A52 (approx)")
dec(at(A,60,"t'ār"),2,'A',"under the cobra a flat sign with a tab (arm D36, Budge ā) above the mouth D21; then the T-topped sign on a notched box M36 approx")
w=at(A,64,'peseḥ - f'); fromB(w,B[64]); dec(w,2,'B',"after V28 the plain long thin bar: Y1 approx, as in ennuḥ - k", approx=['Y1'])
S2=A

# ---- stretch 3 (p. 140 – p. 141 row 4)
A,B=stretch('A3.json','B3.json')
for i in (0,23,34,53,73,87):
    w=at(A,i,'Ani'); fromB(w,B[i]); dec(w,3,'B',"Ani kneels with one arm raised, open hand, no flail: A1 (zoom 7 on p. 140 row 1; same figure here)")
dec(at(A,9,'àmu'),3,'A',"the seated figure with a long wig: A40 approx (as àmu / tut on p. 139)")
dec(at(A,32,'ḥap'),3,'A',"a horizontal with a two-pronged fork rising at its left end: the steering-gear sign Aa5 approx (ḥp), the phonetic fit")
w=at(A,49,'maāt'); fromB(w,B[49]); dec(w,3,'B',"under the sickle the low flat sign with an upright tab at the right: U15 as printed (house: code what is printed; Aa11 intended)", approx=[])
dec(at(A,64,'seru'),3,'A',"a flat bar with a small loop at the left and an arm slanting up at the right: no good code; S29 approx kept as placeholder for Budge's s")
dec(at(A,82,'śetau'),3,'A',"× over a flat bar with a tuft over three short strokes: Z9 Aa13 Z2 (house Aa13 approx); a three-legged table (R1) possible")
dec(at(A,96,'emmā'),3,'A',"the second owl crossed by the arm with its hand: G17 D36 ligature (house mā)")
S3=A

# ---- stretch 4 (p. 141 rows 5–8 – p. 142 row 8)
A,B=stretch4('A4.json','B4.json')
w=at(A,36,'turà - θà'); w['signs']=['X1','G43','D21','M17','W15','V13','M17']
dec(w,4,'A/B',"the bird lying low on a bar is coded the chick G43 approx (B; Budge's u, twr); the tall vessel with a curl at its top and water ticks: W15 approx (A read W54, which has no Unicode character: the water jar with water flowing, purification det)", approx=['G43','W15','V13'])
dec(at(A,39,'em'),4,'A',"the owl em is printed before neter senθer (p. 142 row 1); B omitted it")
w=at(A,40,'neter senθer'); w['signs']=['R8','U28','O34','D21','N33','Z2']
dec(w,4,'B',"the long horizontal over D21 is the bolt O34 approx (Budge's s); one group, one gloss", approx=['U28','O34'])
w=at(A,47,'meḥtet'); w['signs']=['V22','X1','X1','W22']
dec(w,4,'B',"the det. is a round jar with lug handles: W22 approx", approx=['V22','W22'])
w=at(A,67,'seqṭeṭ - f'); fromB(w,B[67]); dec(w,4,'B',"the tall narrow sign after S29 is the builder's level Aa28 approx (qd)")
dec(at(A,79,'ḥrà - nebu'),4,'A',"the second det. is the seated long-wigged figure A40 approx (house), not the woman B1", approx=['A40'])
S4=A

W=S1+S2+S3+S4
for w in W:
    if 'approx' in w:
        w['approx']=[c for c in w['approx'] if c in w['signs']]
        if not w['approx']: w.pop('approx')
json.dump(W,open('merged.json','w'),ensure_ascii=False,indent=1)
json.dump(DEC,open('decisions.json','w'),ensure_ascii=False,indent=1)
print(len(W),len(DEC))
