# mencius-05 (1B.11–16): review

Reviewer pass on the drafter's `units.py` / `about.txt`. Two passes: every note checked against Zhu Xi
(`source/kanripo/KR1h0015_010.txt`, 26b–30b) and Zhao Qi (`source/witness/KR1h0002_002.txt`, 14b–19b);
Chinese, `l` and `i` compared line by line; polyphones and house renderings compared with mencius-01–04.
Collation re-run (difflib, commentary stripped): the only non-graphic differences are the drafter's three
(2 拯己/已, 8 勿/弗, 18 卷一/卷第二), all noted. No emendation needed; `emend.json` has no mencius-05 entry
and none was added.

`python3 build_mencius.py mencius-05 --check`: every gate passes except glossary coverage (40 missing keys,
the glosser's work in progress).

Counts: **major 2 · minor 4 · style 7.**

## Changes

| Unit · field | Severity | What | Done |
|---|---|---|---|
| 4 · w, n (+ header) | major | 勝 in 不可勝誅 was shēng 'to bear, to be equal to'. The sense is 'cannot punish to the end', the 不可勝X pattern of 1A.3 不可勝食, which mencius-01 prints as shèng; QUESTIONS.md's decision meanwhile is shèng for 不可勝X and shēng only for 'to bear, be equal to' (1B.9). | Token → 勝=shèng; note now gives the sense 'to the full, to the end of', says Zhu Xi marks 勝平聲 (shēng, the old reading) and that we give the modern shèng as for 1A.3. |
| 2 · n | major | "Zhu Xi: 係累猶縛也" was wrong. Zhu Xi has 係累縶縛也, and 猶縛結也 is Zhao Qi's. | Now "(Zhu Xi: 係累縶縛也; Zhao Qi: 係累猶縛結也; 累 力追反, léi)", 'to tie and bind'. |
| 5 · n | minor | The note said the second 者 makes the whole list (the old and weak plus the able-bodied) one subject of 幾千人矣, but `l` and `i` give the thousands to the able-bodied alone. | Note now follows l (壯者散而之四方 is the subject of 幾千人矣) and gives the whole-list reading as a possibility. |
| 11 · n | minor | "統 = 統緒 (Zhu Xi)" misread his gloss 創造統緒也, which says 創 = 造 and 統 = 緒. | Now "統 = 緒 'the thread' (Zhu Xi: 統緒也; he then speaks of 垂統緒於後)". |
| 16 · n | minor | 君前臣名 was cited as "the rites" with no source, and "even one's teacher" was stated as part of the rule. | Verified: Liji, 曲禮上 (父前子名，君前臣名). Note now names the Liji and makes "even of his teacher" an observation about Yuezheng Zi, not part of the rule. |
| 18 · l, n (+ header) | minor | The token glosses 孟子 as the book, but `l` said "Mencius, scroll one". The note called 孟子卷一 a "running head", but it is the closing title at the end of the juan. | l → "The Mencius, scroll one."; note → "the closing title that ends the first scroll". |
| 11 · i | style | "If you do good, then among your descendants in later generations there will surely be one who rules as a true king" echoes a well-known modern rendering. | → "Do good, and one day a man of your line will surely rule as a true king." |
| 11 · i | style | In "What can my lord do against them?", 'them' had no antecedent in this unit's i. The note glosses 彼 as Qi. | → "against Qi?" |
| 8 · i | style | "there is one course" echoes a well-known modern rendering ("only one course of action"). | → "I have one thing to propose." |
| 1 · i | style | "When he marched east, the tribes of the west complained; … marched south … complained" stays close to a well-known modern rendering. | → "When he turned east to fight, the Yi of the west grumbled; when he turned south, the Di of the north grumbled: 'Why are we left till last?'" |
| 3 · i | style | "halt the removal of the treasured vessels" echoes a well-known rendering ("stop the removal of the precious vessels"). | → "keep the treasured vessels from being carried away". |
| 15 · w; 16 · w, i | style | "Mencius's" (3 times), where the published parts and this part's own `l` use "Mencius'". | → "Mencius'". |
| 10 · n | style | "one character, two jobs" was wrong as worded, because 去之岐山之下 has two separate 之. | → "the same character in two jobs, side by side". |

## Refused findings and drafter's flags (accepted as drafted)

- **Unit 18 孟子卷一** kept as a unit, since the build has no skip. The note (not Mencius' words, the closing title of scroll 1 of the 集注, Zhao Qi's 孟子卷第二 at this point) and the l/i are now sensible.
- **閒 jiān** (unit 7). Zhu Xi marks 去聲 (jiàn), which differs only in tone. Modern editions read the idiom 閒於齊楚 as jiān, and the note says so. Accepted.
- **尼 nì** (unit 17). Zhu Xi's 女乙反 gives nì, 'to hold back', which is distinct from the ní of 仲尼. Correct.
- **旄 mào** (unit 3). Zhu Xi: 旄與耄同. Correct. Note that 1B.1's 羽旄 (mencius-03) is máo, as it should be.
- **為 wèi in 君所為輕身** (unit 15). Zhu Xi has no tone mark here, but he leaves other clear wèi cases unmarked too (奚為 in units 1 and 16). Zhao Qi's paraphrase 君何為輕千乘而先匹夫乎 supports 'the reason for which', and the note gives the wéi alternative. Accepted. Owner may revisit.
- **End of the first Documents quotation** (unit 1). It is closed after 奚為後我, and the note says honestly that this is an editorial guess. That matches the extent of the parallel in the transmitted 仲虺之誥, where 民望之… is not part of the quotation. Accepted.
- **Liji 君前臣名** (unit 16). Verified (曲禮上) and kept, with a citation added (see above).
- 去之岐山之下 read as 去，之岐山之下 'left, went to the foot of Mount Qi' (unit 10). This is a standard reading, and the tokens, l and note agree. Not changed.
- Unit 1 l "as in a great drought (they) look for clouds": 大旱 is grammatically the subject, but the l is an acceptable literal rendering, and the note explains the 之 construction. Not changed.
- Unit 12 note: "the duke's dilemma … they will do it again" is an inference, not a gloss, but a fair one. Not changed.
- Every other Zhu Xi and Zhao Qi quotation and paraphrase was checked against the sources and is accurate. That includes Fan Zuyu (units 3, 6), Yang Shi and 儀秦 (unit 14), 傳 國滅君死之正也 (unit 13), the 1A.7 cross-reference for 無已 (以已通用…必欲言之而不止也), 屬音燭, 沮慈吕反, 閧胡㺯反, and 三鼎士祭禮五鼎大夫祭禮.
- `about.txt`: every claim is true of the part. No change.

## Owner decisions

1. **勝 in 不可勝X.** I followed QUESTIONS.md's decision meanwhile, so 不可勝誅 is shèng, as mencius-01's 不可勝食. However, the published `mencius-glossary.json` entry for 勝 files 不可勝食 under shēng (勝音升), which contradicts the printed text of mencius-01. This needs unifying one way: either the text goes to shēng in both parts, or the glossary entry is broadened as below.
2. **君所為 wèi** (unit 15), on Zhao Qi's paraphrase. Zhu Xi gives no tone mark.

## Glossary fixes

Entries already in `mencius-glossary.json` are only broadened (full entry, old text kept). Seed-only entries that
this part uses for the first time (沮, 弔, 創, 邑, 皮, 果, 遇, 駕 still carry Analects citations) are rewritten.

- 勝: shèng — to overcome, to win, to outdo; to defeat (齊人伐燕勝之, 1B.10); read shēng 'to bear, to be equal to' (能勝其任 'equal to his charge', 1B.9; Zhu Xi: 勝平聲), 'to the full, to the end of' (不可勝食 'cannot be eaten up', more than can be eaten; Zhu Xi: 勝音升); in 不可勝X 'cannot X to the end' the text gives the modern shèng (不可勝食, 1A.3; 不可勝誅 'cannot punish them all', 1B.12; Zhu Xi marks the level tone)
- 尼: ní — Ni, in 仲尼 'Zhongni', Confucius's courtesy name; read nì 'to hold back, to stop' (止或尼之 'stopping, someone holds him back', 1B.16; Zhu Xi: 尼女乙反; 沮尼皆止之之意)
- 旄: máo — a yak-tail (banners), a pennant of yak-tails (羽旄 'feathers and yak-tails'); read mào, the same word as 耄 'very old' (旄倪 'the old and the little ones', 1B.11; Zhu Xi: 旄與耄同, 旄老人也)
- 閒: jiān — a space, an interval (the edition's form of 間: 閒 'span'); read xián 'leisure'; read jiàn 'to find a gap, to criticize'; to lie between (閒於齊楚 'lying between Qi and Chu', 1B.13; Zhu Xi marks 去聲, jiàn; given in the modern jiān)
- 勿: wù — do not (prohibitive); also a plain 'not' (效死而民勿去 'the people do not leave', 1B.13; Zhao Qi's text has 弗)
- 孟子: mèng zǐ — Mencius: Meng Ke 孟軻, of Zou 鄒, the teacher whose sayings the book records (later tradition gives him a courtesy name, Ziyu 子輿); 孟 his clan name + 子 'master'; the Mencius, the book (孟子卷一 'the Mencius, scroll one', the closing title of the first scroll)
- 死: sǐ — to die; dead; with an object, to die for (民莫之死 'none of the people died for them', 死其長 'die for their elders', 1B.12)
- 反: fǎn — to turn back, to return; to turn over; to give back (反其旄倪 'send back their old and young', 1B.11; Zhu Xi: 反還也); to pay back (民今而後得反之, 1B.12)
- 侯: hóu — a lord, a feudal prince, the ruler of a state (諸侯 'the various lords'); marquis, the rank of the lords of Lu (魯侯, 1B.16)
- 已: yǐ — to stop, to leave off (毁諸已乎 'destroy it, or stop?', 1B.5; Zhao Qi: 止也; 不得已 'cannot stop'); with an object, to dismiss (王曰已之, 1B.6; Zhu Xi: 罷去); final particle, 'and that is all' (而已矣); too, excessively (已甚); 無已 'if there is no stopping', 'if I must speak' (1B.13; Zhu Xi at 1A.7: 必欲言之而不止也); already (乘輿已駕 'the carriage is already yoked', 1B.16)
- 池: chí — a pond, a pool (洿池 'a low-lying pond', a reservoir; 池 'pools'); a moat (鑿斯池 'dig out these moats', 1B.13)
- 見: jiàn — to see; to have an audience with, to call on (孟子見齊宣王, 1B.7, 1B.9); before a verb, passive: 見惡 'to be disliked'; read xiàn 'to appear, to show oneself'; xiàn 'to present (someone) to'; xiàn in 入見 'to go in to an audience' (1B.16; Zhu Xi: 入見之見音現)
- 變: biàn — to change; a change, a transformation; to be stirred, disturbed (耕者不變 'those tilling were not disturbed', 1B.11; Zhu Xi: 變動也)
- 其: qí — his, her, its, their; (at the head of a sentence) perhaps, surely; before a verb, 'shall, will' (后來其蘇 'the sovereign comes, we shall revive', 1B.11); in a rhetorical question, 'how could' (如之何其可也, 1B.11)
- 畏: wèi — to hold in awe, to fear; to be afraid of; to dread, to be wary of (天下固畏齊之彊, 1B.11; Zhu Xi: 畏忌也)
- 轉: zhuǎn — to turn, to turn round; to go round; to shift; to tumble (dying) into (老弱轉乎溝壑, 1B.12; Zhu Xi: 饑餓輾轉而死也)
- 一: yī — one; one proposal (有一焉, 1B.13; Zhu Xi: 一謂一說也)
- 踰: yú — to overstep, to climb over; to cross (踰梁山 'crossed Mount Liang', 1B.15); to exceed (後喪踰前喪, 1B.16; Zhu Xi: 踰過也)
- 沮: jǔ — to stop, to block (a person) (臧倉沮君 'Zang Cang stopped the lord', 1B.16; Zhu Xi: 沮慈吕反, which differs from the modern jǔ only in tone; 沮尼皆止之之意)
- 弔: diào — to condole, to offer condolence; to comfort (the bereaved and wronged) (誅其君而弔其民 'punished their lords and comforted their people', 1B.11)
- 創: chuàng — to make, to found (君子創業垂統 'the gentleman founds the enterprise and hands down the line', 1B.14; Zhu Xi: 創造也)
- 邑: yì — a town, a walled settlement; to build a town (邑于岐山之下, 1B.15; Zhu Xi: 邑作邑也)
- 皮: pí — hide, skin; hides given as tribute (事之以皮幣 'served them with hides and silks', 1B.15; Zhu Xi: the hides of tiger, leopard, elk and deer; Zhao Qi: furs of fox and badger)
- 果: guǒ — in the end, after all; to carry through (君是以不果來 'so the lord did not come after all', 1B.16; Zhao Qi: 果能也); fruit
- 遇: yù — to meet, to come upon; to meet with a ruler who will use one (吾之不遇魯侯 'my not meeting the Marquis of Lu', 1B.16)
- 駕: jià — to yoke, to harness the horses to a carriage (乘輿已駕 'the carriage is already yoked', 1B.16; Zhu Xi: 駕駕馬也)
- 長: cháng — long, length (長短 'long and short'); read zhǎng 'elder, senior; the eldest; to grow; to be older than' (長者 'an elder'; 長 'elders'); zhǎng 長上 'elders and superiors', the officers (1B.12; Zhu Xi: 長上謂有司也; Zhao Qi: 軍率)

The new keys the drafter listed (霓 徯 蘇 拯 係 累 彊 倪 置 閧 壑 廩 庫 充 鑿 築 效 邠 侵 業 垂 統 幣 珠 屬 耆 軻 鼎 槨 衾 卷, and the
compounds 穆公 滕文公 岐山 梁山 二者 魯平公 臧倉 乘輿 樂正子 孟軻) were not yet in the seed when this review was written.
The pinyin they should carry is as in the tokens: 彊 has two readings, qiáng 'strength' (1B.11) and qiǎng 'to force
oneself' (1B.14, Zhu Xi 彊上聲); 屬 is zhǔ (Zhu Xi 屬音燭); 乘輿 is shèng yú (Zhu Xi 乘去聲); 樂正子 is yuè zhèng zǐ.
