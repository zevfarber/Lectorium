# mencius-32 (7A.24–46) — review

Reviewer pass. Two passes were made over all 60 units, about.txt and the mencius-32 entries of emend.json. They were checked
against Zhu Xi (KR1h0015_016.txt, 7A.24 to the end of 盡心章句上) and Zhao Qi (KR1h0002_013.txt, 7A.24 to the close of
卷第十三). The difflib collation was redone with graphic variants normalized. The only non-graphic differences in 7A.24–46 are
the two emended places, 三分/三公 (12) and 己/已 (41), as the drafter says. Zhao Qi's text also has the second 孟子曰 of 7A.36.
No modern translation was opened. These passages were checked against memory of the familiar English versions: 7A.24 (觀水),
7A.26 (Yang, Mo, Zimo), 7A.30, 7A.35 (Shun carrying his father), 7A.36, 7A.41, 7A.45 and 7A.46. The Han characters of `w` and
`pas` are unchanged: a script compared them with the drafts copied to /tmp/mr31 before any edit.

`python3 build_mencius.py mencius-32 --check`: every non-glossary gate passes (60 units, 23 passages, 1126 tap-units). Only
glossary keys are missing.

## Emendations: verified
- **unit 12 三分 → 三公**: kept. 'Three parts' gives no sense. Zhao Qi reads 三公 and explains it as 三公榮位. 分/公 is a
  copyist's slip.
- **unit 41 愈於己 → 愈於已**: kept. Zhu Xi's comment 雖止得加一日猶勝不加 and his gloss on the chapter's first 已 (已猶止也,
  unit 38) both read 'stopping'. Zhao Qi's print has 巳, and his comment reads 愈於止.
- Both notes open with the required sentence. The emend.json 'why' texts are accurate, and emend.json was not touched.

## Changes (unit · field · severity · what · done)
| unit | field | sev | what | done |
|---|---|---|---|---|
| 2 | n | minor | "章 … (as 5B.4's 成章)": 成章 does not occur in 5B.4, nor anywhere else in the Mencius. The phrase the note means is the Analects' 斐然成章. | "(as 斐然成章, Analects 5.21)" (house numbering). |
| 15 | w, l, i | minor | 惡知其非有也: the l had an unnamed "(one)", and the i ("who is to know that it is not the borrower's own?") followed the alternative reading Zhu Xi only allows ("或曰…亦通"), drifting toward the old reading he calls wrong. His own reading is that the hegemons themselves never knew they did not truly have it (不自知其非真有). | 知/would (they) know; l "how would (they) know it was not (their) own?"; i "But when they had borrowed it for so long and never given it back, how could they tell that it was not their own?" |
| 57 | w, l, i | minor | 愛 "sparing of / sparing with living things" is the distinctive word of the familiar English of 7A.45. Zhu Xi's sense (愛謂取之有時用之有節) was not in the i. | 愛/(he) is careful with; l "is careful with them … careful with things"; i "With living things the gentleman is careful, taking them only in season and using them with measure, but …". |
| about | — | minor | (a) "Where a man lives shapes his bearing as food shapes his body (7A.36)" went against the units (居 = position, 養 = upkeep, after Zhu Xi) and echoed the familiar English. (b) The 7A.30 clause followed a reading Zhu Xi sets aside. (c) Teng Geng presumed on two things, not one (Zhao Qi: 挾貴挾賢). (d) "Hunger spoils the taste and so can the heart" said that the heart spoils taste. (e) The unchecked claim that "some modern editions and translations count one fewer" (the TLS finding aid numbers all forty-six as Zhu Xi does). | (a) "A man's station changes his air as his upkeep changes his body"; (b) "though, having borrowed it so long, how could they tell it was not their own"; (c) "presuming on his rank and his worth"; (d) "and the heart can be spoiled the same way"; (e) softened to the conditional wording used in mencius-31. |
| 16, 17 (and header) | w | style | 放 'to banish' was left on the glossary default. This part also has 放 fǎng (7) and fàng (59), and mencius-15 states fàng. | 放=fàng in both; the header's readings line was updated. |
| 27 (and header) | n | style | "printed 犬音扶, for 夫音扶" did not say whose slip it is. | "a slip of the transcription for 夫音扶". |
| 48 | n | style | 彼 'it, the Way' was stated as fact, but Zhu Xi has no gloss on it, and Zhao Qi's reading (彼 = ordinary learners) was given only afterwards. | "彼 'it, that', taken here as the Way (Zhu Xi does not gloss it)". The reading is kept: it is the natural subject of 為可幾及. |
| 50 | i | style | "and those who are able follow him" is verbatim the familiar English. | "and whoever has the ability comes after him." |
| 58 | i, n | style | "The wise man knows everything … the humane man loves everyone" is the familiar opening. Zhu Xi's comment is transcribed 仁者固無不受 (受 for 愛), and the note was silent on it. | i "There is nothing the wise do not know, yet what they press on first is what most needs doing; there is no one the humane do not love, yet …"; note adds "(the transcription prints 無不受 for 無不愛)". |

Counts: major 0, minor 4, style 5.

## Checked and kept
- **Drafter's doubts.**
  - 公孫丒 (16) is kept as printed. It is the edition's form here, as at 2B.2 (丒見王之敬) and in Zhu Xi's comments elsewhere. Zhao Qi has 丑. It is graphic and named in the note.
  - 亡 wú = 無 (23): kept. 'Being without kin' is the only sense, and Zhao Qi paraphrases 不知…親戚上下之敘.
  - 彼 = the Way (48): kept and flagged, as above.
  - 犬音扶: flagged as above.
  - 呼 hū against 呼去聲, and 飯 fàn against 飯扶晚反: the modern readings are printed and the notes say so (house rule).
  - 放 fǎng (7) is kept, against the modern fàng of the set phrase. Zhu Xi gives 放上聲 and 放至也, and mencius-03 and -18 print fǎng for the same sense.
  - The second 孟子曰 of 7A.36 (31) is translated as printed, with no mark opened. Zhu Xi's 張鄒皆云羡文也 is given, and the units after it run on unquoted.
- **Readings** checked against every mark of Zhu Xi in 7A.24–46:
  - 為我之為去聲, 放上聲, 惡為皆去聲, 辟讀作譬, 軔音刃, 惡平聲 (15, 22, 27) and 與平聲 (17, 26, 30).
  - 餐七丹反, 墊丁念反 and 舍音捨 / 食音嗣 (23 and 34).
  - 蹝音徙, 樂音洛, 夫音扶 (27, 30, 41), 呼去聲, 畜許六反 and 紾之忍反.
  - 為去聲 (40, 49), 艾音乂, 㡬音機, 彀古候反, 率音律, 更平聲 and 長上聲.
  - 知者之知並去聲, 飯扶晚反 and 歠昌悦反.
- **Grammar claims**, each true of its line:
  - 小 as a verb; 難為水; X之為物也; 為近之; 所惡…者為其…也; 豈惟; 以…為…; 辟若; 猶為.
  - 性之 / 身之 / 假之; 惡知; 之為人臣也; 惡在…是也; 不義與之; 莫大焉; 夫…惡得而…; 有所受之; 視…猶….
  - 何其…也; 豕交 / 獸畜 (noun before the verb saying how); 惟…然後; 云爾; 莫之禁 (pronoun before the verb in a negative); 宜若…然.
  - 為 wèi 'for the sake of'; 引而不發 / 躍如; 以A殉B; 無所不…; 當務之為急 (fronted object with 之); 是之謂.
- **Attributions**:
  - Master Cheng (5, 8, 35, 37, 57), Yang (5, 9, 37, 57), Yin (15, 32, 54, 57), Chen (40), Feng (59) and Lü the Lecturer (13), each as Zhu Xi quotes them.
  - "Zhao Qi, quoted by Zhu Xi" (53, 54) matches 趙氏曰.
  - Every Zhao Qi item was checked against KR1h0002_013, including:
    - 所覽大者意大; 瀾水中大波; 容光小郤; 科欿也; 為己也; 其性中和專一; 以一知而廢百道; 介大也 / 三公榮位; 軔八尺.
    - 假仁以正諸侯; 宿留兾改而復之; 尚上也; 簞食豆羹無禮則不受萬鍾則不辯禮義而受之; 士官主執罪人; 天下乃受之於堯.
    - 王庶子所封食; 居尊則氣髙; 城門不自肻夜開; 形 / 色 as bearing and a woman's looks; 踐履居之也; 加益一日則愈於止.
    - 私獨淑善艾治; 令彼凡人; 彀張也…待彀偶; 殉從也; 挾接也; 巳棄也; 過進不肖; 犧牲不得不殺; 臨民以非已族類.
- **Cross-references**:
  - Analects in house numbering: 5.21 (added), 5.22, 17.21 and 18.2.
  - Mencius: 1A.7, 2A.9, 3A.4, 3A.5, 3B.2, 3B.4, 3B.9, 3B.10, 4A.7, 4A.10, 4A.28, 4B.18, 4B.22, 4B.24, 4B.29, 5A.1, 5A.6, 5B.1, 6A.5–6, 6A.10, 6A.20, 6B.1, 6B.6, 6B.7 and 7A.21.
  - Odes: Fa Tan, Mao 112; Lu Ming, Mao 161; Zheng Min, Mao 260.
- **Quotation**: marks balance in every unit, Chinese and English (script check). No marks are in gloss slots.
  - The runs-on are unquoted, as the header says.
  - Tao Ying's 曰-less questions (26, 28) are bracketed in l and i.
  - The 『』 in 19, 33 and 39 follow the precedent of earlier parts: an inner quotation inside an unquoted continuation takes 『』 (mencius-01 … -30 have many).
- **Lines**: the lines of l match the w line breaks in every unit (script check).
- **House renderings**: 仁義 humaneness and what is right, 君子 the gentleman, 孝弟 filial devotion and deference (弟 tì), 忠 wholehearted, 信 true to their word, 霸 hegemon, 心 the heart, 性 nature (天性 Heaven-given nature).
- **Echo checks with no change**:
  - 7A.24 l and i ("found Lu small" is forced by 小魯; the i differs).
  - 7A.26 i ("went no further than 'for myself'"; "wearing himself away from the top of his head to his heels").
  - 7A.35 i ("thought no more of throwing away the world than of throwing away an old pair of straw sandals"; "stolen off with his father on his back"). The image is the text's, and the wording is not the familiar one.
  - 7A.36 i ("Where a man stands changes his air").
  - 7A.41 l "change or drop the marking-line": 改廢繩墨 forces it, and the i differs.

## Refused / not acted on
- 23 w: the gloss "than (this):" on 焉 carries a colon the Chinese line does not have (人莫大焉亡親戚 is unbroken). It is left as is: it
  marks where the English clause turns. Adding a mark after 焉 would assert a break that Zhu Xi's 罪莫大焉 paraphrase does not
  settle.
- 7A.45 l "is humane to them but does not hold (them) dear" stays: the Chinese forces it.

## For the glosser (beyond the drafter's lists)
- 愛 'to be careful with, to use with measure' (7A.45; Zhu Xi 愛謂取之有時用之有節; Zhao Qi 當愛育之).
- 有 'to truly have' (7A.30; Zhu Xi 有實有也); 歸 'to give back' (歸還也). Zhu Xi's reading is that the hegemons themselves
  did not know (不自知其非真有). Zhao Qi reads it the old way.
- 彼 (7A.41): taken here as 'it, the Way'. Zhao Qi: 'those (ordinary men)', 令彼凡人.
- 章 in 成章: cite Analects 5.21 斐然成章, not "5B.4".
- 放 fàng 'to banish' (7A.31 放太甲于桐), beside fǎng 'to reach' (7A.26, 放上聲 放至也) and fàng in 放飯 (7A.46).
- 介 (7A.28): Zhao Qi 介大也 'great (measure)', beside Zhu Xi's 介有分辨之意.
- 夫 fú (7A.35): the printed 犬音扶 is a slip for 夫音扶. Do not cite it as a reading.
- The bound key 公孫丒 should gloss as 公孫丑, the edition's form at 7A.31.

## Pass 2 — glossary

Glosser wave 9 was reviewed for mencius-29 to mencius-32 together. The method, the glosser's doubts and the list of restating broadens that were trimmed are in mencius-29/review.md, "Pass 2 — glossary". The 7A.24–46 entries (瀾 照 孳孳 蹠 楊子 墨子 摩 頂 子莫 三公 軔 公孫丒 餐 墊 桃應 蹝 訢 范 垤澤 拘 朞 拙 殉 滕更 鋭 緦, and the broadened 放 fǎng / fàng, 取, 介, 有, 歸, 已 at 7A.39, 愛, 彀, 率 lǜ, 幾 jī) are right in sense and pinyin, and their quotations are verbatim and in the right chapters. The notes on 三公 (emended from 三分), 呼 hù / hū, 豕 and 柳下惠 agree with the entries. units.py is unchanged.

| Key | Where | What was wrong | Done |
|---|---|---|---|
| 滕更 | 7A.43 | "Zhu Xi: 更平聲, Zhao Qi, quoted by Zhu Xi: …" joined two labels with a comma | separated with ";" |
| 棄 | 7A.29, 7A.35 | 'to abandon, to cast off' repeated the entry, and the 7A.35 phrase was added with no sense | "'abandoned' (棄井 'an abandoned well', 7A.29; Zhu Xi: 猶為自棄其井也)" |
| 當 | 7A.46 | 'to be in line with' given twice (6B.8, 7A.46) | 7A.46 now "dāng 'what ought to be'" |

`python3 build_mencius.py mencius-NN --check` passes for NN 01..32 after the fixes.
