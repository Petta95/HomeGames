"""Nomi corretti dei soggetti di PettaQuiz e soggetti nuovi da scaricare da Wikipedia.
Formato dei nuovi: (risposta, "lingua:Titolo pagina Wikipedia" o lista di alternative, [extra])."""

# --- correzioni dei nomi dei file di PettaQuiz ---
FIX = {
    "celebrita": {
        "Arnold Schwarznegger": "Arnold Schwarzenegger", "Beyonce": "Beyoncé", "Cara Delevigne": "Cara Delevingne",
        "Drew Barrimore": "Drew Barrymore", "Elle Degeneres": "Ellen DeGeneres", "Federico Lucia": "Fedez",
        "Gigi dagostino": "Gigi D'Agostino", "Gordon Ramsey": "Gordon Ramsay", "Kim Kardashan": "Kim Kardashian",
        "Leo di Caprio": "Leonardo DiCaprio", "Liam Hemswort": "Liam Hemsworth", "MJ": "Michael Jackson",
        "Mark Walhberg": "Mark Wahlberg", "Mark Zurkemberg": "Mark Zuckerberg", "Marylin Monroe": "Marilyn Monroe",
        "Matthew Mcconaughey": "Matthew McConaughey", "Milly Bobby Brown": "Millie Bobby Brown", "Nicky Minaj": "Nicki Minaj",
        "Penelope Cruz": "Penélope Cruz", "Raul Bova": "Raoul Bova", "Robert Downey Jr": "Robert Downey Jr.",
        "Samuel Jackson": "Samuel L. Jackson", "Steve O": "Steve-O", "Timothee Chalamet": "Timothée Chalamet",
        "Tupac": "Tupac Shakur", "Ursula Corbero": "Úrsula Corberó", "Zack Efron": "Zac Efron",
    },
    "film": {
        "Amici Amanti e": "Amici, amanti e...", "Anarchia la notte del giudizio": "Anarchia - La notte del giudizio",
        "Asilo dei Papà": "L'asilo dei papà", "Bugs Life": "A Bug's Life", "Cacciatore di Taglie": "Il cacciatore di taglie",
        "Cigno Nero": "Il cigno nero", "Django": "Django Unchained", "Hilary Duff da liceale a popstar": "Lizzie McGuire - Da liceale a popstar",
        "Indipendence Day": "Independence Day", "Kickass": "Kick-Ass", "Man in Black": "Men in Black",
        "Mamma ho Perso l'Aereo": "Mamma, ho perso l'aereo", "Matilde sei Mitica": "Matilda 6 mitica",
        "Mordecai": "Regular Show", "Mr & Mrs Smith": "Mr. & Mrs. Smith", "Red & Toby": "Red e Toby - Nemiciamici",
        "Ricerca della Felicità": "La ricerca della felicità", "Sognando Beckam": "Sognando Beckham",
        "Spiderman": "Spider-Man", "Star Wars 2": "Star Wars: L'attacco dei cloni",
        "Tesoro mi si sono Ristretti i Ragazzi": "Tesoro, mi si sono ristretti i ragazzi", "TomorrowLand": "Tomorrowland",
        "Trascendence": "Transcendence", "Il Signore Degli Anelli": "Il Signore degli Anelli",
        "Notte Prima Degli Esami": "Notte prima degli esami", "Un'Impresa da Dio": "Un'impresa da Dio",
    },
    "citta": {
        "Aix En Provence": "Aix-en-Provence", "Calcutta": "Calcutta", "Città Del Capo": "Città del Capo",
        "Città Del Messico": "Città del Messico", "Havana": "L'Avana", "Lido Nazioni": "Lido delle Nazioni",
        "Monaco Di Baviera": "Monaco di Baviera", "Principato Di Monaco": "Principato di Monaco",
        "Rio De Janeiro": "Rio de Janeiro", "Shangai": "Shanghai", "Shenzen": "Shenzhen",
    },
    "animali": {
        "Cavalier-king": "Cavalier King Charles Spaniel", "Cincilla": "Cincillà", "Diavolo-della-tasmania": "Diavolo della Tasmania",
        "Emu": "Emù", "Ossa": "Fossa", "Porcellino-india": "Porcellino d'India", "Varano-komodo": "Varano di Komodo",
    },
}

# --- piatti di PettaQuiz (file paese_piatto) ---
PAESI = {
    "albania": "Albania", "argentina": "Argentina", "australia": "Australia", "austria": "Austria", "belgio": "Belgio",
    "brasile": "Brasile", "canada": "Canada", "chile": "Cile", "cina": "Cina", "corea_del_sud": "Corea del Sud",
    "egitto": "Egitto", "francia": "Francia", "germania": "Germania", "giappone": "Giappone", "grecia": "Grecia",
    "india": "India", "inghilterra": "Inghilterra", "israele": "Israele", "italia": "Italia", "kenya": "Kenya",
    "marocco": "Marocco", "messico": "Messico", "olanda": "Paesi Bassi", "peru": "Perù", "portogallo": "Portogallo",
    "russia": "Russia", "spagna": "Spagna", "svezia": "Svezia", "svizzera": "Svizzera", "thailandia": "Thailandia",
    "turchia": "Turchia", "ucraina": "Ucraina", "ungheria": "Ungheria", "usa": "Stati Uniti", "vietnam": "Vietnam",
}
CIBO_NOMI = {
    "byrek": "Byrek", "asado": "Asado", "pavlova": "Pavlova", "wiener_schnitzel": "Wiener Schnitzel", "waffle": "Waffle",
    "fejolata": "Feijoada", "poutine": "Poutine", "curanto": "Curanto", "anatra_pechinese": "Anatra alla pechinese",
    "kimchi": "Kimchi", "koshari": "Koshari", "ratatouille": "Ratatouille", "currywurst": "Currywurst", "gyoza": "Gyoza",
    "takoyaki": "Takoyaki", "tzatziki": "Tzatziki", "pollo_tandoori": "Pollo tandoori", "fish_and_chips": "Fish and chips",
    "falafel": "Falafel", "lasagna": "Lasagne", "tiramisu": "Tiramisù", "vitello_tonnato": "Vitello tonnato",
    "ugali": "Ugali", "couscous": "Couscous", "taco": "Tacos", "stamppot": "Stamppot", "ceviche": "Ceviche",
    "pasta_di_belem": "Pastel de Belém", "pelmeni": "Pelmeni", "paella": "Paella", "meatballs": "Köttbullar (polpette svedesi)",
    "fonduta": "Fonduta", "pad_thai": "Pad thai", "baklava": "Baklava", "borscht": "Boršč", "gulash": "Gulasch",
    "apple_pie": "Apple pie", "mac_and_cheese": "Mac and cheese", "goi_cuon": "Gỏi cuốn (involtini vietnamiti)", "pho": "Phở",
}

# --- titoli Wikipedia per sostituire le immagini piccole di PettaQuiz ---
TITOLI = {
    "celebrita": {
        "Chris Evans": "en:Chris Evans (actor)", "Fedez": "it:Fedez",
        "Prince": "en:Prince (musician)", "Drake": "en:Drake (musician)", "Michael Jordan": "en:Michael Jordan",
    },
    "citta": {},
    "cibo": {"Feijoada": "en:Feijoada"},
}

NUOVI = {
    "celebrita": [
        ("Zendaya", "en:Zendaya"), ("Tom Holland", "en:Tom Holland"), ("Billie Eilish", "en:Billie Eilish"),
        ("Dua Lipa", "en:Dua Lipa"), ("Harry Styles", "en:Harry Styles"), ("Ed Sheeran", "en:Ed Sheeran"),
        ("The Weeknd", "en:The Weeknd"), ("Bad Bunny", "en:Bad Bunny"), ("Shakira", "en:Shakira"),
        ("Selena Gomez", "en:Selena Gomez"), ("Justin Bieber", "en:Justin Bieber"), ("Eminem", "en:Eminem"),
        ("Olivia Rodrigo", "en:Olivia Rodrigo"), ("Sabrina Carpenter", "en:Sabrina Carpenter"), ("Keanu Reeves", "en:Keanu Reeves"),
        ("Ryan Reynolds", "en:Ryan Reynolds"), ("Chris Hemsworth", "en:Chris Hemsworth"), ("Cillian Murphy", "en:Cillian Murphy"),
        ("Florence Pugh", "en:Florence Pugh"), ("Anya Taylor-Joy", "en:Anya Taylor-Joy"), ("Austin Butler", "en:Austin Butler"),
        ("Cristiano Ronaldo", "en:Cristiano Ronaldo"), ("Lionel Messi", "en:Lionel Messi"), ("Kylian Mbappé", "en:Kylian Mbappé"),
        ("Zlatan Ibrahimović", "en:Zlatan Ibrahimović"), ("Gianluigi Buffon", "en:Gianluigi Buffon"), ("Jannik Sinner", "en:Jannik Sinner"),
        ("Novak Djokovic", "en:Novak Djokovic"), ("Valentino Rossi", "en:Valentino Rossi"), ("Lewis Hamilton", "en:Lewis Hamilton"),
        ("Usain Bolt", "en:Usain Bolt"), ("LeBron James", "en:LeBron James"), ("Elon Musk", "en:Elon Musk"),
        ("Barack Obama", "en:Barack Obama"), ("Papa Francesco", "en:Pope Francis"), ("Sophia Loren", "en:Sophia Loren"),
        ("Pierfrancesco Favino", "it:Pierfrancesco Favino"), ("Paola Cortellesi", "it:Paola Cortellesi"),
        ("Laura Pausini", "it:Laura Pausini"), ("Vasco Rossi", "it:Vasco Rossi"), ("Jovanotti", "it:Jovanotti"),
        ("Elodie", "it:Elodie"), ("Damiano David", "it:Damiano David"), ("Chiara Ferragni", "it:Chiara Ferragni"),
        ("Fiorello", "it:Rosario Fiorello"), ("Gerry Scotti", "it:Gerry Scotti"), ("Maria De Filippi", "it:Maria De Filippi"),
        ("Belén Rodríguez", "it:Belén Rodríguez"), ("Khaby Lame", "en:Khaby Lame"), ("Lady Diana", "en:Diana, Princess of Wales"),
    ],
    "animali": [
        ("Okapi", "it:Okapia johnstoni"), ("Quokka", "it:Setonix brachyurus"), ("Fennec", "it:Vulpes zerda"),
        ("Panda rosso", "it:Ailurus fulgens"), ("Axolotl", "it:Ambystoma mexicanum"), ("Lamantino", "en:Manatee"),
        ("Pesce palla", "en:Tetraodontidae"), ("Pellicano", "en:Pelican"), ("Fenicottero", "en:Flamingo"),
        ("Tasso", "en:European badger"), ("Riccio", "en:European hedgehog"), ("Vombato", "en:Common wombat"),
        ("Casuario", "en:Southern cassowary"), ("Gaviale", "en:Gharial"), ("Camaleonte", "en:Veiled chameleon"),
        ("Tarsio", "en:Philippine tarsier"), ("Aye-aye", "en:Aye-aye"), ("Nasica", "en:Proboscis monkey"),
        ("Volpe artica", "en:Arctic fox"), ("Bue muschiato", "en:Muskox"), ("Tricheco", "en:Walrus"),
        ("Pulcinella di mare", "en:Atlantic puffin"), ("Ara giacinto", "en:Hyacinth macaw"), ("Kakapo", "en:Kākāpō"),
        ("Gufo reale", "en:Eurasian eagle-owl"), ("Upupa", "en:Eurasian hoopoe"), ("Procione", "en:Raccoon"),
        ("Moffetta", "en:Striped skunk"), ("Beluga", "en:Beluga whale"), ("Pesce luna", "en:Ocean sunfish"),
        ("Polpo", "en:Common octopus"), ("Granchio del cocco", "en:Coconut crab"), ("Tarantola", ["en:Brachypelma hamorii", "en:Tarantula"]),
        ("Coccinella", "en:Coccinella septempunctata"), ("Leopardo delle nevi", "en:Snow leopard"), ("Ghepardo", "en:Cheetah"),
        ("Orango", "en:Bornean orangutan"), ("Koala", "en:Koala"), ("Iguana", "en:Green iguana"), ("Pavone", "en:Indian peafowl"),
    ],
    "citta": [
        ("Venezia", "en:Venice"), ("Bari", "en:Bari"), 
        ("Trieste", "en:Trieste"), ("Matera", "en:Matera"), ("Pisa", "en:Pisa"), ("Lucca", "en:Lucca"),
        ("Parma", "en:Parma"), ("Siracusa", "en:Syracuse, Sicily"), ("San Francisco", "en:San Francisco"), ("Chicago", "en:Chicago"),
        ("Sydney", "en:Sydney"), ("Vancouver", "en:Vancouver"), ("Boston", "en:Boston"), ("Montréal", "en:Montreal"),
        ("San Paolo", "en:São Paulo"), ("Cusco", "en:Cusco"), ("Bruges", "en:Bruges"), ("Salisburgo", "en:Salzburg"),
        ("Granada", "en:Alhambra"), ("Hanoi", "en:Hanoi"), ("Doha", "en:Doha"),
        ("Edimburgo", "en:Edinburgh"), ("Helsinki", "en:Helsinki"),
        ("Bergen", "en:Bergen"), ("Sarajevo", "en:Sarajevo"), ("Petra", "en:Petra"),
    ],
    "cibo": [
        ("Pizza margherita", "en:Pizza Margherita", "Italia"), ("Spaghetti alla carbonara", "en:Carbonara", "Italia"),
        ("Arancini", "en:Arancini", "Italia"), ("Cannoli", "en:Cannoli", "Italia"), ("Sushi", "en:Sushi", "Giappone"),
        ("Ramen", "en:Ramen", "Giappone"), ("Dim sum", "en:Dim sum", "Cina"), ("Bibimbap", "en:Bibimbap", "Corea del Sud"),
        ("Biryani", "en:Biryani", "India"), ("Churros", "en:Churro", "Spagna"), ("Tortilla de patatas", "en:Spanish omelette", "Spagna"),
        ("Croissant", "en:Croissant", "Francia"), ("Crème brûlée", "en:Crème brûlée", "Francia"), ("Quiche lorraine", "en:Quiche", "Francia"),
        ("Moules frites", "en:Moules-frites", "Belgio"), ("Brezel", "en:Pretzel", "Germania"), ("Rösti", "en:Rösti", "Svizzera"),
        ("Moussaka", "en:Moussaka", "Grecia"), ("Gyros", "en:Gyros", "Grecia"), ("Döner kebab", "en:Doner kebab", "Turchia"),
        ("Hummus", "en:Hummus", "Libano"), ("Guacamole", "en:Guacamole", "Messico"), ("Hamburger", "en:Hamburger", "Stati Uniti"),
        ("Pancake", "en:Pancake", "Stati Uniti"), ("Pierogi", "en:Pierogi", "Polonia"), ("Blini", "en:Blini", "Russia"),
        ("Haggis", "en:Haggis", "Scozia (Regno Unito)"), ("Full English breakfast", "en:Full breakfast", "Inghilterra"),
        ("Bacalhau à Brás", "en:Bacalhau à Brás", "Portogallo"), ("Brigadeiro", "en:Brigadeiro", "Brasile"),
        ("Empanadas", "en:Empanada", "Argentina"), ("Jerk chicken", "en:Jamaican jerk spice", "Giamaica"),
        ("Injera", "en:Injera", "Etiopia"), ("Jollof rice", "en:Jollof rice", "Nigeria"), ("Nasi goreng", "en:Nasi goreng", "Indonesia"),
        ("Poke", "en:Poke (dish)", "Stati Uniti (Hawaii)"), ("Sachertorte", "en:Sachertorte", "Austria"), ("Smørrebrød", "en:Smørrebrød", "Danimarca"),
        ("Bao", "en:Baozi", "Cina"), ("Tom yum", "en:Tom yum", "Thailandia"),
    ],
}

# --- personaggi storici (nella categoria Celebrità) ---
NUOVI["celebrita"] += [
    ("Napoleone Bonaparte", "en:Napoleon"), ("Albert Einstein", "en:Albert Einstein"), ("Frida Kahlo", "en:Frida Kahlo"),
    ("Mahatma Gandhi", "en:Mahatma Gandhi"), ("Leonardo da Vinci", "en:Leonardo da Vinci"), ("Galileo Galilei", "en:Galileo Galilei"),
    ("Abraham Lincoln", "en:Abraham Lincoln"), ("Winston Churchill", "en:Winston Churchill"), ("Martin Luther King", "en:Martin Luther King Jr."),
    ("Che Guevara", "en:Che Guevara"), ("Giuseppe Garibaldi", "en:Giuseppe Garibaldi"), ("Dante Alighieri", "en:Dante Alighieri"),
    ("Michelangelo", "en:Michelangelo"), ("Wolfgang Amadeus Mozart", "en:Wolfgang Amadeus Mozart"), ("Ludwig van Beethoven", "en:Ludwig van Beethoven"),
    ("Charles Darwin", "en:Charles Darwin"), ("Isaac Newton", "en:Isaac Newton"), ("Marie Curie", "en:Marie Curie"),
    ("Nikola Tesla", "en:Nikola Tesla"), ("Regina Elisabetta II", "en:Elizabeth II"), ("Madre Teresa di Calcutta", "en:Mother Teresa"),
    ("Karl Marx", "en:Karl Marx"), ("Sigmund Freud", "en:Sigmund Freud"), ("Vincent van Gogh", "en:Vincent van Gogh"),
    ("Pablo Picasso", "en:Pablo Picasso"), ("Salvador Dalí", "en:Salvador Dalí"), ("Charlie Chaplin", "en:Charlie Chaplin"),
    ("Giovanni Falcone", "en:Giovanni Falcone"), ("Papa Giovanni Paolo II", "en:Pope John Paul II"), ("John F. Kennedy", "en:John F. Kennedy"),
    ("Fidel Castro", "en:Fidel Castro"), ("William Shakespeare", "en:William Shakespeare"), ("Guglielmo Marconi", "en:Guglielmo Marconi"),
    ("Rita Levi-Montalcini", "en:Rita Levi-Montalcini"), ("Enzo Ferrari", "en:Enzo Ferrari"), ("Audrey Hepburn", "en:Audrey Hepburn"),
    ("Cristoforo Colombo", "en:Christopher Columbus"), ("Giuseppe Verdi", "en:Giuseppe Verdi"), ("Alessandro Volta", "en:Alessandro Volta"),
    ("Thomas Edison", "en:Thomas Edison"),
]

# --- bandiere del mondo: (nome, "flag:codice ISO", continente) da flagcdn.com ---
_B = {
    "Europa": "it Italia|fr Francia|de Germania|es Spagna|pt Portogallo|gb Regno Unito|ie Irlanda|nl Paesi Bassi|be Belgio|lu Lussemburgo|ch Svizzera|at Austria|"
              "dk Danimarca|se Svezia|no Norvegia|fi Finlandia|is Islanda|ee Estonia|lv Lettonia|lt Lituania|pl Polonia|cz Repubblica Ceca|sk Slovacchia|"
              "hu Ungheria|si Slovenia|hr Croazia|ba Bosnia ed Erzegovina|rs Serbia|me Montenegro|al Albania|mk Macedonia del Nord|gr Grecia|bg Bulgaria|"
              "ro Romania|md Moldavia|ua Ucraina|by Bielorussia|ru Russia|mt Malta|cy Cipro|mc Monaco|sm San Marino|va Città del Vaticano|ad Andorra|li Liechtenstein|"
              "xk Kosovo|gb-sct Scozia|gb-wls Galles",
    "Asia": "cn Cina|jp Giappone|kr Corea del Sud|kp Corea del Nord|in India|pk Pakistan|bd Bangladesh|lk Sri Lanka|np Nepal|bt Bhutan|mv Maldive|"
            "th Thailandia|vn Vietnam|kh Cambogia|la Laos|mm Myanmar|my Malesia|sg Singapore|id Indonesia|ph Filippine|tl Timor Est|bn Brunei|mn Mongolia|"
            "kz Kazakistan|uz Uzbekistan|tm Turkmenistan|kg Kirghizistan|tj Tagikistan|af Afghanistan|ir Iran|iq Iraq|sy Siria|lb Libano|il Israele|ps Palestina|"
            "jo Giordania|sa Arabia Saudita|ye Yemen|om Oman|ae Emirati Arabi Uniti|qa Qatar|bh Bahrein|kw Kuwait|tr Turchia|ge Georgia|am Armenia|az Azerbaigian|tw Taiwan",
    "Africa": "eg Egitto|ma Marocco|dz Algeria|tn Tunisia|ly Libia|sd Sudan|ss Sudan del Sud|et Etiopia|er Eritrea|dj Gibuti|so Somalia|ke Kenya|ug Uganda|"
              "tz Tanzania|rw Ruanda|bi Burundi|cd Repubblica Democratica del Congo|cg Repubblica del Congo|ga Gabon|cm Camerun|ng Nigeria|ne Niger|td Ciad|"
              "cf Repubblica Centrafricana|gh Ghana|ci Costa d'Avorio|bf Burkina Faso|ml Mali|sn Senegal|gm Gambia|gw Guinea-Bissau|gn Guinea|sl Sierra Leone|"
              "lr Liberia|tg Togo|bj Benin|mr Mauritania|cv Capo Verde|gq Guinea Equatoriale|st São Tomé e Príncipe|ao Angola|zm Zambia|zw Zimbabwe|mw Malawi|"
              "mz Mozambico|na Namibia|bw Botswana|za Sudafrica|ls Lesotho|sz Eswatini|mg Madagascar|mu Mauritius|sc Seychelles|km Comore",
    "America": "us Stati Uniti|ca Canada|mx Messico|gt Guatemala|bz Belize|hn Honduras|sv El Salvador|ni Nicaragua|cr Costa Rica|pa Panama|cu Cuba|jm Giamaica|"
               "ht Haiti|do Repubblica Dominicana|bs Bahamas|bb Barbados|tt Trinidad e Tobago|dm Dominica|lc Santa Lucia|vc Saint Vincent e Grenadine|gd Grenada|"
               "ag Antigua e Barbuda|kn Saint Kitts e Nevis|co Colombia|ve Venezuela|gy Guyana|sr Suriname|ec Ecuador|pe Perù|bo Bolivia|br Brasile|py Paraguay|"
               "uy Uruguay|ar Argentina|cl Cile|pr Porto Rico|gl Groenlandia",
    "Oceania": "au Australia|nz Nuova Zelanda|pg Papua Nuova Guinea|fj Figi|sb Isole Salomone|vu Vanuatu|ws Samoa|to Tonga|ki Kiribati|tv Tuvalu|nr Nauru|"
               "pw Palau|fm Micronesia|mh Isole Marshall",
}
NUOVI["bandiere"] = [(item.split(" ", 1)[1], "flag:" + item.split(" ", 1)[0], cont)
                     for cont, lst in _B.items() for item in lst.split("|")]

# --- stato di ogni città (secondo punto in gioco) ---
_S = {
    "Italia": "Bologna|Bolzano|Firenze|Genova|Lido delle Nazioni|Milano|Modena|Napoli|Portofino|Roma|Sestola|Siena|Torino|Verona|"
              "Venezia|Bari|Trieste|Matera|Pisa|Lucca|Parma|Siracusa",
    "Stati Uniti": "Atlanta|Denver|Detroit|Las Vegas|Los Angeles|Miami|New Orleans|New York|Seattle|San Francisco|Chicago|Boston",
    "Francia": "Aix-en-Provence|Lione|Marsiglia|Nizza|Parigi", "Germania": "Amburgo|Berlino|Francoforte|Monaco di Baviera",
    "Spagna": "Barcellona|Madrid|Siviglia|Granada", "Regno Unito": "Edimburgo|Londra|Manchester", "Cina": "Hong Kong|Macao|Pechino|Shanghai|Shenzhen",
    "Giappone": "Kyoto|Osaka|Tokyo", "India": "Calcutta|Mumbai", "Emirati Arabi Uniti": "Abu Dhabi|Dubai", "Paesi Bassi": "Amsterdam",
    "Grecia": "Atene", "Thailandia": "Bangkok", "Slovenia": "Bled", "Colombia": "Bogota", "Belgio": "Bruxelles|Bruges", "Ungheria": "Budapest",
    "Argentina": "Buenos Aires", "Marocco": "Casablanca|Marrakech", "Moldavia": "Chisinau", "Sudafrica": "Città del Capo|Johannesburg",
    "Messico": "Città del Messico", "Danimarca": "Copenaghen", "Polonia": "Cracovia|Varsavia", "Irlanda": "Dublino", "Croazia": "Dubrovnik",
    "Israele / Palestina": "Gerusalemme", "Israele": "Tel Aviv", "Cuba": "L'Avana", "Egitto": "Il Cairo", "Turchia": "Istanbul", "Malesia": "Kuala Lumpur",
    "Arabia Saudita": "La Mecca", "Bolivia": "La Paz", "Portogallo": "Lisbona|Porto", "Australia": "Melbourne|Sydney", "Russia": "Mosca|San Pietroburgo",
    "Kenya": "Nairobi", "Norvegia": "Oslo|Bergen", "Panama": "Panama City", "Repubblica Ceca": "Praga", "Monaco": "Principato di Monaco",
    "Islanda": "Reykjavik", "Lettonia": "Riga", "Brasile": "Rio de Janeiro|San Paolo", "Corea del Sud": "Seoul", "Singapore": "Singapore",
    "Bulgaria": "Sofia", "Svezia": "Stoccolma", "Estonia": "Tallinn", "Canada": "Toronto|Vancouver|Montréal", "Malta": "Valletta", "Albania": "Valona",
    "Austria": "Vienna|Salisburgo", "Svizzera": "Zurigo", "Perù": "Cusco", "Vietnam": "Hanoi", "Qatar": "Doha", "Finlandia": "Helsinki",
    "Bosnia ed Erzegovina": "Sarajevo", "Giordania": "Petra",
}
STATO_CITTA = {c: stato for stato, lst in _S.items() for c in lst.split("|")}

# --- tetto per categoria: i nuovi si aggiungono finché non si arriva a questo numero ---
TARGET = {"celebrita": 300, "citta": 150, "animali": 150, "cibo": 100}

# --- seconda ondata (dicembre 2026); qualche riserva in più se un download fallisce ---
NUOVI["celebrita"] += [
    ("Meryl Streep", "en:Meryl Streep"), ("Denzel Washington", "en:Denzel Washington"), ("Al Pacino", "en:Al Pacino"),
    ("Clint Eastwood", "en:Clint Eastwood"), ("Jason Momoa", "en:Jason Momoa"), ("Gal Gadot", "en:Gal Gadot"),
    ("Henry Cavill", "en:Henry Cavill"), ("Keira Knightley", "en:Keira Knightley"), ("Jack Nicholson", "en:Jack Nicholson"),
    ("Freddie Mercury", "en:Freddie Mercury"), ("Elvis Presley", "en:Elvis Presley"), ("John Lennon", "en:John Lennon"),
    ("Bob Marley", "en:Bob Marley"), ("Mick Jagger", "en:Mick Jagger"), ("Rafael Nadal", "en:Rafael Nadal"),
    ("Diego Armando Maradona", "en:Diego Maradona"), ("Pelé", "en:Pelé"), ("Roberto Baggio", "en:Roberto Baggio"),
]
NUOVI["citta"] += [
    ("Bergamo", "en:Bergamo", "Italia"), ("Padova", "en:Padua", "Italia"), ("Lecce", "en:Lecce", "Italia"),
    ("Perugia", "en:Perugia", "Italia"), ("Assisi", "en:Assisi", "Italia"), ("Amalfi", "en:Amalfi", "Italia"),
    ("Taormina", "en:Taormina", "Italia"), ("Washington", "en:Washington, D.C.", "Stati Uniti"), ("Lima", "en:Lima", "Perù"),
    ("Québec", "en:Quebec City", "Canada"), ("Nuova Delhi", "en:New Delhi", "India"), ("Jaipur", "en:Jaipur", "India"),
    ("Giacarta", "en:Jakarta", "Indonesia"), ("Taipei", "en:Taipei", "Taiwan"), ("Kathmandu", "en:Kathmandu", "Nepal"),
    ("Auckland", "en:Auckland", "Nuova Zelanda"), ("Honolulu", "en:Honolulu", "Stati Uniti"), ("Bilbao", "en:Guggenheim Museum Bilbao", "Spagna"),
    ("Ginevra", "en:Geneva", "Svizzera"), ("Lucerna", "en:Chapel Bridge", "Svizzera"), ("Bordeaux", "en:Bordeaux", "Francia"),
    ("Strasburgo", "en:Strasbourg", "Francia"), ("Colonia", "en:Cologne", "Germania"), ("Dresda", "en:Dresden", "Germania"),
    ("Liverpool", "en:Liverpool", "Regno Unito"), ("Lubiana", "en:Ljubljana", "Slovenia"), ("Bucarest", "en:Bucharest", "Romania"),
    ("Salonicco", "en:Thessaloniki", "Grecia"), ("Bratislava", "en:Bratislava", "Slovacchia"), ("Santiago del Cile", "en:Santiago", "Cile"),
    ("Manila", "en:Manila", "Filippine"), ("Como", "en:Como", "Italia"),
]
NUOVI["animali"] += [
    ("Lupo", "en:Wolf"), ("Giraffa", "en:Giraffe"), ("Ippopotamo", "en:Hippopotamus"), ("Rinoceronte", "en:White rhinoceros"),
    ("Gorilla", "en:Western gorilla"), ("Orso polare", "en:Polar bear"), ("Pinguino imperatore", "en:Emperor penguin"),
    ("Delfino", "en:Common bottlenose dolphin"), ("Canguro", "en:Red kangaroo"), ("Tigre", "en:Tiger"),
    ("Scimpanzé", "en:Chimpanzee"), ("Zebra", "en:Plains zebra"), ("Lama", "en:Llama"), ("Panda gigante", "en:Giant panda"),
]
NUOVI["cibo"] += [
    ("Risotto alla milanese", "en:Risotto alla milanese", "Italia"), ("Piadina", "en:Piadina", "Italia"),
    ("Croque monsieur", "en:Croque monsieur", "Francia"), ("Macaron", "en:Macaron", "Francia"), ("Gazpacho", "en:Gazpacho", "Spagna"),
    ("Bratwurst", "en:Bratwurst", "Germania"), ("Shakshuka", "en:Shakshouka", "Tunisia"), ("Tajine", "en:Tajine", "Marocco"),
    ("Samosa", "en:Samosa", "India"), ("Butter chicken", "en:Butter chicken", "India"), ("Tempura", "en:Tempura", "Giappone"),
    ("Okonomiyaki", "en:Okonomiyaki", "Giappone"), ("Mochi", "en:Daifuku", "Giappone"), ("Chow mein", "en:Chow mein", "Cina"),
    ("Bánh mì", "en:Bánh mì", "Vietnam"), ("Laksa", "en:Laksa", "Malesia"), ("Satay", "en:Satay", "Indonesia"),
    ("Burrito", "en:Burrito", "Messico"), ("Chili con carne", "en:Chili con carne", "Stati Uniti"), ("Hot dog", "en:Hot dog", "Stati Uniti"),
    ("Pão de queijo", "en:Pão de queijo", "Brasile"), ("Alfajores", "en:Alfajor", "Argentina"), ("Arepa", "en:Arepa", "Venezuela"),
    ("Tabbouleh", "en:Tabbouleh", "Libano"), ("Francesinha", "en:Francesinha", "Portogallo"), ("Irish stew", "en:Irish stew", "Irlanda"),
]
