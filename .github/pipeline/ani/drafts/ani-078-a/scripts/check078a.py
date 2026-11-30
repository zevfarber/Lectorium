#!/usr/bin/env python3
"""Self-check for drafts/ani-078-a/units.json against the established file."""
import json, re
B = '/home/user/Lectorium/.github/pipeline/ani'
E = json.load(open(f'{B}/source/established/ani-078-a.json'))['words']
U = json.load(open(f'{B}/drafts/ani-078-a/units.json'))
K = json.load(open(f'{B}/drafts/ani-078-a/known-lemmas.json'))
prob = 0
for k in ('titleEn', 'part', 'about', 'sentences'):
    if not U.get(k): print('missing top', k); prob += 1
est = [s for w in E for s in w['signs']]
estline = [w['line'] for w in E for s in w['signs']]
estrub = [bool(w.get('rubric')) for w in E for s in w['signs']]
estres = [bool(w.get('restored')) for w in E for s in w['signs']]
G = [(g, w, u) for u in U['sentences'] for w in u['words'] for g in w['glyphs']]
got = [g['sign'] for g, w, u in G]
print('sequence equal:', est == got, len(est), len(got)); prob += est != got
gotrub = [bool(w.get('rubric')) for g, w, u in G]
print('rubric per sign equal:', estrub == gotrub); prob += estrub != gotrub
gotres = [bool(g.get('restored')) for g, w, u in G]
# restored glyphs must lie inside established words flagged restored, and every restored word must keep one
bad = [i for i, (a, b) in enumerate(zip(estres, gotres)) if b and not a]
print('restored glyphs inside restored words:', not bad, '; restored glyph count', sum(gotres)); prob += bool(bad)
widx = [i for i, w in enumerate(E) for s in w['signs']]
for i, w in enumerate(E):
    if w.get('restored') and not any(gotres[j] for j, x in enumerate(widx) if x == i):
        print('restored word without restored glyph', i); prob += 1
roles = {'phon', 'comp', 'det', 'log', 'suff', 'num'}
pos = 0; new = set()
for ui, u in enumerate(U['sentences']):
    for k in ('ln', 'l', 'i', 'n'):
        if not u.get(k): print('unit', ui, 'missing', k); prob += 1
    if u['ln'] != estline[pos]: print('unit', ui, 'ln', u['ln'], 'but first sign line', estline[pos]); prob += 1
    if any(w.get('rubric') for w in u['words']) and 'red' not in u['n']: print('unit', ui, 'rubric but no red'); prob += 1
    if any(g.get('restored') for w in u['words'] for g in w['glyphs']) and 'restor' not in u['n']:
        print('unit', ui, 'restored but note silent'); prob += 1
    for w in u['words']:
        n = len(w['glyphs']); pos += n
        for key in ('s', 't'):
            if key in w: print('forbidden key', key, w['reading']); prob += 1
        if not w.get('reading') or not w.get('say'): print('no reading/say', w); prob += 1
        for g in w['glyphs']:
            if g['role'] not in roles: print('bad role', w['reading'], g); prob += 1
            if g['role'] == 'det' and g['tr']: print('det with tr', w['reading']); prob += 1
            if g['role'] != 'det' and not g['tr']: print('empty tr', w['reading'], g); prob += 1
        idx = sorted(i for m in w['morph'] for i in m['g'])
        if idx != list(range(n)): print('morph g', w['reading'], idx, n); prob += 1
        for m in w['morph']:
            if 'gloss' in m: print('gloss in morph', w['reading']); prob += 1
            if m['lemma'] not in K: new.add(m['lemma'])
        if 'q' in w:
            nums = sorted(int(x) for x in re.findall(r'\d+', w['q']))
            if nums != list(range(n)): print('q', w['reading'], w['q'], n); prob += 1
        elif n > 1:
            pass  # plain left-to-right string
print('problems', prob)
print('new lemmas', sorted(new))
print('words', sum(len(u['words']) for u in U['sentences']), 'units', len(U['sentences']))
# exact restored glyph positions (Budge's [ ]: [Re en]; tekem's first X1 and final A1; qemam's flat sign p. 158)
starts = {}
p = 0
for i, w in enumerate(E):
    starts[i] = p; p += len(w['signs'])
want = sorted(starts[i] + k for i, k in [(0, 0), (0, 1), (1, 0), (35, 0), (35, 6), (234, 3)])
gotpos = [j for j, x in enumerate(gotres) if x]
print('restored positions exact:', want == gotpos)
if want != gotpos: prob += 1
# ln must equal Budge's line of the first sign of each unit (checked above); new lemmas with hints
import sys
ns = {}
exec(open(f'{B}/drafts/ani-078-a/scripts/spec078a.py').read(), ns)
H = ns.get('HINTS', {})
miss = sorted(new - set(H))
if miss: print('new lemmas without hint:', miss); prob += 1
with open(f'{B}/drafts/ani-078-a/new-lemmas.txt', 'w') as fh:
    for k in sorted(new):
        fh.write(f'{k}\t{H.get(k, "")}\n')
print('final problems', prob)
