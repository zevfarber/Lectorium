# Draft packet — dhammapada-027: The Brahmin (II) (Brāhmaṇavagga, vv. 404–423; Fausbøll 1855 pp. 72–75)

Model of shape and register: dhammapada-001.json (the pilot). Conventions: conventions.md.
90 novel forms (novel-forms.json), 51 known (known-forms.json — reuse their glosses).

## The established text (cut your units from it by script; never retype)

[v. 404]
Asaṃsaṭṭhaṃ gahaṭṭhehi anāgārehi c’ ūbhayaṃ,
anokasāriṃ, appicchaṃ, tam ahaṃ brūmi brāhmaṇaṃ.

[v. 405]
Nidhāya daṇḍam bhūtesu tasesu thāvaresu ca,
yo na hanti, na ghāteti, tam ahaṃ brūmi brāhmaṇaṃ.

[v. 406]
Aviruddhaṃ viruddhesu, attadaṇḍesu nibbutaṃ,
sādānesu anādānaṃ, tam ahaṃ brūmi brāhmaṇaṃ.

[v. 407]
Yassa rāgo ca doso ca, māno makkho ca pātito,
sāsapor iva āraggā, tam ahaṃ brūmi brāhmaṇaṃ.

[v. 408]
Akakkasaṃ, viññāpaniṃ, giraṃ saccaṃ udīraye,
yāya nābhisaje kañci, tam ahaṃ brūmi brāhmaṇaṃ.

[v. 409]
Yo dha dīghaṃ va rassaṃ vā, aṇuṃthūlaṃ, subhāsubhaṃ
loke adinnaṃ nādiyati, tam ahaṃ brūmi brāhmaṇaṃ.

[v. 410]
Āsā yassa na vijjanti asmiṃ loke paramhi ca,
nirāsayaṃ, visaṃyuttaṃ, tam ahaṃ brūmi brāhmaṇaṃ.

[v. 411]
Yassālayā na vijjanti, aññāya akathaṃkathī,
amatogadhaṃ anuppattaṃ, tam ahaṃ brūmi brāhmaṇaṃ.

[v. 412]
Yo dha puññañ ca pāpañ ca, ubho saṃgaṃ upaccagā,
asokaṃ, virajaṃ, suddhaṃ, tam ahaṃ brūmi brāhmaṇaṃ.

[v. 413]
Candaṃ va vimalaṃ, suddhaṃ, vippasannam, anāvilaṃ,
nandībhavaparikkhīṇaṃ, tam ahaṃ brūmi brāhmaṇaṃ.

[v. 414]
Yo imaṃ palipathaṃ, duggaṃ saṃsāraṃ, moham accagā,
tiṇṇo, pāragato, jhāyī, anejo, akathaṃkathī,
anupādāya nibbuto, tam ahaṃ brūmi brāhmaṇaṃ.

[v. 415]
Yo dha kāme pahatvāna anāgāro paribbaje,
kāmābhavaparikkhīṇaṃ, tam ahaṃ brūmi brāhmaṇaṃ.

[v. 416]
Yo dha taṇhaṃ pahatvāna anāgāro paribbaje,
taṇhābhavaparikkhīṇaṃ, tam ahaṃ brūmi brāhmaṇaṃ.

[v. 417]
Hitvā mānusakaṃ yogaṃ dibbaṃ yogaṃ upaccagā,
sabbayogavisaṃyuttaṃ, tam ahaṃ brūmi brāhmaṇaṃ.

[v. 418]
Hitvā ratiñ ca aratiñ ca sītibhūtaṃ, nirūpadhiṃ,
sabbalokābhibhuṃ, vīraṃ, tam ahaṃ brūmi brāhmaṇaṃ.

[v. 419]
Cutiṃ yo vedi sattānaṃ upapattiñ ca sabbaso,
asattaṃ, sugataṃ, buddhaṃ, tam ahaṃ brūmi brāhmaṇaṃ.

[v. 420]
Yassa gatiṃ na jānanti devā, gandhabbamānusā,
khīṇāsavaṃ, arahantaṃ, tam ahaṃ brūmi brāhmaṇaṃ.

[v. 421]
Yassa pure ca pacchā ca majjhe ca n’ atthi kiñcanaṃ,
akiñcanaṃ, anādānaṃ, tam ahaṃ brūmi brāhmaṇaṃ.

[v. 422]
Usabhaṃ, pavaraṃ, vīraṃ, mahesiṃ, vijitāvinaṃ,
anejaṃ, nahātakaṃ, buddhaṃ, tam ahaṃ brūmi brāhmaṇaṃ.

[v. 423]
Pubbenivāsaṃ yo vedī saggāpāyañ ca passati,
atho jātikkhayaṃ patto, abhiññāvosito muni;
sabbavositavosānaṃ, tam ahaṃ brūmi brāhmaṇaṃ.

[colophon]
Brāhmaṇavaggo chabbīsatimo.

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
