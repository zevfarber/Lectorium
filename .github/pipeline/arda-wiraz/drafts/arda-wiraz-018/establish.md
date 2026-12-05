# Establish — arda-wiraz-018: chapters 55–59 of Haug & West 1872

The pages are in source/pages/n<leaf>.jpg (leaf = printed page + 101). Each page has, top to bottom: the
Pahlavi text in Pahlavi type with small sentence numbers inside the lines; a rule; Haug's Roman reading of the
same sentences, numbered the same way; the manuscript variants in small type. The running head names the
chapter and sentences on the page ("Ardâ-Vîrâf IV. 12–30"); a new chapter has a centred heading "Chapter N."
in both the Pahlavi block and the Roman block.

The print numbers its chapters in Roman numerals (Chapter II., Chapter XLV.). This part starts at the heading for
chapter 55, on or just after leaf n185, and ends with the last sentence of chapter 59 (the line before the
heading for chapter 60).

You write two files and then pin them (`python3 ../run3/r3.py pin arda-wiraz arda-wiraz-018`).

## 1. source/established/arda-wiraz-018.txt — Haug's Roman reading
Read the Roman block of each page from the image (Read the page file; crop and enlarge with Pillow where a
letter is unclear). The OCR below is a help for the words only: its accents are wrong almost everywhere, so
every letter with a mark (â ê î ô û, ŏ, ḍ, sh, ch, kh) comes from the image. Copy exactly what Haug prints,
including his hyphens and his -i; words he sets in italics (not in all his manuscripts) are copied without any
mark. Leave out the variants at the foot.
Format, one sentence per line:
    # label: Chapters 55–59 · <six words or fewer saying what happens, in plain English>
    # leaves: <first leaf>-<last leaf>
    55.1<TAB>Va akhar …
    55.2<TAB>…
The label is what the reader sees in the library, so make it say what is in these chapters (for the hell
chapters: whose punishment, e.g. "Chapters 24–27 · Hell: false measures, bad rulers, the slanderer").

## 2. source/established/arda-wiraz-018.cut.json — where each sentence's Pahlavi sits
`python3 tools/sheet.py <leaf> …` writes numbered sheets to drafts/_sheets/ (one strip per printed line, L0 at
the top; the word shapes of each line boxed and numbered from the RIGHT, 0 first). Read them and write:
    {"leaves": {"185": {"lines": [6, 7], "num": {"6,0": "55.1", "7,4": "55.2"}, "drop": ["7,9"]},
                 "186": {"lines": [0, 1, 2, 3, 4, 5, 6, 7], "num": {…}, "drop": [...]}}}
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
Chapter  LV. 
51?  vf  -'-o^^eiitvej  rw)fi  )^)y^  -^j^y  ^nrei)^  -00^  i 

-vtve)  »  ^o»-^  ^1^  ^Pej  5^K>  ■^'W  »)^  ^-^  ))6  -05^y*» 

shanat,  amatmdn  min  denman  dushahu  madam  la  shedkund  ? 
Chapter  LV. 

1  Adinam  khaditund  ruban-i  darvandan  7niinshdn  padafras-i  gunak 
gunak,  clugun  vafar-i  sneshar,  va  sarmak-i  sakht,  va  garmtk-i  atasli-i 
tiz-sojak,  va  dush-gondakih  va  sang  va  kliakistar,  tcikarg  va  varan,  va 
avarik  kabed  anakih,  pavan  zak  himgun  tarik  jinak  frod  murd^  zakham 
va  padafras  hamai  yedrund, 

2  Afam  pursid  aigh:  Denman  tanu  maman  vanas  kard,  mun  ru- 
ban  angun  giran  padafras  yedruned? 


LIV.  11,7.  He  ^^))«0»  wl"*^^'  ^^-  ^^^^-     ^''^-  ^-  Y^)fi' 

LV.  1,5.  llifi  pa  jaha.  1,9.  His  om.  1,10.  D.  has  )  for  J  J  all  others  omit  j, 
but  see  LXIV.  3.  1,11.  compare  Z.  snaczhdd,  Yend.  II.  22;  Dest.  reads 
sohdr ;  His  omits  the  Paz.  from  this  word  to  the  end  of  the  sentence.  1,  16. 
K20  has  ftit  for  O  .  1,26.  D.  prefixes  ^.  1,35.  D.  K26  have  |  for  4, 
and  He  can  be  read  the  same ,  as  the  bottom  stroke  of  the  i  is  hardly  visible. 
1,39.  K,o    ^•^'       1,41-  only  i"  ^-  ^"20.      2,9.  D.   ^. 


Arda.Y!r&f  LV,  3-9.  85 

0%  )i^»y^^ 


3  Yemaleluned  Srosh-yasharubo,  va  Ataro  yedato,  4  aigh:  Den- 
man  ruban-'i  valman  darvand  mardum  munslian,  pavan  stih,  vanas-i 
marg-arjan  kabed  kard,  5  va  atash-i  Vdhrdmdn  afsurd,  va  piihal-i 
riid-i  hu-tdk  khcfrimd ;  <j  va  zur  va  andst  gMt  \a  zur-gitkdsth-i  kabed 
dad.  7  Afshau  kdmak  apdcjakhshdih  ;  va  azurih,  va  payiish  va  varenoih 
va  kbcshm  \a  araslikoih  rai,  avt-vands  anshiita-i  yasharubo  zektelimd; 
8  va  kabed  frlftdinfish  satimd  homand.  9  Kevan  ruban  dngun  giran 
zakham  va  padafras  avayad  yedruntano. 


LV.    4,  3.  K26  omits    j  .        4, 6.  D.   .juj  y ,    but    it   should   be    the    collective   noun 
.JUMU^M) .     .  4,  10.    J    only  in  K.e.         5,  2.    K20,   K.-g    omit    J  .  5.  3.  Koo 

t*/)itJ).  5,6.  K,,o  omits  J.  5^8,  compare  Pers,  wiikb".  5,9.  K^o  om. 
6,4.  K,o  adds  ).  6,7.  D.  Hg,  Kog  have  ^  for  ^J  Hg  has  3  for  ^] 
K20  has    O^    for    ^.        7,2.  K,o   pA .        7,3.  K.^o  omits    0).  7,11.    or 

aeshm.  7,13.  jf»|  a^jtjjj  in  all  but  D. ;  perhaps  arashkiotih.  7,15. 
-(Jiij^U^  in  all  but  K,o.  8,  3  D.  has  ^  for  ^i .  8,  5.  D.  has  ^  for  .i  . 
9,3.  D.  om.;  K.q   Uyo  .      9,  G.  K26  om. 


86  Ard&-Viraf  LVI.  1.  — LVII.  2. 

Chapter  LVI. 

0*0  ^r  -^^  1  ^o  r"^^^  wc)f  w<i^)  jj^v  ^nrei)^  -^rc^  i 
0%  r')ry  )^  -"^-^  wo^)  tin  ^^m  w  2 

Chapter  LVII. 

M^   iT  )    ^M^^e)    ,^^P    ?M30)i^  )^r^^>   •'iSV    SO^   -fO*    1 

0%  )*»n^V  )f  J-i-^  )^0T^^  i^r*  tiil  ^^'^^  -^^  - 

Chapter  LVI. 

1  Adinam  khaditimd  ruban-i  valmanshan  munshdn  maran  gazid 
va  hamai  jald. 

2  Afam  pursid  aigh:  Valmanshan  zak-i  miin  ruhdnodn? 

3  YemalelunM  Srosh-yasharfibo,  va  Ataro  yedato,  4  aigh :  Denmail 
ruhdn-i  valmanshan  darvandan  mimshan ,  pavan  stih,  pavan  Yadadan 
va  dino  niktrdi  yehevund  homand. 

Chapter  LVII. 

1  Afam  did  ruban-i  neshmanan  munshan  roeshman  peskund,  va 
min  tanu  javidak  yehevund;  va  zuban  vang  hamai  dasht. 

2  Afam  pursid  aigh :  Denman  valmatishdn  zak-i  mun  ruhdnodn  ? 


I 


I 


LVI.  1,1.  His  amm.  1,5.  D.  YiMV^ '  1)10-  '^is  jucj,  Sans.  nigJinanti.  2,5. 
D.  omits  J.  2,7.  K20,  K.e  omit  ^,  but  K26  adds  it  at  the  end.  4,3.  Ko© 
adds  Ml*     4,  13.  H,8  nigerdi,  Sans,  avaloptdrah ;  see  Mkli.  XXXVI.  13. 

LVII.    I.  8.  K,o   om.        2,  5.  D.  adds    )yoiy  .       2.  S.    ^    only  in  Hg. 


Arda-VIraf  LVII.  3.-LVII1.  5.  37 

Chapter  LVIIT. 

0*0  ^)5  -O^M  ;ff  «^  ^Y  tiil  so^Me)  -fo*  3 
^)  Jj^P  T^)*  tin  ^  'W5  ''^  ijv-^c  -oP^  ^'J^^*  ^ 

^ny  )  '^\(^  ■>^^jti)-»  •'-o-^  Me)  ,^e))  -i^^^  "''^i-f    ""^^ 

3  Yemaleluned  Srosh-yashambo,  va  Ataro  yedato,  4  aigh :  Denraan 
rubSn-i  valmanslian  neshmanan  munshaii,  pavan  stih,  shivan  va  muyak 
kabed  kard,  va  madam  sar  va  rod  makhitund. 

Chapter  LVIII. 

1  Adtaam  khaditund  ruban-i  gabra-I  2  mini  kashan  val  dAshahu 
yezderund,  va  hamai  makhitund. 

3  Afam  pursid  aigh:  Demnan  tanu  maman  vanas  kard? 

4  Yemaleluned  Srosh-yasharubo ,  va  Ataro  yedato,  o  aigh:  Den- 
man  ruban-i  valman  darvand  gabrd  man,  pavan  stih,  roeshman  va 
rod-i  nafshman  va  yadman-i  shafik,  va  avarik  rimanih-i  audam-i  nafsh- 
man,  pavan  maya-i  tstddak-i  vazurg,  va  khanik, 


LVll.   4, 10.  D.  K,o  om. 

Lvni.    2,5.  D.  has    P^   for    5,       2,8.  D.  hws   ^    tor    5)    Hig  inirad.        5,6.  K,o 

^^.      5,  7.  His,  K,o,  K,6   -X3)t^*        ^'  ^°-  ^^  ^"  "^'  ^""^  ^-      '"'  ^^'  ^^-  ^" 
om.       5,  24.  E20  has   JA    for   A^    and  omits  J . 


38  Arda-Viraf  LVIII,  6.  -  LX.  2. 

Chapter  LIX. 

)^^  r^^  »i^  ^)^  -o^n  /ff  ))^  ^r  'ttL  so^''^  -^^  ^ 

io  ^n^-oo  ;hP^*  -^^  -X55^V  ex:^)  ,^a)  -^^^i^  1t^  r^^^  ^)y^ 

