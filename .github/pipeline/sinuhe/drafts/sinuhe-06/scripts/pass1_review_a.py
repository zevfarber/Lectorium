"""Reviewer pass 1 (a) on sinuhe-06 units.json: units 0-25 (packet w0-w183, Maspero p. 20 l. 3 - p. 21 l. 10) and the
top-level titleEn, part and about. Edits in place. Every edit asserts the text it replaces; the sign codes and their
order are asserted unchanged, and units 26-67 are asserted untouched, so the script runs the same before or after the
other reviewer's script (which touches only units 26-67). Run once. Path: env UNITS_JSON, default the real units.json."""
import json, os, copy
P = os.environ.get('UNITS_JSON',
                   '/home/user/Lectorium/.github/pipeline/sinuhe/drafts/sinuhe-06/units.json')
u = json.load(open(P))
S = u['sentences']
assert len(S) == 68, len(S)
before = [g['sign'] for s in S for w in s['words'] for g in w['glyphs']]
LAST = 25
others = copy.deepcopy(S[LAST + 1:])
top_keys = set(u.keys())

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

def put(k, field, old, new):
    chk(k)
    assert S[k][field] == old, (k, field, S[k][field])
    S[k][field] = new

def role(w, i, sign, r, tr, old_role, old_tr):
    g = w['glyphs'][i]
    assert g['sign'] == sign, (w['reading'], i, g['sign'])
    assert g['role'] == old_role, (w['reading'], i, g['role'])
    assert g['tr'] == old_tr, (w['reading'], i, g['tr'])
    g['role'] = r
    g['tr'] = tr

def say(w, old, new):
    assert w['say'] == old, (w['reading'], w['say'])
    w['say'] = new

def gsub(w, mi, old, new):
    m = w['morph'][mi]
    assert m.get('gloss', '').count(old) == 1, (w['reading'], m.get('gloss'), old)
    m['gloss'] = m['gloss'].replace(old, new)

def topsub(field, old, new):
    assert u[field].count(old) == 1, (field, old)
    u[field] = u[field].replace(old, new)

# =====================================================================================================
# MAJOR: wording that echoes remembered modern English; rebuilt from the grammar
# U3 'the commander there, who was in charge of the patrol, sent a message to the Residence to make it known'
put(3, 'l', 'the-commander · there · who-was · in-charge-of · the-patrol · sent-he · a-message · to · the-Residence · in-order-to · cause · that-it-be-known',
    'the-commander · there · who-was · over · the-men-of-the-rounds · sent-he · a-message · to · the-Residence · in-order-to · cause · that-one-know')
put(3, 'i', 'The commander there, who was in charge of the patrol, sent a message to the Residence to make it known.',
    'The commander there, the one over the men of the rounds, sent a message to the Residence to have it known.')
sub(3, 'n', "nty m-sꜣ pẖrt 'who was in charge of the patrol':", "nty m-sꜣ pẖrt 'who was over the men of the rounds':")
sub(3, 'n', "rḫ·tw is r, the ring ḫ (approx), a low roll, t and w, the sḏm·f after rdi in the passive.",
    "rḫ·tw is r, the ring ḫ (approx), a low roll, t and w, the sḏm·f after rdi with the impersonal tw, 'that one know', so 'to have it known'.")

# U11-U12 '... someone came to summon me' / 'four men to come for me and four men to go with me'
put(11, 'i', 'When the land grew light, very early in the morning (lit. morning, twice), someone came to summon me.',
    'When the land grew light, very early in the morning (lit. morning, twice), one came calling to me,')
put(12, 'i', 'four men to come for me and four men to go with me (?), leading me to the palace.',
    'four men coming and four men going (?), leading me to the palace.')

# U14 'The king's children were standing in the gateway (?) to meet me.'
put(14, 'i', "The king's children were standing in the gateway (?) to meet me.",
    "The king's children stood in the gateway (?), there to meet me (lit. making my meeting).")

# U16 'on the great throne' (l has 'the-seat · great')
put(16, 'i', 'I found His Majesty on the great throne in a recess (?) of electrum.',
    'I found His Majesty upon the great seat, in a recess (?) of electrum.')

# U19 'I was like a man seized by the dusk.'
put(19, 'l', 'I-was · like · a-man · seized · by · the-dusk', 'I-was · like · a-man · taken · by · the-dusk')
put(19, 'i', 'I was like a man seized by the dusk.', 'I was like a man whom the dusk has taken.')
gsub(word(19, 'iṯw'), 0, "here the passive participle, 'seized'", "here the passive participle, 'taken, seized'")

# U25 'after roaming the foreign lands ... Old age has fallen upon you' ('your' is not in the Egyptian)
put(25, 'i', 'after roaming (lit. striking) the foreign lands and making your flight. Old age has fallen upon you;',
    'having tramped (lit. struck) the foreign lands and taken flight. Old age has set upon you;')
sub(25, 'n', "ir·n·k wꜥrt 'having made (your) flight'", "ir·n·k wꜥrt 'having made flight', fled")

# =====================================================================================================
# MINOR
# U4: iwt after rdi is the subjunctive sḏm·f of iwi (written with t, iwt), imy-r its subject; not an infinitive
put(4, 'l', "then-caused · His-Majesty · the-coming · of-an-overseer · of-the-field-workers · able · of · the-king's-house",
    "then-caused · His-Majesty · come · an-overseer · of-the-field-workers · able · of · the-king's-house")
sub(4, 'n', "after rdi the verb that is caused follows, and the t is read as the infinitive, 'caused the coming of' (?).",
    "after rdi the verb that is caused stands in the sḏm·f (the subjunctive), which iwi writes with t, iwt; imy-r is its subject: 'caused that an overseer come'.")
gsub(word(4, 'iwt'), 0, "after rdi, 'cause to come'; the t read as the infinitive, 'the coming (of)' (?)",
     "after rdi, 'cause to come'; here the subjunctive sḏm·f iwt, written with t, with imy-r as its subject")

# U6: the bolt-on-legs O35 keeps the bolt's z (house: O34 z; sinuhe-01 and -04 O35 tr zb)
role(word(6, 'sbt·i'), 0, 'O35', 'phon', 'zb', 'phon', 'sb')

# U15: ꜥ-ẖnwty is 'the inner chamber' (house: sinuhe-01, -04, and half 2 here); stꜣw is 'who led' in l
put(15, 'l', 'the-companions · who-led · me · to · the-columned-hall · in-the-act-of · putting-me · on · the-way · to-the-private-apartments',
    'the-companions · who-led · me · to · the-columned-hall · in-the-act-of · putting-me · on · the-way · to-the-inner-chamber')
put(15, 'i', 'The companions who had brought me to the columned hall were setting me on the way to the private apartments.',
    'The companions who had led me to the columned hall were putting me on the way to the inner chamber.')
sub(15, 'n', "ḥr wꜣt ꜥ-ẖnwty 'on the way to the private apartments':", "ḥr wꜣt ꜥ-ẖnwty 'on the way to the inner chamber':")
# Aa28: the coordinator asked for the reading to be checked. ty is right: sinuhe-01 and -04 have the pestle U33 (ty)
# in this word, Maspero's âkhounouîti ends in -ti, and Aa28 writes qd elsewhere (Qdm), which the word cannot have.
sub(15, 'n', "The tall thin sign stands where sinuhe-01 has the pestle U33 (ty) and is read ty (?).",
    "The tall thin sign stands where sinuhe-01 and -04 have the pestle U33 (ty), and Maspero ends in -ti: it is read ty, Aa28 being only the nearest shape (?).")
sub(15, 'n', "(D37 by sense, the house rule), t and ·i as object.", "(D37 by sense), t and ·i as object.")

# U18: the 'lizard' is this type's form of the waterskin šd, as in šd p. 18 l. 2 (sinuhe-05); d is its complement
w = word(18, 'wšd·i')
role(w, 1, 'I1', 'phon', 'šd', 'phon', 'š')
role(w, 2, 'D46', 'comp', 'd', 'phon', 'd')
gsub(w, 0, "written w, the lizard I1 (usually ꜥšꜣ), read š here (?), and d,",
     "written w, the sign coded as the lizard I1, read as the type's form of the waterskin šd (?), and d as its complement,")
sub(18, 'n', "The lizard usually writes ꜥšꜣ; here it stands for the š of wšd 'address, greet' (?), and Maspero's ouâshadou 'interpeller' keeps its ꜥ.",
    "The lizard usually writes ꜥšꜣ. Here it is read as Maspero's form of the waterskin šd, as in šd 'rescue' on p. 18 l. 2 (the last part), where his šd was also coded as a lizard; with the hand d as its complement it gives wšd 'address, greet' (?). Maspero's ouâshadou 'interpeller' has an ꜥ that the signs do not give.")

# U20: a stative of masculine bꜣ would end in ·w, not t
sub(20, 'n', "The t is read as an infinitive ending, or a stative ending (?).",
    "The t is read as an infinitive ending (?): a stative with the masculine bꜣ as its subject would end in ·w, not t.")
gsub(word(20, 'stꜣt'), 0, "the t read as the infinitive, or a stative ending (?)", "the t read as the infinitive (?)")

# U25: the note must not speak of the pipeline
sub(25, 'n', "The king's sentence goes on in the next half (pḥ·n·k iꜣwt 'you have reached old age'); the unit boundary falls between two clauses.",
    "The king's words go on with pḥ·n·k iꜣwt 'you have reached old age'.")

# say by the classroom rule (e between consonants inside the stem) and the published wꜣwt 'waut' (sinuhe-02)
say(word(5, 'ꜣtp·t'), 'atpet', 'atepet')
say(word(2, 'wꜣwt-ḥr'), 'Wawet-Horus', 'Waut-Horus')
say(word(6, 'wꜣwt-ḥr'), 'Wawet-Horus', 'Waut-Horus')
sub(2, 'n', "The name is said Wawet-Horus.", "The name is said Waut-Horus (wꜣwt is said waut, as in sinuhe-02).")

# ABOUT: house renderings ('the king's children'; ꜥ-ẖnwty 'the inner chamber')
topsub('about', 'the queen and the royal children are brought in', "the queen and the king's children are brought in")
topsub('about', 'taken to the inner apartments to be provided for', 'taken to the inner chamber to be provided for')

# =====================================================================================================
# STYLE
# U5-U6: 'following' twice; m-sꜣ·i is 'behind me' in l
put(6, 'i', 'who had come following me, escorting me to the Ways of Horus.',
    'who had come behind me, escorting me to the Ways of Horus.')
# U7-U8: U8 opens in lower case ('and ...') after a full stop
put(7, 'i', 'I called each one of them by his name.', 'I called each one of them by his name;')
# U10: both infinitives are doubtful (l has (?) on each)
put(10, 'i', 'with mixing and brewing (?) going on beside me, until I reached the town of Itj-tawy.',
    'with mixing (?) and brewing (?) going on beside me, until I reached the town of Itj-tawy.')
# U13: the unit opens a new page; give it
sub(13, 'n', "dhn·n·i is the long hand d", "Maspero p. 21 l. 1. dhn·n·i is the long hand d")
# U21: rḫ·i after the negative clause: he could not tell life from death; 'that I might know' read as a purpose met
put(21, 'i', 'my heart was not in my body, that I might know life from death.',
    'my heart was not in my body for me to know life from death.')

# =====================================================================================================
after = [g['sign'] for s in S for w in s['words'] for g in w['glyphs']]
assert after == before, 'sign codes or order changed'
assert S[LAST + 1:] == others, 'units 26-67 changed'
assert set(u.keys()) == top_keys
json.dump(u, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('pass1_review_a: done ->', P)
