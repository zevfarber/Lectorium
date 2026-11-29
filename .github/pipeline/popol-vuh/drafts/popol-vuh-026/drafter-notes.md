# popol-vuh-026: drafter's notes

There are 60 units for 15 paragraphs (868 words). `cut.py` and `make_units.py` are unchanged. `cut.json` has 96 pieces
(0–95), and `t` comes only from it. `make_units.py` prints:
`OK: 60 units, 15 paragraphs, 868 words, longest 33 (U8); paragraph starts at U1, 8, 9, 17, 20, 24, 26, 27, 35, 41, 44, 47, 49, 54, 59`.

## README 5b
The single correction (Nicacahtacah → Nicahtacah) is already in the pinned text. U14's note opens "The manuscript has
Nicacahtacah, a syllable written twice, corrected here: …".

## Grouping
- U5 has the two halves of the plan (xa ho … ; chi ca ric …). U6 joins the end of the speech with its tag.
- U8 (33 words, the longest) is ¶2, one sentence naming the place.
- U14 has the two parallel lines for Hacauiꜩ and Nicahtacah. U15 and U16 each hold one people (Tamub, Ilocab).
- U21 is a couplet (xhalcatih vꜭhabal … ; halahoh qui ꜭhabal xuxic). U24 is all of ¶6 except the last sentence.
- U29 keeps the narrative, the cry and the tag together, since the cry Acaroc! is cut into the narrative piece.
- U33 is Tohil's couplet (in icabauil; ta chuxoc. In ivahaual; ta chuxoc!) with its tag (five pieces).
- U44 has the couplet que lexlot … que ziczot. U45 has ꜭaz with the numb hands and feet.
- U52 keeps xa hun … ; xa pu hun … together. U55 keeps icabauil … iꜩucun with vꜫexvach, natabal (one speech, two
  couplets). U56 joins Mi ia … to the doubtful Mi vahavah …, since the second sentence explains the first.

## Checks run
- make_units.py OK. Every unit has l, i, n.
- The 291 token forms are exactly the forms of novel-forms.json plus known-forms.json.
- I compared every mt by script with every published mt of the same form (001–025, case ignored). **Four differ
  from all published values, each on purpose:**
  - **quila → qila (U5).** Published kila (013's Quila). Here it is oh pu quila 'we too, let us see': q- 'we' + il + -a
    (Brasseur k'ila, his k = q).
  - **cohom → kojom (U24).** Published q'ojom 'drum' (015). Here the word is 'their wearing (?)', taken with koh 'put
    on clothes' (Brasseur 'se vêtir'). Letter for letter, nothing supplied.
  - **ꜩucuh → tzuquj (U32).** Published tzukuj 'seek' (007), and kept tzukuj in U5, where it is 'let us seek'. In U32,
    at ca ꜩucuh, at pu ca coon is 025's pair ꜩucun, qui coon, from the house ꜩucul, cool 'provider, sustainer', so I
    followed 025's tzuqun. Likewise iꜩucun → itzuqun (U55).
  - **xucut → xuk'ut (U54).** Published xukut (001, 013, a different word, 'side' or 'measuring'). Here it is xucut cu
    rib 'he showed himself', the root of 001's vcutunizaxic, which is published uk'utunisaxik. The k' is supplied as
    there.
- Where a form has more than one published value, the choice follows the sense:
  - ca is qa 'we/our' in ca nabe chuch (U3), ca ꜩucuh, chi ca ric (U5), ca ꜩucum (U11), Mahabi ca ꜫaꜫ (U29), ca ꜩucuh,
    ca coon, ca cabauil (U32), chi ca ꜩonoh (U47), and all of U49 and U52. It is ka 'ongoing' in ca nicou (U29), ca hilo
    (U35), ca qui chih (U44) and ca coycot (U45).
  - que is qe 'for us' in chahal que (U6), after Brasseur's ke. It is ke elsewhere.
  - quetaan, quetaam → qetaan, qetaam 'we know them' (U15, U16): the writer speaks of his own day, with Brasseur
    ('que nous connaissons aujourd'hui'). In 025 ketaam was 'they know'.
  - quech → kech 'theirs' (U25). chique → chike. quib → kib'. cuꜭ → kuk' 'with them' (U43). cumal → kumal.
  - cam → kam 'die' (U29). cab → q'ab' 'hand' (U45). quix → k'ix 'shame' (U47; Brasseur qix, his q = ꜭ). caam → k'a'm
    'vine' (U53). xe → xe' 'under' in xe che, xe caam (U53), as 016. vi → wi' 'head' in pa qui vi (U36). cana → kana.
  - cu is k'u throughout. oc is oq. co is k'o (U28).
- **New forms** are respelled letter for letter. Nothing is restored, except in these:
  - xucamo, xucaam → xuk'amo, xuk'aam (U14–U16) and cambal → k'amb'al (U57), from cam 'receive', after the published
    camol k'amol, xcamouic xk'amowik.
  - naonel → na'onel (U2), after naoh na'oj and 025's na'ob'al.
  - vcabauil, icabauil → uk'ab'awil, ik'ab'awil, as cabauil k'ab'awil.
  - vꜫaꜫ → uq'aq', as ꜫaꜫ q'aq'.
  - ꜩonoy → tz'onoy (U43), as ꜩonoh tz'onoj.
  - **ꜩuum, vꜩumal → tz'u'm, utz'umal (U24).** 'Skin, hide' is a certain word (Brasseur 'peau'; modern tz'u'm). The
    double u is Ximénez's sign of the glottal stop. The reviewer may prefer it respelled (tzuum, utzumal).
  - zacboch → saqb'och 'hail' (U36, U37, U44), where zac is the published saq 'white'.
  - iꜩucun → itzuqun and ꜩucuh → tzuquj (see above). ꜩucum → tzukum 'sought' (U11), as ꜩucuh 'seek'.
  - ꜩuquibal → tzuqib'al (U52), after 001's vꜩuquic utzuqik.
  - vꜫexvach → uq'exwach (U55). The ꜫ is printed in the text (written with the q-shaped letter; Brasseur g), and the
    toggle follows it.
  - Auilix, Hacauiꜩ, Acauiꜩ → Awilix, Jakawitz, Akawitz. These are letter for letter, with u between vowels given as w,
    as cabauil k'ab'awil.
  - Cacchequeleb → Kaqchikeleb' (U20), the known name, as 025 gave Cacchiqueleb. Queche → K'iche' (U15, U18), as
    published.
  - quy → ki (U4). It is read as 025's qui 'many (?)'; the y is Ximénez's i, as ꜩy tz'i' (022).
  - ric → riq (U5), as rico riqo.
  - Not restored: coyobeh (koyob'ej), royobexic, ahquixb (ajkixb'), ahcab, ahcah, Yaqui (Yaki), quetala (qetala),
    vꜩihol, Tulan, Zuiva (Suiwa), cholon, relic, Tohil (Tojil), caxic, xrucah (xrukaj), Nicahtacah (Nikajtakaj),
    xuhach (xujach), roxichal, xhalcatih (xjalkatij, though it may be the modern jalk'atij), paxih, hamah, cauvbal
    (kawub'al), nicou, biih, xubiyh (xub'iyj), ivahaual (iwajawal), hilo, xchup, xrelezah, xubac (xub'ak, though
    Brasseur's bak may be b'aq), vxahab, miquic (mikik, though it may be miq'), chupinac, lexlot, ziczot (siksot), ꜭaz
    (k'as, written so), coycot, ulic, iuꜭ (iwuk'), ꜭoc (k'ok), culaxic, xcocon (xkokon, though Brasseur's c'ogon may be
    k'oqon), ꜭaxtoꜭax, vinaquiribal, vahavah (wajawaj), quiya, xuzach, xmainic (xmainik).
- **Establishment log.** Every item is mentioned in its unit's note:
  - The start in mid-line (Brasseur's chapter 4): U1. Coyobeh plain c: U1. ahquixb, ahnim lower case: U2.
  - ahquix, ahcab: U4. ahquixb, ahcah: U33. e quy chic: U4. Yaqui vinac: U4, U20.
  - oh pu quila (the p, and qu): U5. ve ꜭo, quetala: U5. xa qui (written xaqui): U6.
  - Tulan Zuiva, Vvcub Pec, Vvcub Zivan (written divided; Civan, Zivan; z with a descender): U8, U26. camol plain c: U8.
  - xucamo, xcamouic, camouah plain c: U14, U15, U32. cabauil: U8, U12. xca rico (written mixcarico): U11.
  - xe quel vcoc, ri caxic: U12. Auilix (written avi-/lix): U13. Hacauiꜩ: U14. Acauiꜩ without h: U59.
  - The +-like mark after ꜭo vbi: U15. quetaan, quetaam (n and m): U15, U16. xa hunam (written xahunam): U17.
  - vcabauil across the line: U18. que cu (written quecu): U18. quiꜩih nimac qui ꜭoheic: U19.
  - Cacchequeleb, Ah Ꜯiquinaha: U20. xhalcatih, vꜭhabal, qui ꜭhabal: U21. hamah, qui cu, cul, cauvbal: U24.
  - ꜭha chupan (written ghachupan): U26. Ma cu habi (written macu / habi), ꜫaꜫ tresillo: U27. Xa qui e co (plain c): U28.
  - xꜭha cut Tohil (no e): U31. The struck word, the marginal + quibiih, and the ink blot: U31. que ꜫaꜫal: U34.
  - xticaric: U35. xcahic plain c: U36. coh vꜩinic: U38. e ꜩonoy, cuꜭ ri (written cugri): U43. ziczot, ꜭaz, cacan qui
    cab: U44, U45.
  - iuꜭ (written ivg), ta ve ꜭoc zcaquin (written over, small word above; doubtful): U47. xcocon plain c: U48.
  - ꜭaxtoꜭax (both g-shaped): U51. ca ꜩuquibal (the mark over the u): U52. xe che, xe caam (written run together): U53.
  - (Demonium loquens est), and the struck hun vinac: U54. vzamahel, vꜫexvach (written vquexvach), natabal: U55.
  - mi ia (written miia), cana (Brasseur cuna), and mivah / abah with the marginal ahavah → Mi vahavah: U56.
  - cambal (camhal or cambal): U57. zoꜩ: U58. ta xꜭhau (written taxghau): U59.
  - Ximénez's indents (U8, U9, U17, U35) and our paragraph breaks (U1, U20, U24, U26, U27, U41, U44, U47, U49, U54, U59).

## Decisions for the owner / reviewer
1. **Names in `i`.** Hacauiꜩ is given as **Hacauitz**, with ꜩ → tz and the manuscript's u kept, as Auilix keeps its u
   (Q'ucumatz, Camalotz, Tziz follow the same pattern). The brief suggested "Hacavitz", which is Brasseur's v (and
   Avilix). If v is preferred, both names should change together (Avilix, Hacavitz). Acauiꜩ (U59, without h) is
   normalised to Hacauitz in `i`, as Xhunahpu → Hunahpu (022); `l` keeps Acauitz.
2. **Vucub Pec, Vucub Zivan** are kept in `i` (as Vucub Caquix), and the note gives 'Seven Caves, Seven Ravines'. Tulan
   Zuiva is kept.
3. **ꜭo vxic, quehe ri vxic zoꜩ (U58)** is inside the messenger's quotation marks in the pinned text. Brasseur takes it as
   narration. I followed the text and Ximénez's 'wings' (as Brasseur reports him), giving "He has wings (?) like the wings
   of a bat." If the reviewer moves the quotation mark, the English should become narration ("He had wings (?) …").
4. **ꜭo ivech chi zach ri ꜫaꜫ qui biih (U31)** is taken as Tohil's promise: "The fire that is lost (?), as they say, shall
   be yours." Brasseur reads 'it is for you to destroy the fire you speak of'. Both are in the note.
5. **Xqui tao vꜩihol hun tinamit (U7)** is read as 'they heard tell of a citadel'. Brasseur reads 'a single town heard
   their speech'.
6. **Mi vahavah chi quiya chive (U56)** follows Brasseur's 'is he not your lord', marked (?). The second half is a guess.
7. **ꜩuum → tz'u'm** (see the checks). It is the only supplied ejective on a wholly new root.
8. **ca ꜩucuh → tzuquj (U32)** against the published tzukuj (see the checks).
9. **Ahquix, Ahcahb in `i`** for every spelling (ahquixb, ahquix, ahcab, ahcah), as 025. The notes give the manuscript
   spellings.
10. **Cacchequeleb** is "the Cacchiqueleb" in `i` and Kaqchikeleb' in the toggle, as 025.

## Doubtful readings and guesses (all marked (?) in `l` / `i` and called guesses or inferred in the notes)
- U4: quy 'many'. U5: quetala 'our sign', ꜩihon 'kindle'. U6: qui. U10: cholon 'in rows'.
- U12: quel, vcoc, caxic (hung his carrying frame, carried). U13: xrucah 'brought down'.
- U18: xuhach 'divided'. U21: xhalcatih. U23: paxih.
- U24: hamah, qui cu, cul, cohom, cauvbal.
- U28: xa qui e co ri Tohil 'those of Tohil'. U29: nicou 'blazing'. U31: chi zach. U32: coon.
- U34: ꜫaꜫal 'warmed'. U35: hilo 'put out'. U37: xchup. U40: xubac 'twisted'. U41: miquic 'warm'.
- U44: lexlot, ziczot. U45: coycot. U47: Ma qui coh quix, ve ꜭoc. U48: xcocon 'grieved'.
- U52: ꜩuquibal. U55: vꜫexvach 'stand-in', natabal. U56: Mi vahavah, quiya. U57: chire na. U58: vxic 'wing'.
- U60: xmainic.

## Known forms used in a new sense (for the glosser's `__broaden__`)
- quila 'let us see' (U5), toggle qila (013 has it as an exclamation).
- ꜩucuh 'provider' as a noun (U32), toggle tzuquj.
- cohom 'wearing, clothing (?)' (U24), toggle kojom, beside 015's 'drum'.
- xucut 'showed' (U54), toggle xuk'ut, beside 001's and 013's xukut.
- ꜫaꜫal 'warmed by fire (?)', a verb (U34), beside 005's 'glory'.
- quetaan, quetaam 'we know' (U15, U16).
- vꜩin, vꜩinic 'perish (of cold)' (U38, U42).
- quix 'shame' (U47; k'ix, published for 'thorn').
- vxic 'wing (?)' (U58), beside 'became'.
- chahin 'keep (gods)' (U3). camol re cabauil 'receivers of gods' (U8).
- cul 'cloth (?)' (U24). qui cu (U24). quel 'hang (?)' and vcoc 'carrying frame (?)' (U12).
- vi 'head' in pa qui vi (U36). zach 'lose oneself, vanish' with rib (U60).
- ꜩaꜩ chu binic 'much walking' (U10, U26).

## Proposed house renderings (not added to conventions.md)

| K'iche' (MS) | `l` | `i` | avoided |
|---|---|---|---|
| Tulan Zuiva, Vvcub Pec, Vvcub Zivan (026) | Tulan Zuiva, Seven Cave, Seven Ravine | Tulan Zuiva, Vucub Pec, Vucub Zivan (note: 'Seven Caves, Seven Ravines'; mt Tulan Suiwa, Wuqub' Pek, Wuqub' Siwan) | Seven Caves in `i`; Tollan |
| Tohil, Auilix, Hacauiꜩ, Nicahtacah (026) | names kept | Tohil, Auilix, Hacauitz, Nicahtacah (mt Tojil, Awilix, Jakawitz, Nikajtakaj; Acauiꜩ → Hacauitz in `i`) | Avilix, Hacavitz, glossing the names |
| camol re cabauil; xucamo (026) | receivers of god; he-received-it | to receive gods; received (mt k'amol, xuk'amo) | — |
| ꜫaꜫ (026) | fire | fire (mt q'aq') | — |
| zacboch (026) | hail | hail (mt saqb'och) | — |
| teu (026) | cold | the cold (as Teuh Ha) | frost |
| ꜭhabal (025, 026) | speech | speech | language, tongue |
| ca ꜩucuh, ca coon; iꜩucun (026) | our-provider, our-sustainer(?); your-provider | our provider, our sustainer (?); he who provides for you (mt tzuquj, koon, itzuqun; 025's ꜩucun, qui coon) | nourisher |
| vꜫexvach, natabal (026) | its-substitute-face(?), remembrance | the stand-in (?), the remembrance | representative, shadow |
| vzamahel Xibalba; ri Xibalba (026) | its-messenger Xibalba; the Xibalba | the messenger of Xibalba; the one from Xibalba | demon (Ximénez's Latin gloss, note only) |
| vxic zoꜩ (026) | its-wing(?) bat | the wings (?) of a bat | — |
| Yaqui vinac (026) | Yaqui people | the Yaqui people (mt Yaki winaq) | Nahuas, Toltecs (Brasseur, note only) |
| oxib chi Quiche; roxichal Queche (026) | three (chi) K'iche'; its-three-together K'iche' | the three K'iche' | — |
| ahquixb / ahquix / ahcab / ahcah (026) | as written | the Ahquix and the Ahcahb (as 025) | sacrificers in `i` |
| Acaroc (020, 025, 026) | Alas | Alas! (025's prayer opening "Ah" excepted) | — |
| xe che, xe caam (016, 026) | under tree, under vine | beneath the trees, beneath the vines | — |
