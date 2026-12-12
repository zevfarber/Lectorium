"""Self-check of drafts/sinuhe-05/units.json (read-only: writes nothing outside this script's output).
1. signs in order = packet = established file; morph covers each glyph once; det has empty tr; phon/log/comp have tr;
   q covers each glyph once; numbers said as words; no s / t fields.
2. The real validator: hooks.assemble + r3lib.common_checks + hooks.validate, with a stub glossary for the lemmas not
   yet glossed (the glosser writes gloss.json later) and the 7 signs (A32 C9 D27 E11 F5 O7 Z15H) the packet marks as new treated as known.
3. Lists the lemmas used that are not in known-lemmas.json, and lemmas whose known / Ani entry has several senses but
   that carry no morph gloss (to check by eye)."""
import json, re, sys, os, glob
sys.dont_write_bytecode = True
W = '/home/user/Lectorium/.github/pipeline/sinuhe/'
D = W + 'drafts/sinuhe-05/'
u = json.load(open(D + os.environ.get('UNITS', 'units.json')))
pk = []
for line in open(D + 'packet.md'):
    if line.startswith('- w'):
        pk += [t.split('=')[0] for t in line.split(' · ')[1].split()]
est = [c for w in json.load(open(W + 'source/established/sinuhe-05.json'))['words'] for c in w['signs']]
got = [g['sign'] for s in u['sentences'] for w in s['words'] for g in w['glyphs']]
errs = []
HALF = os.environ.get('HALF')
if HALF:
    lo, hi = (0, 250) if HALF == '1' else (250, 508)
    pk = []
    for line in open(D + 'packet.md'):
        if line.startswith('- w') and lo <= int(line.split(' · ')[0][3:]) < hi:
            pk += [t.split('=')[0] for t in line.split(' · ')[1].split()]
if got != pk: errs.append('sign sequence differs from packet')
if not HALF and pk != est: errs.append('packet differs from established')
for k, s in enumerate(u['sentences']):
    if not isinstance(s.get('ln'), int): errs.append(f'u{k} ln')
    for f in 'ln':
        if not s.get(f): errs.append(f'u{k} missing {f}')
    if 't' in s: errs.append(f'u{k} has t')
    for j, w in enumerate(s['words']):
        n = len(w['glyphs'])
        if not w.get('reading') or not w.get('say'): errs.append(f'u{k}w{j} reading/say')
        cov = sorted(x for m in w['morph'] for x in m['g'])
        if cov != list(range(n)): errs.append(f'u{k}w{j} {w["reading"]} morph cover {cov}')
        for g in w['glyphs']:
            if 's' in g: errs.append(f'u{k}w{j} glyph has s')
            if g['role'] == 'det' and g['tr']: errs.append(f'u{k}w{j} det tr')
            if g['role'] in ('phon', 'log', 'comp', 'suff') and not g['tr']: errs.append(f'u{k}w{j} {g["sign"]} empty tr')
        if w.get('q'):
            idx = sorted(int(x) for x in re.findall(r'\d+', w['q']))
            if idx != list(range(n)) or not re.fullmatch(r'[\d:\-*]+', w['q']): errs.append(f'u{k}w{j} q {w["q"]}')
        if re.search(r'\d', w['say']): errs.append(f'u{k}w{j} figure in say')
print('signs', len(got), 'packet', len(pk), 'established', len(est))
print('units', len(u['sentences']), 'words', sum(len(s['words']) for s in u['sentences']))
print('SELF-CHECK ERRORS:', errs or 'none')

# --- real validator, in memory
sys.path.insert(0, W)
import hooks
R = hooks.R
p = R.part('sinuhe', 'sinuhe-05')
known = json.load(open(D + 'known-lemmas.json'))
lem = list(dict.fromkeys(m['lemma'] for s in u['sentences'] for w in s['words'] for m in w['morph']))
stub = {l: f'{l} — (stub for the self-check)' for l in lem if l not in known}
S = hooks.signs()
hooks.signs = lambda: dict(S, **{c: {} for c in ('A32','C9','D27','E11','F5','O7','Z15H')})
story, _ = hooks.assemble(p, u, stub)
cfg = R.work_cfg('sinuhe')
e1, w1 = R.common_checks(story, p, cfg)
e2, w2 = hooks.validate(p, story)
print('VALIDATOR errors:', len(e1 + e2), 'warnings:', len(w1 + w2))
for x in (e1 + e2 + w1 + w2)[:40]:
    print('  ', x)

new = [l for l in lem if l not in known]
print(f'\nlemmas used {len(lem)}; not in known-lemmas.json ({len(new)}):')
print(' '.join(new))
ani = {}
for f in sorted(glob.glob('/home/user/Lectorium/ani-*.json')):
    for k, v in json.load(open(f)).get('glossary', {}).items():
        ani.setdefault(k, v)
flag = set()
for s in u['sentences']:
    for w in s['words']:
        for m in w['morph']:
            e = known.get(m['lemma']) or ani.get(m['lemma'])
            if e and ' · ' in e and not m.get('gloss'):
                flag.add(m['lemma'])
print('\nmulti-sense lemmas without a morph gloss (check):', ' '.join(sorted(flag)) or 'none')
