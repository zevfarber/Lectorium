"""Concatenate half readers: reader-A1+A2 -> reader-A.json, B1+B2 -> reader-B.json. Run from the work folder."""
import json
D = 'drafts/two-brothers-09/'
for X in 'AB':
    h1 = json.load(open(D + f'reader-{X}1.json')); h2 = json.load(open(D + f'reader-{X}2.json'))
    out = {'id': 'two-brothers-09', 'reader': X, 'pages': [h1['pages'][0], h2['pages'][-1]],
           'start': h1['start'], 'end': h2['end'], 'seam': [h1['end'], h2['start']], 'skipped': [],
           'words': h1['words'] + h2['words']}
    json.dump(out, open(D + f'reader-{X}.json', 'w'), ensure_ascii=False, indent=1)
    print(X, len(h1['words']), '+', len(h2['words']))
