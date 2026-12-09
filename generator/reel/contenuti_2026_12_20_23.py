"""Alternanza Claude for Finance / stile ControlIA (budget e controllo), 20-23 dic 2026. Nessun valore numerico di risultato.
20 e 22: Claude for Finance. 21 e 23: bozze di Emanuele (NUMERI, SCENARI). Parole chiave riportate sulle sole attive.
Uso: python3 contenuti_2026_12_20_23.py <AAAA-MM-GG> storie|reel|carosello"""
import sys, os
from PIL import Image
import contenuti_2026_12_06_12 as m
import contenuti_2026_12_13_19 as p
import render2 as r
from render2 import F, NAVY, ORANGE, WHITE, GREY, SOFT, card
from reels import T, tick, B, I, MX
from contenuti_2026_11_22_23 import canvas, save, head, headline, passo

TOP = "claude for finance"
sp = p.sp

m.SPEC.update({
"2026-12-20": sp("commento_scostamenti_claude", TOP, ["Il commento agli", "*scostamenti* con", "Claude."], "report mensile",
    ["numeri", "cause", "commento"], "bozza da rivedere", "le cause le conferma chi conosce l'azienda",
    ["Numeri, cause,", "*commento.*"],
    [("Numeri", "budget contro consuntivo"), ("Cause", "prezzo, quantità, costo"), ("Commento", "due righe per voce")],
    ["Claude *scrive.*", "Tu *confermi.*"],
    ["calcola gli scostamenti", "ordina i più grandi", "propone una bozza di commento"],
    "le cause le conferma chi conosce l'azienda", "RIVEDI TU", "CONTROLLO"),
"2026-12-21": sp("lunedi_tre_numeri", "controllo di gestione", ["Il lunedì guardo", "*3 numeri,* non", "30 report."], "pagina del lunedì",
    ["cassa", "crediti", "margine"], "una pagina", "se uno peggiora, so dove intervenire",
    ["Cassa, crediti,", "*margine.*"],
    [("Cassa", "quanto resta nelle prossime settimane"), ("Crediti", "scaduti: chi e da quanto"), ("Margine", "degli ordini in corso")],
    ["L'AI *prepara.*", "Chi firma *decide.*"],
    ["raccoglie i dati aziendali", "prepara la pagina", "segnala cosa peggiora"],
    "le azioni le decide chi firma", "DECIDI TU", "CONTROLLO"),
"2026-12-22": sp("claude_tre_controlli_numero", TOP, ["Prima di fidarti", "di un *numero*", "di Claude."], "controllo del risultato",
    ["fonte", "quadratura", "eccezioni"], "poi si usa", "il numero lo firmi tu",
    ["Fonte, quadratura,", "*eccezioni.*"],
    [("Fonte", "da quale file arriva"), ("Quadratura", "il totale torna col tuo"), ("Eccezioni", "cosa è stato escluso")],
    ["Claude *calcola.*", "Tu *verifichi.*"],
    ["chiedi la fonte di ogni numero", "confronta il totale con il tuo", "chiedi cosa ha escluso e perché"],
    "il numero lo firmi tu", "VERIFICA", "FINANCE"),
})

m.STORIE.update({
"2026-12-20": [
 (TOP, ["Domenica:", "*prepara la settimana.*"], "check", "10 minuti", ["apri il report del mese", "segna gli scostamenti grandi", "decidi cosa chiedere a Claude"], "la settimana inizia da qui"),
 (TOP, ["Perché è cambiato?", "*Tre cause.*"], "pill", "ogni scostamento", [("prezzo", "vendi allo stesso prezzo?", NAVY), ("quantità", "vendi gli stessi pezzi?", NAVY), ("costo", "paghi come previsto?", ORANGE)], "la causa decide l'azione"),
 (TOP, ["Il commento agli", "*scostamenti con Claude.*"], "num", "oggi sul profilo", ["Numeri: budget contro consuntivo", "Cause: prezzo, quantità, costo", "Commento: due righe per voce"], "oggi sul profilo: il reel"),
 (TOP, ["Chiedi a Claude", "*la bozza.*"], "check", "cosa chiedo", ["ordina gli scostamenti per peso", "proponi una causa per ognuno", "scrivi due righe di commento"], "poi le cause le verifico io"),
 (TOP, ["Il commento", "*lo firmi tu.*"], "check", "regola semplice", ["Claude scrive la bozza", "tu confermi le cause", "il commento resta nel file"], "guide gratuite: controlia.it/libreria"),
],
"2026-12-21": [
 (TOP, ["Lunedì: guarda", "*3 numeri.*"], "check", "prima di tutto", ["cassa prevista", "crediti scaduti", "margine degli ordini"], "il resto viene dopo"),
 ("controllo di gestione", ["Una pagina", "*sola.*"], "check", "perché funziona", ["la leggi in cinque minuti", "ogni numero ha un responsabile", "si confronta con la settimana prima"], "30 report non li legge nessuno"),
 ("controllo di gestione", ["Il lunedì guardo", "*3 numeri.*"], "num", "oggi sul profilo", ["Cassa: le prossime settimane", "Crediti: chi non ha pagato", "Margine: gli ordini in corso"], "oggi sul profilo: il reel"),
 ("ai per la finanza", ["L'AI prepara", "*la pagina.*"], "check", "cosa delego", ["raccoglie i dati aziendali", "mette i numeri a confronto", "segnala cosa peggiora"], "le azioni le decide chi firma"),
 ("controllo di gestione", ["Se un numero", "*peggiora?*"], "pill", "chi fa cosa", [("cassa", "sposta un pagamento", NAVY), ("crediti", "sollecita il cliente", NAVY), ("margine", "rivedi il prezzo", ORANGE)], "guide gratuite: controlia.it/libreria"),
],
"2026-12-22": [
 (TOP, ["Claude ha dato", "*un numero?*"], "check", "prima di usarlo", ["da dove arriva?", "il totale torna?", "cosa ha escluso?"], "tre domande, ogni volta"),
 (TOP, ["Chiedi sempre", "*la fonte.*"], "check", "come lo chiedo", ["da quale file prendi il dato?", "in quale cella o pagina?", "con quale periodo?"], "un numero senza fonte non si usa"),
 (TOP, ["Prima di fidarti", "*di un numero.*"], "num", "oggi sul profilo", ["Fonte: da quale file", "Quadratura: il totale torna", "Eccezioni: cosa è escluso"], "oggi sul profilo: il reel"),
 (TOP, ["La quadratura", "*è tua.*"], "check", "un controllo semplice", ["il totale di Claude", "il tuo totale", "la differenza è spiegata"], "se non torna, non si firma"),
 (TOP, ["Dati finti,", "*prima.*"], "check", "per provare", ["file di esempio", "nessun dato di clienti", "poi passi ai dati veri"], "guide gratuite: controlia.it/libreria"),
],
"2026-12-23": [
 ("budget 2027", ["E se i ricavi", "*calano?*"], "check", "tre domande", ["di quanto, per ipotesi", "quali costi non scendono", "cosa succede alla cassa"], "da scrivere prima di firmare"),
 ("budget 2027", ["Tre scenari,", "*non uno.*"], "pill", "per il budget", [("base", "quello su cui ti impegni", NAVY), ("prudente", "vendite giù, costi fermi", NAVY), ("stress", "incassi lenti, margine giù", ORANGE)], "per ognuno: margine e cassa"),
 ("budget 2027", ["Cosa succede se", "*i ricavi calano?*"], "num", "oggi sul profilo", ["Base: l'ipotesi di partenza", "Prudente: vendite più basse", "Stress: incassi più lenti"], "oggi sul profilo: il carosello"),
 ("ai per la finanza", ["L'AI ricalcola", "*gli scenari.*"], "check", "cosa delego", ["cambia i driver uno alla volta", "mostra dove la cassa non regge", "ordina per effetto"], "la soglia di rischio la fissi tu"),
 ("budget 2027", ["Decidi prima", "*la soglia.*"], "check", "scrivi oggi", ["quando scatta l'azione", "cosa rinviare o tagliare", "chi decide"], "guide gratuite: controlia.it/libreria"),
],
})

# ---- carosello 23 dic: scenari (Instagram + LinkedIn)
def cover(d):
    y = headline(d, 290, [[("Se i ricavi", B)], [("calano del ", B), ("10%?", I)]], 92)
    card(d, MX, y + 20, 900, 380, "ipotesi di esempio", "illustrativo")
    for i, s in enumerate(["base", "prudente", "stress"]):
        x = MX + 50 + i * 280
        d.rounded_rectangle([x, y + 170, x + 250, y + 270], 22, fill=ORANGE if i == 1 else NAVY)
        T(d, (x + 125, y + 220), s, "M800", 32, WHITE, "mm", maxw=235)
    T(d, (MX + 450, y + 340), "il 10% è un'ipotesi di esempio", "MONO", 26, GREY, "mm", maxw=840)

def closing(d):
    y = headline(d, 300, [[("Prima la soglia,", B)], [("poi ", B), ("l'azione.", I)]], 92)
    card(d, MX, y + 10, 900, 300, "per ogni scenario", "controlli")
    for k, s in enumerate(["Margine: quanto resta", "Cassa: dove non regge", "Soglia: scritta prima"]):
        yy = y + 135 + k * 62
        tick(d, MX + 50, yy, True, 44, ORANGE if k == 0 else NAVY)
        T(d, (MX + 120, yy), s, "M600", 34, NAVY, maxw=740)
    y2 = y + 360
    r.rich(d, MX, y2 + 70, [("Commenta ", B), ("BUDGET.", I)], 80)
    d.rounded_rectangle([MX, y2 + 120, MX + 900, y2 + 220], 30, fill=ORANGE)
    T(d, (MX + 40, y2 + 170), "Ti mando la guida sulla cassa a 13 settimane.", "M800", 38, WHITE, maxw=820)

p.CAR["2026-12-23"] = ("carosello_scenari_ricavi", [
  ("budget 2027", cover),
  ("scenario 1", passo("01", [[("Scenario", B)], [("base.", I)]], ["L'ipotesi su cui ti impegni.", "Quella che firmi."])),
  ("scenario 2", passo("02", [[("Scenario", B)], [("prudente.", I)]], ["Vendite più basse.", "Costi che non scendono subito."])),
  ("scenario 3", passo("03", [[("Scenario", B)], [("stress.", I)]], ["Incassi più lenti.", "Margine sotto pressione."])),
  ("la soglia", passo("04", [[("Decidi prima", B)], [("la ", B), ("soglia.", I)]], ["Scrivi cosa rinviare o tagliare.", "La soglia la fissa chi firma."])),
  ("il prossimo passo", closing)])

if __name__ == "__main__":
    day, mode = sys.argv[1], sys.argv[2]
    {"storie": m.run_storie, "reel": m.run_reel, "carosello": p.run_carosello}[mode](day)
