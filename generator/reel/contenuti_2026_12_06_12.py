"""Reel, carosello e storie dal 6 al 12 dic 2026. Nessun valore numerico: grafici illustrativi.
Uso: python3 contenuti_2026_12_06_12.py <giorno AAAA-MM-GG> storie|reel|carosello|preview"""
import sys, os, subprocess, re
from PIL import Image
import render2 as r
from render2 import F, NAVY, ORANGE, WHITE, GREY, SOFT, card, pr, ease
from reels import Hd, header, T, tick, typed, stamp, cta, frame, W, H, FPS, MX, B, I, S
import contenuti_2026_11_22_23 as c
from contenuti_2026_11_22_23 import canvas, save, head, headline, story, rows_pill, rows_check, passo

MEDIA = c.MEDIA
TMP = "/tmp/reel"


def segs(s):
    """'Il budget *non è* un obiettivo' -> [(testo, b|i)]"""
    out = []
    for k, p in enumerate(s.split("*")):
        if p:
            out.append((p, I if k % 2 else B))
    return out


# ------------------------------------------------------------------ REEL
def build_reel(sp):
    TP = sp["topic"]

    def v1(fr, t):
        header(fr, TP, 1, 4)
        Hd(fr, t, [segs(l) for l in sp["title"]], size=86)

        def k(d):
            card(d, MX, 800, 900, 520, sp["card"], "illustrativo")
            for i, s in enumerate(sp["pezzi"]):
                x = MX + 50 + i * 275
                if pr(t, 0.7 + i * 0.3, 0.1) > 0:
                    d.rounded_rectangle([x, 930, x + 250, 1030], 22, fill=NAVY)
                    T(d, (x + 125, 980), s, "M800", 34, WHITE, "mm", maxw=225)
                    d.line([x + 125, 1030, x + 125, 1090], fill=NAVY, width=5)
            q = ease(pr(t, 1.5, 0.6))
            if q > 0:
                d.line([MX + 175, 1090, MX + 175 + 550 * q, 1090], fill=NAVY, width=5)
            if pr(t, 2.0, 0.1) > 0:
                d.line([MX + 450, 1090, MX + 450, 1130], fill=ORANGE, width=5)
                d.rounded_rectangle([MX + 220, 1130, MX + 680, 1230], 22, fill=ORANGE)
                T(d, (MX + 450, 1180), sp["finale"], "M800", 38, WHITE, "mm", maxw=420)
            T(d, (MX + 450, 1280), sp["nota"], "MONO", 28, GREY, "mm", maxw=840)
        fr.layer(k, pr(t, 0.45), rise=70)

    def v2(fr, t):
        header(fr, TP, 2, 4)
        Hd(fr, t, [segs(l) for l in sp["t2"]], size=92)
        for i, (nm, q) in enumerate(sp["passi"]):
            st, y = 0.6 + i * 0.75, 700 + i * 250

            def dr(d, i=i, nm=nm, q=q, st=st, y=y):
                card(d, MX, y, 900, 220, f"passo {i + 1}", f"0{i + 1}", ORANGE if i == 0 else NAVY)
                tick(d, MX + 40, y + 146, pr(t, st + 0.45, 0.1) > 0, 56, ORANGE)
                T(d, (MX + 125, y + 146), nm, "M800", 44, NAVY, maxw=230)
                T(d, (MX + 360, y + 146), q, "M600", 32, GREY, maxw=510)
            fr.layer(dr, pr(t, st), rise=70)

    def v3(fr, t):
        header(fr, TP, 3, 4)
        Hd(fr, t, [segs(l) for l in sp["t3"]], size=96)

        def k(d):
            card(d, MX, 700, 900, 560, "cosa delego all'AI", "controlli")
            for i, s in enumerate(sp["ai"]):
                yy = 860 + i * 105
                if pr(t, 0.8 + i * 0.45, 0.1) > 0:
                    tick(d, MX + 50, yy, True, 50, ORANGE if i == 0 else NAVY)
                    T(d, (MX + 130, yy), typed(s, t, 0.8 + i * 0.45, 40), "M600", 38, NAVY, maxw=730)
            if t > 2.4:
                T(d, (MX + 450, 1195), sp["decide"], "MONO", 28, GREY, "mm", maxw=840)
        fr.layer(k, pr(t, 0.45), rise=70)
        if t > 2.5:
            stamp(fr, MX + 690, 1330, sp["stamp"], pr(t, 2.5, 0.3))

    return [(v1, 3.2), (v2, 3.8), (v3, 3.6), (cta(TP, 4, 4, sp["word"], sp["msg"]), 3.6)]


SPEC = {}

SPEC["2026-12-06"] = dict(name="budget_tre_scenari", topic="budget 2027",
    title=["Budget 2027:", "tre scenari,", "*non uno.*"], card="budget 2027 · scenari",
    pezzi=["base", "prudente", "favorevole"], finale="cosa cambia?", nota="vendite, costi, cassa per ognuno",
    t2=["Base, prudente,", "*favorevole.*"],
    passi=[("Base", "l'ipotesi più probabile"), ("Prudente", "vendite giù, costi fermi"), ("Favorevole", "cosa serve se va meglio")],
    t3=["L'AI *ricalcola.*", "Tu *scegli.*"],
    ai=["ricalcola il budget per ogni scenario", "mette a confronto la cassa minima", "segnala le voci che non si muovono"],
    decide="la soglia di rischio la fissa chi firma", stamp="SCEGLI TU", word="BUDGET",
    msg=["Ti mando la guida gratuita:", "Previsione di cassa a 13 settimane."])

SPEC["2026-12-07"] = dict(name="budget_contro_consuntivo", topic="controllo di gestione",
    title=["Budget contro", "consuntivo:", "*3 passi.*"], card="scostamento del lunedì",
    pezzi=["budget", "consuntivo", "scostamento"], finale="perché?", nota="la causa decide l'azione",
    t2=["Confronta, spiega,", "*decidi.*"],
    passi=[("Confronta", "stesso periodo, stesse voci"), ("Spiega", "prezzo, quantità o costo"), ("Decidi", "cosa cambia da domani")],
    t3=["L'AI *prepara.*", "Tu *spieghi.*"],
    ai=["allinea le voci dei due file", "calcola gli scostamenti per voce", "propone le cause da verificare"],
    decide="il commento lo scrivo io", stamp="VERIFICA TU", word="CONTROLLO",
    msg=["Ti mando la guida gratuita:", "Checklist chiusura mensile in 5 giorni."])

SPEC["2026-12-08"] = dict(name="driver_budget_3_numeri", topic="budget 2027",
    title=["I driver del", "budget 2027:", "*3 numeri.*"], card="cosa muove il budget",
    pezzi=["volumi", "prezzo", "incasso"], finale="tutto il resto", nota="il resto ne dipende",
    t2=["Volumi, prezzo,", "*incasso.*"],
    passi=[("Volumi", "quanto vendi, per cliente"), ("Prezzo", "netto, dopo gli sconti"), ("Incasso", "in quanti giorni ti pagano")],
    t3=["L'AI *li muove.*", "Tu *guardi.*"],
    ai=["legge lo storico e propone i valori", "muove un numero alla volta", "mostra cosa cambia in cassa"],
    decide="i valori finali li conferma chi vende", stamp="TESTALI", word="BUDGET",
    msg=["Ti mando la guida gratuita:", "Previsione di cassa a 13 settimane."])

SPEC["2026-12-10"] = dict(name="dal_report_alla_procedura_ai", topic="claude in pratica",
    title=["Dal report alla", "*procedura AI.*"], card="stessa richiesta, ogni mese",
    pezzi=["scrivi", "esempio", "controlla"], finale="riusala", nota="il metodo viene prima dello strumento",
    t2=["Scrivi, mostra,", "*controlla.*"],
    passi=[("Scrivi", "i passaggi che ripeti ogni mese"), ("Mostra", "un esempio fatto bene"), ("Controlla", "il risultato prima di usarlo")],
    t3=["L'AI *segue.*", "Tu *controlli.*"],
    ai=["segue la procedura scritta", "usa il tuo esempio come modello", "segnala i dati che mancano"],
    decide="senza controllo, non esce dall'ufficio", stamp="CONTROLLA", word="METODO",
    msg=["Ti mando la guida gratuita:", "Da report a procedura AI."])

SPEC["2026-12-11"] = dict(name="budget_cassa_tempi", topic="budget di cassa",
    title=["Il budget di cassa", "sbaglia", "*nei tempi.*"], card="tre date diverse",
    pezzi=["ordine", "fattura", "incasso"], finale="la cassa è qui", nota="vendere non è incassare",
    t2=["Ordine, fattura,", "*incasso.*"],
    passi=[("Ordine", "quando il cliente decide"), ("Fattura", "quando la emetti"), ("Incasso", "quando entra davvero")],
    t3=["L'AI *legge.*", "Tu *sollecchi.*".replace("sollecchi", "sollecita")],
    ai=["ordina i clienti per ritardo", "calcola i giorni medi di incasso", "propone chi sollecitare"],
    decide="il sollecito lo approvi tu", stamp="INCASSA", word="BUDGET",
    msg=["Ti mando la guida gratuita:", "Previsione di cassa a 13 settimane."])

SPEC["2026-12-12"] = dict(name="ai_ore_restituite", topic="ai per la finanza",
    title=["Dove l'AI ti", "restituisce *ore*", "nella finanza."], card="tre aree da cui partire",
    pezzi=["tesoreria", "crediti", "reporting"], finale="ore restituite", nota="le misuri al team, prima e dopo",
    t2=["Tesoreria, crediti,", "*reporting.*"],
    passi=[("Tesoreria", "la previsione di cassa"), ("Crediti", "scadenze e solleciti"), ("Reporting", "dal dato al commento")],
    t3=["Misura le *ore.*", "Poi *decidi.*"],
    ai=["prima: quanto tempo ci vuole", "dopo: quanto tempo resta", "la differenza è il risultato"],
    decide="la metrica: ore restituite al team", stamp="MISURA", word="FINANCE",
    msg=["Ti indico le guide gratuite", "da cui partire."])


def run_reel(day):
    sp = SPEC[day]
    REEL = build_reel(sp)
    NAME = sp["name"]
    out_dir = os.path.join(MEDIA, day)
    os.makedirs(out_dir, exist_ok=True)
    os.makedirs(TMP, exist_ok=True)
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
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", muto])
    dur = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", muto]).decode().strip()
    wav = os.path.join(TMP, f"musica_{NAME}.wav")
    subprocess.check_call([sys.executable, os.path.join(S, "musica_classica.py"), "bach", dur, wav])
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-i", muto, "-i", wav, "-filter_complex",
                           "[1:a]lowpass=f=7000,highpass=f=40,loudnorm=I=-19:TP=-2[a]", "-map", "0:v", "-map", "[a]",
                           "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest",
                           os.path.join(out_dir, f"reel_{NAME}_bach.mp4")])
    frame(REEL, 0, REEL[0][1] - 0.3).save(os.path.join(out_dir, f"cover_{NAME}.png"))
    sh = Image.new("RGB", (540 * 4, 960))
    for i, (_, d) in enumerate(REEL):
        sh.paste(frame(REEL, i, d - 0.3).resize((540, 960)), (540 * i, 0))
    sh.save(os.path.join(TMP, f"sheet_{day}.png"))
    for x in files + [lst, muto, wav]:
        os.remove(x)
    print("done", NAME, dur)


# ------------------------------------------------------------------ STORIE
# (topic, titolo con *corsivo*, tipo, titolo card, voci, piè)
STORIE = {
"2026-12-06": [
 ("budget 2027", ["Cosa succede se", "*le vendite calano?*"], "check", "tre domande", ["quanto calano le vendite", "quali costi puoi fermare", "cosa succede alla cassa"], "da scrivere prima di firmare"),
 ("controllo di gestione", ["Costi fissi o", "*variabili?*"], "pill", "per gli scenari", [("fissi", "restano se vendi meno", NAVY), ("variabili", "seguono le vendite", NAVY), ("misti", "una parte e una parte", ORANGE)], "senza questa divisione, niente scenari"),
 ("budget 2027", ["Tre scenari,", "*non uno.*"], "num", "oggi sul profilo", ["Base: il più probabile", "Prudente: vendite giù", "Favorevole: va meglio"], "oggi sul profilo: il reel"),
 ("ai per la finanza", ["Chiedi all'AI", "*il caso peggiore.*"], "check", "cosa chiedo", ["se il cliente principale ritarda", "quale costo non riesco a ridurre", "in che mese la cassa è più bassa"], "poi lo verifico sui miei numeri"),
 ("tesoreria", ["Il mese più basso", "*decide il fido.*"], "check", "prima di chiedere", ["trova il mese con meno cassa", "chiedilo alla banca in anticipo", "non quando sei già senza"], "guide gratuite: controlia.it/libreria"),
],
"2026-12-07": [
 ("budget 2027", ["Il budget serve", "*dopo* la firma."], "check", "tre abitudini", ["lo confronti ogni mese", "spieghi gli scostamenti", "decidi cosa cambiare"], "un budget che non guardi è un file"),
 ("controllo di gestione", ["Prezzo, quantità", "*o costo?*"], "pill", "scostamento", [("prezzo", "vendi allo stesso prezzo?", NAVY), ("quantità", "vendi gli stessi pezzi?", NAVY), ("costo", "paghi come previsto?", ORANGE)], "la causa decide l'azione"),
 ("controllo di gestione", ["Budget contro", "*consuntivo.*"], "num", "oggi sul profilo", ["Confronta: stesse voci", "Spiega: la causa", "Decidi: cosa cambia"], "oggi sul profilo: il reel"),
 ("ai per la finanza", ["L'AI allinea i file,", "*non decide.*"], "check", "prima del confronto", ["stessi nomi di voce", "stessi periodi", "stessi segni"], "il commento lo scrivo io"),
 ("controllo di gestione", ["Chiudi il mese", "*in 5 giorni.*"], "check", "la chiusura mensile", ["una data fissa", "un elenco di cosa controllare", "un responsabile per voce"], "guida gratuita: controlia.it/libreria"),
],
"2026-12-08": [
 ("budget 2027", ["Quali 3 numeri", "*muovono tutto?*"], "check", "i driver", ["volumi", "prezzo netto", "giorni di incasso"], "il resto ne dipende"),
 ("controllo di gestione", ["Un indicatore", "*per ogni responsabile.*"], "pill", "chi risponde", [("vendite", "chi le guida", NAVY), ("costi", "chi li approva", NAVY), ("cassa", "chi la segue", ORANGE)], "senza un nome, nessuno risponde"),
 ("budget 2027", ["I driver del", "*budget 2027.*"], "num", "oggi sul profilo", ["Volumi: quanto vendi", "Prezzo: netto, senza sconti", "Incasso: in quanti giorni"], "oggi sul profilo: il reel"),
 ("ai per la finanza", ["Chiedi all'AI", "*quale driver pesa.*"], "check", "come lo chiedo", ["muovi un numero alla volta", "guarda cosa cambia in cassa", "ordina per effetto"], "il perché lo controllo io"),
 ("tesoreria", ["Ogni giorno di ritardo", "*è cassa ferma.*"], "check", "il conto", ["fatturato medio al giorno", "per i giorni di ritardo", "uguale cassa che manca"], "guide gratuite: controlia.it/libreria"),
],
"2026-12-09": [
 ("budget 2027", ["A marzo il budget", "*è già vecchio.*"], "check", "cosa cambia", ["i clienti sono cambiati", "i costi anche", "il budget no"], "per questo si rivede"),
 ("controllo di gestione", ["Una riunione breve,", "*a data fissa.*"], "check", "ogni trimestre", ["stessa data in calendario", "stessi partecipanti", "stesse domande"], "la data viene prima del contenuto"),
 ("budget 2027", ["Rivedi il budget", "*in corso d'anno.*"], "num", "oggi sul profilo", ["Fissa le date", "Confronta con il consuntivo", "Aggiorna ciò che è cambiato", "Rifai la cassa"], "il carosello di oggi"),
 ("ai per la finanza", ["L'AI aggiorna", "*i totali.*"], "check", "cosa delego", ["ricalcola con i dati reali", "segnala le ipotesi cambiate", "prepara il confronto"], "le nuove ipotesi le scrivi tu"),
 ("budget 2027", ["Il forecast", "*guarda avanti.*"], "pill", "tre versioni", [("budget", "come l'anno era previsto", NAVY), ("consuntivo", "cosa è successo", NAVY), ("forecast", "cosa prevedi ora", ORANGE)], "guide gratuite: controlia.it/libreria"),
],
"2026-12-10": [
 ("ai per la finanza", ["Non riscrivere", "*ogni volta* la richiesta."], "check", "una volta sola", ["scrivi i passaggi", "salvali in un file", "riusali ogni mese"], "il metodo viene prima dello strumento"),
 ("controllo di gestione", ["Cosa si ripete", "*ogni mese?*"], "check", "da cui partire", ["il report per la direzione", "i solleciti di pagamento", "il confronto con il budget"], "parti da quello che fai già"),
 ("claude in pratica", ["Dal report alla", "*procedura AI.*"], "num", "oggi sul profilo", ["Scrivi i passaggi", "Mostra un esempio", "Controlla il risultato"], "oggi sul profilo: il reel"),
 ("ai per la finanza", ["Dai all'AI", "*un esempio fatto bene.*"], "check", "cosa le dai", ["un report che ti piace", "le regole in poche righe", "cosa non deve fare"], "senza esempio, risposte sempre diverse"),
 ("budget 2027", ["Anche il budget", "*ha una procedura.*"], "check", "ogni anno", ["stesso modello", "stesse fonti, stesse date", "stesso controllo finale"], "guide gratuite: controlia.it/libreria"),
],
"2026-12-11": [
 ("budget di cassa", ["Vendere", "*non è incassare.*"], "check", "tre momenti", ["ordine: il cliente decide", "fattura: la emetti tu", "incasso: la cassa si muove"], "sono tre date, non una"),
 ("controllo di gestione", ["Il cliente paga", "*quando dice?*"], "check", "da confrontare", ["i giorni scritti nel contratto", "i giorni reali", "la differenza è cassa"], "cliente per cliente"),
 ("budget di cassa", ["Il budget di cassa", "*sbaglia nei tempi.*"], "num", "oggi sul profilo", ["Ordine: quando decide", "Fattura: quando la emetti", "Incasso: quando entra"], "oggi sul profilo: il reel"),
 ("ai per la finanza", ["L'AI legge", "*lo scaduto.*"], "check", "cosa delego", ["ordina i clienti per ritardo", "calcola i giorni medi", "propone chi sollecitare"], "il sollecito lo approvi tu"),
 ("tesoreria", ["Chi sollecita,", "*e quando?*"], "check", "un processo", ["una data fissa a settimana", "un testo pronto", "un responsabile"], "guide gratuite: controlia.it/libreria"),
],
"2026-12-12": [
 ("ai per la finanza", ["Dove l'AI ti", "*restituisce ore.*"], "pill", "tre aree", [("tesoreria", "la previsione di cassa", NAVY), ("crediti", "scadenze e solleciti", NAVY), ("reporting", "dal dato al commento", ORANGE)], "le ore si misurano, non si stimano"),
 ("budget 2027", ["Budget 2027:", "*a che punto sei?*"], "check", "tre sì", ["vendite scritte per cliente", "costi con un responsabile", "cassa mese per mese"], "tre sì e sei a buon punto"),
 ("ai per la finanza", ["Ore", "*restituite* al team."], "num", "oggi sul profilo", ["Prima: quanto tempo ci vuole", "Dopo: quanto ne resta", "La differenza è il risultato"], "oggi sul profilo: il reel"),
 ("ai per la finanza", ["Una regola", "*per i dati.*"], "pill", "a semaforo", [("verde", "dati che puoi dare", NAVY), ("giallo", "prima li rendi anonimi", NAVY), ("rosso", "non escono dall'azienda", ORANGE)], "la regola viene prima dello strumento"),
 ("budget 2027", ["Domani: il", "*calendario* del budget."], "check", "tre date", ["consegna dei dati", "prima bozza", "approvazione"], "guide gratuite: controlia.it/libreria"),
],
}


def body_for(kind, title, items, foot):
    def body(d, y):
        if kind == "check":
            card(d, MX, y, 900, 540, title, "oggi")
            rows_check(d, y, items, step=110, size=36)
            T(d, (MX + 450, y + 485), foot, "MONO", 28, GREY, "mm", maxw=840)
        elif kind == "pill":
            card(d, MX, y, 900, 580, title, "oggi")
            rows_pill(d, y, items, w=260)
            T(d, (MX + 450, y + 525), foot, "MONO", 28, GREY, "mm", maxw=840)
        else:
            n = len(items)
            card(d, MX, y, 900, 460 + n * 30, title, "oggi")
            for i, s in enumerate(items):
                yy = y + 140 + i * 90
                d.text((MX + 50, yy), f"0{i + 1}", font=F("MONOB", 32), fill=ORANGE, anchor="lm")
                T(d, (MX + 130, yy), s, "M600", 36, NAVY, maxw=720)
            T(d, (MX + 450, y + 150 + n * 90), foot, "MONO", 28, GREY, "mm", maxw=840)
    return body


def run_storie(day):
    os.makedirs(os.path.join(MEDIA, day), exist_ok=True)
    for n, (tp, tl, kind, ct, items, foot) in enumerate(STORIE[day], 1):
        story(day, n, tp, [segs(l) for l in tl], body_for(kind, ct, items, foot))
    ims = [Image.open(os.path.join(MEDIA, day, f"storia_{i}.png")).resize((540, 960)) for i in range(1, 6)]
    sh = Image.new("RGB", (540 * 5, 960))
    for i, im in enumerate(ims):
        sh.paste(im, (540 * i, 0))
    os.makedirs(TMP, exist_ok=True)
    sh.save(os.path.join(TMP, f"sheet_storie_{day}.png"))


# ------------------------------------------------------------------ CAROSELLO 9 dic
D9, N9, NM9 = "2026-12-09", 6, "carosello_revisione_budget"


def slide9(n, topic, draw):
    bg, ly, d = canvas(1350)
    head(d, 80, topic, n, N9)
    draw(d)
    if n < N9:
        d.text((MX, 1240), "scorri >>", font=F("MONOB", 28), fill=ORANGE)
    save(bg, ly, D9, f"{NM9}_{n}.png", 1350 - 190)


def k1(d):
    y = headline(d, 290, [[("Rivedi il budget", B)], [("in ", B), ("corso d'anno.", I)]], 92)
    card(d, MX, y + 10, 900, 440, "i 12 mesi del 2027", "illustrativo")
    x0, yb = MX + 70, y + 330
    d.line([MX + 50, yb, MX + 850, yb], fill=SOFT, width=4)
    for i in range(12):
        x = x0 + i * 64
        rev = i in (2, 5, 8, 11)
        d.rounded_rectangle([x, yb - (150 if rev else 70), x + 44, yb], 8, fill=ORANGE if rev else NAVY)
    T(d, (MX + 450, yb + 40), "gen  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  dic", "MONOB", 26, GREY, "mm")
    T(d, (MX + 450, y + 110), "una revisione ogni trimestre", "MONO", 26, GREY, "mm")


def k6(d):
    y = headline(d, 300, [[("L'AI ", B), ("aggiorna.", I)], [("Tu decidi.", B)]], 92)
    card(d, MX, y + 10, 900, 300, "cosa chiedo all'AI", "revisione")
    for k, s in enumerate(["Confronta budget e consuntivo", "Segnala le ipotesi cambiate",
                           "Ricalcola la cassa dei mesi che restano"]):
        yy = y + 135 + k * 62
        tick(d, MX + 50, yy, True, 44, ORANGE if k == 0 else NAVY)
        T(d, (MX + 120, yy), s, "M600", 34, NAVY, maxw=740)
    y2 = y + 360
    r.rich(d, MX, y2 + 70, [("Commenta ", B), ("BUDGET.", I)], 80)
    d.rounded_rectangle([MX, y2 + 120, MX + 900, y2 + 220], 30, fill=ORANGE)
    T(d, (MX + 40, y2 + 170), "Ti mando la guida Cassa a 13 settimane.", "M800", 38, WHITE, maxw=820)


def run_carosello():
    os.makedirs(os.path.join(MEDIA, D9), exist_ok=True)
    slide9(1, "budget 2027", k1)
    slide9(2, "passo 1", passo("01", [[("Fissa le", B)], [("date ", B), ("prima.", I)]],
                               ["Una revisione per trimestre, in calendario.", "Senza data, la revisione non succede."]))
    slide9(3, "passo 2", passo("02", [[("Confronta con il", B)], [("consuntivo.", I)]],
                               ["Stesse voci, stesso periodo.", "Guarda prima gli scostamenti più grandi."]))
    slide9(4, "passo 3", passo("03", [[("Aggiorna solo", B)], [("ciò che è ", B), ("cambiato.", I)]],
                               ["Cambia le ipotesi, non tutto il modello.", "Ogni modifica ha una data e un nome."]))
    slide9(5, "passo 4", passo("04", [[("Rifai la cassa", B)], [("dei mesi che ", B), ("restano.", I)]],
                               ["Il saldo più basso può spostarsi.", "Meglio saperlo ora che a settembre."]))
    slide9(6, "il prossimo passo", k6)
    ims = [Image.open(os.path.join(MEDIA, D9, f"{NM9}_{i}.png")).resize((540, 675)) for i in range(1, N9 + 1)]
    sh = Image.new("RGB", (540 * 3, 675 * 2), "white")
    for i, im in enumerate(ims):
        sh.paste(im, (540 * (i % 3), 675 * (i // 3)))
    os.makedirs(TMP, exist_ok=True)
    sh.save(os.path.join(TMP, "sheet_carosello_09.png"))


if __name__ == "__main__":
    day, mode = sys.argv[1], sys.argv[2]
    if mode == "storie":
        run_storie(day)
    elif mode == "reel":
        run_reel(day)
    elif mode == "carosello":
        run_carosello()
