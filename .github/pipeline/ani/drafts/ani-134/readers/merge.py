import json
J=lambda f: json.load(open(f))['words']
KEYS=('page','plate','chapter','line','signs','q','budge','gloss','rubric','restored','approx','unsure')
DEC=[]
RUB=[]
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
        for k in ('page','line','plate'): assert x[k]==y[k],(x['budge'],k,x[k],y[k])
        if bool(x.get('rubric'))!=bool(y.get('rubric')): RUB.append((x['page'],x['budge']))
        if y.get('unsure') and y['unsure']!=x.get('unsure'): x['unsure']=(x.get('unsure','')+' · ' if x.get('unsure') else '')+'B: '+y['unsure']
        if 'q' not in x and y.get('q') and y['signs']==x['signs']: x['q']=y['q']
    return A,B
def at(A,i,budge):
    assert A[i]['budge'].replace(' ','')==budge.replace(' ',''), (A[i]['budge'],budge); return A[i]

# ---- stretch 1 (p. 142 row 9 – p. 143)
A,B=stretch('A1.json','B1.json')
w=at(A,12,'pesṭ'); fromB(w,B[12]); dec(w,1,'B',"the oblique stem crossed by four or five short ticks: nearest code the backbone F37 approx (psḏ 'back', the phonetic fit for pesṭ); not N8", approx=['F37'])
w=at(A,13,'pesṭ'); fromB(w,B[13]); dec(w,1,'B',"after D46 a small tapering cone pointing up-left (no exact code; X8 approx for the shape, X1/X2 possible), then the same ticked stem F37 approx", approx=['X8','F37'])
w=at(A,15,'hāi'); fromB(w,B[15]); dec(w,1,'B',"last sign a long flat bar with a small tuft on top: Aa13 approx (house: flat bar with a tuft)", approx=sorted(set(B[15].get('approx',[]))|{'Aa13'}))
for i,bud in ((27,'seχer - nef'),(32,'seχer - ten')):
    w=at(A,i,bud); fromB(w,B[i]); dec(w,1,'B',"the determinative is a man bent forward with both arms reaching down, no stick: A16 approx (A24 has a raised stick)", approx=sorted(set(B[i].get('approx',[]))|{'A16'}))
for i,bud in ((38,'χemi'),(39,'χem - sen'),(63,'χemi - sen')):
    w=at(A,i,bud); fromB(w,B[i]); dec(w,1,'B',"a tall upright rectangle with short ticks along one side, like a buttressed wall: O36 approx (Aa30 possible; shape doubtful)", approx=sorted(set(B[i].get('approx',[]))|{'O36'}))
w=at(A,43,'śāṭ'); w['signs']=['N37','U15','D46','Z9','T30','U15']
dec(w,1,'A/B',"N37 approx (rectangle with a slanting divider) over the low flat sign with an upright tab at its right (U15, B), the hand D46 below; the ticked stem coded Z9 approx as both readers of p. 144 coded the same stem in śāṭ (same shape as in pesṭ, F37 there for the sound)", approx=['N37','Z9','T30'])
w=at(A,51,'χepṭu - ten'); fromB(w,B[51]); dec(w,1,'B',"hatched disk Aa1 at left, the stool Q3 above the hand D46 to its right: read Aa1 Q3 D46 (χ p ṭ)")
w=at(A,54,'erṭāu'); fromB(w,B[54]); dec(w,1,'B',"under D21 a low flat sign with an upright tab at its right end: U15 (house), not the arm D36")
S1=A; gaps=json.load(open('A1.json'))['gaps']

# ---- stretch 2 (p. 144)
A,B=stretch('A2.json','B2.json')
w=at(A,2,'āb'); fromB(w,B[2]); dec(w,2,'B',"under W10 a flat bar with a small tuft on top: Aa13 approx, as in hāi", approx=sorted(set(B[2].get('approx',[]))|{'Aa13'}))
dec(at(A,7,'Teḥuti'),2,'B',"Budge prints 'Ṭeḥuti' with the dot under the T (zoom 4)", budge='Ṭeḥuti')
dec(at(A,20,'erṭā'),2,'A',"under D21 a small semicircle X1 over the low flat sign with an upright tab U15; the loaf is not held by an arm")
w=at(A,27,'śāṭ'); fromB(w,B[27]); dec(w,2,'B',"under N37 the low flat sign with an upright tab at its right: U15, as on p. 143")
dec(at(A,28,'āāa'),2,'A',"the lozenge-tipped rod O29 lies over the low flat sign with an upright tab at its right: U15")
dec(at(A,35,'ṭeśe[r]u - ten'),2,'A',"Budge prints 'ṭeśe[r]u' with the dot under the first t (zoom 4); the [r] is in his transliteration only")
w=at(A,36,'χemi - ten'); fromB(w,B[36]); dec(w,2,'B',"the ticked upright rectangle O36 approx, as on p. 143 (not R22)", approx=sorted(set(B[36].get('approx',[]))|{'O36'}))
w=at(A,74,'urertu'); fromB(w,B[74]); dec(w,2,'B',"swallow G36 over D21, then the coil Z7 and the cobra I12: no X1 printed (zoom 4)")
dec(at(A,77,'ṭep - f'),2,'A',"Budge prints 'ṭep - f' with the dot (zoom 4)")
S2=A

# ---- stretch 3 (p. 145 – p. 146 row 4)
A,B=stretch('A3.json','B3.json')
w=at(A,2,'χu'); fromB(w,B[2]); dec(w,3,'B',"a short upright stroke Z1 stands high between the ibis G25 and the kneeling figure with flail A52, then the dashed stroke Z1 (zoom 4)")
w=at(A,12,'Ani'); w['signs']=['G1','N35','Z2','M17','M17']; w.pop('q',None)
dec(w,3,'lead',"no determinative is printed: G1, N35 over the three strokes, M17 M17, then the numeral 16. (zoom 4); both readers had added a figure (A1 / A52)", approx=[])
dec(at(A,19,'urertu'),3,'A',"the swallow G36 over D21 form one column, then X1 over the coil Z7, then the cobra I12: read G36 D21 X1 Z7 I12 (w r r t)")
w=at(A,44,"t'eṭ"); fromB(w,B[44]); dec(w,3,'B',"the low flat oval at the cobra's foot is the hand D46 (the cobra-and-hand ligature I10 D46), then the tall staff S43 approx and the strokes")
dec(at(A,64,'meḥtet'),3,'B',"Budge prints 'meḥṭet', dots under the h and the first t (zoom 8)", budge='meḥṭet')
dec(at(A,81,'neter senθer'),3,'A',"after R8 and the tapering upright U28 a bar with looped left end and rounded right: the bolt O34 (approx), as Spell 133 coded neter senθer; V13 possible", approx=sorted(set(A[81].get('approx',[]))|{'O34'}))
dec(at(A,84,'apṭu'),3,'A',"the last bird has a long neck and pointed tail: the pintail G39 approx (house)", approx=sorted(set(A[84].get('approx',[]))|{'G39'}))
w=at(A,85,'aśert'); w['signs']=['G1','N37','D21','X1','Z7','Z1']
dec(w,3,'A/B',"N37 approx over D21 form one column, X1 over the final curl (order A); the curl is a small loop with a falling tail, nearest the coil Z7 approx (B), not F51", approx=['N37','Z7'])
dec(at(A,86,'ṭua'),3,'A',"the star N14 and a standing man with arms raised in front: A30 approx, as on p. 142 (A28 possible)", approx=['A30'])
assert RUB==[(146,'nu')],RUB
dec(at(A,104,'nu'),3,'A',"rubric: the overline of p. 146 row 3 runs on to the right edge of the pot W24 of nu and stops before Rā (zoom 4); B ended it at χefta", rubric=True)
S3=A

words=S1+S2+S3
for w in words: w.pop('chapter',None)
json.dump(dict(words=words,gaps=gaps),open('merged.json','w'),ensure_ascii=False,indent=1)
json.dump(DEC,open('decisions.json','w'),ensure_ascii=False,indent=1)
from collections import Counter
print(len(words), Counter(d['decision'] for d in DEC))
