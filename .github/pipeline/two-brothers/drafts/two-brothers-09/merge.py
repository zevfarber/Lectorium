"""Merge reader A/B + third readers' decisions into drafts/two-brothers-09/merged.json (words keep _tr).
Equal stretches take A's word (flags from both readers are kept where either set them and the third reader did not rule)."""
import json, difflib
D = 'drafts/two-brothers-09/'
A = json.load(open(D + 'reader-A.json'))['words']; B = json.load(open(D + 'reader-B.json'))['words']
dec, flg = {}, {}
for f in ('third-reader-1.json', 'third-reader-2.json'):
    for x in json.load(open(D + f))['decisions']:
        if 'flag' in x: flg[x['flag']] = x
        else: dec[x['n']] = x
key = lambda w: ' '.join(w.get('signs', [])) + ('|LOST' if w.get('lost') else '')
ka, kb = [key(w) for w in A], [key(w) for w in B]
out, n, src = [], 0, []
for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, ka, kb, autojunk=False).get_opcodes():
    if op == 'equal':
        for i, j in zip(range(i1, i2), range(j1, j2)):
            if i in flg:
                ws = flg[i]['words']; out += ws; src += ['flag'] * len(ws); continue
            w = dict(A[i])
            for f in ('rubric', 'restored', 'versePoint'):
                if B[j].get(f) and not w.get(f): w[f] = True; w['unsure'] = (w.get('unsure', '') + f' [{f} per reader B only]').strip()
            out.append(w); src.append('eq')
        continue
    n += 1
    x = dec[n]
    out += x['words']; src += [f"d{n}:{x['choice']}"] * len(x['words'])
missing = [k for k in range(1, n + 1) if k not in dec]
assert not missing, missing
json.dump(out, open(D + 'merged.json', 'w'), ensure_ascii=False, indent=1)
from collections import Counter
print(len(out), 'words;', Counter(x['choice'] for x in dec.values()))
