# popol-vuh-035: drafter's notes

There are 68 units across 28 paragraphs (1025 words). `cut.py` and `make_units.py` were already in the directory, and `t` comes
only from `cut.json` (103 pieces, 0–102). `make_units.py` prints:
`OK: 68 units, 28 paragraphs, 1025 words, longest 33 (U56); paragraph starts at U1, 3, 5, 7, 10, 13, 16, 18, 21, 24, 26, 29, 32, 34, 37, 39, 42, 45, 47, 50, 53, 55, 57, 60, 62, 63, 66, 68`.

Aids used: the packet (the established text and the log), conventions.md, the published 001–034, popol-vuh-glossary.json, 034's
working files and review.md, and Brasseur 1861 (OCR lines 33195–34040: book 4, chapter 7 and the first half of chapter 8, the
K'iche', the French and the footnotes). I opened no modern translation and recalled none.

## README 5b (two corrections, both in the house formula "The manuscript has X, a misprint for Y, corrected here", per 034 R2)
- U31 (¶12, 0111 c. l.31): `aha Ztayul` → `ahau Ztayul`. The note opens with the formula and cites Brasseur's note ('Aha-Ztayul,
  dit le texte, pour Ahau-Iztayul'). It says that only the title is corrected and that the name stays Ztayul.
- U56 (¶22, 0113 l.7–9): `beleheb chi ahauab chi ahauab Cauiquib` → once. The note opens with the formula and then explains the
  longer struck dittography.
- The established text carries both corrections, so `t` already has the corrected words.

## Grouping
- A sentence is the normal unit. Pieces ending in `;` are joined where the second half completes the first or makes a couplet:
  U2, U4, U8 (the ꜩelal / cayeual couplet), U9, U10, U12, U14, U16, U19, U20, U21, U22, U33–U36 (each its own piece), U38, U41, U42,
  U45 (chiri … chiri naipuch), U46, U47, U48, U49, U50, U51, U52, U54, U55, U58, U62, U68.
- U5 + U6 are one sentence in Ximénez (`;` then the list). I kept them as two units (9 and 29 words), because U6 is a whole clause
  with its own list.
- U51 joins two sentences (pieces 77, 78; 7 + 6 words): the split into nine clans and the settling of the quarrel. They are one
  step in Brasseur's French.
- U56 (33 words) is one piece with no stop inside it: the sharing of titles and the count of lords per house.
- The title lists are cut at Ximénez's indents: U60/U61, U62, U63/U64/U65, U66/U67, U68.

## Checks run
- I compared every mt by script with every published mt of the same form (001–034, case ignored). **One form differs, on purpose:**
  - **cucah → kuk'aj (U35)**, where 033's published value is quk'aj 'we drink'. Here the drinkers are the three houses (chi cucah vi
    cuquiya … chi qui veeh vi qui va), so c- is 'they' (k-), not 'we' (q-). Brasseur reads c'uqah. The k' of the certain verb uk'
    'drink' stays restored, as published.
- Where a form has more than one published value, I chose by the sense:
  - ca is ka (ongoing) in U6, U10, U11, U33, U54, and qa 'our/we' in U37, U39, U59.
  - xcah is xqaj 'went down' in U2 and U16 (as 014's xa chiquih xcah vi), and xkaj 'they wanted' in U19.
  - xcam / cam is kam 'die' in U16 and U19.
  - chi before cut / cu is chik (U22, U50, U63, U66), as published. chi vi is chik in U41 ('in its turn') and U58 ('still'). Every
    other chi is chi.
  - quetal is qetal 'our sign' (U37), the published value for the same phrase. chique is chike.
- **qui → k'i 'many'** in U22 (Qui chi cut), U45 (Chiri cut qui xqui ban), U47 (e qui chic) and in quiatac / qui chi naipuch (U57).
  This follows 034's ruling R2 (Brasseur 'Un grand nombre', 'en grand nombre', 'en nombre fort considérable', 'fort nombreux').
- **Restorations in new forms.** Everything else is respelled by the letters.
  - Ismachi' (the place name): the letters of 032's ismachi' 'beard', glottal and all. See Q2.
  - **Q'umarkaaj** for plain-c Cumarcaah. The name is certain, and the house supplies q' for plain-c Cucumaꜩ. The double a is kept.
    See Q3.
  - ruk' for ruq (U3, U4, U31, U43), the certain word ruꜭ 'with'. See Q1.
  - kuk'iya / kuk'ia for cuquiya / cuquia (U35, U49): the noun of the same certain verb uk' 'drink'.
  - k'amowab'al (U37): the house camovabal.
  - Q'ukumatz for both Cucumaꜩ (U43, plain c) and Cuꜫumaꜩ (U61, tresillo).
  - K'iataq for quiatac (U57), on the k'i of U22.
  - K'iche'eb' for Quicheeb (U67).
  - nuk'b'al / xnuk' (U23, U55): the published nuc nuk'.
  - xk'utux (U24): 034's cut k'ut 'show'.
  - q'aq'wachinik, q'akwachin, q'aq'ar, Q'alel: the tresillo is in the hand.
- **Not restored**, by the letters: amakelab', kajle, chun, Konache, Kotuja, Istayul / Stayul, xajawar / ajawar / xajawarik, nimja,
  rii, juwinaq, kumatzil, kachob', tzelal, kayewal, chaoj (see Q4), yujuj, moxwachinik, moxwachib'al, xkikowitzaj, xretal, kukib',
  tijoj, tijox, kamisanik, xenajik, xenajinaq, takel, telechexik, teleche, kanab'ix, xtiker, pusunik, munil, alab'ilaxik, winaqix,
  chakix, xmaixik, pokob'axik, yokotaj, alachinaq, rokik, tepewal, siij, kuchb'al, ocha, pakub'al, ixoqal, achijal, xkob', wuq,
  tikpan, Nijaib', xrokex, xrolea, nimarik, moloxik, jachajox, tzakon, jachowik, tzolb'ej, tzolkakb'ej, kakb'ej, pax, b'eletaq,
  Xb'anom, ch'aojil (ch' because the hand has the cuatrillo), anam, xutzirisaxik, xtole, maijinaq, chakat, xjachatzox, xukolela,
  Saqikib', Saqik, chinamital, all the title words (Chokoj, Popol, Chituy, Lolmet, Kejnay, Pajom, Tzalatz, Ajtzik, Kale, Yakolatam,
  Saqlatol, Yeoltux, Tzutuja).
- Señor Obispo: the Spanish is kept as it is in mt.

## Establishment log: where each item is treated
- Start on 0110 l.5 (fol. 49v), Brasseur IV.7, and the Chi Izmachi / Chiꜩmachi reading: U1. End on the last line of 0113 (fol. 51r): U68.
- Indents: ¶1 (U1), ¶17 (U42), ¶24 (U60, the large V), ¶25 (U62), ¶26 (U63), ¶27 (U66), ¶28 (U68).
- README 5b: U31, U56.
- Ximénez's corrections:
  - 1 be[le]heb: U3.
  - 2 cumaꜩil pro nimha: U7.
  - 3 the marginal amac and vinaquirem: U44.
  - 4 ꜩolbeh quib / cacbeh, a reconstruction: U50.
  - 5 the marginal tinamit: U54.
  - 6 ucolela above the line: U56.
  - 7 caib chi ahau Zaquiquib from the margin: U56.
  - 8 ahauab with ha above, which I place "near the foot of this column": U68. Q7 asks the reviewer to check the unit.
- Read against Brasseur, image followed:
  - Iztayul / Ztayul: U4, U15, U31. amaquelab: U1. ꜫaꜫvachinic: U10. ꜫacvachin: U49. yocotah and choc chique: U27.
  - xcoquibeh: U18. qui taquel (doubtful): U19. xticaric: U25. xticar: U26. xtiquer: U21. munil: U22. v caha: U33.
  - ca camouabal, ca pacubal, quetal: U37. cochoch: U45. chuꜭhaxic: U42. v ꜭhaohil (doubtful): U51.
  - Cucumaꜩ: U43. Ah Cuꜫumaꜩ: U61. colehe: U62, U67. Cale Camha: U64. Aulix: U64. The Ꜩutuha / Ꜫalel Zaquic comma: U68.
- Divisions:
  - rii: U6, U14. xquicouiꜩah (undivided): U12. xretal: U12. cachob: U7. xroquex oc, xrolea: U44.
  - Señor Obispo and canoc: U54. beletac: U51. The cahi blot: U56. The Caib blot: U68.
  - The grouping of the titles: U61, U64 (both say it is doubtful). chi ca biyh (cabiÿh): U59.

## Names and titles in English
- **Izmachi**: chi is taken as 'at' (chiri chi Izmachi 'there at Izmachi'). The name is glossed once, 'At the Beard' (U1), from
  032's izmachi and Brasseur's 'A la barbe'.
- **Cumarcaah** is kept. Brasseur's report of Ximénez's 'rot, grow old' + 'hut' is in the note only.
- **Cotuha, Iztayul / Ztayul, Conache** are kept as written. Ztayul (U15, U31) is not normalised to Iztayul, by the log
  ("printed as written").
- **Beleheb Queh** is kept and glossed once, 'Nine Deer' (U3).
- **Ꜫalel Ahau / Ahau Ꜫalel / Ꜫalel Zaquic → Q'alel** (the tresillo respelled as in Q'ucumatz). **Cale Camha** has plain c and is
  kept as Cale, as written, on the Coaviquib precedent.
- **Cucumaꜩ, the lord (U43) → Q'ucumatz** (house row for plain-c Cucumaꜩ). The note says this is a lord bearing the god's name.
- **Zaquiquib / Zaquic** are kept as written. Brasseur has Zakik.
- **Cauiquib** (U6, U39, U56, U60, U62) is kept as written (025 spelling, 034 R1). **Nihaib** (U39) is kept as Nihaib, without
  the plural.
- **Aulix → Auilix in `i`** (house 029). **Hacauiꜩ → Hacauitz.** **Cavec** is kept (house 031).
- **The titles (U61, U64, U66, U68)** are kept in K'iche' in `i`, in the manuscript letters with the Parra letters respelled (034
  R3). The initial V is kept (Vchuch Camha, Vtzam Pop), as in Vucub Caquix and Amac Vquincat. The notes give Brasseur's French and
  his warning that he does not answer for the sense. `l` glosses only the transparent parts (He-of Tohil, Great Chocoh, Council(?)
  Person, His-mother Camha, Its-tip Mat). The unknown parts are kept as they are.

## Doubtful readings and guesses (marked (?) in `l`/`i`, and called guesses or inferred in the notes)
- ¶1–2:
  - U1 amaquelab 'settled'.
  - U2 xcah 'went down' (the building sense is Brasseur's), cahle 'fourth (generation)'.
  - U3 xu 'and'; the q of ruq.
- ¶4–5:
  - U7: the whole line, cumaꜩil 'serpents' and cachob 'two divisions'.
  - U8 ꜩelal, cayeual. U9 chaoh, yuhuh, and amac 'peace' (against amac 'nation').
  - U10 moxvachinic, ꜫaꜫvachinic. U11 nuc maih.
  - U12 xquicouiꜩah 'make pass' (or 'strengthen'), xretal 'as the sign'.
- ¶6–7:
  - U14 cuquib. U15 tihoh / tihox 'punish'.
  - U16: Brasseur takes ma nabe xcam ta the other way; the note says so.
  - U17 xenahic, chaquimal.
- ¶8–10:
  - U19 taquel 'alone'. U20 telechex, canabix.
  - U22 munil, alabilaxic, vinaquix. U23 chaquix.
  - U24 xmaixic, xcutux (the whole wish is after Brasseur). U25 pocobaxic.
- ¶11–14:
  - U27 humah, yocotah, alachinac.
  - U29 quixic 'thorns' (Brasseur's bloodletting).
  - U33: the whole line, caha, ziih.
  - U35 canab 'sisters' (or captives), rahil 'price'. U36 ocha 'drink from cups'.
- ¶15–17:
  - U37 pacubal. U38 xcob (house 'set apart (?)'), vuc 'seven', ticpan. U39 culel 'joined (?)'.
  - U40 naht 'for long'. See Q5.
  - U41 xcocotah.
  - U44: the whole line, xroquex, xrolea.
- ¶19–20:
  - U49 ꜫacvachin, ꜩacon, the whole clause on the drinks.
  - U50 ꜩolbeh, ꜩolcacbeh, cacbeh, and the reconstruction itself.
  - U51 beletac 'nine', ꜭhaohil, anam 'sisters'.
- ¶21–23:
  - U53 Xoher oc. U54 xtole 'deserted'.
  - U55 ꜫaꜫar, maihinac, chacat.
  - U56 xhachaꜩox, hutac vi chi ꜫaꜫ, xucolela.
  - U57 quiatac. U58: the whole line, after Brasseur.
- ¶25: U62, U67 colehe 'in order', and vachin v vach 'will be shown'.

## Departures from precedent (for the reviewer)
1. **naht … xqui ban (U40)**: the English has 'They stayed a long time (?)', against the house row 'they spread far (?)'. Here the
   clause is followed by finding a new citadel, and Brasseur renders 'Et longtemps ils firent (leur demeure)'. 034 already notes
   that naht is 'far' of place or time. If the reviewer prefers the row, the fix is "Far (?) they spread there at Izmachi".
2. **cucah kuk'aj (U35)** against the published quk'aj. See the checks above.
3. **colehe (U62, U67)**: the published sense is 'winding, twisting (inferred)'. Here it is 'in order (?)', after Brasseur. The mt
   kolej is unchanged.
4. **amac 'peace (?)' (U9)** against the house amac 'nation'. U44's v xe amac stays 'the nations'.
5. **quixic (U29)** keeps the published 'thorns'. Brasseur's 'piercing oneself (with thorns)' is in the note only.
6. **xcah (U2)**: `i` has 'went down (?)', the published value, with Brasseur's building sense in the note. It is not 013/026's
   'began'.

## Candidate new house renderings (for conventions.md)

| K'iche' (MS) | `l` | `i` | avoided |
|---|---|---|---|
| Chi Izmachi, Izmachi (034, 035) | At Izmachi | Izmachi (glossed once 'At the Beard'; mt Chi Ismachi') | Chitzmachi, translating the name |
| Cumarcaah (035) | Cumarcaah | Cumarcaah (mt Q'umarkaaj; Ximénez's etymology via Brasseur in the note only) | Utatlan, Gumarcaah |
| Cotuha; Iztayul / Ztayul; Conache (035) | names kept | Cotuha; Iztayul and Ztayul as written; Conache (mt Kotuja, Istayul / Stayul, Konache) | normalising Ztayul |
| Beleheb Queh (035) | Beleheb Queh | Beleheb Queh, glossed once 'Nine Deer' (mt B'elejeb' Kej) | — |
| Cucumaꜩ, the lord (035) | Q'ucumatz | Q'ucumatz (the lord who bears the god's name; mt Q'ukumatz) | Gucumatz |
| nimha (035; 025 nim ha) | great-house | the great houses (mt nimja) | palaces |
| huvinac cahib (chi nimha) (035) | one-score four | twenty-four (great houses) (mt juwinaq kajib') | — |
| xahauar, xe ahauar, xahauaric (035) | he-became-lord | reigned (mt xajawar, ajawar, xajawarik) | became king |
| ruq (035) | with | with (= ruꜭ; mt ruk') | — |
| ꜫaꜫal, tepeual (035; 027 tepeval) | glory, majesty | glory and majesty (mt tepewal) | — |
| moxvachinic, ꜫaꜫvachinic; qui moxvachibal; xe ꜫacvachin (035; 014 ꜫaꜫvachibal) | mox-facing(?), fire-facing(?); envy(?); they-envied(?) | envy (?), jealousy (?); their envy (?); envied (?) one another | — |
| chaoh, yuhuh; v ꜭhaohil (035) | quarrel(?), tumult(?) | quarrel (?), tumult (?) (mt chaoj, yujuj; ch'aojil only where the hand has the cuatrillo) | — |
| xenahic, xenahinac (035) | its-taking-root(?) | the beginning, took root (mt xenajik, xenajinaq) | cradle |
| pocob labal; pocobaxic (035) | shield war; being-shielded | the shield of war; the fortifying (?) (mt pokob'axik) | — |
| puzunic (035) | sacrificing | the sacrificing (mt pusunik; house puz) | immolation |
| teleche vinac; xe telechexic, xe canabix (035) | captive people; captured(?), imprisoned(?) | the captives; taken captive (?), made prisoners (?) | slaves |
| zivan tinamit (035) | ravine citadel | the ravines and the citadel | fortress |
| naual ahauab (035) | spirit-power lords | lords of spirit power (as e naual vinac) | magician kings |
| rahil canab, rahil mial; anam, mial (035) | its-price canab(?), its-price daughter | the price (?) of sisters (?), the price (?) of daughters (Brasseur's 'sœurs', marked) | bride-price as certain |
| cuquiya / cuquia (035) | their-drink | their drink (mt kuk'iya, kuk'ia) | — |
| camouabal (035; 027 camovabal) | our-thanksgiving | our thanksgiving (mt k'amowab'al) | — |
| Ca culel quib (035) | our-spouse ourselves | Let us be joined (?) to one another | Let us unite |
| Señor Obispo (035) | Lord Bishop | the Lord Bishop (Spanish kept in mt) | — |
| the Cauiquib, Nihaibab, Ahau Quiche and Zaquic titles (035) | transparent parts glossed, the rest kept | kept in K'iche' (the Ahpop, the Ah Tohil, the Nim Chocoh Cavec, the Popol Vinac Chituy, the Lolmet Quehnay, the Vchuch Camha, the Ahau Q'alel, the Cale Camha, the Yacolatam Vtzam Pop Zaclatol, the Tzutuha …); Brasseur's French in the note only, marked | Brasseur's 'Grand-Élu', 'Ministre', 'Majordome' in `i` |
| Ꜫalel (Ꜫalel Ahau, Ahau Ꜫalel, Ꜫalel Zaquic); Cale Camha (035) | Q'alel; Cale | the Q'alel Ahau, the Ahau Q'alel, the Q'alel Zaquic; the Cale Camha (plain c, as written) (mt Q'alel; Kale) | Galel |
| Zaquiquib, Zaquic (035) | names kept | the Zaquiquib, Zaquic (mt Saqikib', Saqik) | Zakik |
| colehe v nimha (035) | in-order(?) its-great-house | their great houses in order (?) (mt kolej) | — |

## Known forms used in a new sense (for the glosser's `__broaden__`)
- izmachi: the place name Izmachi (U1 …), beside 032's 'beard'.
- qui: k'i 'many' (U22, U45, U47, U57). This is already broadened in 034; check whether the entry now carries it.
- cucah: kuk'aj 'they drink' (U35), beside 'we drink'.
- colehe: 'in order, ranked (?)' (U62, U67), beside 'winding'.
- amac: 'peace (?)' (U9), beside 'nation'.
- xcah: 'went down' of lime and white earth, building (U2). Covered by the existing entry; the sense is Brasseur's.
- canab: 'sister (?)' (U35, U49), beside 'a bound'.
- caha: in vaim v caha 'feasting (?)' (U33), after Brasseur 'orgies'.
- culel: 'be joined (as spouses) (?)' in Ca culel quib (U39).
- naht: 'for long' (time) (U40).
- tih: 'try out' (their glory) (U2). Covered.
- cucumaꜩ: the lord Q'ucumatz (U43), beside the god.
- cabauil and the rest: no change.
- vachin: in vachin v vach 'will be shown, explained (?)' (U62). Covered by 'show the face, appear'.
- tem: 'bench, seat' (U55). Covered.
- chuvach: 'belonging to, of' (a house) (U6, U60 …). Check the entry.

## Open questions for the owner (for QUESTIONS.md)
1. **ruq (U3, U4, U31, U43).** The established text prints q, a letter the published parts do not use; they have ruꜭ. Is q the
   reading the establisher intends, or should it be ruꜭ? The draft keeps ruq and gives mt ruk'.
2. **Ismachi' with the glottal stop (mt)** for the place name, from 032's ismachi' 'beard'. Or should it be Ismachi by the letters,
   since the name's etymology is Brasseur's?
3. **Q'umarkaaj (mt)** for plain-c Cumarcaah. The q' is supplied for a certain name, as the house does for plain-c Cucumaꜩ. Or
   should it be Kumarkaaj by the letters?
4. **chaoh**: chaoj by the letters, beside ch'aojil where the hand has the cuatrillo. Should the toggle restore ch' everywhere?
5. **naht … xqui ban (U40)**: 'stayed a long time (?)' (time, as now), or the house 'spread far (?)'?
6. **Cale Camha (U64)**: kept as Cale. Or should it be Q'ale / Q'alel, taking the plain c as Ximénez's usual unmarked q'?
7. **Ximénez's correction 8** (ahauab with ha above, 0113 c. l.36). U68's note places it near the foot of the column. The
   reviewer should check that this is the right unit.
