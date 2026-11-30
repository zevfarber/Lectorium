# popol-vuh-028: drafter's notes

There are 54 units for 24 paragraphs (937 words). `cut.py` and `make_units.py` are unchanged from 027. `cut.json` has 88
pieces (0–87), and `t` comes only from it. `make_units.py` prints:
`OK: 54 units, 24 paragraphs, 937 words, longest 31 (U47); paragraph starts at U1, 3, 5, 7, 9, 11, 14, 15, 18, 20, 24, 25, 28, 32, 35, 36, 39, 41, 44, 46, 48, 50, 52, 53`.

## README 5b
None. The variant spellings of the gods' names (Aulix, Avlix, Pavlix, Avilix, Paavlix, Hacaviꜩ), Tulan Zuyva, Caquixha
and ꜭhuꜭhax are all printed as written. The English uses the house forms, and each note says what the hand has.

## Grouping
- U1 joins the arrival on the mountain with the gathering (cut at the semicolon). U2 is the counsel and the naming of Chi Pixab.
- U3 keeps In va, in Queche vinac! together with the naming of Tamub and its tag xuꜭhax ri Tamub. U4 is all of Ilocab's
  naming (three pieces) with the tag xeꜭha … ta xcoh qui bi.
- U5 joins the Cacchiqueleb and the Rabinaleb, since are chi cu vbi xuxic refers back to both.
- U9 keeps the couplet mahabi va, mahabi echa with its clause. U11 keeps the two crossing clauses (Ma cu calah … ;
  quehe ri mahabi palo …) together. U13 is the naming of the crossing with vhachon rib ha.
- U14 is all of ¶7. U17 is the rest of the wives' list (three pieces, 27 words).
- U20 is the gods' speech opening with its couplet (Xa ta coh bec; xa ta pu coh yacatahic). U21 is the request to be
  hidden with Mi xyopih vzaquiric. U22 is the long question and U23 its last line with the tag. The speech spans four
  units because joining them would make a unit of 60 words.
- U24 is the whole answer (Vꜩ bala; … xeꜭha cut conohel).
- U29–U31 each join two clauses about Hacauitz that cannot stand apart.
- U40 is the triple xa hun … (27 words), which is not cut.
- U44 (Xa e ꜭo vi vloc: Maui ꜫuz … Acaroc! Oh tah …) and U45 (Hulacha … que ꜭha, ta qui que ꜭhauic …) divide one lament.
  The tag sits in U45. Joining them would give 47 words.
- U47 is all of the gods-in-the-moss sentence with its tag que ꜭhau (31 words, the longest). It holds two couplets
  (pa tac zivan, pa tac quechelah; xa pa ec, xa pa aꜩiac).

## Checks run
- make_units.py OK. Every unit has l, i and n.
- The 289 token forms are exactly the forms of novel-forms.json plus known-forms.json.
- I compared every mt by script with every published mt of the same form (001–027, case ignored). **One differs, on purpose:**
  - **coyobeh → koyob'ej (U7).** The only published value is 026's qoyob'ej, where the four say 'let us wait' (q- 'we').
    Here the narrator speaks of them, so it is c- 'they' before a vowel. The new xcoyobeh (U35, U40) is xkoyob'ej by the
    same reading.
- Where a form has more than one published value, the choice follows the sense:
  - ca is qa 'we/our' in xa hunam ca ꜩih (U4), ca ꜩucuh (U24, Brasseur ka tzukuh), ca vach, chi ca huyubal (U45), ca mam,
    ca cahau (U53) and chi ca biyh (U54). It is ka in ca qui ban (U16), and in Are ca qui bi (U6) and Xaui ca cu caam (U15),
    where it is not understood.
  - quib is qib' 'ourselves' in xoh paxin quib (U8) and xcocotah quib (U45), and kib' elsewhere.
  - cu is ku in cu caam 'they carry' (U15, U51), as in 016 and 019. Elsewhere it is k'u.
  - caam is kaam 'carry' (not k'a'm 'vine'). xe is xe' 'foot, base' in v xe qui chami (U10). chi is chik in chi cut,
    chi cu and chi curi. ha is ja' 'water' (U13). cab is kab' 'second' in v cab (U30), and kab' by the letters in U48
    (see below). ꜭoh is k'oj (U21). oc is oq. xoc is xok 'entered' (U26).
- **New forms** are respelled letter for letter. Nothing is restored except in these:
  - **quecumal → q'equmal (U18)**, the certain queꜫumal of 027, written here with plain c.
  - **chuchax, ꜭhuꜭhax → chuch'ax (U26, U33)**, the known word of the house chuꜭhaxic, as the establishment log asked.
    cuꜭhaxic (U52) is kuch'axik by the letters.
  - **roqueh → roq'ej, oqueh → oq'ej (U42, U45)**, the oꜫ 'weep' of 017's xoq'. The reviewer may prefer roqej, oqej by
    the letters.
  - **Amac Tan, Amac Vquincat → Amaq' Tan, Amaq' Ukinkat**, after the house amac.
  - **ꜭaxcol → k'axk'ol (U43)**, as caxcol.
  - The gods' names by the letters, as the house Awilix and Jakawitz: Aulix and Avlix → Awlix, Pavlix → Pawlix, Paavlix →
    Paawlix, Avilix → Awilix, Hacaviꜩ → Jakawitz, Pahacaviꜩ → Pajakawitz, Patohil → Patojil. Zuyva → Suywa. Caquixha →
    Kakixja.
  - The i between vowels as y, as in 027: puzanaieb → pusanayeb', zanaieb → Sanayeb'.
  - -inac as -inaq: zachinac, bocotahinac, chicarinac, cubucuxinac.
  - Not restored: popon, paxin, chami, ꜩico (tziko), vc (uk), cumeh, caal, meuahic (mewajik), ahmeva, eval, canabixic,
    recaxic, euabal, xevax/xeuax/euaxo, cunabal, cholom, caꜫha (kaq'ja), coc (kok), xtacatob, yacalem, vpacatahic, xquixb,
    moquem, hulacha, cubar, chilic, cayal, quecam (kekam), teunic, ꜭuxlal (k'uxlal), cuxlab (kuxlab'), cab (kab').

## Establishment log
Every item is mentioned in its unit's note:
- The start in mid-page and Ximénez's indents: U1 (Ta xe vl puch), U5 (Ta xbinaah) and U20 (Ta xꜭha cut ruꜭ Tohil). Our
  paragraphs are U3, U7, U9, U11, U14, U15, U18, U24, U25, U28, U32, U35, U36, U39, U41, U44, U46, U48, U50, U52 and U53.
- Corrections taken in: catat in the margin (U9), bu above cucuxinac (U47), the struck word before chi quibil quib (U6),
  cubar oc and maha cut (U46), and the + over qui pam (U42).
- Letters: ruꜭ against ruc (U1, U5, U30). ꜭh against ch: xecha (U8), chuchax (U26), Xe chau (U46), ꜭhuꜭhax (U33) and
  cuꜭhaxic (U52). Ꜫaꜫchequeleb (U5, U39). Caha (U16). The gods' spellings (U15, U20, U26, U48, U52). Tulan Zuyva
  (U51). ꜭoh ꜭohe (U21). ꜭo forms (U17, U44). caxcol and ꜭaxcol (U9, U43). quecumal (U18). ꜫuz (U44). cab, cuxlab
  (U48). ꜭuxlal (U50). roqueh (U42). ꜩico (U10). ꜩac (U22), aꜩiac and ꜩalam (U47). zivan (U26). huiub (U15). meuahic
  (U16). xevax (U30). cabavil (U29). biyh (U6, U54). chumil and ꜭhumil (U7).
- Readings against Brasseur: chiri cu (U2), xcoh qui bi (U4), Ma cu (U11), hu vc and huna (U14), qui cha-/mi (U10),
  binahzah (U13), quilavachih (U7), xtacatob and chel (U40), Nabec vi (U48), ilouic (U44), ta qui que ꜭhauic (U45) and
  xe ahauax (U53).

## Renderings chosen
- **Names in `i`.** The house forms are Tohil, Auilix and Hacauitz (conventions table, 026). The table lists
  'Avilix, Hacavitz' under 'avoided', so the English has Hacauitz even though this part writes Hacaviꜩ. The pa- places
  are given as Patohil, Pauilix (for Pavlix and Paavlix) and Pahacauitz. The four wives' names are as in 025, Caquixaha
  included.
- **Chi Pixab** is glossed once as 'At the Counsel'. **Euabal Zivan** is 'the Ravine of Hiding'. **Cholochic Abah,
  Bocotahinac Zanaieb** are 'Stones in Rows, Uprooted Sands', both after Brasseur, glossed once in apposition (as 023's
  Nicah Ha).
- **caꜫha (U28)** is 'a great red house (?)', a guess at the letters (caꜫ + ha). Brasseur's 'pyramid' is given in the note.
  The reviewer may prefer to leave the word in K'iche' in `i`.
- **zaqui huyub (U31)** is 'a bare mountain' (zaqui 'white', Brasseur 'découverte').
- **chi catat vi qui ꜭux (U9, U14)** is 'their hearts burned (?)', as 016 and 018. Brasseur has 'se brisait' here.
- **ec, aꜩiac (U47)**: ec is kept as ec, as in 007. aꜩiac is 'the hanging moss (?)', from Brasseur's note on tillandsia.
- **Nim qui ꜫih, nim puch cab, cuxlab (U48)** is 'great was their day (?), great too their might (?) and their spirit (?)'.
  cuxlab is read as c- 'their' + uxlab 'breath' (008's ruxlab).
- **ahquixb, ahcahb (U22, U34)** is 'the Ahquix and the Ahcahb' (house).

## Proposed house renderings (not added to conventions.md)

| K'iche' (MS) | `l` | `i` | avoided |
|---|---|---|---|
| Chi Pixab (028) | Chi Pixab | Chi Pixab (glossed once 'At the Counsel'; mt Chi Pixab') | — |
| popon (028) | took-counsel | took counsel (mt popon) | held a council |
| meuahic; ahmeva (028) | fasting; fasters | a great fast; the ones who fasted (mt mewajik, ajmewa) | — |
| Euabal Zivan (028) | Euabal Zivan | Euabal Zivan, the Ravine of Hiding (mt Ewab'al Siwan) | — |
| Pavlix / Paavlix, Patohil, Pahacaviꜩ (028) | as written | Pauilix, Patohil, Pahacauitz (mt by the letters) | Pavilix, Pahacavitz |
| Hacaviꜩ (028, with v) | Hacauitz | Hacauitz (house, as 026; mt Jakawitz) | Hacavitz |
| caꜫha (028) | red-house(?) | a great red house (?) (Brasseur 'pyramid' in the note) | pyramid in `i` |
| Zaquiribal (028) | Dawning-place | the Place of Dawning | — |
| Amac Tan, Amac Vquincat (028) | names kept | Amac Tan, Amac Vquincat (mt Amaq' Tan, Amaq' Ukinkat) | — |

## Doubtful readings and guesses (all marked (?) in `l` / `i` and called guesses or inferred in the notes)
- U4: who is addressed in Xꜭha chi cut Ilocab. U6: ca. U8: paxin 'parted'. U9, U14: catat 'burned'.
- U10: ꜩico 'smelled' (z or ꜩ). U11: Ma cu (mau?). U12: colehe, puzanaieb. U14: hu vc, cumeh, huna (Brasseur huma).
- U15: caal 'gathered', ca. U16: Caha (Ꜫaha?). U21: ꜭoh ꜭohe (k'oj or koj), eval 'hidden'. U22: canabixic 'taken
  captive', ꜩac 'walls'. U24: bocotahic.
- U27: Xcu. U28: cholom, caꜫha. U29: Xqui tinamit. U33: cunabal 'shelter', what the cobizah of Euabal Zivan means.
  U36, U38: coc 'a short way'.
- U40: xtacatob 'halted'. U41: yacalem 'rest'. U42: vpacatahic 'brightening'. U43: xquixb 'ashamed', moquem 'anguish',
  chicarinac 'cast down'. U44: Xa e ꜭo vi vloc, ꜫuz. U45: ta qui que ꜭhauic, zic. U46: cubar oc.
- U47: cubucuxinac 'seated', aꜩiac 'moss', ꜩalam 'planks'. U48: ꜫih 'day/glory', cab, cuxlab. U49: teunic 'chilling'.
  U50: whose ꜭuxlal. U51: chilic, cayal, quecam.

## Known forms used in a new sense (for the glosser's `__broaden__`)
- ꜩalam 'plank, board (?)' (U47), beside 008's 'sideways'.
- ꜩac 'building, wall (?)' (U22), beside 'fall'.
- aꜩiac 'hanging moss (?)' (U47), beside 'clothes'.
- coc 'little, a short way (?)' (U36, U38), beside 'turtle' and 'smell'.
- zic 'cry, call (?)' (U45), beside 'cigar'.
- cab 'strength (?)' (U48), beside 'hand' and 'second'.
- xꜭha 'it was said (to)' (U4). catat 'burning' as before.
- cobizah with a place as object, 'exalt, celebrate (?)' (U33).
- caam 'carry' as before (cu caam). cubulic 'at rest, settled' (U50), beside 'seated'.
- coyobeh with c- 'they' (koyob'ej, U7).
