# Lectorium — what is finished and what is left

Generated from the repository by `.github/scripts/build_status.py` on every change to the library or a production folder. **This file is the status. Do not report status from notes, old plans, memory or scheduled-task prompts; read this file (or re-run the script).**

_Last changed: 2026-12-22 17:15 UTC_

Counting rule: a work is finished when its production folder has a `DONE` file, or when it has no production folder at all. Parts listed under "set aside" are in the work's `BLOCKED` file and wait for a decision; the queue moves past them.

## Text pipeline (`queue.txt`)

- **The Tale of Igor's Campaign** (`slovo`) — FINISHED: 11 parts published
- **The Bhagavad Gītā** (`gita`) — FINISHED: 18 of 18 parts published
- **The Odyssey (Homer)** (`odyssey`) — FINISHED: 119 of 119 parts published
- **Beowulf** (`beowulf`) — FINISHED: 44 of 44 parts published
- **The Iliad (Homer)** (`iliad`) — FINISHED: 159 of 159 parts published
- **Aeneid (Virgil)** (`aeneid`) — FINISHED: 99 of 99 parts published
- **The Analects (Lunyu)** (`analects`) — FINISHED: 20 of 20 parts published
- **The Tibetan Book of the Dead (Bardo Thödröl)** (`bardo-thodol`) — FINISHED: 13 of 13 parts published
- **Popol Vuh (The Council Book of the K'iche' Maya)** (`popol-vuh`) — FINISHED: 39 of 39 parts published
- **The Upanishads** (`upanishads`) — FINISHED: 18 of 18 parts published
- **Eclogues (Virgil) + Georgics (Virgil)** (`virgil`) — FINISHED: 31 of 31 parts published
- **Theogony (Hesiod) + Works and Days (Hesiod)** (`hesiod`) — FINISHED: 18 of 18 parts published
- **Mencius (Mengzi)** (`mencius`) — FINISHED: 34 of 34 parts published
- **Meditations (Marcus Aurelius)** (`meditations`) — FINISHED: 38 of 38 parts published
- **Enuma Elish** (`enuma-elish`) — FINISHED: 17 of 17 parts published
- **The Story of Sinuhe** (`sinuhe`) — FINISHED: 7 of 7 parts published
- **Adapa and the South Wind** (`adapa`) — FINISHED: 2 of 2 parts published
- **The Tale of the Two Brothers** (`two-brothers`) — FINISHED: 9 of 9 parts published
- **Sefer Raziel HaMalakh (The Book of the Angel Raziel)** (`raziel`) — ON HOLD, source record (see below): 349 of 351 parts published
- *Nothing left on this queue: the run is idle.*

## Run 3 (`queue-run3.txt`)

- **Laws of Hammurabi** (`hammurabi`) — FINISHED: 26 of 26 parts published
- **The Glory of Kings** (`kebra-nagast`) — FINISHED: 87 of 87 parts published
- **The Secret History of the Mongols** (`secret-history`) — FINISHED: 67 of 67 parts published
- **The Four Branches of the Mabinogi** (`mabinogi`) — FINISHED: 14 of 14 parts published
- **The Azatiwada Inscription (Karatepe) + The Azatiwada Inscription (Karatepe), Phoenician** (`azatiwada`) — FINISHED: 5 of 5 parts published
- **Sumerian King List** (`king-list`) — FINISHED: 9 of 9 parts published
- **Book of the Dead of Ani** (`ani`) — FINISHED: 51 of 51 parts published
- **The Kalpasūtra** (`kalpasutra`) — FINISHED: 32 of 32 parts published
- **Chunhyang (The Song of the Faithful Wife Chunhyang)** (`chunhyang`) — ON HOLD, source record (see below): 17 of 43 parts published
- **Afanasyev’s Russian Fairy Tales** (`afanasyev`) — WORKING NOW: 43 of 56 parts published
- **The Rāmāyaṇa of Vālmīki** (`ramayana`) — waiting in line: 98 of 648 parts published

## Run 4 (`queue-run4.txt`)

- **The Song of the Cid** (`cid`) — FINISHED: 51 of 51 parts published
- **The Book of Arda Viraf (Ardā Wirāz Nāmag)** (`arda-wiraz`) — FINISHED: 29 of 29 parts published
- **The Dhammapada** (`dhammapada`) — WORKING NOW: 23 of 27 parts published
- **The Śiva Purāṇa** (`shiva-purana`) — waiting in line: 13 of 464 parts published

## The Nights run

- **The Thousand and One Nights** — in progress: 400 nights published. Last log line: 2026-12-22T18:40Z (attended, error-review corrections, batch 2) · Nights 36-99 read through against the page (Vision drafts, then page images) and corrected; +~

## Not on any queue, not finished

Production folders with no `DONE` file that no scheduled run is working through (being set up, worked on in an attended session, or paused).

- **Guru Granth Sahib** (`guru-granth-sahib`) — 0 parts published
- **The Hittite Laws** (`hittite-laws`) — 18 of 18 parts published
- **The Idalion Bronze Tablet** (`idalion`) — 1 parts published
- **The Tale of Aqhat** — 1 part(s) published; one excerpt published; the rest waits for a usable edition of the tablets

## Works missing a background intro

Each work needs an entry in `works.json` (see `.github/pipeline/README.md`, "Background intro").

- *None.*

## Source record problems

Texts whose edition or digital file is not recorded or may not be used commercially (`.github/pipeline/text-sources.json`; see the pipeline README, "Source records"). Parts that were live when the problem was found stay up until the owner decides; new parts are withheld.

- **Aesop's Fables** — 358 part(s) live, 0 withheld: Needs the link to the scan it was read from.
- **Chunhyang (The Song of the Faithful Wife Chunhyang)** — 17 part(s) live, 0 withheld: Needs the University of Tokyo's permission, or a free scan of the same printing.
- **Grimms’ Fairy Tales** — 1 part(s) live, 0 withheld: Needs the 1857 text put back (archived in sources/khm-021-source.json).
- **Hávamál** — 4 part(s) live, 0 withheld: Needs the link to the scan it was read from.
- **Pirkei Avot (Ethics of the Fathers)** — 1 part(s) live, 0 withheld: Needs a free text of chapter 6: the 1913 Vilna printing is marked public domain on Sefaria.
- **Sefer Raziel HaMalakh (The Book of the Angel Raziel)** — 349 part(s) live, 0 withheld: Needs a free scan: Penn Libraries has the same 1701 printing marked "No Copyright - United States".
- **The Azatiwada Inscription (Karatepe)** — 4 part(s) live, 0 withheld: Needs the corpus editor's permission; no edition before 1930 exists.
- **The Azatiwada Inscription (Karatepe), Phoenician** — 1 part(s) live, 0 withheld: Needs the editors' permission, or a reading from photographs we may use; no edition before 1930 exists.
- **The Bhagavad Gītā** — 18 part(s) live, 0 withheld: Needs a printed edition from before 1930 recorded and checked.
- **The Book of Arda Viraf (Ardā Wirāz Nāmag)** — 29 part(s) live, 0 withheld: Needs a free scan of the same 1872 book.
- **The Four Branches of the Mabinogi** — 14 part(s) live, 0 withheld: Needs its punctuation redone from the 1907 book.
- **The Glory of Kings** — 86 part(s) live, 0 withheld: Still the typed file (Ran HaCohen, after Michal Jerabek 1995; noncommercial use only), not yet re-read from the 1905 pages. Free to every reader until then (owner, 2026-12-22).
- **The Stele of Yisüngge (the ‘Chinggis Stone’)** — 1 part(s) live, 0 withheld: Needs its five-line reading checked against a reading from before 1930.
- **The Tale of Aqhat** — 1 part(s) live, 0 withheld: Needs a publisher's permission; no edition before 1930 exists.
- **The Upanishads** — 18 part(s) live, 0 withheld: Needs a printed edition from before 1930 recorded and checked.

## Finished and live

Every other work in the library (`stories.json`), with its number of published parts.

| Language | Work | Parts |
|---|---|---|
| Akkadian (Middle Babylonian) | Adapa and the South Wind | 2 |
| Akkadian (Old Babylonian) | Laws of Hammurabi | 26 |
| Akkadian (Standard Babylonian) | Enuma Elish | 17 |
| Ancient Greek | Aesop's Fables | 358 |
| Ancient Greek | Meditations (Marcus Aurelius) | 38 |
| Ancient Greek | The Iliad (Homer) | 159 |
| Ancient Greek | The Odyssey (Homer) | 119 |
| Ancient Greek | Theogony (Hesiod) | 10 |
| Ancient Greek | Works and Days (Hesiod) | 8 |
| Classical Chinese | Mencius (Mengzi) | 34 |
| Classical Chinese | Tao Te Ching (Daodejing) | 81 |
| Classical Chinese | The Analects (Lunyu) | 20 |
| Classical K'iche' | Popol Vuh (The Council Book of the K'iche' Maya) | 39 |
| Classical Tibetan | The Tibetan Book of the Dead (Bardo Thödröl) | 13 |
| French | Tales of Times Past (Perrault) | 9 |
| Ge'ez (Classical Ethiopic) | The Glory of Kings | 87 |
| German | Grimms’ Fairy Tales | 210 |
| German | Struwwelpeter | 11 |
| Hebrew | Pirkei Avot (Ethics of the Fathers) | 6 |
| Late Egyptian | The Tale of the Two Brothers | 9 |
| Latin | Aeneid (Virgil) | 99 |
| Latin | Eclogues (Virgil) | 10 |
| Latin | Georgics (Virgil) | 21 |
| Latin | Metamorphoses (Ovid) | 123 |
| Luwian | The Azatiwada Inscription (Karatepe) | 4 |
| Middle Egyptian | Book of the Dead of Ani | 51 |
| Middle Egyptian | The Story of Sinuhe | 7 |
| Middle Mongol | The Secret History of the Mongols | 67 |
| Middle Mongol | The Stele of Yisüngge (the ‘Chinggis Stone’) | 1 |
| Middle Persian (Pahlavi) | The Book of Arda Viraf (Ardā Wirāz Nāmag) | 29 |
| Middle Welsh | The Four Branches of the Mabinogi | 14 |
| Old East Slavic | The Tale of Igor's Campaign | 11 |
| Old English | Beowulf | 44 |
| Old Norse | Hávamál | 4 |
| Old Persian | The Behistun Inscription of Darius | 23 |
| Old Spanish | The Song of the Cid | 51 |
| Phoenician | The Azatiwada Inscription (Karatepe), Phoenician | 1 |
| Prakrit | The Kalpasūtra | 32 |
| Sanskrit | The Bhagavad Gītā | 18 |
| Sanskrit | The Upanishads | 18 |
| Sumerian | Sumerian King List | 9 |

