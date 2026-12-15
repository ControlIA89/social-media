"""Tema Claude for Finance, 13-19 dic 2026. Nessun valore numerico. Repo citati solo se verificati.
Uso: python3 contenuti_2026_12_13_19.py <AAAA-MM-GG> storie|reel|carosello"""
import sys, os
from PIL import Image
import contenuti_2026_12_06_12 as m
import render2 as r
from render2 import F, NAVY, ORANGE, WHITE, GREY, SOFT, card
from reels import T, tick, B, I, MX
from contenuti_2026_11_22_23 import canvas, save, head, headline, passo
import contenuti_2026_11_22_23 as c

TOP = "claude for finance"
GUIDA = {"METODO": ["Ti mando la guida gratuita:", "Da report a procedura AI."],
         "CONTROLLO": ["Ti mando la guida gratuita:", "Checklist chiusura mensile in 5 giorni."],
         "BUDGET": ["Ti mando la guida gratuita:", "Previsione di cassa a 13 settimane."],
         "FINANCE": ["Ti indico le guide gratuite", "da cui partire."]}

def sp(name, topic, title, card_, pezzi, finale, nota, t2, passi, t3, ai, decide, stamp, word):
    return dict(name=name, topic=topic, title=title, card=card_, pezzi=pezzi, finale=finale, nota=nota,
                t2=t2, passi=passi, t3=t3, ai=ai, decide=decide, stamp=stamp, word=word, msg=GUIDA[word])

SPEC = {
"2026-12-13": sp("chiusura_mese_claude", TOP, ["La chiusura del", "mese con *Claude:*", "3 attività."], "chiusura mensile",
    ["ratei", "saldi", "commento"], "bozza da firmare", "la contabilità la muovi tu",
    ["Ratei, saldi,", "*commento.*"],
    [("Ratei", "stima dei costi di competenza"), ("Saldi", "riporto dal mese prima"), ("Commento", "perché è cambiato")],
    ["Claude *prepara.*", "Tu *firmi.*"],
    ["propone le scritture di rettifica", "controlla che i saldi tornino", "scrive la bozza del commento"],
    "nulla va in contabilità senza di te", "FIRMA TU", "METODO"),
"2026-12-14": sp("riconciliazioni_claude", TOP, ["Riconciliazioni:", "Claude *trova*", "le differenze."], "estratto contro contabilità",
    ["banca", "contabile", "scarti"], "causa e firma", "ogni scarto ha un motivo",
    ["Trova, risali,", "*passa.*"],
    [("Trova", "le righe che non tornano"), ("Risali", "alla causa dello scarto"), ("Passa", "a chi firma")],
    ["Claude *cerca.*", "Tu *chiudi.*"],
    ["abbina estratto e contabilità", "elenca le righe senza corrispondenza", "ipotizza la causa di ognuna"],
    "la rettifica la approva chi firma", "CHIUDI TU", "CONTROLLO"),
"2026-12-15": sp("claude_excel_3_regole", TOP, ["Claude sul tuo", "file *Excel:*", "3 regole."], "prima di cominciare",
    ["copia", "formule", "totali"], "poi si usa", "mai sull'originale",
    ["Copia, formule,", "*totali.*"],
    [("Copia", "lavora sul duplicato"), ("Formule", "non valori incollati"), ("Totali", "quadratura prima e dopo")],
    ["Claude *modifica.*", "Tu *verifichi.*"],
    ["aggiunge colonne e formule", "spiega ogni modifica", "segnala le celle sospette"],
    "il totale lo confronti tu", "VERIFICA", "FINANCE"),
"2026-12-17": sp("skill_procedura_scritta", TOP, ["Una *skill* è una", "procedura scritta", "una volta."], "cartella di istruzioni",
    ["istruzioni", "esempi", "controlli"], "la riusi", "stessa qualità ogni mese",
    ["Istruzioni, esempi,", "*controlli.*"],
    [("Istruzioni", "cosa fare, passo per passo"), ("Esempi", "un risultato fatto bene"), ("Controlli", "cosa verificare prima")],
    ["La skill *guida.*", "Tu *decidi.*"],
    ["segue i passaggi ogni volta", "usa il tuo modello di report", "segnala cosa manca"],
    "la prima su un'attività sola", "SCRIVILA", "METODO"),
"2026-12-19": sp("cassa_13_settimane_claude", TOP, ["La cassa a 13", "settimane con", "*Claude.*"], "previsione di cassa",
    ["incassi", "pagamenti", "saldo"], "settimana per settimana", "il saldo più basso decide",
    ["Incassi, pagamenti,", "*saldo.*"],
    [("Incassi", "scadenze clienti"), ("Pagamenti", "scadenze fornitori"), ("Saldo", "settimana per settimana")],
    ["Claude *somma.*", "Tu *decidi.*"],
    ["ordina scadenze e incassi attesi", "calcola il saldo di ogni settimana", "evidenzia la settimana più bassa"],
    "il fido lo chiedi tu, in anticipo", "ANTICIPA", "BUDGET"),
}
m.SPEC.update(SPEC)

STORIE = {
"2026-12-13": [
 (TOP, ["Claude non è", "*una chat.*"], "check", "dentro la finanza", ["file Excel e PDF", "procedure scritte (skill)", "collegamenti ai dati (MCP)"], "da questa settimana: Claude for Finance"),
 (TOP, ["Cosa si ripete", "*a fine mese?*"], "check", "chiusura mensile", ["ratei e risconti", "riporto dei saldi", "commento agli scostamenti"], "sono le attività da cui parto"),
 (TOP, ["La chiusura del", "*mese con Claude.*"], "num", "oggi sul profilo", ["Ratei: la stima", "Saldi: il riporto", "Commento: il perché"], "oggi sul profilo: il reel"),
 (TOP, ["Un agente di esempio", "*per la chiusura.*"], "check", "repo: anthropics/financial-services", ["agente Month-End Closer", "licenza Apache 2.0", "serve per leggere e imparare"], "bozze: la firma resta umana"),
 (TOP, ["Prima regola:", "*prova su dati finti.*"], "check", "prima di collegare tutto", ["file di esempio", "nessun dato di clienti", "poi passi ai dati veri"], "guide gratuite: controlia.it/libreria"),
],
"2026-12-14": [
 (TOP, ["Lunedì:", "*scostamento* e riconciliazione."], "check", "da fare oggi", ["confronta estratto e contabilità", "elenca le differenze", "assegna chi le chiude"], "una settimana inizia dalle differenze"),
 (TOP, ["Perché non torna?", "*Tre cause tipiche.*"], "pill", "scarti bancari", [("data", "competenza diversa", NAVY), ("importo", "commissioni, arrotondamenti", NAVY), ("doppio", "movimento duplicato", ORANGE)], "la causa decide la rettifica"),
 (TOP, ["Riconciliazioni:", "*Claude trova le differenze.*"], "num", "oggi sul profilo", ["Trova: le righe che non tornano", "Risali: alla causa", "Passa: a chi firma"], "oggi sul profilo: il reel"),
 (TOP, ["Un agente di esempio", "*per le riconciliazioni.*"], "check", "repo: anthropics/financial-services", ["agente GL Reconciler", "trova i break e ne cerca la causa", "li passa a chi firma"], "è un esempio da leggere e adattare"),
 (TOP, ["Chi firma", "*la rettifica?*"], "check", "regola semplice", ["un nome per ogni scarto", "una data entro cui chiuderlo", "il commento resta nel file"], "guide gratuite: controlia.it/libreria"),
],
"2026-12-15": [
 (TOP, ["Excel resta", "*lo strumento del CFO.*"], "check", "perché conta", ["lo usi già ogni giorno", "i modelli sono tuoi", "Claude lo legge e lo modifica"], "serve metodo, non un altro programma"),
 (TOP, ["Mai sul file", "*originale.*"], "check", "prima di cominciare", ["salva una copia", "dai un nome con la data", "lavora solo sulla copia"], "regola numero uno"),
 (TOP, ["Claude sul tuo", "*file Excel.*"], "num", "oggi sul profilo", ["Copia: il duplicato", "Formule: visibili", "Totali: quadratura"], "oggi sul profilo: il reel"),
 (TOP, ["Claude in Excel", "*è in beta.*"], "check", "da sapere", ["funzione in anteprima", "dipende dal piano", "controlla sul sito di Anthropic"], "le funzioni cambiano: verifica prima"),
 (TOP, ["Il controllo", "*di quadratura.*"], "check", "prima e dopo", ["totale prima della modifica", "totale dopo la modifica", "la differenza è spiegata"], "guide gratuite: controlia.it/libreria"),
],
"2026-12-16": [
 (TOP, ["Dove trovo", "*esempi seri?*"], "num", "quattro repository", ["anthropics/skills", "anthropics/financial-services", "anthropics/claude-cookbooks", "modelcontextprotocol/servers"], "oggi sul profilo: il carosello"),
 (TOP, ["Un repository", "*non è un prodotto.*"], "check", "come si legge", ["è codice e documentazione", "va letto e adattato", "non si installa a occhi chiusi"], "il giudizio resta tuo"),
 (TOP, ["4 repository per", "*partire con Claude.*"], "num", "oggi sul profilo", ["Skills: esempi di skill", "Financial services: agenti", "Cookbooks: notebook", "Servers: MCP"], "oggi sul profilo: il carosello"),
 (TOP, ["Prima di usarlo,", "*leggi la licenza.*"], "pill", "tre licenze viste", [("Apache", "financial-services", NAVY), ("MIT", "claude-cookbooks", NAVY), ("per skill", "anthropics/skills", ORANGE)], "controlla sempre il file LICENSE"),
 (TOP, ["Cerca i nomi", "*su GitHub.*"], "check", "come trovarli", ["su Instagram i link non si aprono", "i nomi sono nel carosello di oggi", "leggi prima il file README"], "guide gratuite: controlia.it/libreria"),  # 15 dic: tolto il rimando a LinkedIn (sospeso)
],
"2026-12-17": [
 (TOP, ["Cos'è una", "*skill di Claude?*"], "check", "in breve", ["una cartella di istruzioni", "con esempi e controlli", "Claude la usa quando serve"], "una procedura scritta una volta"),
 (TOP, ["Quale attività", "*scrivere per prima?*"], "check", "filtro dei 4 sì", ["si ripete ogni mese?", "ha regole chiare?", "l'errore si vede prima del cliente?"], "se sì a tutte, è candidata"),
 (TOP, ["Una skill è una", "*procedura scritta.*"], "num", "oggi sul profilo", ["Istruzioni: i passi", "Esempi: il risultato giusto", "Controlli: cosa verificare"], "oggi sul profilo: il reel"),
 (TOP, ["Esempi ufficiali", "*di skill.*"], "check", "repo: anthropics/skills", ["skill di esempio di Anthropic", "anche per i file Excel", "licenza: guarda ogni skill"], "si legge per imparare a scriverle"),
 (TOP, ["La tua prima skill:", "*il sollecito.*"], "check", "un testo in blocchi", ["situazione del cliente", "tono del messaggio", "cosa fare dopo"], "guide gratuite: controlia.it/libreria"),
],
"2026-12-18": [
 (TOP, ["Claude legge i dati", "*che gli dai.*"], "check", "come arrivano", ["li carichi tu nel file", "oppure li collega un connettore", "nel secondo caso servono permessi"], "il collegamento si chiama MCP"),
 (TOP, ["Sola lettura", "*prima di tutto.*"], "check", "regola di partenza", ["Claude legge, non scrive", "le bozze le approvi tu", "poi, se serve, allarghi"], "si parte stretti"),
 (TOP, ["MCP: Claude collegato", "*ai tuoi dati.*"], "num", "oggi sul profilo", ["Cos'è: un protocollo aperto", "Parti dalla sola lettura", "Dai solo i permessi necessari"], "oggi sul profilo: il carosello"),
 (TOP, ["Server MCP", "*di riferimento.*"], "check", "repo: modelcontextprotocol/servers", ["esempi di connettori", "licenza Apache 2.0 e MIT", "serve un tecnico per installarli"], "per curiosi e per l'IT"),
 (TOP, ["Dati personali?", "*Pensa al GDPR.*"], "pill", "a semaforo", [("verde", "dati che puoi dare", NAVY), ("giallo", "prima li rendi anonimi", NAVY), ("rosso", "non escono dall'azienda", ORANGE)], "guide gratuite: controlia.it/libreria"),
],
"2026-12-19": [
 (TOP, ["Sabato:", "*guarda la cassa.*"], "check", "5 minuti", ["saldo di oggi", "incassi della settimana", "pagamenti della settimana"], "la cassa si guarda ogni settimana"),
 (TOP, ["Incassi e pagamenti", "*hanno due liste.*"], "pill", "due scadenziari", [("clienti", "quando entrano", NAVY), ("fornitori", "quando escono", NAVY), ("saldo", "la differenza", ORANGE)], "poi il saldo, settimana per settimana"),
 (TOP, ["La cassa a 13", "*settimane con Claude.*"], "num", "oggi sul profilo", ["Incassi: dallo scadenziario", "Pagamenti: idem", "Saldo: settimana per settimana"], "oggi sul profilo: il reel"),
 (TOP, ["Chiedi a Claude", "*la settimana più bassa.*"], "check", "cosa chiedo", ["in che settimana il saldo scende", "quale pagamento si può spostare", "quale incasso conviene sollecitare"], "poi lo verifico sui miei numeri"),
 (TOP, ["Domani:", "*Claude e il budget.*"], "check", "da domenica", ["un contenuto al giorno", "su Claude nella finanza", "scrivi SKILL o METODO"], "guide gratuite: controlia.it/libreria"),
],
}
m.STORIE.update(STORIE)

# --------------------------------------------------------------- CAROSELLI
def slide(day, nm, N, n, topic, draw):
    bg, ly, d = canvas(1350)
    head(d, 80, topic, n, N)
    draw(d)
    if n < N:
        d.text((MX, 1240), "scorri >>", font=F("MONOB", 28), fill=ORANGE)
    save(bg, ly, day, f"{nm}_{n}.png", 1350 - 190)

def cover(lines, chips, label):
    def f(d):
        y = headline(d, 290, lines, 92)
        card(d, MX, y + 20, 900, 380, label, "illustrativo")
        for i, s in enumerate(chips):
            x = MX + 50 + i * 280
            d.rounded_rectangle([x, y + 170, x + 250, y + 270], 22, fill=ORANGE if i == 1 else NAVY)
            T(d, (x + 125, y + 220), s, "M800", 32, WHITE, "mm", maxw=235)
        T(d, (MX + 450, y + 340), "esempi, non promesse di risultato", "MONO", 26, GREY, "mm", maxw=840)
    return f

def repo(name, lic, lines, body):
    def f(d):
        y = headline(d, 300, lines, 86)
        card(d, MX, y + 20, 900, 400, "repository", lic, ORANGE)
        T(d, (MX + 50, y + 150), name, "MONOB", 36, ORANGE, maxw=820)
        T(d, (MX + 50, y + 250), body[0], "M600", 36, GREY, maxw=800)
        T(d, (MX + 50, y + 340), body[1], "M800", 36, NAVY, maxw=800)
    return f

def closing(lines, items, word, msg):
    def f(d):
        y = headline(d, 300, lines, 92)
        card(d, MX, y + 10, 900, 300, "prima di usarli", "regole")
        for k, s in enumerate(items):
            yy = y + 135 + k * 62
            tick(d, MX + 50, yy, True, 44, ORANGE if k == 0 else NAVY)
            T(d, (MX + 120, yy), s, "M600", 34, NAVY, maxw=740)
        y2 = y + 360
        r.rich(d, MX, y2 + 70, [("Commenta ", B), (word + ".", I)], 80)
        d.rounded_rectangle([MX, y2 + 120, MX + 900, y2 + 220], 30, fill=ORANGE)
        T(d, (MX + 40, y2 + 170), msg, "M800", 38, WHITE, maxw=820)
    return f

CAR = {
"2026-12-16": ("carosello_4_repository_claude", [
  ("claude for finance", cover([[("4 repository per", B)], [("partire con ", B), ("Claude.", I)]], ["skill", "agenti", "MCP"], "da dove cominciare")),
  ("repository 1", repo("anthropics/skills", "licenza per skill", [[("Esempi di", B)], [("skill.", I)]], ["Skill ufficiali di esempio, anche per Excel.", "Leggi la licenza di ognuna."])),
  ("repository 2", repo("anthropics/financial-services", "Apache 2.0", [[("Agenti per la", B)], [("finanza.", I)]], ["Esempi: chiusura mensile, riconciliazioni.", "Bozze: la firma resta umana."])),
  ("repository 3", repo("anthropics/claude-cookbooks", "MIT", [[("Esempi di", B)], [("codice.", I)]], ["Notebook su come usare Claude.", "Servono competenze tecniche."])),
  ("repository 4", repo("modelcontextprotocol/servers", "Apache 2.0 e MIT", [[("Server ", B), ("MCP.", I)], [("di riferimento.", B)]], ["Esempi di connettori ai dati.", "Meglio con il supporto dell'IT."])),
  ("il prossimo passo", closing([[("Leggi, prova,", B)], [("poi ", B), ("adatta.", I)]], ["Leggi la licenza di ogni repository", "Prova su dati di esempio", "Controlla ogni risultato"], "METODO", "Ti mando la guida Da report a procedura AI."))]),
"2026-12-18": ("carosello_mcp_dati", [
  ("claude for finance", cover([[("Collega Claude", B)], [("ai tuoi ", B), ("dati.", I)]], ["Claude", "MCP", "dati"], "come si collega")),
  ("passo 1", passo("01", [[("Che cos'è", B)], [("MCP.", I)]], ["Un protocollo aperto per collegare l'AI.", "Ogni collegamento è un connettore."])),
  ("passo 2", passo("02", [[("Parti dalla", B)], [("sola ", B), ("lettura.", I)]], ["Claude legge, non scrive.", "Le bozze le approvi tu."])),
  ("passo 3", passo("03", [[("Solo i permessi", B)], [("che ", B), ("servono.", I)]], ["Un account dedicato, non il tuo.", "Solo le cartelle necessarie."])),
  ("passo 4", passo("04", [[("Regola per", B)], [("i ", B), ("dati.", I)]], ["Semaforo: verde, giallo, rosso.", "Dati personali: pensa al GDPR."])),
  ("il prossimo passo", closing([[("Stretto prima,", B)], [("poi ", B), ("largo.", I)]], ["Sola lettura all'inizio", "Account e permessi dedicati", "Nessun dato rosso"], "METODO", "Ti mando la guida Da report a procedura AI."))]),
}

def run_carosello(day):
    nm, sl = CAR[day]
    N = len(sl)
    os.makedirs(os.path.join(m.MEDIA, day), exist_ok=True)
    for i, (tp, dr) in enumerate(sl, 1):
        slide(day, nm, N, i, tp, dr)
    ims = [Image.open(os.path.join(m.MEDIA, day, f"{nm}_{i}.png")).resize((540, 675)) for i in range(1, N + 1)]
    sh = Image.new("RGB", (540 * 3, 675 * 2), "white")
    for i, im in enumerate(ims):
        sh.paste(im, (540 * (i % 3), 675 * (i // 3)))
    os.makedirs(m.TMP, exist_ok=True)
    sh.save(os.path.join(m.TMP, f"sheet_carosello_{day}.png"))

if __name__ == "__main__":
    day, mode = sys.argv[1], sys.argv[2]
    {"storie": m.run_storie, "reel": m.run_reel, "carosello": run_carosello}[mode](day)
