# Establish — arda-wiraz-004: chapters 4–4 of Haug & West 1872

The pages are in source/pages/n<leaf>.jpg (leaf = printed page + 101). Each page has, top to bottom: the
Pahlavi text in Pahlavi type with small sentence numbers inside the lines; a rule; Haug's Roman reading of the
same sentences, numbered the same way; the manuscript variants in small type. The running head names the
chapter and sentences on the page ("Ardâ-Vîrâf IV. 12–30"); a new chapter has a centred heading "Chapter N."
in both the Pahlavi block and the Roman block.

The print numbers its chapters in Roman numerals (Chapter II., Chapter XLV.). This part starts at the heading for
chapter 4, on or just after leaf n117, and ends with the last sentence of chapter 4 (the line before the
heading for chapter 5).

You write two files and then pin them (`python3 ../run3/r3.py pin arda-wiraz arda-wiraz-004`).

## 1. source/established/arda-wiraz-004.txt — Haug's Roman reading
Read the Roman block of each page from the image (Read the page file; crop and enlarge with Pillow where a
letter is unclear). The OCR below is a help for the words only: its accents are wrong almost everywhere, so
every letter with a mark (â ê î ô û, ŏ, ḍ, sh, ch, kh) comes from the image. Copy exactly what Haug prints,
including his hyphens and his -i; words he sets in italics (not in all his manuscripts) are copied without any
mark. Leave out the variants at the foot.
Format, one sentence per line:
    # label: Chapters 4–4 · <six words or fewer saying what happens, in plain English>
    # leaves: <first leaf>-<last leaf>
    4.1<TAB>Va akhar …
    4.2<TAB>…
The label is what the reader sees in the library, so make it say what is in these chapters (for the hell
chapters: whose punishment, e.g. "Chapters 24–27 · Hell: false measures, bad rulers, the slanderer").

## 2. source/established/arda-wiraz-004.cut.json — where each sentence's Pahlavi sits
`python3 tools/sheet.py <leaf> …` writes numbered sheets to drafts/_sheets/ (one strip per printed line, L0 at
the top; the word shapes of each line boxed and numbered from the RIGHT, 0 first). Read them and write:
    {"leaves": {"117": {"lines": [6, 7], "num": {"6,0": "4.1", "7,4": "4.2"}, "drop": ["7,9"]},
                 "118": {"lines": [0, 1, 2, 3, 4, 5, 6, 7], "num": {…}, "drop": [...]}}}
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
Chapter  IV. 

-^h^  -fi^e)  ■'■^-^  m  ^  2  M^ooe))  ^f^e)  im^^  -<^«y  ^ 


22  At'asli   farmud  aigh:  Yaityuned    dapiro-i  danak   va   farzanako. 

23  Afshan    yaityund   dapir-i  frasakht-i    farzanak,    va  levin  yettbunast; 

24  va  kola  maman  Viraf  guft,  dmst,  roshan  va  gu-vajar  nipisht. 

Chapter  IV. 

1  Afash  aetuno  farmud  nipishtano  2  aigh:  Pavan  zak-i  fratum 
lelya,  li  val  padirak  bara  mad  Srosh-yashariibo,  va  Ataro  yedato;  3  afasli 
val  li  nasadman  yedrund  homaud ,  va  guft  4  aigh:  Dmst  yatund  ho- 
manih  lak,  Arda  Viraf,  amatat  liavandich  yatund  daman  la  yehevund. 
5  Li  guft :  Petkliambar  bomanam.  6  Va  akhar,  piruzkar  Srosb-yasharubo, 
va  Ataro  yedato,  zak-i  11  yadman  fraz  vakbdund.  7  Fratum  gam  pavan 
humat,  va  dadigar  gam  pavan  liukbt,  va  sadigar 


III.  22,7.  K,o    J.       24,  1.  all  om.      24,  3.  K,o  om. 

IV.  2,4.  K,o^^.        3,  4.  K.,0    0»-f?  •       3,  7.  only  in  H.j.       4,  4.  D.   U0,^jA>. 
4,10.  U.  H,7    ^)^))^00' 


Arda-Vinif  IV.  8-14.  17 


-o«>*  ^)))^  -"rei)  )ie)  ^)  ti^  )jM)»  )rO(^  ^^  ^nro)^  ^rei) 


giim  pavan  huvarslit,  fraz  val  CMiiiivat  puhal   mad   hymauam-i  kabed- 
panak-i  amdvand  Auharmazd-</«fo. 

8  Amat  val  tamman  fiaz  mad  liomanam ,  0  afam  kliaditund  zak 
vadardakdn  riiban,  amatshan  yin  zak  III  lelya-i  7iakhust,  rubano  pavan 
balino-i  tanii  yetibunast,  10  va  zak-i  gasanik  gubishn  fjuft:  U  'Ushta 
ahmai  yahmai  ushta  kahmrdchid';  aigh:  Naduk  valman  mun  min  zak-i 
valman  nadukih,  kadarchai  nadiikih.  12  Afash  yin  zak  111  shap,  zak 
and  nadukih  va  asanih  va  khubth  mad  yokavimuned,  13  chand  hamak 
nadukih  zyash  pavan  stih  khaditund;  14  chigim  gabra-l  miin  vad  pavau 
Hih  yehevund,  azash  asantar  va  basimtar  va  khiiramfav  yehevund. 

lY.  7,20.  Koj  has  ^  for  j.  7,22.  J  onlv  in  Koq.  7,23.  so  in  all,  but  oft*.'!i 
written  ijunw;  the  Idlidfat  J  ought  to  be  added.  7,25.  Koo  omits  final  ^. 
9,4.  K,o  U}^^^).  9,  11.  Koo  adds  final  ),  10,2.  K.:„,  K-.g  omit  j.  10,5. 
Keo  adds  final  ).  U.  quoted  from  Yasna  XLTIl.  1.  12,  11.  all  omit,  but  Deiri. 
inserts.  12,12.  may  be  read  aahash.  to  him',  if  )  he  omitted;  Hu  hhush. 
r-ans.  Siikhiau.  H,  G.  11,7     -WfQ)  .       14,12.  only  in  D.  Hjy. 

3 


18  Arda-VIrAf  IV.  15—22. 

6*0  ^))^oo  -^  rvo  ->5^)  T^  ))P  Vi'eji^sj^ 


15  Pavan  atishbam-i  sadigar,  valman  riibano-i  yasharubano  yin 
aurvar  boi-i  basim  bara  gasht]  10  afash  basimtar  inedammunast  zak 
hot  chigiin  harvist  bo-i  basim,  zyash  pavan  zivandakan  pavan  vtnik 
madam  vazlunto;  1  <  va  zak  boi  vad  min  rapituvintar  runo,  min  nemak-i 
Yadadan,  bara  ydtuned. 

18  Afash  zak-i  nafshman  dino  va  zak-i  nafsliman  hunislmo  kanik 
kerp-i  naduk,  pavan  khadttuntano-i  hu-rust,  aigh  pavan  frarimih  rust, 
yekavimlinad ;  19  fraz-pestan,  aigliash  pestan  lakhvar  yetibunast,  -  i 
dil  va  jdn  dost ;  20  munash  kerp  aetCind  roshan  chigun  did  hu-dosh- 
aktar,  nikirishn  avayishniktar. 

21  Va  purstd  zak-i  yasharubano  ruhdno  min  ?.ak  kanik  22  aigh : 
Lak   mun 


IV.     15,  8.  K20  om.       15,  12.  Hi7    C^X^)  •       16,  4-5.  Koo  5)i    J^S    ).        16,  14.  su 
in  K20,  K26;  ^)Y)  i"  D.  Hs,  11,7.        16,16.  linal  j  ouly  in  ll^.        17,  12.  Kjo, 

K26      ^))COO*  ^^'  ^'    -^-O'    '''■-''     °""*^     ^"'^^     1*  18,13.    K.,(,  ,    K;6     "J))?^-^' 

18,14.  f^pii  in  all  but  H,7.  19,7—10.  fQ)W^  Y^Yxl,^  '"  •^'''  ^^i»  dlnmy 
dost.  Sans,  dirghamitrah ;  Dest.  suggests  fQ))V  ))^  )  JAi  .  20, 3.  K-..,, 
omits  final  J.     20,8.   Kjo  ^}^a)  ;   K.e  ^J^A) .     21,5.  K.^o,  K^e  omit  final  ). 


Arda-Viraf  TV.  23-28.  19 

t>*o)i5  ,^e))  J^-^  1  )fv  ,^ej)  J^-^  w3  ^-^^ej  -k^^  23 
•^1^^y  ^)j  ^^^^M  ^o»  -fiT)**  ^M)^3  -x^a^a  W^  28  ©  j^55^ 


homanyih  ?  va  miin  nafshman  homanyth  ?  mimam  akaraz,  pavan  zi- 
vandakdn  stih.,  hich  kaiitk  nadukuktar  va  hu-chthartar  kej'p  min  zak-i 
lak  la  khaditund. 

23  Afash  pasukho  dad  zak-i  nafshman  dino  va  zak-i  nafshman 
kunishno,  24  aigh:  Li  kunisJin-i  lak  homanam^  yiiddn-i  khup  mwMw-i 
khup  gubishn-i  khup  kitnishn-i  khup  dino.  25  Kamak  va  kunishno-i 
lak  rai,  amat  li  aetuno  mas  va  shapir  va  hii-boi  va  piruzkar  va  avi- 
besh  homanam ,  chigun  lak  medammuned.  26  Maman  lak,  pavan  stih, 
gdsdn  srud,  afat  maya-i  vch  yezbekhund,  afat  atash  pahrikht;  27  afat 
gabra-i  yasharubo  shinayinid,  mun  min  arik  fraz  mad,  mim  min  nazdik. 
28  Amat  li  farpih  yehevund  homanam ,  afat  farpahitar  kard  homanam ; 


IV.     22,8.  K20,  K26  -W^^-        -2,9.  Hi7  ^^p.        22,11—19.  only  in  H,8,  K;o, 
K,,6 ;   but   Koo  has   yo^)%)^    before    ~iif^     ))^ .  23,  8.   J    only  in  H17. 

24,  3.  J  only  in  K20,  K26  ;  K20  prefixes  f^C^^JJ  and  adds  final  ),  24,5.  K.o 
^^yo,  24,  6.  He  -iy^y  ;  H,8  Pa/,  om.,  Sans,  he  stmdara.  24,8,  12. 
K20  adds  final    ^.        26,4.  II, 7  ^f^  .        26,5—6.  His  (liMshni  dad.       28,7. 


20  ArHA-Tiraf  IV.  20. -V.  1. 

iiej  <:€^  t  '^^    -^^y^  ^)5  V-^y*'^-"  ^o»  -f,^^  ^i^ns  -^^^y-" 

