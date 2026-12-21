## Pass 1

Reviewer pass 1 (adversarial). Checks run: `t` against the packet blocks by script (15/15 exact); l/i line counts
against `t` (all match, before and after edits); every grammatical label; Pali → l word by word; l ↔ i; stock English;
house renderings (conventions.md and grep of dhammapada-001…021); notes and about. Edits made by Python
(json load/dump, ensure_ascii=False, indent=1); `t` untouched.

### Changes

- about · about · style · "keeps it [hell] in view throughout" overstates: vv. 312–314 do not mention hell, and
  vv. 316–319 speak of duggati/sugati, not niraya. · Now "comes back to it again and again".
- v. 306 · n · minor · niraya etymology given as fact ("the place without (nir-) going-forward (aya)"); "going-forward"
  is not a sense of aya, and the derivation is disputed. · Now nir- 'out, away' + aya 'going', with the commentary's
  aya = 'good fortune' ('the place without happiness') reported and the derivation marked not certain.
- v. 306 · n · minor · Lemma cited as "na karomī ti" (not the printed form) and analysed as "+ ti … (i + i → ī)", which
  mixes the two analyses. · Now "na karomīti cāha: karomi + iti closing the quotation (i + i → ī)".
- v. 307 · l, i, n · minor · Line 1 was made a separate clause with a supplied "[are]", leaving te in line 2 to take up
  only pāpā; i ("Many who wear the ochre robe … are of evil nature, unrestrained; / the evil, by their evil deeds, are
  reborn in hell") also ran close to a familiar rendering. The 1855 comma after asaññatā and the resumptive te favour one
  sentence with the whole of line 1 + pāpā as subject. · l: "Ochre-robe-necked many, evil-natured, unrestrained, /
  the-evil-ones, by-evil deeds, to-hell they are-reborn."; i: "Many who wear the ochre robe about their necks, of evil
  nature and unrestrained, / evil men, are reborn in hell through their evil deeds."; note states the construal and
  reports the drafter's ("supply 'are' … start afresh with pāpā") as the alternative.
- v. 308 · i · style · "Better to swallow a ball of iron, red-hot …" — "swallow" and "red-hot" are stock, and "swallow"
  is not bhutto. · Rebuilt: "Better a ball of iron eaten, burning hot, like a flame of fire,".
- v. 308 · n · minor · "which an unworthy monk eats as a debt" stated as the verse's sense; it is a later commentarial
  notion. · Now "eaten by one who has not earned it (the later commentaries call such eating 'eating as a debt')".
- v. 309 · i · style · "Four things befall the heedless man" — stock phrasing, and inverts āpajjati (the man is the
  subject, "falls into, incurs"). · Now "Four things the heedless man incurs". (Note: trivial wording "here 'things' in
  i" → "'things' in i".)
- v. 310 · n · minor · The one-to-one matching of v. 310's items to v. 309's (gati pāpikā = hell, rati thokikā = the bed
  without ease, the king's punishment = blame) was stated as fact; the verse does not say so. · Marked as a reading
  ("it seems", "perhaps"; "the matching is a reading, not stated"); "the last ones" corrected to "the last three".
- v. 311 · n · minor · duggahīto: "dd → gg before g" is wrong (there is no dd; du- + gahīta doubles the g). · Now "the g
  doubled after du-".
- v. 311 · i · minor · "drags one down to hell": "down" is added; upakaḍḍhati is "drags towards" (the note itself says so).
  · Now "drags one towards hell".
- v. 312 · n · minor · saṃkassara's etymology (saṅkā + sarati) attributed to "the dictionaries"; it is the commentary's
  explanation, which the dictionaries follow — a commentary-only sense must be said to be so. · Reattributed.
- v. 312 · n · minor · mahapphalaṃ: "short a as printed" implies an irregular print; mahapphala is the regular compound
  form. · Now "the regular compound form, the a of mahā shortened and the ph doubled after it".
- v. 313 · i · minor · "only scatters more dust": "only" adds force not in the Pali (bhiyyo "more"). · Now "for a wanderer
  who is slack scatters all the more dust" (bhiyyo "the more").
- v. 313 · n · minor · rajaṃ "the dust of the passions" given as the verse's sense; it is the commentary's. · Now
  "raja, 'dust' (the commentary: the dust of passion and the other defilements)".
- v. 314 · i · style · "An evil deed is better left undone; afterwards the evil deed torments; / and a good deed is better
  done, for having done it …" ran close to a familiar rendering; "for" also adds a causal link the relative yaṃ does not
  carry. · Rebuilt from the grammar: "Better the ill deed left undone: afterwards the ill deed burns; / and better the good
  deed done, which, once done, one does not regret." ("which, once done, one … regret" as v. 67 in part 005; "burns"
  keeps tapati and the note's link to tatto, v. 308.) Note says i keeps "burns".
- v. 315 · n · minor · "guttaṃ (pp of gopeti)": gutta is the pp of the root gup-; gopeti is its causative. · Corrected.
- v. 316 · n · minor · The 1855 construal (alajjitā, lajjitā as ablatives of pp's meaning "what is (not) shameful") was
  given without an uncertainty mark; the pp in a gerundive sense is strained. Also "lajjati takes the thing … in the
  ablative or locative" asserted a construction I cannot confirm from Childers/PTS. · Marked uncertain; case described as
  the ablative of cause; commentary's alajjitabbe noted as what both construals mean.
- v. 317 · i · style · "nothing to fear where there is fear" — bhaye is "in what is to be feared", not "where fear is
  felt". · Now "… and nothing to fear where there is cause for fear,".

### Considered and refused

- All `t` — verified exact by script against the packet; no finding.
- Line counts — all l and i match t; no finding.
- v. 306 i "‘I did not do it’" for present karomi — refused: the note says the denial is in the present and that i gives
  the plain sense; acceptable idiom.
- v. 306 i "and so does one who …" for yo vāpi — refused: renders the implied "or (he) also (goes)"; adds nothing.
- v. 306/314 ‘single’ quotation marks in l/i where t has none — refused: parts 014 and 016 do the same; double marks are
  used where t prints them.
- v. 307 pāpadhammā "evil-natured" against the house "evil states" (v. 248) — refused: of persons here; the note
  explains, and v. 248's house entry itself records two construals.
- v. 307 "men who wear the robe … and nothing more" — refused: it is the force of the epithet, not a commentarial claim.
- v. 310 daṇḍa "punishment" in l against house "the rod" — refused: daṇḍaṃ paṇeti is the idiom for imposing a penalty;
  the note gives the house word and why it departs.
- v. 310 gati "evil destination" in i against house (v. 92) "way" — refused: here it is the destination after death; the
  note explains.
- v. 310 bhītāya labelled "(gen./instr.)" — refused: -āya covers both; "with" in l/i is a fair choice.
- v. 312 saṭhila = sithila "the word is the same" — refused: saṭhila is recorded as a variant of sithila; the note cites
  the 1900 note and v. 346.
- v. 313 Kayirañ ce analysis — refused: already marked uncertain; I considered kayirā ce with an inserted nasal but cannot
  confirm it from the allowed aids.
- v. 315 Naṅgaraṃ read nagaraṃ — refused: house practice (vv. 40, 150).
- v. 316 i ("Those who are ashamed of what is not shameful, and not ashamed of what is shameful") sounds familiar —
  refused: the grammar leaves no materially different English shape; rebuilding would only be change for its own sake.
- v. 318 comma at end "probably a printer's slip" — refused: marked "probably"; l keeps the comma, i ends the sentence.
- v. 319 i "But beings …" — refused: an adversative supplied in i to mark the turned refrain; light, and the note says the
  refrain turns.
- v. 319 suggatiṃ gg explanation — refused: marked "probably".
- Colophon — no finding (form matches 018/021 pattern).

## Pass 2

Reviewer pass 2 (adversarial). Checked every gloss.json entry (90 forms) against the text, units.json and Childers/PTS
as remembered; keys against novel-forms.json (90/90, same order, none missing or extra); each known form's gloss against
its use here; units.json re-read (l word for word, l ↔ i, stock English, house renderings, uncertainty marks). Edits by
Python (json load/dump, ensure_ascii=False, indent=1); `t` untouched (checked by script against the pass-1 file); line
counts of l and i still match t; both files parse.

### Changes — gloss.json

- avajje, avajjadassino, avajjañ ca, avajjato · lemma · major · "avajja (Skt avadya)" with the sense "blameless": Skt
  avadya means "blameworthy" (it answers the other Pali avajja, "blamable"); here avajja is a- + vajja, "faultless". ·
  Now "avajja (a- + vajja)", no Skt (unsure of the cognate, so none given).
- alajjitā, lajjitā · gloss · major · labelled "nom. pl.", against units.json, which construes them (1855 spacing) as
  ablatives sg. "at what is (not) shameful". · Now pp. of lajjati, "(as a noun) what is shameful", 1855 construed abl.
  sg. neut. -ā, uncertain, 1900 alajjitāye / lajjitāye noted.
- gopetha · gloss · major · "caus. of gopati" (no such Pali verb) and "2nd pl. imper./opt." (the optative would be
  gopeyyātha). · Now "from the root gup-; 2nd pl. imper.: guard!".
- hattham evānukantati · eva · gloss · major · "a + e run together": the join is eva + anu-, a + a → ā. · Corrected.
- dupparāmaṭṭhaṃ · du- · gloss · major · "doubled p before the vowel-initial pa-": pa- is not vowel-initial. · Now
  "doubles the consonant after it: dup-parāmaṭṭha".
- abhayadassino · gloss · major · "-ino, i shortened for the metre": -ino is the regular nom. pl. of -in stems. · Metre
  claim removed; "seeing no danger" → "seeing no fear, seeing nothing to fear" (units: "not-fear-seeing").
- tatīyaṃ, catutthaṃ · gloss · minor · "acc. sg. masc./neut." misses the feminine, and tatīyaṃ here goes with fem.
  nindaṃ. · Now "acc. sg. masc./fem.; nom./acc. sg. neut."; tatīyaṃ also notes the long ī printed for the metre.
- bhayadassīno · gloss · minor · "-īno" given as the ending; units treat the long ī as probably a type fault. · Now
  "-ino; printed -īno, probably a type fault"; "seeing danger" → "seeing fear".
- pāpikā · lemma/gloss · minor · lemma given as the inflected feminine "pāpikā". · Now "pāpaka (Skt pāpaka)", gloss
  "(nom. sg. fem., pāpikā)".
- bhītāya · lemma/gloss · minor · lemma "bhītā (Skt bhītā)" (inflected form); gloss "gen. sg. fem.: of the frightened
  woman" disagrees with units ("with-the-frightened-woman", gen./instr.). · Now "bhīta (Skt bhīta)", "fem. -āya:
  gen./instr. sg., 'of, with a frightened woman'".
- thokikā · lemma · minor · lemma given as the feminine "thokikā"; Skt stoka is the cognate of thoka, not of the
  derivative. · Now "thokika (from thoka, Skt stoka)", gloss "(nom. sg. fem., -ā)".
- duggahīto, dukkataṃ · du- · gloss · minor · "dus- → dug- before g", "doubled k before k" (Sanskrit-style or garbled
  sandhi). · Now "doubles the consonant after it: dug-gahīta / duk-kata".
- nirayan te · te · lemma · minor · "Skt te" (an inflected form). · Now "Skt tad", as the house writes ta / so.
- paradārūpasevī · upasevin · lemma · minor · "Skt sevin" for upasevin. · Now "Skt upasevin".
- paribbājo · lemma · minor · Skt parivrājaka (= paribbājaka) for paribbāja. · Now "Skt parivrāja" (as units note).
- upaccagā · lemma · minor · "upa + ati + agā, from upacceti": agā is the aorist of gacchati (gā), not of eti. · Now
  "aor. of upa + ati + gacchati", agreeing with the units note.
- samappitā · gloss · minor · "caus. of appati" — not confirmable; dropped. · Now "pp. of samappeti".
- vajjamatino · matin · lemma · minor · "Skt matin" not confirmable as a word. · Now "matin (from mati)".
- kayirañ ce · gloss · minor · stated opt. "kayirā", against units (a form kayiraṃ before c, short optative or
  gerundive, uncertain). · Now agrees with units, uncertainty kept.
- kayirath’ enaṃ · gloss · minor · "ā shortened before the elided vowel" misplaces the change (the ā before th is printed
  short; the final a is elided). · Reworded.
- saṃkassaraṃ · gloss · minor · "foul" not supported; the commentary's derivation, on which the l rendering rests, not
  given. · "foul" dropped; "'recalled with misgiving' (the commentary's saṅkā + sarati)" added, derivation uncertain kept.
- upakaḍḍhati · gloss · minor · "draws down" (pass 1 removed "down" from i for the same reason). · Now "drags, pulls,
  draws towards".
- ṭhānāni · gloss · minor · "(here) a thing that befalls" pins the gloss to v. 309. · Removed.
- upapajjare, lajjare · gloss · minor · "-are for -anti" (the ending is -re, an old middle). · Now "old middle ending
  -re = upapajjanti / lajjanti", as the units note.
- bhutto · gloss · style · "swallowed" (pass 1 removed it from i). · Now "eaten, enjoyed".
- karomīti · iti · gloss · style · "closes a quotation: 'thus', '…' " (stray quote marks, trailing space). · Now "thus
  (closes a quotation)".
- cāha · āha · gloss · style · "3rd sg. of the defective perfect-type verb". · Now "says, said (3rd sg.; an old perfect,
  used as a present)", as the units note.
- nihīnakammā, kāsāvakaṇṭhā · gloss · style · "nom. pl. masc. as last member" of a neuter/masc. noun left unexplained. ·
  Now "the compound used as an adjective".
- saṭhilaṃ, saṭhilo · lemma · style · added "= sithila" before Skt śithila.
- kayirath’ enaṃ, daḷham enaṃ · ena · gloss · style · "him, her, it" with a masc./neut. label. · "her" dropped.
- santarabāhiraṃ · antara · gloss · style · grammar label missing. · "(stem form in compound)" added.
- dvāvīsatimo · lemma/gloss · style · lemma format differed from 018–021 colophons. · Now "dvāvīsatima (dvāvīsati, Skt
  dvāviṃśati, + ordinal -ma)", members in the gloss.
- __broaden__ · minor · the glosser added none. Added: yañ ce — "after seyyo, 'than if' (completing a comparison)"
  (v. 308; the known gloss has only the relative); mā — "also with an augmented aorist (mā upaccagā)" (the known gloss
  speaks only of an aorist without the augment).

### Changes — units.json

- v. 310 · n · minor · "pāpika, 'evil' (fem. -ā …)": there is no stem pāpika; the word is the feminine of pāpaka. · Now
  "pāpikā, 'evil' (fem. of pāpaka, with gati)".
- v. 313 · n · minor · the printed kayirath’ has a short a before th, which the note did not mention while analysing it
  as kayirātha. · Added "printed with a short a before th".
- v. 314 · n · style · double parenthesis "(kept as 'burns' in i) (tapati, as tatto …)". · Merged.
- v. 316 · n · style · the commentary's alajjitabbe was glossed twice in successive sentences. · Second mention trimmed
  to "after that gloss".

### Considered and refused

- Known form "te" carries "ta / so (Skt te)" in known-forms.json — outside this part's gloss.json; fixed only in the new
  entry nirayan te. Flag for the forms file.
- Part 006 gloss.json / source/forms.json give "vajja (Skt avadya)"; whether vajja "fault" answers Skt varjya or avadya
  I cannot settle from the allowed aids, so no Skt was added to vajja here; flag for a later check.
- hattham evānukantati · anukantati "Skt kṛntati" — kept: it names the cognate of the simple verb kantati; Skt
  anukṛntati not confirmable.
- upaccagā · no Skt added (upātyagāt is a regular formation but I cannot confirm it is attested).
- tatto "heated, red-hot" — kept: a general gloss of the pp; i's "burning hot" is a rendering, not a contradiction.
- v. 311 i "cuts the very hand" close to familiar wording — refused: eva "the very" fixes the shape.
- v. 315 i "do not let the moment slip by" — refused: rebuilt from mā upaccagā; no materially different shape.
- v. 313 Kayirañ ce as kayirā ce with an inserted nasal — not added (as pass 1): not confirmable from the allowed aids;
  the note already marks the form uncertain.
- v. 310 daṇḍa, gati house departures; v. 316 construal; v. 317 bhayadassīno; v. 318 final comma; v. 319 suggatiṃ —
  all checked, uncertainty marks present; no change.
- conventions.md house list — this part's new renderings (niraya "hell" exists; sāmañña, saṃkassara, paribbāja,
  khaṇa, vajja/avajja, samādāna, lajjati) not added by a reviewer; left to the orchestrator.
