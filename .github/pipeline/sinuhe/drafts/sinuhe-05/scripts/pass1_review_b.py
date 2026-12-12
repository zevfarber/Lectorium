"""Reviewer pass 1 (b) on sinuhe-05 units.json: units 35-64 only (packet w250-w507). Edits in place.
Run once, before or after pass1_review_a (units 0-34): it touches only units 35-64 and does not depend on order.
Every edit asserts the text it replaces; the whole sign sequence (codes and order) is asserted unchanged, and
units 0-34 are asserted byte-for-byte as loaded.
Path: env UNITS_JSON (default the real units.json)."""
import json, os
P = os.environ.get('UNITS_JSON', '/home/user/Lectorium/.github/pipeline/sinuhe/drafts/sinuhe-05/units.json')
u = json.load(open(P))
S = u['sentences']
assert len(S) == 65, len(S)
LO, HI = 35, 64
seq = lambda: [g['sign'] for s in u['sentences'] for w in s['words'] for g in w['glyphs']]
before = seq()
other = json.dumps(S[:LO], ensure_ascii=False, sort_keys=True)
head = json.dumps({k: v for k, v in u.items() if k != 'sentences'}, ensure_ascii=False, sort_keys=True)


def chk(k):
    assert LO <= k <= HI, ('unit outside this reviewer\'s range', k)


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


def gloss(w, mi, old, new):
    m = w['morph'][mi]
    assert m.get('gloss') == old, (w['reading'], m.get('gloss'))
    if new is None:
        del m['gloss']
    else:
        m['gloss'] = new


def glyph(w, gi, sign, **kv):
    g = w['glyphs'][gi]
    assert g['sign'] == sign, (w['reading'], gi, g)
    for f, (old, new) in kv.items():
        assert g[f] == old, (w['reading'], gi, f, g[f])
        g[f] = new


# ======================================================================= MAJOR
# U36: wnn is not a clause-of-circumstance form; the wnn clause is the object of siꜣ·f, which the draft gave
# no object ('perceives (it)').
put(36, 'l', 'the-lord · of-perception · who-perceives · the-common-folk · perceives-he · as · the-Majesty · of · the-palace\n'
    'while-was · the-servant · here · afraid · to-say · it',
    'the-lord · of-perception · who-perceives · the-common-folk · perceives-he · as · the-Majesty · of · the-palace\n'
    'that-is · the-servant · here · afraid · to-say · it')
put(36, 'i', 'The lord of perception, who perceives the common folk, perceives (it) as the Majesty of the palace,\n'
    'while the servant here was afraid to say it.',
    'The lord of perception, who perceives the common folk, perceives, as the Majesty of the palace,\n'
    'that the servant here is afraid to say it.')
gloss(word(36, 'wnn'), 0, "to be (verb; wnn, the sḏm·f opening a clause of circumstance, 'while … was')",
      "to be (verb; wnn, the form of wn 'be' that makes a noun clause, here the object of siꜣ·f, 'that … is')")
sub(36, 'n', "siꜣ·f 'he perceives' is the sḏm·f, with no object written.",
    "siꜣ·f 'he perceives' is the sḏm·f; its object is the wnn clause that follows (p. 18 l. 3).")
sub(36, 'n', "wnn (the hare E34 wn with n, n) is the sḏm·f of wnn opening a clause of circumstance, 'while … was';",
    "wnn (the hare E34 wn with n, n) is the form of wn 'be' that makes a noun clause, here the object of siꜣ·f: "
    "'he perceives that the servant here is afraid'. A clause of circumstance would want iw or wn, not wnn; "
    "with no other object for siꜣ·f, the noun clause is the reading the grammar asks for;")

# U38: i had left l ('is making wise') for a remembered 'gives understanding'
put(38, 'i', 'The great god, the likeness of Ra, himself gives understanding to the one who works for him.',
    'The great god, the likeness of Ra, is himself making wise the one who works for him.')

# U44-45: 'it was not planned' / 'I did not devise it' / 'what parted me from my place' are remembered wording;
# rwd·i is a sḏm·f with ·i as subject (the note says so), not 'what parted me'.
put(44, 'l', 'now · flight · this · which-made · the-servant · here · not · was-planned-it · not · it · in · my-heart',
    'now · flight · this · which-made · the-servant · here · not · was-thought-of-it · not · it · in · my-heart')
put(44, 'i', 'Now this flight that the servant here made, it was not planned; it was not in my heart.',
    'Now this flight that the servant here made: it was not thought of; it was not in my heart.')
gloss(word(44, 'ḫmt·s'), 0, "to think, plan, intend (verb; here the passive sḏm·f, 'it was planned')",
      "to think, intend (verb; here the passive sḏm·f, 'it was thought of')")
sub(44, 'n', "n ḫmt·s 'it was not planned' (p. 18 l. 12)", "n ḫmt·s 'it was not thought of' (p. 18 l. 12)")
put(45, 'l', 'not · devised-I (?) · it · not · know-I · parted-I (?) · from · my-place',
    'not · contrived-I (?) · it · not · knew-I · went-away-I (?) · from · my-place')
put(45, 'i', 'I did not devise (?) it; I do not know what parted me (?) from my place.',
    'I did not contrive (?) it; I did not know that I was going away (?) from my place.')
sub(45, 'n', "n qmd·i s 'I did not devise (?) it'", "n qmd·i s 'I did not contrive (?) it'")
sub(45, 'n', "point rather to a verb of planning, 'devise, think out' (?).",
    "point rather to a verb of thinking out, 'contrive' (?).")
sub(45, 'n', "n rḫ·i 'I do not know' (r, ḫ, the roll, ·i), with a sḏm·f as its object:",
    "n rḫ·i 'I did not know' (r, ḫ, the roll, ·i), n sḏm·f, the negative of the past (in sinuhe-02 the same "
    "n rḫ·i is rendered as a present, 'I do not know'; here the passage tells of the flight as a thing past), "
    "with a sḏm·f as its object:")
sub(45, 'n', "read here as a verb of going away, akin to rwi 'go away, depart from' (?), 'that I parted from' (p. 19 l. 1).",
    "read here as a verb of going away, akin to rwi 'go away, depart from' (?), 'that I was going away from' "
    "(p. 19 l. 1), with ·i as its subject: he did not know he was leaving, as in a dream (the next unit). It is "
    "not rwḏ 'be firm' (sinuhe-04), which the hand d might suggest: the walking legs and r 'from' point to motion.")

# U46: 'It was like a dream' is remembered wording and drops sšm
put(46, 'i', 'It was like a dream.', 'It was after the fashion of a dream.')

# U50-51: 'Only my limbs were trembling' / 'drawing me on' are remembered wording; l has 'except-that'
put(50, 'i', 'Only my limbs were trembling (?), my feet were running,\nmy heart was leading me,',
    'Except that my limbs quivered (?), my feet were running,\nmy heart was leading me,')
put(51, 'l', 'the-god · who-ordained · flight · this · was · drawing-me',
    'the-god · who-ordained · flight · this · was · dragging-me')
put(51, 'i', 'the god who had ordained this flight was drawing me on.',
    'the god who ordained this flight was dragging me along.')
gloss(word(51, 'stꜣ·i'), 0, "to drag, draw along (verb; here the infinitive after ḥr, with ·i as object, 'drawing me')",
      "to drag, draw along (verb; here the infinitive after ḥr, with ·i as object, 'dragging me')")
sub(51, 'n', "ḥr stꜣ·i 'was drawing me':", "ḥr stꜣ·i 'was dragging me' (Maspero 'aller ou tirer à la cordelle', of hauling on a rope):")
# the note quoted sinuhe-04 u49 as drafted, not as published
sub(51, 'n', "In sinuhe-04 Sinuhe called on 'the god, whichever you are, who ordained my flight';",
    "In sinuhe-04 Sinuhe called on 'O god, whatever god ordained my flight';")

# U52: 'proud of heart' - the word is sꜣ 'back' (l: 'high · of-back'); 'heart' is not in the Egyptian
put(52, 'i', 'Nor was I proud of heart (?).', 'Nor was I high of back (?).')

# U55-56: 'Whether I am in the Residence or in this place, it is you who cover this horizon' is remembered wording
put(55, 'i', 'Whether I am in the Residence or in this place,',
    'Look, I may be in the Residence; look, I may be in this place (?):')
for nth in (0, 1):
    gloss(word(55, 'mk', nth), 0, "look (particle; here mk … mk, 'whether … or' (?))",
          "look (particle; here mk … mk, two cases set side by side, 'look, I may be … look, I may be …' (?))")
sub(55, 'n', "taken as alternatives, 'whether … or' (?):",
    "taken as two cases set side by side, 'look, I may be … look, I may be …' (?):")
put(56, 'l', 'you · (is) · who-cover · horizon · this', 'you · (is) · who-clothe · horizon · this')
put(56, 'i', 'it is you who cover this horizon.', 'it is you, indeed, who clothe this horizon.')
gloss(word(56, 'ḥbs'), 0,
      "to cover, clothe (verb; here the participle after ntk, 'who covers'; Maspero 'étoffe, vêtement, voile')",
      "to clothe, cover (verb; here the participle after ntk, 'who clothes'; Maspero 'étoffe, vêtement, voile')")
sub(56, 'n', "ḥbs 'who covers' is", "ḥbs 'who clothes' is")
sub(56, 'n', "the verb 'clothe, cover'", "the verb 'clothe, cover', the cloth classifier pointing to 'clothe'")

# U57-58: 'drunk when you wish' / 'breathed when you say so' are remembered wording
put(57, 'l', 'rises · the-sun-disk · for · love-of-you\nthe-water · in · the-river · is-drunk-it · when-you-wish',
    'rises · the-sun-disk · for · love-of-you\nthe-water · in · the-river · is-drunk-it · if-you-desire')
put(57, 'i', 'The sun rises for love of you;\nthe water in the river is drunk when you wish it.',
    'The sun-disk rises for love of you;\nthe water in the river is drunk if you desire it.')
gloss(word(57, 'mr·k'), 0, "to wish, desire (verb; here a sḏm·f in a clause of circumstance, 'when you wish')",
      "to wish, desire (verb; here a sḏm·f in a clause of circumstance, 'if you desire')")
sub(57, 'n', "mr·k 'when you wish':", "mr·k 'if you desire':")
put(58, 'l', 'the-air · in · the-sky · is-breathed-it · when-you-say', 'the-air · in · the-sky · is-breathed-it · if-you-say')
put(58, 'i', 'The air in the sky is breathed when you say so.', 'The air in the sky is breathed if you say so.')
gloss(word(58, 'ḏd·k'), 0, "to say, speak (verb; here a sḏm·f in a clause of circumstance, 'when you say (so)')",
      "to say, speak (verb; here a sḏm·f in a clause of circumstance, 'if you say (so)')")
sub(58, 'n', "ḏd·k 'when you say (so)'", "ḏd·k 'if you say (so)'")

# U61: 'One lives on the breath that you give' is remembered wording; l has 'of · what-you-give'
put(61, 'i', 'One lives on the breath that you give.', 'One lives on the breath of your giving.')

# U63: 'I was allowed to spend a day in Iaa handing over my property' is remembered wording
put(63, 'i', 'I was allowed to spend a day in Iaa handing over my property to my children.',
    'Leave was given me to spend a day in Iaa, handing over my things to my children.')

# ======================================================================= MINOR
# U35: 'the prayer' - the Egyptian (and l) has no article: nḥ pw 'it is a prayer'
put(35, 'i', 'This is the prayer of the servant here to his lord, who rescues (?) from the West.',
    'This is a prayer of the servant here to his lord, who rescues (?) from the West.')
# U35 imnt: R14 carries imn, so the t is not a complement (as sinuhe-01 imntt / imnty)
glyph(word(35, 'imnt'), 1, 'X1', role=('comp', 'phon'))

# U38 ḏs·f: the misprint note opens the unit's note (README 5b), and allows that the 'hand' may be this type's bolt
sub(38, 'n', 'Maspero p. 18 ll. 4–5. ', 'Maspero p. 18 ll. 4–5. The print has ḏd·f at the end, a misprint for ḏs·f, '
    'corrected here. ')
sub(38, 'n', "The print has the hand d, a misprint for the bolt s of ḏs·f 'himself', which is the only reading the sentence allows:",
    "In this type the bolt (a bar with a double knot, as in sšsꜣ) and the hand (a dark knobbed bar) are close: the "
    "sign, coded as the hand (approx) and kept so, is a misprint for the bolt or the bolt itself misread. The word "
    "is ḏs·f 'himself', the only reading the sentence allows:")
gloss(word(38, 'ḏs·f'), 0, "self (noun; ḏs·f 'himself'; here printed with the hand d, a misprint for the bolt s)",
      "self (noun; ḏs·f 'himself'; its s here printed like the hand d, a misprint or a misread bolt)")

# U39: i against l ('his-counsel'); the arm in nḏ is not like Qedem's (there it is spelled ꜥ, house rule)
put(39, 'i', 'The servant here is taking counsel about it (?), and it is put to me under his guidance there (?).',
    'The servant here is taking counsel about it (?), and it is given to me under his counsel there (?).')
sub(39, 'n', 'which is printed and not read (as the arm in Qedem);', 'which is printed and not read (?);')

# U41: in wḏ the w is V25's complement, not a sign 'written, not read'; i dropped ·f; the y of ḫnty is not written
glyph(word(41, 'wḏ'), 1, 'G43', role=('phon', 'comp'))
gloss(word(41, 'wḏ'), 0, "to command (verb; here a sḏm·f of wish, 'may … command'; the w is written, not read)",
      "to command (verb; here a sḏm·f of wish, 'may … command')")
sub(41, 'n', 'The w is written but not read. ', 'The w is the complement of wḏ. ')
put(41, 'i', 'Now let Your Majesty command that there be brought (?) Meki from Qedem, Khenti-aiaush from Khent-kashu, '
    'and Menus from the two lands of the Fenkhu.',
    'Now may Your Majesty command that he be brought (?): Meki from Qedem, Khenti-aiaush from Khent-kashu, '
    'Menus from the two lands of the Fenkhu.')
sub(41, 'n', '(Maspero Khounti-iâoushou);',
    "(Maspero Khounti-iâoushou; the y of ḫnty 'he of Khent-' is not written, and the reading supplies it from the "
    "land's name that follows (?));")

# U42: i paraphrased ('came to be what he is'); the pw label contradicted itself
put(42, 'i', 'They are rulers, witnesses (?), every one (?) of whom came to be what he is through love of your ka.',
    'They are rulers, witnesses (?), each one (?) of whom came into being through the love of your ka.')
gloss(word(42, 'pw'), 0, "it is, they are (pw as copula: 'A pw B', 'B is A')",
      "they are (pw as the subject of a sentence without a verb: 'A pw', 'they are A')")
sub(42, 'n', "and pw, 'they are rulers': in 'A pw B' the pw sentence names what the men just listed are.",
    "and pw, 'they are rulers': a sentence 'A pw' with pw as its subject, naming what the men just listed are; "
    "mtrw tnw … stands after it in apposition (as 'A pw B' it would say 'the witnesses … are rulers', the same "
    "thought).")
w = word(42, 'mtrw')
assert w['say'] == 'metru'
w['say'] = 'meteru'  # classroom rule: e between consonants (sinuhe-04 mtrw·i 'meterui')

# U45: lemma note above (major); nothing more

# U47: 'as when' / 'marshes' (ḫꜣt is singular, l 'the-marsh')
put(47, 'i', 'as when a man of the Delta sees himself in Elephantine,\na man of the marshes in the Southern Land (?).',
    'as a man of the Delta sees himself in Elephantine,\na man of the marsh in the Southern Land (?).')

# U53: 'his land' - no suffix is written (l 'the-land'; the note 'who knows the land')
put(53, 'i', 'A man who knows his land is afraid (?).', 'A man who knows the land is afraid (?).')
gloss(word(53, 'tꜣ'), 0, "land (noun m.; here one's own land (?))", 'land (noun m.)')

# U56 ꜣḫt: N27 is ꜣḫt (sinuhe-01, -02), the t its complement
glyph(word(56, 'ꜣḫt'), 0, 'N27', tr=('ꜣḫ', 'ꜣḫt'))

# U59: i dropped ·i ('my-dependants'); 'gained' is not 'made' (?); the sign's own values for ḏꜣtyw
put(59, 'i', 'The servant here will hand over the dependants (?) that the servant here has gained in this place.',
    'The servant here will hand over my dependants (?), whom the servant here has gained (?) in this place.')
sub(59, 'n', "the value ḏꜣ for the bird is his, not the sign's (?).",
    "the value ḏꜣ for the bird is his, not the sign's (?). The sign's own values (pꜣ, as in the Ani parts, or ḫn) "
    "give no word for people that suits the line.")

# U59-60: the walking legs printed in tn's group belong by sense to iwt (packet UNSURE w460-461; Maspero's Glossaire
# s.v. éiouît); moved across the unit boundary, the sign sequence keeping its order.
tn = S[59]['words'][-1]
iwt = S[60]['words'][0]
assert tn['reading'] == 'tn' and [g['sign'] for g in tn['glyphs']] == ['X1', 'N35', 'D54'] and tn['q'] == '0:1-2', tn
assert iwt['reading'] == 'iwt' and [g['sign'] for g in iwt['glyphs']] == ['G43', 'X1'] and iwt['q'] == '0-1', iwt
legs = tn['glyphs'].pop()
assert legs == {'sign': 'D54', 'role': 'det', 'tr': '', 'approx': True}, legs
tn['q'] = '0:1'
assert tn['morph'] == [{'lemma': 'tn', 'g': [0, 1, 2], 'gloss': 'this (demonstrative, f. sg., after its noun; the walking '
                        'legs printed after it belong by sense to iwt, the next word)'}], tn['morph']
tn['morph'] = [{'lemma': 'tn', 'g': [0, 1]}]
iwt['glyphs'].insert(0, legs)
iwt['q'] = '0-1-2'
assert iwt['morph'] == [{'lemma': 'iwi', 'g': [0, 1], 'gloss': "to come (verb; iwt, the infinitive, 'a coming'; written w "
                         "and t, its reed not written and its walking legs printed with the word before) (?)"}], iwt['morph']
iwt['morph'] = [{'lemma': 'iwi', 'g': [0, 1, 2], 'gloss': "to come (verb; iwt, the infinitive, 'a coming'; written with "
                 "the walking legs, w and t, its reed not written; the legs printed first) (?)"}]
sub(59, 'n', "The walking legs printed after tn belong by sense to the next word, iwt (Maspero's Glossaire quotes them so, "
    "s.v. éiouît); the build keeps them where they are printed, in the group of tn, as a sign not read there.",
    "The walking legs printed in the group of tn belong by sense to the next word, iwt (Maspero's Glossaire quotes "
    "them so, s.v. éiouît), and are given to it in the next unit; the signs keep their order.")
sub(60, 'n', "iwt 'a coming' is w and t (the reed not written, the walking legs printed with the word before: see the "
    "last unit; Maspero 'éiouît pou, puisqu'on est venu').",
    "iwt 'a coming' is the walking legs, w and t: the reed is not written, and the legs, the classifier of motion, "
    "are printed before the w, in the group of tn at the end of the last unit, where Maspero's Glossaire (s.v. "
    "éiouît) takes them with this word, as they are taken here (Maspero 'éiouît pou, puisqu'on est venu').")

# U62: wꜣs has no t, so X1 is not a complement; mr may as well be a wish (a blessing closes the letter)
glyph(word(62, 'wꜣst'), 1, 'X1', role=('comp', 'phon'))
sub(62, 'n', 'the sḏm·f, with three gods as its subject.',
    "the sḏm·f, with three gods as its subject (it may also be a wish, 'may Ra, Horus and Hathor love …', as the "
    "letter closes with a blessing).")

# ======================================================================= STYLE
put(40, 'i', 'Your Majesty is Horus who takes possession; your arms are strong against all lands.',
    'Your Majesty is Horus who seizes; your arms are strong against all lands.')
put(64, 'i', 'My eldest son was over my tribe; my tribe and all my property were in his hand.',
    'My eldest son was over my tribe; my tribe and all my things were in his hand.')

# ======================================================================= checks
assert seq() == before, 'sign codes or order changed'
assert json.dumps(S[:LO], ensure_ascii=False, sort_keys=True) == other, 'units 0-34 changed'
assert json.dumps({k: v for k, v in u.items() if k != 'sentences'}, ensure_ascii=False, sort_keys=True) == head
for k in range(LO, HI + 1):
    for w in S[k]['words']:
        n = len(w['glyphs'])
        assert sorted(x for m in w['morph'] for x in m['g']) == list(range(n)), (k, w['reading'])
json.dump(u, open(P, 'w'), ensure_ascii=False, indent=1)
print('pass1_review_b: done ->', P)
