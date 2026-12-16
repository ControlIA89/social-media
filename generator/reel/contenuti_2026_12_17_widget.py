"""Reel del 17 dic 2026 (12:30, al posto del reel sulle skill): i widget di Claude sulla Home del telefono.
Richiesta di Emanuele del 16 dic 2026: musica rock (riff originale, musica_rock.py) solo per questo reel.
Fatti verificati il 16 dic 2026 su claude.com (changelog del 14 dic e articolo "Make your own phone widgets with Claude"):
in beta, piani Pro, Max e Ultra, iOS 26.4+ o Android 12+, un'app collegata o siti approvati per widget,
aggiornamento di solito ogni 15-60 minuti, la maggior parte dei connettori finanziari non è supportata.
Uso: python3 contenuti_2026_12_17_widget.py reel|storia"""
import sys, os, subprocess
from PIL import Image
import contenuti_2026_12_06_12 as m
import contenuti_2026_12_13_19 as p
from render2 import NAVY, ORANGE, WHITE, GREY, SOFT, card, pr, ease
from reels import Hd, header, T, tick, cta, frame, W, H, FPS, MX, S

DAY = "2026-12-17"
TOP = "novità di claude"
SP = p.sp("widget_claude_home", TOP, ["La *chiusura del*", "*mese* sulla Home", "del telefono."], "", [], "", "",
    ["Chiedi, collega,", "*aggiungi.*"],
    [("Chiedi", "descrivi il widget in chat"), ("Collega", "un'app o i siti che approvi"), ("Aggiungi", "alla schermata Home")],
    ["Claude *aggiorna.*", "Tu *verifichi.*"],
    ["giorni alla chiusura del mese", "attività ancora aperte", "di solito ogni 15-60 minuti"],
    "in beta: piani Pro, Max e Ultra", "IN BETA", "FINANCE")
# 16 dic sera, richiesta di Emanuele: scena con la bozza di creazione in chat e invito "Commenta GUIDA"
# (la risposta automatica a GUIDA la attiva Emanuele; testo dei passaggi nel registro).
PROMPT = ["Fammi un widget con i giorni", "alla chiusura del mese e le", "attività ancora aperte."]


def v2(fr, t):
    header(fr, TOP, 2, 4)
    Hd(fr, t, [m.segs(l) for l in ["Lo chiedi", "*in chat.*"]], size=92)

    def a(d):
        card(d, MX, 700, 900, 310, "chat con Claude", "tu")
        d.rounded_rectangle([MX + 40, 800, MX + 860, 980], 36, fill=SOFT, outline=NAVY, width=4)
        n = max(0, int((t - 0.6) * 40))
        last = None
        for i, l in enumerate(PROMPT):
            sh = l[:n]
            n -= len(l)
            if sh:
                T(d, (MX + 75, 845 + i * 46), sh, "M600", 34, NAVY, maxw=760)
                last = (i, sh)
            if n <= 0:
                break
    fr.layer(a, pr(t, 0.4), rise=70)

    def b(d):
        card(d, MX, 1040, 900, 300, "risposta di Claude", "bozza", NAVY)
        d.rounded_rectangle([MX + 40, 1140, MX + 440, 1310], 28, fill=WHITE, outline=ORANGE, width=5)
        for i, w in enumerate([300, 240, 270]):
            yy = 1180 + i * 45
            d.rounded_rectangle([MX + 70, yy - 13, MX + 96, yy + 13], 6, outline=NAVY, width=3)
            d.rounded_rectangle([MX + 115, yy - 8, MX + 115 + w, yy + 8], 8, fill=SOFT)
        for i, x in enumerate(["bozza del widget", "chiedi le modifiche", "poi lo aggiungi"]):
            if pr(t, 3.2 + i * 0.25, 0.1) > 0:
                tick(d, MX + 480, 1175 + i * 55, True, 38, ORANGE if i == 0 else NAVY)
                T(d, (MX + 535, 1175 + i * 55), x, "M600", 30, NAVY, maxw=330)
    fr.layer(b, pr(t, 2.9), rise=70)


def v1(fr, t):
    header(fr, TOP, 1, 4)
    Hd(fr, t, [m.segs(l) for l in SP["title"]], size=86)

    def k(d):
        card(d, MX, 800, 900, 520, "schermata home", "illustrativo")
        # icone generiche a destra
        for i in range(6):
            x, y = MX + 600 + (i % 2) * 135, 915 + (i // 2) * 125
            if pr(t, 0.5 + i * 0.06, 0.1) > 0:
                d.rounded_rectangle([x, y, x + 105, y + 105], 26, fill=SOFT, outline=NAVY, width=3)
        # il widget entra a sinistra
        q = ease(pr(t, 1.0, 0.45))
        if q > 0:
            x0, y0, w, h = MX + 40, 915, 520, 355
            cx, cy = x0 + w / 2, y0 + h / 2
            d.rounded_rectangle([cx - w / 2 * q, cy - h / 2 * q, cx + w / 2 * q, cy + h / 2 * q], 34, fill=WHITE, outline=ORANGE, width=6)
        if q >= 1:
            T(d, (MX + 75, 962), "chiusura del mese · esempio", "MONO", 24, GREY, maxw=450)
            if pr(t, 1.5, 0.1) > 0:
                T(d, (MX + 75, 1045), "3 giorni", "M800", 76, ORANGE, maxw=330)
                T(d, (MX + 400, 1058), "alla fine", "M600", 28, GREY, maxw=140)
            for i, x in enumerate(["5 attività ancora aperte", "prossima: riconciliazione"]):
                yy = 1150 + i * 68
                if pr(t, 1.9 + i * 0.3, 0.1) > 0:
                    tick(d, MX + 75, yy, False, 40, NAVY)
                    T(d, (MX + 135, yy), x, "M600", 30, NAVY, maxw=400)
    fr.layer(k, pr(t, 0.4), rise=70)


IDEE = [("Solleciti", "chi richiamare oggi"), ("Riunioni", "la prossima, cosa sapere"), ("Scadenze", "i pagamenti della settimana")]


def v3(fr, t):
    """Altre tre idee concrete di widget per chi fa finanza (dati da calendario o app delle attività)."""
    header(fr, TOP, 3, 4)
    Hd(fr, t, [m.segs(l) for l in ["Altre tre", "*idee.*"]], size=92)
    for i, (nm, q) in enumerate(IDEE):
        st, y = 0.5 + i * 0.7, 700 + i * 245

        def dr(d, i=i, nm=nm, q=q, st=st, y=y):
            card(d, MX, y, 900, 215, f"idea {i + 2}", f"0{i + 2}", ORANGE if i == 0 else NAVY)
            tick(d, MX + 40, y + 143, pr(t, st + 0.4, 0.1) > 0, 56, ORANGE)
            T(d, (MX + 125, y + 143), nm, "M800", 44, NAVY, maxw=250)
            T(d, (MX + 390, y + 143), q, "M600", 32, GREY, maxw=480)
        fr.layer(dr, pr(t, st), rise=70)
    if t > 2.6:
        fr.layer(lambda d: T(d, (MX + 450, 1462), "in beta · piani Pro, Max e Ultra", "MONO", 28, GREY, "mm", maxw=840), pr(t, 2.6))


def reel():
    R = m.build_reel(SP)
    return [(v1, 3.2), (v2, 4.2), (v3, 3.8), (cta(TOP, 4, 4, "GUIDA", ["Ti mostro come si imposta,", "passo per passo."]), 3.6)]


def run_reel():
    REEL, NAME = reel(), SP["name"]
    out_dir = os.path.join(m.MEDIA, DAY)
    os.makedirs(m.TMP, exist_ok=True)
    files = []
    for i, (_, dur) in enumerate(REEL):
        out = os.path.join(m.TMP, f"s_{NAME}_{i}.mp4")
        pp = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                               "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18",
                               "-preset", "veryfast", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for k in range(round(dur * FPS)):
            pp.stdin.write(frame(REEL, i, k / FPS).tobytes())
        pp.stdin.close()
        assert pp.wait() == 0
        files.append(out)
    lst = os.path.join(m.TMP, f"l_{NAME}.txt")
    with open(lst, "w") as f:
        for x in files:
            f.write(f"file '{x}'\n")
    muto = os.path.join(m.TMP, f"muto_{NAME}.mp4")
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", muto])
    dur = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", muto]).decode().strip()
    wav = os.path.join(m.TMP, f"musica_{NAME}.wav")
    subprocess.check_call([sys.executable, os.path.join(S, "musica_rock.py"), dur, wav])
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-i", muto, "-i", wav, "-filter_complex",
                           "[1:a]lowpass=f=9000,highpass=f=40,loudnorm=I=-17:TP=-2[a]", "-map", "0:v", "-map", "[a]",
                           "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest",
                           os.path.join(out_dir, f"reel_{NAME}_rock_v4.mp4")])
    frame(REEL, 0, REEL[0][1] - 0.3).save(os.path.join(out_dir, f"cover_{NAME}_v4.png"))
    sh = Image.new("RGB", (540 * 4, 960))
    for i, (_, d) in enumerate(REEL):
        sh.paste(frame(REEL, i, d - 0.3).resize((540, 960)), (540 * i, 0))
    sh.save(os.path.join(m.TMP, "sheet_widget.png"))
    sh2 = Image.new("RGB", (540 * 4, 960))
    for i, tt in enumerate([1.2, 2.2, 3.1, 4.2]):
        sh2.paste(frame(REEL, 1, tt).resize((540, 960)), (540 * i, 0))
    sh2.save(os.path.join(m.TMP, "sheet_widget_v1.png"))
    print("done", NAME, dur)


def run_storia():
    """17 dic: tutte e cinque le storie sui widget (richiesta di Emanuele: domani solo questo tema)."""
    m.STORIE[DAY] = [
     (TOP, ["Idea 1: la chiusura", "*del mese.*"], "check", "un widget di Claude", ["giorni alla chiusura del mese", "attività ancora aperte", "la prossima da fare"], "sulla Home del telefono"),
     (TOP, ["Idea 2: i solleciti", "*di oggi.*"], "check", "dall'app delle attività", ["chi richiamare oggi", "per quale fattura", "chi se ne occupa"], "i dati li legge da un'app che approvi"),
     (TOP, ["4 widget di Claude", "*per chi fa finanza.*"], "num", "oggi sul profilo", ["Chiusura del mese", "Solleciti e riunioni", "Scadenze della settimana"], "oggi sul profilo: il reel"),
     (TOP, ["Idea 3: la prossima", "*riunione.*"], "check", "dal calendario", ["con chi e a che ora", "cosa sapere prima", "il pulsante per entrare"], "banca, soci, direzione"),
     (TOP, ["Idea 4: le scadenze", "*della settimana.*"], "check", "dal calendario", ["i pagamenti in uscita", "cosa scade oggi", "cosa scade domani"], "in beta · come si imposta: GUIDA sul reel"),
    ]
    m.run_storie(DAY)
    import shutil
    for i in range(1, 6):
        shutil.copy(os.path.join(m.MEDIA, DAY, f"storia_{i}.png"), os.path.join(m.MEDIA, DAY, f"storia_{i}_w.png"))


if __name__ == "__main__":
    {"reel": run_reel, "storia": run_storia}[sys.argv[1]]()
