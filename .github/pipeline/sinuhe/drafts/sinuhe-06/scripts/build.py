"""First-draft generator for sinuhe-06: words-1.spec + words-2.spec, units_text_1.py + units_text_2.py -> ../units.json.
Signs, q, approx and the line numbers are copied from ../packet.md by script, never retyped."""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.dirname(HERE) + '/'
sys.path.insert(0, HERE)
HALF = os.environ.get('HALF')  # HALF=1 or HALF=2: build one drafter's half only, into ../units-half<N>.json
if HALF == '2':
    TITLE = PART = ABOUT = ''
    from units_text_2 import UNITS
    SPECS = ('words-2.spec',)
else:
    from units_text_1 import TITLE, PART, ABOUT, UNITS as U1
    if HALF == '1':
        UNITS, SPECS = U1, ('words-1.spec',)
    else:
        from units_text_2 import UNITS as U2
        UNITS, SPECS = U1 + U2, ('words-1.spec', 'words-2.spec')

# --- packet: signs, q, approx, page/line, copied by script
PW = {}
page = line = None
for ln in open(D + 'packet.md', encoding='utf-8'):
    m = re.match(r'## Maspero p\. (\d+), line (\d+)', ln)
    if m:
        page, line = int(m.group(1)), int(m.group(2))
        continue
    if not ln.startswith('- w'):
        continue
    parts = ln.rstrip('\n').split(' · ')
    idx = int(parts[0][3:])
    signs = [t.split('=')[0] for t in parts[1].split()]
    q = parts[2][2:].strip()
    ap = []
    for p in parts:
        for seg in p.split('; '):
            m = re.match(r'approx ([^;]+)', seg)
            if m:
                ap = m.group(1).strip().split(',')
    PW[idx] = {'signs': signs, 'q': None if q == '—' else q, 'approx': ap, 'page': page, 'line': line}
assert sorted(PW) == list(range(404)), len(PW)


def rng(t):
    out = []
    for part in t.split(','):
        if '-' in part:
            a, b = part.split('-'); out += list(range(int(a), int(b) + 1))
        else:
            out.append(int(part))
    return out


def cut_q(q, a, b):
    """q of glyphs a..b-1 of a word, split at a '-' boundary, re-indexed from 0."""
    groups = q.split('-')
    out, pos = [], 0
    for g in groups:
        idx = [int(x) for x in re.findall(r'\d+', g)]
        if all(a <= i < b for i in idx):
            out.append(re.sub(r'\d+', lambda m: str(int(m.group()) - a), g))
        else:
            assert not any(a <= i < b for i in idx), ('split crosses a stacked group', q, a, b)
    return '-'.join(out)


SPEC = []
for ln in [x for f in SPECS for x in open(os.path.join(HERE, f), encoding='utf-8')]:
    if not ln.strip() or ln.startswith('#'):
        continue
    f = [x.strip() for x in ln.split('|')]
    key = f[0]
    m = re.fullmatch(r'(\d+)\[(\d+):(\d+)\]', key)
    if m:
        src = [(int(m.group(1)), int(m.group(2)), int(m.group(3)))]
    else:
        src = [(int(x), 0, None) for x in key.split('+')]
    SPEC.append((src, f[1], f[2], f[3].split(), f[4]))

ROLE = {'P': 'phon', 'C': 'comp', 'D': 'det', 'L': 'log', 'S': 'suff', 'N': 'num'}


def word(src, reading, say, roles, morph):
    signs, approx, qs = [], [], []
    off = 0
    for i, a, b in src:
        pw = PW[i]
        b2 = len(pw['signs']) if b is None else b
        sl = pw['signs'][a:b2]
        signs += sl
        approx += [c in pw['approx'] for c in sl]
        q = pw['q']
        if q is None:
            q = '0' if len(sl) == 1 else None
        elif (a, b2) != (0, len(pw['signs'])):
            q = cut_q(q, a, b2)
        if q is not None:
            qs.append(re.sub(r'\d+', lambda m: str(int(m.group()) + off), q))
        else:
            qs.append(None)
        off += len(sl)
    assert len(roles) == len(signs), (src, reading, roles, signs)
    gl = []
    for c, r, ap in zip(signs, roles, approx):
        rest = r.endswith('!')
        r = r.rstrip('!')
        k, _, tr = r.partition(':')
        g = {'sign': c, 'role': ROLE[k], 'tr': tr}
        if ap:
            g['approx'] = True
        if rest:
            g['restored'] = True
        gl.append(g)
    ms = []
    for m in re.split(r';\s*(?=[^;:/\s]+:[\d,\-]+(?:/|;|$))', morph):
        m = m.strip()
        head, _, gloss = m.partition('/')
        lem, _, ix = head.rpartition(':')
        md = {'lemma': lem, 'g': rng(ix)}
        if gloss:
            md['gloss'] = gloss
        ms.append(md)
    w = {'reading': reading, 'say': say}
    q = '-'.join(qs) if all(x is not None for x in qs) else None
    if q and len(signs) > 1 and q != '0':
        w['q'] = q
    w['glyphs'] = gl
    w['morph'] = ms
    return w


first_of = {k: s[0][0][0] for k, s in enumerate(SPEC)}
sents = []
used = set()
for U in UNITS:
    a, b, p, l, i, n = U[:6]
    extra = U[6] if len(U) > 6 else {}
    words = []
    for k, s in enumerate(SPEC):
        if a <= first_of[k] <= b:
            assert all(x[0] <= b for x in s[0]), s
            words.append(word(*s))
            used.add(k)
    pw = PW[a]
    u = {'ln': pw['line']}
    if p:
        u['p'] = True
    u.update({'l': l})
    if i:
        u['i'] = i
    u['n'] = n
    u.update(extra)
    u['words'] = words
    sents.append(u)
assert used == set(range(len(SPEC))), sorted(set(range(len(SPEC))) - used)
out = {'titleEn': TITLE, 'part': PART, 'about': ABOUT, 'sentences': sents}
json.dump(out, open(D + ('units-half%s.json' % HALF if HALF else 'units.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('units', len(sents), 'words', sum(len(s['words']) for s in sents))
