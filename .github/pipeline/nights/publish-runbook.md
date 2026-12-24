# Runbook — publishing one night

*Added 2026-09-18. The transcription runbook (`runbook.md`) gets the words off the page; this one
turns them into something a reader can open. `runbook.md` step 0 decides which of the two a given
firing does — you are here because a complete night was sitting unpublished.*

**Why this exists.** Transcription alone builds an archive nobody can read. The owner's rule is
that the reading edition must never fall more than about one night behind the transcription, so
publishing takes priority over transcribing whenever a complete night is waiting. One night per
run, and a run that publishes does not also transcribe.

## 0. The unit

    python3 tools/nights_index.py            # the whole table, for the LOG
    python3 tools/nights_index.py --next     # the one unit to do, as JSON

`--next` gives `{night, id, start, end, lines}`. That is your unit; do not choose another, and do
not re-derive the boundaries by eye. If it prints nothing, there is no complete unpublished
night — you should not be in this runbook; go back to `runbook.md` step 0.

If the table prints `ORDINAL MISMATCH`, or `--next` prints `MISMATCH at night …` on stderr, a night
formula was missed or wrongly detected (the tool parses every ordinal to a number and checks it
against the night's position; it also refuses any unit over 400 lines). Publish nothing past it:
record it in `QUESTIONS.md` with what you found, and transcribe instead. (2026-10-04: for five
days `--next` printed nothing because the ordinal pattern did not know الحادية والعشرون; Nights
20–29 sat complete and unpublished while every firing transcribed. Fixed in `nights_index.py`.)

**Night 0 (`nights-frame-02`) is a special case.** It is the frame material between the pilot and
Night 1, and it overlaps the pilot. Read `nights-frame-01.json`'s last sentence, strip its
vowels, find those words in the archived lines, and begin your text at the word after them —
never at P03L01, which would republish what the pilot already covers. Say in the LOG where you
started.

## 0a. A passage you will not translate (owner's ruling, 2026-10-16)

Sometimes a night contains a passage you are not willing to translate (first case: Night 39, the
first slave's tale, which describes sexual acts involving children). The night is still
published. Do this, and nothing else differently:

1. **Leave the passage out, and keep it small.** Choose the smallest run of whole archived lines
   that covers what you will not translate — the whole of it. Before drafting, read on past the
   explicit lines: if the following sentences still describe or allude to the same acts, the
   range goes on to cover them too. (Night 39, 2026-10-16: the first range stopped two lines
   short; the next sentence carried on the same material and its note explained it, and an
   attended session had to widen the gap after publication.) Add it to `omit.json` in this folder (create it as a
   JSON list if it does not exist): `{"from": "P324L08", "to": "P324L19", "night": 39,
   "reason": "<one plain line>"}`. `check_slice.py` and `validate_night.py` skip those lines, so
   the rest of the night still gates exactly. Those lines get no story text, no translation, no
   transliteration, no glossary entries and no audio.
2. **Translate everything else in the night as usual**, including the rest of the same tale.
   End the sense unit before the gap at the last line you keep, and start the next one at the
   first line after it; close the `l` and `i` of the unit before the gap with ` […]`, and give it
   the `n` "A passage is skipped here for now." — nothing more: no reason, no page reference, no
   plan. Give that same unit `"gap": "<from>–<to>"` (the omit.json range, e.g.
   `"P324L08–P324L19"`), and add `{"id": "nights-NN", "file": "nights-NN.json", "gap": "<same>",
   "label": "<the night's part label>"}` to the list in `gaps.json` at the repository root. That
   is how the owner's page `add-passage.html` finds the gap and how the reader places the passage
   he supplies (`owner-inserts/<id>.json`, written by him only — never by a run).
3. **Tell the reader at the opening what the night holds that they are not seeing.** Set the
   story's `advisory` to one plain sentence (a string, no "more"): that this night contains a
   passage, skipped for now, in which <whose tale> describes sexual acts involving children.
   For Night 39: "This night contains a passage, skipped for now, in which the first slave's
   tale describes sexual acts involving children." Nothing about policies, reasons beyond the
   content, page references or plans. (Owner's ruling, 2026-10-16. When the owner supplies the
   passage, the advisory becomes a warning of what the reader will see; that change is made in
   an attended session, never by a run.)
4. **Record it**: the range and reason in `QUESTIONS.md` under the night, and in the LOG line.
   The owner adds the passage himself later; never retry, translate or restore it.

This is the rule for any such passage in any later night as well: leave it out, publish the rest.

## 1. Claim

Create `claims/publish-<id>.md` (e.g. `claims/publish-nights-03.md`) with the UTC time and your
session id; commit and push it before drafting anything. A claim under 3 hours old belongs to
another run — stop. Older than 3 hours, it is abandoned: overwrite it.

## 2. Read before drafting

`reading-conventions.md` — all of it, every run. Then open `nights-frame-01.json`, the pilot, and
look at how one sentence is built: vocalised `t`, IJMES `tr`, literal `l`, idiomatic `i`, note
`n`. It is the model; match it rather than inventing a house style per night.

Get your text:

    python3 tools/nights_index.py --text <night> > /tmp/unit.json

That is the archived lines, in order, with their page/line references. **The archive is the only
authority for the consonantal text.** You are adding vowels, translation, notes and glosses to
it; you are not re-reading the scan and not changing a letter. If a line looks wrong, leave it
and note it in `QUESTIONS.md` — correcting the archive is the transcription pipeline's job.

## 3. Segment

Cut the lines into sense units — sentences, not lines. A unit usually spans several archived
lines; keep the printed line's words in printed order and drop the line breaks. Where the archive
marks verse (`"v": true`), the sense unit is the verse block: set `"v": true`, keep the ` * `
hemistich separator, and put the line breaks back as `\n`. Do not flatten verse into prose.
Verse `t` is **copied from the archive as printed** — the edition points its verse, and that
pointing is final (`reading-conventions.md`, "Verse is copied, not vocalised"). Where the
edition leaves a verse line or a whole block **unpointed** (it does, from printed p. 111 on, in
stretches), vocalise it editorially like prose and say in `n` that the print has no marks there —
the owner's ruling of 2026-10-04.

Expect roughly 30–60 sense units for a night of ~120 archived lines.

## 4. Draft

Use the Agent tool, `general-purpose`, over **disjoint slices** of the sense units — ten or so
units each, four or five agents. Disjoint slices are what stop the glosses from diverging; the
pilot's overlapping drafters produced 61 conflicting entries and every one had to be swept.

Cut the slices on archived-line boundaries and record each slice's `--from` and `--to` refs
before you launch it: the check in 4a needs them.

Give every agent, in its prompt, the full text of `reading-conventions.md` and its own slice.
**Say in the prompt, in these words: "Verse lines are copied from the archive exactly as given,
marks and all; vocalise only verse words that arrive with no marks at all. Prose you vocalise
fully."** Never tell an agent to supply full tashkīl on its whole slice — on Night 8 that
instruction made every agent re-point printed verse.
Each returns, for each sense unit: `t` (vocalised prose; verse as printed), `tr`, `l`, `i` (omit
where the literal is already natural), `n` (only where genuinely useful), plus a glossary entry for every word form in
its slice. Have it write its result to a file (`/tmp/slice<N>.json`, sentences plus glossary)
rather than only into its reply — the file is what gets checked.

**Do not ask an agent to verify its own slice, and give no weight to a claim that it did.** On
Night 5 all five agents reported "verified mechanically, zero mismatches" and 1224 of 1798 tokens
were wrong: precomposed hamza is indistinguishable from the correct encoding to anyone reading
the text, model or human. Tell the agents the encoding rule; do not tell them to check it. The
check is yours, and it is a script:

### 4a. Check every slice by script, the moment it comes back

    python3 tools/check_slice.py /tmp/slice<N>.json --from <REF> --to <REF>

It runs the bare-strip identity on that slice alone against the archived lines. If it prints
`RESULT FAIL` with "mechanically repairable", run it again with `--fix`: it rewrites precomposed
hamza to the combining form wherever the edition prints the bare letter, puts the archive's own
spaces back where a drafter fused the stray `و` (or a line-break split) into its host word, joins
what a drafter split, and carries the same fixes into the slice's glossary keys. Anything it
cannot repair — a wrong, missing or extra word — it lists as `FAIL token N`. It also compares
every pointed verse word with the archive codepoint for codepoint (`FAIL ... verse word(s)
re-vocalised`); `--fix` puts the archive's word back and renames the matching glossary key.
A wrong, missing or extra word is a drafting
error, and you fix it by hand against the archive (never by re-reading the scan, never from
memory). Any glossary key it had to split is printed under `WARN`; rewrite those two meanings.

A slice goes into the night only after `check_slice.py` prints `RESULT PASS` on it. No
exceptions, and no "the agent said it was fine".

Then **one review agent over the whole night**: register consistency (the you/your rule, the
`al-` rule), glosses that disagree across slice boundaries, and a copyright echo check against
the two known traps in `reading-conventions.md`, and every glossary entry
that names a بِـ, لِـ or كَـ says what that prefix does in this night's sentence. It reports; you apply. It does **not** check
the hamza encoding — the script already has, and a reviewer will sooner or later recommend NFC
in good faith. The full-night gate in step 7 is the second, independent run of the same check.

## 5. The shared glossary

`nights-glossary.json` at the repository root, reached from the story by
`"glossaryFile": "nights-glossary.json"`.

**First publishing run only:** that file does not exist yet. Create it from the pilot's inline
421-entry glossary, then edit `nights-frame-01.json` to drop its inline `glossary` and carry
`glossaryFile` instead. This is the migration the corpus plan has been waiting on; do it as part
of the first night and say so in the LOG.

Merge your night's entries into it: add new keys, and **never overwrite an existing key with a
different meaning**. If an existing entry is actually wrong, fix it deliberately and say so in
the LOG.

## 6. Assemble

Write `nights-<NN>.json` (or `nights-frame-02.json`) at the repository root, with the metadata
`reading-conventions.md` specifies — `source`, `about`, `work`, `workEn`, `part`, `rtl`,
`script`, `trStyle`, `langCode`, `glossaryFile` — and `"audio": "audio/<id>"` (for example
`"audio": "audio/nights-03"`), placed after `trStyle` as in the published nights. Write the field
and nothing more: the repository's audio Action builds the clips and word timings by itself once
the story file lands on main (see `reading-conventions.md`, Audio). Never create or edit anything
under `audio/`.

Add the entry to `stories.json`, beside the other nights: `id`, `title`, `titleEn`, `language`,
`work`, `workEn`, `part`, `file`.

**`part` is the line the library shows, and it is the only thing a reader sees before opening the
night**, so it carries the night number and the tale's English name, nothing else — no page
ranges (they live in `source`): `Night 20 · The Three Apples, continued`. Use the same `part` in
the story file. A night that finishes one tale and begins another names both, in that order:
`Night 14 · The Second Qalandar's Tale ends / The Third Qalandar's Tale begins`. Keep the tale
name short and stable across nights — the name the tale's own heading gives it, not a summary of
what happens — and add `, continued` when a night picks a tale up mid-way. The frame story is
`Prologue · King Shahriyār and His Brother`. Decided by the owner 2026-10-04; the 21 earlier
entries were relabelled that day.

## 6b. Misprints

Correct clear misprints in the reading text and give the print's reading in the note, as
`reading-conventions.md` ("Misprints are corrected") says; add each one to `emend.json` before
running the slice check, and give each corrected word a glossary entry. Doubtful readings stay as
printed with a note. The archive is never changed.

## 7. Gate

    python3 tools/validate_night.py ../../../nights-<NN>.json --from <start> --to <end>

must print `RESULT PASS`. It also checks that pointed verse is exactly as printed (repair: `check_slice.py
--fix`, as below). The check that matters most is the bare-strip identity: the vocalised text,
with the combining marks removed, must equal the archive token for token. If every slice passed
4a this should pass first time; a failure here means a slice was merged without its check, or an
edit after 4a introduced a precomposed hamza — fix the word (`check_slice.py --fix` works on the
assembled file too, with the night's own `--from`/`--to`). **Never run NFC over the file to make
it pass**; that breaks every Arabic text in the library.

`git diff --stat` must show only: the new story file, `stories.json`, `nights-glossary.json`, and
your own pipeline files (claim, LOG, plan). Never `reader.html`, never `index.html`, never
another work's files.

## 8. Publish

Commit `Nights: night <N> published` (or `Nights: frame, part 2 published`). Push to `main`; if
`main` moved, `git pull --rebase` and push again, up to three times; never force. Then delete the
claim, update `plan.md`'s phase 2 table, append the LOG line, commit and push.

Confirm it is live: the site serves `stories.json` and the new file from `main` within a minute
or two.

## 9. Record

`LOG.md`, one line, under 400 characters: UTC time · the unit · sense units · glossary entries
added · tokens · anything a person should know. `QUESTIONS.md` for any decision the rules did not
settle, with what you decided meanwhile. Nothing waits on the owner.

## What a publishing run never does

Publishes more than one night; merges a slice that `check_slice.py` has not passed; re-points
the edition's printed verse; takes an
agent's word that it checked its own text; changes a letter of the archive; touches `reader.html`,
`index.html`, audio, or another work's files; opens a modern translation of the Nights for
wording; runs NFC over an Arabic file; sends email; uses Google Drive; creates, changes or
disables a routine.

## Volume 2 (from 2026-11-20)

From archive page 911 on, the text comes from volume 2. Archive page numbers there are 910 + the
page number the print shows, so in `source` write the edition as **vol. 2** and the printed
pages as the print numbers them (archive pp. 915–921 → "vol. 2, Calcutta 1839, printed pp.
5–11"), and the scan as archive.org aliflailaorbook02unkngoog. A night that runs from the end of
volume 1 into volume 2 cites both ("vol. 1, printed pp. 905–910, and vol. 2, printed pp. 4–6").

Some volume-2 pages are missing from the only scan (`source/pagemap.json`, `missing_printed_vol2`).
(2026-12-16: for vol. 2 pp. 359–366 the missing pages are 364 and 365, not 360 and 365 as that list
says; `tools/pagemap.py` `missing_printed()` carries the correction — use it, not the raw list.)
A night that spans one is published with the gap, marked the way step 2 of the skipped-passage
procedure above marks one: end the sense unit at the last line before the missing page, close its
`l` and `i` with ` […]`, give it the `n` "A passage is skipped here for now." (append it if the unit
already has a note), and start the next unit at the first line after the missing page, mid-sentence
if that is where the page begins. There are no lines to put in `omit.json` (the archive has none),
no `gap` field, no `gaps.json` entry and no `advisory`. `check_slice.py` gates exactly as usual,
because the archive simply has no lines there. Say in the LOG which page is missing.

## Volumes 3 and 4 (from 2026-12-24)

Archive pages 1610–2272 are volume 3 (Calcutta **1840**, printed page = archive page − 1609); pages 2273–3004
are volume 4 (Calcutta **1842**, printed page = archive page − 2272). In `source` name the volume, its own
year and its own printed pages. The scan is the copy of the Deutsche Morgenländische Gesellschaft in Halle,
with the files taken from archive.org alf-lila-w-lila-calactta2-alwan01.

**The opening of each volume stands before its first night label, and the index gives it to no night.**
- Volume 3: p. 3 and the upper part of p. 4 (P1612–P1613) are a preface by the editors; then, under the heading
  قالت بلغني, the tale of Sindbad begins and runs to a dawn formula at the foot of p. 4. The label of Night 537
  is the first line of p. 5 (P1614L01). `--next` offers Night 537 from there, which would lose the start of the
  tale. Publish the start together with Night 537: begin at the heading on p. 4, say so in a note, and leave the
  preface out, with a line in `QUESTIONS.md`.
- Volume 4 is the same: a new tale opens on p. 3 (P2275), and the label of Night 779 stands on p. 4 (P2276). When
  volume 3's last pages are archived, add its closing lines to `NOT_STORY` in `tools/nights_index.py`, as was done
  for P1609L15, so that Night 778 ends where its story ends.
