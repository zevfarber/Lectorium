#!/usr/bin/env python3
"""Build drafts/ani-078-a/units.json from the established words plus per-word annotations (spec078a.py).
Glyph codes, their order, q, rubric and restored flags are copied from the established file; nothing is retyped.
Adapted from drafts/ani-134/scripts/build134.py: a word spec may join whole words and/or slices of words
((i, a, b) = signs a..b-1 of word i), and may carry an extras dict with a manual 'q' (needed for splits)."""
import json, re, sys

BASE = '/home/user/Lectorium/.github/pipeline/ani'
EST = json.load(open(f'{BASE}/source/established/ani-078-a.json'))
W = EST['words']
ROLE = {'p': 'phon', 'c': 'comp', 'd': 'det', 'l': 'log', 's': 'suff', 'n': 'num'}
# glyphs inside Budge's [ ] (the established word carries "restored"; only these signs are in the brackets)
RESTORED = {(0, 0), (0, 1), (1, 0), (35, 0), (35, 6), (234, 3)}


def parts_of(spec):
    if isinstance(spec, tuple):
        return [spec]
    if isinstance(spec, int):
        spec = [spec]
    out = []
    for x in spec:
        out.append(x if isinstance(x, tuple) else (x, 0, len(W[x]['signs'])))
    return out


def build_q(parts):
    qs, off = [], 0
    for i, a, b in parts:
        n = b - a
        q = W[i].get('q')
        if (a, b) != (0, len(W[i]['signs'])):
            if n == 1:
                q = '0'
            elif q is None:
                return None
            else:
                raise SystemExit(f'split of w{i} with q {q} needs manual q')
        if q is None:
            if n == 1:
                q = '0'
            else:
                return None
        qs.append(re.sub(r'\d+', lambda m: str(int(m.group()) + off), q))
        off += n
    return '-'.join(qs) if len(parts) > 1 or qs[0] != '0' else None


def rng(s):
    out = []
    for p in s.split(','):
        if '-' in p:
            a, b = p.split('-')
            out += list(range(int(a), int(b) + 1))
        else:
            out.append(int(p))
    return out


def word(spec, reading, say, roles, morph, extra=None):
    extra = extra or {}
    parts = parts_of(spec)
    signs, src, rub = [], [], set()
    for i, a, b in parts:
        signs += W[i]['signs'][a:b]
        src += [(i, k) for k in range(a, b)]
        rub.add(bool(W[i].get('rubric')))
    if len(rub) != 1:
        raise SystemExit(f'mixed rubric in {spec}')
    toks = roles.split()
    if len(toks) != len(signs):
        raise SystemExit(f'{spec} {reading}: {len(toks)} roles for {len(signs)} signs {signs}')
    glyphs = []
    for s, t, (i, k) in zip(signs, toks, src):
        r, _, tr = t.partition(':')
        g = {'sign': s, 'role': ROLE[r], 'tr': tr}
        if (i, k) in RESTORED and W[i].get('restored'):
            g['restored'] = True
        glyphs.append(g)
    m = []
    for t in morph.split():
        lem, _, g = t.rpartition(':')
        m.append({'lemma': lem, 'g': rng(g)})
    w = {'reading': reading, 'say': say}
    q = extra['q'] if 'q' in extra else build_q(parts)
    if q is not None:
        w['q'] = q
    if rub.pop():
        w['rubric'] = True
    w['glyphs'] = glyphs
    w['morph'] = m
    w['_idx'] = parts
    return w


exec(open(sys.argv[1]).read())  # defines TOP, UNITS

out_units = []
for u in UNITS:
    words = [word(*w) for w in u['words']]
    first = words[0]['_idx'][0][0]
    unit = {'ln': W[first]['line']}
    if u.get('p'):
        unit['p'] = True
    unit.update({'l': u['l'], 'i': u['i'], 'n': u['n']})
    for w in words:
        del w['_idx']
    unit['words'] = words
    out_units.append(unit)

doc = dict(TOP)
doc['sentences'] = out_units
json.dump(doc, open(f'{BASE}/drafts/ani-078-a/units.json', 'w'), ensure_ascii=False, indent=1)
print('units', len(out_units), 'words', sum(len(u['words']) for u in out_units))
