# popol-vuh-038: drafter's notes

There are 58 units across 36 paragraphs (804 words). `make_units.py` is copied unchanged from 037. `cut.py` is 037's, with
its own `EXTRA` list of two comma cuts at syntactic joints, each found exactly once in its paragraph: after
`ꜩucul ave, cool ave cha chi, cha vach,` (¶1: the wish / the vocatives to the gods, 37 words otherwise), and after
`qui chu xe culucuh chi roquic ahauab,` (¶10: the announcement / `ta choquic, ta chi camiheic …`, 38 words otherwise).
`t` comes only from `cut.json` (83 pieces, 0–82). `make_units.py` prints:
`OK: 58 units, 36 paragraphs, 804 words, longest 30 (U27); paragraph starts at U1, 11, 13, 15, 17, 19, 23, 26, 27, 28, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 44, 45, 46, 47, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58`.

Aids used: the packet (the established text and the log), conventions.md, the published 001–037 (035–037 closely; 025's
prayer for the prayer register), popol-vuh-glossary.json, 037's working files and drafter-notes.md, QUESTIONS.md 033–038,
Brasseur 1861 (OCR lines c. 35256–35860: the prayer, the end of his IV.11, his IV.12 with the Cavek genealogy and the nine
great houses; the K'iche', his French and his footnotes), and one crop of image 0120's top lines (`chayaa`, U4). I opened
no modern translation and recalled none.

## README 5b (one correction, in the house formula, opening its unit's note)
- **U22** (¶6, 0121 c. l.10): `cotuh` → `Cotuha` (checked: the pinned text has Cotuha). The note opens "The manuscript
  has cotuh, a misprint for Cotuha, corrected here".

## Grouping
- The prayer (¶1, one block in the MS) is ten units, cut at our `;` and `!`/`.` and at the one EXTRA comma; no couplet is
  split (the three `me …` couplets are one unit, U5; the two `Mata habi … chiquih, chi qui vach` lines each keep their
  couplet). U1 joins the two vocative sentences; U4 joins `Cha ya a qui mial, qui ꜭahol.` (7 words) to the two `Mata` clauses.
- ¶5: `Mana xaqui quehe xe ahauaric.` (5 words) joined to the next sentence (U17).
- The genealogy (¶11–¶25) and the nine great houses (¶27–¶35) are one unit per paragraph (one entry to a line in the MS),
  except ¶22 (two units: the entry / Donadiu); ¶17, ¶23 and ¶27 are joined across `;`.
- Units of 5–8 words in the genealogy are the entries themselves; elsewhere 9–30 words.

## Checks run
- **Every mt compared by script with every published mt of the same form (001–037, case ignored).** Only four differ from
  all published values, all deliberately, by sense:
  1. `ꜩiloh` tziloj (U2), against 015's tz'iloj 'dirty': the word here is not understood (Brasseur 'turn (to us)'), so the
     letters are respelled and the glottal is not restored.
  2. `cual` kual (U20), against k'wal 'sons' (cal cual): here a stone, 'green stone (?)' after Brasseur's 'émeraudes'.
  3. `choquic` chokik (U29), against choq'ik 'crying': here ch- + oquic 'entering' (Brasseur's note 'quant à l'entrée').
  4. `vac` waq (U36), against 017's wak 'falcon': here 'six', as 036's vacle waqle.
- Where a form has several published values I chose by sense: `xe` 'root' → xe' (U15 ×3, U25, U28, U35; 001, 016, 026
  majority; 035 has both), `xe` 'they' → xe; `chi` → chi' 'mouth' in `cha chi` (U8, U10), chik for `chi` = chic (U26
  `Are chi cut`, U37 `naual chi vi`, U47 `Are chi`, `Va chi`), chi elsewhere; `ca` → qa 'we' (U26–U28, U47), ka 'two'
  (U14, U32), ka for the unclear `ca Cucumaꜩ` (U25, as 035's ka); `cab` kab' 'two'; `caam` Kaam in the name Vahxaqui Caam
  (letters; the published kaam), k'a'm 'vine' in U3; `cu` ku (U16, k- + u-); `choc` choq' 'weep' (U12), chok 'enter' (U4);
  `oquic` okik (U14); `ꜩucuh` tzuquj (U15, as 026's provider); `cubul` kub'ul (by the letters); `que` ke.
- **Restorations** (everything else is by the letters): the published certain words (K'iche', k'u'x, k'ajol, mi'al, chi',
  b'i', ch'uti', winaq, xe', che', k'a'm, k'oje'ik, chuwi', amaq', keje', wa'e, k'ab'awil, k'o'l, sik'iy, tikib'a', kib',
  ch'umil, ik', etc.); u xe'nab'al (as 001); Q'ukumatz for plain-c Cucumaꜩ (house); K'okawib' for plain-c Cocauib (as 034's
  K'okaib' for Cocaib); Akarok for Acarroc (the published form of the word, not Akarrok); Yaki for Iaqui (as yachwach for
  iachvach).
- **By the letters** (new forms): atoob', makij, k'aseik, b'eya, iankexo, tzap, k'axtokonel, me, pajik, sokotajik,
  joxowik, katowik, rekem, rajsik, pak, toxkom, yataj, kuil, aw, itzmal, mewaij, alewal, lochal, rekalixik, kooj,
  Rab'ineleb', Tujalaja, ajawarik, kochij, xata, wain, tzub'a, k, xit, puaq, kujkab', tuik, chachik, xyakex, leel, tasel,
  saqirib'em, kulukuj, kamijeik, le, xtikib'an, r, o, Stayub', tas, Xtayub', Tekum, Wajxaqi, laju, Kawatepech, julaju,
  kab'laju, Donadiu, jitzaxik, Kastillan, patanijik, kajlaju, Kuja, Tz'ikina, Chitui, Xkuxeb'a, ajilatal; Spanish kept
  (Don Juan de Rojas, Don Juan Cortes).
- **make_units.py**: every piece once in order, no unit across a paragraph, every paragraph's first piece begins a unit,
  mt length = WORD_RE token count. All pass.

## Establishment log: where each item is treated
- Start (0119, fourth line from the foot, large A, after 037's `… roꜫeh qui ꜭux va.`): U1. End (0122, two lines from
  the foot; the Nihaibab houses left to 039): U58. Folios 54r–55v: U1, U58.
- Paragraphs: the prayer one block (U1–U10, said in U1); indents `Vae cute v leel` U27, `Are curi beleheb` U58; one entry
  to a line, each its own paragraph, U31, U49; Brasseur's breaks U13; his headings (CABLAHPAH CHI TZIH, NIM-HA CHI
  CAVIKIB) U27, U31.
- README 5b: U22.
- Ximénez's marks: struck `ah` U51; `Juº` U45; doubled l-tails `xull`, `cuall` U20.
- Cuatrillo against Brasseur: ꜭahol ×4, v ꜭazeic U2, qui ꜭoheic U8, ꜭazlem U13, xꜭohe vi U35, xe ꜭaholan U44,
  ꜭaholaxel U45, ꜭhumil U27 (the rest silently, as published). Tresillo: ꜫanal U1, Ꜫalel U13. Plain c: catovic U5, canoc
  U44, recalixic U14, ꜭaxtoconel's second c U4.
- Doubtful readings: ziquiy U3; Chitui, Quehnay U54, U55; lochal U13; que a yatah U6; Cauatepech U41; ꜩuba U18; tuic U20;
  chachic U21; vvc hal U37; Rabineleb, Tuhalaha, Queche U16; Cocauib U32; Iaqui U57; Castillan U43; Ahꜯiquinaha, Ꜯiquina Ha
  U16, U50; Brasseur's omission U48; ordinal word division U32–U45 (cahlahu le U45).

## Doubtful points and guesses (marked (?) in `l`/`i`, called guesses or inferred in the notes)
- The prayer, mostly from Brasseur's French: atoob 'beauty (?)', ꜩiloh 'turn (?)', maquih 'pour out (?)', beya 'by the
  rivers (?)', il / ꜩap / ianquexo 'harm, ill, misfortune (?)', the `me` verbs (slip, be hurt, fornicate, be judged (?)),
  requem / rahzic 'foot / head (?) of the road', pac / toxcom 'stumbling, danger (?)', yatah 'set (?)', a cuil, av iꜩmal
  'your hair, your locks (?)' (Brasseur's word-for-word note; his free 'tes rayons' in the note only).
- ꜫanal, raxal 'the yellow and the green' (U1, U2): the words are plain; that they mean plenty is inferred.
- **The fast counts** (U11): nine / thirteen / seventeen score days (?), as 037 (house row), against Brasseur's 'men'.
- U12: meuaih 'fasted (the days) (?)', aleual 'little ones (?)', and `ta xqui ban qui patan huhun chi ahauab` read with the
  lords as doers ('each of the lords did his duty (?)'), against Brasseur ('when they brought their tribute to each king').
- U13 lochal 'price (?)' (037's locbal); U14 E ca cab 'two by two (?)', recalixic 'bearing (?)'; U15 cooh; U16 cheel
  'mouth (?)'; U17 cac cochih 'squander the gifts (?)', vain, caha; U18 loc 'bought (?)', ꜩuba 'won (?)'.
- The tribute (U20–U21): xit 'jade (?)', cuhcab 'honey (?)', racan tuic / racan chi cual 'legs (?)' (left vague), cubul,
  chachic kept in K'iche'.
- U24 xyaquex 'carried off (?)'; U25 atan 'quickly (?)', ca unrendered.
- leel, tazel, le, taz 'generation(s), rank(s) (?)' (Brasseur); culucuh 'succession (?)' (U28); vvc hal 'seventh
  succession (?)'; ahilatal 'counted (?)' (U58).
- The genealogy counts Q'ucumatz as the fifth generation and Quicab and Cavizimah as the seventh; 036's narrative made them
  the fourth and the sixth. Said in U35's note; nothing changed.

## Names and titles in English
- Kept as written (log; the caller's instruction): Rabineleb, Tuhalaha (U16), Cocauib (U32), Ztayub, Xtayub, Chitui, Tepeu
  Iaqui. The notes give the earlier forms (Rabinaleb, Tuhalha, K'ocavib, Iztayul / Ztayul, Chituy, Yaqui).
- Published names: Balam Quitze …, Q'ucumatz (plain-c Cucumaꜩ), Cotuha, Quicab, Cavizimah, Tepepul, Ztayul, Conache (here
  Balam Conache), the Caviquib, Tohil, Auilix, Hacauitz, the Pizom Q'aq'al; titles as 035 (the Ahpop, the Ahpop Camha, the
  Q'alel, the Ahtzic Vinac, the Nim Chocoh Cavec, the Ah Tohil …), with Ahau before them kept as written (the Ahau Ahpop).
- New names kept: Tecum, Vahxaqui Caam, Vucub Noh, Cauatepech, Oxib Quieh, Beleheb Tzi, Donadiu, Cuha, Tz'iquina Ha,
  Xcuxeba; the calendar names glossed once in the notes; Brasseur's identifications (Alvarado, the armies, 1558) in the
  notes only, as his.
- Acarroc: 'Ah' at the head of the prayer, as 025's Acaroc (house row: "'Ah' excepted").
- Cabauil: 'you god' (house, lower-case god).

## Candidate new house renderings (for conventions.md)

| K'iche' (MS) | `l` | `i` | avoided |
|---|---|---|---|
| Acarroc (038; house Acaroc) | Ah(?) | Ah (at the head of the prayer, as 025) (mt Akarok, the published form) | Hail |
| ꜫanal, raxal (038) | yellowness, greenness | the yellow and the green (mt q'anal, raxal; Brasseur's 'la gloire et la félicité' in the note only) | glory and felicity |
| ꜭaxtoconel (038) | deceiver | the deceiver (mt k'axtokonel; Brasseur's 'le tentateur' in the note only) | the devil, the tempter |
| me (038) | not-they | let them not (mt me) | — |
| leel, tazel; le, taz (038; 036 cahle, role …) | its-generations(?), its-ranks(?); generation(?), rank(?) | the generations (?) and the ranks (?); the second … fourteenth generation, the sixth / eleventh rank (?) (mt leel, tasel, le, tas) | reign, dynasty |
| vvc hal ahauarem (038) | seventh change lordship | the seventh succession (?) of the lordship (mt wuq jal ajawarem) | — |
| Donadiu (038) | Donadiu | Donadiu (kept; Brasseur's Tonatiuh, Pedro de Alvarado, in the note only) | Alvarado, Tonatiuh in `i` |
| Castillan vinac (038) | Castilian people | the Castilian people (mt Kastillan winaq) | Spaniards in `i` |
| the genealogy names (038): Cocauib, Ztayub, Xtayub, Tecum, Vahxaqui Caam, Vucub Noh, Cauatepech, Oxib Quieh, Beleheb Ꜩi; Don Juan de Rojas, Don Juan Cortes | names kept as written | as written (mt K'okawib', Stayub', Xtayub', Tekum, Wajxaqi Kaam, Wuqub' Noj, Kawatepech, Oxib' Kej, B'elejeb' Tz'i'; Spanish kept); calendar names glossed once in the note | normalising, translating |
| Cuha, Ꜯiquina Ha (038) | Cuha, Bird House | Cuha, Tz'iquina Ha (kept; mt Kuja, Tz'ikina Ja; 'House of Birds' in the note) | — |
| the nine great-house titles (038) | transparent parts glossed | the Ahau Ahpop, the Ahau Ahpop Camha, the Nim Chocoh Cavec, the Ahau Ah Tohil, the Ahau Ah Q'ucumatz, the Popol Vinac Chitui, the Lolmet Quehnay, the Popol Vinac Pahom Tzalatz Xcuxeba, the Tepeu Iaqui (as written); Brasseur's French in the notes only | Brasseur's 'Roi des Rois', 'Grand-Élu' in `i` |
| xit, puac, cuhcab (038) | jade(?), silver, honey(?) | jade (?), silver, honey (?) (mt xit, puaq, kujkab') | emeralds, precious metal |
| lochal (038; 037 lochal / locbal) | price(?) | the price (?) (mt lochal by the letters; 037 lokb'al) | — |
| ziquiy ave; ꜩucul ave, cool ave (038) | caller yours; provider yours, sustainer yours | those who call on you; those who provide for you and sustain you (?) | worshippers |

## Known forms used in a new sense (for the glosser's `__broaden__`)
- ꜩiloh: 'turn (?)' (U2), beside 015's 'dirty'.
- il: 'harm (?)' (U4, U7), beside 'see'.
- cual: 'green stone (?)' (U20), beside 'sons'.
- choquic: 'entering' (U29), beside 'crying'.
- vac: 'six' (U36), beside 'falcon'.
- cheel: 'mouth (?)' after Brasseur (U16), beside 'stick'.
- caha: 'drink (?)' (U17), beside 'not known'.
- cac: 'squander (?)' (U17), beside its other guesses.
- loc: 'buy (?)' (U18), beside 'aimlessly', 'dear'.
- cubul: kept, a tribute item (U21), beside 'seated'.
- hal: 'change, succession' in vvc hal (U37).
- caam: in the name Vahxaqui Caam (U40).
- ca: 'two' (U14, U32); ꜩucuh: 'providing' as a noun (U15); patan: 'duty' of the lords (U12).
- Ha: in Ꜯiquina Ha (U50); quieh, ꜩi, oxib, beleheb in names (U42).

## Questions for the owner / reviewer
1. U4 `Cha ya a`: the hand writes `chayaa` as one run (0120 l.7); the establishment divides `ya a`. Brasseur `yaa`. If it is
   one word (ya'a, glottal), the text should be re-pinned `Cha yaa`; meanwhile the second a is left unrendered (mt ya, a).
2. U13 `lochal` ×2: 037 read the same couplet as locbal (the h-like b). Should 038's establishment read `locbal` too
   (re-pin; mt lokb'al)? Rendered 'price (?)' either way.
3. Variant names in the toggle: Cocauib → K'okawib' and Iaqui → Yaki (published forms, as Cocaib → K'okaib', iachvach →
   yachwach), but Rabineleb → Rab'ineleb', Tuhalaha → Tujalaja (letters). One rule?
4. U12 `ta xqui ban qui patan huhun chi ahauab`: the lords' duty (taken) or Brasseur's people's tribute to each lord?
5. ¶1 `ꜩiloh`: tziloj (letters) here against 015's tz'iloj; and `Acarroc` → Akarok (the published word) rather than letters.
6. `xe` 'root': xe' here (with 001, 016, 026); 035 has both xe and xe' for v xe; 035 could be brought into line.
7. The generation count (U35): the list makes Q'ucumatz the fifth and Quicab the seventh, 036's narrative the fourth and
   sixth. Note only; nothing to decide unless the owner wants 036's notes to cross-refer.
