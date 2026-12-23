# Draft packet — dhammapada-025: The Monk (Bhikkhuvagga, vv. 360–382; Fausbøll 1855 pp. 65–68)

Model of shape and register: dhammapada-001.json (the pilot). Conventions: conventions.md.
109 novel forms (novel-forms.json), 87 known (known-forms.json — reuse their glosses).

## The established text (cut your units from it by script; never retype)

[v. 360]
Cakkhunā saṃvaro sādhu, sādhu sotena saṃvaro,
ghāṇena saṃvaro sādhu, sādhu jivhāya saṃvaro.

[v. 361]
Kāyena saṃvaro sādhu, sādhu vācāya saṃvaro,
manasā saṃvaro sādhu, sādhu sabbattha saṃvaro;
sabbattha saṃvuto bhikkhu sabbadukkhā pamuccati.

[v. 362]
Hatthasaññato, pādasaññato,
vācāya saññato, saññatuttamo,
ajjhattarato, samāhito,
eko santusito, tam āhu bhikkhuṃ.

[v. 363]
Yo mukhasaññato bhikkhu, mantabhāṇī, anuddhato,
atthaṃ dhammañ ca dīpeti, madhuraṃ tassa bhāsitaṃ.

[v. 364]
Dhammārāmo, dhammarato, dhammaṃ anuvicintayaṃ,
dhammaṃ anussaraṃ bhikkhu saddhammā na parihāyati.

[v. 365]
Salābhaṃ nātimaññeyya, nāññesaṃ pihayañ care,
aññesaṃ pihayaṃ bhikkhu samādhiṃ nādhigacchati.

[v. 366]
Appalābho pi ce bhikkhu salābhaṃ nātimaññati,
taṃ ve devā pasaṃsanti, suddhājīviṃ, atanditaṃ.

[v. 367]
Sabbaso nāmarūpasmiṃ yassa n’ atthi mamāyitaṃ,
asatā ca na socati, sa ve “bhikkhū” ti vuccati.

[v. 368]
Mettāvihāriyo bhikkhu, pasanno buddhasāsane,
adhigacche padaṃ santaṃ, saṃkhārūpasamaṃ, sukhaṃ.

[v. 369]
Siñca, bhikkhu, imaṃ nāvaṃ, sittā te lahum essati,
chetvā rāgañ ca dosañ ca tato nibbānam ehisi.

[v. 370]
Pañca chinde, pañca jahe, pañca vuttari bhāvaye,
pañcasaṅgātigo bhikkhu “oghatiṇṇo” ti vuccati.

[v. 371]
Jhāya, bhikkhu, mā ca pamādo,
mā te kāmaguṇe bhavassu cittaṃ,
mā lohaguḷaṃ gilī pamatto,
mā kandī “dukkham idan” ti ḍayhamāno.

[v. 372]
N’ atthi jhānaṃ apaññassa, paññā n’ atthi ajhāyato;
yamhi jhānañ ca paññañ ca, sa ve nibbānasantike.

[v. 373]
Suññāgāraṃ paviṭṭhassa, santacittassa bhikkhuno
amānusī ratī hoti, sammā dhammaṃ vipassato.

[v. 374]
Yato yato sammasati khandhānaṃ udayavyayaṃ,
labhatī pītipāmojjaṃ, amataṃ taṃ vijānataṃ;

[v. 375]
tatrāyam ādi bhavati idha paññassa bhikkhuno:
indriyaguttī, santuṭṭhī pātimokkhe ca saṃvaro,
mitte bhajassu kalyāṇe, suddhājīve, atandite,

[v. 376]
paṭisanthāravutt’ assa, ācārakusalo siyā,
tato pāmojjabahulo dukkhass’ antaṃ karissati.

[v. 377]
Vassikā viya pupphāni maddavāni pamuñcati,
evaṃ rāgañ ca dosañ ca vippamuñcetha, bhikkhavo.

[v. 378]
Santakāyo, santavāco, santavā, susamāhito,
vantalokāmiso bhikkhu “upasanto” ti vuccati.

[v. 379]
Attanā coday’ attānaṃ, paṭimāse attam attanā,
so attagutto, satimā, sukhaṃ, bhikkhu, vihāhisi.

[v. 380]
Attā hi attano nātho, attā hi attano gati,
tasmā saññāmay’ attānaṃ, assaṃ bhadraṃ va vāṇijo.

[v. 381]
Pāmojjabahulo bhikkhu, pasanno buddhasāsane,
adhigacche padaṃ santaṃ, saṃkhārūpasamaṃ, sukhaṃ.

[v. 382]
Yo have daharo bhikkhu yuñjati buddhasāsane,
so imaṃ lokaṃ pabhāseti abbhā mutto va candimā.

[colophon]
Bhikkhuvaggo pañcavīsatimo.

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
