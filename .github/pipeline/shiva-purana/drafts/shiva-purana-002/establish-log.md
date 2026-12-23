# Establish log — shiva-purana-002 (Rudra Saṃhitā, Kumāra Khaṇḍa 14, गणविवादवर्णनं)

## Extent and leaves
- Starts on n0463 (printed p. 208), line 13, right after `…गणेशोत्पत्तिवर्णनं नाम त्रयोदशोऽध्यायः ॥ १३ ॥`, with ब्रह्मोवाच.
- n0464 = p. 208's next page (vv. 3b–22a). Its top line is bent at the gutter but every akṣara is legible.
- n0465 = p. 209 (vv. 22b–42a); **n0467 is a second scan of the same page** (different file, same setting). Used to cross-check.
- n0466 = p. 210 (vv. 42b–62a); **n0468 is a second scan of the same page**, and its top line is cropped.
- Ends on **n0469** (one leaf beyond the stated range), lines 1–2: v. 62b, v. 63, colophon `…गणविवादवर्णनं नाम चतुर्दशोऽध्यायः ॥ १४ ॥`.
- leaves = "463–469". 63 ślokas, numbered 1–63 by the edition with no gap.

## Decisions
- **सर्वे, not सर्वें.** Every सर्वे in this chapter (vv. 5, 6, 10 सर्वेपि, 16, 23, 27, 34, 37, 38, 53, 54, 55, 57, 62) has a dark blob at the end of the
  repha hook. At 5–7x it is the closed terminal of the repha, joined to the hook. A real anusvāra in the same lines (शिवं, संभर्त्सिता)
  is a separate round dot. Read सर्वे throughout. The same goes for चतुर्थे in the colophon, कार्यो (v. 61), and पप्रच्छुर्गिरि (v. 1).
  The pilot (001) had read this terminal as an anusvāra twice; it was corrected on 2026-12-23.
- **vv. 40 and 41 are half-verses.** The print numbers each half of one anuṣṭubh separately:
  `अहो क्षणं स्थिता तत्र शिवेच्छावशतस्सती ॥ ४० ॥ मनस्युवाच सा भूत्वा मानिनी पार्वती तदा ॥ ४१ ॥`. The count then carries on with 42.
  The edition's numbers are kept. The pin requires two lines per śloka, so each of these two blocks gives its two pādas on two lines
  (`अहो क्षणं स्थिता तत्र\nशिवेच्छावशतस्सती`). That is a layout workaround; the text is untouched. The drafter should note
  that 40+41 together make one śloka.
- `शिवोवाच` before v. 42 is Śivā (Pārvatī) speaking (= शिवा उवाच). Kept as printed.
- Speaker `शिवापुत्र उवाच` (before v. 20) as printed.
- `शिवेच्छा` / `वशतस्सती` is split across a line end in the print and joined here.
- Footnotes dropped: n0463 `१ युष्माकमिति शेषः`; n0464 `१ सर्वे इत्यर्थः`. Footnote marks in vv. 33 and 37 are dropped too.
- v. 3: `द्वारपानब्रवीदिदम्`. There is no म before अब्रवीत् (the OCR's म is noise from the warped line).
- Word division kept as printed: `गणाश्शैवा स्तत्रत्या` (v. 10, split inside the word), `शिवंगत्वा` (v. 10), `सम्यक् कृतं` (v. 35) vs `सम्यक्कृतं` (v. 45),
  `तत्राऽहं`, `समागत्याऽब्रवीत्`; no avagraha in `सर्वेपि`, `कोपि`, `द्वारपोहं`, `स्थितोत्रेति`.
- `ल्ल` ligatures: निजाँल्लोक- (v. 11), भवेल्लोके (v. 58), दर्शयँल्लौकिकीं (v. 63, with candrabindu as printed).

## Misprints kept as printed (for the drafter's notes)
- v. 8 `न हन्यामीन्यथा हतः`, for न हन्मोऽन्यथा / हन्यामोऽन्यथा ("otherwise you would be killed").
- v. 11 `निजाँल्लोकगतिर्मुने`, for निजाँल्लोकगतिं मुने? (Śiva following the way of the world). The sense is clear; the form is odd.
- v. 15 `नैवास्मान्गाणयस्येवं`, for गणयस्येवं (gaṇayasi evam). The ā-stroke after ग is printed.
- v. 61 `कार्यो`, for कार्यः.
- v. 14 `चाद्भुतलीलेन` and v. 11 `श्रुत्वाद्भुतलीलो`, as printed.

## Unsure readings (5)
1. v. 22 `पुनः`: a speck stands over पु. It is the same size as the stray specks around it, so I read पुनः, not पुंनः.
2. v. 39 `किं करिष्यत्यहंकारमानुकूल्यं`: the archive watermark is printed over this stretch. The akṣaras show through
   (checked on both n0465 and n0467), but they are faint.
3. v. 47 `भूरि`: the line-initial akṣara has an ink stroke across it (भ is clear under it).
4. v. 47 `आनन्दं`: the anusvāra is faint.
5. v. 15 `गाणय-`: the ā-stroke is short and close to the ग. I read it as printed ā (see misprints).

## Pin
`python3 ../run3/r3.py pin shiva-purana shiva-purana-002` → `PINNED shiva-purana-002 b42401c2d611`. The first run refused vv. 40/41
(one line each). It passed after the pāda layout described above.

## Compared with the leaves throughout (2026-12-23)
Every line read again on n0463–n0466 and n0469; both places below then checked a second time by another reader. Corrected and re-pinned:
- v. 36 `तर्ह्यायान्तु` (n0465, 4x), not तद्यायान्तु: ह्य, with the r-hook on the ा. It is tarhi āyāntu, a regular form, so the translation changed with it; what review.md says
  about yāyāntu no longer applies.
- v. 38 `तस्माद्देवि` (n0465, also the second scan n0467), not तस्मादेवि: the द्द ligature.
