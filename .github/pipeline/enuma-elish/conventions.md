# Enuma Elish — conventions

The Babylonian epic of creation, in seven tablets: the birth of the gods from Apsû and Tiāmat, the killing of Apsû by Ea,
the birth of Marduk, Tiāmat's war, Marduk's victory and the making of the world from her body, the making of man from the
blood of Kingu, the building of Babylon, and the fifty names of Marduk. Owner's choice, 2026-12-08 (thread "Add new
Akkadian and Egyptian texts"): go ahead from the old editions, the gaps shown as gaps. (Gilgamesh and Atrahasis, whose
pre-1930 texts lack far more, wait for a licensed modern edition.)

## Sources and the sole-source rule
- Readings: S. Langdon, The Babylonian Epic of Creation (1923): his composite transliteration, line-numbered per tablet.
- Check: L. W. King, The Seven Tablets of Creation (1902), vol. I — his transliteration beside every line.
- Signs: the copies — CT XIII (1901), King 1902 vol. II, KAR I (1915–19). The copy decides every sign. A line with no
  copy here (an "unpublished" tablet Langdon read in Berlin, or CT 34): signs written from Langdon's reading, flagged.
  Owner's ruling 2026-12-09: where a copy exists but cannot be read sign by sign with confidence (faint, hatched,
  turned drawings), the signs are also written from Langdon's reading (his accents/indices name the sign), with
  `"fromReading": true` and a short note on the unit. Check the copy where it is legible; the flag says where it was not.
- Sense: Langdon's and King's English, and Jensen's 1900 KB VI/1 (public domain), for sense only, never wording. No
  modern edition or translation (Lambert, Talon, Kämmerer & Metzler, Heidel, Speiser, Dalley, Foster…) is opened or
  recalled. Tablet V and the other places that later finds filled stay as Langdon has them: lost lines are lost.
- 1923 readings: keep Langdon's as the base; where King reads otherwise, or the copy shows a different sign, the note says
  so in a sentence.

## Data model
As Adapa / Hammurabi / the King List (see ../hammurabi/conventions.md): unit `{ln, t, l, i, n, words[]}`, `numbering:
"line"`; glyphs `{sign, role, tr, val?, nl?}`; `reading` academic, `say` conventional reconstructed Standard Babylonian
(long vowels marked). One unit = one verse line or a couplet (the poem is written in couplets of two half-lines; keep a
couplet together where the sense runs on). `"p": true` at each new scene (Langdon's page headings are a guide).

## Damage
Langdon's restorations [ ] are kept in `reading`, their glyphs shipped, and the note says what is restored and on whose
authority (Langdon's). A lost line is a gap unit with the LACUNA pseudo-sign (see ../king-list/conventions.md).

## Translation
`l` structurally transparent, `i` real English, elevated (this is hymnic epic), never archaic-pastiche. House renderings
(decide on first use and add here): Tiāmat, Apsû, Mummu, Kingu, Anšar, Kišar, Lahmu and Lahamu, Ea (Nudimmud), Anu,
Enlil, Marduk (Bēl), the Anunnaki and Igigi; ṭupšīmāti "the Tablet of Destinies"; abūbu "the Deluge" (the weapon);
enūma eliš "When on high". Marduk's fifty names (Tablet VII): give each name in transcription, its meaning in the note.

## Voice
No voice is chosen for this text: parts publish without audio (QUESTIONS.md).

## House renderings and sign decisions added by enuma-elish-01 (2026-12-09)
`enūma eliš` "When on high"; `pâšu īpušamma` "opened his mouth" (l "his-mouth made-and"); `sukkallu` "vizier"; `izakkar(šu)` "says (to him)" introducing speech; `ina šemêša` "when she heard"; `lemutta ittadi ana karšiša` "laid the evil deep within her" (karšu "belly, inner self"); `bukru` "firstborn"; `atḫû` "brothers". Mummu beside Tiāmat (I 4) is left as a name, the note saying it is probably a title; Mummu of I 30 is Apsû's vizier. Lemmas are SB citation forms without mimation (ilu, šumu, zakāru). Signs: Langdon's plain u = U, ú = U₂, ù = U₃, šù = ŠU₂, ḳu = KUM (key GUM, tr qu), ḳa = QA (key SILA3), liṭ/lid = ÁB, laḫ = LUḪ, num = NIM, gim/dím = DÍM, niš = MAN, mud/mut = MUD, zak = ZAG, rat = RAD, duru (an-duru-na) = DÚR; Ti-amat = TI + GEME₂ (SAL + KUR, as in Hammurabi); ilāni = DINGIR{meš}, mê = A{meš}, ûmê = UD{meš}, šanāti = MU{meš}, abê = AD{meš}; Apsû = ZU.AB. A value whose sign is not identified is written with the UNID marker (⬚) and the note says so; never guessed.

## House renderings and sign decisions added by enuma-elish-02 (2026-12-09)
`qūla iṣbatū` "they fell silent" (lit. seized silence); `melammu` "radiance"; `pulḫātu` "terror" (a god's frightening splendour); `apkallu` "sage" (NUN.ME); `ṣerretu` "nose-rope"; `lemutta / lemnēti` "evil"; `kummu` "chamber"; Ea's house on Apsû keeps the name Apsû. KAR 117 is the Assyrian recension: Aššur stands where the Babylonian text has Marduk, Laḫmu/Laḫamu for Ea/Damkina — kept, said in the note and the about. Names Langdon gives without their spelling (Ašur, gibil) are the UNID marker after the god-determinative. Signs: eli = UGU (U + KA), ina = AŠ (log, tr ina), ám = A.AN, meš (syllable) = ME + EŠ, ḫat = PA, šup = RU, tuš = DÚR, šad = KUR, tan/lib = KAL, kil = LAGAB, mur = ḪAR, dul = DU₆, nak = NAG (KA×A, tentative); Ištarâti = {d}INANNA{meš}, šîmâti = NAM{meš}, uṣurâti = GIŠ.ḪUR{meš}, umma = AMA, elli = KÙ, mari = DUMU, Šamšu = {d}UTU, enâ = IGI.II, uznâ = GEŠTU (UNID).II.

## House renderings and sign decisions added by enuma-elish-03 (2026-12-09)
The eleven monsters: l keeps the Akkadian names (Bašmu, Mušḫuššu, Laḫamu, Ugallu, Uridimmu, Girtablullû, ūmū dabrūtu, Kulīlu, Kusarikku, with mušmaḫḫū and ušumgallū), i puts them into English — "the Venomous Serpent, the Furious Snake, the Hairy One, the Great Storm-Beast, the Raging Dog, the Scorpion-man, savage storm-beasts, the Fish-man, the Bison", "great serpents", "dragons" — the notes give the meanings; keep these when Tablets II–III repeat the list. `ummu Ḫubur pātiqat kalāma` "Mother Ḫubur, who fashions all things"; `gimilla turru` "to avenge" (lit. return the deed); `ī niṣlal nīni` "so that we may sleep"; `ṭupšīmātu` "the Tablet of Destinies" (DUB.NAM{meš}); `lā inninnâ qibītka` "your command shall not be changed"; `anūtu` "the power of Anu"; Kingu "Kingu". Signs: maṭ/lad/šat = KUR, kut/ḫaṣ = TAR, taš = UR, dal = RI, ṭam = UD, mal = GÁ, ḳi = KI; KU₆ = ḪA; kali = DÙ (KAK); kakki = GIŠ.TUKUL (TUKUL = KU); MUŠ.ḪUŠ, UR.IDIM, GÍR.TAB.LÚ; UKKIN and UŠUM are UNID (no confident Unicode identification).

## House renderings and sign decisions added by enuma-elish-04 (2026-12-09)
Ea's report (II 11–48) and Gaga's (III) repeat Tablet I 128–161: keep Tablet I's l and i for those lines, quotations inside a report in single quotes. `ālittu` "mother" (she who bore); `tūr gimilli` "to avenge"; `šaqummiš` "in silence"; `izirrannâti` "hates us"; `danniš` "greatly". UNID reduced by standard sign values (Borger/MZL): zaq = ZAG, šit and laq = ŠID, ten/tin = DIN, ṣir = MUŠ, ḳid/kit = KID, zik = ZIG (tentative), UKKIN = LAGAB×SUM (tentative), UŠUM = USHUMX, áš = AŠ₂, û = UD (u₄), šá = GAR, bit = É, lit = LID, ṣar = SAR, ḫur = ḪAR, kab = KAB; Langdon's {ilu}GIŠ-BAR (Gibil) = {d}GIŠ.BAR. Still UNID (no confident identification): mil, mim, zar, ban, šin, biš, taḫ/ṭaḫ, riq/rik, rit, šik, šur, šap, šam, mir, and words Langdon gives without spelling.

## House renderings and sign decisions added by enuma-elish-13 (2026-12-09)
Tablet VI–VII number some half-lines separately (1b, 2b …): the established line keeps both halves after " | ", and one unit is the whole line. `epšu pîšu` “opened his mouth” (as pâšu īpušamma); `lullû` (Langdon lilâ, text LÚ.U₁₈.LU-a) “primeval man”, `amēlu` “man”, `amēlūtu` “mankind”; `dullu` “toil” (of the gods, laid on man); `tuqumtu` “war” (tuqunta banû “make war”); Lugaldimmerankia kept as a name; Nannaru kept as a name; Esagila, ziqqurratu “temple-tower”, parakku “shrine”, paramaḫḫu “high shrine”. Langdon's normal forms are written as the usual logograms and said in the note: Marduk {d}AMAR.UTU, ilāni DINGIR{meš}, rabûti GAL{meš}, šarru LUGAL, nišê UN{meš}, šamê AN-e, irṣitim KI-tim, ûmu UD-mu/UD-me, apsû ZU.AB, šattu MU, âlu URU, bîtu É, paramaḫḫu BARA₂.MAḪ, šikaru KAŠ, kima GIM, Esagila É.SAG.ÍL.LA, Bâb-ilāni(ki) KÁ.DINGIR{meš}{ki}, Enlil {d}EN.LÍL, libbi ŠÀ-bi, Ti-amat TI + SAL.KUR; Igigi and Nannaru (no spelling given) are UNID after the god-sign. Values identified from standard Neo-Assyrian sign values (Borger), fewer UNID than Tablet I: ep = IB, šib = ME, ṣur = SUR, ár = UB, šaḫ = ŠUBUR, pat/paṭ = PAD, lip = KAL, mil = IŠ, ten = TIN, šit = ŠID, zaq = ZAG, ṭil = BAD, ṭib = LU, bít = É, ḳab = DUḪ, ḳad/ḳat = GAD, ḳar = GAR, ḳir = GÍR, šá = GAR, ḫiš = UD, ì/lí = NI, ban = BAN (Unicode PAN), zik/zig = ZIG, ṣer/ṣir = EDIN; ʾ, ʾa, ʾi, ʾu = AḪ. Still UNID: šap/šab, zar, nik, paḫ, pul, biš, ṣar, teš, muq, nid, rit, šur, kup, U₁₈.

## House renderings and sign decisions added by enuma-elish-09 (2026-12-09)
Marduk is `{d}AMAR.UTU` (Langdon's ilu Marduk), Bēl `{d}EN`; `bukru` "firstborn"; `mutirru gimillini` "our avenger"; `ṣīt pî` "what comes from the mouth, word"; `ipša pîka` "speak" (lit. make your mouth); `lubāšu` "garment"; `abūbu` "the Deluge" (weapon); `saparru` "net"; `imḫullu` "the Evil Wind"; the four winds `šūtu, iltānu, šadû, amurrû` "South, North, East, West Wind" (IM.U₁₈.LU, IM.SI.SA₂, IM.KUR.RA, IM.MAR.TU); `palû` "the staff of rule" (an emblem; uncertain); `naḫlaptu` "cloak", `apluḫtu` "armour". Logograms for Langdon's normalized words: ḫaṭṭa {giš}GIDRU, kussa {giš}GU.ZA, pala BALA, ḳašta {giš}BAN (PAN), narkabta {giš}GIGIR, arki EGIR, abî AD, šâra IM, kakka GIŠ.TUKUL, raba-a GAL-a, ana DIŠ. Signs: bit = É, mat = KUR, se = SI (tentative), mid = BAD, lit = ÁB, pár = BAR, zaq = ZAG, lip = KAL, šub = RU, pat = PAD (tentative), šá = GAR (ša₂), ái = A.A, lul = LUL; Langdon's û = UD (u₄). Still UNID: rak, mil, nap/nab, qir, piš, ten, šam, mim, ḫul, biš, sim, šin, lap, pul, šap, bul, rit, taḫ.

## House renderings and sign decisions added by enuma-elish-05 (2026-12-09)
Top-level speech in double quotes, speech quoted inside it in single. `karšu` "mind/inner self" kept; `ālik maḫri(ša)` "who goes before (her)"; `izziš` "in fury"; `qâliš ušbū` "they sat in silence"; `uštābil libbašu` "he pondered in his heart"; Langdon's normalized words written with the usual logograms: libba = ŠÀ, sûn = ÚR, ḳaḳḳad = SAG.DU, napišti = ZI, ilu = DINGIR, abî = AD, šaptê = NUNDUN{meš} (KA×NUN, tentative); syllable muḫ = U + KA (as UGU). Wholly lost lines: one `lost` unit per line (LACUNA), l and i "[…]".

## House renderings and sign decisions added by enuma-elish-07 (2026-12-09)
Gaga "Gaga", Anšar's vizier (`sukkallu`, Langdon's normalized sukkallu = SUKKAL, the sign LUḪ); `mutīr gimilli` "avenger"; `ipšu pî` "the word (lit. making) of the mouth" (III 51, 57, 62); `šīmta šâmu` "decree the destiny"; `Upšukkinakku` kept as a name ("the Upšukkinakku", the gods' assembly hall); `qerītu` "feast"; `lišāna šakānu` "talk together"; quotations: Anšar's speech “ ”, the message inside it ‘ ’, speeches quoted in the message “ ”. Signs: as 04/09/13, plus mir = MIR (DUN₃ gunû gunû, tentative); Gibil = {d}BIL.GI where Langdon notes BIL-GI, {d}GIŠ.BAR where he notes giš-BAR.

## House renderings and sign decisions added by enuma-elish-10 (2026-12-09)
`ḫāʾiru` "husband" (Kingu); `ummatu` "host"; `šašmu` "single combat"; `abkal ilāni` "the sage of the gods" (NUN.ME); `imḫullu` "the Evil Wind" again; `šalamtu` "corpse, carcass"; `tû` / `šiptu` "spell" / "incantation"; lullu "falsehood" filed apart from lullû "primeval man". Signs: wa = PI, ʾi/ʾe/aʾ = AḪ, ṭal = RI, iṭ = Á, ep = IB, par = UD, tin = DIN, lak = ŠID (tentative), tib = LU (tentative), ḫaz = TAR (tentative). Still UNID: qab, ruk, šip, ras, ṭil, šit, šur, qit, suk.

## House renderings and sign decisions added by enuma-elish-14 (2026-12-09)
Marduk's names (Tablet VI 101 to the end of VII) are kept untranslated in l and i, written in capitals at the head of their unit (MARDUK, MARUDUK, ASARLUDUG …); the note gives what the lines that follow make of the name. Signs read but whose word is not understood get the lemma “(unread)” (glossary: “signs that Langdon reads but whose word or sense is not understood here”), l “…”, and a note — never a guess. A wholly lost line is its own `lost` unit (one LACUNA glyph). `abūbu` “the Deluge”; `ṣalmat qaqqadi` “the black-headed (people)”; `ḫanšâ` “fifty”; {giš}BAN `qaštu` “bow”, {mul}BAN “the Bow-star”; `ukkinnu`/UKKIN “assembly”. Values: lit = ÁB, duk = DUG, kul = KUL, mas = MAŠ, kuš = SU, bara = BARA₂, taq = TAG, dug (in Asar-lù-dug) = ḪI, lù = LÚ, Iku = GÁN; sibitti = 7. Asar (in Asar-lù-dug) and Asaru are UNID.

## House renderings and sign decisions added by enuma-elish-08 (2026-12-09)
A repeated passage keeps the renderings of its first occurrence; the notes give the new spellings and refer back by line. Gaga's speech (III 71–124) “ ”, the speeches inside it ‘ ’. `nâqu` “to wail”; `innišqū aḫu aḫi` “they kissed one another”; `šikru` “strong drink”. Signs: nap = NAB (AN over AN), en = EN, nun = NUN, us = UZ₃; Langdon's normalized words written with the usual logograms: irat = GABA, puḫri = UKKIN, kakka/kakki = GIŠ.TUKUL, šimāti = NAM{meš}, ūmê = UD{meš}, ugallê = UD.GAL{meš}, mušruššê = {d}MUŠ.ḪUŠ{meš}, ilāni rabûti = DINGIR GAL{meš} (Langdon AN-GAL-MEŠ); Igigi (normalized) a ⬚ logogram with {d}.

## House renderings and sign decisions added by enuma-elish-06 (2026-12-09)
`mutīr gimilli` "avenger" (also for Marduk's title in 94); `ašar pirišti` "secret chamber"; `ipuš pîka` "speak"; `bānû` "creator"; `ūmī` in `narkabat ūmī` "storms"; Ubšukkinakku kept as a name ("the gods' assembly hall" in the note). Signs: tuq = TUK, nar = LUL, ár = UB, ana (in ana-ku) = DIŠ, šà = ŠÀ, ṭe = TE, ban = BAN, tak = DAG, bal = BAL, ukkin = UKKIN; ái = A.A, šuk = PAD, mit = BAD, se = SI (as Tablet IV); rabûti = GAL{meš}. Still unidentified here (⬚): mil, nap, šap, líb, laṭ, tiš, mim.
## House renderings and sign decisions added by enuma-elish-11 (2026-12-09)
`kiṣru` "band"; `gallû` "demons"; `ṭupšīmātu` again DUB.NAM{meš}; `kūpu` "lump of flesh" with {uzu} (Langdon's superscript šir); `igisû` IGI.SA₂; `šamê` AN-e; Ešgalla / Ešarra kept as names; `ana šināšu` written 2-šu. Tiāmat is TI + SAL(amat) + KUR (GEME₂), as in Tablet I. Signs: uḫ₂ = UḪ, aš₂ = ÁŠ, šuk = PAD, kim = GIM, lim = IGI, tuq = TUK, ge = GI, us = UZ₃. Still UNID: eš₂ (éš-gal), ṭub₂, šib, ai, nat, nik, ram, sap, saḫ, sir, DIG.
## House renderings and sign decisions added by enuma-elish-15 (2026-12-09)
The fifty names are counted on from Tablet VI (Asaru the tenth; VII 1 repeats it): Asarualim 11, Asarualimnunna 12, Tutu 13, Ziukkina 14, Zikug 15, Agakug 16, Mukug 17, Šagzu 18. Names are written as Langdon spells them, with the god-sign: {d}tu-tu, {d}zi-ukkin-na, {d}zi-kug, {d}aga-kug, {d}mu-kug; Asaru, Asaru-alim(-nun-na) as {d}ASARU(.ALIM.NUN.NA) with ⬚ (he gives only the normal form); Šagzu as {d}ŠÀ.ZU. A name given as a second (third …) name of Tutu: l “TUTU (as) ZIKUG thirdly they-named”. `ina rebî`, `ina ḫanšî` “fourthly, fifthly” are written with the numerals 4, 5; `šipti` normal form = ÉN (⬚); `ḫegallu` = ḪÉ.GÁL; `eli` = UGU; `šâr` = IM; `ili` = DINGIR; `ana` (restored, normal form) = DIŠ; kug = KÙ; iʾ = AḪ. `tû` “spell”, `šiptu` “incantation”; `šāru ṭābu` “sweet breath/breeze”; `apâtu` “the peoples”; `abrātu` “mankind”; `kārubu` “who prays, intercessor”. AGA not identified with MIR (⬚).
## House renderings and sign decisions added by enuma-elish-12 (2026-12-09)
Tablet V: `manzāzu` “station” (of a god in the sky); `lumāšu` “constellation”; `Nēberu` kept as a name (“the crossing”, Marduk’s star); `elâtu` “the heights”; `agû` “crown” (of the moon), `agû mašlu` “half-crown”; `šapattu` “mid-month (full moon)”; `šutamḫuru` “to stand opposite (the sun)”. Numbers: `say` is the Akkadian number word (šinšeret, šeššet, sebê …), `num` the figures, `numNote` how sure (build rule, numwords.py). Signs: kab = KAB, kan = GAN, man = MAN, pár = BAR, qar = GAR, pat = PAD, sim = NAM; 12 = U + MIN, 9 = NINE; normalized words: arḫu ITI, kakkabu MUL, šattu MU.AN.NA, abullu KÁ.GAL, rēš SAG, Šamaš {d}UTU, Ea {d}É.A (where Langdon gives the name normalized; syllabic {d}e₂-a where he spells it), Nannaru {d}ŠEŠ.KI-ru where Langdon writes Nannar-ru. Lost lines: one `lost` unit each, as 05.
