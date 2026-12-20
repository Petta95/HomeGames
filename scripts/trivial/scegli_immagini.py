"""Seconda fase delle immagini di Trivial.

  python -I scripts/trivial/scegli_immagini.py fogli
      crea i fogli-provino dei candidati (scratchpad o cartella passata con --out)
  python -I scripts/trivial/scegli_immagini.py applica
      tiene i candidati non scartati (vedi SCARTA), al massimo 50 per categoria,
      li copia in party-games/assets/img/trivial/<cat>/NN.jpg e scrive
      party-games/trivial-images.js e party-games/assets/img/trivial/CREDITI.txt
"""
import json
import os
import shutil
import sys

from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
IMG = os.path.join(ROOT, "party-games", "assets", "img", "trivial")
CAND = os.path.join(IMG, "_candidati")
JS = os.path.join(ROOT, "party-games", "trivial-images.js")
MAX = 50

# cartella -> categoria del gioco
CATS = {"cultura": "Cultura Generale", "geografia": "Geografia", "storia": "Storia", "scienze": "Scienze",
        "cinema": "Cinema", "musica": "Musica", "sport": "Sport", "cibo": "Cibo", "animali": "Animali",
        "italia": "Italia", "petta": "Petta"}

# numeri dei candidati da scartare (brutti, fuori tema, che suggeriscono risposte…)
SCARTA = {k: set() for k in CATS}
SCARTA.update({
    "animali": {25, 51, 66},
    "cibo": {6, 38, 64},
    "geografia": {3, 10, 13, 16, 17, 39, 49, 52, 55, 70, 78, 79, 94},
    "storia": {4, 28},
    "scienze": {15, 16, 20, 35, 36, 37, 38, 47, 55, 57, 59, 65, 66},
    "cinema": {1, 3, 6, 9, 11, 19, 24, 36, 38, 46, 48, 49, 51, 53, 54, 55, 58, 59, 60, 61, 62, 63, 65, 66, 67, 68},
    "musica": {4, 21, 41, 53, 55},
    "sport": {24, 35, 45, 55, 63, 64},
    "cultura": {3, 15, 19, 23, 27, 37, 38, 40, 43, 47, 48, 53, 57, 59, 60, 61, 62, 63, 64, 66, 71, 72, 73},
    "italia": {14, 53},
    "petta": {2, 4, 5, 9, 27, 28, 34, 35, 36, 39, 42, 43, 44, 47, 48, 54, 55, 56, 57, 58},
})


def fogli(out):
    os.makedirs(out, exist_ok=True)
    for key in CATS:
        d = os.path.join(CAND, key)
        if not os.path.isdir(d):
            continue
        files = sorted(f for f in os.listdir(d) if f.endswith(".jpg"))
        if not files:
            continue
        cols, tw, th = 8, 240, 150
        rows = (len(files) + cols - 1) // cols
        sheet = Image.new("RGB", (cols * tw, rows * (th + 18)), (20, 20, 20))
        dr = ImageDraw.Draw(sheet)
        for i, f in enumerate(files):
            im = Image.open(os.path.join(d, f)).resize((tw - 4, th - 4))
            x, y = (i % cols) * tw, (i // cols) * (th + 18)
            sheet.paste(im, (x + 2, y + 2))
            dr.text((x + 4, y + th), f[:-4], fill=(255, 255, 0))
        sheet.save(os.path.join(out, f"{key}.jpg"), quality=80)
        print(key, len(files))


def applica():
    data, crediti = {}, []
    for key, cat in CATS.items():
        d = os.path.join(CAND, key)
        if not os.path.isdir(d):
            continue
        meta = {c["file"]: c for c in json.load(open(os.path.join(d, "crediti.json"), encoding="utf-8"))}
        keep = [f for f in sorted(meta) if int(f[:-4]) not in SCARTA[key]][:MAX]
        dest = os.path.join(IMG, key)
        if os.path.isdir(dest):
            shutil.rmtree(dest)
        os.makedirs(dest)
        files = []
        for i, f in enumerate(keep, 1):
            name = f"{i:02d}.jpg"
            Image.open(os.path.join(d, f)).save(os.path.join(dest, name), "JPEG", quality=72, optimize=True, progressive=True)
            m = meta[f]
            author = m["author"] or ""
            if not author or "://" in author or author.startswith("www."):
                author = "Wikimedia Commons"
            author = author[:60]
            files.append([name, f"{author} · {m['license'] or 'Wikimedia Commons'}"])
            crediti.append(f"{key}/{name}\t{author}\t{m['license']}\t{m['url']}")
        data[cat] = {"dir": f"assets/img/trivial/{key}/", "files": files}
        print(cat, len(files))
    with open(JS, "w", encoding="utf-8", newline="\n") as f:
        f.write("/* Foto di sfondo di Trivial (Wikimedia Commons). Generato da scripts/trivial/scegli_immagini.py */\n")
        f.write("window.TRIVIAL_IMAGES = " + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n")
    with open(os.path.join(IMG, "CREDITI.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write("Foto da Wikimedia Commons (Featured / Quality images), con le rispettive licenze libere.\n")
        f.write("file\tautore\tlicenza\tpagina\n" + "\n".join(crediti) + "\n")


if __name__ == "__main__":
    if sys.argv[1:2] == ["fogli"]:
        fogli(sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv else os.path.join(IMG, "_fogli"))
    elif sys.argv[1:2] == ["applica"]:
        applica()
    else:
        print(__doc__)
