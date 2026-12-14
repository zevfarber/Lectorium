"""Dry build + validate of drafts/two-brothers-04/units.json (+ gloss.json if present). Writes nothing.
Run from .github/pipeline/two-brothers:  python3 drafts/two-brothers-04/drycheck.py"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); W = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(os.path.dirname(W), 'run3')); sys.path.insert(0, W)
import r3lib as R, hooks as H
p = R.part('two-brothers', 'two-brothers-04'); cfg = R.work_cfg('two-brothers')
units = json.load(open(os.path.join(HERE, 'units.json')))
gp = os.path.join(HERE, 'gloss.json'); gloss = json.load(open(gp)) if os.path.exists(gp) else {}
story, _ = H.assemble(p, units, gloss)
e1, w1 = R.common_checks(story, p, cfg); e2, w2 = H.validate(p, story)
nog = [e for e in e1 + e2 if 'glossary entry' in e or 'has no gloss' in e]
other = [e for e in e1 + e2 if e not in nog]
for e in other[:80]: print('ERROR', e)
print(f'{len(nog)} errors only for missing glossary (expected before gloss.json exists)')
for w in (w1 + w2)[:40]: print('WARN', w)
print('units', len(story['sentences']), 'words', sum(len(s['words']) for s in story['sentences']))
print('OK' if not other else f'FAIL {len(other)}')
