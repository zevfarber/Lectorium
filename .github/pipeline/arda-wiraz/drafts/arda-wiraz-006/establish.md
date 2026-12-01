# Establish — arda-wiraz-006: chapters 7–10 of Haug & West 1872

The pages are in source/pages/n<leaf>.jpg (leaf = printed page + 101). Each page has, top to bottom: the
Pahlavi text in Pahlavi type with small sentence numbers inside the lines; a rule; Haug's Roman reading of the
same sentences, numbered the same way; the manuscript variants in small type. The running head names the
chapter and sentences on the page ("Ardâ-Vîrâf IV. 12–30"); a new chapter has a centred heading "Chapter N."
in both the Pahlavi block and the Roman block.

The print numbers its chapters in Roman numerals (Chapter II., Chapter XLV.). This part starts at the heading for
chapter 7, on or just after leaf n125, and ends with the last sentence of chapter 10 (the line before the
heading for chapter 11).

You write two files and then pin them (`python3 ../run3/r3.py pin arda-wiraz arda-wiraz-006`).

## 1. source/established/arda-wiraz-006.txt — Haug's Roman reading
Read the Roman block of each page from the image (Read the page file; crop and enlarge with Pillow where a
letter is unclear). The OCR below is a help for the words only: its accents are wrong almost everywhere, so
every letter with a mark (â ê î ô û, ŏ, ḍ, sh, ch, kh) comes from the image. Copy exactly what Haug prints,
including his hyphens and his -i; words he sets in italics (not in all his manuscripts) are copied without any
mark. Leave out the variants at the foot.
Format, one sentence per line:
    # label: Chapters 7–10 · <six words or fewer saying what happens, in plain English>
    # leaves: <first leaf>-<last leaf>
    7.1<TAB>Va akhar …
    7.2<TAB>…
The label is what the reader sees in the library, so make it say what is in these chapters (for the hell
chapters: whose punishment, e.g. "Chapters 24–27 · Hell: false measures, bad rulers, the slanderer").

## 2. source/established/arda-wiraz-006.cut.json — where each sentence's Pahlavi sits
`python3 tools/sheet.py <leaf> …` writes numbered sheets to drafts/_sheets/ (one strip per printed line, L0 at
the top; the word shapes of each line boxed and numbered from the RIGHT, 0 first). Read them and write:
    {"leaves": {"125": {"lines": [6, 7], "num": {"6,0": "7.1", "7,4": "7.2"}, "drop": ["7,9"]},
                 "126": {"lines": [0, 1, 2, 3, 4, 5, 6, 7], "num": {…}, "drop": [...]}}}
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
Chapter  VII. 


kano  kaiitiind;  6  va  deiiman  rubanoau,  vad  tanu-i  pushi,  dennian 
jtnak  yekaviinuud;  7  va  rabdn-i  valmanshan  anshCdudn  miinslian  kirfak 
va  vanas  rast  yeheviind.  8  Va  val  stihan  bara  yeinalelun  aigli:  Zak-i 
khvartar  kirfak  pavaii  az  va  besh  al  yakliHeminrd,  D  inaman  kola  mAiiasli 
1!T  srosho-cliaranam  kirfak  vesli  aigh  vanas,  val  valusbt;  10  miinash 
vanas  vesh,  val  dushahu ;  11  iiulii  kola  II  rast,  vad  tanu-i  pa  sin,  pavan 
dcnman  hamistakano  yekavimuud.  12  Afshdn  pddafrds  min  vardishn-i 
andarvat   sardih,  -ayuf  garmih;    afshan  avarik  patiyarak  loit. 

Chapter  VII. 

1  Va  akhar,  nakMst  gam  fraz  hankhetunam  val  star  pdyak,  pavan 
HAmat, 


YI.    6,5—0.  K, 


9,  6,  K^o  adda   fiiu 
K20  oin. 
VII.     1,6.  H.,     ^^^    ^))^^' 


H,,  H17.        9,6,  K^o  adda   final    j,      11,6—7.  K,o  ^W-^fij    ))^  '     l^^*  D.  om. 
12,  1—2.  K20  oin. 


Ardft-Vtrflf  VII.  2—9.  25 

zak  jinak  aigh  humat  pavan  mahmdnth.  2  Va  khaditunam  zak 
yashariihdti  rubano  mimshan,  chigim  star  rochanak,  roshan-i  azash 
hamdi  vakhshtd;  3  afslian  gas  va  yetibunast  azir  roshan,  va  burzak 
va  pur-gadman  yehevund. 

4  Afam  pursid  min  Srosh-yasharlibo,  va  Ataro  yedato,  aigh: 
Denman  jmak  kaddm?  va  denman  anshuta  kadam  homand? 

r»  Afshan  guft  Siosh-yasliarubo,  va  Ataro  yedato,  6  aigli:  Denman 
jinak  star  payak;  va  valmanshan  ruhdnodn  homand  7  munslian,  pavan 
stih,  yesht  la  kard,  va  gasan  la  srud,  va  khvetuk-das  lakarto;  8  afshan 
khuddyih  va  dahyupatih  va  sardarih  la  kard  yekavimuncd.  9  Pavan 
avarik  ku'fak  yasharubo  yehevund  yekavimund. 


VII.  1,  16.  H,t  om.  1,  17.  D.  j^^_^^.^.  2,2.  E,,  ^^yo  ^))f^M ,  2,3. 
K,o  adds  J.  2,4.  Koo  adds  final  ).  2,8.  Kjo  adds  J.  2,12.  K20  5-*J»*' • 
2,  13.  D.  His  Cf)(^il)  •  3,5.  should  be  read  avtr,  if  roshan  be  taken  as  an 
ndj.  4,11.  D.  >>(J^.  K,  8.  Hw  ^^Ip  •  7,14.  K,o  omits  final  ),  8,2, 
D.  11,7,  K,o  J^iJ^^.     8,  8.  K20  adds  final   ).       8,0.  H,,  liiis  c^    lor    rC^. 


4 


26  Arda-VIraf  VIII.  1-7. 

Chapter  VIII. 

)  ^)^  -«i  ^005  -ujtD  m  >*ooii^  >*>|>^P  )*oo?^i  T0»  )  ^-o^e) 


Chapter  VIII. 

1  ^mai  dadigar  gam  fraz  hankhetunam  mah  payak  vol  Hukht, 
zak  jinak  aigli  hukht  mahmanili ;  2  va  khaditunam  zak-i  raba  hanja- 
mano-i  yasharubdn. 

3  Afam  pursid  min  Srosh-yasliarubo,  va  Ataro  yedato,  aigh :  Den- 
man  jinak  kadam  ?  va  valmanshan  rubanoan  mim  homand  ? 

4  Yemaleluncd  Srosh-yasharubo,  va  Ataro  yedato,  5  aigh:  Den- 
man  jinak  mah  payak;  va  denman  valmanshan  ruhdnodn  munshan, 
pavan  stih^  yesht  la  kard,  va  gasan  la  srud,  va  khvetuk-das  la  varzid; 
G  va  pavan  avarik  kirfak  val  latamman  mad  yekavimund;  7  afshdn 
roshanih  val  roshamh-i  mah  humanak. 


VIII.  1,  1.  Hi^adds  ))^,  1,5.1117  1)  ^\^Yi  ^))^^.  1,8.  H,7  ))^ . 
1,13.  Hi7  adds  ))^ .  2,2.  H,t  ^,^)A>  ^MfO)-"'  '^>^-  ^-  ^"^^^  )Y^^ ' 
2,6.  KoQ  )l|^^^«  ■*)  !•  Hi8,  Kog  oinit  nine  sentences,  from  this  to  IX.  5,  16. 
6,  7.  D.  om.  5,  9.  K20  om.  5, 12.  H17  ^fQ)  .  6,  1.  Hn,  Kao  om,  7, 1. 
D,  prefixes    );    Hj  prefixes  J* 


Ard4-Viraf  IX.  1~7.  27 

Chapter  IX. 


Chapter  IX. 

1  Amat  sadigar  gam  fraz  hankhetunam  pavan  Huvarsht,  tamman 
aigh  huvarsht  pavan  mahmanih,  val  tamman  rasidom,  2  R6shan-i 
balistan  balist  karitund;  3  va  khadttimam  zak-i  yasharuhdno  pavan 
gas  va  vastarg-i  sarm-kard;  4  va  anshutd  yehevund  homand,  munshan 
roshani  val  roshanih  khurshcd  Mmanak  yehevund. 

5  Afam  pursid  min  Srosh-yasliarubo,  va  Ataro  yedato,  aigh: 
Denman  kadam  jinak?  va  valmanshan  rubanoan  mun  homand? 

6  Yemaleluned  Srosh-yasharubo,  va  Ataro  yedato,  7  aigh:  Denman 
khurshed 


IX.  1,  5.  Hfi,  K20  7J))^)A»;  Hi7  ^^ya  ^M^>*>«  1,  7.  K20  adds  final  ). 
3, 1,  D.  om.  3,  2.  Hn  ^j^yi)  ^^^fQ)-**  •  3,  4.  K20  omits  final  ) ,  and  adds 
jAJiy  .  3,8.  J  only  in  D.  H17.  3,9.  K20  )yX>  .  4,2.  so  in  all,  but  Dest, 
suggests  ^)^U).  4,6,8.  so  in  all,  but  the  text  would  be  better  if  these 
two  words  changed  places.  4,  9.  He  Cf^-V)'*'^)^} .  7,  2.  i).  adds  4il)^  • 
7,3.   Hs,    K,,    ^^ii)yo. 


28  Ard&.Viraf  IX,  8.-X.  5. 

Chapter  X. 

)  y^y  1^5^^)  )*oo^)  ^M^oo  ^^^6  %  K"o»  '  -«o^^^ 

payak  ait;   va   valmanshan  rubanoan  homand   8  munshdn^  pavan  stib, 
/iM-pSdakhshahih  va  dahyupatih  va  sardarih  hard. 

Chapter  X. 

1  CJiahdrum  gam  fraz  hankhetunam  val  zak-i  roshan-i  Garodman 
haniak  khvarib ;  2  afman  val  padirak  ydtund  valmanshan  vadardakdm 
rubdn^  va  driid  pursend,  va  afrino  vaduiid,  3  va  denman  yemalelund 
afgh:  Cbigun  lak  yasharubo  bara  mad  homanih  ?  4  min  zak-i  sej- 
homand  va  kabed-awa/??;/^  ahvan,  madam  val  denman-i  asej  ahvan-i 
apatiyarak  yatund  homanih.  5  Va  anosh  vashtamun,  maman  der-zu- 
manyish  latamman  rdmishn  khadttuned. 


IX.  8, 1.  K20  adds  final  ),    8,  4.  D.  K.o  have  ^y^)  for  yi» ,    8,  9.  K20  adds  final  ) . 

X,  1,  1.  K20  prefixes  )  .     1,4.  Rij  ^^yo    ^))^^  .      2,  4-6.  the  original  MS. 
must  have  been  almost  illegible  here;   Hjg,  K26  read  as  in  the  text;   D.  has 

omits  I^^T^)  and  leaves  a  blank  space  for  words  7—9;  K20  has  only 
)yA)A^^^3^  .  2,  7—9.  Hi7  cm.  3,  10.  K^o  -^fiyi  •  ^-  6-  K.o  adds  J  . 
4, 15.  K,o  -iU^yt .      5,  7.  K20  adds  final  ).      5,  8.  H,7y))Jt2)-»*  • 


Ardd-Vir&f  X,  6  —  12.  29 

M^  -"-^rr  j-'o^^tv  ^))^oo  5^^a  -^-^  ^  -^-v  f  <i 
,ffe)J  tin  i^   -fr^)^  ^e)!*  t  -^tT^^  ^)P^^  ,^-»i  ^  -^-^  )  « 

0*0  ^))9e>j»*'  ^  •!») 


6  Va  akhar  min  zak,  padirak  ydtund  atash-i  Auharmazd  Ataro 
yedato;  val  li  namaz-/  yedrund,  7  afash  guft  aigli:  Drust  lipamman 
lak  Arda  Yiraf-i  khavid  chiba-i  Mazdayasnan  petkhambar. 

8  Va  akhar,  li  nasadman  yedrund  homanam,  va  guft  homanam 
9  aigh:  Lipamman  lak,  Ataro  yedato,  mlin  pavan  stih^  hamak  chihd 
va  boi-i  haft  salak  madam  val  lak  hankhetunad,  10  afam  khavid  chiba 
karituned. 

11  Va  akhar,  yemaleluned  atash-i  Auharmazd  Ataro  yedato  13 
aigh:  Bara  yatun,  vad  val  lak  frdz  numdyam  zak  var-i  av-i  chiba-i 
khavid  mun  madam  val  li  hankhetund. 


X.  6,  6,  K20  ^i^.  6,  13.  D.  He,  K.g  have  J ,  and  K20  has  |  ,  for  \  5  H,7 
omits  it.  7,5.  H,8  del  =  ^t}'  8,4.  K,o  0»-f )  •  8- 6.  D.  lie,  K^o,  Kjp 
^,^^.     8,9.  IIe,K,o^,^^.     9,2.H,8  0m-^^.     9,8.H,,  ^y^; 

K20  -Myfti)'    ^'  ^^-  -^^^0  ^^'^^  rff^^*      ^^'^"  ^^^  ^"*  ^"  ^^'^  ^'     ^^>  '^-  ^-° 
om.      12,8.  D.  K,o,  K,6   K5^-f).      12,  9-10.  D.  K  0   J)  Ji-S^. 


30  Ard^-VtrafX.  13.^X1.  3. 

)  14  ^)e35  j-o-^  ^\(^  •'^  ^1^1  )  ^)r^  <i>»ie)_j3^rc  1  13 

Chapter  Xr. 

^^>^3)^  )  ^^  1  ^-f)^  Me)  ^))a)  o»)e)  ,40  J  -^-^-^  -^^  2  ^)5 

13  Va  jinak-I  fraz  yedrund,  va  numud  var-i  vazurg  mayd-i 
kapud,  14  va  guft:  Denman  zak  av  ait  mun  zak  chiba  bara  tajid-i 
lak  madam  val  li  hankhetimad. 


