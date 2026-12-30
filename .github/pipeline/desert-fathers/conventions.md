# The Sayings of the Desert Fathers (Coptic) — conventions

Set up 2026-12-30 at the owner's request (thread "Add the Coptic Desert Fathers"). Part 001 is the pilot and the model.

## The edition
- Georg Zoega, *Catalogus codicum Copticorum* (Rome, 1810), codex CLXIX, pp. 288–356: the Sahidic Apophthegmata Patrum, from a
  book of the White Monastery. Record: `../text-sources.json`. Pages: `source/pages/pNNN.png`, NNN = printed page (PDF page − 14).
- **Never open** M. Chaîne's edition (1960) or the Coptic Scriptorium text and translation: both are under modern rights. The Greek
  and Latin collections in Migne (PG 65, PL 73) are public domain and may be used to check the meaning, never for wording.
- The book has lost leaves. Zoega numbers the nine surviving stretches I–IX. A saying cut off by a gap (at the start or end of a
  stretch) is **left out**, and the log says so. Chapter headings stand at p. 312 (visions), p. 336 (signs and wonders) and
  p. 343 (various ways of life); keep a heading as its own paragraph in the first part of its chapter.

## The text (print → established text)
- Only the large type above the notes. Drop the running head, small raised note numbers, and the manuscript page numbers in [ ].
- **( )** letters Zoega supplied where the parchment is damaged: keep them, drop the brackets, log them; the unit's note says so
  when a word's sense rests on them.
- `//` at a line end is his hyphen: join the word. Word division is his: ⲉⲧⲃⲉⲟⲩ, ⲉϥϫⲱⲙⲙⲟⲥ, ⲙⲛⲣⲱⲙⲉ stay as printed. Comma and stop
  close up to the word before. No quotation marks are added: ϫⲉ marks where speech begins.
- Zoega prints almost no strokes over letters. The few he prints are kept (U+0304 after the letter); none are added.
- Look-alikes in his type: ⲡ / ⲛ (the bar of ⲡ sticks out on both sides), ⲏ / ⲛ, ⲉ / ⲥ / ⲟ, ⲩ / ⲧ. Settle them on an enlarged crop, and
  then by the grammar; where neither settles it, write UNSURE in the log.
- Clear misprints: pipeline README rule 5b.
- A numeral letter with a stroke is a number: its reading is the Coptic number word (pipeline README, "Numbers are words").

## Parts
A part is every complete saying that **begins** on its pages, after the end of the part before it; the last one runs over onto the next
page. Each printed paragraph is one paragraph. If a long story leaves fewer than about 80 words for a part, extend the part by a page and correct the
next part's `pages` in parts.json, with a line in the log.

## Units and translation
- **Unit:** a sentence, or a speech with its "he said". Over about thirty words, cut at the strongest pause.
- **l** keeps the Coptic order and joins with hyphens what one Coptic word holds: ⲡⲁϩⲏⲧ "my-heart". Coptic runs words together: a
  word of the print is often a whole phrase, and the glossary takes it apart.
- **i** is plain, spare English. The fathers speak briefly; do not smooth or preach.
- **Notes:** the grammar a reader meets again and again (explained once, then a nudge), and the life of the desert.

### House renderings
- ϩⲗⲗⲟ: "old man" (l "old-man"), the title of an experienced monk. ⲥⲟⲛ: "brother", a monk. ⲁⲡⲁ: "Apa", not "Abba" or "Father".
- ⲙⲁⲛϣⲱⲱⲡⲉ: l "dwelling-place", i "cell". ⲑⲟⲧⲉ ⲙⲡⲛⲟⲩⲧⲉ: "the fear of God". ϩⲏⲧ: "heart" in l; in i "heart" or, for thinking, "mind".
- ϩⲗⲟⲡⲗⲡ: l "be-wearied", i "grow weary": the monks' own trouble, Greek *akēdia*, listless despair.
- ⲛϭⲓ: l "namely" (it names the subject after the verb). ϫⲉ: l "that" or a colon. Names in their Coptic form (Poimēn, Paēse); the note gives the usual one.

## Glossary: `desert-fathers-glossary.json`
Every printed word form, lowercase: `reading · parts — meaning`, for example `əmpnute · ⲙ-ⲡ-ⲛⲟⲩⲧⲉ — of God; to God (ⲛⲟⲩⲧⲉ, god)`.
The **reading** is the pronunciation, one Latin sign per letter: ⲁ a, ⲃ b, ⲅ g, ⲇ d, ⲉ e, ⲍ z, ⲏ ē, ⲑ th, ⲓ i/y, ⲉⲓ i/y (ei where e- is a separate
element), ⲕ k, ⲗ l, ⲙ m, ⲛ n, ⲝ ks, ⲟ o, ⲡ p, ⲣ r, ⲥ s, ⲧ t, ⲟⲩ u/w, ⲩ after a vowel w, ⲩ in Greek words ü, ⲫ ph, ⲭ kh, ⲯ ps, ⲱ ō, ϣ š, ϥ f, ϩ h, ϫ č, ϭ kʸ, ϯ ti,
ⲅⲅ ng; ⲟⲟⲩ is ow (ⲉⲣⲟⲟⲩ erow). Add ə (only ə) where a consonant carries its own syllable: ⲛϩⲏⲧϥ ənhētəf. The check takes the ə away and compares the rest with
the letters. The build makes each unit's transliteration line from these readings. Greek words are marked "Greek".

## Honesty note
Part 001 carries it in `about`: a few letters are supplied, some meanings are best guesses.

## Voice
None yet. When voicing is allowed again, the voice is chosen by the phoneme check (`phone_score.py`): the German carrier voice with the
readings above as sounds, against Gemini. The higher score wins.
