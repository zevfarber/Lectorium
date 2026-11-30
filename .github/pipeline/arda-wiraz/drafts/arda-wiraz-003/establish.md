# Establish — arda-wiraz-003: chapters 3–3 of Haug & West 1872

The pages are in source/pages/n<leaf>.jpg (leaf = printed page + 101). Each page has, top to bottom: the
Pahlavi text in Pahlavi type with small sentence numbers inside the lines; a rule; Haug's Roman reading of the
same sentences, numbered the same way; the manuscript variants in small type. The running head names the
chapter and sentences on the page ("Ardâ-Vîrâf IV. 12–30"); a new chapter has a centred heading "Chapter N."
in both the Pahlavi block and the Roman block.

The print numbers its chapters in Roman numerals (Chapter II., Chapter XLV.). This part starts at the heading for
chapter 3, on or just after leaf n113, and ends with the last sentence of chapter 3 (the line before the
heading for chapter 4).

You write two files and then pin them (`python3 ../run3/r3.py pin arda-wiraz arda-wiraz-003`).

## 1. source/established/arda-wiraz-003.txt — Haug's Roman reading
Read the Roman block of each page from the image (Read the page file; crop and enlarge with Pillow where a
letter is unclear). The OCR below is a help for the words only: its accents are wrong almost everywhere, so
every letter with a mark (â ê î ô û, ŏ, ḍ, sh, ch, kh) comes from the image. Copy exactly what Haug prints,
including his hyphens and his -i; words he sets in italics (not in all his manuscripts) are copied without any
mark. Leave out the variants at the foot.
Format, one sentence per line:
    # label: Chapters 3–3 · <six words or fewer saying what happens, in plain English>
    # leaves: <first leaf>-<last leaf>
    3.1<TAB>Va akhar …
    3.2<TAB>…
The label is what the reader sees in the library, so make it say what is in these chapters (for the hell
chapters: whose punishment, e.g. "Chapters 24–27 · Hell: false measures, bad rulers, the slanderer").

## 2. source/established/arda-wiraz-003.cut.json — where each sentence's Pahlavi sits
`python3 tools/sheet.py <leaf> …` writes numbered sheets to drafts/_sheets/ (one strip per printed line, L0 at
the top; the word shapes of each line boxed and numbered from the RIGHT, 0 first). Read them and write:
    {"leaves": {"113": {"lines": [6, 7], "num": {"6,0": "3.1", "7,4": "3.2"}, "drop": ["7,9"]},
                 "114": {"lines": [0, 1, 2, 3, 4, 5, 6, 7], "num": {…}, "drop": [...]}}}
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
Chapter  III. 

>i>)^   ^^))»a  ^^-^  ■'?Cy^(^  ^)    M^    ^  0»J^)    T^l    -M)^V   )    1 

0  -^Ci^)*'  ^D^OO   Y'^hY.^  •'))^O0    lO*  -^^  ^^'^^J^  -^D^oo  1^3 


Chapter  III. 

1  Ya  rubdno-i  valman  Yiraf  min  tanu  val  Chakat-i  Daitik  Chinu- 
vat  puhal  vazlund;  2  va  haftum  jom-shapd7id  lakhvdr  yatuud,  va  yiii 
tanu  vazlund.  3  Yiraf  madam  khast,  chigun  amat  min  zak  khelmu-i 
basim  akliezid,  4  Yohuman-minishn  va  khuram. 

5  Ya  valmanshan  akhtmandn,  levatman  dino  dastobaran  va  Maz- 
dayasnan,  chigunshano  Yiraf  kliaditund,  shad  va  khuram  yehevund 
homand;  6  afshan  guft  aigh :  Drust  yatund  hdmawjih^  lak  Yiraf-i  Ian- 
man  Mazdayasnan  petkhambar,  min  shatro-i  murdakan  val  denman 
shatro-i  zivandakan,  yatund  homanyih. 


m.  1,2.  Kao  J)*»iy«  "1,8-  •>  only  in  He,  iKjq.  2,4-5.  K^o  ^0»  y^^^K)  * 
2,10.  His  adds  gumehhta.  3,8.  Hig  qdva,  Pers.  *-j|^ia. ;  all  others  J|A->» 
which  it  would  be  hazardous  to  trace  to  Heb.  MCH;  Dest.  suggests  ^^ 
wMch  occurs  in  the  Kar-namak-i  Artakhshir-i  Papakan,  and  is  here  adopted. 
5,3.  D.  rf^o>;  Hi,  zana.  6,6.  D.  aupf^  ;  H,,  ^i^^yt,  6,12.  Kjo 
prefixes).       6,  19— 20.  H17  om.       6,  20.  D.  K,o  -U,^)A>. 


14  Ardft-Virif  HI.  7-13. 

)  8  0  ^)p5:^  ^^)   ^yh)   j)^p  r^)rt3^  )fv  )   ^^6)^^    WO^)   ' 

^ey  s<>)y^^  o»-fi  )  ^ii^oo  ^^^e)  ^))rQ)^  -jotrcc^  ^^^)  ^)  ^-ny 


7  ValmansMn  acrpatdn  va  dino  dastobaran,  levtno-i  Yiraf,  namaz 
yedrund.  8  Va  akhar,  val  Viraf,  chigunash  khaditund,  padirak  yatund, 
va  namaz  yedrund,  gitft  aigh:  Lekum  rdi  drud  min  Aiiharmazd  khudaf 
va  amahraspenddn ',  9  va  drud  min  yasharuho  Zaratiihasht-i  Spitaman; 
10  va  dr<id  min  Srosh-yasharubd ,  va  Ataro  yedato,  va  gadman  dino-i 
Mazdayasnan;  11  va  drud  min  avarik  yasharAban;  va  drud  min  nadukih 
va  dsdnth  avdrik  minavadan-i  vahislit. 

12  Va   akhar,  dino   dastdhardno  guft  13  aigh:  DrAst  lipamman 
lak,   Viraf-i 


m.  7,2.  D.  K20  ^^J3JJ.  7,6.  D.  ^y^,;  Kjo  JJ*,3.  8,3.  bo  in  aU  but  K,o, 
which  omits  it.  8,12.  K20  ^^^W*  8,15.  K20  om.  8,20.  so  in  Hn,  Kjo ; 
inserted  by  Dest. ;  Hg  J.  8,21.  in  all  other  places,  He  has  y^  for  the 
medial  U) ;  and  so  also  in  K26.  9»  4.  K20  om.  9,  5.  Koq  always  omits  the 
medial  i).  10,4—8.  in  this  frequent  phrase,  Hj  has  uJaiyVjiJi^  72  times, 
Hi^-^  -W^  20  times,  U,3a(y  J-J(^,3J0  9  times,  andji}3a(^0(3,3ii 
thrice ;  it  also  omits  the  conjunction  t  82  times.  10,  10.  D,  adds  J ;  Hi, 
aja  =  y^.  11,  il.  Hit  adds  J.  11,12.  Hjg  adds  asua.  12,4.  K20  omits 
final).       13,3.  His  diZ  =  ,.^.3. 


Ard&-Vtraf  III.  14-21.  15 

lanman  Mtizdayasnan  pStkhambar;  afat  dried  yehevundd  lakich.  14 
Kola  mamanat  khadituud,  rastyish  val  lanman  yemalclAti. 

Jo  Akhar,  valman  Viraf  guft  aigli:  Fratum  guhishn  denman, 
16  aigh  gursakan  va  tishnakan  nakhust  khiirislm  yehabuntano,  17  va 
akhar  pursishn  minash  kardano,  kar  farmudano. 

18  Akhar,  dino  dastobaran  farmud  aigh:  KImsh  va  basim.  19  Ta 
khfuishno-i  hu-p6kht  va  hu-boi,  va  khurdik,  va  sard  maya,  va  as  avorto. 
20  Afshan  drono  yezbekliund]  va  Yiraf  vaj  vakhduud ,  va  khurishn 
vashtamund,  va  myazd  rayinid,  vaj  bara  guft.  21  Va  stayishn-i 
A^harmazd  va  amcshospenddfi,  va  sipas-i  Horvadad  va  Amercidad 
nmeshospenddn  angaid,  va  dfrhiagdfio  guft. 


in.  13,9.  D.  om.  13,  10.  iC,o  om.  13,  11.  Pgyi  in  all  but  H17.  15,2.  K20  L) , 
15,  6—7.  K20  )}HZiy  ^yo  .  17,  4.  ^^  in  all  but  Kjo.  18,  6.  '•\)))*» 
in  all  but  B.  H17.  19,  11.  H,8  adds  qtish.  20,  2-3.  K.o  ^005  1r^*  ^^'  ^• 
K20  adds  final  ) .  20,  11.  only  in  H17.  20,  12.  K,o  5-S^^^.  21,  4.  H,, 
K20  om.  21,0.  K20  has  U)  lur  M^  ^  here  and  elsewhere;  and  so  also  ge- 
nerally in  modern  MSS.  21,(5.  only  in  H17,  Kjo-  21,11.  plural  only  in  D. 
21,14.  K20  omits  final  j;    D.  )W)^> 


16  Arda-Vtrif  III.  22. -IV.  7. 

0*0  ^ooe))  J^(^)»  )  >*ov  rewiy  ^e))*  vi^t 


