# Review — kalpasutra-024

## Pass 1

Checked against packet.md, establish-log.md, known-forms.json, conventions.md, the pilot (001), drafts/kalpasutra-023
(units.json, review.md) and published 018, 019, 023. Jacobi's text and footnotes read on the scan (PDF pp. 94–96 at
zoom 3, every doubtful footnote at 6–10), with his footnote on Sthavirāvalī §1 (PDF p. 93) that the small figures in
this list refer back to. His Notes on the Sthavirāvalī (nn. 4–6, PDF p. 135) and the Kalpadruma passage in his note on
§148 read on the scan/OCR; glossary entries read on the scan (ahā/ahāvacca p. 133, āhijjaṃti p. 134, paloijjai p. 155,
vāyaṇā p. 165) and the rest (Ukkosiya, Jāīsara, vayara, Elāvacca, Vagghāvacca, Koḍiya, Kākaṃdaga, Chaluya, Vaira) in
the raw OCR. Every mora count in the verse notes redone by hand. No modern translation consulted. Edits made by script
(scratchpad review1/scripts/fix.py); every `t` unchanged (verified against a copy taken before editing).

### Changes (unit · field · severity · what was wrong · what was done)

1. 0 · n · **major** · "Vāyaṇā (vācanā …; Jacobi's glossary writes vacana)": invented. The glossary (p. 165) has
   **vāyaṇā vācanā 148, Th. 4, 5**. · "(vācanā, 'recitation, reading', as Jacobi's glossary gives it: …)".
2. 0 · n · minor · Jacobi fn 4.1 reported as "vāyaṇāte in A". The scan (zoom 10) reads "°āto A", i.e. vāyaṇāto. ·
   Corrected.
3. 0 · n · minor · the detailed reading given as "(§§5–6)"; it runs on beyond this part (unit 11 says so). · "(from §5 on)".
4. 1 · n · minor · Jacobi's note 1.7 reported as "E writes y only after ĭ and ā". The scan has "y only after ă, â in E"
   (short and long a), and p. 79 fn 5.12 repeats it as "a, â". · "after a and ā".
5. 1 · n · minor · "the nominative plural of an in-stem has the same ending -ī": not the regular plural (-iṇo, as
   duvālas'aṃgiṇo, cauddasapuvviṇo in 023). · Reworded: the lists keep the form in -ī with plural subjects, where the
   usual plural ends in -iṇo.
6. 1 · l, i · minor · "Tuṃgiyāyaṇa" where published 023 (`l` and `i`) has "Tuṅgiyāyana". · Aligned with 023 (see open
   decision). Unit 9's note "as with Tuṃgiyāyaṇa" changed to "as with Tuṅgiyāyana (part 023)".
7. 22 · n · minor · Jacobi's note 6 (scan, p. 119) is headed *Chulue Rohagutte tti*: the commentary's reading is
   Chulue, not Chalue, and its clan word is Kosie gotteṇaṃ. The draft presented the ṣaḍ-ulūka explanation as if of
   the printed Chalue. · "Chalue (the commentary in Jacobi's note reads Chulue) is explained there as ṣaḍ-ulūka".
8. 22 · n · minor · fn 6.10 ("see¹, °io A" = Kosia in E by his y-note, Kosio° in A) and fn 6.2 on gotteṇaṃ (-go° H,
   -gu° M) given only as "Kosio° in A". · Completed.
9. 23 · n · minor · footnotes: "Kosia- and -sagottehiṃto in A". The figure on Kosiya here is 1 (= "see 1⁷", E); fn 11
   is "see², sago° A". So Kosia is E's, and sagottehiṃto A's (with -go° H, -gu° M by "see²"). · Corrected.
10. 23 · n · minor · "Jacobi dates it 544 years after Mahāvīra": Jacobi only summarizes the commentary's legend
    "(544 A.V.)". · "dated, by Jacobi's summary, 544 years after Mahāvīra".
11. 14 · n · minor · the plural of respect attributed to the commentary "explaining such a plural": the commentary's
    pūjyatvāt (note 4) is said of the Susthita–Supratibuddha link, not of -ehiṃto here. · Reworded to say so.
12. 14 · n · minor · the gaṇa verse paraphrased as "two or more kulas"; the verse says doṇha kulāṇa, "two kulas …
    depending on one another". · Corrected, and the commentary's prose definition (ekavācanācāryayatisamudāyo gaṇaḥ)
    added in one clause.
13. 28 · n · minor · "Dasa do ya … is twelve, said so for the metre": false by count. da-sa-do-ya = 1+1+2+1 = 5 morae,
    du-vā-la-sa = 1+2+1+1 = 5; the quarter (12 morae) scans either way. · Metrical claim removed; a remark that the
    metre does not force it.
14. 4 · n · minor · not said that Jacobi prints koḍiya-kākaṃdagā with small initials (against his glossary's n. pr.),
    which bears on the names-or-epithets question the note discusses. · Added.
15. 7 · n · style · "(as I read his line)", first person in a reader's note. The printed footnote is "°iss°, E °īss° M"
    (comma misplaced). · "(the line is misprinted, with the comma before E, and the second vowel is hard to read)".
16. 9 · i · style · "The pupil of … Vajra … (was … Vajrasena …; and the pupils of … Vajrasena …,) were four elders":
    without the bracket the sentence reads "The pupil … were four elders". · Recast so it reads with and without the
    bracket: "Of the elder, the venerable Vajra, … (the pupil was …; of the elder, the venerable Vajrasena, …,) the
    pupils were four elders:".
17. 23 · i · style · "the Trairāśika branch", where `l` and every other branch in `i` keep the feminine (-ā/-ī). ·
    "Trairāśikā".

Counts: major 1 · minor 13 · style 3.

### Refused (considered and rejected)
- Drafter's flag, Jasabhaddāo (abl.) in the §4 chain (unit 1): scan confirms the ablative, with no footnote figure on
  it. Keeping the form, rendering it literally in `l` ("from-the-venerable-Yaśobhadra") and in the sense the chain
  needs in `i`, with the note, follows 023's handling of the slipped Sijjaṃbhava link. Kept.
- Missing there before ajja-Dinne (unit 6): scan confirms ("aṃtevāsī ajja-Dinne Goyama⁸-sagotte⁹"); note accurate. Kept.
- Bracketed Vajrasena link (unit 9): brackets and fn 16 "not in ACH" confirmed; fn 15 figure cut at the margin on
  Vairaseṇe, as the note says. The note does not say that by the edition's own rule words missing in A and C would
  stand in square brackets; it says the footnote "is more exact", which is fair. Kept.
- ther' in the §6 verse (unit 27): fn 6.17 "there Mss." confirmed; Jacobi splits Bha-|ddajase as stated. Mora counts:
  ther' aj-ja-Ro-ha-ṇe Bhad- = 2+2+1+2+1+2+2 = 12; -da-ja-se Me-he ga-ṇī ya Kā-miḍ-ḍhī = 18. With there (hiatus) the
  first quarter ends at Rohaṇe (12) and the second would be 20, two too many: the claim holds. Kept.
- Tīsabhadda (unit 17) and Rakkhiya (unit 27) as bare stems "for the metre": counted, both right (Tīsabhadde would
  give 19 in an 18-mora quarter; Rakkhie, 16 for 15). The other three gāthās also scan (12/18/12/15, last syllable
  anceps). Kept.
- bhagiṇīo Thūlabhaddassa (unit 20): both readings given, tradition attributed and hedged. Kept.
- koḍiya-kākaṃdagā (units 4, 5): the two views are the commentary's (note 4, checked on the scan); "called" in `i`
  leaves the question open. Kept (with change 14).
- Sanskrit reconstructions: Elāpatya, Vyāghrāpatya each called a reconstruction; Ukkosiya, Balissaha, Vomila, Veṇā,
  Reṇā, Soittiyā, Dāsīkhabbaḍiyā kept in Prakrit with the reason; Jāīsara as jātismara offered as possible only.
  Honest. Kept. Ṣaḍulūka in `l`/`i` (units 22–23) follows the commentary, and the note says the sound history is
  unclear; kept (keeping "Chalue" in `i` would also be defensible: left for pass 2 / owner).
- Kalpadruma claim (unit 0): Valabhī and Māthurī recensions each with a sthavirāvalī, all disagreements put down to
  the vācanā: confirmed in the note on §148. Kept.
- Other note claims checked and found right: paloijjai "pralokyate (procyate)"; āhijjaṃti "ākhyāyante"; ahāvacca
  under ahā = yathā (yathāpatya inferred, and said as an inference); Ukkosiya n. pr. Th. 4 beside ukkosiya utkṛṣṭa;
  Jāīsara (Jāissara) n. pr.; vayara (vaira) vajra; Vaira-śākhā named from Vairasvāmin (note 5); branches lost or
  renamed and readings spoilt by copyists (note 5); Koḍavāṇī/Kuṃḍadhārī (note 5); Trairāśika jīva/ajīva/nojīva and
  Vaiśeṣika (note 6); Sthūlabhadra held the twelve Aṅgas only in part (note 2, part 023).
- All other footnote reports (units 2–3, 5–6, 8, 10–13, 15–21, 24–28) checked against the scan and found right.
- Unit 10 `i` leaves the closing tti untranslated: it closes the list, `l` has "— thus", and the note explains it;
  English needs no word for it. Kept.
- Unit 13 Kāsava-gotteṇaṃ read of all four: hedged ("most simply read"), and unit 14 shows it covers Godāsa. Kept.

### Open decision (for QUESTIONS.md)
- conventions.md (023 entry) says "Tuṃgiyāyaṇa kept in Prakrit", but published 023 has "Tuṅgiyāyana" in `l`, `i` and
  the gloss. 024 now follows the published form; conventions.md should be corrected to "Tuṅgiyāyana", or the owner
  should choose the Prakrit spelling and 023 should be republished.
