# Draft packet — dhammapada-016: The Dear (Piyavagga, vv. 209–220; Fausbøll 1855 pp. 38–39)

Model of shape and register: dhammapada-001.json (the pilot). Conventions: conventions.md.
52 novel forms (novel-forms.json), 27 known (known-forms.json — reuse their glosses).

## The established text (cut your units from it by script; never retype)

[v. 209]
Ayoge yuñjam attānaṃ yogasmiñ ca ayojayaṃ,
atthaṃ hitvā piyaggāhī pihet’ attānuyoginaṃ.

[v. 210]
Mā piyehi samāgañchi, appiyehi kudācanaṃ;
piyānaṃ adassanaṃ dukkhaṃ appiyānañ ca dassanaṃ.

[v. 211]
Tasmā piyaṃ na kayirātha, piyāpāyo hi pāpako;
ganthā tesaṃ na vijjanti, yesaṃ n’ atthi piyāppiyaṃ.

[v. 212]
Piyato jāyatī soko, piyato jāyatī bhayaṃ;
piyato vippamuttassa n’ atthi soko, kuto bhayaṃ.

[v. 213]
Pemato jāyatī soko, pemato jāyatī bhayaṃ;
pemato vippamuttassa n’ atthi soko, kuto bhayaṃ.

[v. 214]
Ratiyā jāyatī soko, ratiyā jāyatī bhayaṃ;
ratiyā vippamuttassa n’ atthi soko, kuto bhayaṃ.

[v. 215]
Kāmato jāyatī soko, kāmato jāyatī bhayaṃ;
kāmato vippamuttassa n’ atthi soko, kuto bhayaṃ.

[v. 216]
Taṇhāya jāyatī soko, taṇhāya jāyatī bhayaṃ;
taṇhāya vippamuttassa n’ atthi soko, kuto bhayaṃ.

[v. 217]
Sīladassanasampannaṃ, dhammaṭṭhaṃ, saccavādinaṃ,
attano kamma kubbānaṃ, tañ jano kurute piyaṃ;

[v. 218]
chandajāto anakkhāte manasā ca puṭho siyā
kāme ca appaṭibaddhacitto, “uddhaṃsoto” ti vuccati.

[v. 219]
Cirappavāsiṃ purisaṃ, dūrato sotthim āgataṃ,
ñātimittā suhajjā ca abhinandanti āgataṃ.

[v. 220]
Tath’ eva katapuññam pi, asmā lokā paraṃ gataṃ,
puññāni patigaṇhanti, piyaṃ ñātīva āgataṃ.

[colophon]
Piyavaggo soḷasamo.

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
