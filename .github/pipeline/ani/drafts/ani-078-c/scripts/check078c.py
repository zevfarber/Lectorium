#!/usr/bin/env python3
"""Self-check for drafts/ani-078-c/units.json against the packet (and the established file), and write new-lemmas.txt."""
import json, re, sys
sys.path.insert(0, '/home/user/Lectorium/.github/pipeline/ani/drafts/ani-078-c/scripts')
from packet078c import load
B = '/home/user/Lectorium/.github/pipeline/ani'
P = load()
E = json.load(open(f'{B}/source/established/ani-078-c.json'))['words']
U = json.load(open(f'{B}/drafts/ani-078-c/units.json'))
K = json.load(open(f'{B}/drafts/ani-078-c/known-lemmas.json'))
prob = 0
for k in ('titleEn', 'part', 'about', 'sentences'):
    if not U.get(k): print('missing top', k); prob += 1
pk = [s for w in P for s in w['signs']]
est = [s for w in E for s in w['signs']]
got = [g['sign'] for u in U['sentences'] for w in u['words'] for g in w['glyphs']]
print('packet words', len(P), 'signs', len(pk))
print('sequence equal to packet:', pk == got, len(pk), len(got)); prob += pk != got
print('sequence equal to established file:', est == got); prob += est != got
line = [w['line'] for w in P for s in w['signs']]
roles = {'phon', 'comp', 'det', 'log', 'suff', 'num'}
pos = 0; new = set()
for ui, u in enumerate(U['sentences']):
    for k in ('ln', 'l', 'i', 'n'):
        if not u.get(k): print('unit', ui, 'missing', k); prob += 1
    if u['ln'] != line[pos]: print('unit', ui, 'ln', u['ln'], 'but first sign line', line[pos]); prob += 1
    for w in u['words']:
        n = len(w['glyphs']); pos += n
        for key in ('s', 't', 'rubric'):
            if key in w: print('unexpected key', key, w['reading']); prob += 1
        if not w.get('reading') or not w.get('say'): print('no reading/say', w); prob += 1
        for g in w['glyphs']:
            if g['role'] not in roles: print('bad role', w['reading'], g); prob += 1
            if g['role'] == 'det' and g['tr']: print('det with tr', w['reading']); prob += 1
            if g['role'] != 'det' and not g['tr']: print('empty tr', w['reading'], g); prob += 1
            if g.get('restored'): print('restored glyph (none expected)', w['reading']); prob += 1
            if g['sign'] == 'O34' and g['tr'] not in ('z', '·z'): print('O34 tr not z', w['reading'], g); prob += 1
        idx = sorted(i for m in w['morph'] for i in m['g'])
        if idx != list(range(n)): print('morph g', w['reading'], idx, n); prob += 1
        for m in w['morph']:
            if 'gloss' in m: print('gloss in morph', w['reading']); prob += 1
            if m['lemma'] not in K: new.add(m['lemma'])
        if 'q' in w:
            nums = sorted(int(x) for x in re.findall(r'\d+', w['q']))
            if nums != list(range(n)): print('q', w['reading'], w['q'], n); prob += 1
    for fld in ('l', 'i'):
        if re.search(r'saith|triumphant|homage|\bhail\b|\bthee\b|\bthou\b|hath|\bthy\b', u[fld], re.I): print('budge-ism', ui, fld); prob += 1
ns = {}
exec(open(f'{B}/drafts/ani-078-c/scripts/spec078c.py', encoding='utf-8').read(), ns)
H, BR = ns['HINTS'], ns['BROADEN']
miss = sorted(new - set(H))
if miss: print('new lemmas without hint:', miss); prob += 1
extra = sorted(set(H) - new)
if extra: print('hints for lemmas not used / already known:', extra); prob += 1
with open(f'{B}/drafts/ani-078-c/new-lemmas.txt', 'w', encoding='utf-8') as fh:
    for k in sorted(new):
        fh.write(f'{k}\t{H.get(k, "")}\n')
    for k, v in BR.items():
        if k not in K: print('BROADEN of unknown lemma', k); prob += 1
        fh.write(f'BROADEN: {k}\t{v}\n')
print('new lemmas', sorted(new))
print('units', len(U['sentences']), 'words', sum(len(u['words']) for u in U['sentences']))
print('final problems', prob)
