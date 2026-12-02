# popol-vuh-037: drafter's notes

There are 47 units across 18 paragraphs (841 words). `make_units.py` is copied unchanged from 036. `cut.py` is 036's with
one addition, `EXTRA`: after the usual cuts at `;` and `.`, a piece is cut again after a comma at a syntactic joint, at four
places (each found exactly once in its paragraph): after `Chi Temah, Vahxalahuh,` (¶2, the place litany, before `ruꜭ chic`),
after `qui bi achihab xoquic,` and after `chuvi qui chacat,` (¶8, one sentence of 60 words: titles / seating / apposition), and
after `xa pu choc qui pam,` (¶18). `t` comes only from `cut.json` (73 pieces, 0–72). `make_units.py` prints:
`OK: 47 units, 18 paragraphs, 841 words, longest 30 (U7); paragraph starts at U1, 4, 7, 9, 13, 17, 20, 21, 25, 28, 30, 32, 34, 36, 38, 41, 43, 45`.

Aids used: the packet (the established text and the log), conventions.md, the published 001–036, popol-vuh-glossary.json,
036's working files and drafter-notes.md, QUESTIONS.md 033–037, and Brasseur 1861 (OCR lines c. 34700–35210: book 4, the
end of chapter 10 and chapter 11 to the prayer, the K'iche', the French and the footnotes; and the first lines of the prayer's
close, quoted once in U38 as his text). I opened no modern translation and recalled none.

## README 5b (two corrections, in the house formula, each opening its unit's note)
- **U9** (¶4, 0117 c. l.21): `ahꜩi vina` → `Ahꜩic Vinac` (the title without its two final c's, just before `xqui ban`).
  The note opens "The manuscript has ahꜩi vina, a misprint for Ahꜩic Vinac, corrected here".
- **U33** (¶12, 0119 ll.6–7): the doubled line `naual ahau ri Cucumaꜩ, Cotuha,` printed once. The note opens "The
  manuscript has naual ahau ri Cucumaꜩ, Cotuha, naual ahau ri Cucumaꜩ, Cotuha, naual ahau cu ri Quicab, a misprint for
  naual ahau ri Cucumaꜩ, Cotuha, naual ahau cu ri Quicab, corrected here".

## Grouping
- A sentence is the normal unit; `;` pieces are joined where they complete one another or keep a couplet whole (U1, U3, U9,
  U10, U15, U17, U19, U20, U28, U30, U31, U32, U34, U36, U41, U42, U43, U47).
- U7 joins the three "X v bi ahau chuvach Y" lines (30 words, the longest), since they are one list of the sending lords.
- U29 joins the three parallel "v bi ꜩac rochoch" lines of the gods' houses (30 words).
- U15 / U16: the lords' speech is cut at Ximénez's full stop (`… at Ahau Ꜫalel.` / `Ꜫalel ri calem xchuxic,” xeꜭha …`),
  so the speech tag stays with its last line; U15's `i` opens the quotation and U16's closes it, as 036 U46–U47.
- ¶8's single sentence is four units (U21–U24): the acknowledging of the twenty Q'alel and twenty Ahpop; the titles; the
  seating couplet; the apposition (first sons, watchers, defences).

## Checks run
- **Every mt compared by script with every published mt of the same form (001–036, case ignored).** Only these differ
  from all published values, all deliberately: `camic` k'amik (U18 'taking', against the published kamik 'die / now'), and
  `ꜩac` tz'aq ×6 (U29, U30, U36: 'building', against the published tzaq 'fall'). Where a form has several published values I
  chose by sense: chi → chi' 'mouth' in `v chi ꜭha, v chi caam` (U1, U10, U24) and `qui chi` (U12); chik for `chi vi`
  (U10), `chi cut` (U29, U39), `are chi puch` (U32); chi elsewhere. ca → qa 'we' (U28), ka in `xa ca cha pa` (U14, by the
  letters). caam k'a'm 'cord' (house), cam kam (U1, by the letters). xcam xk'am 'was taken' (U16). choc chok 'enter' (U14,
  U31), choq' 'weep' (U45, as 033). camic kamik 'death' (U34). que ke. calem kalem.
- **Restorations** (everything else is by the letters): tz'aq (certain word, the root of Ꜯacol; as ꜩononic tz'ononik);
  tz'ononik, tz'onob'al; Q'alel for plain-c `Calel` (U27, as Q'ukumatz for plain-c Cucumaꜩ); K'iq'ab', Q'ukumatz (house);
  K'iche', k'u'x, k'ajol, chi', k'a'm, winaq, k'amik, xk'am, k'atoj, roq'ej, choq' (certain words, published); u xe'nab'ik
  (the glottal of xe' 'root', as 001's uxe'nab'al); Saqiya (q from Brasseur's k, as 036's Saqab'aja; see Q4).
- **By the letters**: xb'eijeik, ch'a, kam, ch'ajal (×3, the cuatrillo in the hand, as 036's ch'ux), manai, Uwila, Xajb'akiej,
  Chi Temaj, Wajxalajuj, Kab'ikak, Maka, Xayab'aj, Saq Kab'aja, Siyaja, Xelajuj, taqonik, waran, Keema, Achak Ib'oy,
  taqowik, samajelan, telecheen, ux, yaik, xkuch, ka cha pa, kekalem, rekalej, awe, kalem, xchuxik, chaponik, Xeb'alax,
  Xekamak, chapik, ketaxik, xchapik, keq'alem, julajuj, Rajtzalam, taol, tzapib', xuch'apo, xukob'isaj, req'alem, kil,
  Kajb'aja, xq'ijiloxik, q'ijilox, chuq'ijila, kuk, xkusan, b'anik, ch'aoj, kutib'al, lokb'al, najtik, kajb'ik,
  mewajib'al, jub'elej, oxlaju, q'inom, loo, uklajuj, awasinik, q'ijilonik.
- **make_units.py**: every piece once in order, no unit across a paragraph, every paragraph's first piece begins a unit,
  mt length = WORD_RE token count. All pass.

## Establishment log: where each item is treated
- Start (0116 last line, after 036's `… Aꜩih Vinac.`; Brasseur IV.10): U1. End (0119, fourth line from the foot; prayer left
  to 038): U47. Folios 52v–54r: U1, U47.
- Indents: `Xebalax, Xecamac` U20; `Va cute qui cobic` U21; large initial `Are cut xchi ca byih chic` (Brasseur IV.11,
  HULAHPAH CHI TZIH not in the MS) U28.
- README 5b: U9 (`ahꜩi vina`), U33 (doubled line).
- Marks: blot on `ri` (0117 l.2) U1; marginal crosses against `cac chi Hunahpu` U5 and `chi quiloo. Are mahabi` U41; stray
  stroke in `xbec` U2.
- Cuatrillo against Brasseur: ꜭhahal ×3 U2; v chi ꜭha U1, U10, U24; chuꜭhaxic U1; xuꜭhapo U25; ꜭhaoh U34; qui ꜭuxlal
  U12; chi ꜭohe U14; v ꜭazlem U46; ꜭoheic U36; que ꜭohe U43. Tresillo: queꜫalem U22, reꜫalem U26; q+u read as ꜫ:
  xꜫihiloxic, ꜫihilox U30, chuꜫihila U31, ꜫihilonic U44, hutaꜫih U43, ꜫinom U40, xꜫec U45, roꜫeh U47, Miꜫina U5. Plain c:
  catei U3, tacahal U5, quecalem U14, chi recaleh U15, calem U16, U20, camic U18, catoh U31, cahbic U37, cutibal U35, cuc
  U32, locbal U36, choc U14, U31, U45, pacaba U46, cate cut U13, Calel U27.
- Doubtful readings: xbeiheic U1; cam / caam U1, U10; manai puch U3; Chulimal U4, U20; Cabicac U5; Xayabah U5; Zac Cabaha U5;
  Queema U7; taconic / tacouic U7, U8; Xbe na U9; Xe yaic U12; xe quiar … division U12; the council sentence U14; quecalem /
  queꜫalem / reꜫalem U14, U22, U26; chi recaleh vech oc U15; xe tac cut U19; xuꜭhapo U25; Calel U27; xcuzan U33; cutibal U35;
  locbal U36; Nahtic U37; vclahuh, vve lahuh U41; the fruits U40; qui cuc U32; the speech U15–U16.

## Names and titles in English
- Kept as written: the garrison places (Vvila, Chulimal, Zaquiya, Xahbaquieh, Chi Temah, Vahxalahuh, Cabracan, Cabicac Chi
  Hunahpu, Maca, Xayabah, Zac Cabaha, Ziyaha, Miq'ina, Xelahuh), Xebalax, Xecamac, Cahbaha; the lords Queema, Achac Iboy.
  Brasseur's glosses and identifications only in the notes, as his.
- Titles kept in K'iche' (house, 035): the Q'alel Ahpop, the Nim Chocoh, the Q'alel Ahau, the Q'alel Zaquic, the Q'alel
  Achih, the Rahpop Achih, the Rahtzalam Achih, the Vtzam Achih; `Ahtzic Vinac` (as 035; the hand has Ahꜩic Vinac here).
- Calel (plain c) is 'the Q'alel' in `i`, as Cucumaꜩ is Q'ucumatz.
- Nimac Ꜩac Tohil: kept and glossed once, 'the Great Building of Tohil'. Ꜩutuha: kept (Brasseur's 'Fontaine Fleurie' in the
  note only).

## Doubtful points and guesses (marked (?) in `l`/`i`, and called guesses or inferred in the notes)
- The titles **v chi ꜭha, v chi caam** 'the men of the arrow (?) and of the sling (?)' (U1, U2, U10, U24): ꜭha 'arrow' is a
  guess (chab without b?), caam 'cord' → sling is Brasseur's sense.
- **xbeiheic** 'set out (?)' (U1); **manai**, and the sense of U3 (no new dawning, no new god).
- **varal labal** (U6): the letters say 'here'; Brasseur's sense needs varan 'watch'.
- **Xe taconic, xe varan puch ahlabal** (U7): taken as antipassives with the lords as doers ('they sent, they set the
  watch'), against Brasseur's passives and his 'the enemies of Quicab'. U8's -ou- (`xe tacouic` 'who did the sending')
  supports this.
- **Xe yaic** 'they were rewarded (?)', and qui chi, qui ꜭuxlal 'grew great (?)' (U12).
- **The council** (U13–U16): quecalem / calem as 'office (?)', vachinel chinamit 'stand for the clans (?)', recaleh 'bear
  (?)', ave 'yours (?)', xa ca cha pa unrendered. Brasseur himself calls it very hard.
- **chap** 'take' as installation into office (?) (U18–U21); **quetaxic** 'acknowledged (?)'; **ꜩapib** 'gates (?)'.
- **xcuzan** 'founded (?)' (U33); **cutibal** 'means of showing (?)' (U35); **locbal** 'price (?)' (U36).
- **The fasting counts** (U38–U41): vinac taken as 'score' and the count as days (?), against Brasseur's 'nine men … nine
  others'. hubeleh 'nine (days?)', like huvuc. cahbic 'make offering (?)'. ꜫinom 'jocote (?)', loo 'eat (?)',
  auazinic 'sacred observance (?)'.

## Departures from precedent (for the reviewer)
1. **ꜩac 'building' mt tz'aq** (U29, U30, U36), a restoration against the published ꜩac tzaq 'fall' (a different word).
2. **Calel mt Q'alel** (U27): restored, as plain-c Cucumaꜩ → Q'ukumatz; 035's Cale Camha stayed Kale (a different title
   compound, and uncertain).
3. **U7's verbs** read against Brasseur (see above).
4. **vinac as 'score' in the fasts** (U38–U41), against Brasseur's 'men'.
5. **ꜭhahal mt ch'ajal** by the letters, though the word is chajal (as 036's ꜭhux ch'ux; owner's earlier question 036 Q7).

## Questions for the reviewer
1. ꜭhahal ×3, xuꜭhapo, ꜭhaoh: mt by the letters (ch'ajal, xuch'apo, ch'aoj), or the words' modern forms (chajal, xuchapo,
   chaoj)?
2. tz'aq for ꜩac: is the glottal restoration acceptable (certain word, root of Ꜯacol), or tzaq by the letters?
3. U38–U41: 'nine score days (?)' or Brasseur's 'nine men'? The prayer's close (038) should settle it; the drafter of 038
   should keep the same reading.
4. Calel → Q'alel in the toggle (restored) or Kalel by the letters?
5. U7: the active reading of xe taconic, xe varan.

## Candidate new house renderings (for conventions.md)

| K'iche' (MS) | `l` | `i` | avoided |
|---|---|---|---|
| v chi ꜭha, v chi caam / cam (037) | its-mouth arrow(?), its-mouth cord(?) | the men of the arrow (?) and of the sling (?) (mt u chi' ch'a, u chi' k'a'm / kam; Brasseur's 'chefs-de-lances et chefs-de-frondes' in the note only) | lancers, slingers |
| ꜭhahal (037; = chahal) | guards | guards (mt ch'ajal by the letters; the word is chajal) | sentinels |
| canab, teleche (as nouns and verbs, 037) | prisoner(?), captive | prisoners (?), captives; took prisoners (?), took captives | slaves |
| quecalem, queꜫalem, reꜫalem, calem (037) | their-office(?) | office (?) (mt kekalem, keq'alem, req'alem, kalem by the letters) | dignity as certain, nobility |
| chap, chapic, xchapic (of titles, 037) | take, taking | taken (?) (into office) | seize power |
| ꜩac (037) | building | the building (mt tz'aq; the root of Ꜯacol); Nimac Ꜩac Tohil glossed once 'the Great Building of Tohil' | temple, pyramid, edifice |
| Ꜩutuha (building, 037; title, 035) | Tzutuha | Tzutuha (kept; mt Tzutuja) | Flowering Water, Fountain |
| Cahbaha (037) | Cahbaha | Cahbaha (kept; mt Kajb'aja; Brasseur's 'House of Sacrifice' in the note only) | — |
| cahbic, que cahbic, xe cahbic (037) | they-make-offering(?) | made offerings (?) (mt kajb'ik; the cahb of Ahcahb) | sacrificed, immolated |
| mevahic, mevahibal (028 meuahic) | fasting, fast | fasted, the fast (mt mewajik, mewajib'al) | — |
| beleh vinac, oxlahu vinac, vclahuh vinac; hubeleh (037) | nine score, thirteen score, seventeen score; one-nine | nine score days (?), thirteen score days (?), seventeen score days (?); for nine (days?) | nine men (Brasseur, note only) |
| tulul, ahache, ꜫinom (037) | zapote, ahache(?), jocote(?) | zapotes, ahaches (?), jocotes (?) | — |
| auazinic (037) | keeping-awas(?) | a sacred observance (?) (mt awasinik) | holy work |
| Popol Vuh (037; 001 Popo Vuh) | Council Book | the Popol Vuh | — |
| ilol rech, taol rech (037) | seer of-it, hearer of-it | its watchers and its listeners | spies |
| the garrison places of ¶2 and Xebalax, Xecamac, Chulimal (037) | names kept | as written (Brasseur's identifications in the notes only) | modern town names in `i` |

## Known forms used in a new sense (for the glosser's `__broaden__`)
- ꜭha: 'arrow (?)' in v chi ꜭha (U1, U2, U10, U24), beside 'say'.
- cam: = caam 'cord' (U1), beside 'take', 'die'.
- caam: 'cord (of a sling?)' in the title (U2, U10, U24), beside 'vine'.
- chi: chi' 'mouth' in the title v chi ꜭha.
- canab: 'prisoner (?)' (noun and verb, U9, U10, U12), beside 'sister (?)', 'bound'.
- calem: 'office (?)' (U16, U20), beside 010's guess.
- camic: k'amik 'taking' (v camic naoh, U18), beside 'died', 'now'.
- xcam: 'was taken' (of counsel, U16); covered by xk'am.
- chap, xchap: 'take (into office) (?)' (U18–U21).
- ꜩac: tz'aq 'building' (U29, U30, U36), beside tzaq 'fall'.
- vinac: 'score' in counts (U38–U41); check the entry.
- quil: 'it is seen (?)' (U30); covered.
- cuc: 'quetzal feathers (?)' with plain c (U32), beside kuk 'gather'.
- catoh: k'atoj 'offering' (U31); covered.
- tac: 'send' in xe tac (U19); covered.
- vaban: 'the men at the posts' (U11).
- varal: possibly for varan (U6), note only.
- ruꜭ: 'with (him)' to sleep with (U43); covered.
- vech, ave: 'mine', 'yours (?)' (U15).
- coxtum, ꜩalam, quehoh: defences (U24); covered.
- naht: 'long (of time)' in nahtic (U37); covered by the house row.
