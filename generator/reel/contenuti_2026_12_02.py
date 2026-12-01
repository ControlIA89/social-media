"""Carosello e storie del 2 dic 2026. Carosello: budget del personale 2027 in 4 passi.
Grafici illustrativi, senza valori.
Uso: python3 contenuti_2026_12_02.py [prefisso_fogli_di_controllo]"""
import os, sys
from PIL import Image
import render2 as r
from render2 import F, NAVY, ORANGE, WHITE, GREY, SOFT, card
from contenuti_2026_11_22_23 import (canvas, save, head, headline, story, rows_pill, rows_check,
                                     passo, T, tick, MEDIA, W, MX, B, I)

DAY = "2026-12-02"
N = 6
NAME = "carosello_budget_personale"
PASSI = ["Parti dall'organico di oggi", "Scrivi cosa cambia, e da che mese",
         "Calcola il costo azienda", "Mettilo nei mesi giusti"]


def slide(n, topic, draw):
    bg, ly, d = canvas(1350)
    head(d, 80, topic, n, N)
    draw(d)
    if n < N:
        d.text((MX, 1240), "scorri >>", font=F("MONOB", 28), fill=ORANGE)
    save(bg, ly, DAY, f"{NAME}_{n}.png", 1350 - 190)


def k1(d):
    y = headline(d, 290, [[("Budget del", B)], [("personale", I), (" in", B)], [("4 passi.", B)]], 96)
    card(d, MX, y + 10, 900, 440, "costo del personale 2027", "illustrativo")
    x0, yb = MX + 70, y + 350
    d.line([MX + 50, yb, MX + 850, yb], fill=SOFT, width=4)
    hs = [95, 95, 95, 105, 105, 105, 140, 110, 110, 110, 110, 185]
    for i, h in enumerate(hs):
        x = x0 + i * 64
        d.rounded_rectangle([x, yb - h, x + 44, yb], 8, fill=ORANGE if h > 130 else NAVY)
    T(d, (MX + 450, yb + 40), "gen  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  dic", "MONOB", 26, GREY, "mm")
    T(d, (MX + 450, y + 120), "dodici mesi uguali, qui, non esistono", "MONO", 26, GREY, "mm")


def k6(d):
    y = headline(d, 300, [[("L'AI ", B), ("prepara.", I)], [("Tu decidi.", B)]], 92)
    card(d, MX, y + 10, 900, 300, "cosa chiedo all'AI", "budget del personale")
    for k, s in enumerate(["Riordina il costo 2026 per ruolo", "Calcola i mesi di ingressi e uscite",
                           "Lavora su dati senza nomi"]):
        yy = y + 135 + k * 62
        tick(d, MX + 50, yy, True, 44, ORANGE if k == 0 else NAVY)
        T(d, (MX + 120, yy), s, "M600", 34, NAVY, maxw=740)
    y2 = y + 360
    r.rich(d, MX, y2 + 70, [("Commenta ", B), ("BUDGET.", I)], 80)
    d.rounded_rectangle([MX, y2 + 120, MX + 900, y2 + 220], 30, fill=ORANGE)
    T(d, (MX + 40, y2 + 170), "Ti mando la guida Cassa a 13 settimane.", "M800", 38, WHITE, maxw=820)


# ---------------------------------------------------------------- storie
def s1(d, y):
    card(d, MX, y, 900, 540, "ogni versione del budget", "budget 2027")
    rows_check(d, y, ["ha un numero e una data", "dice cosa è cambiato e perché",
                      "una sola è quella approvata"], step=110, size=36)
    T(d, (MX + 450, y + 485), "due file diversi, due budget diversi", "MONO", 28, GREY, "mm")


def s2(d, y):
    card(d, MX, y, 900, 560, "punto di pareggio", "controllo di gestione")
    rows_pill(d, y, (("parti", "dai costi fissi dell'anno", NAVY), ("guarda", "il margine su ogni vendita", NAVY),
                     ("trova", "le vendite che li coprono", ORANGE)), w=260)
    T(d, (MX + 450, y + 510), "sotto quella soglia, lavori in perdita", "MONO", 28, GREY, "mm")


def s3(d, y):
    card(d, MX, y, 900, 560, "budget del personale", "oggi sul profilo")
    for i, s in enumerate(PASSI):
        yy = y + 140 + i * 90
        d.text((MX + 50, yy), f"0{i + 1}", font=F("MONOB", 32), fill=ORANGE, anchor="lm")
        T(d, (MX + 130, yy), s, "M600", 36, NAVY, maxw=720)
    T(d, (MX + 450, y + 510), "il carosello di oggi", "MONO", 28, GREY, "mm")


def s4(d, y):
    card(d, MX, y, 900, 540, "dopo ogni risposta dell'AI, chiedo", "AI")
    rows_check(d, y, ["da quali dati sei partita?", "quali ipotesi hai fatto?",
                      "cosa non hai trovato?"], step=110, size=36)
    T(d, (MX + 450, y + 485), "un numero senza passaggi non lo firmo", "MONO", 28, GREY, "mm")


def s5(d, y):
    card(d, MX, y, 900, 560, "capitale circolante", "tesoreria")
    rows_pill(d, y, (("incassi", "in quanti giorni ti pagano", NAVY), ("scorte", "quanti giorni restano ferme", NAVY),
                     ("fornitori", "in quanti giorni paghi tu", ORANGE)), w=260)
    T(d, (MX + 450, y + 510), "guide gratuite: controlia.it/libreria", "MONO", 28, GREY, "mm")


if __name__ == "__main__":
    slide(1, "budget 2027", k1)
    slide(2, "passo 1", passo("01", [[("Parti dall'organico", B)], [("di ", B), ("oggi.", I)]],
                              ["Una riga per persona: ruolo e centro di costo.", "Non una percentuale sul totale 2026."]))
    slide(3, "passo 2", passo("02", [[("Scrivi cosa cambia,", B)], [("e da che ", B), ("mese.", I)]],
                              ["Assunzioni, uscite, aumenti, passaggi di livello.", "Chi entra a settembre pesa quattro mesi."]))
    slide(4, "passo 3", passo("03", [[("Calcola il", B)], [("costo azienda.", I)]],
                              ["Retribuzione, contributi, TFR, mensilità aggiuntive.", "Nel budget non entra la busta paga."]))
    slide(5, "passo 4", passo("04", [[("Mettilo nei", B)], [("mesi giusti.", I)]],
                              ["Mensilità aggiuntive, premi e ferie hanno il loro mese.", "Poi porta tutto nel budget di cassa."]))
    slide(6, "il prossimo passo", k6)
    story(DAY, 1, "budget 2027", [[("Il budget ha una", B)], [("versione ", B), ("sola.", I)]], s1)
    story(DAY, 2, "controllo di gestione", [[("Quanto devi vendere", B)], [("per ", B), ("coprire i costi?", I)]], s2)
    story(DAY, 3, "budget 2027", [[("Budget del personale", B)], [("in ", B), ("4 passi.", I)]], s3)
    story(DAY, 4, "AI per la finanza", [[("Chiedi all'AI", B)], [("i ", B), ("passaggi.", I)]], s4)
    story(DAY, 5, "tesoreria", [[("La cassa si ferma", B)], [("in ", B), ("tre posti.", I)]], s5)

    if len(sys.argv) > 1:
        for pref, names in (("s", [f"storia_{i}.png" for i in range(1, 6)]),
                            ("c", [f"{NAME}_{i}.png" for i in range(1, N + 1)])):
            ims = [Image.open(os.path.join(MEDIA, DAY, n)) for n in names]
            ims = [im.resize((540, int(540 * im.height / im.width))) for im in ims]
            sh = Image.new("RGB", (540 * 3, max(i.height for i in ims) * ((len(ims) + 2) // 3)), "white")
            for i, im in enumerate(ims):
                sh.paste(im, (540 * (i % 3), (i // 3) * im.height))
            sh.save(f"{sys.argv[1]}_{pref}.png")
