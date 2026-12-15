# -*- coding: utf-8 -*-
"""The Idalion bronze tablet: units, words, glosses, translations (Lectorium pilot, 2026-12-15).

Each word: (syllables, Greek, morph) where syllables follow Deecke 1884 (source/deecke-1884.txt) and the
Greek follows Buck 1910 (normalized to η/ω). morph = list of (lemma, gloss) or (lemma, gloss, [glyph indices])
when one syllable is shared by two Greek words (Cypriot spelling runs a final consonant into the next word:
to-no-na-si-ku-po-ro-ne = τὸν Ὀνασικύπρων). A numeral is ("#"*n, Greek figure, morph, {"num": n, "say": word}).
Translations (l, i) and notes are Lectorium's own, made from the Greek.
"""

# ---- recurring glosses -------------------------------------------------------------------------------------
KAS = ('κάς', "and — the Cypriot word for καί; you'll see it constantly")
KAS2 = ('κάς', 'and (Cypriot for καί)')
BAS = ('βασιλεύς', 'king — nominative')
A_F = ('ὁ', 'the — nominative feminine (ἁ, Attic ἡ)')
POL = ('πτόλις', 'city — nominative (the old form of πόλις, kept in Cypriot as in Homer)')
POL2 = ('πτόλις', 'city — nominative')
ONASILOI = ('Ὀνάσιλος', 'Onasilos, the physician — dative "to/with Onasilos"')
TOIS = ('ὁ', 'the — dative plural')
KASIG_DAT = ('κασίγνητος', 'brother — dative plural "to the brothers" (in Attic a poetic word; ordinary prose in Cypriot)')
TOS = ('ὁ', 'the — accusative plural masculine (Cypriot τὸς = Attic τούς)')
ANTI = ('ἀντί', 'instead of, in exchange for — the n is unwritten before a consonant (a-ti = ἀ(ν)τί)')
TOI = ('ὁ', 'the — dative singular masculine/neuter')
TAI = ('ὁ', 'the — dative singular feminine')
TO_G = ('ὁ', 'the — genitive singular (Cypriot -ω, Attic τοῦ)')
TO_A = ('ὁ', 'the — accusative singular masculine; the final n is not written before a consonant')
TA_N = ('ὁ', 'the — neuter plural')
EXE = ('ἐξ', 'out of, from — the syllabary cannot end a word in k-s, so ἐξ is spelled e-xe')
ARGYRO = ('ἄργυρος', 'silver — genitive "of silver" (Cypriot -ω)')
TALANTON = ('τάλαντον', 'talent — a large weight of silver; only the first syllable is written, an abbreviation')
EI_OR = ('ἤ', 'or')
EI_IF = ('ἤ', 'if — Cypriot ἤ (Attic εἰ / ἐάν)')
KE = ('κε', 'modal particle (= Attic ἄν) — with ἤ: "if ever"')
SIS = ('τις', 'anyone, someone — Cypriot σις (Attic τις): a t-sound before i became s in this dialect')
EXORYXE = ('ἐξορύσσω', 'drive out, evict — aorist subjunctive "should drive out"; the prefix ἐξ stands as a separate word (tmesis)')
ZAI = ('ζᾶ', 'land — dative (the Cypriot word for γῆ)')
BASILEVOS = ('βασιλεύς', 'king — genitive "of the king" (βασιλῆϝος: Attic βασιλέως, with the old w-sound ϝ still written)')
TA_REL = ('ὁ', 'the (one) — genitive feminine used as a relative: "the (land) which is…"')
IN = ('ἰν', 'in — the Cypriot form of ἐν; its n is unwritten before a consonant, so the sign is just i')
TERXNIJA = ('τέρχνιjα', 'trees, growing things — plural (cf. τέρχνος "young shoot"); the j is the glide the syllabary writes between i and a')
EPIONTA = ('ἔπειμι', 'be on, be upon — participle, neuter plural "being on (it)"; the n is unwritten')
PANTA = ('πᾶς', 'all — neuter plural; the n is unwritten')
EXEN = ('ἔχω', 'have, hold — infinitive (Cypriot -εν, Attic ἔχειν)')
UWAIS = ('ὐϝαῖς', 'ever — in the fixed phrase ὐϝαῖς ζᾶν "for all time"; its origin is obscure')
ZAN = ('ζᾶν', 'time, life (?) — in ὐϝαῖς ζᾶν "for all time"; perhaps related to ζάω "live", but very uncertain')
PEISEI = ('τίνω', 'pay — future "shall pay" (Cypriot πείσει = Attic τείσει)')
PELEKEWAS = ('πέλεκυς', 'axe — here a weight of silver; abbreviated pe, expanded πε(λέκεϝας), accusative plural')
DIMNAIA = ('δίμναιος', 'of two minas — the weight standard, abbreviated ti = δι(μναῖα)')
EDALIA = ('Ἐδάλιος', 'Idalian — abbreviated e = Ἐ(δάλια): reckoned by the Idalian standard')
APU = ('ἀπύ', 'from — Cypriot and Arcadian ἀπύ (Attic ἀπό)')
POS = ('πός', 'toward, up to — Cypriot πός (Attic πρός)')
POEKHOMENON = ('ποέχω', 'reach to, adjoin — middle participle "reaching to" (Cypriot πός + ἔχω, Attic προσέχω)')
ALWO = ('ἄλϝον', 'garden plot — genitive (a Cypriot word; Hesychius glosses its plural "gardens")')
PAIS = ('παῖς', 'child, son')
TODE = ('ὅδε', 'this')
PARENS = 'Letters in round brackets are not written on the tablet; the editors supply them.'


def W(syl, gr, *morph, **kw):
    return dict(syl=syl, gr=gr, morph=list(morph), **kw)


def N(strokes, fig, morph, num, say, note, **kw):
    return dict(syl='#' * strokes, gr=fig, morph=[morph], num=num, say=say, numNote=note, **kw)


NUM1 = ('α΄', 'one — the numeral, a single upright stroke')
NUM4 = ('δ΄', 'four — four upright strokes')
NUM2 = ('β΄', 'two — two upright strokes')
NOTE1 = ('One stroke. Said ἕν, "one" (neuter, agreeing with τάλαντον); Cypriot spelled no number word '
         'on this tablet, so the common Greek word is the convention.')
NOTE4 = ('Four strokes. Said τέσσαρας, "four" (agreeing with πελέκεϝας): the Cypriot form of the word is not '
         'attested, so the common Greek word is used by convention. Deecke prints the strokes as III I here '
         'and IIII I in line 26; he and Buck both read four.')
NOTE2 = ('Two strokes. Said δύο, "two"; the Cypriot form is not attested, so the common Greek word is '
         'used by convention.')

UNITS = [
 # ---------------------------------------------------------------- side A
 dict(ln=1, words=[
   W('o-te', 'Ὅτε', ('ὅτε', 'when')),
   W('ta', 'τὰ(ν)', ('ὁ', 'the — accusative feminine; the final n is not written before a consonant')),
   W('po-to-li-ne', 'πτόλιν', ('πτόλις', 'city — accusative (πτόλις is the old form of πόλις, kept in Cypriot as in Homer)')),
   W('e-ta-li-o-ne', 'Ἐδάλιον', ('Ἐδάλιον', 'Edalion — Idalion, the city-kingdom in central Cyprus (modern Dali)')),
   W('ka-te-vo-ro-ko-ne', 'κατέϝοργον', ('κατείργω', 'shut in, besiege — imperfect 3rd plural "were besieging"; ϝ is the w-sound Attic lost')),
   W('ma-to-i', 'Μᾶδοι', ('Μᾶδος', 'Mede — the Persians (Attic Μῆδοι); nominative plural')),
   W('ka-se', 'κὰς', KAS),
   W('ke-ti-e-ve-se', 'Κετιῆϝες', ('Κετιεύς', 'man of Kition — the Phoenician city on Cyprus; nominative plural')),
   W('i', 'ἰ(ν)', IN),
   W('to-i', 'τῶι', TOI),
   W('pi-lo-ku-po-ro-ne', 'Φιλοκύπρων', ('Φιλόκυπρος', 'Philokypros — genitive (Cypriot o-stem genitive in -ων, Attic -ου); the official who gave his name to the year')),
   W('ve-te-i', 'ϝέτει', ('ϝέτος', 'year — dative "in the year" (Attic ἔτος, with the old ϝ)')),
   W('to', 'τῶ', ('ὁ', 'the — genitive; standing alone before a name it means "the son of"')),
   W('o-na-sa-ko-ra-u', 'Ὀνασαγόραυ', ('Ὀνασαγόρας', 'Onasagoras — genitive (Cypriot -αυ, Attic -ου)'), nl_at=4),
  ],
  l='When the city Edalion were-besieging Medes and Kitians, in the year of-Philokypros, the (son) of-Onasagoras,',
  i='When the Medes and the men of Kition were besieging the city of Edalion, in the year of Philokypros son of Onasagoras,',
  n=('The tablet opens with a date. Cypriot cities named each year after an official, here Philokypros. '
     'Spelling you will meet on every line: the syllabary writes only open syllables (consonant + vowel), so a '
     'final consonant gets a "dead" vowel (po-to-li-ne = πτόλιν), consonant clusters are broken up (pi-lo-ku-po-ro-ne '
     '= Φιλοκύπρων), a nasal before a consonant is left out (i = ἰν), and one sign serves for p/b/ph, t/d/th and k/g/kh. '
     + PARENS + ' The "Medes" are the Persians; Kition was the Phoenician city on the south coast. The siege '
     'is usually dated to the mid-fifth century BC.')),
 dict(ln=2, words=[
   W('pa-si-le-u-se', 'βασιλεὺς', BAS),
   W('sa-ta-si-ku-po-ro-se', 'Στασίκυπρος', ('Στασίκυπρος', 'Stasikypros — king of Idalion')),
   W('ka-se', 'κὰς', KAS2),
   W('a', 'ἁ', A_F),
   W('po-to-li-se', 'πτόλις', POL),
   W('e-ta-li-e-ve-se', 'Ἐδαλιῆϝες', ('Ἐδαλιεύς', 'Idalian — nominative plural "the Idalians", in apposition to "the city"')),
   W('a-no-ko-ne', 'ἄνωγον', ('ἄνωγα', 'bid, order — 3rd plural "they bade"')),
   W('o-na-si-lo-ne', 'Ὀνάσιλον', ('Ὀνάσιλος', 'Onasilos, the physician — accusative')),
   W('to-no-na-si-ku-po-ro-ne', 'τὸν Ὀνασικύπρων', ('ὁ', 'the — accusative; "the (son)"', [0, 1]),
     ('Ὀνασίκυπρος', 'Onasikypros, his father — genitive; the n of τόν and the O of the name share one sign, no', [1, 2, 3, 4, 5, 6, 7]), nl_at=6),
   W('to-ni-ja-te-ra-ne', 'τὸν ἰjατῆραν', ('ὁ', 'the — accusative', [0, 1]),
     ('ἰατήρ', 'physician, healer — accusative (Cypriot -ᾶραν: the accusative ending -α took an extra -ν); j is the glide between i and a', [1, 2, 3, 4, 5])),
   W('ka-se', 'κὰς', KAS2),
   W('to-se', 'τὸς', TOS),
   W('ka-si-ke-ne-to-se', 'κασιγνήτος', ('κασίγνητος', 'brother — accusative plural (Attic -ους); a poetic word in Attic, everyday in Cypriot')),
   W('i-ja-sa-ta-i', 'ἰjᾶσθαι', ('ἰάομαι', 'heal, treat — infinitive "to heal"')),
   W('to-se', 'τὸς', TOS),
   W('a-to-ro-po-se', 'ἀ(ν)θρώπος', ('ἄνθρωπος', 'man, person — accusative plural; the n before θ is unwritten')),
   W('to-se', 'τὸς', ('ὁ', 'the (ones) — accusative plural; with the participle: "the men… wounded"')),
   W('i', 'ἰ(ν)', IN),
   W('ta-i', 'τᾶι', TAI),
   W('ma-ka-i', 'μάχαι', ('μάχη', 'battle, fighting — dative (Cypriot -αι, Attic -ῃ)')),
   W('i-ki-ma-me-no-se', 'ἰκμαμένος', ('ἰκμαμένος', 'wounded, struck — perfect participle, accusative plural; the verb is rare and its root debated'), nl_at=2),
   W('a-ne-u', 'ἄνευ', ('ἄνευ', 'without')),
   W('mi-si-to-ne', 'μισθῶν', ('μισθός', 'fee, pay — genitive singular (Cypriot -ων)')),
  ],
  l='king Stasikypros and the city, the-Idalians, bade Onasilos, the (son) of-Onasikypros, the physician, and the brothers to-heal the men the in the battle wounded, without fee.',
  i='King Stasikypros and the city, the people of Idalion, called on Onasilos son of Onasikypros, the physician, and his brothers to treat the men wounded in the fighting, without payment.',
  n=('The main clause. Two Cypriot habits to watch: the subject "the king and the city" takes a plural verb here (ἄνωγον) '
     'but a singular one later (εὐϝρητάσατυ); and the accusative plural -ος where Attic has -ους (τὸς κασιγνήτος). '
     'In to-no-na-si-ku-po-ro-ne one sign, no, carries both the final n of τόν and the first vowel of the name: '
     'the syllabary treats a word-final consonant as if it began the next word. Tap the word to see how the '
     'signs divide.')),
 dict(ln=4, words=[
   W('ka-sa', 'κάς', KAS2),
   W('pa-i', 'παι', ('παι', 'then, so — a Cypriot particle (cf. Attic πῃ, πως); its exact force is uncertain')),
   W('e-u-ve-re-ta-sa-tu', 'εὐϝρητάσατυ', ('ϝρητάομαι', 'agree, contract — aorist 3rd singular middle (Cypriot ending -τυ, Attic -το); from ϝρήτα "agreement"; the written e-u- may stand for the augment')),
   W('pa-si-le-u-se', 'βασιλεὺς', BAS),
   W('ka-se', 'κὰς', KAS2),
   W('a', 'ἁ', A_F),
   W('po-to-li-se', 'πτόλις', POL2),
   W('o-na-si-lo-i', 'Ὀνασίλωι', ONASILOI, nl_at=3),
   W('ka-se', 'κὰς', KAS2),
   W('to-i-se', 'τοῖς', TOIS),
   W('ka-si-ke-ne-to-i-se', 'κασιγνήτοις', KASIG_DAT),
   W('a-ti', 'ἀ(ν)τὶ', ANTI),
   W('to', 'τῶ', TO_G),
   W('mi-si-to-ne', 'μισθῶν', ('μισθός', 'fee — genitive singular')),
   W('ka', 'κὰ', ('κάς', 'and — before a vowel the s drops: κὰ ἀντί')),
   W('a-ti', 'ἀ(ν)τὶ', ANTI),
   W('ta', 'τᾶ', ('ὁ', 'the — genitive (with ὐχήρων; the form of the phrase is disputed)')),
   W('u-ke-ro-ne', 'ὐχήρων', ('ὐχήρων', 'extra payment, bonus (?) — found only on this tablet; the meaning is inferred from the context: something given over and above the fee')),
  ],
  l='And so agreed the king and the city with-Onasilos and with-the brothers, instead of the fee and instead of the extra,',
  i='So the king and the city made an agreement with Onasilos and his brothers: in place of the fee, and in place of any extra payment,',
  n=('ka-sa pa-i: κάς is written ka-sa here (not ka-se) because the dead vowel of a final consonant can echo the '
     'next syllable\'s vowel. The verb is singular although the subject is "the king and the city". ὐχήρων is a '
     'word found nowhere else; "extra payment" is the editors\' inference from the sense.')),
 dict(ln=5, words=[
   W('to-ve-na-i', 'δοϝέναι', ('δίδωμι', 'give — infinitive "to give" (Cypriot δοϝέναι, Attic δοῦναι); t-signs also write d')),
   W('e-xe', 'ἐξ', EXE),
   W('to-i', 'τῶι', TOI),
   W('vo-i-ko-i', 'ϝοίκωι', ('ϝοῖκος', 'house, household — dative (Attic οἶκος, with ϝ); here the royal treasury'), nl=True),
   W('to-i', 'τῶι', TOI),
   W('pa-si-le-vo-se', 'βασιλῆϝος', BASILEVOS),
   W('ka-se', 'κὰς', KAS2),
   W('e-xe', 'ἐξ', EXE),
   W('ta-i', 'τᾶι', TAI),
   W('po-to-li-ji', 'πτόλιϝι', ('πτόλις', 'city — dative. Deecke (1884) read the last sign "ji"; it is now known to be wi, as Buck reads it, and it is set here as wi')),
   W('a-ra-ku-ro', 'ἀργύρω', ARGYRO),
   W('ta', 'τά(λαντον)', TALANTON),
   N(1, 'α΄', NUM1, 1, 'ἕν', NOTE1),
   W('ta', 'τά(λαντον)', ('τάλαντον', 'talent — written again after the figure, a Cypriot habit with sums')),
  ],
  l='to-give out-of the house of-the-king and out-of the city of-silver tal(ent) 1 tal(ent).',
  i='they would give them, out of the king\'s treasury and out of the city\'s, one talent of silver.',
  n=('A talent of silver was a very large sum. The scribe writes the unit, the figure, and the unit again '
     '(ta 1 ta). πτόλιϝι: Deecke, writing in 1884, still read one sign as ji; later work showed it to be wi, '
     'and Buck (1910) reads πτόλιϝι. The sign is shown here as wi.')),
 dict(ln=6, words=[
   W('e', 'ἢ', ('ἤ', 'or (else)')),
   W('tu-va-no-i', 'δυϝάνοι', ('δίδωμι', 'give — optative 3rd singular "may give" (a Cypriot present stem δυϝάνω)')),
   W('nu', 'νυ', ('νυ', 'then, now — enclitic particle')),
   W('a-ti', 'ἀ(ν)τὶ', ANTI),
   W('to', 'τῶ', TO_G),
   W('a-ra-ku-ro-ne', 'ἀργύρων', ('ἄργυρος', 'silver — genitive; why a final -n is written here is much discussed'), nl=True),
   W('to-te', 'τῶδε', ('ὅδε', 'this — genitive')),
   W('to', 'τῶ', TO_G),
   W('ta-la-to-ne', 'ταλά(ν)των', ('τάλαντον', 'talent — genitive (Cypriot -ων); the n before τ is unwritten')),
  ],
  l='Or may-give then, instead of the silver this, the talent,',
  i='Or else, in place of this silver, the talent,',
  n=None),
 dict(ln=7, words=[
   W('pa-si-le-u-se', 'βασιλεὺς', BAS),
   W('ka-se', 'κὰς', KAS2),
   W('a', 'ἁ', A_F),
   W('po-to-li-se', 'πτόλις', POL2),
   W('o-na-si-lo-i', 'Ὀνασίλωι', ONASILOI),
   W('ka-se', 'κὰς', KAS2),
   W('to-i-se', 'τοῖς', TOIS),
   W('ka-si-ke-ne-to-i-se', 'κασιγνήτοις', KASIG_DAT, nl_at=2),
   W('a-pu', 'ἀπὺ', APU),
   W('ta-i', 'τᾶι', TAI),
   W('za-i', 'ζᾶι', ZAI),
   W('ta-i', 'τᾶι', TAI),
   W('pa-si-le-vo-se', 'βασιλῆϝος', BASILEVOS),
   W('ta', 'τᾶ', TA_REL),
   W('i', 'ἰ(ν)', IN),
   W('to', 'τῶ', ('ὁ', 'the — dative, written without its final ι')),
   W('i-ro-ni', 'ἰρῶνι', ('ἰρών', 'district, estate (?) — dative; the word is found only on this tablet')),
   W('to-i', 'τῶι', TOI),
   W('a-la-pi-ri-ja-ta-i', 'Ἀλα(μ)πριjάται', ('Ἀλαμπριjάτας', 'of Alampria — dative; the district of modern Alambra, a village near Dali; the m is unwritten')),
  ],
  l='the king and the city to-Onasilos and to-the brothers from the land of-the-king, (the land) in the district the Alampriate,',
  i='the king and the city may give Onasilos and his brothers, out of the king\'s land in the district of Alampria,',
  n=('ζᾶ is the Cypriot word for "land" (Attic γῆ). τᾶ here works as a relative: "(the land) which is in…". '
     'The village of Alambra still lies a few kilometres from Dali, ancient Idalion.')),
 dict(ln=8, words=[
   W('to', 'τὸ(ν)', TO_A),
   W('ko-ro-ne', 'χῶρον', ('χῶρος', 'plot, piece of land — accusative; k-signs also write kh')),
   W('to-ni', 'τὸν ἰ(ν)', ('ὁ', 'the — accusative; "the (plot)"', [0, 1]), ('ἰν', 'in — its i shares the sign ni with the n of τόν', [1]), nl=True),
   W('to-i', 'τῶι', TOI),
   W('e-le-i', 'ἕλει', ('ἕλος', 'marsh, low wet ground — dative')),
   W('to', 'τὸ(ν)', TO_A),
   W('ka-ra-u-o-me-no-ne', 'χραυόμενον', ('χραύομαι', 'touch, border on — middle participle "bordering on" (Attic χραύω "graze, touch")')),
   W('o-ka-to-se', 'Ὄ(γ)κα(ν)τος', ('Ὄγκας', 'Onkas — a landowner; genitive; both nasals unwritten')),
   W('a-la-vo', 'ἄλϝω', ALWO),
  ],
  l='the plot the in the marsh, the (one) bordering on-Onkas\'s garden,',
  i='the plot in the marsh that borders on the garden of Onkas,',
  n=('The land is described as a land register would: by what it touches. Ὄ(γ)κα(ν)τος shows the unwritten nasal '
     'twice. ἄλϝον is a Cypriot word; Hesychius, the ancient lexicographer, glosses its plural as "gardens".')),
 dict(ln=9, words=[
   W('ka-se', 'κὰς', KAS2),
   W('ta', 'τὰ', TA_N),
   W('te-re-ki-ni-ja', 'τέρχνιjα', TERXNIJA),
   W('ta', 'τὰ', TA_N),
   W('e-pi-o-ta', 'ἐπιό(ν)τα', EPIONTA),
   W('pa-ta', 'πά(ν)τα', PANTA, nl=True),
   W('e-ke-ne', 'ἔχεν', EXEN),
   W('pa-no-ni-o-ne', 'πανώνιον', ('πανώνιος', 'with every right of sale (?) — from πᾶς "all" and ὦνος "price, sale"; accusative, agreeing with "the plot"; the meaning is debated')),
   W('u-va-i-se', 'ὐϝαῖς', UWAIS),
   W('za-ne', 'ζᾶν', ZAN),
   W('a-te-le-ne', 'ἀτελῆν', ('ἀτελής', 'free of tax — accusative (Cypriot -ῆν, Attic -ῆ)')),
  ],
  l='and the trees the being-on (it) all, to-have with-all-rights-of-sale for-all time, free-of-tax.',
  i='with all the trees and plants on it, to hold with full right of sale for all time, free of tax.',
  n=('ὐϝαῖς ζᾶν, "for all time", is a fixed phrase whose parts are not understood; it returns in lines 22–23 and 28. '
     'πανώνιον is usually explained as "with every right of sale"; a few think of the produce instead. '
     'The infinitive ending -εν (ἔχεν) is Cypriot for Attic -ειν.')),
 dict(ln=10, words=[
   W('e', 'ἤ', EI_IF),
   W('ke', 'κέ', KE),
   W('si-se', 'σις', SIS),
   W('o-na-si-lo-ne', 'Ὀνάσιλον', ('Ὀνάσιλος', 'Onasilos — accusative')),
   W('e', 'ἢ', EI_OR),
   W('to-se', 'τὸς', TOS),
   W('ka-si-ke-ne-to-se', 'κασιγνήτος', ('κασίγνητος', 'brother — accusative plural'), nl=True),
   W('e', 'ἢ', EI_OR),
   W('to-se', 'τὸς', TOS),
   W('pa-i-ta-se', 'παῖδας', ('παῖς', 'child, son — accusative plural')),
   W('to', 'τῶ(ν)', ('ὁ', 'the — genitive plural; the n is unwritten')),
   W('pa-i-to-ne', 'παίδων', ('παῖς', 'son — genitive plural "of the sons"')),
   W('to-no-na-si-ku-po-ro-ne', 'τῶν Ὀνασικύπρων', ('ὁ', 'the — genitive', [0, 1]), ('Ὀνασίκυπρος', 'Onasikypros — genitive; the father of Onasilos and his brothers', [1, 2, 3, 4, 5, 6, 7])),
   W('e-xe', 'ἐξ', EXE),
   W('to-i', 'τῶι', TOI),
   W('ko-ro-i', 'χώρωι', ('χῶρος', 'plot of land — dative')),
   W('to-i-te', 'τῶιδε', ('ὅδε', 'this — dative')),
   W('e-xe', 'ἐξ', ('ἐξ', 'out — the prefix of ἐξορύξη, standing apart from its verb'), nl=True),
   W('o-ru-xe', 'ὀρύξη', EXORYXE),
  ],
  l='If ever anyone Onasilos or the brothers or the sons of-the sons of-Onasikypros out-of the plot this out drives,',
  i='If anyone should drive Onasilos, or his brothers, or the sons of the sons of Onasikypros, off this plot,',
  n=('ἤ κε = "if ever" (Attic ἐάν). σις for τις shows a Cypriot sound change: t before i became s. '
     'ἐξ … ὀρύξη: the prefix is split from its verb and repeated, so the sense is "drives out".')),
 dict(ln=12, words=[
   W('i-te', 'ἰδέ', ('ἰδέ', 'and — a Cypriot connective that opens the main clause after a condition: "then"')),
   W('pa-i', 'παι', ('παι', 'then — particle (see line 4)')),
   W('o', 'ὁ', ('ὁ', 'he (who) — article used as a pronoun')),
   W('e-xe', 'ἐξ', ('ἐξ', 'out — prefix of ἐξορύξη')),
   W('o-ru-xe', 'ὀρύξη', EXORYXE),
   W('pe-i-se-i', 'πείσει', PEISEI),
   W('o-na-si-lo-i', 'Ὀνασίλωι', ONASILOI),
   W('ka-se', 'κὰς', KAS2),
   W('to-i-se', 'τοῖς', TOIS),
   W('ka-si-ke-ne-to-i-se', 'κασιγνήτοις', KASIG_DAT, nl_at=6),
   W('e', 'ἢ', EI_OR),
   W('to-i-se', 'τοῖς', TOIS),
   W('pa-i-si', 'παισὶ', ('παῖς', 'son — dative plural')),
   W('to-na-ra-ku-ro-ne', 'τὸν ἄργυρον', ('ὁ', 'the — accusative', [0, 1]), ('ἄργυρος', 'silver — accusative; the n of τόν and the a share the sign na', [1, 2, 3, 4, 5])),
   W('to-te', 'τό(ν)δε', ('ὅδε', 'this — accusative')),
   W('a-ra-ku-ro', 'ἀργύρω', ARGYRO),
   W('ta', 'τά(λαντον)', TALANTON),
   N(1, 'α΄', NUM1, 1, 'ἕν', NOTE1),
   W('ta', 'τά(λαντον)', ('τάλαντον', 'talent — the unit repeated after the figure')),
  ],
  l='then he who out drives shall-pay to-Onasilos and to-the brothers or to-the sons the silver this: of-silver tal(ent) 1 tal(ent).',
  i='then whoever drives them off shall pay Onasilos and his brothers, or their sons, this sum: one talent of silver.',
  n=('πείσει "shall pay" is the Cypriot form of Attic τείσει. The penalty is the same talent the physicians '
     'were promised in the first place: the land was given instead of the money, so whoever takes the land away '
     'owes the money.')),
 dict(ln=14, words=[
   W('ka-se', 'κὰς', KAS2, nl=True),
   W('o-na-si-lo-i', 'Ὀνασίλωι', ONASILOI),
   W('o-i-vo-i', 'οἴϝωι', ('οἶϝος', 'alone — dative (Attic οἶος, with ϝ)')),
   W('a-ne-u', 'ἄνευ', ('ἄνευ', 'without, apart from')),
   W('to', 'τῶ(ν)', ('ὁ', 'the — genitive plural')),
   W('ka-si-ke-ne-to-ne', 'κασιγνήτων', ('κασίγνητος', 'brother — genitive plural')),
   W('to-na-i-lo-ne', 'τῶν αἴλων', ('ὁ', 'the — genitive plural', [0, 1]), ('αἶλος', 'other — genitive plural (Cypriot αἶλος, Attic ἄλλος)', [1, 2, 3, 4])),
   W('e-ve-re-ta-sa-tu', 'ἐϝρητάσατυ', ('ϝρητάομαι', 'agree — aorist 3rd singular middle, the same verb as in line 4, here with the augment ἐ-')),
   W('pa-si-le-u-se', 'βασιλεὺς', BAS, nl_at=4),
   W('ka-se', 'κὰς', KAS2),
   W('a', 'ἁ', A_F),
   W('po-to-li-se', 'πτόλις', POL2),
  ],
  l='And with-Onasilos alone, without the brothers the other, agreed the king and the city',
  i='And with Onasilos alone, apart from his other brothers, the king and the city agreed',
  n=('A second contract, for Onasilos himself: perhaps for his own work as the chief physician. '
     'αἶλος "other" is the Cypriot counterpart of Attic ἄλλος.')),
 dict(ln=15, words=[
   W('to-ve-na-i', 'δοϝέναι', ('δίδωμι', 'give — infinitive')),
   W('a-ti', 'ἀ(ν)τὶ', ANTI),
   W('ta', 'τᾶ', ('ὁ', 'the — genitive (with ὐχήρων)')),
   W('u-ke-ro-ne', 'ὐχήρων', ('ὐχήρων', 'extra payment (?) — see line 5')),
   W('to', 'τῶ', TO_G),
   W('mi-si-to-ne', 'μισθῶν', ('μισθός', 'fee — genitive singular')),
   W('a-ra-ku-ro', 'ἀργύρω', ARGYRO),
   W('pe', 'πε(λέκεϝας)', PELEKEWAS),
   N(4, 'δ΄', NUM4, 4, 'τέσσαρας', NOTE4),
   W('pe', 'πε(λέκεϝας)', PELEKEWAS),
   N(2, 'β΄', NUM2, 2, 'δύο', NOTE2, nl=True),
   W('ti', 'δι(μναῖα)', DIMNAIA),
   W('e', 'Ἐ(δάλια)', EDALIA),
  ],
  l='to-give, instead of the extra (and) the fee, of-silver ax(es) 4, ax(es) 2, two-mina, Id(alian).',
  i='to give him, in place of the extra payment and the fee, silver: four axes and two axes, by the Idalian two-mina weight.',
  n=('Silver is counted in "axes" (πέλεκυς), a weight unit. The tablet writes only abbreviations, pe 4 pe 2 ti e, '
     'which the editors expand πε(λέκεϝας) δ΄ πε(λέκεϝας) β΄ δι(μναῖα) Ἐ(δάλια). How the two figures relate is '
     'uncertain: the second "axe" may be a smaller unit, and the total is still debated.')),
 dict(ln=16, words=[
   W('e', 'ἢ', ('ἤ', 'or (else)')),
   W('to-ko-i', 'δώκοι', ('δίδωμι', 'give — aorist optative 3rd singular "may give" (Cypriot δώκοι)')),
   W('nu', 'νυ', ('νυ', 'then — particle')),
   W('pa-si-le-u-se', 'βασιλεὺς', BAS),
   W('ka-se', 'κὰς', KAS2),
   W('a', 'ἁ', A_F),
   W('po-to-li-se', 'πτόλις', POL2),
   W('o-na-si-lo-i', 'Ὀνασίλωι', ONASILOI, nl_at=3),
   W('a-ti', 'ἀ(ν)τὶ', ANTI),
   W('to', 'τῶ', TO_G),
   W('a-ra-ku-ro', 'ἀργύρω', ('ἄργυρος', 'silver — genitive')),
   W('to-te', 'τῶδε', ('ὅδε', 'this — genitive')),
   W('a-pu', 'ἀπὺ', APU),
   W('ta-i', 'τᾶι', TAI),
   W('za-i', 'ζᾶι', ZAI),
   W('ta-i', 'τᾶι', TAI),
   W('pa-si-le-vo-se', 'βασιλῆϝος', BASILEVOS),
   W('ta', 'τᾶ', TA_REL),
   W('i', 'ἰ(ν)', IN),
   W('ma-la-ni-ja-i', 'Μαλανίjαι', ('Μαλανίjα', 'Malania — a plain near Idalion; dative'), nl_at=4),
   W('ta-i', 'τᾶι', TAI),
   W('pe-ti-ja-i', 'πεδίjαι', ('πεδίjα', 'plain, lowland — dative (Attic πεδίον)')),
  ],
  l='Or may-give then the king and the city to-Onasilos, instead of the silver this, from the land of-the-king, (the land) in Malania the plain,',
  i='Or the king and the city may instead give Onasilos, in place of this silver, out of the king\'s land in the plain of Malania,',
  n=('Side A ends in the middle of Onasilos\' name (o-na-si | lo-i); the text runs straight on to the back of '
     'the bronze, side B. As before, land may be given in place of silver.')),
 # ---------------------------------------------------------------- side B
 dict(ln=18, words=[
   W('to', 'τὸ(ν)', TO_A),
   W('ko-ro-ne', 'χῶρον', ('χῶρος', 'plot of land — accusative')),
   W('to', 'τὸ(ν)', TO_A),
   W('ka-ra-u-zo-me-no-ne', 'χραυζόμενον', ('χραύζομαι', 'border on — middle participle (a by-form of χραύομαι, line 9)')),
   W('a-me-ni-ja', 'Ἀμενίjα', ('Ἀμενίjας', 'Amenias — a landowner; genitive')),
   W('a-la-vo', 'ἄλϝω', ALWO),
   W('ka-se', 'κὰς', KAS2),
   W('ta', 'τὰ', TA_N),
   W('te-re-ki-ni-ja', 'τέρχνιjα', TERXNIJA, nl_at=2),
   W('ta', 'τὰ', TA_N),
   W('e-pi-o-ta', 'ἐπιό(ν)τα', EPIONTA),
   W('pa-ta', 'πά(ν)τα', PANTA),
  ],
  l='the plot the (one) bordering on-Amenias\'s garden, and the trees the being-on (it) all,',
  i='the plot bordering on the garden of Amenias, with all the trees and plants on it,',
  n=None),
 dict(ln=19, words=[
   W('to', 'τὸ(ν)', TO_A),
   W('po-e-ko-me-no-ne', 'ποεχόμενον', POEKHOMENON),
   W('po-se', 'πὸς', POS),
   W('to', 'τὸ(ν)', TO_A),
   W('ro-vo', 'ῥόϝο(ν)', ('ῥόϝος', 'stream, watercourse — accusative (Attic ῥόος, with ϝ)')),
   W('to', 'τὸ(ν)', TO_A),
   W('tu-ru-mi-o-ne', 'Δρύμιον', ('Δρύμιος', 'Drymios — the stream\'s name')),
   W('ka-se', 'κὰς', KAS2),
   W('po-se', 'πὸς', POS, nl_at=1),
   W('ta-ni-e-re-ji-ja-ne', 'τὰν ἰερέϝιjαν', ('ὁ', 'the — accusative feminine', [0, 1]),
     ('ἱερέϝιjα', 'priestess — accusative (Attic ἱέρεια). Deecke read the fifth sign "ji"; it is wi (ϝι), as Buck reads it', [1, 2, 3, 4, 5, 6])),
   W('ta-se', 'τᾶς', ('ὁ', 'the — genitive feminine')),
   W('a-ta-na-se', 'Ἀθάνας', ('Ἀθάνα', 'Athana — Athena, the city\'s goddess; genitive')),
  ],
  l='the (one) reaching to the stream the Drymios and to the priestess of-the Athana,',
  i='the plot that runs down to the Drymios stream and to the priestess of Athena,',
  n=('"Reaching to the priestess" means reaching to her land: the boundaries are neighbours, not surveyed lines. '
     'Athena is Ἀθάνα with the long a that Attic turned into η.')),
 dict(ln=20, words=[
   W('ka-se', 'κὰς', KAS2),
   W('to', 'τὸ(ν)', TO_A),
   W('ka-po-ne', 'κᾶπον', ('κᾶπος', 'orchard, garden — accusative (Attic κῆπος)')),
   W('to-ni', 'τὸν ἰ(ν)', ('ὁ', 'the — accusative', [0, 1]), ('ἰν', 'in — sharing the sign ni with the n of τόν', [1])),
   W('si-mi-to-se', 'Σίμιδος', ('Σίμις', 'Simis — a landowner; genitive')),
   W('a-ro-u-ra-i', 'ἀρούραι', ('ἄρουρα', 'field, ploughland — dative'), nl_at=4),
   W('to', 'τό(ν)', ('ὅς', 'which — the article used as a relative, accusative')),
   W('ti-ve-i-te-mi-se', 'Διϝείθεμις', ('Διϝείθεμις', 'Diweithemis — a man\'s name')),
   W('o', 'ὁ', ('ὁ', 'the — nominative')),
   W('a-ra-ma-ne-u-se', 'Ἀρμανεὺς', ('Ἀρμανεύς', 'Armaneus — an ethnic or family name, otherwise unknown')),
   W('e-ke', 'ἔχε', ('ἔχω', 'have, hold — imperfect 3rd singular "held" (no augment)')),
   W('a-la-vo', 'ἄλϝο(ν)', ('ἄλϝον', 'garden plot — accusative: "held as a garden"')),
   W('to', 'τὸ(ν)', TO_A),
   W('po-e-ko-me-no-ne', 'ποεχόμενον', POEKHOMENON),
   W('po-se', 'πὸς', POS),
   W('pa-sa-ko-ra-ne', 'Πασαγόραν', ('Πασαγόρας', 'Pasagoras — a neighbour; accusative'), nl_at=4),
   W('to-no-na-sa-ko-ra-u', 'τὸν Ὀνασαγόραυ', ('ὁ', 'the — accusative; "the (son)"', [0, 1]), ('Ὀνασαγόρας', 'Onasagoras — genitive (-αυ); "son of Onasagoras"', [1, 2, 3, 4, 5, 6])),
  ],
  l='and the orchard the in Simis\'s field, which Diweithemis the Armaneus held (as) garden, the (one) reaching to Pasagoras the (son) of-Onasagoras,',
  i='and the orchard in the field of Simis, which Diweithemis the Armanean used to hold as a garden, the one that adjoins Pasagoras son of Onasagoras,',
  n=('A second piece of land, an orchard. Pasagoras son of Onasagoras may be a brother of the Philokypros '
     'of line 1; nothing more is known of either.')),
 dict(ln=22, words=[
   W('ka-se', 'κὰς', KAS2),
   W('ta', 'τὰ', TA_N),
   W('te-re-ki-ni-ja', 'τέρχνιjα', TERXNIJA),
   W('ta', 'τὰ', TA_N),
   W('e-pi-o-ta', 'ἐπιό(ν)τα', EPIONTA),
   W('pa-ta', 'πά(ν)τα', PANTA),
   W('e-ke-ne', 'ἔχεν', EXEN),
   W('pa-no-ni-o-se', 'πανωνίος', ('πανώνιος', 'with every right of sale (?) — accusative plural, agreeing with both plots')),
   W('u-va-i-se', 'ὐϝαῖς', UWAIS, nl_at=1),
   W('za-ne', 'ζᾶν', ZAN),
   W('a-te-li-ja', 'ἀτελίjα', ('ἀτελής', 'free of tax — neuter plural')),
   W('i-o-ta', 'ἰό(ν)τα', ('εἰμί', 'be — participle, neuter plural "being" (Cypriot ἰών, Attic ὤν)')),
  ],
  l='and the trees the being-on (them) all, to-have with-all-rights-of-sale for-all time, free-of-tax being.',
  i='with all the trees and plants on them, to hold with full right of sale for all time, free of tax.',
  n=None),
 dict(ln=23, words=[
   W('e', 'ἤ', EI_IF),
   W('ke', 'κέ', KE),
   W('si-se', 'σις', SIS),
   W('o-na-si-lo-ne', 'Ὀνάσιλον', ('Ὀνάσιλος', 'Onasilos — accusative')),
   W('e', 'ἢ', EI_OR),
   W('to-se', 'τὸς', TOS),
   W('pa-i-ta-se', 'παῖδας', ('παῖς', 'son — accusative plural')),
   W('to-se', 'τὸς', ('ὁ', 'the — accusative plural; "the (sons) of"')),
   W('o-na-si-lo-ne', 'Ὀνασίλων', ('Ὀνάσιλος', 'Onasilos — genitive (-ων)'), nl_at=1),
   W('e-xe', 'ἐξ', EXE),
   W('ta-i', 'τᾶι', TAI),
   W('za-i', 'ζᾶι', ZAI),
   W('ta-i-te', 'τᾶιδε', ('ὅδε', 'this — dative feminine')),
   W('i', 'ἰ', ('ἰ', 'or (?) — a single i where "or" is expected; perhaps a slip for e (ἤ), perhaps a dialect form')),
   W('e-xe', 'ἐξ', EXE),
   W('to-i', 'τῶι', TOI),
   W('ka-po-i', 'κάπωι', ('κᾶπος', 'orchard — dative')),
   W('to-i-te', 'τῶιδε', ('ὅδε', 'this — dative')),
   W('e-xe', 'ἐξ', ('ἐξ', 'out — prefix of ἐξορύξη')),
   W('o-ru-xe', 'ὀρύξη', EXORYXE),
  ],
  l='If ever anyone Onasilos or the sons the (sons) of-Onasilos out-of the land this or out-of the orchard this out drives,',
  i='If anyone should drive Onasilos, or the sons of Onasilos, off this land or out of this orchard,',
  n=('The same penalty clause as in lines 10–13, now for Onasilos and his own sons. The lone sign i between the '
     'two places is read "or"; whether it is a slip of the engraver or a real Cypriot form is not known.')),
 dict(ln=24, words=[
   W('i-te', 'ἰδὲ', ('ἰδέ', 'then — the connective opening the main clause'), nl_at=1),
   W('o', 'ὁ', ('ὁ', 'he (who)')),
   W('e-xe', 'ἐξ', ('ἐξ', 'out — prefix of ἐξορύξη')),
   W('o-ru-xe', 'ὀρύξη', EXORYXE),
   W('pe-i-se-i', 'πείσει', PEISEI),
   W('o-na-si-lo-i', 'Ὀνασίλωι', ONASILOI),
   W('e', 'ἢ', EI_OR),
   W('to-i-se', 'τοῖς', TOIS),
   W('pa-i-si', 'παισὶ', ('παῖς', 'son — dative plural')),
   W('to-na-ra-ku-ro-ne', 'τὸν ἄργυρον', ('ὁ', 'the — accusative', [0, 1]), ('ἄργυρος', 'silver — accusative', [1, 2, 3, 4, 5])),
   W('to-te', 'τό(ν)δε', ('ὅδε', 'this — accusative')),
   W('a-ra-ku-ro-ne', 'ἀργύρων', ('ἄργυρος', 'silver — genitive, again with the puzzling final -n'), nl_at=4),
   W('pe', 'πε(λέκεϝας)', PELEKEWAS),
   N(4, 'δ΄', NUM4, 4, 'τέσσαρας', NOTE4),
   W('pe', 'πε(λέκεϝας)', PELEKEWAS),
   N(2, 'β΄', NUM2, 2, 'δύο', NOTE2),
   W('ti', 'δι(μναῖα)', DIMNAIA),
   W('e', 'Ἐ(δάλια)', EDALIA),
  ],
  l='then he who out drives shall-pay to-Onasilos or to-the sons the silver this: of-silver ax(es) 4, ax(es) 2, two-mina, Id(alian).',
  i='then whoever drives them out shall pay Onasilos or his sons this silver: four axes and two axes, by the Idalian two-mina weight.',
  n=None),
 dict(ln=26, words=[
   W('i-te', 'ἰδὲ', ('ἰδέ', 'and')),
   W('ta', 'τὰ(ν)', ('ὁ', 'the — accusative feminine')),
   W('ta-la-to-ne', 'δάλτον', ('δάλτος', 'tablet, writing-board — accusative (Attic δέλτος)')),
   W('ta-te', 'τά(ν)δε', ('ὅδε', 'this — accusative feminine')),
   W('ta', 'τὰ', TA_N),
   W('ve-pi-ja', 'ϝέπιjα', ('ϝέπος', 'word — plural "the words" (with ϝ; Attic ἔπη)')),
   W('ta-te', 'τάδε', ('ὅδε', 'these — neuter plural')),
   W('i-na-la-li-si-me-na', 'ἰναλαλισμένα', ('ἰναλαλίζω', 'write in, engrave upon — perfect participle passive, neuter plural "inscribed"; a Cypriot verb found only here')),
   W('pa-si-le-u-se', 'βασιλεὺς', BAS, nl=True),
   W('ka-se', 'κὰς', KAS2),
   W('a', 'ἁ', A_F),
   W('po-to-li-se', 'πτόλις', POL2),
   W('ka-te-ti-ja-ne', 'κατέθιjαν', ('κατατίθημι', 'set down, deposit — aorist 3rd plural "they placed" (Cypriot κατέθιjαν, Attic κατέθεσαν)')),
   W('i', 'ἰ(ν)', ('ἰν', 'into — with the accusative')),
   W('ta', 'τὰ(ν)', ('ὁ', 'the — accusative feminine')),
   W('ti-o-ne', 'θιὸν', ('θεός', 'god, goddess — accusative (Cypriot θιός); feminine here: "the goddess"')),
   W('ta-na-ta-na-ne', 'τὰν Ἀθάναν', ('ὁ', 'the — accusative', [0, 1]), ('Ἀθάνα', 'Athana — Athena; accusative', [1, 2, 3, 4])),
   W('ta-ne', 'τὰν', ('ὁ', 'the (one) — accusative feminine')),
   W('pe-re-ta-li-o-ne', 'περ\' Ἐδάλιον', ('περί', 'around, about — elided before a vowel', [0, 1]), ('Ἐδάλιον', 'Edalion — accusative; the r of περ and the E share the sign re', [1, 2, 3, 4, 5]), nl_at=2),
   W('su-no-ro-ko-i-se', 'σὺν ὅρκοις', ('σύν', 'with', [0, 1]), ('ὅρκος', 'oath — dative plural; the n of σύν and the o share the sign no', [1, 2, 3, 4, 5])),
  ],
  l='And the tablet this, the words these inscribed, the king and the city set-down into the goddess, the Athana, the (one) about Edalion, with oaths',
  i='And this tablet, with these words engraved on it, the king and the city laid up with the goddess Athena, she who watches over Idalion, under oath',
  n=('"Into the goddess" means into her temple: the bronze was hung up in Athena\'s sanctuary, which is why it '
     'survived (it was found at Dali in the 1850s and is now in Paris, in the Cabinet des Médailles of the '
     'Bibliothèque nationale). δάλτος is the Cypriot form of δέλτος, "writing tablet".')),
 dict(ln=28, words=[
   W('me', 'μὴ', ('μή', 'not')),
   W('lu-sa-i', 'λῦσαι', ('λύω', 'undo, break — aorist infinitive')),
   W('ta-se', 'τὰς', ('ὁ', 'the — accusative plural feminine')),
   W('ve-re-ta-se', 'ϝρήτας', ('ϝρήτα', 'agreement, covenant — accusative plural (with ϝ; cf. ῥήτρα)')),
   W('ta-sa-te', 'τάσδε', ('ὅδε', 'these — accusative plural feminine')),
   W('u-va-i-se', 'ὐϝαῖς', UWAIS),
   W('za-ne', 'ζᾶν', ZAN),
  ],
  l='not to-break the agreements these for-all time.',
  i='never to break these agreements.',
  n=None),
 dict(ln=29, words=[
   W('o-pi', 'ὅπι', ('ὅπι', 'whoever (with σις κε) — the formation of the word is obscure'), nl=True),
   W('si-si', 'σίς', ('τις', 'anyone — Cypriot σις; here its final s is written si, not the usual se')),
   W('ke', 'κε', ('κε', 'modal particle (= ἄν): "whoever ever"')),
   W('ta-se', 'τὰς', ('ὁ', 'the — accusative plural feminine')),
   W('ve-re-ta-se', 'ϝρήτας', ('ϝρήτα', 'agreement — accusative plural')),
   W('ta-sa-te', 'τάσδε', ('ὅδε', 'these')),
   W('lu-se', 'λύση', ('λύω', 'break — aorist subjunctive 3rd singular')),
   W('a-no-si-ja', 'ἀνοσίjα', ('ἀνοσίjα', 'impiety, sacrilege (Attic ἀνοσία)')),
   W('vo-i', 'ϝοι', ('ϝοι', 'to him — dative pronoun (Attic οἷ, with ϝ)')),
   W('ke-no-i-tu', 'γένοιτυ', ('γίγνομαι', 'be, become — aorist optative 3rd singular "may it be" (Cypriot -τυ)')),
  ],
  l='Whoever ever the agreements these breaks, impiety to-him may-be.',
  i='Whoever breaks these agreements, may the guilt of sacrilege be on him.',
  n=('The curse is short and religious: breaking the contract becomes an offence against the goddess in whose '
     'temple it hangs. γένοιτυ shows the Cypriot ending -τυ for Attic -το.')),
 dict(ln=29, words=[
   W('ta-sa', 'τάς', ('ὁ', 'the — accusative plural feminine')),
   W('ke', 'γε', ('γε', 'indeed, at least — emphatic particle')),
   W('za-se', 'ζᾶς', ('ζᾶ', 'land — accusative plural'), nl=True),
   W('ta-sa-te', 'τάσδε', ('ὅδε', 'these')),
   W('ka-se', 'κὰς', KAS2),
   W('to-se', 'τὸς', TOS),
   W('ka-po-se', 'κάπος', ('κᾶπος', 'orchard — accusative plural')),
   W('to-so-te', 'τόσδε', ('ὅδε', 'these — accusative plural masculine')),
   W('o-i', 'οἱ', ('ὁ', 'the — nominative plural')),
   W('o-na-si-ku-po-ro-ne', 'Ὀνασικύπρων', ('Ὀνασίκυπρος', 'Onasikypros — genitive')),
   W('pa-i-te-se', 'παῖδες', ('παῖς', 'son — nominative plural')),
   W('ka-se', 'κὰς', KAS2),
   W('to', 'τῶ(ν)', ('ὁ', 'the — genitive plural')),
   W('pa-i-to-ne', 'παίδων', ('παῖς', 'son — genitive plural')),
   W('o-i', 'οἱ', ('ὁ', 'the — nominative plural')),
   W('pa-i-te-se', 'παῖδες', ('παῖς', 'son — nominative plural'), nl_at=1),
   W('e-ke-so-si', 'ἕξωσι', ('ἔχω', 'have, hold — future (or aorist subjunctive) 3rd plural "shall hold"')),
   W('a-i-ve-i', 'αἰϝεί', ('αἰϝεί', 'always, for ever (Attic ἀεί, with ϝ)')),
  ],
  l='These indeed lands and the orchards these, the of-Onasikypros sons and of-the sons the sons shall-hold always,',
  i='These lands and these orchards the sons of Onasikypros, and their sons\' sons, shall hold for ever,',
  n=('ka-se, not καί: Buck prints καί at the start of line 30, but the tablet\'s signs, as Deecke gives them, '
     'spell ka-se, the usual Cypriot κάς, and that is what is shown here.')),
 dict(ln=31, words=[
   W('o', 'ο(ἳ)', ('ὅς', 'who — relative, nominative plural; the i is not written separately')),
   W('i', 'ἰ(ν)', IN),
   W('to', 'τῶ', ('ὁ', 'the — dative, written without its ι')),
   W('i-ro-ni', 'ἰρῶνι', ('ἰρών', 'district (?) — dative; see line 8')),
   W('to-i', 'τῶι', TOI),
   W('e-ta-li-e-ji', 'Ἐδαλιῆϝι', ('Ἐδαλιεύς', 'Idalian — dative. Deecke read the last sign "ji"; it is wi, as Buck reads it')),
   W('i-o-si', 'ἴωσι', ('εἰμί', 'be — subjunctive 3rd plural "are, may be" (Cypriot ἴωσι, Attic ὦσι)')),
  ],
  l='who in the district the Idalian may-be.',
  i='those of them who are in the district of Idalion.',
  n=('The last clause limits the inheritance to the family members who live in the Idalian district: land given '
     'by the king stays with people of the kingdom.')),
]
