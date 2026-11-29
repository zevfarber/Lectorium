"""Merge the ani-124 readers: A as base, B's 'unsure' appended, decisions.json applied word by word."""
import json
D = json.load(open('decisions.json'))
out = []
for st in (1, 2, 3):
    A = json.load(open(f'A{st}.json'))['words']; B = json.load(open(f'B{st}.json'))['words']
    for a, b in zip(A, B):
        w = {k: a[k] for k in ('page', 'plate', 'line', 'signs', 'q', 'budge', 'gloss', 'rubric', 'restored', 'approx', 'unsure') if k in a}
        if a['signs'] != b['signs']:
            hits = [d for d in D if d['stretch'] == st and d['page'] == a['page'] and (d['budge'] == a['budge'] or a['budge'] in d['budge'].split(' / ') or d['budge'].startswith(a['budge'] + ' (') or a['budge'] in d['budge'])]
            assert hits, (st, a['budge'])
            d = hits[0]
            if 'signs' in d:
                signs = d['signs']
            elif d['decision'] == 'A':
                signs = a['signs']
            elif d['decision'] == 'B':
                signs = b['signs']
            else:  # lead with per-sign mixture: temamu = A's signs with Aa11 -> Aa15
                signs = [('Aa15' if s == 'Aa11' else s) for s in a['signs']]
            w['signs'] = signs
            src = a if signs == a['signs'] else b if signs == b['signs'] else None
            if src and 'q' in src: w['q'] = src['q']
            elif not src: w.pop('q', None)
            ap = set(x for x in (a.get('approx', []) + b.get('approx', []) + d.get('approx', [])) if x in signs)
            if ap: w['approx'] = sorted(ap)
            else: w.pop('approx', None)
            w['unsure'] = (w.get('unsure', '') + ' · lead: ' + d['why']).strip(' ·')
        else:
            ap = sorted(set(a.get('approx', []) + b.get('approx', [])))
            if ap: w['approx'] = ap
        if b.get('unsure') and b.get('unsure') != a.get('unsure'):
            w['unsure'] = (w.get('unsure', '') + ' · B: ' + b['unsure']).strip(' ·')
        out.append(w)
json.dump(out, open('merged.json', 'w'), ensure_ascii=False, indent=1)
print(len(out))
