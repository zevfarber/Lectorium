#!/usr/bin/env python3
"""Review pass 1 for ani-078-c: exact-string edits to spec078c.py (each old string must occur exactly once).
No sign code or sign order is touched. Afterwards: python3 build078c.py spec078c.py && python3 check078c.py"""
import sys

SPEC = '/home/user/Lectorium/.github/pipeline/ani/drafts/ani-078-c/scripts/spec078c.py'
src = open(SPEC, encoding='utf-8').read()

E = []  # (old, new)

# --- TOP about: "before the lord of eternity" did not match the translation of line 58
E.append(("and ends raised high before the lord of eternity.",
          "and ends raised high, calling on the lord of eternity."))

# --- lemmas: ḥnwty is already filed as the dual of the known ḥnwt 'horn' (Spell 93); drop the new lemma, broaden ḥnwt
E.append((""" 'ḥnwty': "the (two) horns (noun, dual; written ḥnty with the horn and horn-like strips as classifiers, the same spelling as ḥnty 'far end'; spd ḥnwty 'sharp of horns'; Budge: ḥenti, 'horns')",\n""", ""))
E.append((""" 'ḫnty': "also ḫntyw,""",
          """ 'ḥnwt': "also written ḥnty, with the horn and horn-like strips as classifiers, the same signs as ḥnty 'far end' (dual: spd ḥnwty 'sharp of horns'; Budge: ḥenti, 'horns')",\n 'ḫnty': "also ḫntyw,"""))

# --- U0: wḏ with the chick as complement; wḏ n 'command (someone)'; the two reeds of dgi
E.append(("'l': \"(iw)-commands · for-me · Horus · lift · your-faces · (iw)-see-you · me\",",
          "'l': \"(iw)-commands · to-me · Horus · lift · your-faces · (iw)-see-you · me\","))
E.append(("'i': \"Horus commands, for my sake: Lift up your faces! And you will see me.\",",
          "'i': \"Horus commands me: Lift up your faces, and you will see me!\","))
E.append(("Budge's utu-nà is split into wḏw and n·i (q re-indexed). wḏw is a thin upright with a knotted top, the cord on a stick wḏ (V24, approximate), the chick w and Y1a: wḏ 'command', a sḏm·f with a w it does not need, as ḏdw in part 1, with the dative n·i 'for me' standing before the noun subject ḥr 'Horus' (the falcon and the seated god), as a pronoun dative must.",
          "Budge's utu-nà is split into wḏ and n·i (q re-indexed). wḏ is a thin upright with a knotted top, the cord on a stick wḏ (V24, approximate), with the chick w as its complement (Budge reads it: utu) and Y1a: wḏ 'command', a sḏm·f, with the dative n·i standing before the noun subject ḥr 'Horus' (the falcon and the seated god), as a pronoun dative must. wḏ n is 'give an order to': 'Horus commands me', and what follows are his words, which the speaker passes on to the gods; Budge takes n·i as 'for me', on my behalf, which is also possible."))
E.append(("the classifier of carrying, and U15: fꜣi 'lift'",
          "the classifier of carrying, and U15, both classifiers: fꜣi 'lift'"))
E.append(("the vulture ꜣ, two reeds (not read) and the eye over plural strokes as classifier",
          "the vulture ꜣ, two reeds (the i of dgi, left out of the reading as in Spell 15) and the eye over plural strokes as classifier"))
E.append(("((1, 0, 3), 'wḏw', 'wedju', 'p:wḏ p:w d', 'wḏ:0-2', {'q': '0-1-2'}),",
          "((1, 0, 3), 'wḏ', 'wedj', 'p:wḏ c:w d', 'wḏ:0-2', {'q': '0-1-2'}),"))

# --- U3: one stroke, not plural strokes
E.append(("and the stroke after it is taken as the end of this word, as its plural strokes (the word keeps line 48).",
          "and the stroke after it is taken as the end of this word, a classifier like the stroke at the end of ḫntyw (the word keeps line 48)."))

# --- U4: whose 'his'
E.append(("'His' is Horus's, whose messenger the speaker is; 'them' are the guardians.",
          "'Them' are the guardians. 'His' may take up Osiris, named just before, or Horus, whose messenger the speaker is; the horns turned against Seth in the next clause suit Horus, the avenger of his father, and he is taken to be meant."))

# --- U5: ḥnwty from the known ḥnwt; spd ḥnwty an epithet of the possessor
E.append(("the three consonants spelled out before the sign they complement; 'sharp', an adjective after nrw·f, said of Horus.",
          "the three consonants spelled out before the sign they complement; 'sharp', the adjective, which with the noun after it makes an epithet in apposition to the ·f of nrw·f: it describes Horus, not the terror."))
E.append(("ḥnty is the wick ḥ, a lying horn with a short upright (F16, approximate), water n, t and two strokes y, and two long wavy horn-like strips (coded U38, approximate): the spelling of ḥnty 'the far ends' in parts 1 and 2, but here, after spd, taken as ḥnwty 'the (two) horns', with the horn as classifier (Budge: ḥenti, 'with horns'): spd ḥnty 'sharp of horns', the adjective with a noun after it naming the part.",
          "ḥnwty is the wick ḥ, a lying horn with a short upright (F16, approximate), water n, t and two strokes y, and two long wavy horn-like strips (coded U38, approximate): the same signs as ḥnty 'the far ends' in parts 1 and 2, but here, after spd, read ḥnwty, the dual of ḥnwt 'horn', as in Spell 93 (where it is written with the horn alone); its w is not written, the strokes y give the dual ending, and the horn and the strips are classifiers (Budge: ḥenti, 'with horns'). 'Sharp of far ends' gives no sense. spd ḥnwty 'sharp of horns' is the adjective with a noun after it naming the part."))
E.append(("(40, 'ḥnty', 'henty', 'p:ḥ d p:n p:t p:y d d', 'ḥnwty:0-6'),",
          "(40, 'ḥnwty', 'henuty', 'p:ḥ d p:n p:t p:y d d', 'ḥnwt:0-6'),"))

# --- U8: the classifier of sṯni is probably part 1's clump with a bird
E.append(("(coded Z11 and G32, approximate; no code fits) and Y1a as classifiers",
          "(coded Z11 and G32, approximate; no code fits), probably the clump with a bird that classifies ṯni in part 1 (coded M15 there), and Y1a as classifiers"))

# --- U9: kwi may be anticipation
E.append(("Budge's numeral 52 stands before it, and the word keeps line 51; doubtful.",
          "Budge's numeral 52 stands before it, and the word keeps line 51; doubtful. The scribe may instead have written kwi too early, in anticipation of ii·kwi, and it would then not be read."))

# --- U11: sꜣw has no plural marking; the genitive alternative
E.append(("sꜣw 'guardian', here a plural in apposition to sḫmw (Budge: 'of those who guard'); his numeral 53 stands after it.",
          "sꜣw 'guardian(s)', with no plural strokes (the stroke and U15 are classifiers): taken as a plural in apposition to sḫmw, 'the powers …, the guardians …'; it could also be one more genitive, 'the ways of the guardians of the horizon' (Budge: 'of those who guard'). His numeral 53 stands after it."))

# --- U12: wḏt, the w is the complement of wḏ
E.append(("have-done · I · the-commands\",", "have-done · I · the-command\","))
E.append(("wḏwt is the cord on a stick wḏ (V24, approximate) with w, two lying hands d (D46, approximate) as complements, written for ḏ as in later copies, t, Y1a and a stroke: wḏt 'command' in the plural, 'the commands' (Budge: utuṭṭet), the w taken as the plural ending; the hand is written twice, perhaps by a slip.",
          "wḏt is the cord on a stick wḏ (V24, approximate) with the chick w and two lying hands d (D46, approximate) as complements, the hand written for ḏ as in later copies, then t, Y1a and a stroke: wḏt 'command', the noun from wḏ, 'what was commanded' (Budge: utuṭṭet, 'the commands'). The w is the complement of wḏ, as in line 46, not a plural ending, and no plural strokes are written; the hand is written twice, perhaps by a slip."))
E.append(("(91, 'wḏwt', 'wedjut', 'p:wḏ p:w c:ḏ c:ḏ p:t d d', 'wḏ:0-6'),",
          "(91, 'wḏt', 'wedjet', 'p:wḏ c:w c:ḏ c:ḏ p:t d d', 'wḏ:0-6'),"))

# --- U15: no claimed scribal slip; the square is taken as the type's sign for ẖ
E.append(("'n': \"The papyrus writes st-p, with the square stool p (Q3) where the name has ẖ; read stẖ, 'Seth' (Budge: Sut). stẖ is the bolt s, t, the square and the seated god; a few lines before, the name has a plain rectangle in that place. ispw is",
          "'n': \"ispw is"))
E.append(("and n, water n, the genitive 'of', begins line 55. Seth,",
          "and n, water n, the genitive 'of', begins line 55. stẖ 'Seth' is the bolt s, t, a small square (coded the stool p, Q3, from the print) and the seated god (Budge: Sut). The square stands where the name has ẖ: in line 49 the same place holds a plain rectangle, and elsewhere in this edition a hatched one (N37); all are taken as Budge's type for the sign ẖ (the same square stands in the name in the Spell 125 introduction). If it were the stool p, the scribe would have slipped, but the print cannot show which. Seth,"))
E.append(("(108, 'stẖ', 'Seth', 'p:z p:t p:p d', 'stẖ:0-3'),",
          "(108, 'stẖ', 'Seth', 'p:z p:t p:ẖ d', 'stẖ:0-3'),"))

# --- U17: ḫmt 'intention' (known lemma), not ḫm 'not know'
E.append(("(which)-has-made · Horus · in · not-knowing(?) · of-his-father · Osiris\",",
          "(which)-has-made · Horus · in · the-intention(?) · of-his-father · Osiris\","))
E.append(("'i': \"So may I make them know the plans of the gods that Horus made without the knowledge (?) of his father Osiris.\",",
          "'i': \"So may I make them know the plans of the gods that Horus made as his father Osiris intended (?).\","))
E.append(("the sign ḫm (R22, approximate), written three times: ḫm 'not know', here as the word filed in this edition as ḫmt 'without' (?), after m, 'in the not-knowing of', 'without the knowledge of' (?) (Budge: χemt, 'at the instance of'); the reading and the sense are doubtful.",
          "the sign ḫm (R22, approximate), written three times, the ḫ a complement set before it: ḫmt 'think, intend', here the noun 'thought, intention', after m: m ḫmt itf·f 'by the intention of his father', that is, as his father purposed (Budge: χemt, 'at the instance of'). Why the sign is written three times is not clear. The same sign writes ḫm 'not know', which would give 'without the knowledge of his father' and set Horus's plans against Osiris, which nothing in the spell suggests; the reading is doubtful."))
E.append(("(121, 'ḫmt', 'khemet', 'c:ḫ d p:t p:ḫm d d', 'ḫm:0-5'),",
          "(121, 'ḫmt', 'khemet', 'c:ḫ d p:t p:ḫm d d', 'ḫmt:0-5'),"))
E.append(("The messenger lays before the gods what Horus has planned.",
          "The messenger lays before the gods what Horus planned as his father wished."))

bad = 0
for old, new in E:
    n = src.count(old)
    if n != 1:
        print('NOT ONCE', n, old[:90]); bad += 1
        continue
    src = src.replace(old, new)
if bad:
    sys.exit('nothing written')
open(SPEC, 'w', encoding='utf-8').write(src)
print('applied', len(E), 'edits')
