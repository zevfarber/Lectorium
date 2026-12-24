# Runbook — one unattended run of the Nights transcription pipeline

This is the procedure behind the routine *Lectorium — Nights transcription* (twice nightly). The
repository owner (Zev) set it up and is not present during runs; he does not read code, so every
decision here is yours within these rules, and anything you cannot decide goes into `QUESTIONS.md`.

**What this pipeline produces:** the verified Arabic text of Macnaghten's *Alif Laila* (Calcutta
1839), page by page, as page archives in `archive/` — **and**, from those archives, the readable
nights the site actually serves. Two jobs, one firing each; step 0 chooses.

## 0. Which job this run does

**State, 2026-12-24.** Volumes 1 and 2 are transcribed and published (to Night 536, archive p. 1609).
Volumes 3 and 4 are in `source/` since today: the next page to transcribe is **PDF 1634** (vol. 3 p. 3).
The work ends with volume 4 (PDF 3026). An empty answer from `--next` does not mean the work is finished.

Changed 2026-09-18. Transcription alone builds an archive nobody can read, and at eight pages a
run the unreadable backlog grew faster than anyone would ever clear it. The owner's rule now: the
reading edition never falls more than about one night behind the transcription.

So, after `git pull` and before anything else:

    python3 tools/nights_index.py --next

- **It prints a unit** → a complete night is sitting unpublished. **Publish it**: stop reading
  this file and follow `publish-runbook.md` instead.
- **It prints nothing** → every complete night is published. **Transcribe** the next eight pages:
  continue with 0.1 below. But first look at the plain table (`nights_index.py` with no flag): if
  the last complete night is far behind the last archived page — more than two nights' worth of
  pages, say 20 — the tool is failing to see a night formula, not telling you there is nothing
  to publish. Record it in `QUESTIONS.md` with the formula it missed and transcribe this run,
  but say so plainly in the LOG. (2026-10-04: `--next` printed nothing for five days because the
  ordinal pattern did not know الحادية والعشرون; ten complete nights waited while every
  firing transcribed.) If it prints `MISMATCH at night …` on stderr, same thing: record and
  transcribe, publish nothing.

That is the whole decision, and it is self-regulating: eight pages yield about one and a half
nights, so transcription proceeds at roughly two runs in five and the backlog stays at a night or
so. Nothing here needs the owner, and the ratio needs no tuning.

## 0.1 Orientation (a transcribing run)

1. `git pull`. Read `.github/pipeline/README.md`, this file, `conventions.md`, `plan.md`,
   `LOG.md` and `QUESTIONS.md` (if present). Do **not** read the archives in full; open one
   (`archive/pp003-012.json`) to see the shape.
2. Derive the state from the repository: the last transcribed PDF page is the highest page in
   the `pages` field across `archive/pp*.json` (`printed pp. A-B (PDF pages X-Y)`; use Y). The
   next batch is PDF pages **Y+1 … Y+8** (eight pages per run), with three rules from
   `source/pagemap.json` (volume 2 connected 2026-11-20):
   - **A batch never crosses the end of volume 1.** Volume 1's last page is PDF 932 (printed
     p. 910, the colophon); a batch that would run past it stops at 932, even if that makes it
     short. The batch after it starts at **PDF 936**, the first text page of volume 2 (PDF
     933–935 are volume 2's title leaves and are never transcribed).
   - **Pages listed under `exclude_pdf` are skipped**, and the batch takes the next pages after
     them so that it still holds eight real pages. They are placeholder pages standing in for
     pages missing from the only scan of volume 2 (printed pp. 20–21, 42–43, 360, 365, 386–387,
     578–579). Run `nights_ocr.py` around them (two calls into the same `--out` folder), write the
     archive name and `pages` field from the first and last real page, and say in the LOG which
     pages were skipped. The page join across a missing page will not read as one sentence; that
     is expected — note it, do not hunt for a lost line.
   - **A batch never crosses the end of volume 2 or volume 3 either.** Volume 2 ends at PDF 1631 and
     volume 3's text starts at **PDF 1634**; volume 3 ends at PDF 2294 and volume 4's text starts at
     **PDF 2297**. The two half-title leaves between them are never transcribed.
   - **Volume 4 ends at PDF 3026.** The story ends on PDF 3025 (vol. 4 p. 731); PDF 3026 (p. 732, headed
     خاتمة الطبع) is the printer's colophon: transcribe it, but it belongs to no night, so add its
     first line to `NOT_STORY` in `tools/nights_index.py`. If Y = 3026 there is nothing left to
     transcribe. Create the empty marker `DONE` only when Night 1001 (label on PDF 3021) is
     **published** too: `--next` never offers the last night, because no later label follows it, so
     publish it by hand first. Then `DONE`, a LOG line, commit, push, stop.

   **Volumes 3 and 4: page numbers.** Volume 3's page *n* is archived as page 1609 + *n*, volume 4's as
   2272 + *n*; printed = PDF − 22 still holds everywhere. `header_number()` in `tools/pagemap.py` gives
   the number the page itself should show. Five pages carry a wrong number in print
   (`header_misprints` in `pagemap.json`): vol. 3 pp. 206, 229, 381, and vol. 4 pp. 727–728, whose
   numbers are exchanged while the text runs on correctly.

   **Volume 2's page numbers.** Archive page numbers carry on from volume 1: a volume-2 page
   whose own header reads *n* is archived as page 910 + *n* (refs `P915L01` for its p. 5), and
   printed = PDF − 22 still holds everywhere. So when you confirm a batch's first page against
   its header, add 910 to what a volume-2 header shows. PDF 1291–1298 (vol. 2 pp. 359–366) are
   flagged `uncertain` in `pagemap.json`; read its note before transcribing them.
3. Claim: create `claims/pp<Y+1>-<Y+8>.md` with the UTC time and your session id, commit and
   push it before doing anything else. If a claim for those pages exists and is less than 3 hours
   old, another run holds it — stop. A claim older than 3 hours is abandoned; overwrite it.

## 1. Tools

Everything is under `.github/pipeline/nights/`. Make the environment ready (skip what is already
present; none of this needs approval):

    pip install opencv-python-headless numpy pymupdf
    apt-get install -y poppler-utils tesseract-ocr        # if apt works; otherwise pymupdf renders and the draft is skipped

**The OCR model.** `tools/td/calc.traineddata` is Tesseract's Arabic model fine-tuned on this
book's type. If the file is missing from the repository (it was too large for the first upload),
build it once and commit it, so later runs skip this:

    cd .github/pipeline/nights/tools
    curl -L -o td/arabest.traineddata https://raw.githubusercontent.com/tesseract-ocr/tessdata_best/main/ara.traineddata
    unzip -o lines.zip                       # the verified training lines (png + gt.txt)
    TD=td ITER=1500 bash finetune.sh         # ~10 min CPU; writes td/calc.traineddata

If `lstmtraining` is not available, use `--model arabest` in the call below instead (a slightly
weaker draft) and say so in the LOG. `arabest.traineddata` itself is never committed (fetchable).

`tools/nights_ocr.py` renders, finds the lines, OCRs a draft with the model, and writes per-page
crops and bands. If `tesseract` cannot be installed the script still runs and the
draft is empty — the correction agents then transcribe from the crops alone. That costs a little
more attention, not correctness.

The scan is split into 50-page chunks in `source/`: `calcutta2-vol1-p<A>-<B>.pdf` and, for
the other volumes, `calcutta2-vol2-…`, `-vol3-…` and `-vol4-p<A>-<B>.pdf` hold absolute PDF pages A–B (the
numbering runs on: volume 2 starts at 933, volume 3 at 1632, volume 4 at 2295). Pass `--offset A-1` so output folders carry absolute page numbers. A batch that straddles two
chunks is run as two calls into the same `--out` folder.

    python3 tools/nights_ocr.py --pdf source/calcutta2-vol1-p001-050.pdf --pages 31-38 --offset 0 \
        --out /tmp/run --tessdata tools/td --model calc --vision vision

**The Vision draft (from 2026-10-11).** `vision/p<ppp>.json` holds Google Cloud Vision's reading of
each page, fetched ahead of you once a day by the GitHub workflow *Nights Vision drafts*
(`tools/vision_draft.py --fetch`; this sandbox cannot reach Google, the runner can). With
`--vision vision`, every page that has one gets its draft from Vision (about 88–90 % of words exact,
against 50–60 % for Tesseract); each printed page line says `draft vision` or `draft tesseract`.
A batch whose pages all have Vision drafts does not need Tesseract installed at all, so skip the
model build and the apt step for it. If any page of the batch lacks one, the fetch has fallen
behind: use Tesseract for those pages as before and say so in the LOG. Never edit `vision/`;
it is the workflow's.

Read its output. A line `<-- GATE` means a double-pitch gap: a line may have been dropped by the
detector. That is not a stop — the page bands cover it — but note the page for the adjudicator.

## 2. Transcribe — two independent passes, one adjudication

Use the Agent tool, `general-purpose`, in waves of four pages at a time.

**Pass 1** — for each page, one agent: prompt = `prompts/correct.md` with `__DIR__` replaced by
the absolute path of `/tmp/run/p<ppp>` and `__OUT__` by `pass1.json`. Tell it to read the prompt
file and follow it. Record each agent's token count.

**Pass 2 is back on the strongest model since 2026-11-14** (no `model` override): Sonnet ran over ten
disputes a page in two batches running (PDF 567–574 and 575–582), so by the rule below it was retired from
this role; see `QUESTIONS.md`. The text below is kept for the record.

**Pass 2** — the same, fresh agents **on Sonnet** (`model: "sonnet"` in the Agent call), `__OUT__` =
`pass2.json`, and add to the instruction: *ignore pass1.json in that folder; do not open it*. Independence is the
point, and a different model makes the two passes more independent still: what either pass gets wrong shows up as a
dispute, and the adjudicator (strongest model, as is Pass 1) decides it from the image. Owner's rule of 2026-10-12
(`../README.md`, "Models"). Watch the dispute count: if Sonnet pages run well above the usual four disagreements
a page (more than ten a page across a whole batch), rerun Pass 2 on the strongest model for that batch, and if it
happens in two batches running, put Pass 2 back on the strongest model and say so in `QUESTIONS.md`. Put the
disputes per page in the LOG line.

**Diff** — `python3 tools/diff_passes.py /tmp/run <first> <last>` → `/tmp/run/disputes.json`.
Expect roughly four disagreements per page. Forty on one page means a pass went wrong; rerun
that page's worse pass before adjudicating.

**Adjudicate** — one agent for the whole batch: prompt = `prompts/adjudicate.md` with `__RUN__`
replaced by `/tmp/run`; tell it the page range so it reads every page join. It writes
`/tmp/run/verdicts.json`.

**Apply** — `python3 tools/apply_verdicts.py /tmp/run <first> <last> archive/pp<A>-<B>.json`
where A and B are the **printed** page numbers (PDF page − 20 from PDF page 50 on — the scan has two
duplicate leaves at PDF 48–49; − 18 before that; `apply_verdicts.py` uses − 20 since 2026-09-30 —
and always confirmed against the page's own printed header number), zero-padded to three digits. Read
its output: any `JOIN NOTE` that reports a broken join means a line is missing somewhere — find it
in the bands, fix `pass1.json` by hand from the image, and re-apply. Low-confidence verdicts go in
the LOG line.

## 3. Gate

    python3 tools/validate_archive.py archive/pp<A>-<B>.json --prev archive/<previous>.json

must print `RESULT PASS`. Read the page joins it prints; every one must read as continuous text.
`git diff --stat` shows exactly: the new archive (added), the pipeline files you touched (claim,
LOG, plan). Nothing else — never a file in the repository root, never another work's files.

## 4. Publish

Commit message: `Nights: pp. <A>-<B> transcribed`. Push to `main`; if `main` moved, `git pull
--rebase` and push again, up to three times; never force. Then delete your claim file, update
`plan.md` (last page done, pages remaining), append the LOG line, commit and push.

## 5. Retrain the OCR model (every run whose archive brings the total past a multiple of 200 lines)

The line images and verified text of every archived page are training data for the draft model,
and the draft gets better as the corpus grows. When `plan.md` says a retrain is due: for each page
of this batch, write `tools/lines/p<ppp>_<ll>.png` (the 1x flattened crop `nights_ocr.py` used;
regenerate with `--keep-ocr-crops`) and `.gt.txt` (the archived line, bare text, one line) — only
for lines whose crop matches exactly one printed line — then run `bash tools/finetune.sh` from
`tools/` (needs `lstmtraining`; `apt-get install -y tesseract-ocr` provides it; if unavailable,
skip and note it in the LOG). Commit the new `tools/td/calc.traineddata` and the lines with the
batch. Never commit a model that made the draft worse on the batch's own pages.

## 6. Record

`LOG.md`: one line per run — UTC time · PDF pages · lines archived · disagreements · low-confidence
verdicts · tokens (pass 1 / pass 2 / adjudication) · anything a person should know. Under 400
characters. `QUESTIONS.md`: decisions the rules do not settle, with what you decided meanwhile.
Do not send email, do not use Google Drive, do not create, change or disable any routine.

## What a transcribing run never does

*(A publishing run has its own list at the end of `publish-runbook.md`; it is the one kind of run
allowed to write a story file and `stories.json`.)*

Transcribes more than eight pages; touches `reader.html`, `index.html`, `stories.json`, audio,
any story file, or another work's files; edits `source/`; consults a modern edition or
translation of the Nights for the wording of a line (the images are the only authority); pushes
an archive that failed the gate; "corrects" the edition's spelling.
