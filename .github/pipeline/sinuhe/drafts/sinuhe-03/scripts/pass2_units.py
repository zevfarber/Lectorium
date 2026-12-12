"""Reviewer pass 2 on sinuhe-03 units.json: edits in place. Sign codes and order are asserted unchanged.
Run once, after pass1_review.py and pass2_gloss.py (it asserts the text it replaces, and reads the final gloss.json to
check that no word whose lemma entry has several senses is left without its own morph gloss)."""
import json
D = '/home/user/Lectorium/.github/pipeline/sinuhe/drafts/sinuhe-03/'
P = D + 'units.json'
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


def mg(k, reading, lemma, gloss, nth=0, old=None):
    w = word(k, reading, nth)
    ms = [m for m in w['morph'] if m['lemma'] == lemma]
    assert len(ms) == 1, (k, reading, lemma)
    assert ms[0].get('gloss') == old, (k, reading, lemma, ms[0].get('gloss'))
    ms[0]['gloss'] = gloss


# U2 i: the sḏm·n·f iṯ·n·f was turned into a noun ('a conqueror'); rebuilt from the verb
sub(2, 'i', 'He was a conqueror while still in the egg.', 'He conquered while he was still in the egg.')

# U8 n: n kꜣ·f (n sḏm·f) rendered as a present with no word on the form (house: n sḏm·f is the past negation)
sub(8, 'n', "Maspero 'penser à, désirer'.",
    "Maspero 'penser à, désirer'. n sḏm·f mostly denies the past ('he did not think of'); beside the future of the "
    "clause before it is read here as a lasting state, 'he gives no thought to' (?).")

# U11 l: bw nfr is two words; l had one ('good')
sub(11, 'l', 'to-do · good · to', 'to-do · what-is · good · to')

# U26 l: dmit is 'what reached' (note, gloss: dmi 'touch, reach'); l had 'what-came'
sub(26, 'l', 'great · moreover · what-came · to-me', 'great · moreover · what-reached · to-me')

# U30 say: grg·tw is said with e between the consonants (as wḥm·tw 'wehemtu' in sinuhe-02)
w = word(30, 'grg·tw')
assert w['say'] == 'gergtu'
w['say'] = 'geregtu'

# U33 i: pfst is 'cooking' (l, note); i had 'prepared'
sub(33, 'i', 'and milk prepared in every way.', 'and milk cooked in every way.')

# U39 l, i: iw·i di·i is what Sinuhe used to do (the note; as the iw sḏm·f of units 37-38); l / i had a single past act
sub(39, 'l', 'I · gave · I · water', 'I · would-give · I · water')
sub(39, 'i', 'I gave water to the thirsty,', 'I would give water to the thirsty,')

# U42 n: the form of wꜣ (l 'who-fell') was not named
sub(42, 'n', "with r and an infinitive. Maspero lists",
    "with r and an infinitive; it is taken as the participle, 'who fell to', describing the Asiatics (it could also "
    "be the stative, 'being set on') (?). Maspero lists")

# U44 l: Egyptian order is ḥqꜣ pn 'ruler this' (as tꜣ pn 'land · this' in unit 5, ḥqꜣ pf 'ruler · that' in unit 62)
sub(44, 'l', 'this · ruler · of · Tjenu', 'ruler · this · of · Tjenu')

# U47 i: smw has no suffix ('the pastures', as l); i had 'its pastures'
sub(47, 'i', 'over its pastures and its wells.', 'over the pastures and its wells.')

# U5 morph gloss: the verb ḥqꜣ is not 'from ḥqꜣ ruler' (an unsupported derivation; the glossary broadening likewise)
mg(5, 'ḥqꜣ·n·f', 'ḥqꜣ', "to rule, govern (verb)", old="to rule (verb; from ḥqꜣ 'ruler')")

# --- morph glosses for words whose lemma entry (known, new or broadened) has several senses
POS = "the n of the sḏm·n·f, marking a completed action ('I have …', 'I …ed') (verb form)"
for k, s in enumerate(S):
    for j, w in enumerate(s['words']):
        for m in w['morph']:
            if m['lemma'] == 'sḏm·n·f' and not m.get('gloss'):
                prev = s['words'][j - 1] if j else None
                assert not (prev and prev['morph'][0]['lemma'] == 'n' and prev['morph'][0].get('gloss', '').startswith('not')), (k, w['reading'])
                m['gloss'] = POS
mg(3, 'mst·f', 'msi', "to give birth; (passive) to be born (verb; mst, the infinitive, 'being born')")
mg(7, 'rsyw', 'rsy', "southern (nisba adjective; plural rsyw)")
mg(8, 'mḥtt', 'mḥty', "northern (nisba adjective; feminine plural mḥtt)")
mg(9, 'ir·n·tw·f', 'ir', "to do, make (verb; ir·n·tw·f 'he was made')")
mg(11, 'ir', 'ir', "to do, make (verb; after tm, the negatival complement)")
mg(28, 'ir·n·i', 'ir', "to do, make (verb; with food as its object, 'I made, I had')")
mg(32, 'ir·tw', 'ir', "to do, make (verb)")
mg(46, 'ir·n·i', 'ir', "to do, make (verb; ir hd 'make an attack')")
mg(68, 'irt', 'ir', "to do, make (verb; irt, the infinitive; ir wpwt 'carry out an errand')")
mg(10, 'imi', 'imi', "cause, let (the imperative of rdi before a sḏm·f: imi rḫ·f 'let him know')")
mg(10, 'wꜣ', 'wꜣi', "to be far (verb; wꜣ r 'far from'; here the participle)")
mg(42, 'wꜣ', 'wꜣi', "to fall to, set about (verb; wꜣi r + infinitive)")
mg(11, 'tm·f', 'tm', "not to do, fail to (negative verb; n tm·f ir 'he does not fail to do')")
mg(11, 'nfr', 'nfr', "good (adjective; bw nfr 'the good, what is good')")
mg(14, 'nfr', 'nfr', "good (adjective; here the predicate, first in its clause)")
mg(19, 'nfr', 'nfr', "good (adjective)")
mg(12, 'nfr·ti', '·ti', "she, it (ending of the 3rd fem. sg. of the stative)")
mg(13, 'rḫ·ti', '·ti', "she, it (ending of the 3rd fem. sg. of the stative)")
mg(16, 'mni·f', 'mni', "to moor; to marry (a man) to (a woman) (verb; mni X m Y)")
mg(17, 'stp·i', 'stp', "to choose, select (verb)")
mg(22, 'ꜥꜣ', 'ꜥꜣ', "great, plentiful (adjective; here the predicate, first in its clause)")
mg(26, 'ꜥꜣ', 'ꜥꜣ', "great, plentiful (adjective; here the predicate, first in its clause)")
mg(26, 'grt', 'grt', "now, moreover (enclitic particle)")
mg(27, 'ḥqꜣ', 'ḥqꜣ', "ruler, chief (noun m.)")
mg(28, 'ẖrt', 'ẖrt', "what one has, what one needs (noun f.; ẖrt hrw 'what belongs to the day', the daily need)")
mg(29, 'ꜣšr', 'ꜣšr', "to roast (verb; m ꜣšr 'in roasting', on the roast)")
mg(30, 'wꜣḥ·tw', 'wꜣḥ', "to set, lay down, place (verb; of food, to set before someone)")
mg(37, 'ꜥb·f', 'ꜥb', "to stop, halt, stay (?) (verb; Maspero 's'arrêter, se poser'; not ꜥb 'horn')")
mg(49, 'nḥm·n·i', 'nḥm', "to take away, carry off (verb)")
mg(53, 'qnw·i', 'qn', "valour, brave deeds (noun m. pl., qnw; from qn 'be brave')")
mg(65, 'wsṯn·i', 'wsṯn', "to stride, move freely, go unhindered (verb)")

after = [g['sign'] for s in u['sentences'] for w in s['words'] for g in w['glyphs']]
assert before == after
# every word whose lemma entry has several senses now carries its own gloss
known = json.load(open(D + 'known-lemmas.json'))
gl = json.load(open(D + 'gloss.json'))
G = dict(known)
G.update({a: b for a, b in gl.items() if a != '__broaden__'})
G.update(gl['__broaden__'])
left = [(k, w['reading'], m['lemma']) for k, s in enumerate(S) for w in s['words'] for m in w['morph']
        if not m.get('gloss') and ' · ' in G[m['lemma']]]
assert not left, left
json.dump(u, open(P, 'w'), ensure_ascii=False, indent=1)
print('pass 2 units: done')
