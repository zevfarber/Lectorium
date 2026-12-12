# Sefer Raziel ha-Malakh, Amsterdam 1701, last line of fol. 5a and fol. 5b (scan pp. 9-10): the seven heavens
# (מעונות) with their planets and angels and the planets' names in each season; then the twelve signs and
# the twelve months, each with a name for every season.
# t = the print, letter for letter (unpointed), with editor's punctuation; corrections listed in EMEND.
# v is built word for word from t below: ordinary words from WORDS (the editor's vocalization), and the
# magical names, whose vowels the print does not give, from a fixed rule (NAME_V): a vowel letter is read as
# o/u or i, otherwise a-vowels are supplied. That is a convention, not a reconstruction; the notes say so.
# Each unit: (t, v, tr, l, i, n, flags).
import re as _re

EMEND = []

# ordinary words: t token -> (vocalized, transliteration)
WORDS = {
    "במעון": ("בַּמָּעוֹן", "ba-ma'on"), "השביעי": ("הַשְּׁבִיעִי", "ha-shvi'i"), "הששי": ("הַשִּׁשִּׁי", "ha-shishi"),
    "החמשית": ("הַחֲמִישִׁית", "ha-chamishit"), "הרביעית": ("הָרְבִיעִית", "ha-revi'it"), "השלישית": ("הַשְּׁלִישִׁית", "ha-shlishit"),
    "השני": ("הַשֵּׁנִי", "ha-sheni"), "הראשון": ("הָרִאשׁוֹן", "ha-rishon"), "משרת": ("מְשָׁרֵת", "meshret"),
    "משרתו": ("מְשָׁרְתוֹ", "meshorto"), "בו": ("בּוֹ", "bo"), "ומלאכו": ("וּמַלְאָכוֹ", "u-mal'akho"), "מלאכו": ("מַלְאָכוֹ", "mal'akho"),
    "שבתי": ("שַׁבְּתַאי", "Shabtai"), "שבתאי": ("שַׁבְּתַאי", "Shabtai"), "צדק": ("צֶדֶק", "Tsedek"), "מארים": ("מַאְדִּים", "Ma'adim"),
    "חמה": ("חַמָּה", "Chama"), "חמ׳ה": ("חַמָּה", "Chama"), "כוכ׳ב": ("כּוֹכַב", "Kokhav"), "כוכב": ("כּוֹכַב", "Kokhav"),
    "נו׳גה": ("נֹגַהּ", "Noga"), "תוגה": ("נֹגַהּ", "Noga"), "לבנה": ("לְבָנָה", "Levana"),
    "מיכאל": ("מִיכָאֵל", "Mikhael"), "גברי׳אל": ("גַּבְרִיאֵל", "Gavriel"), "צדקי׳אל": ("צַדְקִיאֵל", "Tsadkiel"),
    "עני׳אל": ("עֲנִיאֵל", "Aniel"), "חסדי׳אל": ("חַסְדִּיאֵל", "Chasdiel"), "ברקי׳אל": ("בַּרְקִיאֵל", "Barkiel"),
    "אפרוד׳יטי": ("אַפְרוֹדִיטִי", "Afroditi"), "הרמ׳ים": ("הֶרְמִים", "Hermim"),
    "בתקופה": ("בִּתְקוּפָה", "bi-tkufa"), "בתקופ׳": ("בִּתְקוּפָה", "bi-tkufa"), "תקופה": ("תְּקוּפָה", "tkufa"),
    "ראשונה": ("רִאשׁוֹנָה", "rishona"), "הראשונה": ("הָרִאשׁוֹנָה", "ha-rishona"), "רביעית": ("רְבִיעִית", "revi'it"),
    "אחת": ("אַחַת", "achat"), "אחד": ("אַחַת", "achat"), "אחה": ("אַחַת", "achat"), "נקרא": ("נִקְרָא", "nikra"),
    "בשנייה": ("בַּשְּׁנִיָּה", "ba-shniya"), "שנייה": ("שְׁנִיָּה", "shniya"), "בשנית": ("בַּשֵּׁנִית", "ba-shenit"),
    "שנית": ("שֵׁנִית", "shenit"), "השנית": ("הַשֵּׁנִית", "ha-shenit"), "בשלישית": ("בַּשְּׁלִישִׁית", "ba-shlishit"),
    "שלישית": ("שְׁלִישִׁית", "shlishit"), "שלישי׳": ("שְׁלִישִׁית", "shlishit"), "ברביעית": ("בָּרְבִיעִית", "ba-revi'it"),
    "ב׳": ("שְׁנִיָּה", "shniya"), "ג׳": ("שְׁלִישִׁית", "shlishit"), "ד׳": ("רְבִיעִית", "revi'it"),
    "ואלה": ("וְאֵלֶּה", "ve-ele"), "אלה": ("אֵלֶּה", "ele"), "שמות": ("שְׁמוֹת", "shemot"), "שם": ("שֵׁם", "shem"),
    "שנים": ("שְׁנֵים", "shneim"), "עשר": ("עָשָׂר", "asar"), "מזלות": ("מַזָּלוֹת", "mazalot"), "המזלות": ("הַמַּזָּלוֹת", "ha-mazalot"),
    "הסולות": ("הַמַּזָּלוֹת", "ha-mazalot"), "המשרתים": ("הַמְשָׁרְתִים", "ha-meshartim"), "משרתים": ("מְשָׁרְתִים", "meshartim"),
    "בארבע": ("בְּאַרְבַּע", "be-arba"), "תקופות": ("תְּקוּפוֹת", "tkufot"), "השנה": ("הַשָּׁנָה", "ha-shana"),
    "ושמות": ("וּשְׁמוֹת", "u-shemot"), "להם": ("לָהֶם", "lahem"), "בכל": ("בְּכָל", "be-khol"), "ותקופה": ("וּתְקוּפָה", "u-tkufa"),
    "חדשי": ("חָדְשֵׁי", "chodshei"), "כנגד": ("כְּנֶגֶד", "keneged"), "שלש": ("שָׁלֹשׁ", "shalosh"), "שלשה": ("שְׁלֹשָׁה", "shlosha"),
    "התקופה": ("הַתְּקוּפָה", "ha-tkufa"), "התקופית": ("הַתְּקוּפוֹת", "ha-tkufot"), "השנייה": ("הַשְּׁנִיָּה", "ha-shniya"),
    "השני׳": ("הַשְּׁנִיָּה", "ha-shniya"), "נ״א": ("נֻסָּח־אַחֵר", "nusach acher"),
    "טל׳ה": ("טָלֶה", "Tale"), "טלה": ("טָלֶה", "Tale"), "שור": ("שׁוֹר", "Shor"), "תאומים": ("תְּאוֹמִים", "Te'omim"),
    "סרטן": ("סַרְטָן", "Sartan"), "סרט׳ן": ("סַרְטָן", "Sartan"), "ארי״ה": ("אַרְיֵה", "Arye"), "ארי׳ה": ("אַרְיֵה", "Arye"),
    "בתולה": ("בְּתוּלָה", "Betula"), "בתול׳ה": ("בְּתוּלָה", "Betula"), "מאזנים": ("מֹאזְנַיִם", "Moznayim"),
    "עקרב": ("עַקְרָב", "Akrav"), "קשת": ("קֶשֶׁת", "Keshet"), "גד׳י": ("גְּדִי", "Gdi"), "גדי": ("גְּדִי", "Gdi"),
    "דל׳י": ("דְּלִי", "Dli"), "דלי": ("דְּלִי", "Dli"), "דגי״ם": ("דָּגִים", "Dagim"), "דג׳ים": ("דָּגִים", "Dagim"), "דגים": ("דָּגִים", "Dagim"),
    "ניסן": ("נִיסָן", "Nisan"), "אייר": ("אִיָּר", "Iyar"), "אוור": ("אִיָּר", "Iyar"), "סיון": ("סִיוָן", "Sivan"),
    "תמוז": ("תַּמּוּז", "Tamuz"), "אב": ("אָב", "Av"), "אלול": ("אֱלוּל", "Elul"), "תשרי": ("תִּשְׁרֵי", "Tishrei"),
    "מרחשון": ("מַרְחֶשְׁוָן", "Marcheshvan"), "כסליו": ("כִּסְלֵו", "Kislev"), "טבת": ("טֵבֵת", "Tevet"), "שבט": ("שְׁבָט", "Shvat"),
    "אדר": ("אֲדָר", "Adar"), "בהמות": ("בְּהֵמוֹת", "Behemot"),
}

_C = {"א": ("א", ""), "ב": ("בּ", "b"), "ג": ("ג", "g"), "ד": ("ד", "d"), "ה": ("ה", "h"), "ז": ("ז", "z"), "ח": ("ח", "ch"),
      "ט": ("ט", "t"), "כ": ("כּ", "k"), "ל": ("ל", "l"), "מ": ("מ", "m"), "נ": ("נ", "n"), "ס": ("ס", "s"), "ע": ("ע", ""),
      "פ": ("פּ", "p"), "צ": ("צ", "ts"), "ק": ("ק", "k"), "ר": ("ר", "r"), "ש": ("שׁ", "sh"), "ת": ("ת", "t"),
      "ך": ("ךְ", "kh"), "ם": ("ם", "m"), "ן": ("ן", "n"), "ף": ("ף", "f"), "ץ": ("ץ", "ts"), "ו": ("ו", "v"), "י": ("י", "y")}
_SOFT = {"ב": ("ב", "v"), "כ": ("כ", "kh"), "פ": ("פ", "f")}
PATAH, HIRIQ, HOLAM, TSERE = "ַ", "ִ", "ֹ", "ֵ"


def NAME_V(tok):
    """Vowels for a magical name by rule: ו after a consonant = o, י after a consonant = i, else a.
    Returns (vocalized, transliteration)."""
    w = _re.sub(r"[׳״]", "", tok)
    v, tr = "", ""
    i = 0
    while i < len(w):
        c = w[i]
        nxt = w[i + 1] if i + 1 < len(w) else ""
        first = i == 0
        if c in "ו" and not first and w[i - 1] != "ו":
            v += "וֹ"; tr += "o"; i += 1; continue
        if c == "י" and not first and w[i - 1] not in "וי" and (nxt == "" or nxt not in "וי"):
            i += 1; continue  # handled with the consonant before it
        g, t = _C[c] if (first or c not in _SOFT) else _SOFT[c]
        if c == "ו" and first:
            g, t = "ו", "v"
        last = nxt == ""
        if last:
            if c == "ה" and i > 0:
                v = v + ""  # silent final he after a vowel
                v += "ה"; tr += ""
            else:
                v += g; tr += t
        elif nxt == "י" and i + 2 <= len(w) and (i + 2 == len(w) or w[i + 2] not in "וי"):
            if i + 2 == len(w):
                v += g + HIRIQ + "י"; tr += t + "i"
            else:
                v += g + HIRIQ + "י"; tr += t + "i"
        elif nxt == "י":  # yod then a vowel letter: the yod is a consonant (Paniyom)
            v += g + HIRIQ; tr += t + "i"
        elif nxt == "ו" and i + 2 <= len(w):
            v += g; tr += t
        elif w[i + 1:] in ("אל",):
            v += g + TSERE if c == "י" else g + PATAH
            tr += t + ("e" if c == "י" else "a")
        else:
            v += g + PATAH; tr += t + "a"
        i += 1
    # endings: -אל -> el
    v = v.replace("אַל", "אֵל") if v.endswith("אַל") else v
    if tr.endswith("al") and w.endswith("אל"):
        tr = tr[:-2] + "el"
    if w.endswith("ה") and len(w) > 1 and v.endswith("ה"):
        # final he: give the letter before it qamats
        v = v[:-1]
        v = _re.sub(r"[ְ-ֻ]$", "", v) + "ָ" + "ה"
        tr = tr + "a" if not tr.endswith("a") else tr
    return v, tr.capitalize()


def _tok(x):
    return WORDS[x] if x in WORDS else NAME_V(x)


def build(t):
    toks = _re.findall(r"[א-ת׳״]+", t)
    vv = [_tok(x)[0] for x in toks]
    tw = [_tok(x)[1] for x in toks]
    # transliteration with t's punctuation
    out, pos = [], 0
    ms = list(_re.finditer(r"[א-ת׳״]+", t))
    for j, m in enumerate(ms):
        end = ms[j + 1].start() if j + 1 < len(ms) else len(t)
        p = _re.sub(r"[^,.;:]", "", t[m.end():end])[:1]
        out.append(tw[j] + p)
    names = [x for x in toks if x not in WORDS] + [x for x in toks if x in NAMEY]
    return " ".join(vv), " ".join(out)[0].upper() + " ".join(out)[1:], sorted(set(names))


NAMEY = {"מיכאל", "גברי׳אל", "צדקי׳אל", "עני׳אל", "חסדי׳אל", "ברקי׳אל", "אפרוד׳יטי", "הרמ׳ים", "בהמות"}

CAP = " as printed (Amsterdam 1701): the names are read from worn type, so check them here"
FIG = {
    1: [{"f": "heaven7.png", "w": 1200, "h": 47, "cap": "The line at the foot of fol. 5a" + CAP}],
    2: [{"f": "p10h.png", "w": 1200, "h": 408, "cap": "The seven heavens" + CAP}],
    9: [{"f": "p10s1.png", "w": 1200, "h": 265, "cap": "These lines" + CAP}],
    15: [{"f": "p10s2.png", "w": 1200, "h": 324, "cap": "These lines" + CAP}],
    25: [{"f": "p10s3.png", "w": 1200, "h": 354, "cap": "These lines" + CAP}],
}

S = [
# (t, l, i, n, p)
("במעון השביעי משרת בו שבתי ומלאכו מיכאל:",
 "In the seventh dwelling serves in it Saturn, and its angel Michael.",
 "In the seventh heaven Saturn serves, and its angel is Michael.",
 "The seven heavens (here מעון, 'dwelling', the name of one of the seven heavens in the Talmud, Hagigah 12b, used for all of them), each with one of the seven planets of the previous part and an angel, counted down from the seventh, Saturn, to the first, the Moon. Then each planet's name in each season. The names are read from worn type, and their vowels here follow a fixed rule (a vowel letter read as o or i, a elsewhere): they are not a reconstruction.", True),
("בתקופה ראשונה נקרא שבתאי קודט׳ום, בשנייה פשיט׳ום, בשלישית קרמלוס, ברביעית פנפופ׳וס:",
 "In the first season Saturn is called Kodatom; in the second, Pashitom; in the third, Karmalos; in the fourth, Panafopos.",
 "In the first season Saturn is called Kodatom, in the second Pashitom, in the third Karmalos, in the fourth Panafopos.",
 "This page marks many names with a single raised stroke (׳) inside the word, kept here as printed. Some of the planet names are Greek in Hebrew letters: see Venus and Mercury below. The colon is the print's.", True),
("במעון הששי משרת בו צדק ומלאכו ברקי׳אל, בתקופה רביעית נקרא עין א׳ור, בשנייה פניב׳ור, בשלישית זא׳וס, ברביעית קניני׳אל:",
 "In the sixth dwelling serves in it Jupiter, and its angel Barkiel; in the fourth season it is called Ein Or; in the second, Paniv'or; in the third, Za'os; in the fourth, Kaniniel.",
 "In the sixth heaven Jupiter serves, and its angel is Barkiel. In the first season it is called Ein Or, in the second Paniv'or, in the third Za'os, in the fourth Kaniniel.",
 "בתקופה רביעית, 'in the fourth season', is printed where 'the first' is expected, since the fourth comes again at the end; the idiomatic version reads 'first'. Za'os may be Greek Zeus, the planet's god (Jupiter). The colon is the print's.", True),
("במעון החמשית משרת בו מארים, ומלאכו גברי׳אל, בתקופה הראשונה נקרא אדו׳ם, בשנייה דר״ום, בשלישית בר״ון, ברביעית פוט׳ום:",
 "In the fifth dwelling serves in it Mars, and its angel Gabriel; in the first season it is called Adom; in the second, Darom; in the third, Baron; in the fourth, Potom.",
 "In the fifth heaven Mars serves, and its angel is Gabriel. In the first season it is called Adom, in the second Darom, in the third Baron, in the fourth Potom.",
 "מארים is printed so, for מאדים, Mars ('the red one'); its first season name, אדום, is 'red'. Gabriel, the angel of strength and judgment, fits the planet of war. The colon is the print's.", True),
("במעון הרביעית משרתו חמה ומלאכו דורני׳אל, בתקופה ראשונה נקרא חמ׳ה קיזלוס, בשנייה הרו׳טס, בשלישית תרפו׳רים, ברביעית מנפ״אל פני׳ום:",
 "In the fourth dwelling its servant [is] the Sun, and its angel Durniel; in the first season it is called Chama Kizalos; in the second, Harotas; in the third, Tarporim; in the fourth, Manpael Paniyom.",
 "In the fourth heaven the Sun serves, and its angel is Durniel. In the first season it is called Chama Kizalos, in the second Harotas, in the third Tarporim, in the fourth Manpael Paniyom.",
 "חמה, 'the hot one', is the sun, here counted among the planets in the middle of the seven. The colon is the print's.", True),
("במעון השלישית משרת כוכ׳ב נו׳גה ומלאכו חסדי׳אל, בתקופה אחד נקרא כוכב תוגה ב׳ אפרוד׳יטי, בשלישית קלי״פו ויכפ״ט, ברביעית פוט׳ור:",
 "In the third dwelling serves the star Noga, and its angel Chasdiel; in season one it is called the star Noga; [in] two, Aphrodite; in the third, Kalipo Vikhpat; in the fourth, Potor.",
 "In the third heaven Venus serves, and its angel is Chasdiel. In the first season it is called Noga, in the second Aphrodite, in the third Kalipo Vikhpat, in the fourth Potor.",
 "כוכב נוגה, 'the bright star', is Venus; תוגה is printed so and read as נוגה. Its name in the second season, אפרודיטי, is Aphrodite, the Greek goddess whose planet it is. Chasdiel, 'God is my kindness'. The colon is the print's.", True),
("במעון השני משרת כוכ׳ב חמ׳ה ומלאכו צדקי׳אל, בתקופה אחד נקרא כוכב חמ׳ה הרמ׳ים, בשנית היטופי׳אל, בשלישית טלי״ם, ברביעית אנטול״ים:",
 "In the second dwelling serves the star Chama, and its angel Tsadkiel; in season one it is called the star Chama Hermim; in the second, Hitofiel; in the third, Talim; in the fourth, Antolim.",
 "In the second heaven Mercury serves, and its angel is Tsadkiel. In the first season it is called Hermim, in the second Hitofiel, in the third Talim, in the fourth Antolim.",
 "כוכב חמה, 'the sun's star', is Mercury, the planet closest to the sun. Its first name, הרמים, recalls Hermes, Mercury's Greek god, as Venus is Aphrodite above. Tsadkiel, 'God is my righteousness'. The colon is the print's.", True),
("במעון הראשון משרת לבנה, מלאכו עני׳אל, בתקופה אחד נקרא לבנה פלוגית, בשנית סריק׳ו, בשלישית נופי״לו, ברביעית היפר׳כי:",
 "In the first dwelling serves the Moon, its angel Aniel; in season one it is called the Moon Palogit; in the second, Sariko; in the third, Nopilo; in the fourth, Hiparki.",
 "In the first heaven the Moon serves, and its angel is Aniel. In the first season it is called Palogit, in the second Sariko, in the third Nopilo, in the fourth Hiparki.",
 "לבנה, 'the white one', is the moon, in the lowest heaven. The colon is the print's.", True),
("ואלה שמות שנים עשר מזלות המשרתים בארבע תקופות השנה: טל׳ה, שור, תאומים, סרטן, ארי״ה, בתולה, מאזנים, עקרב, קשת, גד׳י, דל׳י, דגי״ם:",
 "And these are the names of twelve signs that serve in the four seasons of the year: Aries, Taurus, Gemini, Cancer, Leo, Virgo, Libra, Scorpio, Sagittarius, Capricorn, Aquarius, Pisces.",
 "These are the names of the twelve signs that serve in the four seasons of the year: Aries, Taurus, Gemini, Cancer, Leo, Virgo, Libra, Scorpio, Sagittarius, Capricorn, Aquarius, Pisces.",
 "The twelve signs in Hebrew: lamb, ox, twins, crab, lion, virgin, scales, scorpion, bow, kid, bucket, fish. For each, and for each month, the book now gives a secret name for each of the four seasons. The colon is the print's.", True),
("בתקופה ראשונה משרתים אלה טלה שור תאומים, ושמות אלה להם בכל תקופה ותקופה:",
 "In the first season serve these: Aries, Taurus, Gemini; and these names [are] theirs in each and every season:",
 "In the first season Aries, Taurus and Gemini serve, and these are their names in each season:",
 "The colon is the print's.", True),
("בתקופה אחת שם טלה שעפ׳ון, בשנית בהמות, בשלישית בכמש״ב, נ״א בכמכשב, ברביעית קצי׳ן:",
 "In season one the name of Aries [is] Sha'pon; in the second, Behemot; in the third, Bakhmashav (another version: Bakhmakhshav); in the fourth, Katsin.",
 "Aries: in the first season Sha'pon, in the second Behemot, in the third Bakhmashav (or, in another version, Bakhmakhshav), in the fourth Katsin.",
 "בהמות, 'Behemoth', is the great beast of Job 40:15, a fitting name for the ram. נ״א, 'another version', gives a variant, as on fol. 4a. The colon is the print's.", True),
("בתקופה אחת שם שור דירתא׳ור, בשנית הניתב״ול, בשלישית סימג״דל, ברביעית מורפ׳כר:",
 "In season one the name of Taurus [is] Dirta'or; in the second, Hanitbol; in the third, Simagdal; in the fourth, Morpakhar.",
 "Taurus: in the first season Dirta'or, in the second Hanitbol, in the third Simagdal, in the fourth Morpakhar.",
 "The colon is the print's.", True),
("בתקופה אחת שם תאומים שגרון פלהד׳ין, בשלישית ולרכ׳ד׳י, ברביעית אכנס׳ב:",
 "In season one the name of Gemini [is] Shagron; Palahadin; in the third, Velarkadi; in the fourth, Akhnasav.",
 "Gemini: in the first season Shagron, [in the second] Palahadin, in the third Velarkadi, in the fourth Akhnasav.",
 "The word 'in the second' is missing; פלהד׳ין is probably the second season's name. The colon is the print's.", True),
("ואלה שמות חדשי השנה כנגד שלש המזלות ניסן אייר סיון: בתקופה אחת שם ניסן אכגס׳נך, שנית מסוכ׳נך, שלישית דרינגמ׳ון, רביעית שתגו׳סנו:",
 "And these are the names of the months of the year corresponding to the three signs, Nisan, Iyar, Sivan: in season one the name of Nisan [is] Akhgasnakh; second, Masokhnakh; third, Daringamon; fourth, Shatgosano.",
 "These are the names of the months that match the three signs: Nisan, Iyar and Sivan. Nisan: in the first season Akhgasnakh, in the second Masokhnakh, in the third Daringamon, in the fourth Shatgosano.",
 "The Hebrew months of spring, one for each sign of the first season: Nisan (Aries), Iyar (Taurus), Sivan (Gemini). The colon is the print's.", True),
("ואלה שמות התקופית בתקופה אחת שם אוור פסט׳ור, שנית קטב׳יל, שלישית מעג״ול, רביעית גוברתי׳על:",
 "And these are the names of the seasons: in season one the name of Iyar [is] Pastor; second, Katbil; third, Ma'agol; fourth, Gobarti'al.",
 "Iyar: in the first season Pastor, in the second Katbil, in the third Ma'agol, in the fourth Gobarti'al.",
 "The heading, ואלה שמות התקופית, 'and these are the names of the seasons', stands where the next month's list begins and does not fit; perhaps it was set by mistake. אוור is printed so and read as אייר, Iyar, the month after Nisan. The colon is the print's.", True),
("בתקופה אחת שם סיון סנד״ים, שנית צו׳ה צי׳ר, שלישית קסקסי׳אל, רביעית סנגרי׳אל:",
 "In season one the name of Sivan [is] Sandim; second, Tsoha Tsir; third, Kasaksiel; fourth, Sangariel.",
 "Sivan: in the first season Sandim, in the second Tsoha Tsir, in the third Kasaksiel, in the fourth Sangariel.",
 "The colon is the print's.", True),
("ואלה שמות שלשה הסולות המשרתים בתקופה השנייה סרט׳ן ארי׳ה בתול׳ה: בתקופה אחת שם סרטן קרוקר״רי, שנית קהל״רן, שלישית פרשתי׳אל, רביעית ממני׳אל:",
 "And these are the names of the three signs that serve in the second season, Cancer, Leo, Virgo: in season one the name of Cancer [is] Krokari; second, Kahalran; third, Parashtiel; fourth, Mamaniel.",
 "These are the names of the three signs of the second season, Cancer, Leo and Virgo. Cancer: in the first season Krokari, in the second Kahalran, in the third Parashtiel, in the fourth Mamaniel.",
 "הסולות is printed so, for המזלות, 'the signs' (mem and samekh again). The colon is the print's.", True),
("בתקופה אחת שם ארי׳ה בפו״פר, ב׳ לישב׳כר, ג׳ שה׳נן, ד׳ שהל׳כך:",
 "In season one the name of Leo [is] Bapopar; 2, Lishabkar; 3, Shahanan; 4, Shahalkhakh.",
 "Leo: in the first season Bapopar, in the second Lishabkar, in the third Shahanan, in the fourth Shahalkhakh.",
 "From here the seasons are often numbered with letter-numerals: ב׳ 2, ג׳ 3, ד׳ 4, said as 'second', 'third', 'fourth'. The colon is the print's.", True),
("בתקופה ב׳ שם בתולה סימוסי׳אל, ב׳ ככוד׳ה, ג׳ סיג׳ל, ד׳ טרמו׳תיה:",
 "In season 2 (?) the name of Virgo [is] Simosiel; 2, Kakhoda; 3, Sigal; 4, Taramotya.",
 "Virgo: in the first season Simosiel, in the second Kakhoda, in the third Sigal, in the fourth Taramotya.",
 "בתקופה ב׳, 'in season 2', is printed where 'season one' is expected. The colon is the print's.", True),
("ואלה שמות חדשי השנה התקופה השני׳ תמוז אב אלול: בתקופ׳ אחת שם תמוז זמיד׳א, שלישית עפירפ׳לה, רביעית מעועקב׳בו:",
 "And these are the names of the months of the year, the second season, Tammuz, Av, Elul: in season one the name of Tammuz [is] Zamida; third, Afirpala; fourth, Ma'o'akavbo.",
 "These are the names of the months of the second season, Tammuz, Av and Elul. Tammuz: in the first season Zamida, [the second is missing,] in the third Afirpala, in the fourth Ma'o'akavbo.",
 "The summer months. Tammuz has no name for the second season in the print. The colon is the print's.", True),
("בתקופה אחת שם אב כרורמ׳וט, שנית חת׳לדמי׳, שלישית קנורמ׳ע, רביעית ההמ׳כל:",
 "In season one the name of Av [is] Karoramot; second, Chataladmi; third, Kanorama; fourth, Hahamkal.",
 "Av: in the first season Karoramot, in the second Chataladmi, in the third Kanorama, in the fourth Hahamkal.",
 "The colon is the print's.", True),
("בתקופה אחת שם אלול פליטפ׳טר, שנית תסר׳גב, שלישית נפס׳ער קמו׳אל:",
 "In season one the name of Elul [is] Palitaptar; second, Tasragav; third, Nafsa'ar Kamoel.",
 "Elul: in the first season Palitaptar, in the second Tasragav, in the third Nafsa'ar Kamoel [the fourth is missing].",
 "The fourth season's name of Elul is missing in the print. The colon is the print's.", True),
("ואלה שמות שלשה מזלות המשרתים בתקופה השלישית מאזנים עקרב קשת: בתקופה אחת שם מאזנים ערינ׳ול, השנית מרמ׳ון, שלישי׳ קעברי׳, רביעית לקשמ׳לך:",
 "And these are the names of three signs that serve in the third season, Libra, Scorpio, Sagittarius: in season one the name of Libra [is] Arinol; the second, Maramon; third, Ka'bari; fourth, Lakashmalakh.",
 "These are the names of the three signs of the third season, Libra, Scorpio and Sagittarius. Libra: in the first season Arinol, in the second Maramon, in the third Ka'bari, in the fourth Lakashmalakh.",
 "The colon is the print's.", True),
("תקופה אחת שם עקרב תרפ׳יץ, שנית פצע׳ן, שלישית שמופ״תן, רביעית תוכס׳ר:",
 "Season one, the name of Scorpio [is] Tarpits; second, Patsa'n; third, Shamoftan; fourth, Tokhsar.",
 "Scorpio: in the first season Tarpits, in the second Patsa'n, in the third Shamoftan, in the fourth Tokhsar.",
 "Sagittarius has no list in the print; the months follow. The colon is the print's.", True),
("ואלה שמות שלשה חדשי התקופה השלישית תשרי מרחשון כסליו: בתקופה אחת שם תשרי דר״ך, שנית מזור״טר, שלישית נקחר׳א, ד׳ אספ׳רס:",
 "And these are the names of the three months of the third season, Tishrei, Marcheshvan, Kislev: in season one the name of Tishrei [is] Darakh; second, Mazortar; third, Nakachra; 4, Aspars.",
 "These are the names of the three months of the third season, Tishrei, Marcheshvan and Kislev. Tishrei: in the first season Darakh, in the second Mazortar, in the third Nakachra, in the fourth Aspars.",
 "The autumn months, beginning with Tishrei, the month of the New Year and the Day of Atonement. The colon is the print's.", True),
("בתקופה אחת שם מרחשון בק׳ש, שנית פלא׳רן, שלישית סהרנ׳אר, רביעית כבור:",
 "In season one the name of Marcheshvan [is] Bakash; second, Pala'ran; third, Saharna'ar; fourth, Kavor.",
 "Marcheshvan: in the first season Bakash, in the second Pala'ran, in the third Saharna'ar, in the fourth Kavor.",
 "The colon is the print's.", True),
("בתקופה אחת שם כסליו פלסט׳וס, ב׳ כת׳ר, ג׳ תנ״ך, ד׳ פונט׳וס לובנ׳וס:",
 "In season one the name of Kislev [is] Palastos; 2, Katar; 3, Tanakh; 4, Pontos Lovanos.",
 "Kislev: in the first season Palastos, in the second Katar, in the third Tanakh, in the fourth Pontos Lovanos.",
 "פונטוס may be Greek Pontos, 'the sea'. The colon is the print's.", True),
("ואלה שמות שלשה מזלות המשרתים בתקופה הרביעית גד׳י דל׳י דג׳ים: בתקופה אחת שם גדי אמ׳ני, שנית ביכ׳ר, שלישית דפר׳י, רביעית ממלי״אל:",
 "And these are the names of three signs that serve in the fourth season, Capricorn, Aquarius, Pisces: in season one the name of Capricorn [is] Amani; second, Bikhar; third, Dapari; fourth, Mamliel.",
 "These are the names of the three signs of the fourth season, Capricorn, Aquarius and Pisces. Capricorn: in the first season Amani, in the second Bikhar, in the third Dapari, in the fourth Mamliel.",
 "גד׳י is printed with a worn first letter and read so. The colon is the print's.", True),
("בתקופה אחת שם דלי מטע׳ם, ב׳ תבר״ין, ג׳ שתיקה, רביעית רני׳אל:",
 "In season one the name of Aquarius [is] Mata'am; 2, Tavrin; 3, Shtika; fourth, Raniel.",
 "Aquarius: in the first season Mata'am, in the second Tavrin, in the third Shtika, in the fourth Raniel.",
 "שתיקה looks like Hebrew 'silence'. The colon is the print's.", True),
("בתקופה אחת שם דגים קמיצ׳ון, שנייה קהרג״ן, שלישית צלצ׳ל, רביעית אמני׳אל:",
 "In season one the name of Pisces [is] Kamitson; second, Kaharagan; third, Tsaltsal; fourth, Amaniel.",
 "Pisces: in the first season Kamitson, in the second Kaharagan, in the third Tsaltsal, in the fourth Amaniel.",
 "The colon is the print's.", True),
("ואלה שמות שלשה חדשי התקופה הרביעית טבת שבט אדר: תקופה אחה שם טבת נאפני׳ץ, שנית סכברים, שלישית פנכר׳וס, רביעית בכרבע׳ל:",
 "And these are the names of the three months of the fourth season, Tevet, Shvat, Adar: season one, the name of Tevet [is] Na'afanits; second, Sakhbarim; third, Pankharos; fourth, Bakharba'al.",
 "These are the names of the three months of the fourth season, Tevet, Shvat and Adar. Tevet: in the first season Na'afanits, in the second Sakhbarim, in the third Pankharos, in the fourth Bakharba'al.",
 "The winter months. אחה is printed so, for אחת. The colon is the print's.", True),
("בתקופה אחת שם שבט פולכ״מון, שנית קרונג׳א, שלישית שלומ׳ית, רביעית יאור׳ה:",
 "In season one the name of Shvat [is] Polkhamon; second, Kronga; third, Shalomit; fourth, Ya'ora.",
 "Shvat: in the first season Polkhamon, in the second Kronga, in the third Shalomit, in the fourth Ya'ora.",
 "שלומית is a biblical name (Lev 24:11). The colon is the print's.", True),
("בתקופה אחת שם אדר כונל׳ר, שנית בער״ן, שלישית סביב כרץ, רביעית קרוסק״רב:",
 "In season one the name of Adar [is] Konalar; second, Ba'aran; third, Saviv Karats; fourth, Kroskarav.",
 "Adar: in the first season Konalar, in the second Ba'aran, in the third Saviv Karats, in the fourth Kroskarav.",
 "The colon is the print's. The page ends with the catchword ואלה; the next part continues the lists.", True),
]

U = []
for _k, (_t, _l, _i, _n, _p) in enumerate(S, 1):
    _v, _tr, _nm = build(_t)
    _fl = {}
    if _p:
        _fl["p"] = True
    if _k in FIG:
        _fl["fig"] = FIG[_k]
    if _nm:
        _fl["nmw"] = _nm
    U.append((_t, _v, _tr, _l, _i, _n, _fl))
