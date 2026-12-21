"""Auguri di Natale, 23 dic 2026 (decisione di Emanuele del 20-21 dic). Reel breve con Bach + 5 storie leggere.
Nessun numero, nessuna parola chiave. Uso: python3 contenuti_2026_12_23_auguri.py storie|reel"""
import sys
import contenuti_2026_12_06_12 as m
import render2 as r
from render2 import F, NAVY, ORANGE, WHITE, GREY, card, pr, ease
from reels import Hd, header, T, tick, typed, stamp, MX, B, I

DAY = "2026-12-23"
TP = "auguri"
segs = m.segs


def s1(fr, t):
    header(fr, TP, 1, 3)
    Hd(fr, t, [segs("Ultimo giorno"), segs("*prima delle feste.*")], size=86)

    def k(d):
        card(d, MX, 760, 900, 520, "chiusura dell'anno", "dicembre")
        for i, s in enumerate(["il mese è chiuso", "il budget è scritto", "la pausa"]):
            yy = 900 + i * 120
            tick(d, MX + 60, yy, pr(t, 0.9 + i * 0.6, 0.1) > 0, 56, ORANGE if i == 2 else NAVY)
            T(d, (MX + 150, yy), s, "M600", 40, NAVY, maxw=680)
    fr.layer(k, pr(t, 0.4), rise=70)
    stamp(fr, 720, 1210, "PAUSA", ease(pr(t, 2.7, 0.35)))


def s2(fr, t):
    header(fr, TP, 2, 3)
    Hd(fr, t, [segs("Grazie a chi"), segs("mi ha *letto*"), segs("quest'anno.")], size=90)

    def k(d):
        card(d, MX, 900, 900, 380, "dal 24 dicembre", "sul profilo")
        T(d, (MX + 50, 1040), typed("Obiettivi 2027:", t, 1.0, 20), "M800", 44, NAVY, maxw=800)
        T(d, (MX + 50, 1120), typed("come scriverli e come seguirli,", t, 1.8, 26), "M600", 36, NAVY, maxw=800)
        T(d, (MX + 50, 1180), typed("anche con l'aiuto dell'AI.", t, 3.0, 26), "M600", 36, ORANGE, maxw=800)
    fr.layer(k, pr(t, 0.6), rise=70)


def s3(fr, t):
    header(fr, TP, 3, 3)
    fr.layer(lambda d: r.rich(d, 0, 640, [("Buon", B)], 150, True), pr(t, 0.05))
    fr.layer(lambda d: r.rich(d, 0, 840, [("Natale.", I)], 190, True), pr(t, 0.35))

    def k(d):
        card(d, MX, 1000, 900, 300, "da ControlIA", "auguri")
        T(d, (MX + 450, 1150), "Buone feste a te e alla tua squadra.", "M600", 38, NAVY, "mm", maxw=800)
        T(d, (MX + 450, 1225), "Ci rivediamo domani.", "MONO", 30, GREY, "mm", maxw=800)
    fr.layer(k, pr(t, 0.9), rise=70)


REEL = [(s1, 3.8), (s2, 4.6), (s3, 3.6)]

m.SPEC[DAY] = {"name": "auguri_natale"}
m.build_reel = lambda sp: REEL

m.STORIE[DAY] = [
 (TP, ["Ultimo giorno", "*prima delle feste?*"], "check", "prima di chiudere", ["la cassa delle prossime settimane", "i pagamenti di gennaio", "la risposta automatica in email"], "poi si stacca davvero"),
 (TP, ["Il 2026 in", "*tre righe.*"], "check", "da scrivere stasera", ["cosa ha funzionato", "cosa non rifarei", "cosa ho imparato"], "cinque minuti, carta e penna"),
 (TP, ["Buon", "*Natale.*"], "num", "oggi sul profilo", ["Grazie a chi mi ha letto", "Una pausa vera", "Poi gli obiettivi 2027"], "oggi sul profilo: il reel"),
 (TP, ["Dal 24:", "*obiettivi 2027.*"], "num", "nei prossimi giorni", ["Un obiettivo con un numero", "Chi lo segue, e quando", "Come aiuta l'AI"], "si scrivono a dicembre, si fanno a gennaio"),
 (TP, ["Buone", "*feste.*"], "check", "da ControlIA", ["grazie per quest'anno", "una pausa vera", "ci rivediamo domani"], "guide gratuite: controlia.it/libreria"),
]

if __name__ == "__main__":
    {"storie": m.run_storie, "reel": m.run_reel}[sys.argv[1]](DAY)
