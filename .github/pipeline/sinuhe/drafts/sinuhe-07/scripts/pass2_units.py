"""Reviewer pass 2 on sinuhe-07 units.json: the whole part (packet w0-w213, Maspero p. 24 l. 1 - p. 25 l. 9) and the
top-level about. Runs after pass1_review.py. Edits in place. Every edit asserts the text it replaces; the sign codes,
their order, every role/tr/restored/approx and the top-level keys are asserted unchanged (no glyph is touched); every
note is asserted <= 1600 characters. Run once, then rerun gloss.py from D (`python3 scripts/gloss.py`), which this pass
also edits (dropped broadenings m / im / rwḏ, wording of sqbbwy, šwꜣ, ꜥntyw, tpy, twt).
Path: env UNITS_JSON, default the real units.json. Nothing is written until every assertion has passed."""
import json, os
P = os.environ.get('UNITS_JSON',
                   '/home/user/Lectorium/.github/pipeline/sinuhe/drafts/sinuhe-07/units.json')
u = json.load(open(P, encoding='utf-8'))
S = u['sentences']
assert len(S) == 33, len(S)


def glyph_state():
    return [(g['sign'], g['role'], g.get('tr'), g.get('restored'), g.get('approx'))
            for s in S for w in s['words'] for g in w['glyphs']]


before = glyph_state()
assert len(before) == 738
top_keys = list(u.keys())


def word(k, reading, nth=0):
    ws = [w for w in S[k]['words'] if w['reading'] == reading]
    assert len(ws) > nth, (k, reading)
    return ws[nth]


def sub(k, field, old, new):
    assert S[k][field].count(old) == 1, (k, field, old)
    S[k][field] = S[k][field].replace(old, new)


def put(k, field, old, new):
    assert S[k][field] == old, (k, field, S[k][field])
    S[k][field] = new


def morph(k, reading, lemma, nth=0):
    ms = [m for m in word(k, reading, nth)['morph'] if m['lemma'] == lemma]
    assert len(ms) == 1, (k, reading, lemma)
    return ms[0]


def gput(k, reading, lemma, old, new, new_lemma=None, nth=0):
    m = morph(k, reading, lemma, nth)
    assert m.get('gloss', '') == old, (k, reading, m.get('gloss'))
    m['gloss'] = new
    if new_lemma:
        m['lemma'] = new_lemma


def gsub(k, reading, lemma, old, new, nth=0):
    m = morph(k, reading, lemma, nth)
    assert m.get('gloss', '').count(old) == 1, (k, reading, m.get('gloss'), old)
    m['gloss'] = m['gloss'].replace(old, new)


def topsub(field, old, new):
    assert u[field].count(old) == 1, (field, old)
    u[field] = u[field].replace(old, new)


# =====================================================================================================
# MAJOR: remembered modern wording, rebuilt from the grammar.

# U3 sqbbwy: 'bathroom' (note and gloss) is the stock modern rendering of this word; 'cool room' leans on it too.
# Rebuilt from the causative (s + qbb 'be cool': 'a place of cooling') and Maspero's 'pavillon où prendre le frais'.
put(3, 'l', 'a-cool-room · in-it · images (?) · of · heaven', 'a-cooling-room · in-it · images (?) · of · heaven')
put(3, 'i', 'a cool room in it, and images (?) of heaven,',
    'a room for taking the cool in it, and images (?) of heaven,')
sub(3, 'n', "It is a cool room, a place to refresh oneself, perhaps a bathroom; Maspero",
    "It is a place for cooling oneself, a room or pavilion for taking the cool; Maspero")
gsub(3, 'sqbbwy', 'sqbbwy', "cool room, bathroom (noun;", "a room for taking the cool, a cooling-room (noun;")

# U6 'every servant at his task': stock; `l` 'his-duty' hid the infinitive irt·f.
put(6, 'l', 'officials · whom-he-loves (?) · in · room · every · servant (?) · every · at · his-duty',
    'officials · whom-he-loves (?) · in · room · every · servant (?) · every · at · his-doing')
put(6, 'i', 'officials whom he loves (?) in every room, every servant (?) at his task.',
    'officials whom he loves (?) in every room, every servant (?) at what he had to do.')

# U5, U10 tpt 'finest oil': pass 1 took it out of `i` as the stock 'anointed with finest oil', but it stayed in `l`,
# the notes and the glosses. tpt is 'the first (oil)': now 'best oil', 'oil of the first quality'.
put(5, 'l', 'clothes · of · linen (?) · of-the-king · myrrh · finest-oil · of-the-king',
    'clothes · of · linen (?) · of-the-king · myrrh · best-oil · of-the-king')
sub(5, 'n', "the oil of the first quality, 'finest oil';", "the oil of the first quality, the best oil;")
put(10, 'l', 'was-clothed-I (?) · in · fine-linen · was-anointed-I · with · finest-oil',
    'was-clothed-I (?) · in · fine-linen · was-anointed-I · with · best-oil')
sub(10, 'n', "m tpt 'with finest oil':", "m tpt 'with the best oil':")
for k in (5, 10):
    gsub(k, 'tpt', 'tpy', 'finest oil (tpt,', 'the best oil (tpt,')

# U30 'a humble man for whom ... was done': the stock line pass 1 took out of `i` survived in the note and gloss.
sub(30, 'n', "'a poor man, a humble man', Maspero", "'a poor man, a wretch', Maspero")
sub(30, 'n', "'a humble man for whom … was done'", "'a poor man for whom … was done'")
gsub(30, 'šwꜣw', 'šwꜣ', 'a poor man, a humble man (noun m.;', 'a poor man, a wretch (noun m.;')

# about: 'dressed in fine linen and anointed' is the stock line pass 1 rebuilt in U10.
topsub('about', 'dressed in fine linen and anointed', 'clothed (?) in fine linen and anointed')

# =====================================================================================================
# MINOR

# im·f / im·s: every published Sinuhe part keys them to m ('written im before a suffix', already in the m entry);
# this part keyed them to im (the adverb 'there') and needed a broadening that repeats m's. Rekeyed to m.
IMG = {
    "in (the form of the preposition m before a suffix; im·f 'in it')":
        "in (preposition; written im before a suffix, im·f 'in it')",
    "with (the form of the preposition m before a suffix; im·s 'with it')":
        "with (preposition; written im before a suffix, im·s 'with it')",
    "in (the form of the preposition m before a suffix)":
        "in (preposition; written im before a suffix, im·f 'in it')",
}
n_im = 0
for k, s in enumerate(S):
    for w in s['words']:
        if w['reading'] in ('im·f', 'im·s'):
            m = w['morph'][0]
            assert m['lemma'] == 'im' and m['gloss'] in IMG, (k, w['reading'], m)
            m['lemma'] = 'm'
            m['gloss'] = IMG[m['gloss']]
            n_im += 1
assert n_im == 5, n_im
assert [k for k, s in enumerate(S) for w in s['words'] for m in w['morph'] if m['lemma'] == 'im'] == [24]

# U24 rwḏ is intransitive 'be firm' (the transitive is srwḏ, U15); r rwd is 'for being firm', not 'to make (it) firm'.
# dd·i: the relative form 'which I gave' stays first (see review-2.md); the reason is added to the note.
put(24, 'l', 'which-I-gave (?) · to · make-firm · the-house · was-made · its-needs · there',
    'which-I-gave (?) · to · be-firm (?) · the-house · was-made · its-needs · there')
put(24, 'i', 'which I gave (?) to make it firm (?); as for the house (?), what it needed was made there.',
    'which I gave (?) for firmness (?); as for the house (?), what it needed was made there.')
sub(24, 'n', "a passive participle 'which are given', with the seated man as a classifier, is also possible (?).",
    "a passive participle 'which are given', with the seated man as a classifier, is also possible (?). The relative "
    "form is put first because after a verb the seated man is the suffix ·i everywhere else in this part; the "
    "passive suits the sense better, as Sinuhe gives nothing elsewhere in the passage.")
sub(24, 'n', "r rwd 'to make (it) firm' (?): r with the infinitive, and rwd,",
    "r rwd 'for being firm', for firmness (?): r with the infinitive of rwḏ, which is intransitive (the "
    "transitive 'make firm' is srwḏ, p. 24 l. 11); rwd is")
gput(24, 'rwd', 'rwḏ',
     "to make firm, be firm (verb; here spelled rwd, with the cord as classifier; r rwd 'to make (it) firm' (?); "
     "Maspero raoudou 'être fort, être vigoureux')",
     "to be firm (verb; here the infinitive after r, 'for being firm', for firmness (?); spelled rwd, with the cord as "
     "classifier; Maspero raoudou 'être fort, être vigoureux')")

# U16 sp: the glosses gave the numbers as figures ('sp 3', 'sp 4'); numbers are said as words.
gput(16, 'sp ḫmt', 'sp', "time, occasion (noun m.; sp 3 'three times')",
     "time, occasion (noun m.; sp ḫmt 'three times')")
gput(16, 'sp fdw', 'sp', "time, occasion (noun m.; sp 4 'four times')",
     "time, occasion (noun m.; sp fdw 'four times')")

# U4 sḏꜣwt: the gloss still led with 'treasures', which pass 1 took out of `l` / `i` as stock; the entry has none.
gsub(4, 'sḏꜣwt', 'sḏꜣwt', 'treasures, valuables, sealed goods (noun f. pl.;', 'sealed goods, valuables (noun f. pl.;')

# =====================================================================================================
# STYLE

# U7: 'made ... pass' -> 'caused ... to pass', as the rdi gloss ('to cause') and `l` ('caused-I').
put(7, 'i', 'I made the years pass from my limbs:', 'I caused the years to pass from my limbs:')

# U15: srwḏ as a passive is (?) in note and gloss and `i`, not in `l`.
put(15, 'l', 'its-timber · all · was-made-firm · as · new', 'its-timber · all · was-made-firm (?) · as · new')

# =====================================================================================================
assert glyph_state() == before
assert list(u.keys()) == top_keys
for s in S:
    assert len(s['n']) <= 1600, (s['ln'], len(s['n']))
json.dump(u, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', P)
