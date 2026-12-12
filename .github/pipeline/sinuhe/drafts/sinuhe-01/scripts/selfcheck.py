import json, re, sys
D='/home/user/Lectorium/.github/pipeline/sinuhe/'
u=json.load(open(D+'drafts/sinuhe-01/units.json'))
pk=[]
for line in open(D+'drafts/sinuhe-01/packet.md'):
    if line.startswith('- w'):
        pk += [t.split('=')[0] for t in line.split(' · ')[1].split()]
est=[c for w in json.load(open(D+'source/established/sinuhe-01.json'))['words'] for c in w['signs']]
got=[g['sign'] for s in u['sentences'] for w in s['words'] for g in w['glyphs']]
errs=[]
if got!=pk: errs.append('sign sequence differs from packet')
if pk!=est: errs.append('packet differs from established')
for k,s in enumerate(u['sentences']):
    if not isinstance(s.get('ln'),int): errs.append(f'u{k} ln')
    for f in 'lin':
        if not s.get(f): errs.append(f'u{k} missing {f}')
    for j,w in enumerate(s['words']):
        n=len(w['glyphs'])
        if not w.get('reading') or not w.get('say'): errs.append(f'u{k}w{j} reading/say')
        cov=sorted(x for m in w['morph'] for x in m['g'])
        if cov!=list(range(n)): errs.append(f'u{k}w{j} {w["reading"]} morph cover {cov}')
        for g in w['glyphs']:
            if g['role']=='det' and g['tr']: errs.append(f'u{k}w{j} det tr')
            if g['role'] in('phon','log') and not g['tr']: errs.append(f'u{k}w{j} {g["sign"]} empty tr')
        if w.get('q'):
            idx=sorted(int(x) for x in re.findall(r'\d+',w['q']))
            if idx!=list(range(n)): errs.append(f'u{k}w{j} q')
        if any(g['role']=='num' for g in w['glyphs']) and re.search(r'\d',w['say']): errs.append('num say')
print('signs', len(got), 'packet', len(pk), 'established', len(est))
print('units', len(u['sentences']), 'words', sum(len(s['words']) for s in u['sentences']))
print('ERRORS:', errs or 'none')
lem=sorted({m['lemma'] for s in u['sentences'] for w in s['words'] for m in w['morph']})
print(len(lem), ' '.join(lem))
