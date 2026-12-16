"""Concatenate half readers: reader-A1+A2 -> reader-A.json, B1+B2 -> reader-B.json. Run from the work folder."""
import json
D = 'drafts/two-brothers-09/'
for X in 'AB':
    h1 = json.load(open(D + f'reader-{X}1.json')); h2 = json.load(open(D + f'reader-{X}2.json'))
    out = {'id': 'two-brothers-09', 'reader': X, 'pages': [h1['pages'][0], h2['pages'][-1]],
           'start': h1['start'], 'end': h2['end'], 'seam': [h1['end'], h2['start']], 'skipped': [],
           'words': h1['words'] + h2['words']}
    # the word ḫnmmw.t straddles pp. 48/49 (both halves' readers say so): join its two pieces
    a, b = h1['words'][-1], h2['words'][0]
    assert b['signs'] == ['B1', 'Z2'], b
    n = len(a['signs']); sh = lambda q: ''.join(str(int(t) + n) if t.isdigit() else t for t in __import__('re').split(r'(\d+)', q))
    j = dict(a); j['signs'] = a['signs'] + b['signs']
    j['q'] = (a.get('q') or '-'.join(map(str, range(n)))) + '-' + sh(b.get('q') or '0')
    j['unsure'] = (a.get('unsure', '') + ' [p. 48/49 straddle joined by the run; p. 49 piece: ' + (b.get('unsure') or '') + ']').strip()
    for f in ('rubric', 'restored', 'versePoint'):
        if b.get(f): j[f] = True
    out['words'] = h1['words'][:-1] + [j] + h2['words'][1:]
    json.dump(out, open(D + f'reader-{X}.json', 'w'), ensure_ascii=False, indent=1)
    print(X, len(h1['words']), '+', len(h2['words']))
