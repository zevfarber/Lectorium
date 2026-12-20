# Draft packet — dhammapada-020: The Path (Maggavagga, vv. 273–289; Fausbøll 1855 pp. 48–51)

Model of shape and register: dhammapada-001.json (the pilot). Conventions: conventions.md.
101 novel forms (novel-forms.json), 58 known (known-forms.json — reuse their glosses).

## The established text (cut your units from it by script; never retype)

[v. 273]
Maggān’ aṭṭhaṅgiko seṭṭho, saccānaṃ caturo padā,
virāgo seṭṭho dhammānaṃ dipadānañ ca cakkhumā.

[v. 274]
Es’ eva maggo, n’ atth’ añño dassanassa visuddhiyā;
etam hi tumhe paṭipajjatha, mārass’ etaṃ pamohanaṃ.

[v. 275]
Etam hi tumhe paṭipannā dukkhass’ antaṃ karissatha;
akkhāto ve mayā maggo aññāya sallasanthanaṃ.

[v. 276]
Tumhehi kiccaṃ ātappaṃ, akkhātāro tathāgatā;
paṭipannā pamokkhanti jhāyino mārabandhanā.

[v. 277]
“Sabbe saṃkhārā aniccā” ti yadā paññāya passati,
atha nibbindatī dukkhe, esa maggo visuddhiyā.

[v. 278]
“Sabbe saṃkhārā dukkhā” ti yadā paññāya passati,
atha nibbindatī dukkhe, esa maggo visuddhiyā.

[v. 279]
“Sabbe dhammā anattā” ti yadā paññāya passati,
atha nibbindatī dukkhe, esa maggo visuddhiyā.

[v. 280]
Uṭṭhānakālamhi anuṭṭhahāno
yuvā; balī, ālasiyā upeto,
saṃsannasaṃkappamano, kusīto,
paññāya maggaṃ alaso na vindati.

[v. 281]
Vācānurakkhī, manasā susaṃvuto,
kāyena ca akūsalaṃ na kayirā;
ete tayo kammapathe visodhaye,
ārādhaye maggaṃ isippaveditaṃ.

[v. 282]
Yogā ve jāyatī bhūrī, ayogā bhūrisaṃkhayo;
etaṃ dvedhāpathaṃ ñatvā bhavāya vibhavāya ca
tath’ attānaṃ niveseyya yathā bhūrī pavaḍḍhati.

[v. 283]
Vanaṃ chindatha, mā rukkhaṃ, vanato jāyatī bhayaṃ;
chetvā vanañ ca vanathañ ca nibbānā hotha, bhikkhavo.

[v. 284]
Yāvaṃ hi vanatho na chijjati
anumatto pi narassa nārisu,
paṭibaddhamano va tāva so,
vaccho khīrapako va mātari.

[v. 285]
Ucchinda sineham attano,
kumudaṃ sāradikaṃ va pāṇinā,
santimaggam eva brūhaya,
nibbānaṃ sugatena desitaṃ.

[v. 286]
“Idha vassaṃ vasissāmi, idha hemantagimhisu”,
iti bālo vicinteti, antarāyaṃ na bujjhati.

[v. 287]
Tam puttapasusammattaṃ, byāsattamanasaṃ naraṃ,
suttaṃ gāmaṃ mahogho va, maccu ādāya gacchati.

[v. 288]
Na santi puttā tāṇāya, na pitā, na pi bandhavā;
antakenādhipannassa n’ atthi ñātīsu tāṇatā.

[v. 289]
Etam atthavasaṃ ñatvā paṇḍito sīlasaṃvuto
nibbānagamanaṃ maggaṃ khippam eva visodhaye.

[colophon]
Maggavaggo vīsatimo.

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
