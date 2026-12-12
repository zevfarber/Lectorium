"""Reviewer pass 2 (a) on sinuhe-06: units 0-25 of units.json (packet words w0-w183), the top-level fields, and every
gloss.json entry / broadening / doubt whose lemma first occurs in units 0-25. Edits both files in place.
Run once, after pass1_review_a.py / pass1_review_b.py and gloss.py (already applied). Do NOT rerun gloss.py after it.
- every edit asserts the text it replaces;
- the sign codes and their order are asserted unchanged (no glyph is touched);
- units 26-67 are asserted untouched;
- both files are loaded fresh immediately before the edits and written straight after, so that the other reviewer's
  parallel edits (units 26-67, the gloss keys first used there) are kept; in gloss.json only this reviewer's keys are
  changed, and everything else is asserted equal to the fresh load; "__doubts__" is left whole for the coordinator;
- at the end, every lemma used anywhere must have an entry, and every word of units 0-25 whose final entry has several
  senses must carry its own morph gloss.
Paths: env UNITS_JSON and GLOSS_JSON (defaults: the real files). Nothing is written until every assertion has passed."""
import json, os, copy, glob
D = '/home/user/Lectorium/.github/pipeline/sinuhe/drafts/sinuhe-06/'
PU = os.environ.get('UNITS_JSON', D + 'units.json')
PG = os.environ.get('GLOSS_JSON', D + 'gloss.json')
LAST = 25
known = json.load(open(D + 'known-lemmas.json'))
ani = {}
for f in sorted(glob.glob('/home/user/Lectorium/ani-*.json')):
    for k, v in json.load(open(f)).get('glossary', {}).items():
        ani.setdefault(k, v)
assert ani['dwꜣw'] == 'dwꜣw — tomorrow, the morning (noun m.)'
assert 'ifd' not in ani and 'fdw' not in ani and ani['ifdw'].startswith('ifdw — the four sides')

# ---------------------------------------------------------------- fresh load
u = json.load(open(PU))
g = json.load(open(PG))
S = u['sentences']
signs_before = [x['sign'] for s in S for w in s['words'] for x in w['glyphs']]
units_others = copy.deepcopy(S[LAST + 1:])
first = {}
for si, s in enumerate(S):
    for w in s['words']:
        for m in w['morph']:
            first.setdefault(m['lemma'], si)
MINE = {k for k in list(g) + list(g['__broaden__']) if not k.startswith('__') and first.get(k, 99) <= LAST}
NEW = {'dwꜣw'}
assert not NEW & set(g) and not NEW & set(known), NEW
g_before = copy.deepcopy(g)


# ---------------------------------------------------------------- helpers
def chk(k):
    assert 0 <= k <= LAST, k


def word(k, reading, nth=0):
    chk(k)
    ws = [w for w in S[k]['words'] if w['reading'] == reading]
    assert len(ws) > nth, (k, reading)
    return ws[nth]


def sub(k, field, old, new):
    chk(k)
    assert S[k][field].count(old) == 1, (k, field, old)
    S[k][field] = S[k][field].replace(old, new)


def morph(k, reading, lemma, nth=0):
    ms = [m for m in word(k, reading, nth)['morph'] if m['lemma'] == lemma]
    assert len(ms) == 1, (k, reading, lemma)
    return ms[0]


def mg(k, reading, lemma, new, old, nth=0):
    m = morph(k, reading, lemma, nth)
    assert m.get('gloss') == old, (k, reading, lemma, m.get('gloss'))
    m['gloss'] = new


def mgsub(k, reading, lemma, old, new, nth=0):
    m = morph(k, reading, lemma, nth)
    assert (m.get('gloss') or '').count(old) == 1, (k, reading, lemma, m.get('gloss'))
    m['gloss'] = m['gloss'].replace(old, new)


def say(k, reading, old, new):
    w = word(k, reading)
    assert w['say'] == old, (k, reading, w['say'])
    w['say'] = new


def gsub(L, old, new):
    assert L in MINE and L in g, L
    assert g[L].count(old) == 1, (L, g[L])
    g[L] = g[L].replace(old, new)
    assert g[L].startswith(L + ' — '), L


def bsub(L, old, new):
    B = g['__broaden__']
    assert L in MINE and L in B, L
    assert B[L].count(old) == 1 and B[L].startswith(known[L] + ' · ') and old not in known[L], (L, B[L])
    B[L] = B[L].replace(old, new)


def topsub(field, old, new):
    assert u[field].count(old) == 1, (field, old)
    u[field] = u[field].replace(old, new)


# ================================================================ TOP LEVEL
# about: the queen is not brought in (U39-40: the children are; the king speaks to the queen); U46 has 'sistra';
# U67 sends someone to the inner chamber to make ready his wealth, it does not have Sinuhe taken there
topsub('about', "Sinuhe answers in fear; the queen and the king's children are brought in, cry out at the sight of him "
                "dressed as an Asiatic, and with their sistrums and a song ask the king's grace for him, and the king "
                "orders that he be made a companion among the officials and taken to the inner chamber to be provided "
                "for.",
       "Sinuhe answers in fear; the king's children are brought in, and they and the queen cry out at the sight of him "
       "in the guise of an Asiatic; with their sistra and a song they ask the king's grace for him, and the king orders "
       "that he be made a companion among the officials, and sends to the inner chamber to make ready his wealth.")

# ================================================================ UNITS
# --- U3: pass 1 made the label of rḫ·tw impersonal ('that one know') in l / n; the gloss still said 'passive'
mg(3, 'rḫ·tw', 'rḫ',
   "to know (verb; here the sḏm·f after rdi, with the impersonal tw: rdit rḫ·tw 'to cause that one know', to have it "
   "known; Maspero rakhoutou)",
   old="to know (verb; here the sḏm·f after rdi, in the passive: rdit rḫ·tw 'to cause that it be known'; Maspero "
       "rakhoutou)")

# --- U4: mnḫ is 'beneficent, effective, excellent' (house entry); 'able overseer' leans on a remembered 'capable
# overseer'. imy-r is 'he who is in the mouth' (imy 'who is in' + rꜣ), as the house entry has it, not 'the one in
# whom is the mouth' (a misnamed construction)
sub(4, 'l', "of-the-field-workers · able ·", "of-the-field-workers · excellent ·")
sub(4, 'i', "had an able overseer of", "had an excellent overseer of")
sub(4, 'n', "mnḫ 'able, trusty' is", "mnḫ 'excellent, effective' is")
mgsub(4, 'mnḫ', 'mnḫ', "able, excellent, trusty (adjective;", "excellent, effective (adjective;")
sub(4, 'n', "the usual short writing of the title 'the one in whom is the mouth', the one who gives orders;",
    "the usual short writing of the title, literally 'he who is in the mouth', the one who gives orders;")
mgsub(4, 'imy-r', 'imy-r', "(noun m.; 'the one in whom is the mouth', the one who gives the orders;",
      "(noun m.; literally 'he who is in the mouth', the one who gives the orders;")

# --- U11: the doubt dwꜣ decided: 'morning' is Ani's key dwꜣw (the reading keeps the print's dwꜣ). 'very early in the
# morning' is the remembered rendering of dwꜣ sp-sn; rebuilt. iw is not translated: (iw) in l, as sinuhe-05
morph(11, 'dwꜣ', 'dwꜣ')['lemma'] = 'dwꜣw'
mg(11, 'dwꜣ', 'dwꜣw',
   "morning (noun m.; dwꜣw, written here dwꜣ, without the w, with the sun as classifier; dwꜣ sp-sn 'morning, twice', "
   "the first of the morning (?); Maspero dâouî 'le matin', dâouî sapou-snaou 'le lendemain matin')",
   old="morning, the early morning (noun m.; with the sun as classifier; dwꜣ sp-sn 'morning, twice', very early (?); "
       "Maspero dâouî 'le matin')")
sub(11, 'l', "· twice · and · one-came", "· twice · (iw) · one-came")
sub(11, 'i', "When the land grew light, very early in the morning (lit. morning, twice), one came calling to me,",
    "When the land grew light, at the first of the morning (lit. morning, twice), one came calling to me,")
sub(11, 'n', "dwꜣ 'morning' is the star N14 (dwꜣ) with ꜣ and the sun;",
    "dwꜣ 'morning' is the star N14 (dwꜣ) with ꜣ and the sun, the word dwꜣw with its w not written;")
sub(11, 'n', "'Morning, morning' is read as very early in the morning (?);",
    "'Morning, morning' is read as the first of the morning (?);")

# --- U14: 'stood in the gateway … to meet me' leans on a remembered rendering; wmtt rebuilt from Maspero's 'la salle
# épaisse' and wmt 'thick'
sub(14, 'l', "· the-gateway (?) ·", "· the-thick-walled-hall (?) ·")
sub(14, 'i', "The king's children stood in the gateway (?), there to meet me",
    "The king's children stood in the thick-walled hall (?), there to meet me")
sub(14, 'n', "a thick-walled part of the palace, the gateway (?);", "a thick-walled hall of the palace (?);")
mgsub(14, 'wmtt', 'wmtt', "a thick-walled place in the palace: gateway, recess (?)",
      "a thick-walled place in the palace, a hall or recess (?)")

# --- U15: there is no preposition before ꜥ-ẖnwty: wꜣt ꜥ-ẖnwty is a direct genitive, 'the way of the inner chamber'
sub(15, 'l', "· the-way · to-the-inner-chamber", "· the-way · of-the-inner-chamber")

# --- U16: the same entry wording as U14
mgsub(16, 'wmtt', 'wmtt', "a thick-walled place in the palace: gateway, recess (?)",
      "a thick-walled place in the palace, a hall or recess (?)")

# --- U17: say of dwn as published (ani-026-030b: dwn `dun`)
say(17, 'dwn·kwi', 'dewenkwi', 'dunkwi')

# --- U19: pass 1 made iṯw 'taken' in l / i; the note still said 'seized'
sub(19, 'n', "iṯw 'seized' is the looped cord", "iṯw 'taken' is the looped cord")

# --- U25: ·k is broadened in this part (·ky after a dual), so its final entry has two senses and each use needs a gloss
# (pass 2 (b) has moved hd im·k ṯni to U26, as the coordinator allowed; U25 keeps ḥw·n·k ḫꜣswt ir·n·k wꜥrt)
mg(25, 'ḥw·n·k', '·k', "you, your (2nd masc. sg. suffix pronoun)", old=None)
mg(25, 'ir·n·k', '·k', "you, your (2nd masc. sg. suffix pronoun)", old=None)

# ================================================================ GLOSSARY (this reviewer's keys only)
# bnr: M30 is the word-sign (role log, tr bnr) with b, n, r as complements, not a classifier
gsub('bnr', "written with the fruit sign as classifier;", "written with the fruit sign M30 (bnr) after its complements;")
# fꜣi: '(of the wind' pins the sense to U9
gsub('fꜣi', "· to carry off, bear along (of the wind; Maspero", "· to carry off, bear along (Maspero")
# bꜣḥ: the doubt decided: Ani's key 'presence'; the unused second word 'phallus' is dropped (bꜣḥwt has its own key)
gsub('bꜣḥ', " · a second word of the same spelling: phallus (noun m.; whence bꜣḥwt 'virility')", "")
# dwꜣ: 'morning' leaves for Ani's dwꜣw (unit 11); dwꜣt (unit 67) stays here
gsub('dwꜣ', " · a second word of the same spelling: morning, the early morning (noun m.; with the sun as classifier; "
            "Maspero dâouî 'le matin')", "")
# wmtt: as U14 / U16
gsub('wmtt', "a thick-walled place in the palace: gateway, recess (?)", "a thick-walled place in the palace, a hall or recess (?)")
# stꜣ (broadening): 'usher in' is remembered wording ('to usher me to the palace')
bsub('stꜣ', "to lead, conduct, usher in (a person)", "to lead, conduct, bring in (a person)")
# dwꜣw: new key, Ani's entry whole + this part's spelling
DWAW = (ani['dwꜣw'] + " · also written dwꜣ, without the w, with the sun as classifier (Maspero dâouî 'le matin'; "
        "dâouî sapou-snaou 'le lendemain matin')")
g = {k2: v2 for k, v in g.items() for k2, v2 in ([(k, v), ('dwꜣw', DWAW)] if k == 'dwꜣ' else [(k, v)])}

# ================================================================ checks
assert [x['sign'] for s in S for w in s['words'] for x in w['glyphs']] == signs_before
assert S[LAST + 1:] == units_others
assert set(u) == {'titleEn', 'part', 'about', 'sentences'} | (set(u) - {'titleEn', 'part', 'about', 'sentences'})
# gloss: nothing outside this reviewer's keys (and the new dwꜣw) changed
for k, v in g_before.items():
    if k.startswith('__'):
        continue
    assert k in g, k
    if k not in MINE:
        assert g[k] == v, k
for k, v in g_before['__broaden__'].items():
    if k not in MINE:
        assert g['__broaden__'][k] == v, k
assert set(g['__broaden__']) == set(g_before['__broaden__'])
assert g['__doubts__'] == g_before['__doubts__']
assert set(g) == set(g_before) | NEW
for k, v in g.items():
    if not k.startswith('__'):
        assert v.startswith(k + ' — '), k
for k, v in g['__broaden__'].items():
    assert k in known and v.startswith(known[k] + ' · '), k
used = {m['lemma'] for s in S for w in s['words'] for m in w['morph']}
assert 'dwꜣw' in used and 'dwꜣ' in used
G = dict(known)
G.update({a: b for a, b in g.items() if not a.startswith('__')})
G.update(g['__broaden__'])
missing = [(k, m['lemma']) for k, s in enumerate(S) for w in s['words'] for m in w['morph'] if m['lemma'] not in G]
assert not missing, missing
left = [(k, w['reading'], m['lemma']) for k, s in enumerate(S[:LAST + 1]) for w in s['words'] for m in w['morph']
        if not m.get('gloss') and ' · ' in G[m['lemma']]]
assert not left, left
unused = [k for k in g if not k.startswith('__') and k not in used and k not in known]
assert not unused, unused
later = sorted({(k, w['reading'], m['lemma']) for k, s in enumerate(S) if k > LAST for w in s['words'] for m in w['morph']
                if (m['lemma'] in MINE or m['lemma'] in NEW) and not m.get('gloss') and ' · ' in G[m['lemma']]})
if later:
    print('NOTE for the coordinator: words in units 26-67 under keys of this pass with several senses and no morph '
          'gloss:', later)

json.dump(u, open(PU, 'w'), ensure_ascii=False, indent=1)
json.dump(g, open(PG, 'w'), ensure_ascii=False, indent=1)
print('pass 2 (a): units 0-25, top level and the first-in-0-25 glossary keys done')
