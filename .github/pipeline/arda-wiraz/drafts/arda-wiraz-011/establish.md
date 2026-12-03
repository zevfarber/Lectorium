# Establish — arda-wiraz-011: chapters 18–21 of Haug & West 1872

The pages are in source/pages/n<leaf>.jpg (leaf = printed page + 101). Each page has, top to bottom: the
Pahlavi text in Pahlavi type with small sentence numbers inside the lines; a rule; Haug's Roman reading of the
same sentences, numbered the same way; the manuscript variants in small type. The running head names the
chapter and sentences on the page ("Ardâ-Vîrâf IV. 12–30"); a new chapter has a centred heading "Chapter N."
in both the Pahlavi block and the Roman block.

The print numbers its chapters in Roman numerals (Chapter II., Chapter XLV.). This part starts at the heading for
chapter 18, on or just after leaf n150, and ends with the last sentence of chapter 21 (the line before the
heading for chapter 22).

You write two files and then pin them (`python3 ../run3/r3.py pin arda-wiraz arda-wiraz-011`).

## 1. source/established/arda-wiraz-011.txt — Haug's Roman reading
Read the Roman block of each page from the image (Read the page file; crop and enlarge with Pillow where a
letter is unclear). The OCR below is a help for the words only: its accents are wrong almost everywhere, so
every letter with a mark (â ê î ô û, ŏ, ḍ, sh, ch, kh) comes from the image. Copy exactly what Haug prints,
including his hyphens and his -i; words he sets in italics (not in all his manuscripts) are copied without any
mark. Leave out the variants at the foot.
Format, one sentence per line:
    # label: Chapters 18–21 · <six words or fewer saying what happens, in plain English>
    # leaves: <first leaf>-<last leaf>
    18.1<TAB>Va akhar …
    18.2<TAB>…
The label is what the reader sees in the library, so make it say what is in these chapters (for the hell
chapters: whose punishment, e.g. "Chapters 24–27 · Hell: false measures, bad rulers, the slanderer").

## 2. source/established/arda-wiraz-011.cut.json — where each sentence's Pahlavi sits
`python3 tools/sheet.py <leaf> …` writes numbered sheets to drafts/_sheets/ (one strip per printed line, L0 at
the top; the word shapes of each line boxed and numbered from the RIGHT, 0 first). Read them and write:
    {"leaves": {"150": {"lines": [6, 7], "num": {"6,0": "18.1", "7,4": "18.2"}, "drop": ["7,9"]},
                 "151": {"lines": [0, 1, 2, 3, 4, 5, 6, 7], "num": {…}, "drop": [...]}}}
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
Chapter  XVIII. 

^ikJi  o»)e)  1^  ^  ->^-5  )^^)^  ))^  )j^y'^  -^oy^  i-^y  )  i 
)  ^j^  )  '^^■^^  ^r)a  ^^  Me)  3  0  ^^y*)  ^)p5)  5)^^  <;^^  2 

•^ci^  ■^)^)p^-»^  ■'^-^  )n^(x  ^^f  Ywr  ^)r^  ^Dfei)^  -fo*  g 

dush-humat ,   va  dadigar  ^^wm  pavan  dush-hukht,    va   sadtgar   pavan 
dush-Mvarsht,  28  z;a  chaharum  gam  val  dushahu  dtibarast. 

Chapter  XVIII. 

1  Va  akhar,  Srosh-yasliarubo,  va  Ataro  yedato,  zak-i  li  yadman 
fraz  vahhdimdy  2  amat  agazand  vazlund  homanam.  3  Pavan  zak 
khaduinak  sarmak  va  damak  va  khushkih  va  gondakih  khaditund,  4 
mwiam  akaraz  ym  still,  pavan  zak  khaduinak,  la  khaditund,  va  la 
vasliammimd.  o  Va  ainat  fraztar  vazlund  humanam,  6  afam  khaditund 
argond  dushahu  zofar,  chigun  zak-i  salimguntum  chali  pavan  tangtar 
bimgimtar   jiuak   frod   yedrund   yekavimunad ;    7   pavan   tarikih 


XVn.  27,  11.  D.  Hn,  K^o  ^^)» )  H17  also  prefixes  ^  4^)^^  •  27,  14.  Hie, 
K20,  K26  om.       27,  18.  Hi7  adds    w*.      28,  1.  only  in  H17. 

XYin.  1,12.  He  has    ^   for    ^ .       3,  6.  H17  4iJ"^i .       3,8.  Hig,  Koe    J^^i*^. 

4, 1.  B.   ^)^.       4,  3.  Koo  ))^ .        5,  1.  only  in  He,  Koe.       6,  2.    j^  in  all  but 

H17.      6,  2.    ^5  in  all  but  D.      C,  3.  D.  H^  K.»  add  J .     6,  3—5.  His   Sane. 
malinan  narakan  hlmopalam. 


50  Arda-Vfraf  XVIII.  8-13. 

■^^)y  m  )  8  ))^))a)  ^-*oo  «*)e)  ,^  m  )fi  ^^^^  ))^^ 

^K  ^'^^  -x^^^  -"15  1  10  ^-'oo  -^  n^))>*o  >*oreD^  -^o^^ 
0  5))^<x)  -^  -»i^  -fey  ^n)*o  -^  ^H5  ii  _)**_)**  _)"  ti!l 
o  ^i*e35^  ^3^  ,;(5^  5}e)>*o  )  ^jTC)*  )  ^)S^^  1M^^  )*to)v^  •'ly^y 


a^tun  tarik-i  mun  pavan  yadman  fraz  shayad  vakhduntano ;  8  va  pavan 
gondakili  aetun-i  kola  munash  zak  vad  pavan  ijC?ZiA;  madam  vazluned, 
bara  tukhshed,  va  hard  larzed,  va  bara  nefluned;  9  va  aetun  tang 
tangth  rat,  kola  kliadih  hastishn  yehcvuntano  la  shayad;  10  va  kola 
khadili  aetun  mined,  atcjh:  TanutJid  liomanam;  11  va  amat  III  yom  va 
shapdn  yebevund,  yemaleluned  aigh  9000  slianat  bundak  yehevund, 
afam  bara  la  shedkund.  12  Kola  jinak  aigli  k^mtar  khrafstar  kof  balai 
bara  yekaviraunSd,  13  va  val  ruhdno-i  darvandan  aetuno  sedkimd  va 
yansegund  va  shupand,  chigun  kalba  asazdk. 


XVIII.  7,4.  K20  omits  J.  7,10.  He,  K26  ^^JOT?  ^^i^'  ^'^  I^IKX'*  ^' ^*  °°^^ 
in  Hfi,  K26.  8,  6.  K20  omits  J^ .  8,  10.  K30  ^)y '  8,  12.  ^))33)  in  all 
but  H18,  K26.  8,  14— IG.  D.  om.  9,4.  D.  oni.  9,8.  P.  has  3  for  jj.  9,9. 
^^j^  in  all  but  D.  H17.  10,  G.  K20  om.  10,7.  K20  Jl(y))^«  H?  1-  only 
in  K20.  11,  G.  D.  adds  ^)U.  12,6.  His  haraf,  Sans,  sharlre.  13,3.  Koo 
omits  final  ^.  13,10.  compare  Pers.  t^i^>!^  y^ ,  13,13.  so  in  D.  He,  H17, 
K20;  K26  ^ii^Jdij;  H18  asajd,  Sans,  anurupitayd;  it  may  be  a  miswriting 
for  A^t))-**?    see  Midi.  VII.  29. 


Arda-Viraf  XVni.  14.  — XIX.  5.  51 

Chapter  XIX. 

lie)  »  ^)P-^<  JO  ^0)  m  ^^)^^  lo^j^)  j)^^-^  irO(2  ]^v 

))^  ^r  Vit  ^  )W5  Msty  1  jjy-HXX3V^  T^  ^^))e)  -^o*  4 
0%  ^)v^^  -o^^d^e)  y^jJ^*  )r)^  i^v  it^  ^1^  H3^n  ;ff 

14  Va  af«7?i   khvdrytsh  tamman   yin  vadard,   va  Srosh-yasharubo   hu- 
rust-i  ptruzkar,   va    Ataru  yedato. 

Chapter  XIX. 

1  Jinak-I  fraz  mad  homanam;  afam  khaditund  ruban-i  gabra-I, 
2  mun  riibdn  cMgiin  mar-I-i  frasipo  humanak,  pavan  nishim  yin  vaz- 
lund;  va  pavan  piimman  biriin  bara  yatuiid;  3  va  av dr  1  k  mavCm-i  kabed 
hamak  anddm  liamdl  yansegund. 

4  Afam  pursid  min  Si'dsh-ijasharubd ,  va  Ataro  yedato ,  5  atgJi: 
Denman  tanu  maman  vanas  kard,  mun  ruban  angim  giran  padafras 
yedrun^d  ? 

XVm.  14,2.  should  be  asam,  unless  ^  be  tbe  final  of  13,13.       14,3.  so  in  lln;  D. 

has  ^   for  JiO^  ;  His,  Kjo,  Kos  have  -*OyJt^;    He  writes  ^  over  -»0(3 . 

U^9_10.  K20  om.;    D.  puts  them   after   14,13.;   J   is  wanted  before  14,9. 
XIX.  2,2.  K20   adds  final    )y   H17  om.       2,3.  Hj,  om.       2,10.  D.  has    ^  for   ^, 

3.  2.  ^^  in  all  but  H17.      3,6.  H17  adds  ^)   J.      3,7.  K20  ^^p.     4,3-7. 

Hi,  om.      5, 1.  Hi7  ^j    all  others   )^. 


52  Arda-Viraf  XIX.  6.-XX.  5. 

,^e))  ^  -^)y  -X50»  8  ^)^  ^^))^  -ujtD  Me)  -o^i^  -^  ^)v^ 
0%  ^)P^^  -o^Jd^e)  i)*»^^  M^^  ^y  M^  9  ^M^-oo  n^ 

Chapter  XX. 

)))^  j^v  ^iT  w  -o^JJ  /ff  1)^  T^^*  tin  ^^))e)  -^o*  3 

6  Yemaleluned  Srosh-yasharubo ,  va  Ataro  yedato,  7  aigh:  Den- 
man  ruban-i  valman  darvand  gabra  raunash,  pavan  stih,  kun-marz  kard, 
8  afash  gabra  madam  nafsliman  tanu  shedMtid;  9  kevan  ruban  aetun 
girdno  padafras  yedruned. 

Chapter  XX. 

1  Jinak-I  fras  mad  homanam;  afam  khaditund  ruban-i  neshman-I, 
2  munash  rtni  va  palidih-i  marduman  taslit  tasht  val  khurdano  hamdt 
yehabund  homand. 

3  Afam  pursid  aigh :  Denman  tanu  maman  vanas  kard,  mim  ruban 
dngun  padafras  yedruned  ? 

4  Yemaleluned  Srosh-yasharubo,  va  Ataro  yedato,  5  aigh:  Den- 
man ruhdn-i  valman 


XIX.   7,  3.  J  only  in  D.  He.        7,  9.  Hn   ^fQ)  .        8,  6.  Kjo  has   ^   for  ^ .     9,  4, 

His  om.;  Kjo  jO^^*  *  A  j| 

.  D.  Hig,  K20,  K26    ,^.        2,4,   J    only  in  D.  Hn.       2,  10.      * 


XX.    1,  2.  D.  om.      2,  2 

K20   ^-^J^*      3, 11.  Hia  adds  gam  —  yi 


)J^,       5,3.  K20  om. 


Arda-Viraf  XXI.  1-5.  53 

Chapter  XXL 

■^m'e)  rQ))e)  W^  ^)^  2  ^"jM)>  j)^v  ^nm)^  ^«»  i 

,y^  j^^  »i^  ^1^  -0^)1  ;ff  M^  i^y*  tiil  ^^iiej  -^o*  3 

darvand  nesliman  mimash,  pavan  dashtan,  la  pahnkht,  va  dadyish  la 
dasht,  val  maya  va  atash  vazlund. 

Chapter  XXI. 

1  Afam  khaditund  ruban-i  gabra-I  2  mimash  kamar  post  pdhndt 
hamdi  vadund,  pavan  giran  margih  hamdi  zektelimd. 

3  Afam  piirsid  aigli :  Denman  tanu  maman  vanas  kard,  miin  ruban 
angim  padafras  yedruned  ? 

4  Yemaleluneci  /Srosli-yasharubo ,  va  Ataro  yedato,  5  aigh:  Den- 
man ruban-i  valman  darvand  gabra  munash,  pavan  stih,  gabra-I-i 
yasharubo  zektelund. 


XX.    5,  8.  Hit  om. 

XXI.  2,4.  perhaps  Utt  =  i*JJ  =  Aii  .  2,  5.  D.  -«PJ  K20  ^^J^ »  2,10.  D. 
_«u»j  Hi7,  K20  ^•WJ*''  5,3.  He,  H17,  Koq  have  )  for  J  J  K26  omits  it. 
5,9.  Hit    ^Jtl)  • 


54  Arda-Viraf  XXII.  1-7. 


