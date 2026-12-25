# Lectorium pipeline — how texts are produced and published unattended

*Written 2026-09-14, the day this publishing model was proved.*

**What is finished and what is left: read `/STATUS.md` at the repository root.** It is generated from
the queues, `parts.json`, `DONE` and `BLOCKED` files by `.github/scripts/build_status.py` on every change,
so it is always current. Status lines in plans, notes, memory or scheduled-task prompts go stale; never
report status from them (2026-12-09).

Lectorium's texts are prepared by scheduled Claude runs (routines at claude.ai/code) that have
**this repository attached**, which is what lets them push. The site is GitHub Pages served from
`main`, so a push to `main` is publication. Each language or work has its own folder here with:

- the verified public-domain **source text** and a `parts.json` describing how it is cut;
- **conventions.md** — the editorial rules for that work, distilled from its published parts;
- **plan.md** — the parts and their status;
- **runbook.md** — what one run does, step by step;
- a **validator** the run must pass before pushing;
- `LOG.md`, `QUESTIONS.md`, `claims/` — the run's own records.

Rules that apply to every run, whatever the work:

1. The repository is the only source of state. Derive what is published from the files in it, not
   from memory, not from a log line.
2. One batch per run, claimed before drafting, gated before pushing, pushed to `main` with an
   ordinary commit; rebase-and-retry on a moved `main`, never force.
3. Sole-source translation: the public-domain original plus public-domain reference works. No
   modern translation is opened for wording.
4. The owner is not present. Decisions go in `QUESTIONS.md` with what was decided meanwhile;
   nothing waits on him. A run never sends email, never uses Google Drive, and never creates,
   changes or disables a routine.
5. **Missing punctuation in the pinned source is corrected by the run, without asking.** If the
   source drops a stop, comma or other mark that the printed edition has (or that an already-published
   part prints for the same line), the run adds it to the source file, updates the `sha256` of every
   part containing that line in `parts.json`, makes the draft's `t` match, and carries on. Limits:
   punctuation only, never a letter, accent or word; one mark per place; nothing else in the source
   changes. Record each correction (work, line, mark added, parts re-pinned) in the work's `LOG.md`.
   The owner approved this on 2026-10-06 (first cases: Odyssey 16.185 and 17.146); the run does not
   need to ask, and does not need to stop. A defect that is not punctuation still goes to `QUESTIONS.md`.
5b. **Clear misprints in the source are corrected in the reading text** (owner's rule,
   2026-11-06, for every text). Where the printed edition or manuscript has an error the sense
   allows only one way to read — a wrong or misplaced letter, a dropped letter, a word set twice,
   a misnumbered section — the reader sees the corrected text, and that unit's note opens with the
   print's reading ("The print has X, a misprint for Y, corrected here."). This overrides any
   "keep exactly as printed" rule in a work's conventions for misprints. It does not cover the
   source's own language or spelling habits (dialect forms, old orthography, an edition's
   consistent abbreviations), and it does not cover doubtful readings: where more than one reading
   is possible or the correction is a guess, keep the print and say so in the note. Never change
   the archived or pinned source itself to make a correction; record it where the work's checks
   expect it (the Nights: `nights/emend.json`), or, where a work has no such list yet, in the
   work's `QUESTIONS.md` with the correction and the place, and publish the part with the
   correction in the text if its checks allow, otherwise as printed with the note.
6. Audio for modern languages is built by `.github/workflows/audio.yml` on the runner when a root
   `*.json` is pushed; ancient-language audio is a separate phase per work.
7. **If a piece can't be done, set it aside and keep going** (owner's standing rule, 2026-10-16).
   A firing must not be spent stopping on a problem. When a run cannot produce part of the text —
   the source is damaged or unreadable, the conventions do not cover the case, or the content is
   something you will not translate — set aside the smallest piece you can (a few lines rather
   than the whole part, night or chapter), finish and publish the rest, and mark the gap for the
   reader with a short note (on the unit before the gap: `"gap": "<where>"`, and an entry
   `{"id", "file", "gap", "label"}` in the root `gaps.json`, so the owner can fill it later from
   `add-passage.html`; a run never writes `owner-inserts/`). Record in `QUESTIONS.md` exactly what was set aside, where and why.
   If the piece cannot be published at all without what is missing, mark it blocked: add its id
   and the reason, one per line, to `BLOCKED` in the work's folder, then go straight on to the
   next piece **in the same firing**. When finding the next part, pass over every id listed in
   `BLOCKED`; a blocked part is not retried until the owner rules on it, and a work whose only
   unpublished parts are blocked counts as finished for the queue (write `DONE` and say so in
   `QUESTIONS.md`). This overrides any "write it down and stop" in a work's runbook. A firing
   should end with something published unless there was truly nothing left it could do.

## Models — the cheapest one that does the job (owner's standing rule, 2026-10-12)

Every run, in every routine: if Sonnet can do a piece of work without losing accuracy, Sonnet does
it (`model: "sonnet"` in the Agent call). The strongest model available (the routine's own — Opus,
or Fable) is kept for what needs it, and is used freely there.
- **Sonnet:** mechanical and copying work — shaping text already cut by a script into the work's
  JSON, glossary entries, reformatting, applying a decided list of edits, summarising logs, checking
  coverage or file lists; and any role a runbook gives to Sonnet.
- **Strongest model:** reading scans and plates where no second reader checks the result, drafting
  translations and notes, adversarial review, adjudicating disputes, and any judgment where an error
  would reach the reader unnoticed.
- Sonnet's output is checked by script or by a strongest-model reviewer wherever it matters; never
  take its word that it checked itself.
- Where a work's runbook names a model for a role, follow it. If a Sonnet role keeps producing errors
  that the review has to catch, move that role back to the strongest model and say so in
  `QUESTIONS.md`. The LOG line says which roles ran on Sonnet.

## The queue — one routine for every work, forever

There is one routine, *Lectorium — text pipeline*, for all works. It does not know which text it is
working on until it reads `queue.txt` in this folder: one work-folder name per line, in the order
the owner wants them produced (blank lines and lines starting with `#` are ignored). A work is
finished when its folder contains an empty file named `DONE`, which the work's own runbook creates
when the last part is published.

What a run does first, before reading anything else:

    git pull
    for each name in .github/pipeline/queue.txt, in order:
        if its source record is refused (check_sources.py --work <name>) → pass it over
        if .github/pipeline/<name>/DONE does not exist → this is the work; open its runbook.md and follow it
    if every listed work has a DONE marker → stop at once

Stopping at once means: no other file read, no commit, no LOG line, no message to anyone. An idle
firing must cost almost nothing, because the routine keeps its schedule while the owner is between
texts, and only the queue decides whether there is work. Adding a text to Lectorium is: put its
folder here (source, parts, conventions, runbook, validator), add its name to `queue.txt`, and
delete any stale `DONE`. Nothing about the routine itself changes.

The laptop's old five-minute "auto-publish" task (OneDrive master → repository) has been retired in
favour of this model; the repository is the master now.

`HEARTBEAT.md` is the record of the 2026-09-14 smoke test that proved a routine can push.

## Background intro (Zev, 2026-12-17) — every work

Every work in the library has a plain reader-facing intro in `works.json` at the root of the
repository, keyed by the work's `workEn` in `stories.json`. The reader shows it at the top of the
Background box on **every** part of the work. Three to six sentences, in plain English, that say:

1. **what the text is** (epic, scripture, law code, fairy-tale collection, inscription…);
2. **what tradition or religion it belongs to** (Jain, Confucian, Zoroastrian, Canaanite…);
3. **roughly when it was written** (and by whom, where known; say "tradition ascribes" where it does);
4. **what it is about.**

Edition and publication history does not belong in the intro: it stays in each part's `source`
field (shown folded under "Edition and sources") and on the Editions page. A part's own `about`
is for that part ("This part: …"); a one-part work may carry its intro in `about` alone.

A run that publishes the **first part of a new work** adds its `works.json` entry in the same
commit. `STATUS.md` lists any work still missing one under "Works missing a background intro".

## Source records (Zev, 2026-12-22) — every work, before its first part

A public-domain book is not enough: the **digital file** the text is taken from must be free for
commercial use too. Read the original from scans of the old book by default. A typed or OCR'd file made
by someone else may be used only if its own terms allow commercial use. A file with its own copyright
notice, a non-commercial licence, or no stated terms is off limits, also when "only the signs" are taken.

Every work has a record in `text-sources.json` in this folder, keyed by `workEn`: `folder`, `edition`,
`editionYear` (before 1930, or `editionException` saying why not), `file` (`kind` scan / typed / photo,
`name`, `url`, `licence`, `terms`), `checked` (the date the terms were read) and `witnesses` (other texts
it was compared with). A work read from several scans lists the others in `moreFiles`, each described like
`file` and held to the same rules. `licence` is one of `PD`, `PDM`, `CC0`, `CC-BY`, `CC-BY-SA`, `PG`, or `PERMISSION`
with a `permission` line; anything else is refused. Open the page that states the terms; do not assume
them (Internet Archive, HebrewBooks and university libraries all have items that forbid commercial use).

**Add the record when a text is chosen, before any transcription.** Then:

- `python3 .github/scripts/check_sources.py --work <folder>` says OK or REFUSED. `r3.py next` and
  `r3.py claim` ask it and pass over a refused work, so no run spends anything on it.
- The publish workflow leaves every refused part off the site, and the audio workflow does not voice it.
- `STATUS.md` lists the problems.

`hold` (a whole work) and `partHolds` (single parts) state a known problem in plain words. `live` lists the
parts that were already published when it was found: they stay up until the owner decides. When a held work
is re-made from a good file, point the record at that file, remove `hold`, and list the parts not yet
re-made in `partHolds`. Never clear a hold only to get a part out.

## Numbers are words (Zev, 2026-12-09) — every work, every language

"When there is a number, we show clearly how to pronounce the number word in that language." A number written
as figures or number signs (cuneiform wedges, Ethiopic ፫፻, Hebrew letter-numbers, Roman or Greek numerals,
Devanagari digits, hieroglyphic strokes) keeps its printed form in `t`, but everything the reader HEARS or READS
ALOUD gives the number word of the text's own language:
- the pronunciation layer (`say` on the word; the unit's `tr`) carries the number word, never the figure;
- the word popup shows the figure's value (`num`) and how it is said (`say`), plus `numNote` where the spoken form
  is reconstructed or uncertain;
- the voice reads the number word (for a voice that reads the original script, the unit's `say` / the word's
  `spoken` spell it out in that script).
Where the language's number word is genuinely unknown (most Hittite numerals), do not invent one: use the reading
scholars use aloud and say so in `numNote`. Where a figure is not a number at all (the Kalpasūtra's 2 = "say it
again", Sanskrit ā3 = a drawn-out vowel), give what it stands for. Shared helpers and the check:
`.github/scripts/numwords.py`; `run3/r3lib.words_checks` refuses a numeral word whose `say` is still a figure.

## Run 3 — the unusual texts (since 2026-10-12)

A second, separate routine works through `queue-run3.txt` (Hammurabi, Kebra Nagast, Secret History, Mabinogi,
Cid, Azatiwada, Sumerian King List) with its own tools in `run3/` — see `run3/README.md` and `run3/RUNBOOK.md`.
It never reads or changes `queue.txt`, and the text pipeline never reads `queue-run3.txt`.

## What comes next (Zev, 2026-12-09)

- **The Rāmāyaṇa** (`ramayana/`, Kumbakonam edition, Nirṇayasāgar Press 1905) is on Run 3 after Afanasyev: one sarga
  per part, in book order, all seven kāṇḍas (about 650 sargas); pages come by rolling fetch.
- **The Śiva Purāṇa** goes on past its 63-chapter wave 1 through the whole Purāṇa (waves 2–9, 464 parts; see
  `shiva-purana/conventions.md`), on Run 4.
- **The Mahābhārata: not yet.** When the Nights run finishes, it becomes the next long "endless" run on that routine's
  slot. Edition: a pre-1930 vulgate — the Bombay text (Nīlakaṇṭha's, e.g. Gaṇpat Kṛṣṇājī 1862–63 or a pre-1930
  reprint) or the Calcutta edition (1834–39); not the Pune critical edition. (The Kumbakonam southern edition of
  1906–14, by the Rāmāyaṇa's editors, is on archive.org too — a fallback if no vulgate scan is usable.) Pilot first,
  as always.
- **The Guru Granth Sahib: after the Mahābhārata** (Zev, 2026-12-09). Much shorter than the Mahābhārata (1,430 angs,
  about 5,900 shabads; roughly 480 parts), so a finite run. Pilot first: Japji Sahib (angs 1–8). Edition, pronunciation
  convention, rāga field, voice and the protocol defaults (no page images, scans kept out of the public repo) are in
  `guru-granth-sahib/plan.md`. Planning only so far; not on any queue file.
