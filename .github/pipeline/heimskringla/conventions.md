# Heimskringla — conventions

Read `../run3/norse-conventions.md` first; this file adds what is particular to this work.

## The edition
Finnur Jónsson, *Heimskringla, Nóregs konunga sǫgur* (København: G. E. C. Gad, 1911). Scan: `source/raw/heimskringlanreg00snor.pdf`; PDF page = printed page + 12.
Record: `../text-sources.json`.

## What this edition looks like
- One volume, large text only, no notes under it. PDF page = printed page + 12 all through (two pages photographed twice were taken out of our copy of the scan on 2026-12-30). The text ends on p. 641; the name list after it is not part of ours.
- Every saga is its own group and starts its chapter numbers again at 1. A part never runs from one saga into the next.
- **Chapter headings** stand on their own line: "K. 12. Frá Sveigði." Write `# 12` and leave the heading out; its words may help to choose the part's English name. Log a heading that is missing or misnumbered. The Prologus has no chapter number: no `# n` line.
- The title of a saga ("Ynglinga saga.") is left out: it is the part's title.
- Speech: the print's » « become “ ”; inside a speech ‘ ’.
- **Numbers** are printed in small letters with points (iii., xviii., lxxx.). See "Numbers" below.
- **Verses are printed in two columns**, each half a stanza: read the left column to its foot, then the right one, within each stanza, never straight across. One stanza = one block. The stanza number in front ("39.") is left out, and so are the line numbers (5, 10, 15 …) in the margin.
- Verses keep the edition's older spelling (es, sás, þars, -o) as printed.
- Meaning aid for the verses (public domain, Danish): volume 4 of Finnur Jónsson's large edition, *Fortolkning til versene* (København, 1900–01), archive.org heimskringlan04snoruoft. If a firing cannot open it, work from the words and say "perhaps" where it is needed.
- Many stanzas also stand in the Prose Edda, Egils saga and Njáls saga in the library: compare our own published note and translation, so that the same stanza is not explained in two ways without a reason.

## Numbers
The print sets Roman numerals in small letters, often with points ("xviii. vetra", "iii. skip"). The two readers copy them as printed. The established text sets them in **capitals without the points**
("XVIII vetra", "III skip"), because small ones look like words to the reader and to the voice; a point that also ends the sentence stays. Single letters too: "v. menn" → "V menn", "i. nótt" → "I nótt". Then the shared rule
holds: the unit gets `say`. The gate refuses a small numeral left in the text.

## Names and nicknames (runs add to this list)
| Norse | English |
|---|---|
| Óðinn, Freyr, Þórr | Odin, Frey, Thor |
| Haraldr hárfagri | Haraldr Fairhair |
| Hálfdan svarti | Hálfdan the Black |
| Hákon góði (Aðalsteinsfóstri) | Hákon the Good (Aðalsteinn’s foster-son) |
| Eiríkr blóðøx | Eiríkr Blood-Axe |
| Haraldr gráfeldr | Haraldr Greycloak |
| Óláfr Tryggvason | Óláfr Tryggvason |
| Óláfr helgi | Saint Óláfr (after his death), King Óláfr (in life) |
| Magnús góði | Magnús the Good |
| Haraldr harðráði | Haraldr Hard-Ruler |
| Óláfr kyrri | Óláfr the Quiet |
| Magnús berfœttr | Magnús Barelegs |
| Haraldr gilli | Haraldr Gilli |
| Hákon herðibreiðr | Hákon Broad-Shoulder |
| Nóregr, Svíþjóð, Danmǫrk, England | Norway, Sweden, Denmark, England |
| Þrándheimr, Niðaróss | Trondheim (the district), Niðaróss |

Place names stand in the Norse nominative in `l` and `i`, the few known ones in English (see the shared conventions). Look in the other sagas' conventions.md first (grettis-saga, egils-saga, njals-saga, laxdaela-saga):
people and terms that appear there keep the same English here.

## House renderings (runs add to this list)
| Norse | `l` | `i` |
|---|---|---|
