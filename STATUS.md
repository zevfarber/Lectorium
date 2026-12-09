# Lectorium — what is finished and what is left

Generated from the repository by `.github/scripts/build_status.py` on every change to the library or a production folder. **This file is the status. Do not report status from notes, old plans, memory or scheduled-task prompts; read this file (or re-run the script).**

_Last changed: 2026-12-09 10:10 UTC_

Counting rule: a work is finished when its production folder has a `DONE` file, or when it has no production folder at all. Parts listed under "set aside" are in the work's `BLOCKED` file and wait for a decision; the queue moves past them.

## Text pipeline (`queue.txt`)

- **The Tale of Igor's Campaign** (`slovo`) — FINISHED: 11 parts published
- **The Bhagavad Gītā** (`gita`) — FINISHED: 18 of 18 parts published
- **The Odyssey (Homer)** (`odyssey`) — FINISHED: 119 of 119 parts published
- **Beowulf** (`beowulf`) — FINISHED: 44 of 44 parts published
- **The Iliad (Homer)** (`iliad`) — FINISHED: 159 of 159 parts published
- **Aeneid (Virgil)** (`aeneid`) — FINISHED: 98 of 99 parts published
  - set aside: aeneid-086 — XI.492–497, a six-line period with no mark before the comma in 497, cannot be cut under the build's five-line and punctuation-ending rules; draft reviewed and ready in drafts/aeneid-086/ (QUESTIONS 79)
- **The Analects (Lunyu)** (`analects`) — FINISHED: 20 of 20 parts published
- **The Tibetan Book of the Dead (Bardo Thödröl)** (`bardo-thodol`) — FINISHED: 13 of 13 parts published
- **Popol Vuh (The Council Book of the K'iche' Maya)** (`popol-vuh`) — FINISHED: 39 of 39 parts published
- **The Upanishads** (`upanishads`) — FINISHED: 18 of 18 parts published
- **Eclogues (Virgil) + Georgics (Virgil)** (`virgil`) — FINISHED: 31 of 31 parts published
- **Theogony (Hesiod)** (`hesiod`) — WORKING NOW: 2 of 18 parts published
  - set aside: hesiod-001 — Th. 16–21 is one unpunctuated six-line period; build_hesiod.py requires every unit to end at punctuation and span at most five lines, so no valid cut exists (2026-12-09; see QUESTIONS.md)
  - set aside: hesiod-003 — Th. 243–252 (10 lines), 255–262 (8), 289–294 (6) are unpunctuated catalogue runs; build_hesiod.py allows at most five lines per unit, all ending at punctuation, so no valid cut exists (2026-12-09; see QUESTIONS.md)
  - set aside: hesiod-004 — Th. 338–345 (8 lines) and 349–361 (13) are unpunctuated catalogue runs; same build rule (2026-12-09; see QUESTIONS.md)
- **Mencius** (`mencius`) — waiting in line: 0 of 34 parts published
- **Meditations** (`meditations`) — waiting in line: 0 of 38 parts published
- **Enuma Elish** (`enuma-elish`) — waiting in line: 0 of 17 parts published
- **The Story of Sinuhe** (`sinuhe`) — waiting in line: 0 of 7 parts published
- **Adapa and the South Wind** (`adapa`) — FINISHED: 2 of 2 parts published
- **The Tale of the Two Brothers** (`two-brothers`) — waiting in line: 0 of 9 parts published

## Run 3 (`queue-run3.txt`)

- **Laws of Hammurabi** (`hammurabi`) — FINISHED: 26 of 26 parts published
- **The Glory of Kings** (`kebra-nagast`) — FINISHED: 87 of 87 parts published
- **The Secret History of the Mongols** (`secret-history`) — FINISHED: 67 of 67 parts published
- **The Four Branches of the Mabinogi** (`mabinogi`) — FINISHED: 14 of 14 parts published
- **The Azatiwada Inscription (Karatepe) + The Azatiwada Inscription (Karatepe), Phoenician** (`azatiwada`) — FINISHED: 5 of 5 parts published
- **Sumerian King List** (`king-list`) — FINISHED: 9 of 9 parts published
- **Book of the Dead of Ani** (`ani`) — FINISHED: 51 of 51 parts published
- **The Kalpasūtra** (`kalpasutra`) — WORKING NOW: 10 of 32 parts published
- **Chunhyang (The Song of the Faithful Wife Chunhyang)** (`chunhyang`) — waiting in line: 1 of 43 parts published
- **Afanasyev’s Russian Fairy Tales** (`afanasyev`) — waiting in line: 1 of 49 parts published

## Run 4 (`queue-run4.txt`)

- **The Song of the Cid** (`cid`) — FINISHED: 51 of 51 parts published
- **The Book of Arda Viraf (Ardā Wirāz Nāmag)** (`arda-wiraz`) — FINISHED: 29 of 29 parts published
- **The Dhammapada** (`dhammapada`) — WORKING NOW: 1 of 27 parts published
- **The Śiva Purāṇa** (`shiva-purana`) — waiting in line: 1 of 464 parts published

## The Nights run

- **The Thousand and One Nights** — in progress: 331 nights published. Last log line: 2026-12-09 (unattended, publishing run) · Night 332 (P1173L10–P1175L17, 48 lines) · 32 sense units (5 verse) · 2 strongest-model slices (~117k/~92k), check_slic

## Not on any queue, not finished

Production folders with no `DONE` file that no scheduled run is working through (being set up, worked on in an attended session, or paused).

- **The Hittite Laws** (`hittite-laws`) — 18 of 18 parts published
- **The Rāmāyaṇa of Vālmīki** (`ramayana`) — 0 of 648 parts published
- **Sefer Raziel HaMalakh (The Book of the Angel Raziel)** (`raziel`) — 1 parts published
- **The Tale of Aqhat** — 1 part(s) published; one excerpt published; the rest waits for a usable edition of the tablets

## Finished and live

Every other work in the library (`stories.json`), with its number of published parts.

| Language | Work | Parts |
|---|---|---|
| Akkadian (Middle Babylonian) | Adapa and the South Wind | 2 |
| Akkadian (Old Babylonian) | Laws of Hammurabi | 26 |
| Ancient Greek | Aesop's Fables | 358 |
| Ancient Greek | The Iliad (Homer) | 159 |
| Ancient Greek | The Odyssey (Homer) | 119 |
| Classical Chinese | Tao Te Ching (Daodejing) | 81 |
| Classical Chinese | The Analects (Lunyu) | 20 |
| Classical K'iche' | Popol Vuh (The Council Book of the K'iche' Maya) | 39 |
| Classical Tibetan | The Tibetan Book of the Dead (Bardo Thödröl) | 13 |
| French | Tales of Times Past (Perrault) | 9 |
| Ge'ez (Classical Ethiopic) | The Glory of Kings | 87 |
| German | Grimms’ Fairy Tales | 210 |
| German | Struwwelpeter | 11 |
| Hebrew | Pirkei Avot (Ethics of the Fathers) | 6 |
| Latin | Aeneid (Virgil) | 98 |
| Latin | Eclogues (Virgil) | 10 |
| Latin | Georgics (Virgil) | 21 |
| Latin | Metamorphoses (Ovid) | 123 |
| Luwian | The Azatiwada Inscription (Karatepe) | 4 |
| Middle Egyptian | Book of the Dead of Ani | 51 |
| Middle Mongol | The Secret History of the Mongols | 67 |
| Middle Mongol | The Stele of Yisüngge (the ‘Chinggis Stone’) | 1 |
| Middle Persian (Pahlavi) | The Book of Arda Viraf (Ardā Wirāz Nāmag) | 29 |
| Middle Welsh | The Four Branches of the Mabinogi | 14 |
| Old East Slavic | The Tale of Igor's Campaign | 11 |
| Old English | Beowulf | 44 |
| Old Norse | Hávamál | 4 |
| Old Spanish | The Song of the Cid | 51 |
| Phoenician | The Azatiwada Inscription (Karatepe), Phoenician | 1 |
| Sanskrit | The Bhagavad Gītā | 18 |
| Sanskrit | The Upanishads | 18 |
| Sumerian | Sumerian King List | 9 |

