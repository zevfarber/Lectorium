#!/usr/bin/env python3
"""Writes units.json for yorsh-shchetinnikov-c. Rerunnable: `t` is always cut from afa_lib.emended(), never typed.
Each entry = (start, l, i, n). `start` is only a marker: how the unit's first line begins, looked for from the
previous cut on. l and i must have as many lines as the Russian. n = None: no note.
At the end: REPEATS checks that a Russian line that comes back has one English wording (exceptions listed).
Usage: python3 make_units.py"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
import afa_lib as A

TID = "yorsh-shchetinnikov-c"
src, fixes = A.emended(TID)

DATE = ("Of-1729 the-year, of-the-month of-September, of-the-16th day",
 "In the year 1729, in the month of September, on the 16th day,",
 "This is Afanasyev’s third telling (his «c») of the tale of the ruff, the small spiny fish who talks his way into a lake that is not his. It is almost all in loose rhymed verse, but it opens with a date, like an official document. The numbers are read as words, тысяча семьсот двадцать девятого года ‘of the thousand seven hundred twenty-ninth year’ and шестнадцатого числа ‘of the sixteenth day’. Everything is in the genitive, which is how Russian says when a thing happened. «число» is ‘number’, and also the day of the month. Old letters, in every line: ъ after a final consonant is silent; ѣ is read е; і is read и.")

ENTS = [
 ("Зародился ершишко",
  """Was-born a ruff-wretch-rascal-wretch,
A bad head-wretch,
A shifty tail,
A slobbery nose,
A ruptured belly,
A wicked ugly-mug,
On the mug the skin, like spruce bark.""",
  """There was born a rascally wretch of a ruff,
A sorry wretch of a head,
With a shifty tail,
A slobbery nose,
A ruptured belly,
A wicked ugly mug,
And the skin on that mug like the bark of a spruce.""",
  "A portrait in insults. -ишко is a scornful diminutive, ‘wretched little’, and the teller rhymes on it: ершишко (ершъ ‘ruff’), плутишко (плутъ ‘rogue’), головишко (голова ‘head’; «худая голова», ‘bad head’, is a good-for-nothing). Afanasyev’s own footnote on «Шиловатый»: «Увертливой плутоватой» ‘shifty, roguish’; the word seems to come from шило ‘awl’, which suits a spiny fish. Afanasyev’s own footnote on «Киловатая»: «Киловатъ — бранное слово», ‘a term of abuse’, citing the 1852 dictionary of regional Russian, p. 82; behind it is кила ‘rupture, hernia’. образина and рожа are both rude words for a face. «елова» is the short form of еловая ‘of spruce’; you will meet such short adjectives before a noun or after it all through these verses."),
 ("Прижилось",
  """Living-ran-out(?), it-grew-lean for-the-ruff-wretch-rascal-wretch
In his-own glorious Kubinskoye lake,
He-got-ready on worn-out little-sledge-wretch
With wife and little-children,""",
  """His living ran out, lean times came for the rascally wretch of a ruff
In his own glorious Lake Kubinskoye;
He made ready, on his worn-out wretch of a sledge,
With his wife and his little ones,""",
  "The first two verbs are impersonal, neuter past in -лось, with the person in the dative: ‘it grew lean for the ruff’. «Прижилось» is doubtful: the dictionaries know прижиться only as ‘to settle in, to take root’. Beside «прискудалось», and with the ruff leaving in the next breath, it seems here to mean that he had lived through all he had; but ‘he had settled in, and then lean times came’ is possible too. Lake Kubinskoye is evidently the lake near Vologda called Kubenskoye in the first telling; the print has и here every time. Afanasyev’s own footnote on «ветхихъ»: «Въ рукописи: „на вельмей“ (?)», ‘in the manuscript: “na velmey” (?)’, a word he could not make out; so he was printing from a written copy, and «ветхихъ» ‘decrepit’ stands in place of the puzzle. «съ … дѣтишкамъ» is an instrumental plural in -амъ (standard дѣтишками), a northern habit."),
 ("Поѣхалъ въ Бѣлозерское",
  """Drove-off into the Belozerskoye lake,
From the-Belozerskoye into the-Korbozerskoye,
From the-Korbozerskoye into the-Rostov-one:""",
  """And drove off to Lake Belozerskoye,
From Belozerskoye to Korbozerskoye,
From Korbozerskoye to Lake Rostov:""",
  "Each leg of the road picks up the end of the last. Бѣлозерское is the lake of Belozersk, the ‘White Lake’ of the north; the Rostov lake is the one on which the old town of Rostov stands. Корбозерское has not been identified here. The words are adjectives, with озеро ‘lake’ understood. съ + genitive ‘from’ is used where standard Russian has изъ ‘out of’."),
 ("«Здравствуйте, лещи",
  """“Be-well, bream,
Rostov dwellers!
Let-in the ruff to-dine
And the horse to-feed.”""",
  """“Good day to you, bream,
You dwellers of Rostov!
Let a ruff in to have his dinner
And feed his horse.”""",
  "«здравствуйте» and «пустите» are plural: he speaks to all the bream. «жилецъ» is one who lives in a place. A traveller’s polite request, and the ruff has a horse to go with his sledge."),
 ("Лещи распространились",
  """The bream spread-themselves-apart,
The ruff towards night they-let-in.""",
  """The bream moved over
And let the ruff in for the night.""",
  "Afanasyev’s own footnote on «распространились»: «Разступились, дали мѣсто» ‘stood aside, made room’. In standard Russian the word is ‘spread’, of news or a disease."),
 ("Ершъ гдѣ ночь",
  """The ruff where a night nighted,
There also a year yeared;
Where two he-nighted,
There two years yeared;""",
  """Where the ruff stayed a night,
There he stayed a year;
Where he stayed two nights,
There he stayed two years;""",
  "«ночь ночевалъ», «годъ годовалъ»: each verb is made from the noun beside it, ‘to night a night, to year a year’, a favourite figure of folk style. In the first telling the ruff’s one night grows in the same way into thirty years."),
 ("Сыновей поженилъ",
  """The sons he-married-off,
And the daughters in-marriage gave,
Drove-out the bream,
The Rostov dwellers,
Into the mosses and the bogs,
The chasms of-the-earth.""",
  """He found wives for his sons
And husbands for his daughters,
And he drove out the bream,
The dwellers of Rostov,
Into the mosses and the bogs,
Into the chasms of the earth.""",
  "Russian has two words for marrying: a man is женатъ, from жена ‘wife’, and a woman goes «замужъ», literally ‘behind a husband’. In «повыдалъ», по- adds ‘one after another’. «лещовъ» is a folk genitive-accusative plural (standard лещей), and it rhymes with «жильцовъ». «мохъ» is moss, and in the plural mossy, boggy ground. «земныя» is the old spelling of земные."),
 ("Три года лещи",
  """Three years the bream
Bread-salt not used-to-eat,
Three years the bream
Good water not used-to-drink,
Three years the bream
The white light not used-to-see;
From that the bream
From hunger were-dying.""",
  """For three years the bream
Never tasted bread and salt,
For three years the bream
Never drank good water,
For three years the bream
Never saw the white light of day;
And so it was the bream
Were dying of hunger.""",
  "This lament returns twice more, almost word for word, as a complaint does when it is copied from paper to paper. «ѣдали», «пивали», «видали» are frequentatives of ѣсть, пить and видѣть: with не, ‘never once did’. «хлѣбъ-соль» ‘bread and salt’ stands for food and for a hospitable table. «бѣлый свѣтъ» ‘the white light’ is the daylight, and the whole wide world. «свѣту» and «голоду» are genitives in -у, common in folk speech."),
 ("Сбиралися лещи",
  """Were-gathering the bream into the district house
And were-thinking a thought as-one,
And wrote a petition
And were-handing-it-in to-the-Belozer-Halibut-fish:""",
  """The bream gathered in the district house,
And put their heads together and thought a thought,
And wrote out a petition
And handed it in to the Belozer Halibut:""",
  "The «земская изба» was the office of the elected local authorities in Muscovite Russia: an изба ‘log house’ of the земля ‘land, community’. «думать думу» ‘to think a thought’ is a set phrase of the songs. «просьба» is ‘a request’, and here the formal paper. The judge this time is Бѣлозеръ-Палтосъ-рыба. палтосъ (now палтус) is the halibut, a great flat fish of the sea, which has no business in any lake; «Бѣлозеръ» points to the White Lake."),
 ("«Матушка Бѣлозеръ",
  """“Little-mother Belozer-Halibut-fish!
Why the ruff-wretch-rascal-wretch,
The bad head-wretch,
Has-got-rich, has-settled-all-about
In our Rostov lake
And has-driven-out us the bream,
The Rostov dwellers,
Into the mosses and the bogs
And the chasms of-the-earth:""",
  """“Mother Belozer Halibut!
Why has that rascally wretch of a ruff,
That sorry wretch of a head,
Grown fat and settled in all over
Our Lake Rostov
And driven us out, us bream,
The dwellers of Rostov,
Into the mosses and the bogs
And the chasms of the earth?""",
  "«матушка» ‘little mother’ is a respectful, affectionate address to a woman of standing; so the Halibut is a ‘she’, from the gender of рыба, although палтосъ itself is masculine. «разжился» is ‘has made himself rich’. «распоселился», from селиться ‘to settle’ with рас- ‘in all directions’ and по-, is a folk formation: he has spread himself about. The question has a colon after it in the print and runs on into the lament."),
 ("Три года мы лещи",
  """Three years we the bream
Bread-salt not used-to-eat,
Three years the bream
Good water not used-to-drink,
Three years the bream
The light white not used-to-see;
From that we the bream
Also from hunger were-dying.""",
  """For three years we bream
Never tasted bread and salt,
For three years the bream
Never drank good water,
For three years the bream
Never saw the white light of day;
And so it was we bream
Were dying of hunger.""",
  "The teller’s own words, now in the mouths of the bream, with «мы» ‘we’ put in at the start and the end and forgotten in between."),
 ("Есть ли у него",
  """Is-there whether at him for this matter
Books, written-papers and passports any?""",
  """Has he, for this business,
Any books, any papers, any passports?”""",
  "Has he any proof that the lake is his? «книги» are probably the registers in which land was entered to its owners; «отпись» is an old word for an official paper given in writing, such as a receipt; a «паспортъ» was needed by a peasant who lived away from home. «какіе» after its nouns is ‘of some kind, any’. The petition ends here; the print forgets the closing «»»."),
 ("И думали думу заедино",
  """And were-thinking a thought as-one
The pike of-Yaroslavl,
Another of-Pere(ya)slavl,
The fish-catfish with the big whisker.
Whom to-send the ruff to-call?""",
  """And they put their heads together and thought a thought,
The pike of Yaroslavl,
Another from Pereyaslavl,
And the catfish with the big whiskers.
Who should be sent to call the ruff?""",
  "The court confers. Yaroslavl and Pereslavl are old towns of the same country as Rostov, and Pereslavl too stands on a lake. «пере(я)славска»: the bracket is Afanasyev’s. The text before him seems to have had переславска, and the added я gives the old form of the name, Переяславль; the voice reads it with the я. «рыба-сомъ съ большимъ усомъ» is the catfish of the first telling, with his rhyme (сомъ / усомъ); there he was the judge."),
 ("Менька послать",
  """The burbot to-send —
At him the lips thick,
And the teeth sparse,
The speech not winning,
To-speak with the ruff not he-will-know-how!""",
  """Send the burbot?
His lips are thick,
His teeth are few and far between,
His speech has no charm to it,
He’d never know how to talk to a ruff!""",
  "Afanasyev’s own footnote on «Менька»: «Налима», ‘the burbot’, in the same case (nominative менёкъ). In the first telling the burbot pleads his thick lips himself to get out of going to court. «умильна(я)»: the text has the short form, and Afanasyev’s bracket adds the ending of the full one, and the voice reads умильная. умильный is ‘winning, touching, sweet’. «съумѣетъ» (modern сумеет) is perfective: ‘will manage to’."),
 ("Придумала рыба-сомъ",
  """Thought-up the fish-catfish
With the big whisker:
To-send or not for the ruff the grayling;
At the grayling the little-lips thinnish,
The little-dress whitish,
The speech of-Moscow,
The gait of-a-lord.""",
  """The catfish hit on a plan,
He with the big whiskers:
What if they sent the grayling for the ruff?
The grayling has dainty thin lips,
A neat white coat,
The speech of Moscow
And the walk of a lord.""",
  "Afanasyev’s own footnote on «гарьюса»: «Харіусъ — родъ лососей», ‘the grayling, a kind of salmon’. Everything the burbot lacks, he has, and all of it in fond diminutives: губки (губы ‘lips’), платьецо (платье ‘clothes, dress’), тоненьки, бѣленько. The rhymes run in pairs: тоненьки / бѣленько, московска / господска. The speech of Moscow was the model of good Russian."),
 ("Дали ему окуня",
  """They-gave him the perch as-messenger,
The crucian-carp as-five-hundred-man,
Seven small-fry, called-in people.""",
  """They gave him the perch for a messenger,
The crucian carp for a constable,
And seven small fry for court witnesses.""",
  "The grayling’s escort. What each one serves as is in the instrumental: разсыльнымъ, пятисотскимъ. «разсыльный» is a court messenger. «пятисотскій», from пятьсотъ ‘five hundred’, is a man chosen to keep order over some five hundred households, as a сотскій did over a hundred; ‘constable’ is only a near match. «моли» are the small fry of the first telling. «поняты́е» are people called in to see that an official act is properly done, not witnesses to the facts."),
 ("Взяли ерша",
  """They-took the ruff,
Fettered, bound
And to the court presented.""",
  """They took the ruff,
Put him in irons, tied him up
And brought him before the court.""",
  "Four perfectives, one after another, and it is done. «сковать» is to put in fetters, literally to forge together."),
 ("Ершъ предъ судомъ",
  """The ruff before the court stands
And with assurance speaks:
“Little-mother Belozer-Halibut-fish!
Why me to court did-they-summon?”""",
  """The ruff stands before the court
And speaks up with assurance:
“Mother Belozer Halibut!
Why have I been summoned to court?”""",
  "«повадка» is now ‘habit, way’; here it is a free and easy manner. Afanasyev’s own footnote: «Въ рукоп. „не съ упадкой“», ‘in the manuscript, “not with downheartedness”’, which comes to the same thing. стоитъ / говоритъ: the tale moves into the present for the trial. «повѣщать» is to send official notice. The plural without a subject, ‘they summoned’, is the Russian way of leaving out who did it."),
 ("— Ахъ ты, ершишко",
  """— Ah you, ruff-wretch-rascal-wretch,
Bad head-wretch!
Why you have-got-rich and have-settled-about
Why me to court did-they-summon?”
In the-here Rostov lake,
Have-driven-out the bream,
The Rostov dwellers,
Into the mosses and the bogs
And the chasms of-the-earth?""",
  """“Ah, you rascally wretch of a ruff,
You sorry wretch of a head!
Why have you grown fat and settled in
[Why have I been summoned to court?]
Here in Lake Rostov,
And driven out the bream,
The dwellers of Rostov,
Into the mosses and the bogs
And the chasms of the earth?""",
  "The print has the line «Почему меня на судъ повѣщали?»» twice by mistake, and this is the second time. It is the ruff’s own question from just above, closing mark and all, dropped into the middle of the judge’s sentence. It is left here as printed (in square brackets in the English); read past it, from «разселился» ‘settled in’ straight to «Въ здѣшнемъ Ростовскомъ озерѣ» ‘here in Lake Rostov’. The judge answers, and the print gives her a dash where the ruff has «»; in English both have quotation marks. «здѣшній», from здѣсь ‘here’, is ‘of this place’."),
 ("Три года лещи",
  """Three years the bream
Bread-salt not used-to-eat.
Three years the bream
Good water not used-to-drink,
Three years the bream
The light white not used-to-see,
And from that the bream
From hunger are-dying.""",
  """For three years the bream
Never tasted bread and salt.
For three years the bream
Never drank good water,
For three years the bream
Never saw the white light of day,
And so it is the bream
Are dying of hunger.""",
  "The third time round, and now the last line is in the present: «помираютъ» ‘are dying’, where the others had «помирали»."),
 ("Есть ли у тебя",
  """Is-there whether at you for this matter
Books, written-papers and passports any?""",
  """Have you, for this business,
Any books, any papers, any passports?”""",
  "The question of the petition, put to the ruff himself: «у тебя» ‘at you’ for «у него» ‘at him’. This is how Russian says ‘have’."),
 ("«Матушка Бѣлозеръ",
  """“Little-mother Belozer-Halibut-fish!
Into memory or not to-you has-it-come:
When was-burning our glorious Kubinskoye lake,""",
  """“Mother Belozer Halibut!
Do you call it to mind or no,
That time our glorious Lake Kubinskoye was on fire?""",
  "The ruff’s defence is a lake on fire, as in the first telling; but there it was Lake Rostov that burned and so stood empty for him, and here it is his old home, with all his papers in it. «прійти въ память» ‘to come into memory’ is to come to mind."),
 ("Тамъ была у ершишка",
  """There was at the ruff-wretch a hut-wretch,
In the hut-wretch were entry-wretch,
In the entry-wretch a store-room-wretch,
In the store-room-wretch a chest-wretch,
At the chest-wretch a lock-wretch,
At the lock-wretch a key-wretch —""",
  """There the wretch of a ruff had a wretch of a hut,
In the wretch of a hut was a wretch of an entry,
In the wretch of an entry, a wretch of a store-room,
In the wretch of a store-room, a wretch of a chest,
On the wretch of a chest was a wretch of a lock,
For the wretch of a lock was a wretch of a key —""",
  "A chain in which each line picks up the last word of the one before, every noun with the ending -ишко (-ышко after ц), -ишка or -ишки. Those endings, scornful when others used them of him, now plead: so small, so poor. изба is a peasant’s log house; сѣни, always plural, is the unheated entry between the outer door and the living-room; клѣть is the store-room; ларецъ is a small chest for valuables. «у ершишка», «у ларцышка», «у замчишка» are genitives of ершишко, ларцышко, замчишко."),
 ("Тамъ-то были книги",
  """There indeed were the books and written-papers
And passports, and all burned-up!""",
  """That’s where they were, the books and the papers
And the passports, and all of it burned!""",
  "-то presses on the word before it: ‘there, that is just where’. «все» is всё ‘everything’, not все ‘everybody’: the print does not mark the two dots, but the singular verb shows it."),
 ("Да не то одно",
  """And not that alone burned-up;
Was at little-father a palace
On seven versts,
On seven pillars
Under the sleeping-shelf beavers,
On the sleeping-shelf carpets —
And that all burned-up!”""",
  """And that’s not all that burned!
My dear father had a palace
Seven versts long,
On seven pillars,
Beavers beneath the sleeping-loft,
Carpets upon the sleeping-loft —
And all of that burned too!”""",
  "From the poorest of huts to a palace in one breath. A verst is a little over a kilometre. «полати» is the broad sleeping-shelf of boards under the ceiling of a peasant house: strange furniture for a palace. The «бобры» ‘beavers’ are most likely furs. The rhymes come in pairs, бобры / ковры and «верстахъ» / «столбахъ»; the second asks for the old stress верста́хъ, where today one says вёрстахъ. «у батюшка» is a folk genitive (standard батюшки). There is no mark after «столбахъ» in the print."),
 ("А рыба-семга позади",
  """And the fish-salmon behind was-standing
And at the ruff with-an-angry voice was-shouting:""",
  """Now the salmon was standing behind
And shouting at the ruff in an angry voice:""",
  "«семга» (modern сёмга) is the noble salmon of the northern rivers. She is feminine, and an accuser nobody called. «злымъ голосомъ», in the instrumental, is ‘with an angry, spiteful voice’."),
 ("«Ахъ ты, ершишко-плутишко",
  """“Ah you, ruff-wretch-rascal-wretch,
Bad head-wretch!
Thirty you years
Under the rapids(threshold) stood
And forty men
Of-robbery kept,
And many heads destroyed
And much property sank!”""",
  """“Ah, you rascally wretch of a ruff,
You sorry wretch of a head!
For thirty years you lurked
Below the rapids
And kept a band
Of forty robbers,
And many a head you brought to ruin,
And many a man’s goods you sent to the bottom!”""",
  "«порогъ» is ‘threshold’, and also the rapids of a river, where boats come to grief; of a fish turned river-pirate it is surely the second. «разбой» is robbery with violence; «сорокъ человѣкъ разбою» ‘forty men of robbery’ is a robber band. Afanasyev’s own footnote on «живота»: «Имущества» ‘property’; the usual sense today is ‘belly’, and an older one ‘life’. The rhyme стоялъ / держалъ, погубилъ / притопилъ is all in the verbs."),
 ("И ершу стало азартно",
  """And to-the-ruff it-became hot-blooded;
How with the fish-salmon not to-talk-it-out?""",
  """And the ruff’s blood was up:
How could he not give the salmon an answer?""",
  "«стало» + dative + a word in -о says what state comes over someone: ‘it became … to him’. «азартно» is from азартъ ‘heat, passion’, today mostly the gambler’s. «отговориться» usually means ‘to talk one’s way out of’ a thing; here he answers the salmon back, and gets clear of her by it."),
 ("«Ахъ ты, рыба-семга",
  """“Ah you, fish-salmon, sides your greasy!
And you, fish-herring, sides your sour!
You eat gentlemen and boyars,
Me the small company, the peasants —""",
  """“Ah, you salmon, your sides are greasy!
And you, herring, your sides are sour!
It’s gentlemen and boyars who eat you,
But me, the small folk eat me, the peasants —""",
  "The herring has not said a word; perhaps she is standing beside the salmon. «кислы» ‘sour’ would suit a pickled herring. «Васъ» and «Меня» are the objects, put first for contrast: ‘you, the lords eat; me, the peasants’. The boyars were the great nobles of old Russia; «бояра», «крестьяна» are folk plurals (standard бояре, крестьяне). «чета» is now ‘a pair, a couple’; here it seems to have an older sense, ‘company, band’, though that is not certain. So the salmon and the herring are food for the rich, and he takes his place with the poor."),
 ("Бабы штей наварятъ",
  """The women of-cabbage-soup will-boil
And of-pancakes will-bake,
The cabbage-soup they-sup, they-praise-along:
The fish bony, but the fish-soup good!”""",
  """The women boil up a pot of cabbage soup
And bake a pile of pancakes,
They sup their soup and praise it as they go:
The fish is bony, but the broth is good!”""",
  "«шти» is the older and folk form of щи, cabbage soup. «штей» and «блиновъ» are genitives of quantity after на-: наварить, напечь ‘to boil, to bake a good lot of’. хлебать is to eat something liquid with a spoon. «уха» is clear fish soup, and the ruff is prized for it to this day. The last line sounds like a proverb. It is an odd boast, to be the tastiest at the poor man’s table."),
 ("Тутъ ершъ съ семгой",
  """Here the ruff with the salmon talked-it-out.""",
  """And that was the ruff’s answer to the salmon.""",
  "The verb of «не отговориться» comes back in the past: what he could not leave undone is done."),
 ("Говоритъ Бѣлозеръ",
  """Says the Belozer-Halibut-fish:
“Perch-messenger,
Crucian-carp-five-hundred-man,
Seven small-fry, called-in people!
Take the ruff.”""",
  """Says the Belozer Halibut:
“Perch the messenger,
Crucian carp the constable,
You seven small fry, court witnesses!
Take the ruff.”""",
  "This is all the verdict there is. «молей, поняты́хъ людей» is genitive plural after «семь» ‘seven’, as it was above."),
 ("А ершъ никакихъ",
  """But the ruff no fishes not fears,
From all fishes defends-himself.""",
  """But the ruff fears no fish at all,
He holds his own against every one.""",
  "никакихъ … не: Russian doubles the negative. «бояться» ‘to fear’ takes the genitive. «борониться» is a folk word for обороняться ‘to defend oneself’: with his spines he can."),
 ("Собрался онъ ершишко",
  """He-got-ready, he the ruff-wretch rascal-wretch
Onto his onto worn-out little-sledge-wretch
With wife and little-children,
And drives into his glorious
Into Kubinskoye lake.""",
  """He made ready, that rascally wretch of a ruff,
On his worn-out wretch of a sledge,
With his wife and his little ones,
And off he drives to his own glorious,
To his Lake Kubinskoye.""",
  "The opening returns, with the road turned homeward. The repeated preposition, «на свои на ветхіе», «въ свое славное въ Кубинское», is a mark of the old songs. Afanasyev’s own footnote on «ветхіе»: «Въ рукописи: „вельмые“», ‘in the manuscript: “velmye”’, the same puzzling word as at the start. The lake that burned down seems to be there after all."),
 ("Рыба-семга хоть",
  """The fish-salmon although at the ruff with-an-angry voice was-shouting,
Only after the ruff in the track was-moving:""",
  """The salmon, for all her shouting at the ruff in an angry voice,
Still came following in his track:""",
  "«хоть … только» = ‘although … yet’. «въ слѣдъ за» + instrumental is ‘after, behind’, from слѣдъ ‘track’ (now written вслед)."),
 ("«Ахъ ты, ершишко-плутишко",
  """“Ah you, ruff-wretch-rascal-wretch,
Bad head-wretch!
Take you me into your glorious
Into Kubinskoye lake;
At-the-Kubinskoye lake to-have-a-look
And at-the-Kubinskoye camps to-look.”""",
  """“Ah, you rascally wretch of a ruff,
You sorry wretch of a head!
Take me with you to your own glorious,
To your Lake Kubinskoye,
To have a look at Lake Kubinskoye
And see the camps of Kubinskoye.”""",
  "She asks a favour with the same insults she used to accuse him. «поглядѣть» and «посмотрѣть» both mean ‘to have a look at’ and here take the genitive, a folk usage. «станъ» is a camp or halting-place, and in old Russia also a district of the country. Perhaps the fishermen’s camps on the shore are meant, but the tale does not say."),
 ("Ершъ зла и лиха",
  """The ruff evil and ill not remembers,
The fish-salmon behind himself leads.""",
  """The ruff bears no malice and no grudge,
He leads the salmon along behind him.""",
  "«не помнить зла» ‘not to remember evil’ is the Russian for bearing no grudge; лихо is an old folk word for the same evil. After the negated verb both are genitive."),
 ("Рыба-семга идучи",
  """The fish-salmon while-going grew-tired,
In the Kubinskoye mouth dozed-off
And to-a-peasant into the net fell.""",
  """The salmon grew tired on the way,
Dozed off in the Kubinskoye river-mouth
And landed in a peasant’s net.""",
  "«идучи» is a folk gerund, ‘while going’ (standard идя). «устье» is where a river meets a lake or the sea. «мужику» is a dative where English has a possessive: ‘into the net, to a peasant’. The three rhyming verbs are all feminine: устала, вздремала, попала."),
 ("Ершъ назадъ",
  """The ruff back glanced,
And himself smirked:
“Glory to-you, Lord!
Yesterday the fish-salmon
At the ruff with-an-angry voice was-shouting,
And today to-a-peasant into the net fell.”""",
  """The ruff glanced back
And smiled to himself:
“Glory be to thee, O Lord!
Yesterday the salmon
Was shouting at the ruff in an angry voice,
And today she’s landed in a peasant’s net.”""",
  "So much for bearing no grudge. «Слава тебѣ, Господи!» is a phrase of prayer and an everyday ‘thank God!’. «Господи» is an old vocative of Господь ‘Lord’, one of the few that Russian has kept."),
 ("Ершъ семгѣ",
  """The ruff at-the-salmon marvelled
And himself at the morning dawn dozed-off,
To-a-peasant into the trap fell.""",
  """The ruff marvelled at the salmon,
And himself dozed off at the break of day
And landed in a peasant’s trap.""",
  "The salmon’s fate word for word: вздремалъ, попа́лъ. Afanasyev’s own footnote on «морду»: a «морда» is a fishing device, a bag woven of willow withies (he cites S. Aksakov’s Notes on Fishing, 3rd edition, p. 301). It is also the everyday word for an animal’s snout, so the line can sound as if he had landed in the peasant’s face."),
 ("Пришелъ Никонъ",
  """Came Nikon,
Staked a weir;
Came Persha
Set a basket-trap;
Came Bogdan,
And the ruff God gave;""",
  """Along came Nikon,
And staked out a weir;
Along came Persha,
And set a basket-trap;
Along came Bogdan,
And God gave the ruff;""",
  "Now a long string of people, each named for a rhyme, takes over the tale, as at the end of the second telling. Never mind that the ruff is already caught. Afanasyev’s own footnote on «приколъ»: «Т. е. сдѣлалъ заколъ (ѣзъ)», ‘that is, he made a weir’, a fence of stakes across the water. «верша» is a fish-trap woven of withies. Богданъ means ‘God-given’, and the line spells it out: Богъ далъ ‘God gave’."),
 ("Пришелъ Вавила",
  """Came Vavila,
Raised the ruff onto a pitchfork;
Came Pimen,
The ruff kicked
Came Obrosim,
The ruff against the ground threw;""",
  """Along came Vavila,
And hoisted the ruff on a pitchfork;
Along came Pimen,
And gave the ruff a kick;
Along came Obrosim,
And flung the ruff on the ground;""",
  "Вавила is the Russian form of Babylas and Обросимъ of Ambrose; «бросилъ» ‘threw’ is all but contained in the second. «вила» ‘pitchfork’ is a folk form of вилы, for the rhyme. Afanasyev’s own footnote on «запи́нилъ»: «Т. е. запина́лъ (пинать, инуть)», ‘that is, kicked’, from пинать ‘to kick’; «инуть» is so printed, probably for пнуть ‘to give a kick’. «о̀ земь»: the printed accent draws the stress onto the preposition, as in the modern adverb о́земь ‘to the ground’."),
 ("Пришелъ Антонъ",
  """Came Anton
Wrapped-up the ruff into a smock;
Came Amos,
The ruff into the store-room carried;""",
  """Along came Anton,
And wrapped the ruff up in his smock;
Along came Amos,
And carried the ruff to the store-room;""",
  "A «балахонъ» is a long, loose peasant overgarment of rough cloth. «понёсъ»: the two dots are in the print this time, though it often leaves them out («идетъ», «пришелъ»), and they make the rhyme with Амосъ plain."),
 ("Идетъ Спира(я)",
  """Goes Spira,
Around the ruff jeers;
Amos Spira
And across the snout:
“Ah you, Spira!
Over such a fish you-jeer;
At you such a fish
In-an-age in the house not has-been!”""",
  """Along comes Spira,
And jeers around the ruff;
Amos ups and gives Spira
One across the snout:
“Ah, you, Spira!
You’d jeer at a fish like this;
Why, a fish like this
Has never in your life been in your house!”""",
  "«Спира(я)»: the bracket is Afanasyev’s, and seems to offer Спиря, the usual pet name for Спиридонъ, beside the teller’s Спира; the voice reads Спира, the form that comes back below. Afanasyev’s own footnote on «стыритъ»: «Сты́рить — дразнить, грубо говорить» ‘to tease, to speak rudely’, from the regional dictionary, p. 218; in today’s slang the same verb means ‘to steal’, which is not the sense here. «Амосъ Спиру да по рылу» has no verb: the blow is quicker than the word for it. «рыло» is a pig’s snout, and so a rude word for a face. «вѣкъ … не» is ‘never in a lifetime’."),
 ("Пришелъ Вася",
  """Came Vasya,
The ruff from the store-room pinched;
Came Petrusha,
The ruff carved-up;
Came Savva,
Took-out from the ruff one-and-a-half poods of-fat;""",
  """Along came Vasya,
And pinched the ruff from the store-room;
Along came Petrusha,
And carved the ruff up;
Along came Savva,
And took a pood and a half of fat out of the ruff;""",
  "Afanasyev’s own footnote on «слясилъ»: «Стащилъ» ‘pinched, made off with’; he adds that лясить is ‘to flatter, to be sly’, and that сля́мзить and сля́щить are ‘to steal’ (regional dictionary, p. 217). Afanasyev’s own footnote on «разрушилъ»: «Т. е. разрѣзалъ, порушилъ» ‘that is, cut up, carved’; in standard Russian it is ‘destroyed’. A pood is about 16 kilograms, so some 25 kilograms of fat come out of a fish that would lie in the hand. Вася and Петруша are pet names for Василій and Петръ."),
 ("Пришелъ Іюда",
  """Came Iuda
Laid-out the ruff onto four dishes;
Came Marina,
The ruff washed;
Came Akulina,
The ruff boiled-up;""",
  """Along came Iuda,
And laid the ruff out on four dishes;
Along came Marina,
And gave the ruff a wash;
Along came Akulina,
And put the ruff on to boil;""",
  "Іюда is the Russian form of Judah and Judas, here for the rhyme with «блюда» ‘dishes’. After четыре ‘four’ the noun is in the genitive singular. With Marina the verb turns feminine: пришла, помыла. The kitchen work is done in no sensible order; the rhyme decides."),
 ("Пришелъ Антипа",
  """Came Antipa,
The ruff filched;
Came Alupa,
The ruff gobbled-up;
Came Yelizar,
The dishes licked;""",
  """Along came Antipa,
And filched the ruff;
Along came Alupa,
And gobbled the ruff up;
Along came Yelizar,
And licked the dishes clean;""",
  "Afanasyev’s own footnote on «сти́палъ»: «Укралъ» ‘stole’ (regional dictionary, p. 215). The name and the deed are almost one word: Антипа / сти́палъ, Алупа / слупалъ, Елизаръ / облизалъ. Алупа is an odd name; it may be a folk form of Алипій (Alypius). «слупалъ» is coarse folk speech for eating a thing all up. облизать is ‘to lick all over’."),
 ("Пришелъ Власъ",
  """Came Vlas,
Bulged his eye,
Came Nenila,
And the dishes washed-off!""",
  """Along came Vlas,
And goggled his eyes;
Along came Nenila,
And washed up the dishes!""",
  "Vlas comes too late and can only stare. «глазъ» ‘eye’ is singular, for the rhyme with Власъ. Nenila washes up, and there is nothing left of the ruff, not even on the plates."),
]

# ---------- cut ----------
blocks = [b for b in src["blocks"]]
assert [b["kind"] for b in blocks] == ["prose", "verse"]
lines = blocks[1]["text"].split("\n")
cuts, at = [], 0
for e in ENTS:
    p = next((k for k in range(at, len(lines)) if lines[k].startswith(e[0])), None)
    assert p is not None, e[0]
    cuts.append(p); at = p + 1
assert cuts[0] == 0
dl, di, dn = DATE
sents = [{"t": blocks[0]["text"], "l": dl, "i": di, "n": dn,
          "numSay": {"1729": "тысяча семьсот двадцать девятого", "16": "шестнадцатого"}}]
for k, (st, l, i, n) in enumerate(ENTS):
    t = lines[cuts[k]:cuts[k + 1] if k + 1 < len(cuts) else len(lines)]
    assert len(t) == len(l.split("\n")) == len(i.split("\n")), (st, len(t), len(l.split("\n")), len(i.split("\n")))
    u = {"t": "\n".join(t), "l": l, "i": i}
    if n:
        u["n"] = n
    sents.append(u)
assert "\n".join(s["t"] for s in sents[1:]) == blocks[1]["text"]

# ---------- REPEATS: a Russian line that comes back has one English wording ----------
bare = lambda x: re.sub(r"[^\w ]", "", x.replace("\u0301", "")).lower().replace("_", "").strip()
seen = {}
for s in sents[1:]:
    for r, l, i in zip(s["t"].split("\n"), s["l"].split("\n"), s["i"].split("\n")):
        seen.setdefault(bare(r), []).append((bare(l), bare(i)))
for r, v in seen.items():
    if len(set(v)) > 1:
        print("REPEAT differs:", r, sorted(set(v)))
for f in src["footnotes"]:
    u = [s for s in sents if f["word"] in A.tokens(s["t"])][0]
    assert "Afanasyev’s own footnote" in u["n"], f

units = {
 "title": "Сказка объ Ершѣ Ершовичѣ, сынѣ Щетинниковѣ",
 "titleEn": "The Tale of Ruff Ruffovich Shchetinnikov (third telling)",
 "about": "Tale 32 of the fourth part of Afanasyev’s collection, under its printed title Сказка объ Ершѣ Ершовичѣ, сынѣ Щетинниковѣ; he prints three tellings under this number, and this is the third, in rhymed verse. The ruff, a small and spiny fish, drives the bream out of Lake Rostov, answers for it before the Belozer Halibut, and goes home a free fish, only to end on the plates of a long string of rhyming peasants. The 1860 spelling is kept exactly (ѣ, і, the final ъ); the ѣ→е button shows each word as Russian has been spelled since 1918.",
 "sayNames": ["Ёрш", "Кубинское", "Кубинском", "Белозерское", "Корбозерское", "Ростовское", "Белозер-Палтос-рыба", "Никон", "Перша", "Богдан", "Вавила", "Пимен", "Обросим", "Антон", "Амос", "Спира", "Вася", "Петруша", "Савва", "Иуда", "Марина", "Акулина", "Антипа", "Алупа", "Елизар", "Влас", "Ненила"],
 "sentences": sents,
}
json.dump(units, open(os.path.join(HERE, "units.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(sents), "units")
