# Story metadata for Sefer Raziel parts. A part's own entry (PART) gives title, titleEn, part and cite;
# everything else comes from COMMON. imgBase is added by build.py when the part has figures.
import json as _json, os as _os
COMMON = {
 "work": "ספר רזיאל המלאך",
 "workEn": "Sefer Raziel HaMalakh (The Book of the Angel Raziel)",
 "language": "Hebrew",
 "langCode": "he-IL",
 "script": "hebrew",
 "rtl": True,
 "trStyle": "line",
 "provisional": True,
 "draftNote": "Pilot. The text is transcribed by the editor from a scan of the 1701 printing and has not yet had a second reader's check against the page. Use ⚑ correction on any unit to report a problem.",
 "source": "Text: the first edition, ספר רזיאל המלאך (זה ספרא דאדם קדמאה שנתן לו רזיאל המלאך), Amsterdam: Moshe ben Avraham Mendes Coutinho, [5]461 (1701), {cite}, read from the scan at HebrewBooks.org (no. 44550). The print is unpointed and is given letter for letter: its spellings are kept, including defective ones; the ligature ﭏ is written אל; the printer's ה׳ and his abbreviation marks are kept. Clear misprints are corrected in the text and named in the note. Punctuation (commas, full stops, question marks, semicolons, parentheses) is the editor's; the colons that close the paragraphs are the print's, the others the editor's. Units are the editor's sense-units; paragraphs follow the print. Drawings, seals, amulets and magical alphabets are shown as images from the scan, not transcribed. Divine, angelic and magical names are marked in colour; many have no known meaning, and the glossary says so. Vocalization, used for the romanization and the audio, is the editor's. Romanization: simplified, following Modern Israeli pronunciation. Pronunciation convention: Modern Israeli Hebrew, as for Pirkei Avot. Translations made fresh from the Hebrew and Aramaic; no translation of the book was consulted. Audio: Google Cloud TTS, Modern Israeli Hebrew voice, reading the editor's vocalization; the divine name is read Adonay; magical names are read as the editor vocalizes them, which is often a guess.",
 "about": "Sefer Raziel ha-Malakh, 'the Book of the Angel Raziel', claims to be the book the angel Raziel gave Adam after the expulsion from Eden: the secrets of creation, of the stars and their angels, and of the holy names, passed from Adam to Seth, Enoch, Noah, Abraham and on to Solomon. It is really an anthology, put together over centuries from older Hebrew and Aramaic material: Merkavah mysticism, the ancient Sefer ha-Razim, astrology, the writings of the medieval German pietists, and practical magic with angel names, seals and amulets. Its sections come from different periods and do not always agree. It was first printed in Amsterdam in 1701, and that is the edition read here. The book has a strange afterlife: many Jewish homes keep a copy because it is held to protect a house from fire, and far more people own it than read it. This first section is the frame story: Adam's prayer after the expulsion, and the angel Raziel bringing him the book. A note on honesty: the text is often obscure, the print has errors, and much of the book's vocabulary (angel names, magical names) has no settled meaning. The notes say so where it matters. The names of God: ה׳ is the printer's sign for the four-letter name, read Adonay."
}

PART = {
 "000": {"titleHe": "ספר המלבוש", "titleEn": "The Book of the Garment", "part": "0 · The Book of the Garment (fol. 2b)", "cite": "the page before fol. 3a (scan p. 4)",
         "about": "This opening page, headed ספר המלבוש, 'the Book of the Garment', praises the book and then its Giver in a long chain of biblical phrases; it tells how Adam used the book's powers, engraved its letters on gold and hid them in a cleft of the rock, and how Seth received the book and hid it in a golden chest."},
 "001": {"titleHe": "תפלת אדם הראשון", "titleEn": "The Prayer of Adam", "part": "1 · The Prayer of Adam (fol. 3a)", "cite": "fol. 3a"},
 "003": {"titleHe": "כי כל המחזיק בספר הזה", "titleEn": "Purity, the Four Seasons, and the Name of the Earth", "part": "3 · Purity, the Four Seasons, and the Name of the Earth (fol. 4a)", "cite": "fol. 4a, upper half (scan p. 7)",
         "about": "This section sets out the purity the book demands of its keeper and the curses on whoever misuses it; then, in Aramaic, short sayings on how and when to use it, at sunrise and on set days of the month; then a table of the four seasons of the solar year (the third is missing from the print); and a small rite of pouring water while saying the name of the earth."},
 "008": {"titleHe": "ואלה שמות כוכבי המזלות", "titleEn": "The Stars of the Signs, the Days, the Winds and the Sea", "part": "8 · The Stars of the Signs, the Days, the Winds and the Sea (fol. 6a)", "cite": "fol. 6a and the first line of fol. 6b (scan pp. 11–12)",
         "about": "This section gives a second set of season lists, parallel to those of fol. 5a–5b: the names of the stars of the twelve signs, with a note on how the sun and the moon move through them; the names of the six weekdays in each season; the earth; the four winds, with their princes, in three overlapping lists; a rite that uses the winds' names to drive a man from his place or confuse his mind; and the names of the sea and its princes, with a rite for throwing something into the sea. The names are found nowhere else and are read from worn type, so the printed paragraphs are shown with the text. The vowels of the names follow a fixed rule and are only a guess at how they were said."},
 "007": {"titleHe": "במעון השביעי", "titleEn": "The Seven Heavens, the Signs and the Months", "part": "7 · The Seven Heavens, the Signs and the Months (fol. 5b)", "cite": "last line of fol. 5a and fol. 5b (scan pp. 9–10)",
         "about": "This section names, for each of the seven heavens, the planet that serves in it and its angel, and the planet's name in each of the four seasons; then the twelve signs of the zodiac with their names in each season; then the three months of each season with their names. The names are found nowhere else and are read from worn type, so the printed paragraphs are shown with the text. The vowels of the names follow a fixed rule (vav as o, yod as i, other letters with a) and are only a guess at how they were said."},
 "006": {"titleHe": "ואם בתקופה רביעית בימא", "titleEn": "Day and Night, Sun, Heavens, Earth and Winds", "part": "6 · Day and Night, Sun, Heavens, Earth and Winds (fol. 5a)", "cite": "foot of fol. 4b and fol. 5a (scan pp. 8–9)",
         "about": "This section ends the season lists with the sea, gives an obscure rite with a chain of divine names (among them Ehyeh Asher Ehyeh), and short rules for using the names by day and by night. Then it lists the angels who serve each season by day and by night, with their princes and the moon's name; the sun's name in each season, with its three signs of the zodiac; the names of the heavens, of the earth and of the four winds in each season; and the seven planets. Most names are found nowhere else and are read from worn type, so the printed paragraphs are shown with the text, and the vowels of the names are guesses."},
 "005": {"titleHe": "ואם בתקופה ראשונה נפשך למיסר בעירא", "titleEn": "Cattle, Birds, Rain and Springs", "part": "5 · Cattle, Birds, Rain and Springs (fol. 4b)", "cite": "last line of fol. 4a and fol. 4b (scan pp. 7–8)",
         "about": "This section goes round the four seasons again and again, each time for a new kind of work: binding clean cattle, cattle, a camel, birds and unclean birds; fire and fever, blindness, storms and lightning; rain, snow and hail, and wells and springs. Each paragraph gives the day of the week, the wind, the season's angels and prince, the name of the Lord for the season, the sign of the zodiac and the angels who rule the work, sometimes with a short Aramaic prayer or rite (burying a camel's hair, falling on one's face for rain). Most names are found nowhere else and are read from worn type, so each paragraph is shown as printed, and the vowels of the names are guesses."},
 "004": {"titleHe": "אם בתקופה ראשונה", "titleEn": "The Names of the Four Seasons", "part": "4 · The Names of the Four Seasons (fol. 4a)", "cite": "fol. 4a, lower half (scan p. 7)",
         "about": "This section gives, for each of the four seasons, the names to say for one kind of work: sowing in the first, trees in the second, binding snakes and vermin in the third, wild beasts in the fourth. Each list names the day of the week, the season's angels and prince, the sun, the sign of the zodiac and the angels who rule the thing to be worked. Most of it is Aramaic, and most of the names are found nowhere else; they are read from worn type in which several letters look alike, so the printed paragraphs are shown with the text and the vowels of the names are guesses."},
 "002": {"titleHe": "ואלה הם דברי הספר", "titleEn": "The Rite of the Doves, and Enoch and Noah", "part": "2 · The Rite of the Doves, and Enoch and Noah (fol. 3a–b)", "cite": "fol. 3a (foot) and 3b (scan pp. 5–6)",
         "about": "This section gives the rite for using the book (three days of purity, two white turtledoves sacrificed with a two-edged bronze knife, and a night on the ashes to dream the angels' answers), then follows the book down the generations: Enoch finds it and is taken up by God; the angel Raphael gives it to Noah, who builds the ark by it; and it passes from Shem to Abraham, Isaac, Jacob, Levi, Moses, Aaron and Phinehas. It ends with the blessings promised to whoever keeps it, among them the protection of his house."},
}
# A run adds its part here: {"titleHe": <Hebrew heading or opening words>, "titleEn": <English name>,
#  "part": "<seq> · <English name> (<fol.>)", "cite": "<fol. / scan page>"}.


def meta(num):
    p = PART[num]
    d = {"id": "raziel-" + num,
         "title": "ספר רזיאל המלאך — " + p["titleHe"],
         "titleEn": "Sefer Raziel HaMalakh — " + p["titleEn"],
         "part": p["part"]}
    if p.get("about"):  # the part's own paragraph replaces the pilot's last-but-one sentences
        d["about"] = COMMON["about"].split(" This first section")[0] + " " + p["about"] + " A note on honesty" + COMMON["about"].split(" A note on honesty")[1]
    for k, v in COMMON.items():
        if k == "about" and "about" in d: continue
        d[k] = v.replace("{cite}", p["cite"]) if isinstance(v, str) else v
    # key order as the pilot had it
    order = ["id", "title", "titleEn", "work", "workEn", "part", "language", "langCode", "script", "rtl", "trStyle",
             "provisional", "draftNote", "source", "about"]
    return {k: d[k] for k in order if k in d} | {k: v for k, v in d.items() if k not in order}
