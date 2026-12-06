# Establish — arda-wiraz-020: chapters 64–67 of Haug & West 1872

The pages are in source/pages/n<leaf>.jpg (leaf = printed page + 101). Each page has, top to bottom: the
Pahlavi text in Pahlavi type with small sentence numbers inside the lines; a rule; Haug's Roman reading of the
same sentences, numbered the same way; the manuscript variants in small type. The running head names the
chapter and sentences on the page ("Ardâ-Vîrâf IV. 12–30"); a new chapter has a centred heading "Chapter N."
in both the Pahlavi block and the Roman block.

The print numbers its chapters in Roman numerals (Chapter II., Chapter XLV.). This part starts at the heading for
chapter 64, on or just after leaf n193, and ends with the last sentence of chapter 67 (the line before the
heading for chapter 68).

You write two files and then pin them (`python3 ../run3/r3.py pin arda-wiraz arda-wiraz-020`).

## 1. source/established/arda-wiraz-020.txt — Haug's Roman reading
Read the Roman block of each page from the image (Read the page file; crop and enlarge with Pillow where a
letter is unclear). The OCR below is a help for the words only: its accents are wrong almost everywhere, so
every letter with a mark (â ê î ô û, ŏ, ḍ, sh, ch, kh) comes from the image. Copy exactly what Haug prints,
including his hyphens and his -i; words he sets in italics (not in all his manuscripts) are copied without any
mark. Leave out the variants at the foot.
Format, one sentence per line:
    # label: Chapters 64–67 · <six words or fewer saying what happens, in plain English>
    # leaves: <first leaf>-<last leaf>
    64.1<TAB>Va akhar …
    64.2<TAB>…
The label is what the reader sees in the library, so make it say what is in these chapters (for the hell
chapters: whose punishment, e.g. "Chapters 24–27 · Hell: false measures, bad rulers, the slanderer").

## 2. source/established/arda-wiraz-020.cut.json — where each sentence's Pahlavi sits
`python3 tools/sheet.py <leaf> …` writes numbered sheets to drafts/_sheets/ (one strip per printed line, L0 at
the top; the word shapes of each line boxed and numbered from the RIGHT, 0 first). Read them and write:
    {"leaves": {"193": {"lines": [6, 7], "num": {"6,0": "64.1", "7,4": "64.2"}, "drop": ["7,9"]},
                 "194": {"lines": [0, 1, 2, 3, 4, 5, 6, 7], "num": {…}, "drop": [...]}}}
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
Chapter  LXIV. 

Chapter  LXIV. 

1  Afam  khcuUtimd  luban-i  neshman-I  2  iiiun  girydn  va  haramdno 
Jiamai  yatund  vazlimd ;  3  afasli  madam  sar  takarg-i  snc.^har  hamdl 
\jdtO,nd',  4  va  azir-i  ragelman  rud-i  garm-i  vaddkhtak  hamai  satund; 
ft  va  sar  va  rod-/  nafshman  pa  van  kard  hamai  sedMmcd. 

6  Afain  pursid  aigli:  Denman  tanii  maman  vanas  kard,  amat  rii- 
bdfio  dngun  giran  padafras  hamai  yedruned  ? 

?  Yemaleluned  Srosh-yashaiiibo,  va  Ataro  yedato,  8  aigh:  Den- 
man ruban-i  valman  darvand  n^shman  mun  min  gabra-i  khadihan  akh- 
vcshkdrytsh  apAstano   yehevund, 


F^XIV.  1,2.  P^.a  in  all  but  K.e-  'i, '-'•  l>.  %i{^^d  \  H,«  omits  it  in  Paz.,  but  gives 
Sans,  rudanti.  2,4.  Hi,,  P.  have  f  for  t.  3,5.  Hjs  vafar ;  see  LV.  1.  li. 
3,  6—7.  Hi8  ora.  4,  1.  D.  om.  4,  4.  or  rm-i.  4.  6.  K30  ^COO^^I  *  ''  ^• 
D.  omits  J.  5,9.  D.  ^))AJd^;  H^  C^)H4-^^  with  the  gloss  J. J  :  H,, 
hrtnid.  6,9.  D.  &AU  .  6.10.  K.o  omits  finiil  ).  6,11.  Hg  omits  final  |. 
8,11.  D.  He  have    J^    for    J»00  .       8,13.  D.  H^  ^)i. 


94  Arda-Viraf  LXIV.  9.-LXV.  2. 

ne)  r^ai  ->^h  i  ^-^^  )  ^d)ro^  5^)5  ^-^  ■'Vi  -^.^  ^  ^- 
^)  ^))K})^  -^  -x:w»  13  ^))m^  ^^)3  )  ^^^  -^^  ^^^ 

Chapter  LXV. 

y  rtfc/y/i  kiidak  tapah  kard.  U)  3i/«  dard  va  padafras  pavan  ana  yakh- 
senuned,  atgh  kala-i  zak  kudak  ashnuved,  va  rehatuned;  11  va  reha- 
timastano  dncjun  gar-homandih  medammunast,  chtgOn  man  madam 
rud-i  rjarm  satuned;  12  va  hamui  vang-i  zak  kudak  ashnuved,  va 
ear  va  r6d-^  nafshman  pavan  karad  hamai  dared,  va  kudak  bavihuticd. 
13  afash  la  khaditimed  vad  frashakard ;  denman  pdtlafrds  avayad  ye- 
druntano. 

Chapter  LXV. 
1  Afam   khaditund  ruban  ac-chand   2   munshdn  var '  pavan    lajan 
va  gondakih 


LXIV.    9,1.  His  ke.         9,4.  K^o  adds  final    ).         10,1.  H,,   preiixes  nun    =    ^U  . 

10,  8.  Hjg  adds  a  men  JcodaJc  germ  estad  =  c^)  k>)M  )*0^^  ^^)^  J  ^-^  • 

11,3—10.  H,8  oi  asher  ixU  rfd  vaddkhta  hame.      11,6.  He  omits  final   ). 

11,7.   K.o    C^H''       11)9-  1^20  omits  J.      12,2.  H,8  om.     12,10.  K20  omits  J . 

12,15.  H18  brined.        12,18.   D,  has  51Q)  ,  and  He   ^J>,    for  ^.        13,7.    D. 

He  om.       13,  9.  D.  He    ^)y^^  ]     Hig  om. 
LXV.  1,4.  K,o  has        \   for  -AU.      2,1.  some  Paz.  MSS.  add  andd  =  d) . 


Arda-Viraf  LXV.  3.  -  LXVI.  2.  '  95 

0%  ^)v^^  -o^^d^e)  ^^J^  i>')*'  r^y  )^ 
Chapter  LXVI. 

-ramitund  yckavimundd ;    3   afash    das-i    tiz    yin  ragelman    va    avdrik 
andam  liamai  vazlund  ;  4  va  abu  va  am  liamai  karUund. 

5  Afam  piirsid  aigb:  Denman  riihundn  mun?  6  afshdn  maman 
vanCis  hard,  man  ruhdn  dnguri  girdn  padafras  yedrAued  ? 

7  Yemaleluned  Srosh-yasliarubo,  va  Ataro  yedato,  8  aigh:  Denman 
ruban-i  valmanshdn  daivandan  mimsban,  pavan  stih,  abu  va  am  hcshtd; 
9  va  pavan  stih ,  min  abu  va  am  pctitikih  va  amurzishn  la  havihunast. 

Chapter  LXVI. 

1  Afam  khaditund  vuban-i  gabra-I  va  neshman-I  2  mun  zubdn 
nihdd  yekavimunad,  va  marano  zafar  hamai  jald. 


1  XY.    2.  S^.  His  om-      3,  1.  so  in  all,  but  WH^^   seems  better.      4,6.  D.  has  ^  for 

5.       5,5.-6.7.  K,o    ^Ol^^_^^     )T^^t5     -0^')    /ff    '^^*       ^'^•- 
6,1.  D.   ^^)^.      6,5.  I),  tnxt,       6.  S.  I),  om.     8.4.   K,o  adds  J.     8,12.  Kju 

LXVI.    1,5.  K.o  0111.       2,3.  80  in  all;    Dest.   suggests-  C^X?^  >     compare   CpHJ/V 
XXIX.  2.      2,  9.  His  ji(d,  Sans.  Tchddanti. 


96  •  ArdA-Vfrfif  I.XVI.  3.-LXVTI.  4. 

roo^)  )  4  ^15  H^^))  ^  \)K?  ff  ^  ^^m  4^  ^ 
■!>i5r  fi)*  tin  ^   '^oo   nvev  i^yv-Hy   -ov-»^   ^))i,4'  ■'• 

Chapter  LXVII. 

3  Afam  pursid  aigh:  Denman  tanu  maiiian  vanas  hard?  4  va 
valmanshan  rubdndn  mun  homand  Y 

0  Yemalelimed  Srosh-yashartibo,  va  Ataro  yedato,  6  aigh :  Denman 
rlibdn-i  valmanshan  munshan,  pavan  stih,  spazgik  hamdi  karct,  va 
mardflm  pavan  akvin  patkuft. 

Chapter  LXVII. 

1  Afam  khaditund  rftban-i  gabra-T  2  mfin  pavan  ragelman-I  pa- 
van  tartkih  dushahu  avikht  yekavimuntid ;  3  afash  pavan  yadman, 
dds-I-i  astnin  ddsht,  va  var  va  kash-/  nafshman  haniAi  peskdnd ;  4 
afash  mikh-i  asinin  pavan  chaslim  ytn  zad  yckavtmimdd. 


LXVI.  3,5,  K,o  )  )^  Y^))^'  ^'  ^-  *^-'»  ^^'^^^  *'"^  ^^  ^^^  ^""'  )  ^*'  ^'^-  '*'^- 
D.  ^^jj.      6,  8— 11.  K,o  uua*   ^j^    SiS^i^. 

LXVII.  1,2.  K,o  C^^.  2,2.  K,o  ora.  3,1,  D.  Ho  prefix  ^  3,1—7.  Hig  vas 
padakhesh  tesh  dhini,  Sans,  bahubhth  kanfalcaist'ikshnairloJxadMtoh.  3,  5. 
K:o  adds  final    f.       3,10.  K,o  omits   J.       4,1.  K^o  om.       4,4.  H,8  andar  = 

UJ.       4,6.  Hi8  om.       4,8.  D.  has  c^    for  Ci^  . 


Anla-Viraf  lAVK.  5. -LXVIII.  ?.  97 

Oa^  i'rt)  )   •'  ^T^a  -»3  ^    ^)^  -u3  ,,^^^  ,    ,,^,^    ^^25    j^-^  )  8 


