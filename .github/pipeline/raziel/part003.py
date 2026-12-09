# Sefer Raziel ha-Malakh, Amsterdam 1701, fol. 4a, upper half (scan p. 7): the laws of purity for the book's
# keeper and the punishment of its misuser; Aramaic sayings on its use; the four seasons; a rite with water.
# t = the print, letter for letter (unpointed), with editor's punctuation; corrections listed in EMEND.
# v = the editor's vocalization, word for word with t. Letter-numerals are spelled out in v.
# Each unit: (t, v, tr, l, i, n, flags). Names (NAMES) are marked automatically below.
import re as _re

EMEND = [
    (4, "ותועלתו", "ותולעתו"),
]

U = [
# 1
("כי כל המחזיק בספר הזה וישים עצמו טהור, ולא יטמא את בשרו, ואל אשה לא יגע בנדת טומאתה, ועל נפש מת לא יבא, ובכל ערל לא יטמא,",
 "כִּי כָּל הַמַּחֲזִיק בַּסֵּפֶר הַזֶּה וְיָשִׂים עַצְמוֹ טָהוֹר וְלֹא יְטַמֵּא אֶת בְּשָׂרוֹ וְאֶל אִשָּׁה לֹא יִגַּע בְּנִדַּת טֻמְאָתָהּ וְעַל נֶפֶשׁ מֵת לֹא יָבֹא וּבְכָל עָרֵל לֹא יִטַּמֵּא",
 "Ki kol ha-machazik ba-sefer ha-ze ve-yasim atsmo tahor, ve-lo yetame et besaro, ve-el isha lo yiga be-nidat tum'ata, ve-al nefesh met lo yavo, u-ve-khol arel lo yitame,",
 "For everyone who holds this book and makes himself pure, and does not defile his flesh, and does not touch a woman in the menstruation of her impurity, and does not come near a dead person, and is not defiled by any uncircumcised one,",
 "For whoever keeps this book must make himself pure: he must not defile his body, must not touch a woman in her menstrual impurity, must not come near a corpse, and must not be defiled by anyone uncircumcised;",
 "The page continues the previous one. The rules are the Bible's purity laws: a menstruating woman (Lev 15:19–24), a corpse (Num 19:11–14, ועל כל נפשת מת לא יבא, said of the high priest in Lev 21:11). Being 'defiled by the uncircumcised' is not a biblical law; it reflects the book's sense of holiness set apart.",
 {"p": True}),
# 2
("וקדש את בשרו במים חיים, ויטהר עצמו להיות כאלהים, ולא יאכל דבר טמא, ולא יגע בכל טומאה, ויעשה בקדושתו ככל הכתוב בו, ואז תצליח:",
 "וְקִדַּשׁ אֶת בְּשָׂרוֹ בְּמַיִם חַיִּים וְיִטַּהֵר עַצְמוֹ לִהְיוֹת כֵּאלֹהִים וְלֹא יֹאכַל דָּבָר טָמֵא וְלֹא יִגַּע בְּכָל טֻמְאָה וְיַעֲשֶׂה בִּקְדֻשָּׁתוֹ כְּכָל הַכָּתוּב בּוֹ וְאָז תַּצְלִיחַ",
 "ve-kidash et besaro be-mayim chayim, ve-yitaher atsmo lihyot ke-Elohim, ve-lo yokhal davar tame, ve-lo yiga be-khol tum'a, ve-ya'ase bi-kdushato ke-khol ha-katuv bo, ve-az tatsli'ach.",
 "and he sanctifies his flesh in living water and purifies himself to be like God, and does not eat an unclean thing, and does not touch any impurity, and does in its holiness according to all that is written in it; and then you will succeed.",
 "he must sanctify his body in running water and purify himself to be like God, eat nothing unclean, touch nothing impure, and do everything written in the book in holiness. Then you will succeed.",
 "להיות כאלהים, 'to be like God' (or 'like the divine beings'), echoes Gen 3:5, as in part 0. ואז תצליח, 'and then you will succeed', is Josh 1:8, כִּי־אָז תַּצְלִיחַ אֶת־דְּרָכֶךָ; the sudden 'you' addresses the reader. The colon is the print's.",
 {}),
# 3
("וכל המזיד באותיות השם הקדוש, ולא יקדש את עצמו, ולא יטהר את בשרו, ויגע בו בלי טוהר, וינהג בו בקלות ראש, ולא ישמרהו כדרכו, ויזיד בו לחללו,",
 "וְכָל הַמֵּזִיד בְּאוֹתִיּוֹת הַשֵּׁם הַקָּדוֹשׁ וְלֹא יְקַדֵּשׁ אֶת עַצְמוֹ וְלֹא יְטַהֵר אֶת בְּשָׂרוֹ וְיִגַּע בּוֹ בְּלִי טֹהַר וְיִנְהַג בּוֹ בְּקַלּוּת רֹאשׁ וְלֹא יִשְׁמְרֵהוּ כְּדַרְכּוֹ וְיָזִיד בּוֹ לְחַלְּלוֹ",
 "Ve-khol ha-mezid be-otiyot ha-shem ha-kadosh, ve-lo yekadesh et atsmo, ve-lo yetaher et besaro, ve-yiga bo bli tohar, ve-yinhag bo be-kalut rosh, ve-lo yishmerehu ke-darko, ve-yazid bo lechalelo,",
 "And everyone who acts-presumptuously with the letters of the holy name, and does not sanctify himself, and does not purify his flesh, and touches it without purity, and treats it with lightness of head, and does not keep it according to its way, and acts-presumptuously with it to profane it,",
 "But whoever treats the letters of the holy name with presumption, who does not sanctify himself or purify his body, who touches the book without purity, treats it with levity, does not keep it as it should be kept, and wilfully profanes it,",
 "הזיד, 'to act presumptuously, wilfully', is the word for a deliberate sin (Exod 21:14, Deut 18:20, of the prophet who speaks presumptuously in God's name).",
 {"p": True}),
# 4
("יענש ויאבד מן העולם, וינחל חלקו לחרפ׳, ויהיה לדראון עולם, ותולעתו לא תמות ואשו לא תכבה, ומאת כל ינידוהו, ומאור אל החשך יהדפוהו.",
 "יֵעָנֵשׁ וְיֹאבַד מִן הָעוֹלָם וְיִנְחַל חֶלְקוֹ לַחֲרָפוֹת וְיִהְיֶה לְדִרְאוֹן עוֹלָם וְתוֹלַעְתּוֹ לֹא תָמוּת וְאִשּׁוֹ לֹא תִכְבֶּה וּמֵאֵת כֹּל יְנִידוּהוּ וּמֵאוֹר אֶל הַחֹשֶׁךְ יֶהְדָּפוּהוּ",
 "ye'anesh ve-yovad min ha-olam, ve-yinchal chelko la-charafot, ve-yihye le-dir'on olam, ve-tola'to lo tamut ve-isho lo tikhbe, u-me-et kol yeniduhu, u-me-or el ha-choshekh yehdafuhu.",
 "will be punished and will perish from the world, and will inherit his portion to reproaches, and will be an everlasting abhorrence; and his worm will not die and his fire will not be quenched; and from everyone they will drive him away, and from light to the darkness they will thrust him.",
 "will be punished and perish from the world. His portion will be disgrace, he will be an everlasting horror, his worm will not die and his fire will not be quenched; he will be driven away from everyone, and thrust out of the light into darkness.",
 "The curses are biblical. Dan 12:2, לַחֲרָפוֹת לְדִרְאוֹן עוֹלָם, 'to reproaches, to everlasting abhorrence'; Isa 66:24, the last verse of Isaiah, כִּי תוֹלַעְתָּם לֹא תָמוּת וְאִשָּׁם לֹא תִכְבֶּה; Job 18:18, יֶהְדְּפֻהוּ מֵאוֹר אֶל־חֹשֶׁךְ וּמִתֵּבֵל יְנִדֻּהוּ, 'they thrust him from light into darkness and chase him out of the world'. The print has ותועלתו, a misprint for ותולעתו, 'and his worm', corrected here. לחרפ׳ is abbreviated in the print (לחרפות). ומאת כל, 'and from everyone', may be a misreading of Job's ומתבל, 'and from the world'; it is kept as printed.",
 {}),
# 5
("כי אם הולך אחרי יראת יוצרו ונוהג בו בטהרה ובקדושה, זוכה לכל דבריו ויצליח בכל מעשיו, וינתן לחן ולחסד ולרחמים בעיני כל רואיו, וכל אויביו יראו ממנו ומפניו, כי שם הקדוש יקרא.",
 "כִּי אִם הוֹלֵךְ אַחֲרֵי יִרְאַת יוֹצְרוֹ וְנוֹהֵג בּוֹ בְּטָהֳרָה וּבִקְדֻשָּׁה זוֹכֶה לְכָל דְּבָרָיו וְיַצְלִיחַ בְּכָל מַעֲשָׂיו וְיִנָּתֵן לְחֵן וּלְחֶסֶד וּלְרַחֲמִים בְּעֵינֵי כָּל רוֹאָיו וְכָל אוֹיְבָיו יִרְאוּ מִמֶּנּוּ וּמִפָּנָיו כִּי שֵׁם הַקָּדוֹשׁ יִקָּרֵא",
 "Ki im holekh acharei yir'at yotsro ve-noheg bo be-tahara u-vi-kdusha, zokhe le-khol dvarav ve-yatsli'ach be-khol ma'asav, ve-yinaten le-chen u-le-chesed u-le-rachamim be-einei kol ro'av, ve-khol oyvav yir'u mimenu u-mi-panav, ki shem ha-kadosh yikare.",
 "But if [he] walks after the fear of his Maker and conducts [himself] with it in purity and in holiness, [he] merits all his words and will prosper in all his deeds, and will be given to grace and to kindness and to mercy in the eyes of all who see him, and all his enemies will fear him and his face, for the holy name will be called.",
 "But if he follows the fear of his Maker and uses the book in purity and holiness, he will gain all he asks and prosper in all he does; he will find grace, kindness and mercy in the eyes of all who see him, and all his enemies will fear him and shrink before him, for the holy name is called upon him.",
 "Deut 28:10: וְרָאוּ כָּל־עַמֵּי הָאָרֶץ כִּי שֵׁם ה׳ נִקְרָא עָלֶיךָ וְיָרְאוּ מִמֶּךָּ, 'all the peoples of the earth shall see that the name of the Lord is called upon you, and they shall fear you'; the text here leaves out 'upon him'. וינתן לחן ולחסד ולרחמים is the language of the Grace after Meals (לחן ולחסד ולרחמים) and of Esther 2:17. יוצרו, 'his Maker'.",
 {}),
# 6
("מי חכם ויבן אלה נבון וידעם כי ישרים דרכי ה׳ ופושעים יכשלו בם:",
 "מִי חָכָם וְיָבֵן אֵלֶּה נָבוֹן וְיֵדָעֵם כִּי יְשָׁרִים דַּרְכֵי אֲדֹנָי וְפוֹשְׁעִים יִכָּשְׁלוּ בָם",
 "Mi chakham ve-yaven ele navon ve-yeda'em ki yesharim darkhei Adonay u-foshim yikashlu vam.",
 "Who [is] wise and will understand these, discerning and will know them? For upright [are] the ways of the Lord, and transgressors will stumble in them.",
 "Whoever is wise, let him understand these things; whoever is discerning, let him know them: for the ways of the Lord are right, and the righteous walk in them, but transgressors stumble in them.",
 "Hos 14:10, the last verse of Hosea, quoted in full except for one clause: וְצַדִּקִים יֵלְכוּ בָם, 'and the righteous walk in them', which is missing here (the idiomatic translation restores it). The colon is the print's.",
 {}),
# 7
("לאצלחה, לתקון ברכה, לאוריא, לחושבנא, לאשתערא בכולם, מן קושטא הוא הדין ספרא.",
 "לְאַצְלָחָה לְתִקּוּן בְּרָכָה לְאוֹרַיָּא לְחֻשְׁבְּנָא לְאִשְׁתַּעֲרָא בְּכֻלְּהוֹן מִן קֻשְׁטָא הוּא הָדֵין סִפְרָא",
 "Le-atslacha, le-tikun brakha, le-oraya, le-chushbena, le-ishta'ara be-khulhon, min kushta hu hadein sifra.",
 "For success, for [the] establishing of blessing, for teaching, for reckoning, for measuring in all of them: from truth is this book.",
 "For success, for securing blessing, for learning, for calculation, for measuring all things: this book is of truth.",
 "The text now switches to Aramaic, the language of the Zohar and of much Jewish magic. אצלחה, 'success', and חושבנא, 'reckoning', are Aramaic nouns; לאוריא may be 'for the Torah, for teaching' (אוריתא) or 'for light'; לאשתערא, 'to be measured, estimated', from שער. קושטא, 'truth'. The editor vocalizes בכולם as Aramaic בכלהון; the print's form is Hebrew.",
 {"p": True}),
# 8
("בהצנע עביד, וכל מה דתעביד עם מסקא דשמשא ועם מציאותיה בכל ירח, חמשה יומין ברישא וחמשה יומין באמצעיתה, ותצליח בכל עובדך:",
 "בְּהַצְנֵעַ עֲבִיד וְכָל מָה דְּתַעֲבִיד עִם מַסְּקָא דְּשִׁמְשָׁא וְעִם מְצִיאוּתֵיהּ בְּכָל יְרַח חַמְשָׁה יוֹמִין בְּרֵישָׁא וְחַמְשָׁה יוֹמִין בְּאֶמְצָעִיתֵהּ וְתַצְלַח בְּכָל עוֹבָדָךְ",
 "Be-hatsne'a avid, ve-khol ma de-ta'avid im maska de-shimsha ve-im metsi'uteh be-khol yerach, chamsha yomin be-reisha ve-chamsha yomin be-emtsa'iteh, ve-tatslach be-khol ovadakh.",
 "In privacy do [it]; and all that you do, with the rising of the sun and with its [being found?] in every month, five days at the head and five days in its middle, and you will succeed in all your work.",
 "Use it in private. Whatever you do, do it at sunrise and while the sun is up(?), on five days at the start of each month and five days in its middle, and you will succeed in all your work.",
 "מסקא דשמשא, 'the going up of the sun', sunrise. ועם מציאותיה is obscure: literally 'and with its being found', perhaps 'while it is present (in the sky)'; the translation guesses. Resh and dalet look alike in this type; דשמשא, 'of the sun', is the only sense. ירח here is 'month' (Aramaic). The five days at the head and middle of the month are the days of the waxing moon.",
 {}),
# 9
("ארום ספרא הדין רברבא ותושבחתא, ואחוי ה׳ אלהים לבעיוהי די כל דעביד יתיה וינטר יתיה, היך דכתיב ביה, יחיה ויצליח בכל עובדוהי:",
 "אֲרוּם סִפְרָא הָדֵין רַבְרְבָא וְתֻשְׁבַּחְתָּא וְאַחֲוִי אֲדֹנָי אֱלֹהִים לְבָעוֹהִי דִּי כָל דְּעָבֵיד יָתֵיהּ וְיִנְטַר יָתֵיהּ הֵיךְ דִּכְתִיב בֵּיהּ יְחִיֶה וְיַצְלַח בְּכָל עוֹבָדוֹהִי",
 "Arum sifra hadein ravreva ve-tushbachta, ve-achavi Adonay Elohim le-va'ohi di khol de-aveid yateh ve-yintar yateh, heikh di-khtiv beh, yechiye ve-yatslach be-khol ovadohi.",
 "For this book [is] greatness and praise; and the Lord God showed to his seekers that everyone who does it and keeps it, as is written in it, will live and prosper in all his works.",
 "For this book is great and glorious, and the Lord God has shown those who seek Him that whoever acts by it and keeps it as it is written will live and prosper in all his works.",
 "ארום, 'for, because', is the Aramaic of the Targum. רברבא ותושבחתא, 'greatness and praise', the language of the Kaddish (ויתהדר ויתעלה ויתהלל ... תשבחתא). לבעיוהי is unclear: read as 'to those who seek him' (from בעא, 'to seek'). יחיה, 'he will live', echoes Lev 18:5, אֲשֶׁר יַעֲשֶׂה אֹתָם הָאָדָם וָחַי בָּהֶם. The colon is the print's.",
 {"p": True}),
# 10
("הדין ספרא הדין הוא כדין יעביד כל מאן דבעי למיעבד: יימר שמא דסיהרא ושמא דשמשא, יומין ה׳ בסיהרא, וה׳ באמצעיתא, וה׳ בסופא:",
 "הָדֵין סִפְרָא הָדֵין הוּא כְּדֵין יַעֲבֵיד כָּל מָאן דְּבָעֵי לְמֶעְבַּד יֵימַר שְׁמָא דְּסִיהֲרָא וּשְׁמָא דְּשִׁמְשָׁא יוֹמִין חַמְשָׁה בְּסִיהֲרָא וְחַמְשָׁה בְּאֶמְצָעִיתָא וְחַמְשָׁה בְּסוֹפָא",
 "Hadein sifra hadein hu ke-dein ya'aveid kol man de-ba'ei lemebad: yeimar shma di-sihara u-shma de-shimsha, yomin chamsha bi-sihara, ve-chamsha be-emtsa'ita, ve-chamsha be-sofa.",
 "This: this book, thus shall do everyone who wishes to do [it]: he shall say the name of the moon and the name of the sun, days five at the moon['s beginning], and five in the middle, and five at the end.",
 "This is how anyone who wishes to use this book must do it: he must say the name of the moon and the name of the sun on five days at the new moon, five in the middle of the month, and five at its end.",
 "Here ה׳ is not the divine name but the number five, written with the letter he (= 5); it is read חמשה. יימר, 'he shall say', could be misread ייסר, since mem and samekh look alike in this type. The names of the sun and the moon are given later in the book. The doubled הדין, 'this ... this', is as printed: the first is the large opening word of the paragraph. The colon is the print's.",
 {"p": True}),
# 11
("התקופה הראשונה שתיה השמש בטלה בשו״ר ובתאומים, ימים צ״א וג׳ שעות וא׳ מארבע ושליש לשעה:",
 "הַתְּקוּפָה הָרִאשׁוֹנָה שֶׁתִּהְיֶה הַשֶּׁמֶשׁ בְּטָלֶה בְּשׁוֹר וּבִתְאוֹמִים יָמִים תִּשְׁעִים־וְאֶחָד וְשָׁלֹשׁ שָׁעוֹת וְאֶחָד מֵאַרְבַּע וּשְׁלִישׁ לְשָׁעָה",
 "Ha-tkufa ha-rishona she-tihye ha-shemesh be-tale be-Shor u-vi-Te'omim, yamim tish'im ve-echad ve-shalosh sha'ot ve-echad me-arba u-shlish le-sha'a.",
 "The first season, that the sun is in Aries, in Taurus and in Gemini: days ninety-one and three hours and one of four and a third of an hour.",
 "The first season, when the sun is in Aries, Taurus and Gemini: ninety-one days, three hours, and a quarter and a third of an hour.",
 "A table of the four seasons (תקופות) of the solar year, each three signs of the zodiac long. The numbers are written in letters: צ״א = 91, ג׳ = 3, א׳ = 1. A season of the 365¼-day year is 91 days 7½ hours (the rabbinic 'season of Samuel'); the hours given here do not agree with that or with each other, and the print may be corrupt. שתיה is read as שתהיה, 'that (the sun) is'. The signs are marked with gershayim, as names. The colon is the print's.",
 {"p": True}),
# 12
("התקופה השנייה סרטן ארי״ה בתול״ה, ימים תשעים ואחד ושש שעות ואחד מארבע לשלש שעות:",
 "הַתְּקוּפָה הַשְּׁנִיָּה סַרְטָן אַרְיֵה בְּתוּלָה יָמִים תִּשְׁעִים וְאֶחָד וְשֵׁשׁ שָׁעוֹת וְאֶחָד מֵאַרְבַּע לְשָׁלֹשׁ שָׁעוֹת",
 "Ha-tkufa ha-shniya Sartan Arye Betula, yamim tish'im ve-echad ve-shesh sha'ot ve-echad me-arba le-shalosh sha'ot.",
 "The second season: Cancer, Leo, Virgo: days ninety and one, and six hours, and one of four to three hours.",
 "The second season, Cancer, Leo and Virgo: ninety-one days, six hours, and a quarter of three hours.",
 "סרטן, 'crab', Cancer; אריה, 'lion', Leo; בתולה, 'virgin', Virgo. The colon is the print's.",
 {}),
# 13
("התקופה הרביעית גד״י ודל״י ודגי״ם, ימים תשעים ואחד מן האחד וארבע לשלש שעות:",
 "הַתְּקוּפָה הָרְבִיעִית גְּדִי וּדְלִי וְדָגִים יָמִים תִּשְׁעִים וְאֶחָד מִן הָאֶחָד וְאַרְבַּע לְשָׁלֹשׁ שָׁעוֹת",
 "Ha-tkufa ha-revi'it Gdi u-Dli ve-Dagim, yamim tish'im ve-echad min ha-echad ve-arba le-shalosh sha'ot.",
 "The fourth season: Capricorn and Aquarius and Pisces: days ninety and one, from the one, and four to three hours.",
 "The fourth season, Capricorn, Aquarius and Pisces: ninety-one days, and [a fraction] of three hours.",
 "גדי, 'kid', Capricorn; דלי, 'bucket', Aquarius; דגים, 'fish', Pisces. The third season (Libra, Scorpio, Sagittarius) is missing from the print, and the fraction at the end, מן האחד וארבע לשלש שעות, does not make sense as it stands; the translation leaves it vague. The colon is the print's.",
 {}),
# 14
("אם בקשת להטמין ממון בארץ, או כי תעשה במים, קח מים ותשפוך על הארץ, דבר שם הארץ בכל תקופה ותקופה, והארץ ישתה מידך, ואתה תעשה ותצליח:",
 "אִם בִּקַּשְׁתָּ לְהַטְמִין מָמוֹן בָּאָרֶץ אוֹ כִּי תַעֲשֶׂה בַּמַּיִם קַח מַיִם וְתִשְׁפֹּךְ עַל הָאָרֶץ דַּבֵּר שֵׁם הָאָרֶץ בְּכָל תְּקוּפָה וּתְקוּפָה וְהָאָרֶץ יִשְׁתֶּה מִיָּדְךָ וְאַתָּה תַּעֲשֶׂה וְתַצְלִיחַ",
 "Im bikashta lehatmin mamon ba-arets, o ki ta'ase ba-mayim, kach mayim ve-tishpokh al ha-arets, daber shem ha-arets be-khol tkufa u-tkufa, ve-ha-arets yishte mi-yadkha, ve-ata ta'ase ve-tatsli'ach.",
 "If you have sought to hide money in the earth, or when you do [something] with water: take water and pour [it] on the earth, speak [the] name of the earth in every season and season, and the earth will drink from your hand, and you will do and succeed.",
 "If you want to bury money in the ground, or to work something with water, take water and pour it on the ground, and say the name of the earth that belongs to the season; the earth will drink from your hand, and you will act and succeed.",
 "A small rite: the earth has a different name in each season, given later in the book, and pouring water while saying it makes the earth 'drink from your hand', that is, accept and guard what is buried. ואתה תעשה ותצליח is 1 Sam 26:25, גַּם עָשֹׂה תַעֲשֶׂה וְגַם יָכֹל תּוּכָל. The colon is the print's; the rest of the page lists the angels and names of each season, and begins the next part.",
 {"p": True}),
]

NAMES = {"ה׳", "אלהים", "כאלהים"}
for _k, _u in enumerate(U):
    _w = [x for x in _re.findall(r"[א-ת׳״]+", _u[0]) if x in NAMES]
    if _k == 9: _w = []  # in unit 10 ה׳ is the number five
    if _w:
        _f = dict(_u[6]); _f["nmw"] = sorted(set(_w)); U[_k] = _u[:6] + (_f,)
