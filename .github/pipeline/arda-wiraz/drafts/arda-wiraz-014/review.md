## Pass 1

Reviewer pass 1 (adversarial). What was checked:
- Every `w` group against Haug's Roman, word by word, against the conventions' word-sign table and against the packet's settled spellings. A script printed each `t` word beside its group and flagged every group that differs from spellings.json. In all 24 units the number of groups equals the number of `t` words. All 43 sentences, 33.1 to 38.7, appear once and in order (checked against source/established/arda-wiraz-014.txt).
- The final stroke. It is written only where Haug has -ŏ/-ô: zîyânô zyʾn' (§33.6), yedrûntô YBLWNt' and nikîrishnŏ nkylšn' (§37.7), khûnŏ hwn' and vashtamûntanŏ OŠTMWNtn' (§38.2), and the formula's ʾhlwb', ʾtwr', yzdt'. yedrûnḍ in §38.5 has no stroke (YBLWNt). Haug's footnote 37.7,7 (K20, K26 omit the final stroke) confirms that his print has it in §37.7.
- Past and present: ḍ past (jalḍ, vajârḍ, ramîtûnḍ, hankhetûnḍ, vashtamûnḍ, zektelûnḍ, yedrûnḍ), plain d present 3 pl. (yehabûnd §38.2). `t` and `w` follow both.
- `t` against the transcription rules: capitals, hyphenated clitics (kē-š, kē-šān, u-š, u-šān, ān-iz), -ē from Haug's "-I" (mard-ē, zan-ē, mār-ē, mardōm-ē), the compound ēk-bar, and the lowercase after kū:.
- Superseded readings: khadûînak → ēwēnag, khadûk → ēk, yasharmôk → ahlomōγ, yâtûk- → ǰādūg-, hômanand → hēnd. Each is in `t` as today's reading, and the note says so where it is needed.
- The question/answer formulas against 013: `t`, `w`, `l` and `i` of "U-m pursīd kū: ēn tan čē wināh kard?" and "Gōwēd Srōš-ahlaw ud Ādur yazad kū: ēn ruwān ī ōy druwand …" are identical to §30.3–30.5. "ēn ruwān ī kē?" (§35.3) has the `i` of §26.3.
- `l` against `t`, and `l` against `i`. Every grammatical label in the notes (-š/-šān as doer or possessor against past or present verbs; kē as 'whose', 'by whom', 'to whom'). Every cross-reference was checked against the published drafts: §1.8, 1.11, 1.15, 2.11, 2.25, 4.18, 4.26, 5.8, 6.2, 8.7, 24.2, 25.1, 25.2, 26.2, 28.1, 29.2, 30.2, 30.3, 32.1.
- The sense against Haug's English and his footnotes on n165–n170. Each footnote the notes cite was read on the page: 34.5 (5,11–14, the reading uncertain; gêsûmônd/gês-hômand), 34.6 (6,4 spish, Vend. XVII), 35.2 (2,7 "or lîyâd … 'to chew'"), 36.2 (2,8 "perhaps [ʾy] stands for [1]"), 37.7 (7,8–12 Sanskrit nirîkshya vilokya), 38.7 (7,2–3 Sanskrit barasnûma). A script (ngram.py) then searched for every 3-word sequence of his English that survives in `l` or `i`.
- The type was examined for: mû (§34.5, twice) against mûî (§34.6) on n166; vad (§34.5) on n166; stûn-aê and its footnote on n167; hômanand in §37.4 (n168) against hômand in §32.1 (n164); the line starts and number positions on every leaf, for `p`.
- `p` marks against Haug's indents: every chapter's first unit and every question and answer start an indented line; §34.6, §36.3, §37.2, §37.7, §38.6 run on or start flush. The draft's marks are right.
- Advisory (lede 1 sentence, more 3) and "about". Unit sizes: 7–31 words; the longest (§38.4–38.5) is the answer formula with a long sentence and stays whole.
- Scripts: /tmp/claude-0/-home-user-Lectorium/6f465508-c4c9-554f-a417-71225f0b0c81/scratchpad/aw14/check.py, ngram.py, edit1.py, edit2.py.

### Changes

1. 33.1–33.2 · i · style · "whose tongue a worm was chewing" kept four words of Haug's English in his order ("whose tongue a worm ever gnawed"). · Rebuilt: "I saw the soul of a man with a worm chewing at his tongue, on and on." `l` keeps the literal order, which is the Pahlavi's.
2. 33.4–33.5 · i · minor · "uttered falsehood and lies without end": was is 'much', and "without end" overstates it. · Now "uttered a great deal of falsehood and lying".
3. 33.4–33.5 · n · minor · The note gave Aramaic kaddāḇā as 'lie, liar'. kaddāḇā is 'liar'; the noun 'lie' is kidbā. · Now "the Aramaic kidbā 'lie' (כדבא), from the root kdb 'to lie'; Hebrew has the same root, with z for d, in kāzāḇ".
4. 33.6 · n · minor · "it serves drō, the Lie, the adversary's own principle" made the common noun drō into the demon of the Lie, which is another word. · Now "lying is the adversary's own work, and so it harms the creation."
5. 34.1–34.2 · i · style · "a woman whose whole body the vermin were chewing" kept Haug's "woman whose whole body the". · Rebuilt: "a woman with vermin chewing at every part of her body, without a pause."
6. 34.4–34.5 · l · minor · `l` "and hair (?)" gave no word for wad, so `l` was not word for word. · Now "and hair (of the) …(?)": the gap stands for the unknown wad, as the note explains.
7. 34.4–34.5 · n · minor · The note said most manuscripts "have a word he would read gēsōmand, 'having tresses'". Haug's footnote (5,11–14, n166) says that in place of the four words mû gês va mû all manuscripts but H17, H18 and P have one word, which "might also be read gêsûmônd", and that he takes it as a modern form for gêsû-hômand or gês-hômand. · Rewritten to say that, in his spelling. A clause was added that the type has the shorter group (mw) twice in §34.5.
8. 34.6–34.7 · n · style · The note credited the whole of Haug's footnote 3 to Destur Hoshangji. Only the remark about the Parsis is marked [Dest.]; singeing hair or burning the body is Haug's own suggestion. · Now "reports Destur Hoshangji that … and adds that …".
9. 36.1–36.2 · n · minor · The note did not say why stūn-ē departs from the settled stwn-1 (§2.11). · Added: "In §2.11 Haug prints stûn-I and the word is written stwn-1; here the letters follow his print."
10. 36.5–36.7 · n · style · "a snake, the first of Ahriman's vermin" is a claim the text does not make. · Now "chief of Ahriman's vermin".
11. 37.1–37.2 · l · style · akanxt(?) was "hung(?)" in `l`, but §24.2 has "hooked(?)" in `l` (and "hung(?)" in `i`). · `l` now "hooked(?) stood"; `i` keeps "hanging(?)".
12. 37.1–37.2 · n · minor · (a) "mardōm, usually the word-sign ANŠWTA" was wrong: mltwm is just as common (§6.2, §36.3, §37.4 here). (b) The note did not say why mardōm-ē čand is not read ēčand as in §25.1. · Rewritten. Haug hyphenates the figure to the noun here (marḍûm-I chand, nêshman-I chand), so it is read as each noun's -ē. In §25.1 he prints it apart (nêshman I chand), and there it is read ēčand. mltwm is noted as in §6.2, with ANŠWTA in §38.2.
13. 37.4 · n · style · The claim that hômanand is the same word as hēnd had no evidence behind it. · Added: the type has the same group as hômand in §32.1 (n164 and n168 compared).
14. 37.6 · i · style · "These are the souls of the people who …" is Haug's "These are the souls of those people". · Now "These souls are those of the people who on earth …", which matches the house formula "This soul is that of …".
15. 37.7 · n · style · The note on burd's final stroke now also gives the letters of nigerišn' and says that §38.5 has burd as YBLWNt (Haug yedrûnḍ).
16. 38.6–38.7 · i · minor · "for all his trade he never cleansed himself" made pad pēšag concessive, which the text is not. · Now "and in that trade of his he never washed himself clean."
17. 38.6–38.7 · n · style · Added that §2.25 has khalelûnḍ, HLLWNt, which is why šust has two spellings.

### Decisions on the drafter's flags

- KDBA drō (§33.5), KKA dandān (§35.2), BSLYA gōšt (§38.2). All three are accepted. Haug's kadbâ, kakâ and bisrayâ are the traditional readings of these word-signs, and the senses fit. They are new to the table and to the Aramaic-recognition list (chapters 33–38).
- stūn-ē stwn-ʾy. Kept. Haug prints stûn-aê, and the type shows the ʾy group; his footnote 2,8 says it perhaps stands for the figure 1. Settled stwn-1 comes from §2.11, where he prints stûn-I. The note now says why.
- šust HLLWNst. Kept. Haug prints khalelûnast here (like yetîbûnast YTYBWNst); §2.25 has khalelûnḍ HLLWNt.
- burd YBLWNt' (§37.7). Kept. Haug has yedrûntô, so the final-stroke rule applies, and his footnote 7,7 shows the stroke is in his text. §38.5 has YBLWNt.
- nigerišn nkylšn'. Kept, because Haug has nikîrishnŏ. In §4.20 he has nikirishn and the spelling is nkylšn.
- mōy mw (§34.5) against mwd (§34.6). Kept. Haug has mû twice and mûî once, and the type has the same short group twice in §34.5 and a longer group with a final letter in §34.6.
- HWEnd for hômanand. Kept. It is the same group as hômand (§32.1) on the page.
- wad wd (§34.5). Kept, marked (?) in `l`/`i`. It is Haug's vad, and the type shows w + d. The settled spelling of the read form wad is SLYA. See the report below.
- ahlomōγīh, ǰādūgīh. Accepted. Both are built on settled spellings (ʾhlmwk §1.8, yʾtwkʾn §5.8).
- rišk(?). Accepted with (?). Haug read rîshak, and the type agrees.
- wizārd. Accepted, with the settled wcʾlt. 'Combed out' stays (?).
- lišt(?). Accepted. Haug's own alternative lîyâd 'to chew' is in the note.
- mār kirbīh(?). Accepted as marked.
- akanxt(?). Accepted, with the settled ʾknht, as in §24.2.
- pad nigerišn. Accepted. Both senses are in the note and the evil-eye sense is marked (?). Haug's main English and his footnote, and the Sanskrit version (H18 nirîkshya), support it.

### Findings refused

- 37.4 `l` "these (the) soul(s)" for ēn. I considered changing it to "this". Refused: ēn does not mark number, and with plural hēnd "these" is a faithful `l`.
- 36.5–36.7 `l` "and-he … scuttled" with u-š and an intransitive past verb. I considered a note on it. Refused: the `l` gloss is right in sense, and the pattern was not noted at §29.6 either.
- 38.4–38.5 is a unit of 31 words. Refused: a split would break the house pattern, where the answer formula stays joined to its first sentence.
- Remaining 3-word overlaps with Haug's English ("the soul of a", "wicked man who", "water and fire", "over the fire", "with blood and", "into hell in the") are the house formulas or the only natural English for the words. They were left.
- 33.5 `n` "zūr … above all the false word given against another, false witness". I considered cutting "above all". Refused: it is a fair account of the word's use and does not change the reading.

### Spelling report (one read form, two spellings)

Keeping Haug's print gives these read forms a second spelling in spellings.json alongside the settled one:
- mōy: mwd (settled) + mw (§34.5)
- wad: SLYA (settled) + wd (§34.5). This is a different word in all likelihood. The glossary entry for wad 'bad' does not fit, so the glosser should broaden it with "(?) sense unknown, §34.5", or the owner may prefer to leave this wad out of the glossary.
- stūn-ē: stwn-1 (settled) + stwn-ʾy (§36.2)
- šust: HLLWNt (settled) + HLLWNst (§38.7)
- burd: YBLWNt (settled) + YBLWNt' (§37.7)
- nigerišn: nkylšn (settled) + nkylšn' (§37.7)

## Pass 2

Reviewer pass 2. What was checked:
- Every entry in gloss.json (24 new, 5 under __broaden__) against `t`, `l` and the notes. I checked that each lemma is a real Middle Persian form and correctly built, that verbs stand under the infinitive with their present stem, that the grammar labels are right, and that (?) appears exactly where the units mark uncertainty (gēs, wad, rišk, lišt, kirbīh, wizārd 'comb out', nigerišn 'looking'). Entries were also checked for §refs, "here", and spellings or letters, and none were found.
- A script (cov.py) confirmed that every form of `t` (lowercased, punctuation stripped, hyphens kept) is in glossary-base.json or gloss.json, with no missing and no surplus entries. No new key is already in the base. Each broadening starts with the base entry whole + " · ".
- The base entries for this part's other forms were read against their use here (dāšt, ōzad of fire, pahrēxt, kē-šān with a state verb, hēnd, ēwēnag, homānāg, dāmān and others). Each covers its use, so nothing more needed broadening.
- units.json was re-read whole. check.py still gives equal group and word counts and the right sentence order.
- Scripts: /tmp/claude-0/-home-user-Lectorium/6f465508-c4c9-554f-a417-71225f0b0c81/scratchpad/aw14/cov.py, edit3.py.

### Changes

1. gloss dandān · entry · minor · "teeth (plural)" misnames the grammar: dandān is the singular, 'tooth', also used for the teeth together. · Now "dandān — tooth; teeth".
2. gloss lišt · entry · minor · The verb was entered under the infinitive without its present stem, against the entry format. · Now "lištan, lis- — to lick (?) …".
3. gloss gēs · entry · style · "Haug's reading is not sure" is editorial comment about one passage, and the (?) already carries it. · Removed; the entry is "gēs — lock of hair, tress (?)".
4. gloss ēk-bar · entry · minor · "bar 'carrying'" misnamed the element: it is the agent -bar 'bearer', from the present stem of burdan. · Now "(ēk 'one' + -bar 'bearer', from burdan, bar- 'to carry')".
5. gloss kirbīh · entry · minor · The meaning "in form, in the shape of" gave a noun in -īh an adverb's sense. · Now "form, shape (kirb + -īh); … perhaps for kirbīhā 'in the form of'".
6. 35.3 · n · style · "The question changes" read as if the 'whose soul' question were new; it has come before. · Added "as in §26.3".

### Findings refused

- The mardōm-ē entry says "'a few men'", where `l` has "some men". Refused: both render čand correctly, and the gloss example is general.
- The čand broadening ("some, a few") partly repeats the base's "several, some". Refused: it adds the -ē … čand construction, which the base lacks, and it is harmless.
- 36.6 `i` "spread heresy" for ahlomōγīh kard. I considered "practised heresy". Refused: an ahlomōγ is a false teacher, and the note says so, so "spread" carries the right force.
- The wad broadening keeps "bad, evil" ahead of "(?) a word of unknown sense". Refused for this pass: the old entry must stand whole. Whether this wd should share the key at all is reported to the coordinator (pass 1, spelling report).
