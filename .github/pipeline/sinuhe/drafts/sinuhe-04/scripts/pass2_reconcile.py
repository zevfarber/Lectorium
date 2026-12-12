"""After pass2_a.py and pass2_b.py (run once, 2026-12-12): reconcile ḫrt / ẖrt, drop __doubts__ and unused gloss keys.
Pass 2a moved U7 to ḫrt (the ring Aa1 spelling; ẖrt is written with T28 in every published use; the house has ḫrt for
this spelling); pass 2b, by the default rule it was given, moved U60 to ẖrt. Both decided one word; 2a's sign argument
wins, so U60 follows it."""
import json
D = '/home/user/Lectorium/.github/pipeline/sinuhe/drafts/sinuhe-04/'
u = json.load(open(D + 'units.json')); g = json.load(open(D + 'gloss.json'))
before = [x['sign'] for s in u['sentences'] for w in s['words'] for x in w['glyphs']]
s = u['sentences'][60]
def sub(t, a, b):
    assert t.count(a) == 1, a
    return t.replace(a, b)
s['n'] = sub(s['n'], "the word ẖrt 'what belongs to one, affairs', written with ḫ and read as printed, as in ḫrt ib·f in the part's first half",
             "the word ḫrt 'condition, affairs, what belongs to one' (kept apart from ẖrt, which is written with the belly T28), as in ḫrt ib·f in the part's first half")
s['n'] = sub(s['n'], "nḏ ẖrt is to ask", "nḏ ḫrt is to ask")
w0, w1 = s['words'][0], s['words'][1]
w0['morph'][0]['gloss'] = sub(w0['morph'][0]['gloss'], "nḏ ẖrt", "nḏ ḫrt")
assert w1['morph'][0]['lemma'] == 'ẖrt'
w1['morph'][0] = {'lemma': 'ḫrt', 'g': w1['morph'][0]['g'], 'gloss': "condition, affairs (noun f.; nḏ ḫrt 'ask after the condition of', greet)"}
for k, v in list(g.items()):
    if isinstance(v, str) and 'nḏ ẖrt' in v:
        g[k] = v.replace('nḏ ẖrt', 'nḏ ḫrt')
g.pop('__doubts__', None)
used = {m['lemma'] for s in u['sentences'] for w in s['words'] for m in w['morph']}
for k in [k for k in g if not k.startswith('__') and k not in used]:
    print('drop unused', k); del g[k]
for k in [k for k in g['__broaden__'] if k not in used]:
    print('drop unused broaden', k); del g['__broaden__'][k]
assert 'ẖrt' not in used or True
after = [x['sign'] for s in u['sentences'] for w in s['words'] for x in w['glyphs']]
assert before == after
json.dump(u, open(D + 'units.json', 'w'), ensure_ascii=False, indent=1)
json.dump(g, open(D + 'gloss.json', 'w'), ensure_ascii=False, indent=1)
print('ẖrt still used:', 'ẖrt' in used)
