#!/usr/bin/env python3
"""Writes units.json (and novel-forms.json) for pribautki-b. Rerunnable: `t` is always cut from afa_lib.emended(), never typed.
Each entry = (start, l, i, n). `start` is only a marker: how the unit begins, looked for from the previous cut on.
Usage: python3 make_units.py"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
import afa_lib as A

TID = "pribautki-b"
Z = "«Заинько сѣринькой"
ENTS = [
 # h
 ("h. Слеталися",
  "h. Flew-together the birds in-flocks, sat-down in-little rows, sang they — sang-out, plaintively lamented: who at us on the sea [is] as-the-great-one? who on the blue-then [is] lesser?",
  "h. The birds came flying together in flocks, and settled in little rows; they sang and they sang out, and mournfully they lamented: who among us is the great one on the sea? And who, on the blue sea, is the lesser?",
  "The part goes on with the eighth jingle, marked with the Latin letter h; the voice reads the nearest Russian letter. This one is a song in which every bird is given a rank or a trade among people. «Слеталися», «садилися» keep the full ending -ся of song (prose слетались, садились). причитать is ‘to lament aloud, to wail’, as at a funeral or a wedding. The accent of «бо́льшимъ» is printed: бо́льшій is ‘the greater, the elder’, not большо́й ‘big’. It stands in the instrumental, the case for what someone is or serves as; you will meet it again in «царемъ», «водовозомъ», «перевозомъ». «на синемъ-то» leaves out ‘sea’: синее море ‘the blue sea’ is the fixed phrase."),
 ("На морѣ орелъ",
  "On the sea the eagle [is] as-tsar, on the sea the she-eagle [is] tsaritsa, his little-dove the quail, the Russian goose [is] a trader, the grey duck a priest’s-wife, the little-sparrow a sexton, the little teal-chicks choir-clerks, the wild geese gentry,",
  "On the sea the eagle is tsar, on the sea the she-eagle is tsaritsa, and the quail is his little darling; the Russian goose is a merchant, the grey duck is a priest’s wife, the sparrow is a sexton, the little teals are choristers, and the wild geese are gentry;",
  "The answer: the tsar and his house, then trade, the church and the gentry. Russian leaves out ‘is’, and the rank stands either in the instrumental («царемъ») or in the plain nominative («царица»). «русской», «торговой» have the folk ending -ой (standard русскій, торговый). дьячекъ is a lay reader and singer who helps the priest; крылошане (клирошане) sing from the крылосъ, the choir place beside the altar. «чирята» are young or small teal, чирокъ. голубушка, ‘little dove’, is what one calls a dear woman: as the print is punctuated, that is the quail."),
 ("на морѣ филинъ",
  "on the sea the eagle-owl [is] as-water-carrier, on the sea the crane [is] as-ferry: what long legs, what a short garment! the crane along the little-bank walks, people carries-across, the coloured garment not wets;",
  "on the sea the eagle owl is the water-carrier, on the sea the crane is the ferryman: such long legs, and such a short coat! The crane walks along the bank and carries the people over, and never wets his bright clothes;",
  "водовозъ is the man who brings water round in a barrel. перевозъ is a ferry; here the crane is the ferry himself, wading across on his long legs. «тото-ли» is an exclamation, ‘just look what …!’. «цвѣтно платье», ‘coloured clothes’, is the folk name for holiday dress; the short adjective before a noun is a habit of song. «ходитъ», «перевозитъ», «мочитъ» rhyme loosely, as verbs at the ends of phrases do all through this song."),
 ("галочки черноваты",
  "the little-jackdaws [are] blackish, the robins sly, the little-titmice young-wives, the little-swallows fair maidens;",
  "the jackdaws are blackish, the robins are crafty, the titmice are young wives, and the swallows are fair maidens;",
  "Afanasyev’s own footnote on «штуковаты»: «Хитры», ‘sly, crafty’, citing the 1852 dictionary of regional Russian (Опытъ областнаго великорусскаго словаря, p. 268); it comes from штука ‘a thing’, and also ‘a trick’. молодица is a young married woman, дѣвица an unmarried girl. касаточка, a little swallow, is also a tender name for a girl. «красны» here is ‘fair, beautiful’, the old sense of красный ‘red’: красная дѣвица is the fixed phrase for a maiden."),
 ("малая птица синица",
  "the small bird titmouse the dear-hay to-mow not is-able, over the feed the dear-cattle lets-loose;",
  "that small bird the titmouse hasn’t the strength to mow the hay, so she turns her cattle loose to graze;",
  "The song turns from ranks to the farming year. «сѣнушко», «скотинушка» are fond forms of сѣно ‘hay’ and скотина ‘cattle’. «смогаетъ» is a folk present of смочь ‘to be able, to have the strength’. «по корму» is short: кормъ is ‘feed’, and ‘about the feed’ is most likely the grass underfoot (compare подножный кормъ, ‘feed under the feet’, that is, grazing). No hay has been made, so the cattle must find their own."),
 ("жаворонъ воспѣваетъ",
  "the lark sings-out, hears the spring fair, hears the summer warm: began mother-rye into ear to-shoot, the dear-cattle into the forest to-take-itself-off;",
  "the lark sings out, he hears the fair spring, he hears the warm summer: Mother Rye has begun to come into ear, and the cattle to go off into the forest;",
  "Afanasyev’s own footnote on «жаворонъ»: «Жаворонокъ», the usual word for a lark. «вёсну красну», ‘the fair spring’, is the fixed phrase of song. The print’s two dots put the stress on the first syllable of «вёсну» and «тёпло», where the standard forms are весну́, тепло́; тёпло keeps the stress of the full form тёплое. «мать-рожъ», ‘mother rye’: the crop that feeds everybody is called mother, as in мать сыра земля ‘mother moist earth’. The print spells рожъ with ъ; the modern spelling is рожь. «метаться на колосъ» is to throw up ears. «стала» + infinitive is ‘began to’; it serves both the rye and the cattle, which were pastured in the woods in summer."),
 ("ворона-то вшивая",
  "the crow-then [is] lousy, a gossip(?) false, in-summer the crow [goes] over the sheaf-stooks, in-winter the crow [goes] along the road, each track rakes-over, each-one by-[the name]-brother calls;",
  "as for the crow, she’s lousy, a lying gossip: in summer the crow’s on the stooks, in winter the crow’s on the road, she rakes over every track, and calls everyone brother;",
  "The crow lives by picking up what others leave: grain from the sheaves in summer, whatever sledges and horses drop on the road in winter. Afanasyev’s own footnote on «суслонамъ»: «нѣсколько сноповъ, складенныхъ въ кучу», ‘several sheaves stacked in a heap’ (the regional dictionary, p. 221). «понаплетка» is an uncertain word, perhaps from понаплести ‘to plait together a lot’, and so ‘to spin a lot of tales’: ‘gossip’ is our guess. The print sets the у of «слѣду» in italics to mark a dialect form: the genitive would usually be слѣда, and standard Russian would have the accusative каждый слѣдъ. «каждаго» … «каждаго» are two different things, first ‘each (track)’, then ‘each person’."),
 ("сорока-то гостинная",
  "the magpie-then [is] a merchant’s wife, wants finely to-walk, from half-kopeck onto half-kopeck to-step, with-a-rouble the gates to-unlock, with-a-half-rouble to-notice(?),",
  "and as for the magpie, she’s a merchant’s wife: she wants to go about in style, stepping from one coin to the next, to open the gate with a rouble and mark it with a half-rouble,",
  "The magpie is all show. гость in old Russian was also a merchant, and «гостинная» is taken as ‘a merchant’s’; it could also be heard as ‘a visiting wife’, one always out as a guest. Afanasyev’s own footnote on «щепотко»: «Чисто, богато», ‘neatly, richly’. «ходити» has the old full infinitive ending -ти of song. A денежка is a half-kopeck piece, a полтина fifty kopecks. «замѣчать» is ‘to notice, to mark’, which is odd here; after ‘unlock’ one expects a word for ‘bolt’, and the teller may have meant one. We translate what is printed."),
 ("безъ калача",
  "without a white-loaf to-eat not will-sit-down, without vodka not will-drink.",
  "won’t sit down to eat without a white roll, won’t take a drink without vodka.",
  "A калачъ is a loaf of fine white wheat bread, shaped like a padlock or a ring: a treat, when daily bread was black. «и(ѣ)сть» is printed so: the teller said исть, and Afanasyev adds the usual letter; the voice reads есть. Afanasyev’s own footnote gives another opening for the song: ‘It also begins like this: “Let us tell of the summer, of the warm one, of the spring, of the fair one, of the icy winter, of the corn thick with corn, the spring crops springing, the wheat all wheaten, the rye full of ears. Little birds came flying...”’"),
 # k
 ("k. Лежитъ",
  "k. Lies the hare under a bush; the dear-hunters after him watch, the small beast hunt.",
  "k. A hare lies under a bush; the hunters are watching out for him, they’re after the little beast.",
  "The print goes from h straight to k: it has no jingle i or j. зайко is a fond folk name for заяцъ ‘hare’, and «охотнички» are ‘little’ hunters, more teasing than fond. «взорятъ» is a dialect verb, akin to взоръ ‘gaze’: they are looking out for him. ловить is ‘to try to catch’; catching itself would be the perfective поймать."),
 ("Скочилъ зайко",
  "Jumped the hare onto [his] feet: you, dear-hunters, go — at my little-tail look!",
  "Up jumped the hare on his feet: “Off with you, hunters, and take a look at my tail!”",
  "The hare’s words have no quotation marks in the print, only the colon. The tail is all they will see of him, since he is running away. «идите» / «посмотрите» rhyme."),
 (Z,
  "“Dear-hare grey-one, where you were-and-have-been?”",
  "“Little grey hare, where have you been and gone?”",
  "A new paragraph, and a game in question and answer: it may be the same hare, but the hunters are gone. Every question but one opens with «Заинько сѣринькой», a pet form of заяцъ with a pet form of сѣрый ‘grey’ (modern spelling серенький, here with the folk ending -ой). «былъ-спобывалъ» is a paired verb: the second half, made up from побывать ‘to spend some time somewhere’, repeats the first for the swing of it."),
 ("— Былъ я",
  "— Was I, have-been in the garden-little-firwood, in the little-barn-little-bedroom.",
  "“I’ve been, I’ve been to the garden in the firs, to the barn where they sleep.”",
  "Two more pairs, nouns this time: огородъ ‘kitchen garden’ with ельничекъ ‘little fir wood’, and анбарчикъ ‘little barn’ (standard амбаръ) with спальничекъ, from спальня ‘bedroom’. An unheated storehouse was often where a household’s girls slept in summer, so the hare has been visiting."),
 ("«Кого видѣлъ",
  "“Whom saw-and-sighted?”",
  "“Whom did you see and spy?”",
  "«видѣлъ-сповидалъ» is made in the same way as «былъ-спобывалъ». The past tense shows no person, only gender and number, so ‘you’ need not be said."),
 ("— Видѣлъ я",
  "— Saw I, sighted three girls fine, three sweethearts comely; Annyushenka black-browed, black-eyed [is] better than-all.",
  "“I saw, I spied three fine girls, three pretty sweethearts; and black-browed, black-eyed Annyushenka is the best of them all.”",
  "дѣвчина is ‘girl’ and любчина, from любить ‘to love’, is matched to it for sound. Аннюшенька is a pet form of Анна; Катюша and Марьюша, whom you meet next, are Катерина and Марья. Black brows and black eyes are the song’s standard of beauty. «лучше всѣхъ» ‘better than all’ is how Russian says ‘best’: the comparative + genitive."),
 (Z,
  "“Dear-hare grey-one, they called whether you?”",
  "“Little grey hare, did they ask you in?”",
  "«онѣ» is the old feminine ‘they’, for a group of women; since 1918 Russian writes они for everybody. ли makes a yes-or-no question and stands right after the word that is asked about."),
 ("— Звали-звали",
  "— Called-called, kept-calling: Katyusha for a little-hour, Maryusha for a little-day; Annyushenka the bold for a little-week called.",
  "“They asked me, they asked me, they kept on asking: Katyusha for an hour, Maryusha for a day; and Annyushenka, that bold one, asked me for a week.”",
  "The pattern of every answer to come: Katyusha something small, Maryusha a little more, and Annyushenka best of all. часокъ, денёкъ, недѣлька are diminutives, ‘just an hour, just a day …’. на + accusative gives the time one is invited for. «удала» (stress on the last syllable) is the short feminine of удалой ‘bold, dashing’, and it rhymes with the verb of each answer: «позвала», «подала», «провела»."),
 (Z,
  "“Dear-hare grey-one, fed whether [they] you?”",
  "“Little grey hare, did they feed you?”",
  None),
 ("— Катюша-то блинами",
  "— Katyusha-then with-pancakes, Maryusha-then with-pies; Annyushenka the bold porridge with butter served.",
  "“Katyusha gave me pancakes, Maryusha gave me pies; and Annyushenka, that bold one, served me porridge with butter.”",
  "кормить ‘to feed’ takes the food in the instrumental: «блинами», «пирогами». Only Annyushenka gets a verb of her own; the other two borrow theirs from the question. масло is both butter and oil. «Каша съ масломъ», buckwheat or another grain well buttered, was good fare."),
 (Z,
  "“Dear-hare grey-one, gave-drink whether [they] you?”",
  "“Little grey hare, did they give you to drink?”",
  "поить ‘to give someone to drink’ is the partner of кормить ‘to feed’."),
 ("— Катюша-то пивцомъ",
  "— Katyusha-then with-little-beer, Maryusha-then with-little-wine; Annyushenka the bold a glass of-mead poured.",
  "“Katyusha gave me beer, Maryusha gave me wine; and Annyushenka, that bold one, poured me a glass of mead.”",
  "пивцо, винцо are fond forms of пиво ‘beer’ and вино. In village speech вино often means vodka. мёдъ is both ‘honey’ and the drink made from it, ‘mead’; «мёду» is a genitive in -у, ‘some mead’."),
 (Z,
  "“Dear-hare grey-one, laid-down whether [they] you?”",
  "“Little grey hare, did they put you to bed?”",
  None),
 ("— Катюша-то на лавку",
  "— Katyusha-then onto a bench, and Maryusha onto another; Annyushenka the bold a little-pillow handed.",
  "“Katyusha put me on a bench, and Maryusha on another; and Annyushenka, that bold one, gave me a pillow.”",
  "The лавка is the fixed bench that runs along the walls of a peasant house; people sat on it by day and slept on it at night. Hence the value of a pillow."),
 (Z,
  "“Dear-hare grey-one, not beat whether [they] you?”",
  "“Little grey hare, didn’t they beat you?”",
  "«не … ли» asks politely or with a suspicion, ‘didn’t they, by any chance …?’."),
 ("— Катюша-то клюкой",
  "— Katyusha-then with-a-crook, and Maryusha with-a-poker; Annyushenka the bold by the dear-ears tugged.",
  "“Katyusha did, with a crook, and Maryusha with a poker; and Annyushenka, that bold one, pulled me by the ears.”",
  "клюка is a stick with a bent end, to lean on or to rake out a stove with; кочерга is the stove poker. драть, подрать за уши ‘to pull by the ears’ is a child’s punishment; with the fond «ушеньки» it sounds half like a caress, and a hare has plenty to pull. за + accusative names the part one takes hold of."),
 (Z,
  "“Dear-hare grey-one, saw-off whether [they] you?”",
  "“Little grey hare, did they see you off?”",
  "провожать is to go part of the way with a parting guest: the further one goes, the greater the honour."),
 ("— Катюша-то на сѣнецъ",
  "— Katyusha-then to the entry, and Maryusha to the porch; Annyushenka the bold beyond the gates led.",
  "“Katyusha as far as the entry, and Maryusha as far as the porch; and Annyushenka, that bold one, saw me out past the gate.”",
  "The way out of a peasant house: сѣни, the cold entry room; крыльцо, the porch with its steps; and ворота, the gate of the yard. «сѣнецъ» and «крылецъ» are masculine forms used here to rhyme with each other. ворота has only a plural, like English ‘scissors’."),
 # l
 ("l. Тень-потетень",
  "l. Ten-poteten! higher than-the-town [is] a wattle-fence; on the shelf [is] a little-pipe of-peas, on the stove [are] white-loaves, like fire hot, off the stove fell, into the little-pot landed.",
  "l. Ting-a-ting-ting! There’s a wattle fence that’s higher than the town; there’s a pease pipe on the shelf, and there are white rolls on the stove, hot as fire: off the stove they fell, and into the pot they went.",
  "A nonsense jingle, in which one rhyme pulls in the next and nothing has to follow. «Тень-потетень» is only sound, like the twang of a string or the ring of a bell, though тень by itself is ‘shadow’; it is there to rhyme with плетень, a fence of woven branches. полица is a shelf along the wall. What the «трубица гороховая» is we cannot say for certain: трубица is a little tube, гороховая ‘of peas’, perhaps something rolled from pease dough. «на печи» is ‘on top of the stove’, the broad brick oven that filled a corner of the house; hence the rolls fall «съ печки», ‘off’ it. «калачи» / «горячѝ», «упали» / «попали» rhyme."),
 ("Кушайте, бояре",
  "Eat, boyars, of-cooks’ cabbage-soup.",
  "Eat up, my lords, here’s cabbage soup from the cookhouse.",
  "Boyars were the great nobles of old Russia; the word lived on in songs and at weddings, where the guests are called бояре. кушать is the polite word for ‘to eat’. щи, cabbage soup, has only a plural; «щей» is the genitive for ‘some of it’. «пова́рныхъ», with the accent printed, is from поваръ ‘cook’ or поварня ‘cookhouse’."),
 ("Тетка-божатка",
  "Auntie-godmother! sew a shirt, thin, white, [with] a slanting little-collar.",
  "Auntie, godmother! Sew me a shirt, a fine one, a white one, with the collar cut aslant.",
  "Afanasyev’s own footnote on «божатка»: «Крестная мать», ‘godmother’ (the regional dictionary, p. 5). «тонѐньку, бѣлѐньку» are fond forms in the short accusative of song, with the stress printed on the suffix -еньк-. «косой воротокъ», ‘a slanting collar’, is the collar of the Russian peasant shirt, the косоворотка, which opens at the side of the neck, not in the middle. косой is the same word as in косой заяцъ, the squint-eyed hare."),
 ("Поѣду я жениться",
  "Will-ride I to-marry, on a grey, on a brown, on a pale-yellow little-mare.",
  "I’m riding off to get married, on a grey horse, on a brown one, on a little cream-gold mare.",
  "Hence the new shirt. сивка is a grey horse, бурка a dark brown one: the two names together, Сивка-бурка, are the magic horse of the tales. соловый is a horse with a yellowish coat and a pale mane; the usual stress is соло́вый, and it is printed so here. жениться is ‘to marry’ of a man (or of a couple); for a woman Russian says выходить замужъ."),
 ("Кобылка, кобылка",
  "Little-mare, little-mare! not pull-down the drying-barn; in the drying-barn Arina weaves linen, cross-threads-then lays, but not weaves-[them]-to-the-end.",
  "Little mare, little mare, don’t pull down the drying barn! In the barn Arina is weaving linen; she lays in the pattern threads, but she never gets them woven through.",
  "An овинъ is a barn where sheaves were dried over a fire before threshing. Afanasyev’s own footnote on «перетыки»: «Пере́тки — особеннаго рода нить, затканная въ полотно», ‘a special kind of thread woven into the linen’ (the regional dictionary, p. 156). «дотыкиваетъ» is from the same root ткать ‘to weave’, with до- ‘as far as the end’ and the suffix -ива- for something done again and again."),
 ("Шапка-татарка",
  "Cap-Tartar went-off round the shops; beat on the board and remember Moscow.",
  "The Tartar cap went off round the shops; bang on the board, and remember Moscow!",
  "Татарка is a Tartar woman, and here a cap of the Tartar kind; it goes shopping by itself, or on somebody’s head. лавка is ‘shop’ and also ‘bench’, so the cap may just as well be travelling along the benches. A board was beaten as a signal, by a night watchman for one. «татарка» / «лавкамъ» half rhyme; «доску̀» / «Москву» rhyme fully, and that is the whole reason for Moscow."),
 ("Какъ на Вологдѣ",
  "How in Vologda vodka [is] at three half-kopecks the bucket, though drink, though pour, though douse-yourself!",
  "In Vologda now the vodka’s three half-kopecks a bucket: drink it, or pour it, or souse yourself in it!",
  "«Какъ» at the head of a song line only opens it, ‘now, in Vologda …’. Vologda is a town in the north. вино in village speech is usually vodka. ведро, a bucket, was also the official measure of drink, about twelve litres, so the price is a dream of plenty. «хоть … хоть … хоть …» + imperative: ‘you can … or … or …, as you like’."),
 ("Куколка, куколка",
  "Little-doll, little-doll! why long not lived? I feared the pip.",
  "Little doll, little doll, why didn’t you live long? — I was afraid of the pip.",
  "Afanasyev’s own footnote on «гляча»: «Вмѣсто: для-ча(чего)», ‘Instead of: for what’, that is, ‘why’. The doll’s answer has no quotation marks or dash in the print. «долго не жила» is ‘did not live long’; жить is also ‘to stay’, so it could be ‘why did you not stay long?’. типунъ, the pip, is a hard growth on the tongue of a hen; «типунъ тебѣ на языкъ!», ‘the pip on your tongue!’, is still said to someone who speaks of bad luck. бояться ‘to fear’ takes the genitive."),
 ("А типунъ-то",
  "But the pip-then [is] not a judge, and the judge-then [is] an ankle-bone.",
  "But the pip’s no judge; the judge is Ankle-Bone.",
  "Why should the pip be a judge? Perhaps because an older rhyme had тіунъ (also тивунъ), a prince’s steward who sat as judge in old Russia, and when that word was forgotten the tellers put in one that sounded like it. This is our guess; the print has only the pip. The first «А» is ‘but’ in reply, the second ‘and, while’. лодыга is the ankle or ankle-bone; such bones, from sheep, were also children’s playing pieces. It is made into a person here, with children in the next line, and the nonsense is surely meant."),
 ("Лодыгины дѣти",
  "Ankle-Bone’s children want to-fly-away to Ivan’s town.",
  "Ankle-Bone’s children want to fly away to Ivan’s town.",
  "«Лодыгины» is a possessive adjective in -инъ, and also sounds like an ordinary surname, the Lodygins. «улетѣти» has the old infinitive ending -ти, to rhyme with «дѣти». «Ивановъ городъ» is the same sort of name as «Иваново село» in the jingle under g."),
 ("Они по грамоткѣ",
  "They by a-little-letter write, on a maiden breathe.",
  "They’re writing a letter apiece, and breathing on a maid.",
  "You have met this rhyme in the jingle under d, «Грамоту пишутъ, на дѣвицу здышутъ», where Afanasyev guessed ‘sighing after a maiden’. Here the teller has the plain word «дышутъ» ‘breathe’, but the sense may well be the same. «по грамоткѣ» with по in its sharing-out sense is ‘a letter each’."),
 ("Дѣвица, дѣвица",
  "Maiden, maiden! go for a-little-water.",
  "Maiden, maiden, go and fetch some water!",
  "Jingle d again, with «поди по водицу» for «сходи за водицей»: по + accusative, ‘to go for, to fetch’, is the country way of saying it. The stress may shift to дѣви́ца to rhyme with води́ца."),
 ("На дорогѣ-то",
  "On the road-then wolves peas threshed, the priest’s lads to-the-priest-then told, the priest’s-wife-then from the stove broke-off [her] shoulders.",
  "On the road the wolves were threshing peas; the priest’s boys went and told the priest; and the priest’s wife came off the stove and broke her shoulders.",
  "A topsy-turvy scene, held together by its sounds: «молотили», «сказали» at the ends of the phrases, then the full rhyme «съ печи» / «плечи». «поповы» is the possessive adjective of попъ ‘priest’, the everyday and not very respectful word. The last clause is squeezed for the rhyme: she fell from the stove, it seems, where people slept, in her hurry to see."),
 ("Сёмъ-пересёмъ",
  "Syom-peresyom on the little-shovel [is] baked; a peasant a song sang, on the cabbage-patch sat-down,",
  "Syom-peresyom was baked on the shovel; a peasant sang a song, sat down in the cabbage patch,",
  "«Сёмъ-пересёмъ» is as good as untranslatable: it is made like a paired word, with a hint of семь ‘seven’ and perhaps of the name Сёма, Семёнъ. Whatever it is, it is baked like bread; the лопатка is the flat wooden shovel that puts loaves in the oven. капустникъ is taken as a cabbage patch; the word can also be a cabbage pie, and with a feast to follow the jingle may well mean that. «Сёмъ» / «испеченъ» (said испечёнъ) and «спѣлъ» / «сѣлъ» / «съѣлъ» rhyme."),
 ("съѣлъ три короба",
  "ate-up three hampers of-pancakes, three stacks of-pies, a side-lane of-horned-tarts, an entry-place(?) of-white-loaves, a chaff-barn of-cloudy-kvass, a drying-barn of-kisel, a ladle of-cabbage-soup!",
  "and ate three hampers of pancakes, three woodstacks of pies, a side lane of crimped tarts, a whole yardful of white rolls, a chaff barn of thick kvass, a drying barn of kisel, and a ladle of cabbage soup!",
  "The feast is measured in farm buildings, and ends with a single ladle. костёръ here is a stack of firewood, not a bonfire; заулокъ is a side lane; рогульки, from рогъ ‘horn’, are small tarts with pinched-up corners. «заходъ», from заходить ‘to go in’, is uncertain: it is some place one goes into (the word was also used for a privy, which would suit the joke). ‘Yard’ is our guess. мякинница is a shed for chaff. кисель is a sour jelly of oats or rye, and was food, not a drink. Afanasyev’s own footnote on «суло́ю»: ‘Суло́й: cloudy kvass, and the thick wort from which rye kisel is boiled’ (the regional dictionary, p. 220). His last footnote gives two variants of the jingle. The first: ‘Tprushki, tprushki! in the town there are twists, white rolls are hanging, hot as fire; in Piter [St Petersburg] vodka is three half-kopecks a bucket: drink it, or pour it, or souse yourself and turn yourself about! Ton-tonany! pies with oats, obalikha (that is salamata, a flour porridge; the regional dictionary, p. 131) with kisel, and porridge with milk: that’s just right for the teeth!’ The second: ‘Lord have mercy! on the box-bench Danilo, on the wall-bench Flor, on the stove a verdict, in the stove white rolls, hot as fire, baked for the boyars. The boyars drove up, and brought their dogs; the dogs went wild and bit the priest.’"),
 # m
 ("m. Нутко",
  "m. Come-now, uncle Kornilo, harness you the mare, at Makary’s on the sand shake-off grief-sorrow: stands home-brew in a little-birch-tub, home-brew heady [is] heady, merry [is] the tipsy head!",
  "m. Come on, Uncle Kornilo, harness up your mare, and at Makary’s, on the sand, shake off your grief and care: there’s home brew standing in the birch-bark tub, heady brew, how heady, and a merry thing is a tipsy head!",
  "A drinking song. «Нутко» is ну ‘come on’ with softening -тко; the -ко of «запрягай-ко» does the same work. дядюшка, ‘dear uncle’, is a friendly address to any older man. «у Макарья» ‘at Makary’s’ is most likely the great fair named after the monastery of St Macarius on the Volga, later moved to Nizhny Novgorod. «приразмычь» is a folk imperative, from размыкать ‘to scatter, to shake off’, as in размыкать горе. «горё-тоску», a paired noun, is stressed on the ё by the print, where the standard is го́ре. бражка is home-brewed beer. Afanasyev’s own footnote on «туяску»: «Туесъ — берестяный буракъ», ‘a birch-bark tub with a lid’ (the regional dictionary, p. 233). «пьяная пьяна» doubles the word to strengthen it: пьяный is ‘drunk’, and, of a drink, ‘strong’."),
 ("Бражка порняй",
  "Home-brew brisker drink-up!......",
  "Drink up the brew, and look sharp!......",
  "Afanasyev’s own footnote on «порняй»: «По́рно — крѣпко, скоро, прытко», ‘strongly, quickly, briskly’ (the regional dictionary, p. 171); «порняй» looks like its comparative, ‘more briskly’, for порнѣй. It could also go with the brew: ‘the brew is stronger: drink up!’. «Бражка» stands in the nominative, though it is what is to be drunk: folk speech, above all in the north, sometimes leaves the object so. The row of dots is in the print: the song breaks off."),
 # n
 ("n. Пошелъ",
  "n. Went-off a colonel to-stroll, caught a birdie-little-quail; the birdie-little-quail to-drink felt-like, rose-flew, fell-vanished, under the ice landed, a priest caught, a priest a priest’s-son, Pyotr Petrovich.",
  "n. A colonel went out for a stroll, and caught a birdie, a little quail; the birdie, the little quail, was wanting a drink: up she rose and flew, down she fell and was gone, in under the ice she went, and caught a priest, a priest and priest’s son, Pyotr Petrovich.",
  "A tongue-twister: almost every word begins with п. Say it aloud: Pošël polkovnik poguljatʹ … Notice how many of the verbs begin with по-; in «погулять» it means ‘for a while’, in «полетѣла» ‘set off’. The paired verbs «поднялась-полетѣла», «пала-пропала» run together without ‘and’. «попала» is ‘landed, got (into)’, «поймала» ‘caught’. поповичъ is a priest’s son. «попа поповича» can be one man, ‘a priest, himself a priest’s son’, or two; the single name at the end speaks for one."),
 # o
 ("o. Однажды",
  "o. Once said about herself the turnip: “I, the turnip, with honey [am] good!”",
  "o. The turnip once said of herself: “I’m a fine thing, I, the turnip, with honey!”",
  "A tiny fable. рѣпа, the turnip, is feminine in Russian and мёдъ, honey, is masculine, so they speak as she and he. «о себѣ» is ‘about herself’: себя ‘oneself’ in the prepositional case after о. «хороша» is the short feminine of хорошій ‘good’, and «хорошъ» in the answer the short masculine. съ + instrumental, «съ мёдомъ», is ‘with honey’."),
 ("— Поди прочь",
  "— Go away, braggart! answered to-her the honey, I even without you [am] good.",
  "“Get away with you, boaster!” the honey answered her. “I’m fine without you too.”",
  "The print puts only a dash before the honey’s words, and none after them, so the speech tag «отвѣчалъ ей мёдъ» sits in the middle unmarked. хвастунья is a female boaster; a man is хвастунъ. «и безъ тебя»: и here is ‘even, too’, not ‘and’. The point: honey makes a turnip good, but it does not need the turnip."),
 ("(Двѣ послѣднія",
  "(The two last [were] written-down in Tver province.)",
  "(The last two were recorded in Tver province.)",
  "The collector’s line. «Двѣ послѣднія» is feminine, to agree with прибаутки ‘jingles’, and so covers n and o; for h to m the print names no place. Tver province lay on the upper Volga, north-west of Moscow. The line does not name the collector."),
]

src, _ = A.emended(TID)
sents, ei = [], 0
for b in src["blocks"]:
    text, starts = b["text"], []
    pos = 0
    # entries whose marker is found, in order, in this block
    while ei < len(ENTS):
        at = text.find(ENTS[ei][0], pos)
        if at < 0:
            break
        starts.append((at, ei)); pos = at + 1; ei += 1
    if not starts or starts[0][0] != 0:
        raise SystemExit("block does not open with a unit: %r" % text[:60])
    for k, (at, e) in enumerate(starts):
        end = starts[k + 1][0] if k + 1 < len(starts) else len(text)
        u = {"t": text[at:end].rstrip(" "), "l": ENTS[e][1], "i": ENTS[e][2]}
        if ENTS[e][3]:
            u["n"] = ENTS[e][3]
        sents.append(u)
if ei != len(ENTS):
    raise SystemExit("marker not found: %r" % ENTS[ei][0])

out = {
 "title": "Прибаутки",
 "titleEn": "Jingles (second part)",
 "about": "Tale 36 of the fourth part of Afanasyev’s collection, under its printed title Прибаутки: twenty-two short jingles, of which this part gives h to o (the print has no i or j). The birds of the sea are given ranks and trades, a little grey hare tells how three girls entertained him, one rhyme pulls in the next in a long string of nonsense, and a turnip boasts to the honey. The 1860 spelling is kept exactly (ѣ, і, the final ъ); the ѣ→е button shows each word as Russian has been spelled since 1918.",
 "sayNames": ["крылошане", "штуковаты", "жаворон", "понаплетка", "суслонам", "щепотко", "взорят", "Аннюшенька", "Марьюша", "сенец", "крылец", "тень-потетень", "божатка", "перетыки-то", "гляча", "типуна", "лодыга", "сём-пересём", "мякинницу", "сулою", "Корнило", "приразмычь", "туяску", "порняй"],
 "sentences": sents,
}
json.dump(out, open(os.path.join(HERE, "units.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
nf = os.path.join(HERE, "novel-forms.json")
if not os.path.exists(nf) or "--forms" in sys.argv:   # the glossary fills up once the part is built
    g = json.load(open(os.path.join(A.ROOT, "afanasyev-glossary.json"), encoding="utf-8"))["glossary"]
    new = {}
    for n, u in enumerate(sents, 1):
        for x in A.tokens(u["t"]):
            k = A.word_key(x)
            if k not in g and n not in new.setdefault(k, []):
                new[k].append(n)
    json.dump({k: v for k, v in new.items() if v}, open(nf, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(sents), "units")
