# popol-vuh-023: drafter's notes

There are 48 units for 14 paragraphs (652 words). `cut.py` and `make_units.py` are unchanged from 022. `cut.json` has 72
pieces. `groups.py` merges consecutive pieces within a paragraph, and `units_src.py` holds mt / l / i / n. `make_units.py`
takes `t` only from cut.json, so no `t` was retyped. It prints:
`OK: 48 units, 14 paragraphs, 652 words, longest 29 (U11); paragraph starts at U1, 2, 8, 10, 16, 19, 23, 25, 28, 32, 34, 39, 44, 47`.

Grouping: the couplets are kept whole. U2 has the two xchi ca biyh lines. U7 has quix ca zach / quix camizah with the
closing tag. U11 joins the holomax line to mavi chu hom quic ive, which plays on the same quic. U12 has the three xa lines
and the ral couplet, U16 zachic / maixic, U17 the two oher lines, and U18 ahꜩa, ahtucur with chi mac, chi labal. U24 has
the drying and the sprouting again. U39 has canahoc / xcanah, U41 nabe … nabe, U45 the two xe acan lines, and U46 Hun …
hun with vpam cah, vvach vleu. U11 (29 words) is the longest. It is one sentence of the sentence on Xibalba, and it is
not cut, because the holomax line and its pair would be split.

## Checks run
- make_units.py OK (tiling, paragraph starts, one mt per WORD_RE token, the JSON loads).
- I compared every mt by script with every mt of the same manuscript form in published 001–022 (case ignored). **No
  form differs from all its published values.** Where a form has more than one published value, the choice follows the
  sense: ca qa 'we/our' (¶2, ¶4), ca ka 'ongoing' in ca ziquin (U23) and ca chacanic (U47). chi chik in Are chi cu (U30,
  with the c shared, as 007 and 022), otherwise chi. quih q'ij throughout, as the establishment log asks (the published
  kij is a different word). que ke. quech kech 'of them' (U25). acan aq'an 'climb'. cat k'at 'burn'. cam kam 'die'.
  Ha ja 'house' in Nicah Ha. catit katit (narrative).
- **New forms** are respelled letter for letter, with nothing restored, except:
  - Cazam → K'asam (U28, U30, U31). It is the ꜭaz 'live' of ꜭazlem with plain c, as 017's cazlic → k'aslik, and the
    text explains the name by the canes' sprouting. If the reviewer finds -am uncertain, use Kasam.
  - quihiloxic → q'ijiloxik (U41), as the log asks for every quih.
  - xcabauilax → xk'ab'awilax (U27), from the published cabauil k'ab'awil.
  - The -inac and -oc endings follow the published practice (-inaq, -oq): licarinac likarinaq, xchacatahinac
    xchakatajinaq, xoheroc xojeroq.
  - Not restored: quecail (kekail, though probably the word of q'eq 'black'), cachbil (kachb'il), riy, chitaa,
    pacol (pakol), vviquic / xquivic / vica (uwikik, xkiwik, wika), tolob (tolob'), ahtucur (ajtukur, the tukur
    'owl' needs nothing).
- README 5b: U30's note opens "The manuscript has chata vleu, a misprint for Chatam Vleu, corrected here." (¶9, 0073
  lower third). U39's note opens "The manuscript has pucba chah, a misprint for Pucbal Chah, corrected here." (¶12,
  xavi xcanah chi Pucbal Chah chivi, the occurrence on 0074 l.5. The ¶3 occurrence is on 0072, and the ¶11 one is on
  0073 with the blot.)
- Every item in the establishment log is mentioned in its unit's note:
  - byh / biyh: U1.
  - xchi ca biyh twice, and the indent at Chitaa: U2.
  - Xhunahpu: U3, U22.
  - coquic: U8, U23.
  - mana nim chi quih, chuxic and chu hom (a/u), ruꜭ, ico chibal, the isolated x, and the stroke over the first quic: U11.
  - ahmoquer and chacna vmac: U14.
  - licarinac: U16.
  - quih and ꜩa: U17.
  - cabavil inked over, and the struck oher: U18.
  - zaquilah moxvach, and quecail with plain c: U19.
  - cacal: U21.
  - catit (tall looped tit): U23.
  - xubinahʒah, and Ximénez's underlining of the names: U27.
  - quetax: U33.
  - The indent at Va cute, and the mark above ri: U34.
  - xbe / xhe, and the blot and the supralinear chah: U35.
  - vhunahpuil: U38.
  - quihiloxic: U41.
  - The blot on nicah zac: U45.
  - xegoheui, and hun cu quih: U46.
  - cachacanic: U47.

## Decisions
1. **Are ri ahmac … quix oc vi (U14).** I read this as a focus construction: 'it is the sinners … that you shall go to
   (enter)', with vi pointing back to them. Brasseur reads the list as an address to Xibalba ('Vous donc, hommes
   pervers …') and oc as oꜫ 'weep' ('pleurez-le'). The note gives both. The toggle keeps ok. The reviewer should weigh
   this.
2. **The names of the canes (U27–U31).** They are kept in K'iche' in `i`, as the house rule says for names. Each is
   glossed once in apposition (Nicah Ha, Middle of the House; Nicah, Middle; Cazam Ah, Living Cane; Chatam Vleu,
   Levelled Earth (?)), because the text itself explains the names by their meaning. After that the bare names are
   used.
3. **zaquil al, zaquil ꜭahol (U13, U41).** I followed the house `i` ('the clear light of the children, the clear light of
   the sons', 004). In U41 ('worshipped by the clear light of the children …') it reads stiffly. 'The children of light,
   the sons of light' may suit these contexts better, where the people are owners or agents. This is open.
4. **Who rises (U45–U46).** The grammar does not name who climbs into the sky. Brasseur supplies '(leurs pères)'. The
   ABOUT follows the brief (the boys become sun and moon), and `i` keeps a bare 'they'. The note says the grammar does
   not decide.
5. **cachbil xuxic (U48)** is read by the grammar: 'they became their companions', of the two who rose. Brasseur has
   'ils avaient été les compagnons' (of the fathers).
6. **pacol (U5, U43)** is 'avengers (?)', after Brasseur. It is an agent noun in -ol, and its root is unknown.

## Doubtful readings and guesses (all marked (?) in `l` / `i` and called guesses in the notes)
- **U11:** cochibal 'forbearance (?)'. The isolated x. ruꜭ 'and'.
- **U12:** acam 'pots (?)'. xa chuch chire xheraxic 'the shelling of maize (?)' (not understood). tolob 'wilderness
  (?)'. chah 'to keep (?)'.
- **U13:** xa noh chi ꜩaco rib chi vach 'only the bees (?) shall breed (?)' (not understood; Brasseur followed).
- **U14:** ahmoquer, chac na vmac.
- **U15:** taon 'heed (?)'.
- **U16:** licarinac 'began (?)'.
- **U17:** ꜩa 'evil (?)'.
- **U18:** xibal 'fearsome (?)'.
- **U19:** quecail 'black (?)', ahmoxvach 'two-faced (?)', ahlaꜩab 'oppressors (?)'.
- **U20:** on, culutahic (not understood).
- **U21:** cacal 'glory (?)'. In 013 it was 'angry (?)'.
- **U33:** quetax 'descendants (?)'.
- **U34–U35:** vic 'adorn, honour (?)'.
- **U38:** xchatah 'went no further (?)'. v Hunahpuil.
- **U40, U42:** cub / cuba 'set at rest (?)'.
- **U47:** ca chacanic 'rose up (?)'.
- **U8:** que tahic coquic: tah taken as tajin 'be at it'. Brasseur has 'se prosternèrent'.

## Known forms used in a new sense (for the glosser's `__broaden__`)
- ahbiz 'one of grief' (U14). In 001 it is 'one who ponders'.
- quic 'rubber ball' in chu hom quic ive (U11). Already in the glossary as 'rubber'. The pun with 'blood' is noted.
- chah 'keep, guard (?)' (U12).
- noh in xa noh (U13), not 'fill' here (?).
- oc 'enter, go to' in quix oc vi (U14). It is the published ok, but in a focus construction.
- on (U20), not 'perhaps' here.
- cacal 'glory, majesty (?)' (U21), beside 013's 'angry (?)'.
- culoc 'hither (?)' (U45), beside 020's 'came down (?)'.
- chacanic 'rising (?)' (U47), beside 003's 'on all fours'.
- camoc 'died' (U32), a statement, not the optative.
- cuyu 'bear, take upon oneself (?)' (U6).
- cuba 'set at rest, comfort (?)' (U42).
- xcoh 'was put' (U31), not 'we shall'.
- quitic = qui tic 'they plant' (U30), written as one word.
- xquitic = xqui tic (U23, U29, U31).
- choc 'became (the name)' in bi choc (U27, U29).
- natabal 'remembrance' (new, U25, U31).

## Proposed house renderings (not added to conventions.md)

| K'iche' (MS) | `l` | `i` | avoided |
|---|---|---|---|
| pacol (023) | avenger(?) | the avengers (?) | — |
| Nicah Ha, Nicah, Cazam Ah, Chatam Vleu (023) | Middle House, Middle, Living Cane, Chatam Earth | names kept; glossed once in apposition (Middle of the House, Middle, Living Cane, Levelled Earth (?)) | translating the names throughout |
| ahꜩa, ahtucur (023) | of-evil(?), of-owls | the ones of evil (?), the ones of the owl | Itza, Tucur as peoples (Brasseur's guess, in the note only) |
| xcabauilax (023) | they-were-made-gods | were worshipped as gods | deified |
| pom (023) | copal | copal | incense |
| vchumilal cah (023) | its-stars sky | the stars of the sky | — |
| cachbil (023) | their-companions | their companions | — |
