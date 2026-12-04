# Establish — arda-wiraz-015: chapters 39–44 of Haug & West 1872

The pages are in source/pages/n<leaf>.jpg (leaf = printed page + 101). Each page has, top to bottom: the
Pahlavi text in Pahlavi type with small sentence numbers inside the lines; a rule; Haug's Roman reading of the
same sentences, numbered the same way; the manuscript variants in small type. The running head names the
chapter and sentences on the page ("Ardâ-Vîrâf IV. 12–30"); a new chapter has a centred heading "Chapter N."
in both the Pahlavi block and the Roman block.

The print numbers its chapters in Roman numerals (Chapter II., Chapter XLV.). This part starts at the heading for
chapter 39, on or just after leaf n170, and ends with the last sentence of chapter 44 (the line before the
heading for chapter 45).

You write two files and then pin them (`python3 ../run3/r3.py pin arda-wiraz arda-wiraz-015`).

## 1. source/established/arda-wiraz-015.txt — Haug's Roman reading
Read the Roman block of each page from the image (Read the page file; crop and enlarge with Pillow where a
letter is unclear). The OCR below is a help for the words only: its accents are wrong almost everywhere, so
every letter with a mark (â ê î ô û, ŏ, ḍ, sh, ch, kh) comes from the image. Copy exactly what Haug prints,
including his hyphens and his -i; words he sets in italics (not in all his manuscripts) are copied without any
mark. Leave out the variants at the foot.
Format, one sentence per line:
    # label: Chapters 39–44 · <six words or fewer saying what happens, in plain English>
    # leaves: <first leaf>-<last leaf>
    39.1<TAB>Va akhar …
    39.2<TAB>…
The label is what the reader sees in the library, so make it say what is in these chapters (for the hell
chapters: whose punishment, e.g. "Chapters 24–27 · Hell: false measures, bad rulers, the slanderer").

## 2. source/established/arda-wiraz-015.cut.json — where each sentence's Pahlavi sits
`python3 tools/sheet.py <leaf> …` writes numbered sheets to drafts/_sheets/ (one strip per printed line, L0 at
the top; the word shapes of each line boxed and numbered from the RIGHT, 0 first). Read them and write:
    {"leaves": {"170": {"lines": [6, 7], "num": {"6,0": "39.1", "7,4": "39.2"}, "drop": ["7,9"]},
                 "171": {"lines": [0, 1, 2, 3, 4, 5, 6, 7], "num": {…}, "drop": [...]}}}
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
Chapter  XXXIX. 

0*0  \ry  ii^  -'^-^  1^)*  ViL  ^^))ej  -fo*  3 
^»  -^v  T^^*  tin  ^  'W^  »)vey  )  j)v-*oooP-»^  so))),^  4 
^V-^  ^-^  )  Y^Y^^  •>^-^!^  -^ro)  Me)  ->o)!^  -jM)>  ^)y^ 

4  Yemaleluned  Srosh-yashartibo,  va  Ataro  yedato,  5  aigh:  Den- 
man  ruban-i  valman  darvand  gahrd  munash,  pavan  stih,  hikhar  va 
nasal  val  maya  va  atash  va  tanu-i  nafshman  va  zakich-i  anshutaan 
yedrund;  6  va  hamvar  khaduk-bar  va  riman  yehevund;  7  afash  pavan 
pishak  la  khalelunast. 

Chapter  XXXIX. 

1  Afam  khaditund  ruban-i  gabra-I  2  mun  post  va  bisraya-i  mar- 
dumdno  hamai  vashtamund. 

3  Afam  pursid  aigh:  Denman  zak-i  mun  rubdno? 

4  Yemaleluned 'Srosh-yasharubo,  va  Ataro  yedato,  5  aigh:  Den- 
man ruban-i  valman  darvand  gabra  munash,  pavan  stih,  mozd-i  mozdo- 
burdn^   va  bahar-i  baharvaran, 


XXXVIII.  5,6.  Hi7  om.;    K^o   ^^.      5,18.  He  omits  J.      7,2-3.  His   Sans.  7/at 
harasnuma;  Dest.  suggests  A^id^    )J^,   but  no  alteration  seems  necessary, 

XXXIX.  1,2.  K20    ^^.       2,5.  Kjo,  K..  omit  final    ).       2,7.  D.  has    ^    for    ^. 
3,7.  K20,  K26  omit  final   ^.      5,3.  K20  omits   J.      5,11.  K^q  adds  final  ^. 


70  Arda-Viraf  XXXIX.  6.  — XL.  7. 

Chapter  XL. 

a>  ^oo-<3  ^oote)  ^  e))5  -^-^  ^^"^^  i  ^e)t  (jj  -x^^)*  3  ^j^^  uij^ 
0%  ^)^  -o^n  ;ff  M^  ^)*  tiHL  ^^))^  ^^  ^ 

^  ^r05o»  '>-i5i^  )  ttD^>*»  )  V  -"TtD  ))e)  -oiiT  -^  ^)P^ 
-o^jej^e)  55^  )^^^  )y)^  j^y  i)^  -X)o»  7  ^6)^35  )*0'^n>)*' 

0%  ^)y^^  -*"^ 


lakhvar  vakhdund ;  6  vci  kevan  riiban  giran  padafras  avayad  yedruntano. 

Chapter  XL. 

1  Afam  khaditund  ruban-i  gabra-I  2  munash  kof-I  pavan  posht 
hamai  kashid ;  3  afash  yin  vafar  va  sarmdk,  zak  kof  madam  posht  dasht. 

4  Afam  piirsid  aigh :  Denman  tanu  maman  vanas  kard  ? 

5  Yemaleluned  Srosh-yasharubo ,  va  Ataro  yedato,  6  atgh:  Den- 
man ruban-i  valman  darvand  gabra  miinash,  pavan  stih,  zur  va  anast 
va  milaya-i  avi-sdd  madam  aiishutddn  kabed  guft;  7  afash  kevan  ru- 
ban  angun  giran  pazd  padafras  hamai  yedruned. 


XXXIX.  6,  1.  D.  om. 

XL.    1,  2.  Kjo    ^^.        3,  5.  Koo  has    Oil    for     AJi  .        6,  16.  H,7    i>)  .         6,  17.  D. 


ArdA-Vtraf  XLI.  1-8.  71 


Chapter  XLI. 

6%  ^)6)^  -^^  ^^)^  )  ^rc  tie)  mooo  )  3  ^^  n^ji^^^ooi 
)y)A»  l)^P  )t^  ^)5  -o^n  ;ff  ))^  ^y  tit  ^^M^  -^^  ^ 

0%  V^  ^n^oo  iP^j  ^)P^ 


Chapter  XLI. 

1  Afam  khaditilnd  ruban-i  gabra-I  2  mun  guh  va  nasdi  va 
rimanih  vashtamuntano  2/e/<a6w«(Z;  3  va  shedaan  pavan  sang  va  karddm 
hamdt  kufand. 

4  Afam  pursid  aigli:  Denman  tanu  maman  vanas  kard,  mun  rii- 
bano  angun  giran  padafras  yedrilned  ? 

5  Yeraaleluned  Srosh-yasharubo ,  va  Ataro  yedato,  6  aigh:  Den- 
man rftban-i  valman  darvand  mardum,  mun  val  garmavak-i  kabed 
vazlund  homand,  7  afshdn  hikhar  va  nasai  val  maya  va  atash  va 
zamik  yedrund;  8  va  yasharubo  yin  vazlund,  va  darvand  birun  yatund 
homand. 


XLI.  1, 1,  B.  Hi7  omit  this  chapter.  2,  3—4.  D.  He  om.  2,  8.  D.  has  •*  for  ^  , 
3,1.  all  om,  3,4.  ijj^  in  all  here,  but  elsewhere  SrfJ  8  times.  3,5—6' 
His  om. ;  K20  PH)  altered  to  pl^A)  J  see  LII.  2,  and  compare  Heb.  QTlp- 
3,7.  K20   adds    ^j^  ,  6,7.  Hib  pa  —    ))^*  7,1.  His  vash  =  •JVjQy* 

7,  10.  K20    AitJ  here  and   twice  elsewhere,    out  of  7  occurrences  of  the  word. 


72  Arda-VtrM  XLII.  l.-XLIII.  2. 

Chapter  XLII. 

o°o  V)**  ^m^  ^^^  ^r  tat  ^^))^  ^^  ^ 

Chapter  XLIII. 

Chapter  XLII. 

1  Afam  khaditund  ruban-i  mardum  aechand  2  mun  girymand,  va 
baramvand  kdld  lianiai  vadund. 

3  Afam  pursid  aigh :  Denman  kadam  mardum  homand. 

4  Yemaleluned  Srosh-yasharubo,  va  Ataro  yedato,  5  aigh:  Den- 
man rubdn-i  valmanshan  homand,  munshdn  abidar  yin  amidar  kard; 
6  va  amat  bara  zad  homand,  abidar  madam  la  padtraft]  7  va  kevan 
garzishn  min  abidar  hamai  vadund. 

Chapter  XLIII. 

1  Afam  khaditund  ruban-i  gabrd-I  2  mAn  aperenayik  aechand  yin 
ragelman 


XLII.    1,1.  B.  omits  this  chapter.      1,4.  H17,  K20  add        y      2,5.  D.  H,7  auJjJA. 

3,  6.  K.,0    adds    yo  ,       5,  3.  K20  adds   ^)p5   ■'t^J  •      5,  6.  H17,  K20  om.      5,6. 

—6,9.  His  Sans,  i/e  jandkdt  janinydh  anayoh  prasutd  jdtdh  santi,  yaih 

pifurupari  na  pratyakarot.     6, 2.  Hi 7  om. 
XLIII.  1,4.  D.   J^)^^. 


Ania-Viiaf  Xl.III.  3.  — XLIV.  3.  73 

)^^  £3^  )^  ^)^  -0^)1  /ff  ))^  ^y  v^  ^^m  W  4 

o**©  ^)y^^^  -^  ,^e))  j^-^cro*  -"ro)  ))e)  -xjti^  -^  ^)v^ 
Chapter  XLIV. 


aupast,  va  liamai  kcVci  kavCy,  3  va  shedaan,  cliigiiii  kalba  liumanak,  yiii 
liamai  neflund  va  hamdt  sedkund. 

4  Afam  piirsid  aigli:  Denman  tanii  mamaii  vanas  hard ^  muii 
riiban  anguu  girdn  p^dafras  yedrCnied  ? 

5  Yemaleluned  Srosh-yasharubo,  va  Ataro  yedato,  6  aigh:  Den- 
man ruban-i  vahnan  darvand  gabra  munash,  pavcm  stih  ^  aperenayik-i 
nafshman  la  niekadlund. 

Chapter  XLIV. 

i  Afam  khaditund  ruban-i  neshman-I  2  mun,  pavan  pcstdn-i  nafsh- 
man,  kof-i  hamai  khcfrund;  3  afash  madam  sar  sang-l-i  asyav,  rasat 
liumanak,  liamai  ddsht. 


XLIII.  2,  9.  Koo  ^yO) .       3,  10.  K:,^  )j^    ^jio, .       4,  8.  K,o  adds  final   | .     4, 12.  Kos 

adds  final    1.        6,8—9.  only  in  K^q. 
XLIV.  2,3.  K20   omits  medial    i,      2,5.  Koq   omits     \.       2,7.  D.  Ho,  K17  ^)p.5^  ; 

K,o  lias  5   for    ^  .       3,  9.  4,  2.  K,o   adds  fijial   )  . 

10 


74  Arda-Viraf  XLTV.  4.— XLV.  6, 

)yyi  n^y  )^  ^)^  *o^))  rff  ))^  ^r  ^  ^^m  w  4 

■^^  )  ^)3  -^^^  ^  ^^)  ,-^6))  J^^i^  -"ttD  ne)  -^iiT  ,^^1 

