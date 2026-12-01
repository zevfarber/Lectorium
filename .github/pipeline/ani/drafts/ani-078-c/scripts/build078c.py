#!/usr/bin/env python3
"""Build drafts/ani-078-c/units.json from the packet's established words plus per-word annotations (spec078c.py).
Glyph codes, their order and q are copied from packet.md by packet078c.load(); nothing is retyped.
Adapted from drafts/ani-078-b/scripts/build078b.py: a word spec may join whole words and/or slices of words
((i, a, b) = signs a..b-1 of word i), and may carry an extras dict with a manual 'q' (needed for splits)."""
import json, re, sys
sys.path.insert(0, '/home/user/Lectorium/.github/pipeline/ani/drafts/ani-078-c/scripts')
from packet078c import load

BASE = '/home/user/Lectorium/.github/pipeline/ani'
W = load()
ROLE = {'p': 'phon', 'c': 'comp', 'd': 'det', 'l': 'log', 's': 'suff', 'n': 'num'}


def parts_of(spec):
    if isinstance(spec, tuple):
        return [spec]
    if isinstance(spec, int):
        spec = [spec]
    return [x if isinstance(x, tuple) else (x, 0, len(W[x]['signs'])) for x in spec]


def build_q(parts):
    qs, off = [], 0
    for i, a, b in parts:
        n = b - a
        q = W[i]['q']
        if (a, b) != (0, len(W[i]['signs'])):
            if n == 1:
                q = '0'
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
    signs = []
    for i, a, b in parts:
        signs += W[i]['signs'][a:b]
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
    w = {'reading': reading, 'say': say}
    q = extra['q'] if 'q' in extra else build_q(parts)
    if q is not None:
        w['q'] = q
    w['glyphs'] = glyphs
    w['morph'] = m
    w['_idx'] = parts
    return w


exec(open(sys.argv[1], encoding='utf-8').read())  # defines TOP, UNITS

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
json.dump(doc, open(f'{BASE}/drafts/ani-078-c/units.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('units', len(out_units), 'words', sum(len(u['words']) for u in out_units))
