# Establish — arda-wiraz-029: chapters 101–101 of Haug & West 1872

The pages are in source/pages/n<leaf>.jpg (leaf = printed page + 101). Each page has, top to bottom: the
Pahlavi text in Pahlavi type with small sentence numbers inside the lines; a rule; Haug's Roman reading of the
same sentences, numbered the same way; the manuscript variants in small type. The running head names the
chapter and sentences on the page ("Ardâ-Vîrâf IV. 12–30"); a new chapter has a centred heading "Chapter N."
in both the Pahlavi block and the Roman block.

The print numbers its chapters in Roman numerals (Chapter II., Chapter XLV.). This part starts at the heading for
chapter 101, on or just after leaf n234, and ends with the last sentence of chapter 101 (the line before the
heading for chapter 102 — chapter 101 is the last; the text ends on about leaf n237).

You write two files and then pin them (`python3 ../run3/r3.py pin arda-wiraz arda-wiraz-029`).

## 1. source/established/arda-wiraz-029.txt — Haug's Roman reading
Read the Roman block of each page from the image (Read the page file; crop and enlarge with Pillow where a
letter is unclear). The OCR below is a help for the words only: its accents are wrong almost everywhere, so
every letter with a mark (â ê î ô û, ŏ, ḍ, sh, ch, kh) comes from the image. Copy exactly what Haug prints,
including his hyphens and his -i; words he sets in italics (not in all his manuscripts) are copied without any
mark. Leave out the variants at the foot.
Format, one sentence per line:
    # label: Chapters 101–101 · <six words or fewer saying what happens, in plain English>
    # leaves: <first leaf>-<last leaf>
    101.1<TAB>Va akhar …
    101.2<TAB>…
The label is what the reader sees in the library, so make it say what is in these chapters (for the hell
chapters: whose punishment, e.g. "Chapters 24–27 · Hell: false measures, bad rulers, the slanderer").

## 2. source/established/arda-wiraz-029.cut.json — where each sentence's Pahlavi sits
`python3 tools/sheet.py <leaf> …` writes numbered sheets to drafts/_sheets/ (one strip per printed line, L0 at
the top; the word shapes of each line boxed and numbered from the RIGHT, 0 first). Read them and write:
    {"leaves": {"234": {"lines": [6, 7], "num": {"6,0": "101.1", "7,4": "101.2"}, "drop": ["7,9"]},
                 "235": {"lines": [0, 1, 2, 3, 4, 5, 6, 7], "num": {…}, "drop": [...]}}}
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
Chapter  CI. 

^))0)  o»)ej  ,^  ^  ->^-^  )W^  ))^  )jjy-*oocP-"  i-^  1 

ji5   1)  :;    ^)^^-i(^   -»MJ   )ji^J   J))J^-»   ->-^^^^   ->5^KJ  ^-^   ^  )  '- 


Chapter  CI. 

1  Akhar,  Srosli-yasharuhd  va  Ataro  yedato^  zah-i  U  yadman 
frdz  vaklulimd,  2  va  min  zcdi  jnidk-i  tdr'tk-i  sahmgim-i  htmgim  hard 
ydUyund,  3  val  zak-i  asar  i^oshanih ^  va  hanjaman-i  Auharmazd 
va  avicsJiospcnddji  yedrCmd. 

4  Amatam  yezhemunastd  namdz  ycdruntam  Auharmazd  pcsh. 
5  Va  dsdn  yehevund,  guft  atgh:  Diiist  Upamman  lak,  yasharubo  Ar- 
ddi  Viraf,  Maz- 


tat  yat  iiktamasti  gliordndhakdrdt  naraJcdf;  mama  evam  pratihMti,  yatlid 
Jcila  Mqmlio  yo  lalcshaikahuntanimnah.  Mama  andhaJcdrashcha  evam 
pratibliuti,  yadi  sarvdni  MsJjfhdni  shusMdni  antah  prithwydm  upari  vah- 
nau  prahshipitdni,  antah  ghordndhalcdranarakasya  Tciyanmdtra  ndyotam 
vjvalan  na  bhavati. 
CI.  1,1.-5,5.  His  Pasa  Adar  yazda  asra  rosJtnn  he  md,  frdzh  6  plsli 
.M^ydyi  ddsht  horn.  Namdzh  hurd,  gufta  -M^yoyo  hayha:  —  Sms.  Pash- 
chdt  Adar  iajdo  anantarochishi  pra)iUo  'Iiam ,  prahrishfam  piirah  Almra- 
majdasya  svdmino  nidadhe.  Prandman  chaTcdra ,  tcvdcha  Almramajdo 
data.  2,  5,  6.  J),  omits  j  .  2,  7.  Hj  adds  J  .  2,  9.  D.  lias  ^  for  ^ . 
3,4.  D.  lias  J)  for  j^.  4,2.  Kjo  omits  final  ).  4,4.  Kjo  ^-mits  final  )) . 
4,  6.-5,  2.  1>.  yH3.5jj^4i^.  5,7.  IIis  dil  =^3;  P.  ^,  5,  10.  D. 
bas  .M   for  UU. 


Arda-YIruf  CI.  G  - 12.  135 

-^•f^)*»  )!^  -fi^^  ^^y  J  ;ff  '    ))),^   Ki^rei)  ■^i  -^ooTti)^^ 
■f)JSO^  )  ^^>*o  J   ^i)),^'  rcD^J  ro)))^  ->^-^   -")^  8   ^^^ 

dayasnano  petkhambar;  vadwio  veil  aliu-i  ast-Jiomand]  C  cJucjimat  did 
kliavitimast ,  rastyisli  val  stihdn  yemaleliiii;  7  maman  U  kvatmau  ho- 
manam,  niim  Auharmazd  homancwi',  8  liolci  zak-i  drdst  rust  ycmale- 
Idncd  li  shindsam  va  kliavitunam ^  9  hard  yemalelun  val  dundkdnd. 
iO  Va  amat  Auhartnazd  pavan  dcnman  khadumak  rjtift^  U  shi- 
kuft  hard  kctrund  homanam;  ii  mamanam  roshatuJi  dkl^  afam  tanu 
Id  did;  afam  vdng  vashammdnd.,  12  afam  khavUunast  atcjlr.  Den- 
man  ait  Auharmazd. 


CI.  5, 14—17.  Hi8  chird  dmad  hac  ?  ai  hangdm  dmadan  tho  ne  mad  istad.  — 
Sans.  Tiimarthamdydto  'si  ?  yatah  sa  yah  samdgantim  te  na  samprdpto  'si. 
G,  1.  His  chunash  =  ^);0(2'  ^^^-  ^^  getid  ^  -»*fQ)'  7, 1.-8,5. IIis 
he  [one  line  partly  cut  ofl'  by  the  binder]  durast  rust  gold  ;  Sans,  yat  Horm- 
mijdo  hliavdmi  sarveshdm  patutayd  sundaratayd  satyatayd  bn'ihi.  ",  3.  B. 
rff^j  P-  ^)-  8' 2.  J  only  in  He-  8,7.  He,  Koo  p»;*(3  .  8,7.-13,4. 
His  Ardd  V'lrd  sahJnin  6i  dsnud,  tan  dtdan  na  tna  had^  roshanash  did; 
pa  zdnn  andar  namdza  hiird  Mm,  gufta  ham  Tcu :  Mdzdayasna  guddrad 
horn  ku:  Shao  piesh  Ardd  Zaratiist,  hu  Jcerba  and  pa  sendiga  kunun,  ne 
ddnum  hu  hast  aydo  ne.  Pas  guft  rdst  -u^Yoyo  l>agh;  —  Sans.  Arddd 
Virdya  vachastatra  shushrdva,  vapushcha  vilokiiun  na  shakto  hahhCiva, 
tejonidhih  drishfan,  tanu  na  drishtan;  jdnubhydm  anfah  vinamat  prand- 
mau  chakre  'ham,  avochacha:  Mdjda'tasnaih  prahito  'ham:  Ydhi  purah 
halavato  Jarathustrasya ,  kila  punyan  yat  vayan  jlvitdvasthdydh  kiirm- 
mahe,  no  jdnhnah  asti,  kinvd  nahi.  Pashchdt  uvdcha  satya  Ahuramajdo 
ddtd.       10,1.  D.  om.       10,6,  D.  has   J   for  a  .     11,1.  K20  ^.     12,4.  D.  om. 


136  Arda-Viraf  CI.  13-20. 

^^)    ->0^    -0^^    O^   Me)    -^^   1    -^^1^    1)d    •^•"    1    -JOKI*^^ 

-")^  iv^v  ^  »Me)  ^wJ  ^)K)-x^  )  i^'  1^)^  5^v  n)0^  (j5 

13  AfasJi  guft   dtuldr  Aultarmazd,   inin  minavacirm   afzuniktum^ 

14  rt^/y/r.  Bava  yemalelun  lak,   Arddi  A^ivaf,    val   Mazdayasnan-i   sfi7;, 

15  aigli:  Khadiik  ait  ras-i  yasliaraish,  ras-i  poryo-dkesliih ;  va  zak-^ 
avarik  ras,  liamak  la  ras.  10  Zak  kbaduk  ras  vaklidimed-i  yasliaraish ; 
va  al  pavan  farukhmh  ^  va  al  pavan  tangili,  va  al  pavaii  liicli  ras 
azasli  varded;  17  va  bara  varzed  liumat  va  hukht  va  huvarsht;  IS  va 
pavan  zak  ham-dino  yekavimuned-i  zyash  mia  li  mekadlimd,  Spitaraan 
Zaratuhaslit  va  Yishtasp  yin  geliaii  rubak  karto;  19  va  yakbsenuned 
dad-i  frdrun,  min  avdran  bara  pahrejed.  20  Va  dcnmanich  madam 
tikas  yehevuned,  mgh:  afra  yeheviincd  tora,  va  afra  ychcvuned  asp,  va 
afra  yehevuned  zcdicihd  va  asim ,    va   afra 


01.  13,7.  K,o  omits  JU.  14,1.  Hig  om.  14,3.  K,o  omits  final  f.  14,5.  D.  \Uo 
have  .ju  for  OU  .  14,  9.  His  prefixes  pa  ^  ))^  ',  Koo  J^O'fQ)  .  15,  4.  K.o 
omits  J.  15,0.  K20  prefixes  ),  and  omits  J.  15,9.  K,,o  omits  J,  IG,  9. 
Pers.  ii.Li;  Hig  barahunash,  I'ers.  ^lift^j  .  19,1.  K^o  om.  19,4.  K20 
adds  final  ^,  19,6.  Ho,  Koe  add  J]  K.„  adds  )) .  20,0,  Hjg  om.  20,8, 
KoQ  has    ^   for    r^  ,       20,  17.  D.    UAll.uJ>  ♦ 


Arda-Vlraf  CI.  21-24.  137 

yelievuned  zak-i  marduman  tanu;  2i  zak  khaduk  \id  afrdyd  la  giimejed 
miin,  ym  stih,  yasharaisli  stdyad,  va  hdr  kirfak  vaduned.  22  Driist  lak 
Arcjdt  Yiraf !  zak-i  nafslunan  avadili  vazluno;  23  maman  kola  pakih  va 
pddtydoih-i  lekum  vaduned  va  yaklisenuned,  24  va  bamak  amat  dadyish 


CI.  20,  23.  K20  omits  J.  21,4.  or  afrd'ih.  21,11.  Ilig  adds:  Pas  fjnfta  -u^^^ 
Srosh  asho,  Aclar  yazda,  hush  nmdid  a  hvaresht  varziddra  Tiunaskni. 
LasJit  gerefta  Mm  Srosh  asho,  Adar  yazda;  farava  hiid  hend  andar  u  sar 
Chinvacl  piihal,  hu  duo  liasna  rdsf,  u  Mihir  yasd,  u  Astdd yazda  pcrozagar 
spihir  Jchudhdi,  hamotn  nishastand ;  avadatar  vesh  dihishni,  vesh  rdzihdtar 
ezh  usma;  pesh  esha  nid  horn.  Vasu  guff  a  Jcu:  Go  u  and  hard  had,  mar- 
dum,  gdca,  gospenda,  saml,  nrvar,  at  ash,  dva,  rdst  go,  chi  azh  edar  pa 
rdsti  he  shdyad  vadardan.  Pas  rdmeshnt  bud  horn,  chi  fravash  ashoid 
gvdi  dad  hu:  Oi  bazh  ne  hard.  Pash  u>t^yoyo  guft  hagh:  —  Sans. 
athavd  piinydtmandm  uttamdndn  hinchlt  daddti.  Pashchdduvdcha  Horm- 
mijdo  data  Shrosham  punydtmaham ,  Adarancha  tajdam,  prati  yaf:  I)ar- 
shayata  asya  tan  ydU  suhritahartrmdu  hartmnandm.  Haste  dadhdra  man 
Sroshah  punydtmahah,  Adarashcha  lajdah  ;  sahdyinau  hahhuoatuk  antash- 
Chandorapuhalecha  setau,  yat  yatra  Rasnali  satyali,  Mihirashcha  lajdo 
maitr'tlahslianah,  Astdda  iajdo  vijayi  chahrddliipatishclia,  sarve  ii]}avislitdh 
santi;  gnrutardh  prachuratardh  ye  apisrishteh,  adhihatejasvitardshcha 
dkdshddapl;  purasteshdm  pranito  'ham.  Techa  avochat  yat:  Br  CM  tat 
yat  tatra  samdcharitamasfi,  manushyesJm,  goshu,  pashusliu,  prithvlcanas- 
IKitivahiijaleshu ,  satyameva  prahruhi,  yatah  ctasmdt  satyena  shahyate 
samuitaritum.  Pashchdt  sdnandah  sambhlto  'ham,  yat  vriddhayo  muh- 
tdtmandn  sdhshin  daduh,  yadasau  pdpaTi  na  hritavdn.  Pashchdt  Horm- 
mijda  uvdcha  data.  21,13.  D.  iuu]  K.q  adds  ^.  22,3.  K-.q  lias  «o  for 
au.     22,5.  Koo  omits    J.     22,8.  K.q  omits  final   ).    23,5.  D.  J-lQ^C^'i)  * 

18 


138  Ard&-Viraf  CI.  25-29. 

-K  >*o-o  vy^  »^^  ^  ^y*^^  '  ^^-<j-«o)^.  -Hj^  '''^  ^)K)-^ 


yaklisenuned,  25  dakyd  yoslidasar  va  yazisbno  amat,  pavaii  ham- 
giinak,    Yadadan-minishnyish  vaduned,  liamak  li  kliavitunam. 

26  Ya  amat  zak  sakhiin  yashammiind,  zofar  namaz  yedrund  val 
dadar  Auharmazd.  27  Va  akhar,  Srosh-yasharubo,  piiiizkaryish  va  tag- 
diliryish,  vadard  val  denman  giis-i  vastarg.  28  Piruz  yehevimad  gad- 
man-i  shapir  dino-i  Mdzdaijasndn! 

20  Frajaft  pavan  driid  va  sliadih  va  rdmishn. 


I 


CI.     25,  1.  D.  Ho   A.M^  .       28,  4.  D.  om.       28,  6.  end  of  Pazand  iu  Hig  ;    K20  adds 

the  tale  of  G6slit-i  Fryano  follows  immediately,    two  lines  being  left  blank  in 
He,  one  in  Koj,  and  none  in  Kjo- 


i 


The  Book 


of 


Arda-Viraf. 


English  Translation  with  notes 

by 

M.  Hang,  Ph.  D. 


01)sefvatioiLs. 


"Words  printed  in  italics  are  not  expressed  in  the  original  text,  but  are  sup- 
plied, in  the  translation,  to  complete  the  sense.  AVhen  marked  as  parentheses, 
they  are  merely  explanations  of  the  preceding  words.  As  the  translation  is,  how- 
ever, not  strictlij  literal,  such  additional  words  as  pronouns,  particles  and  the  verb 
'to  be',  which  are  clearly  understood  in  the  original,  are  not  ita
