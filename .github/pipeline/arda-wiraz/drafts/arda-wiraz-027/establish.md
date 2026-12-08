# Establish — arda-wiraz-027: chapters 92–98 of Haug & West 1872

The pages are in source/pages/n<leaf>.jpg (leaf = printed page + 101). Each page has, top to bottom: the
Pahlavi text in Pahlavi type with small sentence numbers inside the lines; a rule; Haug's Roman reading of the
same sentences, numbered the same way; the manuscript variants in small type. The running head names the
chapter and sentences on the page ("Ardâ-Vîrâf IV. 12–30"); a new chapter has a centred heading "Chapter N."
in both the Pahlavi block and the Roman block.

The print numbers its chapters in Roman numerals (Chapter II., Chapter XLV.). This part starts at the heading for
chapter 92, on or just after leaf n226, and ends with the last sentence of chapter 98 (the line before the
heading for chapter 99).

You write two files and then pin them (`python3 ../run3/r3.py pin arda-wiraz arda-wiraz-027`).

## 1. source/established/arda-wiraz-027.txt — Haug's Roman reading
Read the Roman block of each page from the image (Read the page file; crop and enlarge with Pillow where a
letter is unclear). The OCR below is a help for the words only: its accents are wrong almost everywhere, so
every letter with a mark (â ê î ô û, ŏ, ḍ, sh, ch, kh) comes from the image. Copy exactly what Haug prints,
including his hyphens and his -i; words he sets in italics (not in all his manuscripts) are copied without any
mark. Leave out the variants at the foot.
Format, one sentence per line:
    # label: Chapters 92–98 · <six words or fewer saying what happens, in plain English>
    # leaves: <first leaf>-<last leaf>
    92.1<TAB>Va akhar …
    92.2<TAB>…
The label is what the reader sees in the library, so make it say what is in these chapters (for the hell
chapters: whose punishment, e.g. "Chapters 24–27 · Hell: false measures, bad rulers, the slanderer").

## 2. source/established/arda-wiraz-027.cut.json — where each sentence's Pahlavi sits
`python3 tools/sheet.py <leaf> …` writes numbered sheets to drafts/_sheets/ (one strip per printed line, L0 at
the top; the word shapes of each line boxed and numbered from the RIGHT, 0 first). Read them and write:
    {"leaves": {"226": {"lines": [6, 7], "num": {"6,0": "92.1", "7,4": "92.2"}, "drop": ["7,9"]},
                 "227": {"lines": [0, 1, 2, 3, 4, 5, 6, 7], "num": {…}, "drop": [...]}}}
- "lines": the strips that are Pahlavi text of THIS part, in order. Leave out: the heading lines "Chapter N.",
  the Roman lines, the footnotes, and on the first and last leaf the lines of the neighbouring chapters.
- "num": every small sentence number in those lines, as "line,shape": "chapter.sentence". A sentence's shapes
  are everything from its number to the next number, across line and page ends.
- "drop": shapes that are not words: the small rings (o) the print sets before some numbers, and the
  ornament (⁘) at the end of a paragraph.
If a number is fused in one box with a word, or a word is split in a way that hides a number, do not guess:
put the sentence id on the nearest box, say so in LOG.md, and go on.
The pin checks that the numbers in the cut file are exactly the sentences of the .txt, in order.

## OCR of the Roman text for these chapters (words only; accents unreliable)
Chapter  XCII. 

j^  )r^-Hj  _^^  rw)^  rws^)  jj^P  ^))ytD^  -oc^  i 

5  afash  hu-cliaslimyish  va  rastyish  madam  pcshimurdn  va  pasimaran 
la  niktrid,  6  va 'bara  val  lihvdduhd-kAmakih  va  azurih  madam  khva- 
staran  pavan  hhcshm  va  sanrjlh  diaid. 

Chapter  XCII. 

1  Adinam  khaditdnd  riiban-i  valmanshan  munshdn  mM\-i  darino 
madam  chaslim  makhUmid  yekcwhnundd. 

2  Afam  pursid  aigh :  Denman  tariu  maman  vanas  kard,  mun  riibano 
angim  giran  padafras  yedruned? 

'■>  Yemaleliined  Srosh-yasharubo,   va  Ataro  yedato,   4  atgh:  Den- 
man rubdn-i  valman 


3,  G.  D.    ))A3Jii) 


XCI.    5,  G.  D.    )y>iJ^^(^^^  •       5,  I'J-  i>.  omits   a  .      6,  4.  K.q  omits  final  j .       6,  10. 

K20  om.       G,  11.  often  written    W*-^^  •       6,  12.  D.  Koq  om.       G,  13.  Hia  snih, 

Sans,  shastram ;  Dest.  roads  Jchashmgin/d  for  6,  11—13. 
XCII.    1,2.   K20    ^^.      1,5.  D.    ^^'^    Be  om.       1,6.  He,  Koq  omit   J.        1,10—11. 

IV  has  P^   for  ^    and    ^.     4,1.  D.  )^.      4,3.  K^o  J.      4,  4.  D.  adds  J. 


126  ArcU-Viraf  XCIII.  1  — 6. 

Chapter  XCIII. 

TtDe))**  rooy  (o  ^^^))^)  wc)^  n)0\^)  ^)^y  <;o5  -fo*  i 
^M^v  ^  ^^  ->^)  ^e)o»  )  -lo"^^  )  ^)^  ^0*  1  2  ^ev^  H)^ 

^0  ^)y^y  -^^  ^-^-^  ^_M)>\:  )^  )  <i   5^M)>o  -^  ))03  \)^  1 

dusli-chashmsin  munshdn  nadiikili  miii  marduman  lakhvar  dasht. 

Chapter  XCIII. 

1  Afam  did  luban-i  valmanshan  munshdn  nikunsar,  yiii  dushahu, 
aupast  yekavimunad;  3  va  azir  dud  va  garmili,  va  azvar  vad-i  sard, 
madam  ramitund  yekavlmCmdd. 

3  Afam  pursid  aigh:  Denman  tanudii  maman  vanas  kard,  miin 
rubdno  angun  giran  padafras  yedrtined  ?    ■ 

4  Yemaleluned  Siosh-i  yasliarubo,  va  Ataro  yedato,  5  aigh:  Den- 
man luban-i  valmanshim  wm;z,  pavan  stih,  jinak  va  khan-2  kaiiivanikan, 
ra  aspanj  va  jinak  va  tanur  barijano  la  yehabimd;  G  va  mun  yeha- 
bund  mozd  minash  yansegund. 


XCII.    4,  6.  Koo  adds        Vftl)     )]^  ' 

XCIII.    1,  5.  K20   adds  ^.       2,  1.  D.  ora.       2,  12.  His  om.       3,  5.  D.  K.-o  ))^  .    3,10. 
K20  omits  final   )  .        5,  5.  K..o    J4(^^)^.        5,  7.  Kon    J^Q'ftD  *         "''  ^*^-  ^^-» 

omits   J.      5,12,  K20  J«     6,1.  K20  om.     6,3.  K20  COO  *     '^' ^'  "^^  '"   *^' 

but  K20. 


Anla-Ytraf  XCIV.  l-(5.  127 

Chapter  XCIV. 

o^e)^  )  3i>^   ^0^  -u3  3ji^   ^^^)  j^^,^   ^^  ^,.^^)   WO^) 

6*^0  ^*M)>o  >*oo^^  ■'^^)^  -^1  ^-Kj  -^J  -"rej)  j-«o^e)»)'  i  tj  ^)^ 


Chapter  XCIV. 

i  Adinam  IcltudUund  riiban-i  vaJmansliun  munshdn  mini  pavan 
yadnian-i  nafshman,  pestano-i  nafsliman  madam  tavak-/  garm  hankhe- 
tund  yekavimunad,  2  va  kust  val  kust  hamdt  garddnast. 

3  Afam  piirsid  aigli:  Denman  iieslnnandn  maman  vanas  kard, 
man  rubanu  angiin  giran  padafras  yedruned? 

4  Yemalelum'd  Srosh-yasliariibo,  va  Ataro  yedato,  5  aigh:  Den- 
man  ruban-i  valmanshan  neshmanan  man  kudak-i  nafshman  shir  hi  ye- 
habund,  nizar  va  tapah  kard;  6  va  gudftih-i  stih  rai,  shir  val  kudak-i 
khadihan  yehabund. 


XCn'.  1,2.  K.o  f^-i*  1,4.  some  Paz.  MSS.  have  zana;  Sans,  dargatmatdm. 
Ij  5— 6.  so  in  all;  Saii.s.  2/aiJi  yat  tat-  1,  13.  all  omit  J.  2,  1  —  6.  Iuq  om. 
2.1-4.    B.     jy^)^    )yt^)^    1^.       3,.^.  K,o  ^S-  =   ))^.      6,2.  D.IIe,  H,8, 


->i^^    ^Y 


128  Ard.^-VlrAf  XCV.  I.-XCVI.  1. 

Chapter  XCV. 

)  5^V  ^  *^   53>o  ^  ^-*o  ,^e3)  -^^^i^  iiT  ,^^)  ^)P^  T^) 

0%  ^)v-^)  5^3  •'^^  T^^v 

Chapter  XCVJ. 

Chapter  XCV. 

1  Adinam  khiiditimd  ruban-i  nesliman-I  miin  kof-I  pavan  pestaii 
hamai  kliefrund,  2  va  tislmak  va  giirsak  hamai  yelievimd. 

3  Afam  pursid  aigh:  Denmaii  nesJima?i  maman  vaniis  kavd? 

4  Yemaleluned  Siosh-i  yasliarubo,  va  Ataro  yedato,  5  aigli:  Don- 
man  ruban-/  valman  darvand  neshman  mun  kudak-/  nafshman  sliir  la 
yehabund,  I)  ?;«  giirsak  va  tislmak  shedkiind;  7  va  henafshman  hdmak-i 
(1^-  va  v(ircn-i  «i'«rr/?j-mai-zishnik  rai,  levatman  gabra-i  biganak  vazluud. 

Chapter  XCVI. 
1  Adinam  khadittmd  riiban-i   gabra-I   mun   huzvcmo   peskund  ye- 
kavimiinad. 


XCV,   1,  G.  D.  omttg      v^   IIis  karafe,  Sans,  Mlevaram.      3,5.  Kjo  ))^ ,    5,3.  K^o 

ojnits  J.        5,4.  D.  adds  J  5    K^o    i>)  ♦        5,8.  Iv.,o  omits  J.  6,1.  Koq  om. 

7,2.    D.  omits       l.        7,  3— G.  D.   J)y.U^     5^5*       ^' '^-  -^^^o  ''^^^^    '"^"^    )' 

XCVI.    1,2,  He,  Kjo    ^5,        1,  C.  Iv,.o    omits  final    ^. 


Arda-Yiruf  XCTT.  2.-XCYII.  1.  129 

Chapter  XCVII. 

o°o   ^J,^1-^ 

■^'  va  pavan  mm  liamai  kashend,  va  nasai  hamai  pezkund  ^  va  pavan 
koi'iz  padmayend. 

3  Afam   pursid    aigh:   Denman  gabrd    maman    vanas    kard,    mun 
rCihund  angun  giran  padafras  yedruned? 
m  4  Yemaleluned  Srosli-yasharubo,   va  Ataro  yedato,    5  aigli:    Den- 

man ruban-i  valman  darvand  gabra  munasli,  pavan  stih,  tuklim  yanse- 
gund,  6  afasli  guft  aigh:  Pezkimam;  afasli  la  afsliiind;  7  afasli  khiird, 
va  Spendarmad  damik  drozano  kard. 

Chapter  XCVII. 

1  Adinam  khaditund  rdban-i  gabra-I  va  nesliman-I  mun  huzvan 
peskund  yekavimunad. 


XCYI.    2,  G.   K^o   om.        2,9.   His    bnnid ,    Sans,    chhinatti;    compare    Chald.    pjn. 

3,  5.  K20    ))^.      3,  10.  K,o  omits  final.  J.       6,4.    Hi,    hrUiam ,   Sans,   ^iptam. 

7,3.  K,o  om.        7,  G.  D.    (Op5  J     K  0  ))(«9V-i  •       "',"<■  Kjo  adds  final  j. 
XCVII.    1,2.  K,o    ^5. 


130  Arda-Viraf  XCVII.  2.-XCVIII.  2. 

)yj^  j^P  )^  ^)5  -o^n  rff  y^))^  ^r  tit  ^^^^^  ^^  ~ 

io  ^)^  ))Gy^  ,^e))  ■^)^v  1  '^    ^e))^  % 
•  Chapter  XCVIII. 

)  so^  j^  ^^^-^  ' )i-^^^  -"i^^  ^)irQ)^  -fro-  1 

2  Afam  pursid  aigh:  Denman  taniian  maman  vanas  karcl,  mtm 
rubdn  dngun  giran  padafras  yedrtined  ? 

3  Yemaleluned  Srosli-yasliarlibo ,  va  Ataro  yedato,  4  aigli:  Den- 
man rAban-i  valmanshdn  darvand  gabra  va  nesliman  mvinshan,  pavan 
zivandakan,  kadbd  va  aiidst  kabed  guft;  o  va  ruban-i  nafshman 
drozano  hard. 

Chapter  XCVIII. 

i  Adinam  khadltund  ruban-i  neshnian-I  va  gahrd-I  mini  madam 
rtd  va  bara  vashtamimcL 

2  Afam  pursid  aigli:  Denman  tanuan  maman  vanas  hard,  man 
rubdno  dngun 


XCVII.  2,1.  Koo  prefixes  ).  2,  9.  D.  fljLU.  2,10.  Ho  adds  J.  2,11.  K.o  omits 
final  )>  4,4.  K,o  ^)*  4,5.  D.  )>*0)p^;  K,o  om.  4,12.  Hig  snr.  4,14. 
D.    ^^Y»>      5,3.  His  om.       5,4.  \\^  ^)^^p5«       5,5.  K,o    ))^)^  • 

XCVIII.  1,2.  K.o  ^5'  1,  5— G.  His  om.  1,9.  lIi,  sar  rcsid,  Sans,  skirasah 
Chldnatti.  1,10.  K,o  om.  l,  12.  D.  has  ^  for  ^.  2,8.  Koq  adds  final 
).       2,  9..D.    OOU.       2,10.  K20  has  J   for    ^ ,        2,11.  He  omits  final   ^. 


Arda-Viraf  XCVIII.  3.-XCIX.  2.  131 


