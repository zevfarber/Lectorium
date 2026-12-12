# Hittite Laws — conventions (set up 2026-12-08, the library's first Hittite)

Zev's asks for Hittite (2026-12-08): the Laws first, then the Apology of Ḫattušili III; as a new language
it needs (1) a sign "alphabet" (cuneiform shown, one transliteration convention), (2) Akkadograms and
Sumerograms marked and cross-referenced (show they are word-signs, give the Hittite word where known,
link the Akkadian ones to the Akkadian glossary / the Laws of Hammurabi where they overlap), and
(3) determinatives marked visibly. Modelled on `../hammurabi/conventions.md`; where this file is silent,
Hammurabi's rules apply.

## Edition and sources (all pre-1930, public domain)
- Base: B. Hrozný, *Code hittite provenant de l'Asie Mineure (vers 1350 av. J.-C.)*, Ire partie:
  transcription, traduction française (Hethitica I, Paris: Geuthner 1922). archive.org
  `codehittiteprove01hroz` (University of Toronto copy; printed pp. 2–3, laws §1–4, are missing from that
  scan) and `codehittiteprove01hroz_0` (second scan). Hrozný (d. 1952): public domain in the US (1922) and,
  since 2023, in the EU. His base text for tablet I is KBo VI 3 (his "No. I"), with the variants of KBo VI 2,
  5 and others in footnotes; tablet II ("Si des vignes") is KBo VI 12 / 26.
- Signs: Hrozný, *Keilschrifttexte aus Boghazköi* VI (= KBo VI, Leipzig 1921), his autograph copies of the
  same tablets (archive.org `keilschrifttexte-aus-boghazkoi-funftes-und-sechstes-heft`). Hrozný 1922's own
  plates are photographs, too small to read signs from; they are the check of last resort.
- Lexical/grammatical aids, public domain: Hrozný, *Die Sprache der Hethiter* (1917); Forrer, *Die
  Keilschrift von Boghazköi* (1922, sign list); Zimmern & Friedrich, *Hethitische Gesetze* (AO 23/2, 1922),
  sense only.
- Modern resources (CHD, HW², Hoffner's 1997 edition, Hethitologie Portal) may be consulted silently as
  sign-identity and word-meaning checks only, never for wording; modern translations are never opened.
- Readings are 1922-vintage and honestly so. Hrozný was the decipherer and much of his reading of the
  words stands, but some meanings were revised later (e.g. §7 *dašuwaḫḫi* "blinds", which he took as
  "wounds"). Keep Hrozný's signs; translate from the grammar as now understood; the note says where his
  1922 understanding differs ("Hrozný 1922 read this as …").

## Script and font
Cuneiform, Unicode glyphs from `signs-cuneiform.json` (shared with Hammurabi and the King List; a sign not
there is added with `../run3/signs.py`). Font: Santakku (Old Babylonian cursive, CC BY 4.0, already in
`fonts/`), the nearest freely licensed form to Hittite script, which grew out of Old Babylonian cursive.
The Hittite-specific font (Vanséveren's Ullikummi) forbids commercial use, so it cannot ship in Lectorium.
`header.font = "hittite"` (reader CSS: Santakku first).

## Transliteration (one convention, modern notation, applied to Hrozný's readings)
Hrozný's 1922 notation is converted mechanically to the modern standard; the sign read is never changed
(the Harper rule). Conversions: GALU → LÚ, ALU → URU, AMĒL → LÚ (as determinative), KASPU → KÙ.BABBAR,
MÂT → KUR, I.NA → I-NA, A.NA → A-NA, ŠÁ → ŠA, v → w, b/p → the one modern value (b/par → pár, b/pi → pí),
GÌN → GÍN, SAL → MUNUS, accents → modern indices (á/à kept where the modern index agrees: ták, pár).
- Hittite syllables: lowercase, hyphen-joined (ták-ku, ku-iš-ki).
- **Sumerograms**: upright CAPITALS, dots inside one word-sign (É.GAL, SAG.DU, KÙ.BABBAR). Glyph
  `role: "log"`, `lg: "sum"`.
- **Akkadograms**: italic CAPITALS, hyphen-joined (I-NA, A-NA, ŠA, Ù, EL-LUM, -ŠU). Glyph `role: "log"`,
  `lg: "akk"`. Shown in blue in the reader; Sumerograms in red-brown.
- **Determinatives**: `role: "det"`, `tr` = the determinative's name in capitals (LÚ, URU, GIŠ, D for
  the god-sign), shown raised and purple above the line; in `reading` in braces ({uru}Ḫa-at-ti). Silent.
- Phonetic complements and Hittite endings after a word-sign: `role: "comp"` (LUGAL-uš: -uš).
- Numbers: `role: "num"`, Arabic in `tr`.
`reading` = the transliteration as above. `say` = how the word is read aloud: Hittite words normalized
(plene vowels long with a macron: a-pu-u-un → apūn; doubled consonants kept: parnaššea); word-signs are
said as written, the way Hittitologists read aloud (LUGAL-uš → LUGAL-uš "lugaluš"; I-NA → ina), because
for many the Hittite word is not known.

## Word-signs cross-referenced (word field `xr`)
Every word with a Sumerogram or Akkadogram carries `xr: [{kind: "sum"|"akk", form, what, hit, akk, hmb}]`:
`form` the sign group (LUGAL; I-NA), `what` its meaning, `hit` the Hittite word it stands for where known
(LUGAL → ḫaššu-; leave null when unknown and the popup says so), `akk` the Akkadian reading (LUGAL →
šarrum), `hmb` = `{id, ln}` of the first unit of the Laws of Hammurabi where that Akkadian word occurs
(found by the build from the published `hammurabi-*.json`, never by hand). The first logogram glyph also
carries `val` = the Hittite word where known (the reader's "Hittite" spelling mode); later glyphs of the
same word-sign carry `val: ""`.

## Units, numbering
One law (§) per unit where it fits; long laws split at sentence boundaries. `ln` = the modern § number
(Hrozný's § numbers for tablet I agree with the standard ones; where they do not, the note says so).
`col` = face/side ("Face I"), `line` = Hrozný's line number of the base tablet. Variants of other copies
are not shown, except where Hrozný restores a broken word from them: the note says "restored from KBo VI 2".
Broken signs that Hrozný restores from a duplicate are kept as restored text, the note names the copy.

## Translation and notes
`l` structurally transparent; `i` plain legal English. Fixed formula: *takku* "If"; *kuiški* "anyone";
*parnaššea šuwaizzi* (house rendering, from the grammar): l "and to-his-house he-shall-look", i "and he
shall be answerable with his house" — the note explains the idiom is debated. *karū … kinuna* "formerly …
now" (the famous revision formula). Notes flag first occurrences of: Sumerograms/Akkadograms read as
Hittite; determinatives; the clitic chain (nu-, -aš, -ša); the -ki indefinite. Never bowdlerize.

## Pronunciation and audio
The classroom convention: š as sh (Hittite š was probably [s], but scholars read it as written), z = ts,
ḫ = German ch, plene vowels long, double consonants held, stress on the last heavy non-final syllable
(a convention: Hittite stress is not known). Voice chosen by the machine phoneme check
(`.github/scripts/phone_score.py`), never by ear; `say_g2p` language code `hit`.

## Honesty (reader-facing `about`/notes)
Hittite was deciphered by Hrozný himself in 1915; this is his 1922 edition. The tablets are broken in
places and later joins and readings improved some passages: the notes say where.

## Numbers and voice (added 2026-12-08)
- Numbers are said by their Sumerian sign names (diš, min, eš, limmu, ía, u, ...), as the `say` layer gives them.
- Voice: Gemini (build_gemini.py LANGUAGES "Hittite"), chosen by the phoneme check: Gemini 96, German carrier 78.

## Spelling switch (Zev, 2026-12-08)
Three settings under the cuneiform (sign names dropped: the cuneiform line is always there):
- sounds: sign by sign (ták-ku LUGAL-uš)
- words: joined words, word-signs in capitals with their Hittite endings (takku LUGAL-uš)
- Hittite: whole Hittite words in Latin letters (takku ḫaššuš), from word.hitRead: build.py HIT_WORDS
  (by `say`, or a unit word's "hw"), numbers as figures. Words whose Hittite form is unsure stay as written.

## Numbers, spoken (2026-12-09)
The Hittite words for most numbers are unknown (the scribes wrote figures). `say` and the Hittite spelling
(`hitRead`) give the Sumerian name Hittitologists read aloud (limmu, u min), never the figure; UD.1.KAM is said
UD diš KAM. `numNote` says plainly that the Hittite word is unknown and gives the stem where one is known (1 šia-,
2 dā-, 3 teri-, 4 meyu-, 7 šipta-: numwords.HIT_STEMS), without inventing the ending. build.py does this
(speak_hittite_number).
