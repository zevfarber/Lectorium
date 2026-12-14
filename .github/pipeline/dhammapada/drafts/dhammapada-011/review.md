## Pass 1

`t` was checked against packet.md for all 12 units and was not changed. `l` and `i` have the same line count as `t` in every unit. All edits were made by script (json load/dump). gloss.json was not touched.

### Changes

- v. 154 · n · major · The note stated as fact that visaṃkhāra is "the unconditioned state the teaching calls nibbāna". The word is rare, and the verse does not name nibbāna. · Hedged: "usually understood as nibbāna … but the verse itself does not name it". Added a short first-use explanation of nibbāna for this part, as the conventions ask.
- v. 154 · n · major · The note said "the builder is craving" as a flat fact. The verse names only taṇhānaṃ khayaṃ. · Changed to "the verse implies, and the tradition says, that the builder is craving".
- v. 153 · n · major · The note said the builder "is named only at the end of v. 154". The verse never names him. · Changed to: never named outright; taken, by the tradition and by most readers, to be craving.
- v. 154 · i · minor · Line 2, "All your rafters are broken, the ridge-pole is torn down", was close to stock English renderings. "Torn down" also misses the force of visaṃkhitaṃ, "dismantled, unmade". · Rebuilt from the grammar: "Every rib of yours is broken, the ridge-pole dismantled;". This keeps phāsukā "ribs", as in l (the note still explains ribs = rafters).
- v. 146 · n · minor · gavessatha was labelled "2nd pl. present" without comment. The present is gavesatha, and the doubled ss could also be a shortened future. · Hedged. The two readings are given, and the question reads the same either way.
- v. 149 · n · minor · "eva standing for iva … this is common in verse" overclaims. · Changed to: met elsewhere in verse but unusual, and the reading rests on the sense.
- v. 156 · n · minor · anutthunaṃ: the note said "though the verb is plural", but the point is the plural subject. It also said the singular with a plural subject is "not unusual in verse", which overclaims. · Reworded: the -aṃ participle is taken to stand for the plural, as verse sometimes allows.
- v. 151 · l · minor · "the-king's-chariots" was singular. rājarathā is plural, and the note has "kings' chariots". · Changed to "the-kings'-chariots".
- v. 147 · n · minor · "everything after it is its object" was wrong: the yassa clause is not part of the accusative object. · Changed to "everything up to yassa".
- v. 151 · i · style · "Even the splendid chariots of kings wear out": "Even" adds a force that ve ("indeed") does not have. · Changed to "The splendid chariots of kings do wear out,".
- v. 146 · n · style · i supplies "all" ("when all is forever burning"), but the note says what blazes is not named. · Added to the note "(the idiomatic line supplies 'all')".

### Considered and refused

- v. 153 sandhāvissaṃ: the note already says that -issaṃ looks like a future and that the form is taken as an aorist, and that the form cannot settle it. Correct and hedged. Left.
- v. 153 anibbisaṃ: -aṃ nom. sg. present participle, with the alternative "without rest" and an uncertainty flag. Left.
- v. 154 kāhasi (contracted future 2nd sg.), ajjhagā (aorist 3rd sg., subject cittaṃ), ’si (asi with a elided after o), diṭṭho (past participle, nom. sg. masc.): all correct. Left.
- v. 146 onaddhā: past participle of onandhati, nom. pl. masc. agreeing with the implied "you". Correct. Left.
- v. 149 yān’ imāni (yāni imāni), disvāna (absolutive), apattha ~ Skt apāsta: correct. Left.
- v. 152 appassutāyaṃ = appassuto ayaṃ (o dropped, a lengthened): this is the standard analysis. Left.
- v. 155/156 acaritvā, aladdhā (negated absolutives), jhāyati "waste away" kept apart from jhāyin: correct. Left.
- v. 150 naṅgaraṃ read as nagaraṃ "citadel", the same as v. 40 and with the print noted. The house rendering is respected. Left.
- v. 148 pabhaṃguṇaṃ "a-breaking-up" (l) / "a thing of ruin" (i), marked uncertain: consistent with v. 139 ("breaking-up" / "ruin"). Left.
- v. 155 brahmacariya "the holy life": consistent with v. 142 brahmacārin. Left.
- v. 153 i "birth after birth" for aneka-jāti: built from the compound and not a remembered line. Left.
- v. 154 i line 1 "House-builder, you are seen! You will not build a house again.": a direct rendering of the vocative, the past participle with ’si, and the future. Any faithful English converges here. Left.
- v. 147 i "this painted image": "this" is not in the Pali, but it is idiomatic after "Look at" and does not change the sense. Left.
- v. 146 n "the image of the world on fire is a familiar one in the teaching": already framed as context, not as the verse's meaning. Left.

## Pass 2

The keys in gloss.json are the same 84 forms as novel-forms.json, in the same order, with no extras. Every entry and all 12 units were read. `t` was not changed. `l` and `i` keep the line count of `t` in every unit. All edits were made by script (json, ensure_ascii=False, indent=1).

### Changes

- gloss · sati · entries · major · There were two entries for one word: the participle of sant and sati "mindfulness". This would render as two compound members. · Merged them into one entry, with lemma sant, "loc. sg., it being, when … is". The homograph sati "mindfulness" (Skt smṛti) is added after ' · ', the same way santo handles santa.
- gloss · gavessatha · gloss · major · It was labelled flatly as "2nd pl. future". It also invented "imperative/optative-sense forms in -tha". Both contradict the note, which treats the doubled ss as unexplained. · Rewritten to match the note: 2nd pl., either a verse spelling of the present gavesatha or a shortened future.
- gloss · anibbisaṃ · lemma, gloss · major · The lemma included the invented headword "anibbisa". The gloss gave "acc./nom. sg.", but the acc. of the participle would be -antaṃ. · Lemma changed to nibbisati (Skt nirviśati). The gloss now reads: negative a- + present participle in -aṃ, nom. sg. masc. The "without rest" alternative and the uncertainty flag are kept, as in the note.
- gloss · jhāyanti · lemma · minor · Two different verbs were merged in one lemma ("Skt dhyāyati / kṣāyati"). · Lemma changed to jhāyati (Skt kṣāyati), "burns, wastes away, pines". The homograph jhāyati "meditates" (Skt dhyāyati) is added after ' · '.
- gloss · alāpūn’ eva · member 2 lemma · minor · The lemma "eva / iva" mixed two words. · Lemma changed to eva (Skt eva). The gloss adds "also like, as, standing for iva (unusual; the reading rests on the sense)", which matches the note. Member 1 now also says alāpu = alābu.
- gloss · gahakuṭaṃ · member 2 · minor · The lemma "kuṭa / kūṭa" mixed two words. The label "acc. sg. neut." is wrong here, because the word is the subject of the nominal sentence. · Lemma changed to kūṭa (Skt kūṭa) and the label to "nom./acc. sg.". The short-u print and the 'water-pot' caution are kept.
- gloss · ṭhiti, rati, jāti · gloss · minor · Each had "also loc./gen.(/dat.) sg. forms". The oblique cases of these feminine i-stems are -iyā/-iyaṃ, not the bare stem, so this grammar is invented. · Removed.
- gloss · padīpaṃ · gloss · minor · "also nom. sg. neut." is wrong because padīpa is masculine. · Removed.
- gloss · pajjalite · gloss · minor · The gloss had a meaningless tail, "also voc./nom. pl. neut. forms are not the same letters". · Removed.
- gloss · passa · gloss · minor · "also a stem form" is noise. · Removed.
- gloss · cittakataṃ · member 1 · minor · "also citta, mind" muddled the two cittas, the very distinction the note draws. · Now reads "(first member; not citta, mind, Skt citta)".
- gloss · disvāna · lemma · minor · The lemma "passati / dissati (Skt dṛś)" is wrong. dissati is the passive, and disvā(na) is the absolutive of passati. · Changed to passati (Skt paśyati), with the root dis named in the gloss.
- gloss · rājarathā · lemma, gloss · minor · The lemma "rāja" is a stem, not the dictionary form. The gloss said "king's chariots" in the singular (pass 1 corrected the same slip in l). · Lemma changed to rājan (Skt rājan). The gloss now reads "kings' chariots, royal chariots".
- gloss · phāsukā · lemma · minor · "(Skt pārśvikā?)" is a doubtful cognate and carried its own hedge. · Removed it, with its hedge.
- gloss · kāpotakāni · lemma · minor · "(Skt kāpotaka)" is not secure. · Removed. The gloss still says it comes from kapota.
- gloss · anutthunaṃ · gloss · minor · "also acc. sg." is wrong, because the acc. of the participle would be -antaṃ. · Removed. The gloss is now general: the -aṃ participle is nom. sg. masc. in form and can stand with a plural subject in verse.
- gloss · khīṇamacche · member 2 · minor · "loc. sg. masc." is misleading: the compound is an adjective agreeing with pallale (neut.). · Changed to "the compound adjective loc. sg., agreeing with its noun".
- gloss · brahmacariyaṃ · member 2 lemma · minor · "(Skt carya)" is wrong. · Changed to Skt caryā.
- units · v. 148 · n · minor · The note offered "(or the adjective 'perishable')" for pabhaṃguṇaṃ. Pass 2 of part 010 removed that alternative, because the adjective pabhaṅgu cannot produce this form. · The note now reads "apparently a noun beside the adjective pabhaṅgu, 'perishable'". This matches the gloss and v. 139.
- gloss · __broaden__ ko · minor · The known gloss was only "who?". In v. 146, ko is adjectival with hāso ("what laughter?"). · Added: "what? which? (with a masc. noun: what …?)".
- gloss · apatthāni · lemma, gloss · style · The lemma "(Skt apāsta?)" and the gloss "the derivation … is a gloss, uncertain" were clumsy, and the note gives apāsta plainly. · Changed to apattha (Skt apāsta), "past participle, apa + as, 'throw'".
- gloss · bahusaṃkappaṃ · member 2 · style · "division and sense as noted" was wrong, since the division is not in question, and it pointed at the note. · Now gives the two senses directly.
- gloss · gahakārakadiṭṭho · member 3 · style · "division as in the note" pointed at the note. · Changed to "printed as one word, read as voc. + participle".
- gloss · gehaṃ · lemma · style · "(Skt gṛha)" was given, but Skt geha is the direct counterpart. · Changed to Skt geha.
- gloss · appassutāyaṃ · member 2 lemma · style · "ima (Skt ayam)" did not match idaṃ/imāni ("ima (Skt idam)"). · Made consistent.

### Considered and refused

- Known forms santo, va, ca, te, dukkhā, cittaṃ, tassa, sati (loc. of sant, now covered in the novel entry itself): their existing glosses already cover this part's uses (santo "the good", va "like", ca "but", te "your"). No broaden. The task's citta- 'bright' and jhāyanti 'waste away' are novel forms (cittakataṃ, sucittā, jhāyanti), so they are fixed in place, not broadened.
- dhuvaṇ, naṅgaraṃ, sandhāvissaṃ, cāpātikhīṇā: these glosses already agree with the notes in units.json (print noted, reading hedged). Left.
- visaṃkhitaṃ / visaṃkhāra (Skt visaṃskṛta / visaṃskāra): these are the formal counterparts, not doubtful etymologies. Kept.
- pūtisandeho, sandeha (Skt saṃdeha): Skt saṃdeha also means 'conglomeration, body' (from dih). Kept.
- makkho "hypocrisy": the PTS dictionary gives this sense beside 'contempt'. Kept.
- khayam ajjhagā "same form serves other persons": the aorist ajjhagā does serve 2nd and 3rd sg. Kept.
- samussitaṃ "samussayati / sam-ud-śri": the root is right. Kept.
- units, all other units: grammar labels, l word by word, l↔i, house renderings (dhamma "the teaching", saṃsāra "round of rebirth"/"wandering-on", santo/sant "the good", nibbāna kept in Pali, naṅgaraṃ as in v. 40, brahmacariya as in v. 142, jhāyati kept apart from jhāyin), and the hedges on sandhāvissaṃ, anibbisaṃ, gahakuṭaṃ, alāpūn’ eva, cāpātikhīṇā and gavessatha all check out. No remembered English found beyond what pass 1 already rebuilt. No changes.

Pass 2: 3 major, 17 minor, 5 style
