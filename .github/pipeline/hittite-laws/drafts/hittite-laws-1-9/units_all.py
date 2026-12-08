import json, sys
exec(open('/tmp/units_b.py').read().split("U_B = [")[0])
NUMSAY = {'1': 'diš', '2': 'min', '3': 'eš', '4': 'limmu', '6': 'aš', '10': 'u', '20': 'niš'}
def N(r):
    v = r.strip('[]')
    return W(r, NUMSAY[v], [[v, {'1':'one','2':'two','3':'three','4':'four','6':'six','10':'ten','20':'twenty'}[v] + ' (numbers are said by their Sumerian sign-names)']])
KUENZI = W('ku-en-zi', 'kuenzi', [['kuen-', 'to kill, strike dead: kuenzi “he kills”']])
APUN = lambda r='a-pu-u-un', nl=False: W(r, 'apūn', [['apa-', 'that one, he: apūn “him” (accusative)']], **({'nl': True} if nl else {}))
ARNUZI = lambda r='ar-nu-zi': W(r, 'arnuzi', [['arnu-', 'to carry, bring (away): arnuzi “he brings” (here: brings the dead for burial)']])
U3 = lambda r='<Ù>': W(r, 'u', [['Ù', 'and (Akkadogram: the Akkadian u)']], xr=[dict(kind='akk', form='Ù', what='“and”, the Akkadian conjunction', hit=None, akk='u')])
LUNAKU = W('LÚ-na-ku', 'LÚ-naku', [['LÚ', 'man (Sumerogram; Hittite pišna-) · -n(a)-ku: “whether …”'], ['-ku', '“either … or”: LÚ-naku MUNUS-naku “be it man or woman”']],
           xr=[dict(kind='sum', form='LÚ', what='man, male person', hit='pišna-', akk='awīlum')], hit='pišna-')
MUNUSNAKU = W('MUNUS-na-ku', 'MUNUS-naku', [['MUNUS', 'woman (Sumerogram)'], ['-ku', '“either … or”']],
           xr=[dict(kind='sum', form='MUNUS', what='woman', hit=None, akk='sinništum')])
LUAN = lambda r: W(r, 'LÚ-an', [['LÚ', 'man (Sumerogram; Hittite pišna-) · -an accusative ending']], xr=[dict(kind='sum', form='LÚ', what='man, male person', hit='pišna-', akk='awīlum')], hit='pišna-')
MUNUSAN = W('MUNUS-an', 'MUNUS-an', [['MUNUS', 'woman (Sumerogram) · -an accusative ending']], xr=[dict(kind='sum', form='MUNUS', what='woman', hit=None, akk='sinništum')])
SULLAN = W('šu-ul-la-an-na-az', 'šullannaz', [['šullatar', 'quarrel, dispute: šullannaz “in a quarrel, out of a quarrel” (ablative)']])
ELLAM = W('<EL-LAM>', 'ellam', [['EL-LAM', 'free (Akkadogram: Akkadian ellum “pure, free”; Hittite arawa-)']], xr=[dict(kind='akk', form='EL-LAM', what='“free”, Akkadian ellum (accusative ellam)', hit='arawa-', akk='ellum')], hit='arawa-')
WALHZI = W('wa-al-aḫ-zi', 'walḫzi', [['walḫ-', 'to strike, hit: walḫzi “he strikes”']])
NAS = W('na-aš', 'naš', [['nu', 'and, then — the clause-linker; -aš “he” leans on it: naš “and he”'], ['-aš', 'he, she (subject, leaning on nu)']])
AKI = W('a-ki', 'aki', [['ak-', 'to die: aki “he dies”']])
GEMEAN = W('GÉME-an', 'GÉME-an', [['GÉME', 'slave-woman (Sumerogram MUNUS.KUR) · -an accusative']], xr=[dict(kind='sum', form='GÉME', what='female slave, written MUNUS “woman” + KUR “mountain land”', hit=None, akk='amtum')])
IRAN = lambda r='ÌR-an': W(r, 'ÌR-an', [['ÌR', 'slave, male servant (Sumerogram) · -an accusative ending']], xr=[dict(kind='sum', form='ÌR', what='male slave', hit=None, akk='wardum')])
WASTAI = lambda r='wa-aš-ta-i': W(r, 'waštai', [['wašta-', 'to sin, do wrong, err: waštai “it errs”']])

units = [
 dict(ln=1, line=1, p=True, words=[TAKKU('[ták-ku]'), LUAN('[LÚ-an]'), NASMA if False else W('[n]a-aš-ma', 'našma', [['našma', 'or']]), MUNUSAN,
   W('š[u-u]l-l[a-a]n-n[a-a]z', 'šullannaz', SULLAN['m']), KUISKI, KUENZI,
   APUN('[a-pu-u-un', nl=True), ARNUZI('ar-nu-z]i'), U3(), N('4'), SAGDU(), PAI, LUNAKU, MUNUSNAKU, PARN('[pár-na-aš-še-e-a]'), SUWAI()],
   l='If a-man or a-woman in-a-quarrel anyone kills, that-one he-brings and 4 heads he-gives, man-or woman-or, and-to-his-house he-looks.',
   i='If anyone kills a man or a woman in a quarrel, he shall bring the body and give four persons, men or women, and he shall be answerable with his house.',
   n='The first law of the code. Every law opens with takku “if”, as Hammurabi’s open with šumma. The killer “brings” the dead (arnuzi, “carries away”, probably for burial) and pays in people: four heads (SAG.DU), whether men or women. parnaššea šuwaizzi, literally “and he looks to his house”, closes many laws; it seems to mean that his household stands surety for the payment (the sense is debated). Hrozný restored the broken beginning from the following laws; the restored signs are shown faded.'),
 dict(ln=2, line=4, p=True, words=[TAKKU('[ták-ku'), IRAN('ÌR-an]'), NASMA, GEMEAN, SULLAN, KUISKI, KUENZI, APUN(), ARNUZI(),
   U3('<[Ù>'), N('2'), SAGDU('SA]G.[D]U'), PAI, LUNAKU, MUNUSNAKU, PARN(), SUWAI()],
   l='If a-slave or a-slave-woman in-a-quarrel anyone kills, that-one he-brings and 2 heads he-gives, man-or woman-or, and-to-his-house he-looks.',
   i='If anyone kills a male or female slave in a quarrel, he shall bring the body and give two persons, men or women, and he shall be answerable with his house.',
   n='The same law for slaves, at half the price. The code is built this way throughout: a law for free people, then the same case for slaves at a lower rate.'),
 dict(ln=3, line=6, p=True, words=[TAKKU('[ták-ku'), LUAN('LÚ]-an'), NASMA, MUNUSAN, ELLAM, WALHZI, KUISKI, NAS, AKI,
   W('ki-eš-šar-ši-iš', 'keššaršiš', [['keššar', 'hand: keššaršiš “his hand” (-šiš “his”, subject form)']]),
   WASTAI('[wa-aš-t]a-i'), APUN(nl=True), ARNUZI(), U3(), N('2'), SAGDU(), PAI, PARN(), SUWAI()],
   l='If a-man or a-woman free strikes anyone and-he dies, (and) his-hand errs, that-one he-brings and 2 heads he-gives, and-to-his-house he-looks.',
   i='If anyone strikes a free man or woman and he dies, but it was only his hand that did wrong, he shall bring the body and give two persons, and he shall be answerable with his house.',
   n='“His hand errs”: the blow was not meant to kill. Compare §1, where the killing happens in a quarrel: an accident costs two persons, not four. Here “his hand” is spelled out in Hittite, ki-eš-šar-ši-iš (keššaršiš); in the next law the same word is written with the Sumerian word-sign ŠU. EL-LAM, “free”, is an Akkadogram: the Akkadian word ellam, which the reader turned into the Hittite word as he read.'),
 dict(ln=4, line=8, p=True, words=[TAKKU('[ták]-ku'), IRAN(), NASMA, GEMEAN, KUISKI, WALHZI, NAS, AKI,
   W('ŠU-ZU', 'ŠU-zu', [['ŠU', 'hand (Sumerogram; Hittite keššar)'], ['-ZU', 'his — the Sumerian “your”, which Hittite scribes write for “his, her”']],
     xr=[dict(kind='sum', form='ŠU', what='hand', hit='keššar', akk='qātum'), dict(kind='sum', form='-ZU', what='“his”: the Sumerian suffix “your”, used by Hittite scribes for any possessor', hit='-šši-', akk=None)], hit='keššar'),
   WASTAI(), APUN(nl=True), ARNUZI(), U3(), N('1'), SAGDU(), PAI, PARN('pár-na-aš-še-e-[a]'), SUWAI()],
   l='If a-slave or a-slave-woman anyone strikes and-he dies, (and) hand-his errs, that-one he-brings and 1 head he-gives, and-to-his-house he-looks.',
   i='If anyone strikes a male or female slave and he dies, but it was only his hand that did wrong, he shall bring the body and give one person, and he shall be answerable with his house.',
   n='“His hand” again, now written ŠU-ZU: the Sumerian word-sign ŠU “hand” with the Sumerian ending -ZU, which Hittite scribes use for “his”. The reader said keššar-, as in §3. Hrozný printed the sign group as KA.AZ.ZU but translated it “his hand”; it is read ŠU-ZU today.'),
 dict(ln=5, line=10, p=True, words=[TAKKU('[ták]-ku'),
   W('{LÚ}DAM.GÀR', 'DAM.GÀR', [['DAM.GÀR', 'merchant (Sumerogram; Hittite unattalla-, spelled out later in this law) · LÚ = the determinative for persons']],
     xr=[dict(kind='sum', form='DAM.GÀR', what='merchant', hit='unattalla-', akk='tamkārum')], hit='unattalla-'),
   W('{URU}Ḫa-at-ti', 'Ḫatti', [['Ḫatti', 'Hatti, the Hittites’ homeland (URU = determinative for towns and lands)']]),
   W('ku-iš-ki', 'kuiški', KUISKI['m']), KUENZI, W('1 ME', 'diš me', [['1 ME', 'one hundred: 1 and ME “hundred” (said by their Sumerian sign-names)']]),
   MANA if False else W('MA.N[A]', 'MA.NA', MANA['m'], xr=MANA['xr']), KUBABBAR(), PAI,
   PARN('[pár]-na-aš-še-e-a', ) | {'nl': True}, SUWAI()],
   l='If a-merchant of-Hatti anyone kills, 100 minas silver he-gives, and-to-his-house he-looks.',
   i='If anyone kills a merchant of Hatti, he shall pay a hundred minas of silver, and he shall be answerable with his house.'),
 dict(ln=5, line=11, words=[TAKKU(),
   W('<I-NA>', 'ina', [['I-NA', 'in (Akkadogram: the Akkadian preposition ina; Hittite uses a case ending instead)']], xr=[dict(kind='akk', form='I-NA', what='“in”, the Akkadian preposition', hit=None, akk='ina')]),
   W('KUR', 'KUR', [['KUR', 'land, country (Sumerogram; Hittite utne)']], xr=[dict(kind='sum', form='KUR', what='land, country (the sign is a picture of hills)', hit='utne', akk='mātum')], hit='utne'),
   W('{URU}Lu-ú-i-ia', 'Lūiya', [['Lūiya', 'Luwiya, the Luwian-speaking lands to the south and west']]),
   W('na-aš-[m]a', 'našma', NASMA['m']),
   W('<I-NA>', 'ina', [['I-NA', 'in (Akkadogram: the Akkadian preposition ina; Hittite uses a case ending instead)']], xr=[dict(kind='akk', form='I-NA', what='“in”, the Akkadian preposition', hit=None, akk='ina')]),
   W('KUR', 'KUR', [['KUR', 'land, country (Sumerogram; Hittite utne)']], xr=[dict(kind='sum', form='KUR', what='land, country (the sign is a picture of hills)', hit='utne', akk='mātum')], hit='utne'),
   W('{URU}Pa-la-a', 'Palā', [['Palā', 'Pala, a land in the north-west, with its own language (Palaic)']]),
   W('[1 ME]', 'diš me', [['1 ME', 'one hundred: 1 and ME “hundred” (said by their Sumerian sign-names)']], nl=True),
   W('MA.NA', 'MA.NA', MANA['m'], xr=MANA['xr']), KUBABBAR(), PAI,
   W('a-aš-šu-še-it-ta', 'aššušetta', [['aššu', 'goods, property: aššušet “his goods” (-šet “his”) + -a “and”']]),
   W('šar-ni-ik-zi', 'šarnikzi', [['šarnink-', 'to make good, pay compensation for: šarnikzi “he makes good”']])],
   l='If in the-land of-Luwiya or in the-land of-Pala, [100?] minas silver he-gives and-his-goods he-makes-good.',
   i='If it is in the land of Luwiya or Pala, he shall pay [a hundred] minas of silver and make good the merchant’s goods.',
   n='I-NA “in” is an Akkadogram: the scribe writes the Akkadian preposition, and the Hittite reader turned it into a case ending as he read (KUR-e “in the land”). KUR “land” is a Sumerogram whose Hittite word, utne, is known from spellings elsewhere. The number at the start of line 12 is broken; Hrozný restored “100?” from the first half of the law.'),
 dict(ln=5, line=12, words=[
   W('ma-a-an', 'mān', [['mān', 'if, when']]),
   W('<I-NA>', 'ina', [['I-NA', 'in (Akkadogram: the Akkadian preposition ina; Hittite uses a case ending instead)']], xr=[dict(kind='akk', form='I-NA', what='“in”, the Akkadian preposition', hit=None, akk='ina')]),
   W('KUR', 'KUR', [['KUR', 'land, country (Sumerogram; Hittite utne)']], xr=[dict(kind='sum', form='KUR', what='land, country (the sign is a picture of hills)', hit='utne', akk='mātum')], hit='utne'),
   W('{URU}Ḫa-at-ti', 'Ḫatti', [['Ḫatti', 'Hatti, the Hittites’ homeland (URU = determinative for towns and lands)']]),
   W('[n]u-za', 'nuza', [['nu', 'and, then — the clause-linker'], ['-za', 'reflexive particle: the subject acts for himself']], nl=True),
   W('ú-na-at-tal-la-an-pát', 'unattallanpat', [['unattalla-', 'merchant, trader (the Hittite word behind DAM.GÀR): unattallan (accusative)'], ['-pát', 'the very one, himself (emphatic particle)']]),
   W('ar-nu-uz-zi', 'arnuzzi', [['arnu-', 'to carry, bring (away): arnuzzi “he brings”']])],
   l='If in the-land of-Hatti, and the-merchant himself he-brings.',
   i='If it happens in the land of Hatti, he shall bring the merchant himself (for burial).',
   n='The same merchant, now spelled out in Hittite: ú-na-at-tal-la-an, unattallan. So DAM.GÀR at the start of the law was read unattallaš. Within Hatti the killer must also deliver the body, presumably to the family. -pát (Hrozný read it -pé) marks “that very one”.'),
 dict(ln=6, line=14, p=True, words=[TAKKU(),
   LULU('LÚ.U₁₉.LU-aš', 'LÚ.U₁₉.LU-aš', '-aš subject ending'),
   W('LÚ-aš', 'LÚ-aš', [['LÚ', 'man (Sumerogram; Hittite pišna-) · -aš subject ending']], xr=[dict(kind='sum', form='LÚ', what='man, male person', hit='pišna-', akk='awīlum')], hit='pišna-'),
   NASMA, W('MUNUS-za', 'MUNUS-za', [['MUNUS', 'woman (Sumerogram) · -za: the ending shows the Hittite word ended in -nza']], xr=[dict(kind='sum', form='MUNUS', what='woman', hit=None, akk='sinništum')]),
   W('ta-ki-ia', 'takiya', [['tamai-', 'other, another: takiya “in another” (dative-locative)']]),
   W('URU-ri', 'URU-ri', [['URU', 'town (Sumerogram; Hittite ḫappiri-, which the ending -ri betrays) · -ri “in”']], xr=[dict(kind='sum', form='URU', what='town, city', hit='ḫappir(iya)-', akk='ālum')], hit='ḫappir(iya)-'),
   AKI, W('ku-e-la-aš', 'kuelaš', [['kui-', 'who, which: kuelaš “whose” (genitive)']]),
   W('ar-ḫi', 'arḫi', [['arḫa-', 'boundary, territory: arḫi “in the territory (of)”']]),
   W('a-ki', 'aki', AKI['m'], nl=True), W('1 ME', 'diš me', [['1 ME', 'one hundred: 1 and ME “hundred” (said by their Sumerian sign-names)']]),
   W('gi-pí-eš-šar', 'gipeššar', [['gipeššar', 'a measure of length, about half a metre (an ell); of land, a strip that long']]),
   W('A.ŠÀ', 'A.ŠÀ', [['A.ŠÀ', 'field (Sumerogram; Hittite kuera-)']], xr=[dict(kind='sum', form='A.ŠÀ', what='field: A “water” + ŠÀ “heart”, “watered ground”', hit='kuera-', akk='eqlum')], hit='kuera-'),
   W('kar-aš-ši-i-e-iz-zi', 'karššiyezzi', [['karš-', 'to cut, cut off: karššiyezzi “he cuts off”']]),
   W('na-an-za', 'nanza', [['nu', 'and, then'], ['-an', 'him, it (object, leaning on nu)'], ['-za', 'reflexive particle: for himself']]),
   W('da-a-i', 'dāi', [['dā-', 'to take: dāi “he takes”']])],
   l='If a-person, a-man or a-woman, in-another town dies, in-whose territory he-dies, 100 gipeššar field he-cuts-off and-it-for-himself he-takes.',
   i='If a person, man or woman, dies in another town, the one on whose land he dies shall cut off a hundred gipeššar of land, and the heir takes it for himself.',
   n='A death on someone else’s land: the landholder compensates with a strip of land. Who “takes” it is not said; Hrozný understood the dead person’s heir, which is still the usual reading. LÚ.U₁₉.LU “person” is a three-sign Sumerogram (Hrozný read it GALU.URU.LU); the reader said antuḫšaš. Notice the endings: -aš on LÚ.U₁₉.LU-aš and LÚ-aš, -za on MUNUS-za, and -ri on URU-ri. The scribe writes the Hittite ending after the Sumerian sign so the reader knows which case to say.'),
 dict(ln=7, line=16, p=True, words=[TAKKU(), LULU('LÚ.U₁₉.LU-an', 'LÚ.U₁₉.LU-an', '-an accusative ending'), ELLAM, KUISKI, DASUW, NASMA,
   ZUSU('[ZU₉]-<[Š]U>'), LAKI,
   W('ka-ru-ú', 'karū', KARU['m'], nl=True), N('1'), MANA, KUBABBAR(), PISKIR(), KINUNA, N('20'), GIN(), KUBABBAR(), W('pa-a-[i]', 'pāi', PAI['m']),
   PARN() | {'nl': True}, SUWAI('šu-wa-a-iz-[z]i')],
   l='If a-person free anyone blinds or tooth-his knocks-out, formerly 1 mina silver they-used-to-give, now 20 shekels silver he-gives, and-to-his-house he-looks.',
   i='If anyone blinds a free person or knocks out his tooth, they used to pay one mina of silver; now he shall pay twenty shekels of silver, and he shall be answerable with his house.',
   n='The first of the code’s revisions: karū “formerly” … kinuna “now”. The old penalty, a mina (40 shekels in Hatti), is halved to twenty shekels. dašuwaḫḫi “he blinds” is from dašuwant- “blind”; Hrozný (1922) took it as “wounds” — its exact sense was settled later. ZU₉-ŠU “his tooth”: the Sumerogram for tooth (the sign for “mouth” with a sign inside) with the Akkadogram -ŠU “his”. Hrozný restored the broken signs from the duplicate KBo VI 2.'),
 dict(ln=8, line=19, p=True, words=[TAKKU(), IRAN(), NASMA, GEMEAN, KUISKI, DASUW, NASMA, ZUSU('[ZU₉-<Š]U>'), LAKI,
   W('10', 'u', [['10', 'ten (numbers are said by their Sumerian sign-names)']], nl=True), GIN(), KUBABBAR(), PAI, PARN(), SUWAI('šu-wa-a-i[z]-zi')],
   l='If a-slave or a-slave-woman anyone blinds or tooth-his knocks-out, 10 shekels silver he-gives, and-to-his-house he-looks.',
   i='If anyone blinds a male or female slave or knocks out a tooth, he shall pay ten shekels of silver, and he shall be answerable with his house.',
   n='Again the slave rate is half the free rate (ten shekels against twenty); this law has no “formerly … now”.'),
 dict(ln=9, line=21, p=True, words=[TAKKU('[t]ák-ku'), LULU('LÚ.U₁₉.LU', 'LÚ.U₁₉.LU', 'here “of a person”'),
   W('SAG.DU-ZU', 'SAG.DU-zu', [['SAG.DU', 'head (Sumerogram; Hittite ḫaršar)'], ['-ZU', 'his — the Sumerian “your”, written for “his”']],
     xr=[dict(kind='sum', form='SAG.DU', what='head', hit='ḫaršar', akk='qaqqadum'), dict(kind='sum', form='-ZU', what='“his”: the Sumerian suffix “your”, used by Hittite scribes for any possessor', hit='-šši-', akk=None)], hit='ḫaršar'),
   KUISKI, W('ḫu-u-ni-ik-zi', 'ḫūnikzi', [['ḫuinink-', 'to injure, break (a head): ḫūnikzi “he injures”']]),
   KARU, N('[6'), GIN('GÍN]'), KUBABBAR(),
   PISKIR('[p]í-eš-kir') | {'nl': True},
   W('ḫu-u-ni-in-kán-za', 'ḫūninkanza', [['ḫuinink-', 'to injure: ḫūninkanza “the injured one” (participle)']]),
   N('3'), GIN(), KUBABBAR(), W('da-a-i', 'dāi', [['dā-', 'to take: dāi “he takes”']]),
   W('<A-NA>', 'ana', [['A-NA', 'to, for (Akkadogram: the Akkadian ana)']], xr=[dict(kind='akk', form='A-NA', what='“to, for”, the Akkadian preposition', hit=None, akk='ana')]),
   W('É.GAL-<LIM>', 'É.GAL-lim', [['É.GAL', 'palace (Sumerogram: É “house” + GAL “great”)'], ['-LIM', 'Akkadian genitive ending, as in Akkadian ekallim']],
     xr=[dict(kind='sum', form='É.GAL', what='palace, “great house”', hit=None, akk='ekallum'), dict(kind='akk', form='-LIM', what='the Akkadian ending of ekallim “of the palace”, kept as a spelling', hit=None, akk=None)]),
   N('3'), GIN('[GÍN]'), KUBABBAR(),
   W('da-aš-ki-ir', 'daškir', [['dā-', 'to take: daškir “they used to take” (iterative dašk-, 3rd plural past)']], nl=True),
   KINUNA,
   W('LUGAL-uš', 'LUGAL-uš', [['LUGAL', 'king (Sumerogram “great man”; Hittite ḫaššu-) · -uš subject ending']], xr=[dict(kind='sum', form='LUGAL', what='king: LÚ “man” + GAL “great”', hit='ḫaššu-', akk='šarrum')], hit='ḫaššu-'),
   W('<ŠA>', 'ša', [['ŠA', 'of (Akkadogram: the Akkadian ša)']], xr=[dict(kind='akk', form='ŠA', what='“of”, the Akkadian relative particle', hit=None, akk='ša')]),
   W('É.GAL-<LIM>', 'É.GAL-lim', [['É.GAL', 'palace (Sumerogram: É “house” + GAL “great”)'], ['-LIM', 'Akkadian genitive ending']],
     xr=[dict(kind='sum', form='É.GAL', what='palace, “great house”', hit=None, akk='ekallum'), dict(kind='akk', form='-LIM', what='the Akkadian ending of ekallim “of the palace”, kept as a spelling', hit=None, akk=None)]),
   W('pí-eš-ši-it', 'peššit', [['peššiya-', 'to throw away, give up: peššit “he has given up”']]),
   W('nu-za', 'nuza', [['nu', 'and, then'], ['-za', 'reflexive particle: for himself']]),
   W('ḫu-[u-ni-in-k]án-za-pát', 'ḫūninkanzapat', [['ḫuinink-', 'to injure: ḫūninkanza “the injured one”'], ['-pát', 'only, that very one (emphatic particle)']]),
   W('3', 'eš', [['3', 'three (numbers are said by their Sumerian sign-names)']], nl=True), KUBABBAR(), W('da-a-i', 'dāi', [['dā-', 'to take: dāi “he takes”']])],
   l='If of-a-person head-his anyone injures, formerly 6 shekels silver they-used-to-give: the-injured-one 3 shekels silver takes, for the-palace 3 shekels silver they-used-to-take. Now the-king the-palace’s (share) has-given-up, and only-the-injured-one 3 silver takes.',
   i='If anyone injures a person’s head, they used to pay six shekels of silver: the injured man took three shekels, and three shekels used to go to the palace. Now the king has given up the palace’s share, and only the injured man takes three shekels of silver.',
   n='A rare glimpse of reform: the king waives the palace’s half of the fine. LUGAL “king” is the Sumerogram whose Hittite reading, ḫaššuš, is known; ŠA É.GAL-LIM “of the palace” is a whole Akkadian phrase written into the Hittite (Akkadian ša ekallim), read as Hittite by the reader. Hrozný notes a scribal erasure after pí-eš-kir in line 22, and in line 24 the copy writes only “3 silver”, leaving out the word for shekels.'),
]
out = {'title': '𒁖𒆪 𒇽𒀭', 'titleRead': 'ták-ku LÚ-an',
 'about': 'The opening of the Hittite Laws, the law code of the Hittite kingdom in Anatolia, first written down around 1650–1500 BC and recopied for centuries; this tablet is a later copy. The scribes called the work by its first words, “If a man…”. §1–9 deal with killing and injury: whether the death came from a quarrel or an accident, a free person or a slave, a merchant abroad or at home. The price is paid in people, land or silver, and twice the code says what the fine used to be (karū) and what it is now (kinuna). Hittite was written in Babylonian cuneiform, and the text mixes three kinds of writing: Hittite words spelled in syllables, Sumerian word-signs (Sumerograms, red-brown) and Akkadian spellings (Akkadograms, blue), both read aloud as Hittite; tap a word to see which is which, and the Hittite word behind it where it is known.',
 'units': units}
json.dump(out, open(sys.argv[1], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(units), 'units')
