# §4–9 (Hrozný 1922 pp. 4–8, KBo VI 3 obv. I 8–24), modern notation
W = lambda r, say, m, **k: dict(r=r, say=say, m=m, **k)
# shared words
TAKKU = lambda r='ták-ku': W(r, 'takku', [['takku', 'if — the word that opens every Hittite law']])
KUISKI = W('ku-iš-ki', 'kuiški', [['kuiški', 'anyone, someone (kui- “who” + -ki “-ever”)']])
NASMA = W('na-aš-ma', 'našma', [['našma', 'or']])
PAI = W('pa-a-i', 'pāi', [['pai-', 'to give: pāi “he gives”']])
PARN = lambda r='pár-na-aš-še-e-a': W(r, 'parnaššea', [['parn-', 'house, household (stem of per “house”): parnaššea “and to his house” (-šše “his”, -a “and”)']])
SUWAI = lambda r='šu-wa-a-iz-zi': W(r, 'šuwāizzi', [['šuwai-', 'to look (to): šuwāizzi “he looks”; parnaššea šuwāizzi “he looks to his house for it” — he is answerable with his household']])
SAGDU = lambda r='SAG.DU': W(r, 'SAG.DU', [['SAG.DU', 'head; here a person, a head counted (Sumerogram)']],
            xr=[dict(kind='sum', form='SAG.DU', what='“head” (SAG “head” + DU), here a person counted as a head', hit='ḫaršar', akk='qaqqadum')], hit='ḫaršar')
KUBABBAR = lambda r='KÙ.BABBAR': W(r, 'KÙ.BABBAR', [['KÙ.BABBAR', 'silver, the Hittites’ money (Sumerogram “white precious metal”)']],
            xr=[dict(kind='sum', form='KÙ.BABBAR', what='silver: KÙ “precious metal” + BABBAR “white”', hit=None, akk='kaspum')])
GIN = lambda r='GÍN': W(r, 'GÍN', [['GÍN', 'shekel, a weight of silver (about 8 grams; 40 to the mina in Hatti)']],
            xr=[dict(kind='sum', form='GÍN', what='shekel', hit=None, akk='šiqlum')])
MANA = W('MA.NA', 'MA.NA', [['MA.NA', 'mina, a weight of silver (40 shekels in Hatti)']],
            xr=[dict(kind='sum', form='MA.NA', what='mina', hit=None, akk='manûm')])
KARU = W('ka-ru-ú', 'karū', [['karū', 'formerly, before — opens the code’s “formerly … now” revisions']])
KINUNA = W('ki-nu-na', 'kinuna', [['kinuna', 'now — the new rate after a karū “formerly”']])
PISKIR = lambda r='pí-eš-kir': W(r, 'piškir', [['pai-', 'to give: piškir “they used to give” (iterative pešk-, 3rd plural past)']])
LULU = lambda r, say, case: W(r, say, [['LÚ.U₁₉.LU', 'person, human being (Sumerogram; Hittite antuḫša-) · ' + case]],
            xr=[dict(kind='sum', form='LÚ.U₁₉.LU', what='a human being: LÚ “man” + U₁₉.LU “person”', hit='antuḫša-', akk='awīlum')], hit='antuḫša-')
DASUW = W('da-šu-wa-aḫ-ḫi', 'dašuwaḫḫi', [['dašuwaḫḫ-', 'to blind, make blind (from dašuwant- “blind”): dašuwaḫḫi “he blinds”']])
LAKI = W('la-a-ki', 'lāki', [['lāk-', 'to knock out, knock down: lāki “he knocks out”']])
ZUSU = lambda r='ZU₉-<ŠU>': W(r, 'ZU₉-šu', [['ZU₉', 'tooth (the sign KA “mouth” with UD inside; Sumerogram)'], ['-ŠU', 'his (Akkadian suffix, written for the Hittite -šši)']],
            xr=[dict(kind='sum', form='ZU₉', what='tooth', hit=None, akk='šinnum'), dict(kind='akk', form='-ŠU', what='“his”, the Akkadian possessive', hit='-šši-', akk='-šu')])

U_B = [
 dict(ln=4, line=8, p=True, words=[
   TAKKU('[ták]-ku'), W('ÌR-an', 'ÌR-an', [['ÌR', 'slave, male servant (Sumerogram) · -an accusative ending']],
       xr=[dict(kind='sum', form='ÌR', what='male slave', hit=None, akk='wardum')]),
   NASMA, W('GÉME-an', 'GÉME-an', [['GÉME', 'slave-woman (Sumerogram MUNUS.KUR “woman of the mountain-land”) · -an accusative']],
       xr=[dict(kind='sum', form='GÉME', what='female slave, written MUNUS “woman” + KUR “mountain land”', hit=None, akk='amtum')]),
   KUISKI, W('wa-al-aḫ-zi', 'walḫzi', [['walḫ-', 'to strike, hit: walḫzi “he strikes”']]),
   W('na-aš', 'naš', [['nu', 'and, then — the clause-linker; -aš “he” leans on it: naš “and he”'], ['-aš', 'he, she (subject, leaning on nu)']]),
   W('a-ki', 'aki', [['ak-', 'to die: aki “he dies”']]),
   W('ŠU-ZU', 'ŠU-zu', [['ŠU', 'hand (Sumerogram; Hittite keššar)'], ['-ZU', 'his — the Sumerian “your”, which Hittite scribes write for “his, her”']],
       xr=[dict(kind='sum', form='ŠU', what='hand', hit='keššar', akk='qātum'), dict(kind='sum', form='-ZU', what='“his”: the Sumerian suffix “your”, used by Hittite scribes for any possessor', hit='-šši-', akk=None)], hit='keššar'),
   W('wa-aš-ta-i', 'waštai', [['wašta-', 'to sin, do wrong, err: waštai “it errs”']]),
   W('a-pu-u-un', 'apūn', [['apa-', 'that one, he: apūn “him” (accusative)']], nl=True),
   W('ar-nu-zi', 'arnuzi', [['arnu-', 'to carry, bring (away): arnuzi “he brings”']]),
   W('<Ù>', 'u', [['Ù', 'and (Akkadogram, Akkadian u)']], xr=[dict(kind='akk', form='Ù', what='“and”, the Akkadian conjunction', hit=None, akk='u')]),
   W('1', 'ištarna?', [['1', 'one']]), SAGDU(), PAI, PARN('pár-na-aš-še-e-[a]'), SUWAI()],
   l='If a-slave or a-slave-woman anyone strikes and-he dies, (if) hand-his errs, that-one he-brings and 1 head he-gives, and-to-his-house he-looks.',
   i='If anyone strikes a male or female slave and he dies, but only his hand was at fault, he shall bring him (for burial) and give one person, and he shall be answerable with his house.',
   n='The slave version of the law before it: the same accident, half the price (one person instead of two). ŠU-ZU wašta- “his hand errs” is the code’s phrase for an unintended blow. Hrozný printed the sign group as KA.AZ.ZU but translated “his hand”; it is read ŠU-ZU today, as the parallel copy’s ŠU-aš-še-it (keššaršet, “his hand”) confirms. SAG.DU “head” counts people: the killer hands over a person, a slave, to replace the dead.'),
]
