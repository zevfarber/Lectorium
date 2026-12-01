"""Merge readers A and B of ani-085-083 with the run lead's decisions -> source/established/ani-085-083.json."""
import json, re, os
B0 = '/home/user/Lectorium/.github/pipeline/ani'
D = f'{B0}/drafts/ani-085-083/readers'
A = json.load(open(f'{D}/A.json'))['words']; B = json.load(open(f'{D}/B.json'))['words']
assert len(A) == len(B) == 142
M17 = {'signs': ['M17', 'N35'], 'q': '0:1', 'approx': [],
       'unsure': "title àn after t'eṭ: a tall narrow leaf-shaped upright with a notch at the top over N35 — the same shape as the reed M17 of àm - sen (p. 173) and of àn in the earlier chapter titles; readers coded it D35 approx (A) and W25 approx (B); no separate English (Budge's 'Saith' covers t'eṭ àn)"}
DEC = {6: ('lead', M17), 28: ('B', {}), 42: ('B', {}),
       60: ('A', {'unsure': 'Budge prints "(sic)" after his transliteration àm - sen'}),
       71: ('lead', M17), 78: ('B', {}), 80: ('B', {'approx': ['X4', 'X6']}), 84: ('B', {}), 86: ('B', {}),
       89: ('B', {}), 91: ('B', {}), 99: ('B', {}), 100: ('B', {}),
       109: ('A', {'approx': ['N8', 'A2', 'A40'], 'unsure': 'first sign the sun with hanging rays (N8 approx); numeral 4. after the two owls, before X1 (word kept in line 3); then a kneeling figure with hand at face (A2 approx) and a seated long-wigged figure without beard or arms (A40 approx; B1 possible); dashed Z1; Budge\'s English "hamemet" in italics'}),
       126: ('B', {}), 128: ('A', {})}
def qok(q, n):
    if not q: return True
    idx = sorted(int(x) for x in re.findall(r'\d+', q))
    return idx == list(range(n))
out, tally = [], {'A': 0, 'B': 0, 'lead': 0}
for i, (a, b) in enumerate(zip(A, B)):
    if i in DEC:
        who, extra = DEC[i]; tally[who] += 1
        src = a if who == 'A' else b
        w = dict(src)
        if who == 'lead': w.update(extra)
        else:
            for k, v in extra.items(): w[k] = v
    else:
        w = dict(b)
        assert a['signs'] == b['signs'] and a['budge'] == b['budge'], i
        ap = sorted(set(a.get('approx', [])) | set(b.get('approx', [])))
        if ap: w['approx'] = ap
        if not w.get('q') and a.get('q') and qok(a['q'], len(w['signs'])): w['q'] = a['q']
        if a.get('unsure') and a.get('unsure') != b.get('unsure'):
            w['unsure'] = '; '.join(x for x in (b.get('unsure'), 'A: ' + a['unsure']) if x)
    if w.get('q') and not qok(w['q'], len(w['signs'])):
        other = a if w is b else b
        w['q'] = other.get('q') if qok(other.get('q'), len(w['signs'])) else None
    w['approx'] = [x for x in w.get('approx', []) if x in w['signs']]
    for k in ('q', 'approx', 'unsure', 'rubric', 'restored'):
        if not w.get(k): w.pop(k, None)
    for k in ('reader',): w.pop(k, None)
    out.append(w)
print(tally)
json.dump(out, open(f'{D}/merged.json', 'w'), ensure_ascii=False, indent=1)
