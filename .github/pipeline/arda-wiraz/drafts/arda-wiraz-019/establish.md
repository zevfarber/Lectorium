# Establish — arda-wiraz-019: chapters 60–63 of Haug & West 1872

The pages are in source/pages/n<leaf>.jpg (leaf = printed page + 101). Each page has, top to bottom: the
Pahlavi text in Pahlavi type with small sentence numbers inside the lines; a rule; Haug's Roman reading of the
same sentences, numbered the same way; the manuscript variants in small type. The running head names the
chapter and sentences on the page ("Ardâ-Vîrâf IV. 12–30"); a new chapter has a centred heading "Chapter N."
in both the Pahlavi block and the Roman block.

The print numbers its chapters in Roman numerals (Chapter II., Chapter XLV.). This part starts at the heading for
chapter 60, on or just after leaf n189, and ends with the last sentence of chapter 63 (the line before the
heading for chapter 64).

You write two files and then pin them (`python3 ../run3/r3.py pin arda-wiraz arda-wiraz-019`).

## 1. source/established/arda-wiraz-019.txt — Haug's Roman reading
Read the Roman block of each page from the image (Read the page file; crop and enlarge with Pillow where a
letter is unclear). The OCR below is a help for the words only: its accents are wrong almost everywhere, so
every letter with a mark (â ê î ô û, ŏ, ḍ, sh, ch, kh) comes from the image. Copy exactly what Haug prints,
including his hyphens and his -i; words he sets in italics (not in all his manuscripts) are copied without any
mark. Leave out the variants at the foot.
Format, one sentence per line:
    # label: Chapters 60–63 · <six words or fewer saying what happens, in plain English>
    # leaves: <first leaf>-<last leaf>
    60.1<TAB>Va akhar …
    60.2<TAB>…
The label is what the reader sees in the library, so make it say what is in these chapters (for the hell
chapters: whose punishment, e.g. "Chapters 24–27 · Hell: false measures, bad rulers, the slanderer").

## 2. source/established/arda-wiraz-019.cut.json — where each sentence's Pahlavi sits
`python3 tools/sheet.py <leaf> …` writes numbered sheets to drafts/_sheets/ (one strip per printed line, L0 at
the top; the word shapes of each line boxed and numbered from the RIGHT, 0 first). Read them and write:
    {"leaves": {"189": {"lines": [6, 7], "num": {"6,0": "60.1", "7,4": "60.2"}, "drop": ["7,9"]},
                 "190": {"lines": [0, 1, 2, 3, 4, 5, 6, 7], "num": {…}, "drop": [...]}}}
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
Chapter  LX. 

1 

t;a  satunan,  kabed  khalelund;    6  y«  liorvadad  ameshospeud  azard.  ■ 

Chapter  LIX. 
1  Afam  khaditund  ruban-i  neshman-I  2  mun  hamai  girist,  va  post 
va  bisraya   min    zak-i  pestdn-i   nafshman    hamal   khefrund   va   hamai 
vashtamund. 

3  Afam  pursid  aigh :  Denman  tanA  maman  vanas  kard,  niAn  ruban 
angun  giran  padafras  yedruned  ? 

4  Yemaleluned  Sr6sh-yashar<ib6 ,  va  Ataro  yedato,  a  aigh:  Den- 
man ruban-i  vabiian  darvand  neshman  mun  kudak-i  nafshman  niyaz 
gursakih  rai  giryan  shedkund. 

Chapter  LX. 
1  Afam  did  rubftn-i  gabra-I  2  mun   tanii   yln  dig-l-i  ruyin  kard 


^)4.      6, 1-  K.o  oin. 

LIX.    1,2.    ^5   in  all  but  Kae-       2,5.  D.    ^fQ))^ .        2,9.  D.  omits   J,        2,10. 
K^e  omits    medial    ^»    5,  14.  D.  has  ofk   for  m. 


ArdA-Yiraf  lA'.  R-S.  89 

6*0  ^)')  -0^))  rff  M^  T^>'  tin  ;e^Me)  "^o»  4 


^ 


yekavimuned;   afash   hamai   affimd.     B    Kagelman-J-i   dashmo  valma/i 
biruno-i  zak  Jig  yelxavimundd. 

4  Afam  pursid  aigh:  Deiinian  tanu  inaman  vanas  kard? 

5  Yemaleluned  Srosh-yashariibo,  va  Ataro  yedato,  (>  aigh:  Den- 
man  riiban-i  valman  darvand  gahrd  mun  pavan  zivandakan  vareuo- 
kdmakih  va  avarunyish  bara  val  neshnian-i  H\\m-m6)id  kabed  vazlAnd, 
T  afash  liamak  tanu  bazak-kar  yeheviind.  S  Va  pavan  zak  ragelman-i 
dashin.  vak  va  mor,  mar  va  gaxdum.  va  avaiik  kJirafstarihd  Icahed 
makhHund  va  zekfelimd  va  neksund. 


LX.  2.10.  D.  ha-i  ^  for  3.  :^.  1.  I),  omits  \.  3,2.  K.o,  K,.6  omit  final  j, 
3.3.  D.  adds  J.  3,4.  final  |  only  in  Hg.  3,7.  D.  has  p^  for  ^l^,  G.  3. 
K.o  omits  J.  6.6.  D.  oni.  6,8.  K^o  adds  _JL»pQ).  6,11.  so  in  all.  but 
perhaps  MSI^')^^  i"^)  ^^  meant.  6.18.  H^  aja  tn ;  P.  ^W  .  8.1.  D. 
K,o  om.  8.11.  K,o  -^j^y^'  8,  14.  He,  K,6  a^))yiQ)^3ji.  8,  15.  Koq 
om.  8,16.  D.  has  fC^  for  ^.  8,20.  K^o  adds  final  ).  8.19—20.  H,8  om., 
but  adds:  pdi  bande  vdstr  6  gdvu  chndr  dud,  i^ans.  pddaikenacha  pCda- 
kaihan  trinadJxdntfasya  gave  kleshamate  dudau ;  compare  XXXII.  6. 


L 


90  Arda-Vfraf  LXI.  1-7. 

Chapter  LXI. 

■>)f6  )  6  rei))^^  -^  %-^  Me)  -^tq)  Me)  wo)i^  >H3)v^  wot^i 
)  w^^)  ne)  •^-^5)'<  '  °  V)**  ^n>^  -o^e25)*»  -"■f^)*'  ^^^ 

0%  V)**    ^M)^ 


Chapter  LXI. 

1  Afam  khaiUtund  rftban-i  valmanshdno  darvandan  2  munslidn 
baiS  aup^rd  va  rid,  t;a  tanidtch  aiipdrd  va  rid. 

3  Afam  purstd  aigh:  Denman  valmanslian  miln  ruhdnodn  homand? 

4  Yemaleluned  Sr6sh-yasharub6,  va  Ataro  yedato,  5  aigh:  Den- 
man rtiban-i  valmanshm  darvandan  muoshau,  pavan  stih,  pavan  mina- 
vad  h\  hcmminastj  6  va  dino-i  dadar  Auliarmazd  cmsipds  yehevtlnd 
homand.  7  Isadiik*ih-i  pavan  vahisht,  va  anakih-/  pavan  dCishahil,  va 
pavan  yehevilDtano-?  rht-akhiz  va  tanu-<  pasino  gAman  yehovuiid  homand. 


LXI.  1,2.  Kau  P^.5.  1,4.  Kgo  omits  final  ),  2,  G— 7.  Hig  dadicha ;  all  others 
y^^^»  .  2,8—11),  P.  om,;  H,s  renders  the  whole  seutenco  by  Sans.:  ha- 
danti  punargilanH,  dvitlijan  hadanti  punargilanti.  3,2.  K>o  adds  firal  ^. 
3,7.  D.  omits  y)]  K^o,  K„6  omit  ^.  5,9.  Hj,  ha.  5,12.  Kjo  JtJ)))  HJ* 
6,2.  so  in  all;  Dest.  suggests  UJ .  0,5.  Hig  /»(  sipas.  7,1.  D.  Kof,  omit 
J.  7,5.  D.  K  0  omit  j.  7,10.  Iv,o  omits  J.  7,11.  Kog  omits  t,  7,13, 
K.;o  omits   J .       7,  17.  D.  has    po   for    5  . 


Arda-Vtraf  LXIl.  l.-LXTII.  2.  91 

Chapter  LXIL 

)y)*>  n^jy  tiT  ^)^  -o^))  ;ff  ))^  ^r  ti^  ^■"))e)  -fo*  ^ 

-«o^-"  )  ^r^  V  ^-x3rC  I  ^ro  -"rei)   Me)  -ijIt^  ,^^)   ^)y^ 
wo^^  j-Aij^  ^,^0^  fo)^^^  ))^  ,^e))  -^0^  'j  ^oo-^  )  ^n)-o 

Chapter  LXIIL 

J'^  ^^^  ^'^  ^^  ' )  '"^'^'  ^^  ^Mrei)^  ^o»  1 

Chapter  LXll. 

1  Afam  kliaditund  ruhun-i  neshman-I  2  mun,  pavan  shanak-i  ast- 
nino,  var  va  pestan-i  nafshman  hamai  peskund. 

3  Afam  pursid  aigli:  Denman  tanii  maman  vanas  kard,  mun  rli- 
bano  angun  giran  padafras  yedruued  ? 

4  Yemalelimed  Srosh-yasharubo,  va  Ataro  yedato,  5  aigh:  Den- 
man ruban-i  valmcin  darvand  neshman  munash,  pavan  stih,  shtii  va 
sardar  tar  minid,  va  sarya  yeheviind  va  dasht;  G  afash  nafshmnn  tanfi 
arast,  levatman  gabra-i  khadihan  avarun  kard. 

Chapter  LXIII. 
1  Afam  khaditund  ruban-i  neshman-I   2  mun  pavan  huzvan  hart- 
jan-I-i  garm 


LXII.    1,3.  Iv,o  om.       2,  10.  K-o,  K^e    ^^UJOfi  .       5.4.  D.  adds  J.       b,  11.  K,o  om. 

LXIII.    1,2.  K.o    ^5.      2,1.  K.o   -^)^.      2,4—5.  -^'S)  5)oX  '"  ^11;  His  Sans. 
chhidyate  sutaptd 


92  ird&-Vfraf  LXIII.  3-S. 

)^^  jAyP    ^^    ^)^    ^^))     ^    ))^    ^yi    ^    ^^m   W    i 

^1  ^v  1^)*  till  ''  )W5  ))Sty  )_yK-^oooP-»^  ^n)^  ij 
s^)')  -o^ve)  m*»  -^o»  ^   ^)))*o  j*3t^  ^^^  )  ^)^  -Oh^^e) 


hamai   list;  3    v:i   yadman-i    nafshman  aztr-i    zak  banjan  ham^i  sAkht. 

4  Alam  puisid  aigh:  Denman  tnnu  niaman  vanas  fcart/,  mun  n\- 
ban  angxm  giran  padafras  yediuned  ? 

0  Yemaleluned  Srosh-yasharubo,  va  Ataro  ycdato,  6  aigh:  Den- 
man ruban-i  valraan  darvand  ncshmon  niunash,  pavan  stib,  yin  shui  va 
sardar-i  nafshman  dad-pasukhoih  hard.,  va  kalba-zuban  ychevund]  7 
afash  aburd-farmanih  kaiio ;  of  ash  kamak-i  valman  saiituntano  14  ye- 
habdnd\  8  afash  khvdstak  niin  sliui  diV/did ,  va  nibanytsh  andokht-i 
nafshman  kard. 


LXIIT,  2,7.  H,s  rasad,  Sans,  kriyate.  3,6.  Ko  )0^)  *  *•  ^-  '^o  "'^'^^  ^""'  1* 
4,9.  P.  O^.  6.6.  K,o  oin.  6,  13.  all  omit  J.  6,  17.  H,8  om.;  K  g  adds 
final  ).  6,21.  Hie  adds  hend .  Sans,  vidyate.  ",1,5.  H,8  om.  7,4.  Ko 
omits  final    ).       7,9-10.  H,s  om.        8,2.   K.^o    omits    a.        8,8.  K^o    omits   J. 


ArdA-Vtraf  LXIV.  1-8.  93 


