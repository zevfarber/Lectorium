# Establish — arda-wiraz-002: chapters 2–2 of Haug & West 1872

The pages are in source/pages/n<leaf>.jpg (leaf = printed page + 101). Each page has, top to bottom: the
Pahlavi text in Pahlavi type with small sentence numbers inside the lines; a rule; Haug's Roman reading of the
same sentences, numbered the same way; the manuscript variants in small type. The running head names the
chapter and sentences on the page ("Ardâ-Vîrâf IV. 12–30"); a new chapter has a centred heading "Chapter N."
in both the Pahlavi block and the Roman block.

The print numbers its chapters in Roman numerals (Chapter II., Chapter XLV.). This part starts at the heading for
chapter 2, on or just after leaf n109, and ends with the last sentence of chapter 2 (the line before the
heading for chapter 3).

You write two files and then pin them (`python3 ../run3/r3.py pin arda-wiraz arda-wiraz-002`).

## 1. source/established/arda-wiraz-002.txt — Haug's Roman reading
Read the Roman block of each page from the image (Read the page file; crop and enlarge with Pillow where a
letter is unclear). The OCR below is a help for the words only: its accents are wrong almost everywhere, so
every letter with a mark (â ê î ô û, ŏ, ḍ, sh, ch, kh) comes from the image. Copy exactly what Haug prints,
including his hyphens and his -i; words he sets in italics (not in all his manuscripts) are copied without any
mark. Leave out the variants at the foot.
Format, one sentence per line:
    # label: Chapters 2–2 · <six words or fewer saying what happens, in plain English>
    # leaves: <first leaf>-<last leaf>
    2.1<TAB>Va akhar …
    2.2<TAB>…
The label is what the reader sees in the library, so make it say what is in these chapters (for the hell
chapters: whose punishment, e.g. "Chapters 24–27 · Hell: false measures, bad rulers, the slanderer").

## 2. source/established/arda-wiraz-002.cut.json — where each sentence's Pahlavi sits
`python3 tools/sheet.py <leaf> …` writes numbered sheets to drafts/_sheets/ (one strip per printed line, L0 at
the top; the word shapes of each line boxed and numbered from the RIGHT, 0 first). Read them and write:
    {"leaves": {"109": {"lines": [6, 7], "num": {"6,0": "2.1", "7,4": "2.2"}, "drop": ["7,9"]},
                 "110": {"lines": [0, 1, 2, 3, 4, 5, 6, 7], "num": {…}, "drop": [...]}}}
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
Chapter  II. 

)f6  woo»  ^  V)*»  ^Mvo  p^-i*  )rt)(^  o»J5)  )*'Aeo»_r 


rnedammuned ,  adinani  akdmalc-hdmand  mang  al  yehabuned ,  39  vad 
lekum  Mdzdayasndn  va  li  nahichak  ramltunfed,  40  va  hat  nahichak 
val  li  yamtAn^d,  kdmak-homandylsh  vazlAnam  val  zak  jinak-i  yasha- 
riiban  va  darvandan,  41  va  denman  pStkham  drUstytsh  yedrAnara  va 
r&stylsh  yaityunam. 

42  Va  akhar,  valmanshan  Mazdayasnan  va  li  nahichak  yaityftad ; 
43  fratArn  bdr  pavan  hAmat,  va  dadigar  bar  pavan  hAkht,  va  sadigar 
bar  pavan  hAvarsht;  kola  teJafdk  nahichak  val  Viraf  yatAnd. 

Chapter  II. 

1  Va  valman  Viraf  rat  VII  akhtman  yehevund,  2  va  valmanshdn 
kold  yj/afc/jf7nan<7w  Viraf  chigunneshmanyehevAnd  hSmand;  3  afshan  dino 

I.    38,5.  D.  H,„a;A^'        39,:?.  so  always  in  Hg.       39,4—5.  H17  i>) .    41,4.  K,, 

-H^St^S^'    42,5—6.  11,7  3),    43,16.  H.  ,7   -U(^^  ;     D.  H,s,  Kjo  add   Jj*j. 

II.    1,4.  K20  om.       1,5.  K,o    ^^.         1,6.  H,8  sana.        1,7.   Kjo  adda  ^j^)A». 

1,5.-2,4.  D.  om.,  though  it  occurs  in  P.,  also  in  Hg,  H17,  H,8,  Kjj.     2,3. 

Hi7  om.       2,4.  Kjo  ^O*'      2,  5.  Hj,  zam. 


ArM-Vlraf  II.  4-14.  9 

t)Tt2)  "^-^  iiT  12  ^)^pM  s^))^r^  w  ^^  _J>^^^  ^  ^^^^ 
^<^iy  ^w»  M^  Yj^  13  ^)y^^yi  -uy  >A*eJ^Jej  wo^\  ^)y^)»  -^ 
wo  iT  o»te)  14  )-o)rc-io  i  )^)'-^  K")i^  i^^  ^Wf  i^y*  -^  -^^ 

narm  va  yesht  kard  yekavimunad.  4  Va  amatshdn  ashnud,  adinshan 
angun  girantum  mad  homand,  5  va  drayid  homaud,  va  kala  kard  ho- 
mand,  6  va  yin  hanjaman-z  Mcizdayasndnd  levin  vazlund  homandj 
7  bara  yekavimunad  homand,  va  namaz  yedrund  homand,  8  va  ye- 
malelund  aigh:    Al    vadun^d  lekum  Mazdayasnan  denman  mandavam; 

9  maman  lanman  haft  akhtman   homanem,    va  valman  khaduk  hrdd] 

10  va  kola  haft  akhtman  valman  akh  neshmanili  homanem.  11  Chi- 
gun  khanak-I  bahd  mun  VII  frasp  va  stun-I  azir  yin  hankhetundd 
yekavimmidd ,  12  m,u)i  zak  stun  bara  yansegund,  valmanshdn  fraspan 
bara  auftinand;  13  angun  lanman  haft  akhtma?i  rai  akh  denman  khaduk 
aUd,  munman  zivishn  va  yakhsenunishn ;  14  fraz  min  Yadadan 


II,  4,2.  Hig  adds  a  saJchun.  5,1.  K20  J.  6,3.  He  omits  J.  6,4.  K,o  omits 
final).  6, 6— 7.  D.  5)p3).  9,3.  H,7,K2o  y*^  y^ .  9,7.  Kjo)^. 
9,9.-10,5.  Hie  om.  10,4.  K20  om.  10,6.  so  in  K,o;  Hig  suhar,  Sans. 
hharttri;  all  others  ^O^X*  11,2.  K20  AWy  for  \.  11,  3—4.  Hj,  om. 
11,5.  K,o  ^^.  11,7.  H,8  esha  frespa.  11,11.  D.  ^))^)A».  11,12.  Kjo 
^)4j).A).  12,  1.  Hi7^p.  12,  6.  H18  adds  ;m/i{.  13,  4.  Hjs  2am.  13,  6.  so 
in  Kjo;  Hig  sfii,  Sans,  hharttri;  all  others  ^^3i,      13,9.  ^li  in  all  tut  He. 


10  Ard&-Viraf  II.  15-22. 

0%  V)**  ^))Y^ 
)  ^))i:t)  -o^  lie)  ,^0  )*'rc^^-^^-f  ■')'P  ^^)  ^)  ^-^  )  -^ 

kola  nadukih  min  valmari  aito.  15  Lekum  levin  min  zaman,  min  den- 
man  shatro-i  zivandakano  bara  val  zak-i  murdakdm  sheduned,  IG  madam 
lanman  staliambo  avi-chim  kard  yehevunM. 

17  Va  akhar,  valmanshan  Mazdayasnan ,  chigunshan  %ah  sakhun 
ashnud,  yalmanshan  haft  khvaharan  rdi  khursandili  yehabund,  18  va 
giift  aigh:  Lanman  Viraf  vad  VII  yom  tanu-drust  bara  lekum  avasp- 
drcm;  19  va  denman  shem  farukhuih  madam  denman  gabra  bara 
keti'Aned.    20  Ya  akhar,  valmanshan  ham-dadistan  yehevund  homand. 

21  Va  akhar,  valman  Viraf,  levin-i  Mazdayasnan,  yadman  pavan 
kash  vadund,  va  val  valmanshan  guft  22  aigh:  Dastobarih  att  vad 
rubdntkgdn  yezbekhunam,   va 


II.  14,7.  D.  W)Or^)*  15,12.  K,o  omits  final  ).  17,6.  K,o  ora.  17,7.  K20 
yo^,  17,12.  His,  Kjo  om.  18,4.  K^o  om.  18,7.  K20  ^0*'  1^'^^'  ^^^ 
•^Jj^idjj^;  K20  -^JJ^ifli*.  20,3.  Kj7  adds  ^)A*|^C^O' '  '^^'^-  ^-  ^' 
21,3.  K20  om.     22,3.  K20  )^-«  •     -2,5.  H17  )^^^jj. 


Ard4-Vlr4f  II.  23-30.  H 

»  ^021^  ^  V  )  -0^  ^-Hy  ^))0)  ^^r  )  -^iiT^oo^  )*oV 


khurishn  vashtamunam,  va  andarz  vadunam ;   akhar,  as  va  mang  bara 
yehabuned.     23  Dastobaran  farraud  aigh:  Ham-gunak  vadun. 

24  Ya  akhar,  valmanshan  dino  dastobarano,  yin  man-i  minavad, 
jinak-i-i  XXX  gam  pavan  zak-i  khup  vajid.  25  Va  valman  Yiraf 
ro^shman  va  tanu  bara  khalelund,  va  padmujano-i  navak  padmiikht, 
26  pavan  boi  kMsh  bara  boyinid,  pavan  tdkht-gdh-i  pasijako  vastarg 
navak  dakya  vastard.  27  Yal  gas  vastar-i  dakya  bara  yetibilnast, 
28  va  dron  yezbekhund,  va  rubdnikgdn  aiyyadinid,  va  khurishn  vash- 
tamund.  29  Ya  akhar,  valmanshan  dino  dastobaran  as  va  mang-i 
Yishtaspano  III  jam-i  zahabin  malman  kard ;  30  afshan  khaduk  jam 
pavan  humat,  va  dadigar  jam  pavan  hukht,  va  sadigar  jam  pavan 
huvarsht^  fraz   val  Yiraf 


XL  22,8.  K20  ^>*0^^'  24,9.  D.  H^  omit  \.  26,7.  so  in  all.  26,10.  Kj, 
adds  J.  28,5.  Hj7  )A»^J^j3  .  29,  12.  H,r  )0^i»S .  30,  15.  K,o  adds 
final   ).      30,17.  K20    t^). 


\2  Arda-ViiAf  II.  31-36. 

yehahimd;  31  afash  zak  as  va  mang  bara  vashtamund^  va  hushydrytsh 
vaj  bara  gufto,  va  pavan  vastarg  khelmund. 

32  Yalraanshan  dino  dastobaran  va  haft  akhtmandn,  VII  yom- 
shapano,  pavan  atash  hamishak  -  soj ,  va  hoi-vajardk,  va  nirang-i 
dinoik  avistdk  va  zand  bara  yemalelund;  33  va  nask  yezhehhund^  va 
gasan  srud,  va  pavan  tarik  pas  dasht  homand.  34  Va  valmansban 
haft  akhtmandn  pavan  ptramm-i  vastarg-i  valman  Viraf  yetibuuast 
homand,  35  va  haft  yom-shapan,  avistak  yezbekhutid.  36  Valmanshan 
haft  akhtmandn,  levatman  hamak  Mazdayasnan  dino  dastobaran,  va 
aSrpatan,  va  magopatan,  pavan  hich  khadumaJc  panakih  bara  la  shedkund. 


II.  30,19.  K20  COO-      ^^'"^'  ^"'y  ^"  ^"-      ^^'^-  ^"  ^^^^  "^3'      ^^'^*  ^^° 

ova. 

K20  omit   J.      35,1.  only  in  H17,  and  inserted  by  Dest.      35,6,  C^O^  '°  ^^^ 

but  K20.   36,3.  H18  0am.      36,15.  B.  His,  K20,  N.  add  y^. 


19.  ^20  COO*   ^^'^'  ^"'y  ^"  ^"*   "^  '    "       3'  '  ^° 

^^^y).      32,  6.  His  Sana.      32,16.  D.  H17  y^^)'     32,20-22.  H^ 
1.  33,  3.  K20  ^00«  •  ^'^'  ^'  *^'8  Sana.     34,  6.D.  H17  J)  p)^^  •   34,  7.  lis, 


ArdA-VirAf  III.  1-6.  13 


