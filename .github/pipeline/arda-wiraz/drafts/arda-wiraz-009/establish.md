# Establish — arda-wiraz-009: chapters 15–16 of Haug & West 1872

The pages are in source/pages/n<leaf>.jpg (leaf = printed page + 101). Each page has, top to bottom: the
Pahlavi text in Pahlavi type with small sentence numbers inside the lines; a rule; Haug's Roman reading of the
same sentences, numbered the same way; the manuscript variants in small type. The running head names the
chapter and sentences on the page ("Ardâ-Vîrâf IV. 12–30"); a new chapter has a centred heading "Chapter N."
in both the Pahlavi block and the Roman block.

The print numbers its chapters in Roman numerals (Chapter II., Chapter XLV.). This part starts at the heading for
chapter 15, on or just after leaf n140, and ends with the last sentence of chapter 16 (the line before the
heading for chapter 17).

You write two files and then pin them (`python3 ../run3/r3.py pin arda-wiraz arda-wiraz-009`).

## 1. source/established/arda-wiraz-009.txt — Haug's Roman reading
Read the Roman block of each page from the image (Read the page file; crop and enlarge with Pillow where a
letter is unclear). The OCR below is a help for the words only: its accents are wrong almost everywhere, so
every letter with a mark (â ê î ô û, ŏ, ḍ, sh, ch, kh) comes from the image. Copy exactly what Haug prints,
including his hyphens and his -i; words he sets in italics (not in all his manuscripts) are copied without any
mark. Leave out the variants at the foot.
Format, one sentence per line:
    # label: Chapters 15–16 · <six words or fewer saying what happens, in plain English>
    # leaves: <first leaf>-<last leaf>
    15.1<TAB>Va akhar …
    15.2<TAB>…
The label is what the reader sees in the library, so make it say what is in these chapters (for the hell
chapters: whose punishment, e.g. "Chapters 24–27 · Hell: false measures, bad rulers, the slanderer").

## 2. source/established/arda-wiraz-009.cut.json — where each sentence's Pahlavi sits
`python3 tools/sheet.py <leaf> …` writes numbered sheets to drafts/_sheets/ (one strip per printed line, L0 at
the top; the word shapes of each line boxed and numbered from the RIGHT, 0 first). Read them and write:
    {"leaves": {"140": {"lines": [6, 7], "num": {"6,0": "15.1", "7,4": "15.2"}, "drop": ["7,9"]},
                 "141": {"lines": [0, 1, 2, 3, 4, 5, 6, 7], "num": {…}, "drop": [...]}}}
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
Chapter  XV. 

- W«  -"tti)  Ma  >»ooii^  r'\y  r^)*»ti-K}  ->^-^  ^»)re2)*»  -fo*  1 

j-o-o  )ie)  w)»  )  ii  sooW«)  ^^  •»5*»'^^  »  5^"^-*^  1^  »  ^ 

19  Afam  khaditiind  zak-i  hu-tukhshakan  ruban  mAnshan,  pavan 
stih,  khiiddydn  va  sardaran  parastid;  20  amatshan  yetibunast  homand, 
pavan  zak-i  khAp-vastard  gas  va  raba  va  bamik  va  bardzishak.  21 
Afam  avir  bUrzishntk  medammAnast. 

Chapter  XV. 

1  Afam  khadttdnd  zak-i  shapandn  lAban  mftnshan,  pavan  stih, 
chah^r-pai  va  ktrd  varzid  va  parvard,  2  va  nikas  dasht  min  gfirg  va 
duzd  va  stahambak  mardum.  3  Va  pavan  hangam-i  mad,  maya  va 
giydh  va  khftrishn  dad ;  4  va  min  sarmak  va  garraak-i  sakht  pahrikht ; 
5  va  gushan  pavan  gas-i  nafshman  madam  shedkiind,  va  dadyish  pahr- 
Ikhto;  6  afash  kabed  mas 


XIV.   19,  9.  K20,  K2,   )*0>^^  •        20,  U.  all  but  H17   add   j^ .        21,  3.  H17   hai 

J^   for    ii. 

XV,    1,2.  K20   ^5,       1,11.  ^)^f    in  all  but  Kjo.      2, 7.  D.  ^y]    H17   J(0^. 

3,  4.  Hi7  om.      3,  6—7.  K20  om.       5,  2.  can  also  be  read  yuddn  ;   His  gives 
no  Sans. 


40  Arda-Vlrftf  XV.  7—13, 

)  o)  i)  ^ny  )  ^y  )  -0^53^  yw^  ^2  ^^^  ^^v  >A»J^o» 

sudih  va  bar  va  nadukih  va  khurislin  va  jamak-i  marduman-/  anbam 
yehahund.  7  Miinshan  sdtund  yin  zak-i  roshanik,  va  pavan  zak-i  bar- 
azisliak  bar,  va  vaziirg  rdmishn  va  shddth.  8  Afam  avir  hw'zisJmtk 
medammunast. 

9  Afam  khaditund  zak-i  kabed  zahabain  gas,  vastarg-i  kliup,  va 
balislin  levatman  bup  pasijak,  10  munshan  padash  yetibunast  horaand 
kadak-khudayan  va  dadakan  ruban-i  mata  dudak-man,  va  miyaii  va 
dasto  kard,  11  va  jinak-i  avirdn  avadan  kard;  12  afshan  kabed  katas, 
va  rud,  va  khanik,  val  varz  va  avadaiiih  bar,  va  sud-i  daman  yaityund. 
13  Amatshdn  levin  yckavirwund  mAn  maya,  va  miin  ailrvar,  va  munich 
yashai'ubdnd  fravyashar,  pavan  zak-i  mas 


XV.  6,7.  He  om.  6,13.  E^  has  ))^  for  J.  6,15.  K.o  ^OO  •  '^'2-  Hn 
3|Aa»  ^ffC^A^.  7, 10.  D,  om. ;  H17  J^J  Eis  ^ans.  phalam.  7,13—15. 
Hi7  ^^-X))*Cll*'^  7  ^'-  <*""'«  14-15.  8,  2.  Hi7  has  •^  for  ij .  9,  4.  all 
but  Hi7  add  JdS ,  9,12-13.  H,7,  P.  ^O^)  )d)U '  ^^'^-  ""  *^'"'^  •*' 
10,12.  Hi7  J.  10,15.  K20  omits  final  )]  H17  )fti)^*  ^^>^-  ^-  ^«  "^W** 
11,5.  Kio  adds  final  J.  12,  3.  K.q  om.  13,  1.  H17  )«00)j^*  13,  3.  Hit 
5j^j*>   ^)  A>)A).      13, 10.  Kj,  omits  (O.      13,11.  Kjo  omits  final  ). 


Arda-VIraf  XV.  14—21.  41 

^^y^    -i^^^    e25^pA»  ^^   j-^ejj  ^^    »   'O)*0*^eJ   jj(jiJU)A) 

amavaiidili,  va  zak-i  mas  pimzkarih;  14  afash  afnno  va  stayishn  vadund, 
va  sipas  angarend.     15  Afam  avir  burzishnik  medammunast. 

16  Afam  khaditimd  zak-i  Mstovaran  va  chashidaran  va  vajustaran 
rubAn,  yin  zak-i  bamik  gas  vnzurgtiim  shadih.  17  Afam  burzishnik 
medammunast. 

18  Afam  khaditiind  zak-i  datoguban  va  ashtih-bavihunan  veh-dost 
ruhcin.,  10  miinslian  roshanik-i  star  va  mah  va  kliurshed  humanak,  azash 
hamdi  vakhshUl]  20  va  vCnms\m-Jwma7idyish  hamai  raft  homand,  yin 
andarvai  rushamk. 

21  Afam  khaditiind  zak-i  pahlum  ahvan-i  yasharuban,-i  roshan-i 
liamak-khvarih-d  farakhiiih  va  kabed  siparam-i  hu-bu-i  harvisp-^QsX^-i 
harvisp 

XY.    16,3.  K,o  om.       16,11.  IC-o  omits  J.     17,2.  H^  has  JQ   for   JJ.      18,8—10. 

Hi«,  K20,  K.6  yist^y  '^\  yiyt^'    i9iio.  d-  k,o  ^^^'     19,11.  d-  His, 

J  only  inKjo,  K26.    21,13.  D.  Ho,  H17  J"^^  J  Hi^  spaharam,  Sans.  A;MS«ma; 
see  iJkh.  YII.  15.      21,15.  He    e^Jpu . 


42  Arda-VMf  XV,  22.— XVI.  4. 

\         \ 

Chapter  XVI. 

^))0f)  «»)e)  ,^  ^  -'^-^  i^oo  1)^  » jjP-*oocv^  i-^  1 
■^i^)*>  <f*-^  ^)^_)')^ro  2  o  .f^^  ^,^i,  Vw»)e)  rff^  T^  1 

shikuftak    va   bdmik  va  pur-gadman    va  visp-shadih    va   yisi^-rdmislm, 
22  miin  khadih  azash  sirih  la  khavituned. 

Chapter  XVI. 

1  Akhar,  Srosh-yasharubo ,  va  Ataro  yedato,  z-ak-i  U  yadman  frdz 
vakhdund,  va  min  tamman  fraztar  vazlund  homanam.  2  Jinak-i  fraz 
mad  homanam,  afam  khaditund  rud-I-i  vazurg-i   sazdgun  dushahu  tar, 

3  mun  kabed  ruhdno  va  fravyashardn  ym  zak  rlid  yelievund  liomand ; 

4  va   alt   zyashdn    vadardano    la   tiiban,    va    att-i   pavan    giran    ranj 
hamai  vadard,  va  ait-i  khvaryish  vadard  liomand. 


XV.   21,20.  Ko6  Aiw^.      21,29.  D.  Hj;  add   J^ . 

XVI.  1,6—8.  D.  3  K3«  1,  11-13.  He,  Hjs  ^  ^fi).  2,1.  D.  H„  have  J 
for  Yj  He,  Kjo  omit  it.  2,10—11.  Hig  doshokh  tar,  Sans.  naraMndha- 
kdrasr/a;  all  otliera  have  JM^fO^y.  3,3.  K20  omits  final  ).  3,  4.  lUo 
om.;    all  others   J.      3,5.  K20  omits  M) .       3,6.  only  in  H17.    4,2,8,15.  Hit 


ArdA-Viraf  XVI.  5-11.  43 

^^   ^y  ^Y  '^  '   )^00  M^  ^  jv-^c  -or^   ^M)^  6 
))^^»  ^  WO),^  WOT^J  '»  '^  ^^^<iy  ^y  0  ^)  )  ^yo^  -^ 

)   -^^  )    )HX^    ')^'^)    i-'C   ^   )VO)f   ^^y>   WOT^)    Yi^)^   -^ 

j  11  o  ^)^  .f^  >»oo)t^  ^-^  ^^^^  ^-J  »  10  ^)5  Jj^  ))rQ)^j^* 

5  Afam  pursid  aigh:  Denman  kaddm  rud?  va  denman  anshutd 
mini  homand,  mun  aetun  ranjak  yekavimund  ? 

6  Yemalelun^d  Srosh-yasharubo,  va  Ataro  yedato^  7  aigh :  Denman 
rud  zak  kabed  ars  ait-i  marduman  min  akhar-i  vadardakdn  min  ain- 
man  chashm  bara  shedkiind,  va  shivan  muyak  va  giristano  vadund. 
8  Zak  ars  adadyish  bara  I'cjcnd,  va  val  denman  rud  afzdyad.  9  Val- 
manshan  munshan  hard  vadardano  Id  tubdno^  valmanshdn  homand 
mdnshdn  min  akhar  vadardak  shivan  va  muyak  va  giristano  kabed 
kard ;  10  va  zak  khvdrtar^  zak  munshdn  kem  kard.  ii  Va  val  stiMn 
bara  yemalelun  aigh:   Lekum,  amat  pavan  stih,  shivan  mwjak  va 


XVI.  5,1-11.  K20  om.  5,15.  K20  has  ^  ior  i .  6,6.  K20  omits  final  ),  here 
and  elsewhere,  53  times  out  of  112  occurrences  of  this  word.  7,7.  K20  has 
)   for   J.      7,11.  K20,  K26  add  final  j.      7,16.  D.  has  U5  for   .i ,     8,5.  K20, 

omits  final  j.  9,  12,  Koq  A^^.  9,19,  H17,  P.  add  3^^i)  ^3. 
10,1-7.  H,„  P,  have  3^i))A)  ^S  ^)^  ^^  );^0)l^  J^Jj^^)-  10,2. 
K2«  adds  J.      11,1.  K26  adds  _4ju.      11,8.  D.   )^.      11,12.  Kjo  prefixes  ). 


44  Ardfi-Vtr&f  XVI.  12.  — XVII.  5. 


