# popol-vuh-039: review

## Pass 1

### What I read
- conventions.md in full (house renderings table, the modern-letters toggle, notes); packet.md, establish.md, establish-log.md, drafter-notes.md, groups.py, cut.json, units_src.py, make_units.py, units.json (49 units).
- 038's review.md (passes 1–2) and the QUESTIONS.md entries for 037–038, including 038 (5), the variant-name rule; 036 review R1/R2.
- Published 001, 012, 028, 029, 033–038 where a unit or note cites them; popol-vuh-glossary.json.
- Brasseur 1861, OCR lines 35840–36150: NIM-HA CHI NIHAIBAB, NIM-HA CHI AHAU-QUICHEEB, the closing paragraph, his French and his footnotes (Qoacul / Qoacutec, Qotzibaha, Beleheb-Gih, Batza, Quema, Qoahau, Caklacan, Comahcun, Vukub-Ah, Qocamel, the Nim Chocoh, Santa Cruz).
- Page images 0122–0124: all three whole at 35%; enlarged crops (ImageMagick, 1–3×, levels raised) of 0122 foot (the start), 0123 in eight strips (every line), 0123 `xchticar` at 3×, 0123 `quiia tac … v chinamital` at 1.6×, 0124 top, middle and the last paragraphs, 0124 `ucab` at 2.5×.
- I opened and recalled no modern translation.

### Edits
- All by script in units_src.py (17 exact replacements, each asserted unique); the pre-review file is units_src.pre1.py. groups.py, cut.json, `t` and every `mt` are untouched.
- make_units.py: `OK: 49 units, 42 paragraphs, 427 words, longest 27 (U47); paragraph starts at U1, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 40, 41, 42, 43, 44, 47`.

### Checks run
- **mt against every published mt (001–038, by script, case ignored).** No form differs from its published value(s). Where a form has several values the choice fits the sense: chi chik / chi, ca qa 'we' (U1, U16) / ka 'two' (U4, U30), cah kaj, cab kab' 'second', xe xe' 'root', vac waq (as 038 U36), ha ja. New forms (leab'al, xchtikar, Kochajuj, Kotzib'aja, Batza, Kema, chuch'ax, Kaxtilan, Kiia, Kaq'lakan, Kokosom, Komajkun, Kokamel, Koyab'akoj, B'am, Chokojib', alanel) are respelled by the letters with nothing restored. K'oakul (033's published form), K'oajaw (034) and K'oakutak (the published K' with the hand's vowel) follow 038 (5). Spanish kept (Christoual, Pedro de Robles, Santa Cruz), as 038.
- **mt against the manuscript words.** Every pinned word compared with the crops: Coacutac with a, Caꜫlacan with the ɛ-shaped tresillo, chuꜭhax / chuꜭhaxic with the g-shaped letter beside plain-ch chuchaxic, quiia with two i's, v ꜭoheic / ꜭo with the g-shaped letter, auilix, Baꜩa, Hacauiꜩ, xuꜩinic, ronohel, `D.` and `Sta.` — all as pinned. One letter differs (see Establishment, `ucab`).
- **Grammar labels.** Checked against each form: xchi future (U1, U16); x- completive (xchticar, xahauaric, xuꜩinic); -abal (leabal); chu- + ꜭha + -x passive (chuꜭhax); -enac (elenac); -ix-el (cahauixel); -al (chinamital); -ib plural (Chocohib); al + -an + -el (alanel); -inac (zachinac); r- before a vowel (r ox, r o); ordinals v ca, v cah, v vac, v vc, v vahxac, v beleh, v lahu, v hulahu. All hold.
- **l word by word.** Done for all 49; changes 1, 2, 4, 5, 7, 10, 11, 12, 13, 14, 15 below.
- **l ↔ i.** Senses and (?) agree after changes 3, 10. le carries (?) in `i` at its first mention only (038 R4); taz is marked every time (U10, U11).
- **Couplets in i.** v xe ꜫih / v xe zac (U2), mamaxel / cahauixel (U3), v mam / v cahau (U28), v leel / v tazel (U38), e v chuch ꜩih / e v cahau ꜩih (U45): all kept.
- **Remembered English.** None found; the phrasings are built from the K'iche' (the house's 'the means of seeing', 'the mothers of the word and the fathers of the word').
- **House renderings and published parts.** Ahau Q'alel, Ahau Ahtzic Vinac, Ahau Q'alel Camha (as written, against 035's Cale Camha), Nima Camha, Vchuch Camha, Nim Chocoh, Ahau Auilix, Yacolatam, Lolmet Ahau, Hacauitz, nim ha 'great house', chinamit 'clan', chinamital 'clansfolk' (035 U58), ahauarem, mamaxel / cahauixel, leel / tazel, le / taz, Castilian people, ilbal, xahauaric, Ahau Quiche, K'iche' for the people: all consistent. The 035 title lists, 037 U6–U29, 038 U15–U58, 001 U8, 012 U73, 028 U1, 029 U27 and 035 U44, U56, U58, U61–U67 are cited correctly, except one unit number (change 9).
- **Brasseur quotations.** Every French phrase and K'iche' spelling attributed to him checked against the OCR (u vukle in U8; 'la septième génération'; 'que l'on a déjà nommé'; 'Rouge-bannière'; comah 'sang'; Qocamel's camel; Coyabacoh with C; 'commandaient'; 'les mères et les pères de la parole'; 'des plus élevées'; '(faisant, avec celui de Cavek)'; '(livre)'; cumal eh; conohel; 'c'en est fait'; the village of two thousand souls a league from the ruins). All hold.
- **Establishment log in the notes.** Every log item is in its unit's note: xchticar and its doubtful supralinear (U2), the blot (U12), quiia (U27), Coacutac (U4), the plain-C Co- names (U4, U5, U30, U32, U35), Caꜫlacan and kaq (U31), chuchaxic / chuꜭhax (U12, U14, U26), Caxtilan (U14), Christoual (U14), D. and Sta. (U15, U49), the marginal 1–9 (U17), the doubled Nima Camha and the missing Nima Lolmet Yeoltux (U20, U22), Yacolatam (U25), cumal ahauab (U48), Brasseur's garbled ¶40 (U43), the line-filler (U29), byih (U1), the headings and U QIZIBAL (U1, U28, U49), the end of the column (U49).
- **Santa Cruz (U49).** Nothing invented: the town's name, Brasseur's two thousand souls and the ruins a league away are his note to this line; Santa Cruz del Quiché near the Great Building of Tohil is his note as published in 037. Attribution made exact (change 16).

### Changes (unit · field · severity · what was wrong · what was done)
1. **U1 · l · minor.** chi vi is read chic vi 'in turn' in the note, `i` and mt (chik), but `l` had "(chi)", the mark of an unrendered chi. Now "nine again there (chi) great house", as 038 U37's `l` for naual chi vi.
2. **U2 · l · style.** `l` had "(chi) people" while `i` and the note give chi vinac 'for the people'. Now "for people".
3. **U4 · i · style.** The first le of the part had no (?) in `i` (038 R4: marked at first mention). Now "the second generation (?)".
4. **U8 · l · minor.** As 1: chi cut read chic cut (mt chik). Now "again then".
5. **U9 · l · minor.** As 4.
6. **U9 · n · style.** Added that the hand runs the words together, vvcle, and that this list's v before every number supports the same division of 038's vvchal (038 change 14).
7. **U10 · l · minor.** As 1: chi vi read chic vi. Now "again there".
8. **U14 · i · minor.** "who reigned before the Castilian people" reads in English as 'earlier than the Spaniards', the opposite of the sense (chuvach 'in the presence of'; the note's 'under the Spaniards'). Now "in the presence of the Castilian people".
9. **U26 · n · minor.** "038 U48, U66": 038 has 58 units; the closing line is U58. Corrected.
10. **U27 · l · style.** `l` "Many" was unmarked while `i` and the note mark quiia as doubtful. Now "Many(?)".
11. **U28 · l · minor.** "their-grandfather, their-father" for v mam, v cahau: v- is the singular 'its / his' (the note says 'his'). Now "its-grandfather, its-father"; `i` keeps "their" for the Ahau Quiche as a group.
12. **U34 · l · minor.** `l` translated the name ("Seven Cane") while `i` keeps Vucub Ah; the house keeps genealogy names as written in `l` (row 357; 038 U41 Vucub Noh, this part's Beleheb Q'ih). Now "Vucub Ah"; the gloss stays in the note.
13. **U37 · l · minor.** As 12: "Person Bam" → "Vinac Bam".
14. **U48 · l · minor.** "there-is-not (chi) means-of-seeing": chi is read chic (note, mt chik), and the house `l` for ilbal is "seeing-instrument" (001 U8, the passage cited). Now "there-is-not now seeing-instrument".
15. **U49 · l · style.** "it-is-completed" for xuꜩinic, a completive intransitive (glossary 'it came right'; the note 'it has come right'). Now "it-came-right".
16. **U49 · n · style.** "as Brasseur notes: Santa Cruz del Quiché, near the ruins of the Great Building of Tohil (037)" mixed his note here with his note at 037. Now "Santa Cruz del Quiché, which Brasseur's note at 037 places near the ruins of the Great Building of Tohil".
17. **U47 · n · major.** The note said the third Nim Chocoh "must be" the Cavec one and gave no other reading. The hand has a stop after `vcab curi` (0124, the line after the large N), which makes a different reading likely: 'the Nim Chocoh of the Nihaib is the second; the Nim Chocoh Ahau of the Ahau Quiche, the third', with the Cavec one (038) counted first. The note now gives the stop and both readings and says the English follows the printed punctuation. `l` and `i` wait on the establisher (see Establishment).

Pass 1: 1 major / 10 minor / 6 style, in 17 changes made with 17 replacements.

### Findings refused (with the reason)
- **R1. K'oacutac in `i` (Q1).** Stands. Under 038 (5) the C / ꜭ of a certain name takes the published letter, but a sound that differs is kept by the letters (Rab'ineleb', Tujalaja; 036 R2). Coacutac differs from 034's Coacutec in a vowel the hand writes clearly, so `i` K'oacutac and mt K'oakutak.
- **R2. vc 'seven' mt uk (Q2).** Stands: as 038's vclahu uklaju; wuq would restore a missing letter.
- **R3. xchticar as a completive (Q3).** Stands, marked (?). The crop at 3× shows `ch` (and a third faint stroke) above between x and a base like `hiar` / `hicar`; nothing settles chi against ch. The note gives the future reading.
- **R4. zcaquin "(published, inferred)" (U46).** No change: the glossary entry itself is marked inferred.
- **R5. Nim Chocoh Nihaib vs 035's Nihaibab.** Kept as written; the note says so.
- **R6. `i` "Many (?) are the clansfolk" for quiia.** Stands: the doubt is on the letters (two i's), and the published quia 'many' fits; marked.
- **R7. U47 `l` / `i` rewritten now.** Refused: they must follow the pinned punctuation until it is re-pinned (Establishment).

### Rulings on the drafter's doubts
1. **The plain-C Co- names.** One rule, 038 (5) (= 038 pass 1 ruling 3): a name already published as certain gets its published K' in mt, and in `i` where a house row names it (K'oacul, K'oahau; K'oacutac with the hand's vowel, R1). A new name has no certain form, so it is respelled by the letters in mt (Kochajuj, Kotzib'aja, Kokosom, Komajkun, Kokamel, Koyab'akoj) and kept with plain C in `i`. Brasseur's Qo- and his qo 'there is' etymologies stay in the notes. As drafted.
2. **vc → uk.** As drafted (R2).
3. **xchticar.** As drafted, marked (R3).
4. **chi vi in U1 as chic vi.** Accepted (038 U37 naual chi vi; Brasseur 'aussi'); `l` brought into line (change 1).
5. **The third Nim Chocoh.** The inference is fair as an inference, but the hand's stop after `v cab curi` gives a better reading; see change 17 and Establishment.
6. **Santa Cruz.** No invention; attribution made exact (change 16).

### Establishment (for the owner / orchestrator)
- **0124, the last paragraph, l.2 (`vcab curi. nim chocoh ahau chuva-`): punctuation.** The pinned text has `Nim Chocoh cut chuvach Nihaib, v cab curi Nim Chocoh Ahau chuvach Ahau Quiche, r ox Nim Chocoh;`. The hand has a clear stop after `curi` and none after `nihaib`. This is our punctuation, not a letter slip, but Ximénez's own stop goes against it. **Recommended re-pin:** `Nim Chocoh cut chuvach Nihaib, v cab curi; Nim Chocoh Ahau chuvach Ahau Quiche, r ox Nim Chocoh; chi oxib cut ri Chocohib, huhun chi vach chinamit.` (U47 stays one unit; mt unchanged). After a re-pin:
  - U47 `l`: "Great Chocoh then before Nihaib, its-second then; Great Chocoh Lord before Ahau Quiche, its-three Great Chocoh; (chi) three then the Chocohib, each (chi) face clan."
  - U47 `i`: "The Nim Chocoh of the Nihaib, then, was the second; the Nim Chocoh Ahau of the Ahau Quiche, the third Nim Chocoh; so there were three Chocohib, one for each clan."
  - U47 `n`: say that the first is the Nim Chocoh Cavec of 038 (U51), counted before the other two as the three lines always are; the hand's stop after v cab curi; Brasseur's different reading, '(faisant, avec celui de Cavek), le troisième'.
- **0124, `Lolmet ahau ucab ahau` (U41): possible u for v.** At 2.5× the first letter of `ucab` is rounded like a u, unlike the pointed v of `vcah ahau` three lines below. It is the same value in this hand (mt u), so this is low priority; printed `v cab` as the rest of the list.
- No letter slip found otherwise. The log's doubtful readings (xchticar, quiia, the blot after chuꜭhax) are confirmed as doubtful on the crops and are reported in the notes.

### House renderings (on the drafter's candidate rows)
- The genealogy names row: `l` keeps the names as written (Vucub Ah, Vinac Bam; change 12, 13); `i` as proposed.
- The other candidate rows (leabal, Chocohib, alanel, v chuch ꜩih / v cahau ꜩih, Caxtilan vinac, Santa Cruz) stand.

## Pass 2

### What I read
- conventions.md (house renderings, toggle, Glossary); packet.md as re-pinned (the semicolon after `v cab curi` in ¶42), establish-log.md, drafter-notes.md, pass 1 above, groups.py, units_src.py (and its diff against units_src.pre2.py, the re-pin edit to U47), units.json, gloss.json, novel-forms.json; 038's review.md (pass 2); popol-vuh-glossary.json; the published 033–038 where a unit names them (the Co- names in `l` / `i`, the Q'alel, Chocoh, Lolmet, Hacauitz titles, 038's notes on corrections from the image).
- Brasseur OCR lines 36090–36150 (¶41–¶42 and his French), for the U47 note's attribution.
- I opened and recalled no modern translation.

### Re-pin sync (U47)
- U47 `l`, `i` and `n` now follow the semicolon after v cab curi (the pass 1 recommendation, applied with the re-pin): Nihaib's Nim Chocoh the second, the Ahau Quiche's the third, the Cavec one (038 U51) first and unnamed. Checked against the notes that point to U47: U23 ("the subject of U44–U47"), U42 ("comes again in U47"), U43 ("chi oxib cut in U47") and U44 (the three in the order Cavec, Nihaib, Ahau) all agree; ABOUT makes no claim about the order. Brasseur's different reading ('un deuxième Grand-Élu d'Ahau … (faisant, avec celui de Cavek), le troisième') is attributed correctly.

### Checks run
- make_units.py: `OK: 49 units, 42 paragraphs, 427 words, longest 27 (U47); paragraph starts at U1, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 40, 41, 42, 43, 44, 47`. Before this pass: units_src.pre3.py.
- **All 49 units re-read** for labels, l word by word, l↔i (senses and (?)), couplets, house renderings, names in `l` (as written, as 034's Coacutec / Coahau) and `i` (K'oacul, K'oacutac, K'oahau; new Co- names plain C, pass 1 ruling 1).
- **gloss heads = units' mt (by script):** every one of the 24 novel entries' head equals the mt of every occurrence; every `__broaden__` new reading's head is among the mt of its form. No novel key is already in the glossary; the 24 keys are exactly novel-forms.json.
- **`__broaden__` against popol-vuh-glossary.json (by script):** all 11 are the old entry whole + " · " + one new reading.
- **Known forms in a new sense:** every known form's glossary entry read against its use in the units (cute, rech, vi, ha, ca, le, cah, chic, vac, taz, cut, elenac, rahaual, chinamital, chique, tac, mi, ah 'cane' in Vucub Ah, cuch, chuch / cahau in v chuch ꜩih, vach, cumal, rumal, xuꜩinic, camha, lolmet, chocoh, yacolatam …). None lacks a broadening beyond the 11 given (see P2-R2).

### Changes (unit/key · field · severity · what · done)
Units
1. **U47 · n · style.** The note said "the stop was missing from the first pinned text and is added from the image; LOG", pipeline wording and a capitalised LOG. Now "(the established text was corrected from the image in this firing, as 038's reꜫalixic)", the form of 037–038's published notes.
2. **U12 · l · style.** `i` marks the reading of chuꜭhax chic "as he is called in turn (?)", `l` had "again" unmarked. Now "it-is-said again(?)".

Gloss
3. **`__broaden__` chi · minor.** The new reading was labelled "(unclear)", but the units give it plainly (U43 note "chi here sums up", `i` "so"); and "left out of the word gloss" against the house phrase. Now "chi — so, in sum; … left unrendered in the word gloss".
4. **`__broaden__` ꜭoheic · minor.** The new reading carried (?) on 'standing', which the units do not mark (U46: the (?) is on nim 'great'; the note gives 'their place, their standing' plainly); "being taken as rank" was unclear. Now "k'oje'ik — standing, place; being, of a person's rank (…)". Old part unchanged (verified).

Pass 2: units 0 major / 0 minor / 2 style; gloss 0 major / 2 minor / 0 style.

### Findings refused (with the reason)
- **P2-R1. U21 `l` "Its-mother Camha" against 035 U64 "His-mother Camha".** No change: v- is 'its' in this part's `l` throughout (pass 1 change 11), and the title is a fixed name; `i` is the house Vchuch Camha in both.
- **P2-R2. No broadening for yacolatam (alone, as a great-house title), camha (in Ahau Ꜫalel Camha), lolmet (in Lolmet Ahau).** Same sense (a title kept, not explained); the existing entries say so and name parts of the titles as examples, not as the only uses.
- **P2-R3. U16 `l` "behind" unmarked while `i` has "after (?)".** No change: `l` gives the literal relational noun, which is certain; the doubt is on the English sense, and the gloss (chirih broadening) marks it so.
- **P2-R4. U47 "the first, not named here, is the Nim Chocoh Cavec".** Stands as an inference from U44's three and 038 U51; the note says the text does not name it.
- **P2-R5. gloss xchticar does not explain the ch.** No change: the entry says the ch is written above the line and gives the other reading; nothing more is known.

### House rendering rows (final, for conventions.md)
| leabal (039) | its-generations(?) | the line of generations (?) (mt leab'al; le + -abal) | — |
| Chocohib (039) | Chocohib | the Chocohib (plural of Chocoh; mt Chokojib') | the Elect, Grands-Élus |
| alanel (039) | bearers(?) | the bearers (?) (mt alanel; al + -an + -el, the root of Alom; Brasseur's 'commandaient' in the note only) | commanders |
| v chuch ꜩih, v cahau ꜩih (039) | its-mother word, its-father word | the mothers of the word and the fathers of the word | — |
| the Nihaibab and Ahau Quiche genealogy names (039) | names kept as written (Coacul, Coacutac, Coahau, Vucub Ah, Vinac Bam …) | Cochahuh, Cotzibaha, Beleheb Q'ih, Batza, Quema, Caq'lacan, Cocozom, Comahcun, Vucub Ah, Cocamel, Coyabacoh, Vinac Bam; K'oacul, K'oacutac, K'oahau (published K', the hand's vowel); Don Christoual, Don Pedro de Robles (mt by the letters, K'oakul, K'oakutak, K'oajaw as published; Beleheb Q'ih 'Nine Sun' and Vucub Ah 'Seven Cane' glossed once in the notes; Brasseur's etymologies in the notes only) | translating, Qo- forms |
| Caxtilan vinac (039; 038 Castillan) | Castilian people | the Castilian people (mt Kaxtilan winaq) | Spaniards in `i` |
| Santa Cruz (039) | Santa Cruz | Santa Cruz (Spanish kept; the K'iche' town, Brasseur's note) | Holy Cross in `i` |
