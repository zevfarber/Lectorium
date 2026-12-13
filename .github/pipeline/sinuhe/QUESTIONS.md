# The Story of Sinuhe — questions for the owner


## 2026-12-09 · sinuhe-01 establish stopped unfinished (one-off push session; claim released)
What happened: the owner's one-time push session claimed sinuhe-01 (establish), rendered Maspero pp. 1–4 (PDF 69–72; 31 printed
rows: p. 1 eight rows at y 130–323 pt, p. 2 ten, p. 3 eight, p. 4 five — p. 4 ends the continuous text block early, the rest of the
page is footnotes) and read rows 1–4 of p. 1 sign by sign. The session had no Agent tool, so the two independent readers and the
third reader the runbook requires could not be run as separate subagents; one reader alone, at the pace the type needs (two to
four zoomed crops per row, plus sign-chart comparison), could not finish 31 rows, let alone draft, in the session. Nothing was
established or pinned; the part stays `todo` for the scheduled run. No reading file is left behind, so the next readers stay
independent.
Notes for the next readers (sign identification only, from the type and from Unicode reference charts, not readings):
- Several of Maspero's type forms are not obvious Gardiner matches. On p. 1 l. 1: (a) in *smr* "companion" a small perched bird
  is set over D21 between U23 and the A21 classifier (his Glossaire, PDF p. 222, prints the same group: S29 U23 [bird over r]
  A21 A1); which G-code it is was not settled; (b) the word Maspero reads *zâzâouîtou(?)* "domaines" (Glossaire PDF p. 251: "la
  lecture est incertaine") is a horizontal bar with three short uprights (ends and middle) over X1 Z2 with a starred circle
  (O49?) — no Unicode match found; it will need "approx" + "unsure"; (c) the classifier of *ity* "sovereign" is a standing king
  holding a crook — no standing-king-with-crook code; nearest sign + "approx".
- Matches that were checked against the Unicode chart: the tall hooked sign in *ity* is U33 (ti); the fish of *ꜥḏ-mr* is K3 over
  N36; the harpoon of *wꜥty* is T21 (over D36, X1, Z4); the seal is S19; the bee group is L2 over X1 Z1 (no sedge); the tall lidded
  jar in *ḥswt* (l. 4) is W14; the knobbed bar in the Senwosret cartouche is O34; the *Sṯtyw* group is S29 X1:F29 G4 T14 A1 Z2.
- *ipt* (l. 4) is a flared cup-shaped measure with a triangle inside, on a bar, over X1 Z4, followed by O1: no certain code found
  (W10/W11 are the nearest shapes).
Decided meanwhile: nothing published; the next firing establishes sinuhe-01 from the start with two independent readers as
the runbook says. Suggestion: a run that has the Agent tool should do this work; reading this type single-handed is slow and
the unusual forms want a second pair of eyes.
- 2026-12-09 · sinuhe-01 · An independent first reading (reader A, all 31 rows of pp. 1–4, 297 words, 77 marked unsure) is saved at drafts/sinuhe-01/reader-A.json. It is ONE reader only: the second reader must work without opening it; then diff (hooks.py diff), third reader on differences, pin. The second reader in this session stopped at the weekly usage limit.
- 2026-12-09 (push session) · Both independent readings are saved for parts 01 and 02 (drafts/<id>/reader-A.json and reader-B.json; each reader worked without seeing the other). Next step for the run: `python3 hooks.py diff` the pair, a third reader decides each difference on a tight crop, fill the glossary fields, write source/established/<id>.json, pin, then draft. Differing places at saving: sinuhe-01 50, sinuhe-02 86. Note: reader B of sinuhe-01 says its pp. 3–4 are rough (about 40 words only partly identified); the third reader should treat those as weak. Verse-points: the readers disagree on whether any are visible on pp. 4–8.

## 2026-12-11 · sinuhe-01 established (pinned) — points for the drafter and the owner
- Plate boundaries corrected against the readers: PR to "mšꜥ pn" (p. 3 l. 1), PB from naîsou (p. 3 l. 2); p. 3 fn 5 puts nfꜥ n.i wi m nftft (p. 3 l. 4–5) on PR l. 28; p. 2 l. 9 "n sp" follows the Amherst fragment P (fn 5).
- Several of Maspero's type forms have no exact Gardiner code and carry "approx" (66 words): the drafter should keep them as approximations, not read meaning from the code. Least certain: the Z-shaped place classifier coded N25 (could be O24) in swt, qꜣ-nfrw, imnty; the classifier of sꜣḥ (p. 4) coded D61; the rwty/wrty bar under X1 Z4 (p. 1 l. 8, perhaps O31).
- The Glossaire cites p. 3 l. 1 as "me-khâit mâshâou" (no -f, no second m) while the type shows I9 and a second owl: signs kept as printed, noted on the words.
- p. 4 l. 4: Maspero's Errata ("lire … ane-hamou") is already printed in this copy (D35).
Decided meanwhile: established as above; the next firing drafts sinuhe-01.

## 2026-12-11 · sinuhe-01 published — points for the owner
- Spelling-only w: where a written w is not part of the word (ḫtm·ti, bik, ist, šmt) it keeps role phon with tr "w" but stays out of `reading`, and the note says so; where it is a real ending (sgrw) it is read. Decided meanwhile as the house rule for Sinuhe.
- The same unidentified printed form, coded Aa8 (approx), is read ḏꜣḏꜣ(wt) "domains (?)" on p. 1 and ꜥḏ "edge (?)" on p. 4, each after Maspero's reading; both marked (?).
- p. 1 l. 2: the draft's ipt "harem" was replaced by Maspero's nst "seat" (nst nswt "the royal quarters (?)"): the sign (W11 approx) has no value ip.
- Glosser on Sonnet: pass 2 found 12 outright errors in 184 entries (wrong meanings or grammar). Per the Models rule it stays on Sonnet for now with a full second-pass check; if the next part is as bad, the glosser moves to the strongest model.
- The established file's "skipped" field (sinuhe-01) holds manuscript notes, not omissions; hooks.py now prints them as such in the packet.
Decided meanwhile: published as above.

## 2026-12-11 · sinuhe-02 established (pinned) — points for the drafter and the owner
- nswt and bity are kept as two words here (both readers so read them); sinuhe-01 joined them. The drafter may unit them together; the signs are unaffected.
- p. 8 fn 8: the S29 of ḥꜥw.s is supplied from PR (PB l. 66 omits it); kept under PB with an "unsure" note, as sinuhe-01 did for supplied words. p. 5 fn 4: the G43 A1 of mꜣꜣ.wi is not in PB. p. 6 fn 3: the .f of pfs.f is supplied by Maspero.
- Least certain readings: the small dark ovoid before the ba-birds (p. 8 l. 9, coded Z8; the Glossaire's baiou prints it too); the raised-wing bird of zââou (p. 8 l. 7, G47 approx); the arm-like sign after ꜣd (p. 7 l. 1, D40 approx); the blade under N35 in nmiw / nmi (T34); the spiral sign in ꜣs.n.s (p. 5 l. 6).
- Maspero reads the word usually ḫꜣst on p. 7 l. 4 as "sait, samît" (montagne, pays étrangers); the note should say so.
Decided meanwhile: established as above; the next firing drafts sinuhe-02.

## 2026-12-11 · sinuhe-02 published — points for the owner
- ṯnw vs Retenu (p. 6): the print writes the land without r; Maspero reads "Tonou". Kept as ṯnw "Tjenu (?)", the note and glossary say it may be the land elsewhere called Retenu. Not corrected under rule 5b because the sense does not force it. Owner may rule.
- Amunenshi's name is read ꜥmw-nnši (the signs begin with D36), not Imw-nnši as conventions first said; conventions updated.
- Speaker change around w156–169 (the king "has gone to the horizon…"): taken as Sinuhe's reply (it repeats the question's ḫprt), with Amunenshi still speaking given as the alternative in the note.
- Least certain passage: unit 56 (ꜥḥꜣ·f ḫmt rn·f pḥwy n sꜣi·n·f n spyt), rendered after Maspero with (?); the t of the participle ḫmt is unexplained.
- Glosser on Sonnet: pass 2 again found 15 outright errors in 147 entries (5 major) and 8 missing broadenings, after 12 in sinuhe-01. Per the Models rule ("if a Sonnet role keeps producing errors that the review has to catch, move that role back"), from sinuhe-03 the glosser runs on the strongest model.
Decided meanwhile: published as above.

## 2026-12-11 · sinuhe-03 established (pinned) — points for the drafter and the owner
- The part runs from p. 8 l. 11 to p. 12 l. 1 (not p. 11): p. 11 ends inside a sentence (rqt-ib pw ḥr …), which ends at wpwt.f on p. 12 l. 1. sinuhe-04 starts with nḥm (N35 N41 …) on p. 12 l. 1.
- Maspero's type prints the forearm of rdi/di exactly like the ꜥ forearm (no loaf). Coded D37 by sense, as sinuhe-02 did (and as T28/W11 are coded by the word); each word says so in "unsure". Decided meanwhile as the house rule.
- p. 9 l. 2 ḫꜥw.f "his diadems": the Glossaire says Maspero restored the word by conjecture (PB l. 69 lacks it); not bracketed in the type, so noted, not flagged "restored". The note should say so.
- Least certain readings: T12 in rwḏ (p. 9 l. 8, chosen for the sound, the type does not look like a bowstring); B7 in wꜥrt (p. 9 l. 10); the low X1 after ḥꜥꜥ.s (p. 8 l. 11); N33 in ꜥm-tyw.sn (p. 11 l. 5); the hooked-peak sign coded D54 (p. 10 l. 1, p. 11 l. 6); D41 in rqt-ib (p. 11 l. 14); O22 for the hatched classifier of sḥ (p. 11 l. 11); ḫꜣswt (p. 11 l. 1) stroke layout.
- Maspero's Glossaire cites ramouîtou as p. 10 l. 10; it is p. 10 l. 8.
Decided meanwhile: established as above; the next firing drafts sinuhe-03 (glosser on the strongest model, as decided after sinuhe-02).

## 2026-12-12 · sinuhe-03 published — points for the owner
- Remembered wording: review pass 1 found five clauses of `i` that echoed a modern English translation (the drafter had not opened one, but recalled it) and rebuilt them from the grammar; pass 2 found the same in the glossary (ꜥwt, inw). The reviewers now look for this specifically.
- Least certain readings, all marked (?): ꜥmt·sn (U49; Z11 has no value ꜥm, reading after Maspero; taken as "provisions" from the classifiers, Maspero "servants"); ꜥb·f / sꜥb·i (P6 given ꜥ after Maspero; ꜥḥꜥ "stop" possible); rwḏ (T12 chosen for the sound); sdꜣdꜣt (both ꜣ unwritten); ḏꜣsi and štm (reading and sense Maspero's); ꜥwꜣ "the robbed one" against Maspero's "robber"; ink (U64).
- O31 at p. 12 l. 1 read ꜥꜣ "door" where Maspero reads sbꜣ; both mean "door".
- hꜣ n·f (U10) kept as an imperative; the misprint rule was not applied because the signs give valid Egyptian.
- ḫmt is coded D52 here and D53 in sinuhe-02 (established signs, not changed); rnpwt's M4/X1 analysis is the published one; any change should cover the whole work.
- Glosser on the strongest model this time (decided after sinuhe-02): pass 2 found 2 major and 6 minor glossary errors in 76 entries, fewer than the Sonnet glosser's 12 and 15 outright errors. It stays on the strongest model.
Decided meanwhile: published as above.

## 2026-12-12 · sinuhe-04 established (pinned) — points for the drafter and the owner
- The part runs p. 12 l. 1 – p. 16 l. 2 (parts.json said pp. 11–15). sinuhe-05 starts at M17 G43 ("aou maini…") on p. 16 l. 2.
- PR stretches: Maspero prints two phrases from PR that PB lacks (p. 12 l. 11 whole line; p. 13 l. 1 ꜥḥꜥ.n … l. 2 ḥꜣwt), admitting them "après avoir hésité longtemps" (Introduction pp. xxv–xxvi) and unsure of his restoration of the lost signs. Kept, plate PR; the note should say so. ḫꜥm.n.f wi (p. 13 l. 2) is PB again (Glossaire: PB l. 137).
- Glossaire spelling differs from the type: kꜣfꜥ (p. 13 l. 7) has an extra G1 in the headword, not in the text; ḥr-r.i (p. 15 l. 1) has a stroke the headword lacks. Kept as printed in the text.
- Least certain readings: the stepped cord ending in a spiral (p. 14 l. 12, V1 approx) and the tall cone (p. 14 l. 13, Aa28 approx), both without a Glossaire entry; the comb on two legs in dpw (p. 15 l. 11, Y5 approx); the insect in mirou (p. 12 l. 12, L2 approx); the last sign of poutiri (p. 12 l. 4, Y2 approx); the classifier of sꜥḫꜥr (p. 12 l. 9, T8 approx, looks like a fish); A40 vs A51 king classifiers (p. 14 l. 9 / p. 15); O42 Q3 D36 N35 I9 (p. 12 l. 13) probably šsp "receive", no entry cites the line.
- A word whose Glossaire entry does not cite its line was given the same word's entry by copy (as sinuhe-03 did), e.g. ꜥḥꜣw "arme de jet" p. 13 l. 2; these are listed in drafts/sinuhe-04/third-pp1213.json "glossaire_pass2".
Decided meanwhile: established as above; the next firing drafts sinuhe-04.

## 2026-12-12 · sinuhe-04 published — points for the owner
- Decree heading (U75, p. 15): the cartouche after "son of Ra" reads imn-m-ḥꜣt "Amenemhat" without doubt (Maspero reads it so), though the other names (Kheperkare, Ankhmesut) are Senwosret I's. Kept as printed with (?) and a note that it is probably a slip of the copy; rule 5b not applied, since it would replace a whole name, not correct one sign. Owner may rule.
- Misprint readings applied (5b): w285 printed s-w-wn·k read smwn·k "surely (?)" after Maspero's samounou (irregular: smwn is normally enclitic; noted); w390 a lone n between sb·sn and wi not read (a misplaced sḏm·n·f would make no sense). Both stated in the notes; nothing changed in the source.
- One printed sign (coded N36, approx) in minb "axe" (×2) and in the word after it at p. 13 l. 2 is read mn throughout (the gaming board Y5 without its pieces, as one reader saw it): minb "axe (?)" against Maspero's "lance", and mniw·f "his herdsmen (?)" with mryw·f "his partisans" as the alternative. The established sign codes were not changed; a recode N36 → Y5 for these three is the owner's call.
- ḫrt / ẖrt: the ring-spelled word (p. 12 and p. 14 l. 9, nḏ ḫrt "ask after the condition of") is keyed ḫrt, kept apart from ẖrt (written with T28 in every published use). The two reviewers had chosen opposite keys; the sign argument decided.
- nsywt (p. 12) keeps a y the print never writes; it could instead be filed under nswt. Kept meanwhile.
- Least certain: šꜣw ḥry (U2) against Maspero's ḥr·i; the couplet sḥw … ptr smn dyt gr (U3–4) and rḫ nt pw mi wꜥ (U9); ꜥḥꜥ·tw (PR) impersonal; dꜥbt "cleansing (?)" (U51, on Maspero); sfn / dqr read transitively as relative forms with the god as subject (Maspero has both intransitive); ṯꜣst "pronouncement (?)"; nnw read nni "weary" from the classifier only; dpw tp·s m nswyt (dpw Maspero's conjecture).
- Two drafters and two reviewers per pass worked on halves of the part in parallel to fit one firing; the halves were checked together by selfcheck and the validator.
Decided meanwhile: published as above.

## 2026-12-12 · sinuhe-05 published — points for the owner
- Remembered wording: pass 1 rebuilt 16 clauses of `i` and pass 2 three more (the decree and Sinuhe's answer are among the most translated passages); the glossary had none left.
- Misprint rule (5b) applied once: w288 (p. 18 l. 5) is printed ḏd·f; read ḏs·f "himself" (no speech follows; Maspero "lui-même"). In this type the bolt and the hand D46 look alike, so the sign may be a misidentified bolt rather than a misprint; if a look at the page confirms the bolt, w288 could be recoded O34 in the established file and the misprint note dropped.
- Forearm codes: the established file codes the forearm of rdi/di as D36 at w313, w414, w476 and w490 (read di/dd by sense in the units); sinuhe-02–04 and w296 here recoded such forearms D37. Codes not changed in this firing; a recode is an upstream (established-file) change for the owner.
- D35 N35 is read as the negation n throughout (U10–12, U32), as in sinuhe-04, though it is the usual writing of nn and the future sense ("will not") fits nn better; the house rule n sḏm·f = past clashes in U11. Needs one ruling for the whole work. Kept meanwhile.
- nḥḥ (U32): the bird is coded G1 (ꜣ) but read as part of nḥḥ by the word; if it is the guinea-fowl G21 the problem goes away. Worth a second look at p. 17 l. 13.
- Least certain readings, all marked (?): the end of the decree (w87–94: nꜣ + ꜣw split of Maspero's nâîou; mḥꜥ keyed mḥi; ḏr·k "your wrapping"); iwnw "pillars" for Maspero's anouou (sign coded O26 approx, looks like O28); nwyw "mourners" (O40 read as w); msgt "sledge"; ḏꜣtyw "dependants" (bird value ḏꜣ is Maspero's); rwd·i "go away" (lion E23 cannot give Maspero's aoudou); qmd "contrive" against Maspero's "s'affliger"; šd group I1 K1 D36; ꜥꜣ "great thing" with the A2 classifier (U46-ish, w333–334).
- `say` is inconsistent across published parts for s "man" (se/es) and rdwy·i (redwii/reduii); not settled here.
Decided meanwhile: published as above.

## 2026-12-12 · sinuhe-06 established (pinned) — points for the drafter and the owner
- The part runs p. 20 l. 3 – p. 24 l. 1 (parts.json said pp. 19–23). sinuhe-07 starts at O1 D21 X1 D54 A1 ("pr-", Sinuhe's going out) on p. 24 l. 1.
- "s 4" (p. 20 l. 12, p. 21 l. 1): the type shows five strokes after the man; read as the stroke of s plus 4 set two over two, as Maspero's Glossaire prints fadouou. A reading of two high over three low (dual + plural) was considered and set aside. The `say` must give the number word (numbers rule).
- Glossaire ꜥḥꜥw.i (p. 24 l. 1) against the type's .f: established as printed (.f); the drafter's note should say Maspero's Glossaire has the first person.
- p. 22 l. 11 D36 S29 N35 Z2: Maspero runs sššwt and this group together as "sashashouitou-sounou" and gives the D36 no value; kept as its own word, for the drafter to read (ꜥ.sn?).
- p. 22 l. 8: the first sign (a horseshoe lying open to the left, V20 approx) and the word are uncertain; Maspero files it under "Lecture incertaine" (cri, clameur).
- Least certain readings: p. 20 l. 10 the classifier of irwt.f (B1 approx); p. 20 l. 11 the hooked sign under D36 in mꜣꜥ.i (G43 approx); p. 22 l. 1 dm (D46 G17 X1 T30 A2) and the gr | n split; p. 23 l. 2 F36 in sꜣw; p. 23 l. 6 the T14 in mꜣtnw; p. 23 l. 8 D35 D36 A2 I9.
- Code families settled across the four pages (one third reader per page; the coordinator unified where they clashed): G17 owl vs G43 quail by head and tail; lying hand D46, knobbed bar D52/D53 in bꜣḥ, flat knotted base Y1, vertical knotted stroke Z1; looped cord V13 (one sign), sfḫ classifier V12; standing bow-holder A24, man walking with staff A21, seated figure on chair with flail A51; D37 only for rdi/di; wꜥ harpoon T21.
Decided meanwhile: established as above; the next firing drafts sinuhe-06.

## 2026-12-12 · sinuhe-06 (draft + publish)
- **S29 called "the bolt" in published sinuhe-05** (units 8, 11 and 22 of sinuhe-05.json): the folded cloth S29 is not the bolt O34. Fixed throughout sinuhe-06 and added to conventions; sinuhe-05 is published and was left as it is. Decided meanwhile: nothing changed in sinuhe-05; a later correction pass (or the owner) can fix the three notes.
- **n sḏm·f with future sense** (sinuhe-06 U28, U64; D35 N35 / D35 alone): standard grammar would expect nn for a future. Kept as n, waiting on the owner's ruling on D35 N35 (2026-12-12 above).
- **Least certain readings in sinuhe-06:** ḥḏ·n·tf (w78; the "tf" group as in n tf m ẖt·i); dm·n·i with no m printed (w54); ḫm·n wi "I did not know myself" (·i unwritten); ḫnmw "breathing hard (?)" (U18); m irt·k sp sn "Do not act so (?)! (Twice.)" (U29; t and ·k do not suit the negative imperative well; Maspero's "when you do it a second time" given in the note); the menit/sistrum stretch w282–w290 with the sššt·sn join; F36 read smꜣ "united (?)" against Maspero's sꜣw; mḏyt "outcry (?)" for Maspero's "lecture incertaine" word (p. 22 l. 8); m + pwt split (w328).
- **Restored flags, fn 6 p. 23:** checked on the scan: Maspero's footnote prints only the seated man A1 as the supplied classifier of sꜣ-mḥy; A21 is not restored.
Decided meanwhile: published as above; the next firing establishes sinuhe-07 (Maspero pp. 23–26 per parts.json; it starts at p. 24 l. 1 with pr-).

## 2026-12-12 · sinuhe-07 established (pinned) — points for the drafter and the owner
- The part runs p. 24 l. 1 – p. 25 l. 9 (parts.json said pp. 23–26; p. 26 is blank). It ends the story with the colophon; when sinuhe-07 is published the work is complete.
- Maspero's type prints one plain forearm for both ꜥ (D36) and the rdi/di arm (D37); the re-reader coded by position and the earlier parts' rules (classifier arm D36; rdi/di/dd D37). The drafter should read every forearm by sense.
- Least certain: p. 24 l. 6 the seated figure with a forked object (A40 approx) closing ꜥrt.f; p. 24 l. 11 the lion-with-bar group (E23 approx; Maspero's fn 5 calls his own reading uncertain); p. 24 l. 9 the flower-and-bud sign in ḥnkyt (M2 approx); p. 24 l. 12 the food classifier X4 (approx); p. 25 l. 5 w8 the plain rectangle in khounouît (N37 approx, O39 possible); p. 25 ll. 2–7 the tomb and officials passage, where the word division is the third reader's; p. 25 l. 4 pr | ir split (Maspero cites both parou and irou); sꜥḫꜣr (?) p. 25 l. 6 with no k sign where Maspero reads sâkhakarou.
- p. 25 l. 2: the title G17 D21 (imy-r) is Maspero's restoration from the Cairo ostracon 5629 (fn 4); established with plate OC and restored.
Decided meanwhile: established as above.

## 2026-12-13 · sinuhe-07 (draft + publish) — the story is complete
- **Least certain readings in sinuhe-07, all marked (?):** the workmen and the house w143–w160 (ḥrt "necropolis (?)", ḏꜣt tꜣ, dd·i "which I gave (?)" — the passive participle "which are given" fits the sense better but the seated man after a verb is ·i everywhere else in this part; the note gives both); ir n·i … ḫnt-š "garden (?)" (N37 read š, after Maspero's khounouît); ḏꜣꜥ·kwi "I was shaved (?)" (bird read ḏꜣ only from Maspero's zâou, as sinuhe-05's ḏꜣtyw); brwt "builders (?)" for the lion group of p. 24 fn 5; ṯtḥw "surveyors (?)"; sḏꜣwtyw "sealers (?)" for the incense-cup group of p. 25 fn 2; sšr "linen (?)" against Maspero's shasou "qualités".
- **ḥswt, p. 25 fn 7:** Maspero prints the word complete but does not say which signs he supplied, so no sign carries a restored mark. Decided meanwhile: unmarked; the note says so.
- **Numbers:** sp ḫmt "three times" and sp fdw "four times" (p. 24 l. 12) are said as words (khemet, fedu); no published Sinuhe part carries num/numNote fields on a word, so none were added. If the owner wants the popup fields, all parts (sinuhe-05 psḏt, sinuhe-06 fdw, sinuhe-07) need them together.
- The owner's open ruling on D35 N35 (2026-12-12) and the S29 "bolt" notes in published sinuhe-05 still stand; nothing in sinuhe-07 depends on them.
Decided meanwhile: published as above. With sinuhe-07 published, every part of the work is published; DONE written in the same firing.
