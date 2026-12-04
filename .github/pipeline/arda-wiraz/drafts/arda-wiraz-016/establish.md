# Establish — arda-wiraz-016: chapters 45–50 of Haug & West 1872

The pages are in source/pages/n<leaf>.jpg (leaf = printed page + 101). Each page has, top to bottom: the
Pahlavi text in Pahlavi type with small sentence numbers inside the lines; a rule; Haug's Roman reading of the
same sentences, numbered the same way; the manuscript variants in small type. The running head names the
chapter and sentences on the page ("Ardâ-Vîrâf IV. 12–30"); a new chapter has a centred heading "Chapter N."
in both the Pahlavi block and the Roman block.

The print numbers its chapters in Roman numerals (Chapter II., Chapter XLV.). This part starts at the heading for
chapter 45, on or just after leaf n175, and ends with the last sentence of chapter 50 (the line before the
heading for chapter 51).

You write two files and then pin them (`python3 ../run3/r3.py pin arda-wiraz arda-wiraz-016`).

## 1. source/established/arda-wiraz-016.txt — Haug's Roman reading
Read the Roman block of each page from the image (Read the page file; crop and enlarge with Pillow where a
letter is unclear). The OCR below is a help for the words only: its accents are wrong almost everywhere, so
every letter with a mark (â ê î ô û, ŏ, ḍ, sh, ch, kh) comes from the image. Copy exactly what Haug prints,
including his hyphens and his -i; words he sets in italics (not in all his manuscripts) are copied without any
mark. Leave out the variants at the foot.
Format, one sentence per line:
    # label: Chapters 45–50 · <six words or fewer saying what happens, in plain English>
    # leaves: <first leaf>-<last leaf>
    45.1<TAB>Va akhar …
    45.2<TAB>…
The label is what the reader sees in the library, so make it say what is in these chapters (for the hell
chapters: whose punishment, e.g. "Chapters 24–27 · Hell: false measures, bad rulers, the slanderer").

## 2. source/established/arda-wiraz-016.cut.json — where each sentence's Pahlavi sits
`python3 tools/sheet.py <leaf> …` writes numbered sheets to drafts/_sheets/ (one strip per printed line, L0 at
the top; the word shapes of each line boxed and numbered from the RIGHT, 0 first). Read them and write:
    {"leaves": {"175": {"lines": [6, 7], "num": {"6,0": "45.1", "7,4": "45.2"}, "drop": ["7,9"]},
                 "176": {"lines": [0, 1, 2, 3, 4, 5, 6, 7], "num": {…}, "drop": [...]}}}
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
Chapter  XLV. 

6%  ^)5  -o^n  ;ff  M^  i^)*  tiil  ^^))^  ^^   3 

4  Afam  piirstd  aigh:  Denman  tanu  maman  vanas  kard,  mun  ru- 
bdno  angun  giran  padafras  yedruned  ? 

5  Yemalelimed  Srosli-yasharubo,  va  Ataro  yedato,  G  aigh:  Den- 
man ruban-i  yalman  darvaud  nesliinan  mlinash,  pavan  stih,  kudak-i 
nafshman  nasai  va  tapah  kard  va  bara  ramttCmd. 

Chapter  XLV. 

1  Afam  khaditund  riiban-i  gabra-I  2  munash  kirra  hamak  andam 
liamai  jald. 

3  Afam  pilrskl  aigh:  Denman  tanii  maman  vanas  kard^ 

4  Yemalelimed  Srush-yasbarubo,  va  Ataro  yedato,  5  aigh:  Den- 
man ruban-i  valman  darvand  gabra  munash^  pavan  stih,  zilr-rjukasth 
kard;  G  va  khvastak  min  shapiran  dvord^  va  val  saritaran  ychabund. 

XLIV.  4,  10.  K20  omits  final  ) .      6, 16.  Koq  om.       6, 18.  D,  has    ^  for  ^ . 
XLV.    2,  6.  H18  jiid^  Sans.  vihhindanU.      3,  2,  8,  Koq  adds  final  ) .     5,  7.  D.  -Vj^  h**. 
5,  10,  D.  j^^iipfS".      6,  5.  H«  adds  final   ^ .      6,  9.  K20  adds  final    ) . 


Arda-Yiraf  XLVI.  1.  — XLVII.  2.  75 

Chapter  XLVI. 

0%  ^)5  H3^))  /ff  ))^  1^)*  t^  ^^m  .■fo»  3 

)  '  ^))^-oo  h«,^)^^  ^)ej  ,^6)}  -^^  6  (^o^c^)*  mo^^  -^-fy^^ 
6*0  ^)))^  ^^e)»  wo)^^  m  ^^^Ky  ,-^ej)^ 
Chapter  XLVII. 

Chapter  XLVI. 

1  Afam  khadUimcl  ruban-i  gabrd-I  2  miin  mast6rg-^■  aiisliutaan 
pavan  yadman  dared,  va  mazg  hamai  vashtamuned. 

3  Afam  piirsid  aigli:  Denman  tanii  maman  vanas  kard? 

4  Yemalelimed  Srosh-yasliarubo,  va  Ataro  yedato,  5  aigh:  Den- 
man ruban-i  valman  darvand  gabra  munash,  pavau  stih,  khvastak  la 
min  fruranth^  bara  min  mandavam-2  khadihan  duzdid;  (1  afash  hcnaf- 
shman  pavan  dushmanan  shedkund,  7  va  henafshman  khadii-tak  pa- 
van  dushahu  avayad  ychevund. 

Chapter  XLVII. 
1  Afam  khaditimd  kabed  mardum  2  mimslian   rocshnum  va  resh 
austurdak, 


XLVI.    1,2.  D.  ^5.        1,4.  K20         N^-f.       2,2.  all  omit  J.      5,7.  D.   -J^J^p*. 

5,13.  K.o    J(^)))Ji>3^.        5,16.  J  only  in  D.       6,2.  7,2.  D.  omits   i.       7,1. 

Koo  puts  this    )  after  7,2.       7,7.  D.  He  have   c^   for   ^. 
XLVII.  1,4.  H18  adds    yo.      2,2.  3ii  in  all  but  D.      2,5.  Iuq  5^)f^^. 


76  Ar(la-Vinif  XLVII.  3.  — Xf.VIII.  2. 

Chapter  XL VIII. 

va  giinak   zard,  va   bamak  tanii  pudak,   va   khrafstar  hamdt   sdtiind. 

3  Afam  pursid  aigli :  Dcnman  mini  kadam  homand  ? 

4  Yemaleluned  Srosh-yaslianibo,  va  Ataro  yedato,  5  aigli:  Den- 
man  rnban-i  valmausban  marddmCm  miinsban,  pavan  stib,  yasbarmok-i 
friftar  yebevund  homand;  G  va  anshutddn  bamai  marencbinid,  va  mill 
dad-i  shaptrth  bara  val  dad-i  saritarib  yaityund;  7  va  kabed  kesb  va 
giravishn-i  ardrund  yin  gtdian  rtlbak  kavd. 

Chapter  XL VIII. 

1  Afam  kbaditiind  ruban-i  gabra-I  2  mtmash  shcdddn  ^  chigiin 
kalba 


XI; VII.  2,14.  He,  K,6  JjJtJ)^^-"  5  ^^-o  ^^ds  yo ,  2,15.  K.q  ))^  ^"^  •  -' ^*^' 
r>.  lias  ^  tor  ^,  3,4,  D.  om. ;  Hg  adds  ^)^  '-O-''))  rf^  M^»  ''^"*' 
strikes  out  tliis  addition.  5,5.  D.  H,,,  Kog  omit  wo.  tJ,  2.  W-^)C|y-^  i"  all 
but  K,o.  <!,  5-6.  11, R,  K,6  ^W.  U,  8.  B.  has  ^  for  ^.  7,1.  Koo  om. 
7,  6.  K20  omits  final    | .     7,9.  Hg  adds   I . 

XLVIII.  2,1.  Ko    )f.       2,2.  I).    OQOO- 


Ai'fU-Yiraf  XLYIII.  3.-XLIX.  3.  77 

^^j^jAyP    ^^   ^)^    ^i>)l    ^    t)^    i^K   tit    ^^>)^   -^^    ^ 

Chapter  XLIX. 


huinanak,  hamdt  sedkund.  3  Yalman  gabra  laklima  val  haTbddn  yelia- 
buued,  va  la  vaslitamiiud ;  4  va  var,  ragelman,  asJikdmbo  va  ran-i  zak 
gabra  haraM  vashtamuud. 

5  Afam  pursid  aigh:  Denmaii  tanu  maman  vanas  kard,  man  riibau 
angun  giran  padafras  yedrimed? 

G  Yemaleliine.d  Srosh-yasharubo,  va  Ataro  yedato,  7  aigb:  Dcn- 
man  ruban-i  valman  darvand  mardum  miinasb,  pavan  still,  kalba-if  sba- 
panan  va  manpanan  kburishii  lakbvar  dasbt,  khaduf  zad  va  zektelund. 

Chapter  XLIX. 

1  Afam  khaditund  ruban-i  gabra-I  chand  2  niunshan  guh  va  hik- 
bar  va  nasai  va  rimanib-i  mardiiman  hamai  jald ;  3  va  shedaan  sang 
kbefrund,   va 


A 


XL  VIII.  2,6.  D.  Ho  om.  2,  7.  B.  .3))a.(^  .  8,  5.  K,o  ^^^  .  4,  4.  K20  has  J^  , 
and  K26  3,  for  final  ^.  5,9.  D.  t^m.  7,  9.  D.  J(^ytD*  "'  '''■  ''^^  ^'"'^  "^  • 
7,  17.  Tchad  substituted  for  ay, 

XLIX.  2,8.   all  omit    j.      2,11.  l\i%  JHcl,  Sans,  vilhlnua. 


78  Arda-Viraf  XLIX.  4.— L.  2. 

^y)^  >^^  )^  ^)5  ^>*)i  ;ff  n^  ^Y  va  so^))^  -^^  ^ 
Chapter  L. 

min   akhar   hamai  andakht^    4   tjad   azslian  kof-I  pavan  posht  hamai 
kashid,  va  kashidano  la  tubdnast. 

5  Afam  piirsid  aigh:  Denman  tanii  maman  vaiias  kard,  muu  riiban 
angiin  giran  padafras  yedruned  ? 

6  Yemaleluned  Srosh-yashambo ,  va  Ataro  yedato,  7  aigh:  Don- 
man  ruban-i  valmanshun  darvandan  mimshan,  pavan  stih,  zamik  tard- 
zmid,  va  kad^ja  tarazinid;  8  va  kabed  mardura  avi-bun  va  avi-bar 
hard,  va  val  nhjdz  va  daregushili  mad  homand;  9  va  kharaj-i  giran 
hamai  avayast  yehabuntano. 

Chapter  L. 
1  Afam  hhaditurul  ruban-i  gabrii-I  2  man  kof-I,  pavan  angust  va 


XIJX.  3,9.-4,1.  -ijrOO^**  ^°  ^^^'  which  is  a  rare  form  for  ^lA^J  COO)**'  ^^*' 
may  possibly  be  correct.  4,8.  Koq  om.  4,11.  D.  He,  K^e  add  ^j.  7,  4.  K20 
omits  ^•(_)0*  '^A^-  K20  has  3ji  for  ^j  llig  Sans.  j;<^i/«.  8,  7.  K^o  adds 
final  y  8,10.  perhaps  mslvp,  Pars.  v..>^Xm.j,  ^.-yA J  ;  He  adds  the  gloss 
is,.^jL.g.j  ;  11)8  transliterates  it,  in  Sans.,  by  ncih'icha.  8,  11.  K20  om. 
L.     1,2.  K,o,  K06   ^5.    -2,1.  D.    ^. 


Ar(1a-VIraf  L.  3  —LI.  3.  79 

0°o    ^)5     -0^)'     rff    ^^^    1^)*     tin     ^-^^^^     -^^i*    ^ 

Md)  )  ^)e)^  i>«oo^^  j^),^)  ■>h«^^  -"ro)  ))e)  -^)t^  -jMy  ^)P^ 

