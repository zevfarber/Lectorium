# Sefer Raziel ha-Malakh, Amsterdam 1701, fol. 4a, lower half (scan p. 7): the names for each of the four
# seasons (the day, the season's angels, the sun, the zodiac sign, the rulers of the thing to be worked), in
# Aramaic and Hebrew. Four paragraphs; the fifth (first season again, fifth day) begins at the foot of the page.
# t = the print, letter for letter (unpointed), with editor's punctuation; corrections listed in EMEND.
# v = the editor's vocalization, word for word with t. Letter-numerals are spelled out in v.
# The vocalization of the magical names is a guess: the print gives only consonants.
# Each unit: (t, v, tr, l, i, n, flags). Names are marked automatically below.
import re as _re

EMEND = []

CAP = "The paragraph as printed (Amsterdam 1701, fol. 4a): the names are read from worn type, so check them here"
FIG = {
    1: [{"f": "season1.png", "w": 1200, "h": 158, "cap": CAP.replace("paragraph", "first season")}],
    5: [{"f": "season2.png", "w": 1200, "h": 142, "cap": CAP.replace("paragraph", "second season")}],
    9: [{"f": "season3.png", "w": 1200, "h": 324, "cap": CAP.replace("paragraph", "third season")}],
    16: [{"f": "season4.png", "w": 1200, "h": 161, "cap": CAP.replace("paragraph", "fourth season")}],
}

U = [
# 1
("אם בתקופה ראשונה נפשך למיעבד ביממא בזרעא דארעא, אמור שמא דשמשא ליושרה יה״ו ה״ו אי״ן,",
 "אִם בִּתְקוּפָה רִאשׁוֹנָה נַפְשָׁךְ לְמֶעְבַּד בִּימָמָא בְּזַרְעָא דְאַרְעָא אֱמוֹר שְׁמָא דְשִׁמְשָׁא לְיוֹשְׁרֵהּ יָהוּ הוּ אַיִן",
 "Im bi-tkufa rishona nafshakh leme'bad bi-ymama be-zar'a de-ar'a, emor shema de-shimsha le-yoshreh Yahu Hu Ayin,",
 "If in the first season your soul [is] to work by day in the seed of the earth, say the name of the sun for its uprightness: Yahu, Hu, Ayin;",
 "If in the first season you wish to work by day on the sowing of the land, say the name of the sun, to make it go well: Yahu, Hu, Ayin;",
 "The rest of the page gives, for each of the four seasons of part 3, the names to say for one kind of work: sowing in the first season, trees in the second, binding creeping things in the third, wild beasts in the fourth. The language is mostly Aramaic: נפשך למיעבד, 'your soul to do', means 'you wish to do'; ביממא, 'by day'; זרעא דארעא, 'the seed of the earth'. ליושרה, 'for its uprightness' or 'its success', is uncertain; it could also be part of the name. The names are marked with gershayim (״) in the print, and their vowels here are a guess. In this worn type mem and samekh, dalet and resh, bet and kaf look alike, so a name may be misread; the printed paragraph is shown above.",
 {"p": True}),
# 2
("ושם א׳ בשבת פיגנו״חקר, ושם תקופה ראשונה סמא״ל וענא״ל וגנשו״ראש, ושרה אי״ד מסט״ר,",
 "וְשֵׁם אֶחָד בְּשַׁבָּת פִּיגְנוּחְקַר וְשֵׁם תְּקוּפָה רִאשׁוֹנָה סַמָּאֵל וַעֲנָאֵל וְגַנְשׁוּרָאשׁ וְשָׂרָהּ אִיד מַסְטֵר",
 "ve-shem echad be-shabat Pignuchkar, ve-shem tkufa rishona Samael va-Ana'el ve-Ganshurash, ve-sarah Id Master,",
 "and the name of one in the week: Pignuchkar; and the name of the first season: Samael and Anael and Ganshurash; and its prince: Id Master;",
 "the name of the first day of the week is Pignuchkar; the names of the first season are Samael, Anael and Ganshurash, and its prince is Id Master;",
 "א׳ בשבת, 'one in the week', is Sunday, the usual Hebrew name of the day; א׳ is the letter-numeral 1, said אחד. Each season here is also tied to a day of the week: Sunday for the first, Monday for the second, and so on. Samael is elsewhere the name of the angel of death and of Satan; here he is simply one of the angels of the first season. שרה, 'its prince', is the angel who rules the season.",
 {}),
# 3
("ושם שמשא פניו״תה, ושם מזל טלה שע״טן, ושם דשליטין על זרעא דעראה יסור״ין תור״תה יוב״א ערכ״ת דכדי״אל וענא״ל, ושבעה שמות,",
 "וְשֵׁם שִׁמְשָׁא פַּנְיוּתָה וְשֵׁם מַזַּל טָלֶה שַׁעְטָן וְשֵׁם דְּשַׁלִּיטִין עַל זַרְעָא דְאַרְעָא יַסוֹרִין תּוֹרָתָה יוֹבָא עַרְכַת דַכְדִּיאֵל וַעֲנָאֵל וְשִׁבְעָה שֵׁמוֹת",
 "ve-shem shimsha Panyuta, ve-shem mazal Tale Shatan, ve-shem de-shalitin al zar'a de-ar'a Yasorin Torata Yova Arkhat Dakhdi'el va-Ana'el, ve-shiv'a shemot,",
 "and the name of the sun: Panyuta; and the name of the sign Aries: Shatan; and the name of those who rule over the seed of the earth: Yasorin, Torata, Yova, Arkhat, Dakhdiel and Anael; and seven names;",
 "the name of the sun is Panyuta; the name of the sign of Aries is Shatan; and the names of those who rule over the sowing of the land are Yasorin, Torata, Yova, Arkhat, Dakhdiel and Anael: seven names.",
 "טלה, 'lamb', is Aries, the first sign of the first season (part 3). דשליטין, 'who rule', are the angels set over the thing you want to work on. ושבעה שמות, 'and seven names', ends the list in every season, though the names before it do not always come to seven; it may be a fixed formula. דעראה is printed so, here and in the next paragraph, for דארעא, 'of the earth', which the first line spells correctly; it is read as דארעא.",
 {"nmw": ["וענא״ל", "יוב״א", "יסור״ין", "ערכ״ת", "פניו״תה", "דכדי״אל", "שע״טן", "תור״תה"]}),
# 4
("ואומר: בעינא מנכון קדישי עלמין דתעבדין לי כל מאן דאיצבי, אנון שר״ן ואס״רן:",
 "וְאוֹמֵר בָּעֵינָא מִנְּכוֹן קַדִּישֵׁי עָלְמִין דְּתַעְבְּדִין לִי כָּל מָאן דְּאֶצְבֵּי אַנּוּן שָׁרַן וְאָסְרַן",
 "ve-omer: ba'ena minkhon kadishei almin de-ta'bedin li kol man de-etsbe, anun sharan ve-asran.",
 "And [he] says: I ask of you, holy ones of the worlds, that you do for me all that I wish; you loose and bind.",
 "Then say: 'I ask of you, holy ones of the worlds, to do for me whatever I wish, for you loose and you bind.'",
 "The prayer is Aramaic. בעינא, 'I ask'; מנכון, 'of you'; קדישי עלמין, 'holy ones of the worlds'; דאיצבי, 'that I wish'. שר״ן ואס״רן is printed with gershayim like a pair of names, but reads naturally as the Aramaic pair שרן ואסרן, 'loosing and binding', the angels' power to release and to restrain; it is translated so and not marked as names. The colon is the print's.",
 {}),
# 5
("אם בתקופה שנייה נפשך למיעבד באילנא, אמור שמא דעראה כל אח״ד, ושם שרה אליה״ון, ושם שני בשבת מוחת״יר,",
 "אִם בִּתְקוּפָה שְׁנִיָּה נַפְשָׁךְ לְמֶעְבַּד בְּאִילָנָא אֱמוֹר שְׁמָא דְאַרְעָא כָּל אֶחָד וְשֵׁם שָׂרָהּ אֶלְיָהוֹן וְשֵׁם שֵׁנִי בְּשַׁבָּת מוֹחַתְיָר",
 "Im bi-tkufa shniya nafshakh leme'bad be-ilana, emor shema de-ar'a Kol Echad, ve-shem sarah Elyahon, ve-shem sheni be-shabat Mochatyar,",
 "If in the second season your soul [is] to work with a tree, say the name of the earth: Kol Echad; and the name of its prince: Elyahon; and the name of the second in the week: Mochatyar;",
 "If in the second season you wish to work on a tree, say the name of the earth, Kol Echad; the name of its prince, Elyahon; and the name of Monday, Mochatyar;",
 "אילנא, 'tree'. The name of the earth, promised in part 3 for each season, is here כל אח״ד, which looks like Hebrew 'each one'; it is read as a name because of the gershayim. שני בשבת, 'second in the week', is Monday.",
 {"p": True}),
# 6
("ושם מלאכי התקופה גמלי״אל צדקי״אל עני״אל, ושרה אביר אבירי״ם, ושם יהו״ה אב״ין,",
 "וְשֵׁם מַלְאֲכֵי הַתְּקוּפָה גַּמְלִיאֵל צַדְקִיאֵל עֲנִיאֵל וְשָׂרָהּ אֲבִיר אַבִּירִים וְשֵׁם אֲדֹנָי אָבִין",
 "ve-shem malakhei ha-tkufa Gamliel Tsadkiel Aniel, ve-sarah Avir Abirim, ve-shem Adonay Avin,",
 "and the name of the angels of the season: Gamliel, Tsadkiel, Aniel; and its prince: Avir Abirim; and the name of YHWH: Avin;",
 "the angels of the season are Gamliel, Tsadkiel and Aniel; its prince is Avir Abirim; and the name of the Lord for it is Avin;",
 "Gamliel, 'God is my reward'; Tsadkiel, 'God is my righteousness'. יהו״ה is the four-letter name, written with gershayim here as a name to be read, not pronounced: the voice says Adonay, as everywhere in this book. 'The name of YHWH' is the divine name used in this season.",
 {"nmw": ["אבירי״ם", "אביר", "אב״ין", "גמלי״אל", "יהו״ה", "עני״אל", "צדקי״אל"]}),
# 7
("ושם מזל סרט״ן קהד״ר, ושם דשליטין באילנא עקרי״ה ומולדיה רבתיהו ערברתי״הו קרביתי״ה אבכל״ת נתלב״א דרכתי״אל, ושבעה שמות,",
 "וְשֵׁם מַזַּל סַרְטָן קַהְדַר וְשֵׁם דְּשַׁלִּיטִין בְּאִילָנָא עִקָּרְיָה וּמוֹלְדֶיהָ רַבָּתֵיהוּ עַרְבַּרְתִּיהוּ קַרְבִּיתְיָה אַבְכֶּלֶת נַתְלַבָּא דַּרְכְּתִיאֵל וְשִׁבְעָה שֵׁמוֹת",
 "ve-shem mazal Sartan Kahdar, ve-shem de-shalitin be-ilana Ikarya u-moldeha Rabatehu Arbartihu Karbitya Avkhelet Natlaba Darkhtiel, ve-shiv'a shemot,",
 "and the name of the sign Cancer: Kahdar; and the name of those who rule over the tree: Ikarya, and its offspring (?), Rabatehu, Arbartihu, Karbitya, Avkhelet, Natlaba, Darkhtiel; and seven names;",
 "the name of the sign of Cancer is Kahdar; and the names of those who rule over trees are Ikarya and its offspring (?), Rabatehu, Arbartihu, Karbitya, Avkhelet, Natlaba and Darkhtiel: seven names.",
 "סרטן, 'crab', is Cancer, the first sign of the second season. עקרי״ה looks like עיקר, 'root', and ומולדיה like 'and its offspring', so the first words may describe the tree, root and shoots, rather than name angels; ומולדיה and רבתיהו have no gershayim and are not marked as names, but this is a guess.",
 {}),
# 8
("ורמי מן דעתך למרא, ובעי מנהון, ואינון עבדין, אם טב אם ביש:",
 "וּרְמֵי מִן דַּעְתָּךְ לְמָרָא וּבְעֵי מִנְּהוֹן וְאִנּוּן עָבְדִין אִם טַב אִם בִּישׁ",
 "u-remei min da'takh le-mara, u-v'ei minhon, ve-inun avdin, im tav im bish.",
 "And cast from your mind to the Master, and ask of them, and they do, whether good or bad.",
 "Then cast your thought upon the Master, ask of them, and they will do it, whether for good or for ill.",
 "Aramaic. רמי, 'cast'; מרא, 'master, lord'. The phrase recalls Ps 55:23, הַשְׁלֵךְ עַל־ה׳ יְהָבְךָ, 'cast your burden on the Lord'. אם טב אם ביש, 'whether good or bad': the angels serve for harm as well as help, which is why the book insists on purity (part 3). The colon is the print's.",
 {}),
# 9
("אם בתקופה שלישית נפשך למיעבד למיסר ריחשא, אמור שמא דריחשא, ושם ארעא ישי״שיה, ושרה יהמ״אל,",
 "אִם בִּתְקוּפָה שְׁלִישִׁית נַפְשָׁךְ לְמֶעְבַּד לְמֵיסַר רִחְשָׁא אֱמוֹר שְׁמָא דְרִחְשָׁא וְשֵׁם אַרְעָא יְשִׁישְׁיָה וְשָׂרָהּ יְהַמְאֵל",
 "Im bi-tkufa shlishit nafshakh leme'bad lemeisar richsha, emor shema de-richsha, ve-shem ar'a Yeshishya, ve-sarah Yehamel,",
 "If in the third season your soul [is] to work to bind the creeping things, say the name of the creeping things; and the name of the earth: Yeshishya; and its prince: Yehamel;",
 "If in the third season you wish to bind creeping things, say the name of the creeping things; the name of the earth is Yeshishya, and its prince Yehamel;",
 "למיסר, 'to bind', is the magical binding of a creature so that it cannot harm; ריחשא, 'creeping things', means snakes, scorpions and vermin (Hebrew רמש). This is the longest paragraph, and the one that strays furthest from its list into a rite.",
 {"p": True}),
# 10
("ושם רוח מזרח אבי״אן, ושרה רפיאל גברי״אל אורי״אל, ושם שלישי פרת״אן, ושם תקופה שלישית שמ״אל אשמ״דה גברי״אל, ושרה אלב״רא אי״ה, ושם יהו״ה סופותו״נין,",
 "וְשֵׁם רוּחַ מִזְרָח אֲבִיאָן וְשָׂרָהּ רְפָאֵל גַּבְרִיאֵל אוּרִיאֵל וְשֵׁם שְׁלִישִׁי פַּרְתָאן וְשֵׁם תְּקוּפָה שְׁלִישִׁית שַׁמְאֵל אַשְׁמְדָה גַּבְרִיאֵל וְשָׂרָהּ אַלְבְּרָא אַיָּה וְשֵׁם אֲדֹנָי סוּפוֹתוֹנִין",
 "ve-shem ruach mizrach Avian, ve-sarah Refael Gavriel Uriel, ve-shem shlishi Partan, ve-shem tkufa shlishit Shamel Ashmeda Gavriel, ve-sarah Albra Aya, ve-shem Adonay Sufotonin,",
 "and the name of the east wind: Avian; and its prince: Raphael, Gabriel, Uriel; and the name of the third [day]: Partan; and the name of the third season: Shamel, Ashmeda, Gabriel; and its prince: Albra Aya; and the name of YHWH: Sufotonin;",
 "the name of the east wind is Avian, and its princes are Raphael, Gabriel and Uriel; the name of Tuesday is Partan; the names of the third season are Shamel, Ashmeda and Gabriel, and its prince is Albra Aya; and the name of the Lord for it is Sufotonin;",
 "Raphael, Gabriel and Uriel are three of the four archangels who stand around God's throne (with Michael, who comes in the next unit). שלישי, 'third', is Tuesday, the third day of the week. אשמ״דה may be read אשמ״רה: dalet and resh are hard to tell apart here; the form recalls Ashmedai, king of the demons in the Talmud. רפיאל is printed without gershayim, but is a name.",
 {}),
# 11
("ושם מזל מאזנים תשג״ון, ושם דשלטן בריחשא רפ״אל רוקי״אל גברי״אל צורי״אל יה״ו יהי״ה מיכ״אל שלישי״אל,",
 "וְשֵׁם מַזַּל מֹאזְנַיִם תַּשְׁגוֹן וְשֵׁם דְּשָׁלְטִין בְּרִחְשָׁא רְפָאֵל רוּקִיאֵל גַּבְרִיאֵל צוּרִיאֵל יָהוּ יְהִיָּה מִיכָאֵל שְׁלִישִׁיאֵל",
 "ve-shem mazal Moznayim Tashgon, ve-shem de-shaltin be-richsha Refael Rukiel Gavriel Tsuriel Yahu Yehiya Mikhael Shlishiel,",
 "and the name of the sign Libra: Tashgon; and the name of those who rule over the creeping things: Raphael, Rukiel, Gabriel, Tsuriel, Yahu, Yehiya, Michael, Shlishiel;",
 "the name of the sign of Libra is Tashgon; and the names of those who rule over creeping things are Raphael, Rukiel, Gabriel, Tsuriel, Yahu, Yehiya, Michael and Shlishiel;",
 "מאזנים, 'scales', is Libra, the first sign of the third season, the season part 3's table left out. Tsuriel, 'God is my rock', appears in Num 3:35 as a man's name. Shlishiel, from שלישי, 'third', is a name made for the third season.",
 {}),
# 12
("ובחטרא ראשה, ובקיימא דאברהם, ובאתרא דקריב ביה אברהם, ובשם תרין מלאכייא דשמשין חד מן ימיניה וחד משמאליה, ואינון עבדון כל פוקדינו מותא.",
 "וּבְחֻטְרָא רֵאשָׁהּ וּבִקְיָמָא דְאַבְרָהָם וּבְאַתְרָא דְּקָרִיב בֵּיהּ אַבְרָהָם וּבְשֵׁם תְּרֵין מַלְאֲכַיָּא דִּמְשַׁמְּשִׁין חַד מִן יְמִינֵיהּ וְחַד מִשְּׂמָאלֵיהּ וְאִנּוּן עָבְדוּן כָּל פּוֹקְדֵינוּ מוֹתָא",
 "U-ve-chutra resha, u-vi-kyama de-Avraham, u-ve-atra de-kariv beh Avraham, u-ve-shem trein malakhaya di-mshamshin chad min yemineh ve-chad mi-smaleh, ve-inun avdun kol pokdeinu mota.",
 "And by the rod, its head, and by the covenant of Abraham, and by the place in which Abraham offered, and by the name of two angels who serve, one on his right and one on his left; and they do all the commands of death.",
 "And by the rod and its head, by the covenant of Abraham, by the place where Abraham made his offering, and by the name of the two angels who serve, one on God's right and one on his left, who carry out every decree of death.",
 "An oath 'by' holy things, in Aramaic. חטרא is 'rod, staff', perhaps the rod of Moses or Aaron; ראשה, 'its head', is obscure. קיימא דאברהם, 'the covenant of Abraham', is circumcision (Gen 17); אתרא דקריב ביה אברהם, 'the place where Abraham offered', is Mount Moriah, where he bound Isaac (Gen 22), later the Temple mount. The two angels on the right and the left are the angels of mercy and of judgment. פוקדינו, as printed, would mean 'our commands'; with מותא, 'death', it is read as פוקדני מותא, 'the commands of death'. The sentence is obscure and the translation tentative.",
 {}),
# 13
("ברם תורתו מתקיים בידו, ודבריו נשמעין, ואימתו מוטלת על הבריות, ונכסיו מצליחין, וגורם שמטוב לו ולכל משפחתו עד סוף כל הדורות.",
 "בְּרַם תּוֹרָתוֹ מִתְקַיֵּם בְּיָדוֹ וּדְבָרָיו נִשְׁמָעִין וְאֵימָתוֹ מוּטֶּלֶת עַל הַבְּרִיּוֹת וּנְכָסָיו מַצְלִיחִין וְגוֹרֵם שֶׁמֵּטִיב לוֹ וּלְכָל מִשְׁפַּחְתּוֹ עַד סוֹף כָּל הַדּוֹרוֹת",
 "Beram torato mitkayem be-yado, u-dvarav nishma'in, ve-eimato mutelet al ha-briyot, u-nekhasav matslichin, ve-gorem she-metiv lo u-le-khol mishpachto ad sof kol ha-dorot.",
 "But his Torah is upheld in his hand, and his words are heard, and his dread is cast upon the creatures, and his possessions prosper, and [it] causes that [it] does good to him and to all his family until the end of all the generations.",
 "But whoever does this keeps his learning, his words are heeded, all creatures stand in awe of him, his property thrives, and it brings good to him and to all his family to the end of all generations.",
 "The text switches back to Hebrew, with Aramaic ברם, 'but', and Aramaic plural endings (נשמעין, מצליחין). The promise is for the one who performs the rite. שמטוב is printed so; it is read as שמטיב, 'that it does good'; it may also be שטוב, 'that good [comes]'.",
 {}),
# 14
("דאלהא רגז על עלמא, הוא משלח להון דעל ימיניה, והוא מכלכל עלמא, ואילין אינון מרקפ״דא מרכפ״אל, ושבעה שמות.",
 "דְּאֱלָהָא רְגַז עַל עָלְמָא הוּא מְשַׁלַּח לְהוֹן דְּעַל יְמִינֵיהּ וְהוּא מְכַלְכֵּל עָלְמָא וְאִלֵּין אִנּוּן מַרְקַפְדָּא מַרְכַּפְאֵל וְשִׁבְעָה שֵׁמוֹת",
 "De-elaha regaz al alma, hu meshalach lehon de-al yemineh, ve-hu mekhalkel alma, ve-ilein inun Markafda Markafel, ve-shiv'a shemot.",
 "For God is angry at the world: he sends them, the one on his right, and he sustains the world; and these are they: Markafda, Markafel; and seven names.",
 "For when God is angry with the world, he sends the angel on his right, who sustains the world. Their names are Markafda and Markafel: seven names.",
 "Aramaic. The angel on God's right, the side of mercy, is sent when God is angry, so that the world is held up (מכלכל, 'sustains', as in Neh 9:21 and the Amidah's מְכַלְכֵּל חַיִּים) rather than destroyed. אלהא is God, marked as a name. Again ושבעה שמות, 'seven names', follows only two.",
 {}),
# 15
("משרים ותלה ידך לשמימה, וסב צלוחית ומלא יתיה שמן נחמד במשח מן רוכית נ״א זכוכית, על דין הוא אסירין עלנא ריחשא דארעא:",
 "מְשָׁרִים וּתְלֵה יְדָךְ לִשְׁמַיָּא וְסַב צְלוֹחִית וּמְלֵא יָתֵיהּ שֶׁמֶן נֶחְמָד בִּמְשַׁח מִן רוּכִית נֻסָּח־אַחֵר זְכוּכִית עַל דֵּין הוּא אֲסִירִין עֲלָנָא רִחְשָׁא דְאַרְעָא",
 "Mesharim, u-tle yedakh li-shmaya, ve-sav tslochit u-mle yateh shemen nechmad bi-mshach min rukhit, nusach acher zkhukhit, al dein hu asirin alana richsha de-ar'a.",
 "Mesharim (?); and lift your hand to the heavens, and take a flask and fill it with pleasant oil, with anointing-oil, from a rukhit (another version: glass); by this are bound from us the creeping things of the earth.",
 "Then lift your hand to heaven, take a flask, a glass one, and fill it with fine anointing oil; by this the creeping things of the earth are kept bound away from us.",
 "This unit is hard. משרים may be one more name, or a form of שרי, 'loose', and is not marked. רוכית is unknown; the print itself gives a variant, נ״א זכוכית, 'another version: glass'. אסירין עלנא, literally 'bound upon us', is understood as bound so that they cannot reach us. The colon is the print's.",
 {}),
# 16
("אם בתקופה רביעית נפשך למיעבד חיותא, אמור יום רביעי בשבת רא״מי שור סט״ר, ושם תקופתא רביעתא אנד״יא גדודי״אל ברכי״אל רב״יו דרפ״א,",
 "אִם בִּתְקוּפָה רְבִיעִית נַפְשָׁךְ לְמֶעְבַּד חֵיוָתָא אֱמוֹר יוֹם רְבִיעִי בְּשַׁבָּת רָאמִי שׁוּר סַטֵּר וְשֵׁם תְּקוּפְתָא רְבִיעָתָא אַנְדְּיָא גְּדוּדִיאֵל בִּרְכִיאֵל רַבְיוֹ דַּרְפָא",
 "Im bi-tkufa revi'it nafshakh leme'bad cheivata, emor yom revi'i be-shabat Rami Shur Sater, ve-shem tkufta revi'ata Andya Gdudiel Birkhiel Ravyo Darpa,",
 "If in the fourth season your soul [is] to work wild beasts, say [the name of] the fourth day in the week: Rami Shur Sater; and the name of the fourth season: Andya, Gdudiel, Birkhiel, Ravyo, Darpa;",
 "If in the fourth season you wish to work on wild beasts, say the name of Wednesday, Rami Shur Sater; the names of the fourth season are Andya, Gdudiel, Birkhiel, Ravyo and Darpa;",
 "חיותא, 'wild beasts' (Hebrew חיות). יום רביעי בשבת, 'the fourth day in the week', is Wednesday. שור, 'ox', stands between two names with gershayim and is read as part of the name. Gdudiel, from גדוד, 'troop'; Birkhiel, from ברכה, 'blessing'.",
 {"p": True}),
# 17
("ושם שמשא אבלא״ר אשכ״ור כחר״ון שחר״ון קלר״ון, ושם מזל גדי שנ״ר לו״י, ושם דשליטין בחיותא אהדירי״ר מתגד״אל עזרי״אל זכנ״א זרקותא, ושבעה שמות,",
 "וְשֵׁם שִׁמְשָׁא אַבְלָאר אַשְׁכּוֹר כַּחְרוֹן שַׁחְרוֹן קַלְרוֹן וְשֵׁם מַזַּל גְּדִי שְׁנַר לֵוִי וְשֵׁם דְּשַׁלִּיטִין בְּחֵיוָתָא אַהְדִּירִיר מַתְגְּדָאֵל עַזְרִיאֵל זַכְנָא זַרְקוּתָא וְשִׁבְעָה שֵׁמוֹת",
 "ve-shem shimsha Avlar Ashkor Kachron Shachron Kalron, ve-shem mazal Gdi Shenar Levi, ve-shem de-shalitin be-cheivata Ahdirir Matgdael Azriel Zakhna Zarkuta, ve-shiv'a shemot,",
 "and the name of the sun: Avlar, Ashkor, Kachron, Shachron, Kalron; and the name of the sign Capricorn: Shenar Levi; and the name of those who rule over the wild beasts: Ahdirir, Matgdael, Azriel, Zakhna, Zarkuta; and seven names;",
 "the names of the sun are Avlar, Ashkor, Kachron, Shachron and Kalron; the name of the sign of Capricorn is Shenar Levi; and the names of those who rule over wild beasts are Ahdirir, Matgdael, Azriel, Zakhna and Zarkuta: seven names.",
 "גדי, 'kid', is Capricorn, the first sign of the fourth season. The rhyming names of the sun (…רון) are typical of magical lists. Azriel, 'God is my help'. מתגד״אל is a doubtful reading of worn type. זרקותא has no gershayim but stands in the list and is marked as a name.",
 {"nmw": ["אבלא״ר", "אהדירי״ר", "אשכ״ור", "זכנ״א", "זרקותא", "כחר״ון", "לו״י", "מתגד״אל", "עזרי״אל", "קלר״ון", "שחר״ון", "שנ״ר"]}),
# 18
("ויום חיותא פלוני בן פלוני, במאמר קדוש וזקוקי שמשא:",
 "וְיוֹם חֵיוָתָא פְּלוֹנִי בֶּן פְּלוֹנִי בְּמַאֲמַר קָדוֹשׁ וְזִקּוּקֵי שִׁמְשָׁא",
 "ve-yom cheivata ploni ben ploni, be-ma'amar kadosh ve-zikukei shimsha.",
 "And the day (?) of the beasts of So-and-so son of So-and-so, by a holy word and the sparks of the sun.",
 "Then say: 'The beasts of So-and-so son of So-and-so [are bound] by the holy word and the sparks of the sun.'",
 "The sentence is broken. ויום, 'and the day', does not fit; it may stand for ויימא, 'and let him say', or for a verb of binding like למיסר above; the translation guesses. פלוני בן פלוני, 'So-and-so son of So-and-so', is where the user puts the name of the person whose animals are to be bound or protected. זקוקי, 'sparks' (זיקוקין), with שמשא, 'of the sun'. The colon is the print's. The next paragraph, the first season again with the fifth day of the week, begins at the foot of the page and goes on in the next part.",
 {}),
]

NOT_NAMES = {"נ״א", "שר״ן", "ואס״רן"}
EXTRA = {"רפיאל", "דאלהא", "שור", "זרקותא", "אי״ד"}
for _k, _u in enumerate(U):
    _w = [x for x in _re.findall(r"[א-ת׳״]+", _u[0])
          if (("״" in x and x not in NOT_NAMES) or x in EXTRA)]
    _f = dict(_u[6])
    if _k + 1 in FIG:
        _f["fig"] = FIG[_k + 1]
    if _w:
        _f["nmw"] = sorted(set(_w))
    U[_k] = _u[:6] + (_f,)
