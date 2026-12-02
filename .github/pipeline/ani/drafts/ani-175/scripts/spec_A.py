# spec_A.py — Spell 175, first part: words w0..w162 (Plate 29, lines 1-14; Budge pp. 184-186)
# A word spec is (index, reading, say, roles, morph[, extras]); roles p/c/d/l/s/n with ':tr'; morph 'lemma:glyph-range'.

M = ('m', 'em', 'p:m', 'm:0')
N = ('n', 'en', 'p:n', 'ny:0')                                   # genitive n 'of'
NP = ('n', 'en', 'p:n', 'n:0')                                   # the preposition n 'to, for'
NEG = ('n', 'en', 'p:n c:n', 'n:0-1')                             # D35 N35, the negative
R = ('r', 'er', 'p:r', 'r:0')
IW = ('iw', 'iu', 'p:i p:w', 'iw:0-1')                            # M17 G43
INK = ('ink', 'inek', 'p:in p:k d', 'ink:0-2')                    # W24 V31 A1
DD = ('ḏd', 'djed', 'p:ḏ p:d', 'ḏd:0-1')                          # I10 D46
IN = ('in', 'in', 'p:i p:n', 'in:0-1')                            # M17 N35
WSIR = ('wsir', 'Osiris', 'p:ir p:ws d', 'wsir:0-2')              # D4 Q1 A40
ANY = ('ꜣny', 'Ani', 'p:ꜣ p:n d p:i p:i d', 'ꜣny:0-5')            # G1 N35 Z2 M17 M17 A1
MAAKHRW = ('mꜣꜥ-ḫrw', 'maa-kheru', 'p:mꜣꜥ l:ḫrw', 'mꜣꜥ-ḫrw:0-1')  # Aa11 P8
I = ('i', 'i', 'p:i d', 'i:0-1')                                  # M17 A2
DHWTY = ('ḏḥwty', 'Thoth', 'l:ḏḥwty c:t c:y', 'ḏḥwty:0-2')        # G26 X1 Z4
TM = ('tm', 'Atum', 'c:t p:tm d', 'itm:0-2')                      # X1 U15 A40
ISST = ('išst', 'ishset', 'p:i p:šs c:z p:t d', 'išst:0-4')       # M17 V6 O34 X1 A2
PW = ('pw', 'pu', 'p:p p:w', 'pw:0-1')                            # Q3 G43
ST = ('st', 'set', 'p:z p:t', 'st:0-1')                           # O34 X1, the dependent pronoun
IRNSN = ('ir·n·sn', 'irensen', 'p:ir p:n s:·z s:n d', 'ir:0 sḏm·n·f:1 ·sn:2-4')          # D4 N35 O34 N35 Z2
IRWNSN = ('ir·n·sn', 'irensen', 'p:ir p:w p:n s:·z s:n d', 'ir:0-1 sḏm·n·f:2 ·sn:3-5')   # D4 G43 N35 O34 N35 Z2
QMANSN = ('qmꜣ·n·sn', 'qemaensen', 'c:q c:ꜣ p:qmꜣ c:m d d p:n s:·z s:n d', 'qmꜣ:0-5 sḏm·n·f:6 ·sn:7-9')
ISFT = ('isft', 'isefet', 'p:i p:s p:f p:t d d', 'isft:0-5')      # M17 S29 I9 X1 G37 Z1
GRT = ('grt', 'geret', 'p:g p:r p:t', 'gr:0-2')                   # W11 D21 X1
AA = ('ꜥꜣ', 'aa', 'p:ꜥꜣ c:ꜥ d', 'ꜥꜣ:0-2')                          # O29 U15 Y1
HD = ('ḥḏ', 'hedj', 'p:ḥḏ c:ḏ d d', 'ḥḏ:0-3')                      # T3 I10 Z9 G37
WD = ('wḏ', 'wedj', 'p:f p:wḏ d', 'wḏ:0-2')                         # I9 V25 Z4
SPSN = ('sp sn', 'sep sen', 'l:sp n:sn', 'sp:0 sn:1')             # O50 Z4A
NFW = ('nfw', 'nefu', 'l:nfw c:w d', 'nfw:0-2')                   # P5 G43 Z1
MW = ('mw', 'mu', 'l:mw', 'mw:0')                                 # N35A
IMS = ('im·s', 'imes', 'p:i p:m s:·z', 'm:0-1 ·s:2')              # M17 G17 O34
HTP = ('ḥtp', 'hetep', 'l:ḥtp c:t c:p', 'ḥtp:0-2')                # R4 X1 Q3
IB = ('ib', 'ib', 'l:ib', 'ib:0')                                 # F34

HINTS = {
 'išst': "what? (interrogative pronoun; išst pw 'what is it?'; written i-šs-s-t, the looped cord šs with the bolt as complement, and the man with hand to mouth as classifier; Budge: àśset, 'what')",
 'ḫrwyw': "war, battle, the uproar of fighting (noun; written with the oar ḫrw (the sign of ḫrw 'voice, noise'), w, two reeds y, w, a low flat sign and plural strokes; Budge: χeruiu, 'battle')",
 'nḏs': "small, weak; a humble man, a commoner (adjective and noun; written n-ḏ-s with the small bird as classifier; Budge: net'es, 'the weak')",
 'wḫd': "to endure, bear, suffer; to put up with, tolerate (verb; written w-ḫ-d with the pustule as the classifier of pain; Budge: uχet, uχeṭ, 'enraged', 'suffer')",
 'sḥwꜥ': "to shorten, cut short (verb; causative of ḥwꜥ 'be short'; written s-ḥ-w-ꜥ with the small bird as classifier; Budge: seḥu, 'confuse')",
 'msṯi': "palette, the scribe's writing board (?) (noun; written m-s-ṯ-i with a sign like the scribe's outfit as classifier; reading and sense rest on Budge; Budge: mesθà, 'pallet')",
 'ps': "ink-pot, the scribe's water-pot (?) (noun; written p-s with a pot as classifier; reading and sense rest on Budge; Budge: pes, 'ink-jar')",
 'nḏmmyt': "love-making, sexual pleasure (noun f.; from nḏm 'sweet, pleasant'; written nḏm-m-m-y-t with a classifier Budge's type does not make clear; Budge: net'emmit, 'love joys')",
 'gꜣw': "lack, want, need; narrowness (noun; written g-ꜣ-w with the small bird of what is bad or little and plural strokes; Budge: ḳau, 'the things which pain')",
}

BROADEN = {
 'sšd': "also perhaps to stir up, raise (strife) (?) (verb; sense doubtful: sšd·n·sn ḫnnw 'they have stirred up strife'; Budge: seśeṭu, 'supported')",
 'sꜣwt': "also restraint, a holding back (?) (noun f., written with the herdsman sign sꜣw and an arm sign as classifier, plural sꜣwtw; qmꜣ·n·sn sꜣwtw 'they have created restraints (?)'; Budge: sautu, 'troubles')",
 'mḏ': "a second word (?): to be deep (verb; stative mḏ·ṯi 'it is deep'; written with a cobra joined to an arch-like sign, the m not written; reading rests on Budge; Budge: met', 'deep')",
 'kkw': "also to be dark (verb; stative kkw·ṯi 'it is dark', written k-k-w with a t that is not read, and the sky with a star as classifier; Budge: kektu, 'darkened')",
 'ḥḥ': "also to be endless, without bound (?) (verb; stative ḥḥ·ṯi 'it is endless (?)', written ḥ-ḥ with the walking legs; sense doubtful, perhaps rather ḥḥi 'seek'; Budge: ḥeḥ, 'remote')",
 'isw': "a second word of the same spelling: exchange, payment, what is given in return (noun; m isw 'in exchange for, in place of'; written i-is-s-w with a roll or tied bundle as classifier; Budge: àsui, 'the place of')",
 'nw': "a third word (?) of the spelling nw, 'to be' (?), a sense taken only from the context and from Budge (n nw·i m-m 'I am not among'; written with an unidentified sign, w and the seated man; reading and sense doubtful; Budge: nu-à, 'am I')",
}

UNITS = [
# 0  w0-w5  title of Spell 175
{'p': True,
 'l': "spell · of · not · dying · again(?)",
 'i': "Spell for not dying a second time (?).",
 'n': "The papyrus writes the title, with ḏd in that follows, in red. rꜣ 'spell' is the mouth with a stroke, as in every chapter title, and n is the genitive. tm is t, the sledge-like sign tm (coded U15, as the house codes it) and the owl m as complement, with a tall upright roll as classifier: the negative verb tm 'not to do', which takes the verb it denies after it. mt is the owl m and t, then a kneeling man with a hand at his head (coded A14, approximate; A13 is possible), the classifier of death and enemies: mwt 'die', written without its w, here the negatival complement, the form a verb takes after tm: 'not dying'. m nm 'again, a second time' is m and then a slanting tapering rod (coded T34, the butcher's knife nm, approximate) with m as complement and the roll: 'a second time' is Budge's sense, taken with a query as in Spell 18 (this nm is not the interrogative 'who?'). The 'second death' is the final destruction of the dead, which this spell wards off; the spell itself is a talk between the dead man and the gods, first Thoth and then the creator Atum.",
 'words': [
  (0, 'rꜣ', 'ra', 'l:rꜣ d', 'rꜣ:0-1'),
  (1,) + N,
  (2, 'tm', 'tem', 'c:t p:tm c:m d', 'tm:0-3'),
  (3, 'mt', 'met', 'p:m p:t d', 'mwt:0-2'),
  (4,) + M,
  (5, 'nm', 'nem', 'p:nm c:m d', 'nm:0-2'),
 ]},
# 1  w6-w10  said by the Osiris Ani
{'p': True,
 'l': "said · by · the-Osiris · Ani · true-of-voice",
 'i': "Said by the Osiris Ani, true of voice:",
 'n': "ḏd in 'said by' is in red, the cobra-and-hand ligature (I10 with D46, as the house codes it) and the reed over water n; the name and mꜣꜥ-ḫrw 'true of voice' are in black, the epithet written short with the plinth over the oar and no sickle. Ani's name ends with the kneeling man with a raised hand. The speech that follows is addressed first to Thoth.",
 'words': [
  (6,) + DD,
  (7,) + IN,
  (8,) + WSIR,
  (9,) + ANY,
  (10,) + MAAKHRW,
 ]},
# 2  w11-w19  O Thoth, what is it that has happened?
{'l': "O · Thoth · what · is-it · that-has-happened · it(?) · among · the-children · (of)-Nut",
 'i': "O Thoth, what is it that has happened among the children of Nut?",
 'n': "Ani speaks to Thoth. i 'O' is the reed with the man with hand to mouth as classifier, the vocative. ḏḥwty 'Thoth' is the ibis on its standard (G26), which writes the god's name, with t and two strokes y. išst 'what?' is the reed i, a small loop with crossed tails (the looped cord šs, coded V6, approximate), the bolt s (said s) as complement, t and the man with hand to mouth: the interrogative, and išst pw 'what is it?' opens the question. ḫprt is the scarab ḫpr with r as complement, t and plural strokes: the feminine participle of ḫpr 'come about, happen', 'what has happened'. st is the bolt and t, the dependent pronoun 'it' (or 'them'), apparently taking up the question again; its place here is not clear, and it is left out of the translation. m here is 'among'. msw 'children' is the three fox-skins ms with s as complement, w, a small seated child (A17, approximate), a seated woman and a stroke. nwt 'Nut' is the pot nw, t, the sky sign and a rearing cobra, the classifier of goddesses; Nut is joined to msw directly, with no n. In the myth the children of Nut are Osiris, Isis, Seth and Nephthys; the text does not say which of them, or which of their followers, is meant. The next lines say what they have done.",
 'words': [
  (11,) + I,
  (12,) + DHWTY,
  (13,) + ISST,
  (14,) + PW,
  (15, 'ḫprt', 'kheperet', 'p:ḫpr c:r p:t d', 'ḫpr:0-3'),
  (16,) + ST,
  (17,) + M,
  (18, 'msw', 'mesu', 'p:ms c:s p:w d d d', 'msw:0-5'),
  (19, 'nwt', 'Nut', 'p:nw p:t d d', 'nwt:0-3'),
 ]},
# 3  w20-w26  they have made war, they have stirred up strife, they have done wrong
{'l': "have-made-they · war · (iw) · have-stirred-up(?)-they · strife · have-done-they · wrong",
 'i': "They have made war; they have stirred up (?) strife; they have done wrong;",
 'n': "Three sḏm·n·f verbs, each with ·sn 'they' (the bolt s, water n and plural strokes). ir·n·sn is the eye ir, water n of the sḏm·n·f and ·sn: 'they have made'. ḫrwyw 'war, uproar' is an upright oar (coded P8, approximate), the sign ḫrw 'voice', then w, two reeds y, w, a low flat sign coded U15 (perhaps an arm with a stick, the classifier of force) and plural strokes. iw before the second verb is not translated. sšd·n·sn is a horizontal looped cord (coded V6, approximate) and a flat oblong (coded D46, approximate), the signs of sšd, then the coil w (not read: perhaps an ending, as Budge's seśeṭu has it) and the low sign U15 as classifier, n and ·sn. sšd is a doubtful word in this edition; with ḫnnw 'strife' as its object it is taken here as 'stir up, raise' (?) (Budge: 'supported'). ḫnnw 'strife' is a slanting sign with a loop at its foot (coded F32, approximate) for ḫ, two n, the pot nw, w, U15 and plural strokes. isft 'wrong' is i, s, the horned viper f and t, with the small bird of what is bad and a stroke: the opposite of maat.",
 'words': [
  (20,) + IRNSN,
  (21, 'ḫrwyw', 'kheruyu', 'p:ḫrw c:w p:i p:i p:w d d', 'ḫrwyw:0-6'),
  (22,) + IW,
  (23, 'sšd·n·sn', 'seshedensen', 'p:sš p:d p:w d p:n s:·z s:n d', 'sšd:0-3 sḏm·n·f:4 ·sn:5-7'),
  (24, 'ḫnnw', 'khenenu', 'p:ḫ p:n c:n p:nw c:w d d', 'ḫnnw:0-6'),
  (25,) + IRNSN,
  (26,) + ISFT,
 ]},
# 4  w27-w32  they have created rebels, made slaughter, created restraints
{'l': "have-created-they · rebels · have-made-they · slaughter · have-created-they · restraints(?)",
 'i': "they have created rebels; they have made slaughter; they have created restraints (?).",
 'n': "qmꜣ·n·sn is the hill-slope q (coded N29, approximate), the vulture ꜣ, a hooked throw-stick (coded T14, approximate), the sign qmꜣ, the bevelled m (Aa15) and a clump of plants (coded M15, approximate) with the roll as classifiers, then n and ·sn: 'they have created' (qmꜣ is spelled as in Spell 84). Budge's numeral 5 stands inside the second qmꜣ·n·sn, which keeps line 4. sbiw 'rebels' is s, b, i and w, with a throw-stick (coded T14, approximate) and a kneeling man with his hand at his head (coded A14, approximate) as the classifiers of enemies. šꜥt 'slaughter' is the pool š (coded N37, approximate), the low sign U15 for ꜥ and t, then three tall stems each ending in an oval at the foot (coded P8, approximate: the type does not show what they are), the knife (coded T30, approximate) and U15 over plural strokes as classifiers; the reading rests on š, ꜥ, t and the knife, and on Budge's śāt. sꜣwtw is a wrapped figure with a stick (coded A47, approximate), the herdsman sign sꜣw, with the vulture ꜣ and w as complements, t, the coil w, U15 and plural strokes: taken as the plural of sꜣwt 'guard, custody', here 'restraints' (?), things that hold back; Budge gives 'troubles'. The sense is doubtful.",
 'words': [
  (27,) + QMANSN,
  (28, 'sbiw', 'sebiu', 'p:s p:b p:i p:w d d d', 'sbiw:0-6'),
  (29,) + IRNSN,
  (30, 'šꜥt', 'shat', 'p:š p:ꜥ p:t d d d d d d', 'šꜥt:0-8'),
  (31,) + QMANSN,
  (32, 'sꜣwtw', 'sautu', 'p:sꜣw c:ꜣ c:w p:t p:w d d', 'sꜣwt:0-6'),
 ]},
# 5  w33-w41  they have done great things against the weak
{'l': "(iw) · moreover · have-done-they · great(things) · against · the-weak · in · their-deeds · all",
 'i': "And moreover they have done great things against the weak in all that they do.",
 'n': "iw grt opens the clause: iw is not translated, and grt is the particle 'moreover, now, indeed' (the jar-stand g, coded W11, approximate, r and t), as in the address that other papyri add to Spell 125. ir·n·sn is written here with w after the eye (D4 G43), as in Spell 15: 'they have done'. ꜥꜣ is the column ꜥꜣ (coded O29, approximate) with the low sign U15 for ꜥ as complement and the roll as classifier: 'great', here a noun, 'great things'. ir ꜥꜣ r 'do great things against' is taken as acting with force against the weak; the sense is doubtful. nḏs 'the weak, the small' is water n, the cobra ḏ, the bolt s (said s) and the small bird: the humble man, as against the great. irt·sn 'their deeds' is the eye ir and t with ·sn; Budge restores the bolt s of ·sn in square brackets. nbt 'all' is the basket nb with t, agreeing with the feminine irt. Budge's numeral 6 stands before nbt, which begins line 6.",
 'words': [
  (33,) + IW,
  (34,) + GRT,
  (35,) + IRWNSN,
  (36,) + AA,
  (37,) + R,
  (38, 'nḏs', 'nedjes', 'p:n p:ḏ p:z d', 'nḏs:0-3'),
  (39,) + M,
  (40, 'irt·sn', 'iretsen', 'p:ir p:t s:·z s:n d', 'ir:0-1 ·sn:2-4'),
  (41, 'nbt', 'nebet', 'p:nb p:t', 'nb:0-1'),
 ]},
# 6  w42-w48  grant it then, great Thoth: Atum has commanded it
{'l': "give · then · great-one · Thoth · has-commanded(?) · it · Atum",
 'i': "Grant it, then, great Thoth: Atum has commanded (?) it.",
 'n': "di is a conical loaf on a low flat sign (coded D37, the hand giving, approximate; the type shows no hand): the imperative of rdi 'give', 'grant!' (the classical imperative is imi; di is the later form). ir·k is the reed i, r and ·k: after an imperative, 'then, you'. ꜥꜣ 'great one' is the column and U15 over the roll, as in the line before, here naming Thoth: 'great Thoth' (Budge: 'the might of Thoth'). Who is to be given what is not said; Ani asks Thoth to act on the wrongs he has just listed. The next group is one Budge leaves unread: he prints only dots under it, though his English has 'decreed' here. It is a horned viper (I9, the × of its horns at the left) lying across a stick with a crossbar and an oval loop at its foot (coded V25, approximate), then two strokes. It is coded as the same group is in Spell 1: the stick is the sign wḏ, the viper keeps its value f, and the strokes are a classifier. It is read wḏ 'command', a sḏm·f, and the reading is doubtful: the viper's f is not part of wḏ (it may stand for the cobra ḏ that usually completes wḏ), or the group may be another word. sy is the bolt with two strokes y, the dependent pronoun 'it' (feminine, standing for the thing asked), the object, set before the noun subject tm as a pronoun object must be: 'Atum has commanded (?) it'. tm 'Atum' is t, the sledge-like sign tm (coded U15) and the seated god (Budge: Tmu).",
 'words': [
  (42, 'di', 'di', 'p:di', 'rdi:0'),
  (43, 'ir·k', 'irek', 'p:i p:r s:·k', 'r:0-1 ·k:2'),
  (44,) + AA,
  (45,) + DHWTY,
  (46,) + WD,
  (47, 'sy', 'sy', 'p:z p:y', 'st:0-1'),
  (48,) + TM,
 ]},
# 7  w49-w57  you do not see wrong; shorten their years
{'l': "not · see-you · wrong · not · endure-you · shorten · their-years · bring-near · their-months",
 'i': "You do not look on wrong, you do not endure it: cut short their years, hasten their months,",
 'n': "Ani is still speaking to Thoth. n mꜣꜣ·n·k is the negative n (the arms D35, approximate, with water n), then the eye as classifier, the sickle mꜣ with the vulture ꜣ, n and ·k: n with the sḏm·n·f, which denies in general or present time, 'you do not see, you cannot see' (not 'you have not seen'). n wḫd·k is the negative and the sḏm·f of wḫd 'endure, bear' (n with the sḏm·f is a past in the classical language, 'you did not endure'; beside n mꜣꜣ·n·k it is taken in the same general sense), written w, the placenta ḫ, the lying hand d (coded D46, approximate) and an oval with two knobs, which is the pustule Aa2 as a real sign here, the classifier of pain (not the placeholder for an unknown sign), and ·k: 'you do not endure (it)'. Budge's numeral 7 stands inside wḫd·k, which keeps line 6. sḥwꜥ is s, the wick ḥ, w, the low sign U15 for ꜥ and the small bird: the causative of ḥwꜥ 'be short', 'shorten!', an imperative (Budge reads seḥu and does not show the ꜥ). rnpwt·sn 'their years' is the palm-rib rnp with t, plural strokes and ·sn. stknw is s, t, the basket k, water n and the pot nw with w (n and w complements of nw), with the walking legs and plural strokes: stkn 'bring near', the causative of tkn 'approach', 'make draw near, hasten', taken as a second imperative beside sḥwꜥ; the final w is not explained. ꜣbdw·sn 'their months' is the crescent moon ꜣbd with the hand d as complement, a star and the sun as classifiers and plural strokes, then ·sn. To shorten the years and months of the wrongdoers is to cut their lives short.",
 'words': [
  (49,) + NEG,
  (50, 'mꜣꜣ·n·k', 'maanek', 'd p:mꜣ c:ꜣ p:n s:·k', 'mꜣꜣ:0-2 sḏm·n·f:3 ·k:4'),
  (51,) + ISFT,
  (52,) + NEG,
  (53, 'wḫd·k', 'wekhedek', 'p:w p:ḫ p:d d s:·k', 'wḫd:0-3 ·k:4'),
  (54, 'sḥwꜥ', 'sehua', 'p:s p:ḥ p:w p:ꜥ d', 'sḥwꜥ:0-4'),
  (55, 'rnpwt·sn', 'renputsen', 'l:rnp p:t d s:·z s:n d', 'rnpt:0-2 ·sn:3-5'),
  (56, 'stknw', 'setekenu', 'p:s p:t p:k c:n p:nw c:w d d', 'stkn:0-7'),
  (57, 'ꜣbdw·sn', 'abedusen', 'l:ꜣbd c:d d d d s:·z s:n d', 'ꜣbd:0-4 ·sn:5-7'),
 ]},
# 8  w58-w64  because they have done hidden harm
{'l': "because · have-done-they · harm · hidden · in · what-have-made-you · all",
 'i': "because they have done hidden harm in all that you have made.",
 'n': "ḏr ntt 'because' is a bundle with a hook (coded M36, approximate), the sign ḏr, with r as complement, then water n, t and two strokes: ḏr 'since' with ntt 'that', the conjunction, its second t not written; Budge sets them as one group, kept as one word here. ir·n·sn is written with w as in line 5. ḥḏ 'harm, damage' is the mace ḥḏ (T3) joined to the cobra ḏ as complement, with a small × and the small bird of what is bad as classifiers. imnt 'hidden, secret' is the reed i, the gaming board mn (Y5) with water n as complement, a standing man with an arm raised (coded A26, approximate), t, and the roll with plural strokes: a feminine form of imn 'hide', 'what is hidden', here describing the harm (ḥḏ is masculine, so the agreement is loose). irt·n·k is the eye ir, t, n and ·k: the relative form 'which you have made', the t its feminine ending. nbt 'all' is the basket nb with t under it (Budge reads neb). 'You' is still Thoth, the one addressed.",
 'words': [
  (58, 'ḏr-ntt', 'djer-netet', 'p:ḏr c:r p:n p:t d', 'ḏr:0-1 nty:2-4'),
  (59,) + IRWNSN,
  (60,) + HD,
  (61, 'imnt', 'imenet', 'p:i p:mn c:n d p:t d d', 'imn:0-6'),
  (62,) + M,
  (63, 'irt·n·k', 'iretenek', 'p:ir p:t p:n s:·k', 'ir:0-1 sḏm·n·f:2 ·k:3'),
  (64, 'nbt', 'nebet', 'p:nb p:t', 'nb:0-1'),
 ]},
# 9  w65-w70  I am your palette, Thoth
{'l': "I · your-palette(?) · Thoth · have-brought-I · to-you · your-ink-pot(?)",
 'i': "I am your palette (?), O Thoth; I have brought you your ink-pot (?).",
 'n': "ink 'I' is the independent pronoun, ink X 'I am X'. msṯi·k is the bevelled m (Aa15), the bolt s (said s), a tall loop (the tethering rope ṯ, V13), the reed i, a small notched sign (coded Y3, the scribe's outfit, approximate) as classifier and ·k: Budge reads mesθà, 'your pallet'. The word is not otherwise known in the published parts; 'palette' rests on Budge and the scribe's classifier, and is doubtful. sꜥr·n·i is s, the low sign U15 for ꜥ, r and two strokes, then a sign Budge's type shows as a bar on two knobbed posts with a pendant in the middle, which matches no standard sign (the placeholder Aa2: unidentified), the walking legs, n and ·i: the sḏm·n·f of sꜥr 'make go up, present', 'I have brought up, presented'. The reading rests on s, ꜥ, r, the legs and Budge's se-āri-nà; the unidentified sign stands where the sign of ꜥr 'go up' is expected. n·k 'to you' is the preposition n with ·k. ps·k is p, the bolt s and a pot (coded W10, approximate) as classifier, with ·k: Budge reads pes, 'your ink-jar'; the reading and sense rest on him. A scribe's palette and water-pot are Thoth's tools, and Ani, himself a scribe, offers himself as Thoth's servant.",
 'words': [
  (65,) + INK,
  (66, 'msṯi·k', 'mestjik', 'p:m p:z p:ṯ p:i d s:·k', 'msṯi:0-4 ·k:5'),
  (67,) + DHWTY,
  (68, 'sꜥr·n·i', 'sareni', 'p:s p:ꜥ p:r d d d p:n s:·i', 'sꜥr:0-5 sḏm·n·f:6 ·i:7'),
  (69, 'n·k', 'nek', 'p:n s:·k', 'n:0 ·k:1'),
  (70, 'ps·k', 'pesek', 'p:p p:z d s:·k', 'ps:0-2 ·k:3'),
 ]},
# 10  w71-w81  I am not among those of hidden harm
{'l': "not · am(?)-I · among · those · of · the-harm · hidden-by-them · not · has-been-done · harm · in-me",
 'i': "I am not among those whose harm is hidden; no harm has been done through me.",
 'n': "n is the negative. The next word is an unidentified sign (the placeholder Aa2: Budge's type shows a crook-like curl running into a small notched block crossed by a stick; the adze nw, U19, is possible), w and the seated man ·i. Budge reads nu-à, 'am I', and the sense 'I am not' rests on him and on the m-m 'among' that follows; it may be a writing of a form of 'to be', and is doubtful. Budge's numeral 9 stands inside it, before ·i. m-m 'among' is the owl twice with the low sign U15 for ꜥ, the later spelling with ꜥ, read m-m as in the published parts. nnw 'those' is water n, the adze nw (coded U19, approximate), the pot nw and w: the demonstrative nn, here standing alone as a noun, 'those', with the genitive n: 'those of'. ḥḏ 'harm' is the mace and cobra as in line 8. imnt·sn is imn 'hide' as before, here with t, the man with raised arm, the upright roll and a stroke, then ·sn: the relative form 'which they hide', 'the harm they hide'. n ir·tw ḥḏ is the negative with ir and the tw (t and w) of the passive sḏm·tw·f, with ḥḏ 'harm' as its subject: n with the sḏm·f denies a past act, 'harm has not been done'. im·i 'in me' is m with ·i, written im before the suffix. Ani claims no part in the hidden harm he has just laid at the door of the children of Nut.",
 'words': [
  (71,) + NEG,
  (72, 'nw·i', 'nui', 'p:nw c:w s:·i', 'nw:0-1 ·i:2'),
  (73, 'm-m', 'em-em', 'p:m p:m p:ꜥ', 'm-m:0-2'),
  (74, 'nnw', 'nenu', 'p:n p:nw c:nw c:w', 'nn:0-3'),
  (75,) + N,
  (76,) + HD,
  (77, 'imnt·sn', 'imenetsen', 'p:i p:mn c:n p:t d d d s:·z s:n d', 'imn:0-6 ·sn:7-9'),
  (78,) + NEG,
  (79, 'ir·tw', 'irtu', 'p:ir p:t p:w', 'ir:0 sḏm·tw·f:1-2'),
  (80,) + HD,
  (81, 'im·i', 'imi', 'p:i p:m s:·i', 'm:0-1 ·i:2'),
 ]},
# 11  w82-w86  said by the Osiris Ani (Ani)
{'p': True,
 'l': "said · by · the-Osiris · Ani · (Ani)",
 'i': "Said by the Osiris Ani:",
 'n': "The papyrus writes the name Ani twice, once at the end of line 9 and again at the start of line 10; read it once (Budge's English prints '(sic)'). The doubled word is a slip at the turn of the line, and the second is not translated. ḏd in is in red, the rest in black. Ani now turns from Thoth to Atum.",
 'words': [
  (82,) + DD,
  (83,) + IN,
  (84,) + WSIR,
  (85,) + ANY,
  (86,) + ANY,
 ]},
# 12  w87-w93  O Atum, what is this that I travel to?
{'l': "O · Atum · what · is-it · travel-I · to · it",
 'i': "O Atum, what is this place I am travelling to?",
 'n': "i 'O' and tm 'Atum' as before. išst pw 'what is it?' as in line 2; Budge restores the t of išst in square brackets. šꜣs·i is a pool with plants (coded M8, approximate), the sign šꜣ, with the vulture ꜣ as complement, the bolt s (said s), the walking legs as classifier and ·i: the sḏm·f of šꜣs 'travel, go', 'I travel'. r st 'to it': st is the dependent pronoun, here after the preposition, where the classical language would have the suffix (r·s); it takes up išst, 'what is it that I travel to?'; 'place' in the translation supplies what the next lines describe.",
 'words': [
  (87,) + I,
  (88,) + TM,
  (89,) + ISST,
  (90,) + PW,
  (91, 'šꜣs·i', 'shasi', 'p:šꜣ c:ꜣ p:z d s:·i', 'šꜣs:0-3 ·i:4'),
  (92,) + R,
  (93,) + ST,
 ]},
# 13  w94-w101  it has no water, it has no air
{'l': "(iw) · moreover · without · water · it · without · air · it",
 'i': "It has no water, it has no air;",
 'n': "Ani goes on describing the place. iw grt opens the statement, as in line 5. n mw st: the negative n before a noun is 'without, there being no', and st 'it' is the subject: 'it is without water'. mw 'water' is the three water-lines (N35A), which write the word by themselves. nfw 'air, breath' is the sail (coded P5, approximate; the type shows a post through an oblong) with w as complement and a stroke; the sail writes the word.",
 'words': [
  (94,) + IW,
  (95,) + GRT,
  (96,) + NEG,
  (97,) + MW,
  (98,) + ST,
  (99,) + NEG,
  (100,) + NFW,
  (101,) + ST,
 ]},
# 14  w102-w107  it is deep, dark, endless
{'l': "deep-it-is · (twice) · dark-it-is · (twice) · endless(?)-it-is · (twice)",
 'i': "it is deep (Twice.), it is dark (Twice.), it is endless (?) (Twice.)",
 'n': "Three statives, each with the ending ·ṯi (the tethering rope ṯ and the reed i). ·ṯi is properly the 2nd person ending; the 3rd person feminine is ·ti, with t, but the scribes write the two alike, and here, said of the place Ani is going to, it is taken as the 3rd person feminine 'it is …' (in the next line the same ending is 'you'). Each is followed by sp sn '(Twice.)', the sign that the word is said twice (the threshing floor sp and two strokes). mḏ·ṯi is a cobra joined to an arch with hanging strands, printed as one ligature (the cobra ḏ, I10, over a sign coded S29, approximate), and the roll: Budge reads met', 'deep'. The m is not written and the arch is not read; the reading 'deep' rests on Budge and the cobra ḏ, and is doubtful. kkw·ṯi is k twice, t and w, with the sky with a star hanging below it (coded N2, approximate), the classifier of night: kkw 'darkness', here as a verb, 'it is dark'. The t before w is not part of kkw and is not read (Budge: kektu). ḥḥ·ṯi is the wick ḥ, two strokes, ḥ again and the walking legs: taken with Budge as 'endless, far' (his 'remote'), from ḥḥ 'a million, endlessness'; the classifier of walking may rather point to ḥḥi 'seek', and the sense is doubtful. Budge's numeral 11 stands before the first sp sn. Ani describes the world of the dead as a deep, dark and boundless place.",
 'words': [
  (102, 'mḏ·ṯi', 'medjtji', 'p:ḏ d d s:·ṯ s:i', 'mḏ:0-2 ·ti:3-4'),
  (103,) + SPSN,
  (104, 'kkw·ṯi', 'kekutji', 'p:k p:k p:t p:w d s:·ṯ s:i', 'kkw:0-4 ·ti:5-6'),
  (105,) + SPSN,
  (106, 'ḥḥ·ṯi', 'hehtji', 'p:ḥ d p:ḥ d s:·ṯ s:i', 'ḥḥ:0-3 ·ti:4-5'),
  (107,) + SPSN,
 ]},
# 15  w108-w112  you live in it in contentment
{'p': True,
 'l': "live-you · in-it · in · peace · of-heart",
 'i': "You live in it in contentment.",
 'n': "The papyrus does not mark a change of speaker, but this line reads as Atum's answer to Ani's complaint. ꜥnḫ·ṯi is the ankh sign ꜥnḫ with n and ḫ as complements and the stative ending ·ṯi, here taken as the 2nd person singular, its classical use: 'you live'. im·s 'in it' is m with ·s 'it' (the bolt, said s), written im before the suffix; ·s takes up the feminine place. m ḥtp-ib 'in peace of heart': ḥtp is the loaf on a mat with t and p as complements, ib 'heart' the heart-vase (F34) by itself; Budge spaces them as two groups. ḥtp-ib is contentment, a heart at rest.",
 'words': [
  (108, 'ꜥnḫ·ṯi', 'ankhetji', 'p:ꜥnḫ c:n c:ḫ s:·ṯ s:i', 'ꜥnḫ:0-2 ·ti:3-4'),
  (109,) + IMS,
  (110,) + M,
  (111,) + HTP,
  (112,) + IB,
 ]},
# 16  w113-w119  but love-making is not done in it
{'p': True,
 'l': "not(?) · (iw) · moreover · not · is-done · love-making · in-it",
 'i': "But love-making is not done in it.",
 'n': "Ani again, objecting; the change of speaker is not marked. The line opens with the arms D35 (approximate) alone, a negative n with no water n; with the second negative that follows it makes no sense as a double denial, and it is not translated: it may be a slip or the start of n iw 'is it not …?' (doubtful). iw grt 'moreover, but' as before. n ir·tw is the negative with ir, r as complement and the tw of the passive sḏm·tw·f, nḏmmyt its subject: 'is not done'. n with the sḏm·f is a past in the classical language ('has not been done'); here it says how the place is, and is taken as general. nḏmmyt 'love-making' is the twisted sign nḏm (coded V28, as the house codes it in snḏm), the owl m twice, two reeds y and t, with a low frame on short legs with a curled end as classifier: Budge's type does not make it clear, and it is coded with the placeholder Aa2 (unidentified); it may be a bed. The reading rests on nḏm, m, m, y, t and Budge's net'emmit. im·s 'in it', as before.",
 'words': [
  (113, 'n', 'en', 'p:n', 'n:0'),
  (114,) + IW,
  (115,) + GRT,
  (116,) + NEG,
  (117, 'ir·tw', 'irtu', 'p:ir c:r p:t p:w', 'ir:0-1 sḏm·tw·f:2-3'),
  (118, 'nḏmmyt', 'nedjemmyt', 'p:nḏm c:m p:m p:y c:y p:t d d', 'nḏmmyt:0-7'),
  (119,) + IMS,
 ]},
# 17  w120-w133  I have given glory in place of water, air and love-making
{'p': True,
 'l': "have-given-I · glory · in · exchange-for · water · air · and · love-making · peace · of-heart · in · exchange-for · bread · (and)-beer",
 'i': "I have given glory in place of water, air and love-making, and contentment in place of bread and beer.",
 'n': "Atum answers: the change of speaker is not marked, and is inferred from 'I have given' and from the gifts, which only the creator can make. rdi·n·i is r, the giving sign di (a loaf on a low flat sign, coded D37, approximate), n and ·i: the sḏm·n·f of rdi 'give', 'I have given' (Budge takes it as a wish, 'may there be given to me'; the signs read as a sḏm·n·f). ꜣḫw 'glory' is the crested ibis ꜣḫ with ḫ as complement, the coil w and the roll as classifier: the radiant power of a spirit. m isw 'in exchange for, in place of': isw is the reed, a bundle (coded M40, approximate), the sign is, with s as complement, w, two strokes and the roll (in its second writing a tied bundle, coded V33, approximate, the upright roll and a stroke). mw 'water' and nfw 'air' as in line 10. ḥnꜥ 'and, with' is ḥ, n and U15 for ꜥ. nḏmmyt is written here with the bevelled m twice and the same unidentified classifier (the placeholder Aa2). ḥtp-ib 'contentment' as before. t 'bread' is t with a cup (coded W10, approximate) and a loaf (coded X4, approximate) as classifiers; ḥnqt 'beer' is ḥ, the hill-slope q (N29) and t with the beer jug and plural strokes, the n not written. Budge's numeral 13 stands before ḥnqt. In place of the things of the living the dead receives the power of a spirit and a heart at rest.",
 'words': [
  (120, 'rdi·n·i', 'redieni', 'p:r p:di p:n s:·i', 'rdi:0-1 sḏm·n·f:2 ·i:3'),
  (121, 'ꜣḫw', 'akhu', 'p:ꜣḫ c:ḫ p:w d', 'ꜣḫ:0-3'),
  (122,) + M,
  (123, 'isw', 'isu', 'c:i p:is c:s p:w d d', 'isw:0-5'),
  (124,) + MW,
  (125,) + NFW,
  (126, 'ḥnꜥ', 'hena', 'p:ḥ p:n p:ꜥ', 'ḥnꜥ:0-2'),
  (127, 'nḏmmyt', 'nedjemmyt', 'p:nḏm c:m p:m p:y c:y p:t d d', 'nḏmmyt:0-7'),
  (128,) + HTP,
  (129,) + IB,
  (130,) + M,
  (131, 'isw', 'isu', 'c:i p:is c:s p:w d d d d', 'isw:0-7'),
  (132, 't', 'et', 'p:t d d d', 't:0-3'),
  (133, 'ḥnqt', 'heneqet', 'p:ḥ p:q p:t d d', 'ḥnqt:0-4'),
 ]},
# 18  w134-w136  Atum has commanded it
{'l': "has-commanded(?) · it · Atum",
 'i': "Atum has commanded (?) it.",
 'n': "The same unread group as in line 6 (the horned viper f lying across the stick wḏ, coded V25, approximate, and two strokes; Budge prints dots), read wḏ 'command', a sḏm·f, as there; the viper's f is not part of the reading, which is doubtful. sw is the sedge (coded M23, approximate), the sign sw, with w as complement: the dependent pronoun 'it', the object, before the noun subject tm 'Atum'. Atum seals his own grant by naming himself; the words may also be a narrator's.",
 'words': [
  (134,) + WD,
  (135, 'sw', 'su', 'p:sw c:w', 'sw:0-1'),
  (136,) + TM,
 ]},
# 19  w137-w143  in the sight of your face; I shall not suffer your want
{'l': "in · seeing · your-face · not · moreover · endure-I · your-want",
 'i': "As I look on your face (?), I shall surely not let you suffer want.",
 'n': "m mꜣꜣ ḥr·k 'in seeing your face': mꜣꜣ is the eye and the sickle mꜣ, the infinitive; ḥr·k is the face (D2) with a stroke and ·k. n grt wḫd·i: the negative, the particle grt, and the sḏm·f of wḫd 'endure, tolerate' as in line 6 (w, ḫ, the lying hand d, coded D46, approximate, the pustule Aa2 as a real sign, the roll) with ·i: 'I shall not tolerate'. n with the sḏm·f is a past in the classical language ('I did not tolerate'); the future 'I shall not' would be nn, which later scribes also write as n, and it is taken so here (doubtful). gꜣw·k is the jar-stand g (coded W11, approximate), the vulture ꜣ, w, the small bird and plural strokes, with ·k: 'your want, your lack'. The line is taken as Atum's, promising that Ani will lack nothing; it can also be read as Ani's, 'in seeing your face I shall not suffer lack of you'. Both the speaker and the sense are doubtful.",
 'words': [
  (137,) + M,
  (138, 'mꜣꜣ', 'maa', 'd p:mꜣ', 'mꜣꜣ:0-1'),
  (139, 'ḥr·k', 'herek', 'l:ḥr d s:·k', 'ḥr:0-1 ·k:2'),
  (140,) + NEG,
  (141,) + GRT,
  (142, 'wḫd·i', 'wekhedi', 'p:w p:ḫ p:d d d s:·i', 'wḫd:0-4 ·i:5'),
  (143, 'gꜣw·k', 'gauk', 'p:g p:ꜣ p:w d d s:·k', 'gꜣw:0-4 ·k:5'),
 ]},
# 20  w144-w151  every god has passed on his throne
{'l': "(iw) · god · every · has-sent(?)-he · his-throne · in · the-forefront · (of)-millions",
 'i': "Every god has handed on (?) his throne, at the head of millions (of years).",
 'n': "iw is not translated. nṯr nb 'every god': the flag nṯr with the seated god, then the basket nb, 'every'. hb·n·f is the courtyard h (O4), b and the walking legs, with n of the sḏm·n·f and ·f: taken as hꜣb 'send', written without its ꜣ (the next writing in line 14 has it), 'he has sent', and here, with a throne as object, 'handed on' (?); Budge has 'shall transmit'. The sense is doubtful. nst·f 'his throne' is the seat sign, which Budge's type prints exactly like the hatched jar-stand of grt (coded W11, approximate; the seat Q1 is the sign expected), with t, a building open at its base (coded O1, approximate), a stroke and ·f. Budge's numeral 14 stands before nst·f. m ḫnty 'in the forefront of, at the head of' is the jars in a rack ḫnt (coded W17, approximate), n and t as complements and two strokes y. ḥḥ 'millions' is the kneeling god with raised arms (coded C11, approximate) and strokes; 'of years' is understood. The speaker is taken to be Atum still (not marked); if hb is rightly read 'send', he tells Ani that the gods, too, hand on their thrones.",
 'words': [
  (144,) + IW,
  (145, 'nṯr', 'netjer', 'l:nṯr d', 'nṯr:0-1'),
  (146, 'nb', 'neb', 'p:nb', 'nb:0'),
  (147, 'hb·n·f', 'hebenef', 'p:h p:b d p:n s:·f', 'hꜣb:0-2 sḏm·n·f:3 ·f:4'),
  (148, 'nst·f', 'nesetef', 'l:nst c:t d d s:·f', 'nst:0-3 ·f:4'),
  (149,) + M,
  (150, 'ḫnty', 'khenty', 'p:ḫnt c:n c:t p:y', 'ḫnty:0-3'),
  (151, 'ḥḥ', 'heh', 'l:ḥḥ d d', 'ḥḥ:0-2'),
 ]},
# 21  w152-w156  your throne belongs to your son Horus
{'l': "(iw) · your-throne · for · your-son · Horus",
 'i': "Your throne belongs to your son Horus.",
 'n': "Atum is taken to be still speaking (not marked), and Ani is addressed as Osiris, whose son is Horus. nst·k 'your throne' is written as in the line before, the seat again printed like the jar-stand (coded W11, approximate). n 'for, to' is the preposition: 'X is for Y', 'X belongs to Y'. sꜣ·k 'your son' is the pintail duck sꜣ (coded G39, approximate) with a stroke and ·k. ḥr 'Horus' is the falcon (G5) with the seated god.",
 'words': [
  (152,) + IW,
  (153, 'nst·k', 'nesetek', 'l:nst c:t d s:·k', 'nst:0-2 ·k:3'),
  (154,) + NP,
  (155, 'sꜣ·k', 'sak', 'l:sꜣ d s:·k', 'sꜣ:0-1 ·k:2'),
  (156, 'ḥr', 'Horus', 'l:ḥr d', 'ḥr:0-1'),
 ]},
# 22  w157-w162  Atum has commanded: he shall send the great ones
{'l': "has-commanded(?) · Atum · shall-be · moreover · sends-he · the-great-ones(?)",
 'i': "Atum has commanded (?): it shall indeed be that he sends out (?) the great ones.",
 'n': "wḏ 'has commanded' is the unread group of lines 6 and 13 (the viper f across the stick wḏ, coded V25, approximate, and two strokes; Budge prints dots), read wḏ as there, the viper's f not part of the reading, a doubtful reading; here it has no pronoun object, and the subject tm 'Atum' follows directly. wnn is the hare wn (E34) with n as complement and n again: 'be', which puts the clause after it in the future, 'it shall be that …'. grt as before. hꜣb·f is the courtyard h, the vulture ꜣ, b, the walking legs and ·f: the sḏm·f of hꜣb 'send', 'he sends'; 'he' is taken to be Horus, named just before. wrw 'the great ones' is a standing man with a staff (A21), which writes wr 'great one' (and sr 'official'), the seated god and a stroke (Budge: uru, 'the princely ones'). If hꜣb is 'send', sending out the great ones would be an act of rule; Budge reads 'his career among the princely ones', and the sense is doubtful. The sentence ends here; the next, in line 15, goes on with Horus ruling Ani's throne.",
 'words': [
  (157,) + WD,
  (158,) + TM,
  (159, 'wnn', 'wenen', 'p:wn c:n p:n', 'wnn:0-2'),
  (160,) + GRT,
  (161, 'hꜣb·f', 'habef', 'p:h p:ꜣ p:b d s:·f', 'hꜣb:0-3 ·f:4'),
  (162, 'wrw', 'weru', 'l:wr d d', 'wr:0-2'),
 ]},
]
