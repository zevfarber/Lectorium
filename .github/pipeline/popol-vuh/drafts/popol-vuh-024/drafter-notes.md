# popol-vuh-024: drafter's notes

There are 47 units for 8 paragraphs (664 words). `cut.py` and `make_units.py` are unchanged. `cut.json` has 75 pieces
(0–74), and `t` comes only from it. `make_units.py` prints:
`OK: 47 units, 8 paragraphs, 664 words, longest 34 (U2); paragraph starts at U1, 7, 8, 12, 19, 21, 25, 36`.

Grouping: the couplets are kept whole.
- U2 (34 words, the longest) is the gods' whole speech. It is not cut, because mi pu xcaleic … / mi xꜫale vinac … is one
  couplet across the semicolon.
- U3 joins Xmolomanic, xulic to the night couplet, and U5 joins the thought coming forth to its finding.
- U8 joins the animals' names to e cahib chi chicop.
- U12 keeps ꜩaꜩ chi … / ꜩaꜩ naipuch chi … together.
- U20 has the three xa lines, U25 the xa ꜯac, xa bit line with the mahabi couplet, and U33 the three clauses on sight.
- U36 has the first two questions, U42 xoh … / coh …, U45 the two mi xoh lines, and U47 the gods' displeasure with
  their words.

## Checks run
- make_units.py OK (tiling, paragraph starts, one mt per WORD_RE token, the JSON loads).
- I compared every mt by script with every mt of the same manuscript form in published 001–023. **Only one form differs
  from all its published values: xcut → xk'ut (U9, U15).** The published xkut means 'was struck' (003, 004) or 'was
  ground' (016). Here the sense is 'was shown' (cut 'show', published k'ut in 018's xqui cut v vach, and Brasseur 'leur
  montrèrent le chemin'), so the toggle gives xk'ut. If the owner prefers the letters, use xkut.
- Where a form has more than one published value, the choice follows the sense:
  - chi is chi throughout.
  - ca is ka (k- 'ongoing', or the particle) in Are ca, maui ca vachin, Vꜩ ca (first) and Ma ca vꜩ. It is qa 'we/our'
    in ca nabe, chi ca biyh, the second ca of Vꜩ ca ca nao, and ca ꜯac, ca bit.
  - quih is q'ij (the sun, the log's q-shaped letter + uih, as in 023). ic is ik' 'moon'.
  - cab is kab' 'honey' (U13). It is a new sense, but the published value.
  - quilo is kilo 'they', and xquilo is xqilo 'we'. xquetamah is xqetamaj 'we' in U43 and xketamaj 'they' in U47.
  - catit, camam are qatit, qamam (in speech). cho is cho 'lake'. ha is ja' 'water' (U11). vcab is ukab' 'second'.
  - xecah is xekaj. quil is kil. que is ke. quix is kix. cumal is kumal. qui is ki, and qi in Qui ꜩih.
- **New forms** are respelled letter for letter, with nothing restored, except:
  - Cucumaꜩ → Q'ukumatz (U2, U18, U27), as the packet says.
  - Tepeuh → Tepew (U18), the known name. Respelled letter for letter it would be Tepewj, which is not a form; the
    owner may rule.
  - xcaleic → xq'aleik and xꜫale → xq'ale (U2). The q' is supplied in xcaleic too, as published calah → q'alaj (001).
    See the README 5b point below.
  - ꜫalah → q'alaj (U38), and loꜫolah → loq'olaj (U35). The ꜫ is in the manuscript in both.
  - chabal → ch'ab'al (U37), the language word of 002's qui ꜭhabal, written here with plain ch.
  - ꜩuc → tz'uk (U46), the cah ꜯuc of 001, written here with the plain ꜩ ligature.
  - beleheb → b'elejeb' 'nine' and hoh → joj 'crow' (no ejective to supply in either). nacah → naqaj and chutin →
    ch'utin, both certain modern words.
  - xnaohix → xna'ojix and chiinic → chi'inik. These follow the published naoh na'oj and chi chi' (MS ii).
  - Acab → Aq'ab' (the published form, 'night'). Balam → B'alam (published).
  - -inac → -inaq (nohinac, oquinac), as published practice.
  - Not restored: Quiꜩe (Kitze), Iqui (Iki, though Ximénez's 'Jaguar of the moon' would make it Ik'i), Mahucutah
    (Majukutaj), quel (kel, though the modern parakeet is k'el), quxlab (kuxlab'), vcaal (ukaal), ruꜭha (ruch'a),
    rapenal, vꜫabchial, vꜫanaal, calal, canaizah, pucuh, quilah, caco (kako), cavex, quinom, ahache, tulul,
    Mahucatahil, quilixtah, naon, Huchalic, ꜭohei (k'ojei), zolvachih, zolmucuh, riy.
- **README 5b**: xcaleic and vcaal are kept as written. Their notes (U2 and U16) say that each is a candidate misprint
  left as written, and say what is doubtful.
- Every item in the establishment log is mentioned in its unit's note:
  - vtiqueric and xꜩucux: U1.
  - Cucumaꜩ: U2, U18, U27. qui bi (quibi): U2. xcaleic / xꜫale: U2.
  - queꜫumal, aꜫabal: U3.
  - zaquil calal and canaizah (plain c): U5.
  - quih and ic (jc): U6.
  - ꜫana hal (tresillo): U7.
  - va camol recha (vacamolre|cha, plain c): U8. vtiu (h-like t), quel, xbiyh (xbyh) and vꜩihel: U8.
  - vbeel: U9, U15.
  - riy echa: U10.
  - vꜩilah and ꜩaꜩ: U12, U29, U34. chi quz: U12.
  - tulul (hulul): U13.
  - Ꜭo vi: U15.
  - vcaal: U16.
  - ruꜭha, rapenal, vꜫabchial and vꜫanaal: U17.
  - Tepeuh: U18.
  - vꜯaquic: U19.
  - vꜫab: U20.
  - vcab chi cut and rox chi cut: U22, U23. Iquibalam: U23.
  - xavhuquel: U25.
  - xe ꜭaholaxic: U26.
  - xe taon (h-like t): U28.
  - achihilvach: U29.
  - Ꜭo quxlab: U30.
  - Mahucatahil, chi quilixtah and maquebin tanaon nabe: U33.
  - pacho and tacah (plain c): U34.
  - loꜫolah: U35.
  - iqohei and qui nao: U36.
  - mavꜩichabal rug: U37.
  - quixmucunana cut and ma ꜫalah: U38.
  - tiha: U39.
  - chiinic: U42.
  - vꜩ caca-|nao: U43.
  - Ahꜯac (ah/oh): U45.
  - The blot on xquiz, and cahꜩuc cahxu-|cut: U46.
  - macavꜩ xquitao: U47.
  - Our paragraph breaks at Quehecut xe quicot and Cate cut xqui coh: U12, U19.

## Decisions for the owner
1. **zaquil al, zaquil ꜭahol (U2).** I used the house rendering 'the clear light of the children, the clear light of the
   sons'. Here the phrase stands for the people about to be made, so 023's open question ('children of light, sons of
   light') applies again.
2. **xꜩac vꜩinic (U2)** is 'the hour of completion has come (?)'. ꜩac 'fall' is taken as 'fall due', a guess.
3. **ha cut vquiquel (U11).** I read ha as 'water' (ja'): water becomes the blood of the maize body. Brasseur reads it as
   a pointing word ('c'est cela qui fut son sang'). It is marked (?), and the note gives both.
4. **riy echa (U10)** is taken as ri 'the' (written as 001's ry), not 023's riy 'her grandchildren'. The toggle keeps
   riy. If the owner accepts the reading, the toggle could give ri, as 001's ry → ri.
5. **Ꜭo quxlab (U30).** The English follows the expected ꜭuxlal 'thought' with (?). The toggle keeps the letters.
6. **puz in xa puz, xa naual (U27).** It is 'sacred power', as in 001, not the house 'sacrifice' (022), which is for the
   verb.
7. **Animal names (U8).** They are translated in `i` as common nouns: the fox (?) (house, 015), the coyote, the
   parakeet (?) and the crow. The last two follow Brasseur.
8. **Fruit names (U13).** zapote, anona, jocote (?), nance and matasano (?) are the regional Spanish names, after
   Brasseur.
9. **The four names.** In `i` they are Balam Quitze, Balam Acab, Mahucutah and Iqui Balam (ꜩ → tz). In mt they are
   B'alam Kitze, B'alam Aq'ab', Majukutaj and Iki B'alam. Ximénez's glosses (as Brasseur reports them) are in the U22
   note only.
10. **ca nabe chuch, cahau (U19, U24)** is 'our first mother and father' and 'our first mothers and fathers'. The four
    men are meant both times.

## Doubtful readings and guesses (all marked (?) in `l` / `i` and called guesses in the notes)
- U2: xꜩac 'fallen due', and xcaleic / xꜫale 'come to light'.
- U4: pucuh 'searched'.
- U5: calal 'bright', canaizah 'brought to light'.
- U8: yac 'fox', quel 'parakeet'.
- U10: riy.
- U11: ha 'water'.
- U12: quz.
- U13: quinom, ahache.
- U14: quilah 'tasty'.
- U16: vcaal 'drinks'.
- U17: ruꜭha, rapenal, vꜫabchial, vꜫanaal.
- U28: vinac vachin.
- U29: chaom.
- U30: quxlab.
- U32: zolvachih, zolmucuh.
- U33: Mahucatahil, quilixtah, naon, chire 'there where'.
- U36: Huchalic, ꜭohei.
- U38: the division of mucuna na.
- U45: Ahꜯac / ohꜯac.

## Known forms used in a new sense (for the glosser's `__broaden__`)
- xcut 'was shown' (U9, U15), toggle xk'ut.
- cab 'honey' (U13).
- ha 'water (?)' in ha cut vquiquel (U11). It is not new, but the reading is doubtful.
- vi 'head' in pa qui vi 'above them' (U6). The sense is published as wi'.
- vachin 'show the face, appear' (U6, U28), beside 012's 'bear fruit'.
- vachinic 'given a face' (U42).
- vachibal 'sight' (U34), beside 'appearance' (U29).
- ticon 'planting, crop' (U15), beside 'garden'.
- quel 'parakeet (?)' (U8), a noun, not 'hang' or 'came out'.
- pan 'in' (U7, U14), not 009's pan.
- chire 'there where (?)' (U33).
- bizon 'deliberate' (U4).
- quil without -o, 'saw' (U40).
- camo 'thanks' (U41, U44), beside 002's 'take'.
- puz 'sacred power' (U27), as in 001.
- mucum 'looked' (U30).
- echa 'food' (the maize).

## Proposed house renderings (not added to conventions.md)

| K'iche' (MS) | `l` | `i` | avoided |
|---|---|---|---|
| ꜫana hal, zaqui hal (024) | yellow ear, white ear | the yellow ears and the white ears (of maize) | yellow corn, white corn |
| Paxil, Cayala (024) | names kept | Paxil, Cayala (mt Paxil, Kayala; Brasseur's derivations in the note only) | translating the names |
| yac, vtiu, quel, hoh (024) | names of animals kept | the fox (?), the coyote, the parakeet (?), the crow | Brasseur's 'barbares' |
| Balam Quiꜩe, Balam Acab, Mahucutah, Iqui Balam (024) | names kept | Balam Quitze, Balam Acab, Mahucutah, Iqui Balam (mt B'alam Kitze, B'alam Aq'ab', Majukutaj, Iki B'alam) | translating the names |
| Cucumaꜩ (plain c, 024) | Quetzal-Serpent | Q'ucumatz (mt Q'ukumatz) | — |
| ca nabe chuch, cahau (024) | our-first mother, father | our first mother and father / our first mothers and fathers | ancestors |
| xa puz, xa naual (001, 024) | only sacred-power, only spirit-power | only by sacred power, only by spirit power | miracle, magic |
| camo; camouanic, camouah (024) | thanks; giving-thanks, they-thanked | thanks; gave thanks | — |
| loꜫolah (024) | precious | precious | admirable |
| tinamit (024) | citadel | the citadel | city |
| echa (024) | food | food | sustenance |
| vpam cah, vpam vleu (024) | its-inside sky, its-inside earth | the womb of the sky, the womb of the earth (as 001's vpa cah, vpa vleu) | — |
| vxecah, xecah (024) | the-world / foot-of-sky | the world beneath the sky, everything beneath the sky | — |
