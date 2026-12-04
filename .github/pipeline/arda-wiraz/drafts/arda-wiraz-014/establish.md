# Establish — arda-wiraz-014: chapters 33–38 of Haug & West 1872

The pages are in source/pages/n<leaf>.jpg (leaf = printed page + 101). Each page has, top to bottom: the
Pahlavi text in Pahlavi type with small sentence numbers inside the lines; a rule; Haug's Roman reading of the
same sentences, numbered the same way; the manuscript variants in small type. The running head names the
chapter and sentences on the page ("Ardâ-Vîrâf IV. 12–30"); a new chapter has a centred heading "Chapter N."
in both the Pahlavi block and the Roman block.

The print numbers its chapters in Roman numerals (Chapter II., Chapter XLV.). This part starts at the heading for
chapter 33, on or just after leaf n165, and ends with the last sentence of chapter 38 (the line before the
heading for chapter 39).

You write two files and then pin them (`python3 ../run3/r3.py pin arda-wiraz arda-wiraz-014`).

## 1. source/established/arda-wiraz-014.txt — Haug's Roman reading
Read the Roman block of each page from the image (Read the page file; crop and enlarge with Pillow where a
letter is unclear). The OCR below is a help for the words only: its accents are wrong almost everywhere, so
every letter with a mark (â ê î ô û, ŏ, ḍ, sh, ch, kh) comes from the image. Copy exactly what Haug prints,
including his hyphens and his -i; words he sets in italics (not in all his manuscripts) are copied without any
mark. Leave out the variants at the foot.
Format, one sentence per line:
    # label: Chapters 33–38 · <six words or fewer saying what happens, in plain English>
    # leaves: <first leaf>-<last leaf>
    33.1<TAB>Va akhar …
    33.2<TAB>…
The label is what the reader sees in the library, so make it say what is in these chapters (for the hell
chapters: whose punishment, e.g. "Chapters 24–27 · Hell: false measures, bad rulers, the slanderer").

## 2. source/established/arda-wiraz-014.cut.json — where each sentence's Pahlavi sits
`python3 tools/sheet.py <leaf> …` writes numbered sheets to drafts/_sheets/ (one strip per printed line, L0 at
the top; the word shapes of each line boxed and numbered from the RIGHT, 0 first). Read them and write:
    {"leaves": {"165": {"lines": [6, 7], "num": {"6,0": "33.1", "7,4": "33.2"}, "drop": ["7,9"]},
                 "166": {"lines": [0, 1, 2, 3, 4, 5, 6, 7], "num": {…}, "drop": [...]}}}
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
Chapter  XXXIII. 

0*0  ^)^  -o^M  Tff  »)^  i^i*  ii^  s^^m  W  3 
TV)  Jryp  ^y  ^  5  )^00  ))^  U3^"*0'  -^v^  SO))),^  ^ 

io  ^M)^  -X)^  ^^  ne)  ^t^)  1 


ashgahdn  mun,  pavati  stih  yehevimd,  akaraz  Mch  kdr-i  naduk  Id  hard; 
6  hard  pavan  denman  ragelman-I-i  dasliin,  dastak-I-i  giyah  val  levtn-i 
tora-I-i  varzak  ramttfmd  yekavimunad. 

Chapter  XXXIII. 

1  Afam  khaditund  ruban-i  gabra-I  2  mim  liuzvan  kirm  liamai  jald. 

3  Afam  piirsid  aigli :  Deninan  tanu  mamaii  vanas  kard  ? 

4  Yemaleluned  Srosh-yasliambo ,  va  Ataro  yedatu,  5  aigli:  Den- 
man ruban-i  vabnan  darvand  gabra  mimasli,  pavan  stih^  zilr  va  kadba 
kabed  guft;  G  va  kabed  ztydno  va  vazand  pavan  daman  azash  yelievund. 


XXXII.  G,  2.  Kao  om.      G,  6.  Ho,  K.o,  Kas  omit   J  ]    D.  Hit  omit        V  ;   Hn  pr 
^)^'      6,  9.  K.o   adds  final  ) ,      6,  12,  D.  He  have    ^  for  ^ . 

XXXIII.  1,2.  K,o  ^i,  2,1.  D.  ^.  2,5.  li,s  jud,  Sans.  kMdanti.  5,3.  K,o 
omits  J ,  and  adds  it  to  5,  4.  5,  9.  H17  Aip^  .  5,  14.  K.o  adds  final  )  . 
G,  1.  II17  adds   ^0> .       G,  3.  K20  omits   final    | .        6,  8.  H17  ora. 


Arda-Vtraf  XXXIV.  1-7.  ^^ 

Chapter  XXXIV. 

6*0  ^)^  -o^n  rff  ))^  i^t'  tiil  ^^m  -fey  3 
t^)  ■'i^v  fir  vt  ^  '^^H5  Mvev  MiP-^c  ~x)v-*^  ^))),^  4 
^^(o,  ^i)^  ^  5)  ^ ,  -00  ,r  -"ro)  ))a  -0)t^  ,^^)  ^)^^ 

0*0  W^-lJ  -<)^9CV  m  j^6)  J))^  )   ^))^^  jO  M^  J^o» 

Chapter  XXXIV. 

1  Afam  khaditund  ruban-i  neshman-I  2  mun  khrafstardn  hamak 
tanu  haraai  jald. 

3  Afam  pursid  aigh :  Denman  tanu  maman  vanas  kard  ? 

4  Yemaleluned  Srosh-yasharubo,  va  Ataro  yedato,  5  aigh:  Den- 
man ruban-i  valman  darvand  nesbman  munash,  pavan  stih^  mu  gcs  va 
mu  vad  madam  atash  vajdrd^  6  va  mm  va  spush  va  rtshak  madam 
dtdsh  ramUund;  7  va  atash  azir  tanu  yin  bankhetund,  va  taru-i 
nafshman  pavan  atash  dasht. 


r 


XXXIV.  2,2.  D.  omits  yi ,  2, 6.  Hj,  jud,  Sans,  viddrayanti.  3,8.  Ks»  adds 
final  J.  5,9.  H17  .Wf^J).  5,10.  D.  His,  K.o  ifi]  H,7  oro.  5,11—14. 
^'>  ^Sfi  -KJ'  ^"  namand-,  Sans,  urndh;  P.  A)  HJOJ  ^^^  others  -(_)0 
^)fi)i  which  might  also  be  read  gesumond,  but  this  is  a  modern  form  for 
gesu-homand  ^fiy^  KX)  '  or  ges-homand  ^fi)*i  -CO*  5, 17.-6,  8.  only 
in  H18,  K;o,  Kjg.  6,4.  compare  spish,  Vend.  XYII.  3.;  K.g  -J(^)^i3  )  Hi, 
sejash,  Sans,  yat  mritdndm.  6,  9.  His,  Koq,  K2«  have  A  for  ^ .  7,  7.  D. 
Hb  ora.        7,9.  He,  H17  ^^yi* 


66  Ard&-VlrM  XXXV,  1. -XXXVI.  3. 

Chapter  XXXV. 

-"^^  Md  ,^e))  -'-^^)  '^)fi  2^,^^»  o)A»|P  ^MTti)^  -fey  i 

0*1  ^)^  -xj^i^oo  -»rQ)  ne)  -oii^  ,-^-*)  hy^ 
Chapter  XXXVI. 
•>^>')a  lie)  >*oo)^^  (^  ''^^^"11)*  j>^^  ^Mtei)^  -fey  I 

Chapter  XXXV. 

1  Afam  khaditund  ruhdn-i  neshman-I  2  munash  nasai-i  nafshman 
pavan  kaka  hamai  lisht  va  liamai  vashtamund. 

3  Afam  pursid  aigb :  Denman  ruban-i  miin  ? 

4  Yemaleluned  Srosh-yasharubo ,  va  Ataro  yedato,  5  aigh:  Den- 
man ruban-i  valman  darvand  neshman  munasb,  pavan  stih.,  yatukih  kard. 

Chapter  XXXVI. 

1  Afam  khaditiind  ruban-i  gahrd-I  2  mun^  yin  dushahu,  pavan 
khaduinak-i  mar-I-i  cliand  stiin-ac  bara  yekavimunad ;  3  afash  roesh- 
man  val  rocshman-i 


XXXV.  1,  S.  Kao   om.      2,7.  or  liydd,  compare  Pars.  ^J^^^^J  'to  chew'.      5,9.  Hn 

XXXVI,  1, 2.  K26  ^5.  1,4.  K,o  m-^'  2,  1-2,  Hi7  Ij  -^)^.  2,5.  J 
only  in  Kio,  K26,  2,  8,  D,  >^))pQ)  ]  Hn  -J(^))CO^  *'  P^'^'Ws  -**»  stands 
for  \.  3,  1-2,  Hi7  JJfl^.  3,2.  D.  JJAi  J  He  3iD,  3,  3.  D.  ^). 
3,4.  Kjo    Jii. 


Arda-VIraf  XXXVI.  4.  — XXXVII.  4.  67 

0%     ^)^      -O^M      ;ff      t)^      1^)*      tiL      ^^)^^      ^^     ^ 

Chapter  XXXVII. 

marduman,   va  avarik  tanu  val  mar  humd?idk  yeheviind. 

4  Afam  pursid  aigh:  Denman  taPxii  maman  vanas  kard? 

5  Yemaleluned  Srosh-yasharubo,  va  Ataro  yedato,  6  aigh:  Den- 
man ruban-i  valman  darvand  gabra  munash,  pavan  still  ^  yasbarmokih 
kard;  7  afash  ym  dushahu  mar  kerpih  duhdrast. 

Chapter  XXXVII. 

1  Afam  kbaditund  rtiban-i  mardum-I  chand  va  neshman-I  chand^ 
2  munshan  nikunsar  ytn  dushahu  akankht  yekavimundd ;  3  afshan  ha- 
mak  tanu  mar  va  gazdum  va  avarik  khrafstaran  hamai  jald. 

4  Afam  pursid  aigh:  Denman  ruban-i  kadam  marduman  honianand? 


XXXVI.  3,  11.  He,  K20,  K28  ^^Y»^-  6,5.  Kso  om.  6,9.  Hn  A)J1Q) .  7,2.  H17 
J3 ;    K20  om.      7,  6.  Hi7  has    ^   for  ^^ . 

XXXVII.  1,6-8.  Hi7,  K50  om.  2,3.  D.  om.;  H,7  J3.  2,5.  see  XXIV.  2,6. 
2,6.  D,  has  S^  for  ^^.  3,3.  H17  om.  3,7.  D.  Hg  om.  3,11.  H,,  jud-, 
Sans,  vibhindanti.      4,  8.    ^^Y»  in  all  but  H«,  Kjg. 


68  Arda-Viraf  XXXVII.  5.-XXXV1II.  3. 

Chapter  XXXVIIL 

«?o  ^)^  -o^n  ;ff  1)^  T^r*  ^  ^-"iia  -f^  3 


5  Yemaleluned  Srosh-yasharubo ,  va  Ataro  yedato,  6  aigh:  Den- 
man  ruban-i  valmanshan  marduman  homanand  munshan,  pavan  stih, 
maya  va  atash  la  pahrikht,  7  va  rimanih  val  maya  va  atash  yedrunto^ 
va  pavan  nikirishno  dtdsh  zektelund. 

Chapter  XXXVIII. 

1  Afara  khaditund  ruban-i  gabra-I  2  mim  bisraya  va  nasai-i 
anshutddn,  levatman  khiino  va  rim,  va  avarik  rimanih  va  gondakih, 
val  vashtamuntano  hamai  yehahutid, 

3  Afam  purstd  aigh:  Dcnman  tanu  maman  vanas  kai'd ? 


XXXVII.  6,6.  Hi7,  K26  ^fi)*i]  K20  om.  7,7.  K;o,  K>6  omit  final  ).  7,8-9. 
K20  om.      7,  8^12.  His  Sans,  yat  nirilishya  vilokya  vaishvdnaro  hatah. 

XXXVIII.  2, 1.  D.  Hb,  Hi7  add  ))^ ,  which  may  be  correct  if  va  (2,  3)  be  omitted, 
as  it  is  in  Koq.  2,  5.  K.o  adds  Aim* .  2,  14.  -J^^V»  in  Hb,  H17,  Koe,  but 
the  medial  \  is  inserted,  elsewhere,  13  times  out  of  15  occurrences  of  the 
word.      2,18.  Hi7  has   ^  for   5.      3,2,8.  K20  adds  final    ). 


Ard4-Vlraf  XXXVIII.  4.^  XXXIX.  5.  69 

)  -0^9ty  )  -o-^  -^i  ■^•*^)  )  ^-15^  -^ro)  Me)  -^)t^  -;m)>  hv'^ 

