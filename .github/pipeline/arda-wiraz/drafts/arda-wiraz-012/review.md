## Pass 1

Reviewer pass 1 (adversarial). What was checked:
- Every unit's `t` and `w` against Haug's Roman, word by word, and against the packet's settled spellings. In all 24 units the number of groups equals the number of words. Every sentence from 22.1 to 27.7 appears once (41 sentences, checked by script against source/established/arda-wiraz-012.txt).
- `t` against the transcription rules: capitals, hyphenated clitics, ī written apart, the figures XV and I read out, Haug's superseded readings (khadûk, khadû-, kârḍ).
- The final stroke: khûnŏ xōn hwn', gardanŏ gltn', vashtamûntanŏ OŠTMWNtn', dâḍ-pasukhôîh dʾt-pshw'yh (ô before the ending, as with lwbʾn'ʾn). There is no stroke where Haug has none: aêtûn ʾytwn (§23.8, §23.9), Amerôdaḍ keeps the settled ʾmwrdt.
- `l` against `t`, and `l` against `i`. Every grammatical label in the notes. The cross-references §1.10, §1.11, §6.2, §18.6, §19.2, §19.7, §19.8, §20.5 were checked against the published drafts.
- The sense against Haug's English and his footnotes on n155–n160. Then a script search for every 3- and 4-word sequence of his English that survives in `l` or `i` (scratchpad/aw12/ngram.py).
- Consistency with parts 010 and 011: the question formula, the answer frame "Srōš the righteous and Ādur the god answered, “This soul is that of the wicked man who on earth …”", and the house renderings.
- `p` against Haug's indents. On n155–n160 he indents 22.1, 22.4, 22.5; 23.1, 23.4, 23.5; 24.1, 24.4, 24.5; 25.1, 25.3, 25.4; 26.1, 26.3, 26.4; 27.1, 27.3, 27.4. The draft's `p` matches every one.
- The advisory and "about".

I looked at the page type for: zafar (n155, line 2) against zôfar (n150, line 6); affûnḍ (n155, line 2); jalḍ (n156, the first group of line 8); shêdayyâ-yazakîh (n158, line 7) against the form in Haug's footnote. I also read the footnotes on n156 (23.6,17), n157 (24.2,6), n158 (25.2,9 and 25.6,10) and n159/n160 (afrayâ, "or afrâk"). The edits were made by scratchpad/aw12/edit1.py and edit2.py (/tmp/claude-0/-home-user-Lectorium/3fc016c4-7335-586c-b329-4d200089e5fe/scratchpad/aw12/).

### Changes

1. 25.6 · w, n · major · `dēw-yazagīh` was written ŠDYA-yzkyh. Haug prints shêdayyâ-yazakîh. His footnote (25.6,10) says the printed form is found in H6, K20 and K26, "but often written" in another form, which he reads shêdâ-yazakîh. In the type the printed group has one more of the y/d strokes than the footnote's form. So the text has ŠDYYA, the Aramaic plural šēdayyā, and ŠDYA is the variant. · Changed to `ŠDYYA-yzkyh`. The note now says this and gives the plural.
2. 23.5–23.6 · n · major · The note said that ǰūd "is read ǰūd today". That rested on later scholarship, not on the type or on Haug. It also gave Haug's sense as "devoured, from Persian", but his footnote compares a Persian verb meaning 'to gnaw'. · In the type, the middle letter of the group (n156, line 8) is the short letter that also writes w. It is not the tall l of ʾwlwl in the line above, so ywt stands. Haug's footnote also gives juḍ / jud / juda from H18, and Sanskrit khâdanti. The note now gives that evidence.
3. 22.1–22.3 · n · major · The note said that zafar is the maw of a damned soul, "where a good creature has dahān (§19.2)". But in §19.2 the mouth is a damned man's, and in §23.3 it is again a damned soul's, and both have dahān. · Rewritten: zafar is the word kept for evil beings, and the text does not hold to it. The note also records what the type shows: zpl here has no w, and zwpl in §18.6 has it.
4. 25.1–25.2 · l · major · "whose (the) vermin feet … ever (was) chewing, and one from (the) other ever (was) severing" gave a progressive passive that does not exist. The verbs are past transitive with xrafstar as the doer. · Changed to "whose feet and neck and middle (the) vermin ever chewed, and one from (the) other ever severed."
5. 22.7 · i · minor · "counts as a sin of fifteen and a half" kept Haug's "it is a sin of fifteen and a half". · Changed to "and each time he did it, his sin weighs fifteen and a half tanāpuhrs." The number itself cannot be rephrased.
6. 22.7 · n · style · "the life the word once forfeited" was garbled. · Changed to "the word means 'forfeit of the body', the penalty it once carried".
7. 22.1–22.3 · n · minor · "daštān … here the blood itself, as in §20.5". In §20.5 the word is the state of menstruation, not the blood. · Changed to "daštān is menstruation (§20.5), here the blood itself".
8. 22.1–22.3 · i · minor · "a man into whose maw they kept pouring" followed Haug's sentence shape ("a man, into whose jaws they ever pour"). · Changed to "I saw the soul of a man. Into his maw they kept pouring …".
9. 23.1–23.2 · n · minor · "In the next pit of hell" added a pit that the text does not have. · Changed to "Still in hell".
10. 23.7–23.8 · l, n · minor · `l` "so slight was" turned tarīh, a noun in -īh 'contempt', into an adjective. · `l` now reads "and-to-him … so (a) contempt was". The note now says that tarīh is a noun, and glosses "to him … was contempt".
11. 24.5–24.7 · l · minor · "to (the) men of others": mard is singular. · Changed to "to (the) man of others".
12. 25.1–25.2 · i · minor · "tearing them apart limb from limb" added limbs. The Pahlavi has ēk az did, 'one from the other'. · Changed to "and kept wrenching each part away from the next", which avoids Haug's "one from the other".
13. 25.1–25.2 · n · minor · The note said that ēk az did "is the phrase of §1.10". §1.10 has ēk abāg did. It also left out that §6.2 marked the reading of ēčand uncertain. · Changed to "built like ēk abāg did 'one with the other' of §1.10", and the §6.2 caveat was added. ǰūd now points to the discussion at §23.6 and to Haug's juda here.
14. 25.4–25.5 · i · minor · "These are the souls of the wicked who" was Haug's frame word for word ("These are the souls of those wicked ones who"). "only one shoe" was his footnote's phrase. · Changed to "These souls are those of the wicked who on earth went about in a single shoe," on the model of the house frame in 011.
15. 26.1–26.2 · i · minor · "drawing her tongue out and back over her neck, and she hung" added "out and back", and "her neck and she" followed Haug. · Changed to "who kept dragging her tongue across her throat, and who hung there from the empty air."
16. 26.4–26.5 · l, n · minor · `l` "beyond thought" reads in English as 'unthinkable'. tar menīd is 'thought across', that is, despised. · `l` now reads "across (was) thought". The note says 'thought across, past', and adds that kē without -š is the doer here.
17. 27.1–27.2 · i · minor · "dirt and ashes with a grain measure … handing it to him to eat" kept Haug's "dust and ashes, with a bushel … gave it him to eat". · Changed to "measuring out dirt and ash by the grain measure and the pail, and kept handing it over as his food."
18. 27.6–27.7 · i · minor · "he mixed water into the wine(?) … grain, and sold it" followed Haug's "he mixed water with wine … grain, and sold them". · Changed to "he watered the wine(?), put dirt in among the grain, and then sold it to people at a heavy price;".
19. advisory · lede · minor · "a man made to … cook and eat his own child" said he was forced. The text says that he cooks and eats it (puxt, xward, past, his own doing). · Changed to "a man whose maw is filled with menstrual blood and who cooks and eats his own child".

Counts: major 4 (1, 2, 3, 4); minor 14 (5, 7–19); style 1 (6).

### Drafter's flags: judged
- **zafar zpl vs zofar zwpl: confirmed on the type.** In n150, line 6, zôfar has a short downward stroke (w) between the S-shaped z and the p-loop. In n155, line 2, zafar runs straight from z into p. The note now says so (change 3).
- **ǰūd for jalḍ (§23.6, §25.2): kept, with new evidence** (change 2). The type has the short letter, not l. Haug's own footnotes give juḍ / juda from H18.
- **akanxt(?) §24.2: kept.** Haug's akankht is ʾ-k-n-kh-t, so ʾknht is right. His footnote (24.2,6) has "or akûkht; compare Pers. … 'a hook'", which is what the note says.
- **dād-passoxīh(?) §26.5: kept.** The final stroke before -yh follows Haug's ô. His footnote ("literally: … made justificatory replies") fits 'law-answering'. The (?) stays.
- **ās(?) §27.6: kept as uncertain.** Haug takes it as 'wine'. No other reading can be made sure from the type or his notes.
- **Word-signs.** PLG nēm (pelag): confirmed. It matches the letters and Aramaic/Hebrew plg 'divide'. YMYTWN- (yemîtûnam), HPLWN- (khefrûnḍ), OPLA (afrayâ; footnote "or afrâk"), MZBNN- (mazdûnḍ): confirmed. Each matches Haug's letters by the table's patterns and its Aramaic root. APWN- (affûnḍ): kept as the best reading. The group on n155, line 2 shows a p-loop and the w/n strokes with no y. ŠWCLWN- (shôchrûnḍ): kept as uncertain. Its letters follow Haug, and the note says so.
- **New spellings plznd, dlʾyʾn, tlyh, hwzwʾn, ptmʾyynd, dʾt-pshw'yh: accepted.** Each follows Haug's Roman (farzand, drâyân, tarîh, hûzvân, paḍmâyînd, dâḍ-pasukhôîh) and the settled patterns. ŠDYA-yzkyh was corrected (change 1).
- **OŠTMWNtn' §27.2: confirmed.** It is Haug's vashtamûntanŏ, with its stroke.
- **1-cnd for "I chand" §25.1: accepted.** Haug prints the figure as a capital I, as with -ē elsewhere. The first ēčand keeps the settled ʾycnd.
- **Unit §26.4–5 at 31 words: accepted.** §26.4 is only the six-word answer formula, which is joined to its sentence everywhere in the work.
- **kârḍ §24.7: accepted** as a clear misprint for karḍ. `t` and `w` have kard krt, and the note says so.

### Findings refused
- **"I saw the soul of a man/woman", "the soul of that wicked man who" (`l`), "What sin was", "hunger and thirst", "hair and beard", "husband and master", "by the breasts to hell", "dust into grain", "from the good", "now this soul" match Haug.** Refused. Each is the word-for-word rendering of the Pahlavi in `l`'s fixed literal style, or is the house question formula from 010/011.
- **"fifteen and a half" (`i` §22.7).** Refused. It is the number.
- **frazand: MacKenzie may have frazend.** Not changed. Haug's farzand and the letters plznd allow frazand, and I am not sure enough of the alternative to overrule them.
- **rēš 'beard' could be rīš.** Not changed, for the same reason. Haug has rêsh.
- **ēčand written ʾycnd as one group, although the type here has two.** Not changed. It is the settled spelling, and the note says the type has two groups.
- **tanāpuhr vs tanāpuhl.** Not changed. Haug has tanâpûhar, and the letters are the same.
- **"about".** Checked and kept.

### Left open
- APWN- (puxtan) and ŠWCLWN- (appurdan): the letters come from Haug's Roman. The type cannot be read letter by letter at this resolution.
- did (TNYD) remains open, as in conventions.md.

## Pass 2

I re-read units.json whole after pass 1, field by field (t/w/l/i/n), with the advisory, and again checked the notes I had changed and every (?) reading. I checked all 56 gloss entries against the text and the notes' (?) marks, and against glossary-base.json. I also checked by script that every lowercased `t` form is either in glossary-base.json or in gloss.json. None is missing, no gloss key is absent from `t`, no new key repeats a base entry, and no entry states a spelling. Script: /tmp/claude-0/-home-user-Lectorium/3fc016c4-7335-586c-b329-4d200089e5fe/scratchpad/aw12/pass2.py.

### Changes
1. mīram · gloss · major · The entry was filed under "mīrdan", a form that does not exist, and gave the ending as "-ām/-am". · Changed to "murdan, mīr- — to die (present 1 sg.: 'I die')", the house lemma.
2. 27.6–27.7 · l, i, n · minor · appurd stood unmarked in `l` and `i`, although the note says its word-sign (Haug shôchrûnḍ) is not sure, and the gloss marked it (?). · Marked "robbed(?)" in `l`, `i` and the note, so the units and the gloss agree.
3. appurd · gloss · minor · The entry had no lemma ("apparently a past stem"). · Changed to "appurdan, appar- — to rob, carry off by force (past: 'robbed') (?)".
4. ǰūd · gloss · minor · The entry carried (?), but the units do not mark the word uncertain. Pass 1 found the reading supported by the type and by Haug's footnotes. · Changed to "ǰūdan — to chew, gnaw (past: 'chewed')".
5. drāyān · gloss · minor · The entry carried (?), which the units do not, it had no present stem, and its form label was vague. · Changed to "drāyīdan, drāy- — … (participle in -ān: 'babbling')", without (?).
6. abāyišnīg · gloss · minor · "'fit to be cherished'" was this part's `i` wording, which pins the entry to a line. · Removed.
7. kasān · gloss · minor · "'persons, others'" was pinned to §24.7. · Changed to "'persons, people'".
8. duzdīd · gloss · minor · The present stem was missing. · Changed to "duzdīdan, duzd-".
9. sālār · gloss (__broaden__) · minor · The base entry has 'chief, commander, leader'. §26.5 needs a husband's standing over his wife. · Broadened: old entry + " · master, lord".
10. wišād-dwārišnīg · gloss · style · dwārišn was glossed as plain "going". · Now "dwārišn 'going', of the wicked", in line with ēw-mōg-dwārišnīg and §1.11.

Counts: major 1 (1); minor 8 (2–9); style 1 (10).

### Checked and accepted
- The glosser's lemmas from knowledge: paymūdan, paymāy- ✓; wizārdan, wizār- ✓; āwixtan, āwēz- ✓; puxtan, paz- ✓; frōxtan, frōš- ✓; kašīdan, kaš- ✓; menīdan, men- ✓; gumēxtan, gumēz- ✓; kandan, kan- ✓.
- mēzišnīg and the two -dwārišnīg compounds are analysed correctly (-išn + -īg).
- akanxt, dād-passoxīh and ās keep (?), as in the units.
- Plurals in -ān are entered under the singular (tanān, zanān, xrafstarān, kasān), as in earlier parts.
- Known entries that already cover this part's use: ēstād (after a participle), hišt, stānēnd, xward (drink), dāšt, abgand, garān, kē-šān, ēčand (with its (?)), did. These were not broadened.

### Findings refused
- **ǰūdan has no present stem.** Not supplied. I cannot give one with confidence, and inventing one is worse than leaving it out.
- **dēw-yazagīh "yazag 'worshipping'".** Kept. It is a fair analysis of the letters, and no spelling is stated.

### units.json, re-checked
The pass-1 changes read correctly against the text. The (?) readings in the units are akanxt, dād-passoxīh, ās, appurd, and the word-sign letters APWN- and ŠWCLWN-, and each is stated in its note. Group counts are still equal to word counts in all 24 units.
