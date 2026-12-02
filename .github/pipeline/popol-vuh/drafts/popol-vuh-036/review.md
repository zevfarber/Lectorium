# popol-vuh-036: review

## Pass 1

I read all of conventions.md, including the house renderings table and "The modern-letters toggle". I also read:
- the Run 3 RUNBOOK §2 "Reviewer" and the work's runbook.md (ACTION draft, Reviewer);
- packet.md (the pinned text and the establishment log), drafter-notes.md, cut.py, groups.py, units_src.py, make_units.py and units.json (49 units);
- 035's and 034's review.md, whose rulings bind.

For consistency I used the published 001–035 and popol-vuh-glossary.json. I read Brasseur 1861 (OCR lines 34040–34800: book 4, chapter 9 whole and chapter 10 to the end of Quicab's charge, the K'iche', the French and the footnotes) to check meaning and every quotation of him. I cropped and enlarged the page images with ImageMagick at these places:
- 0115 l.8 (Mahabi ta la);
- 0115 l.13 (huquizic);
- 0115 ¶10 opening (E Ꜫaꜫ Quicab, vvac/le);
- 0115 foot (Quiꜫab);
- 0116 l.1–2 (Quicab, cucan);
- 0116 ¶14 (xzcaquin, xcatatahic, chi icah);
- 0116 ¶16–17 (xquiiba, xecha, ta ꜭhux oc, xeꜭha);
- the foot of 0116 (nu ca camizah, xꜭha, ruꜭ Ꜫalel Aꜩih Vinac).

I opened and recalled no modern translation.

I made every edit in units_src.py by script, with exact substring replacements, each asserted unique (8 replacements). I regenerated units.json with make_units.py, which printed
`OK: 49 units, 18 paragraphs, 762 words, longest 35 (U49); paragraph starts at U1, 4, 8, 10, 12, 14, 18, 21, 24, 26, 28, 31, 35, 39, 41, 44, 46, 48`.
I did not touch cut.json, so `t` still comes only from it. groups.py is unchanged:
- every unit is a sentence, or a `;` join that keeps a couplet whole;
- no unit straddles a paragraph;
- the drafter's separate units are defensible: U2/U3, U12/U13, the four huvuc lines U14–U17, and U46/U47 at Ximénez's `;`.

No mt entry changed.

### Checks run
- **mt against the published parts (by script, 001–035, case ignored).** No form differs from every published value. Where a form has several published values, the choice fits the sense in each place:
  - ca: ka for the ongoing particle, qa for 'our' (U46, U48);
  - chi: chik before cut, chi elsewhere, chi' 'mouth' (U37);
  - cah / xcah: qaj 'go down' (U12, U14, U34), kaj 'sky' (U14);
  - oc: oq for direction, ok 'enter' (U35);
  - xcam xkam 'die' (U41), xucam xuk'am 'take' (U34, U42);
  - also caꜩ katz, chac chaq' (house 029), quetal ketal, calaxic kalaxik, que ke, cu k'u.
- **New forms, by hand against the letter rule.** These restorations rest on certain words or on the house: K'iq'ab', Q'ukumatz, xuk'am, ruk' / iwuk', k'oje'ik, the k'ajol family, rachijilal / qachijilal, chi', che'. The tresillo forms respell what the hand has (xq'aq'arik, q'alem, xtoq'e, Miq'ina, E Q'aq', Q'alel). The q for plain c/qu in Kaoqeb', Saqab'aja and Saqulewab' follows the published practice for names (Chuweq 007, Petoq 021, Kaweq 031, Saqik 035; see Q4). Everything else is by the letters (the drafter's list holds).
- **House renderings.** These match: ꜫaꜫal tepeual; zivan tinamit; chuti amac, nima amac; amac 'nations'; naual; Cabauil; al, ꜭahol; caꜩ qui chac (029); Ahpop, Ahpop Camha; retal; ahlabal 'warriors'; coxtun 'wall'; chacatah- 'brought low'; huvinac cahib; nimha; Cucumaꜩ → Q'ucumatz; Ꜫaꜫchequeleb → the Cacchiqueleb; Ztayul as written; Ꜫalel → the Q'alel; cahle (035).
- **K'iche' for the people.** No `l` or `i`, and no English gloss in a note, has "Quiche" (checked by script).
- **Couplets in `i`.** All are kept as couplets:
  - xꜫaꜫaric / xtepeuaric (U2), xchunaxic / xzahcabix (U3), xvinaquiric twice (U5);
  - the three negations (U8), xmolomox twice (U9), quiꜩih … quiꜩih (U10);
  - nimatalic / xouatal and ahzivan / ahtinamit (U11);
  - the huvuc lines (U14–U17), v ticaric / v nimaric (U20), cahouic / xpaxinic (U28);
  - xcahic / xpaxic (U32), xuleic / xpacaic (U33), loꜩic / cacquic (U35), mahabi twice (U36), mahabi / ma pu habi (U41);
  - rih zivan / rih tinamit (U43), ꜩalam / coxtun (U46), coyoual / cachihilal (U47).

  U46 lost its simile (change 3).
- **Remembered English.** Nothing in `i` reads as a remembered rendering. The marked phrases are built from the K'iche' or from Brasseur's French, and the notes say which.
- **Grammar labels.** I checked every label in the notes against its form: -ar-ic 'become', -ax- / -ix / -ox passives, -ou- agent focus, -un / -n, -bal / -ibal, -il / -al abstracts, -inac, -le, ergative r- / v- / qui- / c- against absolutive xe-, and ch- + u-. All hold. The note on xrixouah (U31) argues rightly from r- against Brasseur's subject.
- **Establishment log.** Every item is in its unit's note, at the units the drafter lists:
  - start (U1) and end (U49);
  - the indents (U26, U44);
  - README 5b (U1);
  - the underlines (U3), the struck chic (U24), voole (U25), the darker marks (U37, U38) and the supralinear ca (U49);
  - the letters chosen against Brasseur;
  - every doubtful reading.

  The README 5b note (U1) opens in the house formula ("The manuscript has xuxuxic, a misprint for xuxic, corrected here").
- **Brasseur quotations.** I checked every one against the OCR by script, then by eye for the hits that broke on apostrophes. The OCR's '11 conquit' and 'H amena' are OCR noise for Il, and the 'Il' before 'resta d'eux' is lost in the OCR. One quotation was wrong (change 4). Every K'iche' spelling attributed to him also holds: qu'eleg, chag, log, u gih, ribu taic, u tiqaric, huqueic, r'ole, x-toge, pagaic, c'u qam, lotzic, eakquie, qui gih, Xa-cha, gozin, gatatahic, ikah, tagah, gatey, x-quiba, lagabey, lagabeh, Ahtzic-Vinak. So do his footnotes as summarised (Utatlan's plateaus, the ravine folk and Alvarado, Cotuha II, chi cah, Xibalba / Palenque, the metamorphoses, E-Gag-Quicab and Ximénez's slip, Iximche, the place notes, Colche / Petatayub, the Mam language, William the Conqueror, the Galel and the Ahtzic-Vinak).
- **Cross-references.** I checked these by script against the published parts:
  - alal (008), xcah qui chun, qui zahcab (035 U2), 035 U6 ("not yet the twenty-four great houses"), co (002);
  - mana … tah (017 U60), mana ipu (017), xcupix (005), bochiyh (008), xmolomanic (024), loꜫ (033), xule (022), pacalic (007), xe cac chi chab (033 U21), camizai (033 U7);
  - remanic (001), quiquel (003), quic (009), xibin (014), paxin (028, 029), paxih (026), yocotah (035), vcutbal (020, 029), xare (020), Roo (011);
  - hutac (034), vacaquib (012), cot (029, 031), cumaꜩil (035), chacan (005, 014), nacah (024, 025), choi (033), icah (015), ico (027, 034), cachihilal (030), xe naohin (032), varanel (018), lacaben (030), vvachinel (024, 034), ꜩalam (028), xibih (007), ivuꜭ (017, 031), xe pixabax (031), la (003);
  - zachel (025), elah (022 xelah, elahoc; 033), xibinic (028), xoc chi munil (035), xzcaquin (029), xꜩacat (033), ꜭaholanic (003), huchob (034), cachob (035), xquiaric (025), ralaxic (028), Cotuha (035), tacah (001, 024).

  All hold.

### Changes (unit · field · severity · what was wrong · what was done)

1. **U22 · n · minor.** The note said "MS mahabi tala", following the log. On 0115 l.8 (enlarged 3.5×) the hand writes `mahabi atala`: there is a clear a before `tala`, which Brasseur prints as ma-habia ta-la. The note now says what the hand has, and that the a is not printed here and its sense is not clear. `t` is unchanged; see "For the owner / orchestrator".
2. **U26 · l, i, n · minor (drafter's Q2).** `i` "Q'aq' Quicab" made a name that appears neither in the manuscript (E Ꜫaꜫ Quicab) nor in Brasseur (E-Gag-Quicab). `l` "They Fire(?) Quicab" put a grammatical guess into the name. The house keeps names as written where the form differs (Coaviquib, 034 R1; Cale Camha, 035 R9; Aꜩih Vinac, this part). Now:
   - `l` reads "E Fire Quicab";
   - `i` reads "E Q'aq' Quicab was the name of the one lord";
   - the note keeps the name as written, as one name (Brasseur's), says E is not understood, and keeps the drafter's plural reading as a possibility.
3. **U46 · i · minor.** Queheri … quehe pu … quehe naipuch 'like … so also … so likewise' (`l` "Like our-entrenchment(?), thus also …"; Brasseur 'comme nos retranchements et comme nos tribus') was flattened to "These shall be our entrenchments (?), these our clans …", which loses the comparison: the clans are to be as entrenchments and walls. Now "“As our entrenchments (?), so shall our clans be, and so likewise our palisades (?) and our walls;".
4. **U47 · n · style.** Brasseur was quoted 'pour y combattre ses ennemis'. He prints 'au poste signalé à chacun pour sa tribu et y combattre ses ennemis', and the 'pour' belongs to 'pour sa tribu'. Now quoted as printed.
5. **about · minor.** The about put the cut mountain "near Colche, on the coast". 'The coast' is Brasseur's (U39's note), and the text and U39's `i` have chuvach Colche … pa tacah 'before Colche … on the plain'. Now "before Colche, on the plain".
6. **about · style.** The about quoted "our walls and our valour", a phrase found in no unit (U46 has "our palisades (?) and our walls", U47 "our fury (?) and our valour"). It is now unquoted: "to be their walls and their valour".

### Findings refused (with the reason)
- **R1. mt K'iq'ab' for plain-c Quicab (drafter's Q1).** Stands. The name of the conquering lord is certain, and the hand itself has the tresillo once (Quiꜫab, U31; enlarged, the same ɛ as Ꜫaꜫchequeleb two lines below). The house restores the certain name for plain-c Cucumaꜩ (Q'ukumatz) and Cumarcaah (Q'umarkaaj, 035 R7). The toggle should not spell one man two ways.
- **R2. Aꜩih Vinac → the Ahtzic Vinac in `i` (drafter's Q3).** Refused. Two letters differ from 035's Ahꜩic Vinac, so this is not one clear misprint, and the house keeps such forms as written (034 R1, 035 R9). The image (foot of 0116) shows a-ꜩ-i-h, as established. mt Atzij Winaq is by the letters, with only the certain winaq restored.
- **R3. Kaoqeb', Saqab'aja → Kaokeb', Sakab'aja (drafter's Q4).** Refused. Published names take q for plain c/qu by Brasseur's k where nothing glottal is supplied (Chuweq 007, Petoq 021, Kaweq 031, Saqik / Saqikib' 035). Tzolojche stays without the glottal: the 'elder tree' is Brasseur's etymology, not a certain word.
- **R4. xquiiba → README 5b xqui tiquiba (drafter's Q5).** Refused. Enlarged, 0116 shows `taxquiiba` with a stroke over `ba` but no ti ligature, so the letters do not give tiquiba. Printed as the letters stand, with the possibility in the note, as the drafter has it.
- **R5. ca huyubal: ka, unrendered (drafter's Q6).** No change. qa 'our' is a guess, said so in the note and marked in `l` and `i`. The narrator speaks as a K'iche' elsewhere, and Brasseur's French gives no help either way.
- **R6. ꜭhux oc: mt chux (drafter's Q7).** Refused. The hand has the g-shaped cuatrillo + h (enlarged, the same shape as xeꜭha in the same line). The toggle respells the letters it has. 035's chaoh / ꜭhaohil ruling is the same: the toggle follows the hand both ways. The note names the published chuxoc.
- **R7. Place names in `i` (drafter's Q8 list, not a numbered question).** No change. They are kept with the colonial letters respelled (Miq'ina, Tzac, Tzolohche), as names are throughout. Brasseur's identifications are in the notes, marked as his.
- **R8. Departures 1–6.** All stand:
  - chelah (U38): Brasseur's own ch'elah is ch- + elah, and the published elah is intransitive 'humble oneself'; marked;
  - xrixouah (U31): r- is singular, so Quicab is the one who hates, not the towns; marked;
  - U11 v ꜫih ralaxic 'the day of birth': both words have published senses, Brasseur's 'renommée' is in the note, and the verbs are marked;
  - tacah 'plain' (U39): the published word, with Brasseur's 'côte' in the note;
  - U36 'no more day, no more birth': the words kept, Brasseur in the note;
  - quiric kirik (U7): by the letters, as the published xkiarik.
- **R9. U16 huvuc chi naipuch: chik, as the parallel huvuc chi cut (U15).** Refused. chi is read chik before cut because the c is shared with cut. Before naipuch there is no shared c, and the published chi naipuch is chi (035).
- **R10. U4 xnimarizan "-n, the ending of a verb whose object is not marked" while Quiche follows.** No change. An unmarked object after an -n verb is the published pattern, and the sense is marked as inferred.
- **R11. U34 cucan → cucam (README 5b).** Refused. Enlarged, 0116 l.2 has `cucan` with the same final n as `vpatan` beside it. The log's caution stands.
- **R12. U39 chi icah → chi ꜫah.** Refused. Enlarged, the hand has `chiicah` with two plain i, as established.

### Rulings on the drafter's questions
1. **K'iq'ab' for Quicab / Quiꜫab.** Stands (R1).
2. **E Ꜫaꜫ Quicab.** Decided: 'E Q'aq' Quicab' in `i`, kept as written as one name (change 2).
3. **Aꜩih Vinac.** As written, 'the Atzih Vinac' (R2).
4. **Kaoqeb', Saqab'aja, Saqulewab', Tzolojche.** Stand (R3).
5. **xquiiba.** As the letters stand; not README 5b (R4).
6. **ca huyubal.** qa, marked as a guess (R5).
7. **ꜭhux oc.** ch'ux by the letters (R6).

### For the owner / orchestrator
- **Established-text slip, ¶8 (0115 l.8): `Mahabi ta la` should be `Mahabi a ta la` (or `Mahabia ta la`).**
  - The hand writes `mahabi atala`, with a distinct a (same form as the a's of `mahabi`) before `tala`. Brasseur prints `ma-habia ta-la`.
  - The log says "MS `mahabi tala`", which drops the a.
  - Suggested re-pin: `Mahabi a ta la` (word division ours; the a joined to mahabi, as Brasseur has it, would also do).
  - On a re-pin, U22's mt gains one token (e.g. `a` → `a`, or `majab'ia`), and U22's note should drop "that a is not printed here".
  - Crop: 0115, x 880–1330, y 910–1020.
- **All the other doubtful readings I checked agree with the established text:** cucan, chi icah, xquiiba, huquizic, Quiꜫab, E Ꜫaꜫ Quicab, ta ꜭhux oc, xecha (plain ch, U45), and ruꜭ Ꜫalel Aꜩih Vinac.

Pass 1: 0 major / 4 minor / 2 style (6 changes, 8 replacements), 12 refused; one established-text slip reported (¶8 mahabi a tala).

## Pass 2

### Checks run
- **units.json, read again in full (49 units, after the re-pin).** I checked every grammar label in the notes against its form, `l` word by word against the K'iche', `l` against `i` for sense and force, and the couplets in `i` (all still couplets). Pass 1's fixes landed as described (changes 1–6: U26 E Fire Quicab / E Q'aq' Quicab, U46's simile, U47's quotation, the about). After the re-pin U22 is sound: `t` reads Mahabia ta la, mt has one token per word (Majab'ia ta la), `l` "There-was-not (ta) (la)", and the a is left unrendered and said so; but the note still told the reader about the pipeline (P1).
- **mt, by script, against every published mt (001–035, case ignored).** No form differs from every published value. Where a form has several published values, the choice fits the sense, as pass 1 found (ca ka/qa; chi chi/chik/chi'; cah kaj/qaj; xcah xqaj; oc ok/oq; xcam xkam; cochoch kochoch; cal kal; quib kib'; quetal ketal; que ke; caꜩ chac katz chaq'; vi wi; xe xe).
- **Doubt marks, `l` against `i`, by script, then by hand.** Seven units differ in the count of (?). Three needed a change (P2, P5, P6). The other four stand (R13).
- **House renderings, and K'iche' for the people.** By script, no `l` or `i` has Quiche, Gucumatz, Framer/Former, 'magic' or 'wondrous'. One note glossed naual as 'wondrous' (P4).
- **gloss.json, every entry (84 + 8 broadenings).** By script:
  - the keys are exactly novel-forms.json's, and no key is already in popol-vuh-glossary.json;
  - every new form in the part has an entry;
  - every head equals the mt the units give the token (Majab'ia differs only in case, at the start of a sentence);
  - every `__broaden__` value begins with the published entry, verbatim, followed by " · ".

  By hand, I checked each meaning against `l`, `i` and the note, each morphology label against the note, and each mark against the note's wording. Two morphology labels were wrong (G2, G3), one Brasseur spelling was garbled (G1), two marks were lighter than the units (G4), and three entries were pinned to a manuscript mark (G5). One broadening adds no new sense (G6).
- **Known forms not broadened.** I compared all 218 known forms in known-forms.json against their published entries and this part's use. All the drafter's candidates are covered:
  - xcah / cah 'go down';
  - xucam 'he took' (R-G1);
  - xcam; ꜫih 'day'; ꜫaꜫ 'fire' (inside E Ꜫaꜫ Quicab; R-G2);
  - paxin (the token here is the new Xpaxin, glossed);
  - chacan; tacah 'plain'; choi 'cut (with an axe)'; elah; naht 'far';
  - chi' 'mouth'; qui 'they'; cuch; ꜩalam 'plank (?)'; xecha;
  - vach 'face' in conohel vach (R-G3).

  These are covered as well:
  - chuxic: 'it shall be', 'became', for U15–U17 'it becomes';
  - remanic: of blood, under 'lying pooled, still';
  - rih 'edge', under 'surface, outer part';
  - chuvach 'before';
  - chirech 'for (all of it)', under 'of it';
  - chu, under 'he, it before a verb' and 'at its';
  - i, nu, mi, vve, ive, camizai, rii, ral, xbec, xcanah, huchob.

### Changes (unit/entry · field · severity · what was wrong · what was done)

Units (units_src.py, 6 exact, asserted-unique replacements). make_units.py printed `OK: 49 units, 18 paragraphs, 762 words, longest 35 (U49); paragraph starts at U1, 4, 8, 10, 12, 14, 18, 21, 24, 26, 28, 31, 35, 39, 41, 44, 46, 48`. No mt and no `t` changed.

- P1. **U22 · n · style.** The note said "The established text first left out the a; it was restored from the image and re-pinned in this firing". That is pipeline history: no published note speaks of re-pins or firings, and the reader sees only the text. Now: "the hand (0115 l.8, zoomed) runs the words as mahabi atala, with a clear a before tala."
- P2. **U37 · l · minor.** `l` had "they-were-scattered(?)" for hixtahic, where `i`, the note ("the English 'swept away' is a guess") and the gloss have 'swept away'. The two layers gave two different guesses. Now "they-were-swept-away(?)".
- P3. **U40 · n · minor (grammar label).** cavil was analysed as "v(il), the il 'see' with v- 'it'". Before a verb, v- is the ergative, the doer ('he', here ronohel vinac 'all the people', grammatically singular, as xuta in U19), not the object. A third-person object is unmarked. Now: "ca, the ongoing particle, + v- 'he', the ergative, + il 'see', 'they see it', with ronohel vinac 'all the people' as its subject and the object 'it' unmarked".
- P4. **U27 · n · style.** The note glossed rumal quiꜩih naual v ꜭoheic as "'because of their truly wondrous being'". This puts Brasseur's 'merveilleuse' into the gloss, against the house naual 'spirit power' (avoided: magic) and against `i`. Now "'because their being was truly one of spirit power'", with Brasseur still quoted after it.
- P5. **U36 · l · style.** `i` marks 'day (?)' and 'birth (?)', and the note says "the English keeps the words and marks them", but `l` had no marks. Now "there-was-not their-day(?), there-was-not their-birth(?)".
- P6. **U26 · i · style.** `l` has "their-names(?)", and the note gives a second reading ('this is what they tell'), but `i` was unmarked. Now "These now are the names (?) of the sixth (?) generation of lords".

gloss.json (edited by script; still 84 keys = novel-forms.json, loads as JSON):

- G1. **ꜫalem · morphology · minor.** It had "the tresillo in the hand (Brasseur log)". 'log' is the establishment log's word, leaked from U10's note "(log)". Brasseur prints qui galem (OCR l. 34069). Now "(Brasseur galem)".
- G2. **vachinel · morphology · minor.** It said "the vvachinel 'what shows its face' written with one v". The token is the stem: the possessive v is written apart (v vachinel chinamit), so nothing is missing. Now "the stem of vvachinel 'what shows its face', with v 'its' written apart".
- G3. **cavil · morphology · minor.** It had the same mislabel as P3 ("u- 'it'"). Now "+ u- 'he', the ergative, + il 'see', the object 'it' unmarked".
- G4. **quicab, cavizimah · mark · style.** Both said "in the sixth generation" without a mark, but vacle 'the sixth' is marked in `l`, `i` and its own entry ("(?) the sixth"), and -le as the generation count is a guess. Both now read "in the sixth (?) generation", as tepepul's "fifth (?)" already does.
- G5. **xchunaxic, xzahcabix, role · morphology · style.** Each ended with "underlined in the hand", and role also had "with voole in the margin". The underlining is a mark on one token, not part of the form, so it belongs in the note, where it is (U3, U25). It was dropped from all three. role keeps "voole in the margin of the manuscript, not taken in", because it is a variant spelling of the same count.
- G6. **__broaden__ xere · dropped · minor.** The broadening added "(?) he alone, only he". The published "xere — just so, this is how, only this" already covers 'only he' (same word, the referent is a person). The (?) belongs to huquizic, not to xere: `l` has "only-he" unmarked, and U22's note says xere 'only this' (published), here 'he alone'. As 035 G4 dropped vchuch, a change of referent is not a new sense.

### Findings refused (with the reason)
- R13. **The remaining (?) mismatches between `l` and `i`.** No change.
  - U13 rii "those(?)": the published rii is inferred; "those lords" in `i` carries no doubt about who is meant.
  - U39: `l` marks three guesses, which `i` folds into "all but cut through (?)" and "had cut it (?)".
  - U40 cavil "they-see-it(?)": Brasseur's 'tout le monde la voit' fixes the sense; the doubt is the analysis.
  - U49 camizai "killers(?)": `i` "to kill you" renders the purpose, which the published camizai 'set to kill (?)' supports.
- R14. **U28 cahouic: -ou-, agent focus, on the intransitive qaj 'go down'.** No change. The note and the gloss mark the word ("(?)", "(inferred)"). The sense 'bring down' is the transitive use that Brasseur's 'la conquête' needs, and the analysis parallels banouic (U6). The doubt is said.
- R15. **U27 `i` "through them" for are chi ('this now').** No change. are points back to Quicab and Cavizimah's deeds in the same line, so "through them" says what the note's "this is how" says.
- R16. **U6 `i` leaves naipu 'likewise' unrendered.** No change. "But it was not they who made them" carries the contrast. `l` keeps "likewise".
- R-G1. **__broaden__ xucam 'bring (tribute)' (U34; drafter's list).** Not added. `l` keeps "it-took" in both U34 and U42, and the published "he took" covers the nation taking up its tribute. The bringing is the note's explanation, not a sense.
- R-G2. **__broaden__ ꜫaꜫ for E Ꜫaꜫ Quicab.** Not added. `l` renders it "Fire", the published sense. E's broadening covers the name.
- R-G3. **__broaden__ vach 'each (face)' in conohel vach (U49).** Not added. `l` "all-of-them face": the word is still 'face', and 'each' is the phrase, as Brasseur reads it.
- R-G4. **__broaden__ tac and ꜩac.** Kept, not dropped.
  - tac: the published entry has the plural word only before a noun, and nacah tac puts it after an adjective, standing for the noun.
  - ꜩac: Chuva Ꜩac is a place name. None of the four published senses (fall, drop, a tzaq in a pair, wall) names a place.

Pass 2: units 0 major / 2 minor / 4 style (6 replacements); gloss 0 major / 4 minor / 2 style (8 entries changed, 1 broadening dropped); 8 refused. Broadenings kept: 7 of 8 (e, cumaꜩil, v, bana, ꜩac, ꜭha, tac).

## House rows

These rows are for conventions.md's house renderings table (no header row; append them after the 035 rows). They are the drafter's candidates as reviewed in both passes. Pass 1 changed the E Ꜫaꜫ Quicab row and added the queheri row. Pass 2 adds two rows: the verbs of glory and majesty, and coyoual, cachihilal.

| Quicab, Quiꜫab (036) | Quicab | Quicab (both spellings; mt K'iq'ab'; Brasseur's 'Feux des Mains' in the note only) | Quiq'ab, K'iq'ab' in `i` |
| E Ꜫaꜫ Quicab (036) | E Fire Quicab | E Q'aq' Quicab, kept as written as one name (Brasseur E-Gag-Quicab; the plural reading of e in the note) | Q'aq' Quicab |
| Cavizimah, Tepepul (036) | names kept | Cavizimah, Tepepul (mt Kawisimaj, Tepepul) | — |
| huvuc (036) | one-seven(?) | every seven days (?) | — |
| cahle, role, vacle; hutacle (035, 036) | its-fourth(?), its-fifth(?), its-sixth(?); each-generation(?) | the fourth (?), fifth (?), sixth (?) generation; every generation (?) (mt kajle, role, waqle, jutaqle) | reign |
| ahzivan, ahtinamit (036) | ravine-dwellers, citadel-dwellers | the people of the ravines, the people of the citadel | vassals |
| cumaꜩil, cotal, balamil (036) | serpent-ness, eagle-ness, jaguar-ness | the nature of a serpent, of an eagle, of a jaguar | — |
| varanel, ilol ahlabal (018, 036) | watchers, seers warmonger | the watchers, those who watched for the warriors | sentinels |
| vaban (036) | post(?) | posts (?) (mt wab'an) | — |
| lacabei, lacabeh (030 lacaben, 036) | to-occupy(?) | occupy (?) | colonise |
| queheri … quehe pu … (ca quehoh, ca ꜩalam) (036) | like … thus also … | as our entrenchments (?), so … our palisades (?) and our walls | castles |
| Aꜩih Vinac (036; 035 Ahꜩic Vinac) | Atzih Person | the Atzih Vinac, as written (mt Atzij Winaq) | — |
| the places of ¶11 (036) | names kept | Chuuila, Pamaca, Zacabaha, Zaculeuab, Chuvi Miq'ina, Xelahu, Chuva Tzac, Tzolohche, Colche, Petatayub (mt Kaoqeb', Saqab'aja, Saqulewab' with q by Brasseur's k; Brasseur's identifications in the notes only) | Chichicastenango, Quetzaltenango, Momostenango in `i` |
| xꜫaꜫaric, xtepeuaric; xe ꜫaꜫaric, xe tepeuar (036) | it-became-glorious, it-became-majestic | grew glorious and grew majestic (mt xq'aq'arik, xtepewarik, q'aq'arik, tepewar; the verbs of house ꜫaꜫal tepeual) | — |
| coyoual, cachihilal (036) | our-fury(?), our-valour | our fury (?) and our valour (mt qoyowal, qachijilal; Brasseur's 'force' in the note only) | strength, might |
