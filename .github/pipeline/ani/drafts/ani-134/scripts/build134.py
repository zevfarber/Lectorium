#!/usr/bin/env python3
"""Build drafts/ani-134/units.json from the established words plus per-word annotations.
Glyph codes, their order, q and rubric are copied from the established file; nothing is retyped."""
import json, re, sys

BASE = '/home/user/Lectorium/.github/pipeline/ani'
EST = json.load(open(f'{BASE}/source/established/ani-134.json'))
W = EST['words']
ROLE = {'p': 'phon', 'c': 'comp', 'd': 'det', 'l': 'log', 's': 'suff', 'n': 'num'}


def parts_of(spec):
    """spec: int | list of ints | (int, start, end) split."""
    if isinstance(spec, tuple):
        i, a, b = spec
        return [(i, a, b)]
    if isinstance(spec, int):
        spec = [spec]
    return [(i, 0, len(W[i]['signs'])) for i in spec]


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


def word(spec, reading, say, roles, morph, gloss=None):
    parts = parts_of(spec)
    signs, rub = [], set()
    for i, a, b in parts:
        signs += W[i]['signs'][a:b]
        rub.add(bool(W[i].get('rubric')))
    if len(rub) != 1:
        raise SystemExit(f'mixed rubric in {spec}')
    toks = roles.split()
    if len(toks) != len(signs):
        raise SystemExit(f'{spec} {reading}: {len(toks)} roles for {len(signs)} signs {signs}')
    glyphs = []
    for s, t in zip(signs, toks):
        r, _, tr = t.partition(':')
        glyphs.append({'sign': s, 'role': ROLE[r], 'tr': tr})
    m = []
    for t in morph.split():
        lem, _, g = t.rpartition(':')
        m.append({'lemma': lem, 'g': rng(g)})
    if gloss:
        for k, v in gloss.items():
            m[k]['gloss'] = v
    w = {'reading': reading, 'say': say}
    q = build_q(parts)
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
json.dump(doc, open(f'{BASE}/drafts/ani-134/units.json', 'w'), ensure_ascii=False, indent=1)
print('units', len(out_units), 'words', sum(len(u['words']) for u in out_units))
