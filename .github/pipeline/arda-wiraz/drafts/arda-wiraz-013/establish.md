# Establish — arda-wiraz-013: chapters 28–32 of Haug & West 1872

The pages are in source/pages/n<leaf>.jpg (leaf = printed page + 101). Each page has, top to bottom: the
Pahlavi text in Pahlavi type with small sentence numbers inside the lines; a rule; Haug's Roman reading of the
same sentences, numbered the same way; the manuscript variants in small type. The running head names the
chapter and sentences on the page ("Ardâ-Vîrâf IV. 12–30"); a new chapter has a centred heading "Chapter N."
in both the Pahlavi block and the Roman block.

The print numbers its chapters in Roman numerals (Chapter II., Chapter XLV.). This part starts at the heading for
chapter 28, on or just after leaf n160, and ends with the last sentence of chapter 32 (the line before the
heading for chapter 33).

You write two files and then pin them (`python3 ../run3/r3.py pin arda-wiraz arda-wiraz-013`).

## 1. source/established/arda-wiraz-013.txt — Haug's Roman reading
Read the Roman block of each page from the image (Read the page file; crop and enlarge with Pillow where a
letter is unclear). The OCR below is a help for the words only: its accents are wrong almost everywhere, so
every letter with a mark (â ê î ô û, ŏ, ḍ, sh, ch, kh) comes from the image. Copy exactly what Haug prints,
including his hyphens and his -i; words he sets in italics (not in all his manuscripts) are copied without any
mark. Leave out the variants at the foot.
Format, one sentence per line:
    # label: Chapters 28–32 · <six words or fewer saying what happens, in plain English>
    # leaves: <first leaf>-<last leaf>
    28.1<TAB>Va akhar …
    28.2<TAB>…
The label is what the reader sees in the library, so make it say what is in these chapters (for the hell
chapters: whose punishment, e.g. "Chapters 24–27 · Hell: false measures, bad rulers, the slanderer").

## 2. source/established/arda-wiraz-013.cut.json — where each sentence's Pahlavi sits
`python3 tools/sheet.py <leaf> …` writes numbered sheets to drafts/_sheets/ (one strip per printed line, L0 at
the top; the word shapes of each line boxed and numbered from the RIGHT, 0 first). Read them and write:
    {"leaves": {"160": {"lines": [6, 7], "num": {"6,0": "28.1", "7,4": "28.2"}, "drop": ["7,9"]},
                 "161": {"lines": [0, 1, 2, 3, 4, 5, 6, 7], "num": {…}, "drop": [...]}}}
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
Chapter  XXVIII. 

JOW»  2  ^oo-xJ  -^PV  -Oti^ )-jM)>  ->j;^y  ^))r€D^  -fey  i 


)^ 


3  Afam  pursid  aigh :  Denman  tanii  maman  vanas  kard,  miin  ruban 
angim  padafnis  yedrimed  ? 

4  Yemalelimed  Srusli-yasharubo,  va  Ataro  yedato,  5  aigh:  Den- 
man riiban-i  valman  darvand  gahrd  mimash,  pavan  stih^  kafiz  va  diilak 
va  sang  va  anddzak  la  rast  dasht ;  6  maya  val  as  gumikht,  va  afrayd 
val  jurdak  kaid,  va  pavan  vahak-i  giran  val  marduman  mazdimdj 
7  va  min  shapiran  mandavam  duzdid  va  shochrund. 

Chapter  XXVIII. 

1  Afam  khaditund  ruban-i  gabra-I  munash  andarvai  dasht,  2  afash 
panjah  sheda,  pavan  mar-i  shapdk^  levtn  va  akhar,  hamai  makhitund. 


XXYII.  5,  3.  Koo  omits  J  .       5,  6.  K,o   )^^.       5,0.  Hi,    ^fCD  •       5,  15— 16.    Kjo 

om.      6,  6.  or  afrdh.      6,  16.  D.  has    ^   for  ^ .      1,1.  D.  has   p^  for  ^  . 
XXVIII.  2,6.  Hi,  Sans,  sanckaranti ;  see  L.  3  and  LII.  2.      2,7.  K^o  adds  final  ), 


60  ArM-Viraf  XXVIII.  3.  — XXIX.  2. 

)y)Ai  j*jjP    )^  ^^^    ^jt))     ^    ))^    fy    ^    ^ii^^eJ    ^^    3 

nej  1  G  ^)^   -Jo-HXX^^^a-o)^^  -"rei)  nej   -^iiT  -^  ^\y^ 
Chapter  XXIX. 


3  Afam  piirsid  aigh:  Denman  tanu  maman  vanas  kard^  mun  ru- 
hdn  dngun  pddafrds  yedruncd? 

4  Yemaleluned  Srosh-yasliarubo,  va  Ataro  yedato,  5  aigh:  denman 
ruban-i  valman  darvand  gabra  munash,  pavan  stilly  dush-pddahhshdhth 
kard;  6  va  pavan  mardumdno  andmurz  va  zadar,  va  zdkham  va 
padafras-i  dngun  khaduinakiha  kard. 

Chapter  XXIX. 

1  Afam  hhaditund  iiiban-i  gabra-I  2  mun  shanayd  pavan  zafar 
bimn  hisht^  va  khrafstaran  hamai  jalcL 


XXVIII,  3,8.  K20  adds  final  ),  3,9—13.  only  in  K20,  which  adds  ^  to  ^-^. 
5,  9.  Hit  ^fQ)  •  5,  10.  Koq  omits  ii.  6,  2.  H^  i) .  6,  3.  K,o  omits 
final  ).  6,4.  D.  H^  2)^^.  C,  8.  D.  wS '^  Hit  «y-5«  6,10.  J  only 
in  Hfi.      0,11.  HiB,  K26  om,;  K,o  i)S , 

XXIX.  1,2.  D.  He  ^5.  2,1.  Hit  -^i^)^'  2,2.  or  sJiaiidh;  yifyi  in  all  but 
K20.      2,6.  Hg  adds  final  f.      2,10.  ^i^  jwda,  Sans.  Mddanti. 


Ard&-Viraf  XXIX.  3. -XXX.  3.  61 

)r)^  r^y  )f  ^»^  -o^n  r^  ))^  ^f  tiil  ^^<^^  ^^  ^ 

^S   •'i^V   i^r*   till   5     )^00    MVtV   1JV-HXX3V-"    ^))),.f    ^ 

Chapter  XXX. 

0*0  ^)^    -0^)1    rff    M^    T^^*    iiH    ^^))a    -fO*   3 

■      _  ^  -  -__ 

3  Afam  pursid  aigh:  Denman  tanu  maman  vanas  kard,  mim  ru- 
ban  dngun  padafras  yedrunod  ? 

4  Yemaleluned  Srush-yasliarubo,  va  Ataro  yedato,  5  aigli:  Den- 
man luban-i  valman  gabra  mimash,  pavan  stih^  spazgth  kard,  va  mard- 
iiman  khaduk  levatman  tanid  patkaft;  6  a  fash  ruhdn  pavan  akhar 
val  dushahu  hamdt  dubdrast. 

Chapter  XXX. 

1  Afam  khaditund  ruban-i  gabra-I  2  mun  anddm,  khaduk  min 
tanid,  hamai  tebrimd  va  vajdrmd. 

3  Afam  pursid  aigh :  Denman  tanu  maman  vanas  hard  ? 


XXIX.  3,9.  D.  A4i».      3,11.  Hg,  Hi7,  K,6  y>^.      5,4.  K.o  adds  5)y5.      5,8,  H^ 
■^rO)  •        5'  9-  Hi^     -X5-^e25  )     K.o,  K,6    -^fS^  ,       6,  1—8.  Hit  om. 

XXX.  2,1.  H,7   -i^JJi-f.       2,2.  His   andd  =  $)]    all  others  but  H,?  y^yo .       2,4. 
His   am  ==-  ^^y-       2,8.  only  in  Hn,  K.c      2,9.  D.  K.q'  ^))j3jJ(0)  .      3, 
K20  adds    P^)^ 


7(^jj.       2,8.  only  in  H,7,  K.c      2,9.  D.  K.o"  ^)yJAi(Oi 

)y^^  ^i*3e)^e)  )y}^  \^' 


62  Arda-Yiraf  XXX.  4. -XXXI.  6. 

Chapter  XXXI. 

))4)  )  ^e))^  «»)e)  Je)o»  -^oooo   ti^  )  3  vtv^^i-*^  ^n^)**  ^ 
c?o  ^)^  ~o^))  ^  ))^  ^f  vt  ^^m  -fo*  4 

4  Yemalelimed  Srosh-yashavubo,  va  Ataro  yedato,  5  aigh:  Denman 
ruban-i  valman  darvand  gabra  mimash,  pavan  stih,  kushishn-i  toraaa 
va  gospendan  va  avarik  cliahar-payano  adddyish  kabed  kard. 

Chapter  XXXI. 

1  Afani  kliaditund  ruban-i  gahru-I  2  mun  rocshman  vad  ragel- 
man  shikcnjak  madam  hankhetunud  yekaYimunad;  3  va  lOUO  shcdayyd 
azvar  fraz  kiift,  va  pavan  giran  anakili  va  sakhtih  liamai  makhitund. 

4  Afam  pursid  aigh:  Denman  tanu  maman  vanas  kard? 

5  Yemaleluned  Srosh-yasharvibo,  va  Ataro  yedato,  G  aigh:  Den- 
man ruban-i  valman 


XXX.  5,7.  D.  -J^^p.  5,  0.  Hi7  ^f^»  5,  14.  only  in  Hi7.  5,  17.  H^  has 
^   for   OQy. 

XXXI.  1,4.  K,o  N^-f*  2,2.  3ii  in  all  but  H,7.  2,  4.  K-o  JUI^  .  2,5.  Hit 
J^^UA.3^.  2,7.  1117  lias  CO  for  final  Cfy.  3,3.  may  be  so  read,  as  the 
Chaldee  definite  plural;  but  it  is  more  probably  a  mere  variant  of  <A^_)00  ' 
the  extra  loop  being  added  to  distinguish  it  from  sJlcth.      6,  4.  Koq  ->) . 


Arda-Vlraf  XXXI,  7. -XXXII.  5.  63 

,^e))3  )  7  ^)^  ^H  ^^  ->^rQ)^^  -"ro)  ne)  -^It^  -^  hy^ 
Chapter  XXXII. 

c?o  ^)5    -0^))  rff  ))^  T^r*  tiil  ^-"iie)  4^  3 


darvand  gabra  mtinash^  pavan  stih^  khvdstak-\  kabed  gird  kard;  7  va 
benafshmcm  la  vaslitamimd;  va  val  shapiran  la  dad,  va  bahar  la  kard; 
va  pavan  anbar  dasht. 

Chapter  XXXII. 
i  Afam  hhadtiand  riiban-i  ashgalian  gabia-I,   Davdnos   karitund 
liomand,    2  mun   hamdk  tauii   khrafstar   hamixi  jald ,   va  ragelman-I-i 
dasldn-i  valman  Id  hamdi  jald. 

3  Afam  purstd  atgh:  Dcnman  tame  maman  vands  kard? 

4  Yemalduned  Srosh-yashardhd^  va  Ataro  ycdato,  5  atgh:  Den- 
man  ruhdn-i  Davdnos-i 


XXXI.  6,  7.  D.  j^^^,   6,  9.  Hi7  .DJlQ) .    6,  10.  H17,  Hig  omit  a  .    7,  2.  D.  omits  1 . 

XXXII.  1,2.  K.o  C^^»  1,6.  His  only  in  Pahlavi;  this  name  is  altered  to  y^jO 
in  the  Persian  prose  Ard.  Vir.  H.g;  in  the  Pahlavi  Rivayat  it  is  -(syo\)  in 
He,  Iv-o,  and  -Ji(_^)^^  (altered  to  -^JjOh'OO)^)  ^"  ^  '^^^*"  ^^^-  ^s-  ^^  ■" 
=:  a,  kit,  h,  and  ^  ~  n,  v,  {(,  6,  r,  I,  it  follows  theoretically,  that  this  name 
can  be  read  6X3X^X6  =  648  different  ways.  2,  2.  Koq  -MiW .  2, 4. 
Hi7  adds  ^Y»,  2,  G.  His^ac?,  Sans,  vi/dpdda/janti.  2,  7.  H17  |^  C^O. 
2,9.-6,4.  only  in  Hig,  K.q,  K.g.      2,  13.  His  ^acl,  Sans.  viddrayantL 


64  Arda-Vh-af  XXXII.  6.-XXXni.  6. 


