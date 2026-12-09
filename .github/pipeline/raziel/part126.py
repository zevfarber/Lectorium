# Sefer Raziel ha-Malakh, Amsterdam 1701: fol. 18a, from "מעלה חמשית היא" (line 3 of scan p. 35) to
# "וז׳ אלפים חבלי׳ א״ץ" (line 8 of scan p. 35). The fifth, sixth and seventh spheres: Mars, Jupiter and Saturn,
# with their heights in cords.
# Raziel-127 begins at "נמצא ממעון לבנה עד מעון שבתי" (line 8 of scan p. 35).
# t = the print, letter for letter (unpointed), with editor's punctuation; corrections listed in EMEND (none).
# v = the editor's vocalization, word for word with t. Numbers in v as number words.
# Each unit: (t, v, tr, l, i, n, flags).

EMEND = []

U = [
# 1
("מעלה חמשית היא מעלה מאדים, ובה רץ וסובב הרקיע, גבוהה ממעון חמה ל׳ חבלי׳ בחבל השמי׳,",
 "מַעֲלָה חֲמִשִּׁית הִיא מַעֲלַת מַאְדִּים וּבָהּ רָץ וְסוֹבֵב הָרָקִיעַ גְּבוֹהָה מִמְּעוֹן חַמָּה שְׁלֹשִׁים חֲבָלִים בְּחֶבֶל הַשָּׁמַיִם",
 "Ma'ala chamishit hi ma'alat Ma'dim, u-vah rats ve-sovev ha-rakia, gevoha mi-me'on Chamma shloshim chavalim be-chevel ha-shamayim,",
 "The fifth step is the step of Mars, and in it he runs and goes round the firmament; high above the dwelling of the Sun thirty cords by the cord of heaven;",
 "The fifth level is Mars's, in which it runs round the firmament. It stands thirty cords of heaven above the Sun's dwelling,",
 "ל׳ = 30. השמי׳ is shortened for השמים.",
 {"p": True, "nmw": ["מאדים", "חמה"]}),
# 2
("כל חבל ישנו ק״יט חבלי׳ בחבל הארץ, נמצא כלם ג׳ אלפי׳ ותק״ע חבלים:",
 "כָּל חֶבֶל יֶשְׁנוֹ מֵאָה־וְתִשְׁעָה־עָשָׂר חֲבָלִים בְּחֶבֶל הָאָרֶץ נִמְצָא כֻּלָּם שְׁלֹשֶׁת אֲלָפִים וַחֲמֵשׁ־מֵאוֹת־וְשִׁבְעִים חֲבָלִים",
 "kol chevel yeshno me'a-ve-tish'a-asar chavalim be-chevel ha-arets, nimtsa kullam shloshet alafim va-chamesh-me'ot-ve-shiv'im chavalim.",
 "every cord has in it a hundred and nineteen cords by the cord of the earth; it is found (that) all of them (are) three thousand and five hundred and seventy cords.",
 "each worth a hundred and nineteen cords of earth: three thousand five hundred and seventy in all.",
 "ק״יט = 119 and תק״ע = 570. The sum checks: 30 × 119 = 3,570.",
 {}),
# 3
("מעלה ששית היא מעון צדק, גבוהה המעון מאדים תר״יב חבלי׳ בחבל השמי׳, כל חבל ישנו ק״יב חבלים בחבל הארץ, נמצא כלם ששה רבוא ח׳ אלף ותק״מר:",
 "מַעֲלָה שִׁשִּׁית הִיא מְעוֹן צֶדֶק גְּבוֹהָה מִמְּעוֹן מַאְדִּים שֵׁשׁ־מֵאוֹת־וּשְׁנֵים־עָשָׂר חֲבָלִים בְּחֶבֶל הַשָּׁמַיִם כָּל חֶבֶל יֶשְׁנוֹ מֵאָה־וּשְׁנֵים־עָשָׂר חֲבָלִים בְּחֶבֶל הָאָרֶץ נִמְצָא כֻּלָּם שִׁשָּׁה רִבּוֹא שְׁמוֹנַת אֲלָפִים וַחֲמֵשׁ־מֵאוֹת־אַרְבָּעִים־וְאַרְבָּעָה",
 "Ma'ala shishit hi me'on Tsedek, gevoha mi-me'on Ma'dim shesh-me'ot-u-shnem-asar chavalim be-chevel ha-shamayim, kol chevel yeshno me'a-u-shnem-asar chavalim be-chevel ha-arets, nimtsa kullam shisha ribbo shemonat alafim va-chamesh-me'ot-arba'im-ve-arba'a.",
 "The sixth step is the dwelling of Jupiter, high above the dwelling of Mars six hundred and twelve cords by the cord of heaven; every cord has in it a hundred and twelve cords by the cord of the earth; it is found (that) all of them (are) six myriads, eight thousand and five hundred and forty-four.",
 "The sixth level is Jupiter's dwelling, six hundred and twelve cords of heaven above Mars's, each worth a hundred and twelve cords of earth: sixty-eight thousand five hundred and forty-four in all.",
 "המעון is read ממעון, 'above the dwelling of'. תר״יב = 612 and ק״יב = 112. ותק״מר is read ותקמ״ד, 544 (ר and ד look alike in this type), and then the sum checks: 612 × 112 = 68,544.",
 {"p": True, "nmw": ["צדק", "מאדים"]}),
# 4
("מעלה שביעי׳ היא עליונה, וכה שבתי וסובב הרקיע לשלשי׳ שנה, גבוה ממעון צדק תש״ן חבל בחבל השמים,",
 "מַעֲלָה שְׁבִיעִית הִיא עֶלְיוֹנָה וּבָהּ שַׁבְּתַאי וְסוֹבֵב הָרָקִיעַ לִשְׁלֹשִׁים שָׁנָה גָּבוֹהַּ מִמְּעוֹן צֶדֶק שְׁבַע־מֵאוֹת־וַחֲמִשִּׁים חֶבֶל בְּחֶבֶל הַשָּׁמַיִם",
 "Ma'ala shevi'it hi elyona, u-vah Shabbetai ve-sovev ha-rakia li-shloshim shana, gavoah mi-me'on Tsedek shva-me'ot-va-chamishim chevel be-chevel ha-shamayim,",
 "The seventh step is the highest, and in it (is) Saturn, and he goes round the firmament in thirty years; high above the dwelling of Jupiter seven hundred and fifty cords by the cord of heaven;",
 "The seventh level is the highest. In it is Saturn, which goes round the firmament in thirty years. It stands seven hundred and fifty cords of heaven above Jupiter's dwelling,",
 "וכה is read ובה, 'and in it'. תש״ן = 750. שביעי׳ and לשלשי׳ are shortened words.",
 {"p": True, "nmw": ["שבתי", "צדק"]}),
# 5
("כל חבל ישנו קנ״ו חבל בחבל הארץ, נמצא כלם י״א רבוא וז׳ אלפים חבלי׳ א״ץ:",
 "כָּל חֶבֶל יֶשְׁנוֹ מֵאָה־חֲמִשִּׁים־וְשִׁשָּׁה חֶבֶל בְּחֶבֶל הָאָרֶץ נִמְצָא כֻּלָּם אַחַד־עָשָׂר רִבּוֹא וְשִׁבְעַת אֲלָפִים חַבְלֵי אֶרֶץ",
 "kol chevel yeshno me'a-chamishim-ve-shisha chevel be-chevel ha-arets, nimtsa kullam achad-asar ribbo ve-shiv'at alafim chavlei arets.",
 "every cord has in it a hundred and fifty-six cords by the cord of the earth; it is found (that) all of them (are) eleven myriads and seven thousand cords of earth.",
 "each worth a hundred and fifty-six cords of earth: a hundred and seventeen thousand cords of earth in all.",
 "The sum checks: 750 × 156 = 117,000. א״ץ is shortened for ארץ, 'earth'.",
 {}),
]
