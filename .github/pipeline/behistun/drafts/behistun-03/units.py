# Behistun, Old Persian, §14–17 (col. I 61–83). Words in King & Thompson's notation, without brackets or hyphens.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lexbase import lex
TITLE = '𐎠𐎭𐎶𐏐𐎱𐎫𐎡𐎱𐎭𐎶𐏐𐎠𐎣𐎢𐎴𐎺𐎶'
TITLE_READ = 'adam patipadam akunavam'
ABOUT = ("Darius puts back what the false Smerdis had overturned: the sanctuaries he destroyed, and what he had taken from "
         "the people, “as it was before”. Then, he says, the first rebellions broke out: in Elam a man called Açina made "
         "himself king, and in Babylon one Nidintu-Bel claimed to be Nebuchadnezzar, son of Nabonidus, the last native "
         "king, and Babylon went over to him. The Elamite was brought to Darius in chains. Several words in §14 are rare "
         "and their meaning is a matter of guesswork; the notes say which.")
LEX = lex('behistun-02')
LEX.update({
 'parâbartam': [('parābarta-', 'taken away (parā “away” + barta- “borne”)')],
 'ava': [('ava', 'that (demonstrative, neuter)')],
 'patipadam': [('patipadam', 'back in its place (pati “back” + pada- “foot, footing”)')],
 'akunavam': [('akunavam', 'I made, I did (kar- “make, do”, 1st person imperfect)')],
 'adamšim': [('adam', 'I (pronoun, nominative)'), ('-šim', 'him, it (enclitic accusative)')],
 'gâthvâ': [('gāθvā', 'in its place (locative of gāθu- “place, seat”)')],
 'avâstâyam': [('avāstāyam', 'I set, I established (ava + stā- “stand”, causative, 1st person)')],
 'paruvamciy': [('paruvamciy', 'before, formerly (paruvam + the emphatic -ciy)')],
 'âyadanâ': [('āyadana-', 'place of worship, sanctuary (plural āyadanā)')],
 'tyâ': [('tyā', 'which (relative, plural)')],
 'viyaka': [('viyaka', 'destroyed, tore down (vi- + kan- “dig”, imperfect)')],
 'niyatrârayam': [('niyaçārayam', 'I gave back, restored (ni- + çāraya-; King and Thompson read niyatrârayam)')],
 'abicariš': [('abicari-', 'meaning uncertain: perhaps pastures, or farmland (accusative plural abicariš)')],
 'gaithâmcâ': [('gaiθā-', 'livestock, herds (accusative gaiθām)'), ('-cā', 'and (enclitic)')],
 'mâniyamcâ': [('māniya-', 'meaning uncertain: perhaps household servants, or homesteads (accusative māniyam)'), ('-cā', 'and (enclitic)')],
 'v(i)thabišcâ': [('viθ-', 'house, household; the royal house (instrumental plural viθbiš)'), ('-cā', 'and (enclitic)')],
 'tyâdiš': [('tyā', 'which (relative, plural)'), ('-diš', 'them (enclitic accusative plural)')],
 'Pârsamcâ': [('Pārsam', 'Persia (accusative)'), ('-cā', 'and (enclitic)')],
 'Mâdamcâ': [('Mādam', 'Media (accusative)'), ('-cā', 'and (enclitic)')],
 'patiyâbaram': [('patiyābaram', 'I brought back (pati + ā + bar- “bear”, 1st person imperfect)')],
 'hamatakhšaiy': [('hamataxšaiy', 'I strove, I labored (ham- + taxš- “work hard”, middle, 1st person)')],
 'v(i)tham': [('viθam', 'house, royal house (accusative of viθ-)')],
 'tyâm': [('tyām', 'the (linking pronoun, feminine accusative)')],
 'parâbara': [('parābara', 'took away (parā “away” + bar- “bear”, imperfect)')],
 'Âtrina': [('Āçina-', 'Açina, son of Upadaranma, rebel king of Elam (King and Thompson read Âtrina)')],
 'Âtrinam': [('Āçinam', 'Açina (accusative)')],
 'Upadara(n)mahyâ': [('Upadaranma-', 'Upadaranma, father of Açina (genitive Upadaranmahyā)')],
 'Uvajaiy': [('Ūvjaiy', 'in Elam (locative of Ūvja-; King and Thompson read Uvajaiy)')],
 'athaha': [('aθaha', 'said (θah- “say”, imperfect)')],
 'Uvajiyâ': [('Ūvjiya-', 'Elamite; the Elamites (plural Ūvjiyā; King and Thompson read Uvajiyâ)')],
 'hamitriyâ': [('hamiçiya-', 'rebellious, in revolt (plural hamiçiyā; King and Thompson read hamitriyâ)')],
 'Bâbiruviya': [('Bābiruviya-', 'Babylonian, a Babylonian')],
 'Naditabira': [('Naditabaira-', 'Nidintu-Bel, the Babylonian rebel (King and Thompson read Naditabira)')],
 'Naditabiram': [('Naditabairam', 'Nidintu-Bel (accusative)')],
 'Naditabirahyâ': [('Naditabairahyā', 'of Nidintu-Bel (genitive)')],
 'Ainairahyâ': [('Ainaira-', 'Ainaira, father of Nidintu-Bel (genitive; partly restored, after the Babylonian version’s Aniri)')],
 'Bâbirauv': [('Bābirauv', 'in Babylon (locative of Bābiru-)')],
 'Nabuk(u)dracara': [('Nabukudracara-', 'Nebuchadnezzar (Babylonian Nabû-kudurri-uṣur), the name the rebel took')],
 'Nabunaitahyâ': [('Nabunaita-', 'Nabonidus (Nabû-naʾid), last native king of Babylon, 556–539 BC (genitive)')],
 'Bâbiruš': [('Bābiru-', 'Babylon, Babylonia (nominative Bābiruš)')],
 'frâišayam': [('frāišayam', 'I sent (fra “forth” + iš- “send”, 1st person imperfect)')],
 'Uvajam': [('Ūvjam', 'to Elam (accusative; King and Thompson read Uvajam)')],
 'basta': [('basta-', 'bound, in fetters (past participle of band- “bind”)')],
 'anayatâ': [('anayatā', 'was led, was brought (nī- “lead”, passive)')],
 'mâm': [('mām', 'me (accusative of adam)')],
})
def W(s):
    return [(w, LEX[w]) for w in s.split()]
TDK = 'thâtiy Dârayavauš khšâyathiya '
UNITS = [
 {'ln': 14, 'p': True, 'words': W(TDK + 'khšatram tya hacâ amâkham taumâyâ parâbartam âha ava adam patipadam akunavam adamšim gâthvâ avâstâyam'),
  'l': 'Declares Darius the-king: the-kingdom which from our family taken-away was, that I back-in-its-place made; I-it in-its-place set.',
  'i': 'Darius the king declares: The kingdom that had been taken away from our family, I put back where it belonged; I set it in its place.',
  'n': ('patipadam akunavam, “made back-on-its-foot”, and gāθvā avāstāyam, “set in its place”, say the same thing twice, '
        'as Darius likes to. gāθu- is “place, seat”, also the throne. adamšim is adam “I” + -šim “it”.')},
 {'ln': 14, 'words': W('yathâ paruvamciy avathâ adam akunavam âyadanâ tyâ Gaumâta hya Maguš viyaka'),
  'l': 'As before, so I made the-sanctuaries which Gaumata the Magian tore-down.',
  'i': 'I rebuilt, as they had been before, the sanctuaries that Gaumata the Magian had torn down.',
  'n': ('yaθā … avaθā, “as … so”: “as (they were) before, so I made them”. āyadana- is a place of worship (ā + yad- '
        '“worship”). Why a Magian priest would have destroyed sanctuaries is not explained, and much has been written '
        'about it; the Babylonian version speaks of “the houses of the gods”.')},
 {'ln': 14, 'words': W('adam niyatrârayam kârahyâ abicariš gaithâmcâ mâniyamcâ v(i)thabišcâ tyâdiš Gaumâta hya Maguš adinâ'),
  'l': 'I gave-back to-the-people the-pastures (?) and-the-herds and-the-household-servants (?) and the houses, which-from-them Gaumata the Magian took-away.',
  'i': 'I gave back to the people the pastures (?), the herds, the servants (?) and the houses that Gaumata the Magian had taken from them.',
  'n': ('A hard passage: King and Thompson call the translation of these words very uncertain, and it still is. abicariš '
        'may be pastures or farmland; māniya- may be household servants or homesteads; viθbiš is “with the houses” (no '
        'i is written in it on the rock). -cā is “and”, added to the end of each word in a list. niyaçārayam “I gave back” '
        'is written with ç, which King and Thompson read tr. tyādiš is tyā “which” + -diš “them”, the people it was taken from.')},
 {'ln': 14, 'words': W('adam kâram gâthvâ avâstâyam Pârsamcâ Mâdamcâ utâ aniyâ dahyâva yathâ paruvamciy avathâ adam tya parâbartam patiyâbaram'),
  'l': 'I the-people in-its-place set, both-Persia and-Media and the-other lands. As before, so I what (was) taken-away brought-back.',
  'i': 'I set the people back in their place, in Persia, in Media and in the other lands. What had been taken away I brought back, as it had been before.',
  'n': ('The same verb that set the kingdom “in its place” now settles the people. tya parābartam, “what (was) taken away”, '
        'echoes parābartam at the start of §14, and patiyābaram “I brought back” answers it.')},
 {'ln': 14, 'words': W('vašnâ Auramazdâha ima adam akunavam adam hamatakhšaiy yâtâ v(i)tham tyâm amâkham gâthvâ avâstâyam yathâ paruvamciy'),
  'l': 'By-the-will of-Ahuramazda this I did. I labored until the-house the our in-its-place I-set, as before.',
  'i': 'By the will of Ahuramazda I did this. I labored until I had set our royal house back in its place, as it was before.',
  'n': ('hamataxšaiy, “I strove, I worked hard”, is a middle-voice verb (the -aiy ending); King and Thompson compare their '
        'restored hamadārayaiy in §9. viθ- is “house” in the sense of household or dynasty: the royal house.')},
 {'ln': 14, 'words': W('avathâ adam hamatakhšaiy vašnâ Auramazdâha yathâ Gaumâta hya Maguš v(i)tham tyâm amâkham naiy parâbara'),
  'l': 'So I labored by-the-will of-Ahuramazda, that Gaumata the Magian the-house the our not took-away.',
  'i': 'This is how I labored, by the will of Ahuramazda, so that Gaumata the Magian should not take away our royal house.',
  'n': ('Here yaθā means “so that”. The section closes on the word it opened with, “taken away” (parābara), now denied.')},
 {'ln': 15, 'p': True, 'words': W(TDK + 'ima tya adam akunavam pasâva yathâ khšâyathiya abavam'),
  'l': 'Declares Darius the-king: this (is) what I did after I king became.',
  'i': 'Darius the king declares: This is what I did after I became king.',
  'n': ('A one-sentence section, repeating the opening of §10 with adam “I” instead of manā “by me”. It marks the end of '
        'the Gaumata story; what follows are the revolts.')},
 {'ln': 16, 'p': True, 'words': W(TDK + 'yathâ adam Gaumâtam tyam Magum avâjanam pasâva I martiya Âtrina nâma Upadara(n)mahyâ putra hauv udapatatâ Uvajaiy kârahyâ avathâ athaha adam Uvajaiy khšâyathiya amiy'),
  'l': 'Declares Darius the-king: when I Gaumata the Magian killed, afterwards 1 man, Açina by-name, of-Upadaranma son, he rose-up in-Elam; to-the-people thus he-said: “I in-Elam king am.”',
  'i': 'Darius the king declares: After I had killed Gaumata the Magian, a man named Açina, son of Upadaranma, rose up in Elam. He said to the people: “I am king in Elam.”',
  'n': ('Elam (Ūvja), with its capital Susa, lay just west of Persia; its language is the second on the rock. King and '
        'Thompson read the name Âtrina and the land Uvaja; the sign they read tr is ç, so the name is Āçina. This rebel '
        'simply “said” (aθaha); he is the only one Darius does not call a liar.')},
 {'ln': 16, 'words': W('pasâva Uvajiyâ hamitriyâ abava abiy avam Âtrinam ašiyava hauv khšâyathiya abava Uvajaiy'),
  'l': 'Afterwards the-Elamites rebellious became; to him, Açina, they-went; he king became in-Elam.',
  'i': 'Then the Elamites rose in revolt and went over to Açina, and he became king in Elam.',
  'n': ('The same three steps as in Gaumata’s story, and in every revolt that follows: the people become rebellious '
        '(hamiçiyā abava), go over to the rebel (abiy avam ašiyava), and he becomes king. With the plural Ūvjiyā the verbs are plural too: the final -n of the 3rd person plural is not written, so abava(n) “they became” and ašiyava(n) “they went” look like the singulars.')},
 {'ln': 16, 'words': W('utâ I martiya Bâbiruviya Naditabira nâma Ainairahyâ putra hauv udapatatâ Bâbirauv kâram avathâ adurujiya adam Nabuk(u)dracara amiy hya Nabunaitahyâ putra'),
  'l': 'And 1 man, a-Babylonian, Nidintu-Bel by-name, of-Ainaira son, he rose-up in-Babylon; the-people thus he-deceived: “I Nebuchadnezzar am, the of-Nabonidus son.”',
  'i': 'And a Babylonian named Nidintu-Bel, son of Ainaira, rose up in Babylon. He lied to the people: “I am Nebuchadnezzar, the son of Nabonidus.”',
  'n': ('Nabonidus was the last native king of Babylon, deposed by Cyrus in 539 BC; his son Belshazzar (of the Book of '
        'Daniel) had died. A “Nebuchadnezzar son of Nabonidus” claimed the name of the great Nebuchadnezzar II. '
        'Naditabaira is the Old Persian form of the Babylonian Nidintu-Bēl (King and Thompson read Naditabira). His '
        'father’s name is partly restored, from the Babylonian version’s Aniri; Babylonian names in Old Persian dress lose '
        'some of their sounds. The rock writes Nabukudracara without the u after k (King and Thompson’s (u)).')},
 {'ln': 16, 'words': W('pasâva kâra hya Bâbiruviya haruva abiy avam Naditabiram ašiyava Bâbiruš hamitriya abava khšatram tya Bâbirauv hauv agarbâyatâ'),
  'l': 'Afterwards the-people the Babylonian all to him, Nidintu-Bel, went; Babylon rebellious became; the-kingdom the in-Babylon he seized.',
  'i': 'Then all the Babylonian people went over to Nidintu-Bel. Babylon rose in revolt, and he seized the kingdom in Babylon.',
  'n': ('kāra hya Bābiruviya, “the people the Babylonian”: hya links the adjective to its noun. xšaçam tya Bābirauv, “the '
        'kingdom in Babylon”, uses the neuter tya the same way.')},
 {'ln': 17, 'p': True, 'words': W(TDK + 'pasâva adam frâišayam Uvajam hauv Âtrina basta anayatâ abiy mâm adamšim avâjanam'),
  'l': 'Declares Darius the-king: afterwards I sent to-Elam; that Açina bound was-led to me; I-him killed.',
  'i': 'Darius the king declares: Then I sent (men) to Elam. That Açina was brought to me in chains, and I killed him.',
  'n': ('frāišayam “I sent” has no object: “I sent (an army)”. basta “bound” is the past participle of band- “bind”, '
        'the verb in bandaka- “bondsman” (§7). anayatā is a passive, “was led”. The Elamite revolt is over in one sentence.')},
]
