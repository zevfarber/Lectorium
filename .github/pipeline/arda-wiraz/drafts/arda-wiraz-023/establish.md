# Establish — arda-wiraz-023: chapters 74–77 of Haug & West 1872

The pages are in source/pages/n<leaf>.jpg (leaf = printed page + 101). Each page has, top to bottom: the
Pahlavi text in Pahlavi type with small sentence numbers inside the lines; a rule; Haug's Roman reading of the
same sentences, numbered the same way; the manuscript variants in small type. The running head names the
chapter and sentences on the page ("Ardâ-Vîrâf IV. 12–30"); a new chapter has a centred heading "Chapter N."
in both the Pahlavi block and the Roman block.

The print numbers its chapters in Roman numerals (Chapter II., Chapter XLV.). This part starts at the heading for
chapter 74, on or just after leaf n207, and ends with the last sentence of chapter 77 (the line before the
heading for chapter 78).

You write two files and then pin them (`python3 ../run3/r3.py pin arda-wiraz arda-wiraz-023`).

## 1. source/established/arda-wiraz-023.txt — Haug's Roman reading
Read the Roman block of each page from the image (Read the page file; crop and enlarge with Pillow where a
letter is unclear). The OCR below is a help for the words only: its accents are wrong almost everywhere, so
every letter with a mark (â ê î ô û, ŏ, ḍ, sh, ch, kh) comes from the image. Copy exactly what Haug prints,
including his hyphens and his -i; words he sets in italics (not in all his manuscripts) are copied without any
mark. Leave out the variants at the foot.
Format, one sentence per line:
    # label: Chapters 74–77 · <six words or fewer saying what happens, in plain English>
    # leaves: <first leaf>-<last leaf>
    74.1<TAB>Va akhar …
    74.2<TAB>…
The label is what the reader sees in the library, so make it say what is in these chapters (for the hell
chapters: whose punishment, e.g. "Chapters 24–27 · Hell: false measures, bad rulers, the slanderer").

## 2. source/established/arda-wiraz-023.cut.json — where each sentence's Pahlavi sits
`python3 tools/sheet.py <leaf> …` writes numbered sheets to drafts/_sheets/ (one strip per printed line, L0 at
the top; the word shapes of each line boxed and numbered from the RIGHT, 0 first). Read them and write:
    {"leaves": {"207": {"lines": [6, 7], "num": {"6,0": "74.1", "7,4": "74.2"}, "drop": ["7,9"]},
                 "208": {"lines": [0, 1, 2, 3, 4, 5, 6, 7], "num": {…}, "drop": [...]}}}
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
Chapter  LXXIV. 

va  rim  hamai  shedimd^  va  mczid  va  khurd ;  3  va  pavan  kola  II  chashni 
kirm  hamat  ydtimd. 

4  Afam  pursid  aigh :  Denman  ruhdndn  miin  ?  o  afshdn  inaman 
vanas  kard,  mun  angun  giran  padafias  yedriined  ? 

0  Yemaleluned  Srosli-yashariibo,  va  Ataro  yedato,  7  aigh:  Den- 
man ruban-i  valmanshau  darvandan  neslimanan  munshan  rod  vdkht,  va 
mud-i  khadihan  pavan  ph'dyishn  dasht;  8  afshdn  chashm-i  Yadaddno 
maiduman  asiund. 

Chapter  LXXIV. 

1  Afam  kliadituud  rubau-i  valmanshau  munshan  pavctn  nikunsdr, 
pavan  ragelman-I, 


I.XXIir.    2,  8.  1).  hai    ^  for  ^ )  11, «  dmad.    2, 10.  Pers.  ^tXjyA>o;  H^  hanu;  nmsht. 
3,1.  H]s  vashu.      3,6.  His  adds  rhnan.      3,8.  D.  has  ^e*  for  co.     4,2.  K.o 
adds  final    ^.       4,5.  D.  has   J   for  final  M) .       Ti,  1,  K^u   ^'OOt^'      '^'^-  ^^"^' 
pare  Pers.  ^Lj  ,    ^{.^ '^  Uis  Huns.  ufkshqMni.    7, 11.  elsewliere /y/^?.    7,  14.  Hj^   , 
adds  qesh~    ^(A^)   ■*  •     ^)  1-  '^'  h'OO)!^'     "^'"^  Hi^jaha,  Ham. pnthivydm. 

LXXIV.    1,6—9.  Hi%  pa  pdi  nigona  sar. 


Arda-YirAf  LXXIV.  2.  -  LXXV.  2.  107 

0*0  ^),^)^  ^))^^^  h^  m  ^^^  WOO*  i  V>^  vtv)^)^  rQ)i5^ 

oQ^^o  -u|j^  ,  -u))^  3)^0)  -»rei)  Me)  >*oo)i^  )^)P^  mo^^i 

0*0  ^iro^)  I  ^)P^^-^ 
Chapter  LXXV. 

^))^"^  W)t^  -H^e)  Aw»  ^o)t^  r^v  ^MTti)^  -^o*  I 

0*0  ^^r>  ^i)ro  ^J^)  )  rQ)5-o  t!!!)  ^rro)^ 

ffA-?lsf  yekavimimarl  hommul;   '2  afshdu  kdrd  pavan  dil  makhUund  ye- 
havimundd. 

3  Afam  pursid  aigh:  Denman  ruhdndn  inun  homand  ? 

4  Yemaleluned  Srosh-yasharubo ,  va  Ataro  yMato,  5  aigh:  Den- 
man ruban-i  valmanshdn  darvandan  niunshan,  pavan  stih^  stor,  tord 
va  kird  adadyish  zekteliind  va  neksimd. 

Chapter  LXXV. 
I  Afam  khaditimd  rubanaii   miinshan   azir-i   pai-i   toraan  ramitund 
yekartmiindd    homand;    2  pavan  snibo   makhitimd,  va   ashkombo  sed- 
kimd,  va  astukhvdn  hard  shikast^  va  ndJdn  yehevund  homand. 


V 


r^XXIV.  1,10.  p.  9tVt5""-  ^ '-•  ">8  oni.  2,  1.  D.  has  )^,  and  K,o  fi^  for 
^,  2,2—6.  Hi8  i:)rt  Mred  dil  andar  haine  jad.  2,5,6.  D.  lias  ^  for 
^  and  9^.  3,2.  D.  adds  )^^  ))^  M^V"*!)'  ^^P^  1^'  "^' '•  ^' 
J^ujiy  .  5,4.  His  adds  mardnma.  5,7—8,  lU— 12.  Hj^  om.  5,12.  D.  Hg 
.5)g350.     5,15—16.  His  om. 

LXXV.    1,9.  D.  lias  p^    for   ^.        2,1.  His  ^'ff.       2,7—14.  His  om.       2,12.  Pers, 


108  Arda-Viraf  LXXV.  3.  — LXXYT.  3. 

0*0  ;oo-k3 
Chapter  LXXVI. 

,^a»  I  ^^  ,^e))  m  Yi^)^  h^,-^^»  ^j^v  ^iirei)^  -fo*  i 
-^^jj-^)^-o^  ^^^  '  '   ^H^-^e)  -^^  ,^e)}  j^^reD^a  w 

0%  ^1,4')-"  -^^  J^P  ^  ^^  ^  -")^  1  3  ^)^<;00)  -^^  )  ^1)^^ 


3  Afam  piirsid  aigli:  Dennian  mardumdn  mim  homand  ? 

4  Yemaleluned  Srosh-yasharubo,  va  Ataro  yedato,  5  aigli:  Den- 
man  ruban-i  valnianshan  darvandan  nmnshan,  pavan  stili^  stor  va  ioxk-i 
varzak  pumman  asrund  ;  13  afshcin  pavan  garmih,  maya  la  ychahund ; 
va  giirsak  va  tishnak  pavan  kar  daslii 

Chapter  LXXVI. 

1  Afam  khaditimd  ruban-i  neshmanan  munshan,  pavan  nafshman 
yadmun  va  nafshman  dandan ,  pestan-i  nafshman  hamai  peskiind ;  2 
va  kalbaan  ashkomho  hamai  sedkimd ,  va  hamai  vaslitamiuid ;  3  va 
kola  II  ragdman  madam  rud-i  gavm  yekavimunad. 

LXXV.    3,5.  K,o   omits    yo  .       5,  8.  K,o   J^OTQ)  •       5,  11.  K,o   omits   J.      6,  1.  H,8 

om.       6,  6.  K,o    ^^)(3  .        6,  8.  all  add    ^  . 
LXXVI.    1,2.  K,o    ^S.         1,8— 9.  D.    uj ',     Ho    JUJ  ;    y^x%dasht;     Kn    ->  K3  • 

2,  3.  D.  He  liave  J    for  final    ) .       2,  5.    ^))^-00    '"  *^'^-       ^'  *''   ^'  ^-  ^  »  °"^' 

3,4.   K,.o    -M^.      3,0.  or  rdi-i;   D.  omits      J. 


Ar.Ja-Viraf  LXXVI.  4.  — lA^TIT.  3.  109 

)  '  ^^iy^  >*oV  ^w?^  Me)  -"pQ)  m  yw)^  r'^^^^  y^^iv^ 
-XJ^iW^  woo»  -^   0  ^T^eJ  Moei^  )  ^)P^^  ijv-^  -'^  j^v 

Chapter  LXXVll. 

^^  ^^  )  ^^  )  900)e)  wo)t^  )^^P  ^Mrei)^  -fK)^  i 
,1^  ^33  Siji^  ,  3  vey)^^)-!^  ^ooo»  ^9  (^  115  1  '^  <;oo-<5 

4  xVt'am  puisul  aiji;h:  Deiiman  zak-i  miiti  rahditd/t  y  afshcin  ina- 
nitin  vansls  kard  ? 

5  Yemaleluned  Srosh-yashaiiibo  ,  va  Ataro  yedato,  6  aigh:  Dei:- 
nian  iiibaii-i  \alinaii«lian  darvandaii  nishmandti  munshan,  pavan  stih, 
pa  van  dasbtau  khurislin  sakht,  7  va  levin-/  gabia-i  yashariibo  yediund, 
va  kbiirdano  farmnd.  "  8  Afslian  yatukih  haniai  pursid  ;  9  afshan  Spend- 
armad  zamik  va  gabia-i  yashariibo  a/ard. 

Chapter  LXXVll. 

i  xVdinam  kliaditnnd  rahdndn  munshan  posht  va  yadman  va  ra- 
gelman  resh  ddslit,  2  va  kCui  yin  rod  dviklit  yekavimunad ;  3  va  sang-« 
gh-an  pavan 

LXXVT.  4^  5—8.  K.,0  ))^  .  6,  G.  D.  om.  7,  2.  K,o  lias  ^  tor  J  .  7,  3.  K.o  omits 
J.        9,  3.  K,o   MjU  .      9,  5.  K,o   omits      J. 

LXXyil.  1,3.  K^o  omits  final  yj  .  1,10.  His  Sans,  kdrchcliam.  1,11.  K^o  ora. 
2,1—2.  Dest.  suggests  nikdn ;  His  nnn.  2,3—4.  some  Paz.  MSS.  om.  2.  .o. 
B.  Hiq,  K.o,  P.  C^^O*  5  ^6  Cty^^O*  5  ^°'"®  ^''*^-  ^^^^-  *i'«■?''^■  His  i^iins. 
taptamayah  sadaiva;  Dest.  suggests  C^PW)^  ^  which  is  here  adopted,  but 
the  phrase  may  also  be  read:  va  Jc/hi  (or  iiikun)  yin  rCi-i  av'dakht.  ">,  2. 
Kjo  omits    J, 


110  Arda-Virftf  LXXVII.  4.  — LXXVIII.  2. 

)  ^r^e)  ^-^^  ->J^5  )  '   ^n)*o  \ra)  -"ro)  ))e)  mo)^^  )*o)v^ 

0*0  n^)v^-^  so^ey  -o^^^'itye)  ^^^  i)'^  i)^  to  ©  ^)P5i  -J  ^^5 

