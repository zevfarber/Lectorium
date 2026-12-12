# Draft packet — dhammapada-003: The Mind (Cittavagga, vv. 33–43; Fausbøll 1855 pp. 7–8)

Model of shape and register: dhammapada-001.json (the pilot). Conventions: conventions.md.
88 novel forms (novel-forms.json), 10 known (known-forms.json — reuse their glosses).

## The established text (cut your units from it by script; never retype)

[v. 33]
Phandanaṃ, capalaṃ cittaṃ, dūrakkhaṃ, dunnivārayaṃ,
ujuṃ karoti medhāvī, usukāro va tejanaṃ.

[v. 34]
Vārijo va thale khitto, okamokata ubbhato,
pariphandat’ idaṃ cittaṃ māradheyyaṃ pahātave.

[v. 35]
Dunniggahassa, lahuno, yatthakāmanipātino
cittassa damatho sādhu; cittaṃ dantaṃ sukhāvahaṃ.

[v. 36]
Sududdasaṃ, sunipuṇaṃ, yatthakāmanipātinaṃ
cittaṃ rakkhetha medhāvī; cittaṃ guttaṃ sukhāvahaṃ.

[v. 37]
Dūraṅgamaṃ, ekacaraṃ, asarīraṃ, guhāsayaṃ
ye cittaṃ saññamessanti, mokkhanti mārabandhanā.

[v. 38]
Anavaṭṭhitacittassa, saddhammaṃ avijānato,
pariplavapasādassa paññā na paripūrati.

[v. 39]
Anavassutacittassa, ananvāhatacetaso,
puññapāpapahīnassa, n’ atthi jāgarato bhayaṃ.

[v. 40]
Kumbhūpamaṃ kāyam imaṃ viditvā,
naṅgarūpamaṃ cittam idaṃ ṭhapetvā,
yojetha māraṃ paññāvudhena,
jitañ ca rakkhe, anivesano siyā.

[v. 41]
Aciraṃ vat’ ayaṃ kāyo paṭhaviṃ adhisessati
chuddho, apetaviññāno, niratthaṃ va kaliṅgaraṃ.

[v. 42]
Diso disaṃ yan taṃ kayirā, verivā pana verinaṃ,
micchāpaṇihitaṃ cittaṃ pāpiyo naṃ tato kare.

[v. 43]
Na taṃ mātā pitā kayirā, aññe vāpi ca ñātakā,
sammāpaṇihitaṃ cittaṃ seyyaso naṃ tato kare.

[colophon]
Cittavaggo tatiyo.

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
