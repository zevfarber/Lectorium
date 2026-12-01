#!/usr/bin/env python3
"""check.py [spec_X.py ...] — self-check of the spec files (all by default): roles, tr, O34 tr z, morph cover, q cover,
Budge-isms in l/i, new lemmas against known-lemmas.json + HINTS, BROADEN of unknown lemmas.
With no argument also writes ../new-lemmas.txt (all new lemmas with their hints, and the BROADEN list)."""
import json, re, sys
sys.argv_saved = sys.argv[:]
sys.argv = [sys.argv[0]]
import build as B
sys.argv = sys.argv_saved
K = json.load(open(f'{B.BASE}/drafts/{B.PID}/known-lemmas.json', encoding='utf-8'))
names = sys.argv[1:] or B.SPECS
roles = set(B.ROLE.values())
prob = 0
new, H, BR = set(), {}, {}
for name in names:
    ns = B.load_spec(name)
    H.update(ns.get('HINTS', {})); BR.update(ns.get('BROADEN', {}))
    for ui, (u, _) in enumerate(B.build_units(ns['UNITS'])):
        for k in ('ln', 'l', 'i', 'n'):
            if not u.get(k): print(name, 'unit', ui, 'missing', k); prob += 1
        for fld in ('l', 'i'):
            if re.search(r'saith|triumphant|homage|\bhail\b|\bthee\b|\bthou\b|hath|\bthy\b|\bye\b', u[fld], re.I):
                print(name, 'budge-ism', ui, fld); prob += 1
        for w in u['words']:
            n = len(w['glyphs'])
            if not w.get('reading') or not w.get('say'): print('no reading/say', w); prob += 1
            for g in w['glyphs']:
                if g['role'] == 'det' and g['tr']: print(name, 'det with tr', w['reading']); prob += 1
                if g['role'] != 'det' and not g['tr']: print(name, 'empty tr', w['reading'], g); prob += 1
                if g['sign'] == 'O34' and g['tr'] not in ('z', '·z'): print(name, 'O34 tr not z', w['reading'], g); prob += 1
            idx = sorted(i for m in w['morph'] for i in m['g'])
            if idx != list(range(n)): print(name, 'morph g', w['reading'], idx, n); prob += 1
            for m in w['morph']:
                if m['lemma'] not in K: new.add(m['lemma'])
            if 'q' in w:
                nums = sorted(int(x) for x in re.findall(r'\d+', w['q']))
                if nums != list(range(n)): print(name, 'q', w['reading'], w['q'], n); prob += 1
miss = sorted(new - set(H))
if miss: print('new lemmas without hint:', miss); prob += 1
extra = sorted(set(H) - new)
if extra: print('hints for lemmas not used / already known:', extra); prob += 1
for k in BR:
    if k not in K: print('BROADEN of unknown lemma', k); prob += 1
if not sys.argv[1:]:
    with open(f'{B.BASE}/drafts/{B.PID}/new-lemmas.txt', 'w', encoding='utf-8') as fh:
        for k in sorted(new):
            fh.write(f'{k}\t{H.get(k, "")}\n')
        for k, v in BR.items():
            fh.write(f'BROADEN: {k}\t{v}\n')
print('new lemmas', sorted(new))
print('problems', prob)
