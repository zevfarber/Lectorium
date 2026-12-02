# Establish — arda-wiraz-010: chapters 17–17 of Haug & West 1872

The pages are in source/pages/n<leaf>.jpg (leaf = printed page + 101). Each page has, top to bottom: the
Pahlavi text in Pahlavi type with small sentence numbers inside the lines; a rule; Haug's Roman reading of the
same sentences, numbered the same way; the manuscript variants in small type. The running head names the
chapter and sentences on the page ("Ardâ-Vîrâf IV. 12–30"); a new chapter has a centred heading "Chapter N."
in both the Pahlavi block and the Roman block.

The print numbers its chapters in Roman numerals (Chapter II., Chapter XLV.). This part starts at the heading for
chapter 17, on or just after leaf n145, and ends with the last sentence of chapter 17 (the line before the
heading for chapter 18).

You write two files and then pin them (`python3 ../run3/r3.py pin arda-wiraz arda-wiraz-010`).

## 1. source/established/arda-wiraz-010.txt — Haug's Roman reading
Read the Roman block of each page from the image (Read the page file; crop and enlarge with Pillow where a
letter is unclear). The OCR below is a help for the words only: its accents are wrong almost everywhere, so
every letter with a mark (â ê î ô û, ŏ, ḍ, sh, ch, kh) comes from the image. Copy exactly what Haug prints,
including his hyphens and his -i; words he sets in italics (not in all his manuscripts) are copied without any
mark. Leave out the variants at the foot.
Format, one sentence per line:
    # label: Chapters 17–17 · <six words or fewer saying what happens, in plain English>
    # leaves: <first leaf>-<last leaf>
    17.1<TAB>Va akhar …
    17.2<TAB>…
The label is what the reader sees in the library, so make it say what is in these chapters (for the hell
chapters: whose punishment, e.g. "Chapters 24–27 · Hell: false measures, bad rulers, the slanderer").

## 2. source/established/arda-wiraz-010.cut.json — where each sentence's Pahlavi sits
`python3 tools/sheet.py <leaf> …` writes numbered sheets to drafts/_sheets/ (one strip per printed line, L0 at
the top; the word shapes of each line boxed and numbered from the RIGHT, 0 first). Read them and write:
    {"leaves": {"145": {"lines": [6, 7], "num": {"6,0": "17.1", "7,4": "17.2"}, "drop": ["7,9"]},
                 "146": {"lines": [0, 1, 2, 3, 4, 5, 6, 7], "num": {…}, "drop": [...]}}}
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
Chapter  XVII. 

•»-K)P^  T^  ^-^^ne)  -fey  3  0  ^)^^^^  ^))?o)^  -^  -Hj^^  ^^  ^1(2 
Y^)y^  ^y  T^)*  tiil  •  ^W5  ^^^  ijjv-HXJOv^  ^))),4'  ^ 

giristano  adadyish.  al  vaduned ;  12  maman  denman  and  anakih  va  sakh- 
tih  val  ruban-i  vadardakan-i  lektim  yamtuned. 

Chapter  XVII. 

1  Afam  tanidich  lakhvdr  val  Chinuvat  puhal  yatund  homanam. 
2  Afam  khaditund  zak-i  darvandan  ruban,  amatshdn  yin  zak  III  shap-i 
nakhust,  and  anakih  va  saritarih  val  ruban  numud,  munshdn  akaraz 
pavan  stih,  chand  zak  sakhtih,  la  khadMnd  yekavimunad.  3  Afam 
pursid  min  Srosh-i  yasharubo,  va  Ataro  yedato,  aigh:  Denman  ruban-i 
mun? 

4  Yenialeluned  Srosh-yashariibo ,  va  Ataro  yedato,  5  aigh:  Den- 
man ruban-i  darvandan 


XVI.  12,  5.  only  in  Ha. 

XVII.  1,  3,  8.  Hi7  om.  2,  3.  Kjo  omits;  J .  2,  6.  D.  )<00)t^*  ^'  ^^'  ^'^  ^) ' 
2, 19.  Hi7  --V^ti^*  3, 1.  Hi7  omits  from  this  to  5,  1.  4,  1.  the  crude  form 
of  this  verb  varies   in  the  old  MSS.;    u  i)    occurs    15    times  in   Hj,  and   34 

'^  w 

times  in  Koo;  )))  fj  84  times  in  Hg,  and  4  times  in  Kno;  and  ))J^A>    60  times 
in  K20.       5,  4.  Hi7  has   3  for   y^ , 


Arda-Vh-af  XVII.  6-11.  45 

^^rtj  ^-^  )r]^  ^^  ^ve)  ^)y^  ^)  -"^-^  tit  ^^i^r  r^^ 


tamman  dubarast  aigh  zak-i  valman  darvand  frod  murd,  hdlino  zak 
jinak  aigh  j an  bara  vazlund ;  6  afash  roesbman  yekavimunad ,  va  zak 
gasanik  gubishn  yemaleluned  7  aigh:  Dadar  Aubarmazd !  vol  kadam 
zamik  vazlunam  ?  va  mun  pavan  panah  vakhdunam  ?  8  Ya  val  valman, 
zak  lelya,  and  anakih  va  sakhtih  ydmtuncd^  9  chand  ytn  stih.  gabrd-I 
mun  ytn  stih  ztvast,  yin  sakhtih  va  anakih  zivast. 

10  Akhar,  vad-J-i  sard-i  gondak  val  padirak  yatuned.  11  Valman 
rubdn  dngun  medammunast  cbigun  amat  min  apakbtar  nemak,  min 
nemak-i  shedaan,  bara  yatund-i  gondaktum  vad  min  zak  zyash  pavan 
stih  la  khaditund. 


XYII.  5, 13.  Hi8,  K.o  have  )  fori  .  6,  1.  K,q  omits  from  this  to  7,  8.  7,  4—12.  see 
Yasna  XLVI.  1.  7,  10.  D.  om.  7,  12.  K:o  ^)My)  •  8,10.  H^  has  ^  for 
^.  9,1-9.  H,r  has  f)^  -uy^  jjj  It^^)"!!!)*  ^^^*  ^' ^*  ^'* 
adds  J.  10,2.  D.  Hi7  omit  \.  11,  1.  H^  prefixes  J)^.  11,2.  Hn 
adds  A-^  .  11,3.  80  39  times  in  He,  but  twice  ))iy«  ^  and  8  times  UM). 
11 ,  6,  D.  )^.       11,  10.  D.  K20  prefix  j .       11,  21.  Kjo  J^^  • 


46  Arda-Vir&f  XVn,  12-14. 


12  Afash  yiii  zak-i  vad  khadttund,  zak-i  nafshman  dino  va  kunishn 
neshman-i  jih,  liitak-i  pudak-i  vashadak-i  frdz-jdnuk-'i  avaz-kim-i  akan- 
kxok-darim,  aigh  dartm  val  dartm  padvast  yekavimvmad,  chigim  zak-i 
hazak-dyintum  khrafstar-i  rimantum  va  gondaktum. 

13  Va  akhar,  valman  ruban-i  darvand  yeraaleluned  aigh:  Lak 
vii^n  homanih?  munam  akaraz,  mm  dam-i  Auharmazd  va  Akbarman, 
min  lak  zishttar  va  rimantar  va  gondaktar  la  khaditund. 

14  Val  valman  yemalelunM  aigh:  Li  homanam  zak-i  lak  kunishn-i 
sarya-i  lak, 


XVII.  12,  3.  D.  K20  omit  J .  12,  5.  ^A  in  all  but  K«6-  12, 9.  only  in  H17,  K20. 
12, 11— 12.  He,  K20,  Kog  y(^5  J^^)>  12,  16— 17.  compare  Sans. ^)-a;«M. 
12,21.  D.  Hg,  H,8,  K,o,  K.,8  •^5.  See  Vend.  VII.  2.  VIII.  71.  12,23.  D. 
H,9,  K,6  -^5.  12, 25.  n,8  -^5 .  12,  30.  D.  ^)^^M^  ]  His  baja  kash- 
otum,  Sans,  pdpishthd  hiyanmdtrdh.  12,  31.  J  only  in  K20,  Kjb.  13, 1.  D. 
H,7,  K20  om.  13,9.  K20  ^.  18,10.  D.  ~m^y»»  13,13.  H,9,  Kjs  om. 
13, 18.  Hie  om.     13, 19.  H,8,  K26  om. 


Arda-VirSf  XVH.  15-19.  47 

->)>^))5  )  ^^  ^'^  ^  )f6'vr  j>*oM^-ov  -'ny^oor  "^y^r^r  -^yiiy 

5^    ^^    16    0   ^)^^    ^3     ,;0C^    -^l^y^     -Ofi    T^^P    )    ^^*i^^5V    1 

)  ro^-ij  )i^  <^))5tD^  y  ^^  )  i9   »  s^d)  ny^v  ->)^))^  » 

yudan-i  dush  -  mtnishn-i  dush-gubishn-i  dush-kunishn  -  i  dush-dino.  15 
Kamak  va  kunishno-i  lak  rai,  amat  li  zislit  va  vadak  va  bazak- 
ayino  va  dardak  va  pudak  va  dush-gond  va  apiiuzkar  va  levatman 
besh  homanam,  chigun  lak  niedammuned.  16  Amat  lak  khadih 
khaditund  man  yazishn  va  dron,  va  stayishno,  va  nasadman^  va 
parastisJm-i  Yadadan  kard;  IT  va  maya,  va  atash,  va  gospend,  va 
aurvar,  va  avdrtk  veh  dahishnan  pahrikht  va  panakih  kard;  18  lak 
kdmak-i  Akharman  va  shedaan,  va  kunishn-i  avaruno  varzid.  19  Va 
amat  lak  khaditund  mAn  dahishn  va  yashartibo-dad-i  sazakyish  val 
shapiran  va  arzanikan  sad,  mun  min  aiik,  mun  min  nazdik  fraz  mad, 
pavan  aspanj  padiraftarih  kard,  va  mandavam 


XVII.  14,  12.  J  only  in  K ,o,  Kas-  14, 13.  K.o  prefixes  ^^Wj)* •  14, 14.  Kjo  pre- 
fixes ^W.  14,15.  K20  prefixes  C^X^^tVOO)^^  ^^^^  ^^^^  ^"^^  I*  ^^' ^• 
D.  ^J^.  15,19.  only  in  H,7.  15,24.  K^o  om.  16.5.  D.  cm.;  Hu  -V))i^. 
16,7—8.  D.  cm.  16.  11—12.  Hi,  era.  16,14.  D.  H,7  J)^JtJ)^d*  ^'^' 1^* 
His  om.  17.  14.  only  in  H,7.  IB,  2.  K,o  only  J.  18,3.  K^o  ^^My 
19,1  D.  He,  Hit  om.  19,2.  D.  )f.  19,7.  D.  Hj  om.  19,15.  Hie,  K,o, 
Kj4    ^)A  ,       19,  24.  only  in  K^o. 


48  A.rdft-Vtiaf  XVII.  20-27. 

3    ^  ^  21    o  ^)pA3ii    -My    ^    ^o»    ^)^    -^ye    y   ~0    ^fl)))^ 

ViK^^  ^ey  ^^r  ^Mro  ))'^->i  <:tf'  )  22  ^^^  ^)^  3^^o»vo» 

•*"  m  )  ^wcy  -^  m  )  ^^oy  -^  m  25  ^^y**  rtD-x^j 
%-f  ^^li*  ->^-^  nej  ^MO  ^  >*»^  \^  20  0  ^^)  ^3  j^oo^iwo)^^ 

m  j^y  my^  -»^-5  ^)y^^  o»)e)  ^   -f^^e)  -^-^  )  -- 


yehabund;  20  lak  payush  kard,  afat  baba  bar  a  asrund.  21  Va  amat 
H  afravdft  yehevuud  homanam  (aigh,  sarya  daslit  yekavimunad  ho- 
manam),  afat  afravaftiktar  kard  liomanam ;  22  va  amat  sahmgun  yehe- 
viind  homanam,  afat  salimquntar  kard  homanam;  23  amat  drafshnih 
yehevund  homanam,  afat  drafshniktar  kard  homanam;  24  amat  pavmi 
zak-i  apakhtar  jinak  yetibiinast  liomanam ,  afat  apaklitartar  nishast 
homanam;  25  pavan  ae  ciush-humat,  va  pavan  ae  dush-hukht,  va  pa- 
van  ae  dash-huvaraht-'i  lak  varzid.  20  Dcr  zamcin  U  gazavand  pavan 
zak-i  Ganrak-minavad  der-gazishnih  va  dush-ham-pursakih. 

27  Va  akhar,  fratiim  gam  fraz  yedriind,  zak-i  darvandmi  riiban,  pavan 


XVII.   20,7.  K,ofQ)l.    21,1—3,  11,7  ),^3.     21,4.  His  aparavdjata,  Sans,  cprfl- 
sdrita.      21,13.  Hi7  has   ^   for   p^.       22,3,7.  He,  H,7,  K26  have  ij^    for 

p.  23,2.  His  darjashnt,  Sans,  drohapara ;  Dest,  suggests  garzishmli,  but 
He  and  K20  have  the  circumflex.  24,2 — 3,  Kjo  om.  25,2.  Z,  aeta;  or  M, 
Syr.  Srn\  Chald.  ^n,  Z.  M,  he.  25,3.  D.  Hjt  ^^Y  '  25,11.  Kjo  addg 
final  J.  23,  1—3.  Hn,  P.  ^3  ^  ijIQi  ^J  compare  IV.  34—35.  26,11.  D. 
H,,  H,7  om.       27,1.  Bn   ^^ .      27,8.  K^o  has    .5   for  ^, 


Arda-VIraf  XVH.  28.-XVin.  7.  49 


