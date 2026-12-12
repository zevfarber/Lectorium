"""Reviewer pass 1 on sinuhe-02 units.json: edits in place. Sign codes and order are asserted unchanged."""
import json
P = '/home/user/Lectorium/.github/pipeline/sinuhe/drafts/sinuhe-02/units.json'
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

def role(w, i, sign, r, tr):
    g = w['glyphs'][i]; assert g['sign'] == sign, (w['reading'], i, g['sign'])
    g['role'] = r; g['tr'] = tr

# U5 ḥḏ·n: the cobra I10 is the ḏ, the sun N5 the classifier (roles/tr were swapped; cf. sinuhe-01 ḥḏ·n·i)
w = word(5, 'ḥḏ·n'); role(w, 1, 'I10', 'comp', 'ḏ'); role(w, 2, 'N5', 'det', '')

# U6 l: nḏꜣ·kwi is 'gasping (?)' in i and n
sub(6, 'l', 'parched (?) · I', 'gasping (?) · I')

# U9 nmi: Maspero's adjective of the voice, not 'lowing'
w = word(9, 'nmi')
w['morph'][0]['gloss'] = "loud, strong (of the voice) (?) (adjective; Maspero 'fort, puissant')"
S[9]['l'] = 'heard · I · the-sound · loud (?) · of · cattle'
S[9]['i'] = 'I heard the loud (?) sound of cattle.'
sub(9, 'n', "which classifies sounds: read here as 'low, bellow', the cry of the cattle, as the infinitive 'the sound of lowing' (?). Maspero takes nmi as an adjective of the voice, 'fort, puissant'.",
    "which classifies what is done with the mouth and the voice. Maspero takes nmi as an adjective of the voice, 'fort, puissant', and that is followed: ḫrw nmi n mnmnt 'a loud sound of cattle' (?), the adjective after its noun and the n of the genitive after both. The classifier would also suit a verb of crying out ('the sound of cattle lowing'), but that sense is not Maspero's and is not forced by the signs.")

# ḫꜣst: N25 carries the whole word as in sinuhe-01 (log ḫꜣst, X1 comp t)
for k, r, n in ((13, 'ḫꜣst', 0), (13, 'ḫꜣst', 1), (29, 'ḫꜣst', 0), (31, 'ḫꜣswt', 0), (37, 'ḫꜣswt', 0)):
    w = word(k, r, n); role(w, 0, 'N25', 'log', 'ḫꜣst')
    i = [g['sign'] for g in w['glyphs']].index('X1'); role(w, i, 'X1', 'comp', 't')

# ẖnw / ṯnw / ꜥnw: N35 is the word's own n (phon); the pot W24 nw repeats it with w (comp), as sinuhe-01's ẖnw
for k, r, first in ((21, 'ẖnw', 'F32'), (37, 'ẖnw', 'F32'), (16, 'ṯnw', 'V13'), (48, 'ꜥnw', 'D36')):
    w = word(k, r); assert w['glyphs'][0]['sign'] == first
    role(w, 1, 'N35', 'phon', 'n'); role(w, 2, 'W24', 'comp', 'nw')

# U39 nḫt: the n is not carried by M3 (ḫt), so it is phon, not comp
role(word(39, 'nḫt'), 0, 'N35', 'phon', 'n')

# U22 note: say why the death clause is taken as Sinuhe's answer
sub(22, 'n', "but this is taken as Sinuhe's answer to the question (?).",
    "but this is taken as Sinuhe's answer to the question (?): it takes up the question's own word, ḫprt 'what has happened', as a reply does, and the next unit (ḏd·n·i swt m iwms 'but I spoke …') goes on with Sinuhe speaking. It could also be read as Amunenshi going on with what he has heard.")

# U27 wfꜣ: active n sḏm·f with Maspero's sense; psg with Maspero's sense noted
w = word(27, 'wfꜣ·i'); w['morph'][0]['gloss'] = "consent, agree (?) (verb; Maspero 'consentir, approuver')"
S[27]['l'] = 'not · consented (?) · I · not · spat · he · at-me'
S[27]['i'] = 'I had not consented (?); no one had spat at me.'
sub(27, 'n', "and ·i. Maspero gives 'consentir, approuver', 'I did not consent'; read here as a passive sḏm·f, 'I was not spoken against', which suits what follows (?).",
    "and ·i: n sḏm·f, the negative of the past, with ·i as its subject, 'I did not …'. The sense is Maspero's 'consentir, approuver' ('je ne fus point consentant'), marked (?): Sinuhe says he had no part in what was done. A passive 'I was not spoken against' would suit the clauses that follow, but it needs a sense of wfꜣ that Maspero does not give.")
sub(27, 'n', "with the spitting lips (approx D26) and the man with hand to mouth.",
    "with the spitting lips (approx D26) and the man with hand to mouth; Maspero gives 'mordre, piquer', but the classifier of spitting points to 'spit'.")

# U28 i: 'word of abuse' reinterprets ṯs ḥwrw
S[28]['i'] = 'I heard no word of a wretch, and my name was not heard in the mouth of the herald.'

# ḫm 'not know': morph gloss (the lemma also carries ḫm 'be parched (?)' in unit 7)
g = "not know, be ignorant of (verb; Maspero 'ignorer')"
word(30, 'ḫmt·f')['morph'][0]['gloss'] = "not know, be ignorant of (verb; m ḫmt·f 'without his knowing', without him)"
word(56, 'ḫmt')['morph'][0]['gloss'] = g

# U36: hꜣt is 'going down', not 'coming in'
S[36]['l'] = 'going-out · going-down · according-to · his-command'
S[36]['i'] = 'going out and going down are as he commands.'

# U38 i: one n·f only ('for him')
S[38]['i'] = 'he would report that what had been ordained for him had come about.'

# U41 l: rꜣ-pḏtyw is one word (Maspero's collective); the l had 'upon' for it and nothing for rꜣ-ḏꜣw
S[41]['l'] = 'is-seen · he · descending · he · the-Bowmen · attacks · he · the-raiders (?)'
S[41]['i'] = 'when he is seen going down against the Bowmen and charging the raiders (?).'

# U44 note: drop the unsupported explanation of iꜥ-ḥr
sub(44, 'n', "Maspero takes iꜥ-ḥr as 'châtier, punir', as one might say a man washes his anger away on an enemy.",
    "Maspero takes iꜥ-ḥr as 'châtier, punir'; how the phrase comes to mean that is not clear.")

# U50 i: ḥmsw was rendered twice ('idleness' and 'sit')
S[50]['i'] = 'he allows no sitting idle (?) about his heart.'

# U52/U53: n. 3 concerns ṯꜣ·f
sub(52, 'n', "rꜣ-pḏtyw as on p. 7 l. 12, here without t; Maspero p. 8 l. 7, n. 3 follows (another word from the Ramesseum papyrus).",
    "rꜣ-pḏtyw as on p. 7 l. 12, here without t. Maspero's n. 3 is called after it: it concerns ṯꜣ·f, which follows (p. 8 l. 7).")
sub(53, 'n', "Maspero reads zââou 'saisir'; the sense is the same.",
    "Maspero reads zââou 'saisir'; the sense is the same. His n. 3: the Ramesseum papyrus seems to give another word here.")

# U56: 'the end of his name' is ungrammatical (rn·f cannot govern a following genitive); rebuild with Maspero
S[56]['l'] = 'fights · he · the-one-not-knowing (?) · his-name · the-end (?) · not · spares · he · not · remnant'
S[56]['i'] = 'He fights the one who does not know (?) his name; at the end (?) he does not spare, and there is no remnant.'
sub(56, 'n', "How these words go together is not clear: Maspero takes ḫmt rn·f as 'the one who does not know his name', the object of 'fights'; the i gives one way of joining them and marks it (?).",
    "How these words go together is not certain. Maspero takes ḫmt rn·f as 'the one who does not know his name', the object of 'fights', and that is followed (?): ḫmt as the verb ḫm 'not know' used of a person, as in m ḫmt·f on p. 7. pḥwy 'end, hind part' is then taken as setting the time, 'at the end' (?); it could also be the object put first, 'the rear he does not spare'. 'The end of his name' is not possible: a noun with a suffix (rn·f) cannot be followed by a genitive that it governs.")

# U19 note: the m of rmṯ is not written
sub(19, 'n', "rmṯ kmt 'the people of Egypt' (r, ṯ, a man",
    "rmṯ kmt 'the people of Egypt' (r, ṯ, the m not written, a man")

# U1 i: real English for the idiom the note explains
S[1]['i'] = 'I set off on foot, going north.'

after = [g['sign'] for s in u['sentences'] for w in s['words'] for g in w['glyphs']]
assert before == after
json.dump(u, open(P, 'w'), ensure_ascii=False, indent=1)
print('ok')
