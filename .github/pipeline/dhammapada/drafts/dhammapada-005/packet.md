# Draft packet — dhammapada-005: The Fool (Bālavagga, vv. 60–75; Fausbøll 1855 pp. 11–14)

Model of shape and register: dhammapada-001.json (the pilot). Conventions: conventions.md.
123 novel forms (novel-forms.json), 28 known (known-forms.json — reuse their glosses).

## The established text (cut your units from it by script; never retype)

[v. 60]
Dīghā jāgarato rattī, dīghaṃ santassa yojanaṃ,
dīgho bālānaṃ saṃsāro, saddhammaṃ avijānataṃ.

[v. 61]
Carañ ce nādhigaccheyya seyyaṃ, sadisam attano,
ekacariyaṃ daḷhaṃ kayirā, n’ atthi bāle sahāyatā.

[v. 62]
“Puttā m’ atthi, dhanaṃ m’ atthi”, iti bālo vihaññati;
attā hi attano n’ atthi, kuto puttā, kuto dhanaṃ.

[v. 63]
Yo bālo maññatī balyaṃ, paṇḍito vāpi tena so,
bālo ca paṇḍitamānī, sa ve “bālo” ti vuccati.

[v. 64]
Yāvajīvam pi ce bālo paṇḍitaṃ payirupāsati,
na so dhammaṃ vijānāti, dabbī sūparasaṃ yathā.

[v. 65]
Muhuttam api ce viññū paṇḍitaṃ payirupāsati,
khippaṃ dhammaṃ vijānāti, jivhā sūparasaṃ yathā.

[v. 66]
Caranti bālā, dummedhā, amitteneva attanā,
karontā pāpakaṃ kammaṃ, yaṃ hoti kaṭukapphalaṃ.

[v. 67]
Na taṃ kammaṃ kataṃ sādhu, yaṃ katvā anutappati,
yassa assumukho rodaṃ vipākaṃ paṭisevati.

[v. 68]
Tañ ca kammaṃ kataṃ sādhu, yaṃ katvā nānutappati,
yassa patīto, sumano, vipākaṃ paṭisevati.

[v. 69]
Madhuvā maññatī bālo, yāva pāpaṃ na paccati;
yadā ca paccatī pāpaṃ, atha bālo dukkhaṃ nigacchati.

[v. 70]
Māse māse kusaggena bālo bhuñjetha bhojanaṃ,
na so saṃkhatadhammānaṃ kalaṃ nāgghati soḷasiṃ.

[v. 71]
Na hi pāpaṃ kataṃ kammaṃ sajju khīraṃ va muccati,
ḍahan taṃ bālam anveti bhasmācchanno va pāvako.

[v. 72]
Yāvad eva anatthāya ñattaṃ bālassa jāyati,
hanti bālassa sukkaṃsaṃ muddham assa vipātayaṃ.

[v. 73]
Asatam bhāvanam iccheyya purekkhārañ ca bhikkhusu
āvāsesu ca issariyaṃ pūjā parakulesu ca.

[v. 74]
“Mam’ eva kata maññantu gihī pabbajitā ubho,
mam’ eva ativasā assu kiccākiccesu, kismici,”
iti bālassa saṃkappo, icchā māno ca vaḍḍhati.

[v. 75]
“Aññā hi lābhūpanisā, aññā nibbānagāminī,”
evam etaṃ abhiññāya bhikkhu, buddhassa sāvako,
sakkāraṃ nābhinandeyya, vivekam anubrūhaye.

[colophon]
Bālavaggo pañcamo.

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
