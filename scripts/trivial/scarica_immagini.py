"""Scarica le foto di sfondo di Trivial.

Per ogni categoria del gioco c'è una lista di soggetti (Giraffa, Lasagne, Colosseo…):
di ognuno prende la foto principale della voce di Wikipedia in inglese, solo se a
licenza libera (Wikimedia Commons). Le foto, ritagliate in 16:10, finiscono in
party-games/assets/img/trivial/_candidati/<cat>/ con crediti.json; poi
scegli_immagini.py crea i provini e copia le foto scelte.

Uso:  python -I scripts/trivial/scarica_immagini.py [categoria ...]
"""
import io
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

from PIL import Image, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(ROOT, "party-games", "assets", "img", "trivial", "_candidati")
HEADERS = {"User-Agent": "HomeGamesTrivial/1.0 (private hobby party game)"}
WIKI = "https://en.wikipedia.org/w/api.php"
COMMONS = "https://commons.wikimedia.org/w/api.php"
W, H = 1000, 625  # 16:10

S = lambda txt: [t.strip() for t in txt.split(";") if t.strip()]  # noqa: E731
SUBJECTS = {
    "animali": S("""Giraffe; Lion; Tiger; African elephant; Plains zebra; Giant panda; Red panda; Koala; Red kangaroo;
        Polar bear; Brown bear; Gray wolf; Red fox; Cheetah; Leopard; Western gorilla; Chimpanzee; Bornean orangutan;
        Hippopotamus; White rhinoceros; Common bottlenose dolphin; Humpback whale; Emperor penguin; King penguin;
        American flamingo; Blue-and-yellow macaw; Snowy owl; Bald eagle; Indian peafowl; Atlantic puffin; Horse;
        Golden Retriever; Cat; Highland cattle; Red deer; Red squirrel; European hedgehog; Sea otter; Harbor seal;
        Green sea turtle; Monarch butterfly; Panther chameleon; Ruby-throated hummingbird; Toco toucan; Meerkat;
        Ring-tailed lemur; Dromedary; Snow leopard; Jaguar; American bison; Llama; Alpaca; Arctic fox; Fennec fox;
        Orca; Clownfish; Bengal tiger; Mandarin duck; Barn owl; Siberian Husky; Corgi; Rabbit; Lynx; Capybara;
        Sloth; Okapi; Moose; Walrus; Beluga whale; Scarlet macaw; Kingfisher; Peregrine falcon; Swan"""),
    "cibo": S("""Lasagne; Tortellini; Pizza; Neapolitan pizza; Sushi; Spaghetti; Risotto; Carbonara; Pasta; Cheese;
        Parmigiano Reggiano; Bread; Croissant; Cake; Gelato; Tiramisu; Chocolate; Hamburger; Paella; Ramen;
        Dumpling; Taco; Espresso; Cappuccino; Wine; Cocktail; Macaron; Honey; Olive; Salami; Prosciutto;
        Strawberry; Cupcake; Pancake; Curry; Barbecue; Seafood; Spice; Gingerbread house; Ravioli; Focaccia;
        Doughnut; Full breakfast; Cannoli; Pastry; Bruschetta; Arancini; Panettone; Pesto; Mozzarella;
        Burrata; Gnocchi; Polenta; Cassata; Baklava; Dim sum; Pho; Pad thai; Fish and chips; Croque monsieur;
        Crêpe; Waffle; Churro; Apple pie; Cheesecake; Fondue; Bibimbap; Falafel; Hummus; Kebab; Fruit salad;
        Farmers' market; Charcuterie; Tapas; Oyster; Avocado toast; Smoothie"""),
    "geografia": S("""Moraine Lake; Geirangerfjord; Sahara; Mount Fuji; Iguazu Falls; Perito Moreno Glacier; Bora Bora;
        Grand Canyon; Amazon rainforest; Serengeti; Great Barrier Reef; Aurora; Banaue Rice Terraces; Santorini;
        Iceland; Torres del Paine National Park; Lofoten; Dolomites; Himalayas; Alps; Maldives; Hong Kong;
        Manhattan; Tokyo; Dubai; Rio de Janeiro; Sydney Opera House; Cappadocia; Ha Long Bay; Salar de Uyuni;
        Niagara Falls; Uluru; Matterhorn; Mount Everest; Yosemite Valley; Monument Valley; Antelope Canyon;
        Victoria Falls; Table Mountain; Zhangjiajie National Forest Park; Plitvice Lakes National Park;
        Lake Bled; Hallstatt; Cliffs of Moher; Giant's Causeway; Seljalandsfoss; Skógafoss; Jökulsárlón;
        Namib; Wadi Rum; Kilimanjaro; Galápagos Islands; Banff National Park; Lake Louise; Yellowstone National Park;
        Grand Prismatic Spring; Pamukkale; Bryce Canyon National Park; Twelve Apostles (Victoria); Milford Sound;
        Aoraki / Mount Cook; Lake Baikal; Dead Sea; Mount Kilimanjaro; Patagonia; Fjord; Atoll; Okavango Delta;
        Lake Tekapo; Moraine Lake; Lake Titicaca; Mount Rainier; Denali; Mount Bromo; Mount Mayon; Kirkjufell;
        Trolltunga; Preikestolen; Lake Tahoe; Crater Lake; Horseshoe Bend (Arizona); Arches National Park;
        Zion National Park; Glacier National Park (U.S.); Jasper National Park; Torres del Paine; Fitz Roy;
        Huangshan; Guilin; Li River (Guangxi); Mount Kinabalu; Komodo National Park; El Nido, Palawan;
        Whitehaven Beach; Navagio; Algarve; Benagil; Étretat; Verdon Gorge; Lake Annecy; Eibsee; Königssee;
        Swiss Alps; Lauterbrunnen; Jungfrau; Aletsch Glacier; Faroe Islands; Mulafossur; Scottish Highlands;
        Isle of Skye; Lake District; Seven Sisters, Sussex; Durdle Door; Ring of Kerry; Sossusvlei; Deadvlei;
        Ngorongoro Conservation Area; Mount Kenya; Atlas Mountains; Wadi Rum; Socotra; Danakil Depression"""),
    "storia": S("""Colosseum; Roman Forum; Pantheon, Rome; Pompeii; Acropolis of Athens; Parthenon; Giza pyramid complex;
        Great Sphinx of Giza; Petra; Stonehenge; Great Wall of China; Angkor Wat; Chichen Itza; Machu Picchu;
        Neuschwanstein Castle; Palace of Versailles; Alhambra; Mont-Saint-Michel; Pont du Gard; Arena di Verona;
        Temple of Hephaestus; Karnak; Abu Simbel; Terracotta Army; Carcassonne; Edinburgh Castle; Tower of London;
        Moscow Kremlin; Forbidden City; Taj Mahal; Hagia Sophia; Persepolis; Ephesus; Valletta; Oseberg ship;
        Hadrian's Wall; Bran Castle; Château de Chambord; Windsor Castle; Himeji Castle; Teotihuacan; Tikal;
        Moai; Leaning Tower of Pisa; Valley of the Temples; Paestum; Herculaneum; Delphi; Knossos; Masada;
        Hampi; Borobudur; Bagan; Château de Chenonceau; Hohenzollern Castle; Malbork Castle; Prague Castle;
        Schönbrunn Palace; Peterhof Palace; Castel del Monte, Apulia; Arch of Constantine; Trajan's Column;
        Baths of Caracalla; Segovia aqueduct; Brandenburg Gate; Westminster Abbey"""),
    "scienze": S("""Galaxy; Andromeda Galaxy; Pillars of Creation; Milky Way; Moon; Solar eclipse; Saturn; Jupiter; Aurora;
        Space Shuttle; International Space Station; Extravehicular activity; Hubble Space Telescope;
        James Webb Space Telescope; Very Large Telescope; Arecibo Telescope; Crystal; Quartz; Amethyst; Geode;
        Microscope; Laboratory; DNA; Snowflake; Lightning; Fossil; Tyrannosaurus; Ammonoidea; Erlenmeyer flask;
        Solar panel; Wind turbine; Curiosity (rover); Perseverance (rover); Comet; Perseids; Soap bubble;
        Dispersive prism; Rainbow; Planetarium; Large Hadron Collider; Tesla coil; Plasma globe; Atom;
        Volcanic eruption; Earth; Mars; Sun; Supernova; Black hole; Crab Nebula; Orion Nebula; Apollo 11;
        Carina Nebula; Whirlpool Galaxy; Sombrero Galaxy; Horsehead Nebula; Pleiades; Hale-Bopp; Earthrise;
        The Blue Marble; Pale Blue Dot; Mauna Kea Observatories; Atacama Large Millimeter Array; Paranal Observatory;
        CERN; ITER; Nuclear fusion; Laser; Hologram; Robot; Industrial robot; Supercomputer; Quantum computer;
        Petri dish; Pipette; Test tube; Centrifuge; Spectroscopy; Bismuth; Pyrite; Fluorite; Malachite; Opal;
        Halite; Calcite; Diamond; Gold nugget; Meteorite; Tardigrade; Diatom; Radiolaria; Coral; Fern;
        Venus flytrap; Iceberg; Geyser; Strokkur; Tornado; Supercell; Mammatus cloud; Halo (optical phenomenon);
        Saturn V; Falcon 9; Bacteria; Neuron; Butterfly wing; Electron microscope; Liquid nitrogen;
        Bunsen burner; Periodic table; Pendulum; Magnet; Thermometer; Circuit board"""),
    "cinema": S("""Movie theater; Movie projector; Clapperboard; Film stock; Red carpet; Hollywood Sign; Drive-in theater;
        Cannes Film Festival; Venice Film Festival; Popcorn; Movie camera; Film set; Palais des Festivals et des Congrès;
        Hollywood Walk of Fame; Cinecittà; 35 mm movie film; Academy Awards; TCL Chinese Theatre; Berlin International Film Festival;
        Film crew; Camera dolly; Grand Rex; Hollywood; Universal Studios Hollywood; Warner Bros. Studios, Burbank;
        Babelsberg Studio; Pinewood Studios; Leavesden; Hobbiton Movie Set; Paramount Pictures; Toronto International Film Festival;
        Sundance Film Festival; Cinema of Italy; Steadicam; IMAX; Film festival; Movie palace; Egyptian Theatre (Hollywood);
        Dolby Theatre; El Capitan Theatre; Odeon Leicester Square; Kino International; Castro Theatre;
        Roxy Theatre; Grauman's Egyptian Theatre; Film editing; Silent film; Panavision; Arriflex; Movie star; Directors chair;
        Matte painting; Green screen; Chroma key; Film poster; Cinematographer; Cinema of the United States;
        Hollywood Boulevard; Cinerama Dome; Rex Cinema; Electric Cinema, Portobello; Film Forum; Projectionist;
        Bollywood; Ramoji Film City; Film Museum Potsdam; Museo Nazionale del Cinema; Lumière brothers; Cinématographe;
        Kinetoscope; Movie theater seating; Outdoor cinema; Piazza Grande Locarno; Locarno Film Festival;
        Karlovy Vary International Film Festival; Sitges Film Festival; Studio Babelsberg; Atlas Studios; Hollywood Bowl;
        Film camera; Cinema 4D; 3D film; Popcorn machine; Box office; Ticket (admission); Marquee (structure);
        Cinémathèque française; BFI Southbank; Pantages Theatre (Hollywood); Orpheum Theatre (Los Angeles);
        Los Angeles Theatre; Fox Theatre (Atlanta); Radio City Music Hall; Paramount Theatre (Oakland); Tuschinski Theatre;
        Kino Babylon; Delphi Filmpalast; Zoo Palast; Cine Doré; Cineteca di Bologna; Piazza Maggiore; Palazzo del Cinema;
        Lido di Venezia; Warner Bros. Studio Tour London; Universal Studios Florida; Universal Studios Japan;
        Warner Bros. Movie World; Cinecittà World; Ghibli Museum; Walt Disney Studios Park; Sound stage; Klieg light;
        Studio lighting; Film studio; Kodak Theatre; Ryman Arts; Cinema Impero; Teatro Nuovo; Kinopanorama;
        Village Roadshow Theatres; Event Cinemas; Odeon Cinemas; Vue Cinemas; Cineworld; Pathé; Gaumont Film Company;
        Bradbury Building; Griffith Observatory; Paramount Theatre (Seattle); Senator Theatre;
        Avalon Theatre (Catalina Island); Stanley Theater (Jersey City); Loew's Jersey Theatre; Michigan Theater"""),
    "musica": S("""Concert; Electric guitar; Acoustic guitar; Grand piano; Violin; Cello; Drum kit; Saxophone; Trumpet;
        Orchestra; Concert hall; Phonograph record; Turntable; Microphone; Music festival; Rock concert; Harp;
        Accordion; Pipe organ; Jazz; Disc jockey; Headphones; Sheet music; Stradivarius; Double bass; Flute;
        Teatro alla Scala; Musikverein; Royal Albert Hall; Elbphilharmonie; Brass band; String quartet; Conducting;
        Sydney Opera House; Vienna State Opera; Palais Garnier; Teatro di San Carlo; La Fenice; Carnegie Hall;
        Glastonbury Festival; Woodstock; Coachella; Tomorrowland (festival); Ukulele; Clarinet; Trombone; French horn;
        Tuba; Xylophone; Bagpipes; Banjo; Mandolin; Sitar; Synthesizer; Mixing console; Gramophone; Jukebox;
        Boombox; Cassette tape; Compact disc; Metronome; Tuning fork; Busking; Marching band; Choir; Opera;
        Berliner Philharmonie; Arena di Verona Festival; Wiener Philharmoniker; Montreux Jazz Festival; Roskilde Festival;
        Rock am Ring and Rock im Park; Sziget Festival; Primavera Sound; Lollapalooza; Fuji Rock Festival;
        Steinway & Sons; Fender Stratocaster; Gibson Les Paul; Hammond organ; Vienna New Year's Concert;
        Last Night of the Proms; Bayreuth Festival; Teatro Massimo; Teatro Regio (Turin); Teatro Colón;
        Bolshoi Theatre; Metropolitan Opera; Walt Disney Concert Hall; Concertgebouw; Harmonica; Bandoneon;
        Didgeridoo; Steelpan; Djembe; Timpani; Celesta; Lute; Theremin; Recording studio; Abbey Road Studios"""),
    "sport": S("""Association football; Stadium; San Siro; Camp Nou; Wembley Stadium; Tennis; Wimbledon Championships;
        Basketball; Volleyball; Road bicycle racing; Tour de France; Giro d'Italia; Formula One; Monza Circuit;
        MotoGP; Alpine skiing; Ski jumping; Snowboarding; Surfing; Swimming (sport); Athletics (sport); Marathon;
        Rugby union; American football; Baseball; Ice hockey; Golf; Sailing; Rowing (sport); Boxing; Fencing;
        Artistic gymnastics; Horse racing; Climbing; Olympic Stadium (Athens); Canoeing; Triathlon; Kitesurfing;
        Figure skating; Biathlon; Pole vault; High jump; Motocross; Beach volleyball; Handball; Water polo;
        Bobsleigh; Cross-country skiing; Equestrianism; Diving (sport); Badminton; Table tennis; Archery;
        Mountain biking; Rally; Le Mans; Cricket; Darts; Bowling; Skateboarding; Parkour; Paragliding;
        Stadio Olimpico; Allianz Stadium; Santiago Bernabéu Stadium; Maracanã Stadium; Old Trafford; Anfield;
        Allianz Arena; Signal Iduna Park; Madison Square Garden; Roland Garros (stadium); Foro Italico;
        Monaco Grand Prix; Mugello Circuit; Stelvio Pass; Streif; Holmenkollbakken; Olympic Games; Olympic flame;
        Wimbledon; Centre Court; Formula One car; Grand Prix motorcycle racing; Snooker; Curling; Luge;
        Speed skating; Windsurfing; Wakeboarding; Rafting; Bouldering; Synchronized swimming; Track cycling;
        Velodrome; Polo; Sumo; Judo; Karate; Taekwondo; Weightlifting; Javelin throw; Hurdling; Long jump"""),
    "cultura": S("""Library; Book; Museum; Louvre; Uffizi; Vatican Museums; Sculpture; Art gallery; Globe; Chess;
        Typewriter; Fountain pen; Hourglass; Pocket watch; Reading room; Trinity College Library; British Museum;
        Musée d'Orsay; Museo del Prado; Hermitage Museum; Compass; Carousel; Clock tower; Street art; Mosaic;
        Stained glass; Fresco; Sistine Chapel ceiling; Rijksmuseum; Admont Abbey; Biblioteca Ambrosiana;
        Library of Congress; New York Public Library Main Branch; Strahov Monastery; Bodleian Library;
        George Peabody Library; Stuttgart City Library; El Ateneo Grand Splendid; Metropolitan Museum of Art;
        Guggenheim Museum Bilbao; Galleria Borghese; Pinacoteca di Brera; Capitoline Museums; Acropolis Museum;
        Natural History Museum, London; National Gallery; Tate Modern; Museum of Modern Art; Calligraphy;
        Printing press; Quill; Encyclopedia; Abacus; Telescope; Astrolabe; Sundial; Origami; Rubik's Cube; Puzzle;
        Lighthouse; Bookshop; Bust (sculpture); Venus de Milo; Winged Victory of Samothrace; The Thinker;
        Biblioteca Malatestiana; Biblioteca Laurenziana; Vatican Library; Joanina Library; Royal Portuguese Reading Room;
        Wiblingen Abbey; Melk Abbey; Klementinum; Long Room; State Library Victoria; Tianjin Binhai Library;
        Escorial; Bibliothèque nationale de France; Galleria degli Uffizi; Pergamon Museum; Egyptian Museum;
        Museo Egizio; Neues Museum; Kunsthistorisches Museum; Louvre Pyramid; Hall of Mirrors; Galleria Borghese;
        Doge's Palace; Palazzo Pitti; Museum Island; Science Museum, London; Deutsches Museum; Smithsonian Institution"""),
    "italia": S("""Rome; Venice; Florence; Milan Cathedral; Amalfi Coast; Cinque Terre; Tuscany; Dolomites; Lake Como;
        Lake Garda; Sicily; Sardinia; Naples; Piazza dei Miracoli; Siena; Verona; Matera; Alberobello; Positano;
        Capri; Bologna; Turin; Genoa; Portofino; Mount Etna; Mount Vesuvius; Trevi Fountain; St. Peter's Basilica;
        Val d'Orcia; Langhe; Apulia; Calabria; Bergamo; Lecce; Taormina; Burano; Orvieto; Assisi; Ravenna; Trieste;
        Aosta Valley; Gran Sasso d'Italia; Cagliari; Palermo; Murano; Bellagio; Tropea; Procida; Manarola;
        Vernazza; Riomaggiore; Lake Maggiore; Tre Cime di Lavaredo; Seceda; Lake Braies; San Gimignano;
        Montepulciano; Pienza; Civita di Bagnoregio; Polignano a Mare; Ostuni; Vieste; Cefalù; Ortigia;
        Stromboli; Lampedusa; Costa Smeralda; Piazza San Marco; Rialto Bridge; Ponte Vecchio; Galleria Vittorio Emanuele II;
        Mole Antonelliana; Spanish Steps; Piazza Navona; Grand Canal (Venice); Lake Orta; Sirmione; Gran Paradiso National Park"""),
    "petta": S("""Fireworks; Fair; Carousel; Ferris wheel; Carnival; Christmas market; Lantern; Balloon; Confetti; Party;
        Birthday cake; Festival of lights; Carnival of Venice; Sparkler; Roller coaster; Parade; Christmas lights;
        Hot air balloon; Neon lighting; Disco ball; Christmas tree; Sunset; Candy; Cotton candy; Oktoberfest;
        Bonfire; Lantern festival; Yi Peng; Albuquerque International Balloon Fiesta; Rio Carnival;
        Carnival of Viareggio; Notting Hill Carnival; Holi; La Tomatina; Mardi Gras; Diwali; Chinese New Year;
        New Year's Eve; Hogmanay; Sky lantern; Funfair; Prater; Tivoli Gardens; Gardaland; Europa-Park;
        Disneyland Park (Paris); London Eye; Wiener Riesenrad; Bumper cars; Piñata; Picnic; Karaoke; Board game;
        Ice cream van; Beach party; Pool party; Festival; Champagne; Toast (honor); Fireworks in Sydney;
        Macy's Thanksgiving Day Parade; Times Square Ball; Las Fallas; Festa de São João; Carnival of Binche;
        Carnival in Cologne; Dia de los Muertos; Loy Krathong; Up Helly Aa; Fête des Lumières; Vivid Sydney;
        Winter Wonderland; Coney Island; Blackpool Pleasure Beach; Santa Monica Pier; Luna Park; Mirabilandia;
        Cotton candy; Gelato; Popsicle; Candy apple; Bubble tea; Party hat; Balloon modelling; Streamer (party);
        Fortune cookie; Board games; Card game; Bowling alley; Escape room; Go-kart; Trampoline; Water park"""),
}
BAD = re.compile(r"map|diagram|chart|logo|flag|coat.of.arms|stamp|scheme|drawing|svg|nude|naked|"
                 r"corpse|blood|execution|grave|funeral|insignia|slaughter|carcass|locator|location", re.I)


def get(url, params):
    params = dict(params, format="json")
    full = url + "?" + urllib.parse.urlencode(params)
    for i in range(10):
        time.sleep(1.0)
        try:
            with urllib.request.urlopen(urllib.request.Request(full, headers=HEADERS), timeout=60) as r:
                data = json.load(r)
            if "error" in data:
                print("   attendo:", data["error"].get("code"), flush=True)
                time.sleep(10 * (i + 1))
                continue
            return data
        except urllib.error.HTTPError as e:
            if e.code in (429, 503):
                time.sleep(15 * (i + 1))
                continue
            raise
        except (urllib.error.URLError, TimeoutError):
            time.sleep(10)
    raise RuntimeError("API non raggiungibile")


def lead_images(titles):
    """titolo -> nome del file della foto principale (solo licenze libere)."""
    out = {}
    for i in range(0, len(titles), 50):
        chunk = titles[i:i + 50]
        r = get(WIKI, dict(action="query", titles="|".join(chunk), prop="pageimages", piprop="name",
                           pilicense="free", redirects=1))
        q = r.get("query", {})
        back = {}
        for m in q.get("normalized", []) + q.get("redirects", []):
            back[m["to"]] = back.get(m["from"], m["from"])
        for p in q.get("pages", {}).values():
            if "pageimage" in p:
                t = p["title"]
                while t in back:
                    t = back[t]
                out[t] = p["pageimage"]
    return out


def info(files):
    res = {}
    for i in range(0, len(files), 50):
        r = get(COMMONS, dict(action="query", titles="|".join("File:" + f for f in files[i:i + 50]), prop="imageinfo",
                              iiprop="url|size|mime|extmetadata", iiurlwidth=1280,
                              iiextmetadatafilter="Artist|LicenseShortName"))
        q = r.get("query", {})
        norm = {m["to"]: m["from"] for m in q.get("normalized", [])}
        for p in q.get("pages", {}).values():
            ii = (p.get("imageinfo") or [None])[0]
            if ii:
                res[norm.get(p["title"], p["title"])[5:]] = ii
    return res


def good(name, ii):
    if not ii or ii.get("mime") != "image/jpeg" or BAD.search(name):
        return False
    ratio = ii["width"] / ii["height"]
    return 0.66 <= ratio <= 2.6 and min(ii["width"], ii["height"]) >= 700


def strip_html(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", s or "")).strip()


def crop_save(data, path):
    im = ImageOps.exif_transpose(Image.open(io.BytesIO(data))).convert("RGB")
    w, h = im.size
    if w / h > W / H:
        nw = round(h * W / H)
        im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
    else:
        nh = round(w * H / W)
        top = max(0, (h - nh) // 3)  # un po' più in alto del centro
        im = im.crop((0, top, w, top + nh))
    im = im.resize((W, H), Image.LANCZOS)
    im.save(path, "JPEG", quality=80, optimize=True, progressive=True)


def main():
    args = [a for a in sys.argv[1:] if a in SUBJECTS]
    used = set()
    for key in args or list(SUBJECTS):
        dest = os.path.join(OUT, key)
        os.makedirs(dest, exist_ok=True)
        subjects = list(dict.fromkeys(SUBJECTS[key]))
        leads = lead_images(subjects)
        meta = info(sorted(set(leads.values())))
        old = os.path.join(dest, "crediti.json")
        credits = json.load(open(old, encoding="utf-8")) if os.path.exists(old) else []  # riprende da dove era
        done = {c["subject"] for c in credits}
        used.update(c["title"][5:] for c in credits)
        n, skipped = len(credits), []
        for subj in subjects:
            if subj in done:
                continue
            name = leads.get(subj)
            ii = meta.get(name) if name else None
            if not name or name in used or not good(name, ii):
                skipped.append(subj)
                continue
            used.add(name)
            fname = f"{n + 1:03d}.jpg"
            ok = False
            for k in range(4):
                try:
                    with urllib.request.urlopen(urllib.request.Request(ii["thumburl"], headers=HEADERS), timeout=90) as r:
                        crop_save(r.read(), os.path.join(dest, fname))
                    ok = True
                    break
                except Exception as e:  # noqa: BLE001
                    print("   errore", subj, str(e)[:60], flush=True)
                    time.sleep(30 * (k + 1))
            if not ok:
                used.discard(name)
                skipped.append(subj)
                continue
            em = ii.get("extmetadata", {})
            credits.append({"file": fname, "subject": subj, "title": "File:" + name, "url": ii["descriptionurl"],
                            "author": strip_html(em.get("Artist", {}).get("value")),
                            "license": strip_html(em.get("LicenseShortName", {}).get("value"))})
            n += 1
            time.sleep(1.5)
        with open(os.path.join(dest, "crediti.json"), "w", encoding="utf-8") as f:
            json.dump(credits, f, ensure_ascii=False, indent=1)
        print(f"[{key}] salvate {n} / {len(subjects)}; senza foto adatta: {', '.join(skipped)}", flush=True)


if __name__ == "__main__":
    main()
