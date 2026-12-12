"""Reviewer pass 1 (b) on sinuhe-04 units.json: units 47-89 only (packet w260-w566). Edits in place.
Run once, before or after pass1_review_a (units 0-46): it touches only units 47-89 and does not depend on order.
Every edit asserts the text it replaces; sign codes and order are asserted unchanged.
Path: env UNITS (default the real units.json)."""
import json, os
P = os.environ.get('UNITS', '/home/user/Lectorium/.github/pipeline/sinuhe/drafts/sinuhe-04/units.json')
u = json.load(open(P))
before = [g['sign'] for s in u['sentences'] for w in s['words'] for g in w['glyphs']]
S = u['sentences']
assert len(S) == 90, len(S)
LO, HI = 47, 89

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
    m = w['morph'][mi]; assert m.get('gloss') == old, (w['reading'], m.get('gloss'))
    m['gloss'] = new

# ================= MAJOR: remembered / drifting wording in `i`, rebuilt from the grammar
# U49 (w275-286): 'whichever you are' and 'show me' (ir = 'make', di·k a wish)
put(49, 'i', 'O god, whichever you are, who ordained my flight: show me your grace, and set me in the Residence.',
    'O god, whatever god ordained my flight: work your grace for me, and may you put me in the Residence.')
# U51 (w293-301): 'would be' has no ground in the Egyptian; ptr + adjective, read as an exclamation (the note)
put(51, 'i', 'What a great thing it would be, the cleansing (?) of my body in the land where I was born!',
    'How great a thing is the cleansing (?) of my body in the land in which I was born!')
# U71: 'from the king's own hand' (free, and the drafter said so) -> ḫr nswt 'from (beside) the king'
put(71, 'i', "Then His Majesty sent to me with gifts from the king's own hand,",
    'Then His Majesty sent to me with gifts from the king,')
sub(71, 'n', " 'From the king's own hand' in `i` is free (?).", '')
# U80-82 (w502-518): 'What is it you have done, that one should …' / 'that your words should be …'
put(80, 'i', 'What is it you have done, that one should act against you?',
    'What is it that you have done, for action to be taken against you?')
put(81, 'i', 'You did not curse, that your words should be thrown back;',
    'You did not curse, for your speech to be repelled;')
put(82, 'i', 'you did not speak in the council of the officials, that your words should be opposed (?).',
    'you did not speak in the council of the officials, for an utterance of yours to be opposed (?).')
# U88-89 (w551-566): 'Make your way … in which you grew up', imperatives for the sḏm·f of purpose
put(88, 'i', 'Make your way to Egypt, so that you may see the Residence in which you grew up,',
    'Make your coming to Egypt, that you may see the Residence in which you came into being,')
sub(88, 'n', "with im·f taking ẖnw up; ḫpr here 'grow up'.",
    "with im·f taking ẖnw up; ḫpr 'come into being' is said of the place where Sinuhe was born and grew up.")
put(89, 'i', 'kiss the ground at the Great Double Gate, and join the companions.',
    'may kiss the ground at the Great Double Gate, and may join with the companions.')

# ================= MINOR
# U50 smwn·k: say why the particle reading is irregular, and what Maspero's verb would give
sub(50, 'n', "Maspero himself makes it a verb, 'accorder une faveur, favoriser (?)'.",
    "Maspero himself makes it a verb, 'accorder une faveur, favoriser (?)'. smwn is otherwise an enclitic that "
    "stands after the first word of its clause and takes no suffix, so its place here, at the head with ·k, is "
    "irregular; with Maspero's verb the line is one more wish of the prayer ('may you favour me by letting me "
    "see …'). Either way Sinuhe asks to see Egypt again.")

# U52 mi: the forearm belongs to the usual writing of the imperative mi; m-sꜣ pw (?) carried into l / i
sub(52, 'n', "The imperative 'come' is mi; the forearm ꜥ in his group is printed and not read (?).",
    "The imperative 'come' is mi, and the forearm belongs to its usual writing (m, ꜥ, i and the legs): it is "
    "written, not read.")
put(52, 'l', 'come · after · this · may-come-about · an-occasion · good · may-give-to-me · the-god · grace',
    'come · after · this (?) · may-come-about · an-occasion · good · may-give-to-me · the-god · grace')
put(52, 'i', 'Come! After this may a good time come about; may the god grant me grace.',
    'Come! After this (?) may a good time come about; may the god grant me grace.')

# U66: gloss said 'they will conduct' where l / i have the wish; the note gives why the n is not read
gloss(word(66, 'sb·sn'), 0, "to send, conduct (verb; here a sḏm·f, 'they will conduct') (?)",
      "to send, conduct (verb; here a sḏm·f of wish, 'may they conduct') (?)")
sub(66, 'n', "and the print's sb·sn n wi is read sb·sn wi (?).",
    "and the print's sb·sn n wi is read sb·sn wi (?). Taken as the n of a sḏm·n·f set out of place, it would "
    "say that they have already conducted him to the burial-ground, which does not suit a man still praying "
    "to come home; so the sense allows the one reading.")

# U68, U69: readings the note marks as doubtful, unmarked in l / i
put(68, 'l', 'so · may-say-she · to-me · the-good-things · of-her-children',
    'so · may-say-she · to-me · the-good-things · of-her-children (?)')
put(68, 'i', 'then she would tell me good things of her children.',
    'then she would tell me good things of her children (?).')
put(69, 'l', 'may-pass-she · eternity · over-me', 'may-pass-she · eternity · over-me (?)')
put(69, 'i', 'May she pass eternity over me.', 'May she pass eternity over me (?).')

# U71 / U87: one lemma ꜣwt, one meaning ('fullness, abundance'); 'gifts' is the compound ꜣwt-ꜥ
gloss(word(71, 'ꜣwt-ꜥ'), 0,
      "gifts (noun f.; ꜣwt-ꜥ 'stretching of the arm', a gift; Maspero 'plénitude de main, dons, cadeaux')",
      "fullness, abundance (noun f.; ꜣwt-ꜥ 'fullness of the arm', gifts; Maspero 'plénitude de main, dons, cadeaux')")
sub(71, 'n', "ꜣwt-ꜥ 'gifts', literally 'the stretching of the arm':",
    "ꜣwt-ꜥ 'gifts', literally 'the fullness of the arm' (ꜣwt as on p. 15 l. 13, 'abundance'):")

# U79: house rendering ḫꜣst 'foreign land' (sinuhe-03 pass 1)
put(79, 'i', 'Land has handed you on to land (?), at the counsel of your own heart.',
    'Foreign land has given you over to foreign land (?), at the counsel of your own heart.')

# U83: i follows the fronted noun taken up by ·f; n sḏm·f is a simple past (no pluperfect)
put(83, 'i', 'This plan carried your heart away; no heart had started up against you (?).',
    'As for this plan, it carried off your heart; no heart started up against you (?).')

# U85: 'tp·s m' was one word with three lemmas only because build.py could not join and split at once.
# The print does not stack s and m with the head, so the group divides cleanly: tp·s (D1 Z1 S29) + m (G17).
ws = S[85]['words']
j = [x['reading'] for x in ws].index('tp·s m')
old = ws[j]
assert [g['sign'] for g in old['glyphs']] == ['D1', 'Z1', 'S29', 'G17'] and old['q'] == '0:1-2-3', old
assert old['morph'][2]['gloss'] == "as (preposition; the m of predication, 'X is as Y')"
w1 = {'reading': 'tp·s', 'say': 'tepes', 'q': '0:1-2', 'glyphs': old['glyphs'][:3],
      'morph': [old['morph'][0], old['morph'][1]]}
w2 = {'reading': 'm', 'say': 'em', 'glyphs': old['glyphs'][3:],
      'morph': [{'lemma': 'm', 'g': [0], 'gloss': old['morph'][2]['gloss']}]}
ws[j:j + 1] = [w1, w2]
put(85, 'l', 'the-band (?) · of-her-head-is-as · the-kingship · of · the-land',
    'the-band (?) · of-her-head · is-as · the-kingship · of · the-land')
sub(85, 'n', "tp·s m joins two of the packet's groups: the head D1 (tp, approx) with a stroke, then s and m: tp·s 'her head', and m 'as',",
    "tp·s and m divide the packet's two groups (the head with a stroke; s and m) another way: the head D1 (tp, approx) "
    "with a stroke and s make tp·s 'her head', and m is 'as',")

# U86: ꜥ-ẖnwty is 'the inner chamber' in sinuhe-01 (u17), which the note cites
put(86, 'l', 'her-children · in · the-inner-apartments', 'her-children · in · the-inner-chamber')
put(86, 'i', 'her children are in the inner apartments.', 'her children are in the inner chamber.')

# morph glosses where the known lemma has several senses (ꜥnḫ verb / noun; wḏ verb / noun; rwḏ)
for k, r, g in ((54, 'ꜥnḫ', "to live (verb; here the infinitive after r, 'to live')"),
                (59, 'ꜥnḫ·i', 'to live (verb; here a sḏm·f of wish)'),
                (87, 'ꜥnḫ·k', "to live (verb; ꜥnḫ m 'live on')"),
                (74, 'wḏ', 'decree (noun m.)'), (76, 'wḏ', 'decree (noun m.; wḏ nswt "royal decree")'),
                (77, 'wḏ', 'decree (noun m.)'),
                (84, 'rwḏ·s', 'to be strong, firm (verb; here a sḏm·f)')):
    m = word(k, r)['morph'][0]
    assert 'gloss' not in m, (k, r, m)
    m['gloss'] = g

# ================= STYLE
# U73: tense of the relative clause; the unwritten m shown in l
put(73, 'l', "the-king's · children · who-are · his-palace · on · causing · I-hear · their-messages",
    "the-king's · children · who-are · (in) · his-palace · on · causing · I-hear · their-messages")
put(73, 'i', "and the king's children who are in his palace were letting me hear their messages.",
    "and the king's children who were in his palace were letting me hear their messages.")
# U75: say why the misprint rule is not used for Amenemhat
sub(75, 'n', 'The signs give good Egyptian and are kept as printed, marked (?).',
    'The signs give good Egyptian and are kept as printed, marked (?): the misprint rule does not apply, since '
    'the slip, if it is one, is a whole name and not a sign the sense allows only one way to read, and Maspero '
    'too reads Amenemhat.')

after = [g['sign'] for s in u['sentences'] for w in s['words'] for g in w['glyphs']]
assert after == before
json.dump(u, open(P, 'w'), ensure_ascii=False, indent=1)
print('pass 1 (b) edits applied to units 47-89; signs unchanged:', len(after))
