# Review: lisa-placheya (2026-12-09, adversarial reviewer, two passes)

Checked: the Russian against `l` word by word; `l` against `i`; every note's claims; both emendations and both footnotes; `mt-add.json`; the house renderings; bowdlerizing. `t` was not touched; the units still tile the emended source exactly (checked by script). The edits were made by script (/tmp/rv-mp/edit1.py).

## Changes

### Major
- **mt-add.json: added «ѣште»→«ешьте»**. ш is always hard, so the ь of ешьте is purely orthographic, and the printed ѣште is said exactly as ешьте. By the "Modern spelling" convention it is spelling only (precedent: зароешся→зароешься). The **u32** note had called it "the folk form of ѣшьте". It now says it is the print's spelling of ѣшьте, said the same, and that the modern spelling shows ешьте.
- **u32**, last sentence of the note: "The fox, punished by her own spite …, and the old man, … go unpunished". As written it said the fox goes unpunished. Rewritten: the fox is undone by her own spite; the old man goes unpunished. "who killed his wife" became "who dropped his wife to her death", which is what the text tells; the fox's song says убилъ.

### Moderate
- **u31**, footnote 2: the paraphrase "other tales that end the same way" was wrong, because the footnote names one tale, printed in Part I and again in Part II. Corrected.

### Minor
- **u6**: «залился слезами»: `l` gave the idiom (‘burst into tears’). It now reads ‘flooded-himself with-tears’, which the note glosses.
- **u9**: «двѣ бѣленькихъ курочки»: "today one says … беленькие" softened to "the older usage; today one usually says". The genitive plural adjective is still admitted.

## Checked and accepted
- Emendations: u4 and u32 open with «The print has «онять»…» and «The print has «ухватилн»…», as conventions and the validator require.
- Footnotes: fn 1 (on the title) is given in u0, attributed (the validator's title fallback). fn 2 (разорвали) is in u31, the first unit holding the word, as the convention says, although the print's marker stands on the last word (u32). The u32 note points back to it. Kept, because it follows the convention.
- mt-add: мертвая→мёртвая, шелъ-шелъ→шёл-шёл (the hyphened form is one token), достаетъ→достаёт, четвертую→четвёртую, вотъ-же→вот же are all right and none is already global. A scan of every token's modern form found no other missing ё (идетъ, пошелъ, еще, ее, нее, четвертой, пойдемъ and впередъ are already global; одинёхоньки, пенёкъ and самоё are printed with ё).
- Grammar claims verified: искать + gen. плачеи; двѣ + gen. sg. noun / gen. pl. adjective; четвертой разъ (folk -ой = -ый) against четвертой пары (fem. gen.); лисанькиными шестью (possessive adj. + instr. шестью); самоё (old acc. of сама); оскаливъ (pf. gerund); погодя (old gerund).
- House renderings: лиса/лисица ‘the fox’ (she). Not bowdlerized: the wife's death, the dogs tearing the fox apart, and «убилъ тебя дѣдушка» are all given plainly. No `i` was judged to echo a published version (none consulted). The refrains are literal renderings of the Russian.

## Findings refused
- **на верхъ**, **на земь** (today наверх, наземь): these cannot be joined in mt, because each is two tokens. The notes give the modern form.
- **u10 `l` ‘how you pitiful’**: stiff, but it shows the accusative with жалко, and the note explains it. Kept.

## Second pass
I re-read every unit after the edits and found nothing further. `t` and the tiling were re-checked by script. There is no gloss.json yet, so the glosser's parses are still to be checked when it exists.

## Pass 2 — glossary
Checked every entry against all its uses in the four tales and every published entry used here (script
/tmp/gc6/s/edit.py; merge 1→4 simulated clean).
- бѣленькихъ: «acc. pl. of animates: пару бѣленькихъ курочекъ» was wrong (gen. pl. after пару); now gen. pl.,
  incl. двѣ бѣленькихъ курочки.
- ѣште: «folk form of ешьте» → the print's spelling of е́шьте, said the same (matches mt-add and the u32 note).
- самоё: «folk form of саму́» → the older, bookish accusative.
- достаетъ: «modern недостаёт» → modern достаёт; не достаетъ = today недостаёт. шестью: dropped «here …».
  погодя: parse tidied.
- земь broaden reworded so the whole reads true: the published «only in о́бъ земь» is now followed by «the same form
  also follows на: на земь (today на́земь) …, so о́бъ земь is not its only setting».
- четвертой broaden: names the folk -ой for -ый. New broadens: курочки (moved here from lekarka), одинъ (acc.,
  уронила одинъ), моей (dat., по моей старухѣ).
- плачеи: stress плаче́я kept as drafted; not verified against a dictionary (Dal), flag for a later check.
- Accepted otherwise; заревѣлъ, слѣзъ, небо, неба, лѣзъ, зубы (lekarka broaden) cover the uses here.
