# Draft packet — dhammapada-019: The Just (Dhammaṭṭhavagga, vv. 256–272; Fausbøll 1855 pp. 46–48)

Model of shape and register: dhammapada-001.json (the pilot). Conventions: conventions.md.
84 novel forms (novel-forms.json), 46 known (known-forms.json — reuse their glosses).

## The established text (cut your units from it by script; never retype)

[v. 256]
Na tena hoti dhammaṭṭho, yen’ atthaṃ sahasā naye;
yo ca atthaṃ anatthañ ca ubho niccheyya, paṇḍito,

[v. 257]
asāhasena dhammena, samena nayatī pare,
dhammassa gutto, medhāvī, “dhammaṭṭho” ti pavuccati.

[v. 258]
Na tena paṇḍito hoti, yāvatā bahu bhāsati;
khemī, averī, abhayo “paṇḍito” ti pavuccati.

[v. 259]
Na tāvatā dhammadharo, yāvatā bahu bhāsati;
yo ca appam pi sutvāna dhammaṃ kāyena passati,
sa ve dhammadharo hoti, yo dhammaṃ na-ppamajjati.

[v. 260]
Na tena thero hoti, yen’ assa phalitaṃ siro,
paripakko vayo tassa, “moghajiṇṇo” ti vuccati;

[v. 261]
yamhi saccañ ca dhammo ca, ahiṃsā, saññamo, damo,
sa ve vantamalo, dhīro, “thero” ti pavuccati.

[v. 262]
Na vākkaraṇamattena vaṇṇapokkharatāya vā
sādhurūpo naro hoti issukī, maccharī, saṭho;

[v. 263]
yassa c’ etaṃ samucchinnaṃ, mūlaghaccaṃ samūhataṃ,
sa vantadoso, medhāvī, “sādhurūpo” ti vuccati.

[v. 264]
Na muṇḍakena samaṇo abbuto, alikaṃ bhaṇaṃ,
icchālobhasamāpanno samaṇo kiṃ bhavissati?

[v. 265]
yo ca sameti pāpāni aṇuṃthūlāni sabbaso,
samitattā hi pāpānaṃ “samaṇo” ti pavuccati.

[v. 266]
Na tena bhikkhū hoti, yāvatā bhikkhate pare,
vissaṃ dhammaṃ samādāya bhikkhu hoti na tāvatā;

[v. 267]
yo dha puññañ ca pāpañ ca bāhetvā brahmacariyavā
saṃkhāya loke carati, sa ve “bhikkhū” ti vuccati.

[v. 268]
Na monena munī hoti mūḷharūpo, aviddasu,
yo ca tulaṃ va paggayha varam ādāya, paṇḍito,

[v. 269]
pāpāni parivajjeti, sa munī, tena so muni;
yo munāti ubho loke, munī tena pavuccati.

[v. 270]
Na tena ariyo hoti, yena pāṇāni hiṃsati,
ahiṃsā sabbapāṇānaṃ “ariyo” ti pavuccati.

[v. 271]
Na sīlabbatamattena bāhusaccena vā puna
athavā samādhilābhena viviccasayanena vā

[v. 272]
phusāmi nekkhammasukhaṃ aputhujjanasevitaṃ;
bhikkhu, vissāsam āpādi appatto āsavakkhayaṃ.

[colophon]
Dhammaṭṭhavaggo ekūnavīsatimo.

## units.json

{"about": "<only in the first part of a vagga: two or three sentences on the vagga>",
 "sentences": [{"t": "<one whole block, exactly as above; verse keeps its \n>",
                "l": "<literal; one line of l per line of t>", "i": "<idiomatic, when it differs>",
                "n": "<note>"}]}
One unit per block, in order: every verse is its own unit, and so is the closing line.

## gloss.json (glosser, Sonnet)

{"<form, lowercased, as in novel-forms.json>": [{"lemma": "<Pali dictionary form (Skt …)>", "gloss": "<meaning (grammar)>"}, …],
 "__broaden__": {"<known form>": "<added sense, appended to its last entry after ' · '>"}}
A compound or a joined group (dukkham anveti, sārañ ca) gets one entry per member, in order.
