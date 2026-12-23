#!/usr/bin/env python3
"""Writes units.json for yorsh-shchetinnikov-a. Rerunnable: `t` is always cut from afa_lib.emended(), never typed.
Each entry = (start, l, i, n). `start` is only a marker: the first words of the unit, looked for in the block
from the previous cut on. A changed source that breaks a marker stops the script. n = None: no note.
The court formulas have one English wording each (the constants below); FORMULAS checks at the end that every
unit holding the Russian formula holds its English. Usage: python3 make_units.py"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
import afa_lib as A

TID = "yorsh-shchetinnikov-a"
src, fixes = A.emended(TID)

# ---------- the formulas: one English wording each ----------
CREW_L = "Musketeer, fighter, crucian-carp-executioner, two handfuls of-small small-fry, thither too of-court-witnesses,"
CREW_I = "The musketeer, the fighter, the crucian carp the executioner, and two handfuls of tiny small fry, along as court witnesses"
SENT_L = " — these the-sovereign’s messengers —"
SENT_I = " — these are the sovereign’s messengers —"
SUMMON_L = "the fish-catfish with big whisker before his-own majesty.”"
SUMMON_I = "The catfish with the big whiskers summons you before his majesty.”"
DEEDS_L = "Moscow deeds, written charters"
DEEDS_I = "Moscow deeds, written charters"
BURN_L = "did-ever-burn our lake Rostov from Peter’s day to Elijah’s day?"
BURN_I = "our Lake Rostov ever burn, from St Peter’s Day to St Elijah’s Day?"
KNOWS_L = "who the ruff knows and kens, that-one without bread dines!"
KNOWS_I = "Anyone who knows the ruff, and knows him well, dines without bread!"
HOPE_L = "The ruff not loses-heart, in God trusts;"
HOPE_I = "The ruff doesn’t hang his head, he trusts in God."

ENTS = [
 ("Ершишко-кропачѝшко",
  "Ruff-wretch-fretful-wretch, ruff-wretch-ruinous-wretch,",
  "That fretful wretch of a ruff, that ruinous wretch of a ruff,",
  "The ruff (ершъ) is a small, bony freshwater fish with sharp spines on its back. The title gives him a full name with a patronymic, like a man of standing: Ершъ Ершовичъ ‘Ruff, son of Ruff’, and a surname, Щетинниковъ, built on щетина ‘bristle’, with сынъ ‘son’ before it, as old official papers wrote names. Afanasyev’s own footnote to the title: «См. выпускъ III, № 15», ‘see part III, no. 15’, where he prints another version, the lawsuit of the bream against the ruff. -ишко is a scornful diminutive, ‘wretched little’, and the teller rhymes on it. Afanasyev’s own footnote: кропачѝшко means «Кропотливой, безпокойной» ‘fussy, restless’. пагубнѝшко is from пагубный ‘ruinous’. Old letters, in every line: ъ after a final consonant is silent; ѣ is read е; і is read и."),
 ("склался на дровнишки",
  "loaded-himself onto the wretched-little-sledge with his-own small little-children;",
  "packed himself onto his poor little sledge along with his small children;",
  "«склался» ‘loaded up, packed himself on’ is a folk reflexive from скласть ‘to put together, to load’. Afanasyev’s own footnote: дровнишки means «Санки» ‘a small sledge’; it is a diminutive of дровни, the plain peasant sledge for hauling wood. Afanasyev’s own footnote on «ребятишкамъ»: «Творительный падежъ множественнаго числа» ‘instrumental plural’. Standard Russian has -ами here (со своими маленькими ребятишками); in northern speech the instrumental plural often sounds like the dative, in -амъ, -имъ. You will meet it again near the end."),
 ("пошелъ онъ въ Камъ-рѣку",
  "went he into the Kam-river, out-of the Kam-river into the Tros-river, out-of the Tros-river into the Kubenskoye lake, out-of the Kubenskoye lake into the Rostov lake,",
  "he went into the Kam River, from the Kam River into the Tros River, from the Tros River into Lake Kubenskoye, from Lake Kubenskoye into Lake Rostov,",
  "Each leg of the road picks up the end of the last: въ + accusative ‘into’, then изъ + genitive ‘out of’. Kubenskoye is a real lake near Vologda, in the north; the Rostov lake is the one on which the old town of Rostov stands (its usual name is Nero). «Камъ-рѣка» may be the Kama; Тросъ-рѣка has not been identified here. The route is a storyteller’s, not a map’s."),
 ("и въ этомъ озерѣ",
  "and in this lake begged-for-himself to-stay one little-night, from one little-night two little-nights, from two little-nights two weeks, from two weeks two months, from two months two years, and from two years he-lived thirty years.",
  "and in that lake he begged leave to stay one night, and after one night two nights, after two nights two weeks, after two weeks two months, after two months two years, and after two years he lived there for thirty.",
  "«выпроситься» ‘to get leave by begging’: вы- marks a result won, -ся that it is for himself. ночка is a small, coaxing ночь ‘night’: the ruff asks for as little as possible. «отъ» + genitive counts on from each stage to the next. After два the noun is in the genitive singular (два года); after тридцать it is genitive plural, and год borrows лѣтъ, literally ‘of summers’. «годовъ» is the other genitive plural, now mostly colloquial."),
 ("Сталъ онъ по всему озеру",
  "Began he over all the lake to-stroll, small and large fish under the dobalo(?) to-jab-from-below.",
  "He took to strolling all over the lake and jabbing the fish, small and large, under the “dobalo” (?).",
  "The question mark in brackets is in the print: Afanasyev was evidently unsure of «добало». Its meaning is unknown to this edition too, and it is left as it stands. «подкалывать» is ‘to jab, to stab from below’, and a ruff has the spines for it: in the version of part III the bream complains to the court that he jabs the fishes’ sides with his bristles. сталъ + imperfective infinitive = ‘began to, took to’; похаживать is ‘to stroll about at one’s ease’. «рыбу» is singular but collective, ‘fish’ in general."),
 ("Тогда мелкая и крупная рыба",
  "Then small and large fish gathered into one circle, and began to-choose for-themselves a judge righteous, the fish-catfish with big whisker:",
  "Then the fish, small and large, gathered in one circle and set about choosing themselves a righteous judge, the catfish with the big whiskers:",
  "«праведную(аго)»: the bracket is Afanasyev’s. The teller says праведную, feminine, following the look of судья ‘judge’, which ends in -а/-я; the bracket supplies the masculine праведнаго (modern праведного), which standard grammar asks for, since the judge is a ‘he’; the voice reads праведного. «рыба-сомъ» ‘fish-catfish’: the teller loves to pin рыба to a fish’s name, before or after it. In «рыбу-сомъ» only рыба changes its case. «сомъ съ большимъ усомъ» rhymes, and will come back like a royal title; усъ is singular in the Russian, ‘a big whisker’. The verbs are plural: ‘small and large fish’ count as many."),
 ("«будь ты, говорятъ",
  "“be you, they-say, our judge.”",
  "“You be our judge,” they say.",
  "«будь» is the imperative of быть ‘to be’, and what someone is to be stands in the instrumental: нашимъ судьей (modern судьёй). «говорятъ» ‘they say’ is dropped into the middle of the speech between commas: the print does this constantly."),
 ("Сомъ послалъ за ершомъ",
  "The catfish sent for the ruff-good man and says:",
  "The catfish sent for the ruff, that good man, and says:",
  "«послать за» + instrumental = ‘to send for’. «добрый человѣкъ» ‘good man’ is a polite form of address between strangers; given to a fish, and to this fish, it is part of the joke. Now the mock trial begins."),
 ("«ершъ, добрый человѣкъ! почему",
  "“ruff, good man! why you of-our lake have-taken-possession?”",
  "“Ruff, my good man! Why have you taken possession of our lake?”",
  "«завладѣть» ‘to take possession of’ governs the instrumental: нашимъ озеромъ. It is the word for seizing property, so the charge is a legal one."),
 ("— Потому, говоритъ",
  "— For-this-reason, he-says, I of-your lake have-taken-possession, that your lake Rostov burned from bottom and to top, from Peter’s day and to Elijah’s day, burned-out it from bottom and to top and became-empty.",
  "“I took possession of your lake,” he says, “because your Lake Rostov was on fire from bottom to top, from St Peter’s Day to St Elijah’s Day; it burned right out from bottom to top and was left deserted.”",
  "The ruff answers: one speaker has «», the other a dash. His defence: the lake burned down, was left empty, and so was free to take. A lake on fire for three weeks is a barefaced lie, and the trial will turn on it: each witness who comes is asked whether the lake ever burned. «потому … что» ‘for this reason, that’ frames the reply to почему. «горѣло» (imperfective) is ‘was burning’, «выгорѣло» (perfective, вы- ‘out’) ‘burned out completely’. «Петровъ день» is the feast of St Peter and St Paul, 29 June, and «Ильинъ день» that of the prophet Elijah, 20 July, both by the old calendar: at the height of summer. «до̀ верху»: the printed accent moves the stress onto the preposition."),
 ("«Не во вѣкъ, говоритъ рыба-сомъ",
  "“Not in an age, says the fish-catfish, our lake not did-ever-burn! is-there at you to that witnesses, " + DEEDS_L + "?”",
  "“Never in all its days,” says the catfish, “has our lake burned! Have you witnesses to that, " + DEEDS_I + "?”",
  "«не гарывало»: a frequentative, from горѣть ‘to burn’, made with -ыва- and о → а in the root. Such verbs, nearly always in the past tense, say that something used to happen, or, with не, that it never once did. Two negatives, «не во вѣкъ … не», only strengthen each other. «крѣпость» is not ‘fortress’ here but the old legal word for a deed, a document that makes a right firm (крѣпкій ‘firm’). «московскія»: drawn up in Moscow, the seat of the sovereign’s offices, and so of the highest authority. «граматы» (modern грамоты) are charters, official papers. These are the proofs of ownership that a Muscovite court would ask for."),
 ("— Есть у меня въ томъ",
  "— There-is at me to that witnesses and " + DEEDS_L + ":",
  "“I have witnesses to that, and " + DEEDS_I + ":",
  "The print has «въ тотъ», a misprint for «въ томъ», corrected here. «есть у меня» ‘there is at me’ is the Russian ‘I have’. «въ томъ свидѣтели» = ‘witnesses in that (matter)’. He promises papers but never shows any: each time, only a witness is named."),
 ("соро́га-рыба на пожарѣ была",
  "the roach-fish at the fire was, eyes singed and to-this-day at her red.”",
  "the roach was at the fire, she singed her eyes, and to this day they are red.”",
  "Afanasyev’s own footnote: соро́га is «Плотица», another name for the roach, citing the 1852 dictionary of regional Russian (Опытъ областнаго великорусскаго словаря, p. 211). The roach really has reddish eyes, and that is the ruff’s trick: he names as witnesses fish that are red or dark by nature (the roach’s eyes, then the perch’s fins, then the dark pike and burbot) and says that the fire did it. Other folk tales explain in earnest how animals came by their colours; here it is false evidence. «запалѝла» is from запалить ‘to set light to’, here ‘to singe’. «понынче» is a folk form, ‘to this day’. «красны» is a short adjective, ‘(are) red’. соро́га is feminine, so this fish is ‘she’."),
 ("И посылаетъ сомъ-рыба",
  "And sends the catfish-fish for the roach-fish.",
  "And the catfish sends for the roach.",
  "The same judge is рыба-сомъ or сомъ-рыба, as the teller pleases."),
 ("Стрѣлецъ, боецъ, карась-палачъ, двѣ горсти мелкихъ молей, туды же",
  CREW_L + " call the roach-fish:",
  CREW_I + ", call the roach:",
  "The court’s officers. «стрѣлецъ» was a musketeer of the old Muscovite standing troops; «боецъ» is ‘a fighter’; «палачъ» is the executioner, and also the man who flogged. Whether the crucian carp (карась) holds all three posts or only the last, the Russian leaves open. Afanasyev’s own footnote: «Моль — мелкая рыба разнаго рода, снятки несушеные», small fish of various kinds, undried smelts (the same dictionary, p. 115). «поняты́хъ» is the genitive plural of понятой, a person called in by the authorities to see that an official act is properly done: not a «свидѣтель», who testifies about the facts. «туды же» (туды is folk for туда ‘thither’) means ‘likewise, along with the rest’. The genitive most likely describes the small fry themselves, as in the third telling, «Семь молей, поняты́хъ людей»; ‘and some court witnesses besides’ is also possible."),
 ("«соро́га-рыба! зоветъ тебя",
  "“roach-fish! summons you " + SUMMON_L,
  "“Roach! " + SUMMON_I,
  "Afanasyev’s own footnote on «величество»: «Въ рукоп. прибавлено: „предъ ершово высочество“», ‘in the manuscript is added: “before the ruff’s highness”’. So in the manuscript the accused has a royal title too, one step below the judge’s majesty. «предъ» + accusative = ‘(to come) before’ someone. «зоветъ» is modern зовёт: the print does not write ё here."),
 ("Соро́га-рыба, не дошедчи",
  "The roach-fish, not having-reached the fish-catfish, bowed.",
  "The roach bowed before she had even reached the catfish.",
  "«дошедчи» is a folk form of the gerund дошедши ‘having reached’ (now usually дойдя). «не дошедчи» + genitive is ‘without having reached’, so she bows from a respectful distance. «кланялась» is imperfective: she was bowing, perhaps again and again."),
 ("И говоритъ ей сомъ",
  "And says to-her the catfish: “be-well, roach-fish, widow honest! " + BURN_L + "”",
  "And the catfish says to her: “Good day to you, roach, honest widow! Did " + BURN_I + "”",
  "«вдова честная» ‘honest, honourable widow’ is a fixed courtesy; the adjective stands after its noun, as often in folk style. «гарывало ли»: ли after the first word makes a yes-or-no question. The judge puts this question to each witness in the same words, as a court clerk would write it down."),
 ("— Не во вѣкъ-то, говоритъ соро́га",
  "— Not in an age indeed, says the roach-fish, not did-ever-burn our lake! —",
  "“Never in all its days,” says the roach, “has our lake burned!”",
  "-то leans on the word before it for emphasis: ‘never, not ever’. The ruff’s own witness speaks against him."),
 ("Говоритъ сомъ-рыба: «слышишь",
  "Says the catfish-fish: “you-hear, ruff, good man! the roach-fish into the eyes has-accused.”",
  "Says the catfish: “Do you hear, ruff, my good man? The roach has accused you to your face.”",
  "«въ глаза» ‘into the eyes’ is the Russian for ‘to someone’s face’. It comes neatly from the fish with the red eyes. «обвинила» is perfective: she has accused, and the thing is done."),
 ("А соро́га тутъ-же",
  "And the roach right-then added: “" + KNOWS_L + "”",
  "And the roach added there and then: “" + KNOWS_I + "”",
  "A rhymed saying: вѣдаетъ / обѣдаетъ. «знаетъ да вѣдаетъ» joins two verbs for ‘knows’; вѣдать now sounds old-fashioned. The tale does not explain it. The sense seems to be that whoever has dealings with the ruff is left the poorer, without even bread to his dinner. Instead of testifying for him, the witnesses speak to his bad name."),
 ("Ершъ не унываетъ, на Бога уповаетъ; «есть",
  HOPE_L + " “there-is after-all at me, he-says, to that witnesses and " + DEEDS_L + ":",
  HOPE_I + " “But I do have witnesses to that,” he says, “and " + DEEDS_I + ":",
  "Another rhyme: унываетъ / уповаетъ. «уповать на» + accusative is a church word, ‘to set one’s hope on’; it sounds pious in the mouth of this swindler. «же» insists: ‘but I do have …’. The whole round now begins again, and you have already read most of it."),
 ("окунь-рыба на пожарѣ",
  "the perch-fish at the fire was, firebrands carried, and to-this-day at him the wings red.”",
  "the perch was at the fire, he carried burning brands, and to this day his fins are red.”",
  "«окунь-рыба … былъ»: рыба is feminine, but the verb is masculine, because окунь ‘perch’ is. (With соро́га-рыба it was «была».) «крылья» is literally ‘wings’, here the fins, which in a perch are indeed red. «головешка» is a charred or smouldering piece of wood."),
 ("Стрѣлецъ, боецъ, карась-палачъ, двѣ горсти мелкихъ молей, туды-же поняты́хъ, — это государскіе посыльщики — приходятъ и говорятъ: «окунь",
  CREW_L + SENT_L + " come and say:",
  CREW_I + SENT_I + " come and say:",
  "«посыльщикъ» is ‘one who is sent’, a messenger; «государскіе» is ‘of the sovereign’, from государь. «это» ‘these are’ is the teller’s aside. With «величество» ‘majesty’, it makes the catfish’s court the sovereign’s own. The print has «туды же» in two words before and «туды-же» with a hyphen here."),
 ("«окунь-рыба! зоветъ",
  "“perch-fish! summons you " + SUMMON_L,
  "“Perch! " + SUMMON_I, None),
 ("И приходитъ окунь-рыба.",
  "And comes the perch-fish.",
  "And the perch comes.", None),
 ("Говоритъ ему сомъ-рыба: «скажи",
  "Says to-him the catfish-fish: “say, perch-fish, " + BURN_L + "”",
  "Says the catfish to him: “Tell me, perch, did " + BURN_I + "”",
  "«скажи» is the perfective imperative of сказать ‘to say, to tell’: one definite answer is wanted. No greeting and no title this time; those are kept for the two ‘widows’, the roach and the pike."),
 ("— Не во вѣкъ-то, говоритъ, наше",
  "— Not in an age indeed, he-says, our lake not did-ever-burn! " + KNOWS_L + " —",
  "“Never in all its days,” he says, “has our lake burned! " + KNOWS_I + "”", None),
 ("Ершъ не унываетъ, на Бога уповаетъ; говоритъ",
  HOPE_L + " he-says to-the-catfish-fish: “there-is after-all at me to that witnesses and " + DEEDS_L + ":",
  HOPE_I + " He says to the catfish: “But I do have witnesses to that, and " + DEEDS_I + ":",
  "In «сомъ-рыбѣ» only рыба takes the dative ending."),
 ("щука-рыба, вдова честная, притомъ не",
  "the pike-fish, widow honest, besides not a squanderer, will-say true truth.",
  "the pike, an honest widow, and no squanderer besides, will tell the plain truth.",
  "«моты́га»: in standard Russian this word is ‘a hoe’, which makes no sense here. It must be the folk word for a squanderer, beside мотать ‘to squander’ and мотъ ‘spendthrift’: a respectable widow who does not waste her goods, and so a witness to be trusted. Afanasyev gives no gloss. «истинная правда» ‘true truth’ is a set phrase: the plain, real truth."),
 ("Она на пожарѣ",
  "She at the fire was, firebrands carried, and to-this-day black.”",
  "She was at the fire, she carried burning brands, and to this day she is black.”",
  "«черна» is a short adjective, feminine, ‘(is) black’; Russian needs no word for ‘is’. The pike’s dark back is the proof this time."),
 ("Стрѣлецъ, боецъ, карась-палачъ, двѣ горсти мелкихъ молей, туды-же поняты́хъ, — это государскіе посыльщики — приходятъ и говорятъ: «щука",
  CREW_L + SENT_L + " come and say:",
  CREW_I + SENT_I + " come and say:", None),
 ("«щука рыба! зоветъ",
  "“pike fish! summons " + SUMMON_L,
  "“Pike! " + SUMMON_I,
  "The print leaves out «тебя» ‘you’ this time, and has «щука рыба» without a hyphen; neither changes the sense."),
 ("Щука-рыба, не дошедчи",
  "The pike-fish, not having-reached the fish-catfish, bowed: “be-well, your majesty!”",
  "The pike bowed before she had even reached the catfish: “Good day to you, Your Majesty!”",
  "The print has «дошечди», a misprint for «дошедчи», corrected here. «здравствуй» ‘be well’ is the familiar singular, although «ваше величество» ‘your majesty’ has the plural ‘your’ of formal address: the pike mixes the two without trouble."),
 ("— Здравствуй, щука-рыба",
  "— Be-well, pike-fish, widow honest, besides indeed you also not a squanderer! says the catfish; " + BURN_L,
  "“Good day to you, pike, honest widow, and no squanderer besides!” says the catfish. “Did " + BURN_I + "”",
  "The judge repeats the ruff’s own description of the witness, as if reading it back from the record."),
 ("Щука-рыба отвѣчаетъ",
  "The pike-fish answers: “not in an age indeed not did-ever-burn our lake Rostov! who the ruff knows and kens, that-one always without bread dines!”",
  "The pike answers: “Never in all its days has our Lake Rostov burned! Anyone who knows the ruff, and knows him well, always dines without bread!”",
  "The pike goes one better than the others: she adds «всегда» ‘always’ to the saying."),
 ("Ершъ не унываетъ, а на Бога",
  "The ruff not loses-heart, but in God trusts; “there-is after-all, he-says, at me to that witnesses and " + DEEDS_L + ":",
  "The ruff doesn’t hang his head, but trusts in God. “But I do have witnesses to that,” he says, “and " + DEEDS_I + ":",
  "«а» after a negative is ‘but rather’: not this, but that."),
 ("налимъ-рыба на пожарѣ",
  "the burbot-fish at the fire was, firebrands carried, and to-this-day he black.”",
  "the burbot was at the fire, he carried burning brands, and to this day he is black.”",
  "The burbot (налимъ) is a dark, smooth, big-mouthed fish of the cod family that lives in fresh water. «чоренъ» is the short masculine beside the pike’s «черна»; modern spelling writes чёрен."),
 ("Стрѣлецъ, боецъ, карась-палачъ, двѣ горсти мелкихъ молей, туды-же понятыхъ",
  CREW_L + SENT_L + " come to the burbot-fish and say:",
  CREW_I + SENT_I + " come to the burbot and say:", None),
 ("«налимъ-рыба! зоветъ",
  "“burbot-fish! summons you " + SUMMON_L,
  "“Burbot! " + SUMMON_I, None),
 ("— Ахъ, братцы!",
  "— Ah, little-brothers! here-take for-you a grivna for the labours and for the dragging-about;",
  "“Ah, brothers! Here’s a grivna for you, for your pains and all this dragging about;",
  "The burbot buys himself off. «нате» is ‘here, take it’, said to several people (to one: на). A «гривна» was by this time ten kopecks; in old Russia it was a much larger sum. «волоки́та», from волочить ‘to drag’, is the old word for the endless dragging-out of a court case, and still means red tape: he pays the officers for their work («труды» ‘labours’) and for being dragged about on a lawsuit. братцы is a friendly diminutive of братъ ‘brother’."),
 ("у меня губы толстыя",
  "at me the lips thick, the belly big, in town not have-ever-been, before judges not have-ever-stood, to-speak not know-how, to-bow truly not can.",
  "I’ve got thick lips and a big belly, I’ve never been to town, never stood before judges, I don’t know how to speak, and bowing, truly, I can’t do.”",
  "«бывалъ» and «стаивалъ» are frequentatives like гарывало (from быть and стоять): with не, ‘have never once been’, ‘have never once stood’. «предъ судьямъ» is the instrumental plural in -амъ again (standard судьями), as in «ребятишкамъ» at the start. «умѣю» is ‘know how to’, «могу» ‘am able to’. «право» here is an adverb, ‘really, truly’. The excuses fit the fish: the burbot does have a wide mouth and a heavy belly. In the version of part III he makes much the same ones to get out of being a court witness."),
 ("Эти государскіе",
  "These the-sovereign’s messengers went home; then they-caught the ruff and put him into the noose....",
  "So these messengers of the sovereign went home; and then the ruff was caught and put in the noose....",
  "The bribe has worked, and the last witness is never heard. «поимали» is an older form of поймали ‘caught’. The plural verbs without a subject, поимали, посадили, mean ‘they (someone) caught, they put’: English turns this into a passive. «петля» is a loop, and so a noose. The verdict itself is never spoken."),
 ("Пошелъ дождь",
  "Went the rain and came-about slush. The ruff out-of the noose then up and jumped-out;",
  "The rain came on, and everything turned to slush. And the ruff up and jumped out of the noose;",
  "Rain ‘goes’ in Russian: «дождь идетъ» ‘it is raining’, and «пошелъ» marks the start. «слякоть» is wet mud or slush: presumably the rain made everything slippery enough for a fish to get away. «да и» before a perfective verb gives the sudden ‘up and did it’."),
 ("пошелъ онъ въ Кубенское",
  "went he into the Kubenskoye lake, out-of the Kubenskoye lake into the Tros-river, out-of the Tros-river into the Kam-river.",
  "he went into Lake Kubenskoye, from Lake Kubenskoye into the Tros River, from the Tros River into the Kam River.",
  "The road of the opening, run backwards."),
 ("Въ Камъ-рѣкѣ идутъ",
  "In the Kam-river go a pike and a sturgeon.",
  "In the Kam River a pike and a sturgeon are going along.",
  "«въ Камъ-рѣкѣ» is the prepositional, ‘in’ (place); «въ Камъ-рѣку» just before was the accusative, ‘into’ (motion). In Russian fish ‘go’ (идти) when they travel up or down a river."),
 ("«Куда васъ чортъ",
  "“Whither you the devil has-carried?” says to-them the ruff.",
  "“Where the devil are you off to?” says the ruff to them.",
  "A rude everyday idiom: ‘where has the devil carried you off to?’ Free again, the ruff cannot hold his tongue, and it is his undoing. «чортъ» is today spelled чёрт."),
 ("Услыхали рыбаки",
  "Heard the fishermen the ruff’s voice thin, and began the ruff to-catch.",
  "The fishermen heard the ruff’s thin voice, and set about catching him.",
  "«ершовъ» is a possessive adjective, made from ершъ with -овъ, like поповъ ‘the priest’s’; Russian surnames in -овъ began this way. «тонкой» (standard тонкій) ‘thin, high’: the unstressed ending spelled as it was said. «ловить» is imperfective, ‘to try to catch’; the next sentence has the perfective «изловили», ‘caught at last’."),
 ("Изловили ерша",
  "They-caught the ruff, ruff-wretch-fretful-wretch, ruff-wretch-ruinous-wretch!",
  "They caught the ruff, that fretful wretch of a ruff, that ruinous wretch of a ruff!",
  "The names of the first line come back to close the circle. They are left in the form they had there, although «ерша» before them is accusative."),
 ("Пришелъ Бродька",
  "Came Brodka — threw the ruff into the boat, came Petrushka — threw the ruff into the wicker-basket.",
  "Along came Brodka and threw the ruff in the boat, along came Petrushka and threw the ruff in the basket.",
  "Each man is there for his rhyme: Бродька / въ лодку, Петрушка / въ плетушку. Петрушка is a homely form of Петръ ‘Peter’; Бродька looks like a pet name of the same kind. «плетушка» is a small wicker basket, from плести ‘to weave’. The dash makes the act instant: he came, and in it went."),
 ("«Наварю, говоритъ",
  "“I-will-boil, he-says, of-fish-soup and indeed will-eat-up.”",
  "“I’ll boil up some fish soup,” he says, “and eat it all up.”",
  "«уха» is a clear fish soup, and the small, bony ruff is prized for it. «ухи» is the genitive after наварить, ‘to boil a good quantity of’. Both verbs are perfective futures: he will do it and finish it."),
 ("Тутъ и смерть",
  "Here also the death the-ruff’s!",
  "And that was the death of the ruff!",
  "«ершова» is the same possessive adjective as in «ершовъ голосъ», now feminine to agree with смерть ‘death’. Neither court nor noose could finish him; a pot of soup does."),
]

# ---------- cut and check ----------
assert len(src["blocks"]) == 1
text, pos = src["blocks"][0]["text"], [0]
assert text.startswith(ENTS[0][0])
for e in ENTS[1:]:
    k = text.find(" " + e[0], pos[-1] + 1)
    assert k > 0, "marker not found: %r" % e[0]
    pos.append(k + 1)
cut = [text[p:q].rstrip(" ") if q else text[p:] for p, q in zip(pos, pos[1:] + [None])]
assert " ".join(cut) == text, "the block does not tile"
sents = []
for t, (_, l, i, n) in zip(cut, ENTS):
    assert l and i and len(A.tokens(t)) < 46, t
    u = {"t": t, "l": l, "i": i}
    if n:
        u["n"] = n
    sents.append(u)

# the same Russian formula always has the same English; the number is how often it must be found
low = lambda s: s.replace("ы̀", "ы́").replace("туды же", "туды-же").replace("понятыхъ", "поняты́хъ")
FORMULAS = [
 ("Стрѣлецъ, боецъ, карась-палачъ, двѣ горсти мелкихъ молей, туды-же поняты́хъ", 4, CREW_L, CREW_I),
 ("это государскіе посыльщики", 3, SENT_L, SENT_I),
 ("рыба-сомъ съ большимъ усомъ предъ свое величество", 4, SUMMON_L, SUMMON_I),
 ("московскія крѣпости, письменныя граматы", 5, DEEDS_L, DEEDS_I),
 ("гарывало ли наше озеро Ростовское съ Петрова дня до Ильина дня?", 3, BURN_L, BURN_I),
 ("кто ерша знаетъ да вѣдаетъ", 3, "who the ruff knows and kens, that-one", "Anyone who knows the ruff, and knows him well,"),
 ("тотъ безъ хлѣба обѣдаетъ", 2, KNOWS_L, KNOWS_I),
 ("Ершъ не унываетъ, на Бога уповаетъ;", 2, HOPE_L, HOPE_I),
 ("вдова честная", 3, "widow honest", "honest widow"),
 ("рыба-сомъ съ большимъ усомъ", 4, "fish-catfish with big whisker", "catfish with the big whiskers"),
 ("ершишко-кропачѝшко, ершишко-пагубн", 1, "ruff-wretch-fretful-wretch, ruff-wretch-ruinous-wretch", "that fretful wretch of a ruff, that ruinous wretch of a ruff"),
]
for ru, count, l, i in FORMULAS:
    us = [s for s in sents if low(ru) in low(s["t"])]
    assert len(us) == count, (ru, len(us))
    for s in us:
        assert l in s["l"] and i in s["i"], (ru, s["l"], s["i"])
seen = {}
for s in sents:
    assert seen.setdefault(low(s["t"]), (s["l"], s["i"])) == (s["l"], s["i"]), s["t"]
# corrections open their unit's note; footnotes 2-7 are in the note of the first unit with the word, 1 in unit 1
for a, b in (("въ тотъ", "въ томъ"), ("дошечди", "дошедчи")):
    assert sum(s.get("n", "").startswith("The print has «%s», a misprint for «%s», corrected here." % (a, b)) for s in sents) == 1
assert len(fixes) == 2
assert "выпускъ III, № 15" in sents[0]["n"]
for f in src["footnotes"][1:]:
    u = [s for s in sents if f["word"] in s["t"]][0]
    assert "Afanasyev’s own footnote" in u["n"], f

units = {
 "title": "Сказка объ Ершѣ Ершовичѣ, сынѣ Щетинниковѣ",
 "titleEn": "The Tale of Ruff Ruffovich Shchetinnikov (first telling)",
 "about": "Tale 32 of the fourth part of Afanasyev’s collection, under its printed title Сказка объ Ершѣ Ершовичѣ, сынѣ Щетинниковѣ; he prints three tellings under this number, and this is the first. The ruff, a small and spiny fish, begs one night in Lake Rostov, stays thirty years, and is brought before the catfish for it: a parody of old Muscovite court procedure, from a satire known in manuscript since the seventeenth century. The 1860 spelling is kept exactly (ѣ, і, the final ъ); the ѣ→е button shows each word as Russian has been spelled since 1918.",
 "sayNames": ["Ёрш", "Кам-реку", "Кам-реки", "Кам-реке", "Трос-реку", "Трос-реки", "Кубенское", "Кубенского", "Ростовское", "Петрова", "Ильина", "Бродька", "Петрушка"],
 "sentences": sents,
}
json.dump(units, open(os.path.join(HERE, "units.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(sents), "units")
