#!/usr/bin/env python3
"""Build drafts/ani-079-087-088-082/units.json from the established words plus per-word annotations in the spec files
(spec_A.py … spec_D.py, each defining UNITS, HINTS, BROADEN; top.py defines TOP).
Glyph codes, their order, q, rubric and restored flags are copied from the established file; nothing is retyped.
Adapted from drafts/ani-078-b/scripts/build078b.py: a word spec is (spec, reading, say, roles, morph[, extras]) where
spec is a word index, a list of indices, or (i, a, b) = signs a..b-1 of word i; extras may carry a manual 'q'.
Usage: build.py            -> all specs, writes units.json
       build.py spec_X.py  -> builds only that spec, checks its signs against its range, writes nothing."""
import json, re, sys, os

BASE = '/home/user/Lectorium/.github/pipeline/ani'
PID = 'ani-079-087-088-082'
HERE = f'{BASE}/drafts/{PID}/scripts'
EST = json.load(open(f'{BASE}/source/established/{PID}.json'))
W = EST['words']
ROLE = {'p': 'phon', 'c': 'comp', 'd': 'det', 'l': 'log', 's': 'suff', 'n': 'num'}
# glyphs inside Budge's [ ] (word index, sign index); the established word carries "restored"
RESTORED = {(247, 5), (376, 0), (377, 5), (383, 2), (393, 4), (393, 5)}
SPECS = ['spec_A.py', 'spec_B.py', 'spec_C.py', 'spec_D.py']
RANGES = {'spec_A.py': (0, 116), 'spec_B.py': (116, 197), 'spec_C.py': (197, 259), 'spec_D.py': (259, 402)}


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
        q = W[i].get('q')
        if (a, b) != (0, len(W[i]['signs'])):
            if n == 1:
                q = '0'
            elif q is None:
                return None
            else:
                raise SystemExit(f'split of w{i} with q {q} needs a manual q in extras')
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


def build_units(UNITS):
    out = []
    for u in UNITS:
        words = [word(*w) for w in u['words']]
        first = words[0]['_idx'][0][0]
        unit = {'ln': W[first]['line']}
        if u.get('p'):
            unit['p'] = True
        unit.update({'l': u['l'], 'i': u['i'], 'n': u['n']})
        signs = []
        for w in words:
            signs += [(i, k) for i, a, b in w['_idx'] for k in range(a, b)]
            del w['_idx']
        unit['words'] = words
        out.append((unit, signs))
    return out


def load_spec(name):
    ns = {}
    exec(open(f'{HERE}/{name}', encoding='utf-8').read(), ns)
    return ns


if __name__ == '__main__':
    names = sys.argv[1:] or SPECS
    allu = []
    for name in names:
        ns = load_spec(name)
        built = build_units(ns['UNITS'])
        a, b = RANGES[name]
        got = [x for _, s in built for x in s]
        want = [(i, k) for i in range(a, b) for k in range(len(W[i]['signs']))]
        if got != want:
            k = next((j for j in range(min(len(got), len(want))) if got[j] != want[j]), min(len(got), len(want)))
            raise SystemExit(f'{name}: sign sequence differs from w{a}..w{b-1} at position {k}: got {got[k:k+3]} want {want[k:k+3]} ({len(got)} vs {len(want)})')
        print(f'{name}: OK, {len(built)} units, {sum(len(u["words"]) for u, _ in built)} words, w{a}..w{b-1}')
        allu += [u for u, _ in built]
    if not sys.argv[1:]:
        doc = dict(load_spec('top.py')['TOP'])
        doc['sentences'] = allu
        json.dump(doc, open(f'{BASE}/drafts/{PID}/units.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('wrote units.json: units', len(allu), 'words', sum(len(u['words']) for u in allu))
