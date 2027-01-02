# Establishment log — egils-saga-057 (Hǫfuðlausn, pp. 296–302)

Readers A (strongest model) and B (Sonnet) read independently from the page images; neither opened the other's file or the OCR. (A saw the editor's small notes on
pp. 297 and 302 on a full-page image and reports having used them for no reading.) By script: **no difference** in 144 lines. The settler read all seven pages on crops at
zoom 6 before seeing either reading, and found the same. Lines are numbered by column: 299.L7 = p. 299, left column, line 7. The pages are read left column first, then right.

| page.line | A | B | settled | why |
|---|---|---|---|---|
| 296.R3 | mjǫþ | the same | no mark | zoom 9: a pale smudge after the word, not a stop |
| 299.L7 | fjǫr | the same | no comma | zoom 9: nothing printed; a comma would be usual, but the print has none and it is kept so |
| 300.L6 | oddar | the same | no comma | as 299.L7 |
| 299.R5 | þás oddbreke, | the same | comma | crop: clearly printed, though the editor's word order joins oddbreke to gnúþe |
| 301.R5 | áarbrǫndom | the same | as read | zoom 9: á + a; so in the editor's note too |
| 301.R6 | jǫforr | the same | as read | zoom 9: a speck above the last r |
| worn accents (297 sómer, hvé, frá, óx, sótte, sús; 299 fárbjóþr, gnúþe, á; 301 bógvita, Stózk) | acute | the same | acute | short, dot-like strokes, the same fault as elsewhere in this print |

Against the OCR (33 lines differ in letters, by script): its usual faults, lost hooks of ǫ, þ misread, `Hué` for Hné (298.L5), `biynsol` for hrynsǫþol (298.R5), `blul?s` for blóþs (299.R3); all as A and B on the crops.

Brackets dropped: none. Misprints corrected: none. Supplied: nothing. UNSURE: nothing.
Letter-spacing of the refrains (stanzas 6, 9, 12, 15) is not kept. Heading “A. Hǫfuðlausn. (Siehe cap. 60, 15.)” left out.
For the drafter: the editor calls hornklofe (stanza 18) probably corrupt, and hrynsǫþoll (stanza 8) unexplained.
**Extent:** the poem begins on p. 296, not 297, and ends with stanza 20 at the top of p. 302, not 301; 20 stanzas (16 of eight lines, 4 of four), 415 words. parts.json corrected.
Sonatorrek runs from p. 302 to the foot of p. 308, and Arinbjarnarkviða begins at the head of p. 309; the entries of 058 and 059 say so now.

**The pin check.** `r3.py pin` first refused: only 55% of the text was found, in order, in the OCR of pp. 296–302. The cause is the two-column setting: the OCR file mixes the
columns line by line. With the machine-read text taken column by column from the same PDF, 97% is found. `ocrShare` in work.json is therefore set to 0.5 (default 0.75); only the poems are still to come, all set in two columns.
