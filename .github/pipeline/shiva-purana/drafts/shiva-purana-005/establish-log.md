# Establish log — shiva-purana-005 (Rudra Saṃhitā, Kumāra Khaṇḍa 17, गणेशजीवनवर्णनं)

## Extent and leaves
- Starts on **n0474** (printed page beginning with the end of ch. 16), line 4–5, right after
  `…गणेशयुद्धगणेशशिरश्छेदनवर्णनं नाम षोडशोऽध्यायः ॥ १६ ॥`, with `नारद उवाच`.
- n0475 = vv. 16b–35a; n0476 = vv. 35b–56a (its top line is bent at the gutter; legible at 5–9x).
- Ends on **n0477**, line 4: v. 59 and colophon `…गणेशजीवनवर्णनं नाम सप्तदशोऽध्यायः ॥ १७ ॥`.
- leaves = "474–477" (parts.json had the estimate 474–480). No duplicate scans of these pages among 472–480.
- 59 ślokas, numbered 1–59 by the edition with no gap or half-verse numbering.

## Decisions
- **सर्वे, not सर्वें** (house rule): vv. 19, 25, 30, 31, 36, 39 (×2), 40, 44, 45, 54, 58, 59. Same reading of the joined repha
  terminal in `पर्य्यपालयन्` (v. 52), `चतुर्थे` (colophon), `कर्त्तव्यं` etc.
- `पर्य्यपालयन्` (v. 52): doubled य after r as printed.
- Speakers as printed: नारद उवाच, ब्रह्मोवाच (×7), देव्युवाच (×2), `सुरर्षय ऊचुः` (before v. 32; sura+ṛṣayaḥ), `ऋषय ऊचुः` (before v. 37).
- Word division kept as printed: `स्मनिरंतरम्` (v. 15), `भवे दिह` (v. 20, split), `सर्वतोदाहि तेऽखिलाः` (v. 25),
  `संमंत्रयां चक्रुः` (v. 28), `प्रसादयामासुःक्रोधशान्त्यै` (v. 30, joined), `शंभुशक्तिस्साप्रकृतिः` (v. 9),
  `युष्माभिर्मन्नि देशतः` (v. 10), `यत्रयत्र`/`तत्रतत्रापि` (v. 15).
- No avagraha where none is printed: `शिवोपि`, `दानवोपि`, `तद्वृत्तान्तेखिले`, `नमोस्तु`; avagraha kept where printed:
  `विनश्येतास्याऽतिदुःखं`, `हताऽभवत्`, `चंडिकाऽभवत्`, `तेऽयोजयन्`, `शक्तोऽभवन्`, `पूज्योऽयं`.
- Print doubles the daṇḍa before v. 14's number (`वा ॥ ॥ १४ ॥`); dropped.
- Words split across line ends joined: मोहय|न्सकलां (v. 21), ऋषय|स्सर्वे (v. 36, across leaves), तेऽयोजय|न्ध्रुवम् (v. 50), etc.
- Colophon: `श्रीशिवमहापुरांणे` with the anusvāra printed over रा, kept.

## Misprints kept as printed (for the drafter's notes)
- v. 20 `भवे दिह` — = भवेदिह, split by the print.
- v. 51 `भवताद्भवशेषितम्` — for भवता ह्यवशेषितम् ("what remains is for you").
- v. 56 `चिद्युतो` — as printed (cid-yutaḥ, "endowed with consciousness").

## Unsure readings
1. v. 51 `ह्य` in भवताह्यवशेषितम्: a single ligature, ह-body with a lower loop and diagonal tail; I compared it with ह्य in v. 8
   (ह्यवदन्) and read the same. Could be taken for द्ध at a glance.
2. v. 57 `सुन्दरतरो`: the र of तरो is printed with the ो-stem close against it and looks like गो (सुन्दरतगो). Read तरो.
3. v. 57 `गजवक्त्रस्सुरक्तकः`: the ligature under the क is crowded; read क्त्र (could be क्र).
4. v. 46 `सुराञ्छ्रुत्वा`: the ऱ्-stroke of छ्रु is faint.
5. v. 39 `शांति`: no anusvāra is visible on ति (kept as printed, शांति not शांतिं).
6. v. 44 `इत्युक्तास्ते`: the half-स is faint (broken type).
7. v. 7 `निर्ममे`: the ि of नि is broken.
8. v. 27 `कार्यमेव`: slightly damaged type.

## Pin
`python3 ../run3/r3.py pin shiva-purana shiva-purana-005` → first run `PINNED … d7cd1602af74`; after the proofreading pass
(three fixes: v. 9 स्साप्रकृतिः, v. 10 मंत्रि, v. 51 ह्य) re-pinned `PINNED shiva-purana-005 d8098441bead`.

## Correction after publication (2026-12-23)
- v. 40 `इत्युक्त्वा` (n0476), not -क्ता: at 4x the ligature has the small closed ring (व) at its left. Re-pinned and rebuilt; this replaces the entries above.

## Compared with the leaves throughout (2026-12-23)
Every line read again on n0474–n0477; each place below then checked a second time by another reader. Corrected and re-pinned; this replaces
the entries above (also unsure 1 and 5) and what review.md says about these places:
- v. 10 `युष्माभिर्मन्नि देशतः` (n0474, 6x), not -र्मंत्रि: worn न्नि, no dot. No misprint, only a space inside the word.
- v. 28 `सर्वं` (n0475), not सर्वे: repha with a dot at its foot, without the long e-stroke of सर्वे in vv. 25 and 30. The translation changed with it.
- v. 29 `यावच्च` (n0475), not यावन्न: च्च, as in तावच्च v. 4.
- v. 30 `प्रसादयामासुः` (n0475): the u-sign is there. No misprint.
- v. 39 `शांतिं` (n0476): the dot stands at the i-hook, as in v. 34. No misprint.
- v. 40 `सुदीनतरमाकुलाः` (n0476, 4x), probable: the dot over न is about half the size of the anusvāra of संतस्थिरे on the same line; taken as a speck.
- v. 51 `भवताद्भवशेषितम्` (n0476, 4.5x), not -ह्यव-: the द्भ ligature. A misprint, kept and noted.
