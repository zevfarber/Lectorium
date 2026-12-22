# Sefer Raziel ha-Malakh, Amsterdam 1701: fol. 10b, from "וכל הלמוד בקול" (line 18 of scan p. 20) to
# "ובזקנותך ילבינו כל שערותיך" (line 33 of scan p. 20). The six sounds of every letter and the 174 sounds
# of the alphabet; then humility: let a man consider how he was formed in the womb and who gave him
# every limb and sense. Raziel-021 begins at the bracketed gloss "הגה האש והאויר" (line 33 of scan p. 20).
# t = the print, letter for letter (unpointed), with editor's punctuation; corrections listed in EMEND (none).
# Pointed sample letters are written bare in t, with their vowel in v, and shown in a figure.
# v = the editor's vocalization, word for word with t. In this type ד/ר, ה/ח/ת, כ/מ/ב, ם/ס, ן/ך, ג/נ and
# ו/י look alike; such letters are read silently by sense. Letter-numbers are read as number words.
# Each unit: (t, v, tr, l, i, n, flags).

CAP = " (Amsterdam 1701), shown as printed"
EMEND = [
    (9, "יונים", "יומים"),
    (10, "והלבישו אור", "והלבישו עור"),
    (14, "ערוס", "ערום"),
    (16, "בחדותיך", "בחרותיך"),
]

U = [
# 1
("וכל הלמוד בקול, וקול בן אדם יעלה מרוחו.",
 "וְכָל הַלִּמּוּד בְּקוֹל וְקוֹל בֶּן אָדָם יַעֲלֶה מֵרוּחוֹ",
 "Ve-khol ha-limud be-kol, ve-kol ben adam ya'ale me-rucho.",
 "And all the learning is with voice, and the voice of a son of man rises from his spirit.",
 "All study is done aloud, and a man's voice rises from his spirit.",
 None, {"p": True}),
# 2
("וכל אות ששה קולות, כגון א קמץ, א פתח, א צרי, א שבא, א שורק, או חולם;",
 "וְכָל אוֹת שִׁשָּׁה קוֹלוֹת כְּגוֹן אָ קָמֶץ אַ פַּתָּח אֵ צֵרֵי אְ שְׁבָא אֻ שׁוּרֶק אוֹ חוֹלֶם",
 "Ve-khol ot shisha kolot, kegon a kamets, a patach, e tsere, e shva, u shuruk, o cholem;",
 "And every letter six sounds, such as alef qamats, alef patach, alef tsere, alef sheva, alef shuruq, alef-vav holam;",
 "Every letter has six sounds: alef with qamats, with patach, with tsere, with sheva, with shuruq, and with holam;",
 "The print sets the sample letters with their vowel points (see the figure); in the plain text they are written bare and the vowels are given in the vocalized line. The names are the old ones: שבא for sheva, and שורק for the u-sound, here printed under the alef.",
 {"fig": [{"f": "vowels.png", "w": 1200, "h": 79, "cap": "The six sounds on alef" + CAP}]}),
# 3
("אור מן מאורות צפעוני; אדם, אם רחץ, אם הדרך, אני, אור.",
 "אוֹר מִן מְאוּרַת צִפְעוֹנִי אָדָם אִם רָחַץ אֵם הַדֶּרֶךְ אֲנִי אוֹר",
 "Or min me'urat tsif'oni; adam, im rachats, em ha-derekh, ani, or.",
 "'Or' from 'the adder's dens'; 'adam', 'im rachats', 'em ha-derekh', 'ani', 'or'.",
 "Examples: 'or' as in 'the adder's den'; 'adam'; 'im' as in 'when he has washed'; 'em' as in 'the parting of the way'; 'ani'; 'or'.",
 "A list of sample words, each beginning with alef under a different vowel: מאורת צפעוני is Isaiah 11:8, אם רחץ Isaiah 4:4 (אִם, 'when'), אם הדרך Ezekiel 21:26 (אֵם, 'the mother', the fork of the road). The list is terse and its purpose is partly a guess.",
 {}),
# 4
("הרי הא׳ יש לה ששה קולות בין הפשוטות.",
 "הֲרֵי הָאָלֶף יֵשׁ לָהּ שִׁשָּׁה קוֹלוֹת בֵּין הַפְּשׁוּטוֹת",
 "Harei ha-alef yesh la shisha kolot bein ha-pshutot.",
 "Behold the alef has six sounds among the simple ones.",
 "So alef, one of the simple letters, has six sounds.",
 "The 'simple' letters are the fifteen that are not among the seven 'doubles' of the Book of Formation, the letters with a hard and a soft sound.",
 {}),
# 5
("ט״ו לכל אחד, כי תסיר מאלף בית שבע כפולות שהן בג״ד כפ״רת, נשאר ט״ו אותיות מן כ״ב אותיות, וכל אות יש לה ששה קולות ומן הברות; הרי ט״ו אותיות שכל אות ששה קולות, הם צ׳ קולות.",
 "חֲמֵשׁ־עֶשְׂרֵה לְכָל אֶחָד כִּי תָסִיר מֵאָלֶף בֵּית שֶׁבַע כְּפוּלוֹת שֶׁהֵן בְּגַד כְּפַרְת נִשְׁאַר חֲמֵשׁ־עֶשְׂרֵה אוֹתִיּוֹת מִן עֶשְׂרִים־וּשְׁתַּיִם אוֹתִיּוֹת וְכָל אוֹת יֵשׁ לָהּ שִׁשָּׁה קוֹלוֹת וּמִן הֲבָרוֹת הֲרֵי חֲמֵשׁ־עֶשְׂרֵה אוֹתִיּוֹת שֶׁכָּל אוֹת שִׁשָּׁה קוֹלוֹת הֵם תִּשְׁעִים קוֹלוֹת",
 "Chamesh-esre le-khol echad, ki tasir me-alef bet sheva kefulot she-hen begad kefart, nish'ar chamesh-esre otiyot min esrim-u-shtayim otiyot, ve-khol ot yesh la shisha kolot u-min havarot; harei chamesh-esre otiyot she-kol ot shisha kolot, hem tish'im kolot.",
 "Fifteen, to each one: for if you remove from the alphabet seven doubles, which are BGD KPRT, there remain fifteen letters out of twenty-two letters, and every letter has six sounds and of syllables; behold fifteen letters, each letter six sounds: they are ninety sounds.",
 "Fifteen letters, six each: take the seven doubles, BGD KPRT, out of the alphabet and fifteen of the twenty-two letters remain, each with six sounds or syllables. Fifteen letters at six sounds each make ninety sounds.",
 "ט״ו = 15, כ״ב = 22, צ׳ = 90, read as number words. ומן הברות, 'and of syllables', is unclear; the word הברות is printed with vowel points, as if as a sample.",
 {}),
# 6
("ולשבעה כפולות בדגש וכדבור יפה יש פ״ד, כי שבעה אותיות בג״ד כפ״רת: לב׳ נושה ששה קולות, לב׳ רפוי׳ ג״כ ששה קולות; הרי שנים עשר לכל שבע קולות, הרי הן פ״ד.",
 "וּלְשִׁבְעָה כְּפוּלוֹת בְּדָגֵשׁ וּבְדִבּוּר רָפֶה יֵשׁ שְׁמוֹנִים־וְאַרְבָּעָה כִּי שִׁבְעָה אוֹתִיּוֹת בְּגַד כְּפַרְת לְבֵית דְּגוּשָׁה שִׁשָּׁה קוֹלוֹת לְבֵית רְפוּיָה גַּם־כֵּן שִׁשָּׁה קוֹלוֹת הֲרֵי שְׁנֵים עָשָׂר לְכָל שֶׁבַע קוֹלוֹת הֲרֵי הֵן שְׁמוֹנִים־וְאַרְבָּעָה",
 "U-le-shiv'a kefulot be-dagesh u-ve-dibur rafe yesh shmonim-ve-arba'a, ki shiv'a otiyot begad kefart: le-vet dgusha shisha kolot, le-vet refuya gam-ken shisha kolot; harei shneim asar le-khol sheva kolot, harei hen shmonim-ve-arba'a.",
 "And for the seven doubles, with dagesh and with soft speech, there are eighty-four, for the seven letters BGD KPRT: to a bet with dagesh six sounds, to a soft bet also six sounds; behold twelve for each of the seven, sounds: behold they are eighty-four.",
 "The seven doubles, spoken hard with a dagesh and soft without one, have eighty-four: take the letters BGD KPRT; a hard bet has six sounds, a soft bet six more, twelve for each of the seven, and that makes eighty-four.",
 "פ״ד = 84. Bet stands as the example of the doubles. The print has וכדבור יפה, 'and like fine speech', read here as ובדבור רפה, 'and in soft speech', the pair to 'with dagesh'; and לב׳ נושה, read לב׳ דגושה, 'to a bet with dagesh'. Both readings are guesses from the sense.",
 {}),
# 7
("ס״ך כ״ב אותיות קע״ד קולות:",
 "סַךְ עֶשְׂרִים־וּשְׁתַּיִם אוֹתִיּוֹת מֵאָה־שִׁבְעִים־וְאַרְבָּעָה קוֹלוֹת",
 "Sakh esrim-u-shtayim otiyot me'a-shiv'im-ve-arba'a kolot.",
 "Total: twenty-two letters, one hundred seventy-four sounds.",
 "In all, twenty-two letters with one hundred and seventy-four sounds.",
 "ס״ך = סך, 'sum'. קע״ד = 174, that is 90 + 84.",
 {}),
# 8
("רוח אדם אין להגביה בגאות, אך יחשוב מיוצרו, שהוא ראשון לכל הראשונים ואחרון לאחרונים, והוא באחד מי ישיבנו, ושב את דכאי ושפל רוח.",
 "רוּחַ אָדָם אֵין לְהַגְבִּיהַּ בְּגַאֲוָה אַךְ יַחְשֹׁב מִיּוֹצְרוֹ שֶׁהוּא רִאשׁוֹן לְכָל הָרִאשׁוֹנִים וְאַחֲרוֹן לָאַחֲרוֹנִים וְהוּא בְאֶחָד מִי יְשִׁיבֶנּוּ וְשׁוֹכֵן אֶת דַּכְּאֵי וּשְׁפַל רוּחַ",
 "Ru'ach adam ein le-hagbi'a be-ga'ava, akh yachshov mi-yotsro, she-hu rishon le-khol ha-rishonim ve-acharon la-acharonim, ve-hu ve-echad mi yeshivenu, ve-shokhen et dak'ei u-shfal ru'ach.",
 "A man's spirit is not to be raised in pride, but let him think of his Maker, who is first to all the first ones and last to the last ones, and he is one, and who can turn him back, and dwells with the crushed and lowly of spirit.",
 "A man must not lift up his spirit in pride. Let him think of his Maker, first before all that is first and last after all that is last: 'he is one, and who can turn him back?'; and he dwells with the crushed and the lowly in spirit.",
 "Job 23:13 ('he is one, and who can turn him?') and Isaiah 57:15 ('I dwell ... with the crushed and lowly of spirit'). The print has ושב, 'and returns', read as ושוכן, 'and dwells', after Isaiah; בגאות is read בגאוה, 'in pride'.",
 {"p": True}),
# 9
("וכאשר יראה אדם מעצמו שגופו נוצר מן הטינוף, טפת זרע, ונעשה א״כ כעין חתיכת בשר, ונופח בו רוח ע׳ יומים,",
 "וְכַאֲשֶׁר יִרְאֶה אָדָם מֵעַצְמוֹ שֶׁגּוּפוֹ נוֹצַר מִן הַטִּנּוּף טִפַּת זֶרַע וְנַעֲשָׂה אַחַר־כָּךְ כְּעֵין חֲתִיכַת בָּשָׂר וְנוּפַח בּוֹ רוּחַ שִׁבְעִים יוֹמִים",
 "Ve-kha'asher yir'e adam me-atsmo she-gufo notsar min ha-tinuf, tipat zera, ve-na'asa achar-kakh ke-ein chatikhat basar, ve-nupach bo ru'ach shiv'im yomim,",
 "And when a man sees from himself that his body was formed from the filth, a drop of seed, and became afterward like a piece of flesh, and spirit was breathed into it seventy days,",
 "And when a man sees in himself that his body was formed from filth, a drop of seed, that then became something like a lump of flesh, and that spirit was breathed into it after seventy days,",
 "א״כ = אחר כך, 'afterward'. ע׳ = 70; the Talmud speaks of forty days for the forming of the embryo. The print has יונים for יומים.",
 {}),
# 10
("ונוצר בו עצמות, ונמתח הגידין, והרוה הגידין בדם, ועצמות נתמלאו במוח, והלבישו עור;",
 "וְנוֹצַר בּוֹ עֲצָמוֹת וְנִמְתַּח הַגִּידִין וְהִרְוָה הַגִּידִין בְּדָם וַעֲצָמוֹת נִתְמַלְּאוּ בְּמֹחַ וְהִלְבִּישׁוֹ עוֹר",
 "Ve-notsar bo atsamot, ve-nimtach ha-gidin, ve-hirva ha-gidin be-dam, va-atsamot nitmal'u be-mo'ach, ve-hilbisho or;",
 "and there were formed in it bones, and the sinews were stretched, and he watered the sinews with blood, and bones were filled with marrow, and they clothed him with skin;",
 "and bones were formed in it, sinews stretched over them and filled with blood, the bones filled with marrow, and the whole clothed in skin;",
 "Compare Job 10:10-11: 'you clothed me with skin and flesh, and wove me together with bones and sinews'. The print has אור for עור.",
 {}),
# 11
("ואיך נוצר קלסתר פנים, וקימת אפים ונחירים, איך נקובים לפנים לגרון להנשים ולהריח; ואזניו לשמוע; חורי עינים, ופרצופי עינים מכמה גוונים,",
 "וְאֵיךְ נוֹצַר קְלַסְתֵּר פָּנִים וְקוֹמַת אַפַּיִם וּנְחִירַיִם אֵיךְ נְקוּבִים לִפְנִים לַגָּרוֹן לְהַנְשִׁים וּלְהָרִיחַ וְאָזְנָיו לִשְׁמֹעַ חוֹרֵי עֵינַיִם וּפַרְצוּפֵי עֵינַיִם מִכַּמָּה גְּוָנִים",
 "Ve-eikh notsar klaster panim, ve-komat apayim u-nchirayim, eikh nekuvim lifnim la-garon le-hanshim u-le-hari'ach; ve-oznav lishmo'a; chorei einayim, u-fartsufei einayim mi-kama gvanim,",
 "and how the features of the face were formed, and the height of the nose and the nostrils, how they are pierced inward to the throat to breathe and to smell; and his ears to hear; the sockets of the eyes, and the faces of the eyes of so many colors,",
 "and how the features of the face were shaped, the bridge of the nose and the nostrils, bored inward to the throat for breathing and smelling; his ears for hearing; the sockets of the eyes, and eyes of so many colors;",
 "וקימת is printed so; read וקומת, 'and the height (of the nose)'. קלסתר פנים, 'the features of the face', is a rabbinic word, from Greek.",
 {}),
# 12
("ואישוני עין וריסי עין, והפה והגרון והחיך והלשון; איך משוך, והשפתים לפתוח ולסגור ולהתלעות, ולחים ושתי דלתות הפה מקום שנים, ושתי שפתים כפרוכת עליהם;",
 "וְאִישׁוֹנֵי עַיִן וְרִיסֵי עַיִן וְהַפֶּה וְהַגָּרוֹן וְהַחֵךְ וְהַלָּשׁוֹן אֵיךְ מָשׁוּךְ וְהַשְּׂפָתַיִם לִפְתֹּחַ וְלִסְגֹּר וּלְהִתְלַעְלֵעַ וּלְחָיַיִם וּשְׁתֵּי דַּלְתוֹת הַפֶּה מְקוֹם שִׁנַּיִם וּשְׁתֵּי שְׂפָתַיִם כְּפָרֹכֶת עֲלֵיהֶם",
 "Ve-ishonei ayin ve-risei ayin, ve-ha-pe ve-ha-garon ve-ha-chekh ve-ha-lashon; eikh mashukh, ve-ha-sfatayim liftoach ve-lisgor u-le-hitla'le'a, u-lchayayim u-shtei daltot ha-pe mekom shinayim, u-shtei sfatayim ke-farokhet aleihem;",
 "and the pupils of the eye and the lashes of the eye, and the mouth and the throat and the palate and the tongue; how [it is] drawn, and the lips to open and to close and to swallow, and cheeks, and two doors of the mouth, the place of the teeth, and two lips like a curtain over them;",
 "the pupils and the lashes; the mouth, throat, palate and tongue, and how the tongue is drawn; the lips to open and close and swallow; the cheeks; the two doors of the mouth where the teeth are, with the two lips like a curtain over them;",
 "ולהתלעות is printed so and read as 'to swallow' (from לוע, 'gullet'); the form is uncertain. ולחים is read ולחיים, 'and cheeks'; שנים is שניים, 'teeth'.",
 {}),
# 13
("ושאר אצילי ידים ורגלים, וחללי הגוף ואצבעות וקשריהם וצפרנים, איך משונים אחת מחברתה;",
 "וּשְׁאָר אַצִּילֵי יָדַיִם וְרַגְלַיִם וְחַלְלֵי הַגּוּף וְאֶצְבָּעוֹת וְקִשְׁרֵיהֶם וְצִפָּרְנַיִם אֵיךְ מְשֻׁנִּים אַחַת מֵחֲבֶרְתָּהּ",
 "U-she'ar atsilei yadayim ve-raglayim, ve-chalalei ha-guf ve-etsba'ot ve-kishreihem ve-tsiporna'im, eikh meshunim achat me-chavertah;",
 "and the rest, the joints of hands and feet, and the hollows of the body, and fingers and their knuckles, and nails, how they are different one from its fellow;",
 "and the rest: the joints of arms and legs, the hollows of the body, the fingers with their knuckles, and the nails, each one different from the next;",
 None, {}),
# 14
("ואיך אסור תשעה חדשים בבטן, ויצא ערום ועיור ופסח חרש חגר; יאמר אל לבו:",
 "וְאֵיךְ אָסוּר תִּשְׁעָה חֳדָשִׁים בַּבֶּטֶן וְיָצָא עָרוֹם וְעִוֵּר וּפִסֵּחַ חֵרֵשׁ חִגֵּר יֹאמַר אֶל לִבּוֹ",
 "Ve-eikh asur tish'a chodashim ba-beten, ve-yatsa arom ve-iver u-fise'ach cheresh chiger; yomar el libo:",
 "and how he was bound nine months in the belly, and came out naked and blind and lame, deaf, crippled; let him say to his heart:",
 "and how he was shut up nine months in the womb and came out naked, blind, lame, deaf and crippled; then let him say to himself:",
 "The print has ערוס for ערום.", {}),
# 15
("מי פקחך, מי פתח אזניך, מי שם דבור בפיך, מי נתן לך כח הילוך ומשמש ידים ורגלים וחכמה ובינה?",
 "מִי פְקָחֲךָ מִי פָתַח אָזְנֶיךָ מִי שָׂם דִּבּוּר בְּפִיךָ מִי נָתַן לְךָ כֹּחַ הִלּוּךְ וּמִשְׁמוּשׁ יָדַיִם וְרַגְלַיִם וְחָכְמָה וּבִינָה",
 "Mi fekachakha, mi patach oznekha, mi sam dibur be-fikha, mi natan lekha ko'ach hiluk u-mishmush yadayim ve-raglayim ve-chokhma u-vina?",
 "Who opened your eyes, who opened your ears, who put speech in your mouth, who gave you the power of walking and the use of hands and feet, and wisdom and understanding?",
 "Who opened your eyes? Who opened your ears? Who put speech in your mouth? Who gave you the strength to walk, the use of your hands and feet, and wisdom and understanding?",
 "Compare Exodus 4:11: 'Who gives man a mouth? Who makes him mute or deaf, seeing or blind?'",
 {}),
# 16
("ובימי בחרותיך מי השחיר שערי ראשך? כי תרחץ בכל מיני נתר ובורית, אין אתה יכול להשחיר שער אחד, ואין אתה יכול להלבין אפילו שער אחד, ובזקנותך ילבינו כל שערותיך.",
 "וּבִימֵי בְּחוּרוֹתֶיךָ מִי הִשְׁחִיר שַׂעֲרֵי רֹאשְׁךָ כִּי תִרְחַץ בְּכָל מִינֵי נֶתֶר וּבוֹרִית אֵין אַתָּה יָכוֹל לְהַשְׁחִיר שֵׂעָר אֶחָד וְאֵין אַתָּה יָכוֹל לְהַלְבִּין אֲפִילוּ שֵׂעָר אֶחָד וּבְזִקְנוּתְךָ יַלְבִּינוּ כָּל שַׂעֲרוֹתֶיךָ",
 "U-vimei bechurotekha mi hishchir sa'arei roshkha? Ki tirchats be-khol minei neter u-vorit, ein ata yakhol le-hashchir se'ar echad, ve-ein ata yakhol le-halbin afilu se'ar echad, u-ve-ziknutkha yalbinu kol sa'arotekha.",
 "And in the days of your youth who blackened the hairs of your head? For though you wash with all kinds of natron and lye, you cannot blacken one hair, and you cannot whiten even one hair, and in your old age all your hairs will whiten.",
 "In the days of your youth, who made the hair of your head black? Wash with every kind of soda and soap: you cannot make a single hair black, nor a single hair white; yet in your old age all your hair turns white.",
 "Compare Jeremiah 2:22: 'though you wash with natron and use much lye'. The print has בחדותיך for בחרותיך.",
 {}),
]
