# Establish — arda-wiraz-017: chapters 51–54 of Haug & West 1872

The pages are in source/pages/n<leaf>.jpg (leaf = printed page + 101). Each page has, top to bottom: the
Pahlavi text in Pahlavi type with small sentence numbers inside the lines; a rule; Haug's Roman reading of the
same sentences, numbered the same way; the manuscript variants in small type. The running head names the
chapter and sentences on the page ("Ardâ-Vîrâf IV. 12–30"); a new chapter has a centred heading "Chapter N."
in both the Pahlavi block and the Roman block.

The print numbers its chapters in Roman numerals (Chapter II., Chapter XLV.). This part starts at the heading for
chapter 51, on or just after leaf n180, and ends with the last sentence of chapter 54 (the line before the
heading for chapter 55).

You write two files and then pin them (`python3 ../run3/r3.py pin arda-wiraz arda-wiraz-017`).

## 1. source/established/arda-wiraz-017.txt — Haug's Roman reading
Read the Roman block of each page from the image (Read the page file; crop and enlarge with Pillow where a
letter is unclear). The OCR below is a help for the words only: its accents are wrong almost everywhere, so
every letter with a mark (â ê î ô û, ŏ, ḍ, sh, ch, kh) comes from the image. Copy exactly what Haug prints,
including his hyphens and his -i; words he sets in italics (not in all his manuscripts) are copied without any
mark. Leave out the variants at the foot.
Format, one sentence per line:
    # label: Chapters 51–54 · <six words or fewer saying what happens, in plain English>
    # leaves: <first leaf>-<last leaf>
    51.1<TAB>Va akhar …
    51.2<TAB>…
The label is what the reader sees in the library, so make it say what is in these chapters (for the hell
chapters: whose punishment, e.g. "Chapters 24–27 · Hell: false measures, bad rulers, the slanderer").

## 2. source/established/arda-wiraz-017.cut.json — where each sentence's Pahlavi sits
`python3 tools/sheet.py <leaf> …` writes numbered sheets to drafts/_sheets/ (one strip per printed line, L0 at
the top; the word shapes of each line boxed and numbered from the RIGHT, 0 first). Read them and write:
    {"leaves": {"180": {"lines": [6, 7], "num": {"6,0": "51.1", "7,4": "51.2"}, "drop": ["7,9"]},
                 "181": {"lines": [0, 1, 2, 3, 4, 5, 6, 7], "num": {…}, "drop": [...]}}}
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
Chapter  LI. 

,^^  ^P  )fi  ^))  -0^))  ;ff  ))^  ff  '^  ^^m  -To*  3 

nakhiin,  liamai  khefrund ;  3  va  shedaan,  min  akhar,  pavan  mar-i  shapdk 
liamai  makJiUund  nthip  hamai  kard. 

4  Afam  pursid  aigh :  Denman  tanu  maman  vanas  kard  ? 

0  Yemaleliined  Srosli-yasharubo,  va  Ataro  yedato ,    G   aigli:   Den- 
man ruban-i  valman    darvand   gabra   munash,    pavan   stih,    saman-i  vi- 
mund-i  kliadiliano  spokht,  va  pavan  zak-i  nafshman  vakhdimd. 
Chapter  LI. 

J   Afam  hhadUund  ruhdno-i  gabra-I  2  muu,  pavan  shanak-i  asmt?i, 
giislit-i  min  tanu  hamai  kashid,  val  khiirdano  hamai  yehabund. 

3  Afam  pursid  aigh:   Denman  tanu  maman  vanas  kai'd ,  man  ru- 
ban  angun 

L.  3,7.  His  Sans.  Tcflslmavarndh ;  see  XXVIIl.  2.  and  LH.  2.  f5,  9.  D.  has  ^ 
for  ^.  3,  10.  His  5e^/<,  Sans.  ?«)%?««.  6,  13.  His  ^)5^i5  5  I^'-'g  ^)^i5 ', 
His  translates  6, 10—18  by  Sans,  anyasya  slmdgrihUd  pashchdt  asau  mr'dah 
tatastena  svaktyd  shndgriMtd. 

LI.  1,2.  K,o  ^5.  1,3.  K20  •i>*»lV«  2,4,  KiG  )y^Ai  .  2,5.  Koq  omits  J. 
3,  8.  K.>o  om.      3,  9.  D.  adds    ^\)  . 


go  AnU-Vtraf  IX  4.-LII.  7. 

Chapter  Lll. 

J  ii^  )  ^ij^j^  j^^^  )^  3 ^-^  j^P  ^j^ro)^  -fey  i 

6%  ^1^  -0^))  Tff  ))^  ^r  tit  ^^Ma  -fo*  3 

padafras  yedruned  ? 

4  Yemaleluned  Srosli-yasliarubu ,  va  Ataro  yedato,  5  aigh:  Den- 
man  rfiban-i  valman  darvand  gahrd  muniish,  pavan  stih,  zlnhdr-i  kadba 
levatman  ansliiitaan  kard. 

Chapter  Lll. 

1  Afam  kliaditiind  ruban-i  gabra-J  2  mun  fakbiz-i  sJiapdk  va  tir 
va  sang  va  kardam  hamai  spurdand. 

3  Afam  pursid  aigli:  Denman  tanu  maman  vanas  kard? 

4  Yemaleluned  Srosli-yasharubo,  va  Ataru  yedato,  5  aigli:  Denman 
ruban-i  valman  darvand  gabra  mun,  pavan  stih,  mitro-diuj-i  kabed  kard; 
G  va  mitro  druklit  levatman  yasharuban,  va  levatman  darvandan;  7  maman 
kola-II  mitro  ait,  liam  madam  yasbaruban,   va  ham  madam  darvandan. 


LI.     5,6,  D.  om.       5,10.   )juyuj3  in  all  but  His;   J  only  in  IC>6. 
LII.     1,4.  D.  omits    \.     2,3.  His  gives  no  Sans,  for  this  sentence;  see  XXVIII.  2 
and  L.  3.      5,  3.  K^-o  lias  }   for  J ,      5,  4.  K^o  i)  , 


Arda-Vhaf  Lin.  1-7.  81 

Chapter  LIII. 

0*0  ^!^)  ywy  ^^  (g  ^^)e)  ^ait'c^  -'^ey  ^e>o»)  ^-^  -'^^•^  )  3 
W5-x3  -"^  ))e)  ^-^  -^  ^  ^))^oo  ^-^  -^^^  )  i^wi*  5^rt)  -^-^ 


Chapter  LIII. 

1  Va  akliar,  Srosh-yasliarubo ,  va  Ataro  yedato,  yadman-i  li  fraz 
vakhdiind;  2  va  li  pavan  Chakat-i-Daitih,  azir-i  Chinuvat  puhal,  yin 
viydvdn-I  yedruml;  3  va  miydn-i  %ah  imjdvdn,  aztr-i  Chinuvat  puhal, 
yin  zamik,  dushahu  numiid. 

4  Akharman  va  shedaau  va  drujan  va  avarik  kabed  ruban-»  dar- 
vandan,  min  zak  jinak,  garzishn  va  kala  zak  yatund,  5  i  zyam  pavan 
and  dasht  aigh,  liaft  keshvar  zamik  jundinand  mun  zak  vang  va  gar- 
zishn ashnud,  dekhlund  homanam.  6  Afara  val  Srosh-yasliarubo ,  va 
Ataro  yedato,   khvahishn  kard,   7  aigham 


LIII.  1,8— 9.  Kio  K)  ^  -^3  .  2,  1-3.  altered  from  J^  f^^  in  Hg,  K.q;  D. 
O)  )^^  5  ^-'6  J)  j  Hi8  u  man,  Sans,  ahanclia.  2,  7.  K.q  omits  medial  ^ , 
2, 10.  — 3,8.  only  in  Hg.  4,  9.  He,  Koe  have  )  for  J.  4,  11.  K,o  om.  5,4. 
Z»  ana,  and;  or  hand,  Syr,  \2(t\.  5,10.  so  in  K20,  Kog;  D.  He  ^)f(j)(^'i 
H18  chandanid,  Sang,  akampitd;  compare  Pers.  (jcXajLaas*  and  Z,  ytiz. 
6, 6.  Kj,  adds  ^^u .       7, 1.  D.  K20  omit   ^, 


82  Arda-VIrAf  LIII.  8.— J.IV.  4. 

e%  -^1^^  ^1V-^1  ViP V  >*00)^  ^-f)^  ■'^-^  "^f  o»ie)  o*^)  -*"^^  ^ 
Chapter  LTV. 

latamman  al  yedruned,  va  laklivar  varded. 

8  Ya  akhar,  Srosli-yasharubo,  va  Ataro  yedato,  val  li  guft  9  aigh: 
Al  dekhliin !  maman  lak  rai  akaraz  min  latamman  bim  la  yehevuned. 
10  Va  min  levtno  vazlund  Srosh-yasharubo  va  Ataro  yedato;  11  ?;a 
min  akhar,  avi-bimyish  li,  Arddt  Viraf,  fraz  val  zak-i  tomik  dushaM 
andaruntar  vazlund  homanam. 

Chapter  LIV. 

1  Afam  khadttund  zak-i  sej-homand-i  bimgun-i  sabmgun-i  kabed- 
dard-^■  pur-anakih-i  gondak  tartum  dushahu.  2  Va  akhar  andeshid  ho- 
manam aetun  medammunast,  3  chigtin  chah-I  mun  hazar  vaz  val  bun 
la   yamttined;    4  va 


LIII.  7,7.  His  vardan,  Sans,  vydvarttasva ;  all  others  ^j.  9,1.  D.  om.  9,3. 
K,o  hits  y  for  p).  10,1—2.  Kjo  om.  11,1.  K26  om.  11,6.  perhaps  au 
for  3il  ^  ^M.        11,  10.  K.o  omits   J.       11,  11.  K,o  -fj^-f)^  • 

LIV.  1,  2.  K,o  ^5  J  H18  adds  rva  =  ^Ip .  1,  5.  Hg,  K.o  have  5  for  J . 
1,8.  K20  omits  J.      2,5.  K20  adds  final    f.      4,1.  K20  om. 


Arda-Viraf  LIV.  5  —  11.  83 

I  ^nro)^  -»*^  -^i^  f^i  ^)  W  ^  ^  ^^x^^  ^  ^'^^  ""-^^ 
tLj**^  y,   i5  ^  -J  O)^  ^  li   ^)n>ri  V)  ^)i)H5 

flmat  hamak  chiba-i  yin  gehan  ait,  hamdk  yin  gondaktum-i  toniik 
dushahii  madam  val  atasli  hankhetund,  akaraz  hoi  Id  yehahuncd;  5  va 
tanidich  min  gosh  vad  chashm,  va  chand  bush-i  asp-1  madam  mui 
yakhsenmied,  6  angiin  kabcd  7n«r«fc  riiban-i  darvandan  yin  ?/e/ca^;^m^mfZ, 

7  va  khaduk  val  valman  tanid   la    khaditimd,    va   kala   la   ashnuvand; 

8  kola  khadih  pavan  ana  yakbsenuned  aigh:  Taninha  homanam.  9 
Afshan  tomik-/  tarikih  va  qondakth-i  bimgunih-e  zdkham  va  padafras-i 
giinak  gAnak-i  dushabu,  10  aigb  mun  and  yom  pavan  dusbabu  yehe- 
vuncd,  vang  vaduned  11  aigh:  Hdvandich  la  bundak  safe  9000 

LIV.  4,  4.  Hb  has  A  for  J",  all  others  omit  it.  4,  8.  K20  •Mi)^.  4,  10.  Koq  omits  J. 
4,  16.  D.  H18  have  ^  for  5,  4,  18.-5,2.  His  hi  na  diked  tandizha,  Sans. 
kimapi  na  hibhartti  tejomayam  ujvalam.  4,19.  K20  adds  ^^j^.  5,1. 
K.o  J.  5,  2.  K20,  K26  O^)^*  5,  9— 10.  HiR  -J^^U  asezhc,  Sans,  shud- 
dhaye  amrifi/mnafdm.  5,  9.  Hg  has  \  for  j .  5,  10.  D.  A^idiJ .  6,  3. 
H18  margh,  Sans,  mrityumatdm.  «,  7.  D.  has  ci^  for  t.  7,4.  Hjs  om. 
9,2.  D.  has  )  for  J.  9,4—5.  K,o  J.  9,6.  K.,6  omits  J.  9,7.  Hjg,  K.s 
p3  .  9,  8.  K26  om.  10,  2.  K20  om.  10,  3.  His  ai,  Sans,  sadaiva  tishthanti 
for  10,3—7;  perhaps  -Ai^  is  miswritten  for  AWV?  as  both  are  represented 
by  Paz.  e.  10,7.  D.  has  ^  for  r^ .  11,2.  compare  Pers.  \%XSb  .  ll,b. 
Hi,,  Hos  om. 


84  Arda-Yiraf  LY.  1-2. 

<?o  ^n^-oo  -^  ^  n)c^  fir  fi  r^^}^  ^)*o 

