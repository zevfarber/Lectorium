# popol-vuh-036: drafter's notes

There are 49 units across 18 paragraphs (762 words). `cut.py` and `make_units.py` are copied unchanged from 035, and `t` comes
only from `cut.json` (72 pieces, 0–71), produced by `cut.py` from packet.md. `make_units.py` prints:
`OK: 49 units, 18 paragraphs, 762 words, longest 35 (U49); paragraph starts at U1, 4, 8, 10, 12, 14, 18, 21, 24, 26, 28, 31, 35, 39, 41, 44, 46, 48`.

Aids used: the packet (the established text and the log), conventions.md, the published 001–035, popol-vuh-glossary.json,
035's working files, drafter-notes.md and review.md, 033's and 034's review.md, and Brasseur 1861 (OCR lines 34040–34770: book
4, chapter 9 whole and chapter 10 to Quicab's charge, the K'iche', the French and the footnotes). I opened no modern
translation and recalled none.

## README 5b (one correction, in the house formula)
- U1 (¶1, 0114 l.3): `xuxuxic` → `xuxic`. The note opens "The manuscript has xuxuxic, a misprint for xuxic, corrected here",
  then gives the line, the doubled syllable and Brasseur's x-uxic. The established text already carries the correction.

## Grouping
- A sentence is the normal unit. Pieces ending in `;` are joined where the second half completes the first or keeps a couplet
  whole: U2 (xnimaric … ; ta xꜫaꜫaric, ta xtepeuaric), U4, U6, U7, U8, U9, U12, U18, U22, U24, U25, U31, U35, U39, U41, U44, U49.
- U3 (`ta xchunaxic, ta xzahcabix …`) is kept apart from U2 although it continues the sentence: it is its own couplet (7 words)
  and U2 would otherwise be 21 words of three couplets.
- U12 / U13: Ximénez's sentence is `Mana xa ta … ; ca labal cut … ; ca rumal …`. I kept the two `ca` clauses apart (U12 ends with
  the war clause, U13 is the spirit-power clause), because each names one cause; U12 keeps `Mana …` with the first.
- U14–U17: the four `huvuc` lines of ¶6 are four units, each with its own couplet (sky / Xibalba; serpent; eagle / jaguar; blood).
- U25 joins three short pieces (Tepepul and Ztayul begotten; the fifth generation; every generation had sons), 17 words.
- U29 joins the three `v huyubal … ri …` lines of ¶11 (same shape, 20 words); U28 and U30 are the lines before and after.
- U39 joins the cut rock and `chila ꜭo vi pa tacah …`, which says where it is (26 words).
- U46 / U47: the lords' speech is cut at Ximénez's `;` (19 + 21 words), as published parts cut long speeches.
- U49 joins `“Mi xibih ivib;` (3 words) to the rest of Quicab's charge (35 words in all, the longest unit), so the speech and its
  tag stay together.

## Checks run
- **Every mt compared by script with every published mt of the same form (001–035, case ignored).** No form differs from all
  published values. Where a form has several published values I chose by sense:
  - ca: ka (ongoing) in U12, U13, U24, U33, U49 (nu ca camizah), and the first ca of ca ca chinamit (U46); qa 'our' in U46
    (ca quehoh, ca chinamit, ca ꜩalam, ca coxtun) and U48 (ca huyubal; see Q6).
  - chi: chik before cut (U15, U24 twice, U30), as published; chi before cute (U26), as published (006, 012); chik in are chi
    (U27), as the published are chi; chi naipuch is chi (U16), as 035; chi' 'mouth' in v chi vleu (U37); every other chi is chi.
  - cah / xcah: qaj / xqaj 'go down' in U12, U14, U34; cah 'sky' is kaj (U14).
  - caꜩ qui chac katz ki chaq' (narrative, house 029); cal kal; quetal ketal (013's pair with ꜩihel, U24); calaxic kalaxik;
    xcam xkam 'die' (U41), xucam xuk'am 'take' (U34, U42); oc ok 'enter' (U35), oq elsewhere; ꜭux k'u'x.
- **Restorations in new forms** (everything else is by the letters):
  - **K'iq'ab'** for both Quicab (plain c) and Quiꜫab (tresillo). The name of the great conquering lord is certain, and the
    house supplies the ejectives for plain-c Cucumaꜩ and Cumarcaah. See Q1.
  - Q'ukumatz for plain-c Cucumaꜩ (house).
  - Q'aq' in E Ꜫaꜫ Quicab, q'alem, xq'aq'arik / q'aq'arik, xtoq'e, Miq'ina: the tresillo is in the hand (respelled, not restored).
  - rachijilal, qachijilal (030), xuk'am (006), ruk', iwuk', k'oje'ik, k'ajol / k'ajolan / k'ajolanik / Xk'ajolax: certain words.
  - chi' 'mouth' (U37), che' 'tree' (U35): certain words.
  - Winaq in Aꜩih Vinac (certain word); Atzij by the letters.
  - Saqulewab' (zac 'white' + uleu 'earth', both certain; Brasseur Zakuleuab, his k = q). Saqab'aja for Zacabaha and Kaoqeb' for
    Caoqueb follow Brasseur's k (= q) for the plain letters (Zakabaha, Caokeb); nothing glottal is supplied. See Q4.
- **Not restored**, by the letters: xnimarik, xtepewarik, tepewar, ralal, xchunaxik, xsajkab'ix (the published sajkab'),
  xnimarisan, chakuntaj, kirik (as the published xkiarik), b'ochi, kelek (as the published xkelekaj; Brasseur's g would give q'),
  kupun, xmolomoxik, xmolomox, tab'al, nimatalik, xowatal, ajsiwan, ajtinamit, juwuq, kotal, b'alamil, remeik, xib'ixib', Xpaxin,
  taik, yokb'al, jukisik, xub'ano, role, jutaqle, b'iy, waqle, Kawisimaj, qajowik, xpaxinik, Chuwila, Pamaka, Xelaju, Chuwa Tzaq,
  Tzolojche (see Q4), xrixowaj, xpaxik, Xuleik, xpakaik, kamisa, kukan, lotzik, kakkik, paxib'al, jixtajik, kosin, chelaj, Kolche,
  xkatatajik, xchoi, Petatayub', kawil, katei, xqajinaq, xkiib'a, wachinel, lakab'ei, lakab'ej, wab'an, kejoj, qoyowal, ch'ux (the
  cuatrillo is in the hand), kulelaai.
- **make_units.py** checks: every piece used once in order, no unit across a paragraph, every paragraph's first piece begins a
  unit, mt length = WORD_RE token count in every unit. All pass.
- **Establishment log coverage**, by script over the notes: every item below is named in its unit's note.

## Establishment log: where each item is treated
- Start on 0114 l.1 (fol. 51v), large Q, after 035's last words; Brasseur IV.9: U1. End on the second-last line of 0116
  (fol. 52v), the last line left to 037: U49.
- Indents: `Va chi cute qui biy chic` (U26, Brasseur IV.10) and `Cate cut ta relic` (U44).
- README 5b `xuxuxic` → `xuxic`: U1 (formula first).
- Ximénez's own marks / later marks:
  - `xchunaxic`, `xzahcabix` underlined, printed plainly: U3.
  - struck `chic` in `xetepe-/uar [chic] puch`, not printed: U24.
  - `role` underlined and the marginal `voole` (darker ink, no caret), **not taken in**, and said so: U25.
  - darker stroke over the h of `hixtahic`: U37.
  - dark cross over `xi` of `paxih`: U38.
  - supralinear `ca` in `nu ca camizah`, taken in: U49.
- Letters decided by the hand against Brasseur: cuatrillo words passim (named where they matter: Xa ꜭha mi U37, ꜭhux U47); tresillo
  e loꜫ and qui ꜫalem U10, v ꜫih U11, Ꜫaꜫ U26, Ꜫaꜫchequeleb U29, Quiꜫab U31, xtoꜫe U33, qui ꜫih U36, Miꜫina U30, Ꜫalel U49; ꜩ in
  Ꜩolohche U30, loꜩic U35; ti ligature v ticaric U20; plain c in quelec U8, qui chac U9, xpacaic U33, cucan U34, cacquic U35, cozin
  U38, xcatatahic U39, catei U43, lacabei U44, lacabeh U45.
- Doubtful readings:
  - Cucumaꜩ with plain c (×3): U13 (and U20, U23).
  - Quiꜫab once beside Quicab: U31 (and U26).
  - rii (riÿ): U13. rib with a loop (Brasseur ribu): U19. yocbal / vcutbal b like h: U22.
  - huquizic (Brasseur huqueic): U22. Xma zachel, Mahabi ta la (divisions): U21, U22.
  - cucan (hand n; Brasseur c'u qam; xucam next line): U34, printed as written, not 5b.
  - chi icah (perhaps chi ꜫah): U39. pa tacah (malformed h): U39.
  - xquiiba (Brasseur x-quiba; perhaps xqui tiba / a slip for xqui tiquiba): U44.
  - Chuuila (Brasseur Chuvila): U29.
  - Aꜩih Vinac (035 Ahꜩic Vinac; Brasseur Ahtzic-Vinak), printed as written: U49.
  - conohel vach: U49. The speakers of the three speeches: U45, U46, U49.

## Names and titles in English
- **Q'ucumatz** for Cucumaꜩ (house; the lord of 035).
- **Quicab** in `l` and `i` for both spellings (Quicab, Quiꜫab); the note at U31 says the hand has the tresillo there. **Q'aq'
  Quicab** in U26's `i` for E Ꜫaꜫ Quicab (e taken as the plural; Brasseur's one name E-Gag-Quicab in the note). See Q1, Q2.
- **Cavizimah, Tepepul, Ztayul** kept as written (Ztayul as 035's house row).
- **Places** kept, colonial letters respelled: Chuuila, Pamaca, Zacabaha, Zaculeuab, Chuvi Miq'ina, Xelahu, Chuva Tzac, Tzolohche,
  Colche, Petatayub. Peoples: the Cacchiqueleb (house), the Rabinaleb, the Caoqueb, the Zaculeuab.
- **the Q'alel**, **the Atzih Vinac** (as written; 035 has the Ahtzic Vinac). See Q3.

## Doubtful readings and guesses (marked (?) in `l`/`i`, and called guesses or inferred in the notes)
- ¶1–3: ralal 'weight' (U2); xnimarizan 'honoured' (U4, U27); chacuntah 'labour' (U6); quiric 'multiplied' (U7); bochi, quelec,
  cupun (U8); the whole of U9's second half (xmolomox 'gathered', v ꜭoheic 'estate', tabal ꜩih 'the hearing of the word',
  hun chi ahauab 'each of the lords').
- ¶4–5: ꜫalem 'renown' (U10); nimatalic, xouatal and the reading 'the day of the lords' birth' against Brasseur's 'renown' (U11);
  ca … ca as two causes (U12, U13).
- ¶6: huvuc 'every seven (days)' (U14–U17); remeic 'lying pooled' (U17).
- ¶8–10: U21's two construals; yocbal 'humbling', huquizic 'alone' (U22); cahle / role / vacle / hutacle with -le as the
  generation count (U23, U25, U26); qui biy 'their names' (U26).
- ¶11–14: cahouic 'bringing down' (U28); xrixouah 'hated' and its subject (U31); xuleic, xpacaic, xtoꜫe (U33); cucan (U34);
  loꜩic, cacquic (U35); qui ꜫih, calaxic as 'no day, no birth' (U36); Xa ꜭha mi, paxibal, hixtahic (U37); cozin, chelah (U38);
  xzcaquin, xcatatahic, xchoi (U39); cavil (U40).
- ¶15–18: catei 'wall', xcahinac (U43); xquiiba, vachinel 'front', lacabei 'occupy' (U44); lacabeh (U45); vaban 'posts', quehoh
  'entrenchments', ꜩalam 'palisades' (U46); coyoual 'fury', culelaai 'opposers' (U47); ca huyubal 'our land' (U48); camizai
  (U49).

## Departures from precedent (for the reviewer)
1. **chelah (U38)** is taken as ch- + the published elah 'humble oneself' with the nations as subject, against Brasseur's 'il
   écrasait les nations' (his ch'elah). The note gives both.
2. **xrixouah (U31)**: Quicab as the one who hates (r- 'he'), against Brasseur's 'Ces (villes) abhorraient Quicab'. Note gives both.
3. **U11**: 'the day of the lords' birth was honoured (?) and held in awe (?)' reads ꜫih as 'day' and ralaxic as 'birth' (both
   published senses), against Brasseur's 'la vénération croissait ainsi que leur renommée'.
4. **tacah 'plain' (U39)** keeps the published word; Brasseur's 'côte' is in the note.
5. **U36 'no more day, no more birth'** keeps the words, against Brasseur's 'ni gloire ni honneur' (in the note).
6. **quiric kirik (U7)** by the letters, as the published xkiarik, although the house now gives k'i for qui 'many' (034 R2).

## Questions for the reviewer
1. **K'iq'ab' (mt) for Quicab / Quiꜫab.** I restored the certain name, on the precedent of Q'ukumatz and Q'umarkaaj. Or should
   plain-c Quicab be Kikab' by the letters, with K'iq'ab' only where the tresillo stands (U31)?
2. **E Ꜫaꜫ Quicab (U26).** e taken as the plural 'they' (as before caib in the same line) and Ꜫaꜫ Quicab as the name ('Q'aq'
   Quicab' in `i`); Brasseur prints E-Gag-Quicab as one name. Should `i` have 'E Q'aq' Quicab', or plain 'Quicab'?
3. **Aꜩih Vinac (U49)**: `i` 'the Atzih Vinac', as written, beside 035's 'the Ahtzic Vinac'. Normalise in `i` as Hacauitz is
   normalised, or keep as written as Coaviquib was (034 R1)?
4. **Brasseur's k for plain c/qu in place names (Kaoqeb', Saqab'aja, Saqulewab')**: is choosing q from Brasseur's k acceptable for
   the toggle, or should these be Kaokeb', Sakab'aja by the letters? (Saqulewab' rests on zac 'white', certain in any case.) And
   Tzolojche without the glottal of che' 'tree' (the etymology 'elder tree' is Brasseur's).
5. **xquiiba (U44)**: printed as the letters stand; if the reviewer reads the image as xqui tiquiba, it becomes a README 5b case.
6. **ca huyubal (U48)**: qa 'our' (the writer as K'iche') or ka (ongoing), unrendered?
7. **ꜭhux oc (U47)**: mt ch'ux by the letters; the word is plainly chuxoc 'let it be'. Keep the letters or give chux?

## Candidate new house renderings (for conventions.md)

| K'iche' (MS) | `l` | `i` | avoided |
|---|---|---|---|
| Quicab, Quiꜫab (036) | Quicab | Quicab (both spellings; mt K'iq'ab'; Brasseur's 'Feux des Mains' in the note only) | Quiq'ab in `i`, K'iq'ab' in `i` |
| E Ꜫaꜫ Quicab (036) | They Fire Quicab | Q'aq' Quicab (e as the plural) | E-Gag-Quicab |
| Cavizimah, Tepepul (036) | names kept | Cavizimah, Tepepul (mt Kawisimaj, Tepepul) | — |
| huvuc (036) | one-seven(?) | every seven days (?) | — |
| cahle, role, vacle; hutacle (035, 036) | its-fourth(?), its-fifth(?), its-sixth(?); each-generation(?) | the fourth (?), fifth (?), sixth (?) generation; every generation (?) (mt kajle, role, waqle, jutaqle) | reign |
| ahzivan, ahtinamit (036) | ravine-dwellers, citadel-dwellers | the people of the ravines, the people of the citadel | vassals |
| cumaꜩil, cotal, balamil (036) | serpent-ness, eagle-ness, jaguar-ness | the nature of a serpent, of an eagle, of a jaguar | — |
| varanel, ilol ahlabal (018, 036) | watchers, seers warmonger | the watchers, those who watched for the warriors | sentinels |
| vaban (036) | post(?) | posts (?) (mt wab'an) | — |
| lacabei, lacabeh (030 lacaben, 036) | to-occupy(?) | occupy (?) | colonise |
| Aꜩih Vinac (036; 035 Ahꜩic Vinac) | Atzih Person | the Atzih Vinac, as written (mt Atzij Winaq) | — |
| the places of ¶11 (036) | names kept | Chuuila, Pamaca, Zacabaha, Zaculeuab, Chuvi Miq'ina, Xelahu, Chuva Tzac, Tzolohche, Colche, Petatayub (Brasseur's identifications in the notes only) | Chichicastenango, Quetzaltenango, Momostenango in `i` |

## Known forms used in a new sense (for the glosser's `__broaden__`)
- xcah, cah: 'go down' of a town that falls (U12, U14, U34); covered by 'it went down'.
- xucam: 'bring (tribute)' (U34), beside 'he took'.
- xcam / xuxic: no change.
- ꜫaꜫ: part of the name Ꜫaꜫ Quicab (U26).
- ꜫih: 'day (of birth)' in v ꜫih ralaxic (U11); covered.
- paxin: 'spread' of a report (xpaxin rib v taic, U19), beside 'broke apart, parted'.
- chacan: covered ('climbs').
- tacah: 'plain', here the coast (U39); covered.
- choi: 'cut (with an axe)' (U39), as 033.
- elah: chelah 'humble themselves' (U38); covered.
- naht: 'far' of place (U33); covered.
- vachinel: 'the front (?) of the clans' (U44), beside 'produce' and 'what shows lordship'.
- chi: chi' 'mouth, face' in v chi vleu (U37); check the entry.
- qui: 'they' in qui quehe (U12); covered.
- cumaꜩil: 'the nature of a serpent' (U15), beside 035's 'serpents (?)'.
- ꜭha: unrendered in Xa ꜭha mi (U37).
- bana: v bana 'he makes' (U14), beside 'make!'.
- cuch: covered ('joined').
- ꜩalam: 'palisade, planks (?)' (U46); covered by 'plank'.
- xecha: covered.
- vach: 'each (face)' in conohel vach (U49).
