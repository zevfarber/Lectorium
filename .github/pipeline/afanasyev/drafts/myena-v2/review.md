# Review of myena-v2 (Part II, no. 10)

58 units, two passes, one reviewer. Looked at: the three page images (PDF pp. 206–208), read through once against the source, with the enlargements of the main text of p. 201 and the top of p. 203; `conventions.md` lines 1–125 and its house renderings searched for this tale’s words; the sister tale kot-petukh-i-lisa-v2 (units and review); the opening and end of Part V no. 12 in the library (`myena.json`). Russian Wiktionary, opened and read: возить, тетёрка, клюшка, гусёк, овсяный, кисель, истолочь (тетерька and хошь did not load). Dahl was not opened. No published English translation and no modern edition was opened. The build was not run. A script checked that the units tile the emended source, that the correction’s note opens with the `emend.json` text, that repeated Russian has identical `l` and `i`, that every word has an entry, and that entries are at most 260 characters. `t` was not touched.

Totals: units 0 high, 4 medium, 11 minor · glossary 0 high, 4 medium, 5 minor · overrides 0.

The source text agreed with the images; no difference was found.

## Pass 1, units
- 1 · n · minor · the rule for а missed the final unstressed о («блюда», «эта», «ста̀да») · added.
- 2 · l · minor · «вотъ … и» was “and-so I indeed” here, “here he indeed” in unit 3 · “here I indeed”.
- 2 · n · minor · why the grain goes into the stove is an inference, stated as fact · “presumably to dry”.
- 4 · n · minor · “a herd of horses only” was too strong · “the word for a herd of horses; the cows, sheep, pigs and geese below have another”.
- 7 · n · minor · “living creatures of this kind” left out that the rule holds here for masculine nouns (карову, овцу do otherwise) · said.
- 20 · n · minor · “each creature has its own verb”, yet two share one · reworded.
- 35 · n · minor · “under his arm” is not in the text · “small enough to be carried”.
- 43 · n · minor · “he has the plain «утку»”, though the boys and the wife say it too · “after this the tale has only the plain «утку»”.
- 44 · n · minor · «ри(е)бяты» was called a folk plural in -ы; in this spelling it can be only the unstressed а of ребята · so explained.
- 52 · n · medium · “for once” «на»: it stands in the next line too · both named.
- 53 · n · medium · “the only one for something that is not alive”: the note to unit 3 leaves open whether the grouse is alive · “the only one in which he is given a thing and not an animal”.
- 54 · l · medium · “the crooked-stick stood at the gate” read as if the stick were the subject · “set-upright”.
- 56 · n · minor · did not say who asks, and “the answer” needed tying to this question · done.
- 57 · l · minor · “with-the-crooked-stick that thrashed-thrashed” read as a relative clause · “with-that-crooked-stick”.
- 57 · n · medium · the sense ‘beat’ was not said to rest on the footnote, and -то was given the full force of ‘very’ · both corrected.

(Unit 57 `n` is one entry for two points.)

## Overrides
All nine entries right, and nothing added: spelling only, dialect vowels kept (пышёл, тетерькай, ребяты), the bracketed ordinary letter read, as in the sister tales. `mtHere` «иё(ее)» → её is right. Every other word was run through `afa_lib.modern`: нашёл, пришёл, всё, чёрт, рассказал come from the shared file; «принёсъ», «гусёкъ», «идёть», «нисёть», «видётъ» print their ё; «жены» is the genitive and rightly has no ё. They were already in `mt-overrides.json`, which was not changed.

## Pass 2, units
- 4, 20 · n · two of this review’s own sentences tidied (not counted). Nothing else found.

## Pass 2, glossary (63 new, 5 broadened, 2 of them by this review)
- тиетерькай · medium · “тете́ркой” is not the form printed · тете́рькой.
- титерькыю · medium · the same · тете́рькою.
- ны (broaden) · medium · the addition was garbled and had no ‘onto’ for «сѣлъ ны каня» · both senses, each with its example.
- хошь (broaden) · medium · the entry had only ‘you want’; here it is a form of хоть · added.
- каня (broaden) · minor · labelled Belarusian only · Russian dialect spelling added.
- овсянное · minor · the doubled н is not dialect · said.
- ста̀да · minor · “here … not gen.” was pinned to this passage · taken out.
- вазила-вазила · minor · “colloquially to beat” is not in the dictionary article opened · “in folk use”, on Afanasyev’s footnote.
- хужъ · minor · parse stood outside the entry’s usual order and gave only ‘if only’ · reordered, with the reproach ‘you might at least have’.
- прыминялъ · “sg.” added to the parse (not counted).

## Refused
- 6 and its repeats · i · “And what did the tsar …”: «Чѣмъ» has no ‘and’. Kept: it is only the join of spoken English, the same every time.
- 9, 14, 20, 27 · i · “herd” of sheep and geese, where English would rather have “flock”: the Russian repeats «ста̀да», and the repetition is the form of the tale.
- 6 / 11 · «Зылатой» and «Зылатою» have one English: the ending alone differs, and the note shows it.
- 57 · i · the bracket «(хошь, хочь)» is left out of `i`: it is the edition’s explanation; `l` and the note have it.
- 1 · n · long, but it carries the title footnote and the key to the spelling for the whole tale.
- на · “for, in exchange for” not added: the entry has ‘for’ with the accusative and, at 255 characters, no room.
- `about`, `titleEn`: right; the end is not given away.

## Open
- «исталки» as истолки, and «хужъ» as a form of хоть, are the most natural readings; the print explains neither outright.
- «йдить» for идётъ has an и where «идёть» later has ё; the print does not say how it was stressed.
- тетерька: its stress was not confirmed in a dictionary (тетёрка was).
- Part VI no. 14 was not opened; that it is another telling rests on Afanasyev’s reference.
