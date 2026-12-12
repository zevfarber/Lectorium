# Adapa — conventions

The myth of Adapa, the sage of Eridu, who breaks the wing of the South Wind, is summoned to heaven, and on Ea's advice
refuses the bread and water that Anu offers him — the bread and water of life — and so loses immortality for mankind.
The text is the Amarna tablet (VAT 348 = EA 356), the only large piece of the myth: a copy made in Egypt in the 14th
century BC, probably as a scribal exercise; red points between words mark word division (Knudtzon's raised °/*). The
beginning of the story (Assyrian fragment A) and the end (fragments C, D) are not part of this work. Owner's choice,
2026-12-08 (thread "Add new Akkadian and Egyptian texts").

## Sources and the sole-source rule
- Readings: J. A. Knudtzon, Die El-Amarna-Tafeln I (1915), no. 356 — his transliteration, established line by line.
- Signs: O. Schroeder, VS XII (1915), no. 194 — his hand copy; the copy decides every sign.
- Sense: Knudtzon's German translation, and Jensen's 1900 edition (Assyrisch-babylonische Mythen und Epen, KB VI/1, pp.
  92–101, public domain) may be consulted for sense only, never wording. No modern edition or translation (Picchioni,
  Izre'el, Foster, Dalley, Speiser…) is opened or recalled.
- Knudtzon's readings are 1915 readings: keep his reading as the base, flag in the note where the sign on the copy allows
  a different reading.

## Data model
As the Laws of Hammurabi and the King List (see ../hammurabi/conventions.md and ../king-list/conventions.md): unit
`{ln, t, l, i, n, words[]}`, `numbering: "line"`; glyphs `{sign, role, tr, val?, nl?}`; `reading` academic (modern subscript
indices, determinatives in braces {d}, hyphen-joined); `say` the conventional reconstructed Babylonian (long vowels marked).
The Amarna red points are not shown as signs; the note mentions them the first time.

## Damage
Knudtzon's restorations [ ] are kept in `reading`; their glyphs are shipped and the note says what is restored. A wholly lost
line is a gap unit with the LACUNA pseudo-sign. The left and right edges are broken throughout: never fill a gap Knudtzon
leaves open.

## Translation
`l` structurally transparent, `i` real English, lightly formal. Names: Adapa, Ea, Anu, the South Wind (šūtu), Dumuzi (Tammuz in
the note), Gizzida (Ningišzida in the note), Eridu. House renderings: akal mūti / mê mūti "bread of death / water of death";
akal balāṭi / mê balāṭi "bread of life / water of life". Recurring grammar (the ventive -am/-nim, the Amarna spellings, the
subjunctive -u) gets a full note the first time and a nudge after.

## Voice
No voice is chosen for this text: parts publish without audio (QUESTIONS.md). Hammurabi's voice (German carrier, Old
Babylonian) can be extended to it when the owner says so.

## House renderings settled in adapa-01 (2026-12-09)
`ša šūti kappaša` "the South Wind's wing"; `sukkallu` (spelled šukkallu) "vizier"; `narāru` "Help!" (an outcry); `karru` "mourning garment"; `ṭēma šakānu` "give instruction"; `akala ša mūti` / `mê mūti` "the bread of death" / "the water of death"; `ukallūnikkuma` "they will hold out to you"; `lubāru` "garment", `šamnu` "oil", `litbaš` "put it on", `piššaš` "anoint yourself"; `mār šipri` "messenger"; `ana muḫḫiya šūbilaššu` "bring him to me"; `idlu` (eṭlu) "young man" (address); `pānī banûti` "a kindly face". Uncertain words left as such: e-pu, ušamṣilu, uḫḫiēki, šu-tu, lu-la-a, ušteššišu, iṣṣiniḫḫū (Knudtzon: astonishment). Spelling notes: BI = pí (bi-i-šu pîšu, bi-iš-ša-aš piššaš); g for q (igabbû, lilqûnišu); il-ta-na-a-lu-ka for ištanaʾʾal-. Signs: eš = ESZ, us = UZ3, uk = UG, uḫ/iḫ = AH, áš = ASH2, ṭi = DI, 7 = SEVEN. Brackets: Knudtzon's [ ] kept in `reading`; `l` and `i` bracket the restored words; whole lost stretches are LACUNA words "[…]".

## House renderings settled in adapa-02 (2026-12-09)
`akal balāṭi` / `mê balāṭi` "the bread of life" / "the water of life"; `ilqûnišumma` "they fetched for him, and"; `ittalbaš` "he put it on / clothed himself", `ittapšiš` "he anointed himself"; `lā balṭāta` "you shall not live"; `ana qaqqarišu terrâšu` "bring him back to his earth"; `ittūḫ libbašu` "his heart grew calm"; `amīlūta lā banīta` "unworthy mankind"; `ša šamê u erṣeti` "the things of heaven and earth"; `idgulšu` "looked at him"; `iṣṣiḫ ina muḫḫišu` "laughed at him"; `nūnī abâr` "I was catching fish". A sign Knudtzon reads but that has no key and cannot be confirmed on the copy is a LACUNA glyph tr "x" (line 55 rat), as in the King List.
