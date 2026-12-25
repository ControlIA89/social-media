"""Campagna OBIETTIVI 2027, 26 dic 2026: reel "Prima del 2027, chiudi il 2026: 3 domande" (Bach, METODO) + 5 storie.
Nessun numero di risultato. Uso: python3 contenuti_2026_12_26_obiettivi.py storie|reel"""
import sys
import contenuti_2026_12_06_12 as m
import contenuti_2026_12_13_19 as p
from render2 import NAVY, ORANGE, GREY, card, pr, ease
from reels import Hd, header, T, tick, typed, stamp, cta, MX

DAY = "2026-12-26"
TP = "obiettivi 2027"
segs = m.segs


def s1(fr, t):
    header(fr, TP, 1, 4)
    Hd(fr, t, [segs("Prima del 2027,"), segs("*chiudi* il 2026.")], size=92)

    def k(d):
        card(d, MX, 760, 900, 470, "anno 2026", "aperto")
        T(d, (MX + 450, 930), "Tre domande.", "M800", 64, NAVY, "mm", maxw=800)
        T(d, (MX + 450, 1020), typed("Una pagina. Poi gli obiettivi.", t, 0.9, 26), "M600", 40, GREY, "mm", maxw=800)
        for i in range(3):
            if pr(t, 1.9 + i * 0.25, 0.1) > 0:
                x = MX + 195 + i * 180
                d.ellipse([x, 1090, x + 110, 1200], outline=ORANGE if i == 2 else NAVY, width=5)
                T(d, (x + 55, 1145), "?", "M800", 60, ORANGE if i == 2 else NAVY, "mm")
    fr.layer(k, pr(t, 0.45), rise=70)
    stamp(fr, 650, 1330, "DA CHIUDERE", ease(pr(t, 2.6, 0.3)))


def s2(fr, t):
    header(fr, TP, 2, 4)
    Hd(fr, t, [segs("Le *3 domande.*")], size=100)
    dom = [("Cosa ha funzionato?", "lo tengo"), ("Cosa non ha funzionato?", "lo cambio"), ("Cosa smetto di fare?", "lo tolgo")]
    for i, (q, a) in enumerate(dom):
        st, y = 0.5 + i * 0.95, 640 + i * 260

        def dr(d, i=i, q=q, a=a, st=st, y=y):
            card(d, MX, y, 900, 230, f"domanda {i + 1}", f"0{i + 1}", ORANGE if i == 2 else NAVY)
            T(d, (MX + 50, y + 135), typed(q, t, st + 0.15, 30), "M800", 46, NAVY, maxw=800)
            if pr(t, st + 0.6, 0.1) > 0:
                T(d, (MX + 50, y + 190), "> " + a, "MONO", 30, ORANGE if i == 2 else GREY, maxw=800)
        fr.layer(dr, pr(t, st), rise=70)


def s3(fr, t):
    header(fr, TP, 3, 4)
    Hd(fr, t, [segs("Claude *riordina.*"), segs("Tu *decidi.*")], size=96)

    def k(d):
        card(d, MX, 700, 900, 560, "cosa chiedo a Claude", "bozza")
        for i, s in enumerate(["leggi le mie note dell'anno", "raggruppale sotto le 3 domande", "dammi una pagina sola"]):
            yy = 860 + i * 105
            if pr(t, 0.7 + i * 0.45, 0.1) > 0:
                tick(d, MX + 50, yy, True, 50, ORANGE if i == 2 else NAVY)
                T(d, (MX + 130, yy), typed(s, t, 0.7 + i * 0.45, 42), "M600", 38, NAVY, maxw=730)
        if t > 2.2:
            T(d, (MX + 450, 1195), "cosa tenere lo decide chi firma", "MONO", 28, GREY, "mm", maxw=840)
    fr.layer(k, pr(t, 0.4), rise=70)
    if t > 2.4:
        stamp(fr, MX + 660, 1330, "DECIDI TU", pr(t, 2.4, 0.3))


REEL = [(s1, 3.4), (s2, 4.2), (s3, 3.5), (cta(TP, 4, 4, "METODO", p.GUIDA["METODO"]), 3.5)]

m.SPEC[DAY] = {"name": "chiudi_il_2026"}
m.build_reel = lambda sp: REEL

m.STORIE[DAY] = [
 (TP, ["Cosa ha funzionato", "*nel 2026?*"], "check", "scrivilo oggi", ["una cosa sola", "con un esempio vero", "su carta, non a mente"], "quello che ha funzionato si ripete"),
 (TP, ["Un anno si chiude", "*in una pagina.*"], "num", "tre righe", ["Cosa tengo", "Cosa cambio", "Cosa smetto"], "se serve più di una pagina, non è chiuso"),
 (TP, ["Prima del 2027,", "*chiudi il 2026.*"], "num", "oggi sul profilo", ["Cosa ha funzionato?", "Cosa non ha funzionato?", "Cosa smetto di fare?"], "oggi sul profilo: il reel"),
 (TP, ["Quale errore non", "*vuoi ripetere?*"], "check", "tre righe", ["cosa è successo", "cosa lo ha causato", "cosa cambi nel 2027"], "un errore scritto diventa una regola"),
 ("claude in pratica", ["Chiedi a Claude", "*la retrospettiva.*"], "check", "cosa chiedo", ["leggi le mie note dell'anno", "raggruppale sotto le 3 domande", "dammi una pagina sola"], "guide gratuite: controlia.it/libreria"),
]

if __name__ == "__main__":
    {"storie": m.run_storie, "reel": m.run_reel}[sys.argv[1]](DAY)
