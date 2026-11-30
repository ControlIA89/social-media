"""Reel e storie del 1 dic 2026 (e storia di recupero del 30 nov, ore 20:00).
Reel: budget delle vendite 2027 in 3 passi (clienti, prezzi, mesi). Grafici illustrativi, senza valori.
Uso: python3 contenuti_2026_12_01.py preview|full|storie|oggi
"""
import sys, os, subprocess
from PIL import Image
import render2 as r
from render2 import F, NAVY, ORANGE, WHITE, GREY, SOFT, card, pill, pr, ease
from reels import Hd, header, T, pillL, tick, typed, stamp, cta, frame, W, H, FPS, MX, B, I, S
import contenuti_2026_11_22_23 as c

MEDIA = c.MEDIA
DAY = "2026-12-01"
TMP = "/home/claude/reel"
TP = "budget 2027"
NAME = "budget_vendite_3_passi"
PASSI = [("Clienti", "parti da chi compra già"), ("Prezzi", "applica il listino 2027"),
         ("Mesi", "distribuisci con la stagionalità")]
BARS = [0.42, 0.50, 0.66, 0.74, 0.60, 0.82, 0.70, 0.34, 0.78, 0.90, 0.84, 0.58]
MESI = ["g", "f", "m", "a", "m", "g", "l", "a", "s", "o", "n", "d"]


# ---------------------------------------------------------------- reel
def v1(fr, t):
    header(fr, TP, 1, 4)
    Hd(fr, t, [[("Chiudi il budget", B)], [("vendite 2027", B)], [("in ", B), ("3 passi.", I)]], size=86)

    def k(d):
        card(d, MX, 800, 900, 560, "budget vendite · dodici mesi", "illustrativo")
        x0, y0, h = MX + 60, 900, 330
        d.line([x0, y0 + h, x0 + 780, y0 + h], fill=SOFT, width=4)
        for i, b in enumerate(BARS):
            q = ease(pr(t, 0.7 + i * 0.1, 0.35))
            x = x0 + 8 + i * 65
            if q > 0:
                d.rounded_rectangle([x, y0 + h - max(12, h * b * q), x + 46, y0 + h], 10,
                                    fill=ORANGE if i == 9 else NAVY)
            T(d, (x + 23, y0 + h + 40), MESI[i], "MONOB", 28, GREY, "mm")
    fr.layer(k, pr(t, 0.45), rise=70)


def v2(fr, t):
    header(fr, TP, 2, 4)
    Hd(fr, t, [[("Clienti, prezzi,", B)], [("poi ", B), ("i mesi.", I)]], size=92)
    for i, (nm, q) in enumerate(PASSI):
        st, y = 0.6 + i * 0.75, 700 + i * 250

        def dr(d, i=i, nm=nm, q=q, st=st, y=y):
            card(d, MX, y, 900, 220, f"passo {i + 1}", f"0{i + 1}", ORANGE if i == 0 else NAVY)
            tick(d, MX + 40, y + 146, pr(t, st + 0.45, 0.1) > 0, 56, ORANGE)
            T(d, (MX + 125, y + 146), nm, "M800", 44, NAVY)
            T(d, (MX + 360, y + 146), q, "M600", 32, GREY, maxw=510)
        fr.layer(dr, pr(t, st), rise=70)


def v3(fr, t):
    header(fr, TP, 3, 4)
    Hd(fr, t, [[("L'AI prepara.", B)], [("Tu ", B), ("decidi.", I)]], size=96)

    def k(d):
        card(d, MX, 700, 900, 560, "cosa delego all'AI", "budget vendite")
        for i, s in enumerate(["riordina lo storico per cliente", "propone la ripartizione nei mesi",
                               "segnala i clienti senza ipotesi"]):
            yy = 860 + i * 105
            if pr(t, 0.8 + i * 0.45, 0.1) > 0:
                tick(d, MX + 50, yy, True, 50, ORANGE if i == 0 else NAVY)
                T(d, (MX + 130, yy), typed(s, t, 0.8 + i * 0.45, 40), "M600", 38, NAVY, maxw=730)
        if t > 2.4:
            T(d, (MX + 450, 1195), "i numeri li conferma chi vende", "MONO", 28, GREY, "mm")
    fr.layer(k, pr(t, 0.45), rise=70)
    if t > 2.5:
        stamp(fr, MX + 700, 1330, "FIRMA TU", pr(t, 2.5, 0.3))


REEL = [(v1, 3.2), (v2, 3.8), (v3, 3.6),
        (cta(TP, 4, 4, "BUDGET", ["Ti mando la guida gratuita:", "Previsione di cassa a 13 settimane."]), 3.6)]


# ---------------------------------------------------------------- storie
def s0(d, y):
    card(d, MX, y, 900, 540, "budget 2027", "dicembre")
    c.rows_check(d, y, ["ogni ipotesi ha un nome e una data", "vendite, costi e cassa si parlano",
                        "le date di revisione sono in agenda"], step=110, size=36)
    T(d, (MX + 450, y + 480), "se manca una riga, non è chiuso", "MONO", 28, GREY, "mm")


def s1(d, y):
    card(d, MX, y, 900, 540, "clienti nuovi", "budget 2027")
    c.rows_check(d, y, ["quanti contatti ti servono", "quanti diventano clienti",
                        "da che mese iniziano a fatturare"], step=110, size=38)
    T(d, (MX + 450, y + 480), "un'ipotesi a parte, non una percentuale", "MONO", 28, GREY, "mm")


def s2(d, y):
    card(d, MX, y, 900, 580, "margine di contribuzione", "come si legge")
    c.rows_pill(d, y, (("ricavi", "quanto vendi", NAVY), ("variabili", "quanto ti costa venderlo", NAVY),
                       ("margine", "quanto resta per i fissi", ORANGE)), w=280)
    T(d, (MX + 450, y + 520), "prima il margine, poi i costi fissi", "MONO", 28, GREY, "mm")


def s3(d, y):
    card(d, MX, y, 900, 540, "budget delle vendite", "oggi sul profilo")
    for i, (nm, q) in enumerate(PASSI):
        yy = y + 150 + i * 105
        d.text((MX + 50, yy), f"0{i + 1}", font=F("MONOB", 34), fill=ORANGE, anchor="lm")
        T(d, (MX + 130, yy), nm, "M800", 38, NAVY)
        T(d, (MX + 340, yy), q, "M600", 30, GREY, maxw=520)
    T(d, (MX + 450, y + 480), "oggi sul profilo: il reel", "MONO", 28, GREY, "mm")


def s4(d, y):
    card(d, MX, y, 900, 580, "prezzo netto", "budget 2027")
    c.rows_pill(d, y, (("sconti", "quelli che concedi già", NAVY), ("premi", "quelli di fine anno", NAVY),
                       ("netto", "il prezzo che incassi", ORANGE)), w=280)
    T(d, (MX + 450, y + 520), "nel budget entra il netto, non il listino", "MONO", 28, GREY, "mm")


def s5(d, y):
    card(d, MX, y, 900, 560, "margine per commessa", "controllo di gestione")
    c.rows_check(d, y, ["le ore lavorate", "i materiali e i costi esterni",
                        "il ricavo fatturato"], step=110, size=38)
    T(d, (MX + 450, y + 480), "la guida gratuita è nella libreria", "MONO", 28, GREY, "mm")
    T(d, (MX + 450, y + 522), "controlia.it/libreria", "MONOB", 28, ORANGE, "mm")


def sheet(day, ns, name):
    ims = [Image.open(os.path.join(MEDIA, day, f"storia_{i}.png")).resize((540, 960)) for i in ns]
    sh = Image.new("RGB", (540 * len(ims), 960))
    for i, im in enumerate(ims):
        sh.paste(im, (540 * i, 0))
    sh.save(os.path.join(TMP, name))


def oggi():
    os.makedirs(os.path.join(MEDIA, "2026-11-30"), exist_ok=True)
    c.story("2026-11-30", 5, "budget 2027", [[("Dicembre: il budget", B)], [("si ", B), ("chiude.", I)]], s0)
    sheet("2026-11-30", [5], "sheet_storia_30.png")


def storie():
    c.story(DAY, 1, "budget 2027", [[("I clienti nuovi", B)], [("vanno ", B), ("a parte.", I)]], s1)
    c.story(DAY, 2, "controllo di gestione", [[("Guarda prima", B)], [("il ", B), ("margine.", I)]], s2)
    c.story(DAY, 3, "budget 2027", [[("Budget vendite", B)], [("in ", B), ("3 passi.", I)]], s3)
    c.story(DAY, 4, "budget 2027", [[("Gli sconti vanno", B)], [("nel ", B), ("budget.", I)]], s4)
    c.story(DAY, 5, "controllo di gestione", [[("Ogni commessa", B)], [("ha il suo ", B), ("margine.", I)]], s5)
    sheet(DAY, range(1, 6), "sheet_storie_01.png")


if __name__ == "__main__":
    mode = sys.argv[1]
    os.makedirs(TMP, exist_ok=True)
    out_dir = os.path.join(MEDIA, DAY)
    os.makedirs(out_dir, exist_ok=True)
    if mode == "storie":
        storie()
    elif mode == "oggi":
        oggi()
    elif mode == "preview":
        ims = [frame(REEL, i, d - 0.3).resize((540, 960)) for i, (_, d) in enumerate(REEL)]
        ims.append(frame(REEL, 0, 1.6).resize((540, 960)))
        sh = Image.new("RGB", (540 * len(ims), 960))
        for i, im in enumerate(ims):
            sh.paste(im, (540 * i, 0))
        sh.save(os.path.join(TMP, f"sheet_{NAME}.png"))
    else:
        files = []
        for i, (_, dur) in enumerate(REEL):
            out = os.path.join(TMP, f"s_{NAME}_{i}.mp4")
            p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                                  "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18",
                                  "-preset", "veryfast", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
            for k in range(round(dur * FPS)):
                p.stdin.write(frame(REEL, i, k / FPS).tobytes())
            p.stdin.close()
            assert p.wait() == 0
            files.append(out)
        lst = os.path.join(TMP, f"l_{NAME}.txt")
        with open(lst, "w") as f:
            for x in files:
                f.write(f"file '{x}'\n")
        muto = os.path.join(TMP, f"muto_{NAME}.mp4")
        subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst,
                               "-c", "copy", muto])
        dur = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of",
                                       "csv=p=0", muto]).decode().strip()
        wav = os.path.join(TMP, f"musica_{NAME}.wav")
        subprocess.check_call([sys.executable, os.path.join(S, "musica_classica.py"), "bach", dur, wav])
        subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-i", muto, "-i", wav, "-filter_complex",
                               "[1:a]lowpass=f=7000,highpass=f=40,loudnorm=I=-19:TP=-2[a]", "-map", "0:v",
                               "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest",
                               os.path.join(out_dir, f"reel_{NAME}_bach.mp4")])
        frame(REEL, 0, REEL[0][1] - 0.3).save(os.path.join(out_dir, f"cover_{NAME}.png"))
        for x in files + [lst, muto, wav]:
            os.remove(x)
        print("done", NAME, dur)
