# Sefer Raziel ha-Malakh, Amsterdam 1701: fol. 17b, from "מכאן אמרו רבותינו ז״ל" (scan p. 34) to
# "ז׳ מלאכי׳ לז׳ שעות" (three lines on). The sages studied the courses of sun, moon and signs; a second list
# of the planets' angels, with Saturn's thirty-year course set where its angel's name should be.
# Raziel-123 begins at "שבת״י משמש עם כל מזל ומזל" (same line).
# t = the print, letter for letter (unpointed), with editor's punctuation; corrections listed in EMEND (none).
# v = the editor's vocalization, word for word with t. Numbers in v as number words.
# Each unit: (t, v, tr, l, i, n, flags).

EMEND = []

U = [
# 1
("מכאן אמרו רבותינו ז״ל: מנהג החמה וחק הלבנה ויערן המזלו׳ וחשבון חקיפות ומרות הימים וחשבון השעות ומחלקותם, תרו הראשונים וחקרו, כי עז בינתם.",
 "מִכָּאן אָמְרוּ רַבּוֹתֵינוּ זִכְרוֹנָם־לִבְרָכָה מִנְהַג הַחַמָּה וְחֹק הַלְּבָנָה וְעִדַּן הַמַּזָּלוֹת וְחֶשְׁבּוֹן תְּקוּפוֹת וּמִדּוֹת הַיָּמִים וְחֶשְׁבּוֹן הַשָּׁעוֹת וּמַחְלְקוֹתָם תָּרוּ הָרִאשׁוֹנִים וְחָקְרוּ כִּי עַז בִּינָתָם",
 "Mi-kan ameru rabbotenu zikhronam-livrakha: minhag ha-chamma ve-chok ha-levana ve-iddan ha-mazzalot ve-cheshbon tekufot u-middot ha-yamim ve-cheshbon ha-sha'ot u-machlekotam, taru ha-rishonim ve-chakeru, ki az binatam.",
 "From here our rabbis, of blessed memory, said: the conduct of the sun, and the law of the moon, and the season (?) of the signs, and the reckoning of the seasons and the measures of the days, and the reckoning of the hours and their divisions, the first ones explored and searched out, for their understanding was strong.",
 "So our sages, of blessed memory, said: the course of the sun, the law of the moon, the times of the signs, the reckoning of the seasons and the length of the days, the reckoning of the hours and their divisions: all these the ancients explored and searched out, for their understanding was great.",
 "ז״ל is shortened for זכרונם לברכה, 'of blessed memory'. We cannot read ויערן with confidence; it is read here as ועידן, 'and the time of'. חקיפות is read תקופות, 'seasons', and ומרות is read ומדות, 'measures' (ח and ת, ר and ד look alike in this type). המזלו׳ is shortened for המזלות.",
 {"p": True}),
# 2
("חמ״ה מיכ״אל, כוכ״ב ברקי״אל, וס״א חסרי״אל, לבנ״ה גברי״אל, שבת״י —",
 "חַמָּה מִיכָאֵל כּוֹכָב בָּרְקִיאֵל וְסֵפֶר־אַחֵר חַסְדִּיאֵל לְבָנָה גַּבְרִיאֵל שַׁבְּתַאי",
 "Chamma Mikha'el, Kokhav Barki'el, ve-sefer-acher Chasdi'el, Levana Gavri'el, Shabbetai —",
 "The Sun: Michael; the Star: Barkiel, and another book (has) Chasdiel; the Moon: Gabriel; Saturn —",
 "The Sun [?]: Michael. The Star: Barkiel (another book has Chasdiel). The Moon: Gabriel. Saturn:",
 "A second list of the planets' angels, set apart by raised dots in the print. It does not match the list in part 115: the Sun is named twice (here Michael, below Raphael). In the common lists Raphael is the Sun's angel and Michael Mercury's, so חמ״ה here may stand for כוכב חמה, Mercury. ס״א is shortened for ספר אחר, 'another book', a variant reading. חסרי״אל is read חסדיאל (ר and ד look alike in this type). Saturn's angel is not named.",
 {"p": True, "nmw": ["חמ״ה", "מיכ״אל", "כוכ״ב", "ברקי״אל", "חסרי״אל", "לבנ״ה", "גברי״אל", "שבת״י"]}),
# 3
("שבת״י משמש כל המזלות בשלשים שנה.",
 "שַׁבְּתַאי מְשַׁמֵּשׁ כָּל הַמַּזָּלוֹת בִּשְׁלֹשִׁים שָׁנָה",
 "Shabbetai meshammesh kol ha-mazzalot bi-shloshim shana.",
 "Saturn serves all the signs in thirty years.",
 "Saturn passes through all the signs in thirty years.",
 "This sentence stands where Saturn's angel should be named; Saturn's orbit of about thirty years is given again in the next part.",
 {"nmw": ["שבת״י"]}),
# 4
("צד״ק צדקי״אל, מאד״ים סמא״ל, חמ״ה רפא״ל, נוג״ה ענא״ל: ז׳ מלאכי׳ לז׳ שעות.",
 "צֶדֶק צַדְקִיאֵל מַאְדִּים סַמָּאֵל חַמָּה רְפָאֵל נֹגַהּ עֲנָאֵל שִׁבְעָה מַלְאָכִים לְשֶׁבַע שָׁעוֹת",
 "Tsedek Tsadki'el, Ma'dim Samma'el, Chamma Refa'el, Nogah Ana'el: shiv'a mal'akhim le-sheva sha'ot.",
 "Jupiter: Tsadkiel; Mars: Samael; the Sun: Raphael; Venus: Anael: seven angels for seven hours.",
 "Jupiter: Tsadkiel. Mars: Samael. The Sun: Raphael. Venus: Anael. Seven angels for the seven hours.",
 "Each hour of the day was ruled in turn by one of the seven planets and its angel. Samael, Mars's angel, is elsewhere the angel of death. ז׳ = 7; מלאכי׳ is shortened for מלאכים.",
 {"nmw": ["צד״ק", "צדקי״אל", "מאד״ים", "סמא״ל", "חמ״ה", "רפא״ל", "נוג״ה", "ענא״ל"]}),
]
