"""Reel e storie del 4 dic 2026.
Reel: controlla il budget 2027 in 3 passi prima di firmarlo (quadra, regge, scritto). Nessun valore.
Uso: python3 contenuti_2026_12_04.py preview|full|storie
"""
import sys, os, subprocess
from PIL import Image
import render2 as r
from render2 import F, NAVY, ORANGE, WHITE, GREY, SOFT, card, pill, pr, ease
from reels import Hd, header, T, pillL, tick, typed, stamp, cta, frame, W, H, FPS, MX, B, I, S
import contenuti_2026_11_22_23 as c

MEDIA = c.MEDIA
DAY = "2026-12-04"
TMP = "/home/claude/reel"
TP = "budget 2027"
NAME = "controlla_budget_3_passi"
PASSI = [("Quadra", "i prospetti si parlano"), ("Regge", "anche se va peggio"),
         ("Scritto", "ipotesi con nome e data")]
PEZZI = ["vendite", "costi", "cassa"]


# ---------------------------------------------------------------- reel
def v1(fr, t):
    header(fr, TP, 1, 4)
    Hd(fr, t, [[("Controlla il", B)], [("budget 2027", B)], [("in ", B), ("3 passi.", I)]], size=86)

    def k(d):
        card(d, MX, 800, 900, 520, "budget 2027 · prima della firma", "bozza")
        for i, s in enumerate(PEZZI):
            x = MX + 50 + i * 275
            if pr(t, 0.7 + i * 0.3, 0.1) > 0:
                d.rounded_rectangle([x, 930, x + 250, 1030], 22, fill=NAVY)
                T(d, (x + 125, 980), s, "M800", 38, WHITE, "mm")
                d.line([x + 125, 1030, x + 125, 1090], fill=NAVY, width=5)
        q = ease(pr(t, 1.5, 0.6))
        if q > 0:
            d.line([MX + 175, 1090, MX + 175 + 550 * q, 1090], fill=NAVY, width=5)
        if pr(t, 2.0, 0.1) > 0:
            d.line([MX + 450, 1090, MX + 450, 1130], fill=ORANGE, width=5)
            d.rounded_rectangle([MX + 250, 1130, MX + 650, 1230], 22, fill=ORANGE)
            T(d, (MX + 450, 1180), "tornano?", "M800", 40, WHITE, "mm")
        T(d, (MX + 450, 1280), "lo controllo prima di firmarlo", "MONO", 28, GREY, "mm")
    fr.layer(k, pr(t, 0.45), rise=70)


def v2(fr, t):
    header(fr, TP, 2, 4)
    Hd(fr, t, [[("Quadra, regge,", B)], [("ed è ", B), ("scritto.", I)]], size=92)
    for i, (nm, q) in enumerate(PASSI):
        st, y = 0.6 + i * 0.75, 700 + i * 250

        def dr(d, i=i, nm=nm, q=q, st=st, y=y):
            card(d, MX, y, 900, 220, f"controllo {i + 1}", f"0{i + 1}", ORANGE if i == 0 else NAVY)
            tick(d, MX + 40, y + 146, pr(t, st + 0.45, 0.1) > 0, 56, ORANGE)
            T(d, (MX + 125, y + 146), nm, "M800", 44, NAVY)
            T(d, (MX + 360, y + 146), q, "M600", 32, GREY, maxw=510)
        fr.layer(dr, pr(t, st), rise=70)


def v3(fr, t):
    header(fr, TP, 3, 4)
    Hd(fr, t, [[("L'AI controlla.", B)], [("Tu ", B), ("firmi.", I)]], size=96)

    def k(d):
        card(d, MX, 700, 900, 560, "cosa delego all'AI", "controlli")
        for i, s in enumerate(["ricalcola i totali dei prospetti", "cerca le incoerenze tra le voci",
                               "elenca le ipotesi senza fonte"]):
            yy = 860 + i * 105
            if pr(t, 0.8 + i * 0.45, 0.1) > 0:
                tick(d, MX + 50, yy, True, 50, ORANGE if i == 0 else NAVY)
                T(d, (MX + 130, yy), typed(s, t, 0.8 + i * 0.45, 40), "M600", 38, NAVY, maxw=730)
        if t > 2.4:
            T(d, (MX + 450, 1195), "il budget lo approva chi firma", "MONO", 28, GREY, "mm")
    fr.layer(k, pr(t, 0.45), rise=70)
    if t > 2.5:
        stamp(fr, MX + 690, 1330, "DECIDI TU", pr(t, 2.5, 0.3))


REEL = [(v1, 3.2), (v2, 3.8), (v3, 3.6),
        (cta(TP, 4, 4, "BUDGET", ["Ti mando la guida gratuita:", "Previsione di cassa a 13 settimane."]), 3.6)]


# ---------------------------------------------------------------- storie
def s1(d, y):
    card(d, MX, y, 900, 540, "approvazione", "budget 2027")
    c.rows_check(d, y, ["una data di approvazione", "chi lo firma, per nome",
                        "gli obiettivi detti ai responsabili"], step=110, size=38)
    T(d, (MX + 450, y + 480), "senza firma resta una bozza", "MONO", 28, GREY, "mm")


def s2(d, y):
    card(d, MX, y, 900, 580, "scorte", "controllo di gestione")
    c.rows_pill(d, y, (("quanto", "valore fermo a scaffale", NAVY), ("da quando", "giorni di giacenza", NAVY),
                       ("cosa", "articoli che non girano", ORANGE)), w=280)
    T(d, (MX + 450, y + 520), "guardalo ogni mese, non a fine anno", "MONO", 28, GREY, "mm")


def s3(d, y):
    card(d, MX, y, 900, 540, "prima di firmare il budget", "oggi sul profilo")
    for i, (nm, q) in enumerate(PASSI):
        yy = y + 150 + i * 105
        d.text((MX + 50, yy), f"0{i + 1}", font=F("MONOB", 34), fill=ORANGE, anchor="lm")
        T(d, (MX + 130, yy), nm, "M800", 38, NAVY)
        T(d, (MX + 340, yy), q, "M600", 30, GREY, maxw=520)
    T(d, (MX + 450, y + 480), "oggi sul profilo: il reel", "MONO", 28, GREY, "mm")


def s4(d, y):
    card(d, MX, y, 900, 540, "cosa chiedo all'AI", "ai per la finanza")
    c.rows_check(d, y, ["quale ipotesi è la più fragile", "quali costi mancano",
                        "dove i numeri non tornano"], step=110, size=38)
    T(d, (MX + 450, y + 480), "le risposte le verifico io", "MONO", 28, GREY, "mm")


def s5(d, y):
    card(d, MX, y, 900, 560, "finanziamenti", "budget di cassa")
    c.rows_check(d, y, ["le rate, mese per mese", "i fidi e le loro scadenze",
                        "gli interessi previsti"], step=110, size=38)
    T(d, (MX + 450, y + 480), "la guida gratuita sulla cassa è nella libreria", "MONO", 28, GREY, "mm")
    T(d, (MX + 450, y + 522), "controlia.it/libreria", "MONOB", 28, ORANGE, "mm")


def sheet(day, ns, name):
    ims = [Image.open(os.path.join(MEDIA, day, f"storia_{i}.png")).resize((540, 960)) for i in ns]
    sh = Image.new("RGB", (540 * len(ims), 960))
    for i, im in enumerate(ims):
        sh.paste(im, (540 * i, 0))
    sh.save(os.path.join(TMP, name))


def storie():
    c.story(DAY, 1, "budget 2027", [[("Il budget va", B)], [("approvato,", I), (" non", B)], [("solo fatto.", B)]], s1)
    c.story(DAY, 2, "controllo di gestione", [[("Il magazzino", B)], [("è ", B), ("cassa ferma.", I)]], s2)
    c.story(DAY, 3, "budget 2027", [[("Controlla il budget", B)], [("in ", B), ("3 passi.", I)]], s3)
    c.story(DAY, 4, "ai per la finanza", [[("Fai criticare", B)], [("il budget ", B), ("all'AI.", I)]], s4)
    c.story(DAY, 5, "budget 2027", [[("Le banche stanno", B)], [("nel ", B), ("budget.", I)]], s5)
    sheet(DAY, range(1, 6), "sheet_storie_04.png")


if __name__ == "__main__":
    mode = sys.argv[1]
    os.makedirs(TMP, exist_ok=True)
    out_dir = os.path.join(MEDIA, DAY)
    os.makedirs(out_dir, exist_ok=True)
    if mode == "storie":
        storie()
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
