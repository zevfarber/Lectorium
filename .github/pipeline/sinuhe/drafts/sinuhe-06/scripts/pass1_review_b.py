"""Reviewer pass 1 (b) on sinuhe-06 units.json: units 26-67 only (packet w184-w403, Maspero p. 21 l. 11 - p. 24 l. 1).
Edits in place. Every edit asserts the text it replaces; the sign codes and their order are asserted unchanged, and
units 0-25 and the top-level fields are asserted untouched, so the script runs the same before or after the other
reviewer's script (which touches only units 0-25). Run once. Path: env UNITS_JSON, default the real units.json."""
import json, os, copy
P = os.environ.get('UNITS_JSON',
                   '/home/user/Lectorium/.github/pipeline/sinuhe/drafts/sinuhe-06/units.json')
u = json.load(open(P))
S = u['sentences']
assert len(S) == 68, len(S)
before = [g['sign'] for s in S for w in s['words'] for g in w['glyphs']]
others = copy.deepcopy(S[:26])
top = {k: copy.deepcopy(v) for k, v in u.items() if k != 'sentences'}
FIRST = 26

def chk(k):
    assert FIRST <= k <= 67, k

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

def say(w, old, new):
    assert w['say'] == old, (w['reading'], w['say'])
    w['say'] = new

def gloss(w, mi, old, new):
    m = w['morph'][mi]
    assert m.get('gloss') == old, (w['reading'], m.get('gloss'))
    m['gloss'] = new

def gsub(w, mi, old, new):
    m = w['morph'][mi]
    assert m.get('gloss', '').count(old) == 1, (w['reading'], m.get('gloss'), old)
    m['gloss'] = m['gloss'].replace(old, new)

# =====================================================================================================
# MAJOR: sign flags against the footnote
# U61 sꜣ-mḥy: Maspero p. 23 fn 6 prints ONE sign, the seated man with raised arm (A1 in this type): 'ne donne pas le
# déterminatif [A1] après le nom propre'. The man with the staff (A21) is in PB; only A1 is restored.
w = word(61, 'sꜣ-mḥy')
g = w['glyphs'][5]
assert g['sign'] == 'A21' and g.get('restored') is True, g
del g['restored']
assert w['glyphs'][6]['sign'] == 'A1' and w['glyphs'][6].get('restored') is True
sub(61, 'n', "Maspero's footnote 6 says that PB l. 276 has no classifier after the name, and he supplies it; the standing man and the seated man are marked as restored.",
    "Maspero's footnote 6 says that PB l. 276 has no classifier after the name, and he supplies it. The footnote prints that classifier as one sign, the seated man, so only the seated man is marked as restored; the man with the staff stands in the papyrus.")

# MAJOR: sense
# U46 m-ꜥ·s: ·s is 3rd fem. sg. No feminine singular noun is in the clause; the last woman named is the queen (U42 wd·s).
put(46, 'l', 'now · then · had-brought-they · their-menits · their-sistra · their-rattles (?) · with-it (?)',
    'now · then · had-brought-they · their-menits · their-sistra · their-rattles (?) · with-her (?)')
put(46, 'i', 'Now they had brought their menit-necklaces, their sistra and their rattles (?) with them (?),',
    'Now they had brought their menit-necklaces, their sistra and their rattles (?) with her (?),')
sub(46, 'n', "The suffix ·s, 'it', is taken to refer to the whole set the children carry (?).",
    "The suffix ·s is the feminine singular. No feminine singular noun stands in the clause, and the last woman named is the queen (wd·s 'she let out'), so ·s is taken as 'her': the children came with her, bringing their instruments (?). Taken as 'it', it would need a noun for the whole set, which is not written (?).")
gloss(word(46, 'm-ꜥ·s'), 1, 'it, her (3rd fem. sg. suffix pronoun) (?)',
      'her (3rd fem. sg. suffix pronoun; here taken as the queen) (?)')

# MAJOR: remembered wording, rebuilt from the grammar
put(35, 'i', 'It was not my doing (?); it was the hand of a god.',
    'It is not what I did (?); the hand of a god it is, indeed.')
put(36, 'i', 'It was a dread that was in my body, like the dread that brought about the flight that was ordained (?).',
    'A dread it is, being in my body, like what brought about the flight that was ordained (?).')
put(38, 'i', 'Life is yours (?); what your Majesty does is as he wishes (?).',
    'Yours is life (?); what Your Majesty does is according to his wish (?).')
put(41, 'l', 'look · Sinuhe · come · as · an-Asiatic · a-creature (?) · of · the-Asiatics',
    'look · Sinuhe · come · as · an-Asiatic · a-thing-formed (?) · of · the-Asiatics')
put(41, 'i', 'Look: Sinuhe, come back as an Asiatic, a creature (?) of the Asiatics!',
    'Look: Sinuhe, come as an Asiatic, a thing formed (?) of the Asiatics!')
put(44, 'i', 'Then they said before His Majesty: "It is not really he, O Sovereign, my lord!"',
    "Then they said before His Majesty: 'It is not he, in truth, O Sovereign, my lord!'")
put(45, 'i', 'Then His Majesty said: "It is really he."',
    "Then His Majesty said: 'It is he, in truth.'")
put(52, 'l', 'goes-north · the-White-Crown (?) · goes-south · the-Red-Crown (?)',
    'sails-north · the-White-Crown (?) · sails-south · the-Red-Crown (?)')
put(52, 'i', 'The crown of the South (?) goes north, the crown of the North (?) goes south;',
    'The White Crown (?) sails north, the Red Crown (?) sails south;')
put(53, 'i', 'they are united and joined (?) at the word of your Majesty.',
    'they are united (?) and assembled (?) in the mouth of Your Majesty.')
put(59, 'i', 'Give breath to one who is stifling (?);',
    'Give breath to one who is in lack of breath (?);')
put(62, 'i', 'He fled for fear of you;\nhe left the land for dread of you.',
    'He made the flight for fear of you;\nhe left the land for dread of you.')
put(63, 'i', 'The face of one who sees your face does not grow pale (?);\nthe eye of one who looks at you does not fear.',
    'There is no paleness (?) in the face of one who sees your face;\nthe eye of one who looks at you is not afraid.')

# =====================================================================================================
# MINOR
# Quotation marks: half 1 opens the king's speech with a single quote (U24) and the house quotes with single marks.
put(30, 'i', 'Silent? You did not speak when your name was pronounced (?).',
    "Silent? You did not speak when your name was pronounced (?).'")
put(33, 'i', 'What is it that my lord has said to me?', "'What is it that my lord has said to me?")
S[38]['i'] = S[38]['i'] + "'"
put(48, 'i', 'Your arms be turned to good, O king!', "'Your two arms to what is good, O king!")
put(49, 'i', 'set down (?) the ornaments of the Lady of Heaven;', 'Put on (?) the ornaments of the Lady of Heaven;')
sub(49, 'n', "It is taken as the imperative, the children asking the king to take up what they hold out (?);",
    "It is taken as the imperative, 'set (on yourself), put on', the children asking the king to take up what they hold out (?);")
S[63]['i'] = S[63]['i'][:-1] + ".'"
assert S[63]['i'].endswith("afraid.'")
put(64, 'i', 'Then His Majesty said: "He shall not be afraid; he shall not cry out (?) for dread.',
    "Then His Majesty said: 'He shall not be afraid; he shall not cry out (?) for dread.")
put(67, 'i', 'Go to the inner chamber of adoration (?) to provide his riches (?)."',
    "Go to the inner chamber of adoration (?) to make ready his wealth (?).'")

# U43: i against l (the note reads the adverbial phrase as predicate; i invented a verb)
put(43, 'i', "and the king's children cried out (?) with one voice.",
    "and the king's children were in a single outcry (?).")
# U32: i/l against the gloss of snḏw ('a fearful man'); 'frightened man' also echoes remembered wording
put(32, 'l', 'answered-I · it · with · the-answer · of-a-frightened-man', 'answered-I · it · with · the-answer · of-a-fearful-man')
put(32, 'i', 'I answered it with the answer of a frightened man.', 'I answered it with the answer of a fearful man.')
# U27: i against l (adjectival sentence, predicate first); 'no small thing' near remembered wording
put(27, 'i', 'The cleansing (?) of your body is no small thing.', 'Not small is the cleansing (?) of your body.')

# Sign names: S29 is the folded cloth, not the bolt (O34)
sub(36, 'n', 'sḫpr is the bolt s,', 'sḫpr is the folded cloth s,')
sub(39, 'n', 'the bolt s, t, a dark comma', 'the folded cloth s, t, a dark comma')
sub(41, 'n', 'sṯtyw is the bolt s,', 'sṯtyw is the folded cloth s,')
sub(53, 'n', 'smꜣ is the bolt s,', 'smꜣ is the folded cloth s,')
sub(53, 'n', 'so the bolt is marked as restored', 'so the folded cloth is marked as restored')
sub(55, 'n', 'sḥr·n·k is the bolt s,', 'sḥr·n·k is the folded cloth s,')
sub(58, 'n', 'sfḫ is the bolt s,', 'sfḫ is the folded cloth s,')
sub(65, 'n', 'smr is the bolt s,', 'smr is the folded cloth s,')

# U65: grammatical label (iw·f r + noun is not the future iw·f r + infinitive)
sub(65, 'n', "and r + a noun after it gives the future, 'he shall be (as) …';",
    "and r before a noun after iw·f says what he is to become, 'he shall be (as) …' (the same frame as the future, iw·f r with an infinitive);")
gloss(word(65, 'iw·f'), 0, "(particle; iw·f r + noun 'he shall be …', the future)",
      "(particle; iw·f r + noun 'he shall be (as) …', of what is to come)")
gloss(word(65, 'r'), 0, "(preposition of the future: iw·f r smr 'he shall be a companion')",
      "(preposition; after iw·f, of what one is to become: iw·f r smr 'he shall be a companion')")

# say by the classroom rule and the published parts
say(word(56, 'tꜣwy'), 'tawy', 'tawi')        # sinuhe-05 tꜣwy 'tawi'
say(word(63, 'ṯꜣyt'), 'tjayt', 'tjait')       # y -> i, as ḥryt 'herit', šnyt 'shenit', mḏyt 'medjit'

# =====================================================================================================
after = [g['sign'] for s in S for w in s['words'] for g in w['glyphs']]
assert after == before, 'sign codes or order changed'
assert S[:26] == others, 'units 0-25 changed'
assert {k: v for k, v in u.items() if k != 'sentences'} == top, 'top-level fields changed'
json.dump(u, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('pass1_review_b: done ->', P)
