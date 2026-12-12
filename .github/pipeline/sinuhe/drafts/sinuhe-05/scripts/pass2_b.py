"""Reviewer pass 2 (b) on sinuhe-05: units 35-64 of units.json (packet words w250-w507) and the glossary keys
"B_units_35_64" of pass2-split.json. Edits units.json and gloss.json in place, loading both fresh at run time and writing
nothing until every assertion has passed. Run once (every edit asserts the text it replaces), before or after the other
reviewer's pass-2 script: it touches only units 35-64 and only its own glossary keys (both asserted), and leaves
"__doubts__" alone (the coordinator deletes it after both reviewers run). Sign codes and their order are asserted
unchanged. Paths: env UNITS_JSON / GLOSS_JSON (default: the real files)."""
import json, os
D = '/home/user/Lectorium/.github/pipeline/sinuhe/drafts/sinuhe-05/'
PU = os.environ.get('UNITS_JSON', D + 'units.json')
PG = os.environ.get('GLOSS_JSON', D + 'gloss.json')
u = json.load(open(PU))
g = json.load(open(PG))
known = json.load(open(D + 'known-lemmas.json'))
SPLIT = json.load(open(D + 'pass2-split.json'))
MINE_TOP = {k for k in SPLIT['B_units_35_64'] if not k.startswith('__broaden__:')}
MINE_BR = {k.split(':', 1)[1] for k in SPLIT['B_units_35_64'] if k.startswith('__broaden__:')}
S = u['sentences']
assert len(S) == 65, len(S)
LO, HI = 35, 64
signs_before = [x['sign'] for s in S for w in s['words'] for x in w['glyphs']]
outside_before = json.dumps([s for k, s in enumerate(S) if not LO <= k <= HI], ensure_ascii=False)
head_before = json.dumps({k: v for k, v in u.items() if k != 'sentences'}, ensure_ascii=False)
top_before = {k: v for k, v in g.items() if k not in ('__broaden__', '__doubts__')}
br_before = dict(g['__broaden__'])
doubts_before = json.dumps(g.get('__doubts__'), ensure_ascii=False)


def chk(k):
    assert LO <= k <= HI, ("unit outside this reviewer's range", k)


def word(k, reading, nth=0):
    chk(k)
    ws = [w for w in S[k]['words'] if w['reading'] == reading]
    assert len(ws) > nth, (k, reading)
    return ws[nth]


def sub(k, field, old, new):
    chk(k)
    assert S[k][field].count(old) == 1, (k, field, old)
    S[k][field] = S[k][field].replace(old, new)


def mg(k, reading, lemma, gloss, old=None, nth=0):
    w = word(k, reading, nth)
    ms = [m for m in w['morph'] if m['lemma'] == lemma]
    assert len(ms) == 1, (k, reading, lemma)
    assert ms[0].get('gloss') == old, (k, reading, lemma, ms[0].get('gloss'))
    ms[0]['gloss'] = gloss


def fix(L, old, new_entry):
    assert L in MINE_TOP, L
    assert g[L] == old, (L, g[L])
    assert new_entry.startswith(L + ' — '), L
    g[L] = new_entry


# ===================================================================== units
# U36 snḏ: the gloss said 'was afraid', `l` / `i` have the present ('is afraid')
mg(36, 'snḏ', 'snḏ', "to fear, be afraid (verb; here the stative after its subject, 'is afraid')",
   old="to fear, be afraid (verb; here the stative after its subject, 'was afraid')")

# U45 rwd: the note named two w without saying that the reading has one
sub(45, 'n', "the next group is the recumbent lion E23 (rw), w, w, d, the walking legs and ·i.",
    "the next group is the recumbent lion E23 (rw), w as its complement, a second w (written, not read: the "
    "reading has one w), d, the walking legs and ·i.")

# U47 idḥy: 'Delta-man' is remembered wording (possible); `i` already has 'a man of the Delta'
sub(47, 'l', 'like · sees · himself · a-Delta-man · in · Elephantine',
    'like · sees · himself · a-man-of-the-Delta · in · Elephantine')
sub(47, 'n', "'as a Delta-man sees himself in Elephantine'", "'as a man of the Delta sees himself in Elephantine'")

# U63, U64: the notes said 'my property' where `l` / `i` (and pass 1) have 'my things'
sub(63, 'n', "ḫt·i 'my property' (the ring", "ḫt·i 'my things' (the ring")
sub(64, 'n', "'my tribe and all my property are in his hand'", "'my tribe and all my things are in his hand'")

# multi-sense entries (known, broadened or this part's) with no morph gloss in 35-64: the sense used, each
BAK = "servant (noun m.; bꜣk im 'the servant here', a writer speaking of himself)"
for k, nth in ((35, 0), (36, 0), (39, 0), (44, 0), (59, 0), (59, 1), (60, 0)):
    mg(k, 'bꜣk', 'bꜣk', BAK, nth=nth)
mg(41, 'mki', 'mki', "Meki (personal name; an Asiatic of Qedem)")
mg(42, 'mrwt', 'mrwt', "love (noun f.; m mrwt kꜣ·k 'through love of your ka'; Maspero 'me-marouît, par amour pour')")
mg(57, 'mrwt·k', 'mrwt', "love (noun f.; n mrwt·k 'for love of you'; Maspero here 'ne-marouîte-k, à ton gré')")
mg(45, 'rwd·i', 'rwd',
   "to go away, depart (?) (verb; here the sḏm·f with ·i as its subject, the object of rḫ·i; not rwḏ 'be firm')")
for nth in (0, 1):
    mg(55, 'wi', 'wi', "me, I (1st sg. dependent pronoun; mk wi 'look, I …')", nth=nth)
mg(64, 'smsw', 'smsw', "eldest (adjective, after its noun; sꜣ·i smsw 'my eldest son'; Maspero 'le fils aîné')")

# ===================================================================== glossary (keys B_units_35_64 only)
# idḥy: 'Delta-man' (see U47)
fix('idḥy', "idḥy — man of the Delta marshes, Delta-man (noun m.; nisba of idḥw 'the Delta marshes'; Maspero adḥouî "
            "'l'homme d'Adḥou, l'homme du Delta')",
    "idḥy — one of the Delta marshes, a man of the Delta (noun m.; nisba of idḥw 'the Delta marshes'; Maspero adḥouî "
    "'l'homme d'Adḥou, l'homme du Delta')")
# qmd (doubt): the reading q, m, d is not in doubt (signs and Maspero agree); the sense is
fix('qmd', "qmd — to devise, contrive (?) (verb; with the man with hand to mouth as classifier; Maspero qâmadou "
           "'s'affliger, prendre le deuil'; reading and sense uncertain)",
    "qmd — to think out, devise, contrive (?) (verb; with the man with hand to mouth as classifier; Maspero qâmadou "
    "'s'affliger, prendre le deuil'; the reading is his too, the sense uncertain)")
# tnw (doubt): 'each, every' is not a noun sense; grammar set apart
fix('tnw', "tnw — number, count; each, every (?) (noun; also written with the rope ṯ for t; Maspero tounouou 'comptes, "
           "nombres: tout ce qui'; sense uncertain) · a second word of the same spelling: where? (interrogative adverb)",
    "tnw — number, count (noun) · with a noun, each, every (?) (also written with the rope ṯ for t; Maspero tounouou "
    "'comptes, nombres: tout ce qui'; sense uncertain) · a second word of the same spelling: where? (interrogative "
    "adverb)")

# ===================================================================== checks
assert [x['sign'] for s in S for w in s['words'] for x in w['glyphs']] == signs_before, 'sign codes / order changed'
assert json.dumps([s for k, s in enumerate(S) if not LO <= k <= HI], ensure_ascii=False) == outside_before
assert json.dumps({k: v for k, v in u.items() if k != 'sentences'}, ensure_ascii=False) == head_before
B = g['__broaden__']
for k, v in g.items():
    if k in ('__broaden__', '__doubts__'):
        continue
    assert k in top_before, ('new top-level key', k)
    if v != top_before[k]:
        assert k in MINE_TOP, ('top-level key not mine changed', k)
    assert v.startswith(k + ' — '), k
assert set(top_before) <= set(g)
for k, v in B.items():
    if br_before.get(k) != v:
        assert k in MINE_BR, ('broaden key not mine changed', k)
        assert v.startswith(known[k] + ' · '), k
assert set(br_before) == set(B)
assert json.dumps(g.get('__doubts__'), ensure_ascii=False) == doubts_before
# every word in 35-64 whose entry (gloss.json top / broaden, else known) has several senses should carry a gloss
# (a warning, not an assert: the other reviewer's script may change the A entries before or after this one)
for k in range(LO, HI + 1):
    for w in S[k]['words']:
        for m in w['morph']:
            L = m['lemma']
            e = B.get(L) or (g.get(L) if L not in ('__broaden__', '__doubts__') else None) or known.get(L)
            if not e:
                print('WARNING: no entry for', k, w['reading'], L)
            elif ' · ' in e and not m.get('gloss'):
                print('WARNING: multi-sense lemma without a morph gloss', k, w['reading'], L)
json.dump(u, open(PU, 'w'), ensure_ascii=False, indent=1)
json.dump(g, open(PG, 'w'), ensure_ascii=False, indent=1)
print('pass2_b: units 35-64 and B keys edited; signs', len(signs_before))
