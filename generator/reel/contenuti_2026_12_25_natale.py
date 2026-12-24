"""Campagna OBIETTIVI 2027, 25 dic 2026: immagine singola di auguri di Natale (1080x1350) + 5 storie leggere.
Nessun contenuto tecnico, nessun numero, nessuna parola chiave. Uso: python3 contenuti_2026_12_25_natale.py storie|immagine"""
import sys
import contenuti_2026_12_06_12 as m
from render2 import NAVY, ORANGE, GREY, card
from reels import T, tick, MX, B, I
from contenuti_2026_11_22_23 import canvas, save, head, headline

DAY = "2026-12-25"
TP = "auguri"
segs = m.segs


def immagine():
    bg, ly, d = canvas(1350)
    head(d, 80, TP, 1, 0)
    y = headline(d, 300, [[("Buon", B)], [("Natale.", I)]], 140)
    card(d, MX, y + 30, 900, 440, "25 dicembre", "oggi")
    for i, s in enumerate(["il computer resta spento", "i numeri aspettano", "il tempo è per chi c'è"]):
        yy = y + 170 + i * 95
        tick(d, MX + 50, yy, True, 50, ORANGE if i == 2 else NAVY)
        T(d, (MX + 130, yy), s, "M600", 40, NAVY, maxw=730)
    T(d, (MX + 450, y + 425), "buone feste a te e alla tua squadra", "MONO", 28, GREY, "mm", maxw=840)
    save(bg, ly, DAY, "immagine_buon_natale.png", 1350 - 190)


m.STORIE[DAY] = [
 (TP, ["Buon", "*Natale.*"], "check", "25 dicembre", ["il computer resta spento", "le email aspettano", "il tempo è per chi c'è"], "i numeri, per oggi, aspettano"),
 (TP, ["Oggi nessun", "*numero.*"], "num", "una sola regola", ["Niente file", "Niente scadenze", "Niente riunioni"], "per un giorno si può"),
 (TP, ["Gli auguri", "*sul profilo.*"], "num", "oggi sul profilo", ["Un grazie", "Un augurio", "Nessun consiglio"], "oggi sul profilo: il post"),
 (TP, ["A chi dici *grazie*", "quest'anno?"], "check", "una domanda per oggi", ["a chi ha lavorato con te", "a chi ti ha detto di no", "a chi ti ha aspettato a casa"], "non serve scriverlo: basta dirlo"),
 (TP, ["Buona", "*serata.*"], "check", "da domani", ["si torna agli obiettivi 2027", "tre domande per chiudere il 2026", "con calma"], "guide gratuite: controlia.it/libreria"),
]

if __name__ == "__main__":
    {"storie": lambda: m.run_storie(DAY), "immagine": immagine}[sys.argv[1]]()
