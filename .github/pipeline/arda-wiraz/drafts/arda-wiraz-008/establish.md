# Establish — arda-wiraz-008: chapters 13–14 of Haug & West 1872

The pages are in source/pages/n<leaf>.jpg (leaf = printed page + 101). Each page has, top to bottom: the
Pahlavi text in Pahlavi type with small sentence numbers inside the lines; a rule; Haug's Roman reading of the
same sentences, numbered the same way; the manuscript variants in small type. The running head names the
chapter and sentences on the page ("Ardâ-Vîrâf IV. 12–30"); a new chapter has a centred heading "Chapter N."
in both the Pahlavi block and the Roman block.

The print numbers its chapters in Roman numerals (Chapter II., Chapter XLV.). This part starts at the heading for
chapter 13, on or just after leaf n136, and ends with the last sentence of chapter 14 (the line before the
heading for chapter 15).

You write two files and then pin them (`python3 ../run3/r3.py pin arda-wiraz arda-wiraz-008`).

## 1. source/established/arda-wiraz-008.txt — Haug's Roman reading
Read the Roman block of each page from the image (Read the page file; crop and enlarge with Pillow where a
letter is unclear). The OCR below is a help for the words only: its accents are wrong almost everywhere, so
every letter with a mark (â ê î ô û, ŏ, ḍ, sh, ch, kh) comes from the image. Copy exactly what Haug prints,
including his hyphens and his -i; words he sets in italics (not in all his manuscripts) are copied without any
mark. Leave out the variants at the foot.
Format, one sentence per line:
    # label: Chapters 13–14 · <six words or fewer saying what happens, in plain English>
    # leaves: <first leaf>-<last leaf>
    13.1<TAB>Va akhar …
    13.2<TAB>…
The label is what the reader sees in the library, so make it say what is in these chapters (for the hell
chapters: whose punishment, e.g. "Chapters 24–27 · Hell: false measures, bad rulers, the slanderer").

## 2. source/established/arda-wiraz-008.cut.json — where each sentence's Pahlavi sits
`python3 tools/sheet.py <leaf> …` writes numbered sheets to drafts/_sheets/ (one strip per printed line, L0 at
the top; the word shapes of each line boxed and numbered from the RIGHT, 0 first). Read them and write:
    {"leaves": {"136": {"lines": [6, 7], "num": {"6,0": "13.1", "7,4": "13.2"}, "drop": ["7,9"]},
                 "137": {"lines": [0, 1, 2, 3, 4, 5, 6, 7], "num": {…}, "drop": [...]}}}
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
Chapter  XIII. 

->9ey)«0'^e)  ''^•^)»(Pej  Jt^j^i^^)  mor^i  ^)ry  ^nro)^  •fo»  i 
tie)  ^  ^iK^-o  ^-^ro   ne)  ^>*o  woiT  -"^')^^  •>^oo\)»o*^e) 

-o^^cv  )  ^rc^>*o  -o-^  -"rei)  m  >*oo)t^  )a»^J3^)  >»oo^) 


rubishn  yin  zak-i  hulancl  roshanik  pavan  zak-i  mas  gadman.     19  Afam 
hurzishnik  medanmiunast. 

Chapter  XIII. 

1  Afam  khaditund  rubano-i  valmanshan  nairikan-i  fra-humat-i  fra- 
•   n 
huklit-i  fra-huvarsht-i  racj-khudd ,   miinshan   shui  pavan  sardar  yakhse- 

nwid ,    2   pavan    padmiijanu-i   sarm-pesid    va    asimm-pesid  va  gohar- 

pSsid.     3  Afam  piirsid  aigli:  Valmanshan  kadam  ruban  homand? 

4  Afshan  giift  Srosh-yasharubo,  va  Ataro  yedato,  5  aigh:  Denman 

riibdn-i  valmanshan  ndirikdn  munshan,  pavan  stih,    maya   shnayinid, 

va  atash  shnayinid,  va  damik  va  aurvar  va  tora  va  gospend  va  avarik 

hamak    shapir 


XII.  18, 13.  D.  He,  Kjo,  Kjj  ^^^I'u.      19,2.  H,7  has   j^  for  ^;    Kje  has  )   for  l. 

XIII.  1,9.  D.  om.;  Kjo  has  OU  for  -Jtf  j  compare  ratukhshathra,  Hadokht  Nask 
II.  39.  1,14.  D,  has  *^,  and  H17  ^,  for  5.  2,3,6.  K^t  adds  final  )  to 
both.      5,3.  Kjo  adds  final    ^.       5,5.  Kjo  adds    ^J^yo*      5,17.  H17,  K,8  add 


36  ArdS-Viraf  XIII.  6. -XIV.  I. 

1    ))y^    )    H50    )»000»    6    0    $^^    S^jO^JHi    -"-fyw)*)     J)*»)-0^-^ 

Chapter  XIV. 


ji 


dahishnan-i  Auharmazd  shnayinid  homand.  6  Afshdn  yazishn  va 
drono,  va  shndymishn  va  parastishn-i  Yadadan  kard;  7  va  ausofrid 
va  shndyinishn-i  yadadan-i  minavadan ,  va  yadadaiiri  stihan ,  karto ; 
8  va  khushniidih,  va  khadukanakih ,  va  tars-akasih,  va  farman-burd- 
arih-i  nafshman  shui  va  sardar  varzid;  9  va  pavan  dino-i  Mazdayasnan 
avt-gftman  yehevund  homand.  10  Pavan  u^irfak  kardano  tukhshak 
yehevund;  11  va  min  vanas  palirikhtar  yehevund  homand.  12  Afam 
hurzishntk  medammunast. 

Chapter  XIV. 
1  Afam  khadttimd  ruban-i  yazishnkaran ,  va  mdsrabardn  rubdn, 
yin  zak-i 


XIII.  6, 1.  K.o  yOC^'  6,  5.  only  in  Hit,  Koq.  6,  6.  Kjo  has!  ^  for  final  ^  *, 
in  Hj,  KoB  fiC^  is  altered  into  ^.  6,8,  Koq  adds  fiaal  ).  7,2.  so  in  Hg, 
Kze ;  Hi8  husifrid,  Sans,  nishchalam  punyancha  kritam;  D.  C^^^JtJ))**? 
Hi7  C^^4))rQ))**5  ^^0  ^^dl^rtJ)**'  ^®®  usefriti,  Vend.  XVIII.  12. 
7,4.  K.o  lias  ^   for  final  yi^j.     12,2.  Hn  has  ^  for  A)  J  Kjo  has  f  fori. 

XIV.  1,  2.  D.  H,  ^5;  His  omits  1, 1.-2, 3.    1,  6.  K20  Y»  for  a».     1,  7.  H,7,  P.  cm. 


Arda-Viraf  XIV.  2-9.  37 

jD)*o^  j^o»  ^o»  6  0  ^)^^^^  -i"^  )*»^>»  ^e)^^  )*oo«»  5 
_^5  m  r^)  )r»^  ^ei^^-^  -^-^-^  gj  9  ^^^ej  ea^^P^  j^V)** 

biiland  roshanik,  vapavan  zak-i  mas  burzishnik.  2  Afam  hurzishmk 
medammunast. 

3  Afam  khaditund  ruban-i  valmanshan  munshdn  hamak  dino  yez- 
bekliiind,  va  2/a^«s/m-i  Yadadan  hard  va  farmiid,  ^munshdn  yetibimast 
madam  avarik  rubanoan;  5  afshan  kirfak  dsmdii  hdldt  yekavimunad. 
6  Afam  avir  hurzishntk  medammunast. 

7  Afam  khaditund  zak-i  arateshtaran  ruban  munshdno  rubishn 
pavan  zak-i  azvartum  ramishn  va  hu-ravakh-minishnih,  va  pavan  zak-i 
dahyupatdno  bar-hamak;  8  va  zak-i  gurdan  zen-afzdr-i  khup-kard-i 
zahabaan-A;ar<i-i  gohav-afzud-i  hu-afrank-i  harvisp-pesid ;  9  yin  zak-i 
shikuft  rdno-vardm,  pavan  kabed 


XIV.  2,1.  K20  ^^>  2,2.  H,7  has  ^  for  A).  3,5.  His,  ^2,  yOO^'  3'  ^^■ 
K20  has  3.i  for  ^.  3,  12—13.  H17  ))^)j.  4,  1.  Hg,  Koo,  K-e  ffJO^^ ' 
5,  2.  Hi7  prefixes  ))^ .  5,  3.  H17,  P.  om.  5,  4.  Koo  has  .JU  for  .Mi.  6,3, 
Hi7  has  ^  for  Ai  .  7,  2.  D.  K,.,  ^^5 .  7,  6.  K^o,  K^g  omit  final  ) .  7, 17. 
Kjo  omits  final  f.  8,1.  H17  adds^^^.  8,  2.  K^o  omits  J.  8,  4.  compare  ^rama 
hachimno,  Mihir  Tasht  141.  8,8.  K20  adds  final  |.  8,10.  K20  JC^3^. 
9,4—5.  K2»,  K2S  add  final   J  to  5 ;   Hig  gives  no  Sans.    See  ch.  XII.  16. 


38  Ard4-Vlr&f  XIV.  ID- 18. 

-o-Hj  '•'g^i  •'^-^  m  ))^y  >H)orrej)^)  ■'^-^  ^)iiti)^  -fo*  14 


shukuh  va  amavandih  va  piruzkarih.    10  Afam  burzishnik  medammunast. 

11  Afam  khaditund  zak-i  valmanshauo  ruban  munshan ,  pavan 
stih,  khrafstar-i  kabed  zektelund;  12  va  gadman-i  avan,  va  dtarodn, 
va  atashan,  va  auvaran,  va  zakich-i  damik  gadman^  azash  hamdi 
vakhsliid,  va  yin  biilandih  va  barazishakih.  13  Afam  avir  bftrzishnik 
medammunast. 

14  Afam  khaditiiiid  zak-i  vastryoshan  rubano  pavan  zak'i  bamik 
gas,  va  gadman-horaand  va  stavar  vakhshak  padmujano ;  15  amatshdn 
minavad-i  maya  va  zamik  va  aurvar  va  gospend  levin  yekavimunad, 
va  afrino  kard,  16  va  stayishn  va  sipas  va  avadih  yemalelund  ;  17  afshan 
gas  mas,  va  jinak  shapir  vakhdimd.  18  Afam  burzishmk  medam- 
munast. 


XIV.  10, 2.  Hit  has  J^j  for  Jti .  12,  4—5.  H17,  Hi,  om.  12, 13.  H17  om.  12, 15. 
K30  ^Jy***  15)1-  Ka«  yX)0^'  15,10.  Koo  adds  final  |»  17,6.  D.  ^), 
17,7.  ^P,o  >)>^).      18,2.^H,T  has  ^  for  ii. 


Arda-Vlraf  XIV.  19.  — XV.  6.  3§ 

W  -fo*  21   o  5^wOj  )  j^  )  ^  ^  ^^  ^re2»  e))*» 


