"""Guida PDF "Claude for Finance" (esca per la parola chiave SKILL).
Stesso stile della checklist Budget 2027. Nessun numero o risultato inventato.
Fatti su Claude: documentazione ufficiale Anthropic (support.claude.com, "What are skills"), consultata il 8 dic 2026.
Uso: python3 guida_skill_claude_finance.py [uscita.pdf]"""
import os, sys
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
import checklist_budget_2027 as g
from checklist_budget_2027 import (bg, footer, section, window, rich, wrap, W, H, MX, NAVY, ORANGE, GREY)

TOT = 6


def label(c, t):
    c.setFont("MONOB", 11); c.setFillColor(GREY); c.drawString(MX, H - 58, t)


def para(c, y, text, size=10.5, w=None, lead=14, font="M600"):
    c.setFont(font, size); c.setFillColor(NAVY)
    for ln in wrap(text, font, size, w or W - 2 * MX):
        c.drawString(MX, y, ln); y -= lead
    return y


def cover(c):
    bg(c)
    c.setFont("MONOB", 11); c.setFillColor(GREY)
    c.drawString(MX, H - 70, "// guida pratica  ·  claude for finance")
    rich(c, MX, H - 140, [("Claude ", "b"), ("for Finance", "i")], 46)
    rich(c, MX, H - 196, [("le prime 5 skill da scrivere", "b")], 28)
    y = para(c, H - 240, "Una skill è una procedura scritta una volta e riusata ogni mese. Qui trovi un modello da copiare e cinque procedure da cui partire: chiusura, riconciliazioni, solleciti, cassa e pagina per chi firma.", 13, W - 2 * MX - 20, 19)
    y -= 12
    y = window(c, MX, y, W - 2 * MX, 238, "// cosa ottieni", "3 risultati")
    rows = [("Un modello", "una scheda per scrivere qualsiasi skill, con scopo, passi, esempio e controlli."),
            ("Cinque procedure", "scostamenti, riconciliazioni, solleciti, cassa a 13 settimane, pagina per chi firma."),
            ("Regole d'uso", "dati a semaforo, prova su dati di esempio, revisione umana e misura delle ore restituite.")]
    yy = y - 34
    for t, d in rows:
        c.setFillColor(ORANGE); c.circle(MX + 28, yy + 4, 4.5, stroke=0, fill=1)
        c.setFont("M800", 13); c.setFillColor(NAVY); c.drawString(MX + 44, yy, t)
        c.setFont("M600", 10.5)
        for i, ln in enumerate(wrap(d, "M600", 10.5, W - 2 * MX - 88)):
            c.drawString(MX + 44, yy - 17 - i * 14, ln)
        yy -= 62
    c.setFont("MONOB", 10); c.setFillColor(GREY); c.drawString(MX, 160, "Come si usa")
    para(c, 143, "Scegli una sola attività che fai ogni mese. Scrivi la scheda, provala su dati di esempio, correggila. Poi passa alla successiva.", 10.5, W - 2 * MX - 140)
    footer_n(c, 1)


def footer_n(c, n):
    footer(c, n, TOT)
    c.showPage()


def page_intro(c):
    bg(c); label(c, "// le basi")
    y = H - 78
    y = section(c, y, "// 01 · cos'è una skill", [("Una procedura ", "b"), ("scritta una volta", "i")], [
        "È una cartella di istruzioni, script e risorse che Claude carica quando il compito lo richiede.",
        "Si scrive in Markdown: testo semplice, che puoi leggere e correggere tu.",
        "Claude la usa solo quando serve: non occupa la conversazione ogni volta.",
        "Funziona nelle app di Claude, in Claude Code e tramite API."], "1/2")
    y = section(c, y, "// 02 · limiti da conoscere", [("Controlla ", "b"), ("piano e funzioni", "i")], [
        "Nelle app di Claude serve l'esecuzione del codice attiva.",
        "Tramite API la funzione è indicata come beta.",
        "Nei piani Team ed Enterprise il proprietario può mettere skill a disposizione di tutta l'organizzazione.",
        "Piani e funzioni cambiano: verifica sempre sul sito e nella documentazione di Anthropic."], "2/2")
    y = para(c, y, "Fonte: documentazione ufficiale di Anthropic (Help Center, \"What are skills\"), consultata a dicembre 2026.", 9.5, lead=13)
    footer_n(c, 2)


def page_modello(c):
    bg(c); label(c, "// il modello")
    y = H - 78
    y = section(c, y, "// 03 · quale attività scegliere", [("Il filtro ", "b"), ("dei 4 sì", "i")], [
        "Si ripete ogni mese?",
        "Ha regole chiare, che so scrivere in poche righe?",
        "I dati di partenza sono digitali?",
        "Un errore si vede prima che arrivi al cliente o alla direzione?"], "filtro")
    y = para(c, y + 6, "Se rispondi sì a tutte e quattro, l'attività è una buona candidata.", 10.5)
    y -= 14
    y = section(c, y, "// 04 · la scheda di una skill", [("Sei blocchi, ", "b"), ("da copiare", "i")], [
        "Nome e descrizione: che cosa fa e quando va usata.",
        "Input: i file e i dati che servono, con nome delle colonne.",
        "Passi: l'ordine delle operazioni, scritto come lo spiegheresti a un collega.",
        "Output: il formato esatto (tabella, una pagina, bozza di email).",
        "Esempio: un risultato fatto bene, con dati di fantasia.",
        "Controlli e divieti: cosa verificare prima di usarlo e cosa Claude non deve fare."], "modello")
    footer_n(c, 3)


def page_skill_a(c):
    bg(c); label(c, "// le 5 skill  ·  parte 1")
    y = H - 78
    y = section(c, y, "// skill 1 · commento agli scostamenti", [("Budget ", "b"), ("contro consuntivo", "i")], [
        "Input: budget e consuntivo dello stesso periodo, con le stesse voci.",
        "Passi: calcola lo scostamento per voce, ordina dai più grandi, proponi la causa (prezzo, quantità o costo).",
        "Output: una pagina con le tre voci principali e una domanda per ogni responsabile.",
        "Controllo: i totali tornano con i file di partenza. Le cause sono ipotesi da verificare."], "1/5")
    y = section(c, y, "// skill 2 · riconciliazione", [("Estratto conto ", "b"), ("e partitario", "i")], [
        "Input: estratto conto e partitario dello stesso periodo.",
        "Passi: abbina per importo e data, elenca le righe senza corrispondenza, ipotizza la causa (data, importo, doppio).",
        "Output: elenco degli scarti con causa ipotizzata e persona che deve chiuderli.",
        "Controllo: nessuna rettifica senza la firma di chi ne risponde."], "2/5")
    y = section(c, y, "// skill 3 · solleciti di pagamento", [("Bozza, ", "b"), ("non invio", "i")], [
        "Input: scadenziario clienti con importo scaduto, giorni di ritardo e storico dei contatti.",
        "Passi: ordina per ritardo e importo, scegli il livello (cortese, secondo avviso, ultimo), scrivi il testo.",
        "Output: una bozza per cliente, nel tono scelto.",
        "Controllo: l'invio lo approvi tu. I casi delicati li gestisci con una telefonata."], "3/5")
    footer_n(c, 4)


def page_skill_b(c):
    bg(c); label(c, "// le 5 skill  ·  parte 2")
    y = H - 78
    y = section(c, y, "// skill 4 · cassa a 13 settimane", [("La settimana ", "b"), ("più bassa", "i")], [
        "Input: scadenziario clienti e fornitori, scadenze fisse e saldo iniziale della banca.",
        "Passi: distribuisci incassi e pagamenti per settimana, calcola il saldo, evidenzia la settimana più bassa.",
        "Output: tabella di 13 settimane e tre righe di commento.",
        "Controllo: i tempi di incasso sono quelli reali, non quelli del contratto."], "4/5")
    y = section(c, y, "// skill 5 · pagina per chi firma", [("Obiettivi, rischi, ", "b"), ("scelte", "i")], [
        "Input: budget, consuntivo e scenari.",
        "Passi: riassumi obiettivi, rischi e decisioni necessarie in una sola pagina.",
        "Output: una pagina con tre scelte numerate.",
        "Controllo: ogni numero citato esiste nel file. Le scelte le prendi tu."], "5/5")
    y = section(c, y, "// prima di usarle", [("Quattro ", "b"), ("regole", "i")], [
        "Prova su dati di esempio, mai sui dati dei clienti.",
        "Dati a semaforo: verde si può dare, giallo prima si rende anonimo, rosso non esce dall'azienda.",
        "Dati personali: valuta il GDPR prima di caricarli.",
        "Una skill può contenere script: usa solo quelle che hai letto o che arrivano da fonti di cui ti fidi."], "regole")
    footer_n(c, 5)


def page_fine(c):
    bg(c); label(c, "// misura e prossimi passi")
    y = H - 78
    y = section(c, y, "// misurare", [("Ore ", "b"), ("restituite", "i")], [
        "Prima: segna quanti minuti richiede oggi l'attività.",
        "Dopo: segna quanti minuti richiede con la skill, compresi i controlli.",
        "Ore restituite al mese = (minuti prima − minuti dopo) × volte al mese ÷ 60.",
        "Ogni mese rileggi la skill: se le regole cambiano, la aggiorni."], "metrica")
    y = section(c, y, "// repository per imparare", [("Esempi ", "b"), ("da leggere", "i")], [
        "github.com/anthropics/skills: skill di esempio di Anthropic. Controlla la licenza di ciascuna.",
        "github.com/anthropics/financial-services: agenti di esempio per la finanza, licenza Apache 2.0. Producono bozze: la firma resta umana.",
        "github.com/anthropics/claude-cookbooks: esempi di codice, licenza MIT.",
        "github.com/modelcontextprotocol/servers: server MCP di riferimento, licenze Apache 2.0 e MIT."], "link")
    y = para(c, y, "Guida indipendente di ControlIA, non un prodotto Anthropic. Metodo a scopo informativo: non è una consulenza fiscale, legale o di investimento. L'AI può sbagliare: verifica sempre i risultati.", 10, lead=13)
    y -= 18
    y = window(c, MX, y, W - 2 * MX, 150, "// e adesso?", "prossimo passo")
    rich(c, MX + 22, y - 32, [("Scrivi la ", "b"), ("prima skill", "i")], 19)
    c.setFont("M600", 11); c.setFillColor(NAVY)
    yy = y - 58
    for ln in wrap("Trovi altre guide pratiche nella libreria gratuita di ControlIA.", "M600", 11, W - 2 * MX - 48):
        c.drawString(MX + 24, yy, ln); yy -= 16
    c.setFont("MONOB", 12); c.setFillColor(ORANGE)
    c.drawString(MX + 24, yy - 12, "controlia.it/libreria?utm_source=pdf&utm_campaign=skill")
    c.setFont("M600", 10.5); c.setFillColor(NAVY)
    c.drawString(MX + 24, yy - 34, "Ogni giorno su Instagram: @emanuelefranzini1")
    footer_n(c, 6)


def build(out):
    c = canvas.Canvas(out, pagesize=(W, H))
    c.setTitle("Claude for Finance: le prime 5 skill da scrivere")
    c.setAuthor("Emanuele Franzini - ControlIA")
    for p in (cover, page_intro, page_modello, page_skill_a, page_skill_b, page_fine):
        p(c)
    c.save()


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.dirname(g.HERE)), "media", "guide", "skill-claude-finance", "guida_claude_for_finance.pdf")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    build(out); print(out)
