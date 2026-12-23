# The Táin — what one firing does

On the shared text pipeline's queue (`../queue.txt`), built on the Run 3 machinery like the Iroquois creation story.

**Follow `../run3/RUNBOOK.md` exactly, with one change: wherever it says `R3 next`, run `python3 ../run3/r3.py next main`**
(it reads `queue.txt`). Run every command from this folder. Read `conventions.md` first. Each part is established in one
firing and drafted in a later one.

The pages: `source/pages/nNNNN.jpg` (n = printed page + 101), Irish pages only, fetched by the runner about twelve parts
ahead (`rolling-fetch.json`). `R3 next` passes over a part whose pages are not here yet; nothing needs doing about it.
Pillow is needed for crops (`pip install pillow`).

## ACTION establish
`python3 ../run3/r3.py establish-packet tain <id>` writes `drafts/<id>/establish.md`; follow it. If two separate subagents
are not available in this firing, do not establish with one reader: write that to QUESTIONS.md, release the claim, stop.

## ACTION draft
`R3 packet tain <id>` writes the packet and `novel-forms.json` / `known-forms.json`.

**Drafter** (strongest model) gets `conventions.md`, `packet.md` and, once one exists, the latest published part as the model
of shape and register; part 001 has no model: follow conventions.md. Writes `drafts/<id>/units.json`:
`{"about": "<what happens in this part; part 001 also carries the honesty note>", "sentences": [{"t": "<cut by script from
the packet>", "l": "...", "i": "...", "n": "..."}]}`. The build sets `p`, `v`, title, titleEn, group and source.

**Glosser** (strongest model for parts 001–003, then Sonnet if the review of 003 finds few errors; record which in the LOG):
every novel form in the `tain-glossary.json` format; `__broaden__` for known ones.

**Reviewer** (strongest model, two passes): as RUNBOOK.md, plus every mutation, verb form and infixed pronoun named in a
note or entry against the form itself. What cannot be checked is marked uncertain or removed. Second pass also reads the
idiomatic English alone, for any phrase that sounds remembered from a published Táin, and rebuilds it from the Irish.

Build: `R3 build tain <id>`, then `validate`, then `publish`. No audio.

The first published part also adds the work's entry to `works.json` (pipeline README, "Background intro"): the great epic
of early Ireland, from the Ulster Cycle, the hero tales of the north; a pre-Christian world written down by Christian monks
and scribes; the story goes back to at least the 7th–8th century, and this version was written into the Book of Leinster
about 1160, in Middle Irish; Queen Medb of Connacht marches on Ulster to seize the Brown Bull of Cúailnge, and while the
Ulstermen lie helpless under a curse the young Cú Chulainn holds her army off alone, at last against his own foster-brother.

After the last part, `R3 done tain`.
