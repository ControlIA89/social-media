"""Campagna OBIETTIVI 2027, 24 dic 2026: reel "Un obiettivo senza numero è un desiderio" (Bach, METODO) + 5 storie.
Nessun numero di risultato: la frase d'esempio è generica. Uso: python3 contenuti_2026_12_24_obiettivi.py storie|reel"""
import sys
import contenuti_2026_12_06_12 as m
import contenuti_2026_12_13_19 as p
from render2 import NAVY, ORANGE, GREY, card, pr, ease
from reels import Hd, header, T, tick, typed, stamp, cta, MX

DAY = "2026-12-24"
TP = "obiettivi 2027"
segs = m.segs


def s1(fr, t):
    header(fr, TP, 1, 4)
    Hd(fr, t, [segs("Un obiettivo"), segs("senza *numero*"), segs("è un *desiderio.*")], size=90)

    def k(d):
        card(d, MX, 860, 900, 400, "obiettivo 2027", "bozza")
        T(d, (MX + 50, 1010), typed("«Nel 2027 voglio crescere.»", t, 0.8, 24), "M800", 46, NAVY, maxw=800)
        if t > 2.0:
            for i, s in enumerate(["quanto?", "entro quando?", "chi?"]):
                if pr(t, 2.0 + i * 0.25, 0.1) > 0:
                    x = MX + 50 + i * 280
                    d.rounded_rectangle([x, 1110, x + 250, 1190], 22, outline=NAVY, width=4)
                    T(d, (x + 125, 1150), s, "MONO", 28, GREY, "mm", maxw=230)
    fr.layer(k, pr(t, 0.5), rise=70)
    stamp(fr, 640, 1330, "DESIDERIO", ease(pr(t, 2.7, 0.3)))


def s2(fr, t):
    header(fr, TP, 2, 4)
    Hd(fr, t, [segs("Tre passi per"), segs("*scriverlo.*")], size=92)
    passi = [("Una frase", "cosa vuoi ottenere"), ("Un numero", "con una data"), ("Un nome", "chi ne risponde")]
    for i, (nm, q) in enumerate(passi):
        st, y = 0.6 + i * 0.8, 700 + i * 250

        def dr(d, i=i, nm=nm, q=q, st=st, y=y):
            card(d, MX, y, 900, 220, f"passo {i + 1}", f"0{i + 1}", ORANGE if i == 1 else NAVY)
            tick(d, MX + 40, y + 146, pr(t, st + 0.45, 0.1) > 0, 56, ORANGE)
            T(d, (MX + 125, y + 146), nm, "M800", 44, NAVY, maxw=290)
            T(d, (MX + 430, y + 146), q, "M600", 34, GREY, maxw=440)
        fr.layer(dr, pr(t, st), rise=70)


def s3(fr, t):
    header(fr, TP, 3, 4)
    Hd(fr, t, [segs("Claude *riscrive.*"), segs("Tu *decidi.*")], size=96)

    def k(d):
        card(d, MX, 700, 900, 560, "cosa chiedo a Claude", "bozza")
        for i, s in enumerate(["trasforma la frase in indicatore", "proponi come misurarlo ogni mese", "dimmi cosa manca"]):
            yy = 860 + i * 105
            if pr(t, 0.7 + i * 0.45, 0.1) > 0:
                tick(d, MX + 50, yy, True, 50, ORANGE if i == 0 else NAVY)
                T(d, (MX + 130, yy), typed(s, t, 0.7 + i * 0.45, 42), "M600", 38, NAVY, maxw=730)
        if t > 2.2:
            T(d, (MX + 450, 1195), "l'obiettivo lo decide chi firma", "MONO", 28, GREY, "mm", maxw=840)
    fr.layer(k, pr(t, 0.4), rise=70)
    if t > 2.4:
        stamp(fr, MX + 660, 1330, "DECIDI TU", pr(t, 2.4, 0.3))


REEL = [(s1, 3.6), (s2, 4.0), (s3, 3.5), (cta(TP, 4, 4, "METODO", p.GUIDA["METODO"]), 3.5)]

m.SPEC[DAY] = {"name": "obiettivo_senza_numero"}
m.build_reel = lambda sp: REEL

m.STORIE[DAY] = [
 (TP, ["Qual è l'obiettivo 2027", "*che non hai scritto?*"], "check", "scrivilo oggi", ["una frase sola", "senza giri di parole", "su carta, non a mente"], "finché resta a mente, è un desiderio"),
 (TP, ["Un obiettivo ha", "*quattro pezzi.*"], "num", "per scriverlo bene", ["Un numero: quanto", "Una data: entro quando", "Un responsabile: chi", "Una verifica: ogni mese"], "se ne manca uno, non si può seguire"),
 (TP, ["Un obiettivo senza", "*numero è un desiderio.*"], "num", "oggi sul profilo", ["Una frase: cosa vuoi ottenere", "Un numero, con una data", "Un nome: chi ne risponde"], "oggi sul profilo: il reel"),
 (TP, ["Come sapresti che", "*l'hai raggiunto?*"], "check", "la prova", ["quale dato guarderesti", "in quale file si trova", "chi lo aggiorna"], "se non sai rispondere, manca il numero"),
 ("claude in pratica", ["Chiedi a Claude", "*di riscriverlo.*"], "check", "cosa chiedo", ["trasforma la frase in indicatore", "proponi come misurarlo", "dimmi cosa manca"], "guide gratuite: controlia.it/libreria"),
]

if __name__ == "__main__":
    {"storie": m.run_storie, "reel": m.run_reel}[sys.argv[1]](DAY)
