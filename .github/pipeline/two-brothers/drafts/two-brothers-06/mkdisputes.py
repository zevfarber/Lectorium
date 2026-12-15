"""Diff reader-A / reader-B into disputes.json (sign differences) + flags (line/plate/page/rubric/restored/versePoint
differences on words with equal signs). Run from .github/pipeline/two-brothers."""
import json, difflib, sys
D = 'drafts/two-brothers-06/'
A = json.load(open(D + 'reader-A.json'))['words']; B = json.load(open(D + 'reader-B.json'))['words']
key = lambda w: ' '.join(w.get('signs', [])) + ('|LOST' if w.get('lost') else '')
ka, kb = [key(w) for w in A], [key(w) for w in B]
dis, flags = [], []
for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, ka, kb, autojunk=False).get_opcodes():
    if op == 'equal':
        for i, j in zip(range(i1, i2), range(j1, j2)):
            d = {f: (A[i].get(f), B[j].get(f)) for f in ('page', 'plate', 'line', 'rubric', 'restored', 'versePoint', 'q')
                 if A[i].get(f) != B[j].get(f)}
            if set(d) - {'q'}:
                flags.append({'Aidx': i, 'Bidx': j, 'signs': ka[i], 'A_tr': A[i].get('_tr'), 'B_tr': B[j].get('_tr'),
                              'diff': d, 'A_unsure': A[i].get('unsure'), 'B_unsure': B[j].get('unsure')})
        continue
    w = (A[i1] if i1 < len(A) else B[j1])
    dis.append({'n': len(dis) + 1, 'Aidx': [i1, i2], 'Bidx': [j1, j2], 'page': w.get('page'), 'line': w.get('line'),
                'before': ka[max(0, i1 - 3):i1], 'after': ka[i2:i2 + 3], 'A': A[i1:i2], 'B': B[j1:j2]})
json.dump({'disputes': dis, 'flags': flags}, open(D + 'disputes.json', 'w'), ensure_ascii=False, indent=1)
print(len(A), len(B), 'words;', len(dis), 'disputes;', len(flags), 'flag differences')
