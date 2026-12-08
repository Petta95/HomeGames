"""Categorie "dei sogni" di Battaglia all'Asta (dicembre 2026).

Genera il blocco JS da incollare in CATEGORIES (stampato su stdout con --js)
e scarica le foto degli elementi dalla foto principale della pagina Wikipedia
(solo immagini a licenza libera). Gli elementi senza titolo usano l'emoji.

Uso:  python -I scripts/battaglia-asta/nuove_categorie.py [--js]
"""
import io
import json
import os
import sys
import time
import urllib.parse
import urllib.request

from PIL import Image, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(os.path.join(HERE, "..", "..", "party-games", "assets", "img", "battaglia-asta"))
HEADERS = {"User-Agent": "HomeGamesBattagliaAsta/1.0 (private hobby party game)"}

# key, label, icon, nota (facoltativa), elementi: (nome, file, emoji, "en:Titolo Wikipedia" o None)
CATS = [
    ("giardinosogni", "Giardino dei Sogni", "🌸", None, [
        ("Piscina a Sfioro", "piscina_sfioro", "🏊", "en:Infinity pool"),
        ("Amaca tra le Palme", "amaca", "🌴", "en:Hammock"),
        ("Labirinto di Siepi", "labirinto", "🌿", "en:Hedge maze"),
        ("Serra Tropicale", "serra_tropicale", "🪴", "en:Palm House, Kew Gardens"),
        ("Fontana Monumentale", "fontana", "⛲", "en:Trevi Fountain"),
        ("Laghetto con Carpe Koi", "laghetto_koi", "🐟", "en:Koi"),
        ("Casetta sull'Albero", "casetta_albero", "🌳", "en:Tree house"),
        ("Angolo Barbecue", "barbecue", "🍖", "en:Barbecue grill"),
        ("Vasca Idromassaggio", "idromassaggio", "🛁", "en:Hot tub"),
        ("Campo da Minigolf", "minigolf", "⛳", "en:Miniature golf"),
        ("Roseto Profumato", "roseto", "🌹", "en:Rose garden"),
        ("Giardino Giapponese", "giardino_giapponese", "🎋", "en:Japanese garden"),
        ("Orto con Frutta e Verdura", "orto", "🥕", "en:Kitchen garden"),
        ("Alpaca da Compagnia", "alpaca", "🦙", "en:Alpaca"),
        ("Gazebo con Lucine", "gazebo", "✨", "en:Gazebo"),
        ("Braciere per Falò sotto le Stelle", "brace_falo", "🔥", "en:Fire pit"),
        ("Cinema all'Aperto", "cinema_aperto", "🎬", "en:Outdoor cinema"),
        ("Cascata Naturale", "cascata", "💧", "en:Waterfall"),
        ("Campo di Lavanda", "lavanda", "💜", "en:Valensole"),
        ("Pavoni in Libertà", "pavoni", "🦚", "en:Indian peafowl"),
    ]),
    ("pianetasogni", "Pianeta dei Sogni", "🪐", None, [
        ("Anelli come Saturno", "anelli", "🪐", "en:Rings of Saturn"),
        ("Aurora Boreale Ogni Notte", "aurora", "🌌", "en:Aurora"),
        ("Gravità Ridotta: Salti Giganti", "gravita", "🦘", "en:Weightlessness"),
        ("Due Soli al Tramonto", "due_soli", "🌅", None),
        ("Due Lune Giganti", "due_lune", "🌕", "en:Moon"),
        ("Oceani Turchesi Cristallini", "oceani", "🌊", "en:Whitehaven Beach"),
        ("Montagne Fluttuanti", "montagne_fluttuanti", "⛰️", "en:Zhangjiajie National Forest Park"),
        ("Foreste e Spiagge che Brillano al Buio", "bioluminescenza", "✨", "en:Bioluminescence"),
        ("Draghi Addomesticati", "draghi", "🐉", None),
        ("Laghi Rosa", "laghi_rosa", "🩷", "en:Lake Hillier"),
        ("Pioggia di Stelle Cadenti", "stelle_cadenti", "🌠", "en:Meteor shower"),
        ("Grotte di Cristalli Giganti", "cristalli", "💎", "en:Cave of the Crystals"),
        ("Deserto di Sale a Specchio", "deserto_sale", "🪞", "en:Salar de Uyuni"),
        ("Arcobaleno Doppio Fisso", "arcobaleno", "🌈", "en:Rainbow"),
        ("Animali Parlanti", "animali_parlanti", "🦜", None),
        ("Fiumi di Cioccolato", "cioccolato", "🍫", "en:Chocolate fountain"),
        ("Estate Eterna a 26 Gradi", "estate_eterna", "☀️", None),
        ("Giornate da 30 Ore", "giornate_30", "⏰", None),
        ("Nessuna Malattia", "nessuna_malattia", "💚", None),
        ("Isole Volanti", "isole_volanti", "🏝️", None),
    ]),
    ("matrimoniosogno", "Matrimonio da Sogno", "💍", None, [
        ("Location sul Lago di Como", "lago_como", "🏞️", "en:Lake Como"),
        ("Castello da Favola", "castello", "🏰", "en:Neuschwanstein Castle"),
        ("Villa tra le Colline Toscane", "toscana", "🌻", "en:Val d'Orcia"),
        ("Cerimonia in Spiaggia alle Maldive", "maldive", "🏝️", None),
        ("Arrivo in Elicottero", "elicottero", "🚁", "en:Helicopter"),
        ("Torta Nuziale a 7 Piani", "torta", "🎂", "en:Wedding cake"),
        ("Fuochi d'Artificio", "fuochi", "🎆", "en:Fireworks"),
        ("Abito di Alta Moda", "abito", "👗", "en:Wedding dress"),
        ("Anelli con Diamanti", "anelli_diamanti", "💍", "en:Engagement ring"),
        ("DJ Famoso alla Festa", "dj", "🎧", "en:Disc jockey"),
        ("Orchestra dal Vivo", "orchestra", "🎻", "en:Orchestra"),
        ("Open Bar Illimitato", "open_bar", "🍸", "en:Cocktail"),
        ("Riprese con il Drone", "drone", "🚁", "en:Quadcopter"),
        ("Luna di Miele a Bora Bora", "bora_bora", "🌺", "en:Moorea"),
        ("Carrozza con Cavalli Bianchi", "carrozza", "🐴", "en:Carriage"),
        ("Buffet di Sushi e Ostriche", "ostriche", "🦪", "en:Oyster"),
        ("Photo Booth con Costumi", "photo_booth", "📸", "en:Photo booth"),
        ("Uscita in Rolls-Royce d'Epoca", "rolls", "🚗", "en:Rolls-Royce Phantom II"),
        ("Lanterne in Cielo", "lanterne", "🏮", "en:Sky lantern"),
        ("Primo Ballo Coreografato", "primo_ballo", "💃", "en:First dance"),
        ("Testimone Famoso", "testimone", "⭐", None),
    ]),
    ("redflag", "Red Flag del Partner (al contrario!)", "🚩",
     "Al contrario: si comprano i difetti MENO gravi. Vince chi ha il partner meno peggio!", [
        ("Russa come un Trattore", "russa", "😴", "en:Snoring"),
        ("Mette l'Ananas sulla Pizza", "ananas_pizza", "🍍", "en:Hawaiian pizza"),
        ("Lascia i Calzini Ovunque", "calzini", "🧦", "en:Sock"),
        ("Ha 15 Gatti in Casa", "gatti", "🐈", "en:Cat"),
        ("Ama Excel più di Te", "excel", "📊", "en:Microsoft Excel"),
        ("Gioca alla Play fino alle 4", "play", "🎮", "en:PlayStation 5"),
        ("Lascia Sempre la Tavoletta Alzata", "tavoletta", "🚽", "en:Toilet seat"),
        ("Ruba Tutte le Coperte", "coperte", "🛏️", "en:Blanket"),
        ("Non Sa Cuocere Nemmeno la Pasta", "pasta", "🍝", "en:Instant noodles"),
        ("Ex Ancora Migliore Amica/o", "ex_amico", "💔", None),
        ("Visualizza e Non Risponde", "visualizza", "📱", None),
        ("Sempre in Ritardo di 40 Minuti", "ritardo", "⏰", None),
        ("Spoilera le Serie TV", "spoiler", "📺", None),
        ("Chiama la Mamma 5 Volte al Giorno", "mamma", "📞", None),
        ("Tifa la Squadra Rivale", "squadra_rivale", "⚽", None),
        ("Ti Ruba le Patatine dal Piatto", "patatine", "🍟", "en:French fries"),
        ("Manda Vocali da 10 Minuti", "vocali", "🎙️", None),
        ("Mette Like alle Foto degli Ex", "like_ex", "❤️", None),
        ("Vuole Sempre l'Ultima Parola", "ultima_parola", "🗣️", None),
        ("Musica a Tutto Volume senza Cuffie", "musica_alta", "🔊", None),
        ("Ha un Suo Poster in Camera", "poster", "🖼️", None),
        ("Dice \"Ti Chiamo Dopo\" e Non Chiama", "ti_chiamo", "🙊", None),
    ]),
    ("partnerperfetto", "Il Partner Perfetto", "💚", None, [
        ("Cucina come uno Chef Stellato", "chef", "👨‍🍳", "en:Chef's uniform"),
        ("Massaggi Ogni Sera", "massaggi", "💆", "en:Massage"),
        ("Balla Divinamente", "balla", "💃", "en:Salsa (dance)"),
        ("Suona la Chitarra e Canta", "chitarra", "🎸", "en:Classical guitar"),
        ("Pulisce Casa senza che Glielo Chiedi", "pulisce", "🧹", "en:Vacuum cleaner"),
        ("Ama gli Animali", "animali", "🐶", "en:Golden Retriever"),
        ("Organizza Viaggi a Sorpresa", "viaggi_sorpresa", "✈️", "en:Passport"),
        ("Colazione a Letto Ogni Domenica", "colazione", "🥐", "en:Breakfast"),
        ("Fiori a Sorpresa", "fiori", "💐", "en:Rose"),
        ("Ti Lascia l'Ultimo Pezzo di Pizza", "pizza", "🍕", "en:Pizza"),
        ("Sempre Puntuale", "puntuale", "⌚", "en:Watch"),
        ("Ricorda Ogni Anniversario", "anniversari", "📅", None),
        ("Ricco Sfondato", "ricco", "💰", None),
        ("Fisico da Atleta", "fisico", "💪", None),
        ("Ti Fa Ridere Sempre", "ridere", "😂", None),
        ("Va d'Accordo con la Tua Famiglia", "famiglia", "👨‍👩‍👧", None),
        ("Fedele al 100%", "fedele", "💍", None),
        ("Ascolta senza Giudicare", "ascolta", "👂", None),
        ("Bello/a da Togliere il Fiato", "bellezza", "😍", None),
        ("Parla 5 Lingue", "lingue", "🗣️", None),
        ("Tifa la Tua Stessa Squadra", "stessa_squadra", "⚽", None),
        ("Non Russa Mai", "non_russa", "🤫", None),
    ]),
    ("cittasogni", "La Tua Città dei Sogni", "🌆", None, [
        ("Mare a 5 Minuti", "mare", "🏖️", "en:Tropea"),
        ("Montagne Innevate a un'Ora", "montagne", "🏔️", "en:Dolomites"),
        ("Metro Gratis e Velocissima", "metro", "🚇", "en:Toledo (Naples Metro)"),
        ("Clima della California", "clima", "☀️", "en:Santa Monica, California"),
        ("Stadio da Champions League", "stadio", "🏟️", "en:San Siro"),
        ("Quartiere dei Food Truck", "food_truck", "🚚", "en:Food truck"),
        ("Movida Notturna Infinita", "movida", "🪩", "en:Nightclub"),
        ("Parco Enorme Stile Central Park", "parco", "🌳", "en:Central Park"),
        ("Skyline di Grattacieli", "skyline", "🏙️", "en:Manhattan"),
        ("Centro Storico Medievale", "centro_storico", "🏰", "en:Rothenburg ob der Tauber"),
        ("Piste Ciclabili Ovunque", "ciclabili", "🚲", "en:Utility cycling"),
        ("Aeroporto Internazionale Vicino", "aeroporto", "✈️", "en:Jewel Changi Airport"),
        ("Ruota Panoramica Gigante", "ruota", "🎡", "en:London Eye"),
        ("Mercato Coperto con Street Food", "mercato", "🥘", "en:La Boqueria"),
        ("Lungomare con le Palme", "lungomare", "🌴", "en:Promenade des Anglais"),
        ("Terme Pubbliche", "terme", "♨️", "en:Széchenyi thermal bath"),
        ("Musei di Livello Mondiale", "musei", "🖼️", "en:Louvre"),
        ("Parco Divertimenti", "luna_park", "🎢", "en:Roller coaster"),
        ("Concerti Ogni Weekend", "concerti", "🎤", "en:Concert"),
        ("Pizza Buona come a Napoli", "pizza_napoli", "🍕", "en:Neapolitan pizza"),
        ("Mercatini di Natale con la Neve", "mercatini", "🎄", "en:Christmas market"),
        ("Affitti Bassissimi", "affitti", "🏠", None),
        ("Zero Traffico", "zero_traffico", "🚗", None),
    ]),
]


def js_block():
    out = []
    for key, label, icon, note, items in CATS:
        lines = [f'  {{\n    key: "{key}", label: {json.dumps(label, ensure_ascii=False)}, icon: "{icon}",']
        if note:
            lines.append(f"    note: {json.dumps(note, ensure_ascii=False)},")
        lines.append("    items: [")
        lines.append(",\n".join(
            f'      {{ name: {json.dumps(n, ensure_ascii=False)}, file: "{f}.jpg", emoji: "{e}" }}' for n, f, e, _ in items))
        lines.append("    ]\n  }")
        out.append("\n".join(lines))
    return ",\n".join(out)


def wiki_image(title, lang):
    params = {"action": "query", "titles": title, "prop": "pageimages", "format": "json",
              "pithumbsize": "800", "redirects": "1"}
    url = f"https://{lang}.wikipedia.org/w/api.php?" + urllib.parse.urlencode(params)
    with urllib.request.urlopen(urllib.request.Request(url, headers=HEADERS), timeout=20) as r:
        data = json.loads(r.read().decode("utf-8"))
    for page in data.get("query", {}).get("pages", {}).values():
        src = page.get("thumbnail", {}).get("source")
        if src and not src.lower().endswith((".svg.png", ".gif")):
            return src
    return None


def save(im, path):
    im = ImageOps.exif_transpose(im)
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA")
        bg = Image.new("RGB", im.size, (244, 245, 250))
        bg.paste(im, mask=im.split()[-1])
        im = bg
    else:
        im = im.convert("RGB")
    im.thumbnail((800, 800), Image.LANCZOS)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    im.save(path, "JPEG", quality=85, optimize=True, progressive=True)


def main():
    if "--js" in sys.argv:
        print(js_block())
        return
    failed = []
    for key, _, _, _, items in CATS:
        for name, f, _, spec in items:
            dst = os.path.join(OUT, key, f + ".jpg")
            if not spec or os.path.exists(dst):
                continue
            lang, title = spec.split(":", 1)
            for attempt in range(3):
                try:
                    time.sleep(1.2)
                    src = wiki_image(title, lang)
                    if not src:
                        failed.append(f"{key}/{name}")
                        break
                    with urllib.request.urlopen(urllib.request.Request(src, headers=HEADERS), timeout=30) as r:
                        save(Image.open(io.BytesIO(r.read())), dst)
                    break
                except Exception as e:
                    print("   retry", spec, e)
                    time.sleep(15 * (attempt + 1) if "429" in str(e) else 3)
        print(key, "ok", flush=True)
    print("senza foto:", failed)


if __name__ == "__main__":
    main()
