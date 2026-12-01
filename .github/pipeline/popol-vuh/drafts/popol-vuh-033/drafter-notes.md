# popol-vuh-033: drafter's notes

There are 70 units across 16 paragraphs (1126 words). `cut.py` and `make_units.py` were already in the directory, and `t` comes
only from `cut.json` (110 pieces, 0–109). `make_units.py` prints:
`OK: 70 units, 16 paragraphs, 1126 words, longest 37 (U17); paragraph starts at U1, 9, 11, 16, 24, 30, 34, 37, 39, 44, 48, 53, 59, 62, 65, 69`.

## README 5b
- U68 (¶15, 0107 c. l.22–23): `ya re-/tal qui qui ꜭoheic` → `qui ꜭoheic`. The note opens: "The manuscript has qui qui ꜭoheic,
  with qui written twice, a misprint for qui ꜭoheic, corrected here (Brasseur prints qui qoheic once)."

## Grouping
- A sentence is the normal unit. A piece ending in `;` is joined to its continuation where the second half completes the
  first: U2, U3, U9, U10, U12, U14, U18, U19, U22, U23, U24, U25, U26, U28, U29, U44, U48–U51, U54, U56, U59, U65–U67.
- U17 (37 words) is one piece: the insects on the body parts and the warriors' double question with its tag. It has no
  `; . ? !` inside it and cannot be cut by script. U11 (34 words) is the same: the whole assault in one piece. U45 (38 tokens)
  is one piece, the song line and the start of the speech.
- U12 and U13 stay apart: U12 ends at the `;` after `cal cual`, and U13 (`xa cul qui ꜭux banoh …`) is a clause of its own.
- U15 (the smoke simile, 9 words) stands alone, since joining it to U14 would make 37 words.
- U64 joins ¶14's last two pieces (33 words), because `xe yaluh chi vi qui ꜭahol chiri` closes the same sentence.
- U44 joins `Are xqui pixabah canoc.` (4 words) with `Xahun e ꜭo vi qui cahichal;`.

## Checks run
- make_units.py prints OK. Every unit has l, i and n.
- I compared every mt by script with every published mt of the same form (001–032, case ignored).
  **One form differs, on purpose:**
  - **camac → qamaq' (U48).** The single published value is kamaq' 'their nation' (022). Here the four say `Coh be chi camac`
    'we go to our nation' (Brasseur k'amag 'notre peuple'), so the c- is the 'our' of the speakers before a vowel.
- Where a form has more than one published value, the choice follows the sense:
  - ca is qa 'our, we' in U8, U28, U30, U36, U45, U46, U49, U64, and in the second ca of `ca ca naht` (U47). It is ka (an
    unclear particle) in U12, U21 and the first ca of U47, and ka 'two' in `ca chui` (U10).
  - cu is ku (ongoing + u-) in `cu caam` 'he/they carry' (U1). It is k'u everywhere else.
  - caam is kaam 'carry' (U1, U65), not k'a'm 'vine'. Brasseur reads 'lianes' in U1, and the note says so.
  - vi is wi' 'head, top' in `v vi ri cocob` (U14), and wi elsewhere. xe is xe' 'foot' in `chu xe tinamit` (U11). chi is chi'
    'mouth' in `qui chi` (U11, U17).
  - cam is kam 'die' (U26, U35) and k'am 'take' (U62, read with Brasseur's x-e qam). xcam is xkam 'died' (U25).
  - cab is q'ab' 'arm' (U17). vcab is ukab' 'second' (U40). oc is ok 'entered' (U11) and oq elsewhere. cac is kak (U21; the
    sense differs from the published ones and is marked). chac is chak 'beat' (U33).
- **New forms with restorations** (the rest are respelled by the letters):
  - **cabaric → q'ab'arik (U19)**: the modern q'ab'arik 'get drunk', with Brasseur's x-e gabaric (g = ꜫ).
  - **yocotahic, yocotahinac → yoq'otajik, yoq'otajinaq (U27, U65)**: modern yoq' 'humble, insult', with Brasseur's yogotahic.
  - **ꜩizbal → tz'isb'al (U57)**: tz'is 'sew', with Brasseur's 'couture'. The log says the first letter is the tz ligature, so
    the tz' is supplied by the toggle only. If the owner prefers, use tzisb'al by the letters.
  - **mialanic → mi'alanik (U31)**, as the published mial → mi'al.
  - **cual → k'wal (U9, U12, U59)**, as the published alcual → alk'wal and ivalcual → iwalk'wal.
  - **loꜫ → loq' (U60).** **muctah → muqtaj (U59)**, as the published muc → muq. **xhac → xjaq (U14)**, after Brasseur's x-hak.
  - **iab → yab' (U38), huiubal → juyub'al (U51), yuiub → yuyub' (U11)**: the i is a consonantal y in a known word, as 032's
    iachvach → yachwach.
  - **vꜭahau → ukajaw (U39)**: the word is cahau 'father', and the same phrase in ¶14 has plain vcahau (log 44).
  - **Cocaib → K'okaib' (U63)**: the same son as ¶9's Ꜭocaib, written with plain c (log 45). The toggle gives the name.
  - **binaam → b'inam (U30, U70)**, following the published vbinaam → ub'inam.
  - **chiue → chiwe (U46)**, as the published chive.
- **Not restored**, and printed by the letters: vcamic → ukamik in `v binaam vcamic` (U30). The word meant is vacamic
  'now' (wakamik), but the a is missing, and I did not want the toggle to add a letter. The note says so. See Q3.

## Establishment log: where each item is treated
- The start on 0103 c. l.37 (fol. 46r), on 032's last line, and Brasseur's IV.4: U1. The end on 0107 c. l.32 (fol. 48r), the
  end of Brasseur's IV.5, with 034's first line: U70.
- Paragraphs: ¶1 is the part's opening (U1). Ximénez indents ¶2 (U9) and ¶8 (U37, where Brasseur's chapter 5 begins). The
  other breaks are ours.
- Struck, blotted and supralinear words: 1 `han` (U6), 2 `qui` over another word (U17), 3 blotted stroke (U17), 4 supralinear
  `tac` (U18), 5 blot in `xqui` (U24), 6 `nabe` over `na` (U31), 7 blotted letter (U40), 8 `queh` in the margin (U48), 9 the struck repeat (U61), 10 `pizlic` (U67).
- Readings: 11 (U2); 12 (U2, U3); 13 (U2); 14, 15 (U4); 16 (U5); 17, 18 (U7); 19, 20 (U8); 21 (U9, U12); 22–26 (U11);
  27 (U12); 28, 29 (U13); 30 (U14); 31 (U18); 32, 33 (U19); 34 (U23); 35 (U24); 36 (U27); 37 (U28); 38 (U29); 39 (U30);
  40, 41 (U31); 42, 43 (U38); 44, 45 (U39, U62, U63); 46, 47 (U45); 48 (U46); 49, 50 (U47); 51 (U49); 52 (U50); 53 (U51);
  54, 55 (U52); 56 (U53, U54); 57 (U56, U57); 58 (U60); 59, 60 (U62); 61 (U55, U68); 62, 63 (U68); 64 (U65).
- The doubtful readings to mark: 15 (U4), 16 cucalaon (U5), 25 yuiub (U11), 33 voncoyeheic (U19), 34 chahcar (U23),
  44 vꜭahau/vcahau (U39, U62), 50 ix qui xoquil (U47), 54 ivila (U52), 63 ya retal (U68), 4 chuhuchuhe tac (U18), and
  8 Cahaual Queh (U48). Each is marked in its note, and with (?) in l/i where the sense depends on it.

## Names in English
- The sons' names are written with the cuatrillo, and English keeps the k' as the house does for Iꜭoꜫih (Ik'oq'ih) and
  Ꜫucumaꜩ (Q'ucumatz): **K'ocaib, K'ocavib, K'oacul, K'oacutec, K'oahau**. The mt forms are K'okaib', K'okawib', K'oakul,
  K'oakutek and K'oajaw. ¶14's plain-c Cocaib is the same person and is K'ocaib in English. The v of Ꜭocavib is kept, like
  Caviquib. If the house wants u, as in Hacauitz and Auilix, then K'ocauib and Cauiquib (Q1).
- **Caviquib, Nihaibab** are kept as written (mt Kawikib', Nijaib'ab').
- **Pizom Ꜫaꜫal** is kept as Pizom Q'aq'al and glossed once as 'the Bundle of Glory' (U55). Alone, Pizom is 'the Bundle' (U60,
  U66), and the toggle gives Pisom. Ꜫaꜫal is 'glory', the house word. Brasseur's 'Majesté Enveloppée' appears only in the notes.
- **Cahaual Queh** is 'the Lord of the Deer (?)' (U48), kept as a phrase with a mark. Brasseur's 'Roi des Cerfs' appears in
  the note only.
- **Camacu** is 'the Camacu', the house song name (U45).

## Candidate new house renderings (for conventions.md)

| K'iche' (MS) | `l` | `i` | avoided |
|---|---|---|---|
| vonon, zital (033, the insects themselves) | horseflies(?), hornets(?) | the horseflies (?) and the hornets (?); the mark in `i` on first mention only, always in `l` | wasps, bees, bumblebees |
| cocob (033) | gourd(?) | the gourds (?) (mt kokob'; Brasseur 'calebasses'; the mark in `i` on first mention only) | calabashes, jars |
| culelabal (033) | means-of-opposing(?) | their weapon against (the nations) (?) (mt kulelab'al; modern k'ulel 'adversary') | — |
| ahpatan (033) | tribute-payers | tributaries (mt ajpatan) | vassals, servants |
| camel (033) | ones-to-die | (you) deserved to die (mt kamel) | mortals |
| zach, zachic (of the four, 033) | vanish, vanishing | vanished, their vanishing | died, disappeared |
| pixabic (033, of the four) | gave-counsel / took-leave | gave their last counsel, took their leave | — |
| Pizom Ꜫaꜫal; Pizom (033) | Wrapped Glory; Bundle | the Pizom Q'aq'al, glossed once 'the Bundle of Glory'; the Bundle (mt Pisom Q'aq'al) | Majesty Enveloped, sacred bundle in `i` |
| nabal, nababal (021, 033) | remembrance(?) | the remembrance (?) (mt nab'al, nab'ab'al) | memorial |
| Ꜭocaib/Cocaib, Ꜭocavib, Ꜭoacul, Ꜭoacutec, Ꜭoahau (033) | names kept | K'ocaib, K'ocavib, K'oacul, K'oacutec, K'oahau (mt K'okaib', K'okawib', K'oakul, K'oakutek, K'oajaw) | Qocaib, Cocaib in `i`; glossing the names |
| Caviquib, Nihaibab (033) | names kept | Caviquib, Nihaibab (mt Kawikib', Nijaib'ab') | Cavek, Nihaib (Brasseur's forms) |
| qui xoquil, cal cual (033; quixoquil in the hand) | their-wives, their-children | their wives and their children (mt ki xoqil kal k'wal) | — |
| ca nabe mam, ca cahau (033) | our first grandfathers, our fathers | our first grandfathers and fathers | ancestors |
| ca chui, ox chui (033) | two chuy, three chuy | two chuy, three chuy (?) (Brasseur's 8000 in the note only) | sixteen thousand, twenty-four thousand in `i` |
| Cahaual Queh (033) | Lord-of Deer | the Lord of the Deer (?) | King of the Deer |

## Doubtful readings and guesses (all marked (?) in `l`/`i`, and called guesses or inferred in the notes)
- U1 cu caam 'carried (?)' (Brasseur 'lianes'). U2 cocob 'gourds'. U3 culelabal. U4 nicvachix, muccheex, xnicox.
- U5 zilaheic 'stirring', cucalaon 'holding'. U6 hanic. U7 camizai. U8 bexic. U10 chui.
- U11 xcotcomih, ominic, viquitalic, cozih 'beating', lulutic, chaninic, yuiub, xulcab. U12 cai 'look'. U13 cul … banoh
  (the sense), zui 'blind'.
- U14 ꜩaconic 'fall upon'. U17 tacatoh 'clinging', maha 'gather', the future xchi in the question. U18 tioma 'sting, bite',
  xchi quilih, chuhuchuhe tac.
- U19 voncoyeheic. U20 lahahic. U21 cac 'shot', choi 'cut'. U22 bolah. U23 chahcar. U25 ꜩaih and the sense of the
  sentence. U26 cula.
- U35 ta qui xe rah camizaxic. U38 hilouic, poloutah. U47 Mi … xix vl (statement, not prohibition), ca ca naht, qui 'our'.
- U48 cholan, leman, Cahaual Queh. U50 mezcutah. U53 nabal. U61 nababal. U62 xe cam 'took (the succession)'. U63 xmacu and
  the sense.
- U65 eco, caam quib. U66 nabah. U68 xcobic, cuun, ya. U69 maixic 'passing'. U70 rih 'old'.

## Known forms used in a new sense (for the glosser's `__broaden__`)
- caam 'carry' after cu (U1): already published (kaam).
- chui 'chuy, a count (8000, after Brasseur)' (U10), beside 'on top of'.
- cozih 'beat (the mouth) (?)' (U11), beside 'squeeze, throttle'.
- tacatoh 'clinging (?)' (U17), beside 'sent'.
- maha 'gather, seize (?)' (U17), beside 'not yet'.
- cac 'shot (?)' (U21). choi 'cut (?)' (U21), beside 'counted (?)'. coh 'take up, use' (U22).
- xoc 'joined in' (U22). xcam 'died' (U25): published.
- camac 'our nation' (qamaq', U48), beside 'their nation'.
- vcamic 'now' (for vacamic, U30), beside 'his death' and 'its taking'.
- rih 'old' (U70), beside 'back' and 'surface'.
- quila 'they see it' after xul (U5): published.
- vꜭahau 'his father' (U39). It is new as a form, but it is the published vcahau.

## Open questions for the owner
1. Should Ꜭocavib and Caviquib keep v in English, or use u (K'ocauib, Cauiquib) as the house does for Hacauitz and Auilix? The
   brief lists "Caviquib", so I kept v for both.
2. Should `qui xoquil`, divided from the hand's quixoquil, get the toggle `ki xoqil` (by the letters, as now) or `k ixoqil`
   (as 032's `qu izmachi` → `k ismachi'`)?
3. In `v binaam vcamic` (U30), should the toggle give wakamik (the word meant) or ukamik (the letters, as now)?
4. Should the (?) on vonon, zital and cocob in `i` appear only on first mention, as now, or every time, as in 030?
5. Should ꜩizbal be printed with ꜯ, since the word is tz'is 'sew' and Brasseur reads 'couture'? The log reads the plain
   ligature, and the toggle supplies the tz'.
