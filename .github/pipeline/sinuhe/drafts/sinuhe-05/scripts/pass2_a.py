"""Reviewer pass 2 (a) on sinuhe-05: units 0-34 of units.json (packet words w0-w249) and the glossary keys listed under
"A_units_0_34" in ../pass2-split.json. Edits both files in place. Run once, after pass1_review_a.py / pass1_review_b.py
(already applied) and gloss.py.
- every edit asserts the text it replaces;
- the sign codes and their order are asserted unchanged (no glyph is touched);
- units 35-64 and the top-level fields are asserted untouched, and every gloss.json key outside the A list and the three
  new keys this script makes (mḥi, bꜣḥwt, iꜣby) is asserted untouched (top level, "__broaden__", "__doubts__"), so the
  script runs the same before or after the other reviewer's pass 2 script;
- "__doubts__" is left whole for the coordinator to delete;
- at the end, every word of units 0-34 whose final glossary entry (known, new or broadened) has several senses must
  carry its own morph gloss, and every lemma used anywhere must have an entry.
Paths: env UNITS_JSON and GLOSS_JSON (defaults: the real files). Nothing is written until every assertion has passed."""
import json, os, copy
D = '/home/user/Lectorium/.github/pipeline/sinuhe/drafts/sinuhe-05/'
PU = os.environ.get('UNITS_JSON', D + 'units.json')
PG = os.environ.get('GLOSS_JSON', D + 'gloss.json')
u = json.load(open(PU))
g = json.load(open(PG))
known = json.load(open(D + 'known-lemmas.json'))
split = json.load(open(D + 'pass2-split.json'))
A = set(split['A_units_0_34'])
BKEYS = set(split['B_units_35_64'])
NEW = {'mḥi', 'bꜣḥwt', 'iꜣby'}          # keys this script creates
assert not NEW & (A | BKEYS) and not NEW & set(known) and not NEW & set(g), NEW
S = u['sentences']
LAST = 34
signs_before = [x['sign'] for s in S for w in s['words'] for x in w['glyphs']]
units_others = copy.deepcopy(S[LAST + 1:])
top_before = copy.deepcopy({k: v for k, v in u.items() if k != 'sentences'})


def others(gg):
    """everything in gloss.json that is not this reviewer's: top-level keys outside A and NEW, broadenings outside
    the "__broaden__:<key>" entries of A, and the whole of "__doubts__" (left for the coordinator)"""
    return copy.deepcopy({
        '': {k: v for k, v in gg.items() if k not in A and k not in NEW and not k.startswith('__')},
        '__broaden__': {k: v for k, v in gg['__broaden__'].items() if '__broaden__:' + k not in A},
        '__doubts__': gg['__doubts__'],
        'sections': [k for k in gg if k.startswith('__')]})


gloss_others = others(g)
doubts_before = copy.deepcopy(g['__doubts__'])
B = g['__broaden__']


# ---------------------------------------------------------------- helpers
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


def morph(k, reading, lemma, nth=0):
    ms = [m for m in word(k, reading, nth)['morph'] if m['lemma'] == lemma]
    assert len(ms) == 1, (k, reading, lemma)
    return ms[0]


def mg(k, reading, lemma, new, old=None, nth=0):
    """set a whole morph gloss, asserting the old one"""
    m = morph(k, reading, lemma, nth)
    assert m.get('gloss') == old, (k, reading, lemma, m.get('gloss'))
    m['gloss'] = new


def mgsub(k, reading, lemma, old, new, nth=0):
    """replace part of a morph gloss"""
    m = morph(k, reading, lemma, nth)
    assert (m.get('gloss') or '').count(old) == 1, (k, reading, lemma, m.get('gloss'))
    m['gloss'] = m['gloss'].replace(old, new)


def rekey(k, reading, old, new):
    morph(k, reading, old)['lemma'] = new


def say(k, reading, old, new):
    w = word(k, reading)
    assert w['say'] == old, (k, reading, w['say'])
    w['say'] = new


def gsub(L, old, new):
    """replace part of a top-level gloss.json entry of the A list"""
    assert L in A and L in g, L
    assert g[L].count(old) == 1, (L, g[L])
    g[L] = g[L].replace(old, new)
    assert g[L].startswith(L + ' — '), L


def bsub(L, old, new):
    """replace part of the new sense of an A-list broadening (the known entry stays whole)"""
    assert '__broaden__:' + L in A and L in B, L
    assert B[L].count(old) == 1 and B[L].startswith(known[L] + ' · ') and old not in known[L], (L, B[L])
    B[L] = B[L].replace(old, new)


def grekey(old, new, entry):
    """replace the top-level A key old by the new key new, in the same place in the file"""
    global g
    assert old in A and old in g and new in NEW and new not in g, (old, new)
    assert entry.startswith(new + ' — '), new
    g = {(new if k == old else k): (entry if k == old else v) for k, v in g.items()}


# ================================================================ UNITS
# --- U0: pass 1 made `l` "have-cast-off-you" (fḫ 'détacher, dépouiller'); the note and gloss still said 'lost', the
# wording pass 1 removed. The gloss of is still had "and today" from iw, which is not translated.
sub(0, 'n', "fḫ·n·k 'you have lost' is f", "fḫ·n·k 'you have cast off' is f")
mgsub(0, 'fḫ·n·k', 'fḫ', "to lose, cast off (verb;", "to cast off, strip off (verb;")
mgsub(0, 'is', 'is', "iw min is 'and today, indeed'", "iw min is 'today, indeed'")
# bꜣḥwt is its own word (a noun derived from bꜣḥ 'phallus'), not bꜣḥ 'presence' (Ani's key) nor bꜣḥ 'phallus' itself
rekey(0, 'bꜣḥwt', 'bꜣḥ', 'bꜣḥwt')
mg(0, 'bꜣḥwt', 'bꜣḥwt',
   "virility, potency (noun f.; from bꜣḥ 'phallus', with the phallus as classifier; Maspero bââhouît 'virilité') (?)",
   old="virility, potency (noun f.; bꜣḥwt, from bꜣḥ 'phallus', with the phallus as classifier; Maspero bââhouît "
       "'virilité'; a second word of the same spelling as bꜣḥ 'presence') (?)")

# --- U2: 'assign(ed)' is not in wḏꜥ (Maspero 'peser, décider, juger'); sfṯ's gender is not known from these signs
mgsub(2, 'wḏꜥ·tw', 'wḏꜥ', "here 'set apart, assign' (?)", "here 'set apart' (?)")
sub(2, 'n', "Here it is read 'is set apart, assigned' (?), with", "Here it is read 'is set apart' (?), with")
mgsub(2, 'sft', 'sfṯ', "(noun m.; written here with t;", "(noun; written here with t;")

# --- U4: `i` against `l` ("the-sky · over-you")
sub(4, 'i', "the sky above you,", "the sky over you,")

# --- U8: `i` against `l` ("at · the-door"), and the same rꜣ as U6's "at the door of your tomb"
sub(8, 'i', "at the entrance to your offering-stones.", "at the door of your offering-stones.")

# --- U11: "Asiatics will not inter you" is remembered wording; bs is 'bring in' (Maspero 'introduire')
sub(11, 'l', "not · shall-inter-you · Asiatics", "not · shall-bring-in-you · Asiatics")
sub(11, 'i', "Asiatics will not inter you (?);", "Asiatics will not bring you into the tomb (?);")
sub(11, 'n', "here of bringing a body into the tomb, 'inter' (?).", "here of bringing a body into the tomb (?).")
mgsub(11, 'bs tw', 'bs', "to bring in, introduce; to inter (?) (verb;",
      "to bring in, introduce; of the dead, to bring into the tomb (?) (verb;")

# --- U12: "put in a ram's skin … wrapped" leans on the remembered "wrapped in the skin of a ram"; ḏr is 'swathe'
sub(12, 'l', "when-is-done · your-wrapping (?)", "when-is-done · your-swathing (?)")
sub(12, 'i', "when you are wrapped (?).", "when your swathing is done (?).")
sub(12, 'n', "is read 'when your wrapping is done' (?)", "is read 'when your swathing is done' (?)")
mgsub(12, 'inmw', 'inm', "skin, hide (noun m.; plural inmw;", "skin, hide, fleece (noun m.; inmw, plural or collective;")

# --- U14: the doubt mḥꜥ / mḥi decided: lemma mḥi 'be concerned for' (the dictionary form; mḥꜥ is not a known word),
# reading kept as printed (mḥꜥ), as ḫꜥs·t is filed under ḫws and sfꜣ·tw under sfṯ
rekey(14, 'mḥꜥ', 'mḥꜥ', 'mḥi')
mg(14, 'mḥꜥ', 'mḥi',
   "to be concerned (for), take thought (for) (?) (verb; mḥi ḥr 'be concerned for'; written here mḥꜥ, with an arm the "
   "word does not have, as Maspero reads it, and the first sign printed as a looped cord; Maspero maḥaâou 'se "
   "chagriner, être triste; chagrin, souci'; reading and sense uncertain)",
   old="to take thought, be concerned (for) (?) (verb; with the man with hand to mouth as classifier; Maspero maḥaâou "
       "'se chagriner, être triste; chagrin, souci'; the first sign is printed as a looped cord and read mḥ here; "
       "reading and sense uncertain)")
sub(14, 'n', "the verb may then be mḥ(i) 'be concerned for', with the arm not read (?). Here, followed by the arm ꜥ and "
             "the man with hand to mouth, it is read mḥ, after Maspero's maḥaâou 'se chagriner, être triste; souci, "
             "deuil' (?).",
    "the verb is taken as mḥi 'be concerned for' (?), with the man with hand to mouth as classifier. The arm ꜥ after "
    "the loop is not part of that word; Maspero reads it (maḥaâou 'se chagriner, être triste; souci, deuil'), and the "
    "reading mḥꜥ keeps it as printed, as ḫꜥs·t keeps the ꜥ of ḫws on p. 16 l. 8.")

# --- U15: "This decree reached me as I stood in the midst of my tribe" is remembered wording; rebuilt from spr r and
# the stative of circumstance
sub(15, 'i', "This decree reached me as I stood in the midst of my tribe.",
    "This decree came to me while I was standing in the midst of my tribe.")

# --- morph glosses: words whose final entry has several senses carried none (wi, sw, bꜣk are broadened here)
mg(16, 'wi', 'wi', "myself, me (1st sg. dependent pronoun, object of the verb; rdi wi 'put myself')")
mg(17, 'sw', 'sw', "it (3rd masc. sg. dependent pronoun, object of the verb)")
mg(19, 'bꜣk', 'bꜣk', "servant (noun m.; bꜣk im 'the servant here', a writer speaking of himself)")
mg(20, 'wi', 'wi', "me (1st sg. dependent pronoun, object of the participle)")
mg(22, 'bꜣk', 'bꜣk', "servant (noun m.; bꜣk n ꜥḥ 'servant of the palace')")
mg(24, 'bꜣk', 'bꜣk', "servant (noun m.; bꜣk im 'the servant here', a writer speaking of himself)")

# --- U20: "Truly, good is the one, patient of heart, who rescues me from death" keeps the frame of a remembered
# rendering; rebuilt from ḫr ḥm + adjectival sentence, as `l` has it
sub(20, 'i', "Truly, good is the one, patient of heart, who rescues me from death!",
    "Now truly, good is he who is patient of heart, who rescues me from death!")
sub(20, 'n', "The kindly one is the king.", "The one patient of heart is the king.")

# --- U21: say of pḥwy as published in sinuhe-04
say(21, 'pḥwy', 'pehwi', 'pehui')

# --- U22: pass 1 made smi "answer" in l / i (not the stock "reply"); the note and the glosses still said "reply"
sub(22, 'n', "smi 'report, reply' is", "smi 'report, answer' is")
sub(22, 'n', "here the reply to a letter.", "here the answer to a letter.")
mg(22, 'smi', 'smi',
   "report; answer to a letter (noun m.; smi n wḏ 'the answer to the decree'; Maspero samaî 'faire rapport, annoncer')",
   old="report; answer, reply to a letter (noun m.; smi n wḏ 'the reply to the decree'; Maspero samaî 'faire rapport, "
       "annoncer')")
mgsub(22, 'n', 'ny', "smi n wḏ 'the reply to the decree'", "smi n wḏ 'the answer to the decree'", nth=1)

# --- U24: pass 1 replaced "unwittingly" in `i` by "without knowing" (m ḫm·f); the note and gloss kept it
mgsub(24, 'ḫm·f', 'ḫm', "'in his not knowing', unwittingly;", "'in his not knowing', without knowing;")
sub(24, 'n', "'unwittingly', Maspero 'inconsciemment'", "'without knowing', Maspero 'inconsciemment'")

# --- U27: iꜣbty is filed under the house key iꜣby (Ani: "iꜣby … · also iꜣbty 'eastern, of the east'"); say by rule
rekey(27, 'iꜣbty', 'iꜣbty', 'iꜣby')
mgsub(27, 'iꜣbty', 'iꜣby', "eastern; the Easterner (nisba adjective of iꜣbt 'east';",
      "eastern; the Easterner (nisba adjective iꜣbty, of iꜣbt 'east';")
say(27, 'iꜣbty', 'iabti', 'iabety')

# --- U29: "'the land of the mr-fields' (?)" is an etymology with no ground in the signs or in Maspero
mg(29, 'tꜣ-mri', 'tꜣ-mri', "Egypt (place name; Maspero Tamouraî 'le Delta de la Basse-Égypte')",
   old="Egypt (place name; 'the land of the mr-fields' (?); Maspero Tamouraî 'le Delta de la Basse-Égypte')")

# --- U31: ꜥ is singular (arm with one stroke); ·sn belongs to the whole compound
sub(31, 'i', "(lit. the fullness of their arms)", "(lit. their fullness of arm)")

# ================================================================ GLOSSARY (A keys only)
# bꜣḥ -> bꜣḥwt (split: the word used is the derived noun; bꜣḥ itself is not used in this part)
grekey('bꜣḥ', 'bꜣḥwt',
       "bꜣḥwt — virility, potency (?) (noun f.; derived from bꜣḥ 'phallus'; with the phallus as classifier; Maspero "
       "bââhouît 'virilité', 'dérivé de bahou, phallus')")
# mḥꜥ -> mḥi (the doubt decided; see U14)
grekey('mḥꜥ', 'mḥi',
       "mḥi — to be concerned (for), take thought (for) (?) (verb; mḥi ḥr 'be concerned for'; with the man with hand to "
       "mouth as classifier; also written with an arm, mḥꜥ, as Maspero reads it: maḥaâou 'se chagriner, être triste; "
       "chagrin, souci, tristesse, deuil'; reading and sense uncertain)")
# iꜣbty -> iꜣby (house key, as Ani)
grekey('iꜣbty', 'iꜣby',
       "iꜣby — eastern; the Easterner (nisba adjective; also written iꜣbty, from iꜣbt 'east'; ḥr iꜣbty 'Horus the "
       "Easterner'; Maspero iâbiti 'l'Est, l'Orient', Har-iâbiti 'Horus l'Oriental') · also left, on the left hand "
       "(adjective)")
# sfṯ: the oil's gender is not shown here (Maspero has a feminine plural); the two words stay under one key, as
# homographs (the verb 'slaughter' is also sfṯ; sfꜣ is the print's spelling)
gsub('sfṯ', "(noun m.; also written sft, with t;", "(noun; also written sft, with t;")
# bs: 'inter' (remembered wording at U11)
gsub('bs', "of the dead, to inter (?)", "of the dead, to bring into the tomb (?)")
# nꜣ: the entry was pinned to U13 ('with the next sign'); made general
gsub('nꜣ', "nꜣ — this, these (demonstrative; standing alone as a noun, 'this, this state of things') (?); Maspero reads "
           "the group with the next sign as one word, nâîou 'largesse (?)'",
     "nꜣ — these, this (demonstrative pronoun; standing alone as a noun, 'these things', 'this') (?); Maspero has no "
     "separate entry for it")
# šꜣꜥ: 'm šꜣꜥ "at the beginning"' is an idiom nothing here attests
gsub('šꜣꜥ', " · also beginning (noun; m šꜣꜥ 'at the beginning')", " · also beginning (noun)")
# mnw: 'monument(s)' is used nowhere in the part and is not in the house entry (Ani: Min only)
gsub('mnw', " · a second word of the same spelling: monument(s) (noun m.)", "")
# broadenings: smi (answer, as l / i), fḫ ('lose' removed with pass 1's U0 change)
bsub('smi', "report; answer, reply to a letter (noun m.;", "report; answer to a letter (noun m.;")
bsub('fḫ', "to cast off, lose (Maspero", "to cast off, strip off (Maspero")

# ================================================================ checks
assert [x['sign'] for s in S for w in s['words'] for x in w['glyphs']] == signs_before
assert S[LAST + 1:] == units_others
assert {k: v for k, v in u.items() if k != 'sentences'} == top_before
assert others(g) == gloss_others
assert g['__doubts__'] == doubts_before
for k, v in g.items():
    if not k.startswith('__'):
        assert v.startswith(k + ' — '), k
for k, v in g['__broaden__'].items():
    assert k in known and v.startswith(known[k] + ' · '), k
used = {m['lemma'] for s in S for w in s['words'] for m in w['morph']}
for k in ('bꜣḥ', 'mḥꜥ', 'iꜣbty'):
    assert k not in used and k not in g, k
for k in NEW:
    assert k in used and k in g, k
G = dict(known)
G.update({a: b for a, b in g.items() if not a.startswith('__')})
G.update(g['__broaden__'])
missing = [(k, m['lemma']) for k, s in enumerate(S) for w in s['words'] for m in w['morph'] if m['lemma'] not in G]
assert not missing, missing
left = [(k, w['reading'], m['lemma']) for k, s in enumerate(S[:LAST + 1]) for w in s['words'] for m in w['morph']
        if not m.get('gloss') and ' · ' in G[m['lemma']]]
assert not left, left
unused = [k for k in g if not k.startswith('__') and k not in used and k not in known]
assert not unused, unused
# B-range words that the final entries of A keys leave without a morph gloss (for the coordinator / pass 2 (b))
Akeys = {a.replace('__broaden__:', '') for a in A} | NEW
later = [(k, w['reading'], m['lemma']) for k, s in enumerate(S) if k > LAST for w in s['words'] for m in w['morph']
         if m['lemma'] in Akeys and not m.get('gloss') and ' · ' in G[m['lemma']]]
if later:
    print('NOTE for the coordinator: words in units 35-64 under A keys with several senses and no morph gloss:', later)

json.dump(u, open(PU, 'w'), ensure_ascii=False, indent=1)
json.dump(g, open(PG, 'w'), ensure_ascii=False, indent=1)
print('pass 2 (a): units 0-34 and the A glossary keys done')
