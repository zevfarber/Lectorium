# Establish log — shiva-purana-215 (Śatarudra Saṃhitā 18, एकादशावतारवर्णनं)

Two independent readings of the whole chapter on the strongest model, 2026-12-26 (UTC), compared by script: no difference in the letters (they differ only in how the figures of v. 26 are set down). A third helper settled the text the same day and compared the whole of it with the leaves, once, on enlarged strips, at reading speed and not letter by letter, with closer crops of the places marked (Z): no further difference.

## Extent and leaves
- n0689 (first line) – n0690 (lower part). leaves = "689–690". 35 ślokas. The range in parts.json (681–685) stops too early: the chapter was read on, as conventions.md says. The leaves were not in the repository and were read from the page images fetched from archive.org: compare them when the repository's copies arrive. No line of the printer stands before the first speaker or after the colophon; 216 begins on n0690.

## Not pinned
- V. 26, the list of the eleven Rudras, has the printer's counting figures inside the verse, some of them inside runs that sandhi joins: कपाली १ पिंगलो २ भीमो ३ विरूपाक्षो ४ विलोहितः ॥ ५ ॥ शास्ताऽ ६ जपाद ७ हिर्बुध्न्य ८ श्शंभु ९ श्चण्डो १० भवस्तथा ११ ॥ २६ ॥ (Z). The ५ stands between double daṇḍas like a verse number, but belongs to the list.
- The pin check (hooks.py, check_established) refuses figures in a block. conventions.md drops daṇḍas and śloka numbers, page furniture and footnotes, and says nothing of figures that count things inside a verse; no such place was found by a search of the establish-logs, QUESTIONS.md and LOG.md. The check was not changed, no rule was made, and nothing was left out to pass it. The settled text, with the figures (the ५ without its daṇḍas), is in settled-unpinned.json beside this file; it is not in source/established.
- Tried in memory only: without the figures, and with the pieces joined (शास्ताऽजपादहिर्बुध्न्यश्शंभुश्चण्डो भवस्तथा), the whole text passes the unchanged check.

## Looked at again (Z)
- v. 1 बाधासत्यादिसम्भवा, one run; v. 5 °मराकं; v. 17 °विनाशकः, तवासदम्; v. 23 °मगमद्द्रुतम्, with a visible virāma under the first द्, one run, °मादराम्; v. 31 भक्तवत्वसलाः; the colophon श्रीशिव°, the व worn.
- vv. 18–20: a smear before प्रपन्नो, and partly under the watermark; legible.

## Footnotes of the print
- None seen.

## Printed as it stands
- v. 1 एकादशवतारान् (the sense wants एकादशावतारान्); v. 5 °मराकं; v. 17 देवदुःखविनाशकः, तवासदम्; v. 23 °मादराम् (perhaps for °मादरात्); v. 31 भक्तवत्वसलाः (for भक्तवत्सलाः; one syllable too many); the colophon °संहितायां एकादशा°, without sandhi.
- Close: vv. 10, 14 सतांगतिः, v. 18 शरणंते, v. 27 °तनयाःस्मृताः.

## Pinned, 2026-12-27
- Zev decided that the counting figures of v. 26 are left out and mentioned in the note to the verse. The text is settled-unpinned.json with v. 26 as कपाली पिंगलो भीमो विरूपाक्षो विलोहितः | शास्ताऽजपादहिर्बुध्न्यश्शंभुश्चण्डो भवस्तथा; nothing else was changed. This replaces the section "Not pinned" above.
