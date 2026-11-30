# popol-vuh-030: drafter's notes

There are 64 units for 21 paragraphs (1192 words). `cut.py` and `make_units.py` are unchanged; `cut.json` has 107 pieces
(0–106), and `t` comes only from it. `make_units.py` prints:
`OK: 64 units, 21 paragraphs, 1192 words, longest 34 (U31); paragraph starts at U1, 3, 6, 18, 23, 27, 28, 31, 35, 36, 39, 41, 44, 45, 48, 50, 54, 57, 59, 61, 63`.

## README 5b
One correction, from the establishment log: **U51**. The manuscript has `xquihquiba` and the text prints `xqui tiquiba`.
The note opens with the manuscript reading. Everything else is kept as established (Aulix, Hacaviꜩ, vacan/cacan/racan,
quixoquila, coquibeh/coquebeh, biin/biynic, quehe vi). Where the English uses a house form, the note says what the hand has.

## Grouping
- U1 is the opening line (Ximénez's indent) up to `Tohil, Aulix;`. U2 keeps the couplet `xbe quila, xbe pu qui ꜫihila`
  with the thanksgiving that completes it.
- The gods' speech (¶3) is U6–U17, cut at its own joints. U7 keeps the couplet `nim ca ꜫih, nim pu calaxic`. U8 and U9
  are the two `xavi` lines. U10 keeps the request with the `quehe cu maui …` that ends it (27 words). U11 keeps both
  `xere` lines with their two couplets. U12 is three pieces about the blood and the deerskin. U14 keeps the question
  `Apa ꜭo vi Tohil?` with the instruction that answers it.
- U22 joins the burning before the deer with the list of what was burned.
- U25 joins the food list with `mana vꜩilah va, vꜩilah a`.
- U27 is all of ¶6 (29 words), one sentence.
- U29 and U30 are separate (18 + 17 words) so that no unit runs to 35.
- U31 (34 words, the longest) is a single piece: the nations' quoted words with their tag, which cannot be cut.
- U34 keeps `ꜭo ca cah …` with `chi cah qui maih chiquech.”`, which closes the quote.
- U35 is all of ¶9, framed by `Hutaꜫih … hutaꜫih`.
- U41 keeps the two lines of the gods' answer, `Chi chaconizah qui he; are i colbal ivib`, together.
- U45–U47 follow the three sentences of ¶14. U46 keeps the two `Catecut ta` lines together.
- U51 joins `xqui tiquiba …` with `ma cu calah`. U52 is the two short lines about the tracks.
- U54 keeps the four `xa chi vinaquir` lines whole (25 words).
- U60 joins the river, the bathing and the naming (three pieces, 24 words).

## Checks run
- make_units.py OK. Every unit has l, i and n.
- The 319 token forms are exactly the forms of novel-forms.json plus known-forms.json.
- I compared every mt by script with every published mt of the same form (001–029, case ignored). **Five tokens differ (three forms), on purpose:**
  - **catoh → k'atoj (U4, U18, U21).** The only published value is q'atoj, for 015–016's 'felling (of trees)'. Here the
    word is 'offering, what is burned', paired with `xqui cato` (k'ato, 029), and Brasseur has qatoh (his q = ꜭ). The
    reviewer may prefer katoj by the letters, since the sense is inferred.
  - **calaxic → qalaxik (U7).** The published value is kalaxik 'their being born'. Here the gods speak of 'our birth'
    (nim ca ꜫih, nim pu calaxic).
  - **oc → oq' (U29).** In `que oc vloc` the word is oꜫ 'cry' (Brasseur 'ils criaient'), as 029's xoc → xoq', not
    ok 'enter' or the particle oq.
- Where a form has more than one published value, the choice follows the sense:
  - cat is k'at 'burn' (U22). cam is k'am 'take' (U42, U45, U50, U57). vcamic is uk'amik 'taking (of counsel)' (U62).
  - ca is qa 'we, our' in the gods' and the four's speech (U6, U7, U9, U12, U13, U16, U36, U37, U49). It is ka in
    `ꜭo ca rah`, `ꜭo ca cah` (ongoing), `cu ca caam`, `que ca ꜩucuh`, `ca v naht`, `Xa ca chi coz`, and `ca chob`
    'two divisions' (U32, U34, U35, U48, U49, U55, U64).
  - cah is qaj 'come down' in U16 and kaj 'they want' in U34 (c- + ah, as 006 and 014's xcah 'they wanted').
  - chi is chi' 'mouth' in `chi e qui chi` (U10) and `chu chi ha` (U60, as 006); chi elsewhere.
  - chiquech is chiqech 'to us' (U11, U12, U34). chique is chiqe 'among us' in U48 (the nations speaking) and chike 'to
    them' in U64. quech is qech 'ours' (U17, U32). quilo is kilo 'they see it' (U52, U54, U61).
  - ꜩucuh is tzukuj 'seek' in U25 and tzuquj 'provide for, feed' in U49 (house ca ꜩucuh).
  - cut is k'ut both as 'then' and as 'show' (U10, U13, U14, U47); the letters are the same.
  - racan stays rakan (published, 15), cacan stays kaqan (published, 5). The new **vacan → waqan (U47)** follows cacan,
    because the two words stand side by side in one line. The published data is itself split here, and the owner may
    want to settle rakan/kaqan.
- **New forms**: these are respelled letter for letter, with restorations only for these words:
  - **catonic → k'atonik (U1)**, after 029's caton → k'aton. Brasseur reads it as a different word (qatonic,
    'résolution'), so the reviewer may prefer katonik.
  - **Caholal → k'ajolal (U18)**, from ꜭahol (Brasseur Qaholal).
  - **roquibal → roq'ib'al; coquibeh, coquebeh → koq'ib'ej, koq'eb'ej (U30, U34)**, after the published oquibal → oq'ib'al.
  - **chicovic → chik'owik (U29)**, after the published icouic → ik'owik.
  - **relecaxic, elequic, xquelecah → releq'axik, eleq'ik, xkeleq'aj (U44, U57, U48)**, the modern eleq' 'steal'
    (Brasseur's g = ꜫ each time). These are certain as words, but they are new restorations.
  - **ꜩiꜩa, ꜩiꜩ → tzitza, tzitz (U37, U39)**, by the letters, as 027's ꜩiza → tzisa. The modern form would be tz'…, and
    it is not restored.
  - **ꜩum → tz'um (U43)**, the house ꜩuum 'skin' (tz'u'm) with one u. The glottal is not written, so it is not restored.
  - **haa → ja' (U60)**: the double a is the glottal stop, as the house ha → ja'.
  - **vmucu → umuku (U12)**, as 024's zolmucuh → solmukuj ('look'), not the published mucu → muqu 'bury'.
  - Not restored (kept by the letters): cohbal (kojb'al), vonovoh, abahil, yia, noh (noj), ivachbil, ꜫaꜫanih (the
    tresillos are printed), ralahobizah, torob, xnam, chahih (chajij), vqueh, cuqueh (ukej, kukej; Brasseur has his
    cuatrillo), camob, vcaah, ocox, lacaben, biin, biynic, quechaah, vorom, zital, acah, vonon, beel, quixoquila,
    zepezoh, cuchun, bolo, maih, covil, cachihilal (qachijilal), naquitah, vacuh, hic, chaconizah, Pazilizib, yaon,
    houic, vtaquexic, pich, zachbal, zuꜩ (sutz; the modern sutz' is not restored), muzmul, coz (kos), cocotah,
    chalamicat, atin, Ratinibal, zachix, vchaquic.

## Establishment log
Every item has a note in its unit:
- Start: Ximénez's indent at `Va cute` (MS Vacute), U1. Paragraphs by Ximénez: U1, the heading U44, `Catepuch` U45, and the
  large N at `Nabe cut` U63. All other paragraphs are ours, and each note says so (U3, U6, U18, U23, U27, U28, U31, U35,
  U36, U39, U41, U48, U50, U54, U57, U59, U61). Brasseur's book four begins at U27, mid-line in the MS (said there).
- 5b: xquihquiba → xqui tiquiba (U51).
- Corrections and blots: letters blotted before ꜫaꜫanih (U10); `Xu ca ri` read over a blot, perhaps xu ca vi (U21); vcaah
  with a above the line (U21); the blotted letter before Hacaviꜩ (U43); coquic ending in a blot (U31).
- **The blot before `ri ahquixb` (log: 0096 l.17)** is noted at U64, the last ri ahquixb on the page. The log's line
  number fits que biynic (U59), and no ahquixb is on that line. It could instead belong to U51's ri ahquixb. The
  reviewer may want to check the image.
- Letters: ꜫih from quih (U2, U7, U24, U35); ꜫol (U4); ca ꜫexvach (U13); plain qu in vqueh, cuqueh, elequic (U13, U14,
  U57); plain c in lacaben, vcoc, relecaxic, xquelecah, catoh, cato, cat, cabauil, cacan (U4, U24, U39, U44, U48);
  ꜯiquin (U11); ꜩiꜩa (U37); vtiu (U30); xticar, vticaric, Chi Ratinibal with the h-like t (U19, U44, U60); quehe ri ×2
  (U31, U47); quehe vi (U53); tocob (U12); qui he (U41).
- Written as seen: xbe quila (U2); chi ya, Chul ta i ya, coh i ralahobizah, mi cut, chi cut (U10–U14); chicovic (U29);
  coquibeh/coquebeh (U30, U34); biin, biynic (U24, U59); cachihilal (U37); quixoquila (U26); mix houic (U47); ca v naht
  (U48); qui pich quehe vi (U53); quecal hab, xocol, muzmul hab (U54); holom ocox (U22).
- Doubtful readings named in the log: all are marked, including libahchi, zachix tah (U61), xux tah (U62), vchaquic (U63).
  Who speaks in U64 is weighed in its note.
- Speech marks: the gods' long speech U6–U17, with `Apa ꜭo vi Tohil?` inside it (U14, said in the note; `i` gives the
  question in single quotes). The gods' answer (U41–U42) is quoted, and the gift of the skin (U43) is narrated.

## Renderings chosen (flagged for the reviewer)
- **vqueh / cuqueh** 'its deer / their deer (?)' (U13, U14, U22, U23). I read the word as v-/c- + queh 'deer', with the
  deerskin standing for the gods. Brasseur's 'symboles' is given only in the note.
- **catonic, catoh** 'their burning (?)', 'their offering' (U1, U4): see the mt section above.
- **cohbal** 'the setting up (?)' (U1), after Brasseur's 'collocation'.
- **vonovoh** 'glittering (?)' (U3), only Brasseur's 'resplendissaient'.
- **China** 'watch over (?)' (U9), after Brasseur's division ch'y na. The published china is 'who'.
- **ꜫaꜫanih** 'angered (?)' and **ralahobizah** 'let us fall into a snare (?)' (U10), both after Brasseur.
- **xnam** 'females (?)' (U11); **vmucu vach chi mich canoc** (U12), a guess throughout.
- **chi cu cah** 'shall come down' (U16): cah read as 'go down'. Brasseur has 'vous apporterez'.
- **Xu ca ri … vcaah** 'drunk (?)' (U21), after Brasseur only.
- **culu** 'pour (?)' (U20); **cul** 'set (?)' (U23).
- **vorom/vonon, zital, acah**: Brasseur's 'horseflies, hornets, bees', each marked (?) (U25, U35).
- **zepezoh, cuchun, bolo** (U27): all guesses after Brasseur's sentence.
- **Mana quiꜩih ta chi xibin ta rib** 'not out of fear (?)' (U33). I read xibin rib as 022's xibih quib 'be afraid'.
  This is against Brasseur's garbled line.
- **qui maih** 'some design (?) on us' (U34), a guess.
- **Naquitah … chah** 'who would answer for' (U38).
- **vacuh, hic, vcoc** 'gathered, filled, cup' (U39), all after Brasseur.
- **chaconizah qui he** 'follow their tracks (?)' (U41); **qui hab rib** 'rub (?) themselves'; **choc chiquih** 'go on their
  backs (?)' (U43).
- **Balam mix houic** 'A jaguar has done it (?)' (U47). Brasseur's 'devoured' is not taken.
- **qui pich** 'twisted (?)' (U53).
- **xcolo cut qui ꜭahol** 'their sons were kept safe (?)' (U58). Whose sons is not said.
- **U64 speakers**: 'all the Ahquix and the Ahcahb', taken as the nations' own priests (each nation has them, 029).
  Brasseur also makes them the speakers. The alternative is that the four's sacrificers summon the nations, which
  makes little sense before 031's gathering of the nations against them.

## New house renderings (for conventions.md)

| K'iche' (MS) | `l` | `i` | avoided |
|---|---|---|---|
| vqueh, cuqueh (030) | its-deer, their-deer(?) | the deer (?) (the deerskin that stands for the gods; Brasseur's 'symboles' in the note; mt ukej, kukej) | symbols, effigies in `i` |
| qui catoh (030) | their-offering | their offering (mt k'atoj; not 015–016's catoh q'atoj 'felling') | — |
| ꜩiꜩa, xqui ꜩiꜩ (030; 027 ꜩiza) | pierce | pierce (their ears, their elbows) (mt tzitza, tzitz, by the letters) | prick (027's guess, kept there) |
| ral vorom / ral vonon, ral zital, ral acah (030) | child vorom, child zital, child acah | the young of horseflies (?), of hornets (?), of bees (?) (Brasseur's names, marked; mt worom, wonon, sital, akaj) | larvae, chrysalides |
| relecaxic, elequic, xquelecah (030) | its-being-stolen, stealing, they-stole | the stealing (of people); they stole (mt releq'axik, eleq'ik, xkeleq'aj) | abduction, rapt |
| chalamicat (030) | chalamicat | sorcerers (?) (Brasseur's brujo, encantador in the note; mt chalamikat) | — |
| Pazilizib (030) | name kept | Pazilizib (the skin's name; mt Pasilisib'; Brasseur's Xipe Totec only in the note) | — |
| holom ocox (030) | head ocox | holom ocox (kept; Brasseur's 'snake's head' and ocox 'mushroom' in the note) | snake's head in `i` |
| yia (030) | yia | yia (kept; Ximénez's pericón, via Brasseur, in the note) | anise |
| Chi Ratinibal Tohil (030) | At-His-Bathing-Place Tohil | Chi Ratinibal Tohil, glossed once 'the Bathing Place of Tohil' (mt Chi Ratinib'al Tojil) | — |
| ca covil, cachihilal (030) | our-strength, our-manhood | our strength, our valour (mt qa kowil, qachijilal) | — |
| ꜭaholab as the gods' form (030) | youths | youths (Caholal vach 'the likeness of youths', mt k'ajolal) | boys |

## Doubtful readings and guesses (all marked (?) in `l` / `i` and called guesses or inferred in the notes)
- U1 catonic, cohbal. U2 xbe quila, ꜫihila. U3 vonovoh. U4 noh, yia. U9 China. U10 ꜫaꜫanih, ralahobizah. U11 torob, xnam.
- U12 vmucu vach, mich. U13 vqueh, ꜫexvach. U16 chac, cah. U17 caluh. U18 vachibeh. U19 camob. U20 culu. U21 Xu ca ri,
  vcaah. U22 ocox. U23 cul. U24 lacaben. U25 vorom, zital, acah. U27 zepezoh, cuchun, bolo. U32 quech. U33 xibin ta rib.
- U34 maih. U37 ꜩiꜩa. U38 Naquitah, chah. U39 vacuh, hic, vcoc. U41 chaconizah, qui he. U43 choc chiquih, hab.
- U46 coloba. U47 mix houic. U48 xu na vi rib. U49 ꜩucuh 'feed', Tala. U53 pich, zachbal. U54 muzmul. U55 cocotah.
- U57 chalamicat. U58 xcolo. U61 Quiamul, zachix. U62 xux tah. U63 vchaquic. U64 hec, the speakers.

## Known forms used in a new sense (for the glosser's `__broaden__`)
- catoh 'offering, what is burned' (U4, U18, U21), beside 'felling'.
- calaxic 'our birth' (U7), beside 'their being born'.
- china 'watch over (?)', ch- + i- + na (U9), beside 'who' and 'not understood'.
- culu 'pour (?)' (U20), beside 'come together'.
- cul 'set, placed (?)' (U23), beside its other senses.
- chah 'answer for (?)' (U38). It is close to the published 'say, answer (?)'.
- hab 'rub (?)' (U43), beside 'rain'.
- vcoc 'its vessel, cup (?)' (U39), beside 'its carrying frame' and 'its shell'.
- ꜩucuh 'feed, provide for' as a verb (U49), beside 'seek' and 'provider'.
- tala 'where (?)' (U49), beside 'meaning not known'.
- oc 'cry' (oꜫ) in que oc vloc (U29), beside 'enter' and the particle.
- cah 'they want' (U34). The published kaj/qaj senses already include 'want'.
- xibin with rib 'be afraid (?)' (U33), beside 'frighten'.
- mix 'has (just)' in Balam mix houic (U47); the sense is unclear.
- ca 'two' in ca chob (U64), beside 'we, our', the ongoing ka and 'second'.
- chiquih 'behind them' (U43) is published.
- hec 'rise up (?)' (U64), beside 'be pulled up, thrown down'.
