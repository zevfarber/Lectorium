# popol-vuh-039: drafter's notes

There are 49 units across 42 paragraphs (427 words). `make_units.py` and `cut.py` came ready-made (57 pieces, 0–56, no
EXTRA cuts). `t` comes only from `cut.json`. `make_units.py` prints:
`OK: 49 units, 42 paragraphs, 427 words, longest 27 (U47); paragraph starts at U1, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 40, 41, 42, 43, 44, 47`.

Aids used: the packet and establishment log, conventions.md (all of it), the published 001, 033–038 (034–038 closely),
popol-vuh-glossary.json, known-forms.json, 038's groups.py / units_src.py / drafter-notes.md, and Brasseur 1861 (OCR
lines c. 35845–36130: NIM-HA CHI NIHAIBAB, NIM-HA CHI AHAU-QUICHEEB, the closing paragraph, his French and his
footnotes on the names, the Nim Chocoh and Santa Cruz). I opened no modern translation and recalled none.

## README 5b
None (as the log). The doubled Nima Camha is kept as written (U20, U22).

## Grouping
- One unit per paragraph for every one-line genealogy or great-house entry (¶2–¶14, ¶16–¶24, ¶26–¶35, ¶37–¶39), as 038.
- ¶1: `… beleheb chi vi chi nim ha;` + `are nabe xchi ca byih …` (U1, the announcement), then `Xa hun v xe …` (U2).
- ¶15 (U16), ¶40 (U43) joined across `;`. ¶25 is two units cut at its full stop (U26, U27). ¶36: the first sentence
  alone (U38), then `Are cut v bi ahauab …; xa cahib v nim ha.` (U39). ¶41: three units at its `;` and full stop.
- ¶42: the three Chocohib (U47, joined across `;`), the loss (U48, joined to the short `zachinac chic.`), and the last
  sentence alone (U49), so the closing note sits on the closing words.

## Checks run
- Every mt compared by script with every published mt of the same form (001–038, case ignored): no differences.
- Where a form has several published values I chose by sense: `chi` = chic → chik (U1 `chi vi`, U8–U10 `chi cut`,
  `chi vi`, U28 `Are chi cut`, U48 `mahabi chi ilbal`, as 001's `mahabi chic ilbal`); `chi` unrendered → chi (U16, U43,
  U44, U46, U47, U49); `xe` 'root' → xe'; `ca` → qa 'we' (U1, U16), ka 'two' (U4, U30); `cab` kab' 'second'.
- Names in `i`: the forms of earlier parts — the Ahau Q'alel, the Ahau Ahtzic Vinac, the Nima Camha, the Vchuch Camha,
  the Nim Chocoh, the Yacolatam, the Lolmet Ahau, Hacauitz, K'oahau, K'oacul, Balam Acab, Mahucutah, Cotuha, Ztayul,
  Quema (037 Queema), the Castilian people; ꜫ → q', ꜩ → tz in `i` (Beleheb Q'ih, Caq'lacan, Batza, Cotzibaha).

## Renderings decided (new)
- `v leabal` (U1) 'the line of generations (?)', le + -abal; `rib` left unrendered.
- `xchticar` (U2) 'it began (?)', read as completive; `v xe ꜫih, v xe zac` 'the beginning of the sun, the beginning of
  the light' (after 035's `v xe zac, v xe amac`).
- `chuꜭhax chic` (U12) 'as he is called in turn (?)'; Brasseur's 'already named' in the note.
- `elenac chirih ri Ahau Ꜫalel` (U16) 'who have come out after (?) the Ahau Q'alel'.
- `Quiia tac … v chinamital` (U27) 'many (?) are the clansfolk', reading quiia as quia 'many' (with 035 U58).
- `e cahauixel rumal` (U44) 'held as fathers … by'.
- `Chocohib` (U45–U47) 'the Chocohib' (plural kept in `i`, mt Chokojib').
- `alanel` (U45) 'the bearers (?)', al + -an + -el (the root of Alom); Brasseur 'qui commandaient' in the note.
- `e v chuch ꜩih, e v cahau ꜩih` 'the mothers of the word and the fathers of the word'.
- `Nim zcaquin v ꜭoheic` (U46) 'Great (?) was the standing'.
- `ilbal re ꜭo nabe oher cumal ahauab` (U48) 'the means of seeing that the lords had at first, of old'; the note ties it to
  001 U8 (the Popol Vuh) without naming the thing lost in the text.
- `mi xuꜩinic chi ronohel Quiche` (U49) 'now it is complete, all of K'iche'' — the ambiguity (the account or the people)
  and Brasseur's lament reading in the note.
- New names kept and respelled by the letters, nothing restored: Cochahuh, Coꜩibaha, Baꜩa, Caꜫlacan, Cocozom,
  Comahcun, Cocamel, Coyabacoh, Vinac Bam; Vucub Ah and Beleheb Ꜫih glossed once ('Seven Cane', 'Nine Sun'). Brasseur's
  etymologies in the notes only, as his.

## Doubts for the reviewer
1. **K' in `i` for the plain-C Co- names.** Published names (Coacul, Coahau) get K'oacul, K'oahau as in 033–034; Coacutac
   is given K'oacutac (published K', the manuscript's vowel) — 038's Cocauib → K'ocavib went further and normalised the
   whole name. The new Co- names (Cochahuh, Coꜩibaha, Cocozom, Cocamel, Coyabacoh, Comahcun) are kept with plain C in
   `i` and mt, though Brasseur's Qo- hints at k'o-. One rule wanted (cf. 038 question 3).
2. **`vc` 'seven'** (U9): mt `uk`, by the letters, matching 038's `vclahu` uklaju and the glossary's vc → uk; wuq would
   be the restored form if the owner prefers.
3. **`xchticar`** (U2): rendered as a completive; if the supralinear is chi (`xchi ticar`), the clause is future ('will
   begin'), which reads oddly in a list of the past.
4. **`chi vi`** (U1) read chic vi 'in their turn' (Brasseur 'aussi'); could be left unrendered.
5. **The third Nim Chocoh** (U47): the text names it only r ox; the note says it must be the Nim Chocoh Cavec, as
   Brasseur supplies. Check that the inference is acceptable in a note.
6. **U49 note on Santa Cruz**: facts used are Brasseur's note (Spanish name; a poor village of two thousand souls beside
   ruins a league away, his figures) and 037's published note (Santa Cruz del Quiché near the ruins of the Great
   Building of Tohil). Nothing else added.

## Log items reported in notes
xchticar (U2); the blot in `chuꜭhax chic` (U12); Quiia (U27); Coacutac vs 034 Coacutec (U4); the plain-C Co- names
(U4, U5, U30, U32, U35); Caꜫlacan with the tresillo and kaq 'red' with plain q (U31); chuchaxic beside chuꜭhax /
chuꜭhaxic (U12, U14, U26); Caxtilan vs 038 Castillan (U14); Christoual with u (U14); Don and Santa expanded (U15, U49);
Ximénez's marginal 1–9 not printed (U17); the doubled Nima Camha and the missing Nima Lolmet Yeoltux (U20, U22); Ahau
Ꜫalel Camha vs 035 Cale Camha (U19); Yacolatam as one word (U25); `cumal ahauab` vs Brasseur `cumal eh` (U48); ronohel
vs Brasseur conohel (U49); Brasseur's garbled ¶40 (U43); the line-filler after Mahucutah (U29); byih (U1); the end of
the K'iche' column on 0124 (U1, U49); Brasseur's headings and closing U QIZIBAL not in the MS (U1, U28; U QIZIBAL in U49).

## Proposed house rendering rows
| K'iche' (MS) | `l` | `i` | avoided |
|---|---|---|---|
| leabal (039) | its-generations(?) | the line of generations (?) (mt leab'al) | — |
| Chocohib (039) | Chocohib | the Chocohib (plural of Chocoh; mt Chokojib') | the Elect, Grands-Élus |
| alanel (039) | bearers(?) | the bearers (?) (mt alanel; al + -an + -el, the root of Alom) | commanders (Brasseur, note only) |
| v chuch ꜩih, v cahau ꜩih (039) | its-mother word, its-father word | the mothers of the word and the fathers of the word | — |
| the Nihaibab and Ahau Quiche genealogy names (039) | names kept as written | Cochahuh, Cotzibaha, Beleheb Q'ih, Batza, Quema, Caq'lacan, Cocozom, Comahcun, Vucub Ah, Cocamel, Coyabacoh, Vinac Bam; K'oacul, K'oacutac, K'oahau; Don Christoual, Don Pedro de Robles (mt by the letters; Brasseur's glosses in the notes only) | translating, Qo- forms |
| Caxtilan vinac (039; 038 Castillan) | Castilian people | the Castilian people (mt Kaxtilan winaq) | Spaniards in `i` |
| Santa Cruz (039) | Santa Cruz | Santa Cruz (Spanish kept; the K'iche' town, Brasseur's note) | Holy Cross in `i` |
