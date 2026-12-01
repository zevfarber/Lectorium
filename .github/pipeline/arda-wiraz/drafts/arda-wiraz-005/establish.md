# Establish — arda-wiraz-005: chapters 5–6 of Haug & West 1872

The pages are in source/pages/n<leaf>.jpg (leaf = printed page + 101). Each page has, top to bottom: the
Pahlavi text in Pahlavi type with small sentence numbers inside the lines; a rule; Haug's Roman reading of the
same sentences, numbered the same way; the manuscript variants in small type. The running head names the
chapter and sentences on the page ("Ardâ-Vîrâf IV. 12–30"); a new chapter has a centred heading "Chapter N."
in both the Pahlavi block and the Roman block.

The print numbers its chapters in Roman numerals (Chapter II., Chapter XLV.). This part starts at the heading for
chapter 5, on or just after leaf n121, and ends with the last sentence of chapter 6 (the line before the
heading for chapter 7).

You write two files and then pin them (`python3 ../run3/r3.py pin arda-wiraz arda-wiraz-005`).

## 1. source/established/arda-wiraz-005.txt — Haug's Roman reading
Read the Roman block of each page from the image (Read the page file; crop and enlarge with Pillow where a
letter is unclear). The OCR below is a help for the words only: its accents are wrong almost everywhere, so
every letter with a mark (â ê î ô û, ŏ, ḍ, sh, ch, kh) comes from the image. Copy exactly what Haug prints,
including his hyphens and his -i; words he sets in italics (not in all his manuscripts) are copied without any
mark. Leave out the variants at the foot.
Format, one sentence per line:
    # label: Chapters 5–6 · <six words or fewer saying what happens, in plain English>
    # leaves: <first leaf>-<last leaf>
    5.1<TAB>Va akhar …
    5.2<TAB>…
The label is what the reader sees in the library, so make it say what is in these chapters (for the hell
chapters: whose punishment, e.g. "Chapters 24–27 · Hell: false measures, bad rulers, the slanderer").

## 2. source/established/arda-wiraz-005.cut.json — where each sentence's Pahlavi sits
`python3 tools/sheet.py <leaf> …` writes numbered sheets to drafts/_sheets/ (one strip per printed line, L0 at
the top; the word shapes of each line boxed and numbered from the RIGHT, 0 first). Read them and write:
    {"leaves": {"121": {"lines": [6, 7], "num": {"6,0": "5.1", "7,4": "5.2"}, "drop": ["7,9"]},
                 "122": {"lines": [0, 1, 2, 3, 4, 5, 6, 7], "num": {…}, "drop": [...]}}}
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
Chapter  V. 


29  va  amat  li  naduk  yehevund  homanam,  afat  naduktar  kard  homanam ; 

30  va  amat  arjanik  yehevund  homanam,  afat  arjaniktar  kard  homanam; 

31  va  amat  pavan  gas-i  chashmakan  yetihunast  homanam,  afat  chash- 
makishtar  yetibunast  homanam;  32  va  amat  burzishnik  yehevund  ho- 
manam, afat  burzishniktar  kard  homanam;  33  pavan  denman  hftmat 
va  hukht  va  hAvarsht-i  lak  varzid.  34  Lak  gabra-i  yasharubo  akhar 
min  lak  yezbekhund,  35  pavan  zak-i  xiuharmazd  d^r  yazishnih  va  ham- 
piirsakih,  amat  dcr  daman  Auharmazd  rdi  yezbckhunishn  va  ham- 
pursakih-i  frarAno  vadunih.     36  Asanih  azash. 

Chapter  V. 

1  Akhar,  zak  Chtnuvat  puhal  IX  nizak  pahnai  lakhvar  yehevund. 

IV.  29,2—3.  80  in  H17;  ^^Ai  CP»«  in  D.,  which  words  are  struck  out  of  Hg ; 
K,8  only  in  Suns,  i/at  aham ;  all  others  cm.  29,10.  Ho  ♦*» .  30,2.  only 
in  H17.  31,  4.  J  only  in  K,,6.  32,  4.  ^u  in  all  but  D.  Koq.  34,  7.  so  in 
all;  also  in  Hadokht  Nask,  for  7u  yazente ;  compare  XVn.26.  35,6—13.  only 
in  Hi9,  Kpj,  and  in  Hadokht  Nask.      35,  15.  K.o   J)*O^Md^* 


KrM-\uM  V.  2-7.  21 


2  Li  pavan  avakih-i  Srosli-yashambu  va  Ataro  yedato,  pavan  Chinuvat 
puhal,  khvaryish  va  farakhuyisli  va  tag-diliryish  va  piruzkaryish  bara 
vadard  homanam.  3  Kabed  panakih-i  Mitro  yedato,  va  Rashnu-i  rajis- 
tak,  va  Vai  veh,  va  Vahram  yedato  amavand,  va  Ashtad  yedato  freh- 
dadar-e  g^han,  va  gadman-j  dino-t  shapir-t  Mazdayasnan ;  4  va  frav- 
yashar-i  yashariibano,  va  avartk  minavaddno  val  li,  Arda  Viraf,  nakhust 
nasadman  yedrwul  homand.  5  Afam  did,  li  Ardd  Vtrdf,  Kashn-i 
last,  mim  tarazuk-i  zard-i  zartn  pavan  yadman  dasht,  va  yasharubano 
va  darvandan  andazid. 

6  Va  akhar,  Srosh-yasharubo,  va  Ataro  yedato,  yadman-i  li  frdz 
vakliduud,  7  va  guft  aigh:  Bara  yatun,  vad  val  lak  numayem  vahisht 
va  dushahu,    va  roshanih, 


V.  3,5.  only  in  K20.  3,  18,22.  J  only  in  H17.  3,21.  J  only  in  H17,  K20  •  3,23. 
all  omit  J.  4,6  Koq,  K^e  omit  final'  ^.  4,11.-5,5.  only  in  Hj,,  K20,  K26 ; 
Hi7  has  only  ^^.  4.12.  K.g  ^^)  >  5,6,11.  Kjo  adds  final  ^.  5,8. 
6,9.  K20  om.       7,6.  Hi„  ihs  om.        7,7.  Kjo    )WW  . 


22  Arda-V!r&f  V.  8-  II. 

)  wo  j-x^^^  )  11    wo>^  ))a  j-K)^^)*'  )  ^00^)  ))e)  ■^->0^K) 


va  khvarih,  va  asanih,  va  f'arakhuih,  va  basimih,  va  kliuramih,  va 
ramishn,  va  shadih,  va  hii-boiih-i  vahisht  pddadahinhn-'i  yasharuhdno. 
8  Afat  numayem  tarikih,  va  tangih,  va  dush-khvarih ,  va  saryaih ,  va 
besh,  va  anakih,  va  dard,  va  viraarih,  va  sahmgiinih,  va  htmgunth,, 
va  reshgAnih,  va  gondakih  pavan  dushahu  padafias-i  gunak  gunak  mun 
shcdddno  va  yatiikan  va  varMk-hardn  vadund.  0  Afat  numayem  gas-< 
rdstdnoy  va  zak-i  drojoan.  iO  Afat  numayem  padadahishn-i  khiip-varoish- 
nan  pavan  Auharmazd  va  amesbospendan;  va  nadukib-i  pavan  visbisht, 
va  anakih-i  pavan  dushahu;  11  va  aitih-i  Yadadan  va  amesbospendan, 
va  16itib-i  Akharman  va   sh^daan,  va  yehevuntano-i  rist-akhiz  va 


V.  7,21.  K,,„  adds  -H^^y)'  "^^  32.  K20  adds  final  ).  7,33.  the  final  |  is  read 
as  the  coiij.  )  va  in  D.  !!«,  Hjj,  K^o,  and  omitted  in  K26.  8,20—21.  only  in 
His,  Kjo,  K.e;  K,o  omitting  )  va.  8,31.  K,o  ora.:  id!  othern  ^.  8,32. 
K20,  K2,  omit  final  ).  8,  36.  K,.o  yoYS^^.  9,3.  J  only  in  H, 7.  9,4. 
K20,  Kj,  omit  final  ).  10,  2.  He  ^^^^)  •  10,  11.  J  only  in  D.  Hg.  10,  15. 
J  only  in  D.  10,17.  D.  Hj,  H17  add  final  ),  11,2.  J  only  in  I).  11,7.  J 
only  in  He,  K^e-  11,  8.  written  upside  down  in  He,  here  and  in  most  other 
places;   Kjo    a  i>jbjiQ». 


ArdA-Vtrilf  V.  12.  — VI.  5.  23 

Chapter  VI. 

^)o^  ^m^  -^i^P  ^tiro)^  -fw*  ^  ^^Y^  ^^  o»)ej )5^rO  ^ 


tanii-i  pasino.  12  Afat  immdyem  pddadahishn-i  yasharubano,  min 
Auharmazd  va  amesliospendan,  pavan  yin  vahisht.  lii  Afat  numdijcm 
zdkJiam  va  padafras-i  giinak  gunak-i  val  darvatiddnd,  pavan  yin  dusli- 
ahu,  mill  Akharman  va  shedaaiio  patiydrakdn. 

Chapter  VI. 

1  Jinak-I  fvaz  mad  homanam,  2  afani  khaditund  ruban-i  mardAtn 
a^chand  man  pavan  ham-yekavtmunad  homand.  H  Afam  pursid  iiiiu 
piruzkar  Srosh-yashariibo,  va  Ataro  yedato,  aigh:  ValmanshSn  nifm 
liumand '?  va  nianian  rat  latamman  yekavimiind  Y 

4  Yenialeluned  Srosh-yashavAbo,  va  Ataro  yedato,  o  aigh:  Den- 
man  jlndk  hamista- 


V.     12,  2.  He  4tAi^) .         12,  3.  Hg,  H,^,  K,6     Jj^Hj-^^d  •        1^'  2.  Ho  ^iJ*-f)  • 

13,:?.  Ky3  ill  all  but  K-.q  here;  but  ^^y^  occurs  five  times  elsewhere  in 
D.  Tie,  i'^.'Oi  i'lid  thrice  in  Kjg ;  and  »A»3  occurs  once  in  D,  K^s.  13,4. 
ii,7  J;  all  others  omit  |  here,  but  D.  lie,  K.o  insert  it  five  times,  in  the 
same    phr.ise,    plsewliero.  13.8.  D.    Kjy    om.  13.9.  K^o    omits    final    j, 

13,14.    K,u    5)^1     jjiiji^.       13,  17.  K  0     ))*05^-*0'^e)  ♦ 
VI.     5,2.  only  in  Hig,  Kju,   K..u.         5,3.  D.  Iii7  add    J. 


24  Ania-VtrAf  \\.  6  —VII.  1. 

» ^))>*o  ro)^^  -0^)1  1  50)^  wo)t^  K)*^)*!)^  nx^w)  -^y^y  )  ^ 

_y  ■^)j  )^  'J  wor  ^)  -K^^)  -o^n  -i?)t^  ^*^  W5^)  -^J  -0^)) 
-»^ro»  n}o<^  -^-^'^  6J0  -^^^  ^p^)^  j>H3^)  1^  -o^^a^e) 


