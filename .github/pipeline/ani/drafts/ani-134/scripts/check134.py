import json,re
B='/home/user/Lectorium/.github/pipeline/ani'
E=json.load(open(f'{B}/source/established/ani-134.json'))['words']
U=json.load(open(f'{B}/drafts/ani-134/units.json'))
K=json.load(open(f'{B}/drafts/ani-134/known-lemmas.json'))
est=[s for w in E for s in w['signs']]
got=[g['sign'] for u in U['sentences'] for w in u['words'] for g in w['glyphs']]
print('sequence equal:',est==got,len(est),len(got))
estrub=[bool(w.get('rubric')) for w in E for s in w['signs']]
gotrub=[bool(w.get('rubric')) for u in U['sentences'] for w in u['words'] for g in w['glyphs']]
print('rubric per sign equal:',estrub==gotrub)
prob=0; new=set(); roles={'phon','comp','det','log','suff','num'}
for ui,u in enumerate(U['sentences']):
  for k in ('ln','l','i','n'):
    if not u.get(k): print('unit',ui,'missing',k); prob+=1
  if any(w.get('rubric') for w in u['words']) and 'red' not in u['n']: print('unit',ui,'rubric but no red'); prob+=1
  for w in u['words']:
    n=len(w['glyphs'])
    if not w.get('reading') or not w.get('say'): print('no reading/say',w); prob+=1
    for g in w['glyphs']:
      if g['role'] not in roles: print('bad role',w['reading'],g); prob+=1
      if g['role']=='det' and g['tr']: print('det with tr',w['reading']); prob+=1
      if g['role']!='det' and not g['tr']: print('empty tr',w['reading'],g); prob+=1
    idx=sorted(i for m in w['morph'] for i in m['g'])
    if idx!=list(range(n)): print('morph g',w['reading'],idx,n); prob+=1
    if 'q' in w:
      nums=sorted(int(x) for x in re.findall(r'\d+',w['q']))
      if nums!=list(range(n)): print('q',w['reading'],w['q'],n); prob+=1
    for m in w['morph']:
      if m['lemma'] not in K: new.add(m['lemma'])
print('problems',prob); print('new lemmas',sorted(new))
print('words',sum(len(u['words']) for u in U['sentences']),'units',len(U['sentences']))
