# spec.py — Spells 85 and 83: words w0..w141 (Plate 27; Budge pp. 172-173 and 176-177)
# A word spec is (index, reading, say, roles, morph); roles p/c/d/l/s/n with ':tr'; morph 'lemma:glyph-range'.

M = ('m', 'em', 'p:m', 'm:0')
N = ('n', 'en', 'p:n', 'ny:0')                                   # genitive n 'of'
NEG = ('n', 'en', 'p:n c:n', 'n:0-1')                             # D35 N35, the negative
INK = ('ink', 'inek', 'p:in p:k d', 'ink:0-2')                    # W24 V31 A1
IRT = ('irt', 'iret', 'p:ir p:t', 'ir:0-1')                       # D4 X1
KHPRW = ('ḫprw', 'kheperu', 'p:ḫpr c:r p:w d d d', 'ḫprw:0-5')    # L1 D21 G43 (A53|A40) Y1a Z1
DD = ('ḏd', 'djed', 'p:ḏ p:d', 'ḏd:0-1')                          # I10 D46
IN = ('in', 'in', 'p:i p:n', 'in:0-1')                            # M17 N35
WSIR = ('wsir', 'Osiris', 'p:ir p:ws d', 'wsir:0-2')              # D4 Q1 A40
SS = ('sš', 'sesh', 'l:sš', 'sš:0')                               # Y3
ANY = ('ꜣny', 'Ani', 'p:ꜣ p:n d p:i p:i d', 'ꜣny:0-5')            # G1 N35 Z2 M17 M17 A1
MAAKHRW = ('mꜣꜥ-ḫrw', 'maa-kheru', 'p:mꜣꜥ l:ḫrw', 'mꜣꜥ-ḫrw:0-1')  # Aa11 P8
NW = ('nw', 'Nu', 'p:nw d d d d d', 'nw:0-5')                     # W24 W24 W24 N1 N35A A40
KHPRNI = ('ḫpr·n·i', 'khepereni', 'p:ḫpr c:r p:n s:·i', 'ḫpr:0-1 sḏm·n·f:2 ·i:3')  # L1 D21 N35 A1
KHPRI = ('ḫpri', 'Khepri', 'p:ḫpr c:r p:i d', 'ḫpri:0-3')         # L1 D21 M17 A40
NTR = ('nṯr', 'netjer', 'l:nṯr d', 'nṯr:0-1')                     # R8 A40
PW = ('pw', 'pu', 'p:p p:w', 'pw:0-1')                            # Q3 G43
SW = ('sw', 'su', 'p:sw c:w', 'sw:0-1')                           # M23 G43
HNA = ('ḥnꜥ', 'hena', 'p:ḥ p:n p:ꜥ', 'ḥnꜥ:0-2')                   # V28 N35 U15
R = ('r', 'er', 'p:r', 'r:0')
IMYTWSN = ('imytw·sn', 'imytusen', 'p:im c:m p:y p:t p:w s:·z s:n d', 'imytw:0-4 ·sn:5-7')  # Z11 G17 Z4 X1 G43 O34 N35 Z2

HINTS = {
 'ḫbnw': "place of punishment (?), a building named from ḫbn 'be guilty, punish' (noun; written ḫ-b-n-w with the crossed sticks and the house as classifiers; cf. ḫbnt 'crime'; reading and sense doubtful; Budge: χebenu, 'the house of destruction')",
 'kꜣi': "to cry out, call aloud (?) (verb; written k-ꜣ with two oblique strokes y and the man with hand to mouth; sense doubtful; Budge: kai, 'cry') · also to think, plan, devise (verb; written with the same signs and classifier)",
 'ipt': "these (feminine plural demonstrative, after its noun; written i-p-t; iꜥrwt sfḫ ipt 'these seven uraei'; Budge: àpt)",
 'ḫnsw': "Khonsu, 'the Traveller', the moon god of Thebes, son of Amun and Mut (god's name; written ḫ-n-sw with the seated god; Budge: Khensu, χensu)",
 'dndn': "to drive back, repel (?) (verb, reduplicated; written d-n-d-n with a horned animal and the low flat sign as classifiers; sense doubtful; Budge: ṭenṭen, 'repulsing')",
}

BROADEN = {
 'rd': "also, as a noun, what grows, a plant (?) (rd·n·i m rd 'I grew as a plant'; Budge: reṭ, 'plants')",
 'dꜣ': "a second word of the same spelling: a substance in grains, seed or matter (?) (noun; written d-ꜣ with a throw-stick and grains over plural strokes as classifiers; sense doubtful; Budge: ṭa, 'atoms')",
 'štꜣ': "a second word of the same spelling: the tortoise (noun; written š-t-ꜣ like štꜣ 'hidden', with the tortoise as classifier, a play on words; Budge: Śeta, 'the Tortoise')",
 'nty': "also written with water n alone (?), its t and y not written (n ḫpr 'which came into being')",
 'bꜣ': "also Ba, as a name (rn pwy n bꜣ 'that name of Ba'); plural bꜣw, the bas, a company of gods (bꜣw iwnw 'the bas of Heliopolis'; written with three jabirus)",
 'nb': "also nbw, all, everyone (used as a noun)",
 'wpi': "also wptw, judging, judgement (?) (noun; written with the horns wp, p, t, w, the crossed sticks and the seated man; Budge: àptu, 'judgment')",
}

UNITS = [
# 0  w0-w4  title of Spell 85
{'p': True,
 'l': "making · transformations · into · the-ba · of-Atum",
 'i': "Taking the form of the ba of Atum.",
 'n': "The papyrus writes irt ḫprw m in red (Budge's overline) and the name in black; no rꜣ n 'spell for' is written, and Budge's '[Chapter of]' stands in his English only. irt ḫprw m 'making transformations into' is the formula of the transformation spells, as in Spells 87, 88 and 82: irt is the eye ir with t, the infinitive of iri 'make'; ḫprw is the scarab ḫpr (L1) with r and the chick w, then a small standing mummy (A53, approximate), Y1a and a stroke as classifiers. bꜣ 'the ba' is the ram (E10), which writes bꜣ, with the incense bowl (R7) at its foot as a classifier, as elsewhere in the papyrus. itm 'Atum' is t over the sledge tm (U15) with the seated god; the reed i of the name is not written (Budge: Tem), and bꜣ itm is a direct genitive, 'the ba of Atum'. The ba is a being's power to move and show itself; to take the ba-form of Atum, the creator, is to share in his first coming into being.",
 'words': [
  (0,) + IRT,
  (1,) + KHPRW,
  (2,) + M,
  (3, 'bꜣ', 'ba', 'd l:bꜣ', 'bꜣ:0-1'),
  (4, 'itm', 'Atum', 'c:t p:tm d', 'itm:0-2'),
 ]},
# 1  w5-w10  said by Ani
{'p': True,
 'l': "said · by · the-Osiris · the-scribe · Ani · true-of-voice",
 'i': "Said by the Osiris, the scribe Ani, true of voice:",
 'n': "The papyrus writes ḏd in in red and the name in black. ḏd is the cobra-and-hand ligature (I10 with the hand D46, approximate), the infinitive 'said'; Budge transliterates t'eṭ, with the dotted ṭ of the hand. in 'by' is the reed over water n, naming who speaks: Budge's type shows the reed as a narrow leaf-shaped upright, and it is read as the reed (M17), as in the titles of the spells before; he gives it no English of its own. Wsir 'the Osiris' is the eye ir, the throne ws and the seated god. sš 'the scribe' is the scribe's outfit (Y3, approximate), palette, water-pot and pen, which writes the word by itself. ꜣny 'Ani' is the vulture ꜣ, water n with plural strokes (not read), two reeds y and the seated man. mꜣꜥ-ḫrw 'true of voice' is written short, the plinth mꜣꜥ over the oar ḫrw, with no sickle. Ani was a royal scribe; dead, he speaks as an Osiris, one with the god.",
 'words': [
  (5,) + DD,
  (6,) + IN,
  (7,) + WSIR,
  (8,) + SS,
  (9,) + ANY,
  (10,) + MAAKHRW,
 ]},
# 2  w11-w19  I have not entered the place of punishment
{'l': "not · entered-I · into · the-place-of-punishment(?) · not · perished-I · not · knew-I · it",
 'i': "I have not entered the place of punishment (?), I have not perished, I have not known it.",
 'n': "Three clauses, each negated by n, the sign of the two arms held out (D35, approximate) with water n as complement: n before a sḏm·f says what did not happen, 'I did not …, I have not …'. ꜥq·i is the cormorant ꜥq (G35, approximate) with q (N29, approximate) as complement, the walking legs (D54, approximate) as the classifier of movement and the seated man, the suffix ·i 'I'. r 'into' is the mouth. ḫbnw is the placenta ḫ, the foot b, water n and the chick w, with the crossed sticks (Z9), the classifier of breaking and harm, and the house (O1, approximate): a building named from ḫbn 'be guilty, punish', whose noun ḫbnt 'crime' occurs in the address to the gods of the Hall that other papyri add to Spell 125 (not on Ani's papyrus); the word is not otherwise known in the published parts, and 'place of punishment' is a guess from its signs (Budge: 'house of destruction'). sk·i 'I perished' is the folded cloth s, then a sign printed as the wick ḥ (V28) that stands for the swab sk (V29), as elsewhere in Budge's type, with k as complement, the low flat sign U15 as classifier and ·i. rḫ·i 'I knew' is r, the placenta ḫ and the roll with ·i; sw 'it' is the plant sw with w, the dependent pronoun as object. What 'it' is the text does not say: perhaps the place of punishment, perhaps perishing itself. The speaker sets himself apart from the fate of the condemned dead.",
 'words': [
  (11,) + NEG,
  (12, 'ꜥq·i', 'aqi', 'p:ꜥq c:q d s:·i', 'ꜥq:0-2 ·i:3'),
  (13,) + R,
  (14, 'ḫbnw', 'khebenu', 'p:ḫ p:b p:n p:w d d', 'ḫbnw:0-5'),
  (15,) + NEG,
  (16, 'sk·i', 'seki', 'c:s p:sk c:k d s:·i', 'sk:0-3 ·i:4'),
  (17,) + NEG,
  (18, 'rḫ·i', 'rekhi', 'p:r p:ḫ d s:·i', 'rḫ:0-2 ·i:3'),
  (19,) + SW,
 ]},
# 3  w20-w29  I am Ra who came forth from Nu
{'l': "I · Ra · who-came-forth · from · Nu · the-ba · that · the-god · who-created · his-limbs",
 'i': "I am Ra who came forth from Nu, that ba, the god who created his own limbs.",
 'n': "ink 'I' is the pot (W24) read in, the basket k and the seated man: the independent pronoun, ink N 'I am N', with no verb (Budge: nuk). rꜥ 'Ra' is the sun disc with a stroke and the seated god. pr 'who came forth' is the house pr with r and the walking legs: the participle of pri. nw 'Nu', the primeval water, is the pot nw written three times (two not read), the sky (N1, approximate), three lines of water and the seated god, as in Spell 17. bꜣ is the ram with the incense bowl, here with a stroke over its back, and pw after it is the demonstrative: bꜣ pw 'that ba'. Budge reads bꜣ pw nṯr as 'the soul that is divine'; here nṯr qmꜣ ḥꜥw·f is taken as a phrase of its own, 'the god who created his limbs', standing beside it. The words could also be a sentence with pw, 'the ba is the god who created his limbs'; the division is doubtful. qmꜣ is the hill q (N29), the vulture ꜣ, a small sign coded as the owl m (G17, approximate; the readers saw only a head and curved neck behind the vulture's back), the bevelled sign m (Aa15), then a plant with a bird among its stems (M15, approximate), Y1a and a stroke as classifiers. Elsewhere in the papyrus qmꜣ is usually written q, ꜣ, the throw-stick qmꜣ (T14), Aa15 and M15, and the sign coded G17 stands exactly where the throw-stick stands: it may be the throw-stick in Budge's type, but as printed it is read m. Either way the word is qmꜣ, the participle 'who created', as in Spell 79. ḥꜥw·f 'his limbs' is the wick ḥ crossed by U15 for ꜥ, a piece of flesh (F51, approximate) and plural strokes, with ·f 'his'. The creator who rose out of the waters made his own body: nothing existed before him to make it.",
 'words': [
  (20,) + INK,
  (21, 'rꜥ', 'Ra', 'l:rꜥ d d', 'rꜥ:0-2'),
  (22, 'pr', 'peri', 'p:pr c:r d', 'pri:0-2'),
  (23,) + M,
  (24,) + NW,
  (25, 'bꜣ', 'ba', 'd l:bꜣ d', 'bꜣ:0-2'),
  (26,) + PW,
  (27,) + NTR,
  (28, 'qmꜣ', 'qema', 'p:q p:ꜣ p:m c:m d d d', 'qmꜣ:0-6'),
  (29, 'ḥꜥw·f', 'hauef', 'p:ḥ p:ꜥ d d s:·f', 'ḥꜥw:0-3 ·f:4'),
 ]},
# 4  w30-w34  my abomination is wrong
{'l': "my-abomination · (is)-wrong · not · see-I · it",
 'i': "What I abhor is wrong; I do not look at it.",
 'n': "bwt·i 'my abomination' is the foot b, the chick w, t, a fish (K1, approximate) as classifier, a stroke and the seated man ·i; Budge's numeral 4 stands between the stroke and the seated man, and the word keeps line 3. The fish classifies bwt because fish was forbidden food for some priests and in some towns. isft 'wrong' is the reed, s, f, t and a small bird (G37, approximate), the classifier of bad things, over plural strokes. bwt·i isft is a sentence with no verb, 'my abomination (is) wrong'. n mꜣꜣ·i sw 'I do not see it': n is the arms sign with water, the n sḏm·f again, here taken in the general sense, as in Spell 82's 'I do not eat'; mꜣꜣ·i is the eye (D4) with the sickle mꜣ (U1) beneath it, a classifier and the sign that carries the sound, and the vulture ꜣ, with ·i; sw 'it' is again the dependent pronoun. Hatred of isft, disorder and falsehood, marks the sun-god, who drives it out every day.",
 'words': [
  (30, 'bwt·i', 'buti', 'p:b p:w p:t d d s:·i', 'bwt:0-4 ·i:5'),
  (31, 'isft', 'isefet', 'p:i p:s p:f p:t d d', 'isft:0-5'),
  (32,) + NEG,
  (33, 'mꜣꜣ·i', 'maai', 'd p:mꜣ p:ꜣ s:·i', 'mꜣꜣ:0-2 ·i:3'),
  (34,) + SW,
 ]},
# 5  w35-w40  I do not cry out against maat; I live on it
{'l': "not · cry-out-I · against(?) · maat · live-I · on-it",
 'i': "I do not cry out against what is right (?); I live on it.",
 'n': "n 'not' is here water n alone, the same negative. kꜣy·i is the basket k, the vulture ꜣ, two oblique strokes y (Z4, approximate) and the man with hand to mouth (A2), the classifier of speaking, with ·i: taken as kꜣi 'cry out, call aloud', a verb not otherwise known in the published parts (Budge: 'cry'). The same signs also write kꜣi 'think, plan', which the classifier suits as well ('I do not plot against what is right'). The reading is doubtful: m mꜣꜥt may be 'against' what is right, as m is 'against' in im·i 'against me', or simply 'about' it. mꜣꜥt is the sickle mꜣ lying over U15 for ꜥ, t and the plinth mꜣꜥ (Aa11) over plural strokes. ꜥnḫ·i 'I live' is the ankh with n and ḫ and ·i; Budge's numeral 5 stands before the seated man, and the word keeps line 4. im·s 'on it' is the reed and the owl, m written im before a suffix, with the bolt for ·s 'it' (said s), referring back to mꜣꜥt, which is feminine: ꜥnḫ m is 'live on', as one lives on food. The gods are said to live on maat; the speaker claims to feed on right order as they do.",
 'words': [
  (35, 'n', 'en', 'p:n', 'n:0'),
  (36, 'kꜣy·i', 'kayi', 'p:k p:ꜣ p:y d s:·i', 'kꜣi:0-3 ·i:4'),
  (37,) + M,
  (38, 'mꜣꜥt', 'maat', 'c:mꜣ c:ꜥ p:t p:mꜣꜥ d', 'mꜣꜥt:0-4'),
  (39, 'ꜥnḫ·i', 'ankhi', 'p:ꜥnḫ c:n c:ḫ s:·i', 'ꜥnḫ:0-2 ·i:3'),
  (40, 'im·s', 'imes', 'p:i p:m s:·z', 'm:0-1 ·s:2'),
 ]},
# 6  w41-w49  I am Hu who does not perish
{'l': "I · Hu · who-does-not · perish-he · in · my-name · this · of · Ba",
 'i': "I am Hu, who does not perish, in this my name of Ba.",
 'n': "ink 'I am' again. ḥw 'Hu' is the wick ḥ and the chick w, with a flat bar with a curl at one end (Aa13, approximate), the roll (Y1) and the seated god as classifiers: Hu, the god of the creator's commanding word. iwty is the sign of the two arms (D35, approximate; the same bump-bar Budge's type uses for n) here writing iwt, with t and two strokes y, and a small bird (G37, approximate) as classifier: the negative relative adjective, 'who does not' (Budge: àt, 'never'). sk·f is written as sk·i in line 2, with a stroke and the horned viper ·f: after iwty the verb takes a suffix that points back to the one described, iwty sk·f 'who does not perish', literally 'who-not perishes-he'. m rn·i pwy 'in this my name' is the owl, then r, n and the man with hand to mouth with ·i, and pwy 'this, that' (p, w, two reeds) after the noun and its suffix. n bꜣ 'of Ba' is the genitive n and the ram with the incense bowl, a stroke and the seated god: here bꜣ is a name, 'Ba'. A name is part of the one who bears it; a name that lasts keeps its bearer from perishing.",
 'words': [
  (41,) + INK,
  (42, 'ḥw', 'Hu', 'p:ḥ p:w d d d', 'ḥw:0-4'),
  (43, 'iwty', 'iuty', 'p:iwt c:t p:y d', 'iwty:0-3'),
  (44, 'sk·f', 'sekef', 'c:s p:sk c:k d d s:·f', 'sk:0-4 ·f:5'),
  (45,) + M,
  (46, 'rn·i', 'reni', 'p:r p:n d s:·i', 'rn:0-2 ·i:3'),
  (47, 'pwy', 'puy', 'p:p p:w p:y p:y', 'pwy:0-3'),
  (48,) + N,
  (49, 'bꜣ', 'ba', 'd l:bꜣ d d', 'bꜣ:0-3'),
 ]},
# 7  w50-w58  I came into being by myself with Nu
{'l': "came-into-being-I · myself · together-with · Nu · in · my-name · that · of · Khepri",
 'i': "I came into being by myself together with Nu, in that name of mine, Khepri.",
 'n': "ḫpr·n·i is the scarab ḫpr (L1) with r, water n, the n of the sḏm·n·f, and ·i: 'I came into being, I have come into being'. ḏs·i 'myself' is the cobra ḏ and the bolt s (said s) with ·i: ḏs 'self', here 'by myself'. ḥnꜥ 'together with' is the wick ḥ, water n and U15 for ꜥ. nw 'Nu' is written as in line 3. m rn·(i) pw 'in that my name': rn is r, n and the man with hand to mouth; the seated man of the suffix ·i is not printed, and Budge supplies [à] in his transliteration only, so the reading shows it in brackets. pw is the demonstrative after its noun, as pwy in line 6; Budge gives it no English. Budge's numeral 7 stands before pw, so line 7 begins there. n ḫpri 'of Khepri' is the genitive and the scarab with r, the reed i and the seated god. The name ḫpri, 'he who comes into being', is made from ḫpr: the god who came into being by himself bears the name of coming into being.",
 'words': [
  (50,) + KHPRNI,
  (51, 'ḏs·i', 'djesi', 'p:ḏ p:z s:·i', 'ḏs:0-1 ·i:2'),
  (52,) + HNA,
  (53,) + NW,
  (54,) + M,
  (55, 'rn·(i)', 'reni', 'p:r p:n d', 'rn:0-2'),
  (56,) + PW,
  (57,) + N,
  (58,) + KHPRI,
 ]},
# 8  w59-w62  I came into being in them as Ra
{'l': "came-into-being-I · in-them(?) · as · Ra",
 'i': "I came into being in them (?) as Ra.",
 'n': "ḫpr·n·i as before. im·sn is the reed and the owl, m written im before a suffix, with ·sn 'them' (the bolt s, said s, water n and plural strokes). Budge prints '(sic)' after his transliteration: nothing plural has gone before for 'them' to refer to, and he translates 'in it'. The scribe may have meant im·s 'in it', as in line 5, referring to the name, but the papyrus writes im·sn and it is translated as it stands; the sense is doubtful. m rꜥ 'as Ra' is the owl, then r, U15 for ꜥ, the sun disc with a stroke and the seated god. Atum, Khepri and Ra are the one sun-god at evening, morning and noon, and the speaker claims all three.",
 'words': [
  (59,) + KHPRNI,
  (60, 'im·sn', 'imsen', 'p:i p:m s:·z s:n d', 'm:0-1 ·sn:2-4'),
  (61,) + M,
  (62, 'rꜥ', 'Ra', 'p:r p:ꜥ d d d', 'rꜥ:0-4'),
 ]},
# 9  w63-w65  I am the lord of light (end of Ani's Spell 85)
{'l': "I · the-lord · of-light",
 'i': "I am the lord of light.",
 'n': "ink 'I am'; nb 'lord' is the basket nb. sšp 'light' is the sign šsp (O42, approximate), a fenced enclosure, with p as complement and the sun with hanging rays (N8, approximate) as classifier: šsp written for sšp 'light, brightness', as elsewhere in the papyrus; nb sšp is a direct genitive, 'lord of light'. Ani's scribe ends Spell 85 here; other papyri go on with a longer text, which Budge prints from Naville's edition as an Appendix, and it is left out. The spell ends where it began, with the speaker as the sun, giver of light.",
 'words': [
  (63,) + INK,
  (64, 'nb', 'neb', 'p:nb', 'nb:0'),
  (65, 'sšp', 'seshep', 'p:šsp c:p d', 'sšp:0-2'),
 ]},
# 10  w66-w69  title of Spell 83
{'p': True,
 'l': "making · transformations · into · the-Bennu",
 'i': "Taking the form of the Bennu.",
 'n': "The papyrus writes the whole title in red. irt ḫprw m as in Spell 85, but the classifier after ḫprw is here a seated god (A40, approximate), where the title of Spell 85 has a standing mummy. bnw 'the Bennu' is the foot b, water n, the pot nw with the chick w as complement, and the heron with two long plumes at the back of its head (G31, approximate) as classifier, written as in Spell 77 (Budge: bennu, 'phoenix'). The Bennu is the heron of Heliopolis, a form of the sun-god that came into being by itself at the beginning of the world.",
 'words': [
  (66,) + IRT,
  (67,) + KHPRW,
  (68,) + M,
  (69, 'bnw', 'Benu', 'p:b p:n p:nw c:w d', 'bnw:0-4'),
 ]},
# 11  w70-w77  said by Ani, in peace
{'p': True,
 'l': "said · by · the-Osiris · the-scribe · Ani · true-of-voice · in · peace",
 'i': "Said by the Osiris, the scribe Ani, true of voice, in peace:",
 'n': "Here ḏd in is in black: Budge prints no overline over it. ḏd in Wsir sš ꜣny mꜣꜥ-ḫrw as in Spell 85, with the same reed over water for in. m ḥtp 'in peace' is the bevelled sign m (Aa15) and the loaf on a reed mat (R4), which writes ḥtp by itself. The phrase is said of the dead man, at rest and content in the world beyond.",
 'words': [
  (70,) + DD,
  (71,) + IN,
  (72,) + WSIR,
  (73,) + SS,
  (74,) + ANY,
  (75,) + MAAKHRW,
  (76, 'm', 'em', 'p:m', 'm:0'),
  (77, 'ḥtp', 'hetep', 'l:ḥtp', 'ḥtp:0'),
 ]},
# 12  w78-w83  I flew up in the first time
{'l': "flew-up-I · in · the-primeval-time(?) · came-into-being-I · as · Khepri",
 'i': "I flew up in the first time (?); I came into being as Khepri.",
 'n': "pꜣ·n·i is the flying pintail pꜣ (G40), a wing (H5, approximate) as the classifier of flying, water n and ·i: the sḏm·n·f of pꜣi 'fly', as in Spells 82 and 77 (Budge: 'I came into being'). pꜣwt is the same bird pꜣ, the chick w, t, and as classifiers a long loaf (X4, approximate), a round loaf (X6, approximate) and plural strokes: taken as the word for the first age, the time of the beginning, which borrows the loaves of pꜣt, a kind of bread; m is 'in' of time. Budge reads 'unformed matter', and the sense is not secure. The sound-play pꜣ … pꜣwt, 'flew … first time', is probably deliberate. ḫpr·n·i 'I came into being' as in Spell 85; Budge's numeral 2 stands between the scarab and the r, and the word keeps line 1. m ḫpri 'as Khepri' is the owl, the scarab, r, the reed i and the seated god. The Bennu was the first being to alight on the mound that rose out of the waters.",
 'words': [
  (78, 'pꜣ·n·i', 'paeni', 'p:pꜣ d p:n s:·i', 'pꜣi:0-1 sḏm·n·f:2 ·i:3'),
  (79,) + M,
  (80, 'pꜣwt', 'paut', 'p:pꜣ p:w p:t d d d', 'pꜣwt:0-5'),
  (81,) + KHPRNI,
  (82,) + M,
  (83,) + KHPRI,
 ]},
# 13  w84-w89  I grew as a plant, I hid as the tortoise
{'l': "grew-I · as · a-plant(?) · hid-I · as · the-tortoise",
 'i': "I grew as a plant (?); I hid myself as the tortoise.",
 'n': "rd·n·i is the mouth r, a flat sign coded the hand d (D46, approximate), an unidentified sign, a teardrop loop with a stroke rising from its top and falling to the right (coded Aa2 as a placeholder; it looks like a sprouting plant), and Y1a as classifiers, with water n and ·i: the sḏm·n·f of rd 'grow'. m 'as'. rd is the same group without n and ·i, taken as a noun, 'what grows, a plant' (Budge: 'plants'); the reading of the noun is doubtful. štꜣ·n·i is the pool š (N37, approximate), t, a cup (W10, approximate) that is not read, as in štꜣ·k 'your secrets' in Spell 44, the vulture ꜣ and Y1a, with n and ·i: štꜣ 'hide, be hidden', 'I hid myself' (Budge: 'I am hidden'). m štꜣ 'as the tortoise': the same letters š, t, ꜣ, with a tortoise seen from above (I2, approximate) and a stroke as classifier: the tortoise, whose usual name is štw, is spelled here like štꜣ 'hidden', a play on words, 'I hid as the Hidden One'. A plant pushing up out of the soil and a tortoise drawing back into its shell are two more pictures of life hidden and coming forth.",
 'words': [
  (84, 'rd·n·i', 'redeni', 'p:r p:d d d p:n s:·i', 'rd:0-3 sḏm·n·f:4 ·i:5'),
  (85,) + M,
  (86, 'rd', 'red', 'p:r p:d d d', 'rd:0-3'),
  (87, 'štꜣ·n·i', 'shetaeni', 'p:š p:t d p:ꜣ d p:n s:·i', 'štꜣ:0-4 sḏm·n·f:5 ·i:6'),
  (88,) + M,
  (89, 'štꜣ', 'sheta', 'p:š p:t p:ꜣ d d', 'štꜣ:0-4'),
 ]},
# 14  w90-w94  I am the grain of every god
{'l': "I · the-grain(?) · of · god · every",
 'i': "I am the grain (?) of every god.",
 'n': "ink 'I am'. dꜣ is the hand d (D46, approximate), the vulture ꜣ, a long thin bar with a hooked end (coded the throw-stick T14, approximate; Aa13 is possible), and a small circle with plural strokes, the classifier of grains and small round things. The word is not otherwise known in the published parts; the classifiers point to something made of grains, seed or matter, as Budge's 'atoms' does too: the reading is doubtful, and 'grain' is a guess. n nṯr nb 'of every god' is the genitive, the flag with the seated god and the basket nb, 'every' after its noun; Budge's numeral 3 stands before nb, and line 3 begins there. If the guess is right, the speaker is the seed from which every god grows.",
 'words': [
  (90,) + INK,
  (91, 'dꜣ', 'da', 'p:d p:ꜣ d d d', 'dꜣ:0-4'),
  (92,) + N,
  (93,) + NTR,
  (94, 'nb', 'neb', 'p:nb', 'nb:0'),
 ]},
# 15  w95-w106  I am this yesterday of the four
{'l': "I · yesterday · this · of · the-four · uraei · seven · these · which(?) · came-into-being · in · the-East",
 'i': "I am this yesterday of the Four, and of these seven uraei which came into being in the East (?),",
 'n': "ink 'I am'. sf 'yesterday' is the folded cloth s, f and the sun as classifier; pn 'this' is p and n after its noun: 'this yesterday', the day just gone, out of which today comes. n 'of'. ifdw is the reed, f, a flat sign coded the hand d (D46, approximate) and w, with four strokes as classifier: 'the four', the four sides or quarters, as in Spell 82. iꜥrwt 'uraei' is the reed, the low flat sign U15 for ꜥ, r, a second U15 that repeats ꜥ (a complement, not read twice), t, w and three rearing cobras (I12), the plural (Budge: àārātu). sfḫ 'seven' is the numeral, seven strokes; ipt 'these' is the reed, p and t, the plural demonstrative in its feminine form, agreeing with iꜥrwt (Budge: àpt). No n stands between ifdw and iꜥrwt; both nouns are taken as depending on the one n 'of'. The next n is water alone, taken as the relative adjective nty 'which' with its t and y not written; it could be the genitive again, and the construction is doubtful. ḫpr 'came into being' is the scarab with r. iꜣbt 'the East' is the emblem of the East (R15, approximate) with b, t and the hill-country (N25, approximate). The four quarters and the seven uraei guard the sun's rising; the speaker is the 'yesterday' from which each new day is born.",
 'words': [
  (95,) + INK,
  (96, 'sf', 'sef', 'p:s p:f d', 'sf:0-2'),
  (97, 'pn', 'pen', 'p:p p:n', 'pn:0-1'),
  (98,) + N,
  (99, 'ifdw', 'ifdu', 'p:i p:f p:d p:w d d', 'ifdw:0-5'),
  (100, 'iꜥrwt', 'iarut', 'p:i p:ꜥ p:r c:ꜥ p:t p:w d d d', 'iꜥrt:0-8'),
  (101, 'sfḫ', 'sefekh', 'n:sfḫ', 'sfḫ:0'),
  (102, 'ipt', 'ipet', 'p:i p:p p:t', 'ipt:0-2'),
  (103, 'n(ty)', 'nety', 'p:n', 'nty:0'),
  (104, 'ḫpr', 'kheper', 'p:ḫpr c:r', 'ḫpr:0-1'),
  (105,) + M,
  (106, 'iꜣbt', 'iabet', 'p:iꜣb c:b p:t d', 'iꜣbtt:0-3'),
 ]},
# 16  w107-w111  the great one who illuminates the Henmemet
{'l': "the-great-one · who-illuminates · the-Henmemet · with · his-body",
 'i': "the great one who lights up the Henmemet with his body.",
 'n': "wr 'the great one' is the swallow wr (G36, approximate) with r as complement, used as a noun; Budge supplies '[I am]', and it is taken as still part of what the speaker says he is, after ink. sḥḏ is the folded cloth s and the mace ḥḏ (T3, approximate) with the cobra ḏ twisted round it as one sign, a complement, and the sun as classifier: the causative of ḥḏ 'be bright', the participle 'who illuminates'. ḥnmmt 'the Henmemet' is the sun with hanging rays (N8, approximate), which writes ḥnmm, the owl m twice as complement, t, and as classifiers a kneeling figure with hand at the face (A2, approximate), a seated figure (A40, approximate; it could be the seated woman B1) and a stroke; Budge's numeral 4 stands between the owls and t, and the word keeps line 3 (Budge: hamemet). m ḏt·f 'with his body' is the owl, then the cobra ḏ, t, a stroke and ·f: ḏt 'body, person' (Budge prints t'et here with no dot, ḏ-t; the titles' t'eṭ is ḏ-d). The Henmemet are beings who live in the sun's light, and the sun lights them with his own body.",
 'words': [
  (107, 'wr', 'wer', 'p:wr c:r', 'wr:0-1'),
  (108, 'sḥḏ', 'sehedj', 'p:s p:ḥḏ c:ḏ d', 'sḥḏ:0-3'),
  (109, 'ḥnmmt', 'henememet', 'p:ḥnmm c:m c:m p:t d d d', 'ḥnmmt:0-6'),
  (110,) + M,
  (111, 'ḏt·f', 'djetef', 'p:ḏ p:t d s:·f', 'ḏt:0-2 ·f:3'),
 ]},
# 17  w112-w115  he is a god against Seth
{'l': "a-god · (is)-he · against(?) · Seth",
 'i': "He is a god against Seth (?).",
 'n': "nṯr pw is the flag with the seated god, and p with w: nṯr pw 'he is a god', a sentence with pw 'it is' (the same pw could be the demonstrative, 'that god'). stẖ 'Seth' is s, t, a plain rectangle (coded O39, approximate) and the seated god: the rectangle stands where other spellings of the name have the pool ẖ (N37), and it is read so; no Seth-animal is printed (Budge: Sut). m before it may be 'as' or 'against': Budge reads 'god he is as Set', but the next sentence puts Thoth 'between them', which suits two opponents, so m is taken as 'against', as with words of hostility; the reading is doubtful. 'He' may be the great one of the line before, the sun, set against Seth, the god of disorder.",
 'words': [
  (112,) + NTR,
  (113,) + PW,
  (114,) + M,
  (115, 'stẖ', 'Seth', 'p:s p:t p:ẖ d', 'stẖ:0-3'),
 ]},
# 18  w116-w127  Thoth is between them
{'l': "Thoth · (is) · between-them · in · judging(?) · that · of · the-Foremost · of-Sekhem · together-with · the-bas · of-Heliopolis",
 'i': "Thoth is between them, in that judging (?) of the Foremost of Sekhem, together with the bas of Heliopolis.",
 'n': "ḏḥwty 'Thoth' is the ibis on its standard (G26), which writes the name, with t and two oblique strokes y as complements (approximate: the marks under the standard are cramped). r imytw·sn 'between them': r is the mouth; imytw is the crossed planks im (Z11) with the owl m, two strokes y, t and w, and ·sn: the preposition r imytw 'between', made from the nisba imy (Budge: er ami-tu-sen, with '[decided]' under er and 'concerning them'; no verb is written). Budge's numeral 5 stands before m. wptw is a pair of curved horns (F13, approximate), which writes wp, with p as complement, t, w, the crossed sticks (Z9), the classifier of splitting and separating, and the seated man: a noun from wpi 'part, judge between', 'judging, judgement' (Budge: àptu, 'judgment'); the w and the seated man are not explained, and the reading is doubtful. twy 'that' is t, w and two reeds, the feminine demonstrative after its noun. n ḫnty sḫm 'of the Foremost of Sekhem': ḫnty is the jar-stand ḫnt (W17, approximate) with n, t and two strokes y; sḫm is the bolt s (said s), the placenta ḫ, the owl m, then a bump-bar (coded Aa13, approximate) standing where Spell 1 has the emblem ḫm (R22): as in Spell 88, where the same sign stands in the same name, it is taken as not read; then the house (O1, approximate) and the town sign as classifiers. ḥnꜥ 'together with'. bꜣw 'the bas' is three jabirus in one group (G30), the plural of bꜣ, with a stroke. iwnw 'Heliopolis' is the pillar iwn (O28, approximate) with nw and the town sign. Thoth, the judge of the gods, stands between the two rivals; the Foremost of Sekhem, the Horus of Letopolis, and the bas of Heliopolis sit in judgement with him.",
 'words': [
  (116, 'ḏḥwty', 'Thoth', 'l:ḏḥwty c:t c:y', 'ḏḥwty:0-2'),
  (117,) + R,
  (118,) + IMYTWSN,
  (119,) + M,
  (120, 'wptw', 'wepetu', 'p:wp c:p p:t p:w d d', 'wpi:0-5'),
  (121, 'twy', 'tuy', 'p:t p:w p:y p:y', 'twy:0-3'),
  (122,) + N,
  (123, 'ḫnty', 'khenty', 'p:ḫnt c:n c:t p:y', 'ḫnty:0-3'),
  (124, 'sḫm', 'Sekhem', 'p:z p:ḫ p:m d d d', 'sḫm:0-5'),
  (125,) + HNA,
  (126, 'bꜣw', 'bau', 'l:bꜣw d', 'bꜣ:0-1'),
  (127, 'iwnw', 'Iunu', 'p:iwn c:nw d', 'iwnw:0-2'),
 ]},
# 19  w128-w130  the flood between them
{'l': "the-flood(?) · (is) · between-them",
 'i': "The flood (?) is between them.",
 'n': "nwy is water n, the adze nw (U19, approximate), the pot nw and the chick w as complements, two reeds y, and as classifiers three lines of water, a canal (N36, approximate), a small strip of land (N21, approximate) and a stroke: nwy 'water, flood', spelled as in Spell 17. Budge's numeral 6 stands between the reeds and the water lines, and the word keeps line 5. r imytw·sn 'between them' as in line 4 (Budge prints àmmi-tu-sen here, ami-tu-sen there, for the same signs). Budge reads ennui as 'sailing', 'sailing among them', which would need the verb nꜥi with its ꜥ; as written it reads 'the flood (is) between them', a sentence with no verb, and the sense is doubtful. It may be the water that parts the two rivals, or the waters the speaker crosses to reach the gods.",
 'words': [
  (128, 'nwy', 'nuy', 'c:n p:nw c:nw c:w p:y c:y d d d d', 'nwy:0-9'),
  (129,) + R,
  (130,) + IMYTWSN,
 ]},
# 20  w131-w133  I have come, I have appeared, I am an akh
{'l': "have-come-I · appeared-am-I · an-akh-am-I",
 'i': "I have come; I have appeared in glory, I am an akh.",
 'n': "ii·n·i 'I have come' is the sign ii (M18, approximate), a reed with walking legs, the reed as complement, the walking legs (D54) as classifier, then water n and ·i: the sḏm·n·f of ii 'come'. ḫꜥ·kwi is the hill with the rays of the rising sun (N28, approximate), ḫꜥ, with U15 for ꜥ and Y1a, and the stative ending ·kwi 'I (am)', the basket k, the chick w and the seated man: 'I have appeared (in glory)', said of a king on his throne and of the sun on the horizon. ꜣḫ·kwi is the crested ibis ꜣḫ (G25) with ḫ as complement and Y1a, and ·kwi, here ending in a stroke for the seated man: 'I am an akh, I am glorious'. Budge's numeral 7 stands after it, and line 7 begins with the next word.",
 'words': [
  (131, 'ii·n·i', 'iieni', 'p:ii c:i d p:n s:·i', 'ii:0-2 sḏm·n·f:3 ·i:4'),
  (132, 'ḫꜥ·kwi', 'khakwi', 'p:ḫꜥ c:ꜥ d s:·k s:w s:i', 'ḫꜥ:0-2 ·kwi:3-5'),
  (133, 'ꜣḫ·kwi', 'akhkwi', 'p:ꜣḫ c:ḫ d s:·k s:w s:i', 'ꜣḫ:0-2 ·kwi:3-5'),
 ]},
# 21  w134-w137  strong and divine among the gods
{'l': "strong-am-I · divine-am-I · among · the-gods",
 'i': "I am strong, I am divine among the gods.",
 'n': "wsr·kwi 'I am strong' is the head and neck of a jackal on a staff (F12, approximate), wsr, with s and r, the low flat sign U15 as classifier, and ·kwi, as in Spell 79. nṯri·kwi 'I am divine' is the flag nṯr with t and r as complements, two oblique strokes for the final i of nṯri, Y1a as classifier, and ·kwi: the stative of nṯri 'be divine', spelled as in Spell 86 (Budge: neteri-kuà). m-m 'among' is the owl twice and the arm ꜥ (D36), the compound preposition in its later spelling. nṯrw 'the gods' is the flag written three times, the plural. The statives say what the speaker has now become: his arrival among the gods is complete.",
 'words': [
  (134, 'wsr·kwi', 'weserkwi', 'p:wsr c:s c:r d s:·k s:w s:i', 'wsr:0-3 ·kwi:4-6'),
  (135, 'nṯri·kwi', 'netjerikwi', 'p:nṯr c:t c:r p:i d s:·k s:w s:i', 'nṯri:0-4 ·kwi:5-7'),
  (136, 'm-m', 'em-em', 'p:m p:m p:ꜥ', 'm-m:0-2'),
  (137, 'nṯrw', 'netjeru', 'l:nṯr d d', 'nṯr:0-2'),
 ]},
# 22  w138-w141  I am Khonsu (end of Ani's Spell 83)
{'l': "I · Khonsu · who-drives-back(?) · all",
 'i': "I am Khonsu, who drives back (?) everyone.",
 'n': "ink 'I am'. ḫnsw 'Khonsu' is the placenta ḫ, water n, the plant sw and the seated god (Budge: Khensu). dndn is the hand d (D46, approximate) and water n written twice, with an unidentified horned animal lying down, shown as head, long upright horns and forequarters (coded Aa2 as a placeholder; it may be an ibex or a gazelle), the low flat sign U15 and plural strokes as classifiers: a reduplicated verb, taken as a participle, 'who drives back' (Budge: ṭenṭen, 'repulsing'); the word is not otherwise known in the published parts, and the sense is doubtful. nbw 'all, everyone' is the basket nb with w and a stroke, nb 'every, all' used as a noun. Ani's scribe ends Spell 83 here; other papyri add a rubric of directions, which Budge prints from Naville's edition as an Appendix, and it is left out. Khonsu, 'the Traveller', is the moon god of Thebes; the butting horned animal suits a word for driving enemies off.",
 'words': [
  (138,) + INK,
  (139, 'ḫnsw', 'Khonsu', 'p:ḫ p:n p:sw d', 'ḫnsw:0-3'),
  (140, 'dndn', 'deneden', 'p:d p:n p:d p:n d d d', 'dndn:0-6'),
  (141, 'nbw', 'nebu', 'p:nb p:w d', 'nb:0-2'),
 ]},
]
