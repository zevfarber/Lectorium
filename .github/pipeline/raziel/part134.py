# Sefer Raziel ha-Malakh, Amsterdam 1701: fol. 18a, from the side-heading "yod" (line 36 of scan p. 35) to
# the day and night mnemonics (line 41 of scan p. 35): the world made with ten sayings, the seven planets,
# and the hosts of the twelve signs counted down to the stars.
# Raziel-135 begins at "ולמשול שבעה מערכות" (line 41 of scan p. 35).
# t = the print, letter for letter (unpointed), with editor's punctuation; corrections listed in EMEND (none).
# v = the editor's vocalization, word for word with t.
# Each unit: (t, v, tr, l, i, n, flags).

EMEND = []

U = [
# 1
("יו״ד. ברא עולמו בי׳ מאמרות כנגר י׳ רברות, וברא חמה ולבנה כנגר ב׳ לוחות וכו׳.",
 "יוֹד בָּרָא עוֹלָמוֹ בַּעֲשָׂרָה מַאֲמָרוֹת כְּנֶגֶד עֲשָׂרָה דִּבְּרוֹת וּבָרָא חַמָּה וּלְבָנָה כְּנֶגֶד שְׁנֵי לוּחוֹת וְכוּלֵּי",
 "Yod. Bara olamo ba-asara ma'amarot keneged asara dibberot u-vara chamma u-levana keneged shenei luchot vekhulei.",
 "Yod (ten). He created His world with ten sayings, corresponding to ten commandments, and He created the sun and the moon corresponding to two tablets, etc.",
 "Ten: God made His world with ten sayings, matching the Ten Commandments, and He made the sun and the moon to match the two tablets of the covenant, and so on.",
 "יו״ד, the letter yod, whose number is ten, stands in large type in the margin as the heading of the paragraph. The ten sayings are the 'And God said' of Genesis 1 (Mishnah Avot 5:1). The print has כנגר and רברות; we read כנגד and דברות, since ר and ד look alike in this type.",
 {"p": True}),
# 2
("ברא ז׳ כוכבי׳ כנגד התורה מוזקקות שבעתים, וברא כוכבים הרבה ומשמשין עם המזלות.",
 "בָּרָא שִׁבְעָה כּוֹכָבִים כְּנֶגֶד הַתּוֹרָה מְזֻקָּקוֹת שִׁבְעָתַיִם וּבָרָא כּוֹכָבִים הַרְבֵּה וּמְשַׁמְּשִׁין עִם הַמַּזָּלוֹת",
 "Bara shiv'a kokhavim keneged ha-Tora mezukkakot shiv'atayim u-vara kokhavim harbe u-meshammeshin im ha-mazzalot.",
 "He created seven planets corresponding to the Torah, refined sevenfold, and He created many stars, and they serve with the signs.",
 "He made the seven planets to match the Torah, whose words are 'refined seven times', and He made a great many stars, which serve alongside the signs of the zodiac.",
 "'Refined sevenfold' echoes Psalm 12:7, 'the words of the Lord are pure words... refined seven times'; here it is the Torah's words, matched by the seven planets. The print spells the word מוזקקות.",
 {}),
# 3
("י״ב מזלות ברא הקב״ה בעולם, וכל מזל ומזל ברא לו חיל שהן ט״ו חילות, וכל חיל וחיל לו ל׳ חילות שאינון ריהטון, שהם רבוא ותת׳ ריהטון.",
 "שְׁנֵים-עָשָׂר מַזָּלוֹת בָּרָא הַקָּדוֹשׁ-בָּרוּךְ-הוּא בָּעוֹלָם וְכָל מַזָּל וּמַזָּל בָּרָא לוֹ חַיִל שֶׁהֵן חֲמִשָּׁה-עָשָׂר חֲיָלוֹת וְכָל חַיִל וָחַיִל לוֹ שְׁלֹשִׁים חֲיָלוֹת שֶׁאִינוּן רִיהֲטוֹן שֶׁהֵם רִבּוֹא וּשְׁמוֹנֶה-מֵאוֹת רִיהֲטוֹן",
 "Shenem-asar mazzalot bara ha-Kadosh-barukh-hu ba-olam ve-khol mazzal u-mazzal bara lo chayil she-hen chamisha-asar chayalot ve-khol chayil va-chayil lo sheloshim chayalot she-inun rihaton she-hem ribbo u-shemone-me'ot rihaton.",
 "Twelve signs the Holy One, blessed be He, created in the world, and every sign and sign, He created for it a host, which are fifteen hosts, and every host and host has thirty hosts, which are rihaton, which are ten thousand and eight hundred rihaton.",
 "The Holy One, blessed be He, created twelve signs in the world, and for each sign He created a host, fifteen hosts in all; each host has thirty companies, called rihaton, ten thousand eight hundred rihaton in all.",
 "The whole count reworks the Talmud (Berakhot 32b), where God tells Israel of twelve signs, each with thirty hosts, and each rank in turn with thirty of the next, down to the stars; the ranks there carry Greek and Latin army words (legion, castra). The numbers here only check if each sign has thirty hosts (12 × 30 = 360, and 360 × 30 = 10,800, the printed רבוא ותת׳); the printed fifteen does not check and is kept as printed. ריהטון is the Talmud's רהטון, 'runners', a troop of couriers.",
 {"p": True}),
# 4
("ריהטון ל׳ לג״ין, שהם ל״ב רבוא וד׳ אלפי׳; ככל לגיון ל׳ לסטרא, שהם תתקע״ב רבואות; וכל גסטרא ל׳ שרקון, שהם ט׳ אלף רבוא וק״ס רבוא.",
 "רִיהֲטוֹן שְׁלֹשִׁים לִגְיוֹן שֶׁהֵם שְׁלֹשִׁים-וּשְׁנַיִם רִבּוֹא וְאַרְבָּעָה אֲלָפִים וְכָל לִגְיוֹן שְׁלֹשִׁים גַּסְטְרָא שֶׁהֵם תְּשַׁע-מֵאוֹת-שִׁבְעִים-וּשְׁנַיִם רִבּוֹאוֹת וְכָל גַּסְטְרָא שְׁלֹשִׁים שַׁרְקוֹן שֶׁהֵם תִּשְׁעָה אֶלֶף רִבּוֹא וּמֵאָה-וְשִׁשִּׁים רִבּוֹא",
 "Rihaton sheloshim ligyon she-hem sheloshim-u-shenayim ribbo ve-arba'a alafim ve-khol ligyon sheloshim gastera she-hem tesha-me'ot-shiv'im-u-shenayim ribbo'ot ve-khol gastera sheloshim sharkon she-hem tish'a elef ribbo u-me'a-ve-shishim ribbo.",
 "A rihaton, thirty legions, which are thirty-two ten-thousands and four thousand; and every legion, thirty gastera, which are nine hundred seventy-two ten-thousands; and every gastera, thirty sharkon, which are nine thousand ten-thousands and one hundred sixty ten-thousands.",
 "Each rihaton has thirty legions, three hundred twenty-four thousand in all; each legion has thirty camps, nine million seven hundred twenty thousand; and each camp has thirty sharkon, ninety-one million six hundred thousand by the printed figure.",
 "The first two totals check: 10,800 × 30 = 324,000 (thirty-two ten-thousands and four thousand) and 324,000 × 30 = 9,720,000 (972 ten-thousands). The third does not: 9,720,000 × 30 = 291,600,000, that is twenty-nine thousand one hundred sixty ten-thousands, so the printed ט׳ אלף (nine thousand) is probably missing a כ (twenty); kept as printed. The print spells legion לג״ין the first time, and writes ככל ('like every') and לסטרא where the sense needs וכל ('and every') and גסטרא, the word it uses in the next clause; we read those. גסטרא is the Latin castra, 'camp', as in the Talmud. שרקון is not the Talmud's word (it has קרטון, 'cohort'); we cannot say where this form comes from.",
 {}),
# 5
("ולכל שרקון שס״ה רבוא ככבים במניין ימות החמה, שהן אלף רבוא רבבות ותתקצ״ו רבו רבבות. מה רבו מעשיך!",
 "וּלְכָל שַׁרְקוֹן שְׁלֹשׁ-מֵאוֹת-שִׁשִּׁים-וְחָמֵשׁ רִבּוֹא כּוֹכָבִים בְּמִנְיַן יְמוֹת הַחַמָּה שֶׁהֵן אֶלֶף רִבּוֹא רְבָבוֹת וּתְשַׁע-מֵאוֹת-תִּשְׁעִים-וְשִׁשָּׁה רִבּוֹ רְבָבוֹת מָה רַבּוּ מַעֲשֶׂיךָ",
 "U-lekhol sharkon shelosh-me'ot-shishim-ve-chamesh ribbo kokhavim be-minyan yemot ha-chamma she-hen elef ribbo revavot u-tesha-me'ot-tish'im-ve-shisha ribbo revavot. Ma rabbu ma'asekha!",
 "And to every sharkon three hundred sixty-five ten-thousands of stars, by the number of the days of the sun, which are a thousand ten-thousand myriads and nine hundred ninety-six ten-thousand myriads. How many are Your works!",
 "And each sharkon has three million six hundred fifty thousand stars, one ten-thousand for each day of the solar year; in all, a thousand ten-thousand myriads and nine hundred ninety-six ten-thousand myriads. How many are Your works!",
 "The closing words are Psalm 104:24. The grand total does not check: by the figures above it would be 291,600,000 × 3,650,000 = 1,064,340,000,000,000 stars (with the printed nine thousand, 334,340,000,000,000), and we cannot make the printed 'thousand ten-thousand myriads and 996 ten-thousand myriads' match either; kept as printed. רבו before רבבות is the short Aramaic form of רבוא.",
 {}),
# 6
("ולמשול ביום ובלילה: שבעה כוכבים מושלי׳ ביום; כש׳צנ״ש חל״ם בלילות, חל״ם כצנ״ש בימים.",
 "וְלִמְשֹׁל בַּיּוֹם וּבַלַּיְלָה שִׁבְעָה כּוֹכָבִים מוֹשְׁלִים בַּיּוֹם כַּף-צָדִי-נוּן-שִׁין חֵית-לָמֶד-מֵם בַּלֵּילוֹת חֵית-לָמֶד-מֵם כַּף-צָדִי-נוּן-שִׁין בַּיָּמִים",
 "Ve-limshol ba-yom u-va-layla shiv'a kokhavim moshelim ba-yom kaf-tsadi-nun-shin chet-lamed-mem ba-leilot chet-lamed-mem kaf-tsadi-nun-shin ba-yamim.",
 "'And to rule by day and by night': seven planets rule by day; K-Ts-N-Sh Ch-L-M in the nights, Ch-L-M K-Ts-N-Sh in the days.",
 "'And to rule over the day and over the night' (Genesis 1:18): seven planets rule; in the nights in the order K-Ts-N-Sh Ch-L-M, and in the days in the order Ch-L-M K-Ts-N-Sh.",
 "The letters are the planets' initials: ח the Sun (חמה), ל the Moon (לבנה), מ Mars (מאדים), כ Mercury (כוכב), צ Jupiter (צדק), נ Venus (נוגה), ש Saturn (שבתאי). חל״ם כצנ״ש gives the planet of the first hour of each day from Sunday to the Sabbath, and כצנ״ש חל״ם the planet of the first hour of each night, from Saturday night on; both follow from the order of the hours in part 122. The print has an extra ש in the first mnemonic (כש׳צנ״ש), which we read as כצנ״ש.",
 {}),
]
