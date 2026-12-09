# Establish — enuma-elish-12: Tablet V — The stars, the moon and the sun (what survives)

Tablet V, lines 1–the last line of the tablet that Langdon prints, from Langdon 1923, printed pp. 150–163 (PDF pages 160–173 of
source/raw/langdon1923.pdf; PDF page = printed page + 10). Langdon prints the transliteration on the left-hand pages, his English
opposite. King 1902's transliteration of the same lines: source/raw/king1902-vol1.pdf, printed pp. 78–85 (PDF = printed + 115).

Procedure:
1. Render Langdon's pages with PyMuPDF at zoom 3 and read his transliteration line by line. Copy each line exactly as
   printed: hyphens, accents and indices, determinatives (raised ilu, mul…) in braces {ilu}, his brackets [ ] for
   restorations and half-brackets for damaged signs; footnote markers left out of "t" (a footnote about the reading goes in
   "note"). TWO independent readers (two subagents on the strongest model) do this separately; compare line by line and settle
   every difference on a tight crop.
2. "mss": from Langdon's References to the Sources (printed pp. 62–64, PDF 72–74), the tablets whose line ranges include this
   line. "copy": choose ONE of those tablets whose copy is in the PDFs here, by its place of publication in his List of Texts
   (printed p. 61, PDF 71): "CT. 13, n" → CT XIII plate n (source/raw/ct13-1901-a.pdf; if a plate is unreadable there, source/raw/ct13-1901-b.pdf);
   "King, Creat. ii n" → King 1902 vol. II plate n (source/raw/king1902-vol2.pdf); "KAR. i n" / "KAR. iii n" → KAR no. n (source/raw/kar1-ebeling1919.pdf).
   Prefer the tablet that preserves the line best (fewest brackets). Record in "copies" the PDF page where each named copy
   is (find the plate numbers on the pages). "Unpublished" tablets and CT 34 have no copy here: if no other tablet for the
   line has one, "copy": null.
3. "king": King 1902's transliteration of the same line, as printed, or "" if his text lacks it. Lines in the two editions
   do not always number alike (Langdon renumbers where the Assur tablets fill gaps): match by content and say so in "note".
4. A line Langdon marks as lost (dots only): {"ln": n, "lost": true, "t": ""}. Never fill a gap from King's or anyone's
   restoration that Langdon does not print.
5. Write source/established/enuma-elish-12.json in the layout given at the top of hooks.py, then
   `python3 ../run3/r3.py pin enuma-elish enuma-elish-12` (it checks the lines run 1–… in order, once each). LOG.md: lines established,
   readers' differences and how decided, lines with no copy (copy null), lost lines, where Langdon and King differ.
Langdon's and King's English are not copied: a check on sense for the drafter, never wording.
