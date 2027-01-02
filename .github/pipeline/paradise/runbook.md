# The Paradise of the Fathers — what one firing does

On the shared text pipeline's queue (`../queue.txt`), built on the Run 3 machinery. **Follow `../run3/RUNBOOK.md` exactly, with one change:
wherever it says `R3 next`, run `python3 ../run3/r3.py next main`.** Run every command from this folder. Read `conventions.md` first; for reading
pages, `letters.md`. Pillow and numpy are needed (`pip install pillow numpy`).

Parts are done in the order of `parts.json`: the Sayings first (paradise-153 to 268), then the Lives (001 to 152). The library sorts them into the
book's order by `seq`. The pages come by rolling fetch, about fourteen parts ahead; `R3 next` passes over a part whose pages are not here yet.

## ACTION establish
`R3 establish-packet paradise <id>` writes `drafts/<id>/establish.md`; follow it. If two separate readers are not available in this firing, do not
establish with one: say so in QUESTIONS.md, release the claim, stop.

## ACTION draft
1. `R3 packet paradise <id>` writes the packet (each paragraph with its transliteration) and `novel-forms.json` (form → transliteration) / `known-forms.json`.
2. **Drafter** (strongest model) gets `conventions.md`, `packet.md` and the latest published part. Writes `drafts/<id>/units.json`:
   `{"about": "<what happens in this part, one to three sentences>", "sentences": [{"t", "l", "i", "n"}]}`, `t` cut from the packet by a script. No `tr`, no `p`.
3. **Glosser** (strongest model for the first three parts after the pilot; then Sonnet, if the review of the third finds few errors; say which in the LOG):
   `drafts/<id>/gloss.json`, an entry for every novel form; `"__broaden__": {form: entry}` for a known one that does not cover this use.
4. `python3 hooks.py units <id>`: the units must tile the text, and no form may lack an entry.
5. **Reviewer** (strongest model, two passes; translates the Syriac before opening the English): RUNBOOK.md, plus every verb form, stem and point named in
   a note or entry, the `tr` of the whole part, every claim of history or Scripture, and echoes of published translations in `i`.
6. `R3 build paradise <id>`, `validate`, `publish`. The audio sweep voices it later.

After the last part, `R3 done paradise`.
