"""Pass 2 (a), coordinator's follow-up: delete the "__doubts__" block from gloss.json (all decided in review-2a.md /
review-2b.md). Re-loads the file fresh, asserts the block's keys, changes nothing else."""
import json, os, copy
PG = os.environ.get('GLOSS_JSON', '/home/user/Lectorium/.github/pipeline/sinuhe/drafts/sinuhe-06/gloss.json')
g = json.load(open(PG))
assert set(g['__doubts__']) == {'bꜣḥ', 'dwꜣ', 'mm', 'šrr', 'fdw', 'ḫnt', 'dm', 'itmw', 'wꜣḏyt', 'ḫkr', 'pwt', 'n'}, list(g['__doubts__'])
rest = copy.deepcopy({k: v for k, v in g.items() if k != '__doubts__'})
del g['__doubts__']
assert g == rest and "le matin" not in g['dwꜣ'] and 'dwꜣw' in g
json.dump(g, open(PG, 'w'), ensure_ascii=False, indent=1)
print('__doubts__ removed')
