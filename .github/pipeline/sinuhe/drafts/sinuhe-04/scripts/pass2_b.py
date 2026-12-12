"""Reviewer pass 2 (b) on sinuhe-04: units 47-89 of units.json and the glossary keys "B_units_47_89" of pass2-split.json.
Edits units.json and gloss.json in place. Run once (every edit asserts the text it replaces), before or after the other
reviewer's pass-2 script: it touches only units 47-89 and only its own glossary keys (both asserted), and leaves
"__doubts__" alone (the caller deletes it after both reviewers run). Sign codes and their order are asserted unchanged.
Paths: env UNITS_JSON / GLOSS_JSON (default: the real files)."""
import copy, json, os
D = '/home/user/Lectorium/.github/pipeline/sinuhe/drafts/sinuhe-04/'
PU = os.environ.get('UNITS_JSON', D + 'units.json')
PG = os.environ.get('GLOSS_JSON', D + 'gloss.json')
u = json.load(open(PU))
g = json.load(open(PG))
known = json.load(open(D + 'known-lemmas.json'))
MINE = set(json.load(open(D + 'pass2-split.json'))['B_units_47_89'])
S = u['sentences']
assert len(S) == 90, len(S)
LO, HI = 47, 89
signs_before = [x['sign'] for s in S for w in s['words'] for x in w['glyphs']]
outside_before = json.dumps([s for k, s in enumerate(S) if not LO <= k <= HI], ensure_ascii=False)
top_before = {k: v for k, v in g.items() if k not in ('__broaden__', '__doubts__')}
br_before = dict(g['__broaden__'])
doubts_before = json.dumps(g.get('__doubts__'), ensure_ascii=False)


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


def mg(k, reading, lemma, gloss, old=None, nth=0, newlemma=None):
    w = word(k, reading, nth)
    ms = [m for m in w['morph'] if m['lemma'] == lemma]
    assert len(ms) == 1, (k, reading, lemma)
    assert ms[0].get('gloss') == old, (k, reading, lemma, ms[0].get('gloss'))
    ms[0]['gloss'] = gloss
    if newlemma:
        ms[0]['lemma'] = newlemma


def fix(L, old_part, new_entry):
    assert L in MINE, L
    assert old_part in g[L], (L, g[L])
    assert new_entry.startswith(L + ' — '), L
    g[L] = new_entry


# ===================================================================== units
# U60 (ḫrt / ẖrt). Same signs as unit 7 (Aa1 D21 X1 Z1), and Maspero has one word, kharouît, for both: one lemma.
# Unit 7 already files it under the known ẖrt ('what belongs to one: affairs, needs … also written ḫrt'); the signs
# do not force a second word, so unit 60 takes ẖrt too; the reading stays ḫrt as printed (house: mꜣẖ, sẖkr).
mg(60, 'ḫrt', 'ḫrt',
   "what belongs to one, affairs (noun f.; ẖrt, here written with ḫ, Aa1, and read ḫrt as printed; nḏ ẖrt 'ask "
   "after the affairs of', greet)",
   old="condition, state, affairs (noun f.; nḏ ḫrt 'ask after the condition of')", newlemma='ẖrt')
mg(60, 'nḏ·i', 'nḏ',
   "to ask after, greet (verb; nḏ ẖrt 'ask after the affairs of', greet; a second word of the same spelling as nḏ "
   "'protect')",
   old="to ask after, greet (verb; nḏ ḫrt 'ask after the condition of', greet; a second word of the same spelling "
       "as nḏ 'protect')")
sub(60, 'l', 'may-ask-after-I · the-condition · the-mistress-of-the-land',
    'may-ask-after-I · the-affairs · the-mistress-of-the-land')
sub(60, 'n', "nḏ·i ḫrt 'may I ask after the condition of', i.e. greet:",
    "nḏ·i ḫrt 'may I ask after the affairs of', i.e. greet:")
sub(60, 'n', "ḫrt 'condition, affairs' is the open ring ḫ, r, t and the roll, Maspero 'condition, qualités, besoins'.",
    "ḫrt is the open ring ḫ, r, t and the roll: the word ẖrt 'what belongs to one, affairs', written with ḫ and read "
    "as printed, as in ḫrt ib·f in the part's first half; Maspero has one word, kharouît 'ce qui est sous, "
    "condition, qualités, besoins', for both. nḏ ẖrt is to ask how someone fares.")

# U54 / U53 (dqr, sfn: the doubts). The relative sḏm·n·f with its own subject (the god) and the antecedent as its
# object wants a transitive verb; Maspero's senses of both are intransitive. Kept, with the reason in the notes.
mg(54, 'dqr·n·f', 'dqr',
   "to drive away, send off (?) (verb; transitive, which Maspero's 's'enfuir, s'éloigner (avec r)' is not)")
sub(54, 'n', "it is taken here as 'drive away, send off' (?).",
    "it is taken here as 'drive away, send off' (?): a relative sḏm·n·f whose subject is the god and whose "
    "antecedent is its object wants a transitive verb.")
sub(53, 'n', "'afflict' follows the sparrow.",
    "'afflict' follows the sparrow and the relative form, which wants a transitive verb (Maspero's senses are "
    "intransitive).")

# U50 smwn: the entry gives the particle and Maspero's verb; the word needs its own gloss
mg(50, 'smwn·k', 'smwn',
   "surely, presumably (enclitic particle; here, irregularly, at the head of its clause with ·k; read by the "
   "misprint rule) (?)")

# U56 nḥ: the entry has the noun and the verb
mg(56, 'nḥ', 'nḥ', "prayer, petition (noun; Maspero 'prier, supplier')")

# U70 sšmw: the broadened entry has two senses
mg(70, 'sšmw', 'sšmw', "condition, state (noun m.; Maspero 'condition, état, manière')")

# U75 imn-m-ḥꜣt: the broadened entry (below) has two senses
mg(75, 'imn-m-ḥꜣt', 'imn-m-ḥꜣt',
   "Amenemhat (king's name; here in the son-of-Ra cartouche of a titulary whose other names are Senwosret I's) (?)")

# multi-sense entries (known or this part's) with no morph gloss in 47-89: the sense used, each
mg(50, 'im', 'im', "there, therein (adverb; taking bw 'the place' up)")
mg(57, 'im', 'im', "there, from there (adverb; int·f sw im 'his bringing him from there')")
mg(51, 'ptr', 'ptr', "in exclamations, how …! (ptr wrt 'how great a thing …!') (?)")
mg(80, 'ptr', 'ptr', "what? (interrogative; ptr irt·n·k 'what is it that you have done?')")
mg(77, 'in·tw', 'ini', "to bring (verb; here the passive sḏm·tw·f, 'is brought')")
mg(83, 'sḫr', 'sḫr', "plan, counsel, design (noun m.)")

# U76 wḏ: double quotes inside the gloss (house: single)
mg(76, 'wḏ', 'wḏ', "decree (noun m.; wḏ nswt 'royal decree')", old='decree (noun m.; wḏ nswt "royal decree")')

# U79 n: Maspero reads the n after sḥ (w499) as the negation; the note did not say so
sub(79, 'n', "with the booth and the upright roll; the genitive n; ib·k",
    "with the booth and the upright roll; the genitive n (Maspero's Glossaire takes this n, set over ib·k at the "
    "head of p. 15 l. 9, as the negation 'ne … pas'; read as the genitive it gives 'the counsel of your heart'); ib·k")

# U82 ṯꜣst (the doubt): 'utterance' rested on ṯs 'saying' alone; Maspero's sense is 'ordain, command', which the
# sign's word (ṯꜣs / ṯs 'tie; marshal, command') also has. 'Pronouncement' covers both.
sub(82, 'l', '· one-opposes · utterance · of-yours (?)', '· one-opposes · pronouncement · of-yours (?)')
sub(82, 'i', 'for an utterance of yours to be opposed (?).', 'for a pronouncement of yours to be opposed (?).')
sub(82, 'n', "ṯꜣst 'utterance, sentence' is the knotted cord S24 (ṯꜣz, approx), z, t and the roll, with n·k 'to you', "
             "taken as 'yours' (?);",
    "ṯꜣst 'pronouncement' (?) is the knotted cord S24 (ṯꜣz, approx), z, t and the roll: a noun of the word written "
    "with the knotted cord, 'tie; marshal, command', so what one lays down, whether said or ordered (?); Maspero's "
    "taâsouît is 'disposer, ordonner, commander'. n·k 'to you' is taken as 'yours' (?);")
mg(82, 'n·k', 'n', "to, for, of (preposition; ṯꜣst n·k 'the pronouncement of yours' (?))",
   old="to, for, of (preposition; ṯꜣst n·k 'the utterance of yours' (?))")

# ===================================================================== glossary (keys B_units_47_89 only)
# dqr (doubt): Maspero's sense is intransitive; the transitive sense of unit 54 is the reviewer's, marked (?)
fix('dqr', "to drive away, send off (?) (verb; Maspero 's'enfuir, s'éloigner (avec r)'; sense uncertain)",
    "dqr — to go away, flee (verb; with r 'from'; Maspero 's'enfuir, s'éloigner (avec r)') · (transitive) to drive "
    "away, send off (?) (not in Maspero; sense uncertain)")
# ṯꜣst (doubt)
fix('ṯꜣst', "utterance, sentence, decision (?)",
    "ṯꜣst — a pronouncement: what one lays down, whether said or ordered (?) (noun f.; written with the knotted cord "
    "S24 of ṯꜣs / ṯs 'tie; marshal, command'; Maspero's taâsouît 'disposer, ordonner, commander'; reading and sense "
    "uncertain)")
# nḏ: 'with m-ꜥ ask from' has no ground in this text or in Maspero; example follows the one lemma ẖrt
fix('nḏ', "with m-ꜥ 'ask from'",
    "nḏ — to protect, guard (verb) · in the compound nḏ-ḥr 'to protect, take care of' (verb; with ḥr 'face') · a "
    "second word of the same spelling: to ask, inquire (verb; nḏ ẖrt 'ask after (someone's) affairs', greet; "
    "Maspero 'discuter', nazou-kharouît 'être mis en discussion')")
# m-sꜣ: 'par la suite' is Maspero's rendering of the phrase me-sâ (pou); his word is 'derrière, à la suite de'
fix('m-sꜣ', "Maspero 'par la suite'",
    "m-sꜣ — behind, after (compound preposition: m 'in' + sꜣ 'back'; m-sꜣ pw 'after this' (?); Maspero 'derrière, à "
    "la suite de')")

B = g['__broaden__']
# imn-m-ḥꜣt (doubt): the known entry's 'here Amenemhat I' does not cover the decree's titulary (unit 75)
assert 'imn-m-ḥꜣt' in MINE and 'imn-m-ḥꜣt' not in B
assert known['imn-m-ḥꜣt'] == "imn-m-ḥꜣt — Amenemhat (name of a king; 'Amun is in front'); here Amenemhat I"
B['imn-m-ḥꜣt'] = (known['imn-m-ḥꜣt'] + " · also the son-of-Ra name in a titulary whose other names are those of "
                  "Senwosret I, where his own name is expected: a slip of the copy (?) (Maspero 'Amânamhaît (nom "
                  "royal)')")
# ẖr: 'ẖr sšmw' is not a phrase of the text (unit 70 has sšmw … ntt wi ẖr·f)
assert 'ẖr' in MINE
old = "in (a state: ẖr sšmw 'in a condition')"
assert B['ẖr'].count(old) == 1, B['ẖr']
B['ẖr'] = B['ẖr'].replace(old, "in, under (a state or condition: wi ẖr·f 'I am in it')")

# ===================================================================== checks
assert [x['sign'] for s in S for w in s['words'] for x in w['glyphs']] == signs_before, 'sign codes / order changed'
assert json.dumps([s for k, s in enumerate(S) if not LO <= k <= HI], ensure_ascii=False) == outside_before
for k, v in g.items():
    if k in ('__broaden__', '__doubts__'):
        continue
    assert k in top_before, ('new top-level key', k)
    if v != top_before[k]:
        assert k in MINE, ('top-level key not mine changed', k)
    assert v.startswith(k + ' — '), k
for k, v in B.items():
    if br_before.get(k) != v:
        assert k in MINE, ('broaden key not mine changed', k)
        assert v.startswith(known[k] + ' · '), k
assert set(br_before) <= set(B)
assert json.dumps(g.get('__doubts__'), ensure_ascii=False) == doubts_before
# every word in 47-89 whose entry (gloss.json top / broaden, else known) has several senses should carry a gloss
# (a warning, not an assert: the other reviewer's script may change the A entries before or after this one)
for k in range(LO, HI + 1):
    for w in S[k]['words']:
        for m in w['morph']:
            L = m['lemma']
            e = B.get(L) or (g.get(L) if L not in ('__broaden__', '__doubts__') else None) or known.get(L)
            if e and ' · ' in e and not m.get('gloss'):
                print('WARNING: multi-sense lemma without a morph gloss', k, w['reading'], L)
json.dump(u, open(PU, 'w'), ensure_ascii=False, indent=1)
json.dump(g, open(PG, 'w'), ensure_ascii=False, indent=1)
print('pass2_b: units 47-89 and B keys edited; signs', len(signs_before))
