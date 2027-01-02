# Conventions — The Paradise of the Fathers (Syriac)

Set up 2026-12-30 at the owner's request. Model of shape and register: the pilot, `paradise-153.json`.

## Which book this is
ʿEnanishoʿ, a monk of Beth ʿAbhe in what is now northern Iraq, arranged the Syriac books on the Egyptian monks into one work in the
later seventh century: the Life of Anthony, the histories of Palladius, the Egyptian history that Syriac gives to Jerome, and a large
collection of sayings, questions and answers. Edition: E. A. W. Budge, *The Book of Paradise*, vol. II (London, 1904), Syriac text pp. 1–768,
from a copy made in 1890 of one medieval manuscript. **Honesty note** (in the `about` of the first part of every group, one sentence): the
work is translated mostly from Greek, one manuscript copy stands behind the print, and here and there the sense is uncertain.

## The text (`t`)
- Exactly as printed: letters, vowels, points, stops. How each is written: `letters.md`. Nothing is supplied, not even a vowel that the page
  leaves out. `t` is cut from the established text by script, never typed.
- Clear misprints only (a misplaced or wrong vowel point that makes an impossible form, a wrong letter): an entry in `emend.json`
  (`id`, `ref`, `print`, `read`, `why`; words with their stop), and the unit's note opens "The print has X, a misprint for Y, corrected here."
  The scribe's own habits (a name spelled two ways, a missing final vowel, odd plurals) stay, with a word in the glossary where useful.
- Units: one sentence or one clear step, up to about 25 words, never over 40. A paragraph starts at a heading, a saying's number, and a
  new step of a long story; the established file marks them with blank lines.
- A saying's number (letters under a line) stays at the head of its first unit. `l` opens with the number word ("Three:"), `i` with "3.".
  Its glossary entry: `tlāṯā · ܬܠܬܐ tlāṯā — the number 3, written with the letter ܓ. Said tlāṯā, “three”`. Only the first few need a note.

## Transliteration (`tr`)
Made by `syr.py` from the printed vowels; the build refuses any other. Classical **East Syriac** as in Nöldeke's grammar: ܵ is ā (not the
western ō), a ā e ē ī ō ū; ʾ b g d h w z ḥ ṭ y k l m n s ʿ p ṣ q r š t; soft ḇ ḡ ḏ ḵ ṯ **where the page marks them**; ܦ is p. Doubled consonants are
written once. A letter under the slanting stroke is left out; the short stroke below (a helping vowel) is not shown. A final ܐ with no vowel
printed is ā.
- A word whose page spelling hides its vowels (ܟܠ, ܡܛܠ, perfects such as ܐܸܫܟ݁ܚ) goes in `WORDS` in `syr.py`, a plural with its last vowel left out
  in `PLURAL`, each with its ground in the grammar or dictionary. w- d- b- l- before a listed word are handled. The reflexive ܬ before ܕ with a full
  vowel is said dd (Nöldeke § 26 B): list each such verb. **Every drafter and reviewer reads the `tr` of the whole part for such words.**
  Run `python3 syr.py self` after any change, and rebuild earlier parts that hold the word.
- Numbers are said as number words, masculine (Nöldeke § 148, the commoner forms).

## The other layers
- `l`: follows the Syriac closely enough to show how the sentence works, but coherent. d- as "that, which"; the pronoun that runs ahead of its
  noun ("he saw him, the old man") may show in `l`. Square brackets for a word English needs.
- `i`: plain, dignified, slightly old-fashioned English; "you", never "thou". Speech in quotation marks. Give `i` on every unit.
- `n`: what a reader needs: who is speaking, the construction that carries the sentence, a monks' word, a custom, an echo of Scripture (only when
  the Syriac wording really has it: check, don't assume). Recurring points (emar / āmar, d-, the pronoun that runs ahead, participle + pronoun as
  present, "was" with a silent h) are explained the first few times, then only nudged. Doubt is stated.
- Never bowdlerize, and never preach: the notes explain these men and women, they do not recommend or judge them. Demons and visions are told as the
  text tells them. "Indian", "Ethiopian", women, Jews, heretics: translate what is there; a short plain note where a modern reader needs it.

## Sole source
The Syriac page. For meaning: J. Payne Smith, *A Compendious Syriac Dictionary* (1903), Brockelmann, *Lexicon Syriacum* (1895), Nöldeke, *Compendious
Syriac Grammar* (1904). The English in the same edition may be opened to check the sense of a hard sentence, never for wording; no modern
translation (Ward, Wortley, Chitty, Meyer) is opened by the drafter. The reviewer compares famous sayings for echoes and has any distinctive one rebuilt.

## Glossary
`paradise-glossary.json`, shared. Key: the printed form with all its points. Entry: `transliteration · HEADWORD headword — meaning (form)`:
`wʾemar · ܐܡܪ emar — w- “and” + emar, “he said” (perfect; …)`. It must open with what `syr.py` makes of the form. Headword without points, and
its transliteration in full dictionary form, soft letters included (ܡܕܒܪܐ maḏbrā), verbs in the perfect of the stem used. Entries are general to the form and carry no part numbers.

## Voice
`langCode` is null; the sound comes from `tr` by script (`.github/scripts/syriac_g2p.py`, German voice), made by the audio sweep after a part is published. So a wrong
`tr` is also a wrong sound. How the voice was chosen: `voice.md`.

## House renderings (add as they are settled)
ܣܒܐ sāḇā "old man"; ܣ̈ܒܐ "the elders" in headings · ܐܒܐ before a name "Abba" · ܝܚܝܕܝܐ "solitary" in `l`, "monk" in `i` · ܕܝܪܝܐ "monk" · ܫܠܝܐ "stillness" · ܩܠܝܬܐ "cell" ·
ܥܡܠܐ "labours" in `l`, "hard work" or "toil" in `i` · ܡܕܒܪܐ "desert" · ܥܠܡܐ "world" · ܕܘܒܪܐ "conduct" in `l`, "way of life" in `i` · ܒܢܝܢܫܐ "people" · ܚܝܐ in the double sense "live / be saved": "live", with a nudge ·
Names: Arsenius, Sisoes, Ammon, Palladius, Lausus; the usual English form of a Greek or Latin name, the Syriac one in the glossary.
