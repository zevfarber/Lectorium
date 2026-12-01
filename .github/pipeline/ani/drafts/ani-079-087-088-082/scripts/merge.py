"""Merge the two readers of each stretch with the third reader's decisions -> readers/merged.json."""
import json, os, re, sys
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'readers')
J = lambda f: json.load(open(os.path.join(D, f)))
def qok(q, n):
    if not q: return True
    idx = [int(x) for x in re.findall(r'\d+', q)]
    return sorted(idx) == list(range(n)) and re.fullmatch(r'[\d:\-*]+', q)
out = []
lead12 = J('decisions.json')
for s in (1, 2, 3, 4):
    A, B = J(f'A{s}.json')['words'], J(f'B{s}.json')['words']
    assert len(A) == len(B), s
    if s in (1, 2):
        decs = {}
        for d in lead12:
            if d['stretch'] == s:
                hits = [i for i, w in enumerate(A) if w['budge'] == d['budge'] and w['page'] == d['page']]
                for i in hits:
                    if A[i]['signs'] != B[i]['signs'] or A[i]['budge'] != B[i]['budge']:
                        decs.setdefault(i, []).append(dict(d, field='signs'))
    else:
        decs = {}
        for d in J(f'decisions{s}.json'):
            decs.setdefault(d['index'], []).append(d)
    for i, (a, b) in enumerate(zip(A, B)):
        base = dict(b if s in (1, 2) else a)
        other = a if s in (1, 2) else b
        # agreeing words: union approx, fill q / unsure from the other reader
        if a['signs'] == b['signs']:
            ap = sorted(set(a.get('approx', [])) | set(b.get('approx', [])))
            if ap: base['approx'] = ap
            if not base.get('q') and other.get('q') and qok(other['q'], len(base['signs'])): base['q'] = other['q']
        if not base.get('unsure') and other.get('unsure'): base['unsure'] = other['unsure']
        for d in decs.get(i, []):
            f = d.get('field', 'signs'); dec = d['decision']
            src = a if dec == 'A' else b if dec == 'B' else None
            if f == 'signs':
                if src is not None:
                    base['signs'] = src['signs']; base['unsure'] = src.get('unsure') or base.get('unsure')
                    if 'approx' not in d or d['approx'] is None: base['approx'] = src.get('approx', [])
                else:
                    base['signs'] = d['signs']
                if d.get('approx') is not None: base['approx'] = d['approx']
                # q: chosen reader's, else any that fits
                qs = [x for x in ((src or {}).get('q'), a.get('q'), b.get('q'), base.get('q')) if x and qok(x, len(base['signs']))]
                base['q'] = qs[0] if qs else None
                if d.get('budgeFinal'): base['budge'] = d['budgeFinal']
            else:
                val = d.get('value') if dec == 'lead' else src.get(f)
                base[f] = val
            if d.get('unsure'): base['unsure'] = d['unsure']
        if s == 2 and i == 5: base['line'] = a['line']   # àm - à: 9. stands inside the word before; line 9 (A)
        for k in ('q', 'approx', 'unsure', 'rubric', 'restored'):
            if not base.get(k): base.pop(k, None)
        if base.get('q') and not qok(base['q'], len(base['signs'])): sys.exit(f'bad q {s} {i} {base}')
        base['stretch'] = s
        out.append(base)
json.dump(out, open(os.path.join(D, 'merged.json'), 'w'), ensure_ascii=False, indent=1)
print(len(out), 'words')
