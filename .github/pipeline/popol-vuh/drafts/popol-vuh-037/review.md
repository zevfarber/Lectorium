# popol-vuh-037: review

## Pass 1

### What I read
- conventions.md in full, including the house renderings table and "The modern-letters toggle"; runbook.md (ACTION draft, Reviewer); ../run3/RUNBOOK.md §2 "Reviewer".
- packet.md (the pinned text and the establishment log), drafter-notes.md, cut.py, groups.py, units_src.py, make_units.py and units.json (47 units).
- 036's and 035's review.md, and the QUESTIONS.md entries for 033–037. Their rulings bind.
- For consistency: the published 001–036 and popol-vuh-glossary.json.
- Brasseur 1861, OCR lines 34700–35300: book 4, the end of chapter 10, chapter 11 to the prayer, the close of the prayer, the K'iche', the French and the footnotes.
- Crops of the page images (ImageMagick, 0.6–3×):
  - 0116 foot;
  - 0117 ll.1–33 (ꜭhahal ×3, v mam v cahau, ruꜭ, catei, the place litany, varal / varai, xetaconic, xetacouic, Xbena, ahꜩi vina, xecanab, xevx);
  - 0118 ll.20–34 (coxtum, xuꜭhapo, v xenabic, chirih puch ca-/lel);
  - 0119 ll.1–34 (qui cuc, xcuzan, the doubled line, ꜭhaoh, cutibal, locbal, nahtic, beleh vinac, vclahuh, mahabi va).

I opened and recalled no modern translation.

### Edits
- I made every edit in units_src.py by script: exact substring replacements, each asserted unique (17 replacements). The pre-review file is kept in the session scratchpad.
- make_units.py printed `OK: 47 units, 18 paragraphs, 841 words, longest 30 (U7); paragraph starts at U1, 4, 7, 9, 13, 17, 20, 21, 25, 28, 30, 32, 34, 36, 38, 41, 43, 45`.
- No `mt` changed (checked by script against the pre-review file). No `t` changed. cut.json and groups.py are untouched.

### Checks run
- **mt against the published parts (by script, 001–036, case ignored).** Only two forms differ from every published value, and both were done on purpose:
  - camic k'amik (U18): the 'taking' sense, as the published vcamic uk'amik of 015, 025, 027 and 030;
  - ꜩac tz'aq (U29, U30, U36): see R1.

  Where a form has more than one published value, the choice fits the sense: chi chi / chik / chi'; chi vi chik (as 011, 012, 017, 018, 035); ca ka / qa; cam kam beside caam k'a'm; xcam xk'am; choc chok 'enter' / choq' 'weep' (as 033); que ke.
- **Restorations, by hand against the letter rule.** These rest on certain words or on the house:
  - K'iq'ab', Q'ukumatz, Q'alel (for plain-c Calel, R2), K'iche', k'u'x, k'ajol, chi', k'a'm, k'atoj, roq'ej, choq', winaq, tz'ononik / tz'onob'al, taq'ajal (published);
  - Saqiya (q by Brasseur's k, as 036 R3).

  Everything else is by the letters, as the drafter lists it.
- **House renderings.** These match:
  - chuꜭhaxic; ahlabal 'warriors'; cal qui ꜭahol; mamaxel / cahauixel (v mam v cahau);
  - naual and e naual (tac) vinac; Ahpop, Ahpop Camha, Ꜫalel, Ahꜩic Vinac; Ꜫalel Ahau, Ꜫalel Zaquic, Nim Chocoh (035);
  - teleche / canab (035); xcobic; quehoh, ꜩalam, coxtun / coxtum; vaban; catei (036 U43); amac 'nations'; tinamit 'citadel'; cabauil;
  - Tohil, Auilix, Hacauiꜩ; Cucumaꜩ → Q'ucumatz; meuahic; catoh 'offering'; catonic 'burning (?)'; ꜩucun, coon; retal; ahauarem; Popo Vuh → the Popol Vuh;
  - xꜫec, zaquiric (004); roqueh qui ꜭux, qui pam (028–029).

  No `l` or `i` has "Quiche" for the people, Gucumatz, 'magic' or 'king'.
- **Couplets in `i`.** All are kept:
  - v chi ꜭha / v chi caam (U1, U10, U24), the guards (U2), canab / teleche (U9, U10, U12), qui chi / qui ꜭuxlal (U12);
  - chuvi qui tem / chuvi qui chacat (U23), ilol / taol (U24), locbal … locbal (U36), xe mevahic / xe cahbic (U37), que cahbic / que catonic (U38, U39), chuvach Tohil / chuvach qui cabauil (U39);
  - the three fruits (U40), the three nouns of action (U44), qui ꜭux / qui pam (U45), v zac / v ꜭazlem (U46).
- **Grammar labels.** I checked every one against its form:
  - antipassive -on (taconic, chaponic, ꜫihilonic); agent focus -ou- (tacouic);
  - passive -ax- / -ox (quetaxic, xꜫihiloxic); -ibal / -bal (mevahibal, cutibal, locbal, ꜩonobal); agent -ol (taol); -ic nouns;
  - x- with no doer prefix, passive in sense (xcuch, xcam); ergative u- / r- / qui- / k- before a vowel; ch- + u- (chuꜫihila); ch- + oc (choc, as 015 and 033); xchi future (xchuxic, xchi ca byih).

  All hold, except the varan wording in U7 (change 5).
- **Brasseur quotations.** I checked every French quotation and every K'iche' spelling attributed to him against the OCR. All hold except three: U3's parenthesis, the place of his "très difficile" note (U14), and the prayer's close in U38, which was given in manuscript spelling as "his text". The summaries of his footnotes hold, except U30's San Andrés and Fuentes (changes 8, 9). The footnotes summarised are Uvila, Cabrakan, Chabicak, Xoyabah, Ziyaha, the Galel / Ahtzic-Vinak, Quema, Achak-Iboy, the revolt and Panetak, the Tamub / Ilocab, Chulimal, the four chiefs, the three palaces, Tzutuha / Cahbaha, the stone, the Popol Vuh, va, and chahih quib.
- **Establishment log.** Every item is in its unit's note, at the units the drafter lists:
  - start and end, the folios, the three indents;
  - the README 5b corrections, both opening in the house formula "The manuscript has …, a misprint for …, corrected here" (U9, U33);
  - the blot, the stray stroke and the two later crosses;
  - every letter decided against Brasseur, every doubtful reading, and the speech.

  Three of the log's line numbers were carried into notes and are wrong on the image (change 11).
- **(?) between `l` and `i`, by script.**
  - U38 and U39 had 'burned copal' unmarked where `l` and the house mark catonic (change 10).
  - The others stand (R7): where `l` has a certain word and `i` marks only its sense, as chap 'take' → 'taken (?)' into office, and the U3 / U17 / U18 senses.

### Changes (unit · field · severity · what was wrong · what was done)

1. **about · style.** "they found no new people" reads as 'find'. Now "no new people dawns there and no new god is raised", as U3.
2. **U2 · n · style.** "Three lines, each 'only guards of …'" was wrong, because the third (ꜭhahal labal puch) has no xa. Now "Three lines of guards, the first two with xa 'only'".
3. **U3 · n · style.** The note closed Brasseur's parenthesis, "(de celui de la mère-patrie)", where his runs on ("… n'ayant pensé alors"). Now "(de celui de la mère-patrie …)".
4. **U6 · n · minor.** The note said "varal … is what the established text has". The hand (0117 c. l.14, zoomed 3×) writes `vara` + a short i-like stroke, with a separate darker stroke above it, so the reading is doubtful (Brasseur varay). The log does not mention it, and the note did not say so. The note now says what the hand shows and that varai is possible. See "For the orchestrator".
5. **U7 · i · minor; n · style.**
   - `i` read "they kept watch on (?) the warriors". The note and the house row (varanel, ilol ahlabal 'those who watched for the warriors', 018, 036) make the warriors what is watched for, and 'on' says the lords watched their own men. Now "kept watch for (?)".
   - The note said "varan is the root of varanel …, with the same kind of ending", which is self-contradictory. Now "xe varan 'they kept watch' is new as a verb, the varan of varanel 'watchers' (house) with xe 'they', no object marked".
6. **U14 · n · style.** Brasseur's note that the verse is very hard and that Ximénez passes over it is set at "Quant aux galels, leur noblesse sera" (U16), not here. The note now says where it sits (as 035 change 2).
7. **U29 · n · minor.** "ꜩac is new in this sense, 'building', not the published ꜩac 'fall'" was false. 015 U40 (chu catanah ꜩac) and 028 (chi ꜩac va) publish ꜩac 'wall, building', inferred and toggled tzaq, and the glossary has the sense. Now: "the ꜩac 'wall, building' of 015 and 028, there inferred and respelled tzaq …; here the sense is certain, since the gods' houses are named by it". This is the ground for tz'aq (R1).
8. **U30 · n · minor.** "places it near San Andrés (his)" misreports Brasseur. He puts Cahbaha in the land of the Agaab near the Lacandon river, and only allows that it may be the old town that San Andrés Zakcabaha replaced. Now said so.
9. **U30 · n · style.** "his note cites Fuentes" → "his note cites Juarros, after Fuentes" (his "Juarros, d'après Fuentes").
10. **U38 · n · minor; U38, U39 · i · style.**
    - The prayer's close was quoted as "que mevahic chupan ri beleh vinac, oxlahu vinac … (Brasseur's text)": Brasseur's text in manuscript spelling, and cut short. 038 is not established, so only Brasseur has these words. They are now quoted as he prints them: que meuahic chupan ri beleh vinak, oxlahu vinak, vuklahu vinak puch. The note now also says that chupan 'within' suits a span of time, and that his French there still says 'les neuf hommes, les treize hommes et les dix-sept hommes'.
    - `i` 'burned copal' is now 'burned copal (?)' in both units, as `l` "they-burn(?)" and the house catonic 'their burning (?)'.
11. **U9, U27, U41 · n · minor (line references).** Three line numbers taken from the log do not match the image. Counted on the crops from line 1 of each page (the log's own top-of-page numbers agree with mine: 0117 l.2, l.5, c. l.11; 0119 l.4, ll.6–7):
    - ahꜩi vina is on 0117 c. l.29, not c. l.21;
    - chirih puch ca-/lel is on 0118 c. ll.32–33, not l.20;
    - the second cross is on 0119 c. l.26, not c. l.19.

    All three are corrected.

### Findings refused (with the reason)
- **R1. ꜩac mt tz'aq (drafter's departure 1, Q2): stands.**
  - The sense 'building' is certain here: Nimac Ꜩac Tohil, the houses named for their gods, Brasseur's 'édifice'.
  - tz'aq 'wall, building' is a certain word (the root of Ꜯacol).
  - The toggle rule supplies the glottal only where the word is certain. That is why 015 and 028, where the sense was inferred, kept tzaq by the letters, and why this part may restore it.

  The house row should name 015 and 028 (below).
- **R2. Calel mt Q'alel, `i` 'the Q'alel' (departure 2, Q4): stands.**
  - Enlarged, 0118 c. ll.32–33 has plain `ca-/lel`, inside the four-title formula Ahpop, Ahpop Camha, Ꜫalel, Ahꜩic Vinac that the part repeats five times. So the title is certain.
  - The house restores the certain name for plain-c Cucumaꜩ and Quicab (036 R1).
  - 035 R9 kept Cale Camha as written only because that title is a different compound standing beside Ꜫalel in the same line.

  It is printed as written; the note says so.
- **R3. ꜭhahal ×3, xuꜭhapo, ꜭhaoh by the letters (departure 5, Q1): stands.** Enlarged, the hand has the g-shaped cuatrillo + h in all five places (0117 ll.3–5; 0118 c. l.27; 0119 c. l.11). 036 R6 (ꜭhux ch'ux) and 035 R8 (ch'aojil only where the hand has the cuatrillo) bind: the toggle respells the letters it has. Each note names the plain-ch word.
- **R4. vinac as a score of days (departure 4, Q3): stands, as a marked guess.**
  - The count of twenties is the normal sense of numeral + vinac (house huvinac cahib), and the prayer's close puts the counts after chupan 'within'.
  - oxlahu vinac, 260, is also the length of the ritual count of days. I note this here only; it is not in the units.
  - Brasseur's 'men' is in the note, and the doubt is marked in `i`.

  The drafter of 038 must keep the same reading in the prayer's close.
- **R5. Xe taconic, xe varan active (departure 3, Q5): stands.**
  - -on is the antipassive throughout the published parts (018 xe tacon 'they sent'). A passive would be -ax / -atah.
  - U8's -ou- agent focus (xe tacouic 'who did the sending') names the lords as the senders.
  - Brasseur's passives are in the note.

  Only the preposition in `i` changed (change 5).
- **R6. U10 chi vi → chik.** No change. Published 011, 012, 017, 018 and 035 read chi vi as chic vi with the c not written (toggle chik). 036 R9 concerns chi naipuch, not chi vi.
- **R7. (?) only in `i` in U3, U6, U7, U17–U21.** No change. `l` gives the certain word (chap 'take', zaquir 'dawn'); `i` marks the guessed sense (taken into office, a people's dawning). This is the pattern 036 R13 accepted.
- **R8. 0117 `xocanab`, `xovx` read as xe canab, xe vx.** No change. The second letter is closed and o-like on the image, but Ximénez's e closes often, xo- is no form here, and Brasseur has x-e canab, x-e ux. Not a slip.
- **R9. U41 joins two sentences across Ximénez's full stop.** No change. "Are mahabi va chi qui veeh" gives the reason for the counts that follow (Brasseur 'Car ils n'avaient point de pain …, soit que …'). It is one unit of sense, and no couplet is split.
- **R10. U32 `l` "they-provide, they-sustain(?)" marks only the second word.** No change. This is the house row (ca ꜩucuh, ca coon 'our provider, our sustainer (?)') and 025's ꜩucun, qui coon.
- **R11. U26 mt u xe'nab'ik.** No change while the text reads xenabic (the glottal of the certain xe', as 001's uxe'nab'al). But see the slip below: on a re-pin the mt becomes 035's xenajik.

### Rulings on the drafter's questions
1. **ꜭhahal, xuꜭhapo, ꜭhaoh.** By the letters: ch'ajal, xuch'apo, ch'aoj (R3).
2. **tz'aq for ꜩac.** Accepted (R1); the U29 note is corrected (change 7).
3. **U38–U41.** 'nine score days (?)', as drafted (R4); the quotation is fixed (change 10). 038 must follow it.
4. **Calel.** Q'alel in mt and `i` (R2).
5. **U7.** Active, as drafted (R5); 'kept watch for (?)' (change 5).

### For the orchestrator
- **Establishment slip, ¶9 (0118 c. l.29; U26): `v xenabic` should be `v xenahic`.**
  - Enlarged (crop 0118 x 620–1140, y 2420–2540, at 2.5×), the letter after `vxena` has the open arch and leg of the hand's h, the same h as `ahpop` later in that line and `huhun` a line above. It does not have the closed bowl of the hand's b, as in `huyub.` at the end of the line above (crop x 1080–1480, y 2330–2440, at 2.5×) or `vnabe`, `xubano` two lines up.
  - Brasseur prints u xenabic here, but u xenahic in 035. The established 035 has `v xenahic` twice, the house word xenahic 'the beginning, took root' (mt xenajik).
  - The log does not list the word, so the reading looks taken from Brasseur.

  On a re-pin, change U26 as follows:
  - mt `u xe'nab'ik` → `u xenajik`;
  - the note's first sentence → "v xenahic 'its taking root, its beginning' (house xenahic, 035; toggle u xenajik); Brasseur prints xenabic here";
  - novel-forms: xenabic is dropped, and xenahic is a known form;
  - `l` "its-rooting" and `i` "the root" can stay.
- **Doubtful, not a certain slip, ¶2 (0117 c. l.14; U6): `varal labal`.**
  - The hand writes `vara` + a short i-like stroke, then a separate darker stroke above and right of it (crop x 1050–1350, y 1225–1345, at 3×). The established text reads varal; Brasseur prints varay.
  - The darker stroke may be a later reader's mark (as the darker crosses in this part), or the top of an l.

  I put the doubt in U6's note and left `t` as pinned. A re-pin is the establisher's call.
- **Line numbers in establish-log.md** drift from about line 12 of each page: 0117 ahꜩi vina is c. l.29, 0118 Calel c. ll.32–33, 0119 locbal c. l.16 and nahtic c. l.17, the 0119 cross c. l.26. The notes are corrected; the log can stay as the record.
- **Optional, for the owner.** 015 U40 and 028's ꜩac 'wall, building' could take mt tz'aq now that the sense is certain here. Until then the toggle spells the same word tzaq there and tz'aq here; the U29 note says why.
- **House row amendment.** The drafter's candidate rows stand after pass 1, with one change. The ꜩac row should read "the building (mt tz'aq; the root of Ꜯacol; the 'wall, building' of 015, 028, there inferred and tzaq); Nimac Ꜩac Tohil glossed once 'the Great Building of Tohil'".

Pass 1: 0 major / 6 minor / 7 style. That is 11 numbered changes: changes 5 and 10 each carry one minor and one style finding, and change 11 covers three line references. They took 17 replacements. 11 findings refused. One establishment slip is reported (v xenabic → v xenahic), and one doubtful reading (varal) is reported for checking.

### Routine's action on pass 1's establishment finding
The routine's own model checked the crop of 0118 (x 620–1140, y 2420–2540, 2.5×) against `huyub.` on the line above: the letter is the open-arched h, not the closed b. The established file was corrected `v xenabic` → `v xenahic` and re-pinned (fdc8a2828919); packet.md and cut.json regenerated by script; U26 mt `u xenajik` and note rewritten (published xenahic, 035); the gloss entry `xenabic` dropped (xenahic is already in the glossary). make_units.py: OK, 47 units.

## Pass 2

### What I read
- conventions.md in full (house table, "The modern-letters toggle"); runbook.md (ACTION draft: Reviewer, Glosser); ../run3/RUNBOOK.md §2.
- packet.md as re-pinned (v xenahic), drafter-notes.md, pass 1 above with the routine's action, units_src.py, make_units.py, units.json (47 units), gloss.json (67 entries + `__broaden__`), novel-forms.json, known-forms.json.
- 035's and 036's review.md and QUESTIONS.md 033–036 (binding); the published 036 and others for the cross-references in the notes; popol-vuh-glossary.json.
- Brasseur 1861 OCR, book 4 ch. 10–11 (lines c. 34860–35240), to re-check the French quoted in U2, U9–U12, U14–U16, U24, U30, U32–U34, U38–U41, U45.
- No modern translation opened or recalled.

### A. Units — fresh read
Every unit read K'iche' → `l` word by word, `l` ↔ `i`, labels against forms, couplets, (?) carried, `mt` against the manuscript word and the published `mt`. The note cross-references were checked by script against the published parts (036 U6 banouic, U10 ꜫalem, U41 achih, U43 catei / xbec, U49 Aꜩih; 017 mana ipu; 002 ꜫihilonel; 028 roqueh; 033 choc; 005–006 ꜫinomal; 015, 028 ꜩac; 018 tacon): all hold.

Edits in units_src.py by script, three exact substring replacements, each asserted unique; make_units.py printed `OK: 47 units, 18 paragraphs, 841 words, longest 30 (U7); paragraph starts at U1, 4, 7, 9, 13, 17, 20, 21, 25, 28, 30, 32, 34, 36, 38, 41, 43, 45`. By script against the pre-pass-2 units.json: no `t`, `mt`, `l` or `i` changed; only about, U1 n, U10 n.

Changes (unit · field · severity · what was wrong · what was done):
1. **U1 · n · minor.** "caam 'vine, cord' (house)" credits 'cord' to the house; the house row (xe che, xe caam) has only 'vine', and the glossary has 'vine, creeper'. Now "caam 'vine' (house), here a cord, the cord of a sling (?)".
2. **U10 · n · minor.** Same: "caam 'cord' (house, toggle k'a'm)" → "caam 'vine' (house), taken as a cord (toggle k'a'm)".
3. **about · style.** "at Cahbaha stands another great building" dropped the doubt that U30 marks (quil na 'it is seen (?)'). Now "at Cahbaha, it seems, stands …".

Refused / left standing (with reason):
- **R1. U41 veeh 'eat' unmarked in `l`/`i`** though the glossary calls the form a guess: the sense is fixed by va 'food' in the same clause; the doubt is the form, not the meaning (as R7 of pass 1).
- **R2. U22 `l` Rahꜩalam "He-of-Palisade(?)" without r- 'its-'**, beside Rahpop "Mat-Lord": a title gloss, as 035's titles; not worth a change.
- **R3. U12 `i` "and all their captives"** (ronohel may cover both nouns): the K'iche' order puts ronohel after qui teleche; the English follows it.
- **R4. U6 `l` "here war" without (?)** while `i` has "to war (?)": pass 1's R7 pattern (certain word in `l`, guessed sense in `i`); the note states the varal / varai doubt.
- **R5. U19 `i` "there is a mountain, it has a name"**: stiff but faithful to ꜭo v bi huyub; Brasseur's 'Le nom du lieu existe' confirms the shape.
- **R6. ꜩapib 'ꜩap shut, close'** (U24, gloss): a root not published before, but the note and the entry both say "taken as", after Brasseur's 'les portes'; the toggle stays by the letters (tzapib').
- Pass 1's rulings R1–R11 and the routine's xenahic action are not reopened; U26 now matches the re-pin (mt u xenajik, note as ruled).

Units pass 2: 0 major / 2 minor / 1 style.

### B. Glossary — every entry
Scripted checks (after the edits):
- keys of gloss.json (less `__broaden__`) == novel-forms.json keys exactly: **True** (67).
- the modern form at the head of every entry equals the unit `mt` for that word (lower-cased): **all 67 match**; every new `__broaden__` segment's head form also occurs as the `mt` of that word here.
- every `__broaden__` value starts with the popol-vuh-glossary.json entry whole + " · ": **all 21 pass**; every broadened key is in known-forms.json.

Each entry was read against its unit's note for sense, labels, roots and glottals; none invents a glottal stop (only the house / certain-word restorations the notes state: tz'aq, Q'alel, roq'ej, k'amik, k'a'm).

Changes (entry · field · severity · what was wrong · what was done):
1. **varan · meaning · minor.** Said "with an ending of the same kind as taconic" (the self-contradiction pass 1 removed from U7's note: varanel is war + -an + -el, there is no -on here) and "kept watch on (?) the warriors" (pass 1 changed `i` to "for"). Rewritten: "the varan of varanel 'watchers' used as a verb, after xe 'they', no object marked (… 'they kept watch for (?) the warriors')".
2. **cahbaha · meaning · minor.** Said Brasseur put Cahbaha "near San Andrés", the misreport pass 1 corrected in U30's note. Now: the land of the Agaab near the Lacandon river, perhaps the old town whose place San Andrés Zakcabaha took (his).
3. **__broaden__ ꜩutuha · added · minor.** The entry knew only the Zaquiquib title (035); here Ꜩutuha is the name of a great building at Cahbaha (U30).
4. **__broaden__ cabracan · added · minor.** The entry knew only the giant; here Ah Cabracan is a garrison place (U5).
5. **__broaden__ hacauiꜩ, auilix · added · minor.** The entries knew only the gods; here each is also the name of the god's building (U29: "Auilix cut v bi ꜩac rochoch Auilix").
6. **__broaden__ cha · added · style.** xa ca cha pa (U14), left unrendered after Brasseur's 'quoi qu'il dût arriver', was covered by no reading of cha.
7. **__broaden__ chire · added · style.** chire naipuch cahauarem 'for their lordship too' (U46) is a preposition before a noun; the entry had 'because, for' only as a conjunction.

Refused / left standing:
- **cabaha "the Zacabaha of the Caoqueb"**: U5's note identifies Zac Cabaha with 036's Zacabaha (toggle as Saqab'aja), and 036 makes Zacabaha the Caoqueb's mountain; supported.
- **ꜩac broaden "tz'aq — building" with no (?)**: pass 1 R1 (the sense is certain here).
- **chap, xchap, calem, canab, vinac, cuc, vaban, chirih, quiar, tac, camic, cam, caam, ꜭha broadenings**: each new reading agrees with its unit's note and marks the same doubt; the camic broadening adds 'death' (noun, U34) beside 'died', justified as noun use.
- **popol** (entry pinned to the title Popol Vinac): its head sense '(?) council' covers Popol Vuh; no broadening.
- **ꜫalel, miꜫina, vachinel, ꜩalam**: same sense as their entries; no broadening.

Gloss pass 2: 0 major / 6 minor / 2 style (7 numbered changes; change 5 covers two entries). gloss.json now has 67 entries and 21 broadenings.

### Totals, pass 2
Units 0 / 2 / 1; gloss 0 / 6 / 2 (major / minor / style). Pre-pass-2 copies of units_src.py, units.json and gloss.json are in the session scratchpad.

### For conventions.md
No new house renderings beyond the drafter's candidate rows as amended by pass 1 (the ꜩac row naming 015, 028). One wording point for the v chi ꜭha, v chi caam row: caam is the house 'vine' taken as a cord; the row's `l` "its-mouth cord(?)" already marks it.
