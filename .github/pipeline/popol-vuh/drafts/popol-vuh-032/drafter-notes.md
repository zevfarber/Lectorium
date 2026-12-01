# popol-vuh-032: drafter's notes

There are 31 units for 4 paragraphs (589 words). `cut.py` and `make_units.py` are copied from 031 unchanged; `cut.json` has
54 pieces (0–53), and `t` comes only from it. `make_units.py` prints:
`OK: 31 units, 4 paragraphs, 589 words, longest 34 (U12); paragraph starts at U1, 5, 9, 24`.

## README 5b
None. The establishment log takes no correction ("No README 5b corrections. No gaps. No supralinear words."), and I found
no clear misprint to correct. Every doubtful reading is kept as printed and discussed in its note.

## Grouping
- ¶1 (the part's opening, U1–U4). U1 keeps the narrative line with the first speech (`Naquipa … ta chuxoc,” xeꜭha cut, ta
  xqui cuch chic qui naoh`), since the question and the speech tag would otherwise be split. U2 is the two pairs
  `que coquibeh, que ca camizah; chi ca vic quib chi chab, chi pocob`. U3 is the question `Ma pa oh qui?` with the close of
  the speech and its tag.
- ¶2 (U5–U8). U5 and U6 are cut at the semicolon after `Hacauiꜩ v bi huyub;`. Joining them would make 31 words, and U6 is a
  sentence of its own (it repeats 030's last unit). U8 (27 words) keeps the triplet `xqui cuch quib conohel, xe poponic,
  xe taco quib conohel`.
- ¶3 (U9–U23, Ximénez's indent). U10 joins the finery and the `quiꜩih banoh qui ꜩih` line. U11 is the whole speech with its
  tag. **U12 (34 words) is one piece with no ; . ? ! inside it, and cannot be cut by script**; it is the longest unit. U14
  joins `Ma cu xe oponic;` with its other half. U17 and U18 are the plucking and the metal, each two pieces. U19 is the
  waking. U20 keeps the three questions with their tag. U21 is the next two questions. U22 is the resolve with its tag. U23
  (`Xavi xere banoh ꜩih conohel.`, 5 words) stands alone as the narrator's close, as 031's U54 stood alone.
- ¶4 (U24–U31). U26 joins the repeated `Ta xe naohin cut …` with what they built. U27 is the two `Cate xqui …` lines. U28
  (27 words) keeps the pairs `ꜭo qui pocob, ꜭo pu qui chab` and `xa poy, xa pu aham che` in one unit. U30 joins
  `Xe cotcomihic chi rih tinamit.` (5 words) with the question to Tohil. U31 (29 words) keeps Tohil's whole answer with its
  tag.

## Checks run
- make_units.py OK. Every unit has l, i and n.
- The 215 token forms are exactly the forms of novel-forms.json plus known-forms.json.
- I compared every mt by script with every published mt of the same form (001–031, case ignored). **Two forms differ, on
  purpose:**
  - **coquibeh → qoq'ib'ej (U2, U22).** The single published value is koq'ib'ej (030, c- 'they'). Here the nations speak of
    themselves (`que coquibeh, que ca camizah`; `chi coquibeh … chi quil … chi ca ban`), so the c- is read as the 'we'
    prefix before a vowel. The new xcoquibeh (U13, 'they') gets xkoq'ib'ej.
  - **catem → katem (U8).** The only published value is qatem 'our bench' (018, ca- 'our' + tem). Here it follows qui
    'their', so the c cannot be 'our'; respelled by the letters, sense 'seat (?)'.
- Where a form has more than one published value, the choice follows the sense:
  - ca is qa 'we, our' in the speeches (U1, U2, U11, U20, U21, U22). It is ka (ongoing) in `ca retamah`, `ca quetamah`,
    `ca qui tao`, `ca naohixic` (U12) and `ca qui bano` (U25), and in the unclear `chi ca canah` (U3) and `pu ca` (U28).
  - quib is qib' 'ourselves' in U2 and U21 (the nations of themselves; the U2 reading is doubtful, see below) and kib'
    elsewhere. chique is chike in U3 and U21. chiquech is chikech (U31). quech is kech (U18, U22). quil is qil 'let us
    see' (U22).
  - xcam is xk'am 'was taken' (U3), as 031 U1. cam is k'am 'take' (U18). vi is wi' 'head, top' in `v vi huyub` (U8), `qui
    vi` (U22, U28), and wi elsewhere. chi is chik 'any more' in `mahabi chi puvac` (U19). chacab is chaq'ab' 'at night'
    (U13). ꜭoh is koj 'we' (U30). xoc is xok 'entered' (U28). oc is oq (U31). he is je (U10).
- **New forms with restorations** (respelled by the letters otherwise):
  - **xꜭolo → xkolo (U6).** The hand has the cuatrillo; the word is 030's xcolo 'was freed, saved' (the same line ends 030),
    so the toggle gives the word, not xk'olo, as the published ꜭoh 'we' → koj. Log item 10.
  - **izmachi → ismachi' (U17)**: izma 'hair' + chi' 'mouth', the glottal of the published chi' supplied.
  - **chuchi → chuchi' (U26)**: chu + chi' 'mouth, edge', as published chu chi'.
  - **xelecan, elecan → xeleq'an, eleq'an (U20, U21)**, after published elecaxic → eleq'axik (019, 031). (030's xquelecah
    is published by the letters as xkelekaj; I follow the majority eleq'-.)
  - **ꜭaztahic → k'astajik (U19)**, the house ꜭaztah.
  - **naohin, naohixic → na'ojin, na'ojixik**; **xcoquibeh → xkoq'ib'ej**; **retamah → retamaj**; **poponic → poponik**;
    **qu → k** (qui with its vowel lost before izmachi, U17); **iachvach → yachwach** (the i is consonantal y, the same word
    as published yachvach → yachwach; it is not respelled iachwach).
  - Not restored (by the letters): vic (wik, as 023's xquivic), xuvic (xuwik), pocob (pokob'), camizanel (kamisanel),
    molotahic, molouic (molotajik, molowik), quial (kial), cauutal (kawutal), cautah (kawtaj), cauxic (kawxik), cauubeh
    (kawub'ej), behoh (b'ejoj), michic (michik), mucuvach (mukuwach), xquir (xkir), chachal, chapala, chinac (chinaq, as
    apachinac → apachinaq), laibarilo (laib'arilo), coxtun (koxtun: plain c in the hand, so no k'), chut, quehbeh
    (kejb'ej), chol, xcohou (xkojow), cotcomihic (kotkomijik).

## Establishment log
Every item has a note in its unit:
- Start on 0100 l.34 (fol. 45r), on 031's last line, and Brasseur's book four, chapter 3: U1. End at the end of Brasseur's
  chapter 3, on 0103 (fol. 46r), about l.37, with 033 beginning on the same line: U31.
- The missing image 0102 (the sentence runs from 0101's `huzu xqui chapala` to 0103's `qui iachvach`; no page lost): U19.
- Paragraphs: ¶1 the part's opening (U1); ¶2 ours (U5); ¶3 Ximénez's indent, and the margin bracket that is not a paragraph
  mark (U9); ¶4 ours (U24).
- Struck-out words left out: 3 (U1), 16 (U10), 29 (U19). Blots: 8 (U4), 13 (U8), 35 (U24).
- Readings 1–44: 1 ꜭoheic, 2 ta chuxoc, 3 the struck word (U1); 4 quecoquibeh, 5 quib (U2); 6 Ma pa oh qui, 7 xcam (U3);
  8 xuvic (U4); 9 Are cut (U5); 10 xꜭolo (U6); 11 qui quial ri v quial (U7); 12 zcaquin, 13 xa cu ꜭha ta (U8);
  14 e cauutal (U9); 15 qui cauubal he behoh, 16 the dittography (U10); 17 calabil, chuxic, 18 quihila (U11);
  19 ca quetamah (U12); 20 chacab tah, 21 qui ꜭux (U13); 22 quiz (U16); 23 ruꜭ qu izmachi, 24 qui iachvach (U17, U19),
  25 chami (U18, U19); 26 vi, 27 cahizabal (U18); 28 ꜭaztahic, 29 the struck ruꜭ cu (U19); 30 camouic, 31 xpe (U20);
  32 laibarilo, ꜭaxtoꜭ, 33 chuꜩinic (U21); 34 Qui vi chi coquibeh (U22); 35 cubul (U24); 36 the repeated names (U26);
  37 ꜩalam, chut (U26); 38 cauxic, 39 pu ca (U28); 40 pa be (U29); 41 ꜭoh / coh (U30); 42 Xeꜭhax oc, 43 Mix bizonic,
  44 chi coh va (U31).

## Renderings chosen (flagged for the reviewer)
- **chah** 'bring down (?)' (U1), after Brasseur's 'réduirons'; the word of 030 and 031, never clear.
- **ta chuxoc** 'as it has become (?)' (U1), after Brasseur's 'telle qu'elle est maintenant'.
- **coquibeh** 'fall on with cries, assail' (U2, U13, U22), from 030's 'cry (it)'; Brasseur 'assaillir'.
- **vic** 'arm, array' (U2, U4), with 023's xquivic 'adorned (?)'; Brasseur 's'armer'.
- **qui** 'many (?)' in `Ma pa oh qui?` (U3), as short for quia.
- **chi ca canah chique** (U3): 'let not one or two be left behind the rest', as 030's last unit; ca unrendered.
- **xꜭolo** 'were kept safe (?)' (U6), as 030.
- **catem** 'seat (?)' (U8); **ꜭha** in `xa cu ꜭha ta` 'and yet (?)' (U8), after Brasseur.
- **he behoh** 'splendid (?)' (U10), after Brasseur's 'admirable'.
- **banoh (qui) ꜩih** 'made their word a deed' (U10, U23).
- **canabih** 'take captive (?)' (U11), after Brasseur here and 031/028.
- **cha** 'lancers (?)' (U12), after Brasseur's note on cha.
- **varah** 'passed the night (?)' (U14, U16), after Brasseur; published 'keep watch (?)'.
- **michic** 'plucking', **mucuvach** 'eyebrows (?)', **izmachi** 'beard', **chachal** 'necklaces (?)' (U17).
- **rumal** 'by him' (U17): the agent is not named; the English uses a passive.
- **cul** 'neck' of a person and of a staff (U17–U19); Brasseur 'col' and 'poignée'.
- **yachvach / iachvach** 'headdresses (?)' (U17, U19, U28), as 009; Brasseur 'couronnes'.
- **camouic** 'stripped (?)' (U20), as 009's cam 'take' + -ou-; **michouic** 'plucked (?)' (U20), against 015's 'make fools of'.
- **Aon chinac** 'who' (U20); **laibarilo** 'could it be (?)' (U21), not understood.
- **puvac** 'precious metal' in `i` throughout this part (Brasseur 'métal précieux', 'or et argent'); 004 and 027 have
  'silver'.
- **coxtun** 'wall' (U26, U27); **chut** 'stakes (?)', **quehbeh** 'surround (?)' (U26).
- **cauxic** 'were arrayed' (U28); **xcohou** 'was put to use (?)' (U29); **cauubeh** 'array with' (U29).
- **cotcomihic** 'ringed (?)' (U30), after Brasseur's 'retranchèrent'.
- **chi coh va** 'shall be set (?) against them' (U31), coh 'put'.

## New house renderings proposed (for conventions.md)

| K'iche' (MS) | `l` | `i` | avoided |
|---|---|---|---|
| chab, pocob (010, 032) | arrow, shield | arrows and shields (mt chab', pokob') | bows (for chab) |
| camizanel (032) | killer | killers (mt kamisanel; Brasseur's 'soldats' in the note only) | soldiers |
| puvac (032, of the nations' adornments) | metal | precious metal ('silver' where it is money, 027) | gold |
| yachvach, iachvach (009, 032) | headdress(?) | headdresses (?) (mt yachwach for both spellings) | crowns |
| coxtun (032) | wall | the wall (mt koxtun) | fortress |
| banoh ꜩih (032) | deed word | made their word a deed | kept their word |

## Doubtful readings and guesses (all marked (?) in `l` / `i` and called guesses or inferred in the notes)
- U1 chah, ta chuxoc. U2 quib (written 'themselves', read 'ourselves'). U3 qui, ca. U6 xꜭolo. U8 catem, ꜭha.
- U10 he behoh. U11 canabih. U12 cha. U13 chacab tah (division). U14, U16 varah. U17 mucuvach, chachal, the agent of rumal.
- U18 cul of the staff. U19 chapala. U20 camouic, Aon chinac, michouic. U21 laibarilo. U26 chut, quehbeh. U28 ca.
- U29 xcohou. U30 cotcomihic. U31 chi coh va.

## Known forms used in a new sense (for the glosser's `__broaden__`)
- coquibeh 'we assail with cries' (U2, U22), beside 'they cry it'.
- catem 'seat (?)' after qui 'their' (U8), beside 'our bench'.
- ꜭha in `xa cu ꜭha ta` 'and yet (?)' (U8).
- qui 'many (?)' (U3): already published.
- cha 'lancer (?)' (U12), after Brasseur's note; the published 'arrow point, flint' is close.
- varah 'pass the night (?)' (U14, U16), beside 'keep watch (?)'.
- cul 'neck' of a person and of a staff (U17–U19); the published 'throat, neck (uncertain)' covers the person.
- he 'splendid (?)' as part of he behoh (U10), beside 'go' and 'tail'.
- camouic 'strip, take from (?)' (U20); michouic 'pluck (?)' (U20), beside 'make fools of'.
- chinac (new) and Aon as 'who' together (U20), beside Aon 'where'.
- ꜭaztahic 'woke' (U19), beside the house 'come back to life'.
- coh 'put, set' in `chi coh va` (U31): the published 'put, place (inferred)' covers it.
- ꜩalam 'plank' (U26): the published second sense covers it.
- chut (new) 'stake (?)'.
