# Establish — arda-wiraz-025: chapters 82–86 of Haug & West 1872

The pages are in source/pages/n<leaf>.jpg (leaf = printed page + 101). Each page has, top to bottom: the
Pahlavi text in Pahlavi type with small sentence numbers inside the lines; a rule; Haug's Roman reading of the
same sentences, numbered the same way; the manuscript variants in small type. The running head names the
chapter and sentences on the page ("Ardâ-Vîrâf IV. 12–30"); a new chapter has a centred heading "Chapter N."
in both the Pahlavi block and the Roman block.

The print numbers its chapters in Roman numerals (Chapter II., Chapter XLV.). This part starts at the heading for
chapter 82, on or just after leaf n216, and ends with the last sentence of chapter 86 (the line before the
heading for chapter 87).

You write two files and then pin them (`python3 ../run3/r3.py pin arda-wiraz arda-wiraz-025`).

## 1. source/established/arda-wiraz-025.txt — Haug's Roman reading
Read the Roman block of each page from the image (Read the page file; crop and enlarge with Pillow where a
letter is unclear). The OCR below is a help for the words only: its accents are wrong almost everywhere, so
every letter with a mark (â ê î ô û, ŏ, ḍ, sh, ch, kh) comes from the image. Copy exactly what Haug prints,
including his hyphens and his -i; words he sets in italics (not in all his manuscripts) are copied without any
mark. Leave out the variants at the foot.
Format, one sentence per line:
    # label: Chapters 82–86 · <six words or fewer saying what happens, in plain English>
    # leaves: <first leaf>-<last leaf>
    82.1<TAB>Va akhar …
    82.2<TAB>…
The label is what the reader sees in the library, so make it say what is in these chapters (for the hell
chapters: whose punishment, e.g. "Chapters 24–27 · Hell: false measures, bad rulers, the slanderer").

## 2. source/established/arda-wiraz-025.cut.json — where each sentence's Pahlavi sits
`python3 tools/sheet.py <leaf> …` writes numbered sheets to drafts/_sheets/ (one strip per printed line, L0 at
the top; the word shapes of each line boxed and numbered from the RIGHT, 0 first). Read them and write:
    {"leaves": {"216": {"lines": [6, 7], "num": {"6,0": "82.1", "7,4": "82.2"}, "drop": ["7,9"]},
                 "217": {"lines": [0, 1, 2, 3, 4, 5, 6, 7], "num": {…}, "drop": [...]}}}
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
Chapter  LXXXII. 

)  5)*o  -o«>*  ■*  ^))n5  o^  i^t^  -"rei)  Me)    -^o)]^  ,^^)  ^)P^ 


5  Yemaleliined  Srosh-i  yitsharybo,  va  Ataro  yedato,  6  aigh:  Den- 
man  ruban-i  valman  darvand  neshman  munash^  pavan  zivandakih, 
rusptk  yehevicnd.  7  Afash  kabed  yatukih-  kartj^  va  kabed  ha-i-ankanli 
azash  raft. 

Chapter  LXXXII, 

1  Adinam  khaditiind  rubau-i  neslinian-I  chand  mun  zuban  chind. 

2  Afam  pursid  aigh:  Denmau  nesbman  maman  vanas  kard  ? 

3  Yemalelun^d  Srosh-yasharubo,  va  Ataro  yedato,  4  aigh:  Denman 
luban-i  valman  darvand  nCshman  munash,  pavan  stih.,  zuban  tiz  yehe- 
vund;  5  afash  shAi  va 


LXXXI.  G,4.  K.o  om.  6,7.  Hi,  U  =  )^ .  G,  8.  K,o  adds  -Uf^D  ♦  ^^  10.-7,2. 
His  oiii-  ",^—6,  '^.  His  oni.  7,5.  Koq  om.  7,7.  compare  Pers.  ^^yj  = 
Aj.  5'  —   ^}S\  5    it  must  not  be   confounded  with  Jtyj,  which  is  written  A/o  i. 

LXXXII.  1,8.  so  in  I).  II„,  K20;  His  hemic  khail ,  Sans,  sadaioa  samidhluuiijate; 
P.  adds  C^/y^  ^^■^'l  perhaps  it  should  be  ^^x  or  ^)Wfi  J  Dest.  suggests 
.S0(0  -um>  JM^  Y^\r  ))e)  '  ^^  '"''^^'  "'^"  ^^  compared  with  Z.  scJdnd.  4,  3. 
K  0  transfers  J    to  4,  4.     4,  7.  Hig  ke  ~  )J^.     4,  9.  Hjg  souliga  -  W0^|u3  5 


116  ArJa-Vlraf  LXXXITI.  1  — 5. 

Chapter  LXXX[II. 

sardai-i  nafshmnn  hahcd  dzard,  pavan  zubaii. 

Chapter  LXXXIII. 

1  Adinam  kbaditund  ruban-i  nesbman-I  man  nasai-i  nafsbman  ba- 
mai  vasbtamund. 

2  Afam  pursid  aigb :   Denman  ncshman  maman  vanas  kard  ? 

3  Yemalel lined  Srusb-yasbarubo,  va  Ataro  yedato,  4  aigb:  Den- 
man ruban-i  valman  darvand  nesbman  mdnash,  pavan  siih,  mhdn  min 
shut,  hisrayd-i  kahed  vashtamwid]  5  afash  bano  kbadib  yebabiind. 


LXXXII.    5,6.   K:o    ^U.       .",:.  K.o  adds  final    ^. 

LXXXIII.   2,  r,.  K.o  om.      4,7.  Hjs  ke  =  )^,       4,9.   Ili«  geudipu         ^^)o3  . 
4, 10.— 5, 1.  II, R  qdst  hana  ditzclU],  v  a  siti  IcltarU  qaraslini  u  ~  JfQ)'**)*' 


Ania-VtrAf  LXXXIY.  1-6.  117 

Chapter  LXXXIV. 

TV)  JJ^P   ^)'   tiil   "*   J'iOO   M^   1  jy-^  ->-«Cjp-»^   ^))i{'  4 

soo-o  ^)^  )K)o»  j-xj-x^-^ )  ^-^ly-^  -"rei)  m  -<j)t^'  ,^^)  ^)y^ 


Chapter  LXXXTV. 

1  Adinam  l-JtadUund  ruban-i  neshman-7  2  imui  pcstdn  cjaxand, 
va  ashkombu  sedkrmd  yekavimuntid  va  ruddidn  val  kalhdun  yebabunad. 

3  Afara  piirsid  aigh :  Denman  nesbman  maman  vanas  kard '? 

4  Yemalelimed  Srosh-i  yasbarubo,  va  Ataro  yedato,  5  atgh :  Den- 
man l■uban-^■  vahnan  darvand  nesbman  mimash ,  pavan  std),  zahar  va 
mishgd-i  aptijim  hard  ddsht^  C  afash  val  vashUimuntam  anshutaan 
yebabiind. 


LXXXIV.  1,  2.  Koo^i.'  1,4.  D.  omits  \.  2,  2.  Koo,  K,6  add  u; ;  Hi,  ^x/ 
ast.  2,3.  His  dajewJ.  2,9.  D.  He,  K,o  hiive  ^  for  yo .  2,  11.  K.o  y>0^« 
5, 1.  D.  j^.  5,  3.  K,.o  omits  J  .  5,  7.  Hi,  ke  =  )^.  o,  9.  His  zeudiga 
=  ^^)^5,  5,12.  D.  0)p^J(^^;  K,o  JJ(^)P-«^4;  Hollas  Jj^ , 
ar.l  Kg  Ip  7  written  over  JJ/j.J^.C)  in  the  origiual  ^IS.,  the  gloss  )^y  1 
or  Stiy  1  was  probablj'  so  written,  and  has  led  to  these  various  readings. 
5,13.  oTxwv  in  Greek.  5,12.  -G,  1.  His  and  other  Paz.  MSS.  have  rogan 
cldshf,  u  zahar  qardan,  u  rogan  andudan;  Sans,  tddancja  sammdrjitan 
hidadlte.,  vi^hancha  kJiddituu,  tailancha  vdepitimi.      6,3.  K,8,  K.o  oiu. 


L 


118  Ar.ia-Ytruf  LXXXV.  1-7, 

Chapter  LXXXV. 

0%  ^15  -0^))  ;ff  ,^^)  T^)'  till  ^^t)e)  -^o*  4 


Chapter  LXXXV. 

i  Adinam  kliaditund  luban-i  neshman-I  2  mun  p6st-i  asinm  pa- 
van  tanu  lala  vddimd,  3  va  pumman  kikhvdr  ydttyimd,  va  lakhvdr 
val  tanur-i  garm  hanhhctund. 

4  Afam  pursid  aigh :  Denman  neshman  maman  vanas  kard  ? 

5  YemalelAned  Srosh-yasliariibo,  va  Ataro  yedato,  6  aigh:  Den- 
man r<lban-i  valman  darvand  nesliman  manash,  pavan  zivandakdn, 
valman-i  hA-khim  farzdnak  gabra  neshman  yehevtind ;    7  afash  mitr6-« 


LXXXV.  1,  1.  D.  ^^.  1,4.  D.  omits  \.  2,2.  Ut^  paste,  Sans,  upasthah. 
2,  3.  Iv2o  adds  final  ^ .  2.  7.  D.  has  M  for  5  .  3,  2—3.  Hi,  pa  tan  be  = 
_jju  i^M  ))AJ .  3,4.  D.  Ins  ^  for  .i  .  3,  G— 8.  some  Paz.  MSS.  have  e^/< 
fan  airdzh  =  JMyoJ  ))^  ^,  3,  10.  His  Mmend  nihcidan.  c,  7.  Hi,  A;e 
=  ^^5  D.  adds  -UfQ)  ))^.  r.,  n.  His  ^c'//<i  =  -"ttD  •  <^»  ^0.  J  only 
inlljs;  Dcst.  suggests  3).  0,  12.  1).  prefixes  ).  7,  1.  His  A-e.  7,2.110, 
Kjo  omit  J,        7,3.  His  adds  be        -^)l» 


I 


Ania-Yiraf  LXXXVI.  I.-LXXXYII.  2.  119 

Chapter  LXXXVI. 

)j)yi  2^p  ^  ^)^  ^^))  ^  ^)^  ^1*  ^  ^^m  fey  '^ 


