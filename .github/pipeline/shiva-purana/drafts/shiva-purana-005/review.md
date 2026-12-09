# Review, pass 1: shiva-purana-005 (Rudra Saṃhitā, Kumāra Khaṇḍa 17, गणेशजीवनवर्णनं)

Checked all 72 units (59 ślokas, 11 speaker lines, colophon) against the packet text: Sanskrit → l word by word, l ↔ i, the English of i, every grammatical label and claim in every note, cross-references (internal by śloka number; to ch. 16 in source/established/shiva-purana-004.json; to 001/002), quotation marks across multi-verse speeches, line counts, and consistency with the published 001 and 002 (troops in l / gaṇas in i, "lord of sages", "tiger among sages", the colophon's l/i/n pattern). No published translation was opened. Edits were made by script (55 string replacements, each asserted unique; `t` untouched; l/i line counts equal to t; ensure_ascii=False, indent=1, no trailing newline as before). gloss.json does not exist yet and was not made.

Checked and confirmed: v. 26's claim that at the end of ch. 16 Nārada, "fond of strife", told the Goddess of the death (ch. 16 vv. 36–37: नारदेन त्वयाऽऽगत्य देव्यै सर्वे निवेदितम् … नारद त्वं कलिप्रियः); v. 58 "made by her alone, as the first chapter of this story told" (001); v. 21 nānā-līlā-viśāradaḥ = 001 v. 38.

Totals: **37 changes: 1 major, 24 minor, 12 style.** Units are cited by verse (v.); speaker units are unchanged.

## Changes

| Unit | Field | Severity | What was wrong | What was done |
|---|---|---|---|---|
| v. 27 | n | major | "militvoce is militvā uce (ā + u fuse to o) … uce is a rare middle perfect of vac". The form uce does not exist. The perfect middle 3rd sg. of vac is ūce (weak stem ūc-), and militvā + ūce gives militvoce. Nor is it rare. | "militvā ūce (ā + ū fuse to o) … ūce is the middle perfect of vac, beside the active uvāca." |
| v. 1 | n | minor | akārṣīt was called "rare in narrative but natural in a question about a single deed". There is no ground for this. | "an older past tense that epic verse uses beside the imperfect and the perfect." |
| v. 3 | n | minor | gaṇādhipa: "the narrator gives the dead boy the title he will hold, with an irony the gaṇas cannot see." He already holds it: 001 calls him the troop-lord at his birth, and ch. 16 calls him gaṇanātha and gaṇeśvara. | It now says the telling has called him so since his birth, so the gaṇas are celebrating the death of a lord of gaṇas. |
| v. 10 | n | minor | The conjecture man-nideśataḥ for मंत्रि देशतः was stated as fact ("read …"). The phrasing also made yuṣmābhiḥ the agent "agreeing with pralayaḥ". | "probably read …". The agent clause is separated. |
| v. 11 | i | minor | "devour them, and spare none!" adds a phrase the text does not have. haṭhāt means "by force". | "friends, fall on them and devour them!" |
| v. 13 | n | minor | anala "(literally 'never satisfied')" gave a folk etymology as fact. | "explained by some as 'never satisfied'; the etymology is uncertain". |
| v. 14 | n | minor | "Gaṇeśa, who will bear such titles". Same error as v. 3. | "who bears such titles, lies dead". |
| v. 16 | n | minor | Flagged doubt. Only the "kinds" reading was given. Karālī, Kubjakā, Khañjā and Lambaśīrṣā read just as well as names of individual Śaktis, with anekaśaḥ "and many more". | The alternative is added. l and i are kept (the picture is the same). |
| v. 18 | n | minor | Flagged doubt. āpannā was given only as masc. pl. It can equally be fem. sg. with jīvana-āśā. | Masc. pl. is kept as the better reading (it gives v. 17's nominatives a predicate). The fem. sg. is added, with its cost. |
| v. 19 | n | minor | "printed vicimtya" uses m for the anusvāra. | "viciṃtya". |
| v. 22 | n | minor | Flagged doubt. The note did not say that śivā krodhamayī stands in the nominative, outside the clause it belongs to in sense ("no one would dare go before Śivā"). It also gave kaṭir bhagnā only figuratively, though it may be bodily (the gods crushed in the Śaktis' hands, v. 16). | Both are added to n. i is kept (see Refused). |
| v. 25 | n | minor | (1) "the print sets sarvatodāhi te'khilāḥ with the space in the wrong place". False: the space divides sarvato-dāhi \| te'khilāḥ correctly. (2) n said the comparatives "intensify rather than compare", while i has "still more afraid". | (1) It now says the print's spacing divides the words rightly. (2) Both readings are given, and n says which one i takes. |
| v. 28 | l, i, n | minor | l and i quoted "How can this grief be stilled?" as words they "asked together". But no iti marks it as speech. It is the matter of their counsel, and samūcuḥ introduces v. 29. As drafted, v. 29's quotation hung with no verb of saying. | l: "how sorrow-calming may-be indeed; said-together right-then they:". i: "…took counsel with you, great-souled one, on how this grief might be stilled; / and then, with one voice, they said:". n is adjusted to match. |
| v. 31 | n | minor | Flagged doubt. n preferred an augmentless imperfect for prasādayan, but l and i both render it as a participle, so n contradicted them. | n gives the form (sg. participle, not agreeing; the plural is prasādayantaḥ), says l and i take it as a loose participle, and gives the imperfect as the alternative. The sense is the same. |
| v. 32 | n | minor | surarṣayaḥ "'god-seers', i.e. the seers acting for the gods". That over-reads the word: sura-ṛṣi is like devarṣi, "divine seer". Sandhi not given. | "sura-ṛṣayaḥ ūcuḥ (a + ṛ → ar; visarga lost before u): sura-ṛṣi, like devarṣi, is a 'divine seer' … as Nārada is." |
| v. 33 | n | minor | pralayaṃ-karī was said to keep the accusative -m "as śaṃ-kara … does". śam is an indeclinable whose m is its own, so the parallel is wrong. | Parallels changed to abhayaṃ-kara and kṣemaṃ-kara, noting that the grammarians call it an inserted m. |
| v. 35 | l, n | minor | "kruddha-dṛṣṭyā … instrumental of manner, with tān, 'them', as its object". An instrumental noun takes no object. tān is the person addressed, in the accusative that vac takes. | l: "to-them". n: "tān … the person addressed, in the accusative that vac takes: 'she said nothing to them'." |
| v. 38 | n | minor | Flagged doubt. prajāś ca bhavadīyāś ca was given only as a predicate ("your creatures"). With its two ca's it may be a third group. | The alternative is added. i is kept. |
| v. 40 | n | minor | Flagged doubt. (1) "ity uktā stands for ity uktvā" was stated flat, but uktā is also exactly what masc. pl. uktāḥ becomes before ṛ. (2) sudīnaṃtaram: the smallest emendation was missing. | (1) Both readings are given. (2) sudīnataram, a comparative adverb "most wretchedly", is now given first, with a stray anusvāra like the colophon's purāṃṇe. The draft's two readings follow. l is kept with [?]. |
| v. 42 (and 43 i) | l, i, n | minor | yathā was rendered "if" in l, and "that is, if" in i, while n rightly says "provided that". n also claimed he is to be worshipped "among, and before, the gods". The text says only "among" (madhye). | l: "so-that indeed". i: "so long as he is to be worshipped among you all / and is made overseer of all this very day." n: "and before" cut. |
| v. 46 | l, n | minor | Flagged doubt. n said iti "comes before the words it introduces, which is unusual". The natural construal is surān iti śrutvā, "having heard the gods [say] thus", closing their report, with provāca introducing Śiva's words. | n is rewritten to this. l: "Spoke — thus the-gods having-heard — Śiva …". i is unchanged. |
| v. 51 | n | minor | Flagged doubt. (1) "naḥ … the enclitic of vayam used as the agent". naḥ has no instrumental. It is genitive/dative, standing for the agent as a genitive may with a past participle. (2) "the gods speak to Śiva" was stated as fact. | (1) Relabelled. (2) Now "presumably … Śiva, whose order (vv. 46–47) they have carried out". The ह्य reading stays noted. |
| v. 52 | n | minor | "another 'Brahmā said' though no other speaker has intervened". False: the gods' words (v. 51) were just quoted. "tad vacanaṃ … śivoktam (Śiva's orders of vv. 46–47)": those orders were already carried out in vv. 48–50. | "The print sets 'Brahmā said' again after the gods' quoted words." The referent is hedged: presumably Śiva's answer to their report, which the text does not give. |
| v. 54 | n | minor | Flagged doubt. mahātmanaḥ was given only as a genitive. | Genitive or ablative ("of / from you, the great-souled"), with nom. pl. "we great-souled ones" noted as possible but unlikely. |
| v. 57 | n, i | minor | Flagged doubt. "red is his colour in worship, in the flowers and red powder offered to him" is background from outside the text, stated as fact. i's "a deep and lovely red" had "lovely" from nowhere. | The worship claim is cut. n: "'deep red', most likely of his skin; rakta can also mean 'lovely, charming', and that sense is not ruled out." i: "deep red". |
| v. 1 | n | style | "(the print writes -ānte khile without the avagraha)" suggests a space. The print has one word. | "(printed as one word, tadvṛttāntekhile, without the avagraha)". |
| v. 2 | l | style | "O-tiger-of-sages". 001 has "O-tiger-among-sages". | Harmonised. |
| vv. 5–6 | l, i | style | The Goddess's lament (vv. 5–6, one speech closed by v. 7's iti) closed its quotation at the end of v. 5 and reopened it in v. 6. | ” removed from v. 5, and “ from v. 6. |
| v. 17 | n | style | ca ṛṣayaḥ was called "a hiatus the epic often allows". It is regular before ṛ. | "before ṛ the grammarians allow the two vowels to stand apart." |
| v. 27 | n | style | "vā as a metrical filler" was stated flat. | "probably". |
| v. 27 | i | style | "joined us in council". samāgatya militvā is only "having come, having met". The council comes in v. 28. | "came and joined us". |
| v. 34 | n | style | tri-jagat "(or earth and the underworld)" was garbled. | "or, in another reckoning, heaven, earth and the underworld." |
| v. 43 | n | style | The other punctuation was not mentioned. | Added: yūyaṃ kuruta tat, "do that!", with yadi going with what follows. |
| v. 44 | i, n | style | i "you among them" weakened yuṣmad-ādayaḥ. Elsewhere the draft has "with you at their head". n's cross-reference assumed v. 40's uktā = uktvā. | i: "you at their head". n: "(compare v. 40, where the seers are the speakers)". |
| v. 47 | i | style | i "Go back now" contradicted n ("punar … probably only 'now, in turn'"). | "Go now to the north". |
| v. 49 | n | style | "with the -i- of its causative-type stem" was vague. | "(pūj is a class-10 verb, stem pūjaya-)". |
| v. 55 | n | style | abhimantra was given as an ordinary noun. | "(the usual noun is abhimantraṇa)". |

## The drafter's flagged doubts, resolved

- **v. 5 विनश्येतास्याऽतिदुःखं.** Kept. vinaśyeta + asya + ati-duḥkham is the only division the sandhi allows (vinaśyet + asya would give -edasya), and the print's avagraha marks the second long-ā fusion as it does in hatā'bhavat. The middle optative is rightly flagged as irregular.
- **v. 10 मंत्रि देशतः.** The emendation man-nideśataḥ (one letter, त्र for न्न) is kept, now marked "probably".
- **v. 16.** The alternative (names of individual Śaktis) is added.
- **v. 18.** The alternative agreement is added.
- **v. 22, i "every god's strength was broken".** Kept. kaṭi-bhaṅga is a figure for being broken in strength, and the i stays within it without adding anything. A literal sense is noted in n. The loose nominative śivā is now explained.
- **v. 27.** The invented form is corrected (major). The Bhava + Śaṃkara doubling stays hedged. vā is "probably" a filler.
- **v. 31.** n is reconciled with l and i (above).
- **v. 38.** The third-group reading is added.
- **v. 39 शांति.** Kept as printed. n reads śāntiṃ, as in v. 34. The metre (8 syllables either way) does not decide it.
- **v. 40 सुदीनंतरम्.** A smaller emendation is given first (above). Still uncertain.
- **v. 43.** The alternative punctuation is added.
- **v. 46.** The iti construal is revised (above).
- **v. 49.** The note is checked: gatāś codaṅmukhāḥ (ca + udaṅ- → codaṅ-) is right, and the Ekadanta remark is hedged ("in this telling"). Only the stem wording is changed.
- **v. 51.** The naḥ label is corrected, and the addressee hedged. The ह्य reading (against द्ध) gives the only sense that works: avaśeṣitam needs bhavatā hi.
- **v. 54.** The alternatives are added.
- **v. 57.** The background claim is cut (above).

## Findings refused

- **v. 22 i "When every god's strength was broken".** It was asked whether this is over-free. A body-level i ("broken at the hip") would read as literal injury in English, and the figure is the likelier sense. Kept. n now gives both.
- **v. 2 i "faithfully" for dhruvam.** "surely, certainly" covers "I shall tell you truly / without fail". It is within range. Kept.
- **v. 16 i "lolling heads" for lamba-śīrṣā.** lamba is "hanging down, pendulous", so "lolling" is a fair English for hanging heads. Kept.
- **v. 7 n, the Mothers "in other Purāṇic battles".** This is background, but general, accurate and marked as from elsewhere. Kept.
- **v. 9 n, the śakti "without which he does not act".** This is the common Śaiva doctrine the epithet invokes. Kept.
- **v. 12 i "set about" for udyatāḥ.** "Ready, set to" includes beginning, and v. 15 shows them at it. Kept.
- **v. 37 n, Ambikā "little mother".** It is the diminutive of ambā. Kept.
- **v. 49 n, the single tusk "comes with the head the gods bring back".** It is hedged "in this telling", and eka-dantakaḥ is in the text. Kept.
- **Speaker unit before v. 32, l "The divine seers said."** It matches the corrected n. Kept.

## Still uncertain after review
v. 10 (emendation), v. 16 (names or kinds), v. 18 (agreement of āpannā), v. 22 (loose construction), v. 27 (Bhava + Śaṃkara; vā), v. 31 (prasādayan), v. 38 (construal of line 2), v. 40 (sudīnaṃtaram), v. 51 (ह्य, a reading of the leaf), v. 52 (referent of śivoktam), v. 57 (suraktaka: colour or "charming").

## For the glosser and pass 2
The glossary must follow the notes as revised: militvoce = militvā ūce (not "uce"); naḥ in v. 51 is gen./dat. pl., not instrumental; tān in v. 35 is acc. of the person addressed; sudīnaṃtaram is given first as sudīnataram (adv.); ity uktā in v. 40 is uktvā or uktāḥ; surarṣayaḥ = sura-ṛṣayaḥ; pralayaṃ-karī has the inserted m.

## Pass 2

Checked all 347 gloss.json entries and the 3 `__broaden__` entries from the glosser against the text as used. For each entry I checked the reading (IAST, sandhi undone, compound members hyphenated, tat/yat), the lemma (verbs and participles by root, pronouns tvad/yuṣmad and mad/asmad), and every label against its ending and against l and n as revised by pass 1. I also checked all 86 known-forms entries against their uses here, to find any that need broadening. Pass 1's list for the glosser is all honoured: militvā ūce; naḥ as gen./dat. pl.; sudīnataram first; ity uktā as uktvā/uktāḥ; sura-ṛṣayaḥ; pralayaṃ-karī with the inserted m; tān taken from units n.

I re-read units.json once: every l/i/n, and every internal "v. N" cross-reference, mapped from unit index to śloka number. All are correct, and nothing needed changing. units.json is untouched.

Edits were made by script, with each replacement asserted against the old text. ensure_ascii=False, indent=1, and the trailing newline is kept as before. Coverage was checked by script: all 595 whitespace tokens (433 distinct) of every t are keys in gloss.json or known-forms.json. There are no orphan gloss keys, and no overlaps with known forms.

Totals: **18 changes (rows below): 1 major, 9 minor, 8 style.** In all, 18 gloss entries were changed, 4 broadenings added and 1 rewritten.

### Changes

| File · key / unit | Severity | What was wrong | What was done |
|---|---|---|---|
| gloss · __broaden__ ब्रह्मन् (new) | major | The known entry reads "brahmin, O brahmin (voc. sg. m.; addressing Nārada)". In v. 1 Nārada addresses Brahmā (l "O-Brahmā", n "the vocative of the god's name"), so the first word of the chapter would have been glossed with the wrong addressee. It was not broadened. | Added: "also O Brahmā (voc. sg. m. of the god's name Brahman)". |
| gloss · दुःखमापन्नो (v. 21) | minor | The sandhi was given as "-aḥ + g- → -o g-". The next word is laukikīm. | "-aḥ + l- → -o l-". |
| gloss · सर्वं | minor | Labelled "nom. sg. n." only. It is acc. in v. 44 (sarvaṃ vṛttaṃ nyavedayan). | "nom./acc. sg. n.". |
| gloss · __broaden__ दुःखं (new) | minor | The known entry is "acc. sg. n." only. In v. 5 (kathaṃ duḥkhaṃ vinaśyeta) and v. 58 (sarvaṃ duḥkhaṃ kṣayaṃ gatam) it is nominative. | Added: "also nom. sg. n.". |
| gloss · प्रसादयामासः…, संदर्शयामासुः (vv. 30, 59) | minor | The auxiliary āsuḥ (perfect of as, 'be') was glossed "did", the sense of kṛ. | "they were (perf. 3rd pl. āsuḥ as the auxiliary of the periphrastic perfect …)". This matches the 006 draft. |
| gloss · देशतः (v. 10) | minor | Lemma deśa glossed "command". deśa is 'place, region'. The command sense belongs to nideśa. | Lemma `nideśa`. The gloss explains that only -deśa- is in this token, and that the ni- is printed as -त्रि in the previous token. |
| gloss · यथा | minor | "as, in the way that" does not cover v. 42, where n and l have 'so that, provided that'. | "as, in the way that; so that, provided that". |
| gloss · __broaden__ तं, सा (new) | minor | The known entries are "him" and "she". In v. 17 (taṃ saṃhāram, l "That destruction") and v. 18 (sā devī, l "that goddess") they are adjectival. | Added: "also that (acc. sg. m. / nom. sg. f., as an adjective)". |
| gloss · __broaden__ इत्युक्ता | minor | The glosser's addition ends "the seers being the speakers", which pins it to v. 40, against the glosser rule. | Made general: "also nom. pl. m. uktāḥ, 'having spoken', a participle used loosely with active sense (iti uktāḥ; -āḥ lost before a vowel)". |
| gloss · ततस्तैस्तत्कृतं (v. 48) | minor | taiḥ was glossed "them (instr. pl. m.)". | "by them". |
| gloss · मत्सुतो (v. 6), मत्पुत्रो (v. 42) | style | Reading `mat sutaḥ` / `mat putraḥ`: the compound was not hyphenated, though the morph says "first member". | `mat-sutaḥ`, `mat-putraḥ`. |
| gloss · तत्तेजस्सर्वतोदाहि (v. 25) | style | Reading `sarvataḥ dāhi`, as two words. n and the morph (first member) take it as the compound sarvato-dāhi. | `sarvataḥ-dāhi`. The morph gloss now says 'burning on all sides'. |
| gloss · युष्माभिर्मंत्रि, युष्मदादयः | style | Plural yuṣmābhiḥ and the yuṣmat- compound had the lemma tvad/yuṣmad. The 002 decision: singulars take tvad/yuṣmad, plurals take yuṣmad. | Lemma `yuṣmad`. For yuṣmat-, the gloss adds "standing for 'you' of any number" (as in v. 44 n). |
| gloss · तद्वृत्तान्तेखिले, तदाज्ञप्ताश्च | style | "-d before v-" / "-d before ā-" did not state the sandhi. | "-t + v- → -d v-" and "-t + ā- → -d ā-". |
| gloss · तद्वृत्तान्तेखिले, शक्तयोऽधुना | style | "e + a- → e 'kh-" and "-o 'dh-" depart from the published form of this note. | "e + a- → e 'a-, the avagraha not printed" and "-aḥ + a- → -o 'a-". |
| gloss · देवेशि | style | Lemma īśī. | Lemma `īśa`, as in the published महेशेन / परमेशो. The gloss gives the fem. īśī, voc. īśi. |
| gloss · यक्षराजो | style | Lemma rāja. | Lemma `rājan` ("-rāja as last member of a compound"). |
| gloss · प्रसन्नवदनश्चातिसुप्रभो | style | Lemma prabha "radiance". The noun is prabhā; -prabha is its form as the final of a bahuvrīhi. | Lemma `prabhā` ("bahuvrīhi final -prabha"). |

### Checked and left as they are
- The glosser's other broadenings are correct, needed and general: शिवे "also voc. sg. f. of Śivā" (v. 39) and ते "also to you (dat. sg. of tvad/yuṣmad)" (v. 32).
- The split tokens are handled consistently with the units' notes: मंत्रि / देशतः (v. 10), भवे / दिह (v. 20), सुदीनंतरम् (v. 40, sudīnataram first, the alternatives given), तद्यदि.
- Misprint flags match n: āsaḥ for āsuḥ (v. 30); śānti for śāntiṃ (v. 39); purāṃṇe (colophon); paryyapālayan (v. 52); karttavya (vv. 10, 19, 46).
- The participles are lemmatised by root throughout (gam, han, jan, sthā, ā-pad, pra-sad …), the preverbs are written apart in the readings (pra ūcuḥ, sam tasthire, ni avedayan, pari apālayan) as in 002, and the singular pronouns are tvad/yuṣmad and mad/asmad.
- The -tara comparatives (bhīta-tarāḥ with one morph, sundara-taraḥ with two) are left as they are. Both are understandable, and n hyphenates them the same way.
- Lemma ājñā in प्रोचुर्देवगणाज्ञया / शिवाज्ञाप्रतिपालकैः: the published forms use both ājñā (17) and ā-jñā (7). Left.
- Known forms whose sandhi note was written for another line (यो "-o h-", स "lost before h-", गणो "-o y-"): these are published entries, and the notes are not wrong as general sandhi. Left.
- Known चतुर्थे "loc. sg. n.": left, as in 002 pass 2.

### Findings refused
- **Make every adjectival use of tad a separate broadening (e.g. तत्, ते).** Refused. Only the two known forms whose glosses say "him" and "she" were misleading for this chapter's use. The others already read "that".
- **Relabel jīvitaḥ "causative past participle" (v. 56).** Refused. jīvita is the participle of both jīvati and the causative jīvayati, and the gloss's sense 'brought to life' agrees with n.
