"""Reviewer pass 1 (a) on sinuhe-04 units.json: units 0-46 only (packet w0-w259, Maspero p. 12 l. 1 - p. 13 l. 13).
Edits in place. Every edit asserts the text it replaces; the sign codes and their order are asserted unchanged, and
units 47-89 are asserted untouched, so the script runs the same before or after the other reviewer's script (which
touches only units 47-89). Run once. Path: env UNITS_JSON, default the real units.json."""
import json, os, copy
P = os.environ.get('UNITS_JSON',
                   '/home/user/Lectorium/.github/pipeline/sinuhe/drafts/sinuhe-04/units.json')
u = json.load(open(P))
S = u['sentences']
before = [g['sign'] for s in S for w in s['words'] for g in w['glyphs']]
others = copy.deepcopy(S[47:])
LAST = 46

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

def role(w, i, sign, r, tr, old_tr=None):
    g = w['glyphs'][i]
    assert g['sign'] == sign, (w['reading'], i, g['sign'])
    if old_tr is not None:
        assert g['tr'] == old_tr, (w['reading'], i, g['tr'])
    g['role'] = r
    g['tr'] = tr

def say(w, old, new):
    assert w['say'] == old, (w['reading'], w['say'])
    w['say'] = new

def reread(w, new):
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

# =====================================================================================================
# MAJOR: readings
# U23 / U32 minb, U36 mryw -> mniw: one printed sign, one value. The bar with forked ends over a wedge is read mn
# (the gaming-board Y5 without its pieces; the code N36 approx is kept), which gives mnb/minb 'axe' with n as its
# complement, and in U36 mniw 'herdsmen' (?). The draft gave the one sign two values (mi in minb, mr in mryw).
w = word(23, 'minb·f'); role(w, 0, 'N36', 'phon', 'mn', 'mi')
w = word(32, 'minb·f'); role(w, 0, 'N36', 'phon', 'mn', 'mi')
role(word(23, 'minb·f'), 3, 'N35', 'comp', 'n', 'n')
role(word(32, 'minb·f'), 3, 'N35', 'comp', 'n', 'n')
sub(23, 'n', "It is read here as minb 'axe', taking the first sign as the canal sign with the value mi (?); the same group recurs on p. 13 l. 4.",
    "It is read here as minb 'axe' (?), spelled mnb: the first sign is taken as mn, the gaming-board Y5 printed without its pieces (the code N36, the canal, is only the nearest shape), with n as its complement, b, and the curved blade as the classifier; the wedge and stroke under the first sign are not read. The same group recurs on p. 13 l. 4, and its first sign on p. 13 l. 5 (mniw·f), read mn there too.")
w = word(36, 'mryw·f')
role(w, 0, 'N36', 'phon', 'mn', 'mr')
reread(w, 'mniw·f')
say(w, 'meriuf', 'meniuf')
lemma(w, 0, 'mri', 'mniw')
gloss(w, 0, "to love (verb; mryw, the participle as a noun, 'those who love', partisans) (?)",
      "herdsman (noun m.; plural here, shown by the man and the dashes; written with the board mn, coded N36, approx) (?)")
put(36, 'l', 'his-partisans (?) · mourned (?) · for-him', 'his-herdsmen (?) · mourned (?) · for-him')
put(36, 'i', 'and his people (?) mourned (?) for him.', 'and his herdsmen (?) mourned (?) for him.')
sub(36, 'n', "mryw·f is the same bracketed bar over a wedge and a stroke as in minb (coded N36 with N21, approx), here read as the canal sign mr, with a seated man, ·f and the dashes: mryw 'those who love', partisans, of mri 'love' (?); Maspero has no entry for the group.",
    "mniw·f is the same bracketed bar over a wedge and a stroke as in minb (coded N36 with N21, approx), read mn here as there, with a seated man, ·f and the dashes: mniw 'herdsman', here plural, 'his herdsmen' (?), the men who kept the herds that Sinuhe carries off next. Maspero has no entry for the group; if the sign is after all the canal mr, mryw·f 'those who love him' is the alternative (?).")

# =====================================================================================================
# MAJOR: i (and l / n) wording that echoes remembered modern English; rebuilt from the grammar
# U6 'for fear of being matched': the infinitive has ·f as subject and sw as object (active), not a passive.
put(6, 'i', 'and does a champion bull love to turn back (?) for fear of being matched (?)?',
    'and does a champion bull love to turn back (?) for fear that another should weigh himself against him (?)?')
sub(6, 'n', "the infinitive with ·f as its subject and sw as its object, 'that one should weigh himself against him' (?).",
    "the infinitive with ·f as its subject and sw as its object, 'his weighing himself against him', that another should match the champion (?).")
# U12 'gave my dagger free play'
put(12, 'l', 'gave · I · free-play (?) · to · my-dagger', 'gave · I · loosening (?) · to · my-dagger')
put(12, 'i', 'I gave my dagger free play (?),', 'I loosened (?) my dagger,')
sub(12, 'n', "the infinitive as a noun, 'loosening, free play' (?), that is, he made the blade slide freely.",
    "the infinitive as a noun, 'loosening' (?): rdi sš n 'give loosening to', he made the blade come freely out of its sheath.")
gloss(word(12, 'sš'), 0,
      "to loosen, open, free (verb; here the infinitive as a noun, 'loosening, free play' (?); Maspero 'déployer, dégager, ouvrir')",
      "to loosen, open, free (verb; here the infinitive as a noun, 'loosening' (?); Maspero 'déployer, dégager, ouvrir')")
# U45 'but I give bread to my neighbour' (also: l has 'a-neighbour', no 'my' in the Egyptian)
put(45, 'i', 'A wanderer (?) wanders off because of hunger, but I give bread to my neighbour.',
    'A wanderer (?) wanders off because of hunger, while I give bread to a neighbour.')

# =====================================================================================================
# MINOR: sign roles / tr
# S29 (folded cloth) is s, never z: only the bolt O34 keeps tr z (house rule; sinuhe-01..03 have S29 tr s throughout)
role(word(10, 'sḏr·n·i'), 0, 'S29', 'phon', 's', 'z')
role(word(10, 'qꜣs·n·i'), 2, 'S29', 'phon', 's', 'z')
role(word(23, 'nswt'), 1, 'S29', 'phon', 's', 'z')
role(word(25, 'swꜣ'), 0, 'S29', 'phon', 's', 'z')
sub(10, 'n', "sḏr·n·i is the bolt s, a dark bundle", "sḏr·n·i is the folded cloth s (S29), a dark bundle")
sub(25, 'n', "swꜣ 'pass' is the bolt s, the lasso", "swꜣ 'pass' is the folded cloth s (S29), the lasso")
# the bolt O34 keeps tr z (house rule) also as a complement
role(word(26, 'sp'), 0, 'O34', 'comp', 'z', 's')
# U0 nḥmn: the forearm is not in the reading; it is the classifier of nḥm, as in the last part's nḥm·n·i (D36 det)
role(word(0, 'nḥmn'), 3, 'D36', 'det', '', 'ꜥ')
sub(0, 'n', "nḥmn is n, the bowl N41 (ḥm) with m, ꜥ and n: the particle or oath of the part before last, 'surely' (?), Maspero 'sorte de juron'; there it had a w where this spelling has m.",
    "nḥmn is n, the bowl N41 (ḥm) with m, an arm and n: the particle or oath of the part before last, 'surely' (?), Maspero 'sorte de juron' (he takes the group as nḥm 'take away' in the past, nahmouné). There it was written with w and ꜥ, which were not read; here it has the spelling of the verb nḥm in the last part (nḥm·n·i), and the arm is its classifier.")
# U42 th: the sign is O4 (h); the verb 'transgress, go astray' is th (Ani lemma th), so the reading follows the sign
w = word(42, 'tḥ·n·f'); reread(w, 'th·n·f'); lemma(w, 0, 'tḥ', 'th')
sub(42, 'n', "tḥ·n·f 'he had strayed' is t, the square spiral O4 (h), two kinds of legs, n and ·f: tḥ 'go astray, transgress', Maspero 'passer, transgresser, violer'.",
    "th·n·f 'he had strayed' is t, the square spiral O4 (h), two kinds of legs, n and ·f: th 'go astray, transgress' (with h, as the sign gives; Maspero tahaou), Maspero 'passer, transgresser, violer'.")
put(42, 'l', 'so · acts (?) · the-god · to · be-gracious · to · one-he-had-found-fault-with (?) · against-him · had-strayed-he · to · another · land',
    'so · acts (?) · the-god · to · be-gracious · to · one-whom-had-raised-he (?) · against-him · had-strayed-he · to · another · land')
sub(42, 'n', "the t may be the ending of the form sḏm·t·f or a spelling (?);",
    "the t is not explained (?): a spelling, or the infinitive, 'the god's acting (is) to be gracious' (the sḏmt·f, which has a t, stands after prepositions and the negation n, not after ḫr);")

# =====================================================================================================
# MINOR: lemma keys (one lemma per meaning)
# U1 the bull: own key ngꜣw (the n not written), apart from gꜣw (Gau / half 2's 'lack')
w = word(1, 'gꜣw'); lemma(w, 0, 'gꜣw', 'ngꜣw')
gloss(w, 0, "a bull, perhaps the long-horned bull (?) (noun m.; written with the bull classifier; a second word of the same spelling as the place name; perhaps for ngꜣw 'long-horned cattle', its n not written; no entry in Maspero) (?)",
      "long-horned bull (?) (noun m.; written here gꜣw, its n not written, with the bull classifier; no entry in Maspero) (?)")

# =====================================================================================================
# MINOR: grammar labels
# U9 rḫ: a sḏm·f must have its subject written; with none, the stative or a participle
sub(9, 'n', "rḫ 'knows' is r, ḫ (a dark disc) and a roll, the sḏm·f with the god of the question before as its unwritten subject (or a participle, 'one who knows') (?).",
    "rḫ 'knows' is r, ḫ (a dark disc) and a roll. No subject is written, so it is not a sḏm·f (which must have one): it is taken as the stative, 'he knows', its subject the god of the question before, or as a participle, 'one who knows' (?).")
# U22 ꜥḥꜣ: a plain active participle, 'who fights'; 'who will fight' would want the sḏm·ty·fy
put(22, 'l', 'said · they · is-it · that · there-is · another · strong-one · who-will-fight · against-him',
    'said · they · is-it · that · there-is · another · strong-one · who-fights · against-him')
put(22, 'i', "They said, 'Is there another strong man who could fight against him?'",
    "They said, 'Is there another strong man who fights against him?'")
sub(22, 'n', "ꜥḥꜣ r·f 'who will fight against him': ꜥḥꜣ (the shield and arm, approx D34, with the man with a stick) is taken as a participle describing nḫt,",
    "ꜥḥꜣ r·f 'who fights against him': ꜥḥꜣ (the shield and arm, approx D34, with the man with a stick) is taken as the active participle describing nḫt (a future 'who will fight' would want the ending of the sḏm·ty·fy, which is not written),")
gloss(word(22, 'ꜥḥꜣ'), 0, "to fight (verb; here the participle, 'who will fight')",
      "to fight (verb; here the active participle, 'who fights')")
# U30 noun + stative with no iw after the main clause: a clause of circumstance
put(30, 'i', 'I shot him; my arrow stuck fast in his neck.', 'I shot him, my arrow fixed fast in his neck.')
sub(30, 'n', "the stative of mn 'remain, stay', Maspero 'être stable, demeurer'.",
    "the stative of mn 'remain, stay', Maspero 'être stable, demeurer'; a noun with a stative after the main clause, with no iw, is a clause of circumstance: 'my arrow (being) fixed in his neck'.")
# U19 'for him' -> n·i is 'for me'; the sḏm·f of a scene
sub(19, 'n', "A sḏm·f: the hearts were hot with fear for him. n·i 'for me'.",
    "A sḏm·f, of the scene as the fight begins: the hearts were hot with fear for Sinuhe. n·i 'for me'.")

# =====================================================================================================
# MINOR: uncertain readings marked (?); i against l
put(20, 'l', 'women · men · were · crying-out', 'women · men · were · crying-out (?)')
put(20, 'i', 'women and men were crying out;', 'women and men were crying out (?);')
put(2, 'i', 'Is a humble man ever loved who has been appointed (?) a chief (?)?',
    'Is there a humble man who is loved, appointed (?) as a chief (?)?')
put(24, 'i', 'Now after I had made him bring out (?) his weapons,', 'Now after I had made his weapons go out (?),')
put(44, 'i', 'A fugitive flees because of (?) his surroundings, but there are those who speak for me (?) in the Residence.',
    'A fugitive flees because of (?) his surroundings, while my witnesses (?) are in the Residence.')

# MINOR: notes
sub(23, 'n', "a tall round-topped shield (approx O26) and a stroke, ·f, as in the last part.",
    "a tall round-topped shield (approx O26) and a stroke, ·f, as in the part before last.")

# MINOR (say): classroom rule, e between consonants; as the published parts (ḥḏ·n hedjen, spr·i seperi, msyt mesit)
say(word(14, 'ḥḏ·n'), 'heden', 'hedjen')
say(word(12, 'bꜣgsw·i'), 'bagsui', 'bagesui')
say(word(24, 'spr·n·i'), 'spereni', 'sepereni')
say(word(44, 'mtrw·i'), 'metrui', 'meterui')
say(word(46, 'ḥꜣyt'), 'hayt', 'hait')
say(word(15, 'gswy·s'), 'gesuis', 'geswis')

# =====================================================================================================
# STYLE: i brought back to l
put(4, 'i', 'And what could settle a dispute (?)?', 'What (?), moreover (?), settles a dispute (?)?')
put(31, 'i', 'He cried out and fell forward on his nose.', 'He cried out and fell on his nose.')
put(33, 'i', 'I raised a cry of victory over his back,', 'I uttered a war-cry over his back,')
put(34, 'i', 'while every Asiatic was roaring.', 'while every Asiatic was shouting.')

after = [g['sign'] for s in S for w in s['words'] for g in w['glyphs']]
assert after == before
assert S[47:] == others
json.dump(u, open(P, 'w'), ensure_ascii=False, indent=1)
print('pass 1 (a) edits applied to units 0-46; signs unchanged:', len(after))
