# Establish — arda-wiraz-022: chapters 69–73 of Haug & West 1872

The pages are in source/pages/n<leaf>.jpg (leaf = printed page + 101). Each page has, top to bottom: the
Pahlavi text in Pahlavi type with small sentence numbers inside the lines; a rule; Haug's Roman reading of the
same sentences, numbered the same way; the manuscript variants in small type. The running head names the
chapter and sentences on the page ("Ardâ-Vîrâf IV. 12–30"); a new chapter has a centred heading "Chapter N."
in both the Pahlavi block and the Roman block.

The print numbers its chapters in Roman numerals (Chapter II., Chapter XLV.). This part starts at the heading for
chapter 69, on or just after leaf n201, and ends with the last sentence of chapter 73 (the line before the
heading for chapter 74).

You write two files and then pin them (`python3 ../run3/r3.py pin arda-wiraz arda-wiraz-022`).

## 1. source/established/arda-wiraz-022.txt — Haug's Roman reading
Read the Roman block of each page from the image (Read the page file; crop and enlarge with Pillow where a
letter is unclear). The OCR below is a help for the words only: its accents are wrong almost everywhere, so
every letter with a mark (â ê î ô û, ŏ, ḍ, sh, ch, kh) comes from the image. Copy exactly what Haug prints,
including his hyphens and his -i; words he sets in italics (not in all his manuscripts) are copied without any
mark. Leave out the variants at the foot.
Format, one sentence per line:
    # label: Chapters 69–73 · <six words or fewer saying what happens, in plain English>
    # leaves: <first leaf>-<last leaf>
    69.1<TAB>Va akhar …
    69.2<TAB>…
The label is what the reader sees in the library, so make it say what is in these chapters (for the hell
chapters: whose punishment, e.g. "Chapters 24–27 · Hell: false measures, bad rulers, the slanderer").

## 2. source/established/arda-wiraz-022.cut.json — where each sentence's Pahlavi sits
`python3 tools/sheet.py <leaf> …` writes numbered sheets to drafts/_sheets/ (one strip per printed line, L0 at
the top; the word shapes of each line boxed and numbered from the RIGHT, 0 first). Read them and write:
    {"leaves": {"201": {"lines": [6, 7], "num": {"6,0": "69.1", "7,4": "69.2"}, "drop": ["7,9"]},
                 "202": {"lines": [0, 1, 2, 3, 4, 5, 6, 7], "num": {…}, "drop": [...]}}}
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
Chapter  LXIX. 

6*0  ^)v^"*  -o^^e)^e)  ^^^  i>'^«  )^v  tif  ^1^ 
-"ry  fr  tat  ^  '^00  m^  'j)^-^  -^y^  ^"',^  ^ 
i^^P  )  9  ^00-^  5>*o  -»re2)  Me)  roo)^  r,^^)  ro^v^  )-oot^i 

Chapter  LX[X. 

1  Afam  khadUund  ruban-i  neshmanan  2  mimshan  mikli-i  ddrin 
yiii  kola  II  chashm  zad  yekavimunad,  o  pavan  ragelman-I  nikun  dkust. 
1  Afshan  kabed  vak  va  gazdum  va  mar  va  mor  va  makas  va  kirni 
va  avaiik  khrafstaran,  pavan  zai'ar  va  vinik  va  gosh  va  shatma?i  va 
jtndk-i  sarltund  yin  vazluncl  ydtund. 

5  Afam  pursid  aigh:  Denman  ruhdndn  zak-i  man?  6  afshan 
maman  vanas  kard,  mun  ruban  dngun  girdn  padafras  yedruned  ? 

7  Yemaleluned  Srosh-yasharubo ,  va  Ataro  yedato,  8  aigh:  Den- 
man rubaa-i  valmanshan  darvandan  neshmanan  munshdn^  pavan  stih^ 
shui  dasht,   9  va   hvatmau 


LXIX.  1,2.  K,.o  CP)^»  2,3.  Kjo  adds  final  ^.  3,1—4.  Hjp  vasha  u  nigonaa 
papdi  dknsht  ishtdd.  3,2.  D.  omits  \.  4,3—4.  Hig  and  otlier  Vkz.  MSS. 
om.  4,  8.  H8,K2o  om.  4,  10,  12,  21.  Kjo  om.  4,  23-27.  His  and  otl.er 
Paz.  MSS.  om.  4,27.  D.  adds  )) .  4,29—30.  H,,  Jiamc  shiuj.  5,5.-6,1. 
K,o  ))^  .  6,  7.  He,  Ko„  yyo .  6,  8.  D.  om.  8,  7—9.  H„  ke  =  )fi.  9,  1.  only 
in  He.      9,  2.  D.   adds   J  . 


102  ArdA-Vtrfif  LXIX.  in.-LXX.  3. 

Chapter  I.XX. 

Vi^)-^  ^n^v  j*»^M5)  rooi^  y*',-^^^'  ■'J^^  ^iirei)^  -^o*  i 
ne)  ^j,^)-**  rei)^  -ow*  W  i^*?*v  y*)*^^  ->3^>*^^  ^-^^  )  '^ 

0*0  ^)y^)  -^^ 

hand  gdbrd    khelmimd   va   saritunto  yehahiind   homand,    10  va  gas-i 
vastarg-i  shui  tapah  ddsht,  va  tanu-i  shiii  dzard. 

Chapter  LXX. 

1  Afam  khaditund  ruhdn-i  neshmanan  munshan  nikunsdr  rami- 
tiind  yekavtmundnd ;  2  va  zuzak  humanak-i  asinin  levatman  khar  azash 
rost  yekavimunad,  pavati  tanu  ym  yedrund,  lakhvdr  htsht  yekavt- 
mundto;  3  afash  angust  zcihdk  shusar-i  shedaan  va  drujan-/  gondakih 
va  rimanih,   pavan  zafar  va  vinik  yin  hamai  vazlimd. 


LXIX.  9,  2—5.  some  Paz.  MSS.  om.  9,  6.  only  in  D.  Hg.  9,  7—9.  Hig  and  other 
Paz.  MSS.  om.  9,7.  D.  has  )f^  ,  and  K..,,  ^,  for  )^.  10,1.  D.  om. 
10,2.  D.  has  f  for  J^  Kjo  omits  J.  10,6—8.  K,.o  ««H  •  It^N  •'••  His  ndds 
fiend  =   ^^y*' 

FXX.  l,a.  D.  adds  ^^t^Ot^t  *  ^' ^-  ^'«  khasMa,  Sans,  nttdnd.  1,7.  J),  has 
P^  for  ^  .  1,  8.  D.  has  ^fiy  for  ^U) )  Hjg  om.  2,  2.  Hj^  Sans,  s'lhu- 
laka ;  Pars.  j. v ,  or  iW\\  st^e  Bund.  48,1.;  Z.  dnzhakem..  Vend.  XIll.  2, 
3,  4.  2,4.  Kao  VfO"**  *  2,10—16.  Hjg  om.  2,15.  D.  COO*"  •  •^.  •*•  ^i* 
Sans,  sthnlam-      3,  7.    J   only  in  Hg.       3,  9,  K.n  om. 


ArdA-Viraf  LXX.  4.  — LXXI.  4.  103 

Chapter  LXXI. 

)    ^O    ^lO-f    r'W    )^  -^ )-^    ->>^V    ^))T0)^    W    1 

4  Afam  pursid  aigh :  Valmcmshdn  miiii  rubdiidn ,  mun  dngiin 
paclafras  yedrund? 

5  Yemaleluned  Srosh-yasharubo,  va  Ataro  yedato,  6  aigh:  Dennian 
lAban-i  valnianshan  darvaiidan  neshmanan  munshan,  pavan  still,  mitro- 
dvitjili-i  yin  shiii  kard ;  7  va  min  shut  lakhvar  ychavhnundd,  va  akaraz 
khushnud  la  yehcvund,  va  sarUund  Id  yehabund  homand. 

Chapter  LXXI. 

1  Afam  khadUiind  ruban-i  gabia-I  2  mun  maran  mtvuk  gaztd  va 
hamai  jaW;  o  va  pavaii  kola  II  chashm  mdr  va  kirm  hamai  rid;  4  va 
mikli-i  asinin  madam  zuban  rost  yekavimunad. 

1  XX.  4,4.  K,„  ^)^  ^^,^  ^  ,)^  ^y.  4,6.  K.,o  adds  tf^i.  4,  S.  H, 
omits  final  ^.  8,8—9,  Hjs  om.;  Koo  has  juy  for  _AI .  G,  11.  D.  omit,*  J,^ . 
7,5,  His  adds  hend  =  ^^Y»»      7,10—13,  15.  H,8   and   other  P&z.  JtfSS.  oni. 

I. XXI.  1,2.  Kjo  ^3.  2,3.  compare  Pers,  {jS».a  "a  sting';  D.  prefixes  )]  H,, 
hami.    2,  7.  Wi<,ji(d,  Sans,  khudantl.    3,  G— 7,  H,s  ora. •  4,  4.  H,8  awdar  —  UJ . 


104  ArdA-Vtraf  LXXI.  5,  — LXXII.  1. 

)^^  ^P  )^  ^15  -o^n  ;ff  n^  fr  Vt  s^^M  ^^  5 
TV)  -r^y  ^^j  tiil  ^^  »W^  ))^  )j)y-MX)oy"»^  ^))),4'  <^ 

-^J   ->0^^    »V)    IV^V    )   8    ^)5  Jj^    5-^))^    ^)^   -^    5,p5 


Chapter  LXXII. 


1 
^0  ^)^^^yo) 


0  Afam  piirsid  aigh:  Denman  tanu  maman  vanas  kard,  miin  ruban 
angun  gircm  padafras  yedrimed  ? 

6  Yemaleluned  Srosh-yashariibo,  va  Ataro  yedato,  7  aigh:  Den- 
man ruban-i  valman  darvand  gabra  munash  kmi-marz  kabed  kavd ;  8 
va  avaiun  v ar eno-kAmakih  rat,  neshman-i  khadihan  sarUund.  9  Va 
charp-zuvdmh-i  nafshman  neshmanan-i  khadihan  frit't,  va  fitijdzdnmid, 
va  min  shui  javidak  kard. 

Chapter  LXXII. 

1  Afcnn  khaditimd  ruban-i  neshmanan  nuuishan  dashtan-i  nafsh- 
man hamai  vashtamund. 


LXXI.   4,6.   perhaps   rand'id.        5,12.  D.  om,       7,8.-9,  4.    some    Paz.    MSS.    oiu. 
8,3.  Hg,  K20  omit  final    ).      8,8.  His  vasddan,  Sans.  viJiitam.      9,1—4.  Hi« 

om.       9,9.   so   in  Hg,  K^o,   P.;     H.   (^W)'0O')  '    ^*''    vUivdni ,    8ans.    vyd- 
mohitdni. 
LXXII.  1,  1.  H18  aiginnn  =  4f(^^»      1,2.  K,o  ^5.      1,9.  K,o    ^yo. 


AnlA-Vhaf  LXXII.  2.-LXX]n.  2.  105 

,  -10^^  )  -^-f  1  5  ^ooWe)  -^  ^«w^^  )*oo<!^  ^^.^-^^ 
Chapter  LXXlll. 


2  Afam  pursid  aigli:  JJenman  tanii  maman  vanaa  kard,  munvixhkn 
angiiii  giran  padafras  yediuued  ? 

3  Yemaleluned  Srosh-yashambo ,  va  Ataro  yedato,  4  aigh:  Den- 
man  ruban-i  valmanshdn  neshmandn  mtinslian  daslitan  la  pdhrtkht, 
5  va  mayd  va  atash  va  Spendarmad  zanuk  va  Horvadad  va  Amero- 
dad  azard,  6  va  madam  asman  va  khih'shcd  va  mcih  nikiiid;  7  va  stor 
va  guspend  pavan  dashtan  dxard;  8  va  zakfiv-yasltarubu  riraanu  dasht. 

Chapter  LXXIII. 

1  Afam  khaditiind  ruban-i  neshmanan  2  munslian  X  an^ilst  khim 


y 


LXXII.  2,9.  J).  ^.  4,  4-5.  K,o  .5)^^  ^) .  4,^.  K^i  jmJiareza  kard.  5,1. 
HjR  kesha.  5,2.  Hig  adds  nrtar  ^y^  )•  -^j  ^'  His  om.  5,7.  D.  Kjo 
JJk) .  5,8—11.  Hi.  om.  6,1.  H;^  kasha;  K-o  om.  6,5—7.  IT,8  star  nidh 
qura<h?(}  ^-  ^-^(^j)^  )  Ji(y^  )  3fQ) .  7,  3.  Ho,  K.o  om,  7,  7.  Hig 
dh'id  ihisht.      >,:'>.  11^  add><  ^j«  dashta  ~-  yi^/^yi^^    ))^« 

LXXm.    2,4.  K,n    ))^. 

14 


106  Arda-VMf  LXXm.  3.-LXXIV.   1. 

0*0  ^)v^"*  -o^^ej^e)  ^J^  )^^«  »i^ 

w^^j-^a  m  >*oo^-"  ■>V  1  ^o»)  ^y  yoo)^  r'^vCi^)    mv^ 
0*0  ^)y^^  }^m^  ))HiC  ->^(2  >*ooe)»  «  ^oo-o 


