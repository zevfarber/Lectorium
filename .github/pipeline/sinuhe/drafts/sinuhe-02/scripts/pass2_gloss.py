"""Reviewer pass 2: gloss.json checked entry by entry against units.json and corrected.
Result: exactly one entry per morph lemma of units.json that is not in known-lemmas.json, plus "__broaden__"
(old known entry whole + " · " + the new sense) for every known lemma whose entry does not cover this part's use."""
import json
D = '/home/user/Lectorium/.github/pipeline/sinuhe/drafts/sinuhe-02/'
u = json.load(open(D + 'units.json'))
known = json.load(open(D + 'known-lemmas.json'))
old = json.load(open(D + 'gloss.json'))
used = list(dict.fromkeys(m['lemma'] for s in u['sentences'] for w in s['words'] for m in w['morph']))

FIX = {
 # --- wrong meaning / form (see review.md, Pass 2)
 'wfꜣ': "wfꜣ — to consent, agree (?) (verb; Maspero 'consentir, approuver')",
 'ṯs': "ṯs — to tie, raise, lift up (verb); of troops, to marshal, draw up (?) · a second word of the same spelling: saying, utterance (noun m.)",
 'ẖr': "ẖr — under; with, in the presence of (preposition) · ẖr-ḥꜣt 'before, in front of' (compound preposition, with ḥꜣt 'front')",
 'qdm': "qdm — Qedem (name of a land; Maspero's Qâdoumâ, the land where Sinuhe took refuge)",
 'pf': "pf — that (masculine demonstrative, after its noun; fem. tf)",
 'fḫ': "fḫ — to loosen, release; to leave, set out (verb; with r, to depart from (?))",
 'ḏꜣw': "ḏꜣw — raiders, plunderers (?) (noun m. pl.; in Maspero's collective rꜣ-ḏꜣw, his razaouou 'pillards')",
 'mꜣꜣ': "mꜣꜣ — to see, look at (verb)",
 'wḥm': "wḥm — to repeat; to report (verb; wḥm ꜥ 'repeat the arm', strike a second blow)",
 'ṯnw': "ṯnw — Tjenu (?) (name of a land in Syria-Palestine; ṯnw ḥryt 'Upper Tjenu'; Maspero's Tonou; perhaps the land elsewhere called Retenu, Rṯnw (?))",
 'mꜥṯn': "mꜥṯn — chief, sheikh (?) (noun m.; Maspero's maâtonou 'cheikh, chef de clan')",
 'ḥwrw': "ḥwrw — wretch, a poor or base man (noun m.)",
 'hꜣi': "hꜣi — to go down, descend (verb; also of going down against an enemy; infinitive hꜣt)",
 'bꜣw': "bꜣw — might, power (noun m., plural in form; written with the ba-birds, related to bꜣ 'ba')",
 'km-wr': "km-wr — Kem-ur ('the Great Black'; name of a lake or water, which Maspero puts in the Wadi Tumilat)",
 'ꜣb': "ꜣb — to rush at, attack (?) (verb; infinitive ꜣbt; Maspero's abouît 's'élancer sur, assaillir')",
 'mwt': "mwt — death (noun; the infinitive of mwt 'die', used as a noun)",
 # --- precision, house style, lines unpinned
 'ḫm': "ḫm — to be parched, burnt (?) (verb; Maspero 'brûler, se dessécher') · a second word of the same spelling: not to know, be ignorant of (verb; m ḫmt·f 'without his knowing', without him)",
 'pꜣ': "pꜣ — to have done once, formerly (verb, followed by an infinitive) (?) · also this, that (demonstrative)",
 'ḫdi': "ḫdi — to sail downstream, go north (verb; infinitive ḫd; m ḫd 'going north')",
 'ḥryt': "ḥryt — Herit (?) (name of a goddess, lady of the Red Mountain; 'she who is above' (?); Maspero's Harouît)",
 'iꜣkw': "iꜣkw — Iaku (?) (name of a place; Maspero's Iaoukou, 'the land of the quarryman', the Gebel Ahmar in his view; the second sign is uncertain)",
 'ptn': "ptn — Peten (name of a place; Maspero's Pouteni, perhaps the district of Belbeis (?))",
 'inb': "inb — wall (noun m.; plural inbw; inbw ḥqꜣ 'the Walls of the Ruler', the forts of the eastern border)",
 'tf': "tf — a group printed tf, which Maspero takes as a scribe's slip for a pronoun (his n tw·f m ẖt·i 'it was not in my body') (?)",
 'sḫmt': "sḫmt — Sekhmet (name of a goddess, the lioness who sends plague; 'the Powerful One')",
 'kmt': "kmt — Egypt (name of the land, f.; 'the Black Land')",
 'rꜣ': "rꜣ — mouth; speech, language (noun m.) · in Maspero's collective names rꜣ-pḏtyw, rꜣ-ḏꜣw (?)",
 'wḏꜣ': "wḏꜣ — to proceed, go, set out (verb; wḏꜣ r ꜣḫt 'go to the horizon', said of a king's death)",
 'ḫsf': "ḫsf — to drive back, repel (verb; participle ḫsfw 'one who drives back')",
 'ḥs': "ḥs — to go, make one's way (to) (?) (verb; Maspero 'se rendre à')",
 'ꜥḥꜣw': "ꜥḥꜣw — missile, arrow (?) (noun m.; Maspero 'arme de jet, flèche, javeline')",
 'sꜣꜣt': "sꜣꜣt — wisdom, understanding (noun f.; nb sꜣꜣt 'lord of wisdom')",
 'ntf': "ntf — he, it is he (3rd masc. sg. independent pronoun; ntf + participle 'it is he who …')",
 'iꜥi': "iꜥi — to wash (verb; iꜥ ḥr 'wash the face', which Maspero takes as 'châtier, punir' (?))",
 'rwi': "rwi — to go away, escape (verb; Maspero 'écarter, repousser')",
 'swnw': "swnw — Sunu (?) (name of a place; Maspero's Souânou (?), a district of southern Syria in his view)",
 'išst': "išst — what? (interrogative pronoun; išst pw 'what is it?')",
 'nḫt': "nḫt — strong (adjective); a strong one, champion (noun m.)",
 'ꜥmw-nnši': "ꜥmw-nnši — Amunenshi (personal name; a ruler in Upper Tjenu; Maspero's Ammouîanashi)",
 'ḫrwy': "ḫrwy — enemy (noun m.; plural ḫrwyw; Maspero 'les tombants, les ennemis')",
 'ḥꜣ': "ḥꜣ — behind, around (preposition; Maspero 'derrière')",
 'pḥwy': "pḥwy — hind part, rear, end (noun m., dual in form; Maspero 'la partie postérieure, le but')",
}

BROADEN = {
 # kept from the glosser, rewritten where wrong or pinned
 'gs': " · half (noun m.; rnpt gs 'a year and a half')",
 'grt': " · indeed (after a sentence with pw)",
 'ꜥḥꜥ': " · ꜥḥꜥ·n 'then' (the sḏm·n·f of ꜥḥꜥ, opening a clause of narrative) · to stand firm (ꜥḥꜥ ib 'firm of heart')",
 'm': " · a second word of the same spelling: what? (interrogative pronoun; mi m 'like what?', how?; ḥr-m 'why?')",
 'ḥr': " · on account of, because of (ḥr·s 'because of it')",
 'tp': " · on top of, upon (preposition; 'head' used as 'on')",
 'r': " · from, away from (after a verb of leaving) (?) · than, more than (in comparisons)",
 'sš': " · with the walking legs, to pass, go by (Maspero 'passer')",
 'ḫrw': " · sound (of animals)",
 # added in pass 2: known entries that do not cover this part's use
 'nmi': " · a second word of the same spelling: loud, strong (of the voice) (?) (adjective; Maspero 'fort, puissant')",
 'dmi': " · a second word of the same spelling: to touch, reach (verb)",
 'snḏ': " · fear (noun m.; m snḏ 'for fear')",
 'nn': " · a second word of the same spelling: this (demonstrative pronoun, standing alone)",
 'sꜣ': " · a second word of the same spelling: back (noun m.; rdi sꜣ 'give the back', turn to flee)",
 'ḥry': " · upper (of a land or region)",
 'iw': " · the particle iw also opens a clause of circumstance ('while …')",
 'sḏm·n·f': " · after the negation n (n sḏm·n·f), the general present: 'he does not …, he cannot …'",
}

new = {}
for L in used:
    if L in known:
        continue
    new[L] = FIX.get(L, old.get(L))
    assert new[L] and new[L].startswith(L + ' — '), L
new['__broaden__'] = {L: known[L] + add for L, add in BROADEN.items()}
assert all(L in known for L in new['__broaden__'])
assert set(k for k in new if k != '__broaden__') == set(L for L in used if L not in known)
assert all(L in old or L in ('',) for L in FIX), [L for L in FIX if L not in old]
json.dump(new, open(D + 'gloss.json', 'w'), ensure_ascii=False, indent=1)
print('entries', len(new) - 1, 'broaden', len(new['__broaden__']), 'fixed', len(FIX))
