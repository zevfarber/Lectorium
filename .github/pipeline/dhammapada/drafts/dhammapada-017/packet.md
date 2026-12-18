# Draft packet — dhammapada-017: Anger (Kodhavagga, vv. 221–234; Fausbøll 1855 pp. 40–42)

Model of shape and register: dhammapada-001.json (the pilot). Conventions: conventions.md.
82 novel forms (novel-forms.json), 39 known (known-forms.json — reuse their glosses).

## The established text (cut your units from it by script; never retype)

[v. 221]
Kodhaṃ jahe, vippajaheyya mānaṃ,
saññojanaṃ sabbam atikkameyya;
tan nāmarūpasmiṃ asajjamānaṃ,
akiñcanaṃ, nānupatanti dukkhā.

[v. 222]
Yo ve uppatitaṃ kodhaṃ rathaṃ bhantaṃ va dhāraye,
tam ahaṃ sārathiṃ brūmi, rasmiggāho itaro jano.

[v. 223]
Akkodhena jine kodhaṃ, asādhuṃ sādhunā jine,
jine kadariyaṃ dānena, saccena alikavādinaṃ.

[v. 224]
Saccam bhaṇe, na kujjheyya, dajjā appasmiṃ yācito;
etehi tīhi ṭhānehi gacche devāna santike.

[v. 225]
Ahiṃsakā ye munayo, niccaṃ kāyena saṃvutā,
te yanti accutaṃ ṭhānaṃ, yattha gantvā na socare.

[v. 226]
Sadā jāgaramānānaṃ, ahorattānusikkhinaṃ,
nibbānaṃ adhimuttānaṃ atthaṃ gacchanti āsavā.

[v. 227]
Porāṇam etaṃ atulaṃ, n’ etaṃ, ajjatanām iva,
nindanti tuṇhīm āsīnaṃ, nindanti bahubhāṇinaṃ,
mitabhāṇinam pi nindanti, n’ atthi loke anindito.

[v. 228]
Na cāhu, na ca bhavissati, na c’ etarahi vijjati
ekantaṃ nindito poso, ekantaṃ vā pasaṃsito.

[v. 229]
Yañ ce viññū pasaṃsanti anuvicca suve suve,
acchiddavuttiṃ, medhāviṃ, paññāsīlasamāhitaṃ,

[v. 230]
nekkhaṃ jambonadasseva, ko taṃ ninditum arahati?
devāpi naṃ pasaṃsanti, brahmunāpi pasaṃsito.

[v. 231]
Kāyappakopaṃ rakkheyya, kāyena saṃvuto siyā;
kāyaduccaritaṃ hitvā kāyena sucaritaṃ care.

[v. 232]
Vacīpakopaṃ rakkheyya, vācāya saṃvuto siyā;
vacīduccaritaṃ hitvā vācāya sucaritaṃ care.

[v. 233]
Manopakopaṃ rakkheyya, manasā saṃvuto siyā;
manoduccaritaṃ hitvā manasā sucaritaṃ care.

[v. 234]
Kāyena saṃvutā dhīrā, atho vācāya saṃvutā,
manasā saṃvutā dhīrā, te ve suparisaṃvutā.

[colophon]
Kodhavaggo sattarasamo.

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
