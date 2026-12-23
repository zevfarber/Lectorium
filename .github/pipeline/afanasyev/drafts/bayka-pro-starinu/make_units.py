#!/usr/bin/env python3
"""Writes units.json for bayka-pro-starinu. Rerunnable: `t` is always cut from afa_lib.emended(), never typed.
Each entry = (start, l, i, n). `start` is only a marker: how the unit begins, looked for from the previous cut on.
Usage: python3 make_units.py"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
import afa_lib as A

TID = "bayka-pro-starinu"
ENTS = [
 ("Старину скажу",
  "An old-tale I-will-tell, age-old,\nAge-old, that-never-was:\nAn old-man I-will-tie with an old-woman,\nWith an old-woman, with a crooked-bellied-one.",
  "I’ll tell you a tale of old, old times,\nOf old, old times, that never were:\nI’ll tie an old man to an old woman,\nTo an old woman with a crooked belly.",
  "A song of impossible things, in short lines, many of them rhyming in pairs. старина is ‘old times’, and also the northern singers’ own word for an epic song about them; стародавній doubles the ‘old’ (старо- + давній ‘long past’). Then небывалый, ‘such as never happened’, gives the game away. байка in the title is a yarn. «скажу» and «свяжу» are perfective futures, ‘I will tell’, ‘I will tie together’. «старухою», «кособрюхою» have the older instrumental ending -ою (now -ой); кособрюхая is made of косой ‘slanting, crooked’ and брюхо ‘belly’. The preposition is said again before the describing word («со старухою съ кособрюхою»), a habit of folk verse. Old spelling: the final ъ is silent, ѣ is read е, і is read и; the ‘ѣ’ button shows the modern spelling."),
 ("То вамъ не чудо",
  "That to-you not a wonder, not a curiosity,\nI have-seen wonders more-wondrous than-that:\nIn-the-midst of-the-sea a drying-barn burns,\nOver the clear field a ship runs!",
  "That’s no wonder for you, that’s nothing strange,\nI have seen wonders more wondrous than that:\nIn the midst of the sea a drying barn’s burning,\nOver the open field a ship runs along!",
  "The refrain, which comes back with small changes. «вамъ» is the dative of the person concerned, ‘for you’. видалъ is the ‘have seen in my time’ verb, beside plain видѣлъ ‘saw’. «чуднѣе того» is a comparative with the genitive: ‘more wondrous than that’. «чуда» can be a folk plural (the standard plural is чудеса) or a genitive singular, ‘a wonder’; we take the plural. Sea and land have changed places: овинъ is the barn where sheaves are dried over a fire, so it does easily burn, but not at sea; and a ship is said to ‘run’ (бѣжитъ) when it sails, but not over a field. «чисту полю» has the old short adjective in the dative; чистое поле, the ‘clear’, open field, is a fixed phrase of tale and song."),
 ("То вамъ не чудо",
  "That to-you not a wonder, not a curiosity,\nStill here to-you a wonder more-wondrous than-that:\nIndeed how a doggie a bull-calf bore,\nA little-piglet a little-egg laid!",
  "That’s no wonder for you, that’s nothing strange,\nHere’s one for you more wondrous than that:\nWhy, a little dog gave birth to a bull-calf,\nAnd a little piglet has laid a little egg!",
  "Afanasyev’s own footnote on «ку̀тюшка»: ‘Кутя́ is a dog (Опытъ областнаго великорусскаго словаря [the dictionary of regional Great Russian], p. 98). Variant: «курочка»’, that is, ‘a little hen’. «Ужь какъ» is a singer’s opening, not a question: ‘why, how …!’. «бычка» is the accusative of бычокъ; for a male animal it looks like the genitive. снести яйцо is ‘to lay an egg’. The fond diminutives (кутюшка, поросёночекъ, яичко) make the nonsense sound like a nursery song. This time the line has the singular «чудо»."),
 ("Это вамъ не чудо",
  "This to-you not a wonder, not a curiosity,\nI have-seen wonders more-wondrous than-that:\nPeasants on the street weirs beat,\nWeirs they-beat, they fish catch!",
  "This is no wonder for you, it’s nothing strange,\nI have seen wonders more wondrous than that:\nIn the village street the peasants are staking out weirs,\nThey’re staking out weirs, and they’re catching fish!",
  "Afanasyev’s own footnote on «заѣзки»: ‘Ѣзы are fences of stakes for catching fish (the same dictionary, p. 69)’. заѣзокъ belongs with ѣзъ, ‘weir’; бить ‘to beat’ is said because the stakes are driven into the river bed. Here they are driven into the street. «они» picks up the peasants again. «рыбъ» is an accusative plural that looks like the genitive, as with all living creatures. The print marks the stress ловя̀тъ; the standard stress is ло́вятъ."),
 ("То вамъ не чудо",
  "That to-you not a wonder, not a curiosity,\nI have-seen wonders more-wondrous than-that:\nUnder-the-heavens a bear flies,\nWith-[his]-little-ears, with-[his]-little-paws he-waves,\nWith-[his]-grey little-tail he-keeps-putting-[himself]-right;",
  "That’s no wonder for you, that’s nothing strange,\nI have seen wonders more wondrous than that:\nHigh up under heaven a bear comes flying,\nFlapping his little ears, his little paws,\nAnd steering himself with his little grey tail;",
  "поднебесье is the space ‘under the sky’, where birds and heroes’ falcons fly; по with the dative is ‘through, about in’ it. помахивать and поправливать carry по- and -ива-: ‘to give a wave now and then’, ‘to put right a little, again and again’. What the bear puts right is not said; we take it to be his course, as a bird steers with its tail. «ушками, лапками, хвостикомъ» are instrumentals, the things he does it with, all in the diminutive, for the heaviest beast in the forest."),
 ("На дубу кобыла",
  "On an oak a mare at-a-squirrel barked,\nIn a stall a bitch in harness stands,\nIn a stake-fence a ewe a nest has-woven!",
  "Up in an oak a mare has barked at a squirrel,\nIn a stall there’s a bitch standing in harness,\nIn the stake fence a ewe has built her a nest!",
  "The animals have exchanged their work: the mare does the hunting dog’s, the bitch the horse’s, the ewe the bird’s. злаять is a folk perfective of лаять ‘to bark’; here it takes a direct object, as облаять does when a hound barks at its quarry. «на дубу», «въ запрягу̀», «въ осѣку̀» have the stressed place-ending -у, still regular in въ лѣсу ‘in the forest’; the print marks it on the last two. Afanasyev’s own footnote on «осѣку̀»: ‘Осѣкъ is a fence of stakes dividing the pasture from the meadows or the village from the fields (the same dictionary, p. 145)’. свить гнѣздо, ‘to weave a nest’, is the usual phrase for a bird. сука is the plain word for a female dog."),
 ("И тому чуду",
  "And at-that wonder do-not marvel:\nDown-from a hill a cow on skis slides,\nHaving-spread [her] legs, [her] eyes having-goggled!",
  "Don’t you marvel at that wonder, either:\nDown the hill comes a cow, sliding on skis,\nHer legs spread wide and her eyes popping out!",
  "дивоваться ‘to marvel’ takes the dative: «тому чуду». The imperative ends in the full -ся where the standard language has -сь after a vowel (дивуйтесь); songs keep it for the sake of the line. «и» is ‘even, too’. «разширя» and «выпуча» are short perfective gerunds, ‘having spread’, ‘having goggled’ (standard расширивъ, выпучивъ); such forms live on in set phrases like сломя голову ‘headlong’. They describe the state she is in as she slides."),
 ("И то не чудо",
  "And that not a wonder, not a curiosity,\nI have-seen wonders more-wondrous than-that:\nA son on [his] mother sheaves carted,\nThe young wife in the trace-harness was;\nThe son [his] dear-mother kept-urging-on,\n[His] young wife kept-holding-back-a-little!",
  "And that’s no wonder, that’s nothing strange,\nI have seen wonders more wondrous than that:\nA son was carting his sheaves with his mother for horse,\nAnd his young wife was hitched alongside in the traces;\nThe son kept on urging his dear mother forward,\nAnd kept holding back his young wife!",
  "Now people take the place of beasts. возить на + the prepositional names the draught animal: возить на лошади ‘to cart with a horse’, here «на матери». пристяжь is the harness of a side horse, which runs beside the shaft horse and pulls by traces. A side horse supposes a shaft horse, so the mother, we take it, is between the shafts. She is driven on, while the wife is reined in; the song does not say whether to spare her or because she pulls too eagerly. Afanasyev’s own footnote on «припоню́живалъ»: ‘Compelled (нудилъ), urged on’. Both verbs join при-, a further prefix and -ива-: ‘a bit more, over and over’. «молода жена», «молоду жену» have the short adjective before its noun, as songs do. матушка is the respectful, fond word for a mother, which sharpens the joke."),
 ("Я еще видѣлъ",
  "I also saw a wonder-curiosity:\nFights a daughter-in-law with [her] mother-in-law,\nIn-a-great battle they-fight — with-stirring-sticks,\nWith-spoons they-shot into the clear field;",
  "I saw one more wonder, a strange thing indeed:\nA daughter-in-law is fighting her mother-in-law,\nIt’s a mighty battle they fight — with whisks,\nAnd they fired off spoons into the open field;",
  "сноха is a son’s wife, свекровка (standard свекровь) the husband’s mother: two women under one roof, a stock quarrel of village songs. «Большимъ боёмъ бьются» repeats the root of ‘beat’ in noun and verb, the language of epic battle; after the dash we learn the weapons. мутовка is a stirring stick, traditionally cut from a young tree top with its ring of twig stumps. «мутовками» and «ложками» are instrumentals: they fight with whisks and shoot with spoons, as one shoots with bullets. The tense slides from present to past («бьются … стрѣляли»), as it often does in telling. The print itself puts the two dots on «боёмъ», which moves the stress to the end; the standard form is бо́емъ."),
 ("Устрѣ̀лили татарина",
  "They-shot-down a Tatar dead,\nA caftan off him they-took of-matting,\nA little-sash off him they-took of-bast,\nBoots off him they-took of-birch-bark.",
  "They shot down a Tatar, a dead one,\nThey took off him his caftan of matting,\nThey took off him his sash made of bast,\nThey took off him his boots of birch bark.",
  "The mock battle ends as epic battles do, with a fallen foe and his spoils. The Tatar is the standing enemy of the old Russian epics, from the time of the Mongol-Tatar rule. «татарина мертваго»: with the adjective last, either ‘shot him dead’ or ‘shot one who was dead already’; the second suits a song of nonsense. The spoils are the poorest things there are. рогозяный we take as ‘of рогожа’, coarse matting: other tales in this volume print the word with з, рогоз(ж)у, рогоз(ж)кой, Afanasyev adding the standard ж in brackets. лычаный is ‘of лыко’, the lime bast used for bast shoes, and берестяный ‘of береста’, birch bark. «съ него» is ‘off him’. The print marks the stress Устрѣ̀лили."),
 ("Кто богатъ",
  "Who [is] rich and stingy: beer does-not brew,\nUs lads does-not feed, does-not give-drink,\nTo-that-one will-give God a cat’s sighing,\nA dog’s sobbing.",
  "Whoever is rich and is stingy, and brews no beer,\nAnd won’t feed us good lads or give us a drink,\nGod will give that man a cat’s sighing\nAnd a dog’s sobbing.",
  "The singers turn to their hosts, and it comes out what the song is for. Carol singers going from house to house asked for their treat in much the same way, with a blessing for the open-handed and a threat for the mean. кто …, тотъ … is ‘whoever …, he …’; here the second word stands in the dative, «тому». поить is ‘to give drink to’, the partner of кормить ‘to feed’. «пива не варитъ»: after a negated verb the object is in the genitive; варить, ‘to boil’, is the word for brewing. кошечій (standard кошачій) and собачій are ‘a cat’s’, ‘a dog’s’. «дастъ Богъ» is a plain future, ‘God will give’; a wish would be дай Богъ."),
 ("Небогатому да",
  "To-the-not-rich but open-handed,\nWho beer brews, us lads gives-drink,\nWill-give God in the field increase,\nOn the threshing-floor extra-yield-of-threshing,\nIn the kneading-trough gain,\nOn the table frequent-change-of-dishes.",
  "But the man who’s not rich, yet is open-handed,\nWho brews his beer and gives us good lads a drink,\nGod will give him increase in the field,\nAnd grain over measure on the threshing floor,\nAnd plenty in the kneading trough,\nAnd dish upon dish on the table.",
  "The blessing follows the bread: field, threshing floor, dough, table. тороватый is ‘generous’, the opposite of «скупъ»; «да» here is ‘but’. приплодъ is usually the young born to the livestock; ‘in the field’ it is simply increase. примолотъ is what threshing yields over and above the reckoning (при- ‘in addition’, молотить ‘to thresh’). Afanasyev’s own footnotes: on «спорину̀», ‘Gain’; on «сдвижину̀», ‘A frequent change of dishes’. спорина belongs with спорый, said of work or bread that goes a long way. All four gifts are accusatives after «Дастъ». The print marks the stress on припло́дъ, спорину̀ and сдвижину̀."),
 ("Съ пива съ того",
  "From beer from that got-tipsy the peasant,\nHaving-got-tipsy, himself in the hay-loft lies,\nAt [his] mouth a crumb — one-and-a-half bowls....",
  "On that beer the peasant got pretty tipsy,\nAnd, tipsy, he lies up there in the hayloft,\nBy his mouth there’s a crumb — of a bowl and a half....",
  "The song stops in the middle of its own feast. съ + genitive gives the cause, ‘from, on’ the beer, and again the preposition is said twice. «пріупѝлся» (stress as printed) is упиться ‘to drink oneself drunk’ softened by при-, ‘got pretty tipsy’; «пріупившись» is its gerund. сарай is a shed or barn; in the north also the upper floor over the cattle, where the hay is kept, and «на сараѣ», ‘on’ it, points to that. Afanasyev’s own footnote on «колпака»: ‘Колпа́къ is a large bowl (the same dictionary, p. 88). Compare the beginning of this tale with the epic song printed in Kirsha Danilov (Древнія россійскія стихотворенія [Ancient Russian Poems], p. 317).’ That is the famous early collection of epic songs under Danilov’s name. So the ‘crumb’ is a bowl and a half in size, one last tall story; of what, the song does not say. The four points are the print’s."),
 ("(Записана въ",
  "(Written-down in Arkhangelsk province by-Mr A. Kharitonov.)",
  "(Recorded in Arkhangelsk province by Mr A. Kharitonov.)",
  "The collector’s line. «Записана» is feminine because it agrees with байка (or сказка), understood. Arkhangelsk province lay in the far north, on the White Sea, the country where the old epic songs lived longest. «г.» is short for господиномъ ‘by Mr’, in the instrumental like Харитоновымъ, the person by whom it was done. The same collector gave Afanasyev several other tales in this volume."),
]
ABOUT = ("Tale 38 of the fourth part of Afanasyev’s collection, under its printed title Байка про старину стародавнюю: a nonsense song from the far North, in which a ship runs over a field, a bear flies and a cow comes downhill on skis. "
 "At the end the singers curse the stingy host and bless the one who brews them beer. "
 "The 1860 spelling is kept exactly (ѣ, і, the final ъ); the ѣ→е button shows each word as Russian has been spelled since 1918.")

src, fixes = A.emended(TID)
units, e = [], 0
for b in src["blocks"]:
    t, starts = b["text"], []
    pos = 0
    while e < len(ENTS) and t.find(ENTS[e][0], pos) >= 0:
        at = t.find(ENTS[e][0], pos)
        starts.append((at, ENTS[e])); pos = at + 1; e += 1
    assert starts and starts[0][0] == 0, t[:60]
    ends = [s[0] for s in starts[1:]] + [len(t)]
    for (a, x), z in zip(starts, ends):
        u = {"t": t[a:z].strip(), "l": x[1], "i": x[2], "n": x[3]}
        for f in ("l", "i"):
            assert u[f].count("\n") == u["t"].count("\n"), (f, u["t"][:40])
        units.append(u)
assert e == len(ENTS)
json.dump({"title": "Байка про старину стародавнюю", "titleEn": "A Yarn of Old, Old Times", "about": ABOUT,
           "sayNames": ["кутюшка", "заезки", "осеку", "запрягу", "припонюживал", "рогозяный", "спорину", "сдвижину", "Харитоновым"], "sentences": units},
          open(os.path.join(HERE, "units.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
g = json.load(open(os.path.join(A.ROOT, "afanasyev-glossary.json"), encoding="utf-8"))["glossary"]
new = {}
for n, u in enumerate(units, 1):
    for x in A.tokens(u["t"]):
        k = A.word_key(x)
        if k not in g and n not in new.setdefault(k, []):
            new[k].append(n)
json.dump(new, open(os.path.join(HERE, "novel-forms.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(units), "units,", len(new), "new forms")
