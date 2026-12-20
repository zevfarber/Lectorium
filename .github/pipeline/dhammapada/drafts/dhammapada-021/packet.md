# Draft packet — dhammapada-021: Miscellany (Pakiṇṇakavagga, vv. 290–305; Fausbøll 1855 pp. 51–54)

Model of shape and register: dhammapada-001.json (the pilot). Conventions: conventions.md.
76 novel forms (novel-forms.json), 36 known (known-forms.json — reuse their glosses).

## The established text (cut your units from it by script; never retype)

[v. 290]
Mattāsukhapariccāgā passe ce vipulaṃ sukhaṃ,
caje mattāsukhaṃ dhīro sampassaṃ vipulaṃ sukhaṃ.

[v. 291]
Paradukkhūpadhānena yo attano sukham icchati,
verasaṃsaggasaṃsaṭṭho verā so na parimuccati.

[v. 292]
Yam hi kiccaṃ tad apaviddhaṃ, akiccaṃ pana kayirāti,
unnalānaṃ, pamattānaṃ, tesaṃ vaḍḍhanti āsavā.

[v. 293]
Yesañ ca susamāraddhā, niccaṃ kāyagatā sati,
akiccan te na sevanti, kicce sātaccakārino,
satānaṃ, sampajānānaṃ atthaṃ gacchanti āsavā.

[v. 294]
Mātaraṃ, pitaraṃ hantvā, rājāno dve ca khattiye,
raṭṭhaṃ sānucaraṃ hantvā anīgho yāti brāhmaṇo.

[v. 295]
Mātaraṃ, pitaraṃ hantvā, rājāno dve ca sotthiye,
veyyagghapañcamaṃ hantvā anīgho yāti brāhmaṇo.

[v. 296]
Suppabuddhaṃ pabujjhanti sadā gotamasāvakā,
yesaṃ divā ca ratto ca niccaṃ buddhagatā sati.

[v. 297]
Suppabuddhaṃ pabujjhanti sadā gotamasāvakā,
yesaṃ divā ca ratto ca niccaṃ dhammagatā sati.

[v. 298]
Suppabuddhaṃ pabujjhanti sadā gotamasāvakā,
yesaṃ divā ca ratto ca niccaṃ saṃghagatā sati.

[v. 299]
Suppabuddhaṃ pabujjhanti sadā gotamasāvakā,
yesaṃ divā ca ratto ca niccaṃ kāyagatā sati.

[v. 300]
Suppabuddhaṃ pabujjhanti sadā gotamasāvakā
yesaṃ divā ca ratto ca ahiṃsāya rato mano.

[v. 301]
Suppabuddhaṃ pabujjhanti sadā gotamasāvakā,
yesaṃ divā ca ratto ca bhāvanāya rato mano.

[v. 302]
Duppabbajjaṃ durabhiramaṃ, durāvāsā gharā dukhā,
dukkho samānasaṃvāso, dukkhānupatit’ addhagū;
tasmā na c’ addhagū siyā na ca dukkhānupatito siyā.

[v. 303]
Saddho, sīlena sampanno, yasobhogasamappito
yaṃ yaṃ padesaṃ bhajati, tattha tatth’ eva pūjito.

[v. 304]
Dūre santo pakāsenti himavanto va pabbato,
asant’ ettha na dissanti rattikhittā yathā sarā.

[v. 305]
Ekāsanaṃ, ekaseyyaṃ eko caram atandito,
eko damayam attānaṃ vanante ramito siyā.

[colophon]
Pakiṇṇakavaggo ekavīsatimo.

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
