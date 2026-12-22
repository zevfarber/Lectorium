# Sefer Raziel ha-Malakh, Amsterdam 1701, fol. 6b (scan p. 12, from its second line): the names of the deep;
# the angels of fire, of the sea and of rain, with their rites (a rite for rain with a white cock); the angels
# over wild beasts; and short rites with the names: against attackers on the road, a hostile crowd, robbers, a
# falling house, a storm at sea, a lawsuit, unanswered prayer; to see the sun in its chariot; and to find
# buried treasure with a white dove.
# t = the print, letter for letter (unpointed), with editor's punctuation; corrections listed in EMEND (none).
# v = the editor's vocalization, word for word with t; letter-numerals spelled out. Magical names are written
# "#" in v and tr and filled in order from the unit's name list by the fixed rule NAME_V of part 7.
# Each unit: (t, v, tr, l, i, n, flags).
from part007 import NAME_V

EMEND = [
    (6, "וכרבום", "וכרכום"),
]

CAP = " as printed (Amsterdam 1701): the names are read from worn type, so check them here"
FIG = {
    1: [{"f": "p12b.png", "w": 1200, "h": 86, "cap": "The deep and the angels of fire" + CAP}],
    4: [{"f": "p12c.png", "w": 1200, "h": 86, "cap": "The angels of the sea" + CAP}],
    5: [{"f": "p12d.png", "w": 1200, "h": 85, "cap": "The angels of rain" + CAP}],
    9: [{"f": "p12e.png", "w": 1200, "h": 77, "cap": "The angels over wild beasts" + CAP}],
}

# (t, v-with-#, tr-with-#, names, l, i, n, p)
S = [
("ואלה שמות התהום: נתקתר אחד, ושרה צפניאל; בשנית סיספטן, ושרה אתיאל; בשלישית אשר ש״ך, ושרה אבאנאות; ברביעית האי״תוב, ושרה בפניאל:",
 "וְאֵלֶּה שְׁמוֹת הַתְּהוֹם # אֶחָד וְשָׂרָהּ # בַּשֵּׁנִית # וְשָׂרָהּ # בַּשְּׁלִישִׁית # # וְשָׂרָהּ # בָּרְבִיעִית # וְשָׂרָהּ #",
 "Ve-ele shemot ha-tehom: # echad, ve-sara #; ba-shenit #, ve-sara #; ba-shlishit # #, ve-sara #; ba-revi'it #, ve-sara #:",
 ["נתקתר", "צפניאל", "סיספטן", "אתיאל", "אשר", "ש״ך", "אבאנאות", "האי״תוב", "בפניאל"],
 "And these [are] the names of the deep: Natakatar [is] one, and its prince Tsafaniel; in the second, Sisafatan, and its prince Atiel; in the third, Ashar Shakh, and its prince Avaanaot; in the fourth, Haitov, and its prince Bafaniel.",
 "These are the names of the deep: Natakatar in the first season, with its prince Tsafaniel; Sisafatan in the second, with Atiel; Ashar Shakh in the third, with Avaanaot; and Haitov in the fourth, with Bafaniel.",
 "The deep (תהום, Gen 1:2) gets its own list after the sea in fol. 6a. אחד, 'one', stands for 'in the first (season)'. Tsafaniel may be from צפן, 'hide' or 'north'. As before, the names are read from worn type and their vowels follow a fixed rule. The colon is the print's.", True),
("ואלה שמות המלאכים המשרתים באש ובשלהבת: מלכיאל רפדיאל גזריאל אמיניאל אראלילאל נוריאל יזראל:",
 "וְאֵלֶּה שְׁמוֹת הַמַּלְאָכִים הַמְשָׁרְתִים בָּאֵשׁ וּבַשַּׁלְהֶבֶת # # # # # # #",
 "Ve-ele shemot ha-mal'akhim ha-meshartim ba-esh u-va-shalhevet: # # # # # # #:",
 ["מלכיאל", "רפדיאל", "גזריאל", "אמיניאל", "אראלילאל", "נוריאל", "יזראל"],
 "And these [are] the names of the angels who serve in fire and in flame: Malkiel, Rafadiel, Gazariel, Aminiel, Araalilael, Nuriel, Yazarael.",
 "These are the names of the angels who serve in fire and flame: Malkiel, Rafadiel, Gazariel, Aminiel, Araalilael, Nuriel and Yazarael.",
 "Seven angels of fire. Nuriel is from Aramaic נורא, 'fire', and the Arelim (אראלים) are a class of angels (Isa 33:7 as the rabbis read it). The vowels of these names also follow the fixed rule. The colon is the print's.", True),
("אם בקשת לעשות דבר ולשלך באש, או ליכנס באש, או לכבה האש, אמור את שם התקופה ואת שמות שבעת המלאכים שממונים על נהרי אש, וכל שתחפץ עושים ומקבלים בידך, ועושים כל רצונך:",
 "אִם בִּקַּשְׁתָּ לַעֲשׂוֹת דָּבָר וּלְשַׁלֵּךְ בָּאֵשׁ אוֹ לִיכָּנֵס בָּאֵשׁ אוֹ לְכַבּוֹת הָאֵשׁ אֱמֹר אֶת שֵׁם הַתְּקוּפָה וְאֶת שְׁמוֹת שִׁבְעַת הַמַּלְאָכִים שֶׁמְּמֻנִּים עַל נַהֲרֵי אֵשׁ וְכָל שֶׁתַּחְפֹּץ עוֹשִׂים וּמְקַבְּלִים בְּיָדְךָ וְעוֹשִׂים כָּל רְצוֹנְךָ",
 "Im bikashta la'asot davar u-leshalekh ba-esh, o likanes ba-esh, o lekhabot ha-esh, emor et shem ha-tkufa ve-et shemot shiv'at ha-mal'akhim she-memunim al naharei esh, ve-khol she-tachpots osim u-mekablim be-yadkha, ve-osim kol retsonkha:",
 [],
 "If you have sought to do a thing and to throw into fire, or to enter into fire, or to put out the fire, say the name of the season and the names of the seven angels who are appointed over rivers of fire, and all that you desire they do and receive at your hand, and they do all your will.",
 "If you want to do something with fire, to throw something into it, to walk into it, or to put it out, say the name of the season and the names of the seven angels set over the rivers of fire. They will do all you want and take it from your hand; they will do your will.",
 "The 'rivers of fire' are those of Daniel's vision of the throne (Dan 7:10, נְהַר דִּי־נוּר, 'a river of fire'). This rite for putting out fire is one of the book's passages about fire. ולשלך is printed so, for ולהשליך, 'and to throw'. The colon is the print's.", True),
("ואלה הם המלאכי׳ המשרתים בים ובכל חיות: שבוקיתי״אל זכורתי״אל תרכי״אל. אם בקשת להשליך דבר בים, כתוב השמות האלה, נקיטי״אל רגינה, עם שמות התקופה, ותשליך לים, ועשה חפצך אם רע, וכתוב בציץ של כסף:",
 "וְאֵלֶּה הֵם הַמַּלְאָכִים הַמְשָׁרְתִים בַּיָּם וּבְכָל חַיּוֹת # # # אִם בִּקַּשְׁתָּ לְהַשְׁלִיךְ דָּבָר בַּיָּם כְּתֹב הַשֵּׁמוֹת הָאֵלֶּה # # עִם שְׁמוֹת הַתְּקוּפָה וְתַשְׁלִיךְ לַיָּם וַעֲשֵׂה חֶפְצְךָ אִם רַע וּכְתֹב בְּצִיץ שֶׁל כֶּסֶף",
 "Ve-ele hem ha-mal'akhim ha-meshartim ba-yam u-ve-khol chayot: # # #. Im bikashta lehashlikh davar ba-yam, ktov ha-shemot ha-ele, # #, im shemot ha-tkufa, ve-tashlikh la-yam, va-ase cheftsekha im ra, u-khtov be-tsits shel kesef:",
 ["שבוקיתי״אל", "זכורתי״אל", "תרכי״אל", "נקיטי״אל", "רגינה"],
 "And these are the angels who serve in the sea and in all living creatures: Shavokitiel, Zakhoratiel, Tarakhiel. If you have sought to throw a thing into the sea, write these names, Nakitiel Ragina, with the names of the season, and you will throw [it] into the sea, and do your desire, even if evil; and write [it] on a plate of silver.",
 "These are the angels who serve in the sea and in all its creatures: Shavokitiel, Zakhoratiel and Tarakhiel. If you want to throw something into the sea, write these names, Nakitiel Ragina, with the names of the season, throw it into the sea, and do what you want, even something harmful. Write them on a silver plate.",
 "The names end in a joined ﭏ (אל), written here as two letters. אם רע, 'if evil', seems to mean that the rite works even for a harmful purpose; the sense is not certain. A ציץ is a thin plate of metal, the word for the gold plate on the high priest's forehead (Exod 28:36). The colon is the print's.", True),
("אלה הם המלאכים המושלים על המטר: אם יהיה בצורת ובקשת להתפלל על המטר, עשה זאת, והתפלל ואמור בשם מערוכות מלכי׳אל מרמרמ׳ות נוהטי׳אל סבני׳אל קכתי׳אל תני״אל גדי״אל כרמי״אל ישעי״ה מטרי׳אל ליתי׳אל;",
 "אֵלֶּה הֵם הַמַּלְאָכִים הַמּוֹשְׁלִים עַל הַמָּטָר אִם יִהְיֶה בַּצֹּרֶת וּבִקַּשְׁתָּ לְהִתְפַּלֵּל עַל הַמָּטָר עֲשֵׂה זֹאת וְהִתְפַּלֵּל וֶאֱמֹר בְּשֵׁם # # # # # # # # # # # #",
 "Ele hem ha-mal'akhim ha-moshlim al ha-matar: im yihye batsoret u-vikashta lehitpalel al ha-matar, ase zot, ve-hitpalel ve-emor be-shem # # # # # # # # # # # #;",
 ["מערוכות", "מלכי׳אל", "מרמרמ׳ות", "נוהטי׳אל", "סבני׳אל", "קכתי׳אל", "תני״אל", "גדי״אל", "כרמי״אל", "ישעי״ה", "מטרי׳אל", "ליתי׳אל"],
 "These are the angels who rule over the rain: if there will be drought and you have sought to pray for rain, do this, and pray and say in the name of Maarokhot, Malkiel, Maramaramot, Nohatiel, Savaniel, Kakhatiel, Taniel, Gadiel, Karmiel, Yashaia, Matariel, Litiel;",
 "These are the angels who rule the rain. If there is a drought and you want to pray for rain, do this: pray, and say in the name of Maarokhot, Malkiel, Maramaramot, Nohatiel, Savaniel, Kakhatiel, Taniel, Gadiel, Karmiel, Yashaia, Matariel and Litiel;",
 "Matariel is from מטר, 'rain'; Karmiel from כרם, 'vineyard'. על המטר is read for a worn word that looks like על כטר.", True),
("אמור את המלאכים האלה שבעה פעמים, וקח שכוי לבן בטוהר ובנקיון ושחטהו, וכסה את דמו, והסיר את אבריו, והוציא את בני מעיו, ומלאהו מור ולבונה וכרכום ופלפלין טוב ופרח לבן ופלפלין לבן ודבש וחלב ויין ישן,",
 "אֱמֹר אֶת הַמַּלְאָכִים הָאֵלֶּה שִׁבְעָה פְּעָמִים וְקַח שֶׂכְוִי לָבָן בְּטֹהַר וּבְנִקָּיוֹן וְשָׁחֲטֵהוּ וְכַסֵּה אֶת דָּמוֹ וְהָסֵר אֶת אֵבָרָיו וְהוֹצֵא אֶת בְּנֵי מֵעָיו וּמַלְּאֵהוּ מוֹר וּלְבוֹנָה וְכַרְכֹּם וּפִלְפְּלִין טוֹב וּפֶרַח לָבָן וּפִלְפְּלִין לָבָן וּדְבַשׁ וְחָלָב וְיַיִן יָשָׁן",
 "Emor et ha-mal'akhim ha-ele shiv'a pe'amim, ve-kach sekhvi lavan be-tohar u-ve-nikayon ve-shachatehu, ve-khase et damo, ve-haser et evarav, ve-hotse et bnei me'av, u-mal'ehu mor u-levona ve-kharkom u-filpelin tov u-ferach lavan u-filpelin lavan u-dvash ve-chalav ve-yayin yashan,",
 [],
 "say these angels seven times, and take a white cock in purity and in cleanness and slaughter it, and cover its blood, and remove its limbs, and take out its entrails, and fill it [with] myrrh and frankincense and saffron and good pepper and white blossom and white pepper and honey and milk and old wine,",
 "say the names of these angels seven times. Then take a white cock, in purity and cleanness, slaughter it and cover its blood, cut off its limbs and take out its entrails, and fill it with myrrh, frankincense, saffron, good pepper, white blossom, white pepper, honey, milk and old wine;",
 "שכוי is the rooster of Job 38:36, as the rabbis read it. Covering the blood is the biblical law for slaughtered birds (Lev 17:13). Myrrh and frankincense are the Temple's incense spices. ודבש is read for a worn word that looks like ורבש; 'honey' comes back in the next paragraph.", False),
("ועמוד כנגד השמש ברוח ובכוונה ואמור: מבקש אני מכם קדישי עליונין מורידי טל ומטר, שתפתחו שערי אוצרות מן ברכה, והורידו מטר, ותצמחו העולם באוצר ברכה:",
 "וַעֲמֹד כְּנֶגֶד הַשֶּׁמֶשׁ בְּרוּחַ וּבְכַוָּנָה וֶאֱמֹר מְבַקֵּשׁ אֲנִי מִכֶּם קַדִּישֵׁי עֶלְיוֹנִין מוֹרִידֵי טַל וּמָטָר שֶׁתִּפְתְּחוּ שַׁעֲרֵי אוֹצָרוֹת מִן בְּרָכָה וְהוֹרִידוּ מָטָר וְתַצְמִחוּ הָעוֹלָם בְּאוֹצַר בְּרָכָה",
 "Va-amod keneged ha-shemesh be-ruach u-ve-khavana ve-emor: mevakesh ani mikem kadishei elyonin moridei tal u-matar, she-tiftechu sha'arei otsarot min berakha, ve-horidu matar, ve-tatsmichu ha-olam be-otsar berakha:",
 [],
 "and stand facing the sun with spirit and with intention, and say: I ask of you, holy ones on high, bringers-down of dew and rain, that you open the gates of the storehouses of blessing, and bring down rain, and make the world sprout with the storehouse of blessing.",
 "and stand facing the sun, with all your spirit and intention, and say: 'I ask you, holy ones on high, who bring down dew and rain, to open the gates of the storehouses of blessing and bring down rain, and make the world grow from the storehouse of blessing.'",
 "קדישי עליונין, 'holy ones on high', is Aramaic, from Daniel (Dan 7:18). The storehouses of rain are biblical: 'the LORD will open for you his good storehouse, the heavens, to give rain' (Deut 28:12). מורידי טל ומטר echoes the daily prayer, מוריד הטל, מוריד הגשם. The colon is the print's.", False),
("ואם לא נעזרת באלה, מהר תפול על פניך בארץ, והזכיר את התפלה, ואחר תזכיר את השם הנכבד והנורא והקדוש, ונסך מן החלב ומן הדבש ומן היין שבעה פעמים, וירד הגשם מהרה, ויתחדש העולם; וכל מעשיך עשה בשמירה ובטהרה ובהצנע ותצלח:",
 "וְאִם לֹא נֶעֱזַרְתָּ בְּאֵלֶּה מַהֵר תִּפֹּל עַל פָּנֶיךָ בָּאָרֶץ וְהַזְכֵּר אֶת הַתְּפִלָּה וְאַחַר תַּזְכִּיר אֶת הַשֵּׁם הַנִּכְבָּד וְהַנּוֹרָא וְהַקָּדוֹשׁ וְנַסֵּךְ מִן הֶחָלָב וּמִן הַדְּבַשׁ וּמִן הַיַּיִן שִׁבְעָה פְּעָמִים וְיֵרֵד הַגֶּשֶׁם מְהֵרָה וְיִתְחַדֵּשׁ הָעוֹלָם וְכָל מַעֲשֶׂיךָ עֲשֵׂה בִּשְׁמִירָה וּבְטָהֳרָה וּבְהַצְנֵעַ וְתַצְלִיחַ",
 "Ve-im lo ne'ezarta be-ele, maher tipol al panekha ba-arets, ve-hazker et ha-tfila, ve-achar tazkir et ha-shem ha-nikhbad ve-ha-nora ve-ha-kadosh, ve-nasekh min he-chalav u-min ha-dvash u-min ha-yayin shiv'a pe'amim, ve-yered ha-geshem mehera, ve-yitchadesh ha-olam; ve-khol ma'asekha ase bi-shmira u-ve-tohora u-ve-hatsne'a ve-tatsliach:",
 [],
 "And if you were not helped by these, quickly you will fall on your face on the ground, and mention the prayer, and afterward you will mention the honoured and awesome and holy name, and pour out from the milk and from the honey and from the wine seven times, and the rain will come down quickly, and the world will be renewed; and all your deeds do in watchfulness and in purity and in modesty, and you will prosper.",
 "If these do not help you, fall at once on your face on the ground and say the prayer; then say the honoured, awesome and holy name, and pour out some of the milk, the honey and the wine seven times. The rain will come down quickly and the world will be renewed. Do all you do with care, in purity and in modesty, and you will succeed.",
 "Falling on the face is a gesture of urgent prayer (Num 16:22; Josh 7:6). 'The name' (השם) here and below is God's hidden name, which the book does not spell out in these rites. The colon is the print's.", True),
("אלה הם המלאכים המושלים בכל חיות רעות, כגון דובים ואריות וזאבים, שהמזכיר כנגדם יבגרו ויסתמו את פיהם ממך; ואלה הם: מתני״אל אפתי״אל ובהיל״אל ומכמי״אל. סגרו פום חיותא אלין ממני במימר קדוש רב, ובחז׳אל ושמשי״אל, ועבור ואל תירא:",
 "אֵלֶּה הֵם הַמַּלְאָכִים הַמּוֹשְׁלִים בְּכָל חַיּוֹת רָעוֹת כְּגוֹן דֻּבִּים וַאֲרָיוֹת וּזְאֵבִים שֶׁהַמַּזְכִּיר כְּנֶגְדָּם יִבָּגְרוּ וְיִסָּתְמוּ אֶת פִּיהֶם מִמְּךָ וְאֵלֶּה הֵם # # # # סְגֻרוּ פּוּם חֵיוָתָא אִלֵּין מִמֶּנִּי בְּמֵימַר קַדִּישׁ רַב # # וַעֲבֹר וְאַל תִּירָא",
 "Ele hem ha-mal'akhim ha-moshlim be-khol chayot ra'ot, kegon dubim va-arayot u-ze'evim, she-ha-mazkir kenegdam yibagru ve-yisatmu et pihem mimkha; ve-ele hem: # # # #. Sguru pum cheivata ilein mimeni be-meimar kadish rav, # #, va-avor ve-al tira:",
 ["מתני״אל", "אפתי״אל", "ובהיל״אל", "ומכמי״אל", "ובחז׳אל", "ושמשי״אל"],
 "These are the angels who rule over all evil beasts, such as bears and lions and wolves, that he who mentions [them] against them, they will be shut(?) and their mouth will be stopped from you; and these are they: Mataniel, Afatiel, and Bahilael, and Makhamiel. 'Shut the mouth of these beasts from me, by the word of the great Holy One', and Bachazael, and Shimshiel; and pass on and do not fear.",
 "These are the angels who rule all wild beasts, such as bears, lions and wolves: whoever says their names against them, the beasts' mouths are shut against him. They are Mataniel, Afatiel, Bahilael and Makhamiel. Say: 'Shut the mouths of these beasts against me, by the word of the great Holy One,' and Bachazael and Shimshiel; then go on and do not fear.",
 "The spell's words are Aramaic: סגרו פום חיותא אלין, 'shut the mouth of these beasts', as Daniel says of the lions (Dan 6:23, וּסְגַר פֻּם אַרְיָוָתָא). יבגרו is unclear and probably a misprint (for יסגרו, 'will be shut'?); the translation follows that guess.", True),
("ואם יצאת בדרך וראית את הנלחמים בך באים לקראתך, שים ידך על צידך הימין, וקרא שם הרוח שבאים בה עליך, ואחר כך אמור את השם למפרע, וכלם ישברו מפניך:",
 "וְאִם יָצָאתָ בַּדֶּרֶךְ וְרָאִיתָ אֶת הַנִּלְחָמִים בְּךָ בָּאִים לִקְרָאתְךָ שִׂים יָדְךָ עַל צִדְּךָ הַיָּמִין וּקְרָא שֵׁם הָרוּחַ שֶׁבָּאִים בָּהּ עָלֶיךָ וְאַחַר כָּךְ אֱמֹר אֶת הַשֵּׁם לְמַפְרֵעַ וְכֻלָּם יִשָּׁבְרוּ מִפָּנֶיךָ",
 "Ve-im yatsata ba-derekh ve-ra'ita et ha-nilchamim bekha ba'im likratekha, sim yadkha al tsidkha ha-yamin, u-kra shem ha-ruach she-ba'im ba alekha, ve-achar kakh emor et ha-shem le-mafre'a, ve-khulam yishavru mi-panekha:",
 [],
 "And if you went out on the road and saw those who fight against you coming toward you, put your hand on your right side, and call the name of the wind in which they come against you, and after that say the name backwards, and all of them will be broken before you.",
 "If you are on the road and see enemies coming at you, put your hand on your right side and call out the name of the wind from whose quarter they come against you; then say the name backwards, and they will all be broken before you.",
 "'The wind in which they come' is the direction they come from, whose name is given in the lists of fol. 6a. Saying a name 'backwards' (למפרע), its letters in reverse order, is a common device in Jewish magic.", True),
("ואם תפול בקהלת רעים ותבין כי חשבו עליך להמיתך ומושיע אין לך, השם הנכב׳ והנור׳ יהיה לך למושיע: שים שתי ידך על צדך, ואמר שם השמש בתקופתו, ואת השם מתחלתו כמו שהוא כתוב בכתב ובאותיו׳, ותהגה בו ביושר, ותמלט:",
 "וְאִם תִּפֹּל בִּקְהִלַּת רָעִים וְתָבִין כִּי חָשְׁבוּ עָלֶיךָ לַהֲמִיתְךָ וּמוֹשִׁיעַ אֵין לְךָ הַשֵּׁם הַנִּכְבָּד וְהַנּוֹרָא יִהְיֶה לְּךָ לְמוֹשִׁיעַ שִׂים שְׁתֵּי יָדְךָ עַל צִדְּךָ וֶאֱמֹר שֵׁם הַשֶּׁמֶשׁ בִּתְקוּפָתוֹ וְאֶת הַשֵּׁם מִתְּחִלָּתוֹ כְּמוֹ שֶׁהוּא כָּתוּב בִּכְתָב וּבְאוֹתִיּוֹתָיו וְתֶהְגֶּה בּוֹ בְּיֹשֶׁר וְתִמָּלֵט",
 "Ve-im tipol bi-k'hilat ra'im ve-tavin ki chashvu alekha lahamitkha u-moshi'a ein lekha, ha-shem ha-nikhbad ve-ha-nora yihye lekha le-moshi'a: sim shtei yadkha al tsidkha, ve-emor shem ha-shemesh bi-tkufato, ve-et ha-shem mi-tchilato kmo she-hu katuv bi-khtav u-ve-otiyotav, ve-tehge bo be-yosher, ve-timalet:",
 [],
 "And if you fall into a gathering of evil men, and you understand that they have plotted against you to kill you, and you have no saviour, the honoured and awesome name will be a saviour to you: put your two hands on your side, and say the name of the sun in its season, and the name from its beginning, as it is written in writing and in its letters, and you will meditate on it in uprightness, and you will escape.",
 "If you fall among a crowd of evil men and see that they mean to kill you, and no one can save you, the honoured and awesome name will save you. Put both hands on your side and say the sun's name for the season, and then the name from its beginning, letter by letter as it is written; meditate on it with an upright heart, and you will escape.",
 "הנכב׳ והנור׳ are abbreviations, for הנכבד והנורא. 'From its beginning' is the opposite of 'backwards' in the rite before: here the name is said in its proper order. צדך is read for a worn word (cf. צידך above).", True),
("ואם תכתוב אותו בטס של זהב, כל מחשבות רעות ותחבולות אדם יוסרו ממך;",
 "וְאִם תִּכְתֹּב אוֹתוֹ בְּטַס שֶׁל זָהָב כָּל מַחְשְׁבוֹת רָעוֹת וְתַחְבּוּלוֹת אָדָם יוּסְרוּ מִמְּךָ",
 "Ve-im tikhtov oto be-tas shel zahav, kol machshevot ra'ot ve-tachbulot adam yusru mimkha;",
 [],
 "And if you write it on a plate of gold, all evil thoughts and schemes of man will be removed from you;",
 "If you write the name on a gold plate, every evil plan and scheme of men will be kept from you.",
 "The margin has נאם for ואם here and below (a worn vav).", True),
("ובלכתך בדרך ונפלו עליך רודפי׳ בדרך, וראית׳ טרם יראוך, וסרת מן הדרך אל השד׳, ושמת שתי ידיך על ראשך, וקראת את השמש בתקופתו, עוד לא ייראוך; ואם טרם ראיתם ראוך, אמור את השם ג׳ פעמים, ועוד לא יראוך; ואם תפשוך ונפלת בידם, אמור את השם למפרע, ותמלט:",
 "וּבְלֶכְתְּךָ בַּדֶּרֶךְ וְנָפְלוּ עָלֶיךָ רוֹדְפִים בַּדֶּרֶךְ וְרָאִיתָ טֶרֶם יִרְאוּךָ וְסַרְתָּ מִן הַדֶּרֶךְ אֶל הַשָּׂדֶה וְשַׂמְתָּ שְׁתֵּי יָדֶיךָ עַל רֹאשְׁךָ וְקָרָאתָ אֶת הַשֶּׁמֶשׁ בִּתְקוּפָתוֹ עוֹד לֹא יִרְאוּךָ וְאִם טֶרֶם רְאִיתָם רָאוּךָ אֱמֹר אֶת הַשֵּׁם שָׁלֹשׁ פְּעָמִים וְעוֹד לֹא יִרְאוּךָ וְאִם תְּפָשׂוּךָ וְנָפַלְתָּ בְּיָדָם אֱמֹר אֶת הַשֵּׁם לְמַפְרֵעַ וְתִמָּלֵט",
 "U-ve-lekhtekha ba-derekh ve-naflu alekha rodfim ba-derekh, ve-ra'ita terem yir'ukha, ve-sarta min ha-derekh el ha-sade, ve-samta shtei yadekha al roshkha, ve-karata et ha-shemesh bi-tkufato, od lo yir'ukha; ve-im terem re'itam ra'ukha, emor et ha-shem shalosh pe'amim, ve-od lo yir'ukha; ve-im tefasukha ve-nafalta be-yadam, emor et ha-shem le-mafre'a, ve-timalet:",
 [],
 "and when you go on the road and pursuers fall upon you on the road, and you saw [them] before they see you, and you turned from the road to the field, and put your two hands on your head, and called the sun in its season, they will not see you again; and if before you saw them they saw you, say the name 3 times, and they will not see you again; and if they seized you and you fell into their hand, say the name backwards, and you will escape.",
 "When you travel and pursuers come upon you on the road: if you see them before they see you, turn off the road into the field, put both hands on your head and call the sun by its name for the season, and they will not see you. If they saw you before you saw them, say the name three times, and they will no longer see you. If they catch you and you fall into their hands, say the name backwards, and you will escape.",
 "A rite for becoming unseen. רודפי׳, וראית׳ and השד׳ are abbreviated words, read רודפים, וראית and השדה; אל is printed as the joined ﭏ. ג׳ is the letter-numeral 3, read 'three'. 'Called the sun' means called it by its name for the season.", False),
("ואם תהיה בבית ונפל עליך, ומהרת וקראת את שם הארץ בתקופתו, והשם למפרע, ותרוממנה האבנים והעצים ממך, או כל דבר שיפול עליך, ותמלט בלא מום:",
 "וְאִם תִּהְיֶה בַּבַּיִת וְנָפַל עָלֶיךָ וּמִהַרְתָּ וְקָרָאתָ אֶת שֵׁם הָאָרֶץ בִּתְקוּפָתוֹ וְהַשֵּׁם לְמַפְרֵעַ וְתֵרוֹמַמְנָה הָאֲבָנִים וְהָעֵצִים מִמְּךָ אוֹ כָּל דָּבָר שֶׁיִּפֹּל עָלֶיךָ וְתִמָּלֵט בְּלֹא מוּם",
 "Ve-im tihye ba-bayit ve-nafal alekha, u-miharta ve-karata et shem ha-arets bi-tkufato, ve-ha-shem le-mafre'a, ve-teromamna ha-avanim ve-ha-etsim mimkha, o kol davar she-yipol alekha, ve-timalet be-lo mum:",
 [],
 "And if you are in a house and it fell on you, and you hurried and called the name of the earth in its season, and the name backwards, the stones and the timbers will be lifted from you, or anything that falls on you, and you will escape without blemish.",
 "If you are in a house and it falls on you, call quickly the name of the earth for the season and say the name backwards: the stones and beams will lift off you, and anything else that falls on you, and you will escape unhurt.",
 "The names of the earth are in fol. 5a and fol. 6a. בתקופתו, 'in its season', is masculine though ארץ is feminine.", True),
("ואם תהיה כאניה בים, ויהיה סער גדול בים, וראית כי אין מנוס לנוס ולמלט, וקראת שם הים בתקופתו, ושם הנכבד והנורא תזכור עליהם, ויעמד הסער לדממה, ונמלטת:",
 "וְאִם תִּהְיֶה בָּאֳנִיָּה בַּיָּם וְיִהְיֶה סַעַר גָּדוֹל בַּיָּם וְרָאִיתָ כִּי אֵין מָנוֹס לָנוּס וּלְהִמָּלֵט וְקָרָאתָ שֵׁם הַיָּם בִּתְקוּפָתוֹ וְשֵׁם הַנִּכְבָּד וְהַנּוֹרָא תַּזְכִּיר עֲלֵיהֶם וְיַעֲמֹד הַסַּעַר לִדְמָמָה וְנִמְלַטְתָּ",
 "Ve-im tihye ba-oniya ba-yam, ve-yihye sa'ar gadol ba-yam, ve-ra'ita ki ein manos lanus u-lehimalet, ve-karata shem ha-yam bi-tkufato, ve-shem ha-nikhbad ve-ha-nora tazkir aleihem, ve-ya'amod ha-sa'ar li-dmama, ve-nimlata:",
 [],
 "And if you are in a ship on the sea, and there is a great storm on the sea, and you saw that there is no refuge to flee and to escape, and you called the name of the sea in its season, and the honoured and awesome name you will mention over them, the storm will stand still to a calm, and you escaped.",
 "If you are on a ship at sea in a great storm and see that there is no way to flee or escape, call the name of the sea for the season, and say the honoured and awesome name over it, and the storm will fall still to a calm, and you will escape.",
 "'He made the storm a calm' (יָקֵם סְעָרָה לִדְמָמָה, Ps 107:29), from the psalm of those who go down to the sea in ships. כאניה, 'like a ship', is read as באניה, 'in a ship' (kaf and bet look alike). The colon is the print's.", True),
("ואם תעמוד במשפט על דבר, וחמית את שונאך בעינך, ושמת שתי ידיך על אזניך הימנית, ואמור והשבע באותיות השם שיעלו על לבך, ותצדק במשפט:",
 "וְאִם תַּעֲמֹד בְּמִשְׁפָּט עַל דָּבָר וַחֲמִית אֶת שׂוֹנַאֲךָ בְּעֵינָךְ וְשַׂמְתָּ שְׁתֵּי יָדֶיךָ עַל אָזְנְךָ הַיְמָנִית וֶאֱמֹר וְהַשְׁבַּע בְּאוֹתִיּוֹת הַשֵּׁם שֶׁיַּעֲלוּ עַל לִבְּךָ וְתִצְדַּק בַּמִּשְׁפָּט",
 "Ve-im ta'amod be-mishpat al davar, va-chamit et son'akha be-einakh, ve-samta shtei yadekha al ozne'kha ha-yemanit, ve-emor ve-hashba be-otiyot ha-shem she-ya'alu al libkha, ve-titsdak ba-mishpat:",
 [],
 "And if you stand in judgment over a matter, and you saw your enemy with your eye, and you put your two hands on your right ear, and say and adjure by the letters of the name that will come up on your heart, and you will be justified in the judgment.",
 "If you are on trial over some matter and see your opponent before you, put both hands on your right ear, and speak and swear by the letters of the name that come to your mind, and you will win the case.",
 "וחמית, 'and you saw', and בעינך are Aramaic forms in a Hebrew sentence. אזניך הימנית, 'your ears, the right', mixes plural and singular; the reading 'right ear' follows הימנית. The colon is the print's.", True),
("ואם לא נשמעו דבריך, וידעת כי פשע ועון יש בידך, או פנים הכלמת, או מצוה איחרת לעשו׳ ושכחת, והתפלל התפלה האמורה בספר הזה, והזכרת את השם שיעלה על לבבך, וישברו אויבך לפניך, ותצדק:",
 "וְאִם לֹא נִשְׁמְעוּ דְּבָרֶיךָ וְיָדַעְתָּ כִּי פֶּשַׁע וְעָוֹן יֵשׁ בְּיָדְךָ אוֹ פָּנִים הִכְלַמְתָּ אוֹ מִצְוָה אֵחַרְתָּ לַעֲשׂוֹת וְשָׁכַחְתָּ וְהִתְפַּלֵּל הַתְּפִלָּה הָאֲמוּרָה בַּסֵּפֶר הַזֶּה וְהִזְכַּרְתָּ אֶת הַשֵּׁם שֶׁיַּעֲלֶה עַל לְבָבְךָ וְיִשָּׁבְרוּ אוֹיְבֶיךָ לְפָנֶיךָ וְתִצְדַּק",
 "Ve-im lo nishme'u devarekha, ve-yadata ki pesha ve-avon yesh be-yadkha, o panim hikhlamta, o mitsva icharta la'asot ve-shakhachta, ve-hitpalel ha-tfila ha-amura ba-sefer ha-ze, ve-hizkarta et ha-shem she-ya'ale al levavkha, ve-yishavru oyvekha lefanekha, ve-titsdak:",
 [],
 "And if your words were not heard, and you knew that transgression and iniquity are in your hand, or you shamed a face, or a commandment you delayed to do and forgot, then pray the prayer said in this book, and you mentioned the name that comes up on your heart, and your enemies will be broken before you, and you will be justified.",
 "If your words are not heard, and you know that there is sin and guilt on you, that you have shamed someone, or put off a commandment and forgotten it, then pray the prayer given in this book and say the name that comes to your mind, and your enemies will be broken before you, and you will be in the right.",
 "'The prayer in this book' is probably Adam's prayer at its beginning (fol. 3a). Shaming someone (הלבנת פנים, 'whitening a face') is a grave sin in the Talmud (Bava Metzia 58b). לעשו׳ is abbreviated, for לעשות. The colon is the print's.", True),
("ואם בקשת לראות את השמש בעלותה במרכבה, אמור את שם השמש בתקופתו, והזכיר את שם הקדוש והטהור כנגדו, ויעבר השמש, ותראה אותו כחתן יוצא מחופתו, וכל שתחפוץ שאל ממנו והוא יתן לך; ואחר כך אמור: המביט לארץ ותרעד, ודבר את השם הזה למפרע, והתירהו לדרכו:",
 "וְאִם בִּקַּשְׁתָּ לִרְאוֹת אֶת הַשֶּׁמֶשׁ בַּעֲלוֹתָהּ בַּמֶּרְכָּבָה אֱמֹר אֶת שֵׁם הַשֶּׁמֶשׁ בִּתְקוּפָתוֹ וְהַזְכֵּר אֶת שֵׁם הַקָּדוֹשׁ וְהַטָּהוֹר כְּנֶגְדּוֹ וְיַעֲבֹר הַשֶּׁמֶשׁ וְתִרְאֶה אוֹתוֹ כְּחָתָן יֹצֵא מֵחֻפָּתוֹ וְכָל שֶׁתַּחְפֹּץ שְׁאַל מִמֶּנּוּ וְהוּא יִתֵּן לָךְ וְאַחַר כָּךְ אֱמֹר הַמַּבִּיט לָאָרֶץ וַתִּרְעָד וְדַבֵּר אֶת הַשֵּׁם הַזֶּה לְמַפְרֵעַ וְהַתִּירֵהוּ לְדַרְכּוֹ",
 "Ve-im bikashta lirot et ha-shemesh ba-alota ba-merkava, emor et shem ha-shemesh bi-tkufato, ve-hazker et shem ha-kadosh ve-ha-tahor kenegdo, ve-ya'avor ha-shemesh, ve-tir'e oto ke-chatan yotse me-chupato, ve-khol she-tachpots she'al mimenu ve-hu yiten lakh; ve-achar kakh emor: ha-mabit la-arets va-tir'ad, ve-daber et ha-shem ha-ze le-mafre'a, ve-hatirehu le-darko:",
 [],
 "And if you have sought to see the sun in its going up in the chariot, say the name of the sun in its season, and mention the holy and pure name facing it, and the sun will pass, and you will see it like a bridegroom coming out of his canopy, and all that you desire ask of it, and it will give [it] to you; and after that say: 'Who looks at the earth and it trembles', and speak this name backwards, and release it to its way.",
 "If you want to see the sun rising in its chariot, say the sun's name for the season and the holy and pure name facing it. The sun will pass by, and you will see it 'like a bridegroom coming out of his canopy'. Ask it for anything you want, and it will give it to you. Afterwards say, 'Who looks at the earth and it trembles,' say this name backwards, and let it go on its way.",
 "Two psalm verses: the sun 'like a bridegroom coming out of his canopy' (Ps 19:6), and 'who looks at the earth and it trembles' (Ps 104:32). The sun's chariot is an old image (2 Kgs 23:11, 'the chariots of the sun'). ויעבר, 'will pass', may be a misprint for ויעמד, 'will stand still'; it is kept as printed. The colon is the print's.", True),
("ואם תחפץ לעמוד על סימא לתעלות כסף וזהב הטמונים בארץ, ולקחת ציץ זהב מזוקק שבעתים, וכתוב עליו כ״א אות מהשם הזה הקדוש והטהור, וקשרתו בפתיל תכלת;",
 "וְאִם תַּחְפֹּץ לַעֲמֹד עַל סִימָא לְהַעֲלוֹת כֶּסֶף וְזָהָב הַטְּמוּנִים בָּאָרֶץ וְלָקַחְתָּ צִיץ זָהָב מְזֻקָּק שִׁבְעָתַיִם וּכְתֹב עָלָיו עֶשְׂרִים־וְאַחַת אוֹת מֵהַשֵּׁם הַזֶּה הַקָּדוֹשׁ וְהַטָּהוֹר וּקְשַׁרְתּוֹ בִּפְתִיל תְּכֵלֶת",
 "Ve-im tachpots la'amod al sima leha'alot kesef ve-zahav ha-tmunim ba-arets, ve-lakachta tsits zahav mezukak shiv'atayim, u-khtov alav esrim-ve-achat ot me-ha-shem ha-ze ha-kadosh ve-ha-tahor, u-kshart'o bi-ftil tkhelet;",
 [],
 "And if you desire to come upon a treasure, to bring up silver and gold hidden in the ground, then you took a plate of gold refined sevenfold, and write on it 21 letters of this holy and pure name, and you tied it with a thread of blue;",
 "If you want to find a treasure and bring up silver and gold buried in the ground, take a plate of gold refined seven times and write on it twenty-one letters of this holy and pure name, and tie it with a blue thread.",
 "סימא is Aramaic for a treasure. לתעלות is printed so and read as להעלות, 'to bring up'. 'Refined sevenfold' is from Ps 12:7, and the blue thread (פתיל תכלת) is the thread of the tassels (Num 15:38). כ״א is the letter-numeral 21, read 'twenty-one'.", True),
("והבאת בן יונה לבן, וקשרתו בפתיל תכלת בצוארו, והפרחת אותו באויר; במקום שירד בו לחפש ברגליו, שם מסותרת, אם בתוך העיר ועמד על הגג; ובאת ומכות את המקום שבע פעמים; ואם ביום תאמר את שם השמש בתקופתו, ואם בלילה אמור את שם הלבנה בתקופתה:",
 "וְהֵבֵאתָ בֶּן יוֹנָה לָבָן וּקְשַׁרְתּוֹ בִּפְתִיל תְּכֵלֶת בְּצַוָּארוֹ וְהִפְרַחְתָּ אוֹתוֹ בָּאֲוִיר בַּמָּקוֹם שֶׁיֵּרֵד בּוֹ לְחַפֵּשׂ בְּרַגְלָיו שָׁם מְסֻתֶּרֶת אִם בְּתוֹךְ הָעִיר וְעָמַד עַל הַגָּג וּבָאתָ וְהִכִּיתָ אֶת הַמָּקוֹם שֶׁבַע פְּעָמִים וְאִם בַּיּוֹם תֹּאמַר אֶת שֵׁם הַשֶּׁמֶשׁ בִּתְקוּפָתוֹ וְאִם בַּלַּיְלָה אֱמֹר אֶת שֵׁם הַלְּבָנָה בִּתְקוּפָתָהּ",
 "Ve-heveta ben yona lavan, u-kshart'o bi-ftil tkhelet be-tsavaro, ve-hifrachta oto ba-avir; ba-makom she-yered bo lechapes be-raglav, sham mesuteret, im be-tokh ha-ir ve-amad al ha-gag; u-vata ve-hikita et ha-makom sheva pe'amim; ve-im ba-yom tomar et shem ha-shemesh bi-tkufato, ve-im ba-layla emor et shem ha-levana bi-tkufata:",
 [],
 "and you brought a young white dove, and tied it with a thread of blue on its neck, and made it fly in the air; in the place where it comes down to search with its feet, there [the treasure] is hidden; if within the city, it stood on the roof; and you came and struck the place seven times; and if by day, you will say the name of the sun in its season, and if by night say the name of the moon in its season.",
 "Then bring a young white dove, tie the blue thread round its neck and let it fly. Where it comes down and searches with its feet, there the treasure is hidden; inside a city, it will settle on the roof. Go and strike the place seven times, saying, by day, the sun's name for the season, and by night the moon's name for the season.",
 "The dove searching with its feet is the treasure's sign. ומכות is printed so and read as והכית, 'and strike' (the sense is not certain). This rite ends the page; the next words, on fol. 7a, are a new section.", False),
]


KNOWN = {"מלכיאל": ("מַלְכִּיאֵל", "Malkiel"), "מלכי׳אל": ("מַלְכִּיאֵל", "Malkiel"), "נוריאל": ("נוּרִיאֵל", "Nuriel"),
         "כרמי״אל": ("כַּרְמִיאֵל", "Karmiel"), "שמשי״אל": ("שִׁמְשִׁיאֵל", "Shimshiel")}


def NV(x):
    return KNOWN.get(x) or NAME_V(x)


def _fill(s, names, tr=False):
    out, k = [], 0
    for w in s.split(" "):
        if w.startswith("#"):
            nm = names[k]
            if nm.startswith("ו") and len(nm) > 3:  # the conjunction 'and' before a name
                a, b = NV(nm[1:])
                nv = ("u-" + b) if tr else ("וּ" + a)
            else:
                nv = NV(nm)[1 if tr else 0]
            out.append(nv + w[1:]); k += 1
        else:
            out.append(w)
    assert k == len(names), (s[:40], k, len(names))
    return " ".join(out)


U = []
for _k, (_t, _v, _tr, _nm, _l, _i, _n, _p) in enumerate(S, 1):
    _fl = {}
    if _p:
        _fl["p"] = True
    if _k in FIG:
        _fl["fig"] = FIG[_k]
    if _nm:
        _fl["nmw"] = _nm
    U.append((_t, _fill(_v, _nm), _fill(_tr, _nm, True), _l, _i, _n, _fl))
# readings corrected from the clearer Penn copy: (unit index, field, text)
for _i, _f, _s in [
    (0, 0, "ואלה שמות התהום: נתקתר אחד, ושרה צפניאל; בשנית סיספטן, ושרה אתיאל; בשלישית אשר ש״ך, ושרה אבאבאות; ברביעית האי״תוב, ושרה בפניאל:"),
    (0, 1, "וְאֵלֶּה שְׁמוֹת הַתְּהוֹם נַתַקַתַר אֶחָד וְשָׂרָהּ צַפַנִיאֵל בַּשֵּׁנִית סִיסַפַטַן וְשָׂרָהּ אַתִיאֵל בַּשְּׁלִישִׁית אַשַׁר שַׁךְ וְשָׂרָהּ אַבַאַבַאוֹת בָּרְבִיעִית הַאִיתוֹב וְשָׂרָהּ בַּפַנִיאֵל"),
    (0, 2, "Ve-ele shemot ha-tehom: Natakatar echad, ve-sara Tsafaniel; ba-shenit Sisafatan, ve-sara Atiel; ba-shlishit Ashar Shakh, ve-sara Ava'avaot; ba-revi'it Haitov, ve-sara Bafaniel:"),
    (0, 3, "And these [are] the names of the deep: Natakatar [is] one, and its prince Tsafaniel; in the second, Sisafatan, and its prince Atiel; in the third, Ashar Shakh, and its prince Ava'avaot; in the fourth, Haitov, and its prince Bafaniel."),
    (0, 4, "These are the names of the deep: Natakatar in the first season, with its prince Tsafaniel; Sisafatan in the second, with Atiel; Ashar Shakh in the third, with Ava'avaot; and Haitov in the fourth, with Bafaniel."),
    (0, 6, {'p': True, 'fig': [{'f': 'p12b.png', 'w': 1200, 'h': 86, 'cap': 'The deep and the angels of fire as printed (Amsterdam 1701): the names are read from worn type, so check them here'}], 'nmw': ['נתקתר', 'צפניאל', 'סיספטן', 'אתיאל', 'אשר', 'ש״ך', 'אבאבאות', 'האי״תוב', 'בפניאל']}),
    (3, 0, "ואלה הם המלאכי׳ המשרתים בים ובכל חיות: שבוקיתי״אל זכורתי״אל תרכי״אל. אם בקשת להשליך דבר בים, כתוב השמות האלה, נקיטי״אל רגונה, עם שמות התקופה, ותשליך לים, ועשה חפצך אם רע, וכתוב בציץ של כסף:"),
    (3, 1, "וְאֵלֶּה הֵם הַמַּלְאָכִים הַמְשָׁרְתִים בַּיָּם וּבְכָל חַיּוֹת שַׁבוֹקִיתִיאֵל זַכוֹרַתִיאֵל תַרַכִיאֵל אִם בִּקַּשְׁתָּ לְהַשְׁלִיךְ דָּבָר בַּיָּם כְּתֹב הַשֵּׁמוֹת הָאֵלֶּה נַקִיטִיאֵל רַגוּנָה עִם שְׁמוֹת הַתְּקוּפָה וְתַשְׁלִיךְ לַיָּם וַעֲשֵׂה חֶפְצְךָ אִם רַע וּכְתֹב בְּצִיץ שֶׁל כֶּסֶף"),
    (3, 2, "Ve-ele hem ha-mal'akhim ha-meshartim ba-yam u-ve-khol chayot: Shavokitiel Zakhoratiel Tarakhiel. Im bikashta lehashlikh davar ba-yam, ktov ha-shemot ha-ele, Nakitiel Raguna, im shemot ha-tkufa, ve-tashlikh la-yam, va-ase cheftsekha im ra, u-khtov be-tsits shel kesef:"),
    (3, 3, "And these are the angels who serve in the sea and in all living creatures: Shavokitiel, Zakhoratiel, Tarakhiel. If you have sought to throw a thing into the sea, write these names, Nakitiel Raguna, with the names of the season, and you will throw [it] into the sea, and do your desire, even if evil; and write [it] on a plate of silver."),
    (3, 4, "These are the angels who serve in the sea and in all its creatures: Shavokitiel, Zakhoratiel and Tarakhiel. If you want to throw something into the sea, write these names, Nakitiel Raguna, with the names of the season, throw it into the sea, and do what you want, even something harmful. Write them on a silver plate."),
    (3, 6, {'p': True, 'fig': [{'f': 'p12c.png', 'w': 1200, 'h': 86, 'cap': 'The angels of the sea as printed (Amsterdam 1701): the names are read from worn type, so check them here'}], 'nmw': ['שבוקיתי״אל', 'זכורתי״אל', 'תרכי״אל', 'נקיטי״אל', 'רגונה']}),
    (4, 0, "אלה הם המלאכים המושלים על המטר: אם יהיה בצורת ובקשת להתפלל על מטר, עשה זאת, והתפלל ואמור בשם מערוכות מלכי׳אל מרמרמ׳ות נוהטי׳אל סבני׳אל קכתי׳אל תני״אל גדי״אל כרמי״אל ישעי״ה מטרי׳אל ליתי׳אל;"),
    (4, 1, "אֵלֶּה הֵם הַמַּלְאָכִים הַמּוֹשְׁלִים עַל הַמָּטָר אִם יִהְיֶה בַּצֹּרֶת וּבִקַּשְׁתָּ לְהִתְפַּלֵּל עַל מָטָר עֲשֵׂה זֹאת וְהִתְפַּלֵּל וֶאֱמֹר בְּשֵׁם מַעַרוֹכוֹת מַלְכִּיאֵל מַרַמַרַמוֹת נוֹהַטִיאֵל סַבַנִיאֵל קַכַתִיאֵל תַנִיאֵל גַדִיאֵל כַּרְמִיאֵל יַשַׁעִיָה מַטַרִיאֵל לִיתִיאֵל"),
    (4, 2, "Ele hem ha-mal'akhim ha-moshlim al ha-matar: im yihye batsoret u-vikashta lehitpalel al matar, ase zot, ve-hitpalel ve-emor be-shem Maarokhot Malkiel Maramaramot Nohatiel Savaniel Kakhatiel Taniel Gadiel Karmiel Yashaia Matariel Litiel;"),
    (4, 5, ""),
    (5, 5, "שכוי is the rooster of Job 38:36, as the rabbis read it. Covering the blood is the biblical law for slaughtered birds (Lev 17:13). Myrrh and frankincense are the Temple's incense spices. ודבש is read for a worn word that looks like ורבש; 'honey' comes back in the next paragraph. The print has וכרבום for וכרכום."),
    (8, 0, "אלה הם המלאכים המושלים בכל חיות רעות, כגון דובים ואריות וזאבים, שהמזכיר כנגדם יסגרו ויסתמו את פיהם ממך; ואלה הם: מתני״אל אפתי״אל ובהיל״אל ומכמי״אל. סגרו פום חיותא אלין ממני במימר קדוש רב, ובחז׳אל ושמשי״אל, ועבור ואל תירא:"),
    (8, 1, "אֵלֶּה הֵם הַמַּלְאָכִים הַמּוֹשְׁלִים בְּכָל חַיּוֹת רָעוֹת כְּגוֹן דֻּבִּים וַאֲרָיוֹת וּזְאֵבִים שֶׁהַמַּזְכִּיר כְּנֶגְדָּם יִסָּגְרוּ וְיִסָּתְמוּ אֶת פִּיהֶם מִמְּךָ וְאֵלֶּה הֵם מַתַנִיאֵל אַפַתִיאֵל וּבַּהִילַאֵל וּמַכַמִיאֵל סְגֻרוּ פּוּם חֵיוָתָא אִלֵּין מִמֶּנִּי בְּמֵימַר קַדִּישׁ רַב וּבַּחַזַאֵל וּשִׁמְשִׁיאֵל וַעֲבֹר וְאַל תִּירָא"),
    (8, 2, "Ele hem ha-mal'akhim ha-moshlim be-khol chayot ra'ot, kegon dubim va-arayot u-ze'evim, she-ha-mazkir kenegdam yissageru ve-yisatmu et pihem mimkha; ve-ele hem: Mataniel Afatiel u-Bahilael u-Makhamiel. Sguru pum cheivata ilein mimeni be-meimar kadish rav, u-Bachazael u-Shimshiel, va-avor ve-al tira:"),
    (8, 3, "These are the angels who rule over all evil beasts, such as bears and lions and wolves, that he who mentions [them] against them, they will be shut and their mouth will be stopped from you; and these are they: Mataniel, Afatiel, and Bahilael, and Makhamiel. 'Shut the mouth of these beasts from me, by the word of the great Holy One', and Bachazael, and Shimshiel; and pass on and do not fear."),
    (8, 5, "The spell's words are Aramaic: סגרו פום חיותא אלין, 'shut the mouth of these beasts', as Daniel says of the lions (Dan 6:23, וּסְגַר פֻּם אַרְיָוָתָא)."),
    (12, 0, "ובלכתך בדרך ונפלו עליך רודפי׳ בדרך, וראית׳ טרם יראוך, וסרת מן הדרך אל השד׳, ושמת שתי ידיך על ראשך, וקראת את השמש בתקופתו, עוד לא ייראוך; ואם טרם ראיתם ראוך, אמור את השם ג׳ פעמים, ועוד לא יראוך; ואם תפשוך ונפילת בידם, אמור את השם למפרע, ותמלט:"),
    (16, 0, "ואם לא נשמעו דבריך, וידעת כי פשע ועון יש בידך, או פנים הכלמת, או מצוה איחרת לעשו׳ ושכבת, והתפלל התפלה האמורה בספר הזה, והזכרת את השם שיעלה על לבבך, וישברו אויבך לפניך, ותצדק:"),
    (16, 1, "וְאִם לֹא נִשְׁמְעוּ דְּבָרֶיךָ וְיָדַעְתָּ כִּי פֶּשַׁע וְעָוֹן יֵשׁ בְּיָדְךָ אוֹ פָּנִים הִכְלַמְתָּ אוֹ מִצְוָה אֵחַרְתָּ לַעֲשׂוֹת וְשָׁכַבְתָּ וְהִתְפַּלֵּל הַתְּפִלָּה הָאֲמוּרָה בַּסֵּפֶר הַזֶּה וְהִזְכַּרְתָּ אֶת הַשֵּׁם שֶׁיַּעֲלֶה עַל לְבָבְךָ וְיִשָּׁבְרוּ אוֹיְבֶיךָ לְפָנֶיךָ וְתִצְדַּק"),
    (16, 2, "Ve-im lo nishme'u devarekha, ve-yadata ki pesha ve-avon yesh be-yadkha, o panim hikhlamta, o mitsva icharta la'asot ve-shakhavta, ve-hitpalel ha-tfila ha-amura ba-sefer ha-ze, ve-hizkarta et ha-shem she-ya'ale al levavkha, ve-yishavru oyvekha lefanekha, ve-titsdak:"),
    (16, 3, "And if your words were not heard, and you knew that transgression and iniquity are in your hand, or you shamed a face, or a commandment you delayed to do, then lie down and pray the prayer said in this book, and you mentioned the name that comes up on your heart, and your enemies will be broken before you, and you will be justified."),
    (16, 4, "If your words are not heard, and you know that there is sin and guilt on you, that you have shamed someone, or put off a commandment, then lie down and pray the prayer given in this book and say the name that comes to your mind, and your enemies will be broken before you, and you will be in the right."),
    (18, 0, "ואם תחפץ לעמוד על סימא להעלות כסף וזהב הטמונים בארץ, ולקחת ציץ זהב מזוקק שבעתים, וכתוב עליו כ״א אות מהשם הזה הקדוש והטהור, וקשרתו בפתיל תכלת;"),
    (18, 5, "סימא is Aramaic for a treasure. 'Refined sevenfold' is from Ps 12:7, and the blue thread (פתיל תכלת) is the thread of the tassels (Num 15:38). כ״א is the letter-numeral 21, read 'twenty-one'."),
]:
    U[_i] = U[_i][:_f] + (_s,) + U[_i][_f + 1:]
