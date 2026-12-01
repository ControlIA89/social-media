"""Checklist PDF "Budget 2027 per PMI" (esca per la parola chiave BUDGET).
Stile ControlIA: carta a quadretti, schede finestra, Montserrat 800 blu, Playfair corsivo arancione.
Uso: python3 checklist_budget_2027.py [uscita.pdf]
Nessun numero o risultato inventato: solo domande e passi di metodo.
"""
import os, sys
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import Color, white

HERE = os.path.dirname(os.path.abspath(__file__))
FD = os.path.join(os.path.dirname(HERE), "fonts")
for n, f in [("M600", "M600"), ("M800", "M800"), ("M900", "M900"), ("MONO", "MONO"), ("MONOB", "MONOB"), ("PFI", "PFI")]:
    pdfmetrics.registerFont(TTFont(n, os.path.join(FD, f + ".ttf")))
LOGO = os.path.join(os.path.dirname(HERE), "logo.png")

W, H = 595.28, 841.89
MX = 42
NAVY, ORANGE = Color(0, 43/255, 92/255), Color(1, 107/255, 0)
PAPER, LINE = Color(245/255, 242/255, 234/255), Color(226/255, 221/255, 209/255)
GREY, SOFT = Color(122/255, 135/255, 153/255), Color(232/255, 236/255, 242/255)
AI_NOTE = "Contenuto realizzato con il supporto dell'intelligenza artificiale."


def bg(c):
    c.setFillColor(PAPER); c.rect(0, 0, W, H, stroke=0, fill=1)
    c.setStrokeColor(LINE); c.setLineWidth(0.4)
    for x in range(0, int(W) + 1, 18):
        c.line(x, 0, x, H)
    for y in range(0, int(H) + 1, 18):
        c.line(0, y, W, y)


def logo(c):
    w = 92; h = w * 190 / 479
    c.drawImage(LOGO, W - MX - w, 26, w, h, mask="auto")


def footer(c, n, tot):
    c.setFont("MONO", 8); c.setFillColor(GREY)
    c.drawString(MX, 34, f"{n}/{tot}  ·  {AI_NOTE}")
    logo(c)


def rich(c, x, y, segs, size, center_w=None):
    """segs: [(testo, 'b'|'i'|'m')]; b=Montserrat 800 blu, i=Playfair corsivo arancione."""
    fm = {"b": ("M800", NAVY), "i": ("PFI", ORANGE), "m": ("M600", NAVY)}
    for t, k in segs:
        f, col = fm[k]
        c.setFont(f, size); c.setFillColor(col)
        c.drawString(x, y, t)
        x += pdfmetrics.stringWidth(t, f, size)


def wrap(text, font, size, maxw):
    out, line = [], ""
    for w in text.split():
        t = (line + " " + w).strip()
        if pdfmetrics.stringWidth(t, font, size) <= maxw:
            line = t
        else:
            out.append(line); line = w
    out.append(line)
    return out


def window(c, x, ytop, w, h, label, tag=None):
    y = ytop - h
    c.setFillColor(Color(0, 43/255, 92/255, alpha=0.18))
    c.roundRect(x + 4, y - 5, w, h, 12, stroke=0, fill=1)
    c.setFillColor(white); c.setStrokeColor(NAVY); c.setLineWidth(1.6)
    c.roundRect(x, y, w, h, 12, stroke=1, fill=1)
    for i, col in enumerate((ORANGE, NAVY, GREY)):
        c.setFillColor(col); c.circle(x + 16 + i * 13, ytop - 17, 4, stroke=0, fill=1)
    c.setFont("MONOB", 10); c.setFillColor(NAVY)
    c.drawString(x + 62, ytop - 21, label)
    if tag:
        c.setFont("MONOB", 8.5)
        tw = pdfmetrics.stringWidth(tag, "MONOB", 8.5) + 14
        c.setFillColor(ORANGE); c.roundRect(x + w - tw - 12, ytop - 25, tw, 17, 8.5, stroke=0, fill=1)
        c.setFillColor(white); c.drawString(x + w - tw - 5, ytop - 20, tag)
    c.setStrokeColor(SOFT); c.setLineWidth(1)
    c.line(x + 2, ytop - 34, x + w - 2, ytop - 34)
    return ytop - 34


def checks(c, x, y, w, items, size=10.5, lead=14, gap=9):
    for it in items:
        lines = wrap(it, "M600", size, w - 28)
        c.setStrokeColor(NAVY); c.setLineWidth(1.3); c.setFillColor(white)
        c.roundRect(x, y - 10, 11, 11, 2.5, stroke=1, fill=1)
        c.setFont("M600", size); c.setFillColor(NAVY)
        for i, ln in enumerate(lines):
            c.drawString(x + 22, y - 8 - i * lead, ln)
        y -= len(lines) * lead + gap
    return y


def section(c, ytop, label, title_segs, items, tag=None, w=None):
    w = w or W - 2 * MX
    n = sum(len(wrap(i, "M600", 10.5, w - 52 - 28)) for i in items)
    h = 34 + 46 + n * 14 + len(items) * 9 + 10
    y = window(c, MX, ytop, w, h, label, tag)
    rich(c, MX + 22, y - 30, title_segs, 17)
    checks(c, MX + 24, y - 48, w - 48, items)
    return ytop - h - 22


def page_cover(c):
    bg(c)
    c.setFont("MONOB", 11); c.setFillColor(GREY)
    c.drawString(MX, H - 70, "// guida pratica  ·  per PMI")
    rich(c, MX, H - 150, [("Budget ", "b")], 54)
    rich(c, MX, H - 210, [("2027", "i")], 64)
    rich(c, MX, H - 262, [("la checklist per chiuderlo", "b")], 27)
    rich(c, MX, H - 296, [("prima di fine anno", "b")], 27)
    c.setFont("M600", 13); c.setFillColor(NAVY)
    y = H - 336
    for ln in wrap("Margini che vedi prima di firmare, cassa che non ti sorprende, decisioni prese con i numeri davanti. Non serve un software: serve un ordine di lavoro.", "M600", 13, W - 2 * MX - 20):
        c.drawString(MX, y, ln); y -= 19
    y -= 14
    y = window(c, MX, y, W - 2 * MX, 238, "// cosa ottieni", "3 risultati")
    rows = [("Margini", "sai quali prodotti, clienti e commesse pagano davvero, prima di fissare gli obiettivi."),
            ("Cassa", "vedi mese per mese quando entra e quando esce il denaro, e dove serve un piano B."),
            ("Decisioni", "a chi firma arrivano poche scelte chiare, con i numeri che le sostengono.")]
    yy = y - 34
    for t, d in rows:
        c.setFillColor(ORANGE); c.circle(MX + 28, yy + 4, 4.5, stroke=0, fill=1)
        c.setFont("M800", 13); c.setFillColor(NAVY); c.drawString(MX + 44, yy, t)
        c.setFont("M600", 10.5)
        for i, ln in enumerate(wrap(d, "M600", 10.5, W - 2 * MX - 88)):
            c.drawString(MX + 44, yy - 17 - i * 14, ln)
        yy -= 62
    c.setFont("MONOB", 10); c.setFillColor(GREY)
    c.drawString(MX, 160, "Come si usa")
    c.setFont("M600", 10.5); c.setFillColor(NAVY)
    yy = 143
    for ln in wrap("Percorri le 7 aree in ordine e spunta ogni casella. Una casella vuota non è un errore: è la prima cosa da sistemare. Stampala o tienila aperta mentre prepari il budget con il tuo team.", "M600", 10.5, W - 2 * MX - 140):
        c.drawString(MX, yy, ln); yy -= 14
    footer(c, 1, 4)
    c.showPage()


def page_checklist_1(c):
    bg(c)
    c.setFont("MONOB", 11); c.setFillColor(GREY); c.drawString(MX, H - 58, "// checklist  ·  parte 1")
    y = H - 78
    y = section(c, y, "// 01 · prima di iniziare", [("Metti le basi, ", "b"), ("poi i numeri", "i")], [
        "Ho scelto una persona che risponde del budget e una data di chiusura.",
        "Ho deciso l'orizzonte: 12 mesi, mese per mese.",
        "Ho in mano il consuntivo 2026 aggiornato all'ultimo mese chiuso.",
        "Ho scritto in una riga che cosa deve ottenere l'azienda nel 2027."], "1/7")
    y = section(c, y, "// 02 · ricavi", [("Parti da ciò che ", "b"), ("vendi davvero", "i")], [
        "Ho diviso i ricavi per clienti già acquisiti e clienti nuovi.",
        "Ho applicato il listino 2027 e gli sconti che concedo di solito (prezzo netto, non di listino).",
        "Ho distribuito le vendite sui mesi tenendo conto della stagionalità.",
        "Ho scritto le ipotesi principali: se sono sbagliate, so quali cifre cambiano."], "2/7")
    y = section(c, y, "// 03 · costi", [("Non copiare il 2026, ", "b"), ("rileggilo", "i")], [
        "Ho separato costi che variano con le vendite e costi fissi.",
        "Ho chiesto ai fornitori principali gli aumenti previsti e li ho inseriti ora, non a marzo.",
        "Ogni centro di costo ha un responsabile che ha visto la sua cifra.",
        "Per il personale ho considerato rinnovi, assunzioni e uscite già note."], "3/7")
    footer(c, 2, 4)
    c.showPage()


def page_checklist_2(c):
    bg(c)
    c.setFont("MONOB", 11); c.setFillColor(GREY); c.drawString(MX, H - 58, "// checklist  ·  parte 2")
    y = H - 78
    y = section(c, y, "// 04 · margini", [("Il margine ", "b"), ("prima del fatturato", "i")], [
        "Ho calcolato il margine di contribuzione per prodotto, servizio o commessa.",
        "So quali clienti o linee assorbono tempo e costi più di quanto rendono.",
        "Ho fissato un margine minimo sotto il quale non si accetta una commessa."], "4/7")
    y = section(c, y, "// 05 · cassa", [("Utile e cassa ", "b"), ("non coincidono", "i")], [
        "Ho tradotto ricavi e costi in incassi e pagamenti, con i tempi reali di clienti e fornitori.",
        "Ho inserito le scadenze fisse: imposte, rate, investimenti, stipendi aggiuntivi.",
        "Vedo in quale mese la cassa è più tesa e ho già pensato a cosa fare."], "5/7")
    y = section(c, y, "// 06 · scenari", [("Tre versioni, ", "b"), ("non una sola", "i")], [
        "Ho preparato uno scenario prudente, uno base e uno favorevole.",
        "Ho scelto 2 o 3 variabili che spostano di più il risultato (prezzi, volumi, tempi di incasso).",
        "Per ogni scenario so che cosa farei: cosa rinviare, cosa accelerare."], "6/7")
    footer(c, 3, 4)
    c.showPage()


def page_ai(c):
    bg(c)
    c.setFont("MONOB", 11); c.setFillColor(GREY); c.drawString(MX, H - 58, "// checklist  ·  parte 3 e bonus")
    y = H - 78
    y = section(c, y, "// 07 · decisione e revisione", [("Chiudi con ", "b"), ("una firma", "i")], [
        "A chi firma porto una pagina: obiettivi, rischi e le scelte che servono.",
        "Ho fissato una revisione ogni mese o trimestre, con budget contro consuntivo.",
        "Ho scritto chi corregge il budget in corso d'anno e con quale regola."], "7/7")
    y = section(c, y, "// dove l'AI ti fa risparmiare ore", [("Più controlli, ", "b"), ("meno copia-incolla", "i")], [
        "Fai rileggere a un assistente AI le ipotesi: chiedi quali sono incoerenti o mancano.",
        "Fagli confrontare il consuntivo con la prima bozza del budget e segnalare gli scostamenti.",
        "Usalo per scrivere la pagina per chi firma, poi correggila tu: le scelte restano tue.",
        "Non dare mai dati riservati a strumenti non autorizzati dalla tua azienda."], "bonus")
    # note
    c.setFont("MONOB", 10); c.setFillColor(GREY); c.drawString(MX, y, "Nota")
    c.setFont("M600", 10); c.setFillColor(NAVY)
    yy = y - 16
    for ln in wrap("Guida di metodo a scopo informativo. Non è una consulenza fiscale, legale o di investimento: per decisioni specifiche rivolgiti al tuo commercialista o consulente.", "M600", 10, W - 2 * MX):
        c.drawString(MX, yy, ln); yy -= 13
    # CTA
    y = yy - 26
    y = window(c, MX, y, W - 2 * MX, 190, "// e adesso?", "prossimo passo")
    rich(c, MX + 22, y - 32, [("Vuoi la guida ", "b"), ("sulla cassa?", "i")], 19)
    c.setFont("M600", 11); c.setFillColor(NAVY)
    yy = y - 58
    for ln in wrap("Dopo il budget viene la previsione di cassa a 13 settimane. Trovi questa e altre guide pratiche nella libreria gratuita di ControlIA.", "M600", 11, W - 2 * MX - 48):
        c.drawString(MX + 24, yy, ln); yy -= 16
    c.setFont("MONOB", 12); c.setFillColor(ORANGE)
    c.drawString(MX + 24, yy - 14, "controlia.it/libreria?utm_source=pdf&utm_campaign=budget")
    c.setFont("M600", 10.5); c.setFillColor(NAVY)
    c.drawString(MX + 24, yy - 40, "Ogni giorno su Instagram: @emanuelefranzini1")
    footer(c, 4, 4)
    c.showPage()


def build(out):
    c = canvas.Canvas(out, pagesize=(W, H))
    c.setTitle("Budget 2027 per PMI: la checklist")
    c.setAuthor("Emanuele Franzini - ControlIA")
    page_cover(c); page_checklist_1(c); page_checklist_2(c); page_ai(c)
    c.save()


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.dirname(HERE)), "media", "guide", "budget-2027", "checklist_budget_2027_pmi.pdf")
    build(out); print(out)
