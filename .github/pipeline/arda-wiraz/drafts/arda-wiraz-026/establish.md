# Establish — arda-wiraz-026: chapters 87–91 of Haug & West 1872

The pages are in source/pages/n<leaf>.jpg (leaf = printed page + 101). Each page has, top to bottom: the
Pahlavi text in Pahlavi type with small sentence numbers inside the lines; a rule; Haug's Roman reading of the
same sentences, numbered the same way; the manuscript variants in small type. The running head names the
chapter and sentences on the page ("Ardâ-Vîrâf IV. 12–30"); a new chapter has a centred heading "Chapter N."
in both the Pahlavi block and the Roman block.

The print numbers its chapters in Roman numerals (Chapter II., Chapter XLV.). This part starts at the heading for
chapter 87, on or just after leaf n220, and ends with the last sentence of chapter 91 (the line before the
heading for chapter 92).

You write two files and then pin them (`python3 ../run3/r3.py pin arda-wiraz arda-wiraz-026`).

## 1. source/established/arda-wiraz-026.txt — Haug's Roman reading
Read the Roman block of each page from the image (Read the page file; crop and enlarge with Pillow where a
letter is unclear). The OCR below is a help for the words only: its accents are wrong almost everywhere, so
every letter with a mark (â ê î ô û, ŏ, ḍ, sh, ch, kh) comes from the image. Copy exactly what Haug prints,
including his hyphens and his -i; words he sets in italics (not in all his manuscripts) are copied without any
mark. Leave out the variants at the foot.
Format, one sentence per line:
    # label: Chapters 87–91 · <six words or fewer saying what happens, in plain English>
    # leaves: <first leaf>-<last leaf>
    87.1<TAB>Va akhar …
    87.2<TAB>…
The label is what the reader sees in the library, so make it say what is in these chapters (for the hell
chapters: whose punishment, e.g. "Chapters 24–27 · Hell: false measures, bad rulers, the slanderer").

## 2. source/established/arda-wiraz-026.cut.json — where each sentence's Pahlavi sits
`python3 tools/sheet.py <leaf> …` writes numbered sheets to drafts/_sheets/ (one strip per printed line, L0 at
the top; the word shapes of each line boxed and numbered from the RIGHT, 0 first). Read them and write:
    {"leaves": {"220": {"lines": [6, 7], "num": {"6,0": "87.1", "7,4": "87.2"}, "drop": ["7,9"]},
                 "221": {"lines": [0, 1, 2, 3, 4, 5, 6, 7], "num": {…}, "drop": [...]}}}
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
Chapter  LXXXVII. 

Chapter  LXXXVI. 

1  Adinam   kliaditund   riiban-i   neshman-I    2  miin   mdrl-i  sazdim 
pavan  tanii  lala  vazlund,  va  pavan  piimman  bara  yatimd. 

3  Afam  pursid  aigh:  Denman  tauu  maman  vanas  kard?   aigh  rCi- 
bdno  angiiii  giran  padafras  yedruned  ? 

4  Yemaleluned  Srosli-yasliarubo,  va   Ataro  yedato,    5  aigh:   De7i- 
man  rubdn-i  valman  darvand  ncshman  mun  hJtvctuk-das  vindsid. 

Chapter  LXXXVII. 

1  Adinam  khaditund  riibdn-i  ncshmcm-I  2  mCai  pavan  shdfiak-i 
asrnin , 


,XXXVI.    2,2—3.  He  omits   J  J    Hi,  ^and  other   Paz.  MSS.  omit    )v3ja    J  J    B.  P. 

)jj3j3fl    j)jJ^;    Dest.  suggests   ^^3j>    )    3i*^.       2,8.  or  perhaps   slzdrd, 

compare  Z.  s'izfidrem,  Vend.  XIII.  2.3,4.  2,4.  His  and  other  Paz.  MSS,  add 
htm  —  J)f  A  .  3,  9.  perhaps  miswritten  for  )j^.  3,  10.  K.,o  omits  final  f . 
5, 2.  — LXXXYII.  6,1.  onlj-  in  Hjg,  and  restored  here  from  the  Paz.,  as  it 
seems  to  supply  a  necessary  connecting  link  in  the  narrative.  5,  8—9.  Sans. 
sha.itCiadatham  pimyan  naadsha. 


120  Ania-Viraf  LXXXVII.  3-9. 

ViL  VO)rQl»  V)  -^-^  ))^  )  ^  *  5^n)>o  -^  ^-o  i^^ej)  j^^h 

<«?/«  va  rud-i  nafshman  hamdi   randtd;    3  va  pavan  pestdn,   kof-i 
ashitn  Jiamdi  khefrimd. 

4  Afam  pursid  aigJi:  Denman  ncsliman  maman  vands  hard? 

5  Ycmalelimcd  Srosh-ijasharuhd,  va  Ataro  ledato,  (i  aifjh:  Den- 
man ruban-i  valman  clarvand  n^shman  munash,  pavan  stih,  ba-::akd 
kai'd,  7  va  khvdstak  kdmak-i  rdi,  kudak-i  nafshman  shir  la  ychahund. 
8  Ya  kevan  hamai  vang  vacimed  aigh:  Latamman  vad  denman  kof 
khefrunam,  va  zak  kudak  shir  ychabunam.  9  KeiSan  vad  fiashakard 
:Stffc  kudak  la  vdmtCmcd. 


LXXXVII.  4,  3—8.  supplied  by  guess,  as  this  sentence  is  always  abbreviated  in  Hig. 
6,3.  K20  removes  J  to  6,4.  6,7.  IIjs  Ice  =  )^»  6,9.  Hj^  zendiga  = 
U)^tu3  .  6,10-11.  His  Sans.  pdpaJcarmniini  sanjdtd.  7,1—4.  His  om- 
7,3.  K...6  prefixes  ),  7,9.  K.o  C^O  i  ^'^  ^^^^  ^"^^  qdstdn  gctM  rd. 
8,7.  His  Pa',  oin.,  fians.  pratisljtha.  8,13—14.  Hjg  tho  =  ^3  5  K,o  adds 
Vii«^) .  8, 16  His  adds  ke  pa  zendiga  ne  ddd  —  ^a))y-^  ))^  )^ 
^))ojy^  -»*^5  J'^^n  prefixes  -j*3.  9.1.  His  om. ;  K26  prefixes  ).  9,4.  His 
adds  Jcoh  u'e  khankl  a  ^^  iS  )  ^)pO»  -^  ^)j  '  ^'  ^-  ^^^»  "^^^^  ^"'''' 
),      9,7.  His  wn?>?  ^MTtl)^- 


Arcla-VIraf  LXXXYIIT.  i  -  7.  121 

Chapter  LXXXVIII. 

)l>^  j^p  )^  ^)^  ^^))  ^  ))^  ^^  ^  ^^na  "^ey  4 

-•i-^^^  "<5^  '  ^'5  -O)^^-^  ))r^^  -"TtD  ))e)  -«o)i^  -^  ^)y^ 

\ 


Chapter  LXXXVIII. 

1  Adinam  khaditund  ruban-i  gabra-I  2  niiln  nikunsar  min  dar-I 
avikht  yeluivimuncu] ^  va  liamai  mar::td;  3  afshan  shusar  yin  piimman 
va  gosh  va  vinik  shedhdmj. 

4  Afam  pursid  aigh:  Denman  taiiti  maman  vanas  kard,  7nan  ru- 
hdno  ungun  giran  padafras  yedruncdy 

5  Yemalelimed  Srosli-yasharubo ,  va  Ataro  yedato,  6  aigh:  Den- 
man mban-i  valman  darvand  gahrd  munash,  pavan  stih,  avaruno-niar- 
zishnih  kard;  7  afash  neshmau-i  khadihan  fr^ft  va  niyazan  kard. 

I.XXX.YIII.  2,  6.  D.  has  ^  for  ^ .  2.  9.  His  Sans,  mathnanti :  Best,  suggests 
p^^p.^.  3,  9.  D.  has  ^  for  ^  J  Hjc,  adds  vasli  dud  had  hiti  ajcr  Mu- 
coid =  ^)Hy)  ^^  ^){  "Xj^-^  j^v  -"00* •    ■*'•'•  ^*'  'tit'    "*' ^^-  ^'^-0 

has  J  for  ^.  4,  11.  K..o  omits  final  ).  4,14  K,o  oni.  C,  (J.  Hj^  adds  A-r 
(pa)  zend'Kja  61  zani  dashia  snd  =  -^J^^)  ■=>)  Y^-^)Y^  MS)  )^ 
^)y)3)  ^^OO^'  T.  2.  Kjo  omits  J.  7, 4.  I),  has  y,  He.  K,c  £25? 
Koo    ^1    for    ^i  ,       7,5.  Koo  om, 

16 


122  Arda-Ytraf  LXXXIX.  1  -  0. 

Chapter  LXXXIX. 

^^^  j^ooiej  T^  ^^reDe)J^  )  3   W^-^  -^".^   V)  -*"^  5^"^"* 

>»O0T^)  JJf^P  T^)*  tiil  ''  'W5  <)^  ) Jp-^  J-^y^  ^))),^  ^ 


Chapter  LXXXIX. 

1  Adinam  khadttund  ruban-i  valmanshan  mun,  yin  dushahu,  vi- 
jilrish  rai  kiist  val  kust  patkuft ;  2  va  tishnakili  va  gursakih  va  sai- 
mak  va  garmak  rat  vaug  liamai  daslit;  3  va  khrafstardn  min  pusht-/ 
ragelman  va  avarik  andam  lianiai  peskund. 

4  Afam  piirsid  aigh:  Denman  valmanshan  ruhdnun  maman  vanas 
kard^  mun-  rubdno  dngiin  girdn  pudnfrus  yedruncd  ? 

5  Yeraaleluued  Srosli-i  yasliaiubu,  va  Ataro  yOdatu,  G  aigli:  Den- 
man inbiln-i  vaJmanshun  darvanddn  munslian,  pavan  stilt.,  klnuishn  va 
vastarg  min  nafshman  tana  parddkht 


LXXXIX,  1,2.  ^^  in  all  but  K,.o.  1,13.  D.  has  p^  I'or  ^.  2,5.  Koo  om. 
3,2,  He,  K,o  ^3)yiQ)^3AJ.  3,4.  D.  has  )  for  J.  4,5.  lv,o  ))^  ,  4,6. 
D.  )^l)3  ^  K\.o  om.  4, 9— 15.  K,,o  om.  G,  4  5.  K20  -"))>  ^)y^  ^)  ' 
G,  8.  Koo  J^fQ).  6,  13—14.  ))C^)^,^WO  in  all  hut  K,„.  G,  15.  so  in  D.  He; 
I'^io,  K,,e  ^OO-^^^d) )  ihn  imraildsf,  ^tms.  prahJnVan  hitmn ;  Best,  sug- 
gests ytD-w^ej- 


Anla-Yhaf  LXXXIX.  7.  — XC.  2.  123 

-?eva  ^^^'  t^'^y  2!^v  ))j  11  ^)y^)    -^^^  >*0'  ^)  ^ro)^)*' 
Chapter  XC. 

)    ^O    r^W    WO)i^    WOr^)    -M)^V     ^MfQ)^    -00^     1 

yehevund,  7  afsliaii  val  shapiian  va  aijanikaii  la  yehabiind,  va  manda- 
vaniich  radih  la  kaid;  8  va  yin  tanu-i  nafshman,  va  mardum  zyasli 
yin  sardarih  mad  yekavimuiiad  yehevund,  gursak  va  tishnak  va  avi- 
jamak  ddshto;  9  afshan  sarmak  va  garmak  va  sui  va  tishn  yedriind. 
1(1  Kevan  valman  'ycmUnml^  va  klivastak  val  han  kliadih  ketrund ;  11 
kevan  ruban  dngim   girau   padafras  yedruned  min  kiinislin-i  nafshman. 

Chapter  XO. 

1  Adinam  khaditimd  rubdno-i  valmanshan  munshan  mdrdn  gazed 
va  huzvanu  hamai  vashtammicd. 

2  Afam   pursid  aigh:   Valmanshan   maman    vanas  kard,   mun  ru- 
hdnd  angiin  giran  padafras  yedruned  ? 


LXXXIX.    7,9.  D.  has  (O    for  y.      8,18.  Hg,  K20,  K,6  separate  the  final   ^   taking- 
it  as  a  conj.         10,3—4.    K20  om.         11,3.  D.   ^^  ]     K.o   J. 
XC.    1,3.  He  omits  J  J    Kjo  omits   Jj .       1,6,11.  so  in  all.      2,9.  K^o  omits  final  j. 


124  Ar.la-Yiraf  XC.  3.  — XCI.  4. 

Chapter  XCI. 

t^)**  l^P  )i^  ^15  -0^))  Tff  ))^  ^y  Vit  ^^))^  ■^«>'  2 

3  Yemaleluned  Srosli-yasliarubo .  va  Ataro  yedato ,  4  aigh :  Den- 
man  riiban-i  vuhnanslum  drozandn  va  anast-gubishnan  mun,  pavan 
stih,  ziir  va  kadba  va  anast  kabed  f)uft. 

Chapter  XCI. 

1  Adinam  khaditund  riiban-i  gabra-I  mun  farzand-i  nafshman 
cektcldnd,  va  mazg  hamai  vashtamimd. 

2  Afam  pursid  aigli:  Denman  tanu  maman  vanas  kard,  mun  ru- 
hdno  {ingun  giran  padafras  yedruned  ? 

o  Yemaleluned  Srosh-yasharubo,  va  Ataro  yedato,  4  aigh :  Denman 
ruban-i  vahnan  datobar-i  vajirkar  mun,  pavan  miyan-i  vajir-klivastaran, 
vajir-i  kadba  kard; 


XC.    4,4.  D.  adds    J^i^^p.3,    and    Iv.o   yn^^yi ,       4,5.  compare  Pors.     ijSPj)^^; 

or  perliaps  drojodn;  D.  omits   j.      4,13.  K^o  om.      4,18.  Hig  l:ard. 
XCI.    1,1-2.  K,„    ^t    ^f,    '  1,3.  He  omits    J  J    K,o  adds   >aOOT^)  •        ^^^-  ^■ 
adds  ))^  .       1,  8,  12.  D.  has  p^   for    ^ ,      2,  10.  Kjo  omits  final  ) .      4,  4.  D. 


Arda-Vtraf  XCI.  5.  — XCII.  4.  125 


