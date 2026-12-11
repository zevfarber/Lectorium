import json, re, sys
sys.path.insert(0, '/tmp/claude-0')
from units_text import TITLE, PART, ABOUT, UNITS
D = '/home/user/Lectorium/.github/pipeline/sinuhe/drafts/sinuhe-01/'

# --- packet: signs, q, approx, copied by script
PW = {}
for line in open(D + 'packet.md', encoding='utf-8'):
    if not line.startswith('- w'):
        continue
    parts = line.rstrip('\n').split(' · ')
    idx = int(parts[0][3:])
    signs = [t.split('=')[0] for t in parts[1].split()]
    q = parts[2][2:].strip()
    ap = []
    for p in parts:
        m = re.match(r'approx ([^;]+)', p)
        if m:
            ap = m.group(1).strip().split(',')
    PW[idx] = {'signs': signs, 'q': None if q == '—' else q, 'approx': ap}
assert sorted(PW) == list(range(282))

def rng(t):
    out = []
    for part in t.split(','):
        if '-' in part:
            a, b = part.split('-'); out += list(range(int(a), int(b) + 1))
        else:
            out.append(int(part))
    return out

SPEC = {}
for line in open('/tmp/claude-0/words.spec', encoding='utf-8'):
    if not line.strip() or line.startswith('#'):
        continue
    f = [x.strip() for x in line.split('|')]
    ids = [int(x) for x in f[0].split('+')]
    SPEC[ids[0]] = (ids, f[1], f[2], f[3].split(), f[4])

ROLE = {'P': 'phon', 'C': 'comp', 'D': 'det', 'L': 'log', 'S': 'suff', 'N': 'num'}

def word(first):
    ids, reading, say, roles, morph = SPEC[first]
    signs, approx, qs = [], [], []
    off = 0
    for i in ids:
        pw = PW[i]
        signs += pw['signs']
        approx += [c in pw['approx'] for c in pw['signs']]
        if pw['q'] is not None:
            qs.append(re.sub(r'\d+', lambda m: str(int(m.group()) + off), pw['q']))
        else:
            qs.append(None)
        off += len(pw['signs'])
    assert len(roles) == len(signs), (first, roles, signs)
    gl = []
    for c, r, a in zip(signs, roles, approx):
        k, _, tr = r.partition(':')
        g = {'sign': c, 'role': ROLE[k], 'tr': tr}
        if a:
            g['approx'] = True
        gl.append(g)
    ms = []
    for m in morph.split(';'):
        m = m.strip()
        lem, _, rest = m.rpartition(':') if '/' not in m else (m.split('/')[0].rpartition(':'))
        gloss = m.split('/', 1)[1] if '/' in m else None
        md = {'lemma': lem, 'g': rng(rest)}
        if gloss:
            md['gloss'] = gloss
        ms.append(md)
    w = {'reading': reading, 'say': say}
    if all(x is not None for x in qs):
        w['q'] = '-'.join(qs)
    w['glyphs'] = gl
    w['morph'] = ms
    return w, ids

order = sorted(SPEC)
sents = []
for (a, b, ln, p, l, i, n) in UNITS:
    words = []
    for k in order:
        if a <= k <= b:
            w, ids = word(k)
            assert ids[-1] <= b
            words.append(w)
    u = {'ln': ln}
    if p:
        u['p'] = True
    u.update({'l': l, 'i': i, 'n': n, 'words': words})
    sents.append(u)
out = {'titleEn': TITLE, 'part': PART, 'about': ABOUT, 'sentences': sents}
json.dump(out, open(D + 'units.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('units', len(sents))
