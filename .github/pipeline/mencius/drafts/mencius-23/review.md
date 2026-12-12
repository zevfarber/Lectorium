# mencius-23 (5B.1–3) — review

Reviewer pass, two passes over all 22 units, about.txt and the mencius-23 entry of emend.json, against Zhu Xi
(source/kanripo/KR1h0015_014.txt, from line 262) and Zhao Qi (source/witness/KR1h0002_010.txt). Collation was redone
with difflib. The non-graphic differences are the ones the drafter lists, and each is noted: Zhao Qi has no 也 after
先覺者 and reads 如己 (1), 潰佚 for 遺佚 (2, a slip of his print, since his 2A.9 reads 遺佚 (checked)), 閔/憫, 浼/凂 (2), no
伯一位 (9), no 之 after 平公 and after 王公 (19). No modern translation was opened. 5B.1 (聖之時者, 金聲玉振, the archery
image) and 5B.3 (友其德) were checked against memory of the familiar English versions. The Han characters of `w` and
`pas` are unchanged.

`python3 build_mencius.py mencius-23 --check`: every non-glossary gate passes (22 units, 3 passages, 966 tap-units).
Only glossary keys are missing.

## Emendation: verified and kept
- **unit 1 若已推 → 己**: Zhao Qi reads 如己推. The note opens with the exact sentence.

## Changes (unit · field · severity · what · done)
| unit | field | sev | what | done |
|---|---|---|---|---|
| 5 | n | minor | Zhao Qi's 含五德而不撓 was applied to Confucius' sageliness. Zhao Qi says it of jade (玉終其聲而不細也含五德而不撓也) | "the sound of bronze dies away, but the raised sound of jade is the same from start to finish and never thins — jade, which holds the five virtues and does not bend (含五德而不撓)" |
| 8 | n | minor | Zhao Qi's 今周禮司禄之官無其職 was given as "the Rites of Zhou have no office in charge of salaries". The office is named in the Rites, but its account of duties is lost | "the Controller of Salaries in the Rites of Zhou has no account of his duties", with the Chinese |
| 19 | n | style | Fan's 位曰天位職曰天職禄曰天禄 was given as "office … post … salary", against l's "places … offices … emoluments" | "the place Heaven's place, the office Heaven's office and the salary Heaven's salary", with the Chinese |
| 16 | l | style | `l` had 4 lines to `t`'s 3 | last two lines joined |

Counts: major 0, minor 2, style 2 (4 changes).

## Checked and kept (findings refused or confirmed)
- **錡 qí**: 魚綺反 would give yǐ. The modern qí is printed, and the note says so.
- **去 qù** printed against 去上聲 (the old qǔ 'to remove'), noted (8). **淅 xī** (先歴反). **惡 è** (0), **wù** (8).
- **爾為爾… quoted (2)**: in 2A.9 Zhu Xi calls them Hui's own words (爾為爾至焉能浼我哉惠之言也, checked), so they are quoted.
- **Attributions**: Zhang (4, 17), Kong (4), Master Cheng (4, 15), Yang (3), Xu (11–14) and Fan (19) are given as "quoted
  by Zhu Xi". Every Zhao Qi reading cited was checked verbatim: 夏姫, 頑貪, 避惡亟, 振揚也, the archery reading, 衞人, 王制, 九命,
  象雷震, 未命爲士, 士不得耕, 伯爲次國, 子男爲小國, 兄弟有富貴者, the reading of 5B.3's last sentence, 隱居陋巷, and 舜在畎畝之時堯友禮之.
- **Analects numbers**: 18.3 and 18.4 agree with the house Analects.
- **Grammar claims**, each true of its line: 孔子之謂集大成 (object fronted by 之 before 謂); 也者 topic; 由 = 猶; 入云則入 (the
  quoted word before 云); 貴貴 (verb + object); 非其君不事 (object first as topic).
- **Echo checks with no change:** 聖之時者 ("the one who did each thing in its time"), 金聲玉振 ("the bronze bell sound out and
  the jade chime gather it in"), 其至爾力也其中非爾力也 (close shape forced by the grammar), 頑夫廉懦夫有立志, 友其德 — all differ
  from the familiar wording.
- **English-only quotation marks** in units 3 (l, i) and 19 (l, i) quote a phrase or a spoken word ('come in') where the
  Chinese has no mark. This is natural English, so kept.
- **about.txt**: accurate.

## Glossary notes (for the glosser; glossary_seed.py not edited)
The drafter's lists match the build's missing keys. Additions:
- 食: sì 'food, rice' in 疏食 (19; 疏食之食音嗣), besides sì 'to feed' (15) and shí.
- 頑: Zhao Qi reads 頑 as 'greedy' (頑貪之夫), besides Zhu Xi's 無知覺.
- 振: Zhao Qi's 振揚也 beside Zhu Xi's 振收也.
- 長息: as the drafter says, broaden for 5B.3 (Changxi, who served Duke Hui of Bi).

## Pass 2 — glossary

Glosser wave 7 was reviewed for mencius-21 to mencius-24 together. The method and overall findings are in mencius-21/review.md, "Pass 2 — glossary". Quotations are verbatim and are the man's own words, published prefixes are intact, and units.py is unchanged.

| Key | Where | What was wrong | Done |
|---|---|---|---|
| 饗 | 5B.3 | CONTRADICTED UNIT: 亦饗舜 'in turn feasted Shun'. Zhu Xi (堯…就饗其食) and unit 20 read that Yao went to Shun's lodging and ate with him | "to feast, to share a meal (亦饗舜 'also feasted with Shun': Yao went to Shun's lodging and ate there, …)" |
| 與 | 5B.1 | appended part: yù 'to share in' gave no example, and "5B.1" stood inside the Zhu Xi citation | example 有不與被堯舜之澤者 added; citation set as "5B.1; Zhu Xi: 與音預" |

`python3 build_mencius.py mencius-NN --check` passes for NN 01..24 after the fixes.
