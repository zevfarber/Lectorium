# Review, pass 1: shiva-purana-010 (Rudra Saṃhitā, Satī Khaṇḍa 29, सतीवाक्यवर्णनं)

I checked all 76 units (64 ślokas, 11 speaker lines, colophon) against the packet text. For each I checked: Sanskrit → l word by word; l ↔ i; the English of i; every grammatical label and claim in every note; internal cross-references by śloka number (all 20-odd checked and correct); references to ch. 26–28 against drafts/shiva-purana-007..009; quotation marks across speeches; and line counts. I also checked consistency with the published 002 and 006 (Śaṃkara, the colophon pattern, "Brahmā said."). Confirmed against ch. 26–28: Satī rode Nandin and Śiva warned that the uninvited meet humiliation (28); Vīriṇī is named as mother (28); Dakṣa called Śiva a-kulīna (27.43) and kula-janma-hīna (26.18); the gods and Dakṣa are "deluded by Śiva's māyā" (27.2, 27.55); the colophon of ch. 28 lacks the avagraha. No published translation was opened.

Edits were made by a script (/tmp/rv010/edit.py). It uses string replacements, each asserted unique. It asserts that t is unchanged and that l/i line counts equal t's. It writes with ensure_ascii=False, indent=1. No gloss.json was made.

Totals: **35 changes: 0 major, 26 minor, 9 style** (one row per unit and field group). Units are cited by śloka (v.). Speaker units and the colophon are unchanged.

## Changes

| Unit | Field | Severity | What was wrong | What was done |
|---|---|---|---|---|
| v. 30 | i | minor | Dakṣa's speech (vv. 30–34) had no quotation marks in i, though every other speech has them. | Opening “ added at v. 30. |
| v. 34 | i | minor | Same speech: no closing mark. | Closing ” added. |
| v. 41 | i | minor | Satī's speech vv. 38–41 opened with “ at v. 38 and was never closed. | Closing ” added after "declare." (quotes now balance across the chapter). |
| v. 40 | n | minor | The note asserted from memory that the speech follows the Bhāgavata "book four, chapter four, often word for word", and that it was "in long metres there … cut down to ślokas here". This is unverifiable here. | This is now the single, hedged remark: the speech "is generally recognised as close, often in wording, to her speech in the fourth book of the Bhāgavata Purāṇa"; some rough lines "may" come from that; the notes read each line on its own grammar. |
| v. 46 | n, l | minor | The reading "blame of the great" rested on a recalled Bhāgavata phrase (mahad-vinindā). sa-īrṣyaka was labelled without its ending (the form is seṛṣyakam, adverbial). The closing aside about the Bhāgavata line was also recalled. l "Of-the-great" hid the printed instrumental. | n: the instrumental does not fit, so either it stands loosely for a genitive (mahatām) or the print is faulty. sa-īrṣyakam is now labelled adverbial. The Bhāgavata aside is cut. l: "By-the-great [= of-the-great?] blame". |
| v. 48 | n | minor | The note explained पवित्रकीर्तितमलं as "remains of the Bhāgavata's pavitra-kīrtiṃ tam alaṅghya-śāsanam" (a quotation from memory). | The print's reading is kept first. Alternative, argued from the print: with one more anusvāra it would read pavitra-kīrtiṃ tam alam. Either way the accusatives describe Śambhu, with alaṅghya-śāsanam. |
| v. 49 | n, l, i | minor | brahma-rasaiḥ was explained by a recalled Bhāgavata compound (brahma-rasa-āsava-arthibhiḥ). l "[seekers-of]-Brahman's-savour" supplied a word that is not in the text. | It now stands on its own grammar as a bahuvrīhi, "by those whose savour is Brahman"; with sarva-arthibhiḥ it is an agent of su-niṣevita. l: "by-those-whose-savour-is-Brahman". i: "which those who delight in Brahman and all who ask attend with reverence, and which grant every aim —". |
| v. 50 | n | minor | The missing object was supplied from a recalled Bhāgavata word (āśiṣaḥ). | The thing rained is now "not named". arthinaḥ is taken as accusative plural (receivers); a genitive singular with lokasya is given as an alternative. |
| v. 52 | n | minor | The note cited "The Bhāgavata's line lists his garland, ashes and skulls" (recalled). It also said the print "runs jaṭā-bhūtaiḥ together" without giving the regular sandhi. | The Bhāgavata reference is cut. mālya-bhasma is now "perhaps a dvandva", vā is called loose, and jñātvā is still marked a guess. जटाभूतैः is explained as jaṭāḥ bhūtaiḥ, with the visarga lost before a voiced consonant. |
| v. 55 | n | minor | The karma ṛcchati reading was carried by a recalled Bhāgavata line (karma narcchati) and stated as "surely the sense". | Now argued from the print and the establish log: the mark over च्छ has the shape of this print's repha + e-hook (as in सर्वे), and a repha alone gives कर्मर्च्छति = karma ṛcchati (a + ṛ → ar), with the same eight syllables. With na kiṃcana it makes good sense. It is called "likely, though not certain". |
| v. 57 | n | minor | The note explained the broken opening from the Bhāgavata ("the 'paths' themselves are avyakta-liṅga"). It also said "classical Sanskrit would say mā with the imperative", which is loose. | The opening is now "probably broken", seemingly carrying on v. 56's paths "resorted to by us". The forms are masculine singular, not feminine like padavyaḥ, so they describe Śiva. Prohibitive: "stricter usage has mā with the aorist (mā kārṣīḥ)". |
| v. 12 | n | minor | Wrong label: "Strictly it should be masculine plural to agree with havya and kavya". havya and kavya are neuter (havyaṃ kavyam), and yanmayam agrees with sarvam. | Corrected. |
| v. 18 | n | minor | The Śālva guess was unsupported: the epic king fought by Kṛṣṇa, and the Śarabha "told later" linked to this line. | Both cut. Śālva is left as a name the text does not explain; the general sense is kept, hedged ("seems"). |
| v. 20 | n | minor | "only Brahmā has had five faces" is false (Sadāśiva is himself five-faced). "the Purāṇa tells elsewhere" was not verified. | "the god left four-faced is Brahmā". The story is now "a well-known story, told in more than one Purāṇa". The garvita + accusative construction is noted as unusual. |
| v. 21 | n | minor | "one told later in the Purāṇa" (Indra's thunderbolt against Śiva the ascetic) was stated as a fact about this Purāṇa. | "a story known in the Purāṇic tradition … may be in view, but that is a guess." |
| v. 23 | n | minor | "a famous myth that the Purāṇa tells in full later" was not verified, and the details of the myth were given flat. | "a famous myth, told in several Purāṇas; the verse gives only its outline. In the usual telling …". bhavadbhiḥ is now "perhaps sarcastic". |
| v. 24 | n | minor | The column-of-fire detail was recalled background stated as "the myth". | "In the usual telling … ; the verse says only that it burned the world." |
| v. 31 | n | minor | The note said a-kulīna was "the charge Dakṣa made in his curse two chapters back". The curse (26.18) says kula-janma-hīna; a-kulīna is his word to Dadhīci in 27.43. | "the charge Dakṣa made two chapters back (haro 'kulīnaḥ, 27.43), after cursing him as kula-janma-hīna … (26.18)." |
| v. 33 | n | minor | "Brahmā, who urged the marriage in the earlier chapters": those chapters are not in this series, so the claim is unchecked. | Vidhi is now "a name of Brahmā; it can also mean 'fate'". The sneer is made conditional: "If Brahmā is meant, Dakṣa blames him for urging the match …". |
| v. 36 | n | minor | "iti closes the thought that follows" contradicts itself. iti normally follows what it quotes; here it stands before. | Corrected. |
| v. 39 | n | minor | Wrong label: śṛṇvantyā was called an instrumental "attaching loosely" to the genitive me. It is the regular genitive śṛṇvantyāḥ, which loses its visarga before a vowel and agrees with me. | Corrected. The print's joined vowels are noted, as at v. 50. |
| v. 41 | n | minor | nirayāt was called "the optative of nir-i" without qualification. The regular optative is niriyāt. | It is now "an irregular optative (the regular form is niriyāt)". The note also says why the ablative "from hell" fails (no verb). |
| v. 42 | n | minor | dūyamāna was called a "present passive participle". dū is a class-4 middle verb (dūyate, "is pained"). | It is now "present participle of dū (dūyate, 'is pained')". |
| v. 5 | n, i | minor | tām api was glossed "her too: he saw her as well as the others did" (weak); the api is concessive. i "Dakṣa saw her too" followed it. The māyā cross-reference was to "the last chapter", but it is ch. 27 (two chapters back). | n: "even having seen her", concessive. i: "Though he saw her, Dakṣa showed her no respect at all". Ref: "two chapters back … (27.2, 27.55)". |
| v. 7 | n | minor | "the print's own space falling after akarot" was offered as support for the division. The space is only the print's habit after a final virāma (establish log), and it if anything separates akarot from krodham. "older tellings … already turn on this point" was unhedged. | n: "The print's space after akarot decides nothing …". "as they are generally known" is added. The division itself is upheld (see below). |
| v. 3 | n | style | The genitive reading of nandinaḥ ("from her seat, Nandin's") was not offered. | Added as an alternative. |
| v. 4 | n | style | "Vīriṇī, 'Vīraṇa's daughter'" gave a recalled patronymic as fact. | "a name tradition takes as a patronymic". |
| v. 13 | n | style | "the courtesy turns to scorn" over-read the bhavān + 2nd person mix. | "a loose mixture … may be meant as scorn". |
| v. 14 | n | style | "a daughter does not say it to her father" over-claimed. | "strong language from a daughter to her father". |
| v. 32 | n, i | style | The metre point was missing from the nāhvārito discussion. i "I know too much to bring him" was free and lost the tense. | n: the metre needs four syllables (nāhvāyito fits, nāhūto does not). i line 2: "I knew better, daughter, wise as I am, than to have him in an assembly of gods and seers." |
| v. 34 | n | style | "ugly in this mouth at this moment" was editorial. | "jarring here". |
| v. 35 | i | style | "bent only on reviling" added "only" (nindā-yukta = "full of reproach"). | "saw her own father so full of reproach". |
| v. 37 | n | style | "his own maker included" was an unsupported flourish. | Cut. |
| v. 56 | n | style | "dhūmra for dhūma" treated a real word as a mistake. | "dhūmra, 'smoke-grey', here for dhūma, 'smoke'". |
| v. 61 | i | minor | "I shall find happiness" chose one sense of sukhāvahā ("bringing happiness"). The note leaves it open (to herself or to Śiva). | "and so become a bringer of happiness". |


## Checked and left as drafted
- **v. 3 नन्दिलो**: the note ranks नन्दिनो as most likely and keeps the print, in line with the establish log ("probably a misprint … ल the better reading of the glyph"). l marks it "[from-Nandin?]". Kept, with the genitive alternative added.
- **v. 7 division**: na śambhu-bhāgam (sc. apaśyat) | akarot krodhaṃ … satī is right. The other division leaves krodham without a verb. Only the misleading appeal to the print's space was changed.
- **viṣṇavādi metre notes (vv. 16, 28, 43)**: verified by count. Each pāda has 9 syllables as printed and 8 with viṣṇv-. Correct as drafted.
- **v. 10** yajño vai viṣṇuḥ: kept. It is a standard Brāhmaṇa formula cited as such, not a borrowed translation, and it is not used to fix a reading.
- **v. 53** devāḥ sa śivaḥ (sandhi correct), **v. 54** (labels correct), **v. 63** śivanindāḥ (metre counted: 8): correct.
- **v. 56** remains hedged ("how the words of the second line hang together is uncertain"); the Upaniṣadic path of smoke is accurate general background.

## Refused / not changed
- The v. 22 and v. 51 background (Atri and Vasiṣṭha as mind-born seers; Sanaka and his brothers) is standard Purāṇic lore that earlier parts also use. It was not marked as tradition; that is not needed.
- v. 46's second-line interpretation (sā eva śobhanā) is left as the drafter's hedged guess. No better reading stands on the grammar alone.
