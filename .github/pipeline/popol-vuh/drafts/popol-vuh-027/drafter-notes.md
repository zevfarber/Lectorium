# popol-vuh-027: drafter's notes

There are 38 units for 22 paragraphs (709 words). `cut.py` and `make_units.py` are unchanged from 026. `cut.json` has 58
pieces (0–57), and `t` comes only from it. `make_units.py` prints:
`OK: 38 units, 22 paragraphs, 709 words, longest 34 (U27); paragraph starts at U1, 3, 5, 7, 9, 12, 13, 16, 18, 19, 21, 23, 24, 25, 27, 28, 29, 31, 34, 36, 37, 38`.

## README 5b
None taken into the text. Tulan Zuiva is written tulan zu va (twice on 0084). It is printed Zuiva with the house, and U24
says so.

## Grouping
- U2 joins the weather (ꜩaꜩ chi zacboch …;) with maui ahilan teu, which closes it.
- U6 has the whole question (xucula / xurico, xa hun cochoch / xa pu hun ca huyubal, ꜯaquic / bitic: three couplets)
  with the closing plea and its tag.
- U10 is Naqui pa qui chi vah? together with Xa ta ba chi ca ꜩonoh and the tag xeꜭha chicut ri amac, so that the
  speaker question sits in one unit. U11 is the four's reply (three pieces) with xe vꜭhax chic.
- U13 is Tohil's Vꜩ bala! with the girdle/armpit couplet. U14 is the embrace question with the threat and its tag.
  U15 is the nested message (Qui cha chique … quix ꜭha) with its tag (32 words).
- U16 keeps the nations' couplet chi tunic; vꜩ puch chi ca caluh, which is cut at the semicolon, together.
  U17 joins cate xe miquic.
- U18 is all of ¶9 (the Zotzila, Chamalcan). U20 joins the two maui clauses of the Cacchiqueleb.
- U24 is all of ¶13, keeping the couplet qui zelavachin … qui ilavachin. U27 is all of ¶15 (34 words, the longest), since
  Mana … tah varal / xavi chila is a single contrast.
- U30 keeps the speech Maui are cochoch va; xa ho … together with its tag. U32 is the ears/elbows couplet. U33 is quix
  cahboc with the closing line.
- U35 keeps the two xoc clauses (entered / wept) together. U36 is Acaroc! with the lament. U37 is all of ¶21.

## Checks run
- make_units.py OK. Every unit has l, i and n.
- The 247 token forms are exactly the forms of novel-forms.json plus known-forms.json.
- I compared every mt by script with every published mt of the same form (001–026, case ignored). **One differs from
  all published values, on purpose:**
  - **xuꜩonoh → xutz'onoj (U20).** The published value is xutzonoj (008, 012, 020), but the house gives ꜩonoh as
    tz'onoj (016, 020, 025, 026, and U5 and U12 here) and e ꜩonoy as tz'onoy. 'Ask for' is a certain word. The published
    xutzonoj is the outlier, and the reviewer may want to bring 008/012/020 into line (or tell me to follow them).
- Where a form has more than one published value, the choice follows the sense:
  - ca is qa 'we' in ca vach, chi ca ꜩonoh (U5), ca huyubal, ca vach (U6), chi ca tocobah (U7), chi ca ya (U8), chi ca
    ꜩonoh (U10), Ca ꜩonoh, xchi ca biyh (U11), and chi ca caluh (U16). It is ka 'ongoing' in Ca qui culu (U3), chi ca yao
    (U7, the doubtful supralinear ca), Maui ca cah (U9), Ma ca rahon, ca ꜭha (U14), Ca tical and ca cha (U15), xa ta ca
    varal (U27) and ca bixic (U38).
  - cah is qaj 'we want' in Maui ca cah (U9), as 021 and 022, and kaj 'they want' in Ma chi cah (U13), as 014.
  - chique is chiqe 'to us' in U7 (Brasseur chike, his k = q) and chike 'to them' in U15.
  - cochoch is qochoch 'our home' (U6, U30; Brasseur k'ochoch). quil is qil 'we see' in U30 and U36 and kil 'they see'
    in U37.
  - xe is xe' 'under' in xe qui toloc, xe pu qui mezquel (U13, U15), as xe che, xe caam. Elsewhere it is xe.
  - chi is chi' 'mouth' in qui chi (U4).
  - cam is k'am 'take, receive' (U17, U27). vcamic is uk'amik 'taking' (U23; see below). quix is kix 'you (pl.)'
    throughout. Xoc is xok 'entered' and xoc is xoq' 'wept' (U35), as 017's xoq'. Ha is Ja in Zoꜩila Ha. cuꜭ is kuk'.
    chiquech is chikech. cu is k'u. vi is wi. quib is kib'. que is ke.
- **New forms** are respelled letter for letter, and nothing is restored except in these:
  - **quecal → q'eqal (U2).** 'Black' is certain (Brasseur gekal, the house queꜫum q'equm). The modern q'eq has a plain
    final q, so the toggle is q'eqal, not the establishment log's suggested q'eq'al.
  - **amaquel → amaq'el (U26, U37).** 'Always', certain (Brasseur amagel, his g = ꜫ).
  - **icoꜫih → Ik'oq'ij (U25, U26)**, as the house Iꜭoꜫih (025).
  - **ꜭhumil → ch'umil**, as chumil.
  - **cam- forms → k'**: vcama uk'ama (U19), camouan k'amowan (U31), camovabal k'amowab'al (U33), after the published
    camouanic, xucamo.
  - **ico → ik'o (U19)**, as icou ik'ow. **xco → xk'o (U37)**, as co k'o.
  - **zoꜩila → Sotz'ila (U18)**, as the house Zoꜩi Ha Sotz'i Ja.
  - **caꜫchequeleb → Kaqchikeleb' (U18)**, the known name as 025 and 026 gave it. **ꜫaꜫchequeleb → Q'aq'chekeleb'
    (U20)** is letter for letter, so the toggle keeps the play on ꜫaꜫ 'fire'.
  - **zaquirizai → saqirisai (U36)**, after the published nimarizai nimarisai (zaquir is the published saqir).
  - **xiocotah → xyokotaj (U27)**: the i before a vowel is given as y, as Mi ia mi ya (026).
  - **tihouoc → tijowoq, chalaxoc → chalaxoq, cahboc → kajb'oq**: final -oc as -oq, as in all published -oc (chuxoq,
    uloq, kanoq).
  - tenac → tenaq (pe tenac, U24), as published petenac petenaq.
  - Not restored: luclutic, chacchot, vcatat (ukatat, though Brasseur's g points to q'), mah, tucoc, xucula, tunic,
    mezquel, rahon, caluh (kaluj, though Brasseur's galuch points to q'), tical, chocobeh, quiyaluh, xrelecah (xrelekaj,
    though it may be xreleq'aj), zib (sib'), Chamalcan, vvachibal, liblotic, vtoloc, vmezquel, tuxic, vtuxic,
    xnicvachixic, tepeval, vatah, hunelic, menahic, ilavachin, halou, rilic, xpuzic, vcomahil, etamabal, bocotah, taha,
    vhutic, ꜩiza (tzisa), chuc, hut, xcocotah, xucanahibeh, xuya, xuyao.
- **Establishment log.** Every item is mentioned in its unit's note:
  - The start in mid-line: U1. que vꜩin chic: U1. quecal plain c: U2. Ca retouched: U3. e ꜭo vi g-shaped: U3, with co vi
    plain c in U26 and xco vi in U37. vcatat plain c: U4. culic plain c and e eleꜫom tresillo: U5. tocobah (h-like t,
    plain c): U5. tucoc: U5. ꜯaquic (tz form, no comma): U6.
  - la cu above a struck word, and the supralinear ca: U7. ri amac struck: U9. Maui ca cah plain c: U9. naqui pa qui /
    chivah: U10. The speaker tags: U10. Ma ca rahon (written ma corah / on): U14. caluh plain c: U14, U16. ca ꜭha
    g-shaped against Qui cha, ca cha plain: U14, U15. Ca tical (cahcal), the ink blot after quicha, the blot before
    xqui, quix ꜭha (qu-/ix gha), and the nested speech: U15. xqui bih (one i): U16.
  - xqui cam plain c: U17, U27. xrelecah with c, Zoꜩila Ha, Caꜫchequeleb: U18. liblotic, vcama: U19. Ꜫaꜫchequeleb, chi
    chaquic (written like chaqnic): U20. tuxic, vtuxic: U21, U22. xcotix (h-like t): U22. tihouoc (cramped), ꜫaꜫal tepeval
    (two tresillos): U23.
  - pe / tenacvi, macu retouched, tulan zu va: U24. ꜭhumil g-shaped against chumil, Icoꜫih (icoquih), and ꜫih throughout:
    U25. Raxa Icoꜫih, co vi, xe ꜭohe: U26. xiocotah, chuti (h-like t), vquiquel and vcomahil plain c: U27. Huzu, co cuꜭ
    (cug), queꜫumal, acabal plain c: U28. xe bocotah: U29. cohtique: U30. chi ꜭhauic: U31. chita-/ha, ꜩiza (riza): U32.
    cahboc, camovabal with v: U33. xoc plain c, xcocotah: U35. zac quirizai: U36. xa xco vi, quevar / vi, yaca-/tahvi:
    U37. The struck word after relebal ꜫih: U38.
  - Ximénez's indent at Catepuch culic (U5). Our paragraphs: U3, U7, U9, U12, U13, U16, U18, U19, U21, U23–U25, U27–U29,
    U31, U34, U36–U38.

## Renderings chosen for the new words
- **Tohil's price (U13, U15, U21, U22, U27).** xe qui toloc, xe pu qui mezquel is rendered **'beneath their girdles (?),
  beneath their armpits'** (l: under their-girdle(?), under also their-armpit). This was built from xe 'under, at the foot
  of' (house xe che), toloc (015's 'trunk'; here a part of the body), and mezquel 'armpit' (Brasseur 'aisselle'). 'Girdle'
  is Brasseur's 'ceinture' and is marked (?), since he himself gives 'poitrine' in U22 and U27. I kept 'girdle' throughout,
  so that the reader sees the same hidden words come back when the meaning is revealed (chu toloc, chu mezquel 'at the
  girdle (?), at the armpit', where the hearts are cut out). tunic is 'joining' ('to be joined'), caluh 'embrace (?)',
  and tuxic / vtuxic 'opening (?)', both after Brasseur.
- **ꜫaꜫal tepeval (U23)** 'glory and majesty'. **ꜫaꜫal, cahauarem (U27)** 'glory and lordship'. vcamic here is 'the taking'
  (uk'amik), read with xqui cam vi qui ꜫaꜫal in U27. Brasseur's 'leur mort' (cam 'die') is given in the note.
- **Zoꜩila Ha (U18)** 'the house of the Zotzila'. Brasseur's Zotzil lineage is in the note only.
- **Caꜫchequeleb / Ꜫaꜫchequeleb** are both 'the Cacchiqueleb' in `i` (as 025, 026), and the note explains the play on ꜫaꜫ.
- **Icoꜫih, Raxa Icoꜫih** 'Ik'oq'ih, Green Ik'oq'ih' (house Iꜭoꜫih; Raxa as Raxa Caculha).
- **zelavachin, ilavachin (U24)** 'waiting and watching (?), looking out (?)'. **menahic** 'fasting' (inferred).
- **The bloodletting (U32, U33):** chi taha … vhutic i xiquin 'make ready (?) the piercing of your ears', chi ꜩiza i chuc
  'prick (?) your elbows', quix cahboc 'offer your blood (?)', i camovabal 'your thanksgiving', chuvach Cabauil 'before
  God'.
- **Cabauil (U33)** is capitalised in the text and rendered 'God', after Brasseur 'Dieu' and 001's use as a name.
  The reviewer may prefer 'the god'.

## Proposed house renderings (not added to conventions.md)

| K'iche' (MS) | `l` | `i` | avoided |
|---|---|---|---|
| xe qui toloc, xe pu qui mezquel; vxe vtoloc, vxe vmezquel; chu toloc, chu mezquel (027) | under their-girdle(?), under their-armpit | beneath their girdles (?), beneath their armpits; at the girdle (?), at the armpit (mt tolok, meskel) | ribs, sides, breast in `i` |
| tunic; caluh (027) | joining; embrace(?) | to be joined; to embrace (?) | unite oneself |
| ꜫaꜫal tepeval; ꜫaꜫal cahauarem (027) | glory, majesty; glory, lordship | glory and majesty; glory and lordship (mt q'aq'al tepewal) | splendour, sovereignty |
| Zoꜩila Ha (027) | Zotzila House | the house of the Zotzila (mt Sotz'ila Ja) | Zotzil (Brasseur's lineage name, note only) |
| Ꜫaꜫchequeleb (027) | Q'aq'chequeleb | the Cacchiqueleb (mt Q'aq'chekeleb'; the pun on ꜫaꜫ in the note) | — |
| Icoꜫih, Raxa Icoꜫih (027) | Ik'oq'ih, Green Ik'oq'ih | Ik'oq'ih, Green Ik'oq'ih (mt Ik'oq'ij, as 025's Iꜭoꜫih) | morning star as a name |
| camovabal (027) | thanksgiving | your thanksgiving (mt k'amowab'al) | — |

## Doubtful readings and guesses (all marked (?) in `l` / `i` and called guesses or inferred in the notes)
- U2: zacbocom 'ice'. U3: luclutic, chacchot. U4: vcatat, mah. U5: eleꜫom 'stealthily', tucoc (left untranslated), qui.
- U6: xucula, xurico (the sense of the couplet). U7: la cu / the supralinear ca; the construction. U10: the speakers;
  qui; Xa ta ba 'we only ask'.
- U13–U15: toloc 'girdle', tunic, caluh, tical. U16: chocobeh 'heard'. U17: quiyaluh 'delay'. U18: xrelecah 'stole'.
- U19: liblotic. U21, U22: tuxic, vtuxic 'opening'; xcotix. U23: tihouoc, xnicvachixic, vcamic 'taking' (against
  Brasseur's 'death').
- U24: pe tenac, vatah, menahic, zelavachin, ilavachin. U25: halou 'took turns'. U27: ca, xchatah 'crushed', xiocotah
  'subdued', vcomahil 'life'.
- U28: Huzu, queꜫumal. U29, U35: bocotah, xcocotah 'tore themselves away'. U30: tique 'planted'.
- U32: taha 'make ready', ꜩiza 'prick'. U33: cahboc 'offer blood'. U36: zaquirizai 'that lights'. U37: yacatah 'rising'.

## The speaker question (U10), for the reviewer
My reading follows the pinned punctuation and the house rule for tags (018). The nations say both Naqui pa qui chi vah?
and Xa ta ba chi ca ꜩonoh ('we only ask'), and the four answer Vꜩ bala. Ca ꜩonoh na chirech Tohil … (xe vꜭhax chic).
Brasseur gives Xa ta ba chi ca ꜩonoh to the four ('Tout à l'heure nous le demanderons') and Vꜩ bala to the nations, with
xeꜭha chicut ri amac as an introducing tag. His reading suits the four's next words, since they then ask Tohil
themselves, so it is the stronger alternative. If the reviewer prefers it, the quotation marks in the pinned text would have
to move, which is the establisher's call, and U10/U11's `i` would change to: “What do you want, then?” — “Presently we
shall ask.” The nations said: “Very well.” — “We shall ask Tohil first …”.

## Known forms used in a new sense (for the glosser's `__broaden__`)
- toloc 'girdle, waist (?)', a part of the body (U13 and after), beside 015's 'trunk'.
- tique 'be planted (?)' (U30), beside 019's 'full, heaped (?)'.
- xchatah 'crushed (?)' (U27), beside 023's 'went no further (?)'.
- cah 'they want' / 'we want' as before; chique 'to us' (chiqe, U7).
- culic 'their coming' (U5), where 010 left it not understood.
- xucula (new, but 022's xuculu pair), culuba 'received' (U16).
- mah, chi 'mouth' in qui chi (U4).
- Cabauil 'God' (U33).
- vcamic 'taking' of glory (U23).
- xoc 'wept' (xoq', U35), as 017.
- camic 'now' (U15), beside 'died'.
