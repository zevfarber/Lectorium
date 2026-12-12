"""Reviewer pass 2 (b) on sinuhe-06: units 26-67 of units.json (packet words w184-w403) and the gloss.json keys whose
lemma first occurs in units 26-67 (top-level entries and "__broaden__" entries; "__doubts__" is left for the
coordinator). Also, as the coordinator allowed, the couplet hd im·k ṯni / pḥ·n·k iꜣwt is made one unit: the last three
words of unit 25 (hd, im·k, ṯni) move to the head of unit 26, with their part of unit 25's l / i / n. Unit 25 is touched
for that only. Unit count is unchanged (68).

Edits units.json and gloss.json in place, writing nothing until every assertion has passed. Every replacement asserts
its old text. Sign codes and their order are asserted unchanged (the move keeps the order). Units 0-24 and the head
fields are asserted unchanged. gloss.json is RE-LOADED just before it is written and only this reviewer's keys are
changed in that fresh copy (the other reviewer edits the same file). Paths: env UNITS_JSON / GLOSS_JSON (default: the
real files)."""
import json, os
D = '/home/user/Lectorium/.github/pipeline/sinuhe/drafts/sinuhe-06/'
PU = os.environ.get('UNITS_JSON', D + 'units.json')
PG = os.environ.get('GLOSS_JSON', D + 'gloss.json')
u = json.load(open(PU))
known = json.load(open(D + 'known-lemmas.json'))
S = u['sentences']
assert len(S) == 68, len(S)
LO, HI = 26, 67
signs_before = [x['sign'] for s in S for w in s['words'] for x in w['glyphs']]
before_0_24 = json.dumps(S[:25], ensure_ascii=False)
head_before = json.dumps({k: v for k, v in u.items() if k != 'sentences'}, ensure_ascii=False)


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


def mg(k, reading, lemma, gloss, old, nth=0):
    w = word(k, reading, nth)
    ms = [m for m in w['morph'] if m['lemma'] == lemma]
    assert len(ms) == 1, (k, reading, lemma)
    assert ms[0].get('gloss') == old, (k, reading, lemma, ms[0].get('gloss'))
    ms[0]['gloss'] = gloss


# ===================================================================== U25 / U26: the couplet made one unit
U25, U26 = S[25], S[26]
assert [w['reading'] for w in U25['words'][-3:]] == ['hd', 'im·k', 'ṯni'], [w['reading'] for w in U25['words']]
assert [w['reading'] for w in U26['words']] == ['pḥ·n·k', 'iꜣwt']
L_TAIL = ' · has-fallen · on-you · old-age'
I_TAIL = ' Old age has set upon you;'
N_MID = " hd im·k ṯni 'old age has fallen upon you': "
N_END = " The king's words go on with pḥ·n·k iꜣwt 'you have reached old age'."
assert U25['l'].endswith(L_TAIL) and U25['l'].count(L_TAIL) == 1, U25['l']
assert U25['i'].endswith(I_TAIL) and U25['i'].count(I_TAIL) == 1, U25['i']
assert U25['n'].count(N_MID) == 1 and U25['n'].endswith(N_END), U25['n']
n25_head, n25_rest = U25['n'].split(N_MID)
moved_note = N_MID.strip() + ' ' + n25_rest[:-len(N_END)]
assert moved_note.endswith('The short pronoun phrase im·k comes before the noun subject.'), moved_note
moved_words = U25['words'][-3:]
U25['words'] = U25['words'][:-3]
U25['l'] = U25['l'][:-len(L_TAIL)]
U25['i'] = U25['i'][:-len(I_TAIL)]
U25['n'] = n25_head + " The king's words go on with a couplet on Sinuhe's age."
assert U25['i'].endswith('taken flight.'), U25['i']
assert U26['ln'] == 11 and 'p' not in U26
U26['ln'] = 10
U26['words'] = moved_words + U26['words']
assert U26['l'] == 'have-reached-you · old-age', U26['l']
U26['l'] = 'has-fallen · on-you · old-age\nhave-reached-you · old-age'
assert U26['i'] == 'you have reached old age.', U26['i']
U26['i'] = 'Old age has fallen upon you;\nyou have reached old age.'
N26_OLD_HEAD = ("Maspero p. 21 l. 11: the king is still speaking to Sinuhe. The first half of this part ends with hd im·k tni "
                "'old age has attacked you', and this clause is its pair; the line between the two halves of the draft falls "
                "between the two clauses. pḥ·n·k is the hindquarters")
assert U26['n'].startswith(N26_OLD_HEAD), U26['n']
U26['n'] = ("Maspero p. 21 ll. 10–11: a couplet on Sinuhe's age, two clauses that make one thought. " + moved_note +
            " pḥ·n·k (p. 21 l. 11 begins with it) is the hindquarters" + U26['n'][len(N26_OLD_HEAD):])
assert len(U26['n']) <= 1600 and len(U25['n']) <= 1600, (len(U25['n']), len(U26['n']))

# ===================================================================== units 26-67
# U27 šrr: keyed to Ani's šri (the same word); the reading stays šrr as written and noted
mg(27, 'šrr', 'šrr',
   "to be small, little (adjective-verb; here read šrr, a writing of šri 'small', the second r not written; with the "
   "small bird as classifier; Maspero sharaou 'petit')",
   old="to be small, little (adjective-verb; the second r not written; with the small bird as classifier; Maspero "
       "sharaou 'petit')")
word(27, 'šrr')['morph'][0]['lemma'] = 'šri'

# U39: 'ushered in' (remembered wording, possible) -> 'led in', after `l` and Maspero 'conduire'
sub(39, 'i', 'Then the king\'s children were ushered in.', 'Then the king\'s children were led in.')
mg(39, 'stꜣ·tw', 'stꜣ',
   "to draw, lead; to lead in (verb; of people brought in before the king; Maspero satâou 'conduire')",
   old="to draw, lead; to usher in (verb; of people led in before the king; Maspero satâou 'conduire')")

# U50 nbwt: the t is the feminine ending, not a complement of nbw
w = word(50, 'nbwt')
assert (w['glyphs'][1]['sign'], w['glyphs'][1]['role'], w['glyphs'][1]['tr']) == ('X1', 'comp', 't')
w['glyphs'][1]['role'] = 'phon'

# U53 twt: 'to be alike' belongs to the first word (twt 'likeness'), not to 'be gathered'
mg(53, 'twt', 'twt',
   "to be gathered, assembled (verb; here the stative (?); with the standing mummy as classifier; Maspero taoutou "
   "'être établi'; a second word beside twt 'likeness') (?)",
   old="to be gathered, assembled; to be alike (verb; here the stative (?); with the standing mummy as classifier; "
       "Maspero taoutou 'être établi'; a second word beside twt 'likeness') (?)")

# U60 / U61 ḫnt: 'gift' (remembered wording) -> 'favour', after Maspero 'grâce'
sub(60, 'l', 'give · to-us · gift (?) · this · good', 'give · to-us · favour (?) · this · good')
sub(60, 'i', 'give us this good gift (?)', 'give us this good favour (?)')
mg(60, 'ḫnt', 'ḫnt',
   "favour, grace (?) (noun f.; with an arrow, a flat sign and strokes as classifiers; Maspero khounouîtou 'grâce'; "
   "reading and sense rest on him) (?)",
   old="gift, favour (?) (noun f.; with an arrow, a flat sign and strokes as classifiers; Maspero khounouîtou "
       "'grâce'; reading and sense rest on him) (?)")
sub(61, 'n', "m 'in, as' gives what the gift is", "m 'in, as' gives what the favour is")

# U65 iw, r: glosses with no meaning before the bracket (house: 'opens a statement (particle; …)')
mg(65, 'iw·f', 'iw', "opens a statement (particle; iw·f r + noun 'he shall be (as) …', of what is to come)",
   old="(particle; iw·f r + noun 'he shall be (as) …', of what is to come)")
mg(65, 'r', 'r', "to, as (preposition; after iw·f, of what one is to become: iw·f r smr 'he shall be a companion')",
   old="(preposition; after iw·f, of what one is to become: iw·f r smr 'he shall be a companion')")

# ===================================================================== unit checks
assert [x['sign'] for s in S for w in s['words'] for x in w['glyphs']] == signs_before, 'sign codes / order changed'
assert json.dumps(S[:25], ensure_ascii=False) == before_0_24, 'units 0-24 changed'
assert json.dumps({k: v for k, v in u.items() if k != 'sentences'}, ensure_ascii=False) == head_before
assert len(S) == 68
for k in range(LO, HI + 1):
    assert len(S[k]['n']) <= 1600, k

# ===================================================================== glossary (my keys only), on a fresh load
TOP_FIX = {  # key: (old entry or None for a new key, new entry or None to delete)
 'šrr': ("šrr — to be small, little (adjective-verb; with the small bird as classifier; Maspero sharaou 'petit')", None),
 'šri': (None, "šri — little, small, brief (adjective; feminine šrit; Budge: śerà) · also child, little one (noun; šriw "
               "plural) · also written šrr, to be small (adjective-verb; with the small bird as classifier; Maspero "
               "sharaou 'petit')"),
 'ḫnt': ("ḫnt — a dwelling or building (?) (noun; written with the nose sign ḫnt, t and the house plan; reading and sense "
         "doubtful; Budge: χent, 'dwelling-place') · a second word of the same spelling: gift, favour (?) (noun f.; with an "
         "arrow, a flat sign and strokes as classifiers; Maspero khounouîtou 'grâce'; reading and sense rest on him)",
         "ḫnt — a dwelling or building (?) (noun; written with the nose sign ḫnt, t and the house plan; reading and sense "
         "doubtful; Budge: χent, 'dwelling-place') · a second word of the same spelling: favour, grace (?) (noun f.; with an "
         "arrow, a flat sign and strokes as classifiers; Maspero khounouîtou 'grâce'; reading and sense rest on him)"),
 'sššt': ("sššt — sistrum, the sacred rattle of Hathor (noun f.; also written sšš, without t; with the sistrum as "
          "classifier; Maspero sashashou 'sistre', sashashouît 'jouer du sistre')",
          "sššt — sistrum, the sacred rattle of Hathor (noun f.; with the sistrum as classifier) · also sšš, without t "
          "(noun m.; Maspero sashashou 'sistre'; he takes the writing with t, sashashouît, as the verb 'jouer du sistre')"),
 'mḏyt': ("mḏyt — a cry, outcry (?) (noun f.; with the man with hand to mouth as classifier; Maspero gives no reading, "
          "'cri, clameur (lecture incertaine)'; reading and sense uncertain)",
          "mḏyt — a cry, outcry (?) (noun f.; with the man with hand to mouth and plural strokes as classifiers; Maspero "
          "gives no reading, 'subst. fém. plur.: cri, clameur (lecture incertaine)'; reading and sense uncertain)"),
}
BR_FIX = {
 'twt': ("twt — likeness, equal (noun m.; nn twt·f 'without his equal') · a second word of the same spelling: to be "
         "gathered, assembled; to be alike (?) (verb; with the standing mummy as classifier; Maspero taoutou 'être établi')",
         "twt — likeness, equal (noun m.; nn twt·f 'without his equal') · a second word of the same spelling: to be "
         "gathered, assembled (?) (verb; with the standing mummy as classifier; Maspero taoutou 'être établi')"),
}
# my keys = lemma first used in units 26-67 (in the file as it now stands; the U25/U26 move changes no ownership)
first = {}
for k, s in enumerate(S):
    for w in s['words']:
        for m in w['morph']:
            first.setdefault(m['lemma'], k)
for L in TOP_FIX:
    assert L in ('šrr',) or first.get(L, -1) >= LO, L
for L in BR_FIX:
    assert first.get(L, -1) >= LO, L
assert 'šrr' not in first and first['šri'] == 27

g = json.load(open(PG))  # fresh load, immediately before writing
top_before = {k: v for k, v in g.items() if k not in ('__broaden__', '__doubts__')}
br_before = dict(g['__broaden__'])
doubts_before = json.dumps(g.get('__doubts__'), ensure_ascii=False)
for L, (old, new) in TOP_FIX.items():
    assert g.get(L) == old, (L, g.get(L))
    if new is not None:
        assert new.startswith(L + ' — '), L
# šri takes šrr's place in the key order; the rest are replaced in place
g = {('šri' if k == 'šrr' else k): (TOP_FIX['šri'][1] if k == 'šrr' else TOP_FIX[k][1] if k in TOP_FIX else v)
     for k, v in g.items()}
assert 'šrr' not in g and list(g).index('šri') == list(top_before).index('šrr')
for L, (old, new) in BR_FIX.items():
    assert g['__broaden__'][L] == old, (L, g['__broaden__'][L])
    assert new.startswith(known[L] + ' · '), L
    g['__broaden__'][L] = new
for k, v in g.items():
    if k in ('__broaden__', '__doubts__'):
        continue
    if top_before.get(k) != v:
        assert k in TOP_FIX, ('top-level key not mine changed', k)
for k in top_before:
    assert k in g or k in TOP_FIX, k
for k, v in g['__broaden__'].items():
    if br_before.get(k) != v:
        assert k in BR_FIX, ('broaden key not mine changed', k)
assert set(br_before) == set(g['__broaden__'])
assert json.dumps(g.get('__doubts__'), ensure_ascii=False) == doubts_before
# every lemma used in 26-67 has an entry (top / broaden / known)
for k in range(LO, HI + 1):
    for w in S[k]['words']:
        for m in w['morph']:
            L = m['lemma']
            if not (L in g or L in known):
                print('WARNING: no entry for', k, w['reading'], L)

json.dump(u, open(PU, 'w'), ensure_ascii=False, indent=1)
json.dump(g, open(PG, 'w'), ensure_ascii=False, indent=1)
print('pass2_b: units 25 (move only), 26-67 and own gloss keys edited; signs', len(signs_before))
