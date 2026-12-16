"""merged.json -> gloss-worklist.json (with prev = what parts 01-05 gave for the same signs). Run from the work folder."""
import json
D = 'drafts/two-brothers-09/'
M = json.load(open(D + 'merged.json'))
prev = {}
for p in ('01', '02', '03', '04', '05', '06', '07', '08'):
    for w in json.load(open(f'source/established/two-brothers-{p}.json'))['words']:
        prev.setdefault(' '.join(w['signs']), {'budge': w.get('budge'), 'gloss': w.get('gloss'), 'line': w['line']})
out = []
for i, w in enumerate(M):
    x = {'idx': i, 'page': w['page'], 'plate': w['plate'], 'line': w['line'], 'signs': w['signs'], 'tr': w.get('_tr', '')}
    pv = prev.get(' '.join(w['signs']))
    if pv: x['prev'] = pv
    out.append(x)
json.dump(out, open(D + 'gloss-worklist.json', 'w'), ensure_ascii=False, indent=1)
print(len(out), 'words;', sum('prev' in x for x in out), 'with prev')
