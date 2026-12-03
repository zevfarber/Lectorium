# Establish — arda-wiraz-012: chapters 22–27 of Haug & West 1872

The pages are in source/pages/n<leaf>.jpg (leaf = printed page + 101). Each page has, top to bottom: the
Pahlavi text in Pahlavi type with small sentence numbers inside the lines; a rule; Haug's Roman reading of the
same sentences, numbered the same way; the manuscript variants in small type. The running head names the
chapter and sentences on the page ("Ardâ-Vîrâf IV. 12–30"); a new chapter has a centred heading "Chapter N."
in both the Pahlavi block and the Roman block.

The print numbers its chapters in Roman numerals (Chapter II., Chapter XLV.). This part starts at the heading for
chapter 22, on or just after leaf n154, and ends with the last sentence of chapter 27 (the line before the
heading for chapter 28).

You write two files and then pin them (`python3 ../run3/r3.py pin arda-wiraz arda-wiraz-012`).

## 1. source/established/arda-wiraz-012.txt — Haug's Roman reading
Read the Roman block of each page from the image (Read the page file; crop and enlarge with Pillow where a
letter is unclear). The OCR below is a help for the words only: its accents are wrong almost everywhere, so
every letter with a mark (â ê î ô û, ŏ, ḍ, sh, ch, kh) comes from the image. Copy exactly what Haug prints,
including his hyphens and his -i; words he sets in italics (not in all his manuscripts) are copied without any
mark. Leave out the variants at the foot.
Format, one sentence per line:
    # label: Chapters 22–27 · <six words or fewer saying what happens, in plain English>
    # leaves: <first leaf>-<last leaf>
    22.1<TAB>Va akhar …
    22.2<TAB>…
The label is what the reader sees in the library, so make it say what is in these chapters (for the hell
chapters: whose punishment, e.g. "Chapters 24–27 · Hell: false measures, bad rulers, the slanderer").

## 2. source/established/arda-wiraz-012.cut.json — where each sentence's Pahlavi sits
`python3 tools/sheet.py <leaf> …` writes numbered sheets to drafts/_sheets/ (one strip per printed line, L0 at
the top; the word shapes of each line boxed and numbered from the RIGHT, 0 first). Read them and write:
    {"leaves": {"154": {"lines": [6, 7], "num": {"6,0": "22.1", "7,4": "22.2"}, "drop": ["7,9"]},
                 "155": {"lines": [0, 1, 2, 3, 4, 5, 6, 7], "num": {…}, "drop": [...]}}}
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
Chapter  XXII. 

)j>yi  )^v  1,^  ^)^  -o^M  ;^  n^  T^*  tiii  ^^))fi)  ^^  4 

Chapter  XXII. 

1  Afam  khaditund  mban-2  gabra-I  2  munash  rim  va  dashtan-i 
neshmandn  pavan  zafar  hamdi  rejend,  3  va  farzand-e  avayishnik-i 
nafshman  hamdi  affimd,  va  hamdi  vashtamund. 

4  Afam  pursid  aigli:  Denman  tanu  maman  vanas  kard,  mun  ruban 
angiin  padafras  yedruned  ? 

5  Yemaleluned  Srosh-yasharubo,  va  Ataro  yedato,  6  aigli:  Den- 
man riiban-i  valman  darvand  gahi'd  munash,  pavan  stihj  dashtan-marz 
kard;  7  va  ait-i  kola  khaclu-hdv  vanas  XV  va  pelag  tanapuhar. 


I 


XXn.  1,3.  He  has  f  for  j*,  K.q,  K^g  omit  it.  2,2.  D.  Hjs,  K-g  ,^.  2,5.  D. 
omits  %*i*  2,8.  K20  ^^_^'  3,2.  all  but  D.  H17  have  \  for  J  .  3,5,8. 
K20  A'**J*'  here,  and  also  in  many  subsequent  places  which  are  unnoticed. 
3,  7.  Hfi,  K,>o,  K26  om.  6,  3.  K20  omits  J.  6,  6.  Koq  )^^»  6,  9.  R^  AJyiQ) . 
7,4.  Ilig  omits  ^. 


Arda-Vtraf  XXIII.  1  —  7.  55 

Chapter  XXIII. 

-K^P  )  ^iT  ,^e3)  ^^-^  -xjey  3  0  ^))^j^  -^  tin  ^'^  -^-^  V) 
0*0  ^))^^  -^^  ;ff )a  ne)  05  i  ^ii^cooi  -»"^  nr* )  ^)w  -^^ 

0%  ^)P^^  -o^^a^e) 

^ii}5  3p^  )  ^^  ^,^^  ,  ^ir^'^^rQ)  m  -^)^  -^  ^»v^ 

Chapter  XXIII. 

1  Afam  hhadttund  ruban-i  gabra-I  2  mun,  min  gursakih  va  tish- 
nakih,  vang  hamai  hard  aigh:  Bara  yemitunam.  3  Afash  zak-i  nafsh- 
man  mui  va  resh  hamai  khefrund,  va  kMno  hamai  vasldamund^  va 
kef  pavan  piimman  hamai  ramitund. 

4  Afam  pursid  aigh:  Denman  tanu  maman  vanas  kard,  ?/?  im  rub  an 
angun  padafras  yedmned? 

5  Yemalelimed  Srush-yashariibo ,  va  Ataro  yedato,  G  aigh:  Den- 
man rliban-^■  valman  darvand  gabra  munash,  pavan  stih,  Horvadad 
va  Amerodad  mayd  va  aurvar  drayan  jald,  va  adadyish  vashtamund, 
va  vaj  ia  dasht;    7  va  pavan   vanaskaiih 


XXIU.  1,2.  K20  e^3.  2,2.  Koo  om.  2,8.  Koq  )^)j.  3,2.  En  om.;  K20  omits 
J.  3,  12.  Koo,  K.6  ^)^  .  4,  9.  D.  ^.  6,  3.  D.  K,o  omit  J .  6,7—8. 
!>•  jO  '^^^'  ^'9-  Hit  A)fQ).  «,  10-15.  H^  ^)^^  )  ^^  ^))A> 
jyyo]  He,  K20,  K26  add  )  to  6, 12.  6,  17.  compare  Pers.  ^JujA^,  ^jiX^dss^ 
'to  gnaw';  H18  has  jud  7  times,  jud  twice,  ^wda  twice,  and  zad,  sad,  Miurd, 
each  once;  and  in  Sans.,  khddanti  5  times,  viddr ay anti  t^icQ ,  vibhindanti 
twice,  and  vydpddayantl,  nighnanti,  khddati,  vibhinna,  vind  each  once. 


56  Araa-VMf  xxm.  s.— xxiv.  7. 

-^V  t)^^  ^yr»  ^\^  )  ->o^  ^)^  -o«*  8  ^)^  -«3  ^^5 
Chapter  XXIV. 

i^r  j^v  )^  ^)^  ^11))  ^  ^)^  ^)*  ^  ^^nej  -fo*  4 

0%  ^)y^^  HJ^^a^^ 

■^j  1)^  )  7  ^))^-oo  ,^ej)  J^j-b  -^rei)  m  '^)f  ^^)  hr^ 

yesht  la  kard;    8  afash  Horvadad  luaya,    va  Amerodad   aurvar,    aetun 

tarili  yehevund.    9  Kevan  denman  rubdn  aetun  giran  padafras  avdyad 

yedrund. 

Chapter  XXIV. 

1  Afam  khaditund  ruban-i  neshman-I  2  mun,   pavaii  pestdn,  val 

dushaliu  aUanliht  yekavimimdd ;  3  afasli  khrafstaran  liamak  tanii-i  val- 

man  yansegund. 

4  Afam  piirsid  aigli :  Denman  tanu  maman  vanas  kard,  mun  ruban 
angun  padafras  yedrunetl  ? 

5  Yemaleluned  Srosh-yasharubo,  va  Ataro  yedato,  6  aigh :  Denman 
r^ban-'A  valman  darvand  neshman  munash,  pavan  stih,  sMi-i  nafshman 
sbedkund,   7  va  tanu  val  gabra-i  khadihan  dad,  afasli  ruspikili  kard. 


XXIII.  9,2—4.  K20    yoiyi  ))C^iJ«     9,7.  K20  om.      9,8.  II^,  K20  have   e^  for  ^. 

XXIV.  i,2.  K20  ^i.      2,3.  K20,  KoG  )*>ytDfiJ*       2,6.  or  aMiMit;   compare  Pers. 
^^f,    ^^'^\^   f>-^  'a  liook'.      2,  7.  D.  He,  Kae  bave   ^  for  ^.      6,  3. 

K20  omits  J.      0,6.  K20  ^,      6,9.  H17  ii>Jt!)  * 


Arda-Viraf  XXV.  1-6.  57 

Chapter  XXV. 

j^p   iT)*   tin  ^    'W5    »»V0*  tjjP-*oooP^   ^n),^  4 
^00)  )  ^  ^1^  ^ni)^y  ^f)a  -"rej>  ))e)  >»oo)ir  )*b)y^  wot^i 


Chapter  XXV. 

1  Afam  khadUdnd  ruban-i  gabra  ac  chand,  va  neshman  /  chand, 
2  munshaii  klirafstar  ragelman  va  gardano  va  mtydn  hamai  jald^  va 
khaduk  min  tanid  haniai  vajard. 

3  Afam  pursid  aigli:  Denman  tanuan  maman  vanas  kard,  mim 
rubaii  angun  padafras  yedruned  ? 

4  Yemaleluned  Srosh-yasharubo,  va  Ataro  yedato,  5  aigh:  Den- 
man ruban-«  valmanshan  darvandan  mimshan,  pavan  stih ,  khadu-muk- 
dubarislmik  kard,  6  va  vashad-dubarishnik  va  min  ragelman  mezishnik, 
va  avdrtk  slicdayyd-yazakih  kard. 


XXV.  1,2,  ^5  in  all  but  Hu,  Koq.  1,5.  K,o  \.  1,9.  K20  a«.  2,7.  H17 
^^.  2,  9.  His  ;;<(?a,  Sans,  ^/^arfaw^i".  2, 13.  Hi7^|j.  3,  4.  II17  ^»00^)  5 
D.  He,  K06  add  >*()0^)  ♦  ^'  ^'  ^^-'o  °™i'^  -*  ♦  ^  ^-  ^i^  -^rO)  •  ^'  ^-  *^"^J' 
in  Hi7,  Koc.  6,  8—9.  K20  om.  6,  10.  so  in  He,  Koq,  Koe ;  H17  omits  a  j 
D.  -\5^0000  5  ^^^  °^*^"  written  "JOAO^^OOO  sJu'dd-i/amMk. 


58  Arda-Viraf  XXVI.  1.— XXYII.  2. 

Chapter  XXVI. 

0%  iiT  ->^-5  j^P  ^r  t!L  ^^»^^  "^^  3 

0*0  ^)^  -lo^wiiej  ^  )  ^  ^H5r  1  ^)^  re)» 
Chapter  XXVII. 

Chapter  XXVI. 

1  Afam  khaditund  ruban-i  neshman-I  2  munash  hftzvan  pavan 
gardano  hamai  kasliid,  va  min  andarvai  avikht  yekavimunad. 

3  Afam  pursid  aigh:  Denman  ruban  zak-i  mim? 

4  Yemaleluned  Srosli-yasharubo,  va  Ataro  yedato,  5  aigli:  Den- 
man ruban-i  valman  darvand  nesbmau  mun^  pavan  stih^  shiii  va  sar- 
dar-i  nafshman  tar  minid^  va  nafrtn  kard^  va  dushndm  dad,  va 
c/ad-pasukhoih  kard. 

Chapter  XXVII. 
1  Afam  khaditund   ruban-i  gabra-I  2  mun  pavan  kafiz  va  diilak, 
afrayd   va    khakistar   hamai    padmayind,    val    vashtamimtano    bamai 
yehabAnd. 

XXVI.  5,3,  K20  omits  J.     5,4.  Koq  adds  J,      5,7.  Hig,  K.o,  lUo  '^)fi*    5, 9.  Hu 
•^rO)  ♦     ^>  14-28.  Koo  om.      5,  15.  D.  lie,  K'c  ^)y-^-     5,  23.  D.  om. 

XXVII.  2,G.  or  afrcik.       2,12.  K20,.  K.e  omit  final    |). 


Arcia-Viraf  XXYII.  3.-XXVm.  2.  59 

^rr*  y^y  )^  ^i^  -o^ii  r^  d^  ^r  va  ^^»'^  -^^  3 


