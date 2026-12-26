"""Campagna OBIETTIVI 2027, 27 dic 2026: immagine singola "Massimo 3 obiettivi. Gli altri sono rumore." (1080x1350, CONTROLLO) + 5 storie.
Nessun numero di risultato. Uso: python3 contenuti_2026_12_27_obiettivi.py storie|immagine"""
import sys
import contenuti_2026_12_06_12 as m
from render2 import NAVY, ORANGE, GREY, card
from reels import T, tick, MX, B, I
from contenuti_2026_11_22_23 import canvas, save, head, headline

DAY = "2026-12-27"
TP = "obiettivi 2027"
segs = m.segs


def immagine():
    bg, ly, d = canvas(1350)
    head(d, 80, TP, 1, 0)
    y = headline(d, 250, [[("Massimo", B)], [("3 obiettivi.", I)]], 120)
    T(d, (MX, y + 10), "Gli altri sono rumore.", "M600", 46, GREY, maxw=900)
    y += 90
    card(d, MX, y, 900, 430, "obiettivi 2027", "3 di 3")
    for i, s in enumerate(["uno per crescere", "uno per i margini", "uno per la cassa"]):
        yy = y + 160 + i * 95
        tick(d, MX + 50, yy, True, 50, ORANGE if i == 2 else NAVY)
        T(d, (MX + 130, yy), s, "M600", 42, NAVY, maxw=730)
    T(d, (MX + 450, y + 495), "il quarto? aspetta che uno dei tre sia chiuso", "MONO", 28, GREY, "mm", maxw=880)
    save(bg, ly, DAY, "immagine_massimo_3_obiettivi.png", 1350 - 190)


m.STORIE[DAY] = [
 (TP, ["Quanti obiettivi", "*hai scritto?*"], "check", "contali oggi", ["se sono più di tre", "nessuno è una priorità", "sono una lista di cose da fare"], "la priorità è ciò che viene prima del resto"),
 (TP, ["Massimo", "*3 obiettivi.*"], "num", "oggi sul profilo", ["Uno per crescere", "Uno per i margini", "Uno per la cassa"], "oggi sul profilo: il post"),
 (TP, ["Come scegli", "*i tre.*"], "num", "tre filtri", ["Dipende da te", "Si misura con un numero", "Cambia l'anno se lo raggiungi"], "se non passa i tre filtri, aspetta"),
 (TP, ["A quale obiettivo", "*rinunci?*"], "check", "una domanda per oggi", ["scegliere è togliere", "ogni sì costa un no", "scrivi anche cosa rimandi"], "un obiettivo rimandato non è perso"),
 (TP, ["Tre obiettivi,", "*una pagina.*"], "check", "per ognuno", ["un numero e una data", "un responsabile", "una verifica ogni mese"], "guide gratuite: controlia.it/libreria"),
]

if __name__ == "__main__":
    {"storie": lambda: m.run_storie(DAY), "immagine": immagine}[sys.argv[1]]()
