#!/usr/bin/env python3
"""Review pass 1 edits to spec078a.py (string replacements; each old string must occur exactly once).
Run from drafts/ani-078-a:
  python3 scripts/edit1.py && python3 scripts/build078a.py scripts/spec078a.py && python3 scripts/check078a.py
Sign codes and their order are never touched: only readings, says, roles' tr labels, lemmas, l, i and n."""
import sys

P = '/home/user/Lectorium/.github/pipeline/ani/drafts/ani-078-a/scripts/spec078a.py'
s = open(P).read()

E = [
# TOP · about: unit 2 has the god told to come to Busiris, not Ani asking to go; "messenger of the gods" is not in this part
("a spell for taking the form of a divine falcon, so that the dead man may go about the world below as a messenger of the gods. In this first part Ani calls on a great god to let him go to Busiris, to make the gods of the Duat fear him and to keep harm from him;",
 "a spell for taking the form of a divine falcon, the form of Horus and of the sun. In this first part Ani calls on a great god to come to Busiris and show him the ways, and asks that the gods of the Duat fear him and that harm be kept from him;"),
# TOP · part: content after the colon, as the earlier multi-part spells (Spell 15)
("\"part\": \"Spell 78 — taking the form of a divine falcon, part 1 of 3 (Plates 25–26)\"",
 "\"part\": \"Spell 78 — taking the form of a divine falcon, part 1 of 3: the plea to the great god, and the spirit made before Isis and Horus (Plates 25–26)\""),
# U6/U17/U25/U32 · ꜥbꜣ·sn: U15 is the arm ꜥ throughout this type (the note says so for ꜥrwt), a complement of ꜥbꜣ, not a classifier
("ABA = 'p:ꜥbꜣ d c:ꜣ d s:·z s:n d'", "ABA = 'p:ꜥbꜣ d c:ꜣ c:ꜥ s:·z s:n d'"),
("(97, 'ꜥbꜣ·sn', 'abasen', 'p:ꜥbꜣ d d s:·z s:n d'", "(97, 'ꜥbꜣ·sn', 'abasen', 'p:ꜥbꜣ d c:ꜥ s:·z s:n d'"),
("the vulture ꜣ and U15, and ·sn 'they'", "the vulture ꜣ and U15 for ꜥ as complements, and ·sn 'they'"),
("the low mound (N29, approximate) and U15, with ·sn;", "the low mound (N29, approximate) and U15 for ꜥ, with ·sn;"),
# HINTS · kfi duplicates the published kfꜣ 'uncover, strip'; sḏmi dropped (U21 now sḏm); worm is fnṯ
(" 'kfi': \"to uncover, strip off (?) (verb; here of weariness; Budge: kef, 'clothe')\",\n", ""),
(" 'sḏmi': \"to make strong, give strength (?) (verb, not otherwise known; Budge: set'ami); perhaps sḏm 'listen'\",\n", ""),
(" 'fnt': \"worm, snake (noun; fntw 'the worms'; Budge: fentu)\",",
 " 'fnṯ': \"worm, snake (noun; fnṯw 'the worms', here written with t; Budge: fentu)\","),
# U3 · sr: the same printed group U15 r Y1a is read sr in Spell 44 with U15 as s
("((17, 0, 3), 'sr', 'ser', 'p:sr c:r d'", "((17, 0, 3), 'sr', 'ser', 'p:s p:r d'"),
("(coded U15, approximate), given here the value sr that Budge's ser needs, with r and Y1a: taken as an imperative",
 "(coded U15, approximate), taken for s as in Spell 44, where the same group with r and Y1a is read sr 'make known': taken here as an imperative"),
# U5/U31 · i: "abroad" is not in the Egyptian; iḫ + sḏm·f is a wish
("'i': \"So set the fear of me abroad, create the dread of me.\"",
 "'i': \"So may you give out the fear of me, may you create the dread of me.\""),
("'i': \"So may he set the fear of me abroad, may he create the dread of me.\"",
 "'i': \"So may he give out the fear of me, may he create the dread of me.\""),
("(26, 'qmꜣ·k', 'qemak'", "(26, 'qmꜣ·k', 'qemaek'"),
("(172, 'qmꜣ·f', 'qemaf'", "(172, 'qmꜣ·f', 'qemaef'"),
# U9 · kf·i filed under the published kfꜣ
("(42, 'kf·i', 'kefi', 'p:k p:f d d s:·i', 'kfi:0-3 ·i:4')", "(42, 'kf·i', 'kefi', 'p:k p:f d d s:·i', 'kfꜣ:0-3 ·i:4')"),
("taken as kfi 'uncover, strip off', the cord perhaps marking cloth (Budge: kef, 'clothe'); doubtful.",
 "taken as the verb 'uncover, strip off' that the published parts file as kfꜣ (kfꜣ·n·i in Spell 125), here with no ꜣ written, the cord perhaps marking cloth (Budge: kef, 'clothe'); doubtful."),
# U10 · say (house nty 'nety')
("(54, 'ntyw', 'netiu'", "(54, 'ntyw', 'netyu'"),
# U11 · relative form after a feminine antecedent
("the relative form of the sḏm·n·f, 'which I have said', after mꜣꜥt;",
 "the relative form of the sḏm·n·f, 'which I have said', after mꜣꜥt (its feminine t, agreeing with mꜣꜥt, is not written);"),
# U13 · say (house rꜣ·k 'raek')
("(76, 'rꜣ·k', 'rak'", "(76, 'rꜣ·k', 'raek'"),
# U14 · irw·k has D21: r is written
("irw·k 'your forms' is the reed, the eye ir, w, the standing mummy (A53, approximate), Y1a, a stroke and ·k: irw 'form, shape', with no r written.",
 "irw·k 'your forms' is the reed, the eye ir with r as complement, w, the standing mummy (A53, approximate), Y1a, a stroke and ·k: irw 'form, shape'."),
# U16 · ḥry is the nisba; l and say
("the-Lord-to-the-Limit · upon · his-seat", "the-Lord-to-the-Limit · who-is-upon · his-seat"),
("(92, 'ḥry', 'heri'", "(92, 'ḥry', 'hery'"),
# U21 · sḏm 'listen to' (s ḏ m written out; n·i the dative that sḏm n takes) instead of an unknown verb sḏmi
("'l': \"make-strong(?)-they · me · against · the-one-who-does · harm-to-me\",\n 'i': \"May they make me strong (?) against him who would do me harm.\",",
 "'l': \"listen-they · to-me · against(?) · the-one-who-does · harm-to-me\",\n 'i': \"May they listen to me against (?) him who would do me harm.\","),
("and ·sn: a verb sḏmi is not otherwise known; Budge renders 'make strong', and it is translated so with a query. The same letters could be sḏm 'hear' written without the ear, 'may they listen to me'.",
 "and ·sn: taken as sḏm 'hear, listen', spelled out with its three consonants and no ear; the two reeds y and the classifiers are not explained. sḏm n 'listen to' gives n·i, the dative 'to me', its use, and the gods who hear speech in line 6 and the god who hears the truth in line 7 point the same way. Budge reads set'ami and renders 'may they make me strong', a verb not otherwise known that would leave n·i without a use; the reading is doubtful."),
("'They' are probably the gods. ḥr 'against' (line 12)", "'They' are probably the gods. ḥr 'against' or 'concerning' (line 12)"),
("'sḏmi:0-6 ·sn:7-9'", "'sḏm:0-6 ·sn:7-9'"),
# U22 · say (house mꜣꜣ·f 'maaef')
("(121, 'mꜣꜣ·f', 'maaf'", "(121, 'mꜣꜣ·f', 'maaef'"),
# U23 · iwt·i: no "sḏm·f with t in wishes" for iwi; say what is known
("iwi 'come', here with t, the form of the sḏm·f this verb takes in wishes (Budge's numeral 13 stands before it).",
 "iwi 'come', here written with t, as its infinitive is; taken as a sḏm·f parallel to šm·i, though the t is not explained (Budge's numeral 13 stands before it)."),
# U25 · ḥr + infinitive is the usual construction
("taken as 'so that' (?), the preposition with the verb after it (Budge: 'that'); doubtful.",
 "taken as 'so that' (?), the preposition with the verb after it (Budge: 'that'); doubtful: ḥr with the infinitive, 'while the gods of the Duat fear me', is also possible."),
# U26 · i: "you give" is not in the Egyptian (it is Budge's "thou hast given")
("'i': \"when they see the feast (?) you give me.\"", "'i': \"when they see your feast (?) for me.\""),
# U28 · irw·i/irw·f have no D21
("are spelled as irw·k in line 8 (Budge's numeral 16", "are spelled as irw·k in line 8 but without r (Budge's numeral 16"),
("(157, 'irw·f', 'iruf'", "(157, 'irw·f', 'iruef'"),
# U34/U39 · l shows the relative form; say (house qmꜣ·n 'qemaen')
("· the-radiance · has-created · Atum · himself", "· the-radiance · (whom)-has-created · Atum · himself"),
("([198, 199], 'qmꜣ·n', 'qeman'", "([198, 199], 'qmꜣ·n', 'qemaen'"),
("the-worms · has-created · the-eye", "the-worms · (which)-has-created · the-eye"),
("([234, 235], 'qmꜣ·n', 'qeman'", "([234, 235], 'qmꜣ·n', 'qemaen'"),
# U35 · i tense against l ("distinguishes · he", a sḏm·f)
("whose faces he has set apart (?) while they are with him.", "whose faces he sets apart (?) while they are with him."),
# U37 · say (house s 'es')
("(219, 's', 'se'", "(219, 's', 'es'"),
# U39 · worm is fnṯ
("(233, 'fntw', 'fenetu', 'p:f p:n p:t p:w d d', 'fnt:0-5')", "(233, 'fnṯw', 'fenetju', 'p:f p:n p:t p:w d d', 'fnṯ:0-5')"),
("fntw 'the worms' is f, n, t, w and wavy worms (coded I14, approximate) over plural strokes: fnt 'worm, snake'.",
 "fnṯw 'the worms' is f, n, t, w and wavy worms (coded I14, approximate) over plural strokes: fnṯ 'worm, snake', written with t for ṯ as in later copies."),
# U40 · the second clause has no negative
("the n of the first clause serves for both, 'Horus had not yet been born'.",
 "no second n is written (Budge supplies '[not]'), and the n of the first clause is taken to serve for both, 'Horus had not yet been born'; doubtful."),
# U41 · srwd is causative; iw·i + verb with ·i not explained
("srwd, the causative 'make firm', here 'I had grown firm' (Budge: 'I had become strong').",
 "srwd, the causative 'make firm', here with no object, taken as 'I had grown firm' (perhaps 'I had made (myself) firm'; Budge: 'I had become strong'). iw·i followed by a verb with its own ·i is not the classical pattern (a stative would be expected); both clauses are taken as past states, after the clause before."),
# U42/U0 · say (house nṯry 'netjery')
("(6, 'nṯry', 'netjeri'", "(6, 'nṯry', 'netjery'"),
("(260, 'nṯry', 'netjeri'", "(260, 'nṯry', 'netjery'"),
# U43 · "He has spoken" is Budge's tense ("He hath spoken"); the next part's reading is not ours to fix here
("the next part begins 'He has spoken to Rwty' (Budge: 'the Double Lion-god').",
 "the next part goes on with what he says to the double lion god (Budge: Rereti (?))."),
("(264, 'bꜣ·f', 'baf'", "(264, 'bꜣ·f', 'baef'"),
]

for old, new in E:
    n = s.count(old)
    if n != 1:
        sys.exit(f'{n} occurrences of: {old[:90]}')
    s = s.replace(old, new)
open(P, 'w').write(s)
print('applied', len(E))
