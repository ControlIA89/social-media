"""Campagna OBIETTIVI 2027, 29 dic 2026: reel "Ogni obiettivo ha un nome e un cognome" (Bach, METODO) + 5 storie.
Nessun numero di risultato. Uso: python3 contenuti_2026_12_29_obiettivi.py storie|reel"""
import sys
import contenuti_2026_12_06_12 as m
import contenuti_2026_12_13_19 as p
from render2 import NAVY, ORANGE, GREY, card, pr, ease
from reels import Hd, header, T, tick, typed, stamp, cta, MX

DAY = "2026-12-29"
TP = "obiettivi 2027"
segs = m.segs


def s1(fr, t):
    header(fr, TP, 1, 4)
    Hd(fr, t, [segs("Ogni obiettivo ha"), segs("*un nome* e un cognome.")], size=84)

    def k(d):
        card(d, MX, 760, 900, 470, "obiettivo 2027", "scheda")
        T(d, (MX + 50, 920), "Obiettivo: scritto", "M600", 42, GREY, maxw=800)
        T(d, (MX + 50, 1000), "Numero e data: ci sono", "M600", 42, GREY, maxw=800)
        T(d, (MX + 50, 1110), "Responsabile:", "M800", 52, NAVY, maxw=800)
        T(d, (MX + 470, 1110), typed("_ _ _ _ _ _", t, 1.2, 14), "M800", 52, ORANGE, maxw=400)
    fr.layer(k, pr(t, 0.45), rise=70)
    stamp(fr, 650, 1330, "DI CHI È?", ease(pr(t, 2.3, 0.3)))


def s2(fr, t):
    header(fr, TP, 2, 4)
    Hd(fr, t, [segs("*3 controlli.*")], size=100)
    dom = [("Un nome solo.", "non un ufficio, non la direzione"), ("Sa di esserlo.", "glielo dici, per iscritto"), ("Una verifica ogni mese.", "con una data in agenda")]
    for i, (q, a) in enumerate(dom):
        st, y = 0.5 + i * 0.95, 640 + i * 260

        def dr(d, i=i, q=q, a=a, st=st, y=y):
            card(d, MX, y, 900, 230, f"controllo {i + 1}", f"0{i + 1}", ORANGE if i == 2 else NAVY)
            T(d, (MX + 50, y + 135), typed(q, t, st + 0.15, 30), "M800", 46, NAVY, maxw=800)
            if pr(t, st + 0.6, 0.1) > 0:
                T(d, (MX + 50, y + 190), "> " + a, "MONO", 30, ORANGE if i == 2 else GREY, maxw=800)
        fr.layer(dr, pr(t, st), rise=70)


def s3(fr, t):
    header(fr, TP, 3, 4)
    Hd(fr, t, [segs("L'AI *prepara.*"), segs("Non *risponde.*")], size=96)

    def k(d):
        card(d, MX, 700, 900, 560, "cosa chiedo a Claude", "bozza")
        for i, s in enumerate(["riassumi i numeri del mese", "confrontali con l'obiettivo", "segna cosa è in ritardo"]):
            yy = 860 + i * 105
            if pr(t, 0.7 + i * 0.45, 0.1) > 0:
                tick(d, MX + 50, yy, True, 50, ORANGE if i == 2 else NAVY)
                T(d, (MX + 130, yy), typed(s, t, 0.7 + i * 0.45, 42), "M600", 38, NAVY, maxw=730)
        if t > 2.2:
            T(d, (MX + 450, 1195), "del risultato risponde una persona", "MONO", 28, GREY, "mm", maxw=840)
    fr.layer(k, pr(t, 0.4), rise=70)
    if t > 2.4:
        stamp(fr, MX + 540, 1330, "RISPONDI TU", pr(t, 2.4, 0.3))


REEL = [(s1, 3.4), (s2, 4.2), (s3, 3.5), (cta(TP, 4, 4, "METODO", p.GUIDA["METODO"]), 3.5)]

m.SPEC[DAY] = {"name": "nome_e_cognome"}
m.build_reel = lambda sp: REEL

m.STORIE[DAY] = [
 (TP, ["Quanti obiettivi hanno", "*un nome accanto?*"], "check", "conta adesso", ["gli obiettivi che hai scritto", "quelli con un nome accanto", "la differenza è il lavoro di oggi"], "rispondi con un numero"),
 (TP, ["Di tutti vuol dire", "*di nessuno.*"], "num", "un nome solo", ["Non un ufficio", "Non la direzione", "Una persona"], "un obiettivo, un responsabile"),
 (TP, ["Ogni obiettivo ha", "*un nome e un cognome.*"], "num", "oggi sul profilo", ["Un nome solo", "Sa di esserlo", "Una verifica ogni mese"], "oggi sul profilo: il reel"),
 (TP, ["Il responsabile", "*lo sa?*"], "check", "sì o no", ["glielo hai detto", "lo hai scritto", "avete fissato la prima verifica"], "rispondi con una parola"),
 ("claude in pratica", ["Claude prepara", "*il riepilogo.*"], "check", "cosa chiedo", ["riassumi i numeri del mese", "confrontali con l'obiettivo", "segna cosa è in ritardo"], "guide gratuite: controlia.it/libreria"),
]

if __name__ == "__main__":
    {"storie": m.run_storie, "reel": m.run_reel}[sys.argv[1]](DAY)
