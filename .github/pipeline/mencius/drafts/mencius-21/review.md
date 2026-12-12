# mencius-21 (5A.4–6) — review

Reviewer pass, two passes over all 19 units, about.txt and the mencius-21 entries of emend.json, against Zhu Xi
(source/kanripo/KR1h0015_014.txt, lines 96–262) and Zhao Qi (source/witness/KR1h0002_009.txt, lines 113–200). The
collation was redone with difflib (Han characters only, commentary stripped). The non-graphic differences are the ones
the drafter lists: 維/惟 (2), 䕫夔齊栗 / Zhao 夔夔齋慄 (3), 泰誓/大誓 (11), and the emended places (0, 7, 8; unit 16 also
reads 已 in Zhao). No modern translation was opened. 5A.4 (以意逆志), 5A.5 (天不言, 天視自我民視) and 5A.6 (莫之為而為者)
were checked against memory of the familiar English versions. A script confirmed that the Han characters of `w` and
`pas` are unchanged by this review. Originals were reconstructed in /tmp/mr21/orig/ (the reverse of every edit,
checked against a dump taken before editing).

`python3 build_mencius.py mencius-21 --check`: every non-glossary gate passes (19 units, 3 passages, 1006 tap-units).
The only failures are missing glossary keys, which belong to the glosser.

## Emendations: all four verified and kept
- **unit 0 其客有蹙 → 容**: Zhao Qi reads 其容有蹙, and his comment has 其容有蹙踖不自安也. 客 gives no sense. Kept.
- **units 7, 8 而己矣 → 已**: Zhao Qi reads 而已矣 both times. Kept.
- **unit 16 訓已也 → 己, by sense only**: kept. Zhao Qi's print has 已 too, and his comment 以聽伊尹之敎訓已 has the same
  ambiguous graph. But his print writes 己 as 已 elsewhere (不汚已 in 5A.7, 接待已 in 5B.4, both checked), and 已
  'finished' before 也 gives no clear sense. 訓己 'Yi Yin's instructing him' is the received reading. The note opens with
  the exact sentence and says the correction rests on sense.

## Changes (unit · field · severity · what · done)
| unit | field | sev | what | done |
|---|---|---|---|---|
| 0 | n | minor | "Shun acted for him as Son of Heaven" misstates Zhu Xi, who says Shun acted in the Son of Heaven's business (舜攝天子之事) and never took the throne while Yao lived | "acted for him in the business of the Son of Heaven (舜攝天子之事)" |
| 7 | n | minor | Zhao Qi's 又以其事從而示天下也 was given as "his affairs that follow from it". 從而 is 'and so', not 'following from' | "and by his affairs, and so shows it to the world", with the Chinese |
| 10 | n | minor | "中國 … here, Zhu Xi implies, the capital": Zhu Xi says nothing of 中國 here | 'the central states, as against the far south he had withdrawn to', with Zhao Qi's 南河之南逺地…故言然後之中國 |
| 0 | n | style | 不安貌 rendered "the look of danger" | "the look of unsteadiness" |
| 0 | n | style | Zhao Qi quoted as 放勲堯名; his print writes 勛 | "放勛堯名, writing 勛" |
| 1 | i | style | "He goes out with his own mind to meet the poet's purpose, and only so does he get it": "only" is not in 是為得之, and the shape is near a familiar version | "He lets his own thought go out to meet the poet's purpose: that is how it is grasped." |
| 1 | i | style | 靡有孑遺 rendered "not one escaped alone" (unclear) | "not a single one is left" |
| 18 | n | style | 唐, 虞 "the names of the reigns of Yao and Shun" | "the dynastic names of Yao and Shun" |
| 0, 10, 12, 13 | l | style | the lines of `l` did not match the lines of `t` (16/18, 10/11, 12/15, 10/9). The header promises they do, and earlier parts keep it | `l` re-broken at the `t` breaks, with no change to the wording |

Counts: major 0, minor 3, style 6 (9 rows; 12 edits).

## Checked and kept (findings refused or confirmed)
- **岌岌 jí**: 岌魚及反 would regularly give yì. The modern jí is printed, and the note says so (house practice, as 恝/懟/忸).
- **䕫 kept as printed**: it is a variant form of 夔. The text is Zhu Xi's, and the note gives 夔夔 from his comment and from
  Zhao Qi. The glosser needs keys 䕫 and 䕫夔.
- **Attributions**: every "Zhu Xi:" and "Zhao Qi:" was checked against the sources. Each commentator Zhu Xi quotes is
  given as "X, quoted by Zhu Xi": Yang (12), Zhao Qi and Master Cheng (16), Yin (18). Zhao Qi on 率/普, 自 = 從, 諺語, 齊人,
  丹朱/商均 and 命禄 is verbatim in substance.
- **Grammar claims**, each true of its line: 臣/子 as verbs; 之 nominalising (舜之不臣堯, 瞽瞍之非臣, 益之於夏); 是之謂 /
  此之謂 (object fronted by 之); 以 'to take' + 與 yǔ with two objects; 諸 = 之乎; 也/者 topic markers; 莫之為而為者 (pronoun
  before the verb under 莫); 而 'if' (10); 有 yòu joining numbers.
- **Echo checks with no change:** 5A.5 天不言 (i differs from the familiar wording), 天視自我民視 ("by way of what our people
  see" differs), 5A.6 莫之為而為者 (close shape forced by the grammar).
- **about.txt**: accurate. The four slips, the three chapters and Heaven's giving are stated without overstatement.

## Owner decisions
1. 岌 jí printed against 魚及反 (dictionary reading, noted).
2. Emendation by sense only at 5A.6 訓己 (both prints have 已).

## Glossary notes (for the glosser; glossary_seed.py not edited)
The drafter's NEW KEYS, new characters and "please also note" lists match the build's missing keys exactly. Additions:
- 䕫 needs its own entry ('variant form of 夔', kuí), besides 夔 and 䕫夔.
- 載: two readings in this part (zǎi 'year' 0, 10; zài = 事 3), and in 5A.7 zài = 始. Make it POLY.
- 艾 yì = 治 (艾音乂), beside ài. Make it POLY.
- 祗 zhī (= 敬) must lead or be added: the entry leads with qí.
- 太甲: broaden to the king (Tang's grandson), as the drafter asks.
- 放勲: Zhao Qi writes 放勛.

## Pass 2 — glossary

Glosser wave 7 (110 added, 40 rewritten, 114 broadened; POLY 載) was reviewed for mencius-21 to mencius-24 together. This section has the method and overall findings; the other three parts' sections give only their own fixes. The entries were diffed against the pre-wave seed (/tmp/mg21/glossary_seed.py): 110 new keys and 154 changed, none removed. Each one was read against its tokens in parts 21–24 for sense, pinyin and classical sense only. Every pinyin a unit states (=…) for a changed key appears in its entry. Every Chinese run after "Zhu Xi:", "Zhao Qi:" or "…, quoted by Zhu Xi:" was re-matched against source/kanripo (KR1h0015) and source/witness (KR1h0002), with page breaks, slashes and parentheses stripped. All are verbatim and inside the commentary, not the text. The script also flagged any 曰 between the start of a comment (or its last ○) and the quotation, and every hit was read in place:
- 5A.6, 外丙 / 仲壬 / 太丁 / 太甲: 太丁湯之太子未立而死… is Zhao Qi as Zhu Xi quotes him (趙氏曰), and the entries rightly say "Zhao Qi, quoted by Zhu Xi". Zhao Qi's own wording differs (大丁, 而薨, 皆大丁之弟也). 湯崩時外丙方二歲 is rightly given to Master Cheng (程子曰). 顛覆壞亂也, 典刑常法也, 桐湯墓所在 and 艾治也… follow Zhu Xi's 二說未知孰是 and are his own.
- 5B.1: 遲遲 is rightly given to Yang (楊氏). 5B.4: 獵較 (Zhang 張氏) and 簿 (Xu 徐氏) are rightly given to the man Zhu Xi quotes. 兆猶卜之兆… follows Zhu Xi's 未知是否也 and is his own.
- The Zhao Qi hits (康誥, 于, 示, 攝, 烈, 摽, 僕僕, 莽, 長息) are 孟子曰/孟子言 inside his own paraphrase, so they are his words. 5B.4 烈明法 is his gloss on 於今爲烈.
- 穆公: 以要秦繆公 is Zhao Qi's text of Mencius, and the entry rightly gives it as "Zhao Qi writes 繆公" and not as his comment.

Statements about what a source prints were checked: 大誓 and 尚書篇名 (Zhao Qi, 5A.5), 放勛 (Zhao Qi), 齋慄 (Zhao Qi), 浼 (Zhao Qi's 5B.1), 大丁, 今書牧宮作鳴條, 譈書作憝 and 比去聲 / 使去聲 / 乘去聲 / 與音預 (Zhu Xi). Every broadened published key keeps its mencius-glossary.json text as an unchanged prefix. The unit notes agree with the entries after the fixes listed under mencius-22, -23 and -24. No note was clearly wrong, so units.py files are unchanged. glossary_seed.py was fixed by script (/tmp/mgc21/fix.py).

Glosser's doubts settled:
- Dates: Duke Mu of Qin r. 659–621 BC and Duke Ling of Wei r. 534–493 BC are the standard reign dates and are kept. The 穆公 entry agrees with unit 22/13's note.
- 兄弟 'sisters' (5A.8): right. 兄弟 covers siblings of either sex, and unit 22/10 reads 'sisters'. The wording is fixed (see mencius-22).
- 繫: xì as printed. Zhu Xi marks no reading. The entry's remark that some dictionaries give jì is true and harmless, so it stands.
- 竒 / 宫之竒: 竒 qí is the edition's form of 奇. Zhao Qi's 宮之竒虞之賢臣 is verbatim in the witness, so it stands.
- 艾 left out of POLY: right, because 少艾 in published mencius-20 has no stated reading. yì is stated in 5A.6.
- 行 xìng / 使 shì: the entries give Zhu Xi's 去聲 reading and say the modern xíng / shǐ is printed, as units 21/7 and 24/15 say.

No entry used only in mencius-21 needed a fix.

`python3 build_mencius.py mencius-NN --check` passes for NN 01..24 after the fixes.
