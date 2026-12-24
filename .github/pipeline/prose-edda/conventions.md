# The Prose Edda — conventions

Read `../run3/norse-conventions.md` first; this file adds what is particular to this work.

## The edition
Finnur Jónsson, *Edda Snorra Sturlusonar* (Reykjavík: Sigurður Kristjánsson, 1907): Prologus p. 1, Gylfaginning p. 11, Skáldskaparmál p. 108, Háttatal p. 295 (ends p. 351). Scan:
`source/raw/eddasnorrasturlu00edda.pdf`; PDF page = printed page + 12. Corrections (Leiðrjettingar): PDF page 12. His explanations of the verses (Skýringar vísna) begin on PDF page 381: a meaning aid
for the drafter. Record: `../text-sources.json`.

## What this edition looks like
- ö for ǫ (jörð, Jötunheimr), -sk in the middle voice, œ and æ told apart. ø is a separate letter beside ö (nøkkurr, øxn, døggvir, Ørófi): never level them. Other Norse works here print ǫ; the first part's `about` or a first note says they are the same letter.
- Chapters are numbered paragraphs ("29. Víðarr heitir einn"): write `# 29`, leave the figure out. **Two series of numbers run through Skáldskaparmál:** chapters, and the quoted stanzas (set in, in smaller
  type, with their own figures). Only the chapters get `# n`; a stanza's figure is dropped. In Háttatal `# n` is the stanza.
- [ ] mark passages not in all manuscripts: keep the words, drop the brackets, log.
- The print has no quotation marks for most speeches: add “ ”. From Gylfaginning ch. 3 a dash parts the speakers: keep it, at the end of the unit before. "Þá mælti Gangleri:" and the like stay with the speech they open, one unit if short.

## Translating Snorri
- Gylfaginning is a conversation: King Gylfi, calling himself Gangleri, questions Hárr, Jafnhárr and Þriði (so printed, with rr). In English: High, Just-as-High, Third (note the names once; they are Odin).
- Verses quoted from Völuspá, Grímnismál, Vafþrúðnismál and Hávamál differ in wording from the poems themselves: translate what stands here.
- **Kennings** (Skáldskaparmál) are the subject itself: `l` keeps the picture ("Ymir's skull"), `i` keeps it too and says what it means ("Ymir's skull, that is, the sky"). Lists of names are given in full; where a name is transparent
  the glossary says what it means.
- Háttatal's prose names the parts of verse (hending, stuðlar, höfuðstafr): one English word for each, fixed at first use and listed here.
