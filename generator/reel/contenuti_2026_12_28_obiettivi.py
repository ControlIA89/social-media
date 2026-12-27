"""Campagna OBIETTIVI 2027, 28 dic 2026: carosello di 6 immagini "Dall'obiettivo al lunedì mattina" (1080x1350, CONTROLLO) + 5 storie.
Nessun numero di risultato. Fatti sui progetti Claude verificati su support.claude.com il 27 dic 2026
(progetti disponibili su tutti i piani, piano gratuito massimo 5 progetti, istruzioni di progetto).
Uso: python3 contenuti_2026_12_28_obiettivi.py storie|carosello"""
import sys
import contenuti_2026_12_06_12 as m
import contenuti_2026_12_13_19 as p
import render2 as r
from render2 import NAVY, ORANGE, WHITE, GREY, card
from reels import T, tick, MX, B, I
from contenuti_2026_11_22_23 import headline, passo

DAY = "2026-12-28"
TP = "obiettivi 2027"


def cover(d):
    y = headline(d, 290, [[("Dall'obiettivo", B)], [("al ", B), ("lunedì mattina.", I)]], 92)
    T(d, (MX, y + 10), "Un obiettivo vive nelle settimane, non a dicembre.", "M600", 36, GREY, maxw=900)
    y += 70
    card(d, MX, y + 20, 900, 380, "dall'anno alla settimana", "4 passi")
    for i, s in enumerate(["obiettivo", "indicatore", "azione", "revisione"]):
        x = MX + 40 + i * 208
        d.rounded_rectangle([x, y + 170, x + 196, y + 270], 22, fill=ORANGE if i == 2 else NAVY)
        T(d, (x + 98, y + 220), s, "M800", 28, WHITE, "mm", maxw=184)
    T(d, (MX + 450, y + 340), "anno · mese · settimana", "MONO", 26, GREY, "mm", maxw=840)


def closing(d):
    y = headline(d, 300, [[("Claude prepara.", B)], [("Tu ", B), ("decidi.", I)]], 92)
    card(d, MX, y + 10, 900, 300, "un progetto Claude", "ogni lunedì")
    for k, s in enumerate(["Obiettivi nelle istruzioni del progetto", "Il lunedì porti i numeri",
                           "Claude prepara il punto, tu scegli l'azione"]):
        yy = y + 135 + k * 62
        tick(d, MX + 50, yy, True, 44, ORANGE if k == 0 else NAVY)
        T(d, (MX + 120, yy), s, "M600", 34, NAVY, maxw=740)
    y2 = y + 360
    r.rich(d, MX, y2 + 70, [("Commenta ", B), ("CONTROLLO.", I)], 64)
    d.rounded_rectangle([MX, y2 + 120, MX + 900, y2 + 220], 30, fill=ORANGE)
    T(d, (MX + 40, y2 + 170), "Ti mando la Checklist chiusura mensile in 5 giorni.", "M800", 38, WHITE, maxw=820)


p.CAR[DAY] = ("carosello_obiettivo_lunedi", [
  (TP, cover),
  ("passo 1", passo("01", [[("Scrivi", B)], [("l'obiettivo.", I)]], ["Una frase, un numero, una data.", "Lo decide chi firma."])),
  ("passo 2", passo("02", [[("Scegli", B)], [("l'indicatore.", I)]], ["Un numero che leggi ogni mese.", "Uno solo per obiettivo."])),
  ("passo 3", passo("03", [[("Un'azione", B)], [("a ", B), ("settimana.", I)]], ["La scrivi il lunedì mattina.", "Ha un giorno e un nome."])),
  ("passo 4", passo("04", [[("Rivedi", B)], [("ogni ", B), ("mese.", I)]], ["Indicatore contro obiettivo.", "Poi decidi cosa cambiare."])),
  ("il prossimo passo", closing)])

m.STORIE[DAY] = [
 (TP, ["Quante azioni hai", "*questa settimana?*"], "check", "una domanda per oggi", ["per il tuo obiettivo 2027", "ne basta una", "scritta, con un giorno"], "rispondi con un numero"),
 (TP, ["Dall'obiettivo", "*al lunedì.*"], "num", "oggi sul profilo", ["Obiettivo: numero e data", "Indicatore: ogni mese", "Azione: una a settimana", "Revisione: ogni mese"], "oggi sul profilo: il carosello"),
 (TP, ["Un progetto,", "*i tuoi obiettivi.*"], "check", "con Claude", ["obiettivi nelle istruzioni", "il lunedì porti i numeri", "Claude prepara il punto"], "piano gratuito: massimo 5 progetti"),
 (TP, ["Ogni quanto", "*li rileggi?*"], "check", "una domanda per oggi", ["a dicembre è tardi", "ogni mese vedi lo scostamento", "ogni lunedì scegli l'azione"], "rispondi: settimana, mese o mai"),
 (TP, ["Lunedì prossimo,", "*tre domande.*"], "check", "ogni lunedì", ["cosa ho fatto per l'obiettivo", "cosa dice l'indicatore", "qual è la prossima azione"], "guide gratuite: controlia.it/libreria"),
]

if __name__ == "__main__":
    {"storie": lambda: m.run_storie(DAY), "carosello": lambda: p.run_carosello(DAY)}[sys.argv[1]]()
