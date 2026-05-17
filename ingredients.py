# ingredients.py


HARMFUL_INGREDIENTS = [
    # ==========================================
    # ОЦВЕТИТЕЛИ / COLORANTS
    # ==========================================

    {
        "name": "E102 (Tartrazine)",
        "id": "E102",
        "aliases": [
            "e102",
            "тартразин",
            "tartrazine",
            "yellow 5",
            "fd&c yellow no. 5",
            "ταρτραζίνη"
        ],
        "bad_effects": {
            "BG": "Може да причини алергии, астма и хиперактивност при деца.",
            "EN": "May cause allergies, asthma, and hyperactivity in children.",
            "DE": "Kann Allergien, Asthma und Hyperaktivität bei Kindern verursachen.",
            "GR": "Μπορεί να προκαλέσει αλλεργίες, άσθμα και υπερκινητικότητα στα παιδιά."
        }
    },

    {
        "name": "E104 (Quinoline Yellow)",
        "id": "E104",
        "aliases": [
            "e104",
            "хинолиново жълто",
            "quinoline yellow",
            "κινόλινο κίτρινο"
        ],
        "bad_effects": {
            "BG": "Свързва се с хиперактивност и нервни разстройства.",
            "EN": "Linked to hyperactivity and nervous system issues.",
            "DE": "Wird mit Hyperaktivität und Nervenstörungen in Verbindung gebracht.",
            "GR": "Συνδέεται με υπερκινητικότητα και νευρικές διαταραχές."
        }
    },

    {
        "name": "E110 (Sunset Yellow)",
        "id": "E110",
        "aliases": [
            "e110",
            "сънсет жълто",
            "sunset yellow",
            "yellow 6",
            "fd&c yellow no. 6",
            "κίτρινο ηλιοβασίλεμα"
        ],
        "bad_effects": {
            "BG": "Риск от хиперактивност и стомашно дразнене.",
            "EN": "Risk of hyperactivity and stomach irritation.",
            "DE": "Risiko für Hyperaktivität und Magenreizungen.",
            "GR": "Κίνδυνος υπερκινητικότητας και στομαχικού ερεθισμού."
        }
    },

    {
        "name": "E122 (Azorubine)",
        "id": "E122",
        "aliases": [
            "e122",
            "азорубин",
            "azorubine",
            "carmoisine",
            "αζορουβίνη"
        ],
        "bad_effects": {
            "BG": "Може да причини алергични реакции и проблеми с вниманието.",
            "EN": "May cause allergic reactions and attention problems.",
            "DE": "Kann allergische Reaktionen и Aufmerksamkeitsprobleme verursachen.",
            "GR": "Μπορεί να προκαλέσει αλλεργικές αντιδράσεις και προβλήματα προσοχής."
        }
    },

    {
        "name": "E124 (Ponceau 4R)",
        "id": "E124",
        "aliases": [
            "e124",
            "понсо 4r",
            "ponceau 4r",
            "πονσό 4r"
        ],
        "bad_effects": {
            "BG": "Свързва се с хиперактивност и алергични реакции.",
            "EN": "Linked to hyperactivity and allergic reactions.",
            "DE": "Mit Hyperaktivität и allergischen Reaktionen verbunden.",
            "GR": "Συνδέεται με υπερκινητικότητα και αλλεργικές αντιδράσεις."
        }
    },

    {
        "name": "E127 (Erythrosine)",
        "id": "E127",
        "aliases": [
            "e127",
            "еритрозин",
            "erythrosine",
            "red 3",
            "ερυθροσίνη"
        ],
        "bad_effects": {
            "BG": "Има съмнения за влияние върху щитовидната жлеза.",
            "EN": "Suspected effects on the thyroid gland.",
            "DE": "Verdacht auf Auswirkungen auf die Schilddrüse.",
            "GR": "Υποψίες за επιδράσεις στον θυρεοειδή αδένα."
        }
    },

    {
        "name": "E129 (Allura Red)",
        "id": "E129",
        "aliases": [
            "e129",
            "алура червено",
            "allura red",
            "red 40",
            "κόκκινο allura"
        ],
        "bad_effects": {
            "BG": "Свързва се с поведенчески проблеми при децата.",
            "EN": "Linked to behavioral issues in children.",
            "DE": "Mit Verhaltensproblemen bei Kindern verbunden.",
            "GR": "Σχετίζεται με προβλήματα συμπεριφοράς στα παιδιά."
        }
    },

    {
        "name": "E131 (Patent Blue)",
        "id": "E131",
        "aliases": [
            "e131",
            "патентно синьо",
            "patent blue",
            "μπλε πατέντας"
        ],
        "bad_effects": {
            "BG": "Риск от алергични реакции и гадене.",
            "EN": "Risk of allergic reactions and nausea.",
            "DE": "Risiko für allergische Reaktionen и Übelkeit.",
            "GR": "Κίνδυνος αλλεργικών αντιδράσεων και ναυτίας."
        }
    },

    {
        "name": "E132 (Indigotine)",
        "id": "E132",
        "aliases": [
            "e132",
            "индиготин",
            "indigotine",
            "indigo carmine",
            "ινδιγοτίνη"
        ],
        "bad_effects": {
            "BG": "Може да причини гадене и кожни реакции.",
            "EN": "May cause nausea and skin reactions.",
            "DE": "Kann Übelkeit и Hautreaktionen verursachen.",
            "GR": "Μπορεί να προκαλέσει ναυτία и δερματικές αντιδράσεις."
        }
    },

    {
        "name": "E133 (Brilliant Blue)",
        "id": "E133",
        "aliases": [
            "e133",
            "брилянтно синьо",
            "brilliant blue",
            "blue 1",
            "λαμπρό μπλε"
        ],
        "bad_effects": {
            "BG": "Подозрения за натоварване на нервната система.",
            "EN": "Suspected stress on the nervous system.",
            "DE": "Verdacht auf Belastung des Nervensystems.",
            "GR": "Υποψίες за επιβάρυνση του νευρικού συστήματος."
        }
    },

    {
        "name": "E142 (Green S)",
        "id": "E142",
        "aliases": [
            "e142",
            "зелено s",
            "green s",
            "πράσινο s"
        ],
        "bad_effects": {
            "BG": "Възможни алергични реакции и хиперактивност.",
            "EN": "Possible allergic reactions and hyperactivity.",
            "DE": "Mögliche allergische Reaktionen и Hyperaktivität.",
            "GR": "Πιθανές αλλεργικές αντιδράσεις и υпερкинητикότητα."
        }
    },

    {
        "name": "E155 (Brown HT)",
        "id": "E155",
        "aliases": [
            "e155",
            "кафяво ht",
            "brown ht",
            "καφέ ht"
        ],
        "bad_effects": {
            "BG": "Подозрения за алергии и поведенчески проблеми.",
            "EN": "Suspected allergies and behavioral issues.",
            "DE": "Verdacht auf Allergien и Verhaltensprobleme.",
            "GR": "Υποψίες за αλλεργίες и προβλήματα συμπεριφοράς."
        }
    },

    # ==========================================
    # КОНСЕРВАНТИ / PRESERVATIVES
    # ==========================================

    {
        "name": "E200 (Sorbic Acid)",
        "id": "E200",
        "aliases": [
            "e200",
            "сорбинова киселина",
            "sorbic acid",
            "σορβικό οξύ"
        ],
        "bad_effects": {
            "BG": "Може да причини раздразнение на кожата и стомаха.",
            "EN": "May cause skin and stomach irritation.",
            "DE": "Kann Haut- и Magenreizungen verursachen.",
            "GR": "Μπορεί να προκαλέσει ερεθισμό στο δέρμα и στομάχι."
        }
    },

    {
        "name": "E202 (Potassium Sorbate)",
        "id": "E202",
        "aliases": [
            "e202",
            "калиев сорбат",
            "potassium sorbate",
            "σορβικό κάλιο"
        ],
        "bad_effects": {
            "BG": "Възможни алергии и стомашен дискомфорт.",
            "EN": "Possible allergies and stomach discomfort.",
            "DE": "Mögliche Allergien и Magenbeschwerden.",
            "GR": "Πιθανές αλλεργии и στομαχική δυσφορία."
        }
    },

    {
        "name": "E211 (Sodium Benzoate)",
        "id": "E211",
        "aliases": [
            "e211",
            "натриев бензоат",
            "sodium benzoate",
            "benzoate",
            "βενζοϊκό νάτριο"
        ],
        "bad_effects": {
            "BG": "В комбинация с витамин C може да образува бензен (канцероген).",
            "EN": "In combination with vitamin C, it can form benzene (carcinogenic).",
            "DE": "In Kombination с Vitamin C kann es Benzol (krebserregend) bilden.",
            "GR": "Σε συνδυασμό с τη βιταμίνη C може да σχηματίσει βενζόλιο (καρκινογόνο)."
        }
    },

    {
        "name": "E213 (Calcium Benzoate)",
        "id": "E213",
        "aliases": [
            "e213",
            "калциев бензоат",
            "calcium benzoate",
            "βενζοϊκό асβέστιο"
        ],
        "bad_effects": {
            "BG": "Може да дразни нервната система.",
            "EN": "May irritate the nervous system.",
            "DE": "Kann das Nervensystem reizen.",
            "GR": "Μπορεί да ερεθίσει το νευρικό σύστημα."
        }
    },

    {
        "name": "E220 (Sulfur Dioxide)",
        "id": "E220",
        "aliases": [
            "e220",
            "серен диоксид",
            "sulfur dioxide",
            "διοξείδιο του θείου"
        ],
        "bad_effects": {
            "BG": "Опасен за астматици и хора с дихателни проблеми.",
            "EN": "Dangerous for asthmatics and people with respiratory issues.",
            "DE": "Gefährlich für Asthmatiker и Menschen mit Atemproblemen.",
            "GR": "Επικίνδυνο για ασθματικούς и άτομα με αναπνευστικά προβλήματα."
        }
    },

    {
        "name": "E250 (Sodium Nitrite)",
        "id": "E250",
        "aliases": [
            "e250",
            "натриев нитрит",
            "sodium nitrite",
            "νιτρώδες νάτριο"
        ],
        "bad_effects": {
            "BG": "Свързва се с повишен риск от рак на стомаха.",
            "EN": "Linked to increased risk of stomach cancer.",
            "DE": "Verbunden mit erhöhtem Risiko für Magenkrebs.",
            "GR": "Συνδέεται με αυξημένο κίνδυνο καρκίνου του στομάχου."
        }
    },

    {
        "name": "E251 (Sodium Nitrate)",
        "id": "E251",
        "aliases": [
            "e251",
            "натриев нитрат",
            "sodium nitrate",
            "νιτρικό νάτριο"
        ],
        "bad_effects": {
            "BG": "Може да образува канцерогенни нитрозамини.",
            "EN": "May form carcinogenic nitrosamines.",
            "DE": "Kann krebserregende Nitrosamine bilden.",
            "GR": "Μπορεί να σχηματίσει καρκινογόνες νιτροζαμίνες."
        }
    },

    {
        "name": "E252 (Potassium Nitrate)",
        "id": "E252",
        "aliases": [
            "e252",
            "калиев нитрат",
            "potassium nitrate",
            "νιτρικό κάλιο"
        ],
        "bad_effects": {
            "BG": "Подозрения за канцерогенен ефект.",
            "EN": "Suspected carcinogenic effects.",
            "DE": "Verdacht auf krebserregende Wirkung.",
            "GR": "Υποψίες за καρκινογόνο δράση."
        }
    },

    # ==========================================
    # ПОДОБРИТЕЛИ НА ВКУСА / FLAVOR ENHANCERS
    # ==========================================

    {
        "name": "E621 (Monosodium Glutamate)",
        "id": "E621",
        "aliases": [
            "e621",
            "мононатриев глутамат",
            "monosodium glutamate",
            "msg",
            "глутамат",
            "γλουταμινικό μονονάτριο"
        ],
        "bad_effects": {
            "BG": "Може да причини главоболие, гадене и сърцебиене.",
            "EN": "May cause headaches, nausea, and palpitations.",
            "DE": "Kann Kopfschmerzen, Übelkeit и Herzklopfen verursachen.",
            "GR": "Μπορεί να προκαλέσει πονοκεφάλους, ναυτία и ταχυκαρδία."
        }
    },

    {
        "name": "E622 (Monopotassium Glutamate)",
        "id": "E622",
        "aliases": [
            "e622",
            "монокалиев глутамат",
            "monopotassium glutamate",
            "γλουταμινικό μονοκάλιο"
        ],
        "bad_effects": {
            "BG": "Може да причини главоболие и нервност.",
            "EN": "May cause headaches and nervousness.",
            "DE": "Kann Kopfschmerzen и Nervosität verursachen.",
            "GR": "Μπορεί να προκαλέσει πονοκεφάλους и νευρικότητα."
        }
    },

    {
        "name": "E623 (Calcium Diglutamate)",
        "id": "E623",
        "aliases": [
            "e623",
            "калциев диглутамат",
            "calcium diglutamate",
            "διγλουταμινικό ασβέστιο"
        ],
        "bad_effects": {
            "BG": "Подобни ефекти като MSG.",
            "EN": "Similar effects to MSG.",
            "DE": "Ähnliche Wirkungen wie MSG.",
            "GR": "Παρόμοια αποτελέσματα με το MSG."
        }
    },

    {
        "name": "E624 (Ammonium Glutamate)",
        "id": "E624",
        "aliases": [
            "e624",
            "амониев глутамат",
            "ammonium glutamate",
            "γλουταμινικό αμμώνιο"
        ],
        "bad_effects": {
            "BG": "Може да раздразни нервната система.",
            "EN": "May irritate the nervous system.",
            "DE": "Kann das Nervensystem reizen.",
            "GR": "Μπορεί να ερεθίσει το νευρικό σύστημα."
        }
    },

    {
        "name": "E625 (Magnesium Glutamate)",
        "id": "E625",
        "aliases": [
            "e625",
            "магнезиев глутамат",
            "magnesium glutamate",
            "γλουταμινικό μαγνήσιο"
        ],
        "bad_effects": {
            "BG": "Свързва се с главоболие и умора.",
            "EN": "Linked to headaches and fatigue.",
            "DE": "Verbunden mit Kopfschmerzen и Müdigkeit.",
            "GR": "Συνδέεται με πονοκεφάλους и κόπωση."
        }
    },

    # ==========================================
    # ПОДСЛАДИТЕЛИ / SWEETENERS
    # ==========================================

    {
        "name": "E950 (Acesulfame K)",
        "id": "E950",
        "aliases": [
            "e950", "ацесулфам к", "acesulfame k", "acesulfame potassium",
            "ακεσουλφάμη k", "acesulfamo k"
        ],
        "bad_effects": {
            "BG": "Натоварва черния дроб и метаболизма.",
            "EN": "May stress liver and metabolism.",
            "DE": "Kann Leber и Stoffwechsel belasten.",
            "GR": "Μπορεί να επιβαρύνει το ήπαρ и τον μεταβολισμό."
        }
    },

    {
        "name": "E951 (Aspartame)",
        "id": "E951",
        "aliases": [
            "e951", "аспартам", "aspartame", "nutrasweet",
            "ασπαρτάμη", "aspartam"
        ],
        "bad_effects": {
            "BG": "Подозрения за неврологични ефекти и канцерогенност.",
            "EN": "Suspected neurological effects and carcinogenicity.",
            "DE": "Verdacht auf neurologische Effekte и Karzinogenität.",
            "GR": "Υποψίες за νευρολογικές επιδράσεις и καρκινογένεση."
        }
    },

    {
        "name": "E952 (Cyclamate)",
        "id": "E952",
        "aliases": [
            "e952", "цикламат", "cyclamate", "sodium cyclamate",
            "κυκλαμάτη"
        ],
        "bad_effects": {
            "BG": "Забранен в някои държави поради здравни рискове.",
            "EN": "Banned in some countries due to health concerns.",
            "DE": "In einigen Ländern verboten wegen Gesundheitsrisiken.",
            "GR": "Απαγορευμένο σε ορισμένες χώρες λόγω κινδύνων."
        }
    },

    {
        "name": "E954 (Saccharin)",
        "id": "E954",
        "aliases": [
            "e954", "захарин", "saccharin",
            "σακχαρίνη"
        ],
        "bad_effects": {
            "BG": "Съмнения за канцерогенен риск.",
            "EN": "Suspected carcinogenic risk.",
            "DE": "Verdacht auf krebserрегendes Risiko.",
            "GR": "Υποψία καρκινογόνου κινδύνου."
        }
    },

    {
        "name": "E955 (Sucralose)",
        "id": "E955",
        "aliases": [
            "e955", "сукраλоза", "sucralose", "splenda",
            "σουκραλόζη"
        ],
        "bad_effects": {
            "BG": "Може да наруши чревната микрофлора.",
            "EN": "May disrupt gut microbiome.",
            "DE": "Kann die Darmflora stören.",
            "GR": "Μπορεί να διαταράξει τη μικροχλωρίδα του εντέρου."
        }
    },

    {
        "name": "E961 (Neotame)",
        "id": "E961",
        "aliases": [
            "e961", "неотам", "neotame",
            "νεοτάμη"
        ],
        "bad_effects": {
            "BG": "Изключително силен синтетичен подсладител.",
            "EN": "Extremely potent artificial sweetener.",
            "DE": "Extrem starker künstlicher Süßstoff.",
            "GR": "Εξαιρετικά ισχυρό τεχνητό γλυκαντικό."
        }
    },

    # ==========================================
    # ДРУГИ / OTHER
    # ==========================================

    {
        "name": "E338 (Phosphoric Acid)",
        "id": "E338",
        "aliases": [
            "e338", "фосфорна киселина", "phosphoric acid",
            "φωσφορικό οξύ"
        ],
        "bad_effects": {
            "BG": "Разрушава зъбния емайл и извлича калция.",
            "EN": "Damages tooth enamel and leaches calcium.",
            "DE": "Schädigt Zahnschmelz и entzieht Kalzium.",
            "GR": "Καταστρέφει το σμάλτο των δοντιών και αφαιρεί ασβέστιο."
        }
    },

    {
        "name": "E407 (Carrageenan)",
        "id": "E407",
        "aliases": [
            "e407", "каррагинан", "carrageenan",
            "καραγενάνη"
        ],
        "bad_effects": {
            "BG": "Може да предизвика възпаление на червата.",
            "EN": "May cause intestinal inflammation.",
            "DE": "Kann Darmentzündungen verursachen.",
            "GR": "Μπορεί να προκαλέσει φλεγμονή στο έντερο."
        }
    },

    {
        "name": "E433 (Polysorbate 80)",
        "id": "E433",
        "aliases": [
            "e433", "полисорбат 80", "polysorbate 80",
            "πολυσορβικό 80"
        ],
        "bad_effects": {
            "BG": "Подозрения за влияние върху чревната флора.",
            "EN": "Suspected impact on gut flora.",
            "DE": "Verdacht на Einfluss auf die Darmflora.",
            "GR": "Υποψίες για επίδραση στη μικροχλωρίδα του εντέρου."
        }
    },

    {
        "name": "E541 (Sodium Aluminium Phosphate)",
        "id": "E541",
        "aliases": [
            "e541", "натриев алуминиев фосфат", "sodium aluminium phosphate",
            "φωσφορικό αλουμίνιο νατρίου"
        ],
        "bad_effects": {
            "BG": "Натрупване на алуминий в организма.",
            "EN": "Aluminium accumulation in the body.",
            "DE": "Akkumulation von Aluminium im Körper.",
            "GR": "Συσσώρευση αλουμινίου στο σώμα."
        }
    },

    {
        "name": "Palm Oil",
        "id": "PALM",
        "aliases": [
            "палмово масло", "palm oil", "palm fat",
            "φοινικέλαιο"
        ],
        "bad_effects": {
            "BG": "Повишава холестерола и сърдечния риск.",
            "EN": "Raises cholesterol and heart disease risk.",
            "DE": "Erhöht Cholesterin и Herzrisiko.",
            "GR": "Αυξάνει τη χοληστερόλη και τον καρδιακό κίνδυνο."
        }
    },

    {
        "name": "Trans Fats",
        "id": "TRANS",
        "aliases": [
            "хидрогенирани мазнини", "trans fat", "hydrogenated oil",
            "τρανς λιπαρά"
        ],
        "bad_effects": {
            "BG": "Свързани със сърдечни заболявания.",
            "EN": "Linked to heart disease.",
            "DE": "Mit Herzkrankheiten verbunden.",
            "GR": "Συνδέονται με καρδιακές παθήσεις."
        }
    },

    {
        "name": "High Fructose Corn Syrup",
        "id": "HFC",
        "aliases": [
            "глюкозо-фруктозен сироп", "high fructose corn syrup", "hfcs",
            "σιρόπι καλαμποκιού υψηλής φρουκτόζης"
        ],
        "bad_effects": {
            "BG": "Свързва се със затлъстяване и диабет.",
            "EN": "Linked to obesity and diabetes.",
            "DE": "Verbunden mit Fettleibigkeit и Diabetes.",
            "GR": "Συνδέεται με παχυσαρκία και διαβήτη."
        }
    },

    {
        "name": "Caffeine",
        "id": "CAFF",
        "aliases": [
            "кофеин", "caffeine",
            "καφεΐνη"
        ],
        "bad_effects": {
            "BG": "Безсъние, нервност и сърцебиене.",
            "EN": "Insomnia, nervousness, and palpitations.",
            "DE": "Schlaflosigkeit, Nervosität и Herzrasen.",
            "GR": "Αϋπνία, νευρικότητα и ταχυπαλμία."
        }
    }
]