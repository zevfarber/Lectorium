# mencius-13 (3B.1–4) — review

Reviewer pass, two passes over all 19 units, about.txt and the mencius-13 entry of emend.json, against
Zhu Xi (source/kanripo/KR1h0015_012.txt, lines 286–371) and Zhao Qi (source/witness/KR1h0002_006.txt,
lines 12–114). An earlier review was cut off. units.py was checked against HEAD before starting and was
identical, so nothing had been half-changed. Collation redone with difflib (Han characters only,
commentary stripped). The differences are exactly the drafter's graphic list (宐/宜, 為/爲, 徃/往 both ways,
乘/乗, 告/吿, 彊/強, 潔/絜, 嘗/甞, 毁/毀) plus the emended 己 (Zhao 已). There is no sense-changing variant.
No modern translation was opened. 3B.1 (枉尺直尋), 3B.2 (大丈夫; 富貴不能淫…) and 3B.3 (鑽穴隙) were checked
against memory of the familiar English versions.

Line check (script): in every unit the lines of `l` equal the `^` breaks + 1. Each `l` line was read
against its stretch of `w`.

Polyphones were checked against every Zhu Xi sound note in the stretch: 王去聲, 䘮去聲, 夫音扶, 與平聲, 乘去聲,
彊上聲, 女音汝 (×2), 為去聲 (3, 12, 13), 舍上聲 (3, 12), 比必二反, 焉於䖍反, 冠去聲, 傳直戀反 (×2), 質與贄同,
盛音成, 繅素刀反, 皿武永反, 妁音酌, 隙去逆反, 惡去聲, 更平聲, 乘從皆去聲, 簞音丹, 食音嗣, 羨延面反,
可食而食食志食功之食皆音嗣下同, 墁武安反, 子食之食亦音嗣. Every unit states the reading Zhu Xi gives, or
prints the modern reading and says in its note what Zhu Xi's mark is. Fanqie checked: 必二 bì, 於䖍 yān,
素刀 sāo, 延面 yàn, 武安 mán, 武永 mǐng (as the notes say). 隙 去逆反 is left as "a reading now given as xì",
because 隙, like 郤, does not follow the regular reflex. 音酌 gives zhuó, as the note says.

## Emendation — verified, kept
- unit 4 枉已 → 枉己. The witnesses share the slip. Zhao Qi's text has 枉已, and Zhu Xi's comments as
  transcribed have 屈已 (KR1h0015_012 line 290) and Yang Shi's 枉已其能直人乎 (line 314). Zhao Qi's comment,
  however, reads 己自枉曲何能正人 (KR1h0002_006, the comment on 且子過矣…). 已 gives no sense. The house
  precedent emends 己/已 on sense (mencius-02, -04, -07, -08 2A.7, -10 2B.10, -12). The cross-references
  in the note and the `why` match those entries. The note opens exactly "The print has 已, a misprint for
  己, corrected here." The `w` holds 己=jǐ, and the build's text-after-emends gate passes.

## Changes (unit · field · severity · what · done)
| unit | field | sev | what | done |
|---|---|---|---|---|
| 3 | i | minor | in the Ode, "The drivers keep to the rules …, and each arrow *they* loose": the drivers do not shoot (Zhu Xi: 御者…射者) | "…, and every arrow let fly strikes home as if to split the mark." |
| 3 | l | trivial | "the whole day, and they did not catch" drops the w glosses "(for)", "(yet)" | "(for) the whole day, and (yet) they did not catch one (head of) game." |
| 7 | i | minor | 大丈夫 passage: the chain of infinitives ("To make one's home …, to take one's stand …, to go …; … to be a man whose …") follows the shape of the familiar 1861 version | recast as one relative chain: "A man who makes his home …, takes his stand … and goes by its great Way; who, when his hopes are met, shares …; whose heart … — that is what is meant by a great man." |
| 10 | i | trivial | "a lord's losing his state" drops 家 (l has "state and house") | "his state and his house" |
| 13 | n | minor | "往 is printed here, 徃 elsewhere in the part" is false, because unit 6 prints 往之女家 | "往 is printed here, as in 往之女家 (6); 徃 elsewhere in the part." |
| 13 | n | trivial | "其 stands between 此 and the word it measures" was unclear | "其 stands between the measure, 如此, and the quality measured, 急." |
| 1 | n | trivial | "told, it seems, in the Zuo commentary": Zuo, Duke Zhao 20 (齊侯田于沛，招虞人以弓) is certain | hedge dropped |
| about | — | minor | "named, as every book is, from its opening words, here Duke Wen of Teng": 3B opens with 陳代曰. The title comes from 3A.1 | "named, like the first half, from Duke Wen of Teng, whose visit to Mencius opens Book 3 (3A.1)" (as mencius-09 phrases 2B) |

Counts: major 0, minor 4, trivial 4 (8 changes). The Chinese characters in `w` are unchanged. The collation
script was rerun after the edits.

## Checked and kept
- Every Zhu Xi and Zhao Qi attribution in the notes was checked against the sources and is true. These
  include 小謂小節 / 狹小, 輔致霸王, 志記也, 招大夫以旌…皮冠, the two lines as Confucius' praise, 志士守義者也, 晉卿 /
  晉大夫趙鞅, 鄙賤之工師, 一朝自晨至食時, 範法也/法度, 詭遇 (不正 / 橫而射之), Zhao Qi's 順毛而入…如破, 不習於禮, 比阿黨,
  楊氏 and the 或曰 objection, 從橫之術, 犀首 / 五國相印 / 秦王之孫 / 張儀合從者, 兵革熄, 就爾成德, 輔弼之義, 廣居仁…
  against Zhao's 天下 / 純乾正陽 / 仁義之道, 何叔京, 三月一時, 公明儀賢者, the Record of Rites paraphrase (籍百畝,
  青紘, 繅三盆手, 有田則祭無田則薦), 不實肥腯, 惟辭也, 圭田, 不祭則不宴猶喪人, 晉國解見首篇 (1A.5: 惠王猶自謂晉國),
  魏本晉也, 男以女為室, 泰侈/泰甚, 簞笥, 周禮攻木之工七, 上德之士可以化俗, 禄以食功, and 畫地則復墁滅之.
- Grammar claims: 奚取焉 (question word as fronted object), 此之謂 (之 marking the fronted object), 豈…哉,
  以 = 已 'too' (Zhu Xi 以巳通太也, 巳 as transcribed), 何以…為, 未嘗不. All are true of these lines.
- Cross-references: Analects 1.6 入則孝出則弟; 車攻 = Mao 179; 公明儀 in 3A.1; 耒耜 in 3A.4. All true.
- House renderings: 仁義 humaneness and what is right, 道 the Way, 君子 the gentleman, 禮 the rites, 王 wàng
  as a verb, 霸 hegemon. Correct throughout.
- Famous lines: 3B.2's i, apart from unit 7 above, avoids the familiar wording. 枉尺直尋 is "bend a foot to
  straighten a fathom", which differs from the familiar "foot/yard". 鑽穴隙 is "make holes in the wall to
  steal looks". Kept.

## Owner questions
1. Unit 14 傳食 is printed shí. Zhu Xi's marks run 傳直戀反 簞音丹 食音嗣, and the drafter assigns 食音嗣 to
   簞食 alone. Zhao Qi's 傳食於諸侯之國 ('fed in turn at the lords' states') would allow sì. The order of the
   marks supports the draft, and the note says what was decided. Kept.
2. Unit 14 從者 is printed cóng against Zhu Xi's 去聲 (zòng), following the Analects precedent, and noted. Kept.
3. Unit 3 乘 is printed shèng, as Zhu Xi marks it, for 'to drive with'. The note mentions the modern chéng.
   Kept.
4. Modern readings printed against Zhu Xi's marks, each stated in its note: 皿 mǐn (武永反), 妁 shuò (音酌),
   羨 xiàn (延面反), 墁 màn (武安反). Kept, as in mencius-12.

## Glossary notes
(For the glosser. I did not edit glossary_seed.py.) The build's glossary coverage gate passes, so every
key this part uses exists. No entry needs to change on this review's account. If 傳食 is ever read sì
(owner question 1), 食 would need the 3B.4 citation moved under sì.
