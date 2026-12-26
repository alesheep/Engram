# ENGRAM 12 · Piano prima delle prove

Domanda di Ale: riutilizzare uno stato relazionale continuo e decidere quanto calcolo impiegare accelera decisioni corrette? La soglia operativa scelta qui per «estrema» è 10× rispetto alla sequenza simbolica, sia alla prima scelta sia alla revisione, a parità di qualità. È una convenzione per questo banco di prova.

## Compito e ipotesi

Due rifugi, più itinerari ciascuno, energia finita, portata e carico variabili. Il sistema riceve misure numeriche, mai l'etichetta di percorribilità del percorso in prova. Apprende dagli esiti dei singoli attraversamenti. A metà del tragitto comune, al bivio, un ponte della strada ottimale diventa inadeguato. Usare la stessa posizione e lo stesso cambiamento per tutti. Ricalcolare la via più economica oppure fermarsi se nessuna è praticabile. Separare le astensioni corrette dai successi. Provare anche deviazioni lunghe e combinazioni carico-portata escluse dall'apprendimento.

- A · Politica neurale diretta basata su caratteristiche aggregate dei percorsi.
- B · Elaborazione sequenziale con token discreti espliciti, senza generazione di prosa artificiosamente costosa.
- C · Stato continuo ricorrente senza emissioni intermedie.
- D · Stato continuo e interruzione adattiva dei rami già dominati o non percorribili.
- Controllo · Valutatore simbolico senza materializzare la sequenza, per isolare il costo di scrittura dei token.

Confrontare tempi a pari dati e previsioni locali per B, C, D e controllo. Misurare correttezza della scelta ottimale inclusa la fermata, tasso di successo, extra costo fra percorsi validi, entrambi i piani corretti, tempo di prima scelta e revisione, p50 e p95, token intermedi, passaggi e memoria di lavoro. Riportare la frequenza delle valutazioni neurali come indicatore di lavoro, senza convertirla in energia. Non attribuire al formato continuo il vantaggio dovuto al taglio di rami. Riportare anche il confronto con potatura simbolica.

32 semi indipendenti, almeno 128 mappe per seme e per famiglia. Prima di dichiarare 10× richiedere p50 e p95 almeno 10× migliori, limite inferiore dell'IC appaiato al 95% del rapporto sopra 10 e perdita di accuratezza non superiore a un punto rispetto a B. Valutare separatamente il tempo totale delle decisioni e la quantità di lavoro. Nessuna estrapolazione agli LLM.

## Controlli cognitivi

Confrontare lo stesso ponte con carichi diversi, nomi diversi e perturbazioni irrilevanti. Scambiare la rappresentazione interna del solo ponte decisivo e di un tratto irrilevante. Confrontare con rete casuale. Il cambio di nomi è solo un controllo se il modello non li riceve.

Confrontare checkpoint senza riposo, ripasso di esperienze reali e nuovi episodi immaginati da un modello congelato con lo stesso numero di aggiornamenti delle due forme di riposo. Ricaricare solo i pesi e verificare su esperienze reali simulate nuove. Verificare a parte la preservazione della 09. Il confronto non dimostra l'esistenza di sogni biologici.
