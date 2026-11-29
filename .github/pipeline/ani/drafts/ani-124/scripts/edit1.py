#!/usr/bin/env python3
"""Review pass 1 edits to spec124.py (string replacements; each old string must occur exactly once).
Run from drafts/ani-124:  python3 scripts/edit1.py && python3 scripts/build124.py scripts/spec124.py && python3 scripts/check124.py
Sign codes and their order are never touched: only readings, says, roles' tr labels, lemmas, l, i and n."""
import sys

P = '/home/user/Lectorium/.github/pipeline/ani/drafts/ani-124/scripts/spec124.py'
s = open(P).read()

E = [
# U2 · l · house says "the-Osiris" for Wsir N
("'l': \"said · by · Osiris · the-scribe · Ani · true-of-voice\"",
 "'l': \"said · by · the-Osiris · the-scribe · Ani · true-of-voice\""),
# U3 · l/i/n · house writes (iw); iw sḏm·f is a present, not "has built"
("{'l': \"(statement) · has-built · for-me · my-ba · a-dwelling(?) · in · Busiris\",\n 'i': \"My ba has built a dwelling (?) for me in Busiris,\",",
 "{'l': \"(iw) · builds · for-me · my-ba · a-dwelling(?) · in · Busiris\",\n 'i': \"My ba builds a dwelling (?) for me in Busiris,\","),
("as a classifier: a sḏm·f after iw, with bꜣ·i 'my ba' as its subject",
 "as a classifier: a sḏm·f after iw, which states what is so (not a past: 'builds', Budge's 'hath builded' would need the sḏm·n·f), with bꜣ·i 'my ba' as its subject"),
# U6 · l
("{'l': \"(statement) · my-dom-palm · (is)-as · Min · over-it\"",
 "{'l': \"(iw) · my-dom-palm · (is)-as · Min · over-it\""),
# U9 · reading · R4 X1 Q3 is the plain writing of ḥtp; no second t: ḥtpw, as Spell 147
("ḥtpt 'offerings' is the offering table ḥtp (R4) with t and p as complements and a loaf (X4, approximate) with plural strokes as classifiers;",
 "ḥtpw 'offerings' is the offering table ḥtp (R4) with t and p as complements and a loaf (X4, approximate) with plural strokes as classifiers: the plural of ḥtp 'offering', its w not written (Budge: ḥetepau), as in Spell 147;"),
("(41, 'ḥtpt', 'hetepet', 'p:ḥtp c:t c:p d d', 'ḥtpt:0-4'),",
 "(41, 'ḥtpw', 'hetepu', 'p:ḥtp c:t c:p d d', 'ḥtp:0-4'),"),
# U13 · reading/lemma/l/i/n · V26 D46 X1 X1 P3 is ꜥḏt in the house (Spell 15, Hymn to Ra), not a slip for mꜥnḏt
("(and)-the-Mandjet-bark · (that)-bring", "(and)-the-Adjet-bark · (that)-bring"),
("It is the Sektet-bark and the Mandjet-bark that bring them to me",
 "It is the Sektet-bark and the Adjet-bark that bring them to me"),
("'n': \"The papyrus writes ꜥnḏt; read mꜥnḏt. The papyrus writes in n·t; read in n·i.",
 "'n': \"The papyrus writes in n·t; read in n·i."),
("In the morning bark the m is left out: the sign ꜥnḏ (V26, approximate), d, t, t and the boat.",
 "ꜥḏt, the morning bark, is the netting-needle sign ꜥḏ (V26, approximate) with the hand d, t twice and the boat, as the published parts read it in Spell 15 and in the Hymn to Ra (Budge: āṭet); the same bark is often named mꜥnḏt, but no m is written, and the reading follows the signs."),
("(70, 'mꜥnḏt', 'Manedjet', 'p:ꜥnḏ c:d p:t c:t d', 'mꜥnḏt:0-4'),",
 "(70, 'ꜥḏt', 'Adjet', 'p:ꜥḏ c:d p:t c:t d', 'ꜥḏt:0-4'),"),
# U14 · l
("{'l': \"(statement)-I · know · I · the-branches · beautiful\"",
 "{'l': \"(iw)-I · know · I · the-branches · beautiful\""),
# U15 · l/i/n · sꜣḫ·i is a sḏm·f with ḥḏt as its object; the i's "with" had no ground in l
("{'l': \"so · doing · for-me · glorifying-me · the-White-Crown · there\",\n 'i': \"So may there be done for me my glorifying (?), with the White Crown there,\",",
 "{'l': \"so · doing · for-me · (that)-glorify · I · the-White-Crown · there\",\n 'i': \"So let it be done for me that I may glorify (?) the White Crown there,\","),
("sꜣḫ 'glorify, make into an effective spirit', with ·i as its object. ḥḏt 'the White Crown' is the mace ḥḏ (T3) with t and the crown itself (S1) as classifier, and im 'there' (reed and owl m) follows it: 'the White Crown (is) there'.",
 "sꜣḫ 'glorify, make into an effective spirit', taken as a sḏm·f, 'that I may glorify', with ḥḏt 'the White Crown' as its object: the mace ḥḏ (T3) with t and the crown itself (S1) as classifier; im 'there' (reed and owl m) closes the clause. sꜣḫ·i may also be the infinitive with ·i as its object, 'my glorifying', and ḥḏt im a clause of its own, 'the White Crown (is) there'; Budge's 'I make myself glorious' is a third way, and none is sure."),
# U17 · lemma · the demonstrative is the house lemma nn (Spell 17, 125 address), not nw 'Nu / look'
("the demonstrative standing alone as a noun, described by n ir ḥtpwt",
 "the demonstrative nw 'these, those' (the house's nn, also written nnw), standing alone as a noun, described by n ir ḥtpwt"),
("(95, 'nw', 'nu', 'p:nw c:nw c:w', 'nw:0-2'),",
 "(95, 'nw', 'nu', 'p:nw c:nw c:w', 'nn:0-2'),"),
# U19 · n · say plainly that T28 stands for ḫ
("ḫr is the block ẖr (T28) with r and the man with hand to mouth: taken as ḫr 'before', of persons;",
 "ḫr is the block ẖr (T28), standing for ḫ as this type also writes the preposition ḫr in Spell 18, with r and the man with hand to mouth: taken as ḫr 'before', of persons;"),
# U20 · l
("{'l': \"speak · the-Henmemet · with · Osiris · Ani\"",
 "{'l': \"speak · the-Henmemet · with · the-Osiris · Ani\""),
# U22 · l/i/n · r + infinitive with its object: 'to make the Osiris Ani true of voice'
("whom-he-passes(?) · (they-are) · for · the-doing · (of)-Osiris · the-scribe · Ani · true-of-voice\",\n 'i': \"As for every god and every goddess whom he passes (?), they are for the Osiris, the scribe Ani, true of voice, to deal with (?),\",",
 "whom-he-passes(?) · (iw)-(they) · to · make · the-Osiris · the-scribe · Ani · true-of-voice\",\n 'i': \"As for every god and every goddess whom he passes (?), they are to make the Osiris, the scribe Ani, true of voice (?)\","),
("iw r ir is iw with no subject written, the preposition r and the eye ir alone: taken as the infinitive, with the Osiris Ani as its subject, 'they are for the doing of the Osiris Ani', that is, they are handed over to him. The whole sentence is doubtful.",
 "iw r ir is iw with no subject written (the gods and goddesses are understood), the preposition r and the eye ir alone, the infinitive of iri 'make' with its t not written: iw … r with an infinitive, 'they are to do'. Its object is the Osiris Ani, and mꜣꜥ-ḫrw after the name is taken as what he is made, 'to make the Osiris Ani true of voice', that is, to vindicate him. mꜣꜥ-ḫrw may also be only the usual epithet after his name, and then the Osiris Ani is the subject of ir, 'they are for the doing of the Osiris Ani', handed over to him. The whole sentence is doubtful."),
# U26 · reading/lemma/l · T28 D21 X1 Y1 Z2 is ẖrt in the house (125 address)
("{'l': \"(statement) · the-portion · of-Osiris · the-scribe",
 "{'l': \"(iw) · the-portion · of-the-Osiris · the-scribe"),
("iw opens an adverbial sentence. ḫrt 'what belongs to one, portion' is the block ẖr (T28) with r, t,",
 "iw opens an adverbial sentence. ẖrt 'what belongs to one, portion' is the block ẖr (T28) with r, t,"),
("(159, 'ḫrt', 'kheret', 'p:ẖr c:r p:t d d', 'ḫrt:0-4'),",
 "(159, 'ẖrt', 'kheret', 'p:ẖr c:r p:t d d', 'ẖrt:0-4'),"),
# U32 · n · r + ṯ with the classifiers is the ordinary short writing of rmṯ, not a slip
("'n': \"The papyrus writes rṯ; read rmṯ 'people': the m is left out. ḏd·f n·i",
 "'n': \"ḏd·f n·i"),
("rmṯ is r and the tethering rope ṯ (V13, approximate), with a kneeling man and a seated woman",
 "rmṯ 'people' is r and the tethering rope ṯ (V13, approximate), the usual short writing of the word, with no m (as in the Hymn to Osiris and Spell 125), with a kneeling man and a seated woman"),
# U34 · l
("{'l': \"have-come · I · Osiris · Ani · true-of-voice",
 "{'l': \"have-come · I · the-Osiris · Ani · true-of-voice"),
]

for old, new in E:
    n = s.count(old)
    if n != 1:
        sys.exit(f'{n} occurrences of: {old[:90]}')
    s = s.replace(old, new)
open(P, 'w').write(s)
print('applied', len(E))
