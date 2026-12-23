# Establish log: shiva-purana-013 (Rudra Saṃhitā, Satī Khaṇḍa 32, वीरभद्रोत्पत्तिशिवोपदेशवर्णनं)

## Sources and the gap
- The main scan (archive.org Veṅkaṭeśvara scan, source/pages/) **omits pothi page 108 verso**. n0261 is p. 108 recto, n0262 is p. 109.
- **Exact break.** n0261 ends with its last line `चरितं तथा ॥१७॥ पृष्टेन शंभुना … ॥१८॥ तदाकर्ण्येश्वरो`, not in v. 16 as noted earlier in QUESTIONS.md.
  The bottom line sits under the archive's watermark rule but can be read in full. n0262 begins `द्यास्ते महेश्वर ॥ …॥३९॥`.
  So the main scan has vv. 1–18 and the first word of v. 19 (`तदाकर्ण्येश्वरो`). It lacks everything from v. 19's `वाक्यं मुने…` to v. 39a's `…देवा-`.
- **vv. 19 (from `वाक्यं`) to 39a (`शंभो नियम्यास्सर्वेपि देवा-`) were read from the Nag Publishers, Delhi, 1986 photo-reprint of the same
  Veṅkaṭeśvara setting**: archive.org item `rvPj_shri-shiva-maha-puranam-critically-edited-by-pushpendra-kumar-arranged-by-nag-sh`,
  leaves n103–n104 (source/alt-nag/v1-n0103.jpg, book p. 78 bottom = ch. 32 vv. 1–17a; v1-n0104.jpg, book p. 79 = ch. 32 v. 17b to the colophon).
  On n104 these are lines 2–16 (`वाक्यं मुने` … `शंभो नियम्यास्सर्वेपि देवा`). Everything else was read from n0261–n0263.
  The `gapSource` note in parts.json says "vv. 17–38". The true span is the one given here.
- Ch. 31's colophon is on n0261, line 2. Ch. 32's colophon is split: it starts at the end of n0262's last line (`इति श्रीशिव-`) and ends on n0263, line 1 (`…नाम द्वात्रिंशोऽध्यायः ॥३२॥`).
  leaves = "261–263".
- The OCR (source/raw) has the same gap and was not used for any reading.

## Cross-check between the two scans (vv. 1–18, 39–59, colophon)
The two scans are the same setting. Every line I compared breaks at the same akṣara: n0261 lines 2–13 = Nag p. 78 lines from `बुधः ॥ अन्ये च` on, n0261's last line = Nag p. 79 line 1,
and n0262 lines 1–16 + n0263 line 1 = Nag p. 79 lines 17–26. The verse numbering is the same, and so are the spellings, sandhi and spacing
(e.g. `इत्याकर्ण्यवच स्तस्य`, `निवेदयामासू`, `स्वांगान्याछिद्य`, `सव्यांगानां`, `विश्वंभर`, the lone half-verse 43, v. 51 repeating v. 49).
Differences are all in ink and dots, not in the text. Where they differed I followed the main scan, unless the main scan was damaged:
- v. 4 `अवशिष्टाश्शिवगणाश्शिवं`: the main scan clearly has the half-श् after अवशिष्टा. In Nag it has faded to a gap (`अवशिष्टा शिवगणा…`). Main followed.
- v. 15 `स्वगणानां`: the main scan has the anusvāra. It has worn away in Nag. Main followed.
- v. 18 `त्वयाश्वेव`: the main scan has a speck over त्व, much smaller than an anusvāra (4 px against about 11 px, measured). Nag has none. Read without anusvāra.
- v. 18 `पृष्टेन`: Nag shows a dot over ष्ट. The main scan has none. Main followed.
- v. 59 `रोषताम्राक्षो`: the main scan shows `रोप-` because the cross-stroke of ष is missing (a broken sort). Nag clearly has ष. Read ष (main damaged).
- v. 56 `विश्वाद्या`: at the line end the main scan has `विश्वाद्य` and then a dot where the ā-stroke should be (broken). Nag shows the ā-stroke. Read `विश्वाद्या` (unsure 3).
- Colophon `द्वात्रिंशोऽध्यायः`: the main scan has a free dot over द्वा (`द्वांत्रिंशो`). Nag has no dot there (checked at 7x). Read as a speck on the main plate.
- Small specks occur in one scan only: Nag over ध्य in v. 10 `क्रुध्याम`, main over प्र in v. 5 `सुप्रणम्या-`. Both ignored.

## Decisions
- Speakers: नारद उवाच (before v. 1), ब्रह्मोवाच (vv. 3, 15, 45, 59), गणा ऊचुः (v. 6), वीरभद्र उवाच (v. 28), महेश्वर उवाच (v. 46; the print breaks it `महेश्वर|उवाच`).
- v. 43 is a lone half-verse with its own number (`भविष्यति प्रतिपदं शुभसंतानसंततिः ॥४३॥`). Following the house rule, it is kept as a block of two lines.
- `सर्वे` (vv. 3, 5, 26) and `सर्वेपि` (v. 39), `देवर्षे` (vv. 16, 22): blob joined to the e-hook, so no anusvāra (house rule).
  `गर्वितेन` (v. 7), `गर्विताः` (v. 54), `महागर्वोऽबुधोऽधुना` (v. 47), `चार्यो` (v. 31): the blob is the repha terminal. Read without anusvāra.
- Free dot beside a repha = anusvāra: `सर्वं` (v. 15), `वार्तां` (v. 6), `सिद्ध्यर्थं` (v. 40), `तत्सर्वं` (v. 18), `कार्यं`, `तर्तुं`, `कर्तुं`.
- Nag v. 31 `कर्तव्य` and `सर्वप्राणि-`, v. 30 `सर्वलोकानां`: there is a blob at the repha, which at Nag's resolution cannot be told apart from the joined terminal.
  It is read as the plain repha (see unsure 1).
- Words split at line ends are joined: तदाऽ|बुधः (v. 1), आस्फा|लयामास (v. 20), वृत्त्वा|त्यतिष्ठद् → `वृत्त्वात्यतिष्ठद्दशांगुलम्` (v. 23, sandhi across the break),
  स्वेष्ट|सिद्ध्यर्थं (v. 40), देवा|द्यास्ते (v. 39, across the gap: Nag line ends `देवा`, n0262 begins `द्यास्ते`), सती|वार्तां → `सतीवार्तां` (v. 6, taken as a compound).
  Where the break falls between words a space is set: वद | महामते, सती | प्रभो, किमु | चार्यो, प्रेषणीयो | तवैव, परं च | चरितं, ज्वालयानीय | सत्वरम्, सलिलं | पिब, etc.
- Spacing as printed: `इत्याकर्ण्यवच स्तस्य` (v. 15, both scans), `तज्जटापरभा गतः` (v. 25), `महेशानदक्षेण` (v. 7), `दक्षस्सु गर्वितः` (v. 8).
- Avagraha as printed: `तदाऽबुधः` (v. 1), `सत्याऽनादरो` (v. 7), `यज्ञेऽकुप्यत्` (v. 9), `दक्षाद्यास्तेऽखिला` (v. 13), `महागर्वोऽबुधोऽधुना` (v. 47), `मद्द्रोहिणोऽतस्तान्` (v. 54), colophon.
  None in `प्रणतोस्मि`, `भूयोपि`, `स्पंदोपि`, `कोपि`, `यमोपि`, `हरातोहं`.

## Misprints / oddities kept as printed (for the drafter's notes)
- v. 15 `इत्याकर्ण्यवच स्तस्य`: the space is misplaced (for इत्याकर्ण्य वचस्तस्य). Both scans have it.
- v. 5 `निवेदयामासू`: long ū before रुद्राय (sandhi of -सुः रु-).
- v. 26 `स्वर लोकभयंकराः`: clear in Nag. The sense wants something like ज्वरा(ः) / सर्व-, so it is probably a misprint.
- v. 30 `भस्मसात्कुर्याम्सुरान्वा`: halanta म् before सु with no anusvāra (checked at 7x). For कुर्यां सुरान् / कुर्याम् असुरान्.
- v. 31 `कर्तव्य`: for कर्तव्यं.
- v. 35 `मयत्नतः`: clearly म (8x). For प्रयत्नतः.
- v. 36 `प्रेषणीयो तवैव`: for प्रेषणीयस्तवैव.
- v. 56 `ज्वांलया`: a free dot of full size over वा (4.5x). Kept as anusvāra under the house rule. For ज्वालया.
- v. 57 `माध्यायाध्यायपालकम्`: as printed. The sense is likely मां ध्याय… / मद्ध्याय….
- v. 21 `प्रभोः`: visarga on the vocative.
- v. 59 `विरराम महावीरं`: as printed.

## Unsure readings
1. Nag v. 30–31 `सर्वलोकानां`, `कर्तव्य`, `सर्वप्राणि-`: is the blob at the repha a joined terminal or a free anusvāra? Read as the terminal (at 2.4–5x the dot touches the repha).
2. Nag v. 20 `उत्पाट्यैकां`: the ट्य ligature looks like `टचै` at 3x. Read ट्य.
3. v. 56 `विश्वाद्या`: the main scan's ā-stroke is broken (only a dot). Nag has the ā-stroke at the column rule.
4. Nag v. 32 `भविष्यति`: a faint speck after the i-hook (5x). Not read as anusvāra.
5. Nag v. 34 `लोकाब्धिं`: the ब्ध conjunct is partly broken. Read from what remains.
6. v. 3 `नावोचत्किंचिदपि`: the main scan reads त् at 5x. My first reading of the Nag page took it as `नावोचन्`, but I did not settle that at high zoom. The main reading was kept, and this is the one place where the two scans may differ in a letter.
7. v. 17 (n0261's second-last line, at the watermark rule): `सत्या वार्त्ता च पृष्टवान्`. Read from both scans, which agree.

## Pin
`python3 ../run3/r3.py pin shiva-purana shiva-purana-013` pinned on the first run: `PINNED shiva-purana-013 8aff55156a0b`. 59 numbered blocks, 8 speaker blocks, colophon.
## Compared with the leaves throughout (2026-12-23)
Every line read again on n0261–n0263 and alt-nag n0103–n0104, doubtful places at 3–6x, with the Nag 1986 reprint (the same pages, for vv. 1–19 and 39–59) as a check. Corrected and re-pinned (these replace the entries above):
- v. 5 `सर्वं निवेदयामासू` (repha and free dot, like सर्वं v. 15), not सर्वे.
- v. 7 `महेशानदक्षेन`, with न for ण (both printings).
- v. 12 `नस्तस्माद्दयमानभवाद्भयात्` (द्द + य, not ह्य; both printings).
- v. 17 `वार्त्तां`, with the anusvāra (both printings).
- v. 18 `वृतं`, one त (the reprint, the only witness here; compare वृत्तं v. 14).
- v. 35 `महत्कार्यमयत्नतः`: no dot; the word runs over the line end.
- v. 55 `ससारांश्च` (both printings), not ससाराश्च.
- v. 56 `ज्वालया`: the tick over वा is a speck (none in the reprint).
- v. 58 `दक्षं नु`, not तु (both printings).
Left as it was, doubtful: v. 56 `विश्वाद्या`: at the line end neither printing shows the last ा clearly (a trace on n0262); the grammar needs it.
