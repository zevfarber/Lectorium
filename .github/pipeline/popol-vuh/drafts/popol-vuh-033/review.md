# popol-vuh-033: review

## Pass 1

I read all of conventions.md, including the house renderings table and "The modern-letters toggle". I also read:
- the Run 3 RUNBOOK §2 "Reviewer";
- packet.md (the pinned text and the establishment log, items 1–64 and the README 5b correction), drafter-notes.md, cut.py, groups.py, units_src.py, make_units.py and units.json (70 units);
- 032's review.md, as the model.

For consistency I used the published 001–032 and popol-vuh-glossary.json. I read Brasseur 1861 (OCR lines 32256–32800: his book 4, chapters 4 and 5, the K'iche', the French and the footnotes, plus the footnote at 32887 for Qocaib and Qo-Ahau) to check meaning and every quotation of him. I opened no page image: no letter is in dispute beyond what the log already decides, and no change here depends on a letter. I opened and recalled no modern translation. gloss.json is not in the directory yet, and I did not touch it.

I made every edit in units_src.py by script, with exact substring replacements, each asserted unique (47 replacements). I regenerated units.json with make_units.py, which printed
`OK: 70 units, 16 paragraphs, 1126 words, longest 37 (U17); paragraph starts at U1, 9, 11, 16, 24, 30, 34, 37, 39, 44, 48, 53, 59, 62, 65, 69`.
`t` comes from cut.json, which I did not touch. groups.py is unchanged, because every cut holds. Two mt entries changed (U30, U45).

### Checks run
- **mt against the published parts (by script, 001–032, case ignored).** Before review, only camac qamaq' (U48) differed from a published value; it stands (R1). After review, two more forms differ on purpose:
  - vcamic wakamik (U30): every published vcamic is 'his death' or 'its taking'; this one is 'now' (change 16).
  - choc choq' (U45): the 'weep' word, as 027's xoq' (change 21).
  Where a form has more than one published value, the drafter's choice fits the sense in each case: ca qa/ka; cu ku/k'u; caam kaam ('carry', the glossary's second sense); vi wi/wi'; xe xe'; chi chi'; cam kam/k'am; cab q'ab'; vcab ukab'; oc ok/oq.
  These follow the published values: huzu jusuk, cacan kaqan, acan aq'an 'climb', chupan chupam, chuchax(ic) chuch'ax(ik), Tocob Toq'ob' and xevꜭhaxic xeuch'axik.
- **New forms, checked by hand against the letter rule.** The drafter's restorations rest on certain words, and they stand:
  - xjaq, q'ab'arik, yoq'otajik / yoq'otajinaq, mi'alanik, k'wal, loq', muqtaj;
  - yab', juyub'al and yuyub' (consonantal i, as 032's yachwach);
  - ukajaw for g-shaped vꜭahau (the word decides, as 032's R1 xkolo), K'okaib' for plain-c Cocaib (the same name);
  - b'inam, chiwe, and tz'isb'al (R4).
  Everything else is respelled letter for letter, including the doubtful words (kukalaon, wonkoyejeik, chajkar, tzaij, kula, xkob'ik, kuun, leman, tzakonik (R6)).
- **House renderings.** These match the table: poy, aham che; chab, pocob; camizanel; coxtun (here coxtum, R10); tinamit; ahquixb, ahcahb; chacatah-; Vꜩ bala; chi be ꜫih, chi be zac; ca nabe chuch, cahau; ꜫaꜫal; vbac vvach; qui cahichal; Camacu; zaquil; amac; retal; relebal ꜫih; the four names with their mt; Hacauitz.
  ahlabal did not match the published i 'warriors' (028, 032) and l 'warmonger' (change 5).
- **Couplets in `i`.** All are kept:
  - the three passives of U4; the two "truly" clauses of U5; chi chab, chi pocob (U11);
  - banoh … ꜩih (U13); the two tacatoh clauses (U17); xe cac … xe choi (U21); xe vꜩinic, xe camizaxic (U24); mavi chab, mavi pocob (U26);
  - chi be ꜫih, chi be zac (U29); the five verbs of U31; amac, ronohel amac (U33); qui camic, qui zachic (U37); coh bec, coh ꜩalih (U45);
  - the zaquil couplet (U46); patan / ꜫih (U49); moh i zacho, moh i mezcutah (U50); ivochoch, i huiubal (U51); pixabah, bizoh (U54);
  - ca mam, ca cahau (U64); qui zachic, qui maixic (U69).
- **Remembered English.** Nothing in `i` reads as a remembered rendering. The marked phrases ('the Lord of the Deer', 'tributaries', 'the Bundle of Glory', 'swarmed thick') are built from the K'iche' or from Brasseur's French, and each note says which.
- **Establishment log.** Every item is in its unit's note, at the units the drafter lists, with two exceptions:
  - item 24, Brasseur's garbled OCR at que chaninic chi ominic (U11, change 7);
  - item 55's second g-shaped xꜭha (U54, change 23).
  The start (U1), the end with 034's first line (U70), the indents (U9, U37) and items 1–10 are all present.
  The README 5b note (U68) opens with the MS reading: "The manuscript has qui qui ꜭoheic, with qui written twice, a misprint for qui ꜭoheic, corrected here (Brasseur prints qui qoheic once)." It is in the house formula of 014–017.
- **Brasseur quotations.** I checked every one against the OCR. Two were wrong (U47, U58: changes 22, 26). Five notes called OCR garbles "his printed text" (change 3). These hold:
  - 'ainsi que des lianes'; 'calebasses'; 'ce qui allait servir à battre les nations pour eux'; 'espionnée, guettée et examinée'; 'qui se remuaient'; 'portant leurs arcs et leurs boucliers'; 'du petit nombre qu'elles voyaient';
  - 'préparés à tuer ceux de'; 'leur arrivée'; the chuy footnote (eight thousand, the xiquipilli bag of cacao); 'Ils environnèrent les remparts'; 'en poussant de grands cris, armés …, vociférant'; 'se frappant la bouche'; 'ils regardaient'; 'rangés'; 'des actes et des paroles aveugles des tribus';
  - 'qu'elles ne se lançassent à l'entrée de la ville'; 'qui s'attachaient aux yeux'; 'ramasser'; 'Où est-ce donc qu'ils ont été prendre'; 'amoncelés sans nombre ces insectes bouillonnaient'; 'enivrés'; 'sans force déjà les laissaient tomber'; 'Ils s'étendaient en tombant'; 'qu'on les tirait à (coups de) flèches'; 'maltraitait à (coups de) haches'; 'des branches de bois sec'; 'leurs femmes (même) se mirent à tuer'; 'seulement la moitié s'en retourna'; 's'enfuyant à toutes jambes';
  - 'qu'ils avaient la pensée de poursuivre'; 'Ils n'employèrent pas non plus toute la force qu'ils auraient pu'; 'passèrent sous le joug'; 's'humilièrent'; 'encore que vous soyez dignes de mort'; vacamic; pog;
  - 'lorsque (les tribus) avaient voulu les tuer'; 'ni souffrance ni agonie'; 'ils sont à deux' and 'Où est le Roi' (his footnote at the head of chapter 6); Qamacu with his note that it has no sense here; chyve; 'ô nos femmes';
  - 'notre peuple'; 'Roi des Cerfs', 'est en ordre … il s'étend au ciel' and the footnote 'Il n'en est pas question ailleurs'; 'Souvenez-vous de nous'; 'ne nous effacez pas … et ne nous oubliez point'; Ch'yv'il na; yx ila 'revoyez'; yvuq; 'votre puissance'; 'j'ai pris congé (de vous) et j'ai été rempli de tristesse';
  - 'la Majesté Enveloppée'; 'ils ne la déplièrent point'; 'l'on n'en connaissait pas la couture'; tzizbal; 'Ils ne furent pas ensevelis'; log; 'le souvenir'; 'lorsque ceux-ci reçurent (la puissance)'; tiqarinak; x-mac-vi cut with 'ne disparurent en aucune manière'; 'demeurèrent';
  - 'mais elles étaient toutes (réduites) à servir chaque jour'; 'se souvenaient'; qui Quun; 'quand on désigna et qu'on nomma ce Mystère'; xa r'etal; 'la fin et la disparition'; 'déjà bien vieux'.
- **Cross-references to earlier parts.** I checked every "(as 0NN)" in the notes against the published text by script. Twelve pointed at the wrong part (changes 2, 4, 8, 9, 11, 12, 14, 17, 18, 26, 27, and the patan "house" claim in change 15).

### Changes (unit · field · severity · what was wrong · what was done)

1. **U4 · n · minor.** "All three are new" left out that 027 U23 already has the passive of the first verb, xnicvachixic 'it was divined, set forth (?)'. Now: new as forms, with the 027 passive cited.
2. **U5 · n · minor.** zilah was called "013's 'swinging (?)'". It is published in 014 U36. Now 014.
3. **U5, U13, U18, U23, U65 · n · style.** The notes said "Brasseur's printed text has quealaon / ta but cut / … is garbled / loses it". These are readings of the OCR (log items 16 and 29 say "Brasseur OCR"), and nothing shows they are in his printed page. Now "the OCR of Brasseur's text …". In U18, "[piquaient]" is now said to be ours.
4. **U6 · n · minor.** "008's hanican": it is published in 006 U57. Now 006.
5. **U7, U10, U16 · l, i, n · minor.** ahlabal was 'warmaker' in `l` and 'the makers of war' in `i`. The part just before (032 U12–U14) and 028 U22 have `l` 'warmonger' and `i` 'warriors' for the same word, and this part's about already says 'warriors'. Now `l` 'warmonger(s)' and `i` 'the warriors', and the U7 and U16 notes gloss it 'warriors'.
6. **U8 · i · minor.** "the way they went to war (?)" added 'to war', which is not in co qui bexic 'there is their going', and Brasseur has only 'leur arrivée'. Now "And this is how they went (?), which we shall now tell."
7. **U11 · n · minor (log item 24).** Brasseur's French is now quoted exactly: 'des clameurs et des sifflements' (the note had 'clameurs et sifflements'). Log item 24 was missing and is added: the hand is clear at que chaninic chi ominic, where the OCR of Brasseur's text is garbled.
8. **U15 · n · minor.** "zib 'smoke' (as 018)": the word is published in 027 (U18–U19), not 018. Now 027.
9. **U16 · n · minor.** "cuꜩin … as 016": it is published in 006 U10 and 008 U5. Now "as 006 and 008".
10. **U17 · i · minor.** "Where did they go to catch them…" put the warriors' question in the past. The letters have the future xchi be, `l` has "shall go", and the note says so. Now "Where can they have gone to catch them, where can they have gone to gather (?) …", which keeps the future as one of wondering. The note adds that this is inferred.
11. **U17 · n · minor.** "A is short for apa 'where'" was stated as fact; the glossary calls even Aon 'where' inferred. "aon is 031's Aon": it is published in 011 U11. Now "A is taken as short for apa 'where' (a guess), and aon is 011's Aon (inferred 'where')".
12. **U20 · n · minor.** "as 017's cahic": it is published in 014 U31 (and 006). Now 014.
13. **U26 · n · style.** achihilal was called "the abstract noun of 030's cachihilal", but cachihilal is that same noun with ca- 'our'. Now "the noun of 030's cachihilal 'our valour' (ca- 'our' + achihilal), here with no possessor".
14. **U28 · n · minor.** "019's xelah … and elahoc": both are published in 022 (U43, U47). Now 022.
15. **U29, U49 · n · style.** patan was marked "(house)", but there is no house row for it. Now "(published, 004, 009)".
16. **U30 · mt, n · minor (drafter's Q3).** In v binaam vcamic the toggle gave ukamik. That is the published 'his death' (006 U33, 007 U31), so it would show a different word, in a part about death. The word meant is certain: Brasseur prints vacamic, and the formula is 028's and 029's vbinaam vacamic. mt is now wakamik, and the note says why. 032's R3 is the precedent for the toggle restoring a whole missing letter in a certain word (chi → chik, published 012).
17. **U37 · n · minor.** "xe pixabic … (030)": 030 has no pixabic. The intransitive is published in 021 U14 (ta xe pixabic). Now 021.
18. **U38 · n · minor.** "006's vyab 'his sickness'": it is 005 U4. Now 005.
19. **U39, U62 · l · minor.** In v mam vꜭahau / vcahau Caviquib, `l` had "the grandfather, the-father". That dropped the two v- 'his' prefixes that the note itself names. Now "his-grandfather his-father (of) Caviquib".
20. **U40 · i · minor; n · style.** "the forefather of the Nihaibab" added a claim the K'iche' does not make: rech Nihaibab is only 'of (the) Nihaibab'. 'Forefather' comes from Brasseur's bracketed '(pères)'. Now "…the second son of Balam Acab, of the Nihaibab." The note's "the second great K'iche' lineage" was unattributed. It is Brasseur's footnote, so the note now says "in Brasseur's note the second royal house of the K'iche' ('celle de Nihaïb')".
21. **U45 · mt, n · minor.** choc 'weeps' had mt chok. Since 017 (review: "'cry' oꜫ written with c given oq'"), the 'weep' word written with plain c takes the q'. 027 U35's xoc qui ꜭux, the phrase the note itself cites, has xoq'. Now mt choq', and the note says so. The glossary's older chok 'cried out' (015, by the letters) is listed for the owner.
22. **U47 · n · minor.** The note quoted Brasseur as "M'yx ul". His text is "Mi cu x-yx ul", and the French is 'Vous êtes venues aussi'. Both are corrected. The note also said "divided as the house qui xoquil". No such house row exists, and the published parts print quixoquil as one word (025 U13–U17, 030 U35). Now "divided qui xoquil as elsewhere in this part (the published parts print quixoquil as one word)".
23. **U54 · n · minor (log item 55).** The g-shaped cuatrillo of the second xꜭha cut was not mentioned. Added, with Brasseur's x-cha-cut.
24. **U56 · n · minor.** xma quiron vi was glossed as a passive, 'it was not untied'. `l` and `i` have 'they untied', -on is not a passive, and Brasseur has 'ils ne la déplièrent point'. Now "'they did not untie (it)'".
25. **U57 · l, n · minor.** xilouic was labelled 'it was seen' (il + -ou- + -ic), and `l` had "not was-seen". The -ou- form puts the doer in focus: see the glossary's ilouic and michouic, and 032's review change 7. `i` already has "no one saw it". The note now reads "xilouic 'saw' (il 'see' + -ou-, the ending that puts the doer in focus, as 032's michouic, + -ic), so mahi xilouic 'no one saw'". `l` now reads "because not (one)-saw when it-was-wrapped".
26. **U58 · n · minor.** Brasseur's 'Tels furent leurs ordres' does not appear in this chapter (it is from elsewhere, OCR l. 9492 and 27646). Here he has 'C'est ainsi qu'ils prirent congé (de leurs fils)'. The cross-reference "(030)" was also wrong: 030 has no pixabic, and qui pixabic 'their counsel' is in 023 U44. Both are corrected.
27. **U59 · n · minor.** "muc 'bury' (024)" contradicted U4, which rightly gives 024's mucuh as muc 'look' (muk). 'Bury' muc (muq) is published in 008 U52 and 011 U17. Now "(008, 011)".

### Findings refused (with the reason)

- **R1. U48 camac qamaq' against the published kamaq' (022).** Refused. Here the four speak of their own nation. Brasseur's k'amag 'notre peuple' has his k = q, and c- before a vowel is the 'our'. The note says this.
- **R2. qui xoquil → mt k ixoqil (drafter's Q2), after 032's qu izmachi → k ismachi'.** Refused; mt stays ki xoqil. In 032 the text itself divided qu | izmachi at the morpheme. Here the established text divides qui | xoquil inside the noun, so k ixoqil would move a letter from one token to the next. That is not a respelling. The real fix is the division, which is pinned text (see "For the owner").
- **R3. The (?) on vonon, zital and cocob in `i` only at first mention (drafter's Q4).** No change. `l` carries the (?) every time, and the doubt is the species, not the sense of any line. 030 marked every mention, though, so the owner may want to align them (listed below).
- **R4. ꜩizbal: print ꜯ, or mt by the letters (drafter's Q5).** Refused both ways. The text keeps what the hand shows: the log reads the plain ligature, and the conventions print tz' only where the comma is there. The toggle supplies the ejective of a certain word (tz'is 'sew', Brasseur 'couture'), as calah → q'alaj.
- **R5. Ꜭocavib, Caviquib with u in English (drafter's Q1).** Refused. The closest house row is 031's Cavec, which keeps the v, and Caviquib is that lineage. Hacauitz and Auilix are older rows for other names.
- **R6. U14 ꜩaconic tzakonik against the published ꜩac tzaq 'fall'.** Refused. The root is only inferred, and the published guess ꜩaco tzako keeps k by the letters too.
- **R7. U2 `i` "When they had come back": 'back' is not in xe petic.** Refused. The insects were fetched, so their return is the sense ('après qu'ils furent venus').
- **R8. U68 "a misprint" for a manuscript slip.** Refused. It is the house formula of the README 5b notes (014–017).
- **R9. The about states the insects, the gourds and the tributaries without marks of doubt.** Refused. The about is a plain summary (032's R9), and the units mark the doubt.
- **R10. U12 coxtum koxtum against the house coxtun koxtun.** Refused. The log prints the m as written, and the toggle respells the letters. The note ties the word to 032's coxtun.
- **R11. cacan kaqan (U17, U23) against the glossary's acan akan 'leg' (017).** Refused. kaqan is the published value of cacan in 003–030, and the question is already open with the owner (house row for 030).
- **R12. huzu jusuk adds a k.** Refused. It is the published value everywhere: the glossary explains huzu as huzuc, with its c shared.

### For the owner
- **qui xoquil.** The established text divides it as qui | xoquil (U9, U12, U22, U47 twice, U59), where 025 and 030 print quixoquil as one word. A packet re-pin to quixoquil (mt kixoqil) would be the clean fix. Until then the toggle shows ki xoqil.
- **choc / xoc 'weep'.** The glossary's chok 'cried out' (015, by the letters) conflicts with 017's rule and 027's xoq'. This part follows the rule (choq'). You may want 015 brought in line.
- **vcamic wakamik.** The toggle now restores the missing a (change 16). If you want letters only, revert U30 to ukamik. Note that ukamik is the published 'his death'.
- **(?) at first mention only** (R3) differs from 030's practice of marking every mention. The two parts can be aligned either way.
- **The drafter's candidate house rows** match the part as reviewed and can go into conventions.md. Two adjustments:
  - add ahlabal | warmonger | warriors (028, 032, 033) | makers of war;
  - change the qui xoquil row's mt to read "ki xoqil, by the letters, pending the division".
  Caviquib and K'ocavib keep v (R5).

Pass 1: 0 major / 24 minor / 3 style, 12 refused
