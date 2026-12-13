# The Dhammapada — conventions (Run 4, set up 2026-12-06)

Distilled from the pilot (`dhammapada-001.json`, the Namo line and the Yamakavagga, vv. 1–20). The pilot is the model of
shape, note density and register. First Pali text in Lectorium.

## Edition of record
V. Fausbøll, *Dhammapadam. Ex tribus codicibus Hauniensibus Palice edidit, Latine vertit…* (Copenhagen 1855) — public
domain (Fausbøll d. 1908). Scan: Google scan of the Oxford copy, archive.org `dhammapadampali00unkngoog`,
`source/fausboll1855.pdf`; text p. 1 = PDF p. 21 (each page: Pali verses on top, Latin below a rule).
Why 1855 and not the 1900 second edition (`source/fausboll1900.pdf`, also public domain): in 1900 Fausbøll rewrote
words to fit the metre (vijra, bhavati, thaviro, upanayihanti, bhāsatī …; his preface says so). The 1855 text is the
manuscripts' text, which is what Buddhists recite. The 1900 print is a cross-check for letters the 1855 scan blurs,
never a source of readings. Fausbøll's Latin translation and the commentary excerpts are not used for wording.
Lexical aids (public domain only): Childers, *Dictionary of the Pali Language* (1875); Rhys Davids & Stede, *PTS
Pali-English Dictionary* (1921–25); Fausbøll's own notes. No modern translation is opened.

## Text (the establish step)
- Fausbøll's letters into IAST: á í ú and â î û → ā ī ū; ṁ → ṃ; his tilde-n is ṅ before k kh g gh and ñ elsewhere;
  his underlined h (it only marks an h standing alone) → h; ṭ ḍ ṇ ḷ as printed.
- Kept: his spacing (Subhānupassīviharantaṃ as one word, as he prints it), hyphens (na-ppasahati), apostrophes for
  elided vowels (sammant’ idha, vantakasāv’ assa), punctuation, capitals; „ “ → “ ”.
- Dropped: verse numbers (into `sec`), page numbers, footnote marks, the Latin.
- One block per verse (`sec` = Fausbøll's verse number, the standard numbering, `v: true`); the vagga's closing line
  ("Yamakavaggo paṭhamo.") is a block of kind `colophon`. The Namo line (only in part 001) is kind `namo`.

## Display (the build does this)
Devanagari `t` converted letter for letter from the romanization (pali_lib.to_dev), as Pali is printed in India
(the Chaṭṭha Saṅgāyana style): hyphens closed up; a word ending in a consonant before the next word is joined to it
(dukkham anveti → दुक्खमन्वेति, sārañ ca → सारञ्च, katan” ti → कतन्ति); an elision mark joins (sammant’ idha → सम्मन्तिध).
`tr` is the romanization; each word (or joined group) carries one gloss per member. Open question for Zev: Roman
letters on top instead (most readers of Pali read it in Roman); same question as the Kalpasūtra.

## Translation
- One verse = one unit; `l` and `i` keep the verse's line count (one line per printed line).
- `l`: structurally transparent, hyphens for glued concepts sparingly ("mind-made", "evil-doer"). `i`: plain,
  dignified English — this is scripture recited for two thousand years; never preachy, never childish.
- Notes lead with what the reader needs to read these words: case endings (-ā nom. pl., -ena instr., -aṃ acc., -ssa
  gen./dat., -e/-mhi loc.), the aorist, the absolutive (-tvā, -ya), sandhi at word joins, ti closing a quotation —
  full the first few times in the work, then a nudge. Buddhist terms (dhamma, Māra, kamma, the three roots, nibbāna)
  explained once per part at first use. Pairs and refrains: say what changes. Where a word's meaning rests only on
  the commentary or is disputed (yamāmase, medhagā, dhammā in v. 1), say so plainly.
- House renderings so far (pilot): Māra "Māra"; dhammā (v. 1) "states"; dhamma (teaching) "the teaching"/"dhamma";
  vera "enmity"; kāsāva "the ochre robe"; sāra / asāra "heartwood / hollow"; duggati / sugati "a state of woe /
  a happy state"; samaṇa "renunciant"; arahant "the Worthy One"; bhagavant "the Blessed One"; pamāda / appamāda
  "heedlessness / heedfulness"; (002) amata "the deathless"; pada (v. 21) "footing" (l) / "ground" (i); jhāyin "one who meditates"; yogakkhema "safety from the yoke"; dhīra "the steadfast"; paṇḍita, medhāvin "the wise"; bhikkhu "monk"; saññojana "fetter"; ogha "flood"; dīpa (v. 25) "island"; uṭṭhāna "exertion"; sati "mindfulness"; gocara "pasture"; maghavā "Maghavā"; sahaṃ (v. 31) "overpowering" (the printed word; the commentary's "burning" in the note). (003) citta "mind"; ceto "heart"; saddhamma "the true teaching"; māradheyya "Māra's realm"; mārabandhana "the bond of Māra"; pasāda (v. 38) "confidence" (l) / "trust" (i); puñña / pāpa "merit / evil"; paññā "wisdom"; usukāra "arrow-maker"; naṅgarūpamaṃ (v. 40) read as nagar-ūpamaṃ "like a citadel" (the 1855 print noted). (004) sekha "the learner"; sīla "virtue", sīlavant "the virtuous"; sappurisa "the good man", santo (sataṃ) "the good"; puthujjana "ordinary folk"; sāvaka "disciple"; sammāsambuddha "the Fully Awakened One"; muni "the sage"; maccurājā "the king of death"; antaka "the Ender"; dhammapada (vv. 44–45) "the word of the teaching" (disputed, noted); papupphaka "flower-tipped shafts" (uncertain, noted); tagara, vassikī kept in Pali; mallikā "jasmine"; uppala "water-lily"; paduma "lotus"; appamatta (v. 56) "of small measure". (005) bāla "the fool"; dummedha "witless" (l) / "without understanding" (i); viññū "the discerning one"; saṃsāra "the round of rebirth" ("wandering-on" in l); kamma "deed" (kamma explained in the note); vipāka "ripening"; nibbāna kept in Pali; viveka "seclusion"; sakkāra "honour"; yojana "league"; gihī / pabbajitā "householders / those gone forth"; māna "pride"; icchā "desire"; buddha "the Buddha"; kusa kept in Pali. (006) bhajati "keep company with"; asant (asataṃ) "the bad"; asabbha "the unseemly" (l) / "what is base" (i); mitta "friend"; kalyāṇa (of friends) "good"; ariya "noble"; nettika "channel-maker"; tacchaka "carpenter"; rahada "lake"; kāma "sense-pleasure(s)"; adhamma "unrighteousness" (l) / "unrighteous means" (i); dhammika "righteous"; paññavant "possessed of wisdom" (kept apart from paṇḍita/medhāvin); pāra / tīra "the far shore / the bank"; maccudheyya "the realm of death"; kaṇha / sukka dhamma "the dark / the bright (state)"; oka / anoka "home / homelessness"; akiñcana "owning nothing"; kilesa "defilement"; sambodhi-aṅga "factors of (full) awakening"; āsava "taint", khīṇāsava "with taints destroyed"; parinibbuta "fully quenched"; upādāna "clinging" (anupādāya "not clinging"); dhammapīti (v. 79) "one who rejoices in the teaching" (the commentary's "drinks" noted, unchecked). (007) tādin "such a one"; haṃsa "swan" (the wild goose, noted); gantha "tie"; pariḷāha "fever"; vimokha "liberation" (suññato animitto ca vimokho "the liberation that is empty and signless"); indriya "senses" (the faculties noted); deva "the gods"; santa "calm" (kept apart from sant "good"); aññā "right knowledge"; vītarāga "free of passion"; jana "people"; arañña "forest"; indakhīla "Indra's post" (l) / "the post at the city gate" (i); pada (v. 93) "footprint" (l) / "track" (i); gati (v. 92) "the going" (l) / "way" (i); v. 97 riddle: surface sense in l, intended sense in i, both in the note. (008) attha / anattha "profit / profitless" (l) / "that profits / that profit nothing" (i); gāthā "verse"; saṅgāma "battle"; saṅgāmajuttama "the highest of victors in battle" (division uncertain, noted); brahmā "Brahmā"; gandhabba kept in Pali; jantu "creature" (l) / "being" (i); bhāvitatta "self-developed" (l) / "one who has cultivated himself" (i); pūjanā "honouring" / "honour"; yiṭṭha / huta "sacrificed / offered" (l) / "sacrifice / offering" (i); abhivādana "salutation" (l) / "reverent greeting" (i); ujjugata "the straight-gone" (l) / "the upright" (i); vaddhāpacāyin "elder-honouring"; udayavyaya "rise-and-fall" (l) / "the rising and passing away" (i); dussīla / duppañña "without virtue / without wisdom" (i); asamāhita "uncomposed"; kusīta / hīnavīriya "idle / slack in effort"; jeyya (v. 103) read as optative (gerundive noted). (009) bhadra "good", bhadro "the-good-one" (l) / "the good man" (i); chandaṃ karoti "make a wish" (l) / "set one's heart on" (i); uccaya "heaping up"; sugatin "the well-faring" (l) / "those who fare well" (i); niraya "hell"; sagga "heaven"; pāpakammin "the evil-doers" (l) / "evildoers" (i); vivara "cleft"; jagatippadesa "earth-spot" (l) / "spot on earth" (i) (division noted); vāṇija "merchant"; visa "poison"; vaṇa "wound"; gabbha "womb"; anaṅgaṇa "blemishless" (l) / "without blemish" (i); bhayaṃ maggaṃ (v. 123) "a road of fear" (l) / "a road of danger" (i), construction uncertain (noted); hi in l "indeed". (010) daṇḍa "the rod" (the herdsman's "staff" in v. 135 i); paṭidaṇḍa "counter-rods" (l) / "the rod comes back" (i); sārambha "contention"; kaṃso upahato "a cracked bronze" (i; struck/damaged noted); pāvaka "the purifier" (fire); ṭhāna (v. 137) "state"; upassagga "trouble"; abbhakkhāna "accusation"; pabhaṃguṇa "breaking-up" (l) / "ruin" (i), uncertain; brāhmaṇa "brahmin"; brahmacārin "holy-life-living" (l) / "living the holy life" (i); santo (v. 142) santa "calm"; danta "tamed"; niyata "restrained"; alaṃkata "adorned"; hiri "shame", hirīnisedha "held back by shame" (i); saṃvegin "stirred" (l) / "stirred to urgency" (i); ātāpin "ardent"; saddhā "faith"; viriya "energy"; samādhi "concentration"; dhammavinicchaya "discernment of the teaching"; vijjācaraṇa "knowledge and conduct"; patissata "mindful"; subbata "the well-vowed" (l) / "those true to their vows" (i); macca "a mortal"; avitiṇṇakaṃkha "who has not passed beyond doubt"; appabodhati (v. 143) "wards off" (three divisions noted, none certain). Add new ones here when a part sets one.
- Famous verses (5, 1–2, 183, 277–279…): rebuild every line from the grammar; never reach for a remembered English
  rendering.

## Glossary
Per form (`source/forms.json`, core lowercased): `[{"lemma": "<Pali dictionary form (Skt …)>", "gloss": "<meaning (grammar)>"}]`,
one entry per compound member or joined word, in order. General to the form, never pinned to one line. A known form
whose gloss does not cover this part's use is broadened ("__broaden__").

## Audio
None yet: no Pali voice chosen (open for Zev). The obvious first sample is the Sanskrit solution (the Kannada voice
reading the text in Kannada letters, as the Gita); pronunciation convention: the letters' Sanskrit values, as Pali is
read in the scholarly tradition. The run never builds audio.
