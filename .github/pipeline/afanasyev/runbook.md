# Afanasyev, *Народныя русскія сказки*: what one run does

Everything is in this folder (`.github/pipeline/afanasyev/`). Read `conventions.md` first, then this file,
then do the steps in order. The model is the published pilot `kolobok.json` (repository root) and its draft
`drafts/kolobok/`. The owner is not present; decisions go in `QUESTIONS.md` with what you decided
meanwhile. Python: standard library, plus `pdftoppm` for page images. Model roles follow
`.github/pipeline/README.md` ("Models"): reading the page images, drafting and review on the strongest model;
the glosser on Sonnet, checked by the build and the reviewer.

## 0. Find the next tale
`git pull`. In `parts.json` the first part (by `order`) whose `status` is `todo` or `established` and that has
no live claim in `claims/` is yours. **One tale per run.** A claim older than 6 hours is stale: delete it.
Write `claims/<id>.md` (one line: date, "establishing" or "drafting"), commit and push it to `main`.
If no part is `todo`/`established`: see "End of a wave" below.

## 1. Establish the text (status `todo` → `established`)
1. Find the tale: `pages` in `parts.json` is the printed start page from the OCR'd table of contents;
   PDF page = printed page + `pdfOffset`. Confirm the tale number and title on the page image.
2. Render each page at 400 dpi (`pdftoppm -f N -l N -r 400 -gray -png <scan> /tmp/p`) and crop it into
   strips of 8–12 lines so every letter is legible; read the tale **letter by letter** from the images.
   The OCR (`source/raw/*_djvu.txt`) may be used only to find the place and as a check of your reading,
   never as the text.
3. Write `source/<id>.txt` in the format of `conventions.md` (comments naming scan and PDF pages; `@title`
   as printed; `@footnote` lines; paragraphs; `| ` verse lines). Keep misprints as printed and add each
   correction to `emend.json`.
4. Second reading: render the pages again and compare the file with the images line by line, by a
   separate subagent that did not make the first reading. Every disagreement is settled on the image.
   Record anything doubtful in `QUESTIONS.md`.
5. Correct `titleRu`, `titleEn`, `pages` in `parts.json`; set `source` (copy the pilot's wording, with
   this tale's number and pages) and `sha256` (`python3 -c "import afa_lib as A;print(A.source_sha('<id>'))"`);
   set `status` to `established`. If the tale is very long (over ~90 units), split by Afanasyev's
   variants into several parts (`<id>-a`, `<id>-b`, … with their own source files) and say so in `LOG.md`.
   Commit and push. If the run still has room, go on to step 2 with this tale; otherwise release the claim.

## 2. Draft — three roles, each a separate subagent with only the files named
**Drafter** (gets `conventions.md`, `source/<id>.txt`, `emend.json`, `mt-overrides.json`, and
`drafts/kolobok/units.json` as the model). Writes `drafts/<id>/units.json`:
`{title, titleEn, about, sayNames, sentences:[{t, l, i, n}]}`. `title` = the printed title in title case
with pre-1918 spelling (Колобокъ); `titleEn` = the English title (with the Russian name in brackets where it
is famous by that name); `about` = 2–3 plain sentences for the library, ending with the spelling sentence of
the pilot. `t` is cut from the source by a small script, never retyped (apply `emend.json` first: use
`afa_lib.emended`). Adds to `mt-overrides.json` every word whose modern spelling is not letter-for-letter
(conventions, "Modern spelling").

**Reviewer** (same files plus `units.json`; adversarial). Russian → `l` word by word (case, aspect, tense,
particles), `l` ↔ `i` agreement, every grammatical claim in every note true of this form here, every
emendation and footnote handled as the conventions say, the `mt-overrides.json` additions right (ё, endings),
no English that echoes a published translation. Edits `units.json` in place by script, never touching `t`;
writes `drafts/<id>/review.md` (every change and every finding refused, with the reason). Two passes.

**Glosser** (Sonnet; gets the list of forms not yet in `afanasyev-glossary.json` — `python3 -c` over
`afa_lib.tokens` of the units — the units, and the "Glossary" section of `conventions.md`). Writes
`drafts/<id>/gloss.json` (new keys, plus `"__broaden__"` for existing entries that do not cover a use here).
The reviewer's second pass checks every parse.

## 3. Build and gate
```
python3 build_afanasyev.py <id>      # refuses, changing nothing, on any failure; writes <id>.json, the glossary, stories.json
python3 validate_afanasyev.py <id>   # must print PASS; read every WARN
```
If you cannot make it pass: `git checkout -- .` from the repository root (and delete a half-built new
`<id>.json`), write the problem to `QUESTIONS.md`, set the part to `blocked`, release the claim, stop.

## 4. Publish
Set the part's `status` to `published`, append one line to `LOG.md` (date, id, units, new glossary keys,
broadened entries, review findings by severity, corrections, anything notable), add any new house rendering
to `conventions.md`, delete your claim, and commit everything (`<id>.json`, `afanasyev-glossary.json`,
`stories.json`, `drafts/<id>/`, the folder's records) as `Afanasyev: <id> — <English title>`. Push to `main`;
if `main` moved, `git pull --rebase` and push again; never force. The audio workflow voices the tale by
itself after the push (it reads `say`). Do not touch `reader.html`, `index.html`, audio, or other works.

## End of a wave
Waves 1 and 2 (Parts IV and V) are finished. Wave 3 is Parts I, II, III and VIII; its tales are all in `parts.json`.
The scan and `pdfOffset` of each tale are in its own entry. In the `source` line name the part and printing exactly:
- Part I or II: `Выпуски I и II, 3rd printing (изданіе 3-е, дополненное, К. Солдатенкова), Moscow, Gracheva i Komp., 1863`
  (Oxford copy, digitized by Google; Internet Archive narodnyiarusski01afangoog).
- Part III: `Выпускъ III, 2nd printing (изданіе 2-е К. Солдатенкова и Н. Щепкина), Moscow, Gracheva i Komp., 1860` (same scan).
- Part VIII: `Выпускъ VIII, изданіе К. Солдатенкова, Moscow, Gracheva i Komp., 1863` (Harvard copy, digitized by Google;
  Internet Archive narodnyiarusski00afangoog).
Confirm the wording on the title page (PDF 8, 420 and 11 of the scans) when the first tale of each part is established.
Afanasyev's own notes on Parts I–III are at the end of those parts, and on III–VIII in Part VIII from p. 251: useful
for the notes, not part of the tales.

When every wave 3 tale is `published` or `blocked`: if Parts VI–VII are not in `parts.json` and their scan is in
`source/raw/`, read their tables of contents from the page images, append the tales (`pdfOffset` found from one page,
`group: "Part VI"` / `"Part VII"`, famous ones first), commit, and take the first. If the scan is not there, or those
parts are done too, write `DONE` (with a line in `LOG.md`; blocked parts count as finished, README rule 7) and say in
`QUESTIONS.md` what is missing.
