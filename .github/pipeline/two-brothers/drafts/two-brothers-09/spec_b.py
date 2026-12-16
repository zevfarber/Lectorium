"""Drafter's decisions, Moldenke lines 171-188 (established words w313-w565). Words not listed here use gen.COMMON
(+ spec_a.COMMON_EXTRA)."""

N_TO = ('n', 'en', 'p:n', 'n:0')          # the preposition 'to, for, by, from' (not the genitive)
NUMNOTE_ONLY = None


def _join(reading, say, roles, morph):
    return {'reading': reading, 'say': say, 'roles': roles, 'morph': morph, 'q': ''}


WORDS = {
    # l. 171
    320: ('in tw·f', 'in tuf', 'p:in c:n p:t p:w s:·f', 'ini:0..1 tw:2..3 ·f:4'),
    325: ('mnꜥt', 'menat', 'p:mn c:n p:ꜥ p:t d', 'mnꜥt:0..4'),
    326: ('ḫnmmt', 'khenememet', 'p:ḫ p:n p:m p:m d d d', 'ḫnmmt:0..6'),
    # l. 172
    344: ('rnn·f', 'renenef', 'p:r p:n p:n s:·f', 'rnn:0..2 ·f:3'),
    # l. 173
    351: ('mrwt', 'merut', 'p:mr c:r p:w p:t d', 'mri:0..4'),
    358: ('wnwt', 'wenut', 'p:wn c:n c:nw p:t d d d', 'wnwt:0..6'),
    361: ('dhn·f', 'dehenef', 'p:d p:h d p:n d d s:·f', 'dhn:0..5 ·f:6'),   # the scribe's d for n
    # l. 174
    363: ('šps', 'shepes', 'l:šps d d', 'šps:0..2'),
    365: ('kš', 'Kush', 'p:k p:š d d d', 'kš:0..4'),
    # l. 175
    395: ('skm·f', 'sekemef', 'p:s p:km c:m d s:·f', 'skm:0..3 ·f:4'),
    396: ('rnpwt', 'renput', 'l:rnpt c:t d d', 'rnpt:0..3'),
    # l. 176
    412: ('pt', 'pet', 'p:p p:t d', 'pt:0..2'),
    # l. 177
    419: ('nꜣy·i', 'nayi', 'p:n p:ꜣ p:y p:y d s:·i', 'pꜣy:0..4 ·i:5'),
    420: ('srw', 'seru', 'l:sr p:w d d', 'sr:0..3'),
    428: ('ꜥm', 'am', 'p:ꜥ p:mꜣ c:ꜣ c:m d d d', 'ꜥm:0..6'),
    # l. 178
    442: ('wpt', 'wepet', 'p:wp c:p d p:t d d', 'wpi:0..5'),
    443: ('ḥnꜥ·st', 'henaset', 'p:ḥ p:n p:ꜥ s:·s s:t', 'ḥnꜥ:0..2 ·st:3..4'),
    444: ('m-bꜣḥ·sn', 'em-bahsen', 'p:m l:bꜣḥ d s:·s s:n d', 'm-bꜣḥ:0..2 ·sn:3..5'),
    448: ('ḫrw', 'kheru', 'l:ḫrw c:w d', 'ḫrw:0..2'),
    # l. 179
    466: {'reading': 'mꜥbꜣ', 'say': 'maaba', 'roles': 'n:mꜥbꜣ n: n:', 'morph': 'mꜥbꜣ:0..2', 'num': 30},
    471: ('nw', 'nu', 'p:nw d', 'ny:0..1'),
    472: ('kmt', 'Kemet', 'p:km p:t d', 'kmt:0..2'),
    # l. 180
    476: N_TO,
    477: ('ꜥnḫ', 'ankh', 'p:ꜥnḫ c:n c:ḫ', 'ꜥnḫ:0..2'),
    484: ('st·f', 'setef', 'l:st c:t d d s:·f d', 'st:0..3,5 ·f:4'),
    487: ('mniwt', 'meniut', 'p:mn c:n p:i p:w p:t d d d', 'mni:0..7'),
    488: ('iw', 'iu', 'l:iw d', 'iwi:0..1'),
    # l. 181
    492: ('ḥtp', 'hetep', 'l:ḥtp c:t c:p d d d', 'ḥtp:0..5'),
    493: ('in', 'in', 'p:i p:n', 'in:0..1'),
    494: ('kꜣ', 'ka', 'l:kꜣ d', 'kꜣ:0..1'),
    498: ('qꜣgꜣbw', 'Qagabu', 'p:q p:ꜣ d d p:g p:ꜣ p:b p:w d d d', 'qꜣgꜣbw:0..10'),
    507: ('ḥri', 'Heri', 'l:ḥr p:i d', 'ḥri:0..2'),
    509: ('mr-m-ipt', 'Mer-em-ipet', 'p:mr c:r d p:m p:i p:p p:t d d', 'mr-m-ipt:0..8'),
    # l. 182
    512: ('innꜣ', 'Inena', 'p:in c:n p:n p:ꜣ d d', 'innꜣ:0..5'),
    514: ('nb', 'neb', 'p:nb', 'nb:0'),
    523: ('ḏd', 'djed', 'p:ḏ p:d d d', 'ḏd:0..3'),
    # l. 183
    528: ('ḏḥwty', 'Thoth', 'l:ḏḥwty c:t c:y d', 'ḏḥwty:0..3'),
    529: ('iry', 'iri', 'p:i p:r p:y d d d', 'iry:0..5'),
    530: ('ḫrꜣwt', 'kheraut', 'p:ḫ p:r p:ꜣ p:w p:t d d', 'ḫrꜣ:0..6'),
    # l. 184
    543: ('sty-mr-n-ptḥ', 'Seti-Merenptah', 'l:sty c:y c:y p:mr p:n p:p p:t p:ḥ d', 'sty-mr-n-ptḥ:0..8'),
    # l. 185
    553: ('sꜣ-nswt', 'sa-nesut', 'l:nsw p:t c:n l:sꜣ d d', 'nswt:0..2 sꜣ:3..5'),
    # ll. 186-188
    558: {'reading': 'mḏw sfḫ', 'say': 'medju sefekh', 'roles': 'n:mḏw n:sfḫ n: n: n: n: n: n:',
          'morph': 'mḏw:0 sfḫ:1..7', 'num': 17},
    560: ('ḥtp', 'hetep', 'l:ḥtp', 'ḥtp:0'),
    561: {'reading': 'dyw', 'say': 'diu', 'roles': 'n:dyw n: n: n: n:', 'morph': 'dyw:0..4', 'num': 50},
    564: ('ḥwt-nṯr', 'hut-netjer', 'l:nṯr l:ḥwt c:t d', 'ḥwt-nṯr:0..3'),   # reviewer: the known ḥwt is 'filth'
    565: {'reading': 'ḥmw ḫmnw', 'say': 'hemu khemenu',
          'roles': 'n:ḥmw n: n:ḫmnw n: n: n: n: n: n: n: n: n:',
          'morph': 'ḥmw:0..1,6..7 ḫmnw:2..5,8..11', 'num': 48},
}

RESTORED = {}

HR_SA = _join('ḥr-sꜣ', 'her-sa', 'p:ḥr c:r d l:sꜣ d', 'ḥr:0..2 sꜣ:3..4')
WDA = _join('wḏꜣ', 'wedja', 'p:w p:ḏꜣ c:ꜣ d d d d d', 'wḏꜣ:0..7')
IR = _join('ir', 'ir', 'p:ir', 'ir:0')
N = _join('n', 'en', 'p:n', 'n:0')
N_F = _join('n·f', 'nef', 'p:n s:·f', 'n:0 ·f:1')

GROUPS = {
    371: [([(371, 0, 3), (372, 0, 2)], HR_SA)],
    391: [([(391, 0, 3), (392, 0, 2)], HR_SA)],
    474: [([(474, 0, 5), (475, 0, 3)], WDA)],
    510: [([(510, 0, 1)], IR), ([(510, 1, 2)], N)],
    527: [([(527, 0, 1)], IR), ([(527, 1, 3)], N_F)],
}

UNITS = [
 {'w': 318, 'ln': 171,
  'l': "then-one · (was) · bringing · him · and-one · (was) · giving · to-him · nurse · nursemaids",
  'i': "He was brought, and he was given a nurse and nursemaids.",
  'n': ("wn·in·tw (in red) ḥr in tw·f 'then one brought him': in 'bring' (the ring on a stand W25 in, n) with tw·f "
        "'him' (t, w, ·f), the Late Egyptian dependent pronoun after an infinitive, as at line 137; Moldenke reads "
        "ȧntu + tuf. iw·tw ḥr dit n·f 'one gave to him'. mnꜥt 'nurse' (the draughtboard Y5 mn, n, ꜥ, t, the seated "
        "woman), Moldenke's menât. ḫnmmt 'nursemaids' (the hatched disk ḫ, n, two owls m, a small sign approximated by "
        "D27, the breast, the seated woman, strokes), Moldenke's khenemmu 'waiting-women'; the word runs from his page "
        "48 to page 49. No 'and' is written between the two nouns.")},
 {'w': 327, 'ln': 171,
  'l': "and-one · (was) · rejoicing · in · the · land · entire",
  'i': "There was rejoicing throughout the land.",
  'n': ("iw·tw (with the seated king) ḥr nhm 'one rejoiced': nhm (n, the shelter h, an unsounded ꜣ, owl, w, the man "
        "with hand to mouth, the kneeling man, the seated woman, strokes), as at line 138. m pꜣ tꜣ ḏr·f 'in the whole "
        "land', as at line 156. Moldenke files the ḥr before nhm as 'in order to'; it is the ḥr of ḥr + infinitive.")},
 {'w': 334, 'ln': 172,
  'l': "and-one · sat · on · making · day · good · and-one · (was) · coming-to-be · in · rearing-him",
  'i': "His majesty sat down to hold a feast day, and he set about bringing the child up (?).",
  'n': ("iw·tw ḥms 'one sat': ·tw with the seated king; ḥms (N41 ḥm, the bolt s, the man on a chair approximated by "
        "A50) with no ḥr written. ḥr irt hrw nfr 'making a good day', i.e. holding a feast: irt 'make' (the eye, r, t); "
        "hrw 'day' (the shelter h written first, r, w, the sun, stroke); nfr 'good' (F35, f, r) with a seated king as "
        "classifier, which Moldenke says is borrowed from a neighbouring word, unsounded. iw·tw ḥr ḫpr m rnn·f: ḫpr "
        "'come to be' (scarab, r, w) + m + rnn·f (r, n, n, ·f): rnn 'rear, bring up (a child)', with ·f 'him', 'one came "
        "to be rearing him' (?). Moldenke reads renen-f 'his name' and gives the sense 'gave the child a name'; the "
        "signs spell no verb 'give' (ḫpr is the scarab), so the reading here takes rnn as the verb (?).")},
 {'w': 345, 'ln': 173,
  'l': "and · majesty-his · life · prosperity · health · (was) · loving · him · to · excellence · twice",
  'i': "His majesty, life, prosperity, health, loved him very much,",
  'n': ("iw ḥm·f ꜥ.w.s ḥr mrwt n·f 'his majesty loved him': iw + noun subject + ḥr + infinitive; mrwt 'loving' (the "
        "hoe U6 mr, r, w, t, the man with hand to mouth), the infinitive of mri, as at line 139; n·f (n, ·f) is taken "
        "as its object 'him' (?), as Moldenke's en-f. r iqr sp-sn 'very much': r iqr 'to excellence' (reed, the mat q, "
        "r, roll) with sp-sn 'twice' (the ring O50 sp, two strokes), as in the earlier parts.")},
 {'w': 356, 'ln': 173,
  'l': "in · the · hour · and-one · (was) · appointing-him · king's-son · noble · of · Kush",
  'i': "and at once he appointed him king's son of Kush (?).",
  'n': ("The papyrus writes dhd (the hand d twice); read dhn 'appoint, promote', as Moldenke does ('written dehad by a "
        "mistake of the scribe'): d, the shelter h, an unsounded ꜣ, the second hand standing for n, the looped curve "
        "approximated by V1, the man with a stick, ·f 'him'. m tꜣ wnwt 'in the hour', i.e. at once (the hare wn, n, the "
        "pot nw, t, the star, the sun, stroke), set with this clause (?); it could close the one before. iw·tw (with "
        "the seated king) ḥr dhn·f, with no r 'as' written before the title. sꜣ-nswt 'king's son' (the sedge nsw, t, n, "
        "written first out of respect; the pintail duck sꜣ, stroke), the title of the king's viceroy in the south; šps "
        "'noble' (the seated noble with the flail, stroke) follows, with a small kneeling man above the n, which "
        "Moldenke takes with šps; it is unsounded here. Kš 'Kush', Nubia (the basket k, the pool š, t, a stick "
        "approximated by T14, the three hills N25), Moldenke's Kesht 'Ethiopia, Nubia'; the t is unsounded.")},
 {'w': 366, 'ln': 174, 'p': True,
  'l': "now · as-for · after · days · many · after · this",
  'i': "Now many days after this,",
  'n': ("In red: ḫr ir m-ḫt hrw qnw ḥr-sꜣ nn, as at line 156. ḥr-sꜣ is printed as two groups (the face, r, stroke; the "
        "sꜣ-sign, stroke) and joined here into one word, as at line 156.")},
 {'w': 374, 'ln': 174,
  'l': "then · majesty-his · life · prosperity · health · (was) · causing-him · as · prince · of · the · land · entire",
  'i': "his majesty, life, prosperity, health, made him crown prince of the whole land.",
  'n': ("wn·in ḥm·f ꜥ.w.s ḥr dit·f r rpꜥt: dit 'cause, put, make' (hand, t; a small arc taken as a broken w, "
        "unsounded) with ·f 'him'; r 'as', 'into (the office of)'. rpꜥt 'hereditary prince, crown prince' (r, p, ꜥ, t, "
        "a tilted oval approximated by H8, the seated noble with the flail, stroke), Moldenke's repât. n pꜣ tꜣ ḏr 'of "
        "the whole land': ḏr (the bundle M36 ḏr, r) without ·f, as Late Egyptian allows (pꜣ tꜣ ḏr).")},
 {'w': 386, 'ln': 175, 'p': True,
  'l': "now · as-for · after · days · many · after · this · and · completed-he · years · many · as · prince · in · land · entire",
  'i': "Now many days after this, when he had spent many years as crown prince of the whole land,",
  'n': ("In red: ḫr ir m-ḫt hrw qnw ḥr-sꜣ nn, with ḥr-sꜣ again two groups joined here; Moldenke prints hrw in "
        "square brackets, restored, with its r set over the whole group. iw skm·f rnpwt qnw 'when he had completed many "
        "years': iw + sḏm·f, a clause of circumstance; skm 'complete, spend (time)' (the folded cloth s, the crocodile "
        "skin I6 km, m, roll, ·f), Moldenke's seqem 'to spend, pass (time)'. rnpwt 'years' (the palm-rib M4 rnp, t, "
        "stroke, strokes) and qnw 'many' are in red and printed wholly or partly in brackets, restored. m rpꜥt 'as crown prince'; m pꜣ "
        "tꜣ ḏr·f 'in the whole land' (tꜣ and ḏr·f in red; the dotted bar and stroke of tꜣ restored).")},
 {'w': 403, 'ln': 176,
  'l': "then · majesty-his · life · prosperity · health · (was) · flying · to · the · sky",
  'i': "his majesty, life, prosperity, health, flew up to the sky.",
  'n': ("wn·in ḥm·f ꜥ.w.s ḥr pwy r tꜣ pt 'then his majesty flew to the sky': the old king's death, told as the king's "
        "flight to heaven. pwy 'fly' (p, w, two reeds, the wing) as the splinter's flight at line 167; pt 'sky' (p, t, "
        "the sky N1). Papyrus page 19 has begun at line 174 (Moldenke's 'XIX. 1').")},
 {'w': 413, 'ln': 176,
  'l': "then-one · (was) · saying · cause · bring-one · to-me · my · officials · great · of · majesty-his · life · prosperity · health · (that) · cause-I · know · about · matters · all · happening · to-me",
  'i': "Then he (the new king) said, 'Have my great officials of his majesty, life, prosperity, health, brought to me, so that I may let them know all the things that have happened to me.'",
  'n': ("wn·in·tw (in red) ḥr ḏd 'then one said': ·tw 'one' is the new king, Bata, now on the throne. imi in·tw n·i "
        "'cause that one bring to me': imi (reed, owl, G20) + in·tw (the ring W25 in, n, t, w), Moldenke's ȧntu 'to be "
        "brought'. nꜣy·i srw ꜥꜣyw n ḥm·f 'my great officials of his majesty': nꜣy·i the plural possessive article with "
        "·i 'my' (n, ꜣ, two reeds, strokes, the kneeling man); srw 'officials' (a man with a staff approximated by A21 "
        "sr, w, the kneeling man, strokes), Moldenke's seru 'chieftains'; ꜥꜣyw 'great' (O29, ꜥ, ꜣ, two reeds, w, roll, "
        "strokes) as at line 154; n ḥm·f 'of his majesty' names the king whose officials they are, the new king himself. "
        "di·i ꜥm m sḫrw nb ḫpr m-di·i 'that I may let (them) know all the matters that happened to me': di·i (hand, "
        "the kneeling man), a sḏm·f of purpose; ꜥm 'know' (arm, sickle, ꜣ, m, w, eye, strokes); m 'about'; sḫrw "
        "'matters' (s, ḫ, r, w, roll, strokes); nb with t; ḫpr 'happened' (scarab, r, w), a participle; m-di·i 'with "
        "me' (owl, hand, the kneeling man).")},
 {'w': 434, 'ln': 178,
  'l': "and-one · (was) · bringing · to-him · wife-his",
  'i': "His wife was brought to him,",
  'n': ("iw·tw ḥr in n·f tꜣy·f ḥmt 'one brought him his wife': iw·tw and ḥr are printed in square brackets, restored. "
        "in 'bring' (the ring W25, an n printed as a dotted line); n·f 'to him'; tꜣy·f ḥmt 'his wife', the Noble "
        "Lady.")},
 {'w': 440, 'ln': 178,
  'l': "and-he · (was) · judging · with-her · before-them",
  'i': "and he contended with her in judgement before them,",
  'n': ("iw·f ḥr wpt ḥnꜥ·st 'he judged with her': wpt (the horns F13 wp, p, an unsounded w, t, a short stroke, the "
        "man with hand to mouth), the infinitive of wpi 'open; judge', with ḥnꜥ 'with', 'contend at law with', "
        "Moldenke's ȧput 'disclose, explain'; ḥnꜥ·st (the wick ḥ, n, ꜥ, ·st). m-bꜣḥ·sn 'before them' (owl; a long "
        "sign approximated by D53, the phallus bꜣḥ, roll; ·sn), the great officials.")},
 {'w': 445, 'ln': 178,
  'l': "and-one · (was) · doing · voice · among-them",
  'i': "and they gave their judgement (?).",
  'n': ("iw·tw ḥr ir ḫrw im·sn 'one made a voice among them' (?): ir (the eye, r) + ḫrw 'voice' (the oar P8 ḫrw, w, "
        "the man with hand to mouth), Moldenke's ȧr kheru 'to pass sentence'; im·sn 'among them' or 'with them'. "
        "'They agreed' and 'they gave judgement' are both possible; the English follows Moldenke's sense (?).")},
 {'w': 450, 'ln': 179,
  'l': "and-one · (was) · bringing · to-him · his · brother · elder · and-he · (was) · making-him · (as) · prince · in · his · land · entire",
  'i': "His elder brother was brought to him, and he made him crown prince of his whole land.",
  'n': ("iw·tw ḥr in n·f pꜣy·f sn ꜥꜣ 'one brought him his elder brother': Anubis; pꜣy·f sn ꜥꜣ as in the earlier "
        "parts (sn 'brother', the arrow T22 sn, the kneeling man; ꜥꜣ 'elder'). iw·f ḥr dit·f r rpꜥt 'he made him crown "
        "prince': dit·f (hand, t, w, ·f) as at line 174, here with w written, Moldenke's du-tuf 'him'. m pꜣy·f tꜣ ḏr·f "
        "'in his whole land'.")},
 {'w': 465, 'ln': 179,
  'l': "and-he · thirty · of · year · as · king · of · Egypt",
  'i': "He was king of Egypt for thirty years.",
  'n': ("iw·f 30 n rnpt m nswt n Kmt 'he (was) thirty years as king of Egypt': a clause without a verb. The numeral "
        "30 (three hobbles V20, each 10) is set over n, 'thirty of years', said mꜥbꜣ; rnpt 'year' (the palm-rib M4 "
        "rnpt, t, stroke). m nswt 'as king' (the sedge nsw, t, n, the seated king). nw 'of' (the pot nw, stroke), the "
        "old plural form of the genitive. Kmt 'Egypt', the Black Land (the crocodile skin I6 km, t, the town sign), "
        "said Kemet as in part 07.")},
 {'w': 473, 'ln': 180,
  'l': "and-he · departed(?) · from(?) · life",
  'i': "Then he departed (?) from life.",
  'n': ("The papyrus writes ∩∩∩, the sign of 30, after wḏꜣ; read it as the classifier of wḏꜣ, as Moldenke does ('by "
        "a mistake … the determinative having been taken from the preceding line', where 30 stands over n): it is "
        "joined to wḏꜣ here and unsounded. iw·f wḏꜣ 'he went, departed' (the quail chick w, the fire-drill approximated "
        "by U28 ḏꜣ, ꜣ, two reeds, unsounded), Moldenke's uzai 'to depart', with no ḥr. n ꜥnḫ 'from life' (?): n (set "
        "under the ∩∩∩) and ꜥnḫ 'life' (the ankh, n printed in brackets as restored, the hatched disk ḫ). The king, "
        "Bata, dies; Moldenke's English has 'then he departed this life'. The n may belong to the scribe's slip.")},
 {'w': 478, 'ln': 180,
  'l': "and · his · brother · elder · stood · in · place-his · day · of · mooring",
  'i': "His elder brother took his place on the day of his death.",
  'n': ("iw pꜣy·f sn ꜥꜣ ꜥḥꜥ r st·f 'his elder brother stood in his place': iw (reed, quail chick) + noun subject + "
        "ꜥḥꜥ 'stand' (the mast P6, ꜥ, legs) with no ḥr; r 'at, in'. st·f 'his place' (the seat Q1 st, t, the house; a "
        "second t; ·f; a coil w printed high, unsounded), Moldenke's ȧst-tuf; the second t and the w are not "
        "explained. hrw n mniwt 'the day of mooring': mni 'moor, come to land', said of the dead ending life's voyage "
        "(the draughtboard Y5 mn, n, reed, w, t, a mooring post approximated by P11, the man with a stick, the house), "
        "Moldenke's 'day of landing, i.e. death'. Papyrus line 180 runs on to the colophon. The tale ends here.")},
 {'w': 488, 'ln': 180, 'p': True,
  'l': "come · it-is · well · in · peace",
  'i': "It has come (to its end), well and in peace,",
  'n': ("The scribe's closing words (colophon). iw pw nfr m ḥtp 'it has come, well, in peace': iw 'come' written "
        "with the walking legs alone (the second pair restored by Moldenke, in red), Moldenke's iu 'to be finished'; "
        "pw (p, w) 'it is' (the copula; Moldenke lists 'pe' with p alone, and the coil printed high may belong to the "
        "word before). nfr 'well' (F35, f, r); m ḥtp 'in peace' (the offering mat R4 ḥtp, t, p, w, roll, the kneeling "
        "man), Moldenke's hetepu 'satisfaction'. The formula says that the copy is finished.")},
 {'w': 493, 'ln': 181,
  'l': "by · ka · of · scribe · (of) · treasury · Qagabu · of · treasury · of · Pharaoh · life · prosperity · health · scribe · Hori · scribe · Meremipet",
  'i': "by (the) ka of the scribe of the treasury Qagabu, of the treasury of Pharaoh, life, prosperity, health, the scribe Hori (and) the scribe Meremipet.",
  'n': ("in kꜣ n 'by the ka of', i.e. for the person of: in 'by' (reed, n), Moldenke's ȧn 'by'; kꜣ 'ka' (the raised "
        "arms D28, stroke), Moldenke's 'person (really soul)'. sš pr-ḥḏ 'scribe of the treasury': sš 'scribe' (the "
        "scribe's palette, water-pot and pen Y3) and pr-ḥḏ 'treasury', literally 'the White House' (house, the mace T3 "
        "ḥḏ, house), set side by side without n. Qꜣgꜣbw (q, ꜣ, a man with raised arms and an unidentified tall sign "
        "approximated by Aa28, both unsounded (?); the g-sign W11, ꜣ, b, w, the looped curve, strokes, the kneeling "
        "man), Moldenke's Qagabu; a foreign-looking name in group-writing, its reading and form uncertain. n pr-ḥḏ n "
        "pr-ꜥꜣ 'of the treasury of Pharaoh'. sš Ḥri 'the scribe Hori' (the falcon ḥr, reed, the kneeling man), "
        "Moldenke's Ḥerȧ; sš Mr-m-ipt 'the scribe Meremipet' (the hoe U6 mr, r, the man with hand to mouth, owl m, "
        "reed, p, t, the house, the kneeling man), Moldenke's Meremȧpt. The readings and English forms of all three "
        "names are uncertain.")},
 {'w': 510, 'ln': 182,
  'l': "made · by · scribe · Ennana · the · lord · of · this · book",
  'i': "Made by the scribe Ennana, the owner of this book.",
  'n': ("ir n sš Innꜣ 'made by the scribe Ennana': ir 'made', the passive participle (the eye), and n 'by' (n) are "
        "printed as one group (eye over n) and are divided here into two words. Innꜣ (the ring W25 in, n printed "
        "dotted, n, ꜣ, the ring with two strokes O50, the kneeling man), Moldenke's Ȧnana, 'the author or copyist of "
        "this papyrus'; O50 is the sign Moldenke calls 'a sign of reduplication' and is unsounded here; the name is "
        "given in English as Ennana, the form this edition uses for the copyist. pꜣ nb n pꜣy sḫꜣw 'the lord (owner) "
        "of this book': nb (the basket alone); pꜣy 'this' (pꜣ, ꜣ, two strokes); sḫꜣw 'writing, book' (the scribe's "
        "outfit Y3 read sḫꜣ, w, the looped cord approximated by V12, strokes), Moldenke's sekhaiu 'books'.")},
 {'w': 518, 'ln': 182,
  'l': "as-for · the · who · he · (is) · speaking · against · this · book · makes · for-him · Thoth · companion · (of) · fighting",
  'i': "As for whoever speaks against this book, Thoth will be an adversary to him.",
  'n': ("ir pꜣ nty iw·f ḥr ḏd 'as for the one who speaks': ir 'as for' (reed, r); pꜣ nty 'the one who'; iw·f ḥr ḏd "
        "(ḏd: the tall teardrop approximated by I10, d, a slanting stroke, the man with hand to mouth; Moldenke prints a "
        "dashed stroke after it, taken as a verse point). m pꜣy sḫꜣw 'against this book' (m 'against'). ir n·f "
        "Ḏḥwty iry ḫrꜣwt 'Thoth will make for him a companion of quarrelling', i.e. will be his adversary: ir (the eye) "
        "and n·f (n, ·f) are printed as one group (eye over n over f) and are divided here into the verb and 'for "
        "him'; Ḏḥwty 'Thoth' (the ibis on a standard G26, t, two strokes, the seated god); iry 'companion' (reed, r, "
        "two strokes, a seated figure with a forked staff approximated by A47, roll, the man approximated by A1), as at "
        "line 128; ḫrꜣwt 'quarrelling, fighting' (a group approximated by Aa1 D21 ḫr, ꜣ, w, t, two strokes, the man "
        "with a stick), as at line 94, Moldenke's kherauti 'to punish'. This is the last line of the colophon; a rule "
        "follows in the print.")},
 {'w': 531, 'ln': 184, 'p': True,
  'l': "bearer · fan · on · king's · right · prince · king's-scribe · overseer · army · great(?) · king's-son · noble · Seti-Merenptah",
  'i': "The fan-bearer on the king's right hand, the hereditary prince, the royal scribe, the general, the great (?), the noble king's son Seti-Merenptah.",
  'n': ("Papyrus page 20: the titles and name of the papyrus's owner, not part of the tale. "
        "ṯꜣy ḫwy 'fan-bearer': ṯꜣy 'carry' (a duck approximated by G47 ṯꜣ, ꜣ, two reeds, a long sign approximated by "
        "D53); ḫwy 'fan' (a plume on a staff approximated by S37 ḫw, two reeds, the seated figure), Moldenke's zai "
        "khui. ḥr wnmy nswt 'on the king's right': ḥr (restored); nswt (sedge, t, n, seated figure) written first out "
        "of respect; wnmy 'right (hand)' (a feather on a pole approximated by R14, which Moldenke's glossary uses for "
        "wnm; owl m; the looped curve approximated by V1; n, restored), Moldenke's unem. rpꜥt 'hereditary prince' "
        "(D21 and Q3 restored). sš-nswt 'royal scribe' (the sedge before the scribe's outfit). mr mšꜥ 'overseer of the "
        "army, general': mr (a lying bird approximated by the vulture G14, read mr, Moldenke's mer 'commander'), the "
        "title imy-r written with mr alone; mšꜥ 'army' (the kneeling bowman, the kneeling man). sr 'great, chief (?)' (the standing man with a staff approximated by A21), "
        "Moldenke's ser 'oldest'. sꜣ-nswt šps 'noble king's son' (the sedge, t, n, the pintail duck, stroke; the "
        "seated noble with the flail, stroke). The name is in a cartouche, printed faint: Sty-mr-n-Ptḥ (the Seth "
        "animal approximated by E20 for Sty 'Seti', two reeds, the hoe U6 mr, a dark lens printed under it and "
        "approximated by D21, read n (?), p, t, ḥ for Ptḥ 'Ptah', the seated figure), Moldenke's Seti-mer-Ptaḥ, 'Seti, "
        "the beloved of Ptah'. The reading Merenptah, with n, rests on taking the lens as n; the reading is "
        "uncertain.")},
 {'w': 544, 'ln': 185,
  'gap': "Papyrus verso line 1 (Moldenke's line 185): the owner's name after his titles, a hatched stretch about five signs long (Moldenke: 'totally effaced').",
  'l': "bearer · fan · on · king's · right · king's-scribe · overseer · army · great(?) · king's-son · noble · […]",
  'i': "The fan-bearer on the king's right hand, the royal scribe, the general, the great (?), the noble king's son […].",
  'n': ("The verso (the back of the papyrus, Moldenke's 'Verso. 1') repeats the owner's titles, without rpꜥt: ṯꜣy ḫwy "
        "ḥr wnmy nswt, sš-nswt, mr mšꜥ, sr, sꜣ-nswt šps, as in line 184. The second sign of ṯꜣy, the two reeds of ḫwy, "
        "ḥr, and the stroke of šps are printed in square brackets, restored; sꜣ-nswt has a second seated figure after "
        "the stroke. The name that followed is lost: Moldenke prints a hatched block about five signs wide and says "
        "the name is 'totally effaced'; his English supplies Seti-Merenptah from line 184. A rule follows in the print.")},
 {'w': 556, 'ln': 186, 'p': True,
  'l': "loaves · large · seventeen",
  'i': "Large loaves: 17.",
  'n': ("Three short memoranda on the verso, an account of bread, the last things printed in the papyrus. ꜥqw "
        "'loaves, bread' (a bird approximated by G35 ꜥq, q, w, a loaf approximated by X4, strokes) as at line 8; ꜥꜣ "
        "'large' (O29, roll). 17: one hobble (10) and seven strokes, said mḏw sfḫ, 'ten (and) seven'; Moldenke gives "
        "the number but no reading.")},
 {'w': 559, 'ln': 187,
  'l': "loaves · offering-loaves · fifty",
  'i': "Loaves, ḥtp-loaves: 50.",
  'n': ("ꜥqw 'loaves'; ḥtp (the offering mat R4, a loaf on a mat), Moldenke's 'hetep-bread, a loaf in the shape of this "
        "sign'. 50: five hobbles (three over two), said dyw.")},
 {'w': 562, 'ln': 188,
  'l': "loaves · of · temple · forty-eight",
  'i': "Loaves of the temple: 48.",
  'n': ("ꜥqw n ḥwt-nṯr 'loaves of the temple': ḥwt-nṯr 'temple', literally 'god's house' (the cloth on a pole nṯr, "
        "written first out of respect; the enclosure O6 ḥwt, t, the house). 48: two rows each of two hobbles and four "
        "strokes, said ḥmw ḫmnw, 'forty (and) eight'. This is the last word of the papyrus.")},
]


# ---- Reviewer, pass 1 (2026-12-16): corrections to the units, applied as exact replacements (each must match once) ----
def _fix(units, w, field, old, new):
    u = [x for x in units if x['w'] == w]
    assert len(u) == 1, w
    assert u[0][field].count(old) == 1, (w, field, old)
    u[0][field] = u[0][field].replace(old, new)


_fix(UNITS, 334, 'n', "Moldenke reads renen-f 'his name' and gives the sense 'gave the child a name'; the signs spell no verb 'give' (ḫpr is the scarab), so the reading here takes rnn as the verb (?).",
     "Moldenke reads renen-f 'his name', files ḫpr here as 'to make' and gives the sense 'gave the child a name'; but "
     "ḫpr is 'come into being, become', not 'make', so the reading here takes rnn 'rear' as the verb after ḫpr m (?). "
     "The reading is doubtful.")
_fix(UNITS, 356, 'i', "he appointed him king's son of Kush (?)", "he appointed him noble king's son of Kush (?)")
_fix(UNITS, 374, 'l', "causing-him · as · prince", "causing-him · (as) · prince")
_fix(UNITS, 374, 'n', "ḥr dit·f r rpꜥt:", "ḥr dit·f rpꜥt:")
_fix(UNITS, 374, 'n', "with ·f 'him'; r 'as', 'into (the office of)'.",
     "with ·f 'him'; no r 'as' is written before rpꜥt (nor at line 179): 'made him (into) crown prince'.")
_fix(UNITS, 386, 'n', "m pꜣ tꜣ ḏr·f 'in the whole land' (tꜣ and ḏr·f in red;",
     "m tꜣ ḏr·f 'in the whole land', here without pꜣ (tꜣ and ḏr·f in red;")
_fix(UNITS, 450, 'n', "iw·f ḥr dit·f r rpꜥt 'he made him crown prince': dit·f (hand, t, w, ·f) as at line 174, here with w written, Moldenke's du-tuf 'him'.",
     "iw·f ḥr dit·f rpꜥt 'he made him crown prince', with no r written: dit·f (hand, t, w, ·f) as at line 174, here "
     "with w written, Moldenke's du-tuf 'him'; t, w, ·f may instead be the dependent pronoun tw·f 'him' after the "
     "infinitive di, as in tw·f at line 171 (?).")
_fix(UNITS, 465, 'n', "the old plural form of the genitive.",
     "the old plural form of the genitive, which Late Egyptian also writes after a singular noun.")
_fix(UNITS, 478, 'i', "on the day of his death.", "on the day of mooring (his death).")
_fix(UNITS, 493, 'l', "by · ka · of", "for(?) · ka · of")
_fix(UNITS, 493, 'i', "by (the) ka of the scribe", "for (?) the ka of the scribe")
_fix(UNITS, 493, 'n', "in kꜣ n 'by the ka of', i.e. for the person of: in 'by' (reed, n), Moldenke's ȧn 'by';",
     "in kꜣ n 'for the ka of' (?), i.e. dedicated to the persons named: in (reed, n), Moldenke's ȧn 'by', is taken as "
     "the preposition n 'to, for' written with the reed, as Late Egyptian sometimes writes n before a noun (?); the "
     "next line names the copyist ('made by the scribe Ennana'), so 'by' would make these three the makers as well; "
     "Moldenke's 'by' is the alternative;")


# ---- Reviewer, pass 2 (2026-12-16): further corrections, same method ----
_fix(UNITS, 559, 'i', "Loaves, ḥtp-loaves: 50.", "Loaves, hetep-loaves: 50.")
