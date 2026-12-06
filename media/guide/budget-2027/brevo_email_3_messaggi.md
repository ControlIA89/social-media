# Raccolta email su Brevo e 3 email di approfondimento

Stato: preparato, NON attivo. Si attiva quando Ema conferma di avere l'account Brevo e la pagina con il modulo.

## Impostazione su Brevo
1. Lista dedicata: "Budget 2027 - checklist".
2. Modulo di iscrizione (Contatti > Moduli): campi Email (obbligatoria) e Nome (facoltativo); casella di consenso NON pre-spuntata con il testo: "Voglio ricevere 3 email sul budget 2027 e accetto l'informativa privacy" (link all'informativa). Double opt-in attivo: email di conferma prima dell'iscrizione definitiva.
3. Mittente: Emanuele Franzini, ControlIA, indirizzo verificato sul dominio controlia.it (SPF/DKIM da configurare).
4. Automazione: all'iscrizione confermata, email 1 subito, email 2 dopo 7 giorni, email 3 dopo 14 giorni.
5. Ogni email ha link di disiscrizione e dati del titolare nel piè di pagina (Brevo li inserisce).
6. Link nelle email con UTM: `?utm_source=email&utm_campaign=budget-2027`.
7. Informativa privacy: indicare Brevo come destinatario/responsabile del trattamento e i trasferimenti eventuali (verificare con il consulente privacy).

## Email 1 (subito): il PDF e da dove partire
Oggetto: La tua checklist Budget 2027
> Ciao {{nome}},
> grazie per l'iscrizione. Qui trovi la checklist: [LINK_PDF]
> Non serve completarla in un giorno. Parti dall'area 2, i ricavi, e scrivi le ipotesi: è lì che di solito il budget si decide.
> Tra una settimana ti scrivo di cassa: perché un budget in utile può comunque lasciarti senza liquidità.
> Emanuele · ControlIA

## Email 2 (dopo 7 giorni): utile e cassa
Oggetto: Il budget in utile che finisce la cassa
> Ciao {{nome}},
> utile e cassa non coincidono: dipende da quando incassi e quando paghi. Un esercizio da fare oggi: prendi i tre clienti più importanti e scrivi, per ciascuno, dopo quanti giorni paga davvero (non quanti ne ha il contratto). Poi fai lo stesso con i tre fornitori più grandi.
> Con questi sei tempi il budget di cassa cambia più di quanto ci si aspetti.
> Per andare oltre trovi la guida sulla previsione di cassa a 13 settimane nella libreria: controlia.it/libreria?utm_source=email&utm_campaign=budget-2027
> Emanuele

## Email 3 (dopo 14 giorni): revisione e decisione
Oggetto: Il budget non finisce a gennaio
> Ciao {{nome}},
> un budget serve se lo rileggi. Fissa una data ogni mese (o trimestre) per confrontarlo con il consuntivo, e scrivi prima la regola: quando uno scostamento obbliga a decidere qualcosa.
> Se vuoi, ne parliamo 20 minuti: guardiamo insieme dove il tuo team perde più ore nei controlli e dove l'AI può aiutare. Rispondi a questa email con "sì" e ti scrivo per trovare un orario.
> Emanuele · ControlIA

Nota: nessuna cifra o risultato promesso. La proposta dei 20 minuti è la mini-diagnosi indicata come ponte nell'analisi: Ema deve confermare di voler offrirla.
