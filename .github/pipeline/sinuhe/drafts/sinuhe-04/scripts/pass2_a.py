"""Reviewer pass 2 (a) on sinuhe-04: units 0-46 of units.json and the glossary keys listed under "A_units_0_46" in
../pass2-split.json. Edits both files in place. Run once, after pass1_review_a.py / pass1_review_b.py (already applied).
- every edit asserts the text it replaces;
- the sign codes and their order are asserted unchanged;
- units 47-89 are asserted untouched, and every gloss.json key outside the A list (top level, "__broaden__",
  "__doubts__") is asserted untouched, so the script runs the same before or after the other reviewer's pass 2 script;
- at the end, every word of units 0-46 whose final glossary entry (known, new or broadened) has several senses must
  carry its own morph gloss.
Paths: env UNITS_JSON and GLOSS_JSON (defaults: the real files). Nothing is written until every assertion has passed."""
import json, os, copy
D = '/home/user/Lectorium/.github/pipeline/sinuhe/drafts/sinuhe-04/'
PU = os.environ.get('UNITS_JSON', D + 'units.json')
PG = os.environ.get('GLOSS_JSON', D + 'gloss.json')
u = json.load(open(PU))
g = json.load(open(PG))
known = json.load(open(D + 'known-lemmas.json'))
A = set(json.load(open(D + 'pass2-split.json'))['A_units_0_46'])
S = u['sentences']
LAST = 46
signs_before = [x['sign'] for s in S for w in s['words'] for x in w['glyphs']]
units_others = copy.deepcopy(S[LAST + 1:])
gloss_others = {sec: {k: v for k, v in (g if sec == '' else g[sec]).items() if k not in A and not k.startswith('__')}
                for sec in ('', '__broaden__', '__doubts__')}
gloss_others = copy.deepcopy(gloss_others)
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
    m = morph(k, reading, lemma, nth)
    assert m.get('gloss') == old, (k, reading, lemma, m.get('gloss'))
    m['gloss'] = new


def rekey(k, reading, old, new):
    morph(k, reading, old)['lemma'] = new


def gfix(L, old_part, new_entry):
    """rewrite a top-level gloss.json entry of the A list"""
    assert L in A and L in g, L
    assert old_part in g[L], (L, g[L])
    assert new_entry.startswith(L + ' — '), L
    g[L] = new_entry


# ================================================================ UNITS
# --- ḫrt / ẖrt (the one-word question; see review-2a.md). U7 and U60 have the same signs (ring Aa1, r, t, roll);
# Maspero has one word, kharouît, for both. The known ẖrt is written with T28 in every published use; the house's
# Aa1 spelling is ḫrt (ani-125-address). One word, key ḫrt, at U7 as at U60.
assert 'ḫrt' in g and g['ḫrt'].startswith('ḫrt — '), \
    "gloss.json has no top-level ḫrt entry: pass 2 (b) has rekeyed U60 differently; reconcile before running"
rekey(7, 'ḫrt', 'ẖrt', 'ḫrt')
mg(7, 'ḫrt', 'ḫrt',
   "condition, affairs, what belongs to one (noun f.; with ib, ḫrt ib 'what belongs to the heart', its wish, intent; "
   "Maspero 'l'intention de son cœur') (?)",
   old="what belongs to someone; with ib, the wish, intent of the heart (noun f.; here written with ḫ, Aa1; "
       "Maspero 'l'intention de son cœur') (?)")
sub(7, 'n', "taken as ẖrt 'what belongs to someone', here what the heart wants, written with ḫ for ẖ (?).",
    "the word is ḫrt 'condition, affairs, what belongs to one', here what belongs to the heart, its wish (?): the same word, "
    "with the same signs, as in nḏ ḫrt 'ask after the condition of' on p. 14 l. 9 (Maspero has one entry for both); "
    "not ẖrt 'possessions', which is written with the sign ẖr.")

# --- grammar labels: a noun subject before a bare verb is the stative, not the sḏm·f (whose subject follows it)
sub(8, 'n', "ḫm 'not know, be ignorant of' is a ring (ḫ), m and the negation sign D35 as classifier, a sḏm·f, "
            "Maspero 'ignorer'.",
    "ḫm 'not know, be ignorant of' is a ring (ḫ), m and the negation sign D35 as classifier, Maspero 'ignorer': "
    "after iw and its noun subject nṯr it is the stative (its ending not written), which with a verb of knowing "
    "takes an object, as rḫ does: 'is ignorant of'.")
sub(19, 'n', "A sḏm·f, of the scene as the fight begins: the hearts were hot with fear for Sinuhe.",
    "The noun subject ḥꜣty nb comes first and the verb has no suffix, so mꜣẖ is the stative (its ending not "
    "written), not a sḏm·f: 'every heart was burning', the scene as the fight begins, the hearts hot with fear for "
    "Sinuhe. ib nb mr n·i in the next line but one is built the same way.")

# --- i against l
sub(0, 'i', "'Surely (?) I am like a bull of the herd (?) in the middle of other cattle (?).",
    "'Surely (?) I am like a bull of the livestock (?) in the midst of other cows (?).")
sub(9, 'i', "He knows what it is like (?) for each one (?).'", "He knows what it is, like (?) one (?).'")
sub(15, 'i', "and gathered the foreign lands of both its halves (?);",
    "and had gathered the foreign lands of its two sides (?);")
sub(6, 'l', "loves · he · turning-back (?) · for", "loves · he · repeating · the-back (?) · for")
# mnmnt is 'cattle' in the published parts (sinuhe-01-03) and in l here
sub(38, 'i', "and plundered his herds.", "and plundered his cattle.")
sub(38, 'n', "mnmnt·f 'his herds'", "mnmnt·f 'his cattle'")
sub(41, 'i', "and many in my herds.", "and many in my cattle.")
sub(41, 'n', "m mnmnt·i 'in my herds'.", "m mnmnt·i 'in my cattle'.")
sub(46, 'i', "A man leaves his land because he is naked, but I am the owner of white cloth and fine linen.",
    "A man leaves his land because of nakedness, but I am the owner of white linen and fine linen.")

# --- morph glosses: words whose final entry has several senses carried none
mg(4, 'ptr', 'ptr', "what? (interrogative pronoun; pty 'what?' with the enclitic tr) (?)")
mg(4, 'smn', 'smn', "to make firm, establish, settle (verb; causative of mn)")
mg(6, 'ḥryt', 'ḥryt', "fear, dread, terror (noun f.; its t not written here; Maspero 'crainte, effroi, terreur')")
mg(9, 'pw', 'pw', "it is (pw as copula; nt pw 'what it is')")
mg(17, 'pw', 'pw', "it is (pw as copula; iwt pw ir·n·f 'coming is what he did')")
mg(17, 'iwt', 'iwi', "to come (verb; iwt, the infinitive, 'coming')")
mg(10, 'qꜣs·n·i', 'qꜣs', "to bind, tie; of a bow, to string it (verb; Maspero 'mettre la corde à un arc, bander')")
mg(28, 'ḥwt·f', 'ḥwi', "to strike (verb; ḥwt, the infinitive, with ·f as its subject)")
mg(35, 'ḥknw', 'ḥknw', "praise (noun m.; rdi ḥknw n 'give praise to')")
mg(38, 'in·n·i', 'ini', "to bring, fetch; to carry off (plunder) (verb)")
mg(41, 'ꜥḥꜥw·i', 'ꜥḥꜥw', "wealth, riches (noun m. pl.; written with the mast ꜥḥꜥ; Maspero 'trésors, richesses, fortune')")
mg(45, 'ḥqr', 'ḥqr', "hunger (noun m.; Maspero 'faim')")
mg(46, 'ḥꜣyt', 'ḥꜣyt', "nakedness (noun f.; Maspero 'nudité')")

# ================================================================ GLOSSARY (A keys only)
# mniw: 'plural mniw' is not a form; the plural is shown only by the classifiers
gfix('mniw', "plural mniw",
     "mniw — herdsman (noun m.; the plural written with the man and the dashes) (?); Maspero has no entry for the "
     "group")
# nsywt: the y is never written in this edition; 'the y not always written' claimed a spelling with y
gfix('nsywt', "the y not always written",
     "nsywt — javelins, darts (?) (noun f. pl.; written nswt, with the horn as classifier, which sets it apart from "
     "nswt 'king'; the y of the key is not written; Maspero nasouîtou 'flèches, dards, javelines'; reading and sense "
     "rest on him)")
# nḥbt: 'the body-part curl' is not a sign; the print's sign is unidentified (coded Z7, approx)
gfix('nḥbt', "the body-part curl as classifier",
     "nḥbt — neck, nape (noun f.; Maspero 'cou')")
# ngꜣw: the entry was pinned to this line ('read so where only gꜣw is written')
gfix('ngꜣw', "read so where only gꜣw is written",
     "ngꜣw — long-horned bull, long-horned cattle (noun m.; with the bull as classifier); Maspero has no entry")
# kꜣt: 'also written without its ꜣ, kt (?)' describes this one line and collides with kt 'other' (f.)
gfix('kꜣt', "also written without its ꜣ, kt (?)",
     "kꜣt — work, labour, a task (noun f.; with the man carrying a load as classifier) · a second word of the same "
     "spelling: cow; cattle (?) (noun f.; plural kꜣwt; the feminine of kꜣ 'bull'; Maspero 'vache, tout animal "
     "femelle')")
# ḥb: the spelling note was pinned to one line and its 'so also' read as a second sense of 'mourn'
gfix('ḥb', "written with the festival bowl, so also 'to hold a feast, celebrate (?)'",
     "ḥb — festival, feast (noun m.) · to mourn (?) (verb; Maspero 'être en deuil de'); written with the festival "
     "bowl, it may instead be 'to hold a feast, celebrate' (?)")
# ẖrt: U7 now takes ḫrt; the broadening goes if ẖrt is no longer used anywhere in the part
used = {m['lemma'] for s in S for w in s['words'] for m in w['morph']}
assert B['ẖrt'].startswith(known['ẖrt'] + ' · ')
if 'ẖrt' not in used:
    del B['ẖrt']
else:
    print('WARNING: ẖrt is still used outside units 0-46; its broadening is kept: reconcile with pass 2 (b)')

# ================================================================ checks
assert [x['sign'] for s in S for w in s['words'] for x in w['glyphs']] == signs_before
assert S[LAST + 1:] == units_others
now = {sec: {k: v for k, v in (g if sec == '' else g[sec]).items() if k not in A and not k.startswith('__')}
       for sec in ('', '__broaden__', '__doubts__')}
assert now == gloss_others
for k, v in g.items():
    if not k.startswith('__'):
        assert v.startswith(k + ' — '), k
for k, v in B.items():
    assert k in known and v.startswith(known[k] + ' · '), k
G = dict(known)
G.update({a: b for a, b in g.items() if not a.startswith('__')})
G.update(B)
left = [(k, w['reading'], m['lemma']) for k, s in enumerate(S[:LAST + 1]) for w in s['words'] for m in w['morph']
        if not m.get('gloss') and ' · ' in G[m['lemma']]]
assert not left, left
missing = [(k, m['lemma']) for k, s in enumerate(S[:LAST + 1]) for w in s['words'] for m in w['morph']
           if m['lemma'] not in G]
assert not missing, missing

json.dump(u, open(PU, 'w'), ensure_ascii=False, indent=1)
json.dump(g, open(PG, 'w'), ensure_ascii=False, indent=1)
print('pass 2 (a): units 0-46 and the A glossary keys done')
