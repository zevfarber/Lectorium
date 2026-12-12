# Draft packet — dhammapada-006: The Wise (Paṇḍitavagga, vv. 76–89; Fausbøll 1855 pp. 14–16)

Model of shape and register: dhammapada-001.json (the pilot). Conventions: conventions.md.
116 novel forms (novel-forms.json), 28 known (known-forms.json — reuse their glosses).

## The established text (cut your units from it by script; never retype)

[v. 76]
Nidhīnaṃ va pavattāraṃ, yaṃ passe vajjadassinaṃ,
niggayhavādiṃ, medhāviṃ, tādisaṃ paṇḍitam bhaje;
tādisam bhajamānassa seyyo hoti, na pāpiyo.

[v. 77]
Ovadeyy’, anusāseyya, asabbhā ca nivāraye;
sataṃ hi so piyo hoti, asataṃ hoti appiyo.

[v. 78]
Na bhaje pāpake mitte, na bhaje purisādhame;
bhajetha mitte kalyāṇe, bhajetha purisuttame.

[v. 79]
Dhammapīti sukhaṃ seti vippasannena cetasā,
ariyappavedite dhamme sadā ramati paṇḍito.

[v. 80]
Udakaṃ hi nayanti nettikā,
usukārā namayanti tejanaṃ,
dāruṃ namayanti tacchakā:
attānaṃ damayanti paṇḍitā.

[v. 81]
Selo yathā ekaghano vātena na samīrati,
evaṃ nindāpasaṃsāsu na samiñjanti paṇḍitā.

[v. 82]
Yathāpi rahado gambhīro, vippasanno, anāvilo,
evaṃ dhammāni sutvāna vippasīdanti paṇḍitā.

[v. 83]
Sabbattha ve sappurisā vajanti,
na kāmakāmā lapayanti santo,
sukhena phuṭṭhā athavā dukhena
na uccāvacaṃ paṇḍitā dassayanti.

[v. 84]
Na attahetu, na parassa hetu
na puttam icche, na dhanaṃ, na ratthaṃ,
na iccheyya adhammena samiddhim attano,
sa sīlavā, paññavā, dhammiko siyā.

[v. 85]
Appakā te manussesu, ye janā pāragāmino;
athāyaṃ itarā pajā tīram evānudhāvati.

[v. 86]
Ye ca kho sammadakkhāte dhamme dhammānuvattino,
te janā pāram essanti, maccudheyyaṃ suduttaraṃ.

[v. 87]
Kaṇhaṃ dhammaṃ vippahāya sukkaṃ bhāvetha paṇḍito;
okā anokaṃ āgamma viveke, yattha dūramaṃ,

[v. 88]
tatrābhiratim iccheyya hitvā kāme akiñcano,
pariyodapeyya attānaṃ cittaklesehi paṇḍito.

[v. 89]
Yesaṃ sambodhiaṅgesu sammā cittaṃ subhāvitaṃ,
ādānapaṭinissagge anupādāya ye ratā,
khīṇāsavā, jutīmanto, te loke parinibbutā.

[colophon]
Paṇḍitavaggo chaṭṭho.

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
