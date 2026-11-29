# popol-vuh-025: drafter's notes

There are 51 units for 11 paragraphs (775 words). `cut.py` and `make_units.py` are copied unchanged from 024. `cut.json` has
79 pieces (0–78), and `t` comes only from it. `make_units.py` prints:
`OK: 51 units, 11 paragraphs, 775 words, longest 39 (U26); paragraph starts at U1, 8, 13, 16, 18, 23, 26, 30, 37, 42, 50`.

## README 5b
Both corrections in the establishment log are already in the pinned text (`xa ta zcaquin vvach vleu`, `Chipi Caculha`),
so nothing needed reporting. The notes of U2 and U48 open "The manuscript has …, a misprint for …, corrected here."

## Grouping
Couplets are kept whole.
- U2 is the gods' wish, xa ta … ; xa ta … (two pieces, one couplet).
- U4 keeps vue maui … ; vue maui … together, with Ta chuxoc.
- U7 joins Xe vꜭhaxic … to que vꜭhaxic …. U9 keeps xmoyic … xmoyomobic together.
- U14 joins the women to ꜭo ruꜭ and the four names. U15 joins the waking to the rejoicing.
- U16 has the four wives' names in one unit (four lines of one pattern). U24 has the three great houses.
- U18 has chuti amac, nima amac with the root of the K'iche'. U20 has Mana xa … ; xere ….
- U26 (39 words, the longest) is the litany of peoples. It is one sentence and has no joint that does not break a
  ruꜭ list.
- U30 is framed by ta xquiaric … ta xe quiaric. U32 has ꜩucun, qui coon with the raised faces. U34 has the
  black/white couplet with the looks/speech couplet.
- The mountain people's speech is split at the semicolon (U35, U36). Each half keeps its own couplet (ꜭo … ꜭo; chuti
  huyub, nima huyub).
- U41 keeps chi qui bano / chi qui pacaba / chi qui ꜩonoh together.
- In the prayer, U47 keeps the two parallel lines lianic, zaclianic … ; vꜩilah, zac vꜩilah … together. U46 and U48
  (each ending coh aya vi) stay apart so that no unit runs past 50 words.
- U51 joins the looking to the east with the morning star.

## Checks run
- make_units.py OK (tiling, paragraph starts, one mt per WORD_RE token, the JSON loads). Every unit has l, i, n.
- The 304 token forms are exactly the 98 of novel-forms.json plus the 206 of known-forms.json.
- I compared every mt by script with every mt of the same manuscript form in published 001–024 (case ignored).
  **Two forms differ from all their published values:**
  - **quetamabal → qetamab'al (U6).** Published: ketamab'al 'their knowledge' (024). Here the word is 'our knowledge':
    the gods ask whether the men's doing shall equal theirs, cuꜭ ri naht copon vi quetamabal 'with us, whose
    knowledge reaches far'. Brasseur has k'etamabal (his k' is q), and cuꜭ just before is quk' 'with us'. In U11
    the same letters are 'their knowledge' and keep the published ketamab'al.
  - **quetal → qetal (U45).** Published: ketal 'their sign' (013's quetal, qui ꜩihel). Here it is paired with ca ꜩihol
    'our …' in the men's prayer, so it is 'our sign'. Brasseur has k'etal.
- Where a form has more than one published value, the choice follows the sense:
  - vcamic is uk'amik 'the taking' (of counsel), as 015, not ukamik 'his death' (006, 007). The MS has plain c.
  - ca: qa 'we/our' in chi ca ban (U1), ca yoho and the second ca of vꜩ ca ca nao (U5), nabe ca mam, ca cahau (U12),
    ca ꜩihol (U45). ka 'ongoing' in ca qui biyh (U3), ꜭo chi ca rah and the first ca of vꜩ ca ca nao (U5).
    Brasseur's ka / ca spellings agree in every case.
  - quilo is kilo 'they' (U2). quetaam is ketaam 'they' (U33). quech is qech 'ours' (U18). cuꜭ is quk' 'with us' (U6).
    chique, chiquech are chike, chikech 'to them'. quil is kil (U51).
  - que is ke (k- + e 'they') throughout. oc is oq throughout (chauax oc, chalax oc, ziquih oc), as 001's chauaxoc
    chawaxoq. vi is wi throughout. cu is k'u. cah is kaj. chi is chi. ꜭux is k'u'x.
  - ha is ja 'house' in nim ha 'great house' (U24), three times.
  - xe is xe' 'root' in v xe vticaribal (U11), and xe elsewhere.
  - qui is ki throughout, including the doubtful qui of U15, U22, U28, U34, U46 (read as quiy 'many' where it is not
    'their').
  - **ꜭoh → koj (U27).** The value is published (koj, for 'puma'), but the reason is new. Both letters of ꜭoh ꜭha are
    g-shaped in the hand and printed so. The word is plainly coh 'we' (c- + oh) with ꜭha 'say', as 006's coh ꜭha
    'we say', so the toggle gives koj ch'a, not k'oj. If the owner holds that a written ꜭ must always be respelled,
    the toggle would be k'oj.
- **New forms** (98) are respelled letter for letter, with nothing restored, except:
  - amac → amaq' (U18, U26, U27, U47), the certain word for 'nation, people' (Brasseur amag, his g = ꜫ).
  - naobal → na'ob'al (U11), after the published naoh na'oj and 024's xnaohix xna'ojix. Likewise xnaohin → xna'ojin
    (U14).
  - chax → ch'ax (U22), the passive of ꜭha 'say' with plain ch, as 024's chabal → ch'ab'al.
  - ꜩibah → tz'ib'aj (U29) and ꜩononic → tz'ononik (U41), certain words written with the plain tz form, as the
    published ꜩonoh tz'onoj.
  - Ꜩununiha → Tz'ununija (U16), as the establishment log says (tz'unun 'hummingbird').
  - Ah Ꜯiquinaha → Aj Tz'ikinaja (U26). The ꜯ is printed in the text (doubtful); the toggle follows it.
  - Chumilaha → Ch'umilaja (U26), after the published chumil ch'umil.
  - Cacchiqueleb → Kaqchikeleb' (U26) and Queche → K'iche' (U18). These are the known names. Queche respelled
    letter for letter would be K'eche', and Ximénez writes Quiche in U20. As with 024's Tepeuh → Tepew, the owner may
    rule.
  - ꜩucun → tzuqun (U32), after the published ꜩucul tzuqul (the pair ꜩucul, cool). coon is not restored (koon).
  - ꜫeca → q'eqa (U34), as the published queca q'eqa. ꜫecumal → q'equmal.
  - aia → aya (U48): Ximénez's i for y, as the published iac yak, and the same word as coh aya vi in U46.
  - Not restored: Hucha (jucha), vxi, quiritahic, quiritaric, yoho (yojo), hunamatah, quilon, quilonic, xvabax
    (xwab'ax), xmoyic, xmoyomobic, xuxlabix, lemo (the modern word is lemow), xeꜭaztahic (written ꜭ, respelled
    k'), pocol, quirol, xocohauab, Ahquix (Ajkix, though Brasseur's qix 'thorn' would make it k'ix), Ahcahb, the
    names of ¶4–¶7 (Kaja Paluna, Chomija, Kaqixaja, Oloman, Kojaj, Kenech, Tamub', Ilokab', Kawikib', Nimjaib'ab',
    Tekpan, Rab'inaleb', Sakajib', Lamakib', Tujalja, Uchab'aja, Kib'aja, B'atenab'a, Akul Winaq, B'alamija,
    Kanchajeleb', B'alam Kolob'), vca amac (uka, as published, though Brasseur's gab 'arm' would make it uq'a),
    nimaquil, elenac (elenaq, as the published -inac → -inaq), xquiaric, chalax, chalaxic, ley, ilo, chuh (chuj,
    though it may be ch'uj 'mad'), yahobeh, ꜭuxlaan (k'uxlaan; the glottal of k'u'x is not supplied in a new
    derived word), revaxic, ahloꜫ (ajloq'), auila, ata, moh, chaya, ꜩihol (tzijol), raxal, zaclianic, Nanavac,
    zelavachin, avachin, Iꜭoꜫih (Ik'oq'ij, every letter as written).
- **Establishment log.** Every item is mentioned in its unit's note:
  - vcamic: U1. xata, and the doubled vvach (5b): U2. ꜯac (comma uncertain): U3.
  - cabauil (plain c, lower case): U4, U14, U44. pocotahic and the other plain-c poc words: U4, U18, U21, U25, U29.
  - ta zaquiroc (looped z, Brasseur garbled) and the raised mark after Ta chuxoc: U4.
  - xvabax: U8. vticaribal: U11. vticaric: U23.
  - ta qui xeꜭaztahic, and culel with a/u: U15 (culel also U13).
  - Ꜩununiha and Caquixaha: U16.
  - The caret-like marks: U17 (vbi ^ quixoquil), U19 (ri ^ Ahquix), U22 (qui ^ vbi), U27 (ri ^ mi), U36 (ri ^ huyubal).
  - ri e xocohauab (written rie): U17. quech: U18. Ahquix, Ahcahb: U19. relebal ꜫih: U21.
  - Cauiquib, Nimhaibab, nim ha divided: U24. pocol, quirol: U25.
  - vca amac: U26, U27. Cacchiqueleb, Ah Ꜯiquinaha, Tuhalha: U26. ꜭoh ꜭha: U27. ꜩibah: U29.
  - chi ꜫecumal: U30. ꜫeca vinac: U34. qui coon and the blotted word after chi cah: U32.
  - Ta xꜭohe pa qui chiri, and qui vꜭhabal: U34. vxecah across the line: U35.
  - ziquih oc: U38. quiguxlaan: U40. ꜩononic, ꜩonoh; ahloꜫ ꜩih (ꜩihe), ahxob: U41.
  - cohauila cohata: U43. maha ꜩaco, moh a pizcalih: U44. Chaya tah (supralinear ya): U45.
  - vꜩilah, zac vꜩilah (the stroke): U47. coh aia vi, Cucumaꜩ (plain c, a/u), Ratit (raht), Chipi (5b): U48.
  - Cucumaꜩ (plain c) also U7.
  - xe quilonic, xe ziquinic: U50. quil avachin, Iꜭoꜫih, the struck word after nima chumil: U51.
  - Ximénez's indents (U1, U8) and our paragraph breaks (U13, U16, U18, U23, U26, U30, U37, U42, U50).
- Cross-references in the notes were checked by script against the published parts, and ten were corrected before
  the final run: banoh (002), varam (006, 014), xquicot (001), binouic (007), bec (007), pizcalih (010), ꜩac (004, 016),
  ziquinic (002), mucun (002), xquil (005).

## Decisions for the owner
1. **qui culel (U13, U15)** is 'their spouses'. 018 gave culel as 'seated one'. Here the context (and Brasseur
   'épouses') make it a spouse, perhaps from the root of k'ulanik 'marry'. The toggle keeps the published kulel.
2. **qui 'many' (U28, U34, U46).** In U34 Ximénez (as Brasseur reports him) reads qui as 'many, diverse', and Brasseur
   reads it as quiy 'sweet', because ¶9 says their speech was one. I followed Ximénez, marked (?). Brasseur's reading is
   in the note.
3. **quetal, ca ꜩihol (U45)** is 'our sign, our word (?)', after 013's quetal, qui ꜩihel 'their sign, their word'.
   Brasseur's 'descendants, posterity' is in the note.
4. **ꜩihol (U45, U51).** It is read as ꜩih 'word' + -ol, 'the one who tells': in U51 the morning star is 'the herald
   (?)' of the sky and earth. Brasseur's 'qui illumine' would take it from 010's ꜩih 'kindle'.
5. **revaxic vzaquiric (U40)** is read as written, 'its hiding, its dawning'. It is one letter from 002's ravaxic,
   vzaquiric 'the sowing, the dawning', and the note says so.
6. **v xe vticaribal (U11)** is taken as said of the four men, 'the root and the planting' of the people. Brasseur
   reads it of the knowledge.
7. **ꜭoh → koj, Queche → K'iche', Cacchiqueleb → Kaqchikeleb'** (see the checks above).
8. **Acaroc (U42)** is 'Ah' in `i`. In 020 it is 'Alas!'. Here it opens a prayer (Brasseur 'Salut!'); `l` keeps
   "Alas(?)".
9. **Names in `i`.** The peoples of ¶5–¶7 are kept in the manuscript forms (Rabinaleb, Cacchiqueleb), with ꜩ → tz,
   ꜯ → tz and v → u (Tzununiha, Ah Tziquinaha → "those of Tziquinaha", Uchabaha). Iꜭoꜫih is "Ik'oq'ih", as the
   ꜫ of Q'ucumatz is given in English.

## Doubtful readings and guesses (all marked (?) in `l` / `i` and called guesses or inferred in the notes)
- U1: Hucha 'how'.
- U4: labe, quiritahic / quiritaric 'spread'.
- U5: yoho 'undo', ꜭo chi ca rah.
- U6: quilon.
- U8: xvabax 'blown upon'.
- U9: the -omob of xmoyomobic.
- U11: v xe vticaribal.
- U13, U15: culel 'spouse'. U15: qui.
- U18, U25: pocol, quirol.
- U26, U27: vca amac 'branch'.
- U28, U34, U46: qui 'many'.
- U30: xquiaric 'multiplied'.
- U32: ꜩucun, qui coon; pacaba.
- U34: cay vxiquin.
- U35: ley.
- U36: chuh 'madmen', yahobeh.
- U38: the division of ziquih oc.
- U40: ꜭuxlaan, revaxic.
- U44: maha ꜩaco, moh a pizcalih.
- U45: ꜩihol.
- U46: hoc 'path'.
- U50: quilonic, zelavachin.
- U51: quil avachin, ꜩihol 'herald'.

## Known forms used in a new sense (for the glosser's `__broaden__`)
- culel 'spouse' (U13, U15), beside 018's 'seated one'.
- vcamic 'taking (counsel)' (U1). This is 015's sense, here with naoh.
- quetamabal 'our knowledge' (U6), toggle qetamab'al.
- quetal 'our sign' (U45), toggle qetal.
- labe 'as it were, perhaps (?)' (U4).
- hoc 'path (?)', a noun (U46).
- pizcalih 'forsake (?)' (U44), beside 010's 'roll about'.
- ꜩaco 'let fall (?)' (U44).
- acaroc as the opening of a prayer (U42).
- ꜭoh 'we' (U27; = coh), toggle koj.
- vxic 'became' in e xocohauab xe vxic (U17).
- qui 'many (?)' (U28, U34, U46). The glossary has qui only as 'sweet, glad (inferred)' after Brasseur's quiy.
- quil in quil avachin (U51).
- cay 'watchful (?)' with vxiquin (U34).
- ha 'house' in nim ha 'great house, lineage' (U24).
- vca 'branch (?)' of a nation (U26, U27), beside 'second'.
- huyubal vinac 'mountain people' (U35, U36).
- hebel 'beautiful' of women (U14).
- ꜭaztah 'wake' (U15, in xeꜭaztahic), beside 'come back to life'.
- mam 'grandfather' as founder of a line (U12).

## Proposed house renderings (not added to conventions.md)

| K'iche' (MS) | `l` | `i` | avoided |
|---|---|---|---|
| culel, quixoquil (025) | spouses(?), wives | their spouses, their wives (mt kulel, kixoqil) | — |
| amac (025) | nation | the nation(s), the peoples (mt amaq') | tribe |
| chuti amac, nima amac (025) | small nation, great nation | the small nations and the great nations | — |
| vca amac (025) | its-branch(?) nation | the branches (?) of the nations (mt uka amaq') | fraction |
| nim ha (025) | great house | the great houses (a lineage) | — |
| chinamit, chob chinamit (025) | clan, division clan | the clans, the divisions of the clans | — |
| Ahquix, Ahcahb (025) | names kept | the Ahquix and the Ahcahb (Brasseur's 'sacrificers' in the note only) | sacrificers in `i` |
| Caha Paluna, Chomiha, Ꜩununiha, Caquixaha (025) | names kept | Caha Paluna, Chomiha, Tzununiha, Caquixaha (Brasseur's glosses in the note only) | translating the names |
| ꜫeca vinac, zaqui vinac (025) | black people, white people | black people and white people | — |
| ahloꜫ, ahnim, ahxob (025, 002) | lovers, obeyers, reverers | loving, obedient and reverent | — |
| ꜩononic (025) | praying | prayer / pray | petition |
| chi be ꜫih, chi be zac (025) | goes sun, goes light | as long as the sun goes, as long as the light goes | for ever |
| Chipi Nanavac, Raxa Nanavac (025) | Youngest Nanavac, Green Nanavac | same (Nanavac kept) | Nanahuatl |
| Iꜭoꜫih (025) | Ik'oq'ih | Ik'oq'ih, the great star (mt Ik'oq'ij) | Venus, the morning star (in `i`) |
| relebal ꜫih (008, 025) | its-going-out-place sun | where the sun comes out / the east | the Orient |
