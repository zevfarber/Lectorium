# Draft packet — dhammapada-010: The Rod (Daṇḍavagga, vv. 129–145; Fausbøll 1855 pp. 24–26)

Model of shape and register: dhammapada-001.json (the pilot). Conventions: conventions.md.
120 novel forms (novel-forms.json), 50 known (known-forms.json — reuse their glosses).

## The established text (cut your units from it by script; never retype)

[v. 129]
Sabbe tasanti daṇḍassa, sabbe bhāyanti maccuno;
attānaṃ upamaṃ katvā na haneyya, na ghātaye.

[v. 130]
Sabbe tasanti daṇḍassa, sabbesaṃ jīvitaṃ piyaṃ;
attānaṃ upamaṃ katvā na haneyya, na ghātaye.

[v. 131]
Sukhakāmāni bhūtāni yo daṇḍena vihiṃsati
attano sukham esāno, pecca so na labhate sukhaṃ.

[v. 132]
Sukhakāmāni bhūtāni yo daṇḍena na hiṃsati
attano sukham esāno, pecca so labhate sukhaṃ.

[v. 133]
Mā voca pharusaṃ kañci, vuttā paṭivadeyyu taṃ;
dukkhā hi sārambhakathā, paṭidaṇḍā phuseyyu taṃ.

[v. 134]
Sace neresi attānaṃ kaṃso upahato yathā,
esa papto ’si nibbānaṃ, sārambho te na vijjati.

[v. 135]
Yathā daṇḍena gopālo gāvo pāceti gocaraṃ,
evaṃ jarā ca maccu ca āyuṃ pācenti pāṇinaṃ.

[v. 136]
Atha pāpāni kammāni karaṃ bālo na bujjhati,
sehi kammehi dummedho aggidaḍḍho va tappati.

[v. 137]
Yo daṇḍena adaṇḍesu appaduṭṭhesu dussati,
dasannam aññataraṃ ṭhānaṃ khippam eva nigacchati:

[v. 138]
vedanaṃ pharusaṃ, jāniṃ sarīrassa ca bhedanaṃ,
garukaṃ vāpi ābādhaṃ cittakkhepaṃ va pāpuṇe,

[v. 139]
rājato va upassaggaṃ abbhakkhānañ ca dāruṇaṃ,
parikkhayaṃ va ñātīnaṃ bhogānaṃ va pabhaṃguṇaṃ,

[v. 140]
athav’ assa agārāni aggi ḍahati pāvako;
kāyassa bhedā duppañño nirayaṃ so upapajjati.

[v. 141]
Na naggacariyā, na jaṭā; na paṃkā,
na nāsakā thaṇḍilasāyikā vā,
rajovajallaṃ, ukkuṭikappadhānaṃ
sodhenti maccaṃ avitiṇṇakaṃkhaṃ.

[v. 142]
Alaṃkato ce pi samañ careyya
santo, danto, niyato, brahmacārī,
sabbesu bhūtesu nidhāya daṇḍaṃ,
so brāhmaṇo, so samaṇo, sa bhikkhu.

[v. 143]
Hirīnisedho puriso koci lokasmiṃ vijjati,
yo nindaṃ appabodhati, asso bhadro kasām iva?
Asso yathā bhadro kasāniviṭṭho
ātāpino saṃvegino bhavātha.

[v. 144]
Saddhāya sīlena ca viriyena ca
samādhinā, dhammavinicchayena ca
sampannavijjācaraṇā, patissatā
pahassatha dukkham idaṃ anappakaṃ.

[v. 145]
Udakaṃ hi nayanti nettikā,
usukārā namayantī tejanaṃ,
dāruṃ namayanti tacchakā:
attānaṃ damayanti subbatā.

[colophon]
Daṇḍavaggo dasamo.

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
