# Review: kuritsa-i-petukh (Курица и пѣтухъ, no. 27, 42 units)

Adversarial review, two passes, 2026-12-23. Fixes made in make_units.py and units.json regenerated; `t` identical before and after.
No published translation or modern edition was opened. gloss.json not read or touched. Units are numbered from 0.

Totals (one per row): **1 major, 9 minor, 6 style**.

## Changes

| Unit | Field | Severity | What was wrong | Done |
|---|---|---|---|---|
| 40 | n | major | "The water comes too late: the cock is dead … there is no ‘as if’ any more": an inference stated as fact; the text says only that he lies and does not breathe | Says what the tale does not tell (whether he got the water, whether he died), then "it seems the water has come too late"; the dropped words are only pointed out |
| 3 | n | minor | "everyone will help, but only in exchange": false of the Laya folk, who give at once | "one helper after another wants something first"; unit 27 notes the exception |
| 6 | n | minor | A sense of "not so much as one breath" claimed for the prefix с-: not supported by the footnote or the text | Replaced by the plain facts: standard пы́шет, ды́шит, no prefix, stress on the stem |
| 6 | n | minor | «Пыша̀ть — дышать» "both meaning": blurs a gloss (one word explained by the other); dictionary title misspelled областного | "that is, пышать means дышать"; областнаго |
| 33 | n | minor | "every дастъ becomes далъ, дала or дали": no далъ occurs; дали answers дадутъ, not дастъ | Stated as it stands |
| 33 | i | minor | "gave her charcoal": ‘her’ added, against the parallel links | "gave charcoal" |
| 40 | l, i | minor | подавился "choked", against "has-choked" in the refrain; in `i` a dangling participle, and a bean that seemed to lie on the threshing floor | "has-choked"; "on the priest’s threshing floor he has choked on a bean!" |
| 1 | n | minor | "mostly пѣтушокъ": it is so every time after unit 0 | "always" |
| 27 | n | minor | "the chain ends among real neighbours": whose neighbours is not said, and an inference | "real people of the far north, near Arkhangelsk, where the tale was written down" |
| 7, 11, 16, 27 | mt | minor | тѣ-поръ → "те-пор": hyphen kept against the word-joining rule (ту-же → ту же) | Override "те пор" |
| 5 and every link | i | style | "is to be carried", up to four times a plea: stiff, not a told tale | "must be carried" in every link and in the notes that quote it |
| 0 | n | style | «попово гумно» in « » though not the printed form; loose seed stated as fact | Printed form quoted; "a bird would look for loose seed there" |
| 41 | l | style | "by-Mr. A.": other tales have "by Mr A." | "by Mr A." |
| 12 | n | style | Gloss of the infinitive out of line with the new `i` | "must be carried" |
| 5 | n | style | The same, twice | "must be carried" |
| 27 | n | style | The one giver who asks nothing in return was not pointed out | Added |

## mt-overrides.json

мертвый → мёртвый (drafter) is right. Added тѣ-поръ → те пор. Every form of the tale was read in modern spelling: no other ё is
missing (скуёмъ is printed with it), endings right.

## Considered and refused

- 4, 8 and later: "a leaf" for the partitive листу: English has no ‘some leaf’; `l` and the notes show the genitive.
- 4, 8: the hen speaks after a bare dash; attribution right, and the notes say so. The dash closing unit 10 belongs before the girl’s reply.
- 7 n: нитки genitive singular or accusative plural: truly open after проси and дай; нитки нести is accusative plural.
- 15: missing comma of «ни спышѝтъ ни сдышѝтъ»: no note; it changes nothing for the reader. Rendered as in every refrain.
- 16: сѣнокосы "haymakers" in `l`, "mowers" in `i`: `l` keeps the hay in the word, `i` follows Afanasyev’s «косцамъ».
- 11 and emend.json: the misprint note opens as the conventions ask, and the correction is sound (the lime tree and the cow both say дамъ).
- Tense shifts говоритъ / сказала are the teller’s and are kept.
- "cock" for пѣтухъ, "cockerel" for пѣтушокъ: as in the published tales.
- `about` is true and does not give away the ending.
- Repeated links and the refrain are identical in `l` and `i` (checked by the script, closing marks aside).
