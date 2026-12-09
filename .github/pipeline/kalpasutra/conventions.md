# The Kalpasūtra — conventions (Run 3, set up 2026-12-06)

Distilled from the pilot (`kalpasutra-001.json`, `notes.md`, the project doc `kalpasutra-pilot-2026-11-21.md`).
The pilot is the model of shape, note density and register. Zev's order for the Jain texts: Kalpasūtra, then
Ācārāṅga, Bhaktāmara, Hemacandra (not set up yet).

## Edition of record
Hermann Jacobi, *The Kalpasûtra of Bhadrabâhu* (Leipzig 1879) — public domain (Jacobi d. 1937; published 1879).
Scan: Wellcome Collection b30094483 (Public Domain Mark), `source/jacobi1879-wellcome.pdf`; text pp. 33–95,
PDF page = printed page + 16. Three divisions, each numbered from § 1: Jinacaritra (lives of the Jinas),
Sthavirāvalī (list of the elders), Sāmācārī (rules for the rains). The Appendix (p. 96) and Jacobi's notes and
glossary (pp. 97 ff.) are not reading text; his **glossary is a public-domain lexical aid** the glosser may use.
Jacobi's own English translation (Sacred Books of the East 22, 1884) is not used: no translation is consulted
for wording.

## Text (the establish step)
- Jacobi's Roman letters put into IAST: â ê î ô û → ā e ī o ū; dotted ọ (an o from contraction) → o.
  Hyphens between compound members, his elision mark ’, brackets, quotation marks ‘ ’, punctuation and capitals kept.
- Dropped: footnote numbers, variant footnotes, page heads; section numbers "(n.)" go into the block's `sec`.
- Round brackets = words missing in Jacobi's manuscript A; square = missing in A and C (say so in a note the first
  time in a part).
- Italic *jāva* is kept as a word: the manuscripts' sign that a passage already given is abbreviated ("… and so on
  up to …"). The note names what is skipped when the text makes it clear.
- The figure 2 after a word is kept as a token "2" (१/२ in Devanagari): the manuscripts' sign that the word is
  said twice. The build glosses it.
- Figures are spoken (2026-12-09, numwords.prakrit_figures, run by hooks.assemble): `2` after a word = that word
  again; `2 ttā` = the absolutive of the verb just named; `vā 3` = the other two tenses; a section, dream or count
  number = the Prakrit number word (ekka … solasa), noted as not recited. The word's `say` and the unit's `tr`
  (⟨…⟩) carry what is said. The NOTE must name the expansion ("2 ttā stands for karittā"; "read āyāiṃsu vā
  āyāiṃti vā āyāissaṃti vā") unless the text writes the same pair out elsewhere; validate() refuses a figure
  left without a spoken form.

## Display (the build does this; the drafter does not)
Devanagari `t` converted letter for letter from Jacobi's romanization (kalpa_lib.to_dev): compounds closed up;
a vowel after a vowel keeps its own letter (no diphthongs in this Prakrit); a word ending in a consonant before
a vowel (jogam uvāgaeṇaṃ) and an elision (ih’ eva) are written as one word. `tr` is the romanization; each word
carries its glosses (`morph`, one entry per compound member, in order).

## Translation
- `l`: structurally transparent; hyphenate glued concepts sparingly ("with-Hastottarā"); verse: one `l` line per
  line of `t`.
- `i`: plain English, elevated where the text is (this is scripture read aloud each year at Paryuṣaṇa), never
  childish. The long descriptive compounds may be unpacked over several clauses; nothing is left out.
- Notes lead with what the reader needs to read these words: Prakrit sound changes against Sanskrit (the pilot
  teaches -o/-e for -aḥ, loss of intervocalic consonants, bh → h, ṇaṃ the emphatic particle) — full notes the first
  few times in the work, then a nudge; Jain terms (kevala-nāṇa, tīrthaṅkara, the fourteen dreams) explained once
  per part at their first use. Uncertain readings and meanings are said to be uncertain.
- Śvetāmbara tradition is the text's own; where Digambaras differ (the embryo transfer), one neutral sentence.
- House renderings so far (pilot): namo "homage"; arihaṃta "Arhat"; siddha "Siddha"; kevala-vara-nāṇa-daṃsaṇa
  "supreme, absolute knowledge and perception"; teṇaṃ kāleṇaṃ teṇaṃ samaeṇaṃ `l` "In-that time, in-that occasion", `i` "In that age, at that time" (as published in 001; corrected 2026-12-06);
  taṃ jahā "namely"; (002) Devāṇuppiya (voc.) "beloved of the gods"; jāva in `l` "…", the skipped words restored in `i`; jaeṇaṃ vijaeṇaṃ vaddhāvei "greets with (wishes of) victory and triumph"; soccā nisamma "having heard and pondered". (003) Sakke dev’-iṃde deva-rāyā "Śakra, Indra of the gods, king of the gods"; tikkhutto "three times"; namo ’tthu ṇaṃ "homage be"; 2 ttā = the two verbs before repeated as absolutives. (004) ti kaṭṭu after words thought, not spoken: "with this thought"; arahaṃta … vāsudeva "Arhats, Cakravartins, Baladevas, Vāsudevas"; āyā- "come (into a family)", not "be born" (§19 sets it against birth); vā 3 = the three-tense series abbreviated, restored in `i`. (005) ti kaṭṭu after words actually spoken: "with the words"; jayaṇa (in the list of the divine gait) "victorious" (Skt jayana, as Jacobi's glossary); khippām eva "at once" (Jacobi's own form, not a misprint). (006) mahāsumiṇa "great dream(s)", the fourteen of a Tīrthaṅkara's mother; picchai "sees" for each dream; the verse of the fourteen dreams as published in 001 §4; ohīramāṇī 2 "dozing, dozing"; Jacobi's corrigenda reported in notes, text as printed. (007) picchai in `i` "she saw" (past, as 006), `l` "sees"; the dream numerals kept as "5." … in `i`, not read as words; rayaya-punna-kalasa / kalasa "full pitcher"; gaṃgāvatta an eddy "of the kind called gaṅgāvarta" (Jacobi's glossary). (008) sāmī (voc.) "my lord"; the speech formula tāhiṃ iṭṭhāhiṃ … girāhiṃ "words that were welcome, lovely, agreeable and pleasing, noble, fortunate, propitious, prosperous, blessed and glorious, words that reached the heart and gladdened it, measured, sweet and charming"; saṃlavamāṇī/-e 2 "speaking/addressing again and again"; vaṇṇao "the description" (the set passage to supply), `l` "— description —"; -puṃḍarīya at a compound's end "a lotus among …", the finest of its kind; aṭṭha-sahassa "a thousand and eight"; seya in a description of colour = śveta "white" (not śreyas). (009) koḍuṃbiya-purisa `l` "household-men", `i` "household servants"; (bāhiriyā) uvaṭṭhāṇa-sālā "(the outer) audience hall"; aṭṭaṇa-sālā "gymnasium" (Jacobi: vyāyāmaśālā); kareha kāraveha "make it so, and have it made so" (karittā ya kāravittā ya "when you have made it so and had it made so"); sumiṇa-jāgariyā "dream-vigil"; ‘evaṃ sāmi!’ "So be it, my lord!" (as 005's evaṃ "So be it"); haya-hiyayā `l` "heart-carried-away", `i` "her/their heart(s) carried away" (002, 008); aṇuvūhai "praises" (002); sirasā vattaṃ "circling at the head", kept against Jacobi's vyāpta (002, 003, 005). (010) majjaṇa-ghara "bath-house"; ṇhāṇa-maṃḍava "bathing pavilion", ṇhāṇa-pīḍha "bathing stool"; suviṇa-lakkhaṇa-pāḍhaga `l` "dream-sign-readers", `i` "interpreters of dreams"; aṭṭh’-aṃga-mahānimitta "the great science of omens with its eight limbs"; kaya-bali-kammā "made the bali offering"; kaya-kouya-maṃgala-pāyacchittā "performed the protective rites, the auspicious rites and the expiations"; siddh’atthaya "white mustard"; gosīsa-caṃdaṇa "gośīrṣa sandal"; kiṃ bahuṇā "Why say more?"; nara-vaī nar’iṃde nara-vasahe nara-sīhe "the lord of men, Indra of men, bull among men, lion among men"; javaṇiyā "curtain"; bhaddāsaṇa "chair of state"; vaṃdiya-pūiya-sakkāriya-sammāṇiya "saluted, honoured, entertained and shown respect"; majjhaṃ majjheṇaṃ `l` "middle through-the-middle", `i` "through the very midst of" (as 005); saehiṃ 2 "each from his own". (011) cāuraṃta-cakkavaṭṭī "a Cakravartin whose wheel rolls to the four ends of the earth"; dhamma-vara-cāuraṃta-cakkavaṭṭī "the supreme emperor of the dharma"; Jiṇe … telokka-nāyage "a Jina, leader of the three worlds"; maṃḍaliya "Maṇḍalika (a provincial king; Jacobi māṇḍalika)"; cakkahara `l` "wheel-holder", `i` "Cakravartin"; rajja-vaī/-vatī "lord of a kingdom" (Jacobi rājya-pati); vakkam- "enter (the womb)" (Jacobi apa + √kram); pīi-dāṇa "gift of goodwill"; sumiṇa-sattha "the science (treatises) of dreams"; "2 ttā" after dalai/dalayati = dalittā (Jacobi's glossary, §§28 and 83). (012) Vaddhamāṇa "Vardhamāna", "the Increasing"; ajjhatthie ciṃtie patthie maṇogae saṃkappe "this inward resolve, a thought and a wish held in (their) mind(s)" (as 003); ti kaṭṭu after speech "With these words" (as 009), after thought "With this thought"; Vesamaṇa-kuṃḍadhāriṇo tiriya-jaṃbhayā devā "Jṛmbhaka gods of the middle world, who carry out the commands of Vaiśravaṇa"; abhiggaha "vow"; muṃḍe bhavittā agāra-vāsāo aṇagāriyaṃ pavvaittae "to have (one's) head shaven and go forth from life in a house into houselessness". (013) dohala "pregnancy craving(s)"; samaṇe bhagavaṃ Mahāvīre "the ascetic Mahāvīra, the Blessed One"; jaṃ rayaṇiṃ ca ṇaṃ … taṃ rayaṇiṃ ca ṇaṃ "On the night when … that night"; hatth’uttarāhiṃ nakkhatteṇaṃ jogam uvāgaeṇaṃ as 001; bhavaṇavai-vāṇa-maṃtara-joisa-vemāṇiya "Bhavanapati, Vyantara, Jyotiṣka and Vaimānika (gods)"; nagara-guttie "the guardians of the town"; cāraga-sohaṇa "clearing the prisons"; māṇ’-ummāṇa-vaddhaṇa "increasing the measures and the weights"; bho "ho" (as 010); jūya "post" (Jacobi yūpa); a long jāva restored in full in `i` even when the unit grows long (§101). (014) ṭhii-paḍiyā "the birth festival of the family custom" (Jacobi sthiti-patita); mitta-nāi-niyaga-sayaṇa-saṃbaṃdhi-parijaṇa "friends, kinsmen, own people, relatives, relations by marriage and household"; asaṇa-pāṇa-khāima-sāima "food, drink, dainties and relishes"; X gotteṇaṃ "a X by clan"; Nāya "Jñātṛ" (Jacobi Jñāta); ’i vā after names: "or" in `l`, a plain list in `i`, iti vā marked doubtful. (015) jaya 2 "Victory, victory (to you)"; bhaddaṃ te "good fortune be yours"; loy’-aṃtiya devā "the Laukāntika gods"; ciccā "leaving behind"; nikkhamaṇa "going forth"; dhamma-tittha "the ford of the dharma"; parīsaha "hardships"; sīyā "palanquin"; ujjāṇa "park"; porisī kept as "porisī". (016) samie "careful (in …)" (the samitis); gutta "guarded" (the guptis); uvasagga "trouble(s)"; aṇuttara "unsurpassed"; chaṭṭheṇaṃ bhatteṇaṃ apāṇaeṇaṃ "with a fast of the sixth meal, without water". (017) the nirvāṇa formula kāla-gae … savva-dukkha-ppahīṇe "died, passed beyond, rose up, the bonds of birth, old age and death cut, … perfected, awakened, freed, one who has made an end, wholly at peace, rid of all suffering"; vāsā-vāsa "rains-residence"; aṃtarāvāsa "rainy season" (Jacobi varṣārātrī); niggaṃtha/niggaṃthī "Nirgrantha monks/nuns"; chaumattha "not yet omniscient"; samaṇe 3 = samaṇe bhagavaṃ Mahāvīre (numwords.py says it). (018) ukkosiyā … saṃpayā hotthā "had a community of … at its greatest"; samaṇovāsaga/-iyā "layman/laywoman"; ajjiyā "nun"; aṃtevāsī "pupil"; cauddasapuvvī "who knew the fourteen Pūrvas"; ohi-nāṇī "who had avadhi knowledge"; kevala-nāṇī "kevalin"; veuvvī "who had the power of transformation"; viula-maī "with vipulamati knowledge"; vāī "debater"; aṇuttarovavāiya "reborn in the unsurpassed heavens"; sāmanna-pariyāya "(time) as a monk"; des’-ūṇa "less a little"; sāirega "somewhat more than"; ege abīe "alone, with no companion"; Pāse arahā purisādāṇīe "Pārśva the Arhat, chosen of men"; paṃca-visāhe "had five events under the asterism Viśākhā"; pāṇayāo kappāo "from the Prāṇata heaven"; vāyaṇ’-aṃtare "in another reading". Add new ones here when a part sets one.

## Glossary
Per form (`source/forms.json`, core lowercased): `[{"lemma": "<Prakrit stem (Skt …)>", "gloss": "<meaning (grammar)>"}]`,
one entry per compound member. General to the form, never pinned to one line. A known form whose gloss does not
cover this part's use is broadened ("__broaden__").

## Audio
None yet: no Prakrit voice chosen (open for Zev; the Kannada voice used for Sanskrit is the obvious first sample).
