# Videvdad: conventions (pilot, chapter 17, December 2026)

- **Text:** the Avestan of F. Spiegel, *Avesta* I (1853), read from the page images (archive.org `avestadieheilige01spie`),
  line by line into `source/<nnn>-avestan.txt`, then read a second time with the generated letters set under each printed line.
  Compared with Geldner (archive.org `dli.ministry.10011`), whose section numbers are used. Never typed from memory or from a website.
- **Chapter 17:** Spiegel PDF pp. 78–80; Geldner PDF pp. 704–705.
- **Letters:** `avscript.py` turns the transliteration into Avestan script. Spiegel's two shapes of θ (both occur in aθa) are one letter.
  His ṣ̌ is kept as printed, also where Geldner has š̌. Words end in a stop, and compounds stay divided, as printed.
- **Pahlavi:** Spiegel prints the Middle Persian translation and commentary (chapter 17: PDF pp. 438–441) in Pahlavi type with no
  Roman reading. It is left out until it can be read reliably; no guessed reading is published.
- **English:** made from the Avestan. Uncertain words are said to be uncertain in the note. No published translation is used for wording.
- **Build and check:** `python3 .github/pipeline/videvdad/build.py 017`.
- **Sound:** none yet.
