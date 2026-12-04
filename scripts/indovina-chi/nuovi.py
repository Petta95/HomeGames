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
        ("Haggis", "en:Haggis", "Scozia"), ("Full English breakfast", "en:Full breakfast", "Inghilterra"),
        ("Bacalhau à Brás", "en:Bacalhau à Brás", "Portogallo"), ("Brigadeiro", "en:Brigadeiro", "Brasile"),
        ("Empanadas", "en:Empanada", "Argentina"), ("Jerk chicken", "en:Jamaican jerk spice", "Giamaica"),
        ("Injera", "en:Injera", "Etiopia"), ("Jollof rice", "en:Jollof rice", "Nigeria"), ("Nasi goreng", "en:Nasi goreng", "Indonesia"),
        ("Poke", "en:Poke (dish)", "Hawaii"), ("Sachertorte", "en:Sachertorte", "Austria"), ("Smørrebrød", "en:Smørrebrød", "Danimarca"),
        ("Bao", "en:Baozi", "Cina"), ("Tom yum", "en:Tom yum", "Thailandia"),
    ],
}
