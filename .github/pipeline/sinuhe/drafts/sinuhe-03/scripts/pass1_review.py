"""Reviewer pass 1 on sinuhe-03 units.json: edits in place. Sign codes and order are asserted unchanged.
Run once (each edit asserts the text it replaces)."""
import json
P = '/home/user/Lectorium/.github/pipeline/sinuhe/drafts/sinuhe-03/units.json'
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

def put(k, field, old, new):
    assert S[k][field] == old, (k, field, S[k][field])
    S[k][field] = new

def role(w, i, sign, r, tr):
    g = w['glyphs'][i]; assert g['sign'] == sign, (w['reading'], i, g['sign'])
    g['role'] = r; g['tr'] = tr

def gloss(w, mi, old, new):
    m = w['morph'][mi]; assert m.get('gloss') == old, (w['reading'], m.get('gloss'))
    m['gloss'] = new

# ---------- MAJOR / MINOR: grammar labels
# U4 dd: not a noun 'the giving' (dd is no infinitive form); imperfective relative form after the genitive n
put(4, 'l', 'one-who-makes-many · he-is · births · and · one-alone · he-is · of · the-giving · of-god',
    'one-who-makes-many · he-is · births · and · one-alone · he-is · of · what-gives · the-god')
sub(4, 'n', "n dd nṯr 'of the god's giving'", "n dd nṯr 'of what the god gives'")
sub(4, 'n', "the form of rdi 'give' used for a lasting action, here a noun, 'the giving'.",
    "the imperfective stem of rdi 'give' (the d doubled, no r), here the relative form with nṯr as its subject: 'of (the kind) that the god gives', a gift of the god.")
gloss(word(4, 'dd'), 0, "to give (verb; dd, the form of rdi that marks a lasting or repeated action; here 'the giving')",
      "to give (verb; dd, the imperfective stem of rdi; n dd nṯr 'of what the god gives', the relative form)")

# U5: no resumptive pronoun is expected when the antecedent is the object of the relative form
sub(5, 'n', "describing tꜣ; the pronoun 'it' is not written.",
    "describing tꜣ; since tꜣ is the object of the verb, no pronoun takes it up.")

# U11: n tm·f read of the future; say why against the house 'n sḏm·f = past'
sub(11, 'n', "n tm·f ir 'he will not fail to do': tm is",
    "n tm·f ir 'he will not fail to do': n with a sḏm·f mostly denies the past ('he did not'), but here it is read of what is to come, as the praise and the future participle wnnty·sy that follows require; tm is")

# U63: n rḫ·i is n sḏm·f (past) of rḫ 'learn' = 'I do not know'
sub(63, 'n', "n (D35 alone) with the sḏm·f rḫ·i,",
    "n (D35 alone) with the sḏm·f rḫ·i: n sḏm·f denies the past, 'I did not learn', which with rḫ 'learn, know' is the usual way to say 'I do not know' (as n rḫ·i in the last part);")
gloss(word(63, 'n'), 0, "not (negation; n sḏm·f 'I do not …')",
      "not (negation; n sḏm·f, the negation of the past; n rḫ·i 'I did not learn', 'I do not know')")

# U55: iwt is the infinitive, so l may not show a finite 'came'; reading uncertain -> (?)
put(55, 'l', 'came · a-strong-one · of · Tjenu', 'coming (?) · a-strong-one · of · Tjenu')
put(55, 'i', 'There came a strong man of Tjenu', 'There came (?) a strong man of Tjenu')

# U65: wsṯn·i is a sḏm·f ('that I should stride'), not a participle
put(65, 'l', 'striding · I · in · his-camp', 'should-stride · I · in · his-camp')

# ---------- uncertain readings marked (?) in l / i as in the notes
put(41, 'l', 'rescued · I · the-robbed-one', 'rescued · I · the-robbed-one (?)')
put(41, 'i', 'and I rescued the one who had been robbed.', 'and I rescued the one who had been robbed (?).')
put(51, 'l', 'by · my-strong-arm · by · my-bow · by · my-movements · by · my-plans · excellent',
    'by · my-strong-arm · by · my-bow · by · my-movements (?) · by · my-plans · excellent')
put(51, 'i', 'with my strong arm and my bow, by my movements and my excellent plans.',
    'with my strong arm and my bow, by my movements (?) and my excellent plans.')

# ---------- glyph roles
# U25 ḏrw: E23 writes rw, G43 repeats w (as sinuhe-01's ḏrw·sn)
w = word(25, 'ḏrw'); role(w, 2, 'E23', 'phon', 'rw'); role(w, 3, 'G43', 'comp', 'w')
sub(25, 'n', "with r, a lying lion E23 (r), w and a road sign", "with r, a lying lion E23 (rw) with w and a road sign")
sub(25, 'n', "nn ḏrw 'without limit', as in the part before.", "nn ḏrw 'without limit', as in the first part (nn ḏrw·sn).")
# U47 smw: the s is repeated by M21 (sm), so S29 is a complement (as S29 before F29 in sṯtyw)
role(word(47, 'smw'), 0, 'S29', 'comp', 's')

# ---------- house rendering ḫꜣst / ḫꜣswt 'foreign land(s)' (sinuhe-01, sinuhe-02), not 'hill-land(s)'
put(8, 'l', 'not · thinks · he · of-the-hill-lands · northern', 'not · thinks · he · of-the-foreign-lands · northern')
put(8, 'i', 'and gives no thought (?) to the northern hill-lands.', 'and gives no thought (?) to the northern foreign lands.')
sub(8, 'n', "ḫꜣswt mḥtt 'the northern hill-lands': ḫꜣswt is the hill sign N25 (here the low three-hump form) as a word-sign with t and strokes;",
    "ḫꜣswt mḥtt 'the northern foreign lands': ḫꜣswt is the hill sign N25 (here the low three-hump form) as a word-sign with t and strokes (Maspero reads the hill sign samît here and throughout the part, as in the last; the sense is the same, and the reading ḫꜣst follows the published parts);")
sub(11, 'l', 'to · a-hill-land', 'to · a-foreign-land')
sub(11, 'n', "n ḫꜣst 'to a hill-land'.", "n ḫꜣst 'to a foreign land'.")
sub(42, 'l', 'of-the-rulers · of-the-hill-lands', 'of-the-rulers · of-the-foreign-lands')
sub(42, 'i', 'the rulers of the hill-lands,', 'the rulers of the foreign lands,')
sub(42, 'n', "'the rulers of the hill-lands'", "'the rulers of the foreign lands'")
put(45, 'l', 'land · every · went-off · I · against-it', 'foreign-land · every · went-off · I · against-it')
put(45, 'i', 'Every hill-land against which I went out,', 'Every foreign land I went out against,')
sub(45, 'n', "'every hill-land'", "'every foreign land'")

# ---------- remembered English rebuilt from the grammar (l unchanged unless noted)
put(1, 'i', 'Men and women go about in exultation over him, now that he is king.',
    'Men and women go about in exultation over him, he being king.')
put(11, 'i', 'He will not fail to do good to a land that will be loyal to him.',
    'He will not leave good undone for a foreign land that will be loyal to him.')
put(12, 'i', "Then he said to me, 'Well then, Egypt is fortunate,", "Then he said to me, 'Now truly, Egypt is well off,")
put(13, 'l', 'since-it · knows · flourishes · he', 'since-it · knows · is-strong · he')
put(13, 'i', 'since it knows that he flourishes.', 'for it knows that he is strong.')
put(14, 'i', "Look, you are here; you shall be with me, and what I do for you will be good.'",
    "Look, you are here. You shall be with me, and good is what I shall do for you.'")
put(17, 'i', 'He let me choose for myself from his land,', 'He had me make my own choice from his land,')
put(18, 'i', 'from the choicest of what he had, on his border with another land.',
    'from the best of what was his, on his border toward another land.')
put(21, 'i', 'It had more wine than water.', 'Wine was more plentiful there than water.')
put(23, 'i', 'Every kind of fruit was on its trees.', 'Fruit of every kind was on its trees.')
put(28, 'l', 'made · I · bread · as · daily-fare · wine · as · the-need · of · the-day',
    'made · I · bread · as · daily-ration · wine · as · the-need · of · the-day')
put(28, 'i', "I had bread as my daily fare and wine for each day's need,", "I had bread as my daily ration and wine as each day's need,")
sub(28, 'n', "m mint 'as daily fare'", "m mint 'as daily ration'")
put(29, 'i', 'cooked meat and roast fowl, besides the game of the desert.',
    'boiled meat and fowl on the roast, besides the flocks of the hill-country.')
sub(29, 'n', "Maspero 'chèvres sauvages': the game of the desert.", "Maspero 'chèvres sauvages': the beasts of the desert hills.")
put(31, 'i', 'besides the catch of my hounds.', 'besides what my hounds brought in.')
put(37, 'i', 'The messenger who went north, or south to the Residence, would halt (?) with me,',
    'The messenger going north and going south to the Residence would halt (?) with me,')
put(43, 'i', 'I kept their movements in check (?).', 'I directed (?) their movements.')
put(44, 'i', 'This ruler of Tjenu had me spend many years as the commander of his army.',
    'This ruler of Tjenu made me spend many years as commander of his army.')
put(57, 'l', 'a-champion · he-was · without · his-equal', 'a-champion · he-was · without · his-second')
put(57, 'i', 'He was a champion without equal,', 'He was a champion with no second;')
put(58, 'i', 'and he had subdued all of it.', 'he had subdued the whole of it.')
put(60, 'i', 'he thought he would beat me,', 'he meant to strike me,')
put(61, 'l', 'planned · he · to-plunder · my-cattle · on · the-counsel · of · his-tribe',
    'planned · he · to-plunder · my-cattle · on · the-counsel (?) · of · his-tribe')
put(61, 'i', 'and he planned to plunder my cattle on the counsel of his tribe.',
    'and he had it in mind to plunder my cattle on the counsel (?) of his tribe.')

# ---------- notes: say where the reading departs from Maspero's transliteration or sense
sub(10, 'n', "His n. 2 gives the Berlin papyrus's own spelling and a variant hꜣw from the Ramesseum papyrus.",
    "His n. 2 gives the Berlin papyrus's spelling of r ptpt (with the walking legs) and the Ramesseum papyrus's spelling of hꜣ (h, ꜣ, a reed and the legs).")
sub(14, 'n', "but with the road sign (Maspero 'ici').",
    "but with the road sign (Maspero 'ici', transliterated âdou; the column with ꜥ and ꜣ written out gives ꜥꜣ).")
sub(42, 'n', "with r and an infinitive.",
    "with r and an infinitive. Maspero lists the group under wꜣt 'road'; with no t written and r with an infinitive after it, it is read as the verb.")
sub(51, 'n', "as in the last part (p. 11 l. 6).",
    "as in the last part (p. 11 l. 6); Maspero takes the word as the curved sword ('le sabre à lame courbe'), which the bow beside it would also suit.")
sub(56, 'n', "Maspero amâraou 'tente'.", "Maspero amâraou 'tente'; his r has no sign in the group, and the reading follows the signs.")
sub(64, 'n', "smꜣ 'ally, associate', Maspero 'associé, allié'.",
    "smꜣ 'ally, associate', Maspero 'associé, allié', which he transliterates sânaou; the sign is the lung-and-windpipe smꜣ, and the reading follows it.")
sub(68, 'n', "Maspero 'un hostile de cœur, un jaloux, un envieux'.",
    "Maspero 'un hostile de cœur, un jaloux, un envieux': he takes the group as a person, 'he is a jealous man'; the t of rqt points rather to the abstract noun, which is read here, and his sense remains possible.")

after = [g['sign'] for s in u['sentences'] for w in s['words'] for g in w['glyphs']]
assert after == before
json.dump(u, open(P, 'w'), ensure_ascii=False, indent=1)
print('pass 1 edits applied; signs unchanged:', len(after))
