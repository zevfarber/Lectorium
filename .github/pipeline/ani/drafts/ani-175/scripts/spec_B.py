# spec_B.py — Spell 175, second part: words w163..w347 (Plate 29, lines 15-26; Budge pp. 186-189)
# A word spec is (index, reading, say, roles, morph[, extras]); roles p/c/d/l/s/n with ':tr'; morph 'lemma:glyph-range'.

M = ('m', 'em', 'p:m', 'm:0')
N = ('n', 'en', 'p:n', 'ny:0')                                   # genitive n 'of'
NP = ('n', 'en', 'p:n', 'n:0')                                   # the preposition n 'to, for'
NEG = ('n', 'en', 'p:n c:n', 'n:0-1')                             # D35 N35, the negative
R = ('r', 'er', 'p:r', 'r:0')
IW = ('iw', 'iu', 'p:i p:w', 'iw:0-1')                            # M17 G43
IWF = ('iw·f', 'iuef', 'p:i p:w s:·f', 'iw:0-1 ·f:2')              # M17 G43 I9
GRT = ('grt', 'geret', 'p:g p:r p:t', 'gr:0-2')                   # W11 D21 X1
INK = ('ink', 'inek', 'p:in p:k d', 'ink:0-2')                    # W24 V31 A1
IRNI = ('ir·n·i', 'ireni', 'p:ir p:n s:·i', 'ir:0 sḏm·n·f:1 ·i:2')  # D4 N35 A1
RDINI = ('rdi·n·i', 'redieni', 'p:r p:di p:n s:·i', 'rdi:0-1 sḏm·n·f:2 ·i:3')  # D21 D37 N35 A1
WSIR = ('wsir', 'Osiris', 'p:ir p:ws d', 'wsir:0-2')              # D4 Q1 A40
NTRW = ('nṯrw', 'netjeru', 'l:nṯr d d', 'nṯr:0-2')                # R8 R8 R8
HR = ('ḥr', 'her', 'l:ḥr d', 'ḥr:0-1')                            # D2 Z1
HORUS = ('ḥr', 'Horus', 'l:ḥr d', 'ḥr:0-1')                       # G5 A40
HH = ('ḥḥ', 'heh', 'l:ḥḥ d d', 'ḥḥ:0-2')                          # C11 Z1 Z2
TM = ('tm', 'Atum', 'c:t p:tm d', 'itm:0-2')                      # X1 U15 A40
WD = ('wḏ', 'wedj', 'p:f p:wḏ d', 'wḏ:0-2')                       # I9 V25 Z4, the unread group
IMY = ('imy', 'imy', 'c:i p:im c:m p:y', 'imy:0-3')               # M17 Z11 G17 Z4
WIA = ('wiꜣ', 'wia', 'p:w p:i p:ꜣ d', 'wiꜣ:0-3')                  # G43 M17 G1 P3
TA = ('tꜣ', 'ta', 'l:tꜣ', 'tꜣ:0')                                 # N16
TP = ('tp', 'tep', 'l:tp d', 'tp:0-1')                            # D1 Z1
PW = ('pw', 'pu', 'p:p p:w', 'pw:0-1')                            # Q3 G43
RA = ('rꜥ', 'Ra', 'l:rꜥ d d', 'rꜥ:0-2')                           # N5 Z1 A40
ITFI = ('itf·i', 'itefi', 'p:i p:t p:f d s:·i', 'itf:0-3 ·i:4')   # M17 X1 I9 A1 A1
IRK = ('ir·k', 'irek', 'p:ir s:·k', 'ir:0 ·k:1')                  # D4 V31
NI = ('n·i', 'eni', 'p:n s:·i', 'n:0 ·i:1')                       # N35 A1
SRHF = ('srḫ·f', 'serekhef', 'p:s p:r p:ḫ d s:·f', 'srḫ:0-3 ·f:4')  # S29 D21 Aa1 O33 I9
MN = ('mn', 'men', 'p:mn c:n d', 'mn:0-2')                        # Y5 N35 Y1a
AHAW = ('ꜥḥꜥw', 'ahau', 'p:ꜥḥꜥ c:ꜥ d d', 'ꜥḥꜥw:0-3')               # P6 U15 N5 Z1 (or Z1 N5)

HINTS = {
 'išst': "what? (interrogative pronoun; išst pw 'what is it?'; written i-šs-s-t with the man with hand to mouth as classifier; Budge: àśset, 'what')",
 'iw-nsrt': "Iu-neseret, 'the Island of Flame', a place of fire in the world below (place name; iw 'island' + nsrt 'flame'; written with the island sign, the flames over braziers and the town sign; Budge: Àat-nesert, with a query)",
 'ḥwḥw': "the flood, the endless waters (?) (noun; written ḥ-w-ḥ-w with the water sign; perhaps related to ḥḥ 'endlessness'; Budge: ḥuḥu, 'the watery abyss')",
 'spi': "to remain, be left over (verb); spy, the one who remains, survivor (participle; written with the threshing floor sp and s, p as complements; Budge: sep, 'fate')",
 'ktḫ': "other, another; ktḫw, others (adjective or noun; a later word, written k-t-ḫ-w with the roll; Budge: keteχu, 'other')",
 'srḫ': "serekh, the palace façade that frames the king's Horus name; the throne or palace of Horus (noun m.; written s-r-ḫ with the façade sign; Budge: serex, 'throne')",
 'mrt': "dependants, serfs, the people attached to a household or an estate (noun f., collective; written with the hoe mr, r, t and a man and a woman as classifiers; Budge: mertu, 'friends')",
 'nqꜥ': "to scratch, notch, cut into (verb); nqꜥwt, cuts, incisions (?) (noun f. plural; written n-q-ꜥ-t-w; reading and sense doubtful; Budge: neqātu, 'destruction')",
 'srqt': "Serqet, the scorpion goddess, 'she who lets (the throat) breathe', protector against poison and helper of the dead (god's name; written with the scorpion and the cobra; Budge: Selq)",
}

BROADEN = {
 'iwꜥ': "also to inherit, be heir to (verb; iw·f r iwꜥ nst 'he will inherit the throne')",
 'tni': "a second word of the same spelling: to be distinguished, raised up; to be set apart (verb; stative tni r 'set above, set apart from'; Budge: teni, tennu, 'greater')",
 'mnw': "a second word of the same spelling: monument(s) (noun m.; written mn-n-nw-w with the roll; grg mnw 'found monuments'; Budge: mennu, 'remains')",
 'wꜣḥ': "also to endure, last, remain (verb; wꜣḥ·i tp tꜣ 'may I endure upon earth')",
 'ḥḏ': "also to destroy (ḥḏ irt·n·i nbt 'destroy all that I have made')",
 'gr': "the particle grt also written g-r-y with the roll, without t",
 'mrwt': "also n mrwt, in order that, so that (compound conjunction before a sḏm·f)",
 'snnw': "also as a noun, a second, a fellow, companion (with a suffix, 'his second'; also written with t, snnwt)",
 'qꜣs': "also qꜣsw, bonds, fetters (noun m. plural)",
}

UNITS = [
# 0  w163-w166  he will rule your throne
{'l': "(iw)-he · moreover · rules-he · your-throne",
 'i': "He, moreover, shall rule your throne.",
 'n': "Atum is still speaking (his answer began in the lines before), telling Ani, addressed as Osiris, of his son Horus. iw·f is iw (the reed and the chick) with the horned viper ·f; the subject is repeated after the verb, iw·f … ḥqꜣ·f, and the sḏm·f ḥqꜣ·f is taken as looking forward, 'he shall rule', as the context requires. grt 'moreover' is the jar-stand g (coded W11, approximate), r and t: the particle that marks a new point in the argument. ḥqꜣ·f is the crook ḥqꜣ (S38) with q as complement (the hill-slope, coded N29, approximate) and the roll as classifier, then ·f. nst·k 'your throne': the seat is printed here exactly like the jar-stand of grt (coded W11, approximate; the seat sign Q1 is the sign expected), with t and a building open at the base (coded O1, approximate) as classifier, then the basket ·k.",
 'words': [
  (163,) + IWF,
  (164,) + GRT,
  (165, 'ḥqꜣ·f', 'heqaf', 'p:ḥqꜣ c:q d s:·f', 'ḥqꜣ:0-2 ·f:3'),
  (166, 'nst·k', 'nesetek', 'l:nst c:t d s:·k', 'nst:0-2 ·k:3'),
 ]},
# 1  w167-w172  he will inherit the throne in the Island of Flame
{'l': "(iw)-he · (is)-to · inherit · the-throne · which-is-in · the-Island-of-Flame",
 'i': "He shall be heir to the throne that is in the Island of Flame.",
 'n': "iw·f r + infinitive is the future, 'he is to …'. iwꜥ 'inherit' is a lying young animal (coded E9, approximate), the sign iw, with the coil w and the low tabbed sign U15 for ꜥ (the house coding), and a tied bundle (coded V33, approximate) as classifier; here it is a verb, 'to be heir to'. nst 'throne' as before. imy is the im sign (Z11, crossed planks) with the owl m and two strokes y: 'which is in'. The name is written with the island iw (a rounded oblong with five dots, coded N18, approximate), a stroke and t, then two flames over braziers (coded Q7, approximate; the same fire sign writes nsrt 'flame' in Spell 72) and the crossed circle of a town: iw-nsrt 'the Island of Flame'. The t stands before the flames, not after them, and is taken as the t of nsrt; Budge prints the name with a query (Àat-nesert). The line says Horus will take the throne that stands in this place of fire.",
 'words': [
  (167,) + IWF,
  (168,) + R,
  (169, 'iwꜥ', 'iwa', 'p:iw c:w p:ꜥ d', 'iwꜥ:0-3'),
  (170, 'nst', 'neset', 'l:nst c:t d', 'nst:0-2'),
  (171, 'imy', 'imy', 'p:im c:m p:y', 'imy:0-2'),
  (172, 'iw-nsrt', 'Iu-neseret', 'l:iw d p:t l:nsr d d', 'iw-nsrt:0-5'),
 ]},
# 2  w173-w183  it is decreed that I see his fellow; my face shall see the face of Atum
{'p': True,
 'l': "is-decreed · moreover · have-seen-I(?) · his-second · my-face · (is)-to · see · the-face · of · the-lord · Atum",
 'i': "It is decreed, moreover, that I see his fellow (?): my face shall see the face of the lord Atum.",
 'n': "A change of speaker is not marked. 'The face of the lord Atum' in the third person suggests that the Osiris Ani now speaks, and so it is taken here; but Atum also names himself in the third person earlier in the spell ('Atum has commanded it'), so the speaker is inferred and the line is doubtful. wḏ is the cord wound on a stick (coded V24, approximate), the sign wḏ, with the chick w and the roll; this is not the unread group of the other lines. It is taken as a passive sḏm·f, 'it is decreed'; the w is coded as a complement but may be the ending of the passive (Budge: utu). mꜣꜣ·n·i is the eye and the sickle mꜣ, the vulture ꜣ, water n and the seated man ·i: a sḏm·n·f, which after wḏ is unusual; it is taken loosely as 'that I see'. snnwt·f is the two strokes sn (Z4A), the pot nw, t and ·f: snnw 'second', here a noun, 'his second, his fellow' (Budge: 'his second'); the t is not explained and whose fellow is meant is not clear. ḥr·i 'my face' (face, stroke, seated man; Budge prints hrà-à without his dot under the h). r mꜣꜣ is r with the infinitive, 'is to see'. ḥr n nb tm 'the face of the lord Atum': n is the genitive; nb is the basket; Atum is t, the sledge tm (U15) and the seated god. To see the face of the creator is the hope of the dead.",
 'words': [
  (173, 'wḏ', 'wedj', 'p:wḏ c:w d', 'wḏ:0-2'),
  (174,) + GRT,
  (175, 'mꜣꜣ·n·i', 'maaeni', 'd p:mꜣ c:ꜣ p:n s:·i', 'mꜣꜣ:0-2 sḏm·n·f:3 ·i:4'),
  (176, 'snnwt·f', 'senenutef', 'n:sn p:nw p:t s:·f', 'snnw:0-2 ·f:3'),
  (177, 'ḥr·i', 'heri', 'l:ḥr d s:·i', 'ḥr:0-1 ·i:2'),
  (178,) + R,
  (179, 'mꜣꜣ', 'maa', 'd p:mꜣ', 'mꜣꜣ:0-1'),
  (180,) + HR,
  (181,) + N,
  (182, 'nb', 'neb', 'p:nb', 'nb:0'),
  (183,) + TM,
 ]},
# 3  w184-w188  what is the lifetime?
{'l': "what · is-it · the-lifetime · in · life",
 'i': "What is the length of life?",
 'n': "Ani asks, with the same word he put to Thoth at the start of the spell ('what is it that has happened?'); that he now asks Atum is inferred from Atum's answer in the next line. išst is the reed i, the looped cord šs (coded V6, approximate), the bolt s as complement, t and the man with hand to mouth as classifier: išst 'what?'. pw after it makes the question 'what is it?'. ꜥḥꜥw is the mast ꜥḥꜥ (P6) with the low tabbed sign for ꜥ (U15, the house coding for this shape), the sun as classifier of time and a stroke: 'lifetime, span of life', from ꜥḥꜥ 'stand'. m ꜥnḫ is m and the ankh with n and ḫ as complements: 'in life', 'as a living one'. How long will he live in the world below? Atum answers in the next line.",
 'words': [
  (184, 'išst', 'ishset', 'p:i p:šs c:z p:t d', 'išst:0-4'),
  (185,) + PW,
  (186,) + AHAW,
  (187,) + M,
  (188, 'ꜥnḫ', 'ankh', 'p:ꜥnḫ c:n c:ḫ', 'ꜥnḫ:0-2'),
 ]},
# 4  w189-w197  (decreed:) you shall be for millions of millions
{'p': True,
 'l': "decreed(?) · (iw)-you · (are)-for · millions · of · millions · a-lifetime · of · millions",
 'i': "Decreed (?): You shall be for millions of millions, a lifetime of millions.",
 'n': "Atum answers (inferred: the answer to Ani's question is his). The first group is the one Budge leaves unread (he prints only dots): a horned viper f (I9) joined to an upright stick with a loop at its foot, the sign wḏ (coded V25, approximate), then two strokes, taken as a classifier. As in Spells 1 and 17 it is read, doubtfully, as wḏ 'command, decree': the stick is wḏ and the viper is read f, a sound wḏ does not have; it may stand for the cobra ḏ that usually completes wḏ, or the group may be another word. It seems to bring in Atum's words, as it did before in this spell. iw·k r ḥḥ is iw with ·k (the basket) and r: 'you are for millions', iw with r and a noun, 'you are destined for'. ḥḥ is the god with arms raised (Heh, C11), with a stroke and plural strokes: 'a million', countless time. ḥḥ n ḥḥ 'millions of millions', with the genitive n. ꜥḥꜥw n ḥḥ 'a lifetime of millions' (the mast ꜥḥꜥ, U15 for ꜥ, a stroke and the sun). The dead man is promised life without end.",
 'words': [
  (189,) + WD,
  (190, 'iw·k', 'iuek', 'p:i p:w s:·k', 'iw:0-1 ·k:2'),
  (191,) + R,
  (192,) + HH,
  (193,) + N,
  (194,) + HH,
  (195,) + AHAW,
  (196,) + N,
  (197,) + HH,
 ]},
# 5  w198-w201  I have caused him to send out the great ones
{'l': "(iw) · have-caused-I · sends-he · the-great-ones",
 'i': "I have caused him to send out the great ones (?).",
 'n': "iw rdi·n·i: iw, then r, the hand with a loaf (coded D37, approximate) for di, water n and the seated man: the sḏm·n·f of rdi 'give', and with a sḏm·f after it, 'I have caused that …'. hꜣb·f is the courtyard h (O4), the vulture ꜣ, the leg b, the walking legs as classifier, and ·f: hꜣb 'send', 'he sends'. wrw is a standing man with a staff (coded A21, approximate) for wr 'great', the chick w, the seated man and a stroke: 'the great ones', the nobles of the gods (Budge: 'the princely ones'). 'He' is taken, as in line 14, to be Horus; why he sends them is not clear, and Budge takes hꜣb as 'pass on to'. The line goes on from the same phrase before Ani's question (wnn grt hꜣb·f wrw), and the sense is doubtful.",
 'words': [
  (198,) + IW,
  (199,) + RDINI,
  (200, 'hꜣb·f', 'habef', 'p:h p:ꜣ p:b d s:·f', 'hꜣb:0-3 ·f:4'),
  (201, 'wrw', 'weru', 'l:wr p:w d d', 'wr:0-3'),
 ]},
# 6  w202-w207  I shall destroy all I have made
{'l': "(iw)-I · moreover · (am)-to · destroy · what-have-made-I · all",
 'i': "And I shall destroy all that I have made;",
 'n': "Atum speaks of the end of the world. iw·i r + infinitive is the future, 'I am to …', with grt 'moreover' between. ḥḏ is the mace ḥḏ (T3) with the cobra ḏ as complement, a small × and the sparrow, the bird of bad things, as classifiers: 'to damage, destroy' (Budge: 'doing away with'). irt·n·i is the eye ir, t, water n and ·i: the relative form of iri with the n of the past, 'what I have made', the t its feminine ending ('that which'). nbt 'all' is the basket nb with t, agreeing with irt.",
 'words': [
  (202, 'iw·i', 'iui', 'p:i p:w s:·i', 'iw:0-1 ·i:2'),
  (203,) + GRT,
  (204,) + R,
  (205, 'ḥḏ', 'hedj', 'p:ḥḏ c:ḏ d d', 'ḥḏ:0-3'),
  (206, 'irt·n·i', 'ireteni', 'p:ir p:t p:n s:·i', 'ir:0-1 sḏm·n·f:2 ·i:3'),
  (207, 'nbt', 'nebet', 'p:nb p:t', 'nb:0-1'),
 ]},
# 7  w208-w219  this earth will return into Nu
{'l': "(iw) · earth · this · (is)-to · come · into · Nu · into · the-flood · like · its-first · state",
 'i': "this earth shall come into Nu, into the flood, as it was at first.",
 'n': "iw tꜣ pn r iy: iw, the strip of land tꜣ (N16, approximate), pn 'this' (p and n), r and the infinitive iy 'to come' (the reed, two strokes y and the walking legs; the verb ii): 'this earth is to come'. m nw 'into Nu': Nu, the primeval water, is written as in Spell 17, three pots nw over the sky, water and the seated god. m ḥwḥw 'into the flood' is ḥ, w, ḥ, w with water as classifier; the word is otherwise unknown in the published parts and is taken as a name for the endless waters (Budge: 'the watery abyss'). mi tpy·f ꜥ 'like its first state': mi is the milk jug mi (coded W19, approximate) with the reed; tpy is the head tp with p and two strokes y, 'first', with ·f; ꜥ is the low tabbed sign U15 with a stroke, ꜥ 'state, condition'. The suffix stands inside the phrase, so 'like its first condition', the state before creation. In this speech the creator foretells that the world he made will sink back into the waters from which it rose.",
 'words': [
  (208,) + IW,
  (209,) + TA,
  (210, 'pn', 'pen', 'p:p p:n', 'pn:0-1'),
  (211,) + R,
  (212, 'iy', 'iy', 'p:i p:y d', 'ii:0-2'),
  (213,) + M,
  (214, 'nw', 'Nu', 'p:nw d d d d d', 'nw:0-5'),
  (215,) + M,
  (216, 'ḥwḥw', 'huhu', 'p:ḥ p:w p:ḥ p:w d', 'ḥwḥw:0-4'),
  (217, 'mi', 'mi', 'p:mi c:i', 'mi:0-1'),
  (218, 'tpy·f', 'tepyef', 'l:tp c:p p:y s:·f', 'tpy:0-2 ·f:3'),
  (219, 'ꜥ', 'a', 'l:ꜥ d', 'ꜥ:0-1'),
 ]},
# 8  w220-w228  I am the one who remains, with Osiris
{'l': "I · (am)-the-remaining-one · together-with · Osiris · having-made-I · my-forms · as · other · serpents",
 'i': "I am the one who remains, together with Osiris, when I have made my forms into other serpents,",
 'n': "ink 'I' (the pot, W24, read in, the basket k and the seated man). sp is the bolt s and p, written before the threshing floor sp (O50) as complements: here taken not as sp 'time' but as spy 'the one who remains, survivor', from spi 'remain' (Budge: 'fate'); the y is not written, and the reading is doubtful. ḥnꜥ 'together with' is the wick ḥ, water n and U15 for ꜥ. ir·n·i ḫprw·i: the sḏm·n·f of iri, then ḫprw 'forms' (the scarab ḫpr with r, w, a standing mummy (coded A53, approximate), the roll and a stroke) with ·i; the sḏm·n·f here describes how the speaker remains, 'having made my forms'. m ktḫw 'as others' is the basket k, t, the placenta ḫ, w, a small ×, the roll and plural strokes: ktḫ 'other', a late word. The papyrus writes ḥftw; read ḥfꜣw 'serpents': ḥ, which Budge restores (his square brackets), f, t, w and the snake with plural strokes; t stands where ꜣ is expected (Budge reads ḥeftu). Atum and Osiris alone will outlast the end, the creator in the shape of a serpent.",
 'words': [
  (220,) + INK,
  (221, 'sp', 'sep', 'c:z c:p p:sp', 'spi:0-2'),
  (222, 'ḥnꜥ', 'hena', 'p:ḥ p:n p:ꜥ', 'ḥnꜥ:0-2'),
  (223,) + WSIR,
  (224,) + IRNI,
  (225, 'ḫprw·i', 'kheperui', 'p:ḫpr c:r p:w d d d s:·i', 'ḫprw:0-5 ·i:6'),
  (226,) + M,
  (227, 'ktḫw', 'ketekhu', 'p:k p:t p:ḫ p:w d d d', 'ktḫ:0-6'),
  (228, 'ḥfꜣw', 'hefau', 'p:ḥ p:f p:t p:w d d', 'ḥfꜣw:0-5'),
 ]},
# 9  w229-w234  whom people do not know, whom the gods do not see
{'l': "not · have-known · them · people · not · have-seen · them · the-gods",
 'i': "which people have not known and the gods have not seen.",
 'n': "Two sentences with n and the sḏm·f, which denies a past act: n (the negative arms D35 with water n) rḫ sn rmṯ, 'people have not known them'; with rḫ, 'have not learned' amounts to 'do not know'. rḫ is the mouth r, the placenta ḫ and the roll; sn is the bolt s and water n with plural strokes, here the dependent pronoun 'them', the object, which comes before the noun subject. rmṯ 'people' is r and the tethering rope ṯ (V13), the m not written, with a man, a woman (coded B1, approximate) and a stroke as classifiers of humankind. n mꜣꜣ sn nṯrw 'the gods have not seen them': mꜣꜣ is the eye and the sickle; nṯrw is the flag of god three times. 'Them' are the serpent forms: the creator's last shape is hidden from people and gods alike.",
 'words': [
  (229,) + NEG,
  (230, 'rḫ sn', 'rekh sen', 'p:r p:ḫ d p:z p:n d', 'rḫ:0-2 sn:3-5'),
  (231, 'rmṯ', 'remetj', 'p:r p:ṯ d d d', 'rmṯ:0-4'),
  (232,) + NEG,
  (233, 'mꜣꜣ sn', 'maa sen', 'd p:mꜣ p:z p:n d', 'mꜣꜣ:0-1 sn:2-4'),
  (234,) + NTRW,
 ]},
# 10  w235-w242  the good I have done for Osiris
{'l': "the-good-things · (which)-have-done-I · for · Osiris · (who-is)-raised · above · the-gods · all",
 'i': "The good I have done for Osiris, who is raised above all the gods:",
 'n': "nfrw is the heart and windpipe nfr (F35) with f and r as complements, w and two strokes: 'good things, goodness'. ir·n·i here is the relative form, 'which I have done'. n wsir 'for Osiris' (the preposition n, then the eye, the throne and the seated god). The next word is t, water n, two strokes and two signs that match no standard sign: Budge's type shows an H-shaped frame with curled tops (coded with the placeholder Aa2: unidentified) against a long-necked bird with its wings raised (coded G24, approximate), then the roll. The reading rests on t and n and on Budge's teni, and is doubtful: tni 'be distinguished, raised', the stative after its noun, with r 'above'. Budge reads 'greater than all the gods'. nbw 'all' is the basket nb with plural strokes. The colon carries the sense on to what Atum has given Osiris in the next line.",
 'words': [
  (235, 'nfrw', 'neferu', 'p:nfr c:f c:r p:w d', 'nfrw:0-4'),
  (236,) + IRNI,
  (237,) + NP,
  (238,) + WSIR,
  (239, 'tni', 'teni', 'p:t p:n p:i d d d', 'tni:0-5'),
  (240,) + R,
  (241,) + NTRW,
  (242, 'nbw', 'nebu', 'p:nb d', 'nb:0-1'),
 ]},
# 11  w243-w246  I have given him the desert
{'l': "(iw) · have-given-I · to-him · the-desert(?)",
 'i': "I have given him the desert (?),",
 'n': "iw rdi·n·i 'I have given', as before, and n·f 'to him' (water n and ·f). The last word is a bar with three short uprights (a form of the bolt s, coded O34, approximate; the bolt of this text usually has its tick in the middle only), t, and the hill-country sign set in a frame (coded N25, approximate) as classifier: st with the hill-country sign, the desert hills where the tombs are, the necropolis. The reading is doubtful (Budge: '[to rule] in the underworld'). The world of the dead, in the western desert, is Osiris's realm.",
 'words': [
  (243,) + IW,
  (244,) + RDINI,
  (245, 'n·f', 'enef', 'p:n s:·f', 'n:0 ·f:1'),
  (246, 'st', 'set', 'p:z p:t d', 'st:0-2'),
 ]},
# 12  w247-w256  and his son Horus as heir upon his throne
{'l': "(iw) · moreover · his-son · Horus · as · heir · upon · his-throne · which-is-in · the-Island-of-Flame",
 'i': "and his son Horus as heir upon his throne that is in the Island of Flame.",
 'n': "iw grt 'and moreover'. sꜣ·f 'his son' is the pintail duck sꜣ (coded G39, approximate) with a stroke and ·f. ḥr 'Horus' is the falcon on its perch with the seated god. m iwꜥ 'as heir': iwꜥ is the lying young animal iw (E9, approximate), the chick w, U15 for ꜥ and a long bone (coded F44, approximate) as classifier, the usual classifier of iwꜥ. ḥr nst·f 'upon his throne': the preposition ḥr (face and stroke), then the seat printed like the jar-stand (W11, approximate) with t, the building O1 and ·f. imy iw-nsrt as in line 15, the Island of Flame, here written without the t: the island (N18, approximate), the two flames over braziers (Q7, approximate) and the town sign; Budge again queries the name. The line is the second gift of Atum to Osiris: his heir on his throne.",
 'words': [
  (247,) + IW,
  (248,) + GRT,
  (249, 'sꜣ·f', 'saef', 'l:sꜣ d s:·f', 'sꜣ:0-1 ·f:2'),
  (250,) + HORUS,
  (251,) + M,
  (252, 'iwꜥ', 'iwa', 'p:iw c:w p:ꜥ d', 'iwꜥ:0-3'),
  (253,) + HR,
  (254, 'nst·f', 'nesetef', 'l:nst c:t d s:·f', 'nst:0-2 ·f:3'),
  (255,) + IMY,
  (256, 'iw-nsrt', 'Iu-neseret', 'l:iw l:nsr d d', 'iw-nsrt:0-3'),
 ]},
# 13  w257-w264  I have made his seat in the bark of millions
{'l': "(iw) · have-made-I · moreover · his-seat · of · the-bark · of · millions",
 'i': "I have also made his seat in the bark of millions.",
 'n': "iw ir·n·i 'I have made'. The particle is written here g-r with two strokes y and the flat roll (Budge: ḳeri), with no t: a spelling of grt 'moreover'. st·f 'his seat' is the seat sign (Q1, approximate; drawn as a tall L-shaped upright) with t, the building O1 (approximate) and ·f, which Budge's numeral 21 divides; Budge reads it àuset, taking the seat for its value in the name of Isis, but st 'seat' is the plain word. n wiꜣ n ḥḥ 'of the bark of millions': wiꜣ is w, i, ꜣ and a boat with a cabin (coded P3, approximate); ḥḥ as before. The bark of millions (of years) is the sun's boat; a seat in it gives Osiris a place in the sun's endless journey.",
 'words': [
  (257,) + IW,
  (258,) + IRNI,
  (259, 'gry', 'gery', 'p:g p:r p:y d', 'gr:0-3'),
  (260, 'st·f', 'setef', 'l:st c:t d s:·f', 'st:0-2 ·f:3'),
  (261,) + N,
  (262,) + WIA,
  (263,) + N,
  (264,) + HH,
 ]},
# 14  w265-w273  Horus established on his throne, so that his monuments be founded
{'l': "(iw) · Horus · (is)-established · upon · his-serekh · in-order-that · are-founded · his-monuments",
 'i': "Horus is established upon his throne, so that his monuments may be founded.",
 'n': "iw ḥr mn: iw, Horus, then mn, the draughtboard mn (Y5) with n and the roll, the stative 'is established, firm'. ḥr srḫ·f 'upon his serekh': srḫ is the folded cloth s, r, ḫ and the palace façade (coded O33, approximate), the frame of the king's Horus name, here standing for his throne (Budge: 'throne'). n mrwt is taken as the compound 'in order that': n and mrwt 'love' (the hoe mr (coded U6, approximate), r, t, w), but its classifier here is the seated man with a stroke, not the man with hand to mouth, so 'for the people' (mrwt, mrt 'dependants') is also possible (Budge: 'with [his] friends'). grg is the jar-stand g and r with the pick cutting into a block (coded U17, approximate), the sign grg 'found, establish', and the roll: a passive sḏm·f, 'are founded'. mnw·f is the draughtboard mn with n, the pot nw, w, the roll, a stroke and ·f: mnw 'monuments' (Budge: 'remains'). The king's work on earth, the building of monuments, is the sign that his rule is firm.",
 'words': [
  (265,) + IW,
  (266,) + HORUS,
  (267,) + MN,
  (268,) + HR,
  (269,) + SRHF,
  (270,) + NP,
  (271, 'mrwt', 'merut', 'p:mr c:r p:t p:w d d', 'mrwt:0-5'),
  (272, 'grg', 'gereg', 'c:g c:r p:grg d', 'grg:0-3'),
  (273, 'mnw·f', 'menuef', 'p:mn c:n p:nw c:w d d s:·f', 'mnw:0-5 ·f:6'),
 ]},
# 15  w274-w282  the ba of Seth is sent away
{'l': "moreover · is-sent-away · the-ba · of · Seth · (who-is)-set-apart · from · the-gods · all",
 'i': "But the ba of Seth is sent away, set apart from all the gods.",
 'n': "grt, then hꜣb (courtyard h, vulture ꜣ, leg b and walking legs), here a passive sḏm·f, 'is sent away' (Budge: 'hath departed'). bꜣ 'ba, soul' is the ram (E10), with the censer (R7) before it and a stroke, as the house writes the word. n stẖ 'of Seth': the bolt s, t, a plain rectangle (coded O39, approximate; it stands for the pool sign that writes ẖ in the name of Seth, N37) and the seated god. The next word is t, water n, the pot nw, w and the same two unidentified signs as in tni two lines before (the H-shaped frame, coded with the placeholder Aa2, and the bird with raised wings, G24, approximate), then the roll: the reading rests on t, n and Budge's tennu, and is taken as tni 'set apart', with r 'from'. Budge has 'greater than the gods all'; for Seth, banished from the gods, 'set apart from' seems the better sense, but either is possible. Seth, who killed Osiris, is shut out.",
 'words': [
  (274,) + GRT,
  (275, 'hꜣb', 'hab', 'p:h p:ꜣ p:b d', 'hꜣb:0-3'),
  (276, 'bꜣ', 'ba', 'd l:bꜣ d', 'bꜣ:0-2'),
  (277,) + N,
  (278, 'stẖ', 'Seth', 'p:z p:t p:ẖ d', 'stẖ:0-3'),
  (279, 'tnw', 'tenu', 'p:t p:n p:nw c:w d d d', 'tni:0-6'),
  (280,) + R,
  (281,) + NTRW,
  (282, 'nbw', 'nebu', 'p:nb p:w d', 'nb:0-2'),
 ]},
# 16  w283-w293  I have caused his ba to be held under guard in the bark
{'l': "(iw) · have-caused-I · is-guarded · his-ba · which-is-in · the-bark · because-of · his-wish(?) · to-frighten(?) · the-god's · body",
 'i': "I have caused his ba to be held under guard in the bark, because he wished to bring fear upon the body of the god (?).",
 'n': "Atum goes on: iw rdi·n·i 'I have caused'. sꜣ·tw is the bolt s as a complement before the pintail duck sꜣ (G39, approximate), the vulture ꜣ as complement, then t and w, and the low sign U15 with plural strokes as classifiers, as sꜣw is written elsewhere in the papyrus: taken as sꜣw 'guard, keep in custody' (its w not written; Budge: 'to bind') with tw, the passive sḏm·tw·f after rdi, 'I have caused that his ba be guarded'; doubtful. bꜣ·f 'his ba' (censer, ram, stroke, ·f) is Seth's, and imy wiꜣ 'which is in the bark' tells where it is held. The end of the line is obscure (Budge prints dots after 'his will'). n mr·f is the preposition n, then the hoe mr with r, the man with hand to mouth and ·f: mri 'wish', 'because of his wish' or 'at his will'. snḏ is the folded cloth s, n, the hand d (coded D46, approximate) and a lying bird (coded G54, approximate), the goose snḏ, with the man with hand to mouth: 'fear'. nṯr ḥꜥw: the flag of god, and ḥꜥw 'limbs, body' (wick ḥ, U15 for ꜥ, three pieces of flesh, coded F51, approximate). Taken as Seth's wish to make the god's body afraid, his old crime against Osiris; the words may also mean that the god's body fears him. The whole line is doubtful.",
 'words': [
  (283,) + IW,
  (284,) + RDINI,
  (285, 'sꜣ·tw', 'satu', 'c:z p:sꜣ c:ꜣ p:t p:w d d', 'sꜣw:0-2,5-6 sḏm·tw·f:3-4'),
  (286, 'bꜣ·f', 'baef', 'd l:bꜣ d s:·f', 'bꜣ:0-2 ·f:3'),
  (287,) + IMY,
  (288,) + WIA,
  (289,) + NP,
  (290, 'mr·f', 'meref', 'p:mr c:r d s:·f', 'mri:0-2 ·f:3'),
  (291, 'snḏ', 'senedj', 'c:s c:n c:d p:snḏ d', 'snḏ:0-4'),
  (292, 'nṯr', 'netjer', 'l:nṯr', 'nṯr:0'),
  (293, 'ḥꜥw', 'hau', 'p:ḥ p:ꜥ d d d', 'ḥꜥw:0-4'),
 ]},
# 17  w294-w303  O my father Osiris, do for me what Ra did for you
{'p': True,
 'l': "O · my-father · Osiris · do-you · for-me · what-did · for-you · your-father · Ra",
 'i': "O my father Osiris, do for me what your father Ra did for you.",
 'n': "The Osiris Ani speaks again, now to Osiris. i 'O' is the reed with the man with hand to mouth. itf·i 'my father' is the reed, t and the horned viper f, a seated figure as classifier and the seated man ·i. ir·k n·i is the sḏm·f of iri with ·k, a wish, 'may you do', and n·i 'for me'. Budge's groups àri and en are joined here as one word, ir·n, the relative form with the n of the past, 'what (he) did'; n·k 'for you' follows. itf·k rꜥ 'your father Ra': Ra is the sun with a stroke and the seated god. As Ra did for Osiris, so Osiris should do for Ani: the son asks for what his father received.",
 'words': [
  (294, 'i', 'i', 'p:i d', 'i:0-1'),
  (295,) + ITFI,
  (296,) + WSIR,
  (297,) + IRK,
  (298,) + NI,
  ([299, 300], 'ir·n', 'iren', 'p:ir p:n', 'ir:0 sḏm·n·f:1'),
  (301, 'n·k', 'enek', 'p:n s:·k', 'n:0 ·k:1'),
  (302, 'itf·k', 'itefek', 'p:i p:t p:f d s:·k', 'itf:0-3 ·k:4'),
  (303,) + RA,
 ]},
# 18  w304-w308  may I endure on earth and establish my throne
{'l': "may-endure-I · upon · earth · may-establish-I · my-throne",
 'i': "May I endure upon earth, may I establish my throne;",
 'n': "Two wishes in the sḏm·f with ·i. wꜣḥ·i is the twisted cord wꜣḥ (coded V29, approximate) with the wick ḥ as complement, the roll and the seated man: 'endure, last' (Budge: 'abide'). tp tꜣ 'upon earth': the head tp with a stroke, the preposition 'upon', and the land tꜣ. grg·i is the jar-stand g and r with the pick in a block (U17, approximate) and the roll: grg 'found, establish'. nst·i 'my throne', the seat again printed like the jar-stand (W11, approximate), with t and the building O1. Ani asks to last on earth as well as below.",
 'words': [
  (304, 'wꜣḥ·i', 'wahi', 'p:wꜣḥ c:ḥ d s:·i', 'wꜣḥ:0-2 ·i:3'),
  (305,) + TP,
  (306,) + TA,
  (307, 'grg·i', 'geregi', 'c:g c:r p:grg d s:·i', 'grg:0-3 ·i:4'),
  (308, 'nst·i', 'neseti', 'l:nst c:t d s:·i', 'nst:0-2 ·i:3'),
 ]},
# 19  w309-w316  may my heir be healthy, may my tomb flourish
{'l': "may-be-healthy · my-heir · may-flourish · my-tomb · my-dependants · these · upon · earth",
 'i': "may my heir be healthy, and may my tomb flourish, and my dependants who are upon earth.",
 'n': "Each wish puts the verb first. snb is the folded cloth s, n, the leg b and the roll: 'be healthy'. iwꜥ·i 'my heir' is the young animal iw (E9, approximate) and w, with a seated child (coded A17, approximate) as classifier and ·i; the ꜥ is not written. rwd is r, w, the hand d (coded D46, approximate) with a looped bowstring (coded T12, approximate) and the roll: 'be firm, flourish' (Budge: 'make green'). is·i is the reed, a tall bundle (coded M40, approximate) for is, the s as complement, two strokes, a curved stalk with two small cups that matches no standard sign (Budge's type is coded with the placeholder Aa2: unidentified), the building O1 (approximate) and ·i: is 'tomb'; the reading rests on i, is and s and on Budge's àsi. mrt·i is the hoe mr (U6, approximate), r, t, a man and a woman (B1, approximate) with a stroke, and ·i: mrt 'dependants, serfs', the people of a household (Budge: 'my friends'). pw tp tꜣ is taken as 'these who are upon earth'. A man's tomb lives on through the people who bring its offerings.",
 'words': [
  (309, 'snb', 'seneb', 'p:s p:n p:b d', 'snb:0-3'),
  (310, 'iwꜥ·i', 'iwai', 'p:iw c:w d s:·i', 'iwꜥ:0-2 ·i:3'),
  (311, 'rwd', 'rud', 'p:r p:w p:d d d', 'rwd:0-4'),
  (312, 'is·i', 'isi', 'c:i p:is c:s d d d s:·i', 'is:0-5 ·i:6'),
  (313, 'mrt·i', 'mereti', 'p:mr c:r p:t d d d s:·i', 'mrt:0-5 ·i:6'),
  (314,) + PW,
  (315,) + TP,
  (316,) + TA,
 ]},
# 20  w317-w323  may my enemies be given to the cuts of Serqet
{'l': "the-giving · (of)-my-enemies · to · the-cuts(?) · of-Serqet · upon · their-bonds",
 'i': "May my enemies be handed over to the cuts (?) of Serqet, in their bonds.",
 'n': "rdit is the infinitive of rdi, r with the low tabbed sign U15 for di (as the house codes it) and t: 'the giving of my enemies', a wish with no finite verb. ḫftyw·i is the placenta ḫ, f, t, ꜣ, a bent man raising an implement over his head (coded A24, approximate) and a stroke as classifiers, and ·i: 'my enemies'. m nqꜥwt is water n, the hill-slope q (N29, approximate), U15 for ꜥ, t, w and a stroke: taken as nqꜥ 'cut, scratch', 'cuts, incisions' (Budge: 'destruction'); doubtful. srqt 'Serqet' is the scorpion with the rearing cobra, the classifier of goddesses: the scorpion goddess (Budge: Selq), whose sting may be the cut meant. ḥr qꜣsw·sn is the preposition ḥr, then q, ꜣ, s, w and a small tilted wedge (coded T19, approximate) over plural strokes, then ·sn: qꜣs 'bind', 'their bonds'. T19 is the sign of qs 'bone', so 'on their bones' is also possible. The enemies, bound, are given to the scorpion.",
 'words': [
  (317, 'rdit', 'redit', 'p:r p:di p:t', 'rdi:0-2'),
  (318, 'ḫftyw·i', 'kheftyui', 'p:ḫ p:f p:t p:ꜣ d d s:·i', 'ḫfty:0-5 ·i:6'),
  (319,) + M,
  (320, 'nqꜥwt', 'neqaut', 'p:n p:q p:ꜥ p:t p:w d', 'nqꜥ:0-5'),
  (321, 'srqt', 'Serqet', 'l:srqt d', 'srqt:0-1'),
  (322,) + HR,
  (323, 'qꜣsw·sn', 'qasusen', 'p:q p:ꜣ p:s p:w d d s:·z s:n d', 'qꜣs:0-5 ·sn:6-8'),
 ]},
# 21  w324-w327  I am your son, my father Ra
{'l': "I · (am)-your-son · my-father · Ra",
 'i': "I am your son; my father is Ra.",
 'n': "ink sꜣ·k 'I am your son', a sentence without a verb: ink and sꜣ·k (the pintail duck, a stroke and the basket). itf·i rꜥ is taken as a second such sentence, 'my father is Ra' (Budge: 'My father is Rā'); it may also be an address, 'O my father Ra'. Ani is still taken to speak to Osiris and claims to be his son, as Horus is; if itf·i rꜥ is an address, he turns to Ra here. The claim gives weight to the wish that follows.",
 'words': [
  (324,) + INK,
  (325, 'sꜣ·k', 'sak', 'l:sꜣ d s:·k', 'sꜣ:0-1 ·k:2'),
  (326,) + ITFI,
  (327,) + RA,
 ]},
# 22  w328-w339  do for me this life, prosperity, health
{'l': "do-you · for-me · these · of · life · prosperity · health · (iw) · Horus · (is)-established · upon · his-serekh",
 'i': "Do for me this: life, prosperity and health, while Horus is established upon his throne.",
 'n': "ir·k n·i 'may you do for me' as before (Budge sets ir·k and n·i as two groups). nnw n is the demonstrative nn 'these', written nnw: water n, the adze nw (coded U19, approximate), the pot nw and w, joined to its noun by the genitive n: 'these of life', 'this life'. ꜥnḫ wḏꜣ snb 'life, prosperity, health' is written short, as in Spell 17: the ankh alone, the fire-drill ḏꜣ (U28, approximate) for wḏꜣ, and the bolt s for snb. iw ḥr mn·ṯi ḥr srḫ·f: iw here brings in a clause of circumstance, 'while Horus is established upon his throne'. mn·ṯi is the draughtboard mn with n and the roll, then the tethering rope ṯ: the ending ·ṯi of the stative, which belongs to 'you' or 'she' and stands here for Horus, as in later texts; it could also be read 'while you, Horus, are established', but Horus is spoken of, not to. srḫ·f as before.",
 'words': [
  (328,) + IRK,
  (329,) + NI,
  (330, 'nnw', 'nenu', 'p:n p:nw c:nw c:w', 'nn:0-3'),
  (331,) + N,
  (332, 'ꜥnḫ', 'ankh', 'l:ꜥnḫ', 'ꜥnḫ:0'),
  (333, 'wḏꜣ', 'wedja', 'p:ḏꜣ', 'wḏꜣ:0'),
  (334, 'snb', 'seneb', 'p:s', 'snb:0'),
  (335,) + IW,
  (336,) + HORUS,
  (337, 'mn·ṯi', 'menetji', 'p:mn c:n d s:·ṯ', 'mn:0-2 ·ti:3'),
  (338,) + HR,
  (339,) + SRHF,
 ]},
# 23  w340-w347  grant that this lifetime of mine come to the passage into honour
{'l': "grant-you · the-coming · of-my-lifetime · this · of · passing · to · honour",
 'i': "Grant that this lifetime of mine may come to its passing into honour.",
 'n': "di·k is the hand with a loaf (coded D37, approximate) for di, with ·k: 'may you give, grant'. iwt is the walking legs iw with w and t: the infinitive of iwi 'come', 'the coming of', with its subject after it. ꜥḥꜥw·i is the mast ꜥḥꜥ, U15 for ꜥ, the sun, a stroke and ·i: 'my lifetime'. pwy 'this' is p, w and two reeds y, after its noun. n sbt r imꜣḫ: the genitive n, then sbt, the bolt on walking legs sb (O35) with the leg b, t and the walking legs: the infinitive of sbi 'go, pass'; r 'to'; imꜣḫ is the reed, the sickle mꜣ, the placenta ḫ and the backbone imꜣḫ (coded F39, approximate) with a stroke: 'honour', the revered state of the blessed dead. With this the spell and Plate 29 end: the last wish is a life that ends in passing to the honoured dead.",
 'words': [
  (340, 'di·k', 'dik', 'p:di s:·k', 'rdi:0 ·k:1'),
  (341, 'iwt', 'iut', 'l:iw c:w p:t', 'iwi:0-2'),
  (342, 'ꜥḥꜥw·i', 'ahaui', 'p:ꜥḥꜥ c:ꜥ d d s:·i', 'ꜥḥꜥw:0-3 ·i:4'),
  (343, 'pwy', 'puy', 'p:p p:w p:y p:y', 'pwy:0-3'),
  (344,) + N,
  (345, 'sbt', 'sebet', 'p:sb c:b p:t d', 'sbi:0-3'),
  (346,) + R,
  (347, 'imꜣḫ', 'imakh', 'c:i c:mꜣ c:ḫ p:imꜣḫ d', 'imꜣḫ:0-4'),
 ]},
]
