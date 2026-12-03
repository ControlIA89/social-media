"""Prova: intervista doppia con due personaggi animati (albergatore e controller).
Tema: hotel pieno, conto vuoto. Il KPI da guardare è il RevPAR. Nessun valore numerico.
Personaggi originali, disegnati qui con forme semplici nei colori ControlIA.
Uso: python3 avatar_hotel_kpi.py preview|full
"""
import sys, os, math, subprocess
from PIL import Image
import render2 as r
from render2 import F, NAVY, ORANGE, WHITE, GREY, SOFT, card, pr, ease
from reels import Hd, header, T, tick, typed, cta, frame, W, H, FPS, MX, B, I, S

OUT = "/home/claude/reel"
NAME = "prova_avatar_hotel_revpar"
TP = "hotellerie · kpi"
BASE = 1440                  # base delle spalle
LX, RX = 300, 780            # centro dei due personaggi
SKIN_A, SKIN_C = (236, 196, 164), (214, 168, 132)
HAIR_A, HAIR_C = (74, 52, 40), (58, 58, 66)
DARK = (40, 30, 30)


# ---------------------------------------------------------------- personaggi
def mouth_open(t, t0, t1):
    """Bocca che si muove mentre il personaggio parla (t0..t1)."""
    if not (t0 <= t <= t1):
        return 0.0
    v = abs(math.sin((t - t0) * 13)) * (0.6 + 0.4 * abs(math.sin((t - t0) * 5.3)))
    return v


def blink(t, off):
    return ((t + off) % 3.1) < 0.12


def person(d, cx, kind, mo, bl, p=1.0):
    """kind 'a' = albergatore (giacca arancio, chiave), 'c' = controller (giacca blu, occhiali)."""
    y = BASE + int(80 * (1 - ease(p)))
    skin, hair = (SKIN_A, HAIR_A) if kind == "a" else (SKIN_C, HAIR_C)
    jacket = ORANGE if kind == "a" else NAVY
    # busto
    d.rounded_rectangle([cx - 165, y - 175, cx + 165, y + 60], 95, fill=jacket)
    # camicia (V) e collo
    d.polygon([(cx - 52, y - 175), (cx + 52, y - 175), (cx, y - 70)], fill=WHITE)
    d.rectangle([cx - 30, y - 215, cx + 30, y - 168], fill=skin)
    if kind == "c":
        d.polygon([(cx - 14, y - 168), (cx + 14, y - 168), (cx + 20, y - 95), (cx, y - 72), (cx - 20, y - 95)],
                  fill=ORANGE)
    else:
        # targhetta con chiave sul petto
        d.rounded_rectangle([cx + 62, y - 120, cx + 128, y - 82], 10, fill=WHITE)
        d.ellipse([cx + 70, y - 110, cx + 88, y - 92], outline=NAVY, width=4)
        d.line([cx + 88, y - 101, cx + 118, y - 101], fill=NAVY, width=4)
        d.line([cx + 110, y - 101, cx + 110, y - 92], fill=NAVY, width=4)
    # testa
    hx, hy, R = cx, y - 320, 112
    d.ellipse([hx - R - 14, hy - 10, hx - R + 14, hy + 34], fill=skin)      # orecchie
    d.ellipse([hx + R - 14, hy - 10, hx + R + 14, hy + 34], fill=skin)
    d.ellipse([hx - R, hy - R, hx + R, hy + R], fill=skin)
    # capelli
    if kind == "a":
        d.chord([hx - R - 4, hy - R - 10, hx + R + 4, hy + R - 30], 180, 360, fill=hair)
        d.rounded_rectangle([hx - R - 2, hy - 40, hx - R + 26, hy + 10], 10, fill=hair)
        d.rounded_rectangle([hx + R - 26, hy - 40, hx + R + 2, hy + 10], 10, fill=hair)
    else:
        d.chord([hx - R - 2, hy - R - 4, hx + R + 2, hy + R - 70], 180, 360, fill=hair)
        d.pieslice([hx - R, hy - R - 30, hx + 20, hy - 20], 200, 330, fill=hair)
    # occhi
    ex = 40
    for sx in (-1, 1):
        x0 = hx + sx * ex
        if bl:
            d.line([x0 - 12, hy + 2, x0 + 12, hy + 2], fill=DARK, width=5)
        else:
            d.ellipse([x0 - 10, hy - 10, x0 + 10, hy + 12], fill=DARK)
    if kind == "c":
        for sx in (-1, 1):
            x0 = hx + sx * ex
            d.rounded_rectangle([x0 - 30, hy - 24, x0 + 30, hy + 24], 14, outline=NAVY, width=6)
        d.line([hx - 10, hy - 4, hx + 10, hy - 4], fill=NAVY, width=6)
    # sopracciglia
    for sx in (-1, 1):
        x0 = hx + sx * ex
        d.line([x0 - 18, hy - 38, x0 + 18, hy - 40 - (4 if mo > 0.5 else 0)], fill=hair, width=7)
    # bocca
    my = hy + 52
    if mo > 0.15:
        h = 8 + 26 * mo
        d.rounded_rectangle([hx - 26, my - h / 2, hx + 26, my + h / 2], int(min(h / 2, 14)), fill=DARK)
        if h > 18:
            d.rectangle([hx - 16, my - h / 2 + 2, hx + 16, my - h / 2 + 7], fill=WHITE)
    else:
        d.arc([hx - 30, my - 22, hx + 30, my + 14], 20, 160, fill=DARK, width=6)
    # etichetta del ruolo
    lab = "albergatore" if kind == "a" else "controller"
    f = F("MONOB", 26)
    w = f.getlength(lab) + 36
    d.rounded_rectangle([cx - w / 2, y - 40, cx + w / 2, y + 4], 22, fill=WHITE, outline=NAVY, width=3)
    d.text((cx, y - 18), lab, font=f, fill=NAVY, anchor="mm")


def people(fr, t, talk_a=(), talk_c=(), p0=0.0):
    pa = pr(t, p0, 0.5)
    ma = max([mouth_open(t, a, b) for a, b in talk_a] + [0])
    mc = max([mouth_open(t, a, b) for a, b in talk_c] + [0])
    fr.layer(lambda d: person(d, LX, "a", ma, blink(t, 0.0), pa), pa, rise=0)
    fr.layer(lambda d: person(d, RX, "c", mc, blink(t, 1.4), pa), pa, rise=0)


# ---------------------------------------------------------------- fumetti
def wrap(s, size, maxw):
    f, out, cur = F("M800", size), [], ""
    for w in s.split():
        nx = (cur + " " + w).strip()
        if f.getlength(nx) <= maxw:
            cur = nx
        else:
            out.append(cur)
            cur = w
    out.append(cur)
    return out


def bubble(fr, t, t0, who, text, y, size=40, cps=40):
    """Fumetto con codina verso chi parla; il testo si scrive."""
    if t < t0:
        return
    left = who == "a"
    x0, x1 = (MX, MX + 760) if left else (W - MX - 760, W - MX)
    lines = wrap(text, size, 760 - 100)
    h = 110 + len(lines) * int(size * 1.3)
    shown = typed(text, t, t0 + 0.15, cps)

    def dr(d):
        tx = LX if left else RX
        d.polygon([(tx - 30, y + h - 4), (tx + 30, y + h - 4), (tx + (10 if left else -10), y + h + 46)],
                  fill=WHITE, outline=NAVY)
        d.rounded_rectangle([x0 + 8, y + 10, x1 + 8, y + h + 10], 34, fill=(0, 43, 92, 40))
        d.rounded_rectangle([x0, y, x1, y + h], 34, fill=WHITE, outline=NAVY, width=4)
        d.rectangle([tx - 27, y + h - 6, tx + 27, y + h - 1], fill=WHITE)
        d.line([tx - 30, y + h - 2, tx + (10 if left else -10), y + h + 46], fill=NAVY, width=4)
        d.line([tx + 30, y + h - 2, tx + (10 if left else -10), y + h + 46], fill=NAVY, width=4)
        lab = "albergatore" if left else "controller"
        d.text((x0 + 44, y + 48), lab, font=F("MONOB", 26), fill=ORANGE if left else GREY, anchor="lm")
        left_chars = len(shown)
        for i, ln in enumerate(lines):
            part = ln[:max(0, left_chars)]
            left_chars -= len(ln) + 1
            d.text((x0 + 44, y + 108 + i * int(size * 1.3)), part, font=F("M800", size), fill=NAVY, anchor="lm")
    fr.layer(dr, pr(t, t0, 0.25), rise=30)


def talk_span(t0, text, cps=40):
    return (t0 + 0.15, t0 + 0.15 + len(text) / cps)


# ---------------------------------------------------------------- scene
Q1 = "Ho l'hotel sempre pieno. Perché in banca non resta niente?"
A2 = "Perché guardi solo l'occupazione. Guarda il RevPAR."
Q3 = "Quindi riempire a ogni prezzo non basta?"
A3 = "No. Ogni mese guarda il RevPAR, non solo l'occupazione."


def v1(fr, t):
    header(fr, TP, 1, 4)
    Hd(fr, t, [[("Hotel pieno,", B)], [("conto ", B), ("vuoto?", I)]], size=100)
    fr.layer(lambda d: T(d, (MX, 600), "il numero che lo spiega, in un minuto", "MONO", 30, GREY), pr(t, 0.35))
    people(fr, t, talk_a=[talk_span(0.7, Q1)], p0=0.1)
    bubble(fr, t, 0.7, "a", Q1, 690)


def v2(fr, t):
    header(fr, TP, 2, 4)
    Hd(fr, t, [[("Guarda il ", B), ("RevPAR.", I)]], size=100)

    def k(d):
        card(d, MX, 470, 900, 240, "ricavo per camera disponibile", "kpi")
        f = F("M800", 34)
        items = [("occupazione", NAVY), ("×", None), ("prezzo medio", NAVY), ("=", None), ("RevPAR", ORANGE)]
        x = MX + 40
        for k_, (s, c) in enumerate(items):
            if pr(t, 0.4 + k_ * 0.22, 0.1) <= 0:
                break
            if c is None:
                d.text((x + 6, 620), s, font=F("M800", 44), fill=GREY, anchor="lm")
                x += 50
            else:
                w = f.getlength(s) + 36
                d.rounded_rectangle([x, 590, x + w, 650], 24, fill=c)
                d.text((x + w / 2, 620), s, font=f, fill=WHITE, anchor="mm")
                x += w + 14
    fr.layer(k, pr(t, 0.2), rise=50)
    sp = talk_span(1.3, A2)
    people(fr, t, talk_c=[sp])
    bubble(fr, t, 1.3, "c", A2, 740)


def v3(fr, t):
    header(fr, TP, 3, 4)
    Hd(fr, t, [[("Pieno ", B), ("non basta.", I)]], size=100)
    s1, s2 = talk_span(0.2, Q3), talk_span(1.6, A3)
    people(fr, t, talk_a=[s1], talk_c=[s2])
    if t < 1.6:
        bubble(fr, t, 0.2, "a", Q3, 720)
    bubble(fr, t, 1.6, "c", A3, 720)


REEL = [(v1, 3.4), (v2, 3.4), (v3, 4.2),
        (cta(TP, 4, 4, "CONTROLLO", ["Ti mando la guida gratuita:", "Margine per cliente e commessa."]), 3.2)]


if __name__ == "__main__":
    mode = sys.argv[1]
    os.makedirs(OUT, exist_ok=True)
    if mode == "preview":
        pts = [(0, 1.0), (0, 3.1), (1, 1.0), (1, 3.1), (2, 1.3), (2, 3.9), (3, 2.9)]
        ims = [frame(REEL, i, tt).resize((540, 960)) for i, tt in pts]
        sh = Image.new("RGB", (540 * len(ims), 960))
        for i, im in enumerate(ims):
            sh.paste(im, (540 * i, 0))
        sh.save(os.path.join(OUT, f"sheet_{NAME}.png"))
    else:
        files = []
        for i, (_, dur) in enumerate(REEL):
            out = os.path.join(OUT, f"s_{NAME}_{i}.mp4")
            p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                                  "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18",
                                  "-preset", "veryfast", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
            for k in range(round(dur * FPS)):
                p.stdin.write(frame(REEL, i, k / FPS).tobytes())
            p.stdin.close()
            assert p.wait() == 0
            files.append(out)
        lst = os.path.join(OUT, f"l_{NAME}.txt")
        with open(lst, "w") as f:
            for x in files:
                f.write(f"file '{x}'\n")
        muto = os.path.join(OUT, f"muto_{NAME}.mp4")
        subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst,
                               "-c", "copy", muto])
        dur = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of",
                                       "csv=p=0", muto]).decode().strip()
        wav = os.path.join(OUT, f"musica_{NAME}.wav")
        subprocess.check_call([sys.executable, os.path.join(S, "musica_classica.py"), "bach", dur, wav])
        final = os.path.join(OUT, f"{NAME}.mp4")
        subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-i", muto, "-i", wav, "-filter_complex",
                               "[1:a]lowpass=f=7000,highpass=f=40,loudnorm=I=-19:TP=-2[a]", "-map", "0:v",
                               "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest", final])
        frame(REEL, 0, 3.1).save(os.path.join(OUT, f"cover_{NAME}.png"))
        for x in files + [lst, muto, wav]:
            os.remove(x)
        print("done", final, dur)
