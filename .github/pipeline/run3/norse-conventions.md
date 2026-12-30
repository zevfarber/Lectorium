# Old Norse works — conventions shared by all of them

Set up 2026-12-23 at the owner's request (thread "Queue the Viking sagas and Eddas"). They hold for Njáls saga, the Poetic Edda,
the Prose Edda, Egils saga, Grettis saga, Laxdæla saga and Völsunga saga, and since 2026-12-30 for the two Vínland sagas,
Gunnlaugs saga, Hrafnkels saga, Gísla saga and Heimskringla, until a published part or the owner changes them. What is
particular to a work is in its own `conventions.md`, which wins where the two differ. Tools: `norse.py`.

## From the print to the text
- **Follow the edition letter for letter**: its þ ð æ œ ø ǫ (or ö), its accents, -z or -sk. Editors differ and Norse spelling
  varied; differences between works, and within one, are not errors. The page image decides, never a dictionary or a remembered text.
- Only the large type is the text. Leave out: running heads, the editor's German chapter headings, line numbers, the dates and chapter numbers in the
  margin, small raised note numbers, and everything under the rule.
- **Letters that deceive.** Capital Þ looks almost like D in these typefaces: decide by the word (Þeir, Þat, Þá; but Deyr, Dalir). ǫ has a small hook that is
  easily lost, and is not ø; æ and œ differ by one stroke (mær, but dœmi); accents are thin: look at í against i on the crop.
- Line-end hyphens are joined. Real hyphens (Víga-Hrappr, Skalla-Grímr) stay.
- **Brackets.** Letters or words an editor adds in ( ) or italics, or puts in [ ] as probably not original: keep the words, drop the brackets and
  italics, log them. If whole words are the editor's, the unit's note says "supplied by the editor". A row of dots or dashes for a gap becomes "…".
- **Speech:** the print's „ “ become “ ”, and a quotation inside one ‘ ’. Where the edition marks no speech (Völsunga saga, the Prose Edda), add “ ” round
  direct speech, nothing else; otherwise punctuation is the edition's (pipeline README rule 5 for a mark clearly dropped).
- **Verse:** one printed verse line = one line, one stanza or half-stanza as printed = one block.
- **Clear misprints:** pipeline README rule 5b. The editions' own lists of corrections (Berichtigungen, Leiðrjettingar, Druckfehler) are applied and logged.
- **Numbers.** Roman numerals stay in `t` as printed (without points round them). A unit that has one also gets `say`: the same words in the same order, with the Norse
  number word, in the right case and gender, in place of the numeral ("með VIII menn" → `say` "með átta menn"). The voice reads `say`. The numeral's glossary entry gives the
  value and the word: "XII — twelve; said tólf". Never an Arabic figure.

## Units and translation
- **Prose unit:** a sentence, with its "segir hann". Sagas pile up short clauses with ok "and": cut a chain past about 35 words at its strongest pause.
- **Verse unit:** a whole Eddic stanza, or a skaldic stanza; a skaldic half-stanza is its own unit where the sense closes there. `l` keeps the original's line count.
- **`l` (literal):** Norse order as far as English bears it, the machinery visible: verb-first narrative ("Rode they then"), the suffixed article ("ship-the" only where it
  shows something, otherwise "the ship"), the dative of possession, the middle voice, sudden changes between past and present kept as they are. Never gibberish.
- **`i` (idiomatic):** on every unit. The saga voice is dry, quick and understated: plain English, short sentences, no added colour, no "alas", no mock-medieval "thee".
  Tense shifts are smoothed to past where English needs it. Understatement stays understatement.
- **Never bowdlerize:** killings, insults (including the sexual slanders), curses. Translate what is there.
- **Notes (`n`):** what a tutor would point at, briefly. The first few times "you'll see this constantly", then a nudge: the suffixed article (maðrinn), historic present, hét / heitir in
  introductions ("Maðr hét …" = a new character), -sk / -z verbs, dative objects, omitted subjects, er as "who, which, when", the enclitics (emk, þóttumk), u-changes (land : lǫnd).
  Culture: the Althing and lawspeaker, goði, outlawry, wergild and self-judgment, fosterage, holmgang, ergi and níð, bride-price and dowry, second sight.
  Law and kinship terms get their note when they first matter. Do not give the plot away.
- **Skaldic verse** (dróttkvætt) is the hard part. The note gives, in this order: the words set back in prose order (Norse), each kenning unpacked ("fire of the sea" = gold), what is
  uncertain. `l` follows the printed lines as far as it can; `i` says plainly what the stanza says and need not be verse. The editor's notes may be used as a meaning
  check. Where scholars do not agree, say "perhaps".
- **Sole source:** the Norse on the page. Aids: the editor's notes, Cleasby–Vigfússon (1874), Zoëga (1910), Fritzner (1886–96), Noreen's and Gordon's grammar facts from knowledge.
  No translation is opened, old (Dasent, Morris and Magnússon, Hight, Press, Green, Brodeur, Bellows) or new. The famous lines are widely known in English: if an English
  phrase arrives fully formed, rebuild it from the grammar.
- **Glossary** (`<work>-glossary.json`, flat `{form: entry}`): every form, lowercased; entry = "dictionary form (part of speech, gender) — meaning (case, number / tense, person)". The dictionary form is
  in the edition's spelling. `novel-forms.json` offers, for a form another Norse work has, that work's entry marked "[from …: check]": use it only after checking it fits here, and take
  the mark off (the gate refuses it). Where a form is two words (á "on; river; owns; ewe"), give the ones that occur.

## Names
In `t` as printed. In `l` and `i` one form throughout: the Norse nominative in the edition's spelling, accents and all (Gunnarr, Hallgerðr, Njáll, Egill), possessive with 's (Gunnarr's,
Njáll's). The gods and a few known places take their usual English names: Odin, Thor, Frey, Freyja, Loki, Baldr, Asgard, Midgard, Valhalla, Iceland, Norway, Denmark, Orkney, the Althing. Nicknames
are translated in `l` and `i` when their sense is clear, on every appearance the same way, and explained in a note the first time; the name's own meaning goes in the glossary.
New names and nicknames are added to the list in the work's conventions.md by the run that meets them.

## House renderings (runs add to them here if they serve all works)
| Norse | `l` | `i` |
|---|---|---|
| Maðr hét X | A man was-called X | There was a man named X |
| nú er þar til (máls) at taka | now is there to take-up | Now we take up the story where |
| ok er hann ór sǫgunni | and is he out-of the saga | and he is out of this saga |
| goði / goðorð | goði / goði-ship | goði / goðorð (note: chieftain-priest) |
| þing / alþingi | thing / Althing | assembly / the Althing |
| sekr / skógarmaðr | outlawed / forest-man | outlaw |
| sjálfdœmi | self-judgment | the right to set the terms himself |
| víg / morð | killing / murder | killing / murder (never mixed: the law kept them apart) |
| drengr | drengr | a fine, brave man (note once) |
| bóndi | householder | farmer |
| austmaðr | east-man | Norwegian |
| kvað vísu | spoke a verse | spoke this verse |
| búa mál til | prepare a case | bring a suit |

## Pronunciation and audio
One convention for all Old Norse in the library, the Hávamál's: reconstructed classical Old Icelandic, about 1200. `langCode` is null. The recording is automatic after a push (German voice de-DE-Neural2-D under
phonetic pins, `../../scripts/norse_g2p.py`) and is not the run's job, except this: f is read [v] between voiced sounds, so a compound whose second part begins with f
(e.g. fóstrfaðir, þáfialli) must be in that file's `LEXICON`. The reviewer lists the part's compounds in f- and adds the missing ones in the same commit.

## Honesty note (part 1 of each work, in `about`)
Two or three sentences in plain words: when the text was written down against when it is set, that this is one editor's normalized reading of medieval copies that differ, and that some
words (above all in the verses) are uncertain. The gate looks for "uncertain" or "speculative".
