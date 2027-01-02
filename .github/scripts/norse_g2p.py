#!/usr/bin/env python3
"""Old Norse -> IPA pins for build_pinned.py: the German carrier de-DE-Wavenet-B (Hávamál: de-DE-Neural2-D) under per-word pins.

Written 2026-12-23 from the hand-made Hávamál reading (July 2026), whose 1,469 pins these rules reproduce:
reconstructed classical Old Icelandic, c. 1200. hv is [hw]; ǫ is [ɔ]; f is [v] between voiced sounds; ei, ey
and au are [aɪ ɔʏ ou]; i before a vowel is [j]; long consonants are read short. The carrier holds only á and í
long, so the other long vowels are told apart by quality (é [e], ó [o], ú [u], ý [y]; e [ɛ], o [ɔ], u [ʊ], y [ʏ]).

Editions differ in spelling; the rules take normalized spelling with ð and v, with either i or j for the glide,
and either ö or ǫ. Stress is on the first syllable; a one-syllable word carries no mark.
"""
import re
from xml.sax.saxutils import escape

WORD = re.compile(r"[^\W\d_]+")
VOWEL = {"a": "a", "á": "aː", "e": "ɛ", "é": "e", "i": "ɪ", "í": "iː", "o": "ɔ", "ó": "o", "u": "ʊ", "ú": "u",
         "y": "ʏ", "ý": "y", "æ": "ɛ", "ǽ": "ɛ", "œ": "œ", "ø": "œ", "ǫ": "ɔ", "ö": "ɔ"}
DIPH = {"ei": "aɪ", "ey": "ɔʏ", "au": "ou"}
CONS = {"þ": "θ", "ð": "ð", "z": "ts", "x": "ks", "c": "k", "j": "j", "v": "v"}
VOICED = set("lrmnðvgj")
# Words where f keeps its [f] after a voiced sound: it opens the second part of a compound, or the word is learned.
LEXICON = {"hamfagrt": "ˈhamfagrt", "fǫþorfall": "ˈfɔθɔrfal", "torfyndr": "ˈtɔrfʏndr", "ófullt": "ˈofʊlt", "eptirfǫr": "ˈɛptɪrfɔr", "þorskafirði": "ˈθɔrskafɪrðɪ", "klyfjuðu": "ˈklʏvjʊðʊ", "mannafar": "ˈmanafar", "mannfœrðin": "ˈmanfœrðɪn", "búféit": "ˈbufeɪt", "hárfagri": "ˈhaːrfagrɪ", "langfeðgatali": "ˈlaŋgfɛðgatalɪ", "hættufǫr": "ˈhɛtʊfɔr", "þorfinnssynir": "ˈθɔrfɪnsʏnɪr", "klyfjahestar": "ˈklʏvjahɛstar", "rifjanna": "ˈrɪvjana", "samfarir": "ˈsamfarɪr", "rómferðar": "ˈromfɛrðar", "hoffólkinu": "ˈhɔfolkɪnʊ", "herferðum": "ˈhɛrfɛrðʊm", "heilsufari": "ˈhaɪlsʊfarɪ", "mannfýluna": "ˈmanfylʊna", "féfesti": "ˈfefɛstɪ", "heilsufar": "ˈhaɪlsʊfar", "óraferð": "ˈorafɛrð", "ófœr": "ˈofœr", "sœmðarferð": "ˈsœmðarfɛrð", "meðalfífla": "ˈmɛðalfiːfla", "skagfirðingar": "ˈskagfɪrðɪŋgar", "harðfengari": "ˈharðfɛŋgarɪ", "jafnfast": "ˈjafnfast", "ǫfúsugestr": "ˈɔfusʊgɛstr", "vápnfœrra": "ˈvaːpnfœra", "illfengr": "ˈɪlfɛŋgr", "slátrfé": "ˈslaːtrfe", "ófeigssonar": "ˈofaɪgsɔnar", "barnafœri": "ˈbarnafœrɪ", "umfangsmikill": "ˈʊmfaŋgsmɪkɪl", "skagfirðingum": "ˈskagfɪrðɪŋgʊm", "ófagnað": "ˈofagnað", "heimafólk": "ˈhaɪmafolk", "jakafǫr": "ˈjakafɔr", "árferð": "ˈaːrfɛrð", "sleppifengr": "ˈslɛpɪfɛŋgr", "hljóðfyllandi": "ˈhljoðfʏlandɪ", "yfirferðar": "ˈʏvɪrfɛrðar", "ófarir": "ˈofarɪr", "mannafǫrina": "ˈmanafɔrɪna", "brekafall": "ˈbrɛkafal", "hnigfák": "ˈhnɪgfaːk", "hríðfeld": "ˈhriːðfɛld", "hljóðfylling": "ˈhljoðfʏlɪŋg", "háttaföll": "ˈhaːtafɔl", "háttaföllum": "ˈhaːtafɔlʊm", "gunnfana": "ˈgʊnfana", "sæfuna": "ˈsɛfʊna", "ráðfátt": "ˈraːðfaːt", "þungfarmr": "ˈθʊŋgfarmr", "herföng": "ˈhɛrfɔŋg", "vígfoldar": "ˈviːgfɔldar", "bláferla": "ˈblaːfɛrla", "hugfœrum": "ˈhʊgfœrʊm", "hljóðfyllingum": "ˈhljoðfʏlɪŋgʊm", "harðfengr": "ˈharðfɛŋgr", "mannaferðum": "ˈmanafɛrðʊm", "vígfúss": "ˈviːgfus", "hljóðfyllendr": "ˈhljoðfʏlɛndr", "ófælenn": "ˈofɛlɛn", "borgfirþinga": "ˈbɔrgfɪrθɪŋga", "morðfárs": "ˈmɔrðfaːrs", "breiðfeld": "ˈbraɪðfɛld", "mannfundrinn": "ˈmanfʊndrɪn", "hljóðfalls": "ˈhljoðfals", "málfylling": "ˈmaːlfʏlɪŋg", "dreyrfá": "ˈdrɔʏrfaː", "dynfara": "ˈdʏnfara", "velfœrr": "ˈvɛlfœr", "böðfara": "ˈbɔðfara", "höllfara": "ˈhɔlfara", "gullfáinn": "ˈgʊlfaːɪn", "saumför": "ˈsoumfɔr", "víðfeðmi": "ˈviːðfɛðmɪ", "skelfiskr": "ˈskɛlfɪskr", "sverðfiskr": "ˈsvɛrðfɪskr", "allfeitr": "ˈalfaɪtr", "miðfitjum": "ˈmɪðfɪtjʊm", "vistaferli": "ˈvɪstafɛrlɪ", "ófóti": "ˈofotɪ", "eisurfála": "ˈaɪsʊrfaːla", "sveipinfalda": "ˈsvaɪpɪnfalda", "loðinfingra": "ˈlɔðɪnfɪŋgra", "yngvifreyr": "ˈʏŋgvɪfrɔʏr", "miðfáinn": "ˈmɪðfaːɪn", "ljúgfengr": "ˈljugfɛŋgr", "missifengr": "ˈmɪsɪfɛŋgr", "höggfáðr": "ˈhɔgfaːðr", "barnfóstri": "ˈbarnfostrɪ", "arnfinni": "ˈarnfɪnɪ", "grunnfǫll": "ˈgrʊnfɔl", "vinföst": "ˈvɪnfɔst", "herfingnum": "ˈhɛrfɪŋgnʊm", "dynfúsir": "ˈdʏnfusɪr", "gnýfara": "ˈgnyfara", "víðfeðmir": "ˈviːðfɛðmɪr", "háfeta": "ˈhaːfɛta", "klyfjar": "ˈklʏvjar", "klyfjarnar": "ˈklʏvjarnar", "undanfœrslu": "ˈʊndanfœrslʊ", "veðrfalls": "ˈvɛðrfals", "heiðfé": "ˈhaɪðfe", "bárufákr": "ˈbaːrʊfaːkr", "jafnfeigr": "ˈjafnfaɪgr", "rǫggvarfeld": "ˈrɔgvarfɛld", "stundarfast": "ˈstʊndarfast", "jarðfastan": "ˈjarðfastan", "ófagnaðarkraptr": "ˈofagnaðarkraptr", "vígaferli": "ˈviːgafɛrlɪ", "hringfáum": "ˈhrɪŋgfaːʊm", "benfúr": "ˈbɛnfur", "hangferil": "ˈhaŋgfɛrɪl", "steinfarinn": "ˈstaɪnfarɪn", "glaðfœðandi": "ˈglaðfœðandɪ", "auðfengin": "ˈouðfɛŋgɪn", "svarðfestum": "ˈsvarðfɛstʊm", "digulfarmi": "ˈdɪgʊlfarmɪ", "þyrnefótar": "ˈθʏrnɛfotar", "haffœranda": "ˈhafœranda", "sygnafylki": "ˈsʏgnafʏlkɪ", "hǫrðafylki": "ˈhɔrðafʏlkɪ", "róðrarferju": "ˈroðrarfɛrjʊ", "róðrarferjur": "ˈroðrarfɛrjʊr", "lǫgfengit": "ˈlɔgfɛŋgɪt", "allfúss": "ˈalfus", "ófögrum": "ˈofɔgrʊm", "naglfara": "ˈnaglfara", "dreyrfáar": "ˈdrɔʏrfaːar", "betrfeðrungr": "ˈbɛtrfɛðrʊŋgr", "ófelmtliga": "ˈofɛlmtlɪga", "offors": "ˈɔfːɔrs", "óforsjáligt": "ˈofɔrsjaːlɪgt", "gnýfengnom": "ˈgnyfɛŋgnɔm", "þyrnifótar": "ˈθʏrnɪfotar", "fjárforráða": "ˈfjaːrfɔraːða", "langárfors": "ˈlaŋgaːrfɔrs", "langárforsi": "ˈlaŋgaːrfɔrsɪ", "línfé": "ˈliːnfe", "staðfestu": "ˈstaðfɛstʊ", "langafit": "ˈlaŋgafɪt", "ófyrirleitinn": "ˈofʏrɪrlaɪtɪn", "tilfyndinn": "ˈtɪlfʏndɪn", "offorsfullir": "ˈɔfːɔrsfʊlɪr", "búrfells": "ˈburfɛls", "búrfelli": "ˈburfɛlɪ", "ófœrt": "ˈofœrt", "umfang": "ˈʊmfaŋg", "veðféit": "ˈvɛðfeɪt", "fimafengr": "ˈfɪmafɛŋgr", "hjálmfaldinn": "ˈhjaːlmfaldɪn", "valfalls": "ˈvalfals", "þjónostufullir": "ˈθjonɔstʊfʊlɪr", "ófarar": "ˈofarar", "fremðarferð": "ˈfrɛmðarfɛrð", "staðfest": "ˈstaðfɛst", "aptrferðar": "ˈaptrfɛrðar", "málafulltings": "ˈmaːlafʊltɪŋgs", "snarfengr": "ˈsnarfɛŋgr", "langfeðgum": "ˈlaŋgfɛðgʊm", "féfangs": "ˈfefaŋgs", "trúfasti": "ˈtrufastɪ", "trúfastr": "ˈtrufastr", "féfǫng": "ˈfefɔŋg", "ófagran": "ˈofagran", "arnfiðr": "ˈarnfɪðr", "þorfiðr": "ˈθɔrfɪðr", "stórfetaðra": "ˈstorfɛtaðra", "gullfaxi": "ˈgʊlfaksɪ", "gullfaxa": "ˈgʊlfaksa", "féfanga": "ˈfefaŋga", "greiðfœrt": "ˈgraɪðfœrt", "allfegnir": "ˈalfɛgnɪr", "veiðarfœri": "ˈvaɪðarfœrɪ", "hefniás": "ˈhɛfnɪaːs", "byggviás": "ˈbʏgvɪaːs", "þorfinn": "ˈθɔrfɪn", "ófœrir": "ˈofœrɪr", "gálgafarms": "ˈgaːlgafarms", "seinfyrnd": "ˈsaɪnfʏrnd", "forkunnarfagra": "ˈfɔrkʊnarfagra", "munnfylli": "ˈmʊnfʏlɪ", "mannfagnaðr": "ˈmanfagnaðr", "áfengast": "ˈaːfɛŋgast", "umfangsmiklir": "ˈʊmfaŋgsmɪklɪr", "fjárforráð": "ˈfjaːrfɔraːð", "ófylgjusamr": "ˈofʏlgjʊsamr", "mannfólk": "ˈmanfolk", "ófegri": "ˈofɛgrɪ", "aldarfarit": "ˈaldarfarɪt", "þyrnifótr": "ˈθʏrnɪfotr", "fremðarfǫr": "ˈfrɛmðarfɔr", "naglfars": "ˈnaglfars", "niðfölr": "ˈnɪðfɔlr", "fráfalli": "ˈfraːfalɪ", "bálför": "ˈbaːlfɔr", "bálfarar": "ˈbaːlfarar", "reyþarfelle": "ˈrɔʏθarfɛlɛ", "óaufúsa": "ˈooufusa", "reyðarfelli": "ˈrɔʏðarfɛlɪ", "útanferðar": "ˈutanfɛrðar", "allfǫgr": "ˈalfɔgr", "þingferð": "ˈθɪŋgfɛrð", "liðfœrr": "ˈlɪðfœr", "ógreiðfœrt": "ˈograɪðfœrt", "framfœrslumaðr": "ˈframfœrslʊmaðr", "góðfengr": "ˈgoðfɛŋgr", "miðfirðingar": "ˈmɪðfɪrðɪŋgar", "fiskifang": "ˈfɪskɪfaŋg", "fagnafundr": "ˈfagnafʊndr", "vatnfǫll": "ˈvatnfɔl", "vatnfall": "ˈvatnfal", "sauðfé": "ˈsouðfe", "búferli": "ˈbufɛrlɪ", "vatnfǫllum": "ˈvatnfɔlʊm", "villieldr": "ˈvɪlɪɛldr", "fóstrfaðir": "ˈfostrfaðɪr", "kjǫlfara": "ˈkjɔlfara", "ófeigsson": "ˈofaɪgsɔn", "seinfœrir": "ˈsaɪnfœrɪr", "hestafótum": "ˈhɛstafotʊm", "aufúsu": "ˈoufusʊ", "orðfœrr": "ˈɔrðfœr", "liðfœrir": "ˈlɪðfœrɪr", "mannfǫr": "ˈmanfɔr", "harðfœrt": "ˈharðfœrt", "móðurfaðir": "ˈmoðʊrfaðɪr", "breiðfirzkum": "ˈbraɪðfɪrtskʊm", "liðfár": "ˈlɪðfaːr", "ófeigsfjǫrð": "ˈofaɪgsfjɔrð", "svaðilfari": "ˈsvaðɪlfarɪ", "svaðilfara": "ˈsvaðɪlfara", "tréfótshaugi": "ˈtrefotshougɪ", "eyvindarfirði": "ˈɔʏvɪndarfɪrðɪ", "þorfinni": "ˈθɔrfɪnɪ", "harmfullr": "ˈharmfʊlr", "herjaföðr": "ˈhɛrjafɔðr", "sendiferð": "ˈsɛndɪfɛrð", "búfé": "ˈbufe", "sómafǫr": "ˈsomafɔr", "sólarfall": "ˈsolarfal", "sæfarenn": "ˈsɛfarɛn", "reykjarfirði": "ˈrɔʏkjarfɪrðɪ", "orðfimi": "ˈɔrðfɪmɪ", "skíðfœrr": "ˈskiːðfœr", "ǫlfúss": "ˈɔlfus", "tilfanga": "ˈtɪlfaŋga", "eyfirðingar": "ˈɔʏfɪrðɪŋgar", "sauðafellslǫnd": "ˈsouðafɛlslɔnd", "snarfari": "ˈsnarfarɪ", "snarfara": "ˈsnarfara", "harðfari": "ˈharðfarɪ", "harðfara": "ˈharðfara", "sendiferðir": "ˈsɛndɪfɛrðɪr", "heimferðir": "ˈhaɪmfɛrðɪr", "stórfé": "ˈstorfe", "valföðr": "ˈvalfɔðr", "sigföðr": "ˈsɪgfɔðr", "sæfara": "ˈsɛfara", "veðrfölnir": "ˈvɛðrfɔlnɪr", "hunangfall": "ˈhʊnaŋgfal", "herfarir": "ˈhɛrfarɪr", "hrútafirði": "ˈhrutafɪrðɪ", "ófeigsstǫðum": "ˈofaɪgstɔðʊm", "mundilfari": "ˈmʊndɪlfarɪ", "viðfinnr": "ˈvɪðfɪnr", "allfagrt": "ˈalfagrt", "heptifili": "ˈhɛptɪfɪlɪ", "valföðrs": "ˈvalfɔðrs", "skáfiðr": "ˈskaːfɪðr", "einfœtr": "ˈaɪnfœtr", "vápnfœrir": "ˈvaːpnfœrɪr", "þorfinnr": "ˈθɔrfɪnr", "þungfœrr": "ˈθʊŋgfœr", "ófœra": "ˈofœra", "naglfari": "ˈnaglfarɪ", "hrímfaxi": "ˈhriːmfaksɪ", "skinfaxi": "ˈskɪnfaksɪ", "launfundi": "ˈlounfʊndɪ", "eyfirðingakyn": "ˈɔʏfɪrðɪŋgakʏn", "raumsdœlafylki": "ˈroumsdœlafʏlkɪ", "kvánfǫngin": "ˈkvaːnfɔŋgɪn", "heilfœttir": "ˈhaɪlfœtɪr", "sigfast": "ˈsɪgfast", "staðfesta": "ˈstaðfɛsta", "varfœrr": "ˈvarfœr", "meðferð": "ˈmɛðfɛrð", "meðferðir": "ˈmɛðfɛrðɪr", "féfang": "ˈfefaŋg", "auðfundit": "ˈouðfʊndɪt", "ófeigs": "ˈofaɪgs", "ófeigr": "ˈofaɪgr", "ófeig": "ˈofaɪg", "burlufótar": "ˈbʊrlʊfotar", "tréfót": "ˈtrefot", "tréfótr": "ˈtrefotr", "mannfólki": "ˈmanfolkɪ", "háleygjafylki": "ˈhaːlɔʏgjafʏlkɪ", "skreiðfiski": "ˈskraɪðfɪskɪ", "viðfisk": "ˈvɪðfɪsk", "ásafólk": "ˈaːsafolk", "ófœrr": "ˈofœrr", "langfeðr": "ˈlaŋgfɛðr", "langfeðganöfn": "ˈlaŋgfɛðganɔfn", "kvánföng": "ˈkvaːnfɔŋg", "fráfall": "ˈfraːfal", "finnferðina": "ˈfɪnfɛrðɪna", "allfeginsamliga": "ˈalfɛgɪnsamlɪga", "heimferð": "ˈhaɪmfɛrð", "heimfararleyfis": "ˈhaɪmfararlɔʏvɪs", "gunnarfúsum": "ˈgʊnarfusʊm", "mæfingr": "ˈmɛfɪŋgr", "slíðrfengligsta": "ˈsliːðrfɛŋglɪgsta", "hraðfœra": "ˈhraðfœra", "bǫlvafult": "ˈbɔlvafʊlt", "mannfólkit": "ˈmanfolkɪt", "mannfólksins": "ˈmanfolksɪns", "allfýsiligt": "ˈalfysɪlɪgt", "finnferð": "ˈfɪnfɛrð", "heimanfǫr": "ˈhaɪmanfɔr", "kvánfangs": "ˈkvaːnfaŋgs", "kynferð": "ˈkʏnfɛrð", "sigrfǫr": "ˈsɪgrfɔr", "ófarnað": "ˈofarnað", "heimfǫr": "ˈhaɪmfɔr", "vanfœr": "ˈvanfœr", "langfeðgar": "ˈlaŋgfɛðgar", "firðafylki": "ˈfɪrðafʏlkɪ", "naumdœlafylki": "ˈnoumdœlafʏlkɪ", "heimanferð": "ˈhaɪmanfɛrð", "viðfarar": "ˈvɪðfarar", "rosmofiǫll": "ˈrɔsmɔfjɔl", "niflfarna": "ˈnɪflfarna", "neffǫlom": "ˈnɛfɔlɔm", "helfússi": "ˈhɛlfusɪ", "nauðfǫlva": "ˈnouðfɔlva", "móðurfǫður": "ˈmoðʊrfɔðʊr", "staðfestiz": "ˈstaðfɛstɪts", "herfangi": "ˈhɛrfaŋgɪ", "ófúss": "ˈofus", "hliðfarm": "ˈhlɪðfarm", "bǫlvafullar": "ˈbɔlvafʊlar", "lyngfiskr": "ˈlʏŋgfɪskr", "hvarfúst": "ˈhwarfust", "verfangi": "ˈvɛrfaŋgɪ", "hugfullr": "ˈhʊgfʊlr", "morðfǫr": "ˈmɔrðfɔr", "málfán": "ˈmaːlfaːn", "herfǫr": "ˈhɛrfɔr", "sorgfull": "ˈsɔrgfʊl", "mannfalli": "ˈmanfalɪ", "veiðifǫngin": "ˈvaɪðɪfɔŋgɪn", "hugfulla": "ˈhʊgfʊla", "vammafull": "ˈvamafʊl", "hindarfiall": "ˈhɪndarfjal", "dœgrfar": "ˈdœgrfar", "herferð": "ˈhɛrfɛrð", "mannfallinu": "ˈmanfalɪnʊ", "hindarfialli": "ˈhɪndarfjalɪ", "nafnfesti": "ˈnafnfɛstɪ", "hróðrfúsa": "ˈhroðrfusa", "andvarafors": "ˈandvarafɔrs", "fullfastliga": "ˈfʊlfastlɪga", "sinfiǫtli": "ˈsɪnfjɔtlɪ", "sinfiǫtla": "ˈsɪnfjɔtla", "berfœttr": "ˈbɛrfœtr", "ófús": "ˈofus", "ófœran": "ˈofœran", "ófœru": "ˈofœrʊ", "ófagnaðr": "ˈofagnaðr", "kynfylgju": "ˈkʏnfʏlgjʊ", "heimferðar": "ˈhaɪmfɛrðar", "reiðfara": "ˈraɪðfara", "sigfǫður": "ˈsɪgfɔðʊr", "niðafiǫllom": "ˈnɪðafjɔlɔm", "valfǫðrs": "ˈvalfɔðrs", "herfǫðr": "ˈhɛrfɔðr", "heriafǫðrs": "ˈhɛrjafɔðrs", "neffǫlr": "ˈnɛfɔlr", "naglfar": "ˈnaglfar", "breðafǫnn": "ˈbrɛðafɔn", "herfang": "ˈhɛrfaŋg", "herfǫrum": "ˈhɛrfɔrʊm", "þurrfiallr": "ˈθʊrfjalr", "þáfialli": "ˈθaːfjalɪ", "sifiom": "ˈsɪfjɔm",
           "samfarar": "ˈsamfarar", "heimanfylgju": "ˈhaɪmanfʏlgjʊ",
           "meðalfellsstrǫnd": "ˈmɛðalfɛlstrɔnd", "breiðafirði": "ˈbraɪðafɪrðɪ", "kvánfang": "ˈkvaːnfaŋg",
           "bjarnarfirði": "ˈbjarnarfɪrðɪ",
           "niðrfall": "ˈnɪðrfal",
           "sauðafelli": "ˈsouðafɛlɪ", "snæfellsnes": "ˈsnɛfɛlsnɛs", "vistafari": "ˈvɪstafarɪ", "vistafar": "ˈvɪstafar", "váfallr": "ˈvaːfalr", "bergefótar": "ˈbɛrgɛfotar", "þingferðina": "ˈθɪŋgfɛrðɪna", "veiðifang": "ˈvaɪðɪfaŋg", "veiðifangs": "ˈvaɪðɪfaŋgs", "breiðfirzkr": "ˈbraɪðfɪrtskr", "óyfirfœrilig": "ˈoːʏvɪrfœrɪlɪg", "sauðafells": "ˈsouðafɛls", "mannaferðir": "ˈmanafɛrðɪr", "lǫgfundum": "ˈlɔgfʊndʊm", "tannfé": "ˈtanfe", "kvánfangit": "ˈkvaːnfaŋgɪt", "hugfest": "ˈhʊgfɛst", "borgfirðingar": "ˈbɔrgfɪrðɪŋgar", "breiðfirzkrar": "ˈbraɪðfɪrtskrar", "kyngóð": "ˈkʏngoð", "jafngamlir": "ˈjafngamlɪr", "allfám": "ˈalfaːm", "skǫrungsskap": "ˈskɔrʊŋgsskap", "gráfeld": "ˈgraːfɛld", "samfǫrum": "ˈsamfɔrʊm", "húðfati": "ˈhuðfatɪ", "húðfatit": "ˈhuðfatɪt", "rifjum": "ˈrɪvjʊm", "guðsifjum": "ˈgʊðsɪvjʊm", "þorfinna": "ˈθɔrfɪna", "ófalastr": "ˈofalastr", "selfǫr": "ˈsɛlfɔr", "steingrímr": "ˈstaɪngriːmr", "vangeymslu": "ˈvangɔʏmslʊ", "óharðfœrliga": "ˈoharðfœrlɪga", "skálmarfirði": "ˈskaːlmarfɪrðɪ", "samfǫr": "ˈsamfɔr", "vingjarnliga": "ˈvɪngjarnlɪga", "barnfóstr": "ˈbarnfostr", "jafngóð": "ˈjafngoð", "utanferðar": "ˈʊtanfɛrðar", "utanferð": "ˈʊtanfɛrð", "mannfundum": "ˈmanfʊndʊm", "harðfœri": "ˈharðfœrɪ", "vefja": "ˈvɛvja", "guðvefjarpoki": "ˈgʊðvɛvjarpɔkɪ", "torfengan": "ˈtɔrfɛŋgan", "auðfynt": "ˈouðfʏnt", "langafǫstu": "ˈlaŋgafɔstʊ", "guðvefjarpoka": "ˈgʊðvɛvjarpɔka", "snæfǫlva": "ˈsnɛfɔlva", "lǫgfullt": "ˈlɔgfʊlt", "helgafells": "ˈhɛlgafɛls", "sættarfundr": "ˈsɛtarfʊndr", "sættarfundi": "ˈsɛtarfʊndɪ", "sættarfundarins": "ˈsɛtarfʊndarɪns", "heiptarfengin": "ˈhaɪptarfɛŋgɪn", "mannfýlum": "ˈmanfylʊm", "óvingjarnlig": "ˈovɪngjarnlɪg", "kvennaferðir": "ˈkvɛnafɛrðɪr", "vígfimr": "ˈviːgfɪmr", "vefjar": "ˈvɛvjar", "vinfengis": "ˈvɪnfɛŋgɪs", "illfúsastr": "ˈɪlfusastr", "vandræðafélag": "ˈvandrɛðafelag", "allfá": "ˈalfaː", "allfagra": "ˈalfagra", "karlfǫt": "ˈkarlfɔt", "allfémiklar": "ˈalfemɪklar", "samfara": "ˈsamfara", "staðfestur": "ˈstaðfɛstʊr", "bœjarfólk": "ˈbœjarfolk", "allfegin": "ˈalfɛgɪn", "húsafelli": "ˈhusafɛlɪ", "tilfelli": "ˈtɪlfɛlɪ", "ófallit": "ˈofalɪt", "húðfat": "ˈhuðfat", "ófarin": "ˈofarɪn", "liðfæri": "ˈlɪðfɛrɪ", "óðafári": "ˈoðafaːrɪ", "mannfóli": "ˈmanfolɪ", "skemtanarfǫr": "ˈskɛmtanarfɔr", "meinfanga": "ˈmaɪnfaŋga", "guðvefjarklæðum": "ˈgʊðvɛvjarklɛðʊm",
           "borgarfirði": "ˈbɔrgarfɪrðɪ",
           "langfeðgatǫlu": "ˈlaŋgfɛðgatɔlʊ",
           "þverfells": "ˈθvɛrfɛls", "þverfelli": "ˈθvɛrfɛlɪ", "lausafé": "ˈlousafe",
           "sandhólaferju": "ˈsandholafɛrjʊ", "vinfastr": "ˈvɪnfastr", "óforsjál": "ˈofɔrsjaːl",
           "sigfúsdóttir": "ˈsɪgfusdotɪr",
           "markarfljót": "ˈmarkarfljot", "þórólfsfelli": "ˈθorolfsfɛlɪ",
           "viðfangs": "ˈvɪðfaŋgs", "eyfirzkr": "ˈɔʏfɪrtskr",
           "breiðfirðinga": "ˈbraɪðfɪrðɪŋga", "breiðfirðinga-dómi": "ˈbraɪðfɪrðɪŋgadomɪ", "vinfengit": "ˈvɪnfɛŋgɪt",
           "víðfaðma": "ˈviːðfaðma", "sigfúss": "ˈsɪgfus", "réttnefjaðr": "ˈretnɛvjaðr",
           "hjúskaparfar": "ˈhjuskaparfar", "sóttarfar": "ˈsotarfar",
           "gráfeldr": "ˈgraːfɛldr", "gráfeldar": "ˈgraːfɛldar", "hárfagra": "ˈhaːrfagra", "vararfeldi": "ˈvararfɛldɪ",
           "fjárfari": "ˈfjaːrfarɪ", "útanferð": "ˈutanfɛrð",
           "mannfall": "ˈmanfal", "staðfestaz": "ˈstaðfɛstats",
           "vinfengi": "ˈvɪnfɛŋgɪ",
           "sigfússon": "ˈsɪgfusɔn", "sigfússynir": "ˈsɪgfusʏnɪr", "eggjanarfífl": "ˈɛgjanarfiːfl", "áfátt": "ˈaːfaːt", "klyfjabandit": "ˈklʏvjabandɪt", "mannfýlan": "ˈmanfylan", "guðfinnu": "ˈgʊðfɪnʊ", "hornafirði": "ˈhɔrnafɪrðɪ", "sigfússonar": "ˈsɪgfusɔnar", "sendifǫr": "ˈsɛndɪfɔr", "áfast": "ˈaːfast", "sigfússyni": "ˈsɪgfusʏnɪ", "fǫðurfǫður": "ˈfɔðʊrfɔðʊr", "málaferli": "ˈmaːlafɛrlɪ", "stefnufǫr": "ˈstɛfnʊfɔr", "mannfýla": "ˈmanfyla", "vígaferla": "ˈviːgafɛrla", "meðfǫr": "ˈmɛðfɔr", "bundinfóta": "ˈbʊndɪnfota", "frumferlar": "ˈfrʊmfɛrlar", "málaferlum": "ˈmaːlafɛrlʊm", "jafnfœrir": "ˈjafnfœrɪr", "hǫggfœri": "ˈhɔgfœrɪ", "fjárforráðum": "ˈfjaːrfɔraːðʊm", "harðfengi": "ˈharðfɛŋgɪ", "þorfinnu": "ˈθɔrfɪnʊ", "málaferla": "ˈmaːlafɛrla", "tilfǫr": "ˈtɪlfɔr", "óttafullir": "ˈotafʊlɪr", "stórfundum": "ˈstorfʊndʊm", "féfátt": "ˈfefaːt", "óferjanda": "ˈofɛrjanda", "sekðarfé": "ˈsɛkðarfe", "útanferðin": "ˈutanfɛrðɪn", "jafnfǫgr": "ˈjafnfɔgr", "mannfunda": "ˈmanfʊnda", "viðfanga": "ˈvɪðfaŋga", "sigfússonum": "ˈsɪgfusɔnʊm", "veðrfǫll": "ˈvɛðrfɔl", "herfangi": "ˈhɛrfaŋgɪ", "þorfinns": "ˈθɔrfɪns", "vápnfirðingar": "ˈvaːpnfɪrðɪŋgar", "berufirði": "ˈbɛrʊfɪrðɪ", "sárafar": "ˈsaːrafar", "svínafelli": "ˈsviːnafɛlɪ", "svínafells": "ˈsviːnafɛls", "svínafell": "ˈsviːnafɛl", "kvánfangs": "ˈkvaːnfaŋgs", "mannaforráð": "ˈmanafɔraːð", "vefangsmál": "ˈvɛfaŋgsmaːl", "vefengja": "ˈvɛfɛŋgja", "miðfirði": "ˈmɪðfɪrðɪ", "eyjafirði": "ˈɔʏjafɪrðɪ", "sigfússdóttir": "ˈsɪgfusdotɪr", "álptafirði": "ˈaːlptafɪrðɪ", "stafafells": "ˈstavafɛls", "kálfafelli": "ˈkaːlvafɛlɪ", "langfeðgar": "ˈlaŋgfɛðgar", "ráfáka": "ˈraːfaːka", "ginningarfífl": "ˈgɪnɪŋgarfiːfl", "mǫgfellande": "ˈmɔgfɛlandɛ", "malmfeta": "ˈmalmfɛta", "fǫðurfaðir": "ˈfɔðʊrfaðɪr", "vanfola": "ˈvanfɔla", "skaptafelli": "ˈskaptafɛlɪ", "skagafirði": "ˈskagafɪrðɪ", "helgafelli": "ˈhɛlgafɛlɪ", "skaptafellsþingi": "ˈskaptafɛlsθɪŋgɪ", "stafafelli": "ˈstavafɛlɪ", "stórfé": "ˈstorfe", "málaferlin": "ˈmaːlafɛrlɪn", "mikilfengligr": "ˈmɪkɪlfɛŋglɪgr", "skagfirðinga": "ˈskagfɪrðɪŋga", "sigfússsonum": "ˈsɪgfussɔnʊm", "sigfússsynir": "ˈsɪgfussʏnɪr", "sigfússonu": "ˈsɪgfusɔnʊ", "þingfesti": "ˈθɪŋgfɛstɪ", "sigfússsona": "ˈsɪgfussɔna", "sigfússsonu": "ˈsɪgfussɔnʊ", "svínfellsáss": "ˈsviːnfɛlsaːs", "útanferðir": "ˈutanfɛrðɪr", "sigfússson": "ˈsɪgfussɔn", "einarðarfátt": "ˈaɪnarðarfaːt", "sigfússona": "ˈsɪgfusɔna", "geirfinnssonar": "ˈgaɪrfɪnsɔnar", "fóthvatr": "ˈfothwatr", "ginningarfífli": "ˈgɪnɪŋgarfiːflɪ", "orðfall": "ˈɔrðfal",
           "helmingarfélag": "ˈhɛlmɪŋgarfelag", "málafylgjumaðr": "ˈmaːlafʏlgjʊmaðr", "kálfafells": "ˈkaːlvafɛls",
           "vápnfœrr": "ˈvaːpnfœr",
           "blóðfossinn": "ˈbloðfɔsɪn", "vágfǫllin": "ˈvaːgfɔlɪn", "raufarfells": "ˈrouvarfɛls",
           "raufarfelli": "ˈrouvarfɛlɪ", "sigfússsonar": "ˈsɪgfussɔnar",
           "harðfengir": "ˈharðfɛŋgɪr", "sáttarfundarins": "ˈsaːtarfʊndarɪns", "sáttarfundinum": "ˈsaːtarfʊndɪnʊm",
           "áfǫll": "ˈaːfɔl", "valfalle": "ˈvalfalɛ", "herfinnr": "ˈhɛrfɪnr",
           "sanngríþr": "ˈsangriːθr", "earnvarþr": "ˈjarnvarθr",
           "útanferðum": "ˈutanfɛrðʊm",
           "allfýsiligr": "ˈalfysɪlɪgr",
           "fjarðafylki": "ˈfjarðafʏlkɪ", "vígaferlum": "ˈviːgafɛrlʊm", "brúðfǫr": "ˈbruðfɔr", "limafirði": "ˈlɪmafɪrðɪ", "snæfellsstrǫnd": "ˈsnɛfɛlstrɔnd",
           "sæfœrt": "ˈsɛfœrt", "veðrfastir": "ˈvɛðrfastɪr", "alfeigom": "ˈalfaɪgɔm"}


def ipa(word):
    w = word.lower()
    if w in LEXICON:
        return LEXICON[w]
    w = re.sub(r"([bdfghklmnprstvþð])\1", r"\1", w)          # long consonants are read short
    w = re.sub(r"(?<=[^aeiouyáéíóúýæǽœøǫö])tz", "z", w)       # orðtz, mantz: one [ts]
    out, syl, i = [], 0, 0
    while i < len(w):
        c, two = w[i], w[i:i + 2]
        prev, nxt = w[i - 1] if i else "", w[i + 1] if i + 1 < len(w) else ""
        if two in DIPH:
            out.append(DIPH[two]); syl += 1; i += 2; continue
        if c == "i" and nxt in VOWEL and prev not in VOWEL:
            out.append("j"); i += 1; continue
        if c in VOWEL:
            out.append(VOWEL[c]); syl += 1
        elif c == "h" and nxt == "v" and i == 0:
            out.append("hw"); i += 2; continue
        elif c == "f" and nxt in VOWEL and (prev in VOWEL or prev in VOICED) and prev:
            out.append("v")
        elif c == "n" and nxt in ("g", "k"):
            out.append("ŋ")
        else:
            out.append(CONS.get(c, c))
        i += 1
    return ("ˈ" if syl > 1 else "") + "".join(out)


def _pin(w):
    return '<phoneme alphabet="ipa" ph="%s">%s</phoneme>' % (escape(ipa(w), {'"': "&quot;"}), escape(w))


def sentence_ssml(s):
    """The printed words under their pins; a verse-line end is a 280 ms pause, as in the Hávamál reading."""
    lines = []
    for ln in (s.get("say") or s["t"]).split("\n"):    # `say`: the same words with number words for Roman numerals
        out, pos = "", 0
        for m in WORD.finditer(ln):
            out += re.sub(r"[^\s.,;:?!—]", "", ln[pos:m.start()]) + _pin(m.group())
            pos = m.end()
        out += re.sub(r"[^\s.,;:?!—]", "", ln[pos:])
        if WORD.search(ln):
            lines.append(re.sub(r"(?: ?\.){2,}", "", out).strip())
    return "<speak>" + '<break time="280ms"/>'.join(lines) + "</speak>"


if __name__ == "__main__":
    import sys
    for x in sys.argv[1:] or "hvar hǫllo siálfom eyiar einnættom þióðlaðar".split():
        print(x, ipa(x))
