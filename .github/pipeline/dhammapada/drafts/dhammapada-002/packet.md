# Draft packet — dhammapada-002: Heedfulness (Appamādavagga, vv. 21–32; Fausbøll 1855 pp. 5–6)

Model of shape and register: dhammapada-001.json (the pilot). Conventions: conventions.md.
104 novel forms (novel-forms.json), 10 known (known-forms.json — reuse their glosses).

## The established text (cut your units from it by script; never retype)

[v. 21]
Appamādo amatapadaṃ, pamādo maccuno padaṃ;
appamattā na mīyanti, ye pamattā yathāmatā.

[v. 22]
Etaṃ visesato ñatvā appamādamhi paṇḍitā
appamāde pamodanti, ariyānaṃ gocare ratā.

[v. 23]
Te jhāyino, sātatikā, niccaṃ daḷhaparakkamā,
phusanti dhīrā nibbānaṃ, yogakkhemaṃ anuttaraṃ.

[v. 24]
Uṭṭhānavato, satīmato,
sucikammassa, nisammakārino,
saññatassa ca, dhammajīvino,
appamattassa yaso ’bhivaḍḍhati.

[v. 25]
Uṭṭhānen’, appamādena, saññamena damena ca
dīpaṃ kayirātha medhāvī, yaṃ ogho nābhikīrati.

[v. 26]
Pamādam anuyuñjanti bālā, dummedhino janā;
appamādañ ca medhāvī dhanaṃ seṭṭhaṃ va rakkhati.

[v. 27]
Mā pamādam anuyuñjetha, mā kāmaratisanthavaṃ;
appamatto hi jhāyanto pappoti vipulaṃ sukhaṃ.

[v. 28]
Pamādaṃ appamādena yadā nudati paṇḍito,
paññāpāsādam āruyha asoko sokiniṃ pajaṃ,
pabbataṭṭho va bhummaṭṭhe, dhīro bāle avekkhati.

[v. 29]
Appamatto pamattesu, suttesu bahujāgaro,
abalassaṃ vā sīghasso, hitvā yāti sumedhaso.

[v. 30]
Appamādena maghavā devānaṃ seṭṭhataṃ gato;
appamādaṃ pasaṃsanti, pamādo garahito sadā.

[v. 31]
Appamādarato bhikkhu, pamāde bhayadassivā,
saññojanaṃ aṇuṃthūlaṃ sahaṃ aggīva gacchati.

[v. 32]
Appamādarato bhikkhu, pamāde bhayadassivā,
abhabbo parihānāya nibbānass’ eva santike.

[colophon]
Appamādavaggo dutiyo.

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
