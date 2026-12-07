# Review — kalpasutra-006 (Jinacaritra §§31–36)

## Pass 1

Checked all 54 units against the established text (source/established/kalpasutra-006.json), the pilot 001 (§§2–4,
the same verse), the published 002–005, conventions.md, and Jacobi 1879 read from the Wellcome scan: text and
footnotes pp. 41–44, notes pp. 104–105, every glossary entry the notes cite (pp. 129–173), and the Additions and
Corrections (PDF pp. 190–191, 0-based index; printed page = PDF index − 15). Edits made by script (str.replace with
single-occurrence asserts); `t` untouched. After editing: JSON valid, only fields t/l/i/n, the 54 units tile the 7
blocks exactly with no unit crossing a block, verse unit keeps one `l` line per `t` line.

Totals: 2 major, 8 minor, 6 style.

### Changes (unit · field · severity · what was wrong · what was done)

1. 7 · l, i, n · major · Commentary misreported. Jacobi's note on §32 (p. 104) reads: "vicitram āścaryakṛt,
   ullocasya vitānasya, citritaṃ …, talam adhobhāgo": tala is the under side *of the canopy*, painted and wondrous;
   only the variant text with *cilliya* ("shining") takes canopy above and a shining floor below. The draft said
   the commentary takes tala as "the floor below" and "either way, an adorned ceiling stands over an adorned
   floor", and l/i rendered "variegated-canopy painted-floor" / "a canopy of many colours above and a painted floor
   beneath" (also anticipating bhūmi-bhāga, the floor, which follows). Now l "wondrous-canopy-painted-underside", i
   "its canopy wondrously painted on the underside"; the note gives both of the commentary's explanations and says
   the sense of tala is uncertain.
2. 19 · n · major · Commentary reading reversed. Note on §33 (p. 104): the commentary's text is *cauddaṃtaṃ*
   ("caturdantamusalam"); "kvacit taoyacauddaṃtaṃ iti pāṭhaḥ", explained as tataujas (not tataḥ, which would
   repeat tae ṇaṃ). The draft said the commentary "also knows a text with cauddaṃta alone". Rewritten; added
   Jacobi's fn. 33.2 (taoya not in H, M; in B's margin by a second hand) and the glossary's ta’oya = tataujas.
3. 1 · n · minor · Glossary (p. 138) gives ohīramāṇā = nidrātī (fem. participle), not the verb nidrāti "sleeps".
   Corrected.
4. 2 · n · minor · haḍe called an accusative plural but equated with Skt hṛtāḥ (nom.). → hṛtān.
5. 5 · n · minor · "Every word from here to gaṃdha-vaṭṭi-bhūe is a locative singular": abbhiṃtarao and bāhirao are
   adverbs (as unit 6 itself says). Excepted them.
6. 14 · n · minor · Glossary (p. 133) gives āīṇaga = ājina(ka), not ajinaka. Corrected ("of skin").
7. 14 · n · minor · Note p. 104: "S. reads tulla (= tulya); tūla iti pāṭhe tu tūlam arkatūlam": the commentary's
   own text is tulla, and arka-floss is its gloss on the other reading. The draft had it the other way round.
   Rewritten; added fn. 32.30 (tulla C).
8. 20 · n · minor · "The commentary also allows ūsiya to be read as a separate epithet": the commentary's text has
   ūsiyaṃ as a separate word and notes that in the reading without ending it is compounded with galia etc.
   Reworded to say exactly that.
9. 42 · n · minor · "Jacobi's corrections ask for the long ā, as given here": the Additions (p. 43 l. 28) read "for
   camikara read câmikara", while the Wellcome copy already prints câmîkara (verified at zoom 6). Now states both.
10. 47 · n · minor · The commentary's variant is *ātiya-pattiya* (âtiya, p. 105, explained ā-trika-prāptika), not
    "āiya-pattiya"; and the glossary's alternative (p. 154, s.v. pattiya: "āiapattiya° ācita-pattrika …, pattrika =
    marakata-pattra") had been garbled as "‘or ācita’, heaped". Both corrected.
11. 11 · n · style · Glossary form is "sāliṅgana-vartaka" (p. 169), not "sa-āliṅgana-vartaka". Given exactly, with
    the analysis in brackets.
12. 14 · n · style · Jacobi's note has rūta (long ū), not "ruta". Corrected.
13. 29 · n · style · "like the १०० in an earlier part": made precise (§19, part 004, where the published note sits).
14. 31 · l · style · l "polished-…" while the note explains parikammiya as "worked, prepared" and i "well-tended".
    l → "worked-choice-lotus-soft".
15. 47 · i · style · "bright with a lovely network of light": "of light" not in the text (subhaga-jāl’-ujjala).
    → "bright with their lovely network".
16. 53 · n · style · The note's reading of ’ in ga’iṃda as a hiatus mark is supported by Jacobi's glossary (p. 141),
    which prints "ga’iṃda gajendra 36". Added.

### Verified and kept (selection)

- Cross-references: §3 (jaṃ rayaṇiṃ clause, Devānandā's dreams, ohīramāṇī once), §4 (the verse; vimāṇa/bhavaṇa
  explained in 001), §2 and §30 (puvva-rattāvaratta-kāla-samayaṃsi), §28 (transfer carried out), §25
  (tīya-paccuppanna-m-aṇāgayāṇam), 004 §19 (the १०० grantha figure): all checked against the published parts.
- Additions and Corrections: payarāireya → payarāirega (p. 43 l. 4), tanuya → taṇuya (l. 30), lambhaṃta →
  laṃbaṃta (p. 44 l. 7) — all correctly reported in units 24, 43, 51.
- Glossary claims verified on the scan: haḍa hṛta; dūmiya (dhavalita); ulloya ulloka; uvayāra upakāra/upacāra;
  kuṃdurukka, turukka id.; gaṃdhavaṭṭi gandhavarti; uddāla avadalana; vivvoyaṇa (bb) see note; oyaviya parikarmita;
  būra (pūra) bādara; daga-raya udaka-rajas; dāṇa dāna (mada); picchai pra+īkṣ; kayaṃbiya kadambita (alaṃkṛta);
  uvahāra upahāra (vistāraṇa); pillaṇā preraṇa; sohaṃta śobhamāna; laṭṭha laṣṭa; tuppa tupya (mrakṣita); daṃta
  dānta; pauṭṭha prakoṣṭha; patta (prasārita); visada/°ya viśada; āḍova āṭopa; aivayaṃta atipatat (ativrajat);
  uccāgaya uccāgata or uccāgaja; raiya racita or rañjita; kuruviṃdāvatta (bhūṣaṇaviśeṣa); laḍaha laṭabha; māiya
  meya; °uvaṃgī fem.; jalajaliṃta jājvalyamāna; urattha uraḥ-stha; kuḍuṃbiya kauṭumbika; pakkhaya pakṣaka
  (tālavṛnta); taḍi taḍit; daha hrada.
- Notes verified: commentary on gaṃdhavaṭṭi, sāliṃgaṇa-vaṭṭi, vivvoyaṇa, uddāla, the five-coloured floor with
  svastikas; maghamaghaṃta (Panjabi/Hindi); elephant-first "general rule" and Ms. A / Āvaśyaka; the hump (§34);
  the crucible eyes and Jacobi's remark on compound order (§35); the tail (S. kuṇḍalīkṛta, Kalpadruma); uvayamāṇa
  (commentators avapatat, Jacobi *uvavayamāṇa); toes-upward rule with Mallinātha; ujjuya … laḍaha glosses; dīnāra
  betraying late composition; āṇaṇa-kuḍuṃbia. Footnotes: §31 n. 13 (not in C), §32 n. 26 (āï EM), n. 28 (pūra A).

### Considered and refused

- Unit 2 Tisalāe khattiyāṇīe as agent ("by Triśalā") rather than genitive: the -āe form allows both; with haḍe the
  agent reading is natural and the note states the grammar correctly. Kept.
- Unit 33 āvattāyaṃta (āvartāyamāna): Jacobi's glossary gives āvartamāna, but the note does not attribute its
  etymon to Jacobi and the denominative is the closer equation. Kept.
- Unit 53 ga’iṃdoru: whether the member is uru "broad" or ūru cannot be settled from the glossary (ūru is listed for
  36, but §36 also has pīvaroruṃ); "broad" is the sense the compound needs. Kept.
- Unit 48 "the dīṇāra is the Roman denarius": not in Jacobi's note, but a standard lexical fact, not attributed to
  him. Kept.
- Unit 39 punna-caṃda-vayaṇā taken as Triśalā's (nom. fem.): hedged in the note; kept.
- Unit 25 the speck over sohaṃta: establish-log decision; reported neutrally. Kept.
- Unit 2 Jacobi's fn. 31.11 (haḍhe A; CE add me): not needed for reading; not added.
- l/i coverage, house renderings (namo/Blessed One/kṣatriya woman/brahmin woman, taṃ jahā "namely", ṇaṃ in l,
  "grand" for orāla in l, "splendid" in i as 001), and the Digambara sentence (unit 16): consistent with 001–005.

### For the coordinator (not changed: `t` is the established text)

- The Additions and Corrections emend three printed readings in this part — payarāireya → payarāirega (§34),
  tanuya → taṇuya (§36), lambhaṃta → laṃbaṃta (§36) — not adopted in `t`; the notes report them. If the establish
  step adopts them, units 24, 43, 51 (t and n) and the gloss keys must change together.
- The same list has "p. 42 l. 30 ûsiya" (a diacritic correction only; §33 ūsiya as established) and "p. 43 l. 28
  camikara → câmikara" (the Wellcome copy already prints câmîkara; `t` keeps cāmīkara).
