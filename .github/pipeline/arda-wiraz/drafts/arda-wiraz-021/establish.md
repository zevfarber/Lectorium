# Establish — arda-wiraz-021: chapters 68–68 of Haug & West 1872

The pages are in source/pages/n<leaf>.jpg (leaf = printed page + 101). Each page has, top to bottom: the
Pahlavi text in Pahlavi type with small sentence numbers inside the lines; a rule; Haug's Roman reading of the
same sentences, numbered the same way; the manuscript variants in small type. The running head names the
chapter and sentences on the page ("Ardâ-Vîrâf IV. 12–30"); a new chapter has a centred heading "Chapter N."
in both the Pahlavi block and the Roman block.

The print numbers its chapters in Roman numerals (Chapter II., Chapter XLV.). This part starts at the heading for
chapter 68, on or just after leaf n198, and ends with the last sentence of chapter 68 (the line before the
heading for chapter 69).

You write two files and then pin them (`python3 ../run3/r3.py pin arda-wiraz arda-wiraz-021`).

## 1. source/established/arda-wiraz-021.txt — Haug's Roman reading
Read the Roman block of each page from the image (Read the page file; crop and enlarge with Pillow where a
letter is unclear). The OCR below is a help for the words only: its accents are wrong almost everywhere, so
every letter with a mark (â ê î ô û, ŏ, ḍ, sh, ch, kh) comes from the image. Copy exactly what Haug prints,
including his hyphens and his -i; words he sets in italics (not in all his manuscripts) are copied without any
mark. Leave out the variants at the foot.
Format, one sentence per line:
    # label: Chapters 68–68 · <six words or fewer saying what happens, in plain English>
    # leaves: <first leaf>-<last leaf>
    68.1<TAB>Va akhar …
    68.2<TAB>…
The label is what the reader sees in the library, so make it say what is in these chapters (for the hell
chapters: whose punishment, e.g. "Chapters 24–27 · Hell: false measures, bad rulers, the slanderer").

## 2. source/established/arda-wiraz-021.cut.json — where each sentence's Pahlavi sits
`python3 tools/sheet.py <leaf> …` writes numbered sheets to drafts/_sheets/ (one strip per printed line, L0 at
the top; the word shapes of each line boxed and numbered from the RIGHT, 0 first). Read them and write:
    {"leaves": {"198": {"lines": [6, 7], "num": {"6,0": "68.1", "7,4": "68.2"}, "drop": ["7,9"]},
                 "199": {"lines": [0, 1, 2, 3, 4, 5, 6, 7], "num": {…}, "drop": [...]}}}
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
Chapter  LXVIII. 

5  Afani  pArskl  aigh:  Denman  rCihdn  zak-i  mun  ?  afash  maman 
vanas  kard  ? 

6  Yemalelimed  Sr6sli-i  yasharubu,  va  Ataro  yedato,  7  aigh:  Den- 
man ruban-i  valman  darvand  gabra  mun  shalro  pavan  rntydnjikih 
aiibash  dasht  yekavimunad ;  8  va  zak-i  sazid  kardano  va  farmudano, 
Id  hard  va  Id  farmud?  9  va  sang,  kafiz  va  padmanak-i  kas  daslif, 
10  afash  min  daregiishdn  va  mm  kdruvdmkdii  garzishn  Id  nyoklishtiL 

Chapter  LXVIII. 

1  Afam  khadituud  ifiban-i  gahrd-I  va  neshman-I  2  munshan  zak 
gabra  val  vahislit,  va  zak  neshman  val  dushahu,  Jtamdi  kashinand* 
3    Va    neshman   yadman 


LXVII.  5,5.  K,o  ))^.  7,3.  K,o  omits  J.  7,4.  D.  adds  J.  7,7—11.  H,8  sihir 
pa  mya  pdk  JcJmsh,  Sans,  yasmai  vaf/araf/ja  madJt/jc  sthitd.  8,1  Hm 
kasha.  8,4—5.  Hj,  om.  8,7—11.  He,  K.-o  prefix  ^  j  Hi,  u  m  farmud  m 
karda.  10,  1—9.  Hi,  om.  10,  3.  D.  has  ^  for  u .  10,  C.  D.  haa  ^3 ,  and 
K.u    y,    for  ^p.      10,7-8.  D.    >^)A(5^ H . 

LXVIII.    1,4.  K,o     \Oy«f«      2,  4.  K,o5^).    2,  11.  His  om.     5,  1.  H,8  adds  «  ^- 3->. 


13 


Arcia-VirAf  LXYTII.  4  —  11. 


'i/in  band  va  kustik-i  zak  gabia,  ramUund  yekavimiinad,  4  at'ash  giift 
iiigli:  Chigun  amatmdn  pavan  zivandakan  kola  nadukih  pavan  akviiio  ye- 
ll evuiul,  5  kevan  lak  val  vahisbt,  va  li  val  dushahu,  hamdt  yczderimd? 
C)  Va  zak  gabia  guft  aigh :  Ana  rai ;  maman  li  shapiran  va  or- 
jdnikdn  va  daiegiishan  mandavam  padiraft,  afam  ychahunto ;  7  afam 
liiiniat  va  huklit  va  liuvarsht  varzid;  8  afam  Yadadan  mlnui^  va  she- 
(lAAno  nikmnid ;  9  va  pavan  shapir  diiuVi  Mdzdayasndn  astoban  ye- 
bovund  hoinanani,  10  Vn  lak  sliapiran  va  darcgushdn  va  arjanikan 
vii  kdruvdnUcdn  tar  kard;    11  afat  Yadadan   nikidnid, 


I.XVm.  3,4-7.  Ill,  dknshti  hand;  D.  has  j  for  y^  K,„  omits  ).  3,10.  D.  has 
^  for  ^.  4,5.  D.  ))A>^j^.  5,9.  His  chird  5,10.  D.  omits  medial  t. 
c,  9.  D.  au3.  6,12.  II]H  adds  hdravdnia  —  yihiy^^^^  V  ";  ^5.  H,, 
om.  B,  16.  H,8  adds  sindishni  kard  =  ^)^  )*0TC"")*0  1*  '''  ^^-  ^^  *^""^'^ 
final  ^  *,  lie,  K^o  take  it  as  va.  8,  1.  K,.o  '^^'  ^Z^-  ^hft  adds  u  sifdtd  ^ 
CO""VtD  )•  8,  G.  compare  Pcrs.  |^tXA5>5.Xi  .  9,  2,  K^o  om.  9,  5.  K,,o  has 
)  for  yo.  10,4—5.  after  10,9.  in  11,,.  10,  !•.  D.  has  3  for  yH ,  10,  10.  H,s 
adds  n  andzarm  —  VO'V*'   1*       ^^'  ^'  ^"^-'o  '^**^   W  ^°''  HI* 


Arda-VMf  LXVIII.  12  —  19.  99 

«/"«<  aiizdistdr  parastid;  12  ya  dush-humat  va  diish-hukht  va  dusli- 
hAvarsht  varzid;  13  va  pavan  dlIl6-^  Akharman  va  sliedaan  astoban 
yehevund  homanih. 

14  Ya  akhar,  zak  nC'shmaii  veil  zak  f/ahrd  guft  15  aigh :  Fuvau 
zivaiidakan,  }ia?ndk  lanu-i  lak  madam  U  sarddr  va  pddakhshah  ye- 
hevund; 16  va  tanu  va  jan  va  riihdnO-'i  li  zak-i  lak  yehevund;  17  va 
khuiishu    va   yditCmisIm   va    padmujisJtnu-i   li  vai,   min   lak  yehevund; 

18  admat  zakhani  va  padafras   manian  rai    padash  la  kard  honianani  ? 

19  Afat   shapirih   va  frdrCmHi   chim,  amat   la    amukht   homanih^ 


J.XVIIl.  11,4.  H,^  0111.;  K,o  ^^.  11,5.  H,8  tizd'ezdr.  12,1.  W,^  vat  -=  ^^. 
12,2.  I),  ^^y-  13,  ^.  K,o  omits  J.  l;{,  4.  lv,o  iulds  ^  .  13,  5.  Hn  om. 
18,!).  Ho,  K,o  ^)^Yi'  14,5-8.  K,„  _^  .i3  ^)  ^  ^)>^^  5 
H]8  omits  14,  .3-7.  15,2.  D.  adds  ^^  .  15,4—10.  His  near  Iiamd  tan 
men  tho  =  a)  3  J))^  ^im/  j^^.  15,7.  D.  adds  J.  15,11.  K,o  adds  jq. 
16,6.  K,o  omits  final    ^.         16,8.  i).  K,o    omit    J.  17,4.  D.    )*0)l^"?00)  5 

Hfi,  K,o  ynj    )    ^-x35    His  dlhishni;  P- )*0)^^^  •     1^' ^'-  '''^o  ^'"^  ))   *^^" 
)J4(3.       IS,  1.  His  omits  ^.        19,4.  K.,u  -J^JJpJjJ^ .       19,6.  D.  ^^,       19,9. 


100  '  Arda-VirAf  I.XVIII,  20-24 

0*0  rQ)-o^ 


20  immam  akhar  shapirili  va  frarunih  kard  homanih^  2i  va  vad  kevan 
denman  undhih  la  avdyccl  yedrund. 

22  Va  akhar,  zak  gabra  val  vahislit,  va  zak  neshman  val  dusliahu, 
vazlund.  23  Va  zak  n^sliman,  min  zah  pashinuhuh,  ym  dusJiahu  hard 
tarikih  va  gdndakth,  hand  patiyarak  la  yelievund.  24  Ya  zak  gabra, 
yin  vahislit  mtydn-i  yashai'uhdn,  min  Id  varddnidano  va  la  dmuzdn- 
tdam-i  zak  neshman,  mun  yin  ddrishn  auhash  mad  yehcvund  val 
frdrdnih,  pavan  sharni  nishast. 


LXVIII.  20,4.  K,o  om.       20,7.  His  om.;  K.o  has    a«   for  _u  .      21,1-2.   H,r   oin. 
21,  5.  His    adds  pddafrdh ;    K.o  prefixes     )    Hi^-^  '  21,  7.  D.    C^ii^  • 

21,  8.  D.  has  ^  for  ^  *,  ITir  biulaih  ^""s.  karftnm.  22,1.  D.  K,,o  om. 
23,5—9.  Hi«  om.  23,  G.  D.  -\^^j^O0SJ*  2^' ^--  ^'^  ^^^^  ^''''^^  =  ^)' 
23,13.  or  perhaps  akharan,  Chald.  jirikS*-  -4,6.  K.,o  adds  final  ^.  24,6— 
7.  His  om.  24,8.  He  prefixes  ).  24,9—11,  His  om.  24,13.  His  dmokh- 
tan-i.  24,  14.  D.  Hjg  om.  24,16-23.  Hjg  om.;  D.  omits  UJ .  24,26.  His 
prefixes  he   —    ^^U* 


ArdA-Viraf  LXIX.  1-9.  101 


