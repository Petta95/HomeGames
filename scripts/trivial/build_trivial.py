# -*- coding: utf-8 -*-
"""Genera party-games/trivial-data.js per Trivial (HomeGames).

Unisce le domande di PettaQuiz (trivial.json, stesso formato con chiavi italiane)
con quelle di nuove_domande.py, controlla che ogni domanda sia valida e scrive un
file JS (funziona anche aprendo il gioco da file://, senza fetch).

Uso:  python -I scripts/trivial/build_trivial.py [percorso/trivial.json]
"""
import json, os, random, re, sys, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SRC = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(ROOT), "PettaQuiz", "trivial.json")
OUT = os.path.join(ROOT, "party-games", "trivial-data.js")
sys.path.insert(0, HERE)
from nuove_domande import NUOVE
from domande_extra import EXTRA
from domande_extra2 import EXTRA2

# le 10 macrocategorie, nell'ordine in cui compaiono nel gioco
CATEGORIE = ["Cultura Generale", "Geografia", "Storia", "Scienze", "Cinema",
             "Musica", "Sport", "Cibo", "Animali", "Italia"]
# categorie di PettaQuiz che non vanno nel gioco
ESCLUSE = {"Petta"}
LETTERE = "ABCD"

def norm(s):
    s = unicodedata.normalize("NFKD", str(s).lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]+", " ", s).strip()

def pulisci(t):
    t = str(t if t is not None else "").strip()
    return re.sub(r'""+', '"', t)  # "" doppi rimasti dall'export Excel

def valida(q, origine, errori):
    """Accetta sia il formato PettaQuiz (chiavi italiane) sia {category, question, options, answer, image}."""
    if "Domanda" in q:
        cat, dom = q.get("Categoria"), q.get("Domanda")
        opts = [q.get("Opzione " + l) for l in LETTERE]
        ris = str(q.get("Risposta Corretta", "")).strip().upper()
        cur, img = q.get("Curiosità") or q.get("Curiosita") or "", q.get("Immagine") or q.get("image") or ""
    else:
        cat, dom, opts = q.get("category"), q.get("question"), list(q.get("options") or [])
        ans = q.get("answer")
        ris = LETTERE[ans] if isinstance(ans, int) and 0 <= ans < 4 else str(ans or "").strip().upper()
        cur, img = q.get("curiosity") or "", q.get("image") or ""
    cat, dom, cur, img = pulisci(cat), pulisci(dom), pulisci(cur), pulisci(img)
    opts = [pulisci(o) for o in opts]
    problemi = []
    if cat not in CATEGORIE: problemi.append(f"categoria sconosciuta '{cat}'")
    if not dom: problemi.append("domanda vuota")
    if len(opts) != 4 or not all(opts): problemi.append("servono 4 opzioni non vuote")
    elif len({norm(o) for o in opts}) != 4: problemi.append("opzioni ripetute")
    if ris not in LETTERE: problemi.append(f"risposta '{ris}' non valida")
    if problemi:
        errori.append(f"[{origine}] {dom[:60]!r}: " + ", ".join(problemi))
        return None
    d = {"Categoria": cat, "Domanda": dom}
    for l, o in zip(LETTERE, opts): d["Opzione " + l] = o
    d["Risposta Corretta"] = ris
    if cur: d["Curiosità"] = cur
    if img: d["Immagine"] = img
    return d

def main():
    errori, avvisi, out, visti = [], [], [], set()
    vecchie = json.load(open(SRC, encoding="utf-8"))
    nuove = []
    for cat, lista in [*NUOVE.items(), *EXTRA.items(), *EXTRA2.items()]:
        for dom, giusta, *sbagliate, cur in lista:
            opts = [giusta] + sbagliate
            random.Random(dom).shuffle(opts)  # ordine fisso: rigenerando non cambia
            nuove.append({"Categoria": cat, "Domanda": dom,
                          **{"Opzione " + l: o for l, o in zip(LETTERE, opts)},
                          "Risposta Corretta": LETTERE[opts.index(giusta)], "Curiosità": cur})
    for origine, lista in (("PettaQuiz", vecchie), ("nuove", nuove)):
        for q in lista:
            if isinstance(q, dict) and (q.get("Categoria") or q.get("category")) in ESCLUSE: continue
            d = valida(q, origine, errori)
            if not d: continue
            k = norm(d["Domanda"])
            if k in visti:
                avvisi.append(f"[{origine}] doppione saltato: {d['Domanda'][:70]!r}")
                continue
            visti.add(k)
            out.append(d)
    out.sort(key=lambda d: CATEGORIE.index(d["Categoria"]))  # sort stabile: l'ordine interno resta
    if errori:
        print("ERRORI:\n  " + "\n  ".join(errori)); sys.exit(1)
    for a in avvisi: print("avviso:", a)
    conta = {c: sum(1 for d in out if d["Categoria"] == c) for c in CATEGORIE}
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write("/* Generato da scripts/trivial/build_trivial.py — non modificare a mano.\n"
                "   Stesso formato di PettaQuiz trivial.json (+ campo facoltativo \"Immagine\"). */\n")
        f.write("window.TRIVIAL_CATEGORIES = " + json.dumps(CATEGORIE, ensure_ascii=False) + ";\n")
        f.write("window.TRIVIAL_DATA = [\n" + ",\n".join(json.dumps(d, ensure_ascii=False) for d in out) + "\n];\n")
    print(len(out), "domande ->", OUT)
    print(conta)

if __name__ == "__main__":
    main()
