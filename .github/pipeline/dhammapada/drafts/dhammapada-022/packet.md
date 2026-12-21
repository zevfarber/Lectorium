# Draft packet — dhammapada-022: Hell (Nirayavagga, vv. 306–319; Fausbøll 1855 pp. 54–56)

Model of shape and register: dhammapada-001.json (the pilot). Conventions: conventions.md.
90 novel forms (novel-forms.json), 50 known (known-forms.json — reuse their glosses).

## The established text (cut your units from it by script; never retype)

[v. 306]
Abhūtavādī nirayaṃ upeti,
yo vāpi katvā na karomīti cāha;
ubho pi te pecca samā bhavanti
nihīnakammā manujā parattha.

[v. 307]
Kāsāvakaṇṭhā bahavo pāpadhammā, asaññatā,
pāpā pāpehi kammehi nirayan te upapajjare.

[v. 308]
Seyyo ayoguḷo bhutto tatto, aggisikhūpamo,
yañ ce bhuñjeyya dussīlo raṭṭhapiṇḍaṃ asaññato.

[v. 309]
Cattāri ṭhānāni naro pamatto
āpajjatī paradārūpasevī:
apuññalābhaṃ, nanikāmaseyyaṃ,
nindaṃ tatīyaṃ, nirayaṃ catutthaṃ.

[v. 310]
Apuññalābho ca gatī ca pāpikā
bhītassa bhītāya ratī ca thokikā,
rājā ca daṇḍaṃ garukaṃ paṇeti;
tasmā naro paradāraṃ na seve.

[v. 311]
Kuso yathā duggahīto hattham evānukantati,
sāmaññaṃ dupparāmaṭṭhaṃ nirayāya upakaḍḍhati.

[v. 312]
Yaṃ kiñci saṭhilaṃ kammaṃ saṃkiliṭṭhañ ca yaṃ vataṃ
saṃkassaraṃ brahmacariyaṃ, na taṃ hoti mahapphalaṃ.

[v. 313]
Kayirañ ce kayirath’ enaṃ, daḷham enaṃ parakkame;
saṭhilo hi paribbājo bhiyyo ākirate rajaṃ.

[v. 314]
Akataṃ dukkataṃ seyyo, pacchā tapati dukkataṃ;
katañ ca sukataṃ seyyo, yaṃ katvā nānutappati.

[v. 315]
Naṅgaraṃ yathā paccantaṃ, guttaṃ, santarabāhiraṃ,
evaṃ gopetha attānaṃ; khaṇo ve mā upaccagā,
khaṇātītā hi socanti nirayamhi samappitā.

[v. 316]
Alajjitā ye lajjanti, lajjitā ye na lajjare,
micchādiṭṭhisamādānā sattā gacchanti duggatiṃ.

[v. 317]
Abhaye bhayadassīno bhaye ca abhayadassino,
micchādiṭṭhisamādānā sattā gacchanti duggatiṃ.

[v. 318]
Avajje vajjamatino vajje ca avajjadassino,
micchādiṭṭhisamādānā sattā gacchanti duggatiṃ,

[v. 319]
Vajjañ ca vajjato ñatvā avajjañ ca avajjato
sammādiṭṭhisamādānā sattā gacchanti suggatiṃ.

[colophon]
Nirayavaggo dvāvīsatimo.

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
