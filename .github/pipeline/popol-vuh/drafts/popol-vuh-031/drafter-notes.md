# popol-vuh-031: drafter's notes

There are 59 units for 13 paragraphs (1063 words). `cut.py` and `make_units.py` are unchanged; `cut.json` has 93 pieces
(0–92), and `t` comes only from it. `make_units.py` prints:
`OK: 59 units, 13 paragraphs, 1063 words, longest 31 (U8); paragraph starts at U1, 7, 9, 14, 21, 23, 26, 33, 38, 41, 44, 48, 55`.

## README 5b
One correction, from the establishment log: **U26**. The manuscript has `xquihquiba` (0098 l.21–22), and the text prints
`xqui tiquiba`, as 020, 022 and 030 do. The note opens: "The manuscript has xquihquiba, a slip for xqui tiquiba, corrected
here." Everything else is kept as established (Aulix, Hacaviꜩ, cal cahol, chi ca coheic, ꜩonoba, ꜩe, ꜫal, v ca, v cuxic).
Where the English uses a house form, the note says what the hand has.

## Grouping
- ¶1 (the nations' speech) is U1–U6. U3 joins `Maui calah …` with the first `vue … ta chuxoc`. U4 is the second `vue`
  line, the other half of that pair. U5 joins `Maui chuꜩinic …` with the question `Ma pa oh quia vinac …?`.
- ¶2 is two units, one for each part's speech (U7, U8).
- ¶3: U9 keeps the question `Naquila … chacbeh quech?` with its answer `Are ta ca chacbal quech chuxic`, which uses the same
  root. U11 keeps `e ta … e ta` with the `chi be ta cut qui raibal chire` that closes the quote.
- ¶4 (the lords' charge, U14–U20): U14 is `Quix bec …; oh i chaha …`. U16 joins `quix choco` with the youths' question.
  U17 keeps the answer `Vue` with both questions the maidens will be asked. U18 and U19 each make a pair: what to say and
  what to ask, and what happens if they do or do not give themselves. U20 (27 words) keeps the sign lines together:
  `Cate vꜩ ca ꜭux; ta ꜭo retal …; Are cut retal chi ca ꜭux …`.
- ¶7: U26 joins the washing and the stripping. U29 joins the maidens' shame and the gods' lack of desire. U30 keeps the two
  `Xevꜭhaxic` questions. U31 and U32 are the maidens' answer, cut at the inner quotation.
- ¶8: U36 joins `Catepuch qui naohinic … ahquixb, ahcahb;` (6 words) with the instruction to the four. U37 is the rest of
  that instruction with its closing tag.
- ¶9: U38 is the start of the painting and Balam Quiꜩe's jaguar. U40 is Mahucutah's couplet `humah vonon, humah zital`
  with the two short closing lines.
- ¶10: U42 keeps the two `quixꜭha` lines, which make a pair.
- ¶12: U50 joins the second cloak with `Xa vꜩ … zolouic`. U51 is the lord's display and the third cloak (23 words).
  U53 (31 words) is one piece and cannot be cut. U54 (`Ta xe chacatah vi.`, 4 words) stands alone, because joining it
  to U53 would make 35 words.

## Checks run
- make_units.py OK. Every unit has l, i and n.
- The 294 token forms are exactly the forms of novel-forms.json plus known-forms.json.
- I compared every mt by script with every published mt of the same form (001–030, case ignored). **Five tokens differ
  (five forms), on purpose:**
  - **cal → qal (U2).** The only published value is kal 'their children'. Here the nations speak of 'our children, our
    sons' (house al, ꜭahol; Brasseur k'al, his k our q).
  - **ꜩe → tze (U37).** The published value is tze' 'laughter', which does not fit. The reading itself is doubtful
    (Brasseur `chi be`), so it is respelled by the letters, with nothing restored.
  - **vbi → ub'i (U44).** The published value is ub'i' 'its name'. In `xcucaah vbi ri ꜩiban cul` it is the directional
    vbic 'thither' without its c, so the glottal of b'i' 'name' is not supplied.
  - **ꜩonoxic → tz'onoxik (U45).** The single published value is tzonoxik (once), but the published ꜩonoh is tz'onoj
    (13 times) and ꜩonox is tz'onox. I follow the majority. The reviewer may prefer to keep tzonoxik, or to correct the
    published one.
  - **cuxic → kuxik (U51).** The published quxik is 'our being' (q- + uxik). Here it follows v- 'his' and the sense is not
    clear, so it is respelled by the letters.
- Where a form has more than one published value, the choice follows the sense:
  - ca is qa 'we, our' in the speeches (U4, U5, U8, U9, U12, U14, U19, U20, U30, U34). It is ka (ongoing) in `ca ilitah`
    (U10), `ca zolouic`, `Ca zonon` (U50, U51), and in the two unclear cases `chi zonoba ca yvib` (U15) and `v ca` (U45).
  - chique is chiqe 'to us' in the maidens' report (U31). It is chike 'to them' elsewhere. chiquech is chiqech 'to us' in
    U42 (the four's words for the maidens) and chikech elsewhere. quech is kech 'theirs' (U9).
  - xcam is xk'am 'was taken' (U1). cam is k'am (U20). xcah is xkaj 'they wanted' (U33, U58). cot is kot 'eagle'. vcab is
    ukab' 'its second'. xoc and oc are ok 'enter' in U49 and U51, and oc after the command `Quix ꜩiban oc` is the -oq
    ending (U36). Xquil is xqil 'we saw' (U46). ꜩucuh is tzukuj 'seek' (U12).
- **New forms with restorations**: these are respelled by the letters, with restorations only for these words:
  - **Cavec → Kaweq (U2, U6)**: the lineage's modern spelling, since the name is certain.
  - **mial → mi'al (U14, U17, U18, U25)**: the daughter word is certain. The published meal stays meal (U12).
  - **ꜩonobeh → tz'onob'ej (U2)**, from ꜩonoh 'ask' (tz'onoj).
  - **mixquiz → mixk'is (U2)**, after the published quizic → k'isik.
  - **cahol → k'ajol (U2)**: ꜭahol 'son' written with plain c. This is certain as a word, and the toggle restores it as it
    restores chi ca coheic → k'oje'ik (published).
  - **capohib → q'apojib' (throughout)**, after the published capoh → q'apoj.
  - **zaclocoh → saqlokoj, zaquilah → saqilaj (U11, U13)**: only saq is restored, as in the published zac/zaqui forms.
  - **ꜩiban, ꜩibanic, xꜩiban, xuꜩibah, ꜩib, ꜩibal, ꜩibam → tz'ib'…**, after the published ꜩibah → tz'ib'aj.
  - **iꜭoheic → ik'oje'ik, xcacam → xqak'am, xicam → xik'am, ivucaam → iwukaam, xcucaah → xkukaaj, xevꜭhaxic →
    xeuch'axik, quixꜭhau → kixch'aw, iꜩih → itzij**: each one follows its published root.
  - **xtiꜫ → xtiq'**: the printed tresillo, respelled. It is not restored to the modern ti'.
  - Not restored (kept by the letters): chaha, chahon, chahonic (chaja, chajon, chajonik; the modern word is ch'aj, but the
    hand writes plain ch, which is noted in U14), canabih, ponic, apachina, ticar, chacbeh, ilitah, raibal, yvil/yvib (iwil,
    iwib'), zonoba, zonon, ꜩonoba (tzonob'a: the tz ligature as written, a different verb from ꜩonoh), ahchoc, zec,
    pixabax, cauuxic, chatin, cariloon, chacachaxinac, xrocoibeh, quivah, peic, ivila, zucuba, hoxta, uoyobeh (woyob'ej),
    buzah, cuuh, xquiritah, yulinic, xuna, zolouic, xcuyutah, tiobal, ꜫal (q'al, the printed tresillo), yahic, culal,
    quibal, tacchibal.

## Establishment log
Every item has a note in its unit:
- Start, at Ximénez's large C after 030's last words, and the start of Brasseur's book four, chapter 2: U1. End, at the
  end of Brasseur's chapter, with 032 beginning on the same line: U59.
- Paragraphs by Ximénez: U1, `Catepuch xe bec` U23, `Catecut xe ꜩibanic` U38, each said in its note. All other paragraphs
  are ours, and each note says so (U7, U9, U14, U21, U26 after its opening 5b sentence, U33, U41, U44, U48, U55).
- Nested speech inside one pair of “ ”: said at U14 (the lords' charge), with the inner words in single quotes in `i`
  (U16–U20, U31–U32, U42).
- 5b: xquihquiba → xqui tiquiba (U26).
- Blots and marks: the blot after quix before choco (U16); the blot in x●be (U41); the blotted ta (U45); the mark above ri
  in xqui na ri ahauab (U47); the blot in v ꜩiba●l (U50); the blots before Xtah and Xpuch (U55).
- Doubtful readings 1–37: 1 xcam (U1); 2 cal cahol (U2); 3 plain z of mixquiz and quizic (U2, U3); 4 chi ca coheic
  (U5, with qui ꜭoheic in U6); 5 Xꜭha with no e (U7); 6 ticar (U8); 7 chi a (U10, and ca a in U30); 8 zaclocoh (U11);
  9 oh i chaha (U14); 10 yvil, yvib with y (U15); 11 zonoba / ꜩonoba (U15, U26); 12 ivumal (U18); 13 ꜭo retal (U20);
  14 ry (U22); 15 chatin (U24); 16 culun (U27); 17 quivah (U30); 18 ivila (U31); 19 xoh oh (U32); 20 zucuba (U32);
  21 xe hoxta ri (U33); 22 ivuꜭ (U34); 23 Chi uoyobeh (U35); 24 iꜭoheic (U36); 25 chi ꜩe, with Brasseur's chi be (U37);
  26 quia (U41); 27 huzu cu (U45); 28 v ca (U45); 29 xquiritah (U48); 30 chiquih (U49); 31 v cuxic (U51); 32 xtiꜫ,
  tiohil (U52); 33 ꜫal against cul (U53); 34 xbe icama vi (U56); 35 ꜭaxtoꜭ (U56); 36 xbe ta quibal (U58);
  37 tacchibal (U58).

## Renderings chosen (flagged for the reviewer)
- **chah** 'bring about (?)' (U2), after 030's chah. Brasseur has 'déjouer les piéges', 'foil the traps'.
- **cal cahol** 'our children and our sons' (U2). Brasseur's 'vassaux' is given only in the note.
- **Cavec** (U2, U6): the name is kept. I could not find it in earlier parts; this is its first appearance (Brasseur's
  note says so).
- **canabih** 'may we win him over (?)' (U4), after Brasseur's note.
- **ponic** 'come together (?)' (U6), perhaps opon without its o.
- **que ca chac** 'let us beat them' (U8); **chacbeh** 'beat with' (U9).
- **zaclocoh** 'fair and lovely (?)' (U11).
- **oh i chaha** (U14): 'go and wash'. The word oh is not explained, and 'go' follows Brasseur.
- **chi zonoba ca yvib** (U15): the ca is left unrendered.
- **quix choco** 'call them (?)' (U16), after Brasseur.
- **Vue** 'yes' (U17), as 012's Ve.
- **ahchoc** 'whose' (U17), as 012's ahchoce.
- **zec** (U19): a word of condition (?).
- **cariloon** 'a wanton show (?)', **chahon** 'washing (?)' (U24). Brasseur has 'frétillaient sans pudeur … plaisantaient'.
- **chacachaxinac** 'leaping (?) about' (U26); **xrocoibeh** 'moved (?)' (U28); **zucuba** 'set out (?)' (U32).
- **Xevꜭhax cut** (U31): a passive in form, rendered 'they answered' by the sense (Brasseur 'Elles répondirent').
- **qui naohinic … ahquixb, ahcahb** (U36): rendered 'the Ahquix and the Ahcahb took thought', with the four as the
  Ahquix and Ahcahb (as 030). Brasseur makes it the gods' consultation with them.
- **chi ꜩe cuꜭ re** (U37): 'by the road (?)', after Brasseur's chi be. The printed letter is ꜩ.
- **buzah** 'pieces (?)' (U40); **quia cul** 'went to give (?) the cloaks' (U41), read as qui ya. Brasseur reads quia
  'various'. The published quia is 'many'.
- **cuuh** 'put on (?)' (U43); **xequel v ca qui ꜩonoxic** 'hung (?) on the maidens with their questions (?)' (U45).
- **yulinic** 'shining (?)' (U48); **zolouic** 'went to and fro (?)' (U50).
- **Ca zonon v cuxic** 'showed himself bare (?)' (U51). Brasseur's 'parties secrètes' is given only in the note.
- **ꜫal** 'cloth' (U53): this is doubtful and may be a slip for cul.
- **quibal** 'court (?)', **hoxol chec** 'wantons to be carried off (?)', **tacchibal** 'a lure (?)' (U58).
- **vonon, zital** stay the house 'horseflies (?), hornets (?)' (030), although Brasseur here has 'frelons et abeilles'
  ('hornets and bees') and the log has 'hornets and wasps'.
- **ix ꜭaxtoꜭ** 'you deceivers' (U56), as 013's at ꜭaxtoꜭ.

## New house renderings proposed (for conventions.md)

| K'iche' (MS) | `l` | `i` | avoided |
|---|---|---|---|
| Cavec, Cavec Queche vinac (031) | Cavec | the Cavec, the Cavec K'iche' people (lineage name kept; mt Kaweq; Brasseur's 'royal house' note in the note only) | Cavek, translating |
| capoh, capohib (011–013, 031) | maiden, maidens | maiden, maidens (mt q'apoj, q'apojib') | virgins, girls |
| Xtah, Xpuch (031) | names kept | Xtah, Xpuch (mt Xtaj, Xpuch; Brasseur's etymologies in the note only) | translating the names |
| mial; meal (012, 031) | daughter | daughter(s) (mt mi'al; meal kept as meal) | — |
| cul (031) | cloth | the cloak(s) (the painted cloths); ꜩiban cul 'the painted cloaks' (mt kul, tz'ib'an kul) | mantle, blanket |
| ꜩib, ꜩibah, ꜩiban, ꜩibal, ꜩibam (031) | paint | paint, painting (mt tz'ib'…) | write, draw (in this episode) |
| retal (031) | its-sign | a sign (the token the maidens are to bring) | pledge, gage |
| chaha, chahon, chahonic (031) | wash | wash, washing (mt chaja, chajon, chajonik, by the letters) | — |
| raibal (031) | desire | desire (mt raib'al) | lust |
| e naual vinac (004, 026, 031) | they spirit-power people | the men / people of spirit power | wizards, prodigious men |

## Doubtful readings and guesses (all marked (?) in `l` / `i` and called guesses or inferred in the notes)
- U1 xcam. U2 chah, cal cahol. U4 canabih. U6 ponic. U8 chac. U11 zaclocoh. U14 oh. U15 ca. U16 choco. U17 ahchoc.
- U19 zec. U24 cariloon, chahon. U26 chacachaxinac. U27 culun. U28 xrocoibeh. U29 quixbic. U32 zucuba. U37 ꜩe.
- U39 chi. U40 vonon, zital, buzah. U41 quia. U43 cuuh. U45 xequel v ca. U48 yulinic. U50 zolouic. U51 zonon, cuxic.
- U52 xtiꜫ. U53 ꜫal. U56 culal. U58 quibal, chec, tacchibal.

## Known forms used in a new sense (for the glosser's `__broaden__`)
- cul 'cloth, cloak' (U14, U36–U53), beside 'it comes', 'coat, smear', 'throat (?)'.
- cal 'our children' (U2), beside 'their children'.
- vbi 'thither', for vbic (U44), beside 'its name'.
- xtah 'Xtah', a woman's name (U21–U58), beside the verb 'he did not feel (?)'.
- quia 'they give', read as qui ya (U41, a guess), beside 'many' and 'drink'.
- ꜩe 'road (?)', only as Brasseur's chi be (U37, doubtful), beside 'laughter'.
- cuxic 'his self (?), his body (?)' after v- (U51), beside 'our being'.
- Vue / vue 'yes' (U17), beside 'if'.
- oh in `oh i chaha` (U14): unclear, beside 'we'.
- chac 'beat' in `que ca chac` (U8): this is already published.
- choco 'call (?)' (U16), beside 'before it went in'.
- xquil 'we saw' (U46): this is already published.
- cot 'eagle' (U39, U48, U50): this is already published.
- chec in `hoxol chec` (U58): the published guess fits.
- xevꜭhax 'they answered', the passive used of the maidens' reply (U31), beside 'they were told'.
