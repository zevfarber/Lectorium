# Establish log — kalpasutra-030 (Jacobi p. 92, §51 to p. 93 head = PDF 108–109)

Extent: Sāmācārī §§46–51, 6 blocks (all p: true, no verse). §46 ("vāsā-vāsaṃ pajjosavie bhikkhū ya icchijjā …") opens
after 029's §45 (p. 92 line 12). The last closing number on p. 92 is (50.); §51 (the last fast) opens on p. 92's last
line and closes on p. 93 line 6, so it is taken whole (as 028/029). §52 ("vāsā-vāsaṃ p. bhikkhū ya icchijjā vatthaṃ vā …")
opens 031. Page heads "45—51" (p. 92) and "51—56" (p. 93) agree. "pages" = "92–93" (parts.json keeps 92).
Every line read from the page images at zoom 3 and 5, doubtful spots at 10. The OCR (source/raw) was not used.

## Tool
hooks.establish_packet split p['pages'] on "–" and failed for a one-page part ("92"); it now takes a = b
(establish packets for 001–029 unchanged: they all have ranges).

## Decisions
- Footnote figures dropped; Roman group numerals XVI (before §46) and XVII (after §51) dropped, as before.
- Dotted ọ → o: pāovagae (§51, printed pâọvagae).
- Italic jāva kept (§§46, 48). Italic taṃ c’eva (§§48, 51) and taṃ c’eva savvaṃ bhāṇiyavvaṃ (§§49, 50) kept as plain
  words: the manuscripts' "the same (as before)" — the drafter supplies from §46/§48 what they stand for.
- p. = pajjosaviyassa (§§48–51). The going-out group: §46 opens with the tail "gāhāvai-kulaṃ bh. v. p. v. n. v. p. v."
  (as 028 §31 etc.), then three times the full "gāhāvai-k. bh. v. p. v. n. v. p. v." The third has no punctuation
  after its last "v." before "se kim āhu" — kept as printed; hooks.ABBR must accept it.
- NEW figure: §51 "asaṇaṃ 4 āhārittae" — 4 with no vā (029 had "asaṇaṃ vā 4"). For the draft: hooks._four_foods must
  learn it (asaṇaṃ pāṇaṃ khāimaṃ sāimaṃ, or with vā — the note says which is spoken; check validate accepts it).
- Line-end hyphens joined: uva-|jjhāyaṃ, abbha-|ṇunnāe; vāsā-|vāsaṃ keeps its compound hyphen.
  Kept as compound hyphens: bhatta-|pāṇa, dhamma-|jāgariyaṃ. §51 "apacchima - māraṇ’ - aṃtiya": spaced hyphens printed,
  closed up as compound hyphens.
- kim āhu (§§46, 48): printed kim with plain m before the vowel, as 027 — kept.
- Kept as printed (likely misprints, for the drafter's notes): §48 "ābbhaṇunnāe" (circumflex on the a; §46 abbhaṇunnāe);
  §46 list "āyariyaṃ vā, uvajjhāyaṃ vā, theraṃ, pavattiṃ, gaṇiṃ, gaṇaharaṃ, gaṇāvaccheyayaṃ," (vā only after the first two);
  §48 "evaiyaṃ vā evaikhutto vā." full stop then "te ya se"; §51 "uccāraṃ vā pāsavaṇaṃ vā pariṭṭhāvittae," (no vā after
  the infinitive, unlike the others), "sajjhāyaṃ vā karittae", "dhamma-jāgariyaṃ vā jāgarittae".
- A stray dot before vigaiṃ (§48, "annayariṃ .vigaiṃ") is not a letter: ignored.

## Unsure
- §48 icchāmi: the m is worn and looks like ni at zoom 10; read icchāmi (as §46).
- §46 jāṇaṃti: a speck between paccavāyaṃ and jāṇaṃti, ignored.
- §51 paḍiyāikkhie: printed so (â), the i after ā clear; formation for the drafter (pratyākhyāta?).
