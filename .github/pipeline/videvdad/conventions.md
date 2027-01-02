# The Videvdad (Vendidad): conventions

Chapter 17 was the pilot (25 December 2026, read from Spiegel 1853). On 30 December 2026 the owner asked for the rest on the text
pipeline, after Egils saga. The rules below hold for every part made by the run; copy new house renderings in at the end.

## The edition
- **Text:** K. F. Geldner, *Avesta, the Sacred Books of the Parsis*, III: *Vendîdâd* (Stuttgart: Kohlhammer, 1896), 139 pages, complete.
  Why not Spiegel, as in chapter 17: the one free scan of Spiegel lacks his pp. 1–112, that is chapters 1–9 and most of 10.
- **Pages:** `source/pages/gNNN`, NNN = Geldner's printed page. Black-and-white pages: archive.org `in.ernet.dli.2015.217560`. That scan
  lacks pp. 40–41, 48–49, 64–65 and 122–123; those eight (grey photographs) are from archive.org `avestasacredbook03geld_269`.
- **Sections:** Geldner's numbers in the outer margin. One number can stand for several sections ("5–8"): write "§ 5–8".
- Chapter 17 stays as published. It has its own files (`units_017.py`, `source/017-avestan.txt`, `build.py`); the run never touches them.
- **Pahlavi:** the Middle Persian translation and commentary is left out (it is printed in Pahlavi type only, and could not be read reliably).
  No guessed reading is published.

## The page
- Two columns. **Read the left column first, then the right.** Inside a column the lines run right to left.
- Large type is the text. The small type under it, with manuscript names (Jp1, K1, Ml3 …) in Latin letters, is the variant readings: not text,
  but look there when a letter is unclear, and for a note when a variant changes the sense.
- Small raised figures after a word point to the variants: leave them out.
- A dot follows every word; it is not written in the transliteration. **A dot inside a compound, with no space after it, is written**
  (`zaraθuštra.vasna`). At a line end look whether the word goes on: a word broken over two lines gets `=`.
- Three dots or rings, small (inside a section) or large (at its end): write `⁘` for both.

## Letters
One letter of transliteration for each printed letter (Hoffmann's system; `avscript.py` has the whole table):

a ā å ā̊ ą ą̇ ə ə̄ e ē o ō i ī u ū · k x x́ xᵛ g ġ γ · c j · t θ d δ t̰ · p f b β · ŋ ŋ́ ŋᵛ n ń ṇ m m̨ · ẏ y v r · s z š ž š́ ṣ̌ h

- Inside a word y and v are printed as double i and double u: write **ii** and **uu**. `y`, `ẏ` and `v` only for the separate letters at the start of a word.
- Pairs that are easily confused; settle them on an enlarged crop, never from a dictionary: a / ā (two strokes or three), ə / ə̄, e / ē, o / ō, i / ī, u / ū,
  n / ṇ, š / ṣ̌ / š́, t / t̰, d / δ, g / γ, x / xᵛ / h, ŋ / ŋ́ / ŋᵛ, s / z.
- Three sh-letters are kept apart exactly as Geldner prints them, also where chapter 17 (Spiegel) has the other one.
- An unusual spelling is normal in this text. Keep it. A clear misprint: pipeline README rule 5b. Geldner's own corrections
  ("Additions and corrections", after p. 139) have not been collected; do not go looking for them.

## Shortened passages
Geldner does not print again what he has printed before. He puts the sign `∘…∘` (small rings round a letter), or a row of dots, in its place, most
often in the address "dātarə … aṣ̌āum". Readers write `…` there. The established text has the words in full, in `{…}`:
- **The address:** `dātarə {gaēθanąm astuuaitinąm} aṣ̌āum`, spelled as in the last place where Geldner prints it in full (log the place).
- **Any other passage:** take the words from the place Geldner is pointing back to, in this chapter or an earlier one, changing nothing except what
  the new sentence itself prints differently. Log the source place. The first such unit of a part says in its note, in plain words, that the
  edition shortens the repetition and that it is written out here.
- If it is not certain which passage is meant, or where it stops, do not guess: leave the words out, end the unit there, say so in the
  note ("The edition breaks off here with 'and so on'") and record it in QUESTIONS.md.

## Units and translation
- **Unit:** a clause group up to a printed stop, at most about thirty words; never over a section. The stop belongs to the unit before it.
- **`l`:** the order of the Avestan as far as English bears it; glued concepts hyphenated; words we supply in round brackets. **`i`:** wherever it differs from
  `l`: plain, grave English, as a law book or a hymn needs. Repetition is the style: keep it. Never bowdlerize (corpses, blood, sexual offences,
  punishments by the lash): translate what is there, without comment on it.
- **`n`:** what a tutor would point at. The case that shows who does what; the verb forms ("you should", the optative, is constant in the rules);
  words in the old Gathic language inside the prayers; Zoroastrian ideas in one line when first met in the part. "You will see this constantly" the first few times.
- **Honesty:** much of the vocabulary occurs once and is guessed from related languages. Say "meaning uncertain" in the note and the entry, and never hide a guess.
- **Sole source:** the Avestan. Aids: Bartholomae, *Altiranisches Wörterbuch* (1904), and Jackson's *Avesta Grammar* (1892) for meaning and forms. No translation is opened or
  recalled for wording, old or new (Darmesteter's is famous: a phrase that arrives fully formed is rebuilt from the grammar).
- **`about`:** what happens in this part, two to five sentences. Say when the Babylonian Talmud has a real parallel, only with a reference that is certain.
- **Glossary** (`videvdad-glossary.json`, made by the build): in `gloss.json` the key is the transliterated form, the value `stem — meaning (form)`, as in
  `units_017.py`. A compound printed with a dot inside is two words, with two entries that name the whole compound.
- **Numbers** are words in this text; nothing special is needed.

## Names and house renderings
Zarathushtra · Ahura Mazda · Angra Mainyu · Yima · Spitama · Airyaman · Sraosha · Mithra. Names as in chapter 17.

| Avestan | `l` | `i` |
|---|---|---|
| pərəsat̰ zaraθuštrō ahurəm mazdąm | Asked Zarathushtra Ahura Mazda: | Zarathushtra asked Ahura Mazda: |
| ahura mazda mainiiō spəništa | Ahura Mazda, Spirit most-holy | Ahura Mazda, most holy Spirit |
| dātarə gaēθanąm astuuaitinąm aṣ̌āum | Creator of-the-living-worlds bone-having, Righteous One! | Maker of the material world, Righteous One! |
| āat̰ mraot̰ ahurō mazdā̊ | Then said Ahura Mazda: | Then Ahura Mazda said: |
| daēuua- | demon | demon |
| druj- | the Lie | the Lie |
| aṣ̌auuan- / druuaṇt- | righteous / wicked | righteous / wicked |
| tanu.pərəθa- | body-forfeit | whose body is forfeit |
| paitiiārəm frākərəṇtat̰ (aŋrō mainiiuš) | a-counter-evil hacked-out | hacked out a plague |
| frāθβərəsəm (ahurō mazdā̊) | I-shaped-out | I … shaped |
| pouru.mahrka- | many-deathed | full of death |
| daēuuō.dāta- | demon-made | made by demons |
| ṣ̌ōiθra- | dwelling-land | dwelling-land |
| -ṣ̌aiiana- | …-dwelt | where the … live |
| anāpərəθa- | un-atonable | beyond atonement |
| aiβištar- | overlord | overlord (meaning uncertain) |
| araθβiia- | untimely | out of its time |
| vīuuaŋhana | son-of-Vivanghvant | son of Vivanghvant |
| srīra- (of Yima) | beautiful | beautiful / Yima the beautiful |
| daēnąm yąm āhūirīm zaraθuštrīm | the-religion, (that) which (is) of-Ahura, of-Zarathushtra | the religion that is Ahura's and Zarathushtra's |
| azəm yō ahurō mazdā̊ | I who (am) Ahura Mazda | I who am Ahura Mazda |
| āat̰ mē aēm paitiiaoxta | Then to-me he answered | Then … answered me |
| gaēθā̊ | living-worlds | living world |
| θrātāca harətāca aiβiiāxštaca | both-protector and-guardian and-overseer | protector, guardian and overseer |
| xṣ̌aθra- | dominion | dominion |
| suβrā- | suvra | suvra (untranslated; meaning uncertain) |
| aštrā- | whip (?) | whip (?) |
| pasu- / staora- | small-cattle / large-cattle | small cattle / large cattle |
| maš́iia- | mortals | mortals |
| āθrąmca suxrąm saociṇtąm | and-of-fires red, burning | fires red and burning |
| …satō.zima haṇjasəṇti | …-hundred-winters come-together | … hundred winters … were fulfilled |
| nōit̰ hīm gātuuō viṇdən | not, (as for) it, places found | found no room on it |
| spəṇta ārmaiti- | holy Armaiti | holy Armaiti |

## Sound
None yet. `langCode` is null. The run never builds audio.
