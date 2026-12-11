"""Reviewer pass 2: edits to units.json (sign codes and order untouched)."""
import json, os
P = os.path.join(os.path.dirname(__file__), '..', 'units.json')
u = json.load(open(P))
S = u['sentences']
before = [g['sign'] for s in S for w in s['words'] for g in w['glyphs']]

def rep(k, field, old, new):
    assert S[k][field].count(old) == 1, (k, field, old)
    S[k][field] = S[k][field].replace(old, new)

# unit 10: note still wrote sgr after the reading became sgrw
rep(10, 'n', "iw ẖnw m sgr 'the Residence (was) in silence'", "iw ẖnw m sgrw 'the Residence (was) in silence'")
# unit 25: pass 1 changed l/i to 'creeping (?)' but the note kept 'leaping'
rep(25, 'n', "m nftft 'in leaping'", "m nftft 'in creeping (?)'")
# unit 26: šmw·s is the participle of šm; lemma šm (as šms for the participle in unit 3, ir in unit 9)
w = S[26]['words'][3]
assert w['reading'] == 'šmw·s' and w['morph'][0]['lemma'] == 'šmw'
w['morph'][0]['lemma'] = 'šm'
w['morph'][0]['gloss'] = 'one who goes, traveller (participle)'
# unit 17: 'where the king died' is not in the text
rep(17, 'n', "the private hall of the palace where the king died", "the private apartments of the palace")
# unit 16: label of ii·f after ti sw made honest
rep(16, 'n', "is a sḏm·f after ti sw, for an action going on.",
    "is taken as a sḏm·f after ti sw, for an action going on; since sw already gives the subject, the repeated ·f is unusual, and the construction is not certain (?).")
# unit 34: ḥḏ is intransitive 'be bright, dawn'
rep(34, 'n', "'I made daybreak'", "literally 'I dawned'")
# unit 22: l followed the impersonal tw as an English passive verb with 'to' left hanging
assert S[22]['l'] == 'was-called · to · one · there'
S[22]['l'] = 'one-called · to · one · there'
S[22]['i'] = 'and someone called to one of them.'
# unit 24: 'flew apart' is not in sš 'spread'
rep(24, 'i', 'my arms flew apart', 'my arms spread open')
# unit 13: i paraphrase of the adjective
rep(13, 'i', 'an army, a great one,', 'a large army')
# unit 4: morph gloss for nst made general, doubt kept
w = S[4]['words'][3]
assert w['reading'] == 'nst'
w['morph'][0]['gloss'] = "seat; here perhaps the queen's quarters (?)"

after = [g['sign'] for s in S for w in s['words'] for g in w['glyphs']]
assert before == after
json.dump(u, open(P, 'w'), ensure_ascii=False, indent=1)
print('ok')
