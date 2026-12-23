# The Iroquois creation story (Mohawk version) — conventions

Set up 2026-12-22 at the owner's request (scoping: /mnt/project-files/claude/iroquois-creation-scoping.md in the
project's files; thread "Scope the Iroquois creation story"). These rules hold for every part until a published part
or the owner changes them; copy new house renderings in at the end.

## The text
- **Edition:** J. N. B. Hewitt, *Iroquoian Cosmology, First Part* (BAE 21st Annual Report, 1903), "A Mohawk
  Version", pp. 255–339. Told by Seth Newhouse at Grand River (Six Nations), 1896–97. Hewitt (Tuscarora) wrote it
  down. Scan: `source/raw/hewitt1903-ia_bw.pdf` (Library of Congress copy, archive.org; public domain; record in
  `../text-sources.json`).
- **Layout of the print:** each page has Hewitt's free English translation on top, then the Mohawk in numbered lines
  with Hewitt's English gloss under every word. We take ONLY the Mohawk. Footnotes are Hewitt's; not reproduced
  (the drafter may use them as meaning checks).
- **Faithful to the print:** Hewitt's letters, marks, punctuation, capitals and paragraph indents, exactly. Clear
  misprints follow the house rule (pipeline README rule 5b): the reader sees the corrected form and the note opens
  "The print has X, a misprint for Y, corrected here." Hewitt's inconsistencies of marking (the same word with and
  without a mark) are NOT misprints: keep them.

## The letters
Hewitt's alphabet (his key, p. 139–140 of the volume, PDF pages 19–20) in the characters we use. All are precomposed
NFC; the reader treats every one as part of the word.
- plain letters a e h i k n o r s t w y, and the digraphs dj (as in judge), tc (as ch in church), hw (as wh in what);
- vowels and consonants with marks exactly as Hewitt prints them (ĕ, ĭ, ŭ, ä, â, ī, ñ = ng, ç = th in health …;
  his key gives each sound); combining marks only where no precomposed letter exists;
  Ā (capital, 291.9) and á (293.9) are printed too, once each in part 07 (added to the check 2026-12-23);
  à (333.5) and î (339.6) are printed too, once each in part 14 (added to the check 2026-12-23);
- **ⁿ** (U+207F, superscript n) after a vowel: the vowel is nasal (eⁿ, oⁿ). Hewitt prints it as a small raised n;
- **ʻ** (U+02BB) for Hewitt's breath mark (a raised turned comma; "an aspiration or soft emission of breath");
- **ʼ** (U+02BC) for his glottal stop ("a sudden closure of the glottis"; a raised comma-like mark);
- **ˊ** (U+02CA) for his stress mark ("marks the accented syllable of every word"; a thin raised stroke after the
  stressed vowel, like ′). Never type ' ’ ´ or ′ for any of these three: the gate refuses them.
- Breath vs glottal stop: the two raised marks are very close in this scan. Decide by shape on a crop at --zoom 8;
  where you cannot tell, take the reading the same word has elsewhere in the part or in published parts, and log it
  UNSURE.
- Line-end hyphens are joined. Hewitt's real hyphens (inside a word, not at a line end) are kept.

## Establishing a part
Two independent readers on the strongest model, from the page images only; disagreements settled on the image and
logged (`drafts/<id>/establish-log.md`); UNSURE readings logged and mentioned in the drafter's notes. The OCR
(`source/raw/hewitt1903-ia_djvu.txt`) is only for finding your place. `hooks.py` refuses a part without both
readings and the log.

## Units and translation
- **Unit:** a sentence of Hewitt's punctuation; a long chain cut at its strongest pause (Mohawk words are long: aim
  for at most about 25 words). Paragraphs follow Hewitt's indents (`p`, set by the build).
- **`l` (literal):** structurally transparent. A Mohawk verb is a whole clause (pronoun prefix + incorporated noun +
  verb root + aspect); the literal layer shows the pieces where it helps, hyphenated ("she-sky-lived",
  "they-two-dwelt"), but stays readable English. Keep Mohawk's particles (ne, kaˊti, dji, ok) as "the", "so then",
  "where", "and" etc., consistently.
- **`i` (idiomatic):** on every unit. Plain, quietly old-fashioned storytelling English; never childish.
- **`n` (notes):** what the reader needs to read these words: how a long verb is built (pronoun prefix, incorporated
  noun, root, aspect suffix); the pronoun genders Hewitt marks (masculine, feminine-indefinite, "zoic" =
  feminine/animal/thing); repeated particles ("you'll see this constantly" the first few times, then a nudge);
  cultural background (the longhouse, clan mothers, the ohwachira = a family line through the mother, corn bread,
  marriage by exchange of baskets). Notes admit uncertainty: Hewitt's spellings are pre-modern, his marks
  inconsistent, and some words are not understood; say so plainly. Where a modern Mohawk spelling helps the reader
  recognise a word (e.g. kaˊti = kati), it may be given in a note as "today spelled …", only when certain.
- **Sole source:** the Mohawk on the page. Hewitt's interlinear glosses and free translation are public domain and
  may be read as a meaning check on a hard passage, never copied for wording: build `l` from the Mohawk's grammar
  and `i` from `l`. No modern translation or retelling is opened.
- **Names** stay in Mohawk as printed (the twins, Sky Woman's names, etc.), glossed in the glossary and explained in
  a note on first appearance. Hewitt's "man-being", "woman-being" for the Mohawk words for the beings of the sky
  world: translate the Mohawk freshly; do not adopt his coinages as house wording unless the Mohawk itself needs
  them (decide in part 01 and record it below).
- **Glossary** (`iroquois-creation-glossary.json`, flat `{form: entry}`): every form, lowercased; entry = "root or
  stem (if identifiable) — meaning of the whole form (person/gender, aspect)". Say "uncertain" where it is. 100%
  coverage is gated.

## Honesty note (part 01, in `about`)
Part 01's `about` says plainly, in two or three sentences: this is one telling, Seth Newhouse's, written down in 1896–97
by Hewitt in his own phonetic alphabet before Mohawk had a standard spelling; some forms and marks are uncertain and
some words are best guesses; Haudenosaunee tellings differ from community to community. Use the word "speculative" or
"uncertain" (the gate checks for one).

## Respect
- The story is openly told and published by Haudenosaunee teachers; it is not restricted ceremonial material.
- **No images of the medicine faces (false-face masks), ever** (Haudenosaunee Grand Council, 1995). If the story
  reaches the Creator's meeting with the great Face-being, translate it as written and add a short, respectful note
  that the masks themselves are not shown or sold by request of the Haudenosaunee. No `fig` images anywhere in this work.
- Credit Seth Newhouse as the teller in every part's source (the build does this).

## Audio
None yet. No speech synthesis exists for Mohawk. When the owner wants it, choose by the phoneme check
(`phone_score.py`: carrier voice with IPA pins, French and German, against Gemini; higher score wins), with a
mapping from Hewitt's letters to modern Mohawk pronunciation (the 1993 standard). The run never builds audio.

## House renderings
(added by publishing runs)

Decided in part 01 (2026-12-23):
- roñˊkweʻ / iakoñˊkweʻ · "man" / "woman" (plural or mixed: "people") · the Mohawk uses the ordinary words, -oñkwe- "person" with he-/she-; Hewitt's "man-being" is not needed. Said once in a note.
- -ʻhwădjir- (skaʻhwădjiratˊshoⁿʼ, ieʻhwădjirowaˊnĕⁿs) · "family" · plain English in l and i; the note explains it is the line of kin through the mothers.
- teʻhninōˊtătoⁿʼ, teʻhninoˊtătoⁿʼ · "(the two were) kept apart" · translates the custom; Hewitt's "down-fended" is an etymology we cannot verify, reported in the note as his.
- -noⁿʻs- (kanoⁿʻseˊs etc.) · "house"; "longhouse" only in notes · ordinary word; not Hewitt's "lodge".
- ieionoⁿʻˊsoñteʼ, ieiotenoⁿʻˊsoñteʼ · "a room is attached" (l), "a room built on" (i) · -noⁿʻs- "house" plus a verb of having or attaching (Hewitt); exact build uncertain.
- oroñtoʼtsera- · "coffin" · plain word; origin (log?) only a guess.
- -ʼnikoⁿʻr- · "mind", also in grief ("your minds will be sorrowful") and understanding · keeps the repeated idea visible.
- skĕñˊnoⁿʼ · "well" of a person; the sense "peace" given in the note · as the context needs.
- tkaraʻkwiˊnekĕⁿʼs · "where the sun comes out" (l), "sunrise" (i) · structure is clear.
- eksaʼaʻˊ, eksaʼˊăʻ · "child" (l), "girl" / "little girl" (i) · e- is the feminine-indefinite prefix; also used of the expectant mother.
- Particles in l: neˊ "the" · neˊneʻ "that / those who" · kaˊtĭʼ "so then" · nĕñˊ "now" · täʻhnoⁿʼˊ "and besides" · noˊkʻ "and" (i: "and" or "but") · eʼthoˊneʼ "at that time" · eʻˊ "there / thus" · ĕⁿˊs "usually" · djiˊ "where" · oˊkʻ "just" · oˊnĭʼ "also" · iăʻˊ "not" · hāˊkareʼ "after a while".

Decided in part 02 (2026-12-23):
- rawĕⁿʻheˊioⁿʻ · "he-has-died" (l), "the dead man" (i) · he is called her father only where the text does.
- eiăʼtaseʼˊăʻ, eiăʼˊtăseʼ · "young woman" · literally "new-bodied".
- ioñtkeʻˊtats āʼtˊhereʼ, ioñtkeʻtatsˊthăʼ aʼtˊhereʼ · "pack-basket" · carried by a strap across the forehead.
- kiʼˊ · "it-seems" in l; often left out in i.
- okˊsăʼ, aˊreʼ, noñˊwăʼ, toˊkăʼ in l · "at-once", "again", "this-time", "perhaps".
- ci- / căʼ- (c is "sh") and shăʼ- · "when" in front of a verb.

Decided in part 03 (2026-12-23):
- iaˊkĕⁿʼ · "they-say" (l); in i once, then left out · the teller's mark of what he has heard told.
- iakoʻtĕñtioñʻhăˊtieʼ · "she-goes-on-her-way" · ciˊiĕⁿʼ "she-kept-going" (make-up uncertain).
- nakwăʻˊ djiˊ niˊioʻt neˊ iăʻˊ … · "the-very where so-it-was the not …" (l), "for all the world as if …" (i).
- -kowanĕⁿ- with roñwă- · "they-have-him-as-chief" (l), "chief" (i).
- -tsenĕⁿ- · "animal" one keeps (the dogs of part 04); not Hewitt's "slave".
- kanĕⁿʻhanawĕⁿʻˊtoⁿʻ · "boiled corn" (i) · -djĭskw- "mush" · -theʼser- "meal".
- căʼ- · "when", the same as shăʼ-.

Decided in part 04 (2026-12-23):
- -keni- / -ki- (animals, females), -ti- / -hia- / -ni- (persons) · "the-two-…" (l), never "they-two".
- -ietchi- · "you-all … them" (l); joins "you" (more than one) with "them / her", the direction uncertain: say so in the note.
- toˊkăʼ · "if" before a verb in aoñtā- "would have"; otherwise "perhaps".
- -ʼwaʻr- "meat"; ioʼwăʻratˊhĕⁿʻ "dried-meat" · -ʼther- "basket" · -tkeʻt- "carrying-strap" ("strap" in i).
- skăʻˊneʻ · "together" · shăʼtĕⁿiāwĕñˊneʼ "likewise-will-it-happen" · Oñˊwaʼ first in the sentence: "only then" (i).
- oʼnĕⁿsteʼ · "corn"; Hewitt's "hail" only in the note.

Decided in part 05 (2026-12-23):
- -roñt- + -ot- + -ko- (aesewaroñtotaˊkoʼ etc.) · "uproot-the-tree" (l), "pull up the tree" (i) · note: "un-stand the tree".
- roˊneʼ · "his-wife" / "her-husband" (l and i) · one word for either spouse; not Hewitt's "spouse".
- -noⁿʻhwăkˊt- · "it-makes-me/him/one-ill" (l), "be taken ill" (i) · -ieʼwĕñˊtăʼ- "recover" (l), "get well" (i).
- oʻshoñˊwăkoⁿʻ · "into-the-hole" · not Hewitt's "abyss".
- akaoñkweˊtăʼ / raoñkweˊtăʼ · "her-people" / "his-people" (part 01's "her-own-person" is the one relative) · Taˊ "so" · aʼnioʻˊ "seemingly" · -(i)etchisewa- "he … you all".
- -tci- · "again".

Decided in part 06 (2026-12-23):
- Tcoñniatarĕñˊtoⁿʼ, Teʻkaˊʻhoʼ, Djiĕñniˊtoʻ, Tawiˊneʻ, Anōˊkiĕⁿʻ · Loon, Bittern, Beaver, Otter, Muskrat · used as names in i, without "the"; identified by Hewitt's glosses only, and the notes say so. Raniăʻtĕⁿʻˊkowăʻ (marks vary) · "the Great Turtle".
- -ʼnow- · "shell" (of the beaver, "back"); not Hewitt's "carapace" · -kerăʻkw- "float (up)" · -ʻthoñro- "dive" · -ʻthoñri- "breath".
- onawāˊtstaʼ · "mud" · oⁿʻhwĕñˊdjiăʼ "earth" (l), "earth" or "land" (i) · -kwir- "shrub" (l), "bush" or "shrub" (i).
- kanoñˊwăkoⁿʻ · "in-the-deep-water" · eˊthoʻ / heʼˊthoʻ also "enough" · niiăʼte-…-keʻ "every kind of".
- -riˊʻhwes- · "a long time" (literally "long matter") · Toʻˊsăʼ "do not" · Niaˊreʻkweʼ "first" · oˊnĭʼ năʼˊ neʼˊ "also that that" (l), "he too" (i).
- rawĕⁿʻheioⁿʻhăˊtieʼ · "he-comes-along-dead" · ĕⁿwakăʻtaˊkōʼ "I-will-try-it-in-vain", uncertain.
- -koñti- "they" of animals and females (the ducks in flight); the council and the divers have the -hati- / -hoñ- of persons.

Decided in part 07 (2026-12-23):
- shāiāˊtăʻ (marks vary) · "the-one" (l), "the one" / "the other" (i) · one word for either twin; the note says so where the speaker is not plain.
- ranekĕⁿʻˊteroⁿʼ · "young-man" · tawĭˊskarăʼ "flint", a common noun here; the name only in Hewitt's footnote.
- -riʻhwakeʻˊn- · "dispute-the-matter" · -riʻhwatkweˊnĭ- "win one's point" · -athoñˊtăt- "consent" · sheñˊt "go-first".
- -ieroñt- · "flesh" (l), "body" of the dead woman (i) · -ʻshwathe- / -ʻswathe- "give light" · -ateriʻhōñˊt- / -riʻhoñt- "have / give a task".
- wăʻhoñwakwataˊkoʼ · "she-took-care-of-him" · iăʻˊtĕⁿʼ "not-at-all" (l), "no, no" / "no indeed" (i) · kariʻhoñˊnĭʼ "it-makes-the-matter".
- -oñkeni- / -oñki- · "you-and-I" where one of the two is spoken to, otherwise "the two of us".
- koñwa- · "she … her", one person, never "them".

Decided in part 08 (2026-12-23):
- Tawiˊskaroⁿʼ, Oteroñtoñniʼˊăʻ · the twins' names, kept in Mohawk in l and i; "the Sapling" may be added in i. With a small letter oteroñtoñniʼˊăʻ is the common noun, "sapling".
- -ʼĕñn- (marks vary) · "bow" · -iĕⁿʼĕⁿʻhaˊtieʼseʼ "go-about-shooting" · -awĕñˊrie- "wander-about" (perhaps "stir").
- -niatar- · "lake"; kaniatarăktăˊtieʼ "along-the-lakeside" · -ʻhnek- "water".
- thăʼtewakatoⁿʻhwĕñdjioñˊnĭʻ · "I-need-it" (l), "I do not want to" (i), with "not" · -noroⁿʻˊkhw- "hold-dear" (l), "be dear to" (i); not "love".
- Koʻˊ · "here-it-is" · eˊthoʻ also "thus" · nioʻˊ "so-be-it" · Ioteʻhiăʻroñˊtieʻ (final breath) "let-it-go-on-growing".
- -shakoti- · "they … them", also where Hewitt has "he" (-shako- is "he … her / them").
- A speech inside a speech: single quotation marks in l and i; t as printed.

Decided in part 09 (2026-12-23):
- -athoñkăriăʼk- (marks vary) · "volunteer" (l), "offer oneself" (i) · Hewitt's scored stick only in the note.
- -atewirakeʻnh- · "fight-for-one's-young" (l), "defend one's young" (i) · -wir- "young" · -riʻhwaksăʼt- "make-one's-matter-ugly" (l), "behave savagely" (i).
- Oʻkwaˊriʻ, Oriˊteʼ, Tsotshotˊhoⁿʼ · Bear, Pigeon, Deer-mouse · in English as names in i, like the divers of part 06 (l may have small letters).
- -tstĕñr- "rock"; iotstĕñrăkaˊroñteʼ "a-cave-opens-in-the-rock" · -nʻhoˊt- "shut (in)" · -iăʼtisak- "look for" · -reʼsĕⁿ- "fat".
- teioʼtoⁿˊʻhāreʼ · "din"; not Hewitt's "rumbling".
- -tci- and -seni- · "you-two" (l) where he speaks to the animals; "you" (i).

Decided in part 10 (2026-12-23):
- -ask- / -ăʻsk- · "bridge" (root from the gloss); the bridge is of rock, ice only in the notes · -hăʻh- "road" · -tkăʼw- "leave off" where part 04 has "let go".
- Swiwiʻkoˊwăʻ · Great Bluebird, in English as a name · tarakˊtarak "cricket" · kwēʻˊ kept as a cry.
- -ʼwăʻ(h)r- + -k- + -he- · "come to eat meat" (l), "make their meat of" (i) · -nitsh- "thigh" (l), "leg" of the cricket (i) · -ʻnhoñˊt- "in the mouth" (l), "beak" (i).
- -ʻser- "smell" · -skoñt- "roast" · -ʻseʻhar- "ashes" · -riʻhwăsˊt- "rebuke" · -ʻsisăʻt- "pestle", -ʼnikăʻˊt- "mortar".

Decided in part 11 (2026-12-23):
- Takwăʼăʻˊsăʻr, Tăʻhoⁿʻtaneˊkĕⁿʼ, Tsoniˊtoʻ (marks vary) · Spider, Hare, Beaver, in English as names.
- -ʻhoñw- · "boat", not Hewitt's "canoe" · -tiˊtă- "get in(to a boat)" · -kawe- "paddle" · -ʻnhăʼtser- "helper", not "servant" · -ʻseriˊie- "cord".
- -wĕñˊt- + -ot- · "day-is-breaking" · -roñˊʻhi- "sky" · -tkwatoñʻhwe- "dodge" · -ʻsereʻˊ- "chase" · -raˊtăʼn- "reach, come to stand on".
- iăʼtewattchotˊhoʻs · "Where It Sinks Under" (the west) · tkaraʻkwiˊnekĕⁿʼs "Where The Sun Comes Out" (the east), as names; "sunset", "sunrise" elsewhere.
- Roʻskĕⁿʼrakeʻteʼˊkowăʻ · "Great Warrior" (the sun) · Iethiʻsotˊhăʻ "Our Grandmother" (the moon) · karaʻˊkwăʼ "luminary" (l), "light" (i) only when said of the moon.
- tĕⁿte- on a verb is "from there … will", not "again" · iăʼtateʼkĕñʼˊăʻ "they-are-brothers" (l), "his brother" (i).

Decided in part 12 (2026-12-23):
- otˊkoⁿʼ · "otkon", kept as a word in l and i, explained in the note · -teʻkar- "rib" · -onʻhe- + -t- "make-live", "give life" · -tkĕⁿʼse- "look over" · -năʼkeˊr- "copy" · -raˊkĕⁿ- "white" · -toñˊrĭ- "breathe".
- -ʼshatstĕⁿʻˊser- · "strength", not Hewitt's "power" · djiˊ niˊseʼ niˊioʻt "where you so-it-is" (l), "than yours / as yours" (i) · katōˊkĕⁿʻ niˊioʻt "unchanged so-it-is" (l), "just the same" (i).
- -hetkĕⁿʻˊ- "spoil" · -rĭʻˊsi- "undo" · -qhioⁿʻh- / -ʻhioⁿʻh- "river" · -ʻhnawĕⁿʻˊt- "go down the current" · tekiatekˊhĕⁿʻ "the two are joined"; its near twin in 327.6 has "waters" in it.

Decided in part 13 (2026-12-23):
- -toⁿʻhwĕñˊdj- · "need" · -tsaˊniʻ- / -tshaˊniʻ- "fear" · -ʻhreˊn- "cut" · -iĕⁿʻt- "strike" · -năʼkhwĕñ- "become angry" · -ʻˊsere- "chase".
- iakoʻhreˊnăʻs · "it-cuts-one" (l), "Cuts-One" (i), the name of a marsh plant · onoˊtăʼ "cattail".
- okarakĕñˊrăʻ onĕñˊiăʼ · "white-chert stone" (l), "white chert" (i); Hewitt's "yellow" only in the note · onaˊkarăʼ "horn" · tawĭˊskarăʼ "flint".
- -tciĕⁿʻh- · "fire, hearth" (part 03 -djiĕⁿʻh-) · -ʻhwāˊtcĭst- "bark" · -ʻnhoⁿʻ- "side" of a house (l), "wall" (i).
- iăʼtewatchōtˊhoʻs · "where the sun goes under" (i), here a place, not a name.

Decided in part 14 (2026-12-23):
- kaˊroʼ · "hither" (l), "over here" (i); "less" in part 07 · -kwiʼt- "move".
- Akoñˊwărăʼ · "Mask", a name in l and i (Hewitt's gloss) · the note on the medicine faces stands once, at the name.
- Hiʼˊnoⁿʼ · kept in l and i; "Thunder" added in i at its first appearance · wăʼkaˊweʻreʼ "it thundered" (gloss: "it spoke") · tewĕñnereʼkaraˊʻhwăʻs "it-lightens".
- -tsaˊt- · "cloud" · -niatar- stays "lake", not Hewitt's "sea" · oʻniareʻkoˊwăʻ "great serpent".
- Raksotˊhăʻ, oñkwăʻsotˊhăʻ · "my / our grandfather" · the root is "grandparent"; "grandfather" from the gloss.
- Rawĕñnotaˊtieʼseʼ · "His-Voice-Goes-About" (l), "whose voice goes about" (i).
- nikaˊkares · "so-long-the-tale-is" (l), "that is how long the tale is" (i).
