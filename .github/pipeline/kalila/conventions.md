# Conventions — Kalīla wa-Dimna (Arabic)

Set up 2026-12-23 (owner: "Add … Kalila to the mix/queue"; the version was left to us). The Nights' `../nights/reading-conventions.md`
is the parent of this file for vocalising, romanising and glossing Arabic: read it too. Where the two differ, this file wins.

## Which book this is

ʿAbd Allāh ibn al-Muqaffaʿ (d. about 757) put the lost Middle Persian book of the physician Burzōy into Arabic; Burzōy had
made it from Sanskrit animal tales, above all the Pañcatantra. Every later version (Syriac, Greek, Hebrew, Spanish, and the Persian of
Naṣrallāh Munshī and the Anvār-i Suhaylī) goes back to this Arabic. Edition: A. I. Silvestre de Sacy, *Calila et Dimna* (Paris,
1816), the first printed text. **Honesty note** (in the `about` of every chapter's first part, one sentence elsewhere): no
manuscript is older than the thirteenth century, the copies differ widely, and de Sacy's is one late form of the text, put
together from Paris manuscripts; the first preface (ʿAlī ibn al-Shāh, chapter 1) is a later addition.
Why not another edition: Cheikho 1905 prints one manuscript with its gaps and slips; the Persian versions have no
usable pre-1930 critical print, and no voice.

This is **Classical Arabic prose**, not the Nights' Middle Arabic. Irregular forms still happen: vocalise what the text says and
note it. Don't repair.

## The letters (for the readers)

The scan is `source/raw/desacy1816-arabic.pdf` (PDF page = printed page − 1), about 15 lines a page.
- Write what is printed. Bare alif stays `ا`; `أ إ ؤ ئ` only where the hamza is on the page. `ي` is often printed without dots at the end of
  a word (`فى`, `لى`, `بنىّ`): write `ى`.
- **Final ة has two shapes** in this type: the usual one with two dots, and a swash form in which the dots run into the letter
  (`حرفة` 78.8, `مقدمة` p. 2). Both are `ة`. A plain final `ه` has nothing above it (the title is printed `كليله ودمنه`: keep that).
- `آ` (one character) only for a real ʾā (`للآخرة`). The old madda over a long ā before hamza (`اشيآء`, `ورآءه`) is `ا` + U+0653 + `ء`.
- Printed vowel signs, shadda and tanwīn are transcribed; ink specks are not. Show-through from the back of the leaf is faint and reversed.
- Long joining strokes (`قـــال`) are decoration: no kashida in the transcription. De Sacy stretches the word that opens a speech
  or a new step of the story; it is a useful hint for cutting units.
- The eight-pointed ornament is ` * `. The lone word under the last line is the catchword: not transcribed, but it must be the
  next page's first word.

## Establishing a part
Two independent readers, script comparison, disagreements settled on a larger crop, everything logged: the packet gives the steps.

## Corrections
Rule 5b of the pipeline README. A correction is an entry in `emend.json` (`{"id", "ref": "92.9", "print": "<exactly as in the established
line>", "read": "<one or more words, or empty>", "nth": 1, "why": "…"}`); the unit's note opens "The print has X, a misprint for Y,
corrected here." (from the list below: "The print has X; the edition's own list of corrections gives Y."). Doubtful words are kept and noted.

The edition's list (PDF page 286; look at the image again before using an entry), page.line · print → correction:
3.4 يلرم → يلزم · 12.12 اذانه → أذانه · 31.8 خراين → خزاين · 47.8 لنعسه → لنفسه · 55.12 قـل → قال · 76.3 نقرضان → يقرضان · 88.9 وافرو قد → وافر وقد ·
92.7 تعبى → تعباء · 92.9 به لك → به فاجعله لك · 102.14 فتبصىر → فتبصر · 141.15 تنظروا → تنظرون · 147.1 فاتاىم → فاتاهم · 150.5 وتلقينى → وتلقانى ·
155.1 المصيبة → والمصيبة · 156.4 بلعة → بلغة · 164.1 قانه → فانه · 169.12 فغاث → فعاث · 199.5 وطيّتك → وطيبتك (?) · 199.10 ودركته → فادركته ·
203.3 المحتال → المختال (?) · 237.7 من ان → مع ان · 253.7 شفقت → شققت (?)
De Sacy's line numbers may or may not count a heading: find the word.

## The text (`t`)
- Full vocalisation of every word, ours, as in the Nights; keep every sign the page prints (except the madda of `اشيآء`: write أَشْيَاء with
  a plain alif). The build refuses a text that does not strip back to the page.
- **Hamza**: where the page has bare alif, write `ا` + combining U+0654 / U+0655, never `أ`/`إ`; the same for و and ى/ي. Where the page prints
  `أ`, keep `أ`. `python3 hooks.py fix <id>` puts this right by script. Never run NFC on these files.
- No ornament, no kashida. Light modern punctuation is not added (the page has none); say so nowhere.
- Units: one sentence or one clear step, up to about 25 words, never over 40. `"p": true` where the ornament ends a paragraph, where a tale begins or
  ends, and where the speaker of a long exchange changes. A chapter heading is its own unit. Verse, if any, gets `"v": true` with line breaks.
- **Tales inside tales** are the shape of this book. The unit that opens one says in its note who tells it to whom, and the unit that closes it
  says whose story we are back in.

## The other layers
- `tr`: simplified IJMES as in the Nights; `al-` always written and never elided (`wa-al-asadu`); full case endings.
- `l`: structurally transparent; `i`: plain, dignified English, lightly old-fashioned, "you" never "thou". Give `i` on nearly every unit.
- `n`: what a reader needs: who is speaking, the construction that carries the sentence, an old word, a custom. Recurring ones (إذا فجائية, ḥāl
  clauses, "zaʿamū anna", the maṣdar as object) are explained the first few times, then only nudged. Doubt is stated.
- Names: Dabshalīm (the king), Baydabā (the philosopher), Kalīla and Dimna (two jackals, ابن آوى), Shanzaba (the ox, printed شنزبه: 80.1, 80.2, 91.3, 93.2; not Shatraba), Bandaba (the other ox, بندبه), Burzōy, Buzurjmihr, Kisrā
  Anūshirwān. Don't use "Bidpai", "Pilpay" or "Schanzabeh" in the text layers. New names go in the list below when first met.
- Animals: ابن آوى jackal; الشعهر jackal too (say so once: a rare word); الجرذ rat; السنور cat; الغيلم the male tortoise; ابن عرس weasel; البوم owls;
  الحمامة المطوقة the ringdove; اللبوة lioness; الاسوار horseman, archer.
- Moral sayings are the book's point: keep them pointed, never padded.

## Sole source
Only de Sacy's page, and for meaning Lane's *Arabic-English Lexicon*, Hava, Dozy. No modern translation; the old English of
Knatchbull (1819, from this very edition) may be opened to check the sense of a hard sentence, never for wording.

## Glossary
`kalila-glossary.json`, shared by all parts, in the Nights' entry format (morphemic: `و + الـ + أَسَد — asad, lion (m., nom.); 'and the lion'`),
keyed by the vocalised word; every vocalised form gets its own entry. Entries are general to the form and carry no part numbers.
`hooks.py need` offers the Nights' entry for the same vocalised word as a suggestion: use it only after checking it against this sentence,
and drop its "Also (Night …)" tails.

## Voice
Settled: the Nights' Arabic voice (`ar-XA-Chirp3-HD-Achernar`), built by the audio workflow after the push. Pronunciation: Modern Standard Arabic
reading of the vocalised text.

## House renderings (add as they are settled)
زعموا ان — "They say that" · وكيف كان ذلك — "And how was that?" · الفيلسوف — "the philosopher" · اضرب لى مثلا — "Tell me a parable"
Settled in kalila-016: دستاوند Dastāwand · ميون Mayyūn (both vowelled by guess; say so) · المحتال — "schemer" · المتحابّان — "two friends" · قطع بينهما — "part them" ·
على باب الملك — "at the king's gate" · تكلّف — "take upon himself" · القرد — "the ape". Names in final ه (شنزبه, كليله, دمنه) take diptote endings on the ه: -u, -a, -a.
Settled in kalila-018: وما مثل ذلك — “And what is the parable of that?” · الرعية — “the subjects” · الخوار — “bellowing” (lowing in `l`) · الامان — “assurance” · الثعلب — “the fox”.
Settled in kalila-019: الناسك — “the ascetic” · الحجّام — “the barber” (cupper in `l`) · الاسكاف — “the cobbler” · وعل — “ibex” · الاحتيال — “contriving”.
Settled in kalila-020: العلجوم — “the heron” · السرطان — “the crab” · الاسود — “the black snake” (black-snake in `l`) · اجمة — “reedy marsh” where it holds water · الحرمان, الفتنة, الهوى, الفظاظة, الزمان, الخرق —
“deprivation, strife, passion, harshness, the times, ineptitude” · حلى — “jewellery” · غداء — “dinner” · القرعة — “the lot” · اراح من — “rid of” · جبّ — “well” · animals are “he” (the hare “she”).
Settled in kalila-021: حازم — “prudent” (resolute in `l`) · عاجز — “helpless” (incapable in `l`) · كيّس — “shrewd” · اللئيم — “the base man” · قرين, plural قراين — “those about him” · the fish are “she”.
Settled in kalila-022: القملة, البرغوث — “the louse” (she), “the flea” (he) · ذمّة — “pledge” · غدر — “treachery, betray” · السلاطين — “rulers” · السلامة — “well-being” in `l`.
Settled in kalila-023: ريب — “misgiving” · موجدة — “anger” · الفضل — “excellence” · القضاء والقدر — “decree and destiny” · الورطة — “strait” · الحين — “doom” · الصفح — “passing over”.
Settled in kalila-024: وكيل البحر — “the warden of the sea” (agent in `l`) · الطيطوى — “the sandpiper” · ذمّة also “protection”, آمن — “give safety” · طاب نفسا — “give gladly” · الورع — “the scrupulous man”.
Settled in kalila-025: الذكر, الانثى (the sandpipers) — “the cock”, “the hen” (male, female in `l`) · العنقاء — “the ʿAnqāʾ” (she) · السلحفاة — “the tortoise” (she) · اليراعة — “the firefly” · القردة — “the apes” · الخبّ — “trickery”.
Settled in kalila-026: الخَبّ (the man) — “the rogue”, الخِبّ (the quality) — “trickery” · المغفّل — “the simpleton” · منّ — “hundredweight” for a hundred (mann in `l`) · الجرذان — “the rats” · البازى — “the falcon”.
Settled in kalila-027: الفحص — “inquiry” · النميمة — “carrying tales, slander” (tale-bearing in `l`) · المحال — “guile” (miḥāl) · النمر — “the leopard” · الخاصّة — “the king’s circle, those close to the king” (intimates in `l`) · العامّة — “the common people” · النسّاك — “ascetics”.
Settled in kalila-028: الملاءة — “the cloak” · المصوّر — “the painter” · جوّاش العادل — Jawwāsh the Just (vowels by guess; say so) · الفهد — “the cheetah” · العجب — “conceit” · صاحب القضاء — “who held the office of judge” (holder of the judgement in `l`).
Settled in kalila-029: سيّد الجمع — “the head of the assembly” · سيّد الخبّازين — “the chief of the bakers” (lord in `l`) · الشقىّ — “wretch” · على رؤوس الاشهاد — “openly before the witnesses” · السفيه — “the fool” · الحرّاث — “the ploughman” · سيماهم — “their marks”.
Settled in kalila-030: الشعهر — shaʿhar, “the jackal” (vowels by guess; said) · روزبه — Rūzbih, not declined · الكتاب — “the record” (writing in `l`) · سيّد المجلس — “the head of the court” · الظنّ — “suspicion, supposition” · فيج — “runner” · البازيار — “the falconer” · الخصوم — “opponents”.
Settled in kalila-032: الحمامة المطوّقة — “the ringdove” (ring-necked in `l`; she) · سيّدة الحمام — “the chief of the doves” (mistress in `l`) · الصيّاد — “the fowler” (hunter in `l`) · الشرك — “the snare” · العقد — al-ʿaqd (sg.), “the knots” (knotting in `l`) · اخوان الصفاء — “sincere friends” (brothers of purity in `l`) · التواصل — “the bond” · عداوة الجوهر — “enmity of nature” (substance in `l`) · زيرك — Zīrak · سكاوند جين Sakāwand Jīn, داهر Dāhir (vowels by guess; say so).
Settled in kalila-033: ذات النفس — “what is in the heart” (what-belongs-to the self in `l`) · ذات اليد — “what is in the hand” · ماداورت — Mādāwart (vowels by guess; said) · السلّة — “the basket” · الضيف — “the guest” · الادّخار — “hoarding” (storing-up in `l`) · خنزير برّىّ — “wild boar” (wild pig in `l`) · فأس — “pickaxe” (axe in `l`).
Settled in kalila-034: العدم — “want” · الحرص والشره — “greed and craving” (gluttony in `l`) · البرّيّة — “the open country” · الكفاف — “the bare sufficiency” · المروّة — “worth” (manly-worth in `l`) · صاحب الدنيا — “the man who clings to the world” · الاخوان — “brothers” where it stands beside الاصدقاء, “friends”.
Settled in kalila-035: القانص, الصيّاد (the man with the ropes) — “the hunter” · الحبائل — “the snares”, on the tortoise “the bonds” · العريش — “the arbour” · الاساورة — “the horsemen” · اجحار — “burrows” · خلّة — “friendship” · الظبى — “the gazelle” (it) · النوائب — “misfortune” (blows of fortune in `l`).
Settled in kalila-036: رأى (in council) — “judgement” · الجلاء — “leaving our homeland, exile” · الغرّة — “being surprised” (being taken unawares in `l`) · العيون, الجواسيس, الطوالع — “watchers, spies, scouts” · خراج — “tribute” · الرهط — “the small band” · the counsellors are “he”, the troop of crows or owls feminine plural.
Settled in kalila-037: الكراكى — “the cranes” · الارنب — “the hare” (she; Fayrūz) · الفيلة — “the elephants” · الصفرد — “the partridge” (our choice; the bird is uncertain; said) · السنّور — “the cat” (he) · الحكومة — “judgement” · عين القمر — “the Spring of the Moon”.
Settled in kalila-038: تمليك — “making … king” · الترة — “a wrong” (blood-feud word; said) · الحقد — “hatred” · النصل — “the arrow-head” · العريض — “the young goat” · المكرة, المحتالون — “cheats” (schemers in `l`) · الحيلة — “device, contriving” · صاحب رأيه — “the one he turns to for counsel” · الضغينة — “rancour”.
Settled in kalila-039: العدد — “resources” (ʿudad; said) · الشيطان — “the devil” · اللصّ, السارق — “the thief” · الممرق — “the roof-opening” (opening in `l`; sense uncertain; said) · المحال — “a thing that could not be” (muḥāl; said) · الخليل (the lover) — “lover” · العاقل — “man of sense”.
Settled in kalila-040: الجرذ, الفارة — “the rat” (he), “the mouse” (she; “it” while still in the kite’s claws) · السحاب — “the clouds” · الخضوع — “bowing” (submitting in `l`) · البغى — “wrongdoing” · وزراء السوء — “bad ministers” (ministers of evil in `l`; al-sawʾ) · الاثقاب — “holes” · القربان — “offering”.
Settled in kalila-042: ماهر — Māhir · الاطبّاء — “the doctors” · الطلب / الاحتفاظ — “seeking / keeping” · القصّار — “the fuller” · الاتان, الاتانة — “the she-ass” · حرم — “women” (ḥuram; said) · العلمآء — “the learned” · صدقت — “You have spoken truly” · يا سيّد السباع — “O lord of the beasts”.
Settled in kalila-043: ابن عرس — “the weasel” (he) · السمن — “ghee” · العكّاز, العكّازة — “staff” · الجرّة — “jar” · العجلة — “haste” · تثبّت — “make sure” · الاكرة — “ploughmen” · قرّة عين — “a delight to our eyes” (coolness of eye in `l`).
Settled in kalila-044: السنّور — “the cat” (he; Rūmī, vowels by guess; said) · الجرذ — “the rat” (he; Farīdūn) · البلاء — “trial” · موالاة — “befriending” · الحبائل — “the snares” · الخلّة, الخلال — “trait(s)” in `l` · ذو الرأى — “the man of judgement”.
Settled in kalila-045: طامع — “the one who hopes” (hoping for gain in `l`) · مضطرّ — “the one driven by need” (constrained in `l`) · استرسل الى — “be open with” · ارتهن — “hold as a pledge” · صانع — “humour” · عداوة جوهريّة — “enmity of nature” (substance in `l`) · الدهش — “alarm” (bewilderment in `l`).
Settled in kalila-046: فنزة — Fanza (he; -u, -a, -a), بريدون — Barīdūn (vowels by guess; said) · التِرات — “wrongs to avenge”, الوتر — “a wrong” (blood-wrong in `l`) · الموتور — “the wronged man” · الحقد, الاحقاد — “rancour” (“hatred” in 038), الضغائن — “grudges” · الحقود — “full of rancour” · الغادر — “the traitor” (betrayer in `l`) · الفرخ — “the chick” · الحفاظ — “loyalty” · اللعّابون — “showmen”.
Settled in kalila-047: الحازم — “a prudent man” (the resolute one in `l`) · المكاره — “harm” (things hated in `l`) · الواتر, الموتور — “the man who has done a wrong”, “the man he wronged” · ذوو الاوتار — “those who have wrongs to avenge” · الخلال — “qualities” (traits in `l`) · الاخوان — “friends” (brothers in `l`) · النبل — “nobility”.
Settled in kalila-048: الشعهر, ابن آوى — “the jackal” (shaʿhar in `l` of the heading; he) · التألّه — “devoutness” · العفاف — “integrity” · النزاهة — “uprightness” · الزهد — “unworldliness” (renunciation in `l`) · العمّال — “officers” · السلطان — “the ruler” · صاحب السلطان — “a ruler’s companion” · المصانعة — “humouring” · رفق — “skill” (gentle skill in `l`) · المكيدة — “the plot” · الخزائن — “storehouses” (stores in `l`).
Settled in kalila-049: صاحب الطعام — “the keeper of the table” (master of the food in `l`) · راجع — “take back” (come back to in `l`) · التثبّت — “making sure” · التؤدة — “being deliberate” · الاناة — “patience” · التقوى — “the fear of God” · العدول — “upright men” (the just ones in `l`) · العفّة — “integrity” · طابق لحم — “a piece of meat” (cut in `l`) · الحداة — “the kite” (she) · لؤم العهد — “breaking bonds basely” · محل به — “intrigue against” (scheme against in `l`) · الاخلّاء — “friends”.
Settled in kalila-050: ايلاذ Īlādh (the minister), بلاذ Bilādh (the king), ايراخت Īrākht (the queen), جوير Juwayr, كباريون Kibāriyūn (vowels by guess; said), كال Kāl; none takes tanwīn · الحلم — “forbearance” · عبّر — “interpret” · تفسير — “meaning, explain” (explanation in `l`) · ثأر — “revenge” (blood-revenge in `l`) · معاشر البراهمة — “we Brahmans” (companies in `l`) · البختى — “the Bactrian camel” · حوض — “basin”.
Settled in kalila-051: احتجب — “keep hidden” (veil oneself in `l`) · خطّة — “course” · العتاب — “words of reproach” · النازلة — “blow” · سرّى عنه — “be lifted from him” · درج — “casket” · مكلّل — “set about with” (crowned in `l`) · الوزّة — “goose” · البرد — “couriers” · سجد — “bow down” · رؤيا — “dream” (vision in `l`) · هيمون Haymūn, صنجين Ṣanjīn, رهزين Rahzīn, كيدور Kaydūr (places unknown, vowels by guess; said).
Settled in kalila-052: حورقناه Ḥūraqnāh (vowels by guess; said; -u, -a, -a) · الاكليل — “the crown” · الكسوة — “the robe” · الصحفة — “the dish” · ارز بحلاوة — “sweet rice” · مجلس النسآء — “the women’s apartment” (sitting-room in `l`) · الذكر, الانثى (the doves) — “the cock”, “the hen” (male, female in `l`) · الصحارى — “the open country” · يد — “gratitude” earned (hand in `l`) · الندامة — “repentance” · الغيرة — “jealousy” · امضى امرا — “carry out a command”.
Settled in kalila-053: كارة — “load” · البرّ — “goodness” (righteousness in `l`) · الاثم — “wrong” (sin in `l`) · صفر — “empty” · الايدى — “kindnesses” (favours in `l`) · المؤامرة — “consultation” · قرّت عينه — “be glad at heart” (his eye was cooled in `l`) · الحسب — “good family” (worth in `l`) · الندامة also “regret” (of the next world) · محكّم — “having full authority”.
Settled in kalila-054: اللبؤة — “the lioness” (she; labuʾa) · الاسوار — “the horseman” (uswār) · شبلان — “two cubs” · احتقب — “pack behind the saddle” · الورشان — “the wood-pigeon” (he; the bird is uncertain; said) · النسك — “an ascetic’s life” (asceticism in `l`) · كما تدين تدان — “As you deal, so you will be dealt with”.
Settled in kalila-055: الكرخ — al-Karkh · العبرانيّة — “Hebrew” · الحجلة — “the partridge” (she; 037 has الصفرد “the partridge” too) · شاكل — “suit” (be of a kind with in `l`) · تكلّف also “set himself to” · المشية — “walk” · حليم — “a man of sober mind” (forbearing in `l`).
Settled in kalila-056: السائح — “the traveller” · الصائغ — “the goldsmith” · الببر — “the tiger” (he) · الركيّة, البئر — “the pit” (well in `l`) · المعروف — “kindness” · نوادرخت Nawādirakht (vowels by guess; said; -u, -a, -a) · رقى — “say a charm over” · صلب — “crucify” · الحلى — “jewellery” · مآء الورق — “the juice of the leaves” (water in `l`).
Settled in kalila-057: القضآء والقدر — “fate and destiny” (decree in `l`) · العقل — “good sense” (mind in `l`) · ابن الاكّار — “the farmer’s son” (tiller of the soil in `l`) · ابن الشريف — “the nobleman’s son” · ابن التاجر — “the merchant’s son” · الاجتهاد — “hard work” (exertion in `l`) · فرسخ — “a league” (parasang in `l`) · اصحاب المركب — “the owners of the vessel” (masters in `l`) · مطرون Maṭrūn (vowels by guess; said; -u, -a, -a) · مأية is read miʾa.
Settled in kalila-058: فويران Fuwayrān (vowels by guess; said; -u, -a, -a) · البوّاب — “the gatekeeper” · الغلام — “the young man” (youth in `l`) · السائح — “the wandering ascetic” (wanderer in `l`; 056 “the traveller”) · هدهد — “hoopoe” · البرنيّة — “the pot” · الاقاليم — “the climes” · عزّ وجلّ — “the Mighty and Majestic” · الصيّاد — “the fowler” (hunter in `l`) · صاحب الجمال — “the man of beauty”.
Settled in kalila-001: ذو القرنين — “the Two-Horned” (the one of the two horns in `l`) · الاسكندر — “Alexander” · برزويه — Burzuwayhi in `tr` (never declined), “Burzōy” in English · بزرجمهر Buzurjmihr · انوشيروان — anūshīrwān in `tr`, “Anūshirwān” in English · فور — Fūr (with tanwīn) · بهنود بن سحوان — Bahnūd ibn Saḥwān (vowels by guess; said) · راس الاطبّاء — “the chief of the physicians” · وضع (a book) — “compose” · البهايم — al-bahāʾim, with the hamza; other plurals in ـايـ keep the y · العدّة — “equipment, forces” · الحيلة — “device”.
Settled in kalila-002: القنبرة — “the lark” (she) · العقاعق — “the magpies” · الخاصّة والعامّة — “the great and the common people”; of affairs “private”, “public” · الوهدة — “the hollow” · الهاوية — “the pit” · السيرة — “conduct” · الرعيّة — “subjects” · الفيلسوف الفاضل — “excellent philosopher”.
Settled in kalila-003: كفّر — “do homage” · الآذن — “the doorkeeper” · العفّة — “integrity” · العقل — “good sense” (mind in `l`) · الادب — “good breeding” · الانفة — “a proud scorn of what is base” · التوفيق — “God’s favour” (success in `l`) · الروم — Rūm · فسّح — “give leave to speak” (make room in `l`) · المقادير — “what is decreed, fate” · الاقاليم — “the climes”.
Settled in kalila-004: الجبابرة — “mighty rulers” (mighty ones in `l`) · الكراع — “horses” · الغرّة (ghirra) — “heedlessness” · المداراة — “tact” (humouring in `l`) · الحازم اللبيب — “the prudent man of understanding” · اساءت (you, I) — asāʾta, asāʾtu, with the page’s long ā (said) · الفلك — “the sphere, the heavens” · البخل — “avarice” · بلّاغ — “carrier of tales” (said) · الهمّة — “purpose” (resolve in `l`) · نهاية — “enough” (limit in `l`; said) · استكتب وزيرا — “appoint a vizier” · مجلس العدل — “the seat of justice” (sitting-place in `l`) · الدنىّ — “the lowly” · المظالم — “what had been wrongly taken” (wrongs in `l`) · توفيق — “favour” (success in `l`) · the hamza printed as y is kept in كافيته, تكافينى, جزاير.
Settled in kalila-005: السكرة — “drunkenness” · الجبّار والطاغى — “tyrant and oppressor”; الطاغى alone “the tyrant” · الظاهر, الباطن — “outwardly, inwardly” (outside, inside in `l`) · الجدّ والهزل — “earnest and jest” · خزائن — “treasuries” · الاجل — “the term” · وضع also “write”.
Settled in kalila-006: المقصورة — “the private chamber” (closed chamber in `l`) · الورق — “leaves” · الخاصّة (of readers) — “the few” (the select in `l`) · مدبّر (of a ship) — “the captain” · كليله, دمنه keep the plain final h (-ha) · النميمة, ذو النميمة — “tale-bearing, tale-bearer” · المسوح — “robes of hair-cloth” · بيت الحكمة — “the House of Wisdom” · تحكّم — “name your own reward”.
Settled in kalila-007: العقل — “good sense” (mind in `l`) · الادب — “good breeding”, with العلوم “letters” · السوقة — “the common people” · خواصّ الملك — “the men close to the king” · السريرة — “secret thought” (hidden thought in `l`) · الاخاء — “friendship, brotherhood” · الخصال — “qualities” (traits in `l`) · الاشراف — “the nobles” · الجراب — “the bag” · انوشيروان, بزرجمهر diptote · the chapter: “The Sending of Burzōy to the Land of India”.
Settled in kalila-008: فشا — “get out” (of a secret) · اللبيب — “man of understanding” · سعى بـ — “inform against” · التخت — “the chest” · الخزائن — “the treasuries”, with the hamza; ظرايف keeps the y · الامراء — “the princes” (commanders in `l`) · المنصب — “station” · كسرى — “Kisrā” (Anūshirwān).
Settled in kalila-009: البختكان — al-Bakhtakān (vowels by guess; said) · الخاصّ والعامّ — “the few and the many” · الغرض (of a chapter) — “purport” (aim in `l`) · الحسب — “family” (family worth in `l`) · الذكر — “name, memory” (mention in `l`) · غاية الشرف — “the summit of honour” · الخلايق — “character”; خلايق, فضايل keep the y · باب الاسد والثور — “the Chapter of the Lion and the Ox”.
Settled in kalila-010: عرض الكتاب — “the Presentation of the Book” · الفصيح, الفصاحة — “correct (and elegant) speech” · العاقل — “the man of sense” · العلل — “occasions” (pretexts in `l`) · فاز بـ — “keep, make off with, get away with” (win in `l`) · المفاوز — “desert” · اللصّ, السارق — “thief” (robber, thief in `l`) · الاجل — “doom” (appointed term in `l`) · الصحيفة الصفراء — “the yellow sheet” · الهوى — “desire”.
Settled in kalila-011: صاحب الدنيا — “a man of this world” (no blame) · النسك — “an ascetic’s life” (asceticism in `l`) · الخلّة — “trait” in `l` · اقبس — “pass on, share” · القضاء والقدر — “decree and destiny” · الذكر الجميل — “a good name” · خابية — “jar” · هراوة — “cudgel” · عدل — “bale” · رزمة — “bundle” · رفيق, شريك, صاحب (in trade) — “partner” (companion, partner, fellow in `l`) · الخيانة — “betrayal” · الخاين — “the faithless partner” (betrayer in `l`) · وطّن نفسه على — “make up one’s mind to” · غرامة — “making the loss good” · القياس — “comparison” (measure in `l`).
Settled in kalila-012: التزاويق — “ornaments” (decorations in `l`) · الصيّاد (at the water) — “fisherman” (hunter in `l`) · صلة الرحم — “care for one’s kin” (the bond of kinship in `l`) · الهزل (of the book) — “the amusing parts” (jest in `l`) · الغرض — “purpose” · ترجمة — “list (of the chapters)”, and in a chapter heading “by” (the account of in `l`) · the chapter table: “Chapter 1: …”, with the eleventh to nineteenth ordinals in -a in both halves.
Settled in kalila-013: المقاتلة — “the warrior class” · الزمازمة — “the Magians” (Zamāzima in `l`; said) · الآخرة — “the world to come, the next world” · العاجلة — “this hasty world” · الخلال — “things” (four aims of life) · الجاه — “rank” (standing in `l`) · المصدّق المخدوع — “the believer who was fooled” · ايّها الرجل (wife to husband) — “husband” · اللصوص — “thieves” (robbers in `l`) · الكوّة — “the opening” (window in `l`) · شولم — “shawlam” · Burzōy's own account stands without quotation marks; his speech to his soul is in “…”.
Settled in kalila-014: النسك — “the ascetic’s life” (asceticism in `l`) · الصلاح — “goodness” · السرب — “passage” · الجبّ — “water-well” (well in `l`) · التردّد — “wavering”; from the woman’s mouth “dithering” · الصنج — “harp” · الجوهر — “jewels” (one jewel in `l`) · المعاد — “the world to come” (the return in `l`) · صاحب الدنيا — “a man living in this world” · الآذى, وآذى keep the print’s madda (ādhā; said).
Settled in kalila-015: الاخلاط — “humours” · الصفراء, السوداء — “yellow bile, black bile” · التنّين — “dragon” · الجرذان — “rats” · المروّة — “worth” (manly worth in `l`) · الحازم — “prudent” (resolute in `l`) · المتطبّب — “the physician” · الاجل — “the span of our life” (the term in `l`).
