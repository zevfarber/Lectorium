#!/usr/bin/env python3
"""Writes units.json and novel-forms.json for starukha-govorukha. Rerunnable: `t` is always cut from
afa_lib.emended(), never typed. Each entry = (start, l, i, n). `start` is only a marker: how the unit begins,
looked for from the previous cut on.
Usage: python3 make_units.py"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
import afa_lib as A

TID = "starukha-govorukha"
ENTS = [
 ("И день",
  "Both day, and night the old-woman grumbles, how at her the tongue not will-begin-to-ache?",
  "Day and night the old woman grumbles; how is it her tongue doesn’t ache?",
  "говоруха in the title is ‘talker, chatterer’, from говорить ‘to talk’, and rhymes with старуха ‘old woman’: the tale is full of such chimes. «И день, и ночь» ‘both day and night’: и … и is ‘both … and’, and the nouns stand in the accusative for how long. ворчитъ ‘grumbles’ is the lively present, which you will meet constantly here. «у ней» ‘at her’ = ‘her’: the owner of a part of the body often stands with у. заболитъ is perfective, ‘will begin to ache’. Old spelling, which you will meet in every line: ъ after a final consonant is silent, and ѣ is said like е; the ‘ѣ’ button shows the modern spelling."),
 ("а все на",
  "but all at the stepdaughter: both not clever, and not shapely!",
  "And it’s always at the stepdaughter: she’s not clever, and she’s not comely!",
  "«все на падчерицу» ‘all the time at the stepdaughter’: the verb ворчитъ is carried over, with на + accusative for the one it is aimed at; все is modern всё, here ‘always’. The old woman’s complaints are given in her own words, without quotation marks. умна, статна are short forms of the adjectives умный ‘clever’ and статный ‘well-built, shapely’."),
 ("пойдетъ и прійдетъ",
  "will-go and will-come, will-stand and will-sit — all not so, not to-the-point!",
  "If she goes or comes, if she stands or sits, it’s all wrong, all out of place!",
  "Four perfective futures for what happens again and again: ‘let her go, let her come …’. «не впопадъ» ‘not to the point, amiss’: впопадъ is from попасть ‘to hit (the mark)’. The capital letter is missing after the exclamation mark, as often in this print."),
 ("съ утра до",
  "from morning till evening like a wound-up gusli.",
  "From morning till evening she’s like a gusli wound up to play.",
  "гусли is the old Russian plucked psaltery, a zither laid across the knees; the word is plural, so заведенныя (modern заведённые) ‘wound up, set going’ is plural too. The comparison is of a thing once started that will not stop; the participle is from завести, which is said of winding up a clock or a musical box, and also of striking up a song (завести пѣсню). We take it as ‘wound up’; ‘struck up’ would suit it nearly as well."),
 ("Надоѣла мужу",
  "She-has-become-tiresome to-the-husband, has-become-tiresome to-all, even from the yard run!",
  "Her husband was sick of her, everyone was sick of her; it was enough to make you run away from home!",
  "«надоѣла» + dative: ‘she has wearied (someone)’, so мужу and всѣмъ are the people who suffer. «хоть … бѣжи» ‘(it is) enough to make one run’: хоть with an imperative says how far things have gone. бѣжи is the folk imperative of бѣжать ‘to run’ (standard бѣги). дворъ is the yard, and so the whole homestead."),
 ("Запрёгъ старикъ",
  "Harnessed the old-man the horse, planned into town millet to-cart, and the old-woman shouts:",
  "The old man harnessed the horse, meaning to cart millet to town, and the old woman shouts:",
  "The verb before its subject, «Запрёгъ старикъ», is the storyteller’s order. затѣялъ ‘took it into his head, planned’. просо is ‘millet’, a common porridge grain; везть is a by-form of везти ‘to cart’."),
 ("«бери и падчерицу",
  "“take also the stepdaughter, drive-her even into the dark forest, even onto the way, onto the road, only from my neck off!”",
  "“Take the stepdaughter too! Drive her to the dark forest if you like, or out on the highway, on the road, only get her off my neck!”",
  "хоть …, хоть … ‘be it … or …’: she does not care which. «путь, дорога» are two words for ‘road’, a fixed pair in folk speech. «съ моей шеи долой» ‘off my neck’: a dependant who has to be fed ‘sits on one’s neck’ in Russian."),
 ("Старикъ повёзъ.",
  "The old-man drove-her-off.",
  "The old man drove off with her.",
  "повёзъ ‘set off carting (her)’: по- marks the start of the journey."),
 ("Дорога дальняя",
  "The road [is] far, hard, all pinewood and bog, where to-throw-down the girl?",
  "The road is long and hard, nothing but pinewood and bog; where is he to leave the girl?",
  "«все» (modern всё) ‘all the way, nothing but’. боръ is a pine forest on dry ground, болото ‘bog’. «гдѣ кинуть» ‘where to throw down, abandon’: a bare infinitive in a question asks what one is to do. дѣвка ‘girl’ is the plain village word."),
 ("Видитъ:",
  "He-sees: stands a little-hut on hen’s little-legs, with-a-pie propped-up, with-a-pancake covered, stands — keeps-turning-about.",
  "He sees a little hut standing on hen’s legs, propped up with a pie, roofed with a pancake; it stands there, turning round and round.",
  "The hut on hen’s legs is Baba Yaga’s in other tales; here no witch lives in it. «пирогомъ подперта, блиномъ накрыта» ‘propped with a pie, covered with a pancake’: two instrumentals of the thing used, each with a short passive participle. The stress marks in стоѝтъ are the printer’s: стои́тъ ‘stands’, not сто́итъ ‘costs’. перевертывается (modern перевёртывается) is properly ‘turns over’; since the hut goes on standing, we take it as ‘turns about’ on its legs."),
 ("Въ избушкѣ, подумалъ",
  "In the little-hut, he-thought, better to-leave the daughter, set-down her, gave of-millet for porridge, struck on the horse and rolled-off out-of sight.",
  "“Better to leave my daughter in the hut,” he thought. He set her down, gave her some millet for porridge, whipped up the horse, and rolled away out of sight.",
  "His thought is printed without quotation marks. She is his own daughter (дочь) and the old woman’s stepdaughter. «проса» is the genitive of a portion, ‘some millet’. «ударилъ по лошади» ‘struck at the horse’ = ‘whipped it up’. укатилъ, from катить ‘to roll’, is ‘drove off fast’. виду is a genitive in -у: «изъ виду» ‘out of sight’."),
 ("Осталась дѣвка",
  "Was-left the girl alone; she-pounded millet, cooked of-porridge much, but to-eat there-is-no-one.",
  "The girl was left alone. She pounded the millet and cooked a great deal of porridge, but there was no one to eat it.",
  "The на- of натолкла and наварила says ‘a quantity of’, with the genitive (проса, каши). Millet is pounded in a mortar to take off the husk. «ѣсть некому» ‘there is no one to eat’: некому is the dative of the person who is not there."),
 ("Пришла ночь",
  "Came a night long, eerie; to-sleep — the sides you-will-lie-sore, to-look — the eyes you-will-look-out, a word to-say there-is-no-one with, and [it is] dreary, and frightening!",
  "Night came, long and eerie. Sleep, and you’ll lie till your sides are sore; watch, and you’ll stare till your eyes give out; there’s no one to say a word to, and it’s dreary, and it’s frightening!",
  "The adjectives come after the noun, as in song: «ночь длинная, жуткая». «бока пролежишь», «глаза проглядишь»: про- here is ‘wear out by doing’, lying one’s sides sore, looking one’s eyes out; the ‘you’ is anyone. The two halves are built alike. «сло́ва молвить не съ кѣмъ» ‘there is no one with whom to say a word’: the accent marks the genitive сло́ва, not the plural слова́."),
 ("Стала она",
  "Stepped she onto the threshold, opened the door to the forest and calls:",
  "She went and stood on the threshold, opened the door to the forest, and calls:",
  "«Стала … на порогъ» with the accusative is ‘took her stand on’, a movement. In folk belief the threshold is the line between the house and what is outside it. зовётъ ‘calls’ is the lively present after two pasts."),
 ("«кто въ лѣсѣ",
  "“who [is] in the forest, who in the dark — come to me to-be-a-guest!”",
  "“Whoever’s in the forest, whoever’s in the dark, come and be my guest!”",
  "«кто въ лѣсѣ, кто въ тёмномъ» ‘whoever is in the forest, in the dark one’: noun and adjective of one phrase are set side by side, each with its own кто, as in a song. The usual form after въ is лѣсу; the tale has лѣсѣ. приди is the perfective imperative, ‘come (this once)’. гостевать ‘to stay as a guest’, from гость."),
 ("Лѣшій откликнулся",
  "The forest-spirit answered, turned-himself into-a-fine-fellow, into-a-Novgorod merchant, came-running and a little-present brought.",
  "The leshy answered. He turned himself into a fine young fellow, a merchant of Novgorod, came running, and brought a little present.",
  "лѣшій, from лѣсъ ‘forest’, is the forest’s own spirit of Russian belief, its master, who leads travellers astray and can take any shape. Afanasyev’s own footnote on «скинулся»: ‘Прикинулся, оборотился’, took the form of, turned into; what he turns into is in the instrumental: молодцомъ, купцомъ. откликнулся is ‘answered a call’. Novgorod was the great trading city of the north; its merchants are figures of wealth in the old songs."),
 ("Нынче придётъ",
  "Today he-will-come — will-chat-a-while, tomorrow will-come — a gift will-bring; he-got-into-the-habit, carried-in so-much, that to-put there-is-nowhere!",
  "Today he comes and has a chat, tomorrow he comes and brings a gift; he made a habit of it, and carried in so much that there was nowhere to put it!",
  "Two footnotes of Afanasyev’s: «покалякаетъ» is ‘Поболтаетъ, поговоритъ’, will chat, will talk a while; «увадился» is ‘Повадился’, got into the way of coming. The perfective futures stand for what happens day after day. гостинецъ is a present brought by a guest or from a journey, often sweets. наносилъ, with на- again, ‘brought in a quantity’. «дѣвать некуда» ‘there is nowhere to put (it)’."),
 ("А старуха-говоруха",
  "And the old-woman-chatterer indeed got-lonely without the stepdaughter, in the hut at her it-became quiet, on the belly [it is] sickening, the tongue dried-up.",
  "And the chattering old woman began to miss her stepdaughter: it had gone quiet in her hut, her belly felt sick, her tongue had dried up.",
  "Here the title comes into the tale. Afanasyev’s own footnote on «скучила»: ‘Соскучилась’, grew bored and lonely; she misses having someone to scold. «стало тихо», «тошно» are impersonal: ‘it became quiet’, ‘it is sickening’; «на животѣ», ‘on the belly’, is where she feels it. The tongue that never ached at the beginning has dried up for want of use."),
 ("«Ступай, мужъ",
  "“Go, husband, for the stepdaughter, from the bottom of-the-sea her get, out-of the fire snatch!",
  "“Go, husband, and fetch my stepdaughter; get her from the bottom of the sea, snatch her out of the fire!",
  "«за» + instrumental is ‘to fetch’. достань, выхвати are perfective imperatives, orders to get it done. The bottom of the sea and the fire are a formula: ‘fetch her, cost what it may’. The old man left her in a forest, and the old woman does not even ask where."),
 ("я стара",
  "I [am] old, I [am] frail, after me to-look there-is-no-one.”",
  "I’m old, I’m frail, there’s no one to look after me.”",
  "стара and хила are short forms, ‘old’ and ‘sickly, frail’. «за мной походить» is ‘to go about after me’, that is, to tend, look after; «некому» again, ‘there is no one to’."),
 ("Послушался мужъ;",
  "Obeyed the husband; came-home the stepdaughter, and as she-opened the chest and hung-out the goods on a little-rope from the hut to the gates, —",
  "The husband did as he was told. The stepdaughter came home, and when she opened her chest and hung out her goods on a line from the hut to the gate,",
  "The journey back is told in one word, пріѣхала ‘arrived (by cart)’. «да какъ … да …» ‘and when … and …’: the main clause comes after the dash. сундукъ is the chest that holds a girl’s clothes and linen. развѣсила ‘hung out here and there’. добро is ‘goods, property’, the noun. веревочкѣ (modern верёвочке) is the diminutive of верёвка ‘rope’. воротъ is the genitive of ворота ‘gate’, a word with no singular."),
 ("старуха было",
  "the old-woman had-just opened-wide the mouth, wanted in-her-own-way to-meet-her, but as she-saw — the little-lips folded, under the holy-ones the guest seated, and began to-honour her and to-keep-saying:",
  "the old woman had her mouth wide open already, meaning to greet her in her own fashion; but when she saw it all she folded up her lips, sat her guest down under the icons, and began to make much of her, saying over and over:",
  "«было» after старуха is a particle with a past verb: the thing was begun and came to nothing, ‘she had just opened her mouth, but …’. «по своему» (now written по-своему) ‘in her own way’: with scolding. губки is the diminutive of губы ‘lips’: she shuts them primly. Afanasyev’s own footnote on «святые»: ‘Иконы (т. е. въ передній уголъ)’, the icons, that is, in the front corner, the place of honour in the hut. величать is ‘to call by an honourable name, to honour’. гостью: the stepdaughter is now ‘a guest’."),
 ("чего изволишь",
  "what do-you-wish, my lady?",
  "“What is your pleasure, my lady?”",
  "изволить is the verb a servant uses to a master, ‘to be pleased to, to wish’, with чего in the genitive. сударыня ‘madam, my lady’ is the feminine of сударь ‘sir’. The words are printed without quotation marks. The tale ends here, on her new voice, with no closing formula."),
 ("(Записана",
  "(Written-down in Kursk province.)",
  "(Taken down in Kursk province.)",
  "The collector’s line. «Записана» ‘written down’ agrees with сказка ‘tale’. Kursk province (губернія) lay in southern Russia. The second telling of Morozko, printed just before this tale, comes from the same province. The collector is not named."),
]
ABOUT = "Tale 43 of the fourth part of Afanasyev’s collection, from Kursk province. An old woman scolds her stepdaughter day and night, until her husband takes the girl away and leaves her in a hut in the forest, where she calls into the dark for company. The 1860 spelling is kept exactly (ѣ, і, the final ъ); the ѣ→е button shows each word as Russian has been spelled since 1918."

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
        u = {"t": t[a:z].strip(), "l": x[1], "i": x[2]}
        if x[3]:
            u["n"] = x[3]
        units.append(u)
assert e == len(ENTS)
json.dump({"title": "Старуха-говоруха", "titleEn": "The Chattering Old Woman", "about": ABOUT,
           "sayNames": [], "sentences": units},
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
