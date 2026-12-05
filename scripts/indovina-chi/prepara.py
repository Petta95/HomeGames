"""Prepara le immagini e i dati di Indovina Chi.

1. Prende le immagini di PettaQuiz (../PettaQuiz/assets/images/<sezione>),
   corregge i nomi e le ottimizza (max 1000px, JPEG).
2. Le immagini troppo piccole vengono sostituite con la foto principale
   della pagina Wikipedia (solo immagini a licenza libera).
3. Scarica da Wikipedia i soggetti nuovi elencati in nuovi.py.
4. Scrive party-games/indovina-chi-data.js.

Uso:  python -I scripts/indovina-chi/prepara.py [--solo-dati]
"""
import io
import json
import os
import re
import sys
import time
import unicodedata
import urllib.parse
import urllib.request

from PIL import Image, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from nuovi import NUOVI, FIX, TITOLI, CIBO_NOMI, PAESI, STATO_CITTA, TARGET  # noqa: E402

ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
PQ = os.path.abspath(os.path.join(ROOT, "..", "PettaQuiz", "assets", "images"))
OUT = os.path.join(ROOT, "party-games", "assets", "img", "indovina-chi")
DATA_JS = os.path.join(ROOT, "party-games", "indovina-chi-data.js")
SECTIONS = ["celebrita", "film", "citta", "animali", "cibo", "bandiere"]
MAX_W = 1000  # lato lungo massimo
QUALITY = 84
# sotto questa misura (lato corto) l'immagine di PettaQuiz viene sostituita
MIN_SIDE = {"celebrita": 420, "citta": 0, "cibo": 380, "animali": 380, "film": 0, "bandiere": 0}
# immagini di PettaQuiz da tenere anche se piccole (la foto di Wikipedia è peggio)
NO_REPLACE = {"Gigi D'Agostino"}
HEADERS = {"User-Agent": "HomeGamesIndovinaChi/1.0 (private hobby party game)"}
SOLO_DATI = "--solo-dati" in sys.argv


def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def save_jpg(im, path):
    im = ImageOps.exif_transpose(im)
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA")
        bg = Image.new("RGB", im.size, (20, 24, 38))
        bg.paste(im, mask=im.split()[-1])
        im = bg
    else:
        im = im.convert("RGB")
    if max(im.size) > MAX_W:  # lato lungo al massimo MAX_W
        im.thumbnail((MAX_W, MAX_W), Image.LANCZOS)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    im.save(path, "JPEG", quality=QUALITY, optimize=True, progressive=True)


def wiki_image(title, lang):
    """URL della foto principale (a licenza libera) di una pagina Wikipedia."""
    params = {"action": "query", "titles": title, "prop": "pageimages", "format": "json",
              "pithumbsize": "1200", "redirects": "1"}
    url = f"https://{lang}.wikipedia.org/w/api.php?" + urllib.parse.urlencode(params)
    with urllib.request.urlopen(urllib.request.Request(url, headers=HEADERS), timeout=20) as r:
        data = json.loads(r.read().decode("utf-8"))
    for page in data.get("query", {}).get("pages", {}).values():
        src = page.get("thumbnail", {}).get("source")
        if src and not src.lower().endswith((".svg.png", ".gif")):
            return src
    return None


def download(title_spec):
    """title_spec: 'it:Titolo' oppure 'en:Title' oppure lista di alternative."""
    specs = title_spec if isinstance(title_spec, list) else [title_spec]
    if specs[0].startswith("flag:"):  # bandiere: flagcdn.com (dominio pubblico), PNG largo 1280px
        code = specs[0][5:]
        url = f"https://flagcdn.com/w1280/{code}.png"
        try:
            time.sleep(0.2)
            with urllib.request.urlopen(urllib.request.Request(url, headers=HEADERS), timeout=30) as r:
                return Image.open(io.BytesIO(r.read())), specs[0]
        except Exception as e:
            print("   flag error", code, e)
            return None, None
    for spec in specs:
        lang, title = spec.split(":", 1)
        for attempt in range(3):
            try:
                time.sleep(1.2)  # Wikipedia limita le richieste troppo ravvicinate (errore 429)
                src = wiki_image(title, lang)
                if not src:
                    break
                with urllib.request.urlopen(urllib.request.Request(src, headers=HEADERS), timeout=30) as r:
                    return Image.open(io.BytesIO(r.read())), spec
            except Exception as e:  # rete instabile o rate limit: si riprova
                print("   retry", spec, e)
                time.sleep(15 * (attempt + 1) if "429" in str(e) else 3)
        time.sleep(0.3)
    return None, None


def clean_name(section, raw):
    if section == "cibo":
        country, dish = None, raw
        for key in sorted(PAESI, key=len, reverse=True):  # paesi composti (corea_del_sud)
            if raw.startswith(key + "_"):
                country, dish = key, raw[len(key) + 1:]
                break
        return CIBO_NOMI.get(dish, dish.replace("_", " ").capitalize()), PAESI.get(country, country)
    if section == "citta":
        name = FIX["citta"].get(raw, raw)
        return name, STATO_CITTA[name]
    name = FIX.get(section, {}).get(raw)
    if name is None:
        name = raw.replace("-", " ") if section == "animali" else raw
        name = name[0].upper() + name[1:]
    return name, None


def default_title(section, name):
    t = TITOLI.get(section, {}).get(name)
    if t:
        return t
    if section == "celebrita":
        return ["en:" + name, "it:" + name]
    return ["it:" + name, "en:" + name]


def main():
    data = {s: [] for s in SECTIONS}
    report = {"kept": 0, "replaced": [], "replace_failed": [], "new": [], "new_failed": []}
    for section in SECTIONS:
        src_dir = os.path.join(PQ, section)
        seen = set()
        for fname in sorted(os.listdir(src_dir)) if os.path.isdir(src_dir) else []:
            if not fname.lower().endswith((".jpg", ".jpeg", ".png", ".webp")):
                continue
            raw = os.path.splitext(fname)[0]
            name, extra = clean_name(section, raw)
            file = f"{slug(name)}.jpg"
            dst = os.path.join(OUT, section, file)
            seen.add(slug(name))
            if not SOLO_DATI:
                im = Image.open(os.path.join(src_dir, fname))
                im.seek(0)
                if min(im.size) < MIN_SIDE[section] and name not in NO_REPLACE:
                    new, used = download(default_title(section, name))
                    if new is not None and min(new.size) > min(im.size):
                        save_jpg(new, dst)
                        report["replaced"].append(f"{section}/{name} ({used})")
                    else:
                        save_jpg(im, dst)
                        report["replace_failed"].append(f"{section}/{name}")
                else:
                    save_jpg(im, dst)
                    report["kept"] += 1
            entry = {"n": name, "f": file}
            if extra:
                entry["x"] = extra
            data[section].append(entry)

        for item in NUOVI.get(section, []):
            name, title = item[0], item[1]
            extra = item[2] if len(item) > 2 else None
            if slug(name) in seen:
                continue
            if section in TARGET and len(data[section]) >= TARGET[section]:
                break
            if section == "citta" and not extra:
                extra = STATO_CITTA[name]
            file = f"{slug(name)}.jpg"
            dst = os.path.join(OUT, section, file)
            if not SOLO_DATI and not os.path.exists(dst):
                im, used = download(title)
                if im is None:
                    report["new_failed"].append(f"{section}/{name}")
                    continue
                save_jpg(im, dst)
                report["new"].append(f"{section}/{name}")
            elif not os.path.exists(dst):
                continue
            entry = {"n": name, "f": file}
            if extra:
                entry["x"] = extra
            data[section].append(entry)
            seen.add(slug(name))
        print(section, len(data[section]), flush=True)

    with open(DATA_JS, "w", encoding="utf-8", newline="\n") as f:
        f.write("/* Generato da scripts/indovina-chi/prepara.py: n = risposta, f = file immagine,\n"
                "   x = informazione extra (paese del piatto). Non modificare a mano. */\n")
        f.write("window.INDOVINA_CHI_DATA = ")
        f.write(json.dumps(data, ensure_ascii=False, indent=0).replace("\n", ""))
        f.write(";\n")
    with open(os.path.join(HERE, "report.json"), "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=1)
    print("kept", report["kept"], "replaced", len(report["replaced"]), "replace_failed", len(report["replace_failed"]),
          "new", len(report["new"]), "new_failed", report["new_failed"])


if __name__ == "__main__":
    main()
