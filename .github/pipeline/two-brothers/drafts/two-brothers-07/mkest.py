"""merged.json + gloss-final.json -> source/established/two-brothers-07.json. Run from the work folder."""
import json, sys
D = 'drafts/two-brothers-07/'
M = json.load(open(D + 'merged.json')); G = json.load(open(D + 'gloss-final.json'))
meta = json.load(open(D + 'est-meta.json'))
words = []
for i, w in enumerate(M):
    g = G[str(i)]
    o = {k: w[k] for k in ('page', 'plate', 'line', 'signs') }
    for k in ('q',):
        if w.get(k): o[k] = w[k]
    o['budge'] = g['budge']; o['gloss'] = g['gloss']
    for k in ('rubric', 'restored', 'versePoint', 'lost'):
        if w.get(k): o[k] = True
    if w.get('approx'): o['approx'] = w['approx']
    if w.get('unsure'): o['unsure'] = w['unsure']
    words.append(o)
meta['words'] = words
json.dump(meta, open('source/established/two-brothers-07.json', 'w'), ensure_ascii=False, indent=1)
print(len(words), 'words written')
