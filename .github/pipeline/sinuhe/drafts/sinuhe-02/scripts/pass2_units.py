"""Reviewer pass 2 on sinuhe-02 units.json: edits in place. Sign codes and order are asserted unchanged.
Run once, after pass1_review.py (it asserts the pass-1 text it replaces)."""
import json
P = '/home/user/Lectorium/.github/pipeline/sinuhe/drafts/sinuhe-02/units.json'
u = json.load(open(P))
before = [g['sign'] for s in u['sentences'] for w in s['words'] for g in w['glyphs']]
S = u['sentences']


def word(k, reading, nth=0):
    ws = [w for w in S[k]['words'] if w['reading'] == reading]
    assert len(ws) > nth, (k, reading)
    return ws[nth]


def sub(k, field, old, new):
    assert S[k][field].count(old) == 1, (k, field, old)
    S[k][field] = S[k][field].replace(old, new)


def mg(k, reading, lemma, gloss, nth=0):
    w = word(k, reading, nth)
    ms = [m for m in w['morph'] if m['lemma'] == lemma]
    assert len(ms) == 1, (k, reading, lemma)
    ms[0]['gloss'] = gloss


# U27: n psg·n·f is n sḏm·n·f, the general present (house rule; as units 22, 43, 45, 47, 48, 50, 53, 56), not a past
sub(27, 'l', 'not · spat · he · at-me', 'not · spits · he · at-me')
sub(27, 'i', 'no one had spat at me.', 'no one spits at me.')
sub(27, 'n', "n psg·n·f wi 'he did not spit at me':", "n psg·n·f wi 'he does not spit at me': n sḏm·n·f, the general present (as n rḫ·n·tw on p. 6);")
sub(27, 'n', "·f has no clear antecedent; it is taken as 'anyone'.", "·f has no clear antecedent; it is taken as 'anyone', 'no one spits at me'.")

# U47: dd in the sḏm·n·f is not 'the form for a lasting or repeated action' (that is the geminated stem, not used in the sḏm·n·f)
sub(47, 'n', "and dd is the two arms D37, the form of rdi 'give' for a lasting or repeated action, with n and ·f",
    "and dd, the two arms D37, is taken with Maspero as rdi 'give' (a doubled writing of the stem is not usual in the sḏm·n·f, so this is not certain (?)), with n and ·f")
mg(47, 'dd·n·f', 'rdi', "to give (verb); here written dd with the two arms (?)")

# U5: Km-wr is 'Kem-ur' in the house (Ani glossary; the note and say already have Kem-ur)
sub(5, 'l', 'of · Kem-wer', 'of · Kem-ur')
sub(5, 'i', 'the lake of Kem-wer.', 'the lake of Kem-ur.')

# U35: l word by word for wḏt mdw (two words, a direct genitive)
sub(35, 'l', 'effective · of-command', 'effective · of-ordering · of-words')

# --- morph glosses where the lemma's final glossary entry has several senses (see pass2_gloss.py):
# the build would otherwise show the whole entry under the word.
PREP_M = 'in, at, with, as, from, by means of (preposition)'
for s in S:
    for w in s['words']:
        for m in w['morph']:
            if m.get('gloss'):
                continue
            L = m['lemma']
            if L == 'm':
                m['gloss'] = PREP_M
            elif L == 'sḏm·n·f':
                m['gloss'] = None  # set below
# m 'from' / 'in' etc.: the general prepositional gloss is set above.
# r: each use
R_TO = "to, towards, at (preposition); with an infinitive, 'in order to'"
for k, nth, gl in [(2, 0, R_TO), (2, 1, R_TO), (14, 1, R_TO), (22, 0, R_TO), (29, 0, R_TO), (33, 0, R_TO),
                   (14, 0, "from, away from (after a verb of leaving) (?)")]:
    mg(k, 'r', 'r', gl, nth)
mg(32, 'r·i', 'r', "to, as for (preposition; here unclear, Maspero 'à moi') (?)")
# sḏm·n·f: after the negation n it is the general present
NEG = {(22, 'rḫ·n·tw'), (27, 'psg·n·f'), (43, 'ṯs·n'), (45, 'ꜥḥꜥ·n·tw'), (47, 'dd·n·f'), (48, 'rdi·n·f'),
       (50, 'rdi·n·f'), (53, 'wḥm·n·f'), (56, 'sꜣi·n·f')}
POS = "the n of the sḏm·n·f, marking a completed action ('I have …', 'I …ed') (verb form)"
NEGG = "the n of the sḏm·n·f; after the negation n, the general present ('he does not …, he cannot …')"
seen = set()
for k, s in enumerate(S):
    for j, w in enumerate(s['words']):
        for m in w['morph']:
            if m['lemma'] == 'sḏm·n·f':
                if (k, w['reading']) in NEG:
                    prev = s['words'][j - 1]
                    assert prev['reading'] == 'n' and prev['morph'][0]['gloss'].startswith('not'), (k, w['reading'])
                    m['gloss'] = NEGG
                    seen.add((k, w['reading']))
                else:
                    assert not (j and s['words'][j - 1]['reading'] == 'n' and s['words'][j - 1]['morph'][0]['lemma'] == 'n'
                                and s['words'][j - 1]['morph'][0]['gloss'].startswith('not')), (k, w['reading'])
                    m['gloss'] = POS
assert seen == NEG, NEG - seen
# nn 'there is no' (the lemma now also carries the demonstrative nn 'this')
NN = "not, there is not (negative particle; nn + noun 'there is no …', 'without')"
for k, nth in [(34, 0), (34, 1), (40, 0), (46, 0), (54, 0), (54, 1)]:
    mg(k, 'nn', 'nn', NN, nth)
# grt after pw
mg(34, 'grt', 'grt', 'indeed, moreover (enclitic particle)')
mg(39, 'grt', 'grt', 'indeed, moreover (enclitic particle)')
# ḫrw 'sound'
mg(9, 'ḫrw', 'ḫrw', 'voice, sound (noun m.)')
# rꜣ 'mouth' in m rꜣ wḥmw
mg(28, 'rꜣ', 'rꜣ', 'mouth (noun m.)')

after = [g['sign'] for s in u['sentences'] for w in s['words'] for g in w['glyphs']]
assert before == after
assert not any(m.get('gloss', 1) is None for s in S for w in s['words'] for m in w['morph'])
json.dump(u, open(P, 'w'), ensure_ascii=False, indent=1)
print('pass 2 units: done')
