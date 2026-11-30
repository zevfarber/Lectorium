# popol-vuh-029: drafter's notes

There are 50 units for 20 paragraphs (790 words). `cut.py` and `make_units.py` are unchanged; `cut.json` has 79 pieces
(0–78), and `t` comes only from it. `make_units.py` prints:
`OK: 50 units, 20 paragraphs, 790 words, longest 30 (U40); paragraph starts at U1, 2, 4, 6, 9, 12, 14, 17, 22, 25, 27, 29, 31, 35, 37, 39, 41, 43, 46, 48`.

## README 5b
None. Everything is kept as established: Aulix, Hacaviꜩ, Zuyva, Amac Dan, quiya, Camacu, vhalcut, Coꜫ and pa ꜩiyac are
printed as written. Where the English uses a house form, the note says what the hand has.

## Grouping
- U1 is the heading line on its own (Ximénez's indent). U2 and U3 split ¶2 at its full stop; each is a whole sentence.
- U4 joins the untying of the copal with cate vchac … qui camovabal, because the second half depends on the first.
  U5 keeps the three incense lines and E oxib ꜭo qui pom together (four pieces, 26 words). They form one pattern.
- U10 keeps the couplet pa be ya, pa zivan with xe ꜭoheic ꜩam tac huyub. U11 (xa hun xqui xe vi qui vach …) stands alone.
- U12 joins the puma and jaguar's cry with the first bird's cry (xe oquic / xoc). U13 joins the animals' joy with the list of birds.
- U14 (E cu xucuxuxinac …) is short, but joining it to U15's 26-word litany would give a unit of 32 words.
- U17 is three pieces about the sun drying the earth. U18 keeps the frame maha chela vla ꜫih … maha chela vla ꜫih whole.
- U24 keeps the three mata clauses together (28 words), since they make one counterfactual.
- U32 ends with “Acaroc!”, which opens the song. U33 and U34 are the song's two couplets, and U34 includes the tag.
- U38 keeps the quoted speech with its tag xeꜭha.
- U40 (30 words, the longest) keeps the two xavi xere halves of the Tamub sentence together.
- U41 is three short pieces about the Rabinaleb god. U46 keeps the two xhalcatih vi vꜭhabal lines together.

## Checks run
- make_units.py OK. Every unit has l, i and n.
- The 230 token forms are exactly the forms of novel-forms.json plus known-forms.json.
- I compared every mt by script with every published mt of the same form (001–028, case ignored). **One differs, on purpose:**
  - **xquil → xqil (U34).** The only published value is xkil 'they saw'. Here it is the song, where the four speak:
    'we saw' (q- before a vowel, as in xqilo). Brasseur: x-k'il, 'nous avons vu'.
- Where a form has more than one published value, the choice follows the sense:
  - ca is qa in ca ꜫih (U24), ca vach (U36) and xchi ca biyh (U48). It is ka in xe ca canah (U33, U38) and ca qui ban (U39),
    which are not understood (as in 028).
  - caꜩ is qatz in the song (U33), and katz in the narrative (U37).
  - quib is qib' in xoh paxin vi quib (U33), and kib' in chi quibil quib (U36).
  - oquic, xoc are oq'ik, xoq' 'weep, cry' (U7, U12), not ok 'enter'. cat is k'at 'burn' (U7), as in 010 and 023.
  - ic is ik' 'moon'. vchac is uchak 'its work' (U4). xic is xik, by the letters as published (U13, read 'wing').
- **New forms**: these are respelled letter for letter, with restorations only for these words:
  - **cat- 'burn' and its family**: cato → k'ato, caton → k'aton, catan → k'atan, vcatanal → uk'atanal. These follow
    the published k'at (Brasseur q = cuatrillo each time). vcatat stays ukatat (published).
  - **xcoqueh → xkoq'ej (U8)**, after 028's roq'ej. **Coꜫ → Koq' (U50)** is the same root, by the printed letter.
  - **tacahal → taq'ajal (U28)**, after 001's tacah → taq'aj.
  - **zaccuch → saqk'uch (U13)**, from k'uch 'vulture' (Brasseur zakquch). The reviewer may prefer saqkuch by the letters.
  - **xcamon → xk'amon (U45)**, after the house camol, xucamo (k'amol, xuk'amo).
  - **cachac → qachaq' (U33)**, after published chac → chaq' 'younger brother'.
  - **harub → jarub' (U15)**, **xabahir/xabahiric → xab'ajir/xab'ajirik**, **xchaquihic → xchaqi'jik** (published
    xchaqi'j), **roxchobichal → roxchob'ichal**, **v cabavilal → u k'ab'awilal** (published k'ab'awil).
  - **ꜩiyac → tz'iyaq (U50)**, as 021's aꜩiyac → atz'iyaq and 028's aꜩiac → atz'iaq. The reading itself is doubtful.
  - Not restored (kept by the letters): quir, quiro (kir), coxichal, rucaam, rucam, Mixtam, Caviztan, zacbizan(i/ic)
    (saqb'isan…), xquicotic, xꜭiz (xk'is is only the printed cuatrillo), Queleꜩu, xucuxuxinac, Ahꜯiquinaha
    (Ajtz'ikinaja), Ahbatena, chela, chacalic, yiꜩil, xcaoh, xchihtahic, xalaxic, vlemo (ulemo, not lemo'), xcanahic,
    cavachinic, Coxol, xuchap, yacamarinac, quicotem, quiar (kiar: the modern k'iyar, but the letters lack y and it pairs
    with the doubtful quiya), xpacatahic, Camacu, bixah, avi, Yolcuat Quiꜩalcuat, cachelic (qachelik), vꜩacut, Mexico,
    chahcar, Oliman, Dan, xzcaquin, vhalcut, Huntoh, halcatahinac, Ꜩoꜩiha Chimalcan (Tzotzija Chimalkan, ꜩoꜩ as 011's
    tzotz), Ahpozoꜩil, Ahpoxa, xauax, ꜭolehe, alubic, bayatahic, cahichal.
  - quiya keeps the published kiya (026 'they give'). The sense here is 'many (?)', but the toggle does not restore k'iya,
    because the reading is doubtful.

## Establishment log
Every item has a note in its unit:
- Start and paragraphs: Ximénez's indent at Vae cute (U1) and large N at Nim cut (U2). All other paragraphs are ours,
  and each note says so (U4, U6, U9, U12, U14, U17, U22, U25, U27, U29, U31, U35, U37, U39, U41, U43, U46, U48). The
  end of the part is at Brasseur's chapter 9 end; Vacate quicatonic begins 030 (U50).
- Corrections taken in: xchihtahic struck and rewritten (U20); cha written above the line (U44); Coꜫ with oc/oꜫ above the
  blot (U50); the blotted word after xa hun vbi, left out (U40).
- Letters: ꜭhumil and chumil (U1, U23, U30); zacbizani/zacbizan (U6, U27); xꜭiz (U10); Ꜫuz (U7); oquic/xoc with
  plain c (U7, U12); cato/cat (U6, U7); catan, vcatanal, vcutbal (U17, U20); tacahal (U28); xticar (U31); vca (U23);
  ꜭolehe (U47); Ahꜯiquinaha (U15); Ꜩoꜩiha, Ahpozoꜩil and their relation to 027's Zoꜩila Ha (U44, U45); Queleꜩu (U12);
  ꜩam, zaccuch, zivan (U10, U13); Aulix, Hacaviꜩ (U22, U26); v cabavilal (U22).
- Readings against Brasseur: rucaam/rucam (U5); chacalic, yiꜩil (U18); xcaoh (U19); quiya (U26); Camacu (U31);
  Mata (U24); xe quiar, xe caton (U27, U29); ta xoh petic (U36); vhalcut (U41); Amac Dan (U40); Zuyva (U35, U43);
  biyh (U48); pa ꜩiyac (U50).
- Punctuation: the song's quotation (U32–U34); xeꜭha chi quibil quib (U36); the doubtful speech Ꜭo chi naipuch …
  xeꜭha (U38, said in its note); xꜭha chupan qui ꜩih left unquoted (U21).
- **Discrepancy for the owner:** the establishment log calls the source formula `vꜭha chupan qui ꜩih` (0091), but the
  pinned text has `xꜭha chupan qui ꜩih`. I drafted from the pinned text (xch'a, 'it was said').

## Renderings chosen
- **zacbizan(i/ic)** is 'danced (?)', after Brasseur ('dansaient avec majesté'), marked as a guess each time. The
  letters begin with zac 'white, light'.
- **Ꜫuz que oquic** is 'sweet (?) was their weeping' (Brasseur 'Douces étaient leurs larmes').
- **qui xic** is 'their wings (?)', as the house's vxic zoꜩ. Brasseur's 'kite' (xic) and 'eagle' (cot) are given in the
  note; cot is rendered 'the eagle' with him.
- **Queleꜩu, Zaqui Coxol, Camacu, Mixtam, Caviztan, Yolcuat Quitzalcuat, Tepeu Oliman, Huntoh, Tzotziha Chimalcan,
  Ahpozotzil, Ahpoxa** are names, kept. Brasseur's glosses appear only in the notes, attributed to him.
- **Amac Dan** is Amac Tan in `i` (house, 028), and mt is Amaq' Dan by the letters. The owner may rule.
- **Tulan Zuyva / chi Zuyva** is Tulan Zuiva, Zuiva in `i` (house).
- **v cabavilal coh, balam …** is 'the gods of the puma, the jaguar …'.
- **mata … mata …** (U24) is rendered as a counterfactual ('we might not be alive (?) …, had the first animals not been
  turned to stone').
- **pa ec, pa ꜩiyac** is 'among the ec, in the hanging moss (?)', as 028.
- **vꜩacut ca vach** is 'the kinship (?) of our kind', after Brasseur's note, and marked as a guess.

## Proposed house renderings (not added to conventions.md)

| K'iche' (MS) | `l` | `i` | avoided |
|---|---|---|---|
| zacbizan, zacbizani, zacbizanic (029) | zacbizan(?) | danced (?) (Brasseur's 'danser' in the note; mt saqb'isan…) | dance as certain |
| cat, cato, caton; catan, vcatanal (029) | burned; hot, his-heat | burned (their copal); hot, his heat (mt k'at, k'ato, k'aton, k'atan, uk'atanal) | — |
| xabahir, xabahiric (029) | turned-to-stone | were turned to stone (mt xab'ajir, xab'ajirik) | petrified |
| v cabavilal (029) | their godhead | the gods of (the puma, the jaguar …) (mt u k'ab'awilal) | divinity |
| Zaqui Coxol (029) | Zaqui Coxol | Zaqui Coxol (name kept; Brasseur's 'White Fire-Rubber' in the note; mt Saqi Koxol) | translating the name |
| Queleꜩu (029) | Queletzu | the bird called Queletzu (mt Keletzu) | — |
| caꜩ cachac (song); caꜩ, qui chac (narrative) (029) | our-elder-brothers, our-younger-brothers; their-… | our elder brothers and our younger brothers; their … (mt qatz qachaq'; katz ki chaq') | kinsmen |
| Camacu (029) | Camacu | the song called Camacu (Brasseur's 'we see' in the note; mt Kamaku) | — |
| Yolcuat Quiꜩalcuat (029) | Yolcuat Quitzalcuat | Yolcuat Quitzalcuat (Brasseur's Quetzalcoatl in the note) | Quetzalcoatl in `i` |
| Amac Dan (029) | Amac Dan | Amac Tan (house, 028; mt Amaq' Dan by the letters) | — |
| Huntoh (029) | Huntoh | Huntoh (mt Juntoj; Brasseur's 'One Rain' in the note) | — |
| Ꜩoꜩiha Chimalcan (029) | Tzotziha Chimalcan | Tzotziha Chimalcan (name kept; mt Tzotzija Chimalkan; 027's Chamalcan) | Bat House in `i` |
| Ahpozoꜩil, Ahpoxa (029) | names kept | Ahpozotzil, Ahpoxa (mt Ajposotzil, Ajpoxa) | — |
| coxichal; qui cahichal (029) | the-three-of-them; their-four-together | the three of them; the four of them (mt koxichal, kajichal) | — |

## Doubtful readings and guesses (all marked (?) in `l` / `i` and called guesses or inferred in the notes)
- U4: vchac 'its work'. U6, U7, U27: zacbizan. U7: Ꜫuz. U8: vachih. U10: xꜭiz, yacatah. U11: xqui xe vi.
- U13: rip, xic 'wing', zaccuch. U14: xucuxuxinac. U18: chela, chacalic, yiꜩil. U19: xcaoh, acanoc. U20: xchihtahic.
- U21: vlemo 'reflection'. U23: vca 'arm'. U24: yacamarinac, honel, ca ꜫih. U26: quiya 'many'. U29: quiar.
- U30: xpacatahic, the particle qui. U31: Camacu. U33: paxin, ca. U34: avi. U35: hach 'part'. U36: cachelic, vꜩacut.
- U38: chahcar, and whether it is speech. U39: vcatat. U40: Amac Dan. U41: xzcaquin, vhalcut. U42, U44: cha.
- U46: chirih abah. U47: xauax, ꜭolehe. U48: alubic, bayatahic. U50: Coꜫ, ꜩiyac.

## Known forms used in a new sense (for the glosser's `__broaden__`)
- quiya 'many (?)' (U26), beside 'they give'.
- xic 'wing (?)' (U13), beside 'hawk' and the name Xic (the house's vxic 'wing').
- cot 'eagle' (U13), beside 'dig'.
- hach 'part, separate (?)' (U35), beside 'harvest'.
- vca 'arm (?)' (U23), beside 'second' and 'branch'.
- xvachin 'appeared' (U23, U30), beside 'bore fruit'.
- caꜩ 'our elder brothers' / 'their elder brothers', as before. xquil 'we saw' (xqil, U34), beside 'they saw'.
- yacamarinac is new, but mata 'would not be (if)' (U24) is a clearer sense than the published 'it will not be'.
- oquic 'crying (of animals)' (U12) and xoc 'cried (of a bird)', as before.
