"""Reviewer pass 1 on sinuhe-07 units.json: the whole part (packet w0-w213, Maspero p. 24 l. 1 - p. 25 l. 9) and the
top-level about. Edits in place. Every edit asserts the text it replaces (glyph edits assert the old role and tr); the
sign codes and their order are asserted unchanged, and the top-level keys too. Run once.
Path: env UNITS_JSON, default the real units.json."""
import json, os
P = os.environ.get('UNITS_JSON',
                   '/home/user/Lectorium/.github/pipeline/sinuhe/drafts/sinuhe-07/units.json')
u = json.load(open(P, encoding='utf-8'))
S = u['sentences']
assert len(S) == 33, len(S)
before = [g['sign'] for s in S for w in s['words'] for g in w['glyphs']]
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


def role(w, i, sign, r, tr, old_role, old_tr):
    g = w['glyphs'][i]
    assert g['sign'] == sign, (w['reading'], i, g['sign'])
    assert g['role'] == old_role, (w['reading'], i, g['role'])
    assert g['tr'] == old_tr, (w['reading'], i, g['tr'])
    g['role'] = r
    g['tr'] = tr


def gput(w, mi, lemma, old, new, new_lemma=None):
    m = w['morph'][mi]
    assert m['lemma'] == lemma, (w['reading'], m['lemma'])
    assert m.get('gloss', '') == old, (w['reading'], m.get('gloss'))
    m['gloss'] = new
    if new_lemma:
        m['lemma'] = new_lemma


def gsub(w, mi, old, new):
    m = w['morph'][mi]
    assert m.get('gloss', '').count(old) == 1, (w['reading'], m.get('gloss'), old)
    m['gloss'] = m['gloss'].replace(old, new)


def topsub(field, old, new):
    assert u[field].count(old) == 1, (field, old)
    u[field] = u[field].replace(old, new)


# =====================================================================================================
# MAJOR: wording that echoes remembered modern English (and, where noted, also departs from `l`); rebuilt from the
# grammar and `l`.

# U4 'treasures from the Treasury': the stock phrase, and 'from' is not the genitive nt of `l`.
put(4, 'l', 'treasures (?) · in-it · of · the-Treasury', 'sealed-goods (?) · in-it · of · the-Treasury')
put(4, 'i', 'and treasures (?) from the Treasury in it.', 'and sealed goods (?) of the Treasury in it.')

# U5 'clothes of royal linen ... the king's finest oil': stock; `l` has 'linen · of-the-king'.
put(5, 'i', "There were clothes of royal linen (?), myrrh, the king's finest oil;",
    "There were clothes of the king's linen (?), myrrh, and the king's best oil;")

# U10 'I was dressed in fine linen and anointed with finest oil': stock line of the ending; the two statives are
# parallel (·kwi, ·kwi) and sd is doubtful in the gloss and note but not in l / i.
put(10, 'l', 'was-clothed-I · in · fine-linen · was-anointed-I · with · finest-oil',
    'was-clothed-I (?) · in · fine-linen · was-anointed-I · with · finest-oil')
put(10, 'i', 'I was dressed in fine linen and anointed with finest oil;',
    'I was clothed (?) in fine linen, I was anointed with the best oil;')

# U12 'I gave up the sand to those who live in it, and the tree-oil to him who anoints himself with it': stock.
put(12, 'l', 'gave-I · the-sand · to · those-who-are-in-it · the-oil · of · wood · to · one-who-anoints · with-it',
    'gave-I · the-sand · to · those-who-are-in-it · the-oil · of · wood · to · one-who-smears-himself · with-it')
put(12, 'i', 'I gave up the sand to those who live in it, and the tree-oil to him who anoints himself with it.',
    'I handed the sand over to those who dwell in it, and the wood-oil to the one who smears himself with it.')
sub(12, 'n', "n ḫt 'of wood', ḫt the branch M3 with t and a stroke: 'tree-oil', the cheap oil",
    "n ḫt 'of wood', ḫt the branch M3 with t and a stroke: 'wood-oil', the cheap oil")
sub(12, 'n', "n wrḥ im·s 'to one who anoints himself with it'", "n wrḥ im·s 'to one who smears himself with it'")
sub(12, 'n', "the participle 'one who anoints';", "the participle 'one who smears himself';")
gsub(word(12, 'wrḥ'), 0, "here the participle, 'one who anoints himself'", "here the participle, 'one who smears himself'")

# U16 'Meals were brought to me from the palace three or four times a day': stock; rebuilt in the Egyptian order
# (verb first) with the two numbers side by side, as `l` has them.
put(16, 'i', 'Meals (?) were brought to me from the palace three or four times a day,',
    'There were brought to me meals (?) from the palace, three times, four times in a day,')

# U19 'A pyramid of stone was built for me in the midst of the pyramids.': stock; verb first as in the Egyptian.
put(19, 'i', 'A pyramid of stone was built for me in the midst of the pyramids.',
    'There was built for me a pyramid of stone amid the pyramids.')

# U28 'My statue was adorned with gold, its kilt of electrum': stock; sẖr is doubtful (gloss, note) but not in i;
# šndyt·f m ḏꜥm is a clause with an adverbial predicate.
put(28, 'l', '(statement) · my-statue · was-adorned · with · gold · its-kilt · of · electrum',
    '(statement) · my-statue · was-adorned (?) · with · gold · its-kilt · of · electrum')
put(28, 'i', 'My statue was adorned with gold, its kilt of electrum;',
    'My statue was adorned (?) with gold, its kilt being of electrum;')

# U29 'it was His Majesty who had it made.': stock; rebuilt from in + participle rdi + infinitive irt·f.
put(29, 'i', 'it was His Majesty who had it made.', 'His Majesty it was who caused it to be made.')

# U30 'There is no humble man for whom the like was done.': stock; `l` has 'a-poor-man'.
put(30, 'i', 'There is no humble man for whom the like was done.', 'Not a poor man had the like done for him.')

# U31 'I was in the favours ... until there came the day of mooring': stock; `l` has 'under'.
put(31, 'i', 'I was in the favours that come from the king until there came the day of mooring.',
    'I was under favours from the king until the coming of the day to moor.')

# U32 colophon 'from its beginning to its end, as it was found in writing': stock; mi gmyt is 'like what was found'.
put(32, 'i', 'So it has come, from its beginning to its end, as it was found in writing.',
    'So it has come, its beginning to its end, like what was found in the written copy.')

# =====================================================================================================
# MINOR

# U0: `l` has 'their-arms'; i had 'hands'.
put(0, 'i', "Then I went out from within the inner chamber, the king's children giving me their hands.",
    "Then I went out from within the inner chamber, with the king's children giving me their arms.")

# U8: the published precedent for the bird read ḏꜣ after Maspero's z (sinuhe-05, ḏꜣtyw·i, p. 19 l. 10).
sub(8, 'n', "so the bird is read ḏꜣ after his letters;",
    "so the bird is read ḏꜣ after his letters, as the same bird was in ḏꜣtyw·i (p. 19 l. 10, the fifth part);")
gsub(word(8, 'ḏꜣꜥ·kwi'), 0, "read ḏꜣ after Maspero's letters (his z is ḏ);",
     "read ḏꜣ after Maspero's letters (his z is ḏ), as in sinuhe-05's ḏꜣtyw;")

# U9: 'gave back' is not in the Egyptian (rdi 'give').
put(9, 'i', 'I gave back the grime to the desert, and the clothes to the sand-travellers.',
    'I gave the grime to the desert, and the clothes to the sand-travellers.')

# U13: 'a man of property' does not follow `l` ('an-owner-of-a-garden (?)'); passive rdi with n·i first.
put(13, 'i', 'I was given the house of a man of property (?), such as belongs to a companion.',
    'There was given to me the house of an owner of a garden (?), such as a companion holds.')

# U14: ḥr qd·f is the progressive with ·f as object ('at building-it'); i had 'were at work on it'.
put(14, 'i', 'Many builders (?) were at work on it,', 'Many builders (?) were building it,')

# U15: in srwḏ only V25 carries the w, so V25 is the phonogram wḏ; the hand d before it is the complement (spelt d
# for ḏ, as in rwd). i 'made sound again' did not follow `l` 'was-made-firm · as · new'.
w = word(15, 'srwḏ')
role(w, 2, 'D46', 'comp', 'd', 'phon', 'd')
role(w, 3, 'V25', 'phon', 'wḏ', 'comp', 'wḏ')
sub(15, 'n', "The hand d is written before the sign that carries wḏ.",
    "The hand d is written before the sign that carries wḏ, as its complement (spelt d, as in rwd).")
put(15, 'i', 'and all its woodwork was made sound again.', 'and all its timber was made firm (?) anew.')

# U23: workmen are not 'over, in charge of' the necropolis; ḥr is 'at, on'. i dropped ntyw and the (?) of ḏꜣt tꜣ.
put(23, 'l', 'the-overseer · of-the-workmen · who-are · over · the-necropolis (?) · at · crossing · the-land · for · fine-materials (?) · all',
    'the-overseer · of-the-workmen · who-are · at · the-necropolis (?) · at · crossing · the-land (?) · for · fine-materials (?) · all')
put(23, 'i', 'the overseer of the workmen of the necropolis (?) went through the land for all the fine materials (?)',
    'the overseer of the workmen who are at the necropolis (?) was crossing the land (?) for all the fine materials (?)')
sub(23, 'n', "ḥr ḥrt 'over the necropolis': ḥr 'over, in charge of', and ḥrt,",
    "ḥr ḥrt 'at the necropolis': ḥr 'at, on' (it is their overseer who is in charge), and ḥrt,")
gput(word(23, 'ḥr', 0), 0, 'ḥr', 'over, in charge of (preposition)',
     "at, on (preposition; ntyw ḥr ḥrt 'who are at the necropolis')")

# U24: 'for the house' is not the grammar: pr stands first as the topic of ir ẖrt·f; rwd has (?) in the note.
put(24, 'i', 'which I gave (?) to make it firm; and for the house (?), what it needed was made there.',
    'which I gave (?) to make it firm (?); as for the house (?), what it needed was made there.')
sub(24, 'n', "pr 'house' is taken as the house of the tomb, its chapel (?),",
    "pr 'house' stands first as the topic, 'as for the house', taken as the house of the tomb, its chapel (?),")

# U26: the plain rectangle after ḫnt (N37, the pool š) is part of the word: ḫnt-š 'garden', which also gives
# Maspero's khounouît 'terrain boisé'; read as 'in front of', the rectangle had no part in the word.
w = word(26, 'ḫntt')
role(w, 2, 'X1', 'comp', 't', 'phon', 't')
role(w, 4, 'N37', 'phon', 'š', 'det', '')
assert w['say'] == 'khentet'
w['reading'] = 'ḫnt-š'
w['say'] = 'khenet-she'
gput(w, 0, 'ḫnt',
     "front (noun; m ḫnt 'in front of'; written here with t and with the nose and a rectangle (N37, approx) as classifiers; Maspero khounouît 'terrain boisé') (?)",
     "garden, pleasure-ground (?) (noun; written ḫnt (the jar W17 with n, t and the nose D19) and the pool š (N37, approx); Maspero khounouît 'terrain boisé, bois') (?)",
     new_lemma='ḫnt-š')
gput(word(26, 'm'), 0, 'm', "in (preposition; m ḫnt 'in front of')",
     "as (the m of predication; m ḫnt-š 'as a garden' (?))")
put(26, 'l', 'was-made-for-me · a-garden · of-the-necropolis (?) · fields · in-it · in · front · of-the-town',
    'was-made-for-me · a-plot (?) · of-the-necropolis (?) · fields · in-it · as · a-garden (?) · of-the-town')
put(26, 'i', 'a garden (?) of the necropolis (?) was made for me, with fields in it, in front of the town,',
    'a plot (?) of the necropolis (?) was made for me, with fields in it, as a garden (?) of the town,')
sub(26, 'n', "'a garden of the necropolis', a plot that serves the tomb (?)", "'a plot of the necropolis', one that serves the tomb (?)")
sub(26, 'n',
    "m ḫntt dmi: ḫntt is the jar W17 (ḫnt), n, t, the nose D19 and a plain long rectangle (approx N37; O39 is also possible), and dmi is the hand d, the jar W19 (mi), a reed, the hill-land and a stroke, 'town'. m ḫnt is the compound preposition 'in front of' (here written with t), 'in front of the town' (?). Maspero reads khounouît 'terrain boisé, bois', 'land with trees', which the nose classifier does not suit.",
    "m ḫnt-š dmi: ḫnt-š is the jar W17 (ḫnt) with n, t and the nose D19, the spelling of ḫnt 'front', then a plain long rectangle, the pool š (N37, approx; O39 is also possible): ḫnt-š 'garden, pleasure-ground' (?), which suits Maspero's khounouît 'terrain boisé, bois'. m is 'as', and dmi (the hand d, the jar W19 (mi), a reed, the hill-land and a stroke, 'town') a genitive without n, 'as a garden of the town' (?). Read m ḫnt dmi 'in front of the town', the rectangle would have no part in the word.")

# ABOUT: 'washed of the grime' is not in the text; the grime, the clothes and the sand are given away.
topsub('about', 'where he is shaved, washed of the grime of the desert, dressed in fine linen and anointed, and leaves the sand and its clothes to those who live there.',
       "where he is shaved (?), combed, dressed in fine linen and anointed, and gives the desert's grime, clothes and sand to those they belong to.")

# =====================================================================================================
# STYLE

# U7: `l` has 'my-limbs'.
put(7, 'i', 'I made the years pass from my body:', 'I made the years pass from my limbs:')
# U17: ḥrw-r 'over and above', and no echo of the stock 'besides what the ... gave'.
put(17, 'i', "besides what the king's children gave,", "over and above what the king's children gave,")
# U20-U22: ḥr + infinitive, the progressive, as `l` has it ('at taking', 'at drawing', 'at carving').
put(20, 'i', "His Majesty's overseer of surveyors (?) took in hand its site,",
    "His Majesty's overseer of surveyors (?) was taking up its ground (?),")
put(21, 'i', 'the overseer of the sealers (?) did the drawing (?),', 'the overseer of the sealers (?) was drawing (?),')
put(22, 'i', 'the overseer of the stonemasons carved,', 'the overseer of the stonemasons was carving,')

# =====================================================================================================
after = [g['sign'] for s in S for w in s['words'] for g in w['glyphs']]
assert after == before, 'sign codes or order changed'
assert list(u.keys()) == top_keys
for k, s in enumerate(S):
    assert len(s['n']) <= 1600, (k, len(s['n']))
with open(P, 'w', encoding='utf-8') as f:
    f.write(json.dumps(u, ensure_ascii=False, indent=1))
print('pass1_review: done ->', P)
