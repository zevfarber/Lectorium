# Sefer Raziel ha-Malakh, Amsterdam 1701: fol. 17b, from the side-heading "סדר שבעה הככבים" (scan p. 34,
# lower part) to "חמשה רבוא ששה אלפים תתל״ג" (five lines on). The order of the planets' spheres according to
# the gentile sages, with the heights of the Moon's and Mercury's spheres in "cords".
# Raziel-125 begins at "מעלה שלישית היא" (last line of scan p. 34).
# t = the print, letter for letter (unpointed), with editor's punctuation; corrections listed in EMEND (none).
# v = the editor's vocalization, word for word with t. Numbers in v as number words.
# Each unit: (t, v, tr, l, i, n, flags).

EMEND = []

U = [
# 1
("סדר שבעה הככבים",
 "סֵדֶר שִׁבְעָה הַכֹּכָבִים",
 "Seder shiv'a ha-kokhavim",
 "The order of the seven stars",
 "The order of the seven planets",
 "A heading in large type, printed in the margin beside the first two lines.",
 {"p": True}),
# 2
("כך הם חכמי הגוים אומרי׳: הרקיע ה׳ חלק לז׳ מעלות, זו למעלה מזו, והן ז׳ מעונות של ז׳ כוכבים האלה.",
 "כָּךְ הֵם חַכְמֵי הַגּוֹיִם אוֹמְרִים הָרָקִיעַ אֲדֹנָי חִלֵּק לְשֶׁבַע מַעֲלוֹת זוֹ לְמַעְלָה מִזּוֹ וְהֵן שֶׁבַע מְעוֹנוֹת שֶׁל שִׁבְעָה כּוֹכָבִים הָאֵלֶּה",
 "Kakh hem chakhmei ha-goyim omerim: ha-rakia Adonay chillek le-sheva ma'alot, zo lema'la mi-zo, ve-hen sheva me'onot shel shiv'a kokhavim ha-elle.",
 "Thus they, the sages of the nations, say: the firmament the LORD divided into seven steps, one above the other, and they are the seven dwellings of these seven stars.",
 "This is what the sages of the nations say: the LORD divided the firmament into seven levels, one above another, and these are the seven dwellings of the seven planets.",
 "The 'sages of the nations' are the Greek and Arab astronomers, whose nested planetary spheres follow. ה׳ is read Adonay. ז׳ = 7.",
 {"p": True}),
# 3
("וזה סדורן: מעלה התחתונה הסמוכה לארץ היא מעונה של לבנה.",
 "וְזֶה סִדּוּרָן מַעֲלָה הַתַּחְתּוֹנָה הַסְּמוּכָה לָאָרֶץ הִיא מְעוֹנָהּ שֶׁל לְבָנָה",
 "Ve-ze sidduran: ma'ala ha-tachtona ha-semukha la-arets hi me'onah shel levana.",
 "And this is their order: the lowest step, near to the earth, is the dwelling of the Moon.",
 "Their order is this: the lowest level, nearest the earth, is the Moon's dwelling.",
 None,
 {}),
# 4
("וזה הלבנה כוכבת, הרקיע גבוה מן הארץ תש״ל חבלים בחבל השמים,",
 "וְזֶה הַלְּבָנָה כּוֹכֶבֶת הָרָקִיעַ גָּבוֹהַּ מִן הָאָרֶץ שְׁבַע־מֵאוֹת־וּשְׁלֹשִׁים חֲבָלִים בְּחֶבֶל הַשָּׁמַיִם",
 "Ve-ze ha-levana kokhevet, ha-rakia gavoah min ha-arets shva-me'ot-u-shloshim chavalim be-chevel ha-shamayim,",
 "And this (is) the Moon, a star (?); the firmament (is) high from the earth seven hundred and thirty cords by the cord of heaven;",
 "This is the Moon's sphere: it stands seven hundred and thirty cords above the earth, measured by the cord of heaven,",
 "We cannot read וזה הלבנה כוכבת with confidence; כוכבת may be 'a star' or a misprint. תש״ל = 730. A חבל, 'cord', is a measuring line; the book uses a large 'cord of heaven' worth many 'cords of earth'.",
 {}),
# 5
("כל חבל יש לו קנ״ו חבלים בחבל ארץ, נמצאו כולן י״א רבוא ג׳ אלפים ותת״ף בחבל הארץ:",
 "כָּל חֶבֶל יֵשׁ לוֹ מֵאָה־חֲמִשִּׁים־וְשִׁשָּׁה חֲבָלִים בְּחֶבֶל אֶרֶץ נִמְצְאוּ כֻּלָּן אַחַד־עָשָׂר רִבּוֹא שְׁלֹשֶׁת אֲלָפִים וּשְׁמוֹנֶה־מֵאוֹת־וּשְׁמוֹנִים בְּחֶבֶל הָאָרֶץ",
 "kol chevel yesh lo me'a-chamishim-ve-shisha chavalim be-chevel arets, nimtse'u kullan achad-asar ribbo shloshet alafim u-shmone-me'ot-u-shmonim be-chevel ha-arets.",
 "every cord has a hundred and fifty-six cords by the cord of earth; all of them are found (to be) eleven myriads, three thousand and eight hundred and eighty by the cord of the earth.",
 "and each such cord is a hundred and fifty-six cords of earth, so the whole comes to a hundred and thirteen thousand eight hundred and eighty cords of earth.",
 "קנ״ו = 156; a רבוא is ten thousand, so 11 רבוא 3 אלפים ותת״ף = 113,880. The sum checks: 730 × 156 = 113,880.",
 {}),
# 6
("המעלה השנייה היא מעלה של כוכב, גבוה שנ״ג חבלים בחבל השמים, כל חבל ישנו קס״א חבל בחבל הארץ, נמצא כולן חמשה רבוא ששה אלפים תתל״ג:",
 "הַמַּעֲלָה הַשְּׁנִיָּה הִיא מַעֲלָה שֶׁל כּוֹכָב גָּבוֹהַּ שְׁלֹשׁ־מֵאוֹת־חֲמִשִּׁים־וּשְׁלֹשָׁה חֲבָלִים בְּחֶבֶל הַשָּׁמַיִם כָּל חֶבֶל יֶשְׁנוֹ מֵאָה־שִׁשִּׁים־וְאֶחָד חֶבֶל בְּחֶבֶל הָאָרֶץ נִמְצָא כֻּלָּן חֲמִשָּׁה רִבּוֹא שִׁשָּׁה אֲלָפִים שְׁמוֹנֶה־מֵאוֹת־שְׁלֹשִׁים־וּשְׁלֹשָׁה",
 "Ha-ma'ala ha-sheniyya hi ma'ala shel kokhav, gavoah shelosh-me'ot-chamishim-u-shlosha chavalim be-chevel ha-shamayim, kol chevel yeshno me'a-shishim-ve-echad chevel be-chevel ha-arets, nimtsa kullan chamisha ribbo shisha alafim shmone-me'ot-shloshim-u-shlosha.",
 "The second step is the step of the Star (Mercury), high three hundred and fifty-three cords by the cord of heaven; every cord has in it a hundred and sixty-one cords by the cord of the earth; all of them are found (to be) five myriads, six thousand, eight hundred and thirty-three.",
 "The second level belongs to Mercury. It is three hundred and fifty-three cords of heaven high, each worth a hundred and sixty-one cords of earth: fifty-six thousand eight hundred and thirty-three in all.",
 "שנ״ג = 353, קס״א = 161, תתל״ג = 833. The sum checks: 353 × 161 = 56,833. Mercury's sphere is given a smaller height than the Moon's; the figures are kept as printed.",
 {}),
]
