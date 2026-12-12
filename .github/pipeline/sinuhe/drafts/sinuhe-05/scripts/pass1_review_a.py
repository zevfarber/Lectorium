"""Reviewer pass 1 (a) on sinuhe-05 units.json: units 0-34 only (packet w0-w249, Maspero p. 16 l. 2 - p. 18 l. 2).
Edits in place. Every edit asserts the text it replaces; the sign codes and their order are asserted unchanged, and
units 35-64 are asserted untouched, so the script runs the same before or after the other reviewer's script (which
touches only units 35-64). Run once. Path: env UNITS_JSON, default the real units.json."""
import json, os, copy
P = os.environ.get('UNITS_JSON',
                   '/home/user/Lectorium/.github/pipeline/sinuhe/drafts/sinuhe-05/units.json')
u = json.load(open(P))
S = u['sentences']
assert len(S) == 65, len(S)
before = [g['sign'] for s in S for w in s['words'] for g in w['glyphs']]
others = copy.deepcopy(S[35:])
top = {k: copy.deepcopy(v) for k, v in u.items() if k != 'sentences'}
LAST = 34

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

def role(w, i, sign, r, tr, old_role=None, old_tr=None):
    g = w['glyphs'][i]
    assert g['sign'] == sign, (w['reading'], i, g['sign'])
    if old_role is not None:
        assert g['role'] == old_role, (w['reading'], i, g['role'])
    if old_tr is not None:
        assert g['tr'] == old_tr, (w['reading'], i, g['tr'])
    g['role'] = r
    g['tr'] = tr

def say(w, old, new):
    assert w['say'] == old, (w['reading'], w['say'])
    w['say'] = new

def reread(w, old, new):
    assert w['reading'] == old, w['reading']
    w['reading'] = new

def lemma(w, mi, old, new):
    m = w['morph'][mi]
    assert m['lemma'] == old, (w['reading'], m['lemma'])
    m['lemma'] = new

def gloss(w, mi, old, new):
    m = w['morph'][mi]
    assert m.get('gloss') == old, (w['reading'], m.get('gloss'))
    if new is None:
        m.pop('gloss', None)
    else:
        m['gloss'] = new

def gsub(w, mi, old, new):
    m = w['morph'][mi]
    assert m.get('gloss', '').count(old) == 1, (w['reading'], m.get('gloss'), old)
    m['gloss'] = m['gloss'].replace(old, new)

# =====================================================================================================
# MAJOR: reading
# U9 (w62) wḏw·k -> iwnw·k. Both readers saw 'a tall dark slab with a cross on top': the tenon of the pillar O28 (iwn),
# not the round top of the stela O26. Maspero anouou 'colonnes, stèles'; Ani's glossary has iwn 'pillar, column'.
w = word(9, 'wḏw·k')
reread(w, 'wḏw·k', 'iwnw·k')
role(w, 0, 'O26', 'log', 'iwn', 'log', 'wḏ')
say(w, 'wedjuk', 'iunuk')
lemma(w, 0, 'wḏ', 'iwn')
gloss(w, 0, "stela (noun m.; plural wḏw, the stela as word-sign with strokes; Maspero reads anouou 'colonnes, stèles'; a second word of the same spelling as wḏ 'command') (?)",
      "pillar, column (noun m.; plural iwnw, the pillar as word-sign with strokes; the type prints it as a slab with a cross on top, coded O26, approx; Maspero anouou 'colonnes, stèles') (?)")
put(9, 'l', "your-stelae · built · of · stone · white · in · the-midst · of-the-king's-children",
    "your-pillars · built · of · stone · white · in · the-midst · of-the-king's-children")
put(9, 'i', "your stelae (?) built of white stone among the king's children.",
    "your pillars (?) built of white stone among the king's children.")
sub(9, 'n', "wḏw·k is a tall dark slab with a small cross on top (coded O26, the stela, approx) with strokes and ·k. Read by the sign, it is wḏw 'stelae' (?); Maspero reads anouou 'colonnes, stèles', taking it as iwnw 'pillars'.",
    "iwnw·k is a tall dark slab with a small cross on top (coded O26, the stela, approx) with strokes and ·k. The cross on top is the tenon of the pillar O28 (iwn), not the rounded top of a stela, and Maspero reads anouou 'colonnes, stèles': so the sign is read as the word-sign iwn, and the group as iwnw 'pillars' (?). The code O26 is only the nearest shape and is kept.")

# MAJOR: sense / grammar
# U17 sw: the nearest masculine noun is sꜣṯw 'the ground' (U16); the draft took 'it' as the decree ('laid it open')
w = word(17, 'sš')
gloss(w, 0, "to spread out, open (verb; here the stative, 'spread open' (?))",
      "to spread out, open (verb; here the stative, 'spread out' (?))")
put(17, 'l', 'I-put · it · spread-open (?) · on · my-breast', 'I-put · it · spread-out (?) · on · my-breast')
put(17, 'i', 'and I laid it open (?) upon my breast.', 'and put it, spread out (?), upon my breast.')
sub(17, 'n', "sw 'it' (the sedge with w) is the decree.",
    "sw 'it' (the sedge with w) is a masculine 'it'. The nearest masculine noun is sꜣṯw 'the ground', just named: Sinuhe puts earth on his breast, a gesture of abasement before the king (?). It may instead be the decree (wḏ, also masculine), held open against the breast (?).")
sub(17, 'n', "here the stative, 'spread open' (?)", "here the stative, 'spread out' (?)")

# U23-U24: rḫt (an infinitive with its object and its agent after in) needs a predicate: nfr wr before it.
# An adjectival sentence, 'very good is the knowing of this flight by your ka' (?). The draft's i turned the infinitive
# into a finite passive ('is known to your ka'), and left the infinitive phrase with no predicate.
put(23, 'i', "'In peace! Very good indeed!", "'In peace! It is very good")
sub(23, 'n', "nfr wr 'very good': nfr (with f and r) and wr, the swallow G36 (wr) with r, an exclamation.",
    "nfr wr 'very good': nfr (with f and r) and wr, the swallow G36 (wr) with r. It is read as the predicate of an adjectival sentence, with the infinitive rḫt 'the knowing' that follows as its subject: 'very good is your ka's knowing of this flight' (?). Taken alone as an exclamation, it would leave rḫt with no verb.")
gloss(word(23, 'nfr'), 0, "good (adjective; nfr wr 'very good', an exclamation)",
      "good (adjective; nfr wr 'very good', here the predicate of an adjectival sentence, its subject the infinitive rḫt that follows (?))")
gsub(word(23, 'wr'), 0, "nfr wr 'very good'", "nfr wr 'very good', the predicate of the sentence (?)")
put(24, 'i', "This flight that the servant here made unwittingly is known to your ka, good god, lord of the Two Lands,",
    "that this flight, which the servant here made without knowing, is known to your ka, good god, lord of the Two Lands,")
gsub(word(24, 'rḫt'), 0, "with its agent after in)", "with its agent after in; the subject of nfr wr before it (?))")
sub(24, 'n', "with its object after it and its agent after in.",
    "with its object after it and its agent after in; the whole phrase is the subject of nfr wr 'very good' (?).")

# =====================================================================================================
# MAJOR: i (and l) wording that echoes remembered modern English; rebuilt from the grammar
# U7 'The offering list will be read out for you'
put(7, 'i', 'The offering list will be read out for you,', 'The requirements of the offering will be read out for you,')
# U19 '... whose heart went astray into alien lands'
put(19, 'l', 'the-doing · of-this · like · what · for · the-servant · here · strayed · his-heart · to · lands · alien',
    'the-doing · of-this · like · what · for · the-servant · here · strayed · his-heart · to · lands · strange')
put(19, 'i', "'How can this be done for the servant here, whose heart went astray into alien lands?",
    "'How is such a thing done for the servant here, whose heart strayed to strange lands?")
gloss(word(19, 'ḏrḏryt'), 0,
      "alien, foreign, strange (adjective; f. ḏrḏryt, after ḫꜣswt; with the child with hand to mouth as classifier, whence Maspero's 'litt. balbutiants, par suite barbares')",
      "strange, foreign (adjective; f. ḏrḏryt, after ḫꜣswt; with the child with hand to mouth as classifier, whence Maspero's 'litt. balbutiants, par suite barbares')")
sub(19, 'n', "it is taken here as the adjective 'alien, strange', feminine after ḫꜣswt.",
    "it is taken here as the adjective 'strange, foreign', feminine after ḫꜣswt.")
# U29 'the islands of the sea' (l has 'the-Great-Green')
put(29, 'i', 'and the gods, lords of Egypt (Ta-meri) and of the islands of the sea,',
    'and the gods, lords of Egypt (Ta-meri) and of the islands of the Great Green,')
# U31 'may they endow you with their gifts'
put(31, 'i', 'may they endow you with their gifts (lit. join you with the fullness of their arms),',
    'may they join you with their gifts (lit. the fullness of their arms),')
sub(31, 'n', "ẖnm X m 'join X with' is read 'endow X with' (?).",
    "ẖnm X m 'join X with', give X a share in (?).")
gsub(word(31, 'ẖnm·sn'), 0, "endow X with (?)", "give X a share in (?)")
# U32 'eternity without limit, everlastingness without end'
put(32, 'i', 'may they give you eternity without limit, everlastingness without end!',
    'may they give you eternity with no limit to it, everlastingness with no end to it!')
# U34 'You have subdued all that the sun-disk encircles' ('all' is not in the Egyptian)
put(34, 'i', 'You have subdued all that the sun-disk encircles.', 'What the sun-disk encircles, you have subdued.')

# =====================================================================================================
# MINOR: sign tr. The bolt O34 keeps tr z (house rule, ../ani/conventions.md; sinuhe-01..04 have O34 z throughout)
role(word(1, 'qrs'), 2, 'O34', 'phon', 'z', 'phon', 's')
role(word(1, 'sbi'), 0, 'O34', 'phon', 'z', 'phon', 's')
role(word(4, 'ḫsbd'), 1, 'O34', 'phon', 'z', 'phon', 's')
role(word(9, 'ḫꜥs·t'), 2, 'O34', 'phon', 'z', 'phon', 's')
role(word(12, 'sr'), 0, 'O34', 'phon', 'z', 'phon', 's')
role(word(16, 'sꜣṯw'), 0, 'O34', 'comp', 'z', 'comp', 's')
role(word(17, 'sš'), 0, 'O34', 'phon', 'z', 'phon', 's')

# MINOR: iw 'not translated' (its own gloss) but rendered 'and' / 'now' in l; published parts write '(iw)'
put(0, 'l', 'and · today · indeed · have-begun-you · to-grow-old · have-lost-you · virility',
    '(iw) · today · indeed · have-begun-you · to-grow-old · have-cast-off-you · virility')
put(0, 'i', 'And now, today, you have begun to grow old; you have lost your manhood (?).',
    'Today, indeed, you have begun to grow old; you have cast off your virility (?).')
put(13, 'l', 'now · this · is-long · tramping · the-earth', '(iw) · this · is-long · tramping · the-earth')
put(13, 'i', 'This roaming of the earth has gone on long (?).', 'This has lasted long, this tramping of the earth (?).')
put(21, 'l', 'now · your-ka · will · cause · that-I-make · the-end · of-my-body · in · the-Residence',
    '(iw) · your-ka · will · cause · that-I-make · the-end · of-my-body · in · the-Residence')
put(21, 'i', "Your ka will let me end my days in the Residence (lit. make the end of my body).'",
    "Your ka will let me bring my body to its end in the Residence.'")

# MINOR: (?) where the reading is uncertain (wnḥt is the drafter's least certain 5); Maspero's ouîtou noted
put(2, 'l', 'is-set-apart · for-you · a-night · with · sefet-oil · wrappings · from · the-hands · of-Tayt',
    'is-set-apart · for-you · a-night · with · sefet-oil · wrappings (?) · from · the-hands · of-Tayt')
put(2, 'i', 'A night will be set apart (?) for you, with sefet-oil and wrappings from the hands of Tayt.',
    'A night will be set apart (?) for you, with sefet-oil and wrappings (?) from the hands of Tayt.')
sub(2, 'n', "with the cloth as classifier; the ꜣ is not read (?).",
    "with the cloth as classifier; the ꜣ is not read (?). Maspero's ouîtou reads only w and t, as if the word were wt 'bandage', with the two birds left unexplained (?).")

# MINOR: i / l against the Egyptian
# U3: ir·tw has šms as its subject; the draft's i made 'a procession' the subject of 'escort'
put(3, 'i', 'A procession will escort you on the day of burial (lit. an escorting of the going will be made for you).',
    'An escort for the going will be made for you on the day of burial.')
# U4: tp m ḫsbd has no suffix
put(4, 'l', 'a-mummy-case · of · gold · its-head · of · lapis-lazuli · the-sky · over-you',
    'a-mummy-case · of · gold · a-head · of · lapis-lazuli · the-sky · over-you')
put(4, 'i', 'a mummy-case of gold, its head of lapis lazuli, the sky above you,',
    'a mummy-case of gold with a head of lapis lazuli, the sky above you,')
# U14: ḥr ḫꜣwt has no suffix; the loop is the whip V22 (mḥ)
put(14, 'i', 'Take thought (?) for your body, and come (?)!', 'Take thought (?) for the body, and come (?)!')
sub(14, 'n', "The first sign is a figure-eight loop with tails (coded V12, approx).",
    "The first sign is a figure-eight loop with tails (coded V12, approx). Its shape is that of the whip V22 (mḥ), printed as a loop with a crossed tail in mḥtt in the third part, which supports the value mḥ; the verb may then be mḥ(i) 'be concerned for', with the arm not read (?).")
# U16: rdi wi 'put myself', not 'threw'
put(16, 'i', 'and I threw myself on my belly; I touched the ground', 'and I put myself on my belly; I touched the ground')
# U27: ẖnm·s is active, 'may she join'
put(27, 'l', 'Sopdu · Neferbau · Semsu · Horus · the-Easterner · the-Lady · of-the-Imhet (?) · may-she-be-joined · to-your-head',
    'Sopdu · Neferbau · Semsu · Horus · the-Easterner · the-Lady · of-the-Imhet (?) · may-she-join · your-head')
put(27, 'i', 'Sopdu, Neferbau, Semsu, Horus the Easterner, the Lady of the Imhet (?), may she be joined to your head,',
    'Sopdu, Neferbau, Semsu, Horus the Easterner, the Lady of the Imhet (?), may she join your head,')
sub(27, 'n', "ẖnm·s tp·k 'may she be joined to your head':", "ẖnm·s tp·k 'may she join your head':")

# MINOR: the note must not speak of the pipeline
sub(34, 'n', "(nḥ pw n bꜣk im, the next drafter's half)", "(nḥ pw n bꜣk im)")

# MINOR: say by the classroom rule (e between consonants inside the stem; cf. Ani šnbt·i shenebeti, fnḏ·k fenedjek,
# nis·tw·k nisetuk; sinuhe-04 spr·n·i sepereni) and the settled name Haroeris
say(word(2, 'wnḥt'), 'wenhet', 'wenehet')
say(word(4, 'ḫsbd'), 'khesbed', 'khesebed')
say(word(5, 'msgt'), 'mesget', 'meseget')
say(word(7, 'nis·tw'), 'nistu', 'nisetu')
say(word(15, 'spr·n'), 'speren', 'seperen')
say(word(17, 'šnbt·i'), 'shenbeti', 'shenebeti')
say(word(19, 'ḏrḏryt'), 'djerdjerit', 'djeredjerit')
say(word(27, 'imḥt'), 'imhet', 'imehet')
say(word(30, 'fnd·k'), 'fendek', 'fenedek')
say(word(32, 'ḥnty·s'), 'hentis', 'henetis')
say(word(28, 'ḥr-wr-rꜥ'), 'Horwer-Ra', 'Haroeris-Ra')

# =====================================================================================================
# STYLE
put(18, 'i', 'I went round my camp, shouting for joy and saying:', 'I went round my camp rejoicing and saying:')
put(22, 'l', 'copy · of · the-reply · to · decree · this · the-servant · of · the-palace · Sinuhe · says-he',
    'copy · of · the-answer · to · decree · this · the-servant · of · the-palace · Sinuhe · says-he')
put(22, 'i', 'Copy of the reply to this decree. The servant of the palace, Sinuhe, says:',
    'Copy of the answer to this decree. The servant of the palace, Sinuhe, says:')
put(33, 'i', 'May the fear of you be spoken of (?) in the lands and the foreign lands!',
    'May the fear of you be told again (?) in the lands and the foreign lands!')
role(word(29, 'wꜣḏ-wr'), 1, 'G36', 'phon', 'wr', 'log', 'wr')   # as wr / wrrt here and sinuhe-01..04 (G36 phon wr)
sub(13, 'n', "and ꜣw 'long' (F40 with w and the stroke), the stative of ꜣwi 'be long': 'this is long'.",
    "and ꜣw 'long' (F40 with w and the stroke), the stative of ꜣwi 'be long': 'this is long'. The same dark block is ꜣw in ꜣwt-ꜥ 'gifts' (p. 17 l. 13), which supports the division.")

# =====================================================================================================
after = [g['sign'] for s in S for w in s['words'] for g in w['glyphs']]
assert after == before, 'sign codes or order changed'
assert S[35:] == others, 'units 35-64 changed'
assert {k: v for k, v in u.items() if k != 'sentences'} == top, 'top-level fields changed'
json.dump(u, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('pass1_review_a: done ->', P)
