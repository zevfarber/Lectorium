# Establish — arda-wiraz-028: chapters 99–100 of Haug & West 1872

The pages are in source/pages/n<leaf>.jpg (leaf = printed page + 101). Each page has, top to bottom: the
Pahlavi text in Pahlavi type with small sentence numbers inside the lines; a rule; Haug's Roman reading of the
same sentences, numbered the same way; the manuscript variants in small type. The running head names the
chapter and sentences on the page ("Ardâ-Vîrâf IV. 12–30"); a new chapter has a centred heading "Chapter N."
in both the Pahlavi block and the Roman block.

The print numbers its chapters in Roman numerals (Chapter II., Chapter XLV.). This part starts at the heading for
chapter 99, on or just after leaf n232, and ends with the last sentence of chapter 100 (the line before the
heading for chapter 101).

You write two files and then pin them (`python3 ../run3/r3.py pin arda-wiraz arda-wiraz-028`).

## 1. source/established/arda-wiraz-028.txt — Haug's Roman reading
Read the Roman block of each page from the image (Read the page file; crop and enlarge with Pillow where a
letter is unclear). The OCR below is a help for the words only: its accents are wrong almost everywhere, so
every letter with a mark (â ê î ô û, ŏ, ḍ, sh, ch, kh) comes from the image. Copy exactly what Haug prints,
including his hyphens and his -i; words he sets in italics (not in all his manuscripts) are copied without any
mark. Leave out the variants at the foot.
Format, one sentence per line:
    # label: Chapters 99–100 · <six words or fewer saying what happens, in plain English>
    # leaves: <first leaf>-<last leaf>
    99.1<TAB>Va akhar …
    99.2<TAB>…
The label is what the reader sees in the library, so make it say what is in these chapters (for the hell
chapters: whose punishment, e.g. "Chapters 24–27 · Hell: false measures, bad rulers, the slanderer").

## 2. source/established/arda-wiraz-028.cut.json — where each sentence's Pahlavi sits
`python3 tools/sheet.py <leaf> …` writes numbered sheets to drafts/_sheets/ (one strip per printed line, L0 at
the top; the word shapes of each line boxed and numbered from the RIGHT, 0 first). Read them and write:
    {"leaves": {"232": {"lines": [6, 7], "num": {"6,0": "99.1", "7,4": "99.2"}, "drop": ["7,9"]},
                 "233": {"lines": [0, 1, 2, 3, 4, 5, 6, 7], "num": {…}, "drop": [...]}}}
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
Chapter  XCIX.    . 

)  -   )*',-^^t   )   >*0^  >*0)V^  -"Yy   ^MrQ)^3^   ^'^  ^    ^ 

fjirdno  padafras  yedrimed  ? 

3  Yemalelimed  Srosh-yasharubo,  va  Ataro  yedato,  4  aigh:  Denman 
ruban-e  valmanshdn  darvand  gahrd  va  nesliman  mwishdn,  pavan  stih, 
nasdt  pavan  vandskduh  jald ;   5  va  bavrak-i  maydili  yin  mayd  %ek- 
telwiclj  I)  va  avdrlk  ddm-i  Auharmazd  makliitiuid  va  zektelund. 
Chapter  XCIX. 

i  Va  hdvandich  kabcd  khaditund  niban-i  darvandan  gabraan  va 
neshmanan;  2  va  sahmgim-i  himgun-\  reshkun-i  pur-anakih-i  kabed- 
dard-i  tarik-i  yin  diishahii  zakham  va  padafras-^  guiiak  gunak  hamai 
yedriind. 


XCVIII.    2, 12.  K,o    omits    final   ^.        4,3.    K,o    omits    J.        4,4.    Hig    (ji    --^    ^^j . 

4,  6—7.  IIis  om.      4,  9.  Hi,  A:e  =    ^^.        4, 11.  Hig  sendiga  =  ^J>)ij3  5 

K-'o   "^tyrtD*      -i' 12.  K>o  a«Ji)).      4,  12.  — 6,  7.  Hi8  rm  ms  rekhta,   Sans. 

midchatvacham  praclmrataram  Kdicliikshepa.      5,  2.  j   only  in  Kjo.      6,  3. 

KoQ  omits    J . 
XCIX.    1,  1-2.  His  cm.        2,  1.  D.  )f,      2,3.  K,o  has  )   for    i.     2,  13.  D.  omits  j. 


132  Arda-Viraf  XCIX.  3-11. 

)r^^  r^-Ki  ,i>o-f  m  iroo^i^  )n^y  ^nro)^  ^n^^  3 

V)**  ^Mro  )r'"^a  1^  ro^^r*  !P_j*rQ)  m  roo)^  yi)y^ 

;ff  ^  ))^  ii  <»  V)**  ^))ro  ,^r  rns^^y*'  -^^ip  )  -Hy^  j^  )  io 

0%  M^)v^^  ^^w»  -o^^ej^a  t  ^o*-^  )  ^^  )^^^  )>')*' 

3  Adinam  khadUund  rahdndm  mdnshdud  pavan  mikh-i  daiin 
ziibdiid  randtd  yekavimimad ;  4  va  yin  dushahu  nikimsar  fiod  liamai 
vazluncl  liomand ;  5  va  shedaan  pavan  shanak-i  asinin  hamdk  tanu-i 
valmanshan  hamai  Miefrimd. 

6  Afam  pursid  aigli:  Denman  rubdndno  zak-i  mm  homand? 
7  afshdn  maman  vanas  kard,  mmishdn  ruhdno  dngun  giran  padalras 
yedruned  ? 

8  Yemaleliined  Srosh-yashaiubo,  va  Ataro  y^dato,  9  aigh:  Den- 
man ruban-^  valmanshdno  darvandan  munshan,  pavan  stih,  yin  khu- 
dayan  aburd-farmano  yehevimd  liomand;  10  va  yin  sipdh  va  gurd-i 
khuddijdn  ddshman  ychcvund  humatid.  11  Kevan  latamman  angun 
giran  dard  va  zakliam  va  padafras  avayad  yediiintano. 


XCIX.  3,  1.  D.  Ill,  i^O**  3,2.  Iv,o  P^i.  3,3.  D.  has  J  for  )yo.  3,3,4.  K,o  omits 
final  ).  3,  G.  J  only  in  D,  3,8.  K.,o  omits  final  ^.  3,9.  His  rust,  Sans. 
nihshipldh.  4,  3.  D.  Hq  add  final  ^ .  5,4.  K^o  omits  J .  5,  G.  K.o  -U)p. 
5,10.  D.  has  5  for  ^J  Koq  adds  final  ).  C,  5.  K,o  ^))^«  «,  0.  — 7,  1. 
K,o  om.  7,  5-7.  K.o  )^  5^^  )^  )^)^y  )  ^A^  *  '^'  '^^  ^^'-»  °°"^^  "'♦ 
9,  4.  K,o  omits  final  ) .    10, 1—9.  Hig  om.     10,  4.  only  in  Koq.     11,  5—6.  K,o  om. 


Arda-Yiraf  C.  1-5.  ]33 

Chapter  C. 
^^^5  )  ^li^^OO)  -^^  -"-f^^^  ->-^^  -^^  ;ff  tiii  ^^  ^^)'  ' 

Chtapter  C. 

1  A'linam  khaditimd  Ganrak-minavad-i  piir-marg-i  gehaa-maren- 
chinidar-i  dush-dmo,  2  mun  yin  dushahti  val  darvandau  afsos  va  I'esh- 
kharish  haraai  kard,  va  fjuft  3  aigh:  Maman  rai  lakhmaycl-i  Auhar- 
mazd  liamai  yashtamuiu'd,  va  kar-i  li  yadiined?  4  7ja  pavan  dadar-i 
nafshman  la  mtned,  va  kamak-«  li  varzed?  5  Angiiu  kabed  afsoskar- 
yisb  val  darvandan  hamai  drdtd. 


2,1.  D.  P^J**.  2,8.  D.  Hg,  K  0  -1(^^-*00^5  ^is  ridri,  Sans,  iipahdsijam ; 
Pers.  ^JX^  or  J^s  'beard'  +  yXyia.  or  ^Jvi>-  'a  butt';  compare  jX^jj 
^tXxi:^,  ijiov  StU-i-  and  jixj,.^  Tid^kh..  2,12.  Koo  adds  final). 
3.  4.  or  lakJimak-i;  K,o  J))A>).  3,  8.  Koo  om.  ii,  9.  4,  3.  Kjo  omits  j. 
4,1—2.  His  farma  men  kard,  chuu  ta,  Sans,  ddesho  madi)jo  vihifah,  yaf 
yuslmdbMh.  4,  6.  Hjg  kunashnu  4,  8.  D.  Koo  omit  J ,  5,  7.  Hi,  adds  in 
pddadiMshni  andd  rislitdkheza,  ezh  a  gesh  kunashni,  ardmishniJid  pidtrid  ; 
ke  men  parastad  ash  pddadiMshni  doshakha ;  ash  pas  snd  horn  men  Adar 
yazda;  vaem  dida  [one  line  partly  cut  off  by  the  binder]  tiimUum  doz- 
hakha;  vaem  ava  sihast ,  chCin  chdhe  ke  snd  hazdr  nezhaa.  Vatm  tdrikl 
ava  s'lhast,  ku  agar  hamd  hcjam  khuska  andar  geha  avar  it  dtash  nihdd, 
andar  a  tiimitum  dozhakha  chand  muste  roshani  tie  bahod.  —  Sans,  tadi- 
ddnim  piiyam  enam  prasddaddnan  ydvat  shavotthdnan^  tasmdtsiuydt  karm- 
manah,  nirdnandatayd  pratikiirnte;  yo  mdm  drddhayati  tasya  prasddo 
narakam ;  pashchdt  prachalito  'ham  Adarena  wjdena.    Ahan  dadarsha 


134  Arda-Yiraf  CI.  1-5. 


