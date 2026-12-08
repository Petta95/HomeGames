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

# --- loghi e marchi: solo il simbolo, senza scritte (file di Wikimedia Commons) ---
# (nome, "file:Nome file", settore); LOGO_CROP ritaglia la parte con la scritta (frazioni x0, y0, x1, y1)
NUOVI["loghi"] = [
    ('Apple', 'file:Apple logo black.svg', 'Tecnologia'),
    ('Nike', 'file:Logo NIKE.svg', 'Moda e sport'),
    ('Air Jordan', 'file:Air Jordan.jpg', 'Moda e sport'),
    ("McDonald's", "file:McDonald's Golden Arches.svg", 'Cibo e bevande'),
    ('Audi', 'file:Audi-Logo 2016.svg', 'Auto'),
    ('Volkswagen', 'file:Volkswagen logo 2019.svg', 'Auto'),
    ('Toyota', 'file:Toyota Symbol.svg', 'Auto'),
    ('Citroën', 'file:Logo-citroen-1919.png', 'Auto'),
    ('Tesla', 'file:Tesla T symbol.svg', 'Auto'),
    ('Opel', 'file:Opel Logo 2021.svg', 'Auto'),
    ('Mitsubishi', 'file:Mitsubishi logo.svg', 'Auto'),
    ('Subaru', 'file:Subaru logo (transparent).svg', 'Auto'),
    ('Mazda', 'file:Mazda logo 2024 (vertical).svg', 'Auto'),
    ('Chevrolet', 'file:Chevrolet simple logo.svg', 'Auto'),
    ('Maserati', 'file:Maserati logo 2.svg', 'Auto'),
    ('X (ex Twitter)', 'file:X logo 2023.svg', 'App e social'),
    ('Twitter', 'file:Logo of Twitter.svg', 'App e social'),
    ('Instagram', 'file:Instagram.svg', 'App e social'),
    ('Facebook', 'file:2023 Facebook icon.svg', 'App e social'),
    ('WhatsApp', 'file:WhatsApp Logo green.svg', 'App e social'),
    ('YouTube', 'file:YouTube full-color icon (2024).svg', 'App e social'),
    ('Spotify', 'file:Spotify logo without text.svg', 'App e social'),
    ('Netflix', 'file:Netflix 2016 N logo.svg', 'Streaming e TV'),
    ('Google', 'file:Google "G" logo.svg', 'Tecnologia'),
    ('Windows', 'file:Windows logo - 2012.svg', 'Tecnologia'),
    ('Pinterest', 'file:Pinterest.svg', 'App e social'),
    ('Telegram', 'file:Telegram 2019 Logo.svg', 'App e social'),
    ('LinkedIn', 'file:LinkedIn icon.svg', 'App e social'),
    ('Airbnb', 'file:Airbnb Logo Bélo.svg', 'App e social'),
    ('PlayStation', 'file:PlayStation logo and wordmark.svg', 'Videogiochi'),
    ('Xbox', 'file:Xbox logo (2019).svg', 'Videogiochi'),
    ('Adidas', 'file:Adidas 2022 logo.svg', 'Moda e sport'),
    ('Reebok', 'file:Reebok red logo.svg', 'Moda e sport'),
    ('Converse', 'file:Converse logo.svg', 'Moda e sport'),
    ('Gucci', 'file:1960s Gucci Logo.svg', 'Moda e lusso'),
    ('Louis Vuitton', 'file:LV Monogram.svg', 'Moda e lusso'),
    ('Mastercard', 'file:Mastercard 2019 logo.svg', 'Finanza'),
    ('PayPal', 'file:PayPal 2024 (Icon).svg', 'Finanza'),
    ('Pizza Hut', 'file:Pizza Hut international logo, 2008–2016.svg', 'Cibo e bevande'),
    ('Rolex', 'file:Logo da Rolex.png', 'Moda e lusso'),
    ('Honda', 'file:Honda Logo.svg', 'Moto'),
    ('Suzuki', 'file:Suzuki logo 2025.svg', 'Moto'),
    ('Olimpiadi', 'file:Olympic rings without rims.svg', 'Sport'),
    ('NBA', 'file:National Basketball Association logo 2017-present.svg', 'Sport'),
    ('Wikipedia', 'file:Wikipedia-logo-v2.svg', 'Tecnologia'),
    ('Firefox', 'file:Firefox logo, 2017.svg', 'Tecnologia'),
    ('Google Chrome', 'file:Google Chrome icon (February 2022).svg', 'Tecnologia'),
    ('Slack', 'file:Slack icon 2019.svg', 'App e social'),
    ('Twitch', 'file:Twitch Glitch Logo Purple.svg', 'Streaming e TV'),
    ('Skype', 'file:Skype logo (2019–present).svg', 'App e social'),
    ('Croce Rossa', 'file:Red Cross, Red Crescent, Red Crystal logo.svg', 'Organizzazioni'),
    ('Batman', 'file:Batman yellow oval logo with DC copyright.svg', 'Fumetti'),
    ('Superman', 'file:Superman shield.svg', 'Fumetti'),
    ('Atari', 'file:Atari Official 2012 Logo.svg', 'Videogiochi'),
    ('Linux', 'file:Tux.svg', 'Tecnologia'),
    ('Bitcoin', 'file:Bitcoin.svg', 'Finanza'),
    ('Bluetooth', 'file:Ic bluetooth 48px.svg', 'Tecnologia'),
    ('USB', 'file:USB icon.svg', 'Tecnologia'),
    ('Lufthansa', 'file:Lufthansa Logo 2018 crane.svg', 'Compagnie aeree'),
    ('Škoda', 'file:Škoda nieuw.png', 'Auto'),
    ('SEAT', 'file:SEAT S.A. logo.svg', 'Auto'),
    ('Rolls-Royce', 'file:Rolls-Royce Motor Cars logo.svg', 'Auto'),
    ('Gmail', 'file:Gmail icon (2020).svg', 'App e social'),
    ('Google Maps', 'file:Google Maps icon (2020).svg', 'App e social'),
    ('Messenger', 'file:Facebook Messenger logo 2020.svg', 'App e social'),
    ('Threads', 'file:Threads (app) logo.svg', 'App e social'),
    ('Deliveroo', 'file:Deliveroo logo.svg', 'App e social'),
    ('Glovo', 'file:Glovo 2015 logo.png', 'App e social'),
    ('Tripadvisor', 'file:Tripadvisor-logo-circle-owl-icon-black-green.svg', 'App e social'),
    ('Juventus', 'file:Juventus FC - logo black (Italy, 2020).svg', 'Sport'),
    ('Mercedes-Benz', 'file:Mercedes-Benz Star (1969-1986, 2025-).svg', 'Auto'),
    ('Puma', 'file:Mountain Lion Silhouette (NIH BioArt 368 - 632518).svg', 'Moda e sport'),
    ('Playboy', 'file:Playboy Logo (cropped).jpg', 'Altro'),
    ('Peugeot', 'file:Peugeot Logo 2010-2021.jpg', 'Auto'),
    ('Hyundai', 'file:Hyundai symbol.svg', 'Auto'),
    ('Android', 'file:Android robot.svg', 'Tecnologia'),
    ('Shazam', 'file:Cib-shazam (CoreUI Icons v1.0.0).svg', 'App e social'),
    ('Safari', 'file:Safari-icon-1024.png', 'Tecnologia'),
    ('WWF', 'file:WWF Panda logo (cropped).jpg', 'Organizzazioni'),
    ('Unione Europea', 'file:Flag of Europe.svg', 'Organizzazioni'),
    ('Rolling Stones', 'file:Rolling Stones Tongue & Lips Logo.jpg', 'Musica'),
    ('TikTok', 'file:Iconoir tiktok.svg', 'App e social'),
    ('Apple Music', 'file:Apple Music 1.4.5 icon bkgd=none.png', 'App e social'),
    ('Pepsi', 'file:Pepsi logo 2014.svg', 'Cibo e bevande'),
    ('Ferrari', 'file:Ferrari Prancing Horse Logo on 2000 Ferrari Modena 360 Spider - Haynes International Motor Museum - Sparkford, Yeovil, Somerset (11694624846).jpg', 'Auto'),
]
LOGO_CROP = {
    'Opel': (0, 0, 1, 0.72),
    'Subaru': (0, 0, 1, 0.55),
    'Mazda': (0, 0, 1, 0.72),
    'Chevrolet': (0, 0, 1, 0.62),
    'Maserati': (0, 0, 1, 0.6),
    'Airbnb': (0, 0, 0.25, 1),
    'PlayStation': (0, 0, 0.16, 1),
    'Xbox': (0, 0, 1, 0.47),
    'Converse': (0, 0, 1, 0.6),
    'Pizza Hut': (0, 0, 1, 0.6),
    'Rolex': (0, 0, 1, 0.45),
    'Honda': (0, 0, 1, 0.72),
    'Suzuki': (0, 0, 0.2, 1),
    'NBA': (0, 0, 1, 0.78),
    'Croce Rossa': (0, 0, 0.3, 1),
    'Atari': (0, 0, 1, 0.6),
    'Škoda': (0, 0, 1, 0.6),
    'SEAT': (0, 0, 0.3, 0.65),
    'Deliveroo': (0, 0, 0.25, 1),
    'Glovo': (0, 0, 1, 0.7),
    'Pepsi': (0, 0, 1, 0.7),
}

# --- celebrità da bambini: foto libere di Wikimedia Commons (nome, "file:...", chi è diventato) ---
NUOVI["bambini"] = [
    ('Miley Cyrus', 'file:Miley Cyrus 2.jpg', 'Cantante e attrice (Hannah Montana)'),
    ('Justin Bieber', 'file:Justin Bieber 2.png', 'Cantante pop'),
    ('Selena Gomez', 'file:Selena Gomez 2 (headshot).jpg', 'Cantante e attrice'),
    ('Demi Lovato', 'file:Demi Lovato 2 cropped.jpg', 'Cantante e attrice'),
    ('Zendaya', 'file:ZendayaColemanOct2010-2 (cropped).jpg', 'Attrice (Euphoria, Dune, Spider-Man)'),
    ('Millie Bobby Brown', 'file:MBB 2016.jpg', 'Attrice (Stranger Things)'),
    ('Finn Wolfhard', 'file:Finn Wolfhard (35409178473).jpg', 'Attore (Stranger Things, It)'),
    ('Noah Schnapp', 'file:Noah Schnapp (35378002814).jpg', 'Attore (Stranger Things)'),
    ('Willow Smith', 'file:Nobel Peace Price Concert 2009 Will Smith and Jada Pinkett Smith with children2 cropped.jpg', 'Cantante, figlia di Will Smith'),
    ('Dakota Fanning', 'file:Dakota Fanning cropped.jpg', 'Attrice'),
    ('Abigail Breslin', 'file:Abigail Breslin.jpg', 'Attrice (Little Miss Sunshine)'),
    ('Chloë Grace Moretz', 'file:Chloë Moretz 2010.jpg', 'Attrice (Kick-Ass)'),
    ('Hailee Steinfeld', 'file:HaileeSteinfeldSept10 (cropped).jpg', 'Attrice e cantante'),
    ('Ariana Grande', 'file:Ariana Grande as Cat Valentine retouched.png', 'Cantante pop'),
    ('Taylor Swift', 'file:Swift, Taylor (2007) cropped.jpg', 'Cantante'),
    ('Drew Barrymore', 'file:President Reagan with Drew Barrymore at a ceremony launching the Young Astronauts program on the south lawn. October 17, 1984.jpg', 'Attrice (E.T.), qui con Ronald Reagan'),
    ('John F. Kennedy', 'file:Kfc2073p crop.jpg', 'Presidente degli Stati Uniti'),
    ('Judy Garland', 'file:Portrait photo of Garland circa 1936.png', 'Attrice (Il mago di Oz)'),
    ('Elizabeth Taylor', 'file:Elizabeth Taylor-1945.JPG', 'Attrice (Cleopatra)'),
    ('Bill Clinton', 'file:Bill Clinton in 1963 Old Gold Book.jpg', 'Presidente degli Stati Uniti'),
    ('Albert Einstein', 'file:Albert Einstein as a child.jpg', 'Fisico, teoria della relatività'),
    ('Michael Jackson', 'file:Michael Jackson 1969.jpg', 'Il Re del Pop'),
    ('Jodie Foster', 'file:Paper Moon TV series Jodie Foster 1974.jpg', 'Attrice (Il silenzio degli innocenti)'),
    ('Wolfgang Amadeus Mozart', 'file:Portrait of Wolfgang Amadeus Mozart at the age of 13 in Verona, 1770.jpg', 'Compositore'),
    ('Maria Antonietta', 'file:Liotard - Archduchess Maria Antonia - Schönbrunn, Study and Salon of Franz Karl.jpg', 'Regina di Francia'),
    ('Macaulay Culkin', 'file:Macaulay Culkin 1991 B.jpg', "Attore (Mamma, ho perso l'aereo)"),
    ('Mark Twain', 'file:Mark Twain by GH Jones, 1850 - retouched.jpg', 'Scrittore (Tom Sawyer)'),
    ('Nelson Mandela', 'file:Young Mandela.jpg', 'Presidente del Sudafrica'),
    ('Sadie Sink', 'file:Sadie Sink by Gage Skidmore.jpg', 'Attrice (Stranger Things)'),
    ('Billie Eilish', 'file:Billie Eilish - Los Angeles 2017 (01).jpg', 'Cantante'),
    ('Steve Jobs', 'file:Steve Jobs in 1972 Pegasus.jpg', 'Fondatore di Apple'),
    ('Regina Elisabetta II', 'file:Philip de László - Princess Elizabeth of York - 1933.jpg', 'Regina del Regno Unito'),
    ('Bruce Lee', 'file:Bruce Lee in 1946.jpg', 'Attore e maestro di arti marziali'),
    ('Winston Churchill', 'file:Jennie Churchill with her sons (cropped).jpg', 'Primo ministro britannico'),
    ('Emma Watson', 'file:Emma Watson GoF Premiere Crop.jpg', 'Attrice (Hermione in Harry Potter)'),
]
