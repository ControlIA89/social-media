# Playbook contenuti Instagram — profilo emanuelefranzini1

Guida tecnica per la sessione che ogni sera prepara i contenuti del giorno dopo.

## LinkedIn: SOSPESO dal 14 dic 2026 (decisione di Emanuele)

- NON programmare nessun post su LinkedIn (integrationId cmve6j5vq0zirr50yo7l7t0pp), né visivo né testo, finché Emanuele non approva il nuovo formato.
- Il vecchio formato (visivo Instagram riusato + testo riscritto di 900-1500 caratteri) è abolito. Ignora le regole LinkedIn delle istruzioni del progetto e il riuso del visivo Instagram per LinkedIn.
- Il 14 dic sono stati cancellati da Postiz tutti i post LinkedIn futuri (14, 16, 18, 21, 23 dic). Nel registro restano le righe LinkedIn storiche: non sono più programmate.
- Il nuovo formato (post lunghi con esperienze vere in prima persona, skill omaggio come lead magnet, sponsorizzazione) è in definizione: non inventare aneddoti, clienti o numeri.
- Instagram non cambia. I rimandi a "post LinkedIn di oggi" nelle didascalie Instagram vanno evitati finché LinkedIn è sospeso.

## Stile visivo (non cambiarlo)

- Fondo carta a quadretti, schede tipo finestra con tre pallini, etichetta in monospace in alto (`// 01 · tema` e contatore `1/5`).
- Titoli in Montserrat 800 blu navy `#002B5C`; la parola chiave in Playfair Display corsivo arancione `#FF6B00`.
- Logo ControlIA in basso a destra su ogni immagine e su ogni fotogramma. Nessuna firma testuale.
- Nessuna mascotte, nessun elemento copiato da altri profili.

## Generatore

Cartella `generator/`: `fonts/` (Montserrat, Playfair, JetBrains Mono), `logo.png`, `reel/`.

- `reel/render2.py`: base (fondo, `Frame.layer`, `card`, `pill`, `rich`, `pr`, `ease`).
- `reel/reels.py`: aiuti per i video (`Hd` titoli, `header`, `T`, `pillL`, `tick`, `typed`, `stamp`, `cta`, `mini`, `put_logo`, `frame`) e tre reel di esempio. Un reel è una lista di `(funzione_scena, durata)`; aggiungilo al dizionario `REELS`. `python3 reels.py preview` crea i fogli di controllo, `python3 reels.py full` crea gli mp4 (1080x1920, 30 fps) in `/home/claude/reel/`.
- `reel/drafts.py`: esempi di storie (1080x1920) e slide di carosello (1080x1350) statiche.

Servono Python con Pillow e `ffmpeg`. Per ogni nuovo contenuto scrivi un nuovo file nella stessa cartella che importa questi aiuti; non modificare gli esempi.

Controlli prima di consegnare: guarda un fotogramma o l'immagine di ogni scena; nessun testo deve uscire dalle schede o dai margini (90 px ai lati); nelle storie e nei reel lascia liberi i primi 250 px e gli ultimi 300 px.

## Dove vanno i file

`media/AAAA-MM-GG/` (data di pubblicazione), ramo `media`. Dopo il push ogni file è raggiungibile da
`https://raw.githubusercontent.com/ControlIA89/social-media/media/media/AAAA-MM-GG/<file>`.

## Registro

`media/registro.md`: una riga per contenuto pubblicato (data, formato, tema, titolo, parola chiave dell'invito). Leggilo prima di scegliere i temi, per non ripeterti, e aggiornalo a fine lavoro.

## Analisi delle performance

Ogni domenica un'attività programmata scrive `media/analisi/AAAA-MM-GG.md` e aggiorna `media/analisi/ultima.md`. Prima di scegliere temi, ganci e formati leggi `media/analisi/ultima.md` e applicala. Se contraddice una regola di questo file, vale questo file.

## Audio dei reel

Ogni reel esce con un sottofondo di musica classica e senza voce: il Preludio in do maggiore di Bach (scelta di Emanuele del 17 nov 2026). Il brano è di pubblico dominio e viene suonato da zero dal generatore, quindi non ha diritti di terzi.

```
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 reel.mp4)
python3 generator/reel/musica_classica.py bach $D musica.wav
ffmpeg -y -i reel.mp4 -i musica.wav -filter_complex "[1:a]lowpass=f=7000,highpass=f=40,loudnorm=I=-19:TP=-2[a]" \
  -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 160k -shortest reel_con_musica.mp4
```

Lo stesso script suona anche `satie` e `pachelbel`: usali solo se Emanuele lo chiede. `musica_focus.py` (lo-fi) non si usa più.

Serve il pacchetto Python `soundfile` (`pip install soundfile`). Controlla con ffprobe che il file finale abbia una traccia audio lunga quanto il video. Se la musica non si riesce a generare, pubblica il reel muto e segnalalo nel riepilogo.

## Stile standard dei post Instagram delle 12:30 (decisione di Emanuele del 9 dic 2026)

Vale per reel e caroselli. Schema fisso: titolo diretto (una promessa o una frase netta), 3 o 4 passi numerati, ruolo dell'AI ("L'AI prepara / ordina / segnala"), la decisione che resta a chi firma, il metodo ControlIA ("È il metodo che uso in ControlIA"), un solo invito con parola chiave e guida nominata, chiusura "Contenuto realizzato con il supporto dell'intelligenza artificiale."

Alternanza: giorni alterni tra contenuti Claude for Finance (tema in vigore dal 13 dic) e contenuti budget / controllo di gestione scritti con lo stesso schema. Non cambiare ciò che è già programmato; applica l'alternanza ai giorni liberi.

Parole chiave: solo quelle con risposta automatica (FINANCE, BUDGET, CONTROLLO, METODO, SKILL). Dal 16 dic 2026 Emanuele ha aggiunto GUIDA: solo per i contenuti sui widget di Claude ("ti mostro come si imposta"); la risposta automatica la configura lui, il testo proposto è nel registro. Mappatura per le bozze di Emanuele: CHIUSURA, MARGINE, NUMERI -> CONTROLLO; CASSA, PERSONALE, SCENARI -> BUDGET; CREDITI, AUDIT -> FINANCE.

Dati: niente cifre non verificate. Le ipotesi (es. "ricavi -10%") vanno dichiarate di esempio. Il "134 contenuti archiviati" della bozza AUDIT non è verificato: non usarlo senza conferma di Emanuele.

Generatore: `generator/reel/contenuti_2026_12_20_23.py` è il modello per i prossimi (SPEC per i reel, STORIE, carosello con `passo`).

## Etichetta IA su Instagram

Decisione di Emanuele del 4 dic 2026: ogni contenuto Instagram, post e storie, esce con l'impostazione Postiz `made_with_ai: true` (etichetta "Info IA" di Instagram). Non serve chiedere conferma. Dopo la programmazione controlla con l'elenco dei post che l'impostazione ci sia.

## Serie per settore (intervista doppia)

- Primo settore: hotellerie e B&B. Copioni nel documento Drive "Copioni hotellerie e BnB - intervista doppia" (cartella "ControlIA Social - Video/01 Copioni").
- Emanuele interpreta entrambi i ruoli (albergatore e controller) e **non parla**: le battute vanno a schermo come fumetti o sottotitoli, con il Preludio di Bach sotto, come gli altri reel.
- Le riprese arrivano in "ControlIA Social - Video/02 Riprese da montare/Hotellerie e BnB". Il montato va in "03 Montati da approvare".
- Prova con personaggi animati: `generator/reel/avatar_hotel_kpi.py`, video in `media/prove/` (non pubblicato).
- La risposta automatica a CONTROLLO manda la guida "Checklist chiusura mensile in 5 giorni": nominala così nell'invito.
- Da decidere con Emanuele: giorni e orario della serie, e se esce anche su LinkedIn. Finché non lo dice, la serie non si programma.

## Campagne attive

Prima di scegliere i temi leggi i file in `media/campagne/`. Una campagna con stato ATTIVA (o IN ATTESA, se la sua condizione di partenza è soddisfatta) vale più del tema prioritario nelle sue date, ma non cambia le regole fisse di questo file. Oggi: `media/campagne/obiettivi-2027.md` (ATTIVA dal 23 dic al 3 gen) e poi `media/campagne/1mese.md` (dal 4 gen 2027, guida "Claude al lavoro in 30 giorni", parola chiave 1MESE).
