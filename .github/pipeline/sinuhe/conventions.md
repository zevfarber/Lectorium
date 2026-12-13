# The Story of Sinuhe — conventions

The work is the Story of Sinuhe, the classic of Middle Egyptian literature (composed about 1900 BC): an official of
Senwosret I flees Egypt at the death of Amenemhat I, makes a life among the Asiatics of Retenu, fights their champion, and
in old age is called home by the king. Owner's choice (2026-12-08, thread "Add new Akkadian and Egyptian texts").

Edition (pre-1930 rule): G. Maspero, Les Mémoires de Sinouhît (Cairo, 1908): a continuous text from the Berlin papyrus
(PB) with the lost opening from the Ramesseum papyrus (PR) and the Cairo ostracon (OC). Gardiner's 1909 edition is not
reachable as a scan here and is not used; no modern edition or translation (Gardiner's later work, Blackman, Koch,
Lichtheim, Parkinson, Allen…) is opened or recalled. Maspero's text is eclectic and of its time: where his signs give no
Egyptian the grammar allows, or he follows one manuscript against another in a way that changes the sense, the note says
so (misprints rule, ../README.md 5b: correct the reading, never the signs).

Everything in `../ani/conventions.md` under "Signs", "Transliteration and the 'say' line" and "Units and translation"
applies here unchanged (Gardiner codes, roles, Leiden transliteration with reed i, the classroom `say`, `l` / `i` / `n`,
glossary entries), except:
- The check on the signs is Maspero's transliteration (French-style: ou = w, kh = ḫ, sh = š, z = ḏ / s, â = ꜥ, his vowels
  his own) and his French; never wording.
- `ln` = the line on Maspero's page where the unit begins, as page·line in the note's first citation when it helps
  ("Maspero p. 11 l. 3"); `"p": true` on the first unit of each episode.
- **Verse.** Sinuhe is written in verse, marked in the manuscripts by red verse-points (the established "verse" flags). A
  unit is one verse line or a couplet of verse lines that make one thought; break units only at verse-points. Keep the
  lines of a couplet with "\n" in `l` and `i` where it helps the reader see them.
- `part`: the episode with Maspero's pages, e.g. "The flight (Maspero pp. 1–4)". `titleEn`: "The Story of Sinuhe — <episode>".
- Names: Sꜣ-nht "Sinuhe" (said `Sinuhe`); Imn-m-ḥꜣt "Amenemhat"; S-n-wsrt "Senwosret"; Rṯnw "Retenu"; Imw-nnši
  "Amunenshi"; the king's titles as in the published Ani parts where they overlap. Add house renderings as parts publish.
- House renderings from sinuhe-01 (2026-12-11): iry-pꜥt "member of the elite"; ḥꜣty-ꜥ "count"; sḏꜣwty bity "sealbearer of the King of Lower Egypt"; smr wꜥty "sole companion"; sḥtp-ib-rꜥ "Sehetepibre" (Amenemhat's throne name); ṯmḥw / ṯḥnw "Tjemehu" / "Tjehenu" (Libyan peoples, named in notes); ẖnmt-swt "Khenemet-sut" (Maspero: the pyramid); qꜣ-nfrw "Qa-neferu" (a place); nst nswt "the royal quarters (?)"; nfw "wind, breath" (not ṯꜣw); a spelling-only w keeps tr w but stays out of `reading`.
- House renderings from sinuhe-02 (2026-12-11): the Asiatic chief is ꜥmw-nnši "Amunenshi" (the print begins with the arm ꜥ; replaces Imw-nnši above); km-wr "Kem-ur"; ptn "Peten"; qdm "Qedem"; iꜣkw "Iaku (?)"; ṯnw "Tjenu (?)" where the print has no r (Rṯnw "Retenu" only where r is written); n sḏm·n·f = general present ("no one spits at me").
- House renderings from sinuhe-03 (2026-12-12): ḫꜣst / ḫꜣswt "foreign land(s)" (not "hill-land"); ꜥwt "flocks"; dd after the genitive n = imperfective relative form of rdi ("what the god gives"); O31 in the word for "door" read ꜥꜣ.

- House renderings from sinuhe-04 (2026-12-12): mnmnt "cattle"; ḫrt (written with the ring Aa1) "condition, affairs", nḏ ḫrt "ask after the condition of", kept apart from ẖrt (T28); ngꜣw "long-horned bull" (n unwritten) keyed apart from gꜣw "lack"; ḫꜥw "weapons" as a second word beside "diadems"; ḥnwt-tꜣ "mistress of the land" (the queen); rwty wrty "the Great Double Gate"; the decree's ẖnm m smrw "join with the companions".

- House renderings from sinuhe-05 (2026-12-12): psḏt "the Ennead" (the nine strokes said psḏ, never a figure); idḥy "a man of the Delta"; ḥwt-ḥr "Hathor"; iwn "pillar" (Maspero anouou); bꜣḥwt kept apart from bꜣḥ "presence"; ḥr iꜣby "Horus the Easterner" (iꜣby, Ani's key); mitt n smi "copy of the answer" heads Sinuhe's letter (p. 17 l. 5); D35 N35 read n (negation) pending the owner's ruling (QUESTIONS 2026-12-12).

- House renderings from sinuhe-06 (2026-12-12): ẖnw "the Residence"; wꜣwt-ḥr "the Ways of Horus" (said Waut-Horus); iṯ-tꜣwy "Itj-tawy"; ꜥ-ẖnwty "the inner chamber" (the slim upright coded Aa28 read ty, as U33 in sinuhe-01/-04); sꜣ-mḥy "Simehi" (said like Sinuhe); fdw "four" (strokes role N, said fedu, never a figure); S29 is "the folded cloth", never "the bolt" (that is O34); šri "small" (also written šrr; Ani's key); dwꜣw "morning" (Ani's key) apart from dwꜣt; mm "among" kept apart from Ani's mmꜥ; quotations in single quotes, closed where the speech ends.

## Voice
No voice is settled for Egyptian. Parts publish without audio, with `say` filled in. The run never builds audio.

- House renderings from sinuhe-07 (2026-12-13): mr "pyramid" (with O24); šndyt "kilt" (S26, the supplied phonetic signs restored); sp ḫmt / sp fdw "three / four times" (strokes role N, said khemet / fedu); ḫnt-š "garden (?)" (Maspero khounouît); šwꜣ "poor man, wretch"; tpt "best oil"; iw·f pw … mi gmyt m sš, the colophon, "So it has come … like what was found in the written copy".
