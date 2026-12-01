# Establish — arda-wiraz-007: chapters 11–12 of Haug & West 1872

The pages are in source/pages/n<leaf>.jpg (leaf = printed page + 101). Each page has, top to bottom: the
Pahlavi text in Pahlavi type with small sentence numbers inside the lines; a rule; Haug's Roman reading of the
same sentences, numbered the same way; the manuscript variants in small type. The running head names the
chapter and sentences on the page ("Ardâ-Vîrâf IV. 12–30"); a new chapter has a centred heading "Chapter N."
in both the Pahlavi block and the Roman block.

The print numbers its chapters in Roman numerals (Chapter II., Chapter XLV.). This part starts at the heading for
chapter 11, on or just after leaf n131, and ends with the last sentence of chapter 12 (the line before the
heading for chapter 13).

You write two files and then pin them (`python3 ../run3/r3.py pin arda-wiraz arda-wiraz-007`).

## 1. source/established/arda-wiraz-007.txt — Haug's Roman reading
Read the Roman block of each page from the image (Read the page file; crop and enlarge with Pillow where a
letter is unclear). The OCR below is a help for the words only: its accents are wrong almost everywhere, so
every letter with a mark (â ê î ô û, ŏ, ḍ, sh, ch, kh) comes from the image. Copy exactly what Haug prints,
including his hyphens and his -i; words he sets in italics (not in all his manuscripts) are copied without any
mark. Leave out the variants at the foot.
Format, one sentence per line:
    # label: Chapters 11–12 · <six words or fewer saying what happens, in plain English>
    # leaves: <first leaf>-<last leaf>
    11.1<TAB>Va akhar …
    11.2<TAB>…
The label is what the reader sees in the library, so make it say what is in these chapters (for the hell
chapters: whose punishment, e.g. "Chapters 24–27 · Hell: false measures, bad rulers, the slanderer").

## 2. source/established/arda-wiraz-007.cut.json — where each sentence's Pahlavi sits
`python3 tools/sheet.py <leaf> …` writes numbered sheets to drafts/_sheets/ (one strip per printed line, L0 at
the top; the word shapes of each line boxed and numbered from the RIGHT, 0 first). Read them and write:
    {"leaves": {"131": {"lines": [6, 7], "num": {"6,0": "11.1", "7,4": "11.2"}, "drop": ["7,9"]},
                 "132": {"lines": [0, 1, 2, 3, 4, 5, 6, 7], "num": {…}, "drop": [...]}}}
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
Chapter  XI. 

1  Ya  akhar,  laid  yekavimunad  Vohuman  ameshospend  min  gas-i 
zarino-kard;  2  afash  zak-i  li  yadman  fraz  vakhdund;  pavan  humat  va 
hiikht  va  huvarshtj  val  miyan  yedrund-i  A.uharmazd,  va  ameshospendan, 
va  avarik  yashamban,  3  va  fravyashar-i  Zaratuhasht-i  Spitaman,  va 
Kai-Yishtasp ,  va  Jamasp,  va  Isadvdstar-i  Zaratuhashtdn,  va  avdrik 
dino  burdarano  va  dino  peshupdydn 


X.     13,  7, 9.  Hs,  K20,  K26  have        \  for  J .      13,  8.  He,  H17,  K-e  ^J(0) .     13,  9.  all 

but  K20  have   Q)»  for   ^^^ 
XI.    1,  3.  K20  om.       1,  6.  K20   y>0)eJ-^)*OJ*'  •       2,  12,  Koq  adds  final   ),       3,  3,  K20 
■'l^OOlit)-^-      3,10.  D.    j3yQ)i*))rQ)^  7      He,   K20,    K.o.    '^f^^)^^))  ' 

3,11.   final    M)   only  in  K^o-       3,  13.  Hig,  K26  om.      3,  16.  Hig  omits  from  this 
to  7,  6.       3, 18.  K  0    ><0^'**ej^^d  • 


Arda-Vtraf  XI.  4  — 11.  31 

*        *        *        *        *      _fy  ^y'^  >  ^ 

[A  lacuna  exists  here,  in  all  the  old  MSS.,  owing  probably  to  the  loss  of 
a  folio  in  the  original  copy,  whence  they  were  all  derived.  He  leaves  a  blank 
space  of  21  lines  =  17  lines  of  this  printed  text;  Kjo  leaves  no  space  between 
Jit  and  a.Ui  ;  K26  leaves  a  space  of  35  lines  =  25  lines  of  this  printed  text ; 
Hi7  supplies  the  words  3  i>l  C^^P  to  connect  this  sentence  with  the  next; 
and  Destur  Hoshangji  suggests  that    ^^W   is  enough  for  that  purpose.] 

TO))y  o»i^)  -"^^  y  ^)  o»-f)  ^  ^^y  ^  ^)  -K)^   ^ 
j<^^rtJ  50o»  ^y  i)  -"re3)  Vh^o^  ^^  ^  -'  -^fy^  ^))^oo 

)    -o-O    ttD^-T)    •:j^    o»J^)    -w^ti^    ^)V^-*    -IJtiil  ^^    'W5 


4  inunam  akaraz  miu  zak  roshantar  va  naduktar  la  khaditund  homanani. 

5  Va  Vohuman  hard  [c/uft]  6  aigh:  Denman  ait  Auharmazd. 
7  Afam  yezbemunast  pavan  peshih  namaz  yedruntano. 

8  Afash  val  li  giift  aigh:  Namaz  val  lak,  Arda  VirAf ,  drust  yd- 
tund  homajiili ;  9  min  zak  sej-homand  stih,  val  denman  avejak  jinak-i 
roshan  yatund  homanih.  10  Afash  farmud  val  Srush-yasharubo ,  va 
Ataro  yedato,    li  aicjhash  yedruned  Arda  Yiraf,  bara  numayed  gas  va 


XI.    4,2.  K.o,  K,6    Sj^-W.      5,3.  D.   -juu;    lU    J)l5    Hi7  om.;    K20   -AlU 

altered  to  out  Kjg  S)l.  5,4.  supplied  by  Dest.  to  fill  tiio  blank  space 
existing  in  most  MSS. ;  Un  adds  J  i) .  8,  4.  K,o  adds  final  ) .  8,  12.  D. 
^))yii]  Ko^^.  S,  13.  D.  K,o  -W^^  .  9,2.  ir,v  adds  J.  9,  11.  K,o 
~W^Ui»     11,1.  K,o  omits   J^  . 


32  Arda-Viraf  XI.  12. -XII.  2. 

^JWf)  «y)e)  ,^  J  ■'^-^  t^oo  ))vt>^  nyt^-ny  -h^v^  ^-ny  )  ^^ 
^^)^  ^Mro)^  -^o*  15  o^,r>*>  ^)y^^  o»)a  5^ro  5^ro  ^o^  i^ 

Chapter  XII. 


pddadahishn-i  yasharuban,  12  zak-ntz-i  pddafrds-i  darvanddn. 

13  Va  akhar,  Srosh-yasharubo  va  Ataro  yedato  zak-i  li  yadman 
fraz  vakhdund;  14  afshan  jinak  jinak  fraz  yedrund  homanam.  15  Afam 
khaditund  homanam  ameshospendan,  afam  khaditund  avaiik  yadaddno] 
IG  afam  dtd  fravyashar-i  Gdyomard^  va  ZaratAhasht,  va  Kai-Vislitasp, 
va  Frashoshtar,  va  Jamasp,  va  avarik  [naduk]  kardaran  va  diiio 
peshupayan. 

Chapter  XII. 

1  Afam  jinak -I  fraz  mad  homanam,  va  khaditund  2  zak-i  rdddn 


XI.  11,9.  He,  H,7  J)4(53J(j^^,  12,  1-2.  D.  )^^)]  11,7^0^^))  ^^»s 
mja,  Sans,  nimnasthdne ;  K,o,  ^i&  oinil;  j .  12, 3—4.  K^o  ij^(y  y^OIr ^ 
-0""^d^dJ  •  ^*'  ^'  ^^^^  '"  ^^17'  ^-«-  ^^  1-  ^^'7  )  5  ^20  ^1^.  15,  2.  K,o 
^.i.  15,  8.  Koo  omits  final  ).  16,  2.  H,7  -^^fQ^Ji  .  16,  4.  IIu,  Hit,  Koq, 
Kas   ^-^JKO  j  H,8  a5//d  ward.     16,  11.  only  in  11^.     IC,  15.  inserted  by  Dest. 

XII.  1,1.  Hi8,  Kjo  add  ^))Jt2)'^  \\(irQ^  and  omit  1,6—7.  1,6.  inserted  by  Dest. 
2,  2,  K21,  adds  final    I . 


Arda-Vtrftf  XU.  3-9.  33 

^j^  t  )H5V  •'j^y  >*'V^^  j^-^  ^o^  -^^  -"■^^)*»  )  i  -^r^P 
«?o  rcDi^-f  -^^Hj^y  -^o*  6  0  ^)^y  ^^o»  j3e)o» 

mban  mun  barazishak  sdtund,  3  va  azvar-^  avarik  rubdndno^  pavan 
hamak  roshanik;  4  va  Auliarmazd  hamdt  burzed  zak-i  rdddn  ruban-i 
roshan  va  buland  va  aniavand.  5  Afam  guft  aigh :  Naduk  lak  mun 
radan  mbano  homanih-i  detuno  azvar-i  avarik  riibanoan!  6  Afam 
burzishntk  medammunast. 

7  Afam  khaditund  mk-i  valmanshan  ruban  mimsban,  pavan  stilt, 
gasan  srud,  va  yesht  karcl,  8  va  astobano  yehevund  pavan  shapir 
dino-i  Mazdayasnan,  miin  Auliarmazd  val  Zaratuhasht  chasht;  9  amatam 
frdz  mad  homaiiam,  pavan  zak-i  padmujan-i  ^«rm -pesid-i  asimin- 
pestd-i   bardzishaklum 


XII.  2,6.  Hig  dmad  =  ^M^OO  J  ^'^  others  ^))fQ)  ?  ^est.  suggests  ^))fQ)-M  • 
3,2.  J  inserted  by  Dest.  3,  4.  Koq  ujjwoi^  .  4,  3.  K.q  ^Ji»A/ .  4,6.  Kjo 
adds  final  J .  4,  7.  J  only  in  H17.  5,  6.  D,  ^  u* .  5,  9.  D.  H17  y^yo  . 
5,10.  D.  H«,  Hi7  C^JJ)  K26  )tC^-"«  5,11-  •>  only  in  H17.  6,2.  H17  has 
J^  for  J),  7,3.  Hi7  )^.  7,8.  K20  •*(yfQ)  •  7,12,13.  K20  adds  final  j 
to  both,  8,  5,  II17  ^) ,  8,  6.  J  only  in  H17,  Kjo.  9,  i—'i-  omitted  in  H17, 
and  seem  either  misplaced,  or  superfluous;  His  Sans,  tasniin  utlcrisMatare 
bhuvane  prclpto 'ham.  9, 1.  Kjo^iw.  9,  8.  K20  adds  final  j ,  9,10—11. 
K20  om.      9,  12.  K20  has  |    for    » . 


34  Arda-Vtr&f  Xn.  10—18. 

0%  ro))^^  V-»*;h53  -fey  lo  o  ^M(^^<j*ej  rwy**  f 
3ij5o»  J35  jo   )^p   ^^5^^^^   J33   ^^)ytj)^  -fey   11 

io  rej))^-f  -^^Hj^  -fo*  13 
0  t)'iti)  i)**^  )y^  ^^^  m  ^r^y  (o  h)^^  yw^  le  so-^^t 

min  harvist  padmujanoan.    10    Afam    biirzishniktar  medammimast. 

11  Afam  khaditund  zak-i  khvetiikdasan  rubano  yin  zak-i  afzar- 
harcMntd  roshamh]  12  amatash  dar  balai  roshanih  azash  hamdi  vakh- 
shid.     13  Afam  burzishnik  medammunast. 

14  Afam  khaditund  zak-i  khup  khudayan  va  padakhshayan  rubano, 
15  munshan  masih  va  vehih  va  amavandih  va  piruzkarih  azash  hamdi 
vakhshid;  16  amatshan  sdtund  yin  rdshantk  pavan  zak-i  zarino  rdno- 
vardino,    17  Afam  burzishnik  medammunast. 

18  Afam  khaditund  zak-i  vazurgan  ruban  va  msi-giibishnaD, 
munshd?id 


XII.    10, 1.  Kaoi^^.       10,2.  He  has    )  for    j;     Hit  has    ^  for  3^J).     11,1— 

13,3.  H„,  P.  cm.        11,9.   D.    ^^^JO^'        ^2, 6.  D.  K,o   ^i»p.       14,3. 

K,o  om.      14,6.  all  om.      15,10.  K^o  ^^V^'      l^i  2.  Hn,  Hu  have  ^  for  5. 

16,3-4.  H,7  om.  16,8—9.  H17,  P.  )y>^  )yj\y'l  ^'^  ^^  *"  *®^*'  ^*°^- 
sthdne  paribhramanU ;  compare  rdnapdno,  Vend.  XIV.  9.  See  ch.  XIV.  9. 
17,2.  Hii   has   <J(s  for  J).    18,7.  K„  wdds  final  )*    18,9.  K,o  omits  final  )« 


Ardi-Yiraf  Xn.  19.-Xm.    5.  35 


