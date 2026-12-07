# Establish — arda-wiraz-024: chapters 78–81 of Haug & West 1872

The pages are in source/pages/n<leaf>.jpg (leaf = printed page + 101). Each page has, top to bottom: the
Pahlavi text in Pahlavi type with small sentence numbers inside the lines; a rule; Haug's Roman reading of the
same sentences, numbered the same way; the manuscript variants in small type. The running head names the
chapter and sentences on the page ("Ardâ-Vîrâf IV. 12–30"); a new chapter has a centred heading "Chapter N."
in both the Pahlavi block and the Roman block.

The print numbers its chapters in Roman numerals (Chapter II., Chapter XLV.). This part starts at the heading for
chapter 78, on or just after leaf n211, and ends with the last sentence of chapter 81 (the line before the
heading for chapter 82).

You write two files and then pin them (`python3 ../run3/r3.py pin arda-wiraz arda-wiraz-024`).

## 1. source/established/arda-wiraz-024.txt — Haug's Roman reading
Read the Roman block of each page from the image (Read the page file; crop and enlarge with Pillow where a
letter is unclear). The OCR below is a help for the words only: its accents are wrong almost everywhere, so
every letter with a mark (â ê î ô û, ŏ, ḍ, sh, ch, kh) comes from the image. Copy exactly what Haug prints,
including his hyphens and his -i; words he sets in italics (not in all his manuscripts) are copied without any
mark. Leave out the variants at the foot.
Format, one sentence per line:
    # label: Chapters 78–81 · <six words or fewer saying what happens, in plain English>
    # leaves: <first leaf>-<last leaf>
    78.1<TAB>Va akhar …
    78.2<TAB>…
The label is what the reader sees in the library, so make it say what is in these chapters (for the hell
chapters: whose punishment, e.g. "Chapters 24–27 · Hell: false measures, bad rulers, the slanderer").

## 2. source/established/arda-wiraz-024.cut.json — where each sentence's Pahlavi sits
`python3 tools/sheet.py <leaf> …` writes numbered sheets to drafts/_sheets/ (one strip per printed line, L0 at
the top; the word shapes of each line boxed and numbered from the RIGHT, 0 first). Read them and write:
    {"leaves": {"211": {"lines": [6, 7], "num": {"6,0": "78.1", "7,4": "78.2"}, "drop": ["7,9"]},
                 "212": {"lines": [0, 1, 2, 3, 4, 5, 6, 7], "num": {…}, "drop": [...]}}}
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
Chapter  LXXVIII. 

posht  haraai  varid. 

4  Afam  pursid  aigh:  Valinaiislian  niun  Jiomand?  afshdn  maman 
vanas  kard? 

fj  Yemaleluned  Srosli-yasharubo,  va  Ataio  yedato,  6  aigh:  Den- 
man  rviban-i  valmanshdn  darvandan  munshan ,  pavan  stih,  stor  yehe- 
vund;  7  va  kar-i  sakht  farmud,  va  bar  adddijtsh  giran  kard;  8  va 
khiirishn  sirih  Id  yehahimd,  va  pavan  nizdrth  yedrund;  9  va  resh 
vazlund^  min  kar  lakhvar  la  dasht,  va  darman  la  yedrund.  iU  Kevan 
angun  giran  padafras  avayad  ycdrimtano. 

Chapter  LXXVIII. 

1  Adinam  khadHCmd  ruban-i  nesliman-I  2  mun,  pavan  pestan,  kof-i 


LXXVII.    4,5-7.   K,o    yo))^    fiy.       G,  4.  He  adds  final    ).       1,1.  II, h  om.        8,2. 

Kjo  adds  final  ).       8,3.   I).    a^jbi3  )    Hjs  had  =^    ^J^'       8,4.  His,  K,o 
om.       8,5.  K.jo  oin.       8,6.  Hg,  K^o  oin.       8,6—8.  Hig  vasha  zdn,    Sans,  fesh- 
dncha  durhalatayd.      8,  9.  His,  K,.o  om.       9, 3.  His  budan.      9,  4.  His  om. ; 
K,o   ) .       10,  6.    ^)p^.d  in  all  but  K,o. 
LXXVm.  1,2.  K,o  ^i.      1,4.  Hi8  zana.     2,4-5.  K,o  yji^^  ^)^. 


Anla-YtrM  LXXVm.  3-9.  HI 

^yr"  i^P  )i^  ^)^  -o^»  /ff  ^'^  1^)*  ^  ^^Me)  -^o*  5 
^)  ^r^y  ^Y  t^  '  )^oo  ))^  1  jP-^  ^-w^  so))),^'  ti 


asinin  hamai  khefrund;  3  va  kudak-I  min  zak  suk-i  kof  bekhunast, 
va  vang  hamai  ydtund;  4  va  kudak  val  am,  va  amidar  val  kiidak,  la 
yamtimed. 

5  Afam  pursid  aigh :  Denman  tand  maman  vanas  kard,  mun  riibaii 
Sngun  giran  padafras  yedruned  ? 

G  Yemaleluned  Srosh-i  yasharubo,  va  Ataro  yedato,  7  aigh:  DcU" 
man  ruban-i  vcdman  darvand  ncshmun  mimash,  pavan  stih,  la  miit 
shui-^■  nafshman,  bara  min  ban  khadih  ^  dpustano  yehevund;  8  a  fash 
guft  aigh:  Apustaiio  la  ychcvumi  homanam.  9  Afash  kudak  tapdh 
kard. 


LXXYIII.  3,8.  K.o  om.  3,  11.  or  perhaps  shedund.  5,9.  D.  aou  .  C,  2.  K,o 
oinits  J.  7,2.  K.o  om.  7,4.  D.  adds  j^  Hi.^  adds  sha  —  )*00  *  "j5~"-  ^is 
adds  (7  =-  ^  to  each.  7,11.  K.-o  om.  7,12.  D.  Koo  oniir  j.  7,17.  H,s 
warda  ---  -u )  y .  7,  IS.  D.  omits  medial  ).  7,19.  Hi,  adds  heud.  8,1. 
Hm  u  kasha  kodak  be  avagandan ,  Sans,  yu-ihcha  apatydni  nipdtya.  8,4. 
D.  oinits  medial    ^.       8,6.  K^u  om.       8,  7.  H,<,  heud-       9.1—4.  Hj,  om. 


\\2  ArdA-ViiAf  LXXIX.  1-9. 

Chapter  LXXIX. 

0*0  ^)^  -0^))  rff  -^^  -1!^  '^  '^^^  ^  ^^''^  "^^  ^ 
^)  -"jy^  ^r  v^^  )^oo  n^  ij^v-mxxjP-"  sO)m,^  - 

Chapter  LXXIX. 

1  Adinam  kliadituiul  ruLan-i  gabra-I  2  munash  hold  II  chashm 
hlicfrund,  va  huzvan  peskimd;  3  va  pavan  ragelman-/  yin  diishahu 
dvikht  yekavimiinad;  4  afash  pavan  slianak  II  srubo-i  ruyui  tana 
hamai  randid]  5  afash  mikh-i  asinin  yin  sar  maliliHund. 

6  Afam  piirsid  aigh:  Donman  mun  gahrd  ?  afash  maman  vanas 
kard  ? 

7  Yeinaleluned  Srosh-yasharubo,  va  Ataio  yedato ,  8  aigh:  Den- 
man  ruban-/  valman  darvand  gabra  munash ,  pavan  stih ,  ddtobartli-i 
drogh-zandn  yelievund;    9  afash 


LXXIX.  2,1-5.  His  he  chashm  zad.  3,1.  only  in  Koq.  3,  B.  D.  omits  x', 
Hb  substitutes  ou.  3,6.  II, «  dhushta.  4,1.  Hig  ?/  =  | .  4,4—7.  Hi« 
«^iM?  sar  U  tan  qesh;  K.o  omits  ^^  j,  4,9.  Hjc,  raodid  ;  He  adds  ^. 
5,  1.  His  0"i.  5,  2.  K20  omits  J  .  b,  5  so  in  II, s ,  hut  it  may  also  be  read 
dil.  5,  6.  D.  has  p^  for  ^^  Ilig  adds  ishtdd  =^  ^)  A))^.  (i,  5— 7,  K,,, 
))^  >  8,3.  K,o  removes  J  to  ^i,  4.  8,7-11.  drdjan  'iiKtrd  he  pa  SOidir/a 
dnvar  drojana.  B,  10.  K.o  omits  j.  8,11.  P.  omits  a;  I'ers.  ^^\^^)^ 
'Hliar';  or  perhaps  droijlijudlt-       9,  1.  11^  m    —    ^. 


S  rda-VIraf  LXXX,  1-4.  113 

\ 

m  Chapter  LXXX. 


parak   yansegimd,    va  dadistdn-e"  kadba  kard. 

Chapter  LXXX. 

I  Adinam  khaditiind  ruban-i  aechand  ^  muiishund  nikunsar  yin 
dushahu  dvikht  yekavimunad;  2  va  khim  va  rim  va  mazg-i  anshutddv 
pavan  pumman  yin  vddund,  va  pava?i  vimk  guh  aityund;  3  va  ha- 
mai  vang  vddund  aigh:  Padmanak  rast  yakhsenunem. 

4  Afam  pursid  aigh:  Denman  tanuan  raiin  ?  afshdn  maman  vanas 
kard  ? 


LXXIX.    9,  5.  K,o  omits  J  . 

I. XXX.  1,3.  K:o  omits  J.  1,4—5.  His  mardwna  he.  1,5,  Kjo  omits  final  ^. 
1,9.  His  clTcHSht.  2,6.  Hjs  om.;  Hg  omits  J.  2,7.  )*>^^^.^  in  D.  He; 
His  ora.  2,  8.  HiR  e4r/«  ^  ^.  2,  10— 11,  13.  H,8  om.  2,  14— 16.  uncertain  : 
^  may  be  &5^  or  50  'annoyance',  or  ^j  'ice',  or  a  miswriting  for  -JH)li 
or  the  words  may  be  ijOc^o^  ^U)  J  He,  K.o  ^j)*^-"  '^■^J'l  5  ^'• 
.d^uc^ii  ^.Dfu',  Hi8  vhil  be  dcd,  Sans.  ndshikchJii/ashcha  sadoioa  sa- 
mdydii.      3,  4.  H^  rfr«,s7<?'.      Z,^.  U■^^  ddsht  hum ;   K..o  lias   .^  for  jy  ,      4,7. 


15 


114  Arda-Vfraf  LXXX.  5.-LXXXI.  4. 

j^KVe)  -"^ey  1  oe)5  1  ^*K)  -"rei)  ne)  woit^  )*b)y^  rw^s 
Chapter  LXXX  I. 

^-^  ^0^^  )  ^))0f)  W  Me)   ,^e))  -^i)^  ^^5  ^w  1  ^  ^)i^ 
0%  ^^5  -0^)1  ;ff  M^  T^)*  ii!i  ^^))e)  -f^  4 

o  Yemaleluned  Srosli-i  yasharvibu,  va  Ataro  yedato,  6  aigh:  Den- 
man  niban-i  valmanslian  darvandan  munshan,  pavan  stih^  sang  va  ka- 
fiz  va  avarik  padmanak-i  kas,  Mstak  dasht,  7  va  val  anshiitaan  man- 
davam  mazdimd. 

Chapter  LXXXI. 

i  AcUnam  khadttund  ruban-i  neshman-I  mfm  hiizvan  bimd,  va 
chashm  hand,  2  va  mar  va  gazdum  va  kirm  va  avdnk  khrafstaran 
mazg-i  sar  hamdt  vashtamund\  3  va  ddnar  danar  tanii-i  nafshman 
pavan  dandan  vakhdiind,  va  bisraya  hamai  jald. 

4  Afam  pui'sid  aigh:  Denman  tanu    maman  vanas  kard? 


LXXX.    0,7-8.  Hi.  0111.        0,11.  D.  adds    ^.        G,  10.  D.  omits  final   a. 
LXXXI.    1,1.  D.  11,,  ^^.      1,2.  K,o^5.       1,  5.  His  /.es/i  =  J^)^.     1,  7.  D. 
ci^jji .      1,  10.  Hi8  dajtd  esJtlcd,   it  also  adds  mihe  dhini  andar  daha  sad 

-  ^n^^-f  rffia  jo  yy^^^jo^'  )-  ^,8.  His  om.    2,12.  Hib 

n  ri'il  --    ip   ),     2,13.  D.  lu.h  ^    for  ^.      3,1.  D.  om.       3,2.  Z.  danare, 
bce  Vend.  XYI.  7.      3,9.  K^n  om.      3,12.  llja  hliurd,  Sans.  Tchddati. 


ArJa-Yiraf  LXXXI.  5.-LXXXII.  5. 


^)  ''ry  ^Y  tUL  ^  »W5  1)^  t jv-^  ^-w^  ^))),^  5 

