"""One-off back-fill (2026-12-09): give every published part's numerals their spoken Geʿez words, as hooks.assemble
now does for new parts. Rewrites words[] of numeral words (reading, say, spoken, num), each unit's tr, and the unit's
`say` (the text the voice reads, numerals spelled out in fidel). Usage: python3 backfill_numbers.py [--dry]"""
import glob, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import hooks as H
sys.path.insert(0, os.path.join(HERE, '..', '..', 'scripts'))
import jsonfmt

ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
dry = '--dry' in sys.argv
seen = {}
for f in sorted(glob.glob(os.path.join(ROOT, 'kebra-nagast-*.json'))):
    fmt = jsonfmt.layout(f)
    d = jsonfmt.load(f)
    if not d.get('sentences'):
        continue
    G = dict(d.get('glossary', {}))
    changed = False
    for s in d['sentences']:
        words = s.get('words') or []
        forms = H.split_words(s['t'])
        if len(forms) != len(words):
            print('SKIP unit (word count differs)', os.path.basename(f), s['t'][:40]); continue
        for w, wd in zip(forms, words):
            if any(c in H.NUMCH for c in w):
                fresh = H.build_word(w)
                for k in ('reading', 'say', 'num'):
                    wd[k] = fresh[k]
                H.speak_number(w, wd, G.get(w))
                seen.setdefault(w, (wd['num'], wd['spoken'], wd['reading']))
                changed = True
        sp = H.spoken_unit(s['t'], words)
        if sp:
            s['tr'] = ' '.join(x['reading'] for x in words)
            s['say'] = sp
    if changed and not dry:
        jsonfmt.save(f, d, fmt)
for w, v in sorted(seen.items(), key=lambda x: x[1][0]):
    print(w, '|', *v)
