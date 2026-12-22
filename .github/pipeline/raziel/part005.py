# Sefer Raziel ha-Malakh, Amsterdam 1701, last line of fol. 4a and fol. 4b (scan pp. 7-8): more names for
# the seasons, each for one kind of work (cattle, camels, birds, fire and fever, blindness, storms, rain,
# snow and hail, springs). Eleven paragraphs; the twelfth (the sea) runs onto the next page, part 6.
# t = the print, letter for letter (unpointed), with editor's punctuation; corrections listed in EMEND.
# v = the editor's vocalization, word for word with t. Letter-numerals are spelled out in v.
# The vocalization of the magical names is a guess: the print gives only consonants.
# Each unit: (t, v, tr, l, i, n, flags). Names are marked automatically below.
import re as _re

EMEND = []


def _cap(what):
    return "The %s as printed (Amsterdam 1701, fol. 4b): the names are read from worn type, so check them here" % what


FIG = {
    1: [{"f": "head-p7.png", "w": 1200, "h": 35, "cap": "The paragraph's first line, at the foot of fol. 4a"},
        {"f": "season5.png", "w": 1200, "h": 75, "cap": _cap("rest of the paragraph")}],
    3: [{"f": "season6.png", "w": 1200, "h": 99, "cap": _cap("paragraph")}],
    5: [{"f": "season7.png", "w": 1200, "h": 142, "cap": _cap("paragraph")}],
    7: [{"f": "season8.png", "w": 1200, "h": 174, "cap": _cap("paragraph")}],
    10: [{"f": "season9.png", "w": 1200, "h": 106, "cap": _cap("paragraph")}],
    12: [{"f": "season10.png", "w": 1200, "h": 103, "cap": _cap("paragraph")}],
    14: [{"f": "season11.png", "w": 1200, "h": 104, "cap": _cap("paragraph")}],
    16: [{"f": "season12.png", "w": 1200, "h": 133, "cap": _cap("paragraph")}],
    18: [{"f": "season13.png", "w": 1200, "h": 173, "cap": _cap("paragraph")}],
    21: [{"f": "season14.png", "w": 1200, "h": 105, "cap": _cap("paragraph")}],
    23: [{"f": "season15.png", "w": 1200, "h": 140, "cap": _cap("paragraph")}],
}

U = [
# 1
("ואם בתקופה ראשונה נפשך למיסר בעירא דכיא, אמור שם יום חמישי בשבת בתקופ׳ אברימו״נס, ושם יהו״ה פני״ות, ושם מזל טלה שפט״ן,",
 "וְאִם בִּתְקוּפָה רִאשׁוֹנָה נַפְשָׁךְ לְמֵיסַר בְּעִירָא דַּכְיָא אֱמוֹר שֵׁם יוֹם חֲמִישִׁי בְּשַׁבָּת בִּתְקוּפָה אַבְרִימוֹנַס וְשֵׁם אֲדֹנָי פַּנְיוֹת וְשֵׁם מַזַּל טָלֶה שַׁפְטָן",
 "Ve-im bi-tkufa rishona nafshakh lemeisar be'ira dakhya, emor shem yom chamishi be-shabat bi-tkufa Avrimonas, ve-shem Adonay Panyot, ve-shem mazal Tale Shaftan,",
 "And if in the first season your soul [is] to bind clean cattle, say the name of the fifth day in the week in the season: Avrimonas; and the name of YHWH: Panyot; and the name of the sign Aries: Shaftan;",
 "If in the first season you wish to bind clean cattle, say the name of Thursday in that season, Avrimonas; the name of the Lord, Panyot; and the name of the sign of Aries, Shaftan;",
 "The lists go round the four seasons again, each time for a new kind of work; this page begins with cattle. בעירא דכיא, 'clean cattle', are the animals the Torah allows to be eaten. למיסר, 'to bind', here means to hold them, to keep them from straying or being harmed. יום חמישי בשבת is Thursday; the days go on from where the last page stopped (Wednesday). בתקופ׳ is abbreviated in the print. The names are read from worn type in which mem and samekh, dalet and resh, bet and kaf, gimel and nun look alike; the printed lines are shown above, and the vowels are guesses.",
 {"p": True}),
# 2
("ושם משה ואהרן ויהושע בן נון קדישי עליונין דאל״הא בונק״ס. ברא״ות ומטב״רת גד״ג סבליות״אות, ושבעה שמות, אינון שר״יין ואיס״רין:",
 "וְשֵׁם מֹשֶׁה וְאַהֲרֹן וִיהוֹשֻׁעַ בִּן נוּן קַדִּישֵׁי עֶלְיוֹנִין דֶּאֱלָהָא בּוֹנְקַס בְּרָאוֹת וּמַטְבֶּרֶת גַּדָג סַבְלְיוֹתָאוֹת וְשִׁבְעָה שֵׁמוֹת אִנּוּן שָׁרַיִן וְאָסְרִין",
 "ve-shem Moshe ve-Aharon vi-Yhoshua bin Nun kadishei elyonin de-Elaha Bonkas. Bra'ot u-Matberet Gadag Savlyota'ot, ve-shiv'a shemot, inun sharayin ve-asrin.",
 "and the name of Moses and Aaron and Joshua son of Nun, holy ones, high ones of God: Bonkas; Bra'ot and Matberet, Gadag, Savlyota'ot; and seven names; they loose and bind.",
 "and by the name of Moses, Aaron and Joshua son of Nun, the holy and exalted ones of God, say Bonkas, Bra'ot, Matberet, Gadag and Savlyota'ot: seven names. They loose and they bind.",
 "Moses, Aaron and Joshua are named because they led Israel's flocks and herds through the wilderness. The syntax is loose: ושם, 'and the name of', seems to call on the three as holy powers, after which the names follow. דאל״הא, 'of God' (Aramaic אלהא), is written with gershayim like the names. The period after בונק״ס is the print's. The colon is the print's.",
 {"nmw": ["בונק״ס", "ברא״ות", "גד״ג", "דאל״הא", "ומטב״רת", "סבליות״אות"]}),
# 3
("ואם בתקופה שנייה נפשך למיסר בעירא, אמור יום ששי בשבת אתרוף כאשר שם, ושם התקופה השנית נמו״אל צדקי״אל עני״אל, ושר״ה אבי״ר אביר״ים, ושם יהו״ה אנכ״ון,",
 "וְאִם בִּתְקוּפָה שְׁנִיָּה נַפְשָׁךְ לְמֵיסַר בְּעִירָא אֱמוֹר יוֹם שִׁשִּׁי בְּשַׁבָּת אַתְרוֹף כַּאֲשֶׁר שֵׁם וְשֵׁם הַתְּקוּפָה הַשֵּׁנִית נְמוּאֵל צַדְקִיאֵל עֲנִיאֵל וְשָׂרָהּ אֲבִיר אַבִּירִים וְשֵׁם אֲדֹנָי אַנְכּוֹן",
 "Ve-im bi-tkufa shniya nafshakh lemeisar be'ira, emor yom shishi be-shabat Atrof ka-asher shem, ve-shem ha-tkufa ha-shenit Nemuel Tsadkiel Aniel, ve-sarah Avir Abirim, ve-shem Adonay Ankon,",
 "And if in the second season your soul [is] to bind cattle, say [the name of] the sixth day in the week: Atrof, as the name [is]; and the name of the second season: Nemuel, Tsadkiel, Aniel; and its prince: Avir Abirim; and the name of YHWH: Ankon;",
 "If in the second season you wish to bind cattle, say the name of Friday, Atrof, as it stands; the names of the second season are Nemuel, Tsadkiel and Aniel; its prince is Avir Abirim; and the name of the Lord, Ankon;",
 "Friday, the sixth day. כאשר שם, 'as the name', is unclear; perhaps 'just as it is written'. The angels of the second season are almost the same as on the last page (Gamliel, Tsadkiel, Aniel), and the prince Avir Abirim matches Avid Abirim there: in this type dalet and resh look alike. ושר״ה, 'and its prince', is printed with gershayim.",
 {"p": True}),
# 4
("ומזל סרט״ן קהד״ר, ואל״ין תנוני״אל בנב״ור איפטן, ושבעה שמות, אסור גדיהון וגרמיהון:",
 "וּמַזַּל סַרְטָן קַהְדַר וְאִלֵּין תְּנוּנִיאֵל בַּנְבּוֹר אִיפְטָן וְשִׁבְעָה שֵׁמוֹת אֱסוֹר גְּדָיֵיהוֹן וְגַרְמֵיהוֹן",
 "u-mazal Sartan Kahdar, ve-ilein Tenuniel Banbor Iftan, ve-shiv'a shemot, esor gedayehon ve-garmehon.",
 "and the sign Cancer: Kahdar; and these: Tenuniel, Banbor, Iftan; and seven names; bind their kids and their bones.",
 "the sign of Cancer is Kahdar; and the rulers are Tenuniel, Banbor and Iftan: seven names. Then bind their young and their limbs.",
 "Kahdar, the name of Cancer, is the same as on the last page. ואל״ין is printed with gershayim but is Aramaic ואלין, 'and these', which introduces the rulers' names elsewhere on this page. The colon is the print's.",
 {}),
# 5
("ואם בתקופה שלישית נפשך למיסר גמלא, אמור שם ד׳ בשבת אנתכ״ון, ושם תקופה שלישית שמסי״אל ואשמר״א וגברי״אל, ושרה א״ל בר״א, או״ר שמש״א סופתנ״ין, ומזל מאזנים תנגב״ון, ואין בקנקפ״תו מנכב״הו אנומיכה״ון, ושבעה שמות,",
 "וְאִם בִּתְקוּפָה שְׁלִישִׁית נַפְשָׁךְ לְמֵיסַר גַּמְלָא אֱמוֹר שֵׁם אַרְבָּעָה בְּשַׁבָּת אַנְתַכּוֹן וְשֵׁם תְּקוּפָה שְׁלִישִׁית שַׁמְסִיאֵל וְאַשְׁמְרָא וְגַבְרִיאֵל וְשָׂרָהּ אֵל בָּרָא אוֹר שִׁמְשָׁא סוּפְתָנִין וּמַזַּל מֹאזְנַיִם תַּנְגְּבוֹן וְאִלֵּין בְּקַנְקַפְתּוֹ מַנְכְּבָהוּ אֲנוֹמִיכָהוֹן וְשִׁבְעָה שֵׁמוֹת",
 "Ve-im bi-tkufa shlishit nafshakh lemeisar gamla, emor shem arba'a be-shabat Antakon, ve-shem tkufa shlishit Shamsiel ve-Ashmera ve-Gavriel, ve-sarah El Bara, Or Shimsha Suftanin, u-mazal Moznayim Tangvon, ve-ilein Bekankafto Mankhvahu Anomikhahon, ve-shiv'a shemot,",
 "And if in the third season your soul [is] to bind a camel, say the name of [day] four in the week: Antakon; and the name of the third season: Shamsiel and Ashmera and Gabriel; and its prince: El Bara; Or Shimsha Suftanin; and the sign Libra: Tangvon; and these: Bekankafto, Mankhvahu, Anomikhahon; and seven names;",
 "If in the third season you wish to bind a camel, say the name of Wednesday, Antakon; the names of the third season are Shamsiel, Ashmera and Gabriel; its prince is El Bara; [then] Or Shimsha Suftanin; the name of Libra is Tangvon; and the rulers are Bekankafto, Mankhvahu and Anomikhahon: seven names.",
 "ד׳ בשבת, 'four in the week', is Wednesday; ד׳ is the letter-numeral 4, said ארבעה. א״ל בר״א, the prince's name, reads like Hebrew אל ברא, 'God created'. או״ר שמש״א may be a garbled 'and the name of the sun' (ושם שמשא), which the other paragraphs have at this point; it looks like 'light of the sun'. Suftanin matches Sufotonin, the name of the Lord in the third season on the last page. ואין is printed so; it is read as ואלין, 'and these', as in the other paragraphs.",
 {"p": True, "fig": [{"f": "season7.png", "w": 1200, "h": 142, "cap": "The paragraph as printed (Amsterdam 1701, fol. 4b): the names are read from worn type, so check them here"}], "nmw": ["אנתכ״ון", "או״ר", "אנומיכה״ון", "א״ל", "בקנקפ״תו", "בר״א", "ואשמר״א", "וגברי״אל", "מנכב״הו", "סופתנ״ין", "שמסי״אל", "שמש״א", "תנגב״ון"]}),
# 6
("ושר וסב שער מן דידית וטמור בארעא, ואשבע אלוהי, וישיב גמלא עד עפרא, ואם תיצבי דייחי, אפיק שערא מן תחות ארעא דיחמי שמשא, והוא מתנות:",
 "וּשְׁרֵי וְסַב שְׂעַר מִן דִּידֵיהּ וּטְמוֹר בְּאַרְעָא וְאַשְׁבַּע עֲלוֹהִי וְיֵשֵׁיב גַּמְלָא עַד עַפְרָא וְאִם תִּצְבֵּי דְּיֵיחֵי אַפֵּיק שַׂעְרָא מִן תְּחוֹת אַרְעָא דְּיֶחֱמֵי שִׁמְשָׁא וְהוּא מַתְנוֹת",
 "u-shrei ve-sav se'ar min dideh u-tmor be-ar'a, ve-ashba alohi, ve-yeshev gamla ad afra, ve-im titsbei de-yeichei, apeik sa'ra min tchot ar'a de-yechemei shimsha, ve-hu matnot.",
 "And begin, and take hair from its own and bury [it] in the earth, and adjure over it, and the camel sits down to the dust; and if you wish that it live, bring the hair out from under the earth, that the sun may see [it], and it [is] (?).",
 "Then take some of the camel's own hair, bury it in the ground and pronounce the oath over it, and the camel will lie down in the dust. When you want it to live, dig the hair out from under the ground so that the sun sees it, and it will [rise] (?).",
 "A small rite of sympathetic magic: the camel's hair, buried, holds the camel down; brought back into the sunlight, it releases it. ושר is read as ושרי, 'and begin' (or 'and loose'); דידית as דידיה, 'its own'; אלוהי, printed with alef, as עלוהי, 'over it'. והוא מתנות, the last words, are obscure; a verb meaning 'it rises' or 'it goes' is expected. The colon is the print's.",
 {}),
# 7
("ואם בתקופה רביעאה נפשך למיסר עופא, סב לכון דביא חד כמה דמינה, ואמור שם ארעא בשובת׳ מאכל חד,",
 "וְאִם בִּתְקוּפָה רְבִיעָאָה נַפְשָׁךְ לְמֵיסַר עוֹפָא סַב לְכוֹן דַּבְיָא חַד כְּמָה דְּמִינֵהּ וֶאֱמוֹר שֵׁם אַרְעָא בְּשׁוּבְתָּא מֵיכַל חַד",
 "Ve-im bi-tkufa revi'a'a nafshakh lemeisar ofa, sav lekhon dabya chad kema de-mineh, ve-emor shem ar'a be-shuvta meikhal chad,",
 "And if in the fourth season your soul [is] to bind birds, take for yourselves one dabya, as of its kind, and say the name of the earth in the week (?), one food (?);",
 "If in the fourth season you wish to bind birds, take one bird of the same kind, and say the name of the earth …;",
 "The opening is obscure. עופא, 'birds'. דביא is unknown; with כמה דמינה, 'as of its kind' (מין, 'kind'), it seems to mean a decoy of the same species as the birds to be caught. בשובת׳ מאכל חד, 'in the week (?), one food', makes no clear sense and is left untranslated in the idiomatic version.",
 {"p": True}),
# 8
("ושם רוח מזרח סידרא״ון, ושרה גברי״אל רפ״אל אורי״אל, ושם תקופה רביעית אגד״אל גדורי״אל ברכיאל, ושרה רבי״ו הרפ״א, ושם יהו״ה אבל״חד, אשכ״ור כחר״ון בסר״ון שחד״ון קלה״ון, ושם מזל גדי שג״ר לו״י,",
 "וְשֵׁם רוּחַ מִזְרָח סִידְרָאוֹן וְשָׂרָהּ גַּבְרִיאֵל רְפָאֵל אוּרִיאֵל וְשֵׁם תְּקוּפָה רְבִיעִית אַגְדָאֵל גְּדוּרִיאֵל בִּרְכִיאֵל וְשָׂרָהּ רַבְיוֹ הַרְפָא וְשֵׁם אֲדֹנָי אַבְלְחַד אַשְׁכּוֹר כַּחְרוֹן בַּסְרוֹן שַׁחְדוֹן קַלְהוֹן וְשֵׁם מַזַּל גְּדִי שְׁגַר לֵוִי",
 "ve-shem ruach mizrach Sidraon, ve-sarah Gavriel Refael Uriel, ve-shem tkufa revi'it Agda'el Gduriel Birkhiel, ve-sarah Ravyo Harpa, ve-shem Adonay Avlechad, Ashkor Kachron Basron Shachdon Kalhon, ve-shem mazal Gdi Shgar Levi,",
 "and the name of the east wind: Sidraon; and its prince: Gabriel, Raphael, Uriel; and the name of the fourth season: Agdael, Gduriel, Birkhiel; and its prince: Ravyo Harpa; and the name of YHWH: Avlechad; Ashkor, Kachron, Basron, Shachdon, Kalhon; and the name of the sign Capricorn: Shgar Levi;",
 "the name of the east wind is Sidraon, and its princes are Gabriel, Raphael and Uriel; the names of the fourth season are Agdael, Gduriel and Birkhiel, and its prince Ravyo Harpa; the name of the Lord is Avlechad; [the names of the sun] are Ashkor, Kachron, Basron, Shachdon and Kalhon; and the name of Capricorn is Shgar Levi;",
 "Most of these names repeat the fourth season of the last page, with small differences that are probably misreadings in the print or here: Gduriel for Gdudiel, Shgar Levi for Shnad Levi, Shachdon and Kalhon for Shachron and Kalron. The words 'the name of the sun' are missing before Ashkor. גדי is printed with a letter like nun (נדי) and read as גדי, Capricorn.",
 {"nmw": ["אבל״חד", "אגד״אל", "אורי״אל", "אשכ״ור", "בסר״ון", "ברכיאל", "גברי״אל", "גדורי״אל", "הרפ״א", "יהו״ה", "כחר״ון", "לו״י", "סידרא״ון", "קלה״ון", "רבי״ו", "רפ״אל", "שג״ר", "שחד״ון"]}),
# 9
("ואלין ואמור נקל״א דמ״א שבני״אל שנאתי״אל עוברי״אל טנבי״אל מרוח מזרח, ושבע שמות, ואמור: השלך לי עוף פלוני באתר פלוני:",
 "וְאִלֵּין וֶאֱמוֹר נַקְלָא דַּמָּא שְׁבָנִיאֵל שְׂנָאתִיאֵל עוֹבַרִיאֵל טַנְבִּיאֵל מֵרוּחַ מִזְרָח וְשֶׁבַע שֵׁמוֹת וֶאֱמוֹר הַשְׁלֵךְ לִי עוֹף פְּלוֹנִי בְּאַתַר פְּלוֹנִי",
 "ve-ilein ve-emor Nakla Dama Shvaniel Snatiel Ovari'el Tanbiel me-ruach mizrach, ve-sheva shemot, ve-emor: hashlekh li of ploni be-atar ploni.",
 "And these, and say: Nakla, Dama, Shvaniel, Snatiel, Ovariel, Tanbiel, from the east wind; and seven names; and say: Cast down for me the bird So-and-so in the place So-and-so.",
 "And these are the rulers; say: Nakla, Dama, Shvaniel, Snatiel, Ovariel and Tanbiel, from the east wind: seven names. Then say: 'Bring down for me such-and-such a bird in such-and-such a place.'",
 "השלך לי, 'cast down for me', in Hebrew, among Aramaic: the birds are to be brought down to the ground where the user wants them. פלוני, 'So-and-so', is where the user names the bird and the place; באתר, 'in the place' (Aramaic). The colon is the print's.",
 {"nmw": ["דמ״א", "טנבי״אל", "נקל״א", "עוברי״אל", "שבני״אל", "שנאתי״אל"]}),
# 10
("ואם בתקופה ראשונה נפשך למיסר עיפא מסאבא, אמור יום שני בשבת העשר, ושם רוח מערב בחילר״ך, ושם שרה ידידי״אל וואל ושמ״אל,",
 "וְאִם בִּתְקוּפָה רִאשׁוֹנָה נַפְשָׁךְ לְמֵיסַר עוֹפָא מְסָאֲבָא אֱמוֹר יוֹם שֵׁנִי בְּשַׁבָּת הֶעָשָׂר וְשֵׁם רוּחַ מַעֲרָב בַּחִילְרַךְ וְשֵׁם שָׂרָהּ יְדִידִיאֵל וְוָאֵל וְשַׁמְאֵל",
 "Ve-im bi-tkufa rishona nafshakh lemeisar ofa mesa'ava, emor yom sheni be-shabat He'asar, ve-shem ruach ma'arav Bachilrakh, ve-shem sarah Yedidiel ve-Vael ve-Shamel,",
 "And if in the first season your soul [is] to bind unclean birds, say [the name of] the second day in the week: He'asar; and the name of the west wind: Bachilrakh; and the name of its prince: Yedidiel and Vael and Shamel;",
 "If in the first season you wish to bind unclean birds, say the name of Monday, He'asar; the name of the west wind is Bachilrakh; and its princes are Yedidiel, Vael and Shamel;",
 "עיפא מסאבא, 'unclean birds' (Aramaic מסאב, 'unclean'), the birds of prey and carrion of Lev 11:13–19; עיפא is read as עופא. Monday follows from Sunday on the last page's lists, though the days on this page do not run in a simple order. העשר looks like Hebrew 'the ten', here a name. Yedidiel, 'God's beloved'. ושמ״אל may be וסמ״אל, Samael, as in the parallel lists below.",
 {"p": True}),
# 11
("ושם תקופה ראשונה סמ״אל וענ״אל וגנשו״רש, ושרה ושם יהו״ה, ומזל שור דכר״ון, ואל״ין ירש״אל ירכתי״אל וענוב״ין סמ״אל, ושבע שמות, אקימו לי את עוף מסאב פלוני:",
 "וְשֵׁם תְּקוּפָה רִאשׁוֹנָה סַמָּאֵל וַעֲנָאֵל וְגַנְשׁוּרַשׁ וְשָׂרָהּ וְשֵׁם אֲדֹנָי וּמַזַּל שׁוֹר דַּכְרוֹן וְאִלֵּין יְרַשְׁאֵל יַרְכְּתִיאֵל וַעֲנוּבִין סַמָּאֵל וְשֶׁבַע שֵׁמוֹת אֲקִימוּ לִי אֶת עוֹף מְסָאַב פְּלוֹנִי",
 "ve-shem tkufa rishona Samael va-Anael ve-Ganshurash, ve-sarah ve-shem Adonay, u-mazal Shor Dakhron, ve-ilein Yerashel Yarkhtiel va-Anuvin Samael, ve-sheva shemot, akimu li et of mesa'av ploni.",
 "and the name of the first season: Samael and Anael and Ganshurash; and its prince, and the name of YHWH; and the sign Taurus: Dakhron; and these: Yerashel, Yarkhtiel and Anuvin, Samael; and seven names; raise up for me the unclean bird So-and-so.",
 "the names of the first season are Samael, Anael and Ganshurash; [the names of] its prince and of the Lord [are missing]; the name of Taurus is Dakhron; and the rulers are Yerashel, Yarkhtiel, Anuvin and Samael: seven names. Then say: 'Raise up for me such-and-such an unclean bird.'",
 "The season's angels are those of the last page's first season. After ושרה, 'and its prince', and ושם יהו״ה, 'and the name of YHWH', the print gives no names: something has dropped out. שור, 'ox', is Taurus, the second sign of the first season. אקימו לי, 'raise up for me', perhaps 'make it rise and fly off'. The colon is the print's.",
 {}),
# 12
("ואם בתקופה שנייה נורא ואשתא, אמור שם יום שלישי בשבת קח דרש״ן, ושם רוח צפון סלנ״ש, ושרה עזרי״אל זכרי״אל שמשי״אל, ושם שנייה כמני״אל צדקי״אל עני״אל,",
 "וְאִם בִּתְקוּפָה שְׁנִיָּה נוּרָא וְאֶשָּׁתָא אֱמוֹר שֵׁם יוֹם שְׁלִישִׁי בְּשַׁבָּת קַח דַּרְשָׁן וְשֵׁם רוּחַ צָפוֹן סַלְנַּשׁ וְשָׂרָהּ עַזְרִיאֵל זַכְרִיאֵל שִׁמְשִׁיאֵל וְשֵׁם שְׁנִיָּה כַּמְנִיאֵל צַדְקִיאֵל עֲנִיאֵל",
 "Ve-im bi-tkufa shniya nura ve-eshata, emor shem yom shlishi be-shabat Kach Darshan, ve-shem ruach tsafon Salnash, ve-sarah Azriel Zakhriel Shimshiel, ve-shem shniya Kamniel Tsadkiel Aniel,",
 "And if in the second season — fire and fever — say the name of the third day in the week: Kach Darshan; and the name of the north wind: Salnash; and its prince: Azriel, Zakhriel, Shimshiel; and the name of the second: Kamniel, Tsadkiel, Aniel;",
 "If in the second season [you wish to bind] fire and fever, say the name of Tuesday, Kach Darshan; the name of the north wind is Salnash, and its princes are Azriel, Zakhriel and Shimshiel; the names of the second season are Kamniel, Tsadkiel and Aniel;",
 "נורא ואשתא, 'fire and fever' (Aramaic; אשתא is the Talmud's word for fever, the 'fire' of the body). The verb, 'to bind', is left out; it is understood. קח, 'take', has no gershayim but stands before the name and is read as part of it.",
 {"p": True, "fig": [{"f": "season10.png", "w": 1200, "h": 103, "cap": "The paragraph as printed (Amsterdam 1701, fol. 4b): the names are read from worn type, so check them here"}], "nmw": ["דרש״ן", "זכרי״אל", "כמני״אל", "סלנ״ש", "עזרי״אל", "עני״אל", "צדקי״אל", "קח", "שמשי״אל"]}),
# 13
("ושרה אבי״ר אבירי״ם, ושם יהו״ה אונב״ין, ומזל אר״יה שגה״ון, ואלין מיכא״ל רפא״ל רפרי״אל ועבדי״אל רוקי״אל טרי״אל יוד״ם, ושבעה שמות:",
 "וְשָׂרָהּ אֲבִיר אַבִּירִים וְשֵׁם אֲדֹנָי אוֹנְבִין וּמַזַּל אַרְיֵה שְׁגָהוֹן וְאִלֵּין מִיכָאֵל רְפָאֵל רַפְרִיאֵל וְעַבְדִּיאֵל רוּקִיאֵל טְרִיאֵל יוֹדָם וְשִׁבְעָה שֵׁמוֹת",
 "ve-sarah Avir Abirim, ve-shem Adonay Onvin, u-mazal Arye Shgahon, ve-ilein Mikhael Refael Rafriel ve-Avdiel Rukiel Triel Yodam, ve-shiv'a shemot.",
 "and its prince: Avir Abirim; and the name of YHWH: Onvin; and the sign Leo: Shgahon; and these: Michael, Raphael, Rafriel and Avdiel, Rukiel, Triel, Yodam; and seven names.",
 "its prince is Avir Abirim; the name of the Lord is Onvin; the name of Leo is Shgahon; and the rulers are Michael, Raphael, Rafriel, Avdiel, Rukiel, Triel and Yodam: seven names.",
 "אריה, 'lion', is Leo, the second sign of the second season. Here, for once, the rulers do come to seven. Michael and Raphael fit the subject: Raphael heals, and in the midrash Michael is the prince of snow and Gabriel of fire (Deut. Rabbah 5:12). The colon is the print's.",
 {"nmw": ["אבירי״ם", "אבי״ר", "אונב״ין", "ועבדי״אל", "טרי״אל", "יהו״ה", "יוד״ם", "מיכא״ל", "רוקי״אל", "רפא״ל", "רפרי״אל", "שגה״ון"]}),
# 14
("ואם בתקופה שלישית בסמיותא, אומר שם יום רביעי בשבת דגים, ושם הארץ ישיש״ה, ושרה יחמאל יהמאות, ורוח דרום אפוסמון,",
 "וְאִם בִּתְקוּפָה שְׁלִישִׁית בְּסַמְיוּתָא אוֹמַר שֵׁם יוֹם רְבִיעִי בְּשַׁבָּת דָּגִים וְשֵׁם הָאָרֶץ יְשִׁישָׁה וְשָׂרָהּ יַחְמָאֵל יְהַמָּאוֹת וְרוּחַ דָּרוֹם אַפּוֹסְמוֹן",
 "Ve-im bi-tkufa shlishit be-samyuta, omar shem yom revi'i be-shabat Dagim, ve-shem ha-arets Yeshisha, ve-sarah Yachma'el Yehama'ot, ve-ruach darom Afosmon,",
 "And if in the third season — with blindness — say the name of the fourth day in the week: Dagim; and the name of the earth: Yeshisha; and its prince: Yachmael, Yehama'ot; and the south wind: Afosmon;",
 "If in the third season [you wish to work] on blindness, say the name of Wednesday, Dagim; the name of the earth is Yeshisha, and its prince Yachmael Yehama'ot; and the south wind is Afosmon;",
 "סמיותא, 'blindness' (Aramaic סמי, 'blind'); whether to cure it or to cause it is not said. אומר, 'say', is spelled here as in Hebrew. The earth's name, Yeshisha, and the prince, Yachmael, match Yeshishya and Yehamel of the third season on the last page. דגים, 'fish', here a name of the day.",
 {"p": True, "fig": [{"f": "season11.png", "w": 1200, "h": 104, "cap": "The paragraph as printed (Amsterdam 1701, fol. 4b): the names are read from worn type, so check them here"}], "nmw": ["אפוסמון", "דגים", "יהמאות", "ישיש״ה", "יחמאל"]}),
# 15
("ושרה כוכבי״אל שריי״אל מיכ״אל, ושם התקופה השלישית שמשי״אל ואשמדא וגברי״אל, ושרה אלב״דא אור, ושם רוח בית״אל, ושבעה שמות:",
 "וְשָׂרָהּ כּוֹכָבִיאֵל שָׂרְיָאֵל מִיכָאֵל וְשֵׁם הַתְּקוּפָה הַשְּׁלִישִׁית שִׁמְשִׁיאֵל וְאַשְׁמְדָא וְגַבְרִיאֵל וְשָׂרָהּ אַלְבְּדָא אוֹר וְשֵׁם רוּחַ בֵּיתְאֵל וְשִׁבְעָה שֵׁמוֹת",
 "ve-sarah Kokhaviel Saryael Mikhael, ve-shem ha-tkufa ha-shlishit Shimshiel ve-Ashmeda ve-Gavriel, ve-sarah Albda Or, ve-shem ruach Beitel, ve-shiv'a shemot.",
 "and its prince: Kokhaviel, Saryael, Michael; and the name of the third season: Shimshiel and Ashmeda and Gabriel; and its prince: Albda Or; and the name of the wind: Beitel; and seven names.",
 "its princes are Kokhaviel, Saryael and Michael; the names of the third season are Shimshiel, Ashmeda and Gabriel; its prince is Albda Or; and the name of the wind is Beitel: seven names.",
 "Kokhaviel, from כוכב, 'star'; Shimshiel, from שמש, 'sun'. Ashmeda and Albda match Ashmeda and Albra of the last page's third season (dalet and resh again). The colon is the print's.",
 {}),
# 16
("ואם בתקופה רביעית בזיקייא ובברקייא, אמור שם יום חמישי בשבת בר״י אבירי״ו, ושם רוח מערב מפניר״ה, ושרה ידידי״אל וואל סמ״אל,",
 "וְאִם בִּתְקוּפָה רְבִיעִית בְּזִיקַיָּא וּבְבַרְקַיָּא אֱמוֹר שֵׁם יוֹם חֲמִישִׁי בְּשַׁבָּת בָּרִי אַבִּירָיו וְשֵׁם רוּחַ מַעֲרָב מַפְנִירָה וְשָׂרָהּ יְדִידִיאֵל וְוָאֵל סַמָּאֵל",
 "Ve-im bi-tkufa revi'it be-zikaya u-ve-varkaya, emor shem yom chamishi be-shabat Bari Abirav, ve-shem ruach ma'arav Mafnira, ve-sarah Yedidiel ve-Vael Samael,",
 "And if in the fourth season — with storm-winds and with lightnings — say the name of the fifth day in the week: Bari Abirav; and the name of the west wind: Mafnira; and its prince: Yedidiel and Vael, Samael;",
 "If in the fourth season [you wish to work] on storms and lightning, say the name of Thursday, Bari Abirav; the name of the west wind is Mafnira, and its princes are Yedidiel, Vael and Samael;",
 "זיקייא, 'storm-winds, meteors' (Aramaic זיקא; the Mishnah's blessing over זיקין, Berakhot 9:2), and ברקייא, 'lightnings'. The west wind's princes are those given for the unclean birds above.",
 {"p": True}),
# 17
("ושם תקופה רביעית אנדי״אל גדודיאל ברכי״אל, ושרה רבו״ן הרפ״א דרפ״א, ושם יהו״ה אבלח״וד, אשכ״ור נחר״ון שהר״ון קלה״ון, ומזל גדי עותרא, ואלין אפתי״אל בחר״אל נודי״אל פתי״אל אינו״אגל גלתו״ץ, ושבעה שמות:",
 "וְשֵׁם תְּקוּפָה רְבִיעִית אַנְדִּיאֵל גְּדוּדִיאֵל בִּרְכִיאֵל וְשָׂרָהּ רַבּוֹן הַרְפָא דַּרְפָא וְשֵׁם אֲדֹנָי אַבְלָחוֹד אַשְׁכּוֹר נַחְרוֹן שַׁהְרוֹן קַלְהוֹן וּמַזַּל גְּדִי עוֹתַרַא וְאִלֵּין אַפַתִיאֵל בַּחְרָאֵל נוֹדִיאֵל פְּתִיאֵל אֵינוֹאַגֵל גַּלְתּוֹץ וְשִׁבְעָה שֵׁמוֹת",
 "ve-shem tkufa revi'it Andiel Gdudiel Birkhiel, ve-sarah Ravon Harpa Darpa, ve-shem Adonay Avlachod, Ashkor Nachron Shahron Kalhon, u-mazal Gdi Otara, ve-ilein Afati'el Bachrael Nodiel Ptiel Einoagel Galtots, ve-shiv'a shemot.",
 "and the name of the fourth season: Andiel, Gdudiel, Birkhiel; and its prince: Ravon Harpa Darpa; and the name of YHWH: Avlachod; Ashkor, Nachron, Shahron, Kalhon; and the sign Capricorn: Otara; and these: Afatiel, Bachrael, Nodiel, Ptiel, Einoagel, Galtots; and seven names.",
 "the names of the fourth season are Andiel, Gdudiel and Birkhiel; its prince is Ravon Harpa Darpa; the name of the Lord is Avlachod; [the names of the sun] are Ashkor, Nachron, Shahron and Kalhon; the name of Capricorn is Otara; and the rulers are Afatiel, Bachrael, Nodiel, Ptiel, Einoagel and Galtots: seven names.",
 "Again close to the fourth season of the last page, with differences of a letter or two. The sign is printed in smaller type, perhaps squeezed in when the line was set. The colon is the print's.",
 {"nmw": ["אבלח״וד", "אינו״אגל", "אנדי״אל", "אפתי״אל", "אשכ״ור", "בחר״אל", "ברכי״אל", "גדודיאל", "גלתו״ץ", "דרפ״א", "הרפ״א", "יהו״ה", "נודי״אל", "נחר״ון", "עותרא", "פתי״אל", "קלה״ון", "רבו״ן", "שהר״ון"]}),
# 18
("ואם בתקופה ראשונה נפשך במיטרא, אמור יום ששי בשבת אבו״תם רה״ט שש״ר, ושרה אופ״טר, ושם יהו״ה פט״ת, ומזל תאומים שגר״ם,",
 "וְאִם בִּתְקוּפָה רִאשׁוֹנָה נַפְשָׁךְ בְּמִטְרָא אֱמוֹר יוֹם שִׁשִּׁי בְּשַׁבָּת אֲבוּתַם רָהַט שְׁשַׁר וְשָׂרָהּ אוֹפְטַר וְשֵׁם אֲדֹנָי פַּטַּת וּמַזַּל תְּאוֹמִים שְׂגָרַם",
 "Ve-im bi-tkufa rishona nafshakh be-mitra, emor yom shishi be-shabat Avutam Rahat Sheshar, ve-sarah Oftar, ve-shem Adonay Patat, u-mazal Te'omim Sgaram,",
 "And if in the first season your soul [is] for rain, say [the name of] the sixth day in the week: Avutam Rahat Sheshar; and its prince: Oftar; and the name of YHWH: Patat; and the sign Gemini: Sgaram;",
 "If in the first season you want rain, say the name of Friday, Avutam Rahat Sheshar; its prince is Oftar; the name of the Lord is Patat; and the name of Gemini is Sgaram;",
 "מיטרא, 'rain' (Aramaic). תאומים, 'twins', is Gemini, the third sign of the first season.",
 {"p": True}),
# 19
("ואלין מערכ״ות מלך מרמא״ות נורתי״אל סגני״אל ובנו״אל קלאב״ות אסתק״ון נורי״אל שיחי״אל סנגי״אל ארמא״ות גדגי״אל סרמי״אל ארמא״ות ועש״אל וגנזי״אל, ושבעה שמות אלין, אמור שבעה זמנין,",
 "וְאִלֵּין מַעַרְכוֹת מֶלֶךְ מַרְמָאוֹת נוּרְתִיאֵל סִגְנִיאֵל וּבְנוּאֵל קְלָאבוֹת אִסְתַּקּוֹן נוּרִיאֵל שִׁיחִיאֵל סַנְגִּיאֵל אַרְמָאוֹת גַּדְגִּיאֵל סַרְמִיאֵל אַרְמָאוֹת וְעַשְׂאֵל וְגִנְזִיאֵל וְשִׁבְעָה שֵׁמוֹת אִלֵּין אֱמוֹר שִׁבְעָה זִמְנִין",
 "ve-ilein Ma'arkhot Melekh Marma'ot Nurtiel Signiel u-Vnuel Kla'avot Istakon Nuriel Shichi'el Sangiel Arma'ot Gadgiel Sarmiel Arma'ot ve-Asael ve-Ginziel, ve-shiv'a shemot ilein, emor shiv'a zimnin,",
 "and these: Ma'arkhot Melekh Marma'ot, Nurtiel, Signiel and Bnuel, Kla'avot, Istakon, Nuriel, Shichiel, Sangiel, Arma'ot, Gadgiel, Sarmiel, Arma'ot and Asael and Ginziel; and these seven names, say [them] seven times;",
 "and the rulers are Ma'arkhot Melekh Marma'ot, Nurtiel, Signiel, Bnuel, Kla'avot, Istakon, Nuriel, Shichiel, Sangiel, Arma'ot, Gadgiel, Sarmiel, Arma'ot, Asael and Ginziel. Say these seven names seven times,",
 "The longest list on the page, far more than seven names; 'these seven names' may mean seven of them, or the formula has lost its sense. Ma'arkhot Melekh means 'battle-lines of the king'; Nuriel, 'fire of God', is a known angel name in Jewish mysticism; Ginziel suggests גנזים, 'treasuries'; Asael recalls the fallen angel Asael of 1 Enoch. Arma'ot is printed twice.",
 {"nmw": ["אסתק״ון", "ארמא״ות", "גדגי״אל", "ובנו״אל", "וגנזי״אל", "ועש״אל", "מלך", "מערכ״ות", "מרמא״ות", "נורי״אל", "נורתי״אל", "סגני״אל", "סנגי״אל", "סרמי״אל", "קלאב״ות", "שיחי״אל"]}),
# 20
("ואמור: בעינא מנכון קדישא עילארה ותתאי, נחתו טלא ומיטרא, ותחתון ותשבעון עלמא מן אוצרא וברכת, ותפיל על אפך בארעא, ואינון עבדין:",
 "וֶאֱמוֹר בָּעֵינָא מִנְּכוֹן קַדִּישַׁיָּא עִלָּאֵי וְתַתָּאֵי נַחֲתוּ טַלָּא וּמִטְרָא וְתַחֲתוּן וְתַשְׂבְּעוּן עָלְמָא מִן אוֹצְרָא וּבִרְכְתָא וְתִפֵּיל עַל אַפָּךְ בְּאַרְעָא וְאִנּוּן עָבְדִין",
 "ve-emor: ba'ena minkhon kadishaya ila'ei ve-tata'ei, nachatu tala u-mitra, ve-tachatun ve-tasbe'un alma min otsra u-virkhta, ve-tipeil al apakh be-ar'a, ve-inun avdin.",
 "And say: I ask of you, holy ones, upper and lower: bring down dew and rain, and bring [them] down and satisfy the world from the treasury and blessing; and you fall on your face on the earth, and they do [it].",
 "and say: 'I ask of you, holy ones above and below, bring down dew and rain; bring them down and fill the world from the treasury of blessing.' Then fall on your face to the ground, and they will do it.",
 "The prayer is Aramaic. עילארה, printed so, is read as עילאי, 'upper ones', with ותתאי, 'and lower ones'. נחתו, 'bring down', has a damaged second letter in the print. The 'treasury' of rain is biblical: Deut 28:12, יִפְתַּח ה׳ לְךָ אֶת־אוֹצָרוֹ הַטּוֹב אֶת־הַשָּׁמַיִם לָתֵת מְטַר־אַרְצְךָ, 'the Lord will open for you his good treasury, the heavens, to give the rain of your land'. Falling on the face is the posture of supplication (Num 16:22, Josh 7:6). The colon is the print's.",
 {}),
# 21
("ואם בתקופה שנייה נפשך בתגלא ובברדא ובטלו, אמור שם יום שבת דמרונ״יך, ורוח מערב ספופ״ין, ושרה ידידי״אל יו״אל סמ״אל, ושם תקופה שנית נמני״אל צדקי״אל עני״אל,",
 "וְאִם בִּתְקוּפָה שְׁנִיָּה נַפְשָׁךְ בְּתַלְגָּא וּבְבַרְדָּא וּבְטַלָּא אֱמוֹר שֵׁם יוֹם שַׁבָּת דַּמְרוֹנְיָךְ וְרוּחַ מַעֲרָב סְפוֹפִין וְשָׂרָהּ יְדִידִיאֵל יוֹאֵל סַמָּאֵל וְשֵׁם תְּקוּפָה שֵׁנִית נַמְנִיאֵל צַדְקִיאֵל עֲנִיאֵל",
 "Ve-im bi-tkufa shniya nafshakh be-talga u-ve-varda u-ve-tala, emor shem yom shabat Damronyakh, ve-ruach ma'arav Sfofin, ve-sarah Yedidiel Yoel Samael, ve-shem tkufa shenit Namniel Tsadkiel Aniel,",
 "And if in the second season your soul [is] for snow and for hail and for dew, say the name of the Sabbath day: Damronyakh; and the west wind: Sfofin; and its prince: Yedidiel, Yoel, Samael; and the name of the second season: Namniel, Tsadkiel, Aniel;",
 "If in the second season you want snow, hail or dew, say the name of the Sabbath, Damronyakh; the west wind is Sfofin, and its princes are Yedidiel, Yoel and Samael; the names of the second season are Namniel, Tsadkiel and Aniel;",
 "בתגלא is printed so; it is read as בתלגא, 'snow' (Aramaic תלגא; the letters are out of order). ברדא, 'hail'; ובטלו as ובטלא, 'and dew'. Snow and hail in the summer season (Cancer to Virgo) are odd; perhaps the rite is to keep them away. יום שבת, the Sabbath, the seventh day.",
 {"p": True}),
# 22
("ושרה אבירי״ם, ושם יהו״ה אנכי״ן, ומזל בתולה יהרי״אל, ואין פתנאו״ת סרכי״אל פתלי״אל גנתי״אל חזקי״אל, ושבע׳ שמות, ואין מסיר ואין משנה:",
 "וְשָׂרָהּ אַבִּירִים וְשֵׁם אֲדֹנָי אַנְכִּין וּמַזַּל בְּתוּלָה יְהָרִיאֵל וְאִלֵּין פַּתְנָאוֹת סַרְכִיאֵל פַּתְלִיאֵל גַּנְתִּיאֵל חִזְקִיאֵל וְשִׁבְעָה שֵׁמוֹת וְאֵין מֵסִיר וְאֵין מְשַׁנֶּה",
 "ve-sarah Abirim, ve-shem Adonay Ankin, u-mazal Betula Yehariel, ve-ilein Patna'ot Sarkhiel Patliel Gantiel Chizkiel, ve-shiv'a shemot, ve-ein mesir ve-ein meshane.",
 "and its prince: Abirim; and the name of YHWH: Ankin; and the sign Virgo: Yehariel; and these: Patna'ot, Sarkhiel, Patliel, Gantiel, Chizkiel; and seven names; and none removes and none changes.",
 "its prince is Abirim; the name of the Lord is Ankin; the name of Virgo is Yehariel; and the rulers are Patna'ot, Sarkhiel, Patliel, Gantiel and Chizkiel: seven names. No one can remove or change it.",
 "בתולה, 'virgin', is Virgo, the third sign of the second season. ואין, the first time, is read as ואלין, 'and these', as above; ושבע׳ is abbreviated in the print. ואין מסיר ואין משנה, 'none removes and none changes', in Hebrew: what is done by these names cannot be undone. The colon is the print's.",
 {}),
# 23
("ואם בתקופה שלישית ביקרייא ובמבועיא, אמור שם יום ראשון בשבת סופטרנ״ין, ושם התהום אשרש״ר, ושרה אב״א באו״ת, ורוח צפון אערהי״ם, ושרה עזרי״אל זבדי״אל שמעי״אל,",
 "וְאִם בִּתְקוּפָה שְׁלִישִׁית בִּיקָרַיָּא וּבְמַבּוּעַיָּא אֱמוֹר שֵׁם יוֹם רִאשׁוֹן בְּשַׁבָּת סוּפְטַרְנִין וְשֵׁם הַתְּהוֹם אַשְׁרְשַׁר וְשָׂרָהּ אַבָּא בָּאוֹת וְרוּחַ צָפוֹן אַעַרְהִים וְשָׂרָהּ עַזְרִיאֵל זַבְדִיאֵל שִׁמְעִיאֵל",
 "Ve-im bi-tkufa shlishit bi-ykaraya u-ve-mabu'aya, emor shem yom rishon be-shabat Suftarnin, ve-shem ha-tehom Ashreshar, ve-sarah Aba Ba'ot, ve-ruach tsafon A'arhim, ve-sarah Azriel Zavdi'el Shimiel,",
 "And if in the third season — with wells (?) and with springs — say the name of the first day in the week: Suftarnin; and the name of the deep: Ashreshar; and its prince: Aba Ba'ot; and the north wind: A'arhim; and its prince: Azriel, Zavdiel, Shimiel;",
 "If in the third season [you wish to work] on wells and springs, say the name of Sunday, Suftarnin; the name of the deep is Ashreshar, and its prince Aba Ba'ot; the north wind is A'arhim, and its princes are Azriel, Zavdiel and Shimiel;",
 "יקרייא is unknown; with מבועיא, 'springs', it is guessed to mean wells or water-sources. התהום, 'the deep', the waters under the earth (Gen 1:2, 7:11). The north wind's princes are nearly those of the north wind above (Shimiel here for Shimshiel).",
 {"p": True, "fig": [{"f": "season15.png", "w": 1200, "h": 140, "cap": "The paragraph as printed (Amsterdam 1701, fol. 4b): the names are read from worn type, so check them here"}], "nmw": ["אב״א", "אערהי״ם", "אשרש״ר", "באו״ת", "זבדי״אל", "סופטרנ״ין", "עזרי״אל", "שמעי״אל"]}),
# 24
("ושם תקופה שלישית שמשי״אל ואשמרה, ושרה א״ל בר״א באו״ר, ושם יהו״ה סופנת״ין, ומזל קשת אבני״ר אבלדי״ון מבינית״יה, ותפניו״ת אביו״ת ארביט״ר, ושבעה שמות, ובעי מנהון, ואינון עבדין:",
 "וְשֵׁם תְּקוּפָה שְׁלִישִׁית שִׁמְשִׁיאֵל וְאַשְׁמְרָה וְשָׂרָהּ אֵל בָּרָא בָּאוֹר וְשֵׁם אֲדֹנָי סוּפְנָתִין וּמַזַּל קֶשֶׁת אַבַנִיר אַבְלְדִיּוֹן מְבִינִיתְיָה וְתַפְנִיּוֹת אֲבִיּוֹת אַרְבִּיטַר וְשִׁבְעָה שֵׁמוֹת וּבְעֵי מִנְּהוֹן וְאִנּוּן עָבְדִין",
 "ve-shem tkufa shlishit Shimshiel ve-Ashmera, ve-sarah El Bara Ba'or, ve-shem Adonay Sufnatin, u-mazal Keshet Avanir Avldiyon Mevinitya, ve-Tafniyot Aviyot Arbitar, ve-shiv'a shemot, u-v'ei minhon, ve-inun avdin.",
 "and the name of the third season: Shimshiel and Ashmera; and its prince: El Bara Ba'or; and the name of YHWH: Sufnatin; and the sign Sagittarius: Avanir; Avldiyon, Mevinitya, and Tafniyot, Aviyot, Arbitar; and seven names; and ask of them, and they do.",
 "the names of the third season are Shimshiel and Ashmera; its prince is El Bara Ba'or; the name of the Lord is Sufnatin; the name of Sagittarius is Avanir; [and the rulers are] Avldiyon, Mevinitya, Tafniyot, Aviyot and Arbitar: seven names. Ask of them, and they will do it.",
 "קשת, 'bow', is Sagittarius, the third sign of the third season. The prince's name, א״ל בר״א באו״ר, reads like Hebrew 'God created with light' (cf. Gen 1:3); on a page of opaque names it may be a phrase turned into a name. The words introducing the rulers are missing. The colon is the print's; the next paragraph, the sea in the fourth season, runs onto the next page and is in part 6.",
 {"nmw": ["אבני״ר", "אביו״ת", "אבלדי״ון", "ארביט״ר", "א״ל", "באו״ר", "בר״א", "ואשמרה", "ותפניו״ת", "יהו״ה", "מבינית״יה", "סופנת״ין", "שמשי״אל"]}),
]

NOT_NAMES = {"שר״ין", "ואיס״רין", "ואל״ין", "סרט״ן", "אר״יה", "ושר״ה"}
EXTRA = {"איפטן", "אתרוף", "ושמ״אל", "וואל", "גדודיאל", "ברכיאל", "יתמאל", "יהמאות", "אפוסמון", "דגים",
         "ואשמדא", "ואשמרה", "עתרא", "מלך", "קח", "העשר", "אור"}
for _k, _u in enumerate(U):
    _w = [x for x in _re.findall(r"[א-ת׳״]+", _u[0])
          if (("״" in x and x not in NOT_NAMES) or x in EXTRA)]
    _f = dict(_u[6])
    if _k + 1 in FIG:
        _f["fig"] = FIG[_k + 1]
    if _w:
        _f["nmw"] = sorted(set(_w))
    U[_k] = _u[:6] + (_f,)
