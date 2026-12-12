# Establish — adapa-01: Adapa breaks the wing of the South Wind; Ea's counsel

Lines 1–35 of the Adapa tablet (EA 356), from Knudtzon, Die El-Amarna-Tafeln I (1915), printed pp. 964–967
(PDF pages 976–979 of source/raw/knudtzon1915-vol1.pdf; PDF page = printed page + 12). Knudtzon prints the
transliteration on the left-hand (even) pages with line numbers in the margin, his German translation opposite. The
obverse ("Vorderseite") and reverse ("Rückseite") are numbered continuously.

The copy: Schroeder, VS XII (source/raw/schroeder1915-vs12.pdf), no. 194 (= VAT 348; his list of museum numbers, PDF page 3, gives the
number). Find the PDF page(s) of no. 194 and record them in "copyPages": the drafter reads every sign there.

Procedure:
1. Render the pages with PyMuPDF at zoom 3 and read Knudtzon's transliteration line by line. Copy each line exactly
   as printed: his hyphens, accents and indices, determinatives (raised ilu, amêlu…) written in braces {ilu},
   his brackets [ ] for restorations, ⌈ ⌉ or half-brackets for damaged signs, his small raised numerals that point
   to footnotes left out of "t" (the footnote's content, if it is about the reading, goes in "note").
2. TWO independent readers (two subagents on the strongest model) do this separately; compare them line by line and
   settle every difference on a tight crop of the page.
3. A line wholly lost or of which Knudtzon prints only dots: {"ln": n, "lost": true, "t": ""}; partly lost: keep
   what he prints, with his dots.
4. Write source/established/adapa-01.json in the layout given at the top of hooks.py ("w": "B" on every line), then
   `python3 ../run3/r3.py pin adapa adapa-01`. LOG.md: lines established, readers' differences and how decided,
   lines lost.
Knudtzon's German translation is not copied: it is a check on sense for the drafter, never wording.
