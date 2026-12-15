# The Behistun inscription (DB), Old Persian — conventions (pilot 2026-12-15)

Zev asked for it on 2026-12-15 ("Behistun inscription for Old Persian — a trilingual like the Rosetta Stone").
This folder is the Old Persian version only. The Elamite and Babylonian versions are possible later works.

## Edition
King & Thompson, *The Sculptures and Inscription of Darius the Great on the Rock of Behistûn* (British Museum,
1907): public domain everywhere, and a fresh collation of the rock (1904). Scan: archive.org
`sculpturesinscri00brituoft`; the Persian text is pp. 1–91 = leaves 121ff. (page N = leaf 120+N;
image URL `https://archive.org/download/sculpturesinscri00brituoft/page/n{leaf-1}_w1600.jpg`). Each page has their
cuneiform type, their English, then the transliteration with rock line numbers. Read the transliteration from the page
images (the OCR loses â, š and the brackets) into `source/kt1907-col{N}.txt`, one rock line per line, exactly as
printed. Their footnotes go into the notes where they matter. Also on archive.org, PD, for checking: Tolman 1908
(lexicon + texts, `ancientpersianle00tolm_0`), Tolman 1910 cuneiform supplement (`cuneiformsupplem00tolm`),
Weissbach 1911 (`diekeilinschrift00weis`). Kent (1950/53) and later are not used.

## Signs
Never typed: `oplib.spell()` generates them from the K&T word by the script's spelling rules (see its docstring).
K&T's "tr" is the sign ç only in the stems listed in `oplib.CWORDS` (putr-, khšatr-); add a stem there when a new
ç-word appears (e.g. thritiya- "third" = çitiya-, Citrantakhma = Çiçantaxma). (i) after a consonant = the Ci sign with
no i-sign after it; (m)/(n) = an unwritten nasal. Check each new part's generated cuneiform against K&T's printed
type line by line (sign counts per word) before publishing; a footnote saying "the sign X does not follow Y upon the
rock" is already reflected in their transliteration. Figures: additive, 100/20/10/2/1 (8 = 2+2+2+2, 23 = 20+2+1).
Each word ends with the divider 𐏐 (role det, key DIV). Restorations: glyph `rest` (faded). Unrestored gaps
(`[. . . .]`) become a LACUNA glyph and the note says what later readers restore — never printed as text.

## Readings
`reading` = sign-by-sign (a-da-ma, restored signs bracketed); `say` = K&T's reading in today's letters
(â→ā, kh→x, th→θ, tr→ç; parentheses dropped). Where K&T's reading is superseded (Uvaja → Ūvja, darayahyā →
drayahyā, araika → arīka, aamiy → amiy), keep K&T in `say` and give today's reading in the note and glossary.
Numbers: `say` is the reconstructed Old Iranian word with *, `numNote` says it is not attested (build.py NUMWORDS:
add new numbers there).

## Translation and notes
One unit per section (§), split at sentence boundaries when long; `ln` = §, `p` on the first unit of each §.
θātiy Dārayavauš xšāyaθiya = l "Declares Darius the-king:", i "Darius the king declares:" (house rendering).
vašnā Auramazdāha = "by the will of Ahuramazda". Names in their familiar Greek/English forms in l and i
(Darius, Hystaspes, Cambyses, Smerdis/Bardiya as the text has it), the Old Persian in the glossary.
Notes flag recurring patterns (enclitics -maiy/-šām on the first word, the linking pronoun hya/tya, nasals and
vowels the script leaves out, the passive in -ya-), then nudge.

## Build
`python3 build.py <part-id>` reads `drafts/<id>/units.py` (words in K&T notation without brackets) and walks the
source token by token: every draft word must be the next source token, so the text matches the edition word for
word; restorations and line breaks come from the source only. It writes `/<id>.json` and the stories.json entry.

## Not yet decided
- Column V (the later, badly damaged addition) conflicts with Zev's "no gappy texts" rule: ask before doing it.
- The minor captions (DBa–DBk) are intact and could follow column IV.
- Voice (2026-12-15): German carrier de-DE-Wavenet-B under IPA pins (oldpersian_g2p.py, say_g2p "peo"), phoneme check 82%; the Gemini sample returned no audio. Automatic (pick_targets PINNED_AUTO).
