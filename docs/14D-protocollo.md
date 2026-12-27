# 14D · Piano prima delle prove

Domanda. Senza ricevere il numero di ingressi utili, un selettore esterno può ritrovarli e stimare prima dello scambio quali interventi vale la pena tentare?

Usiamo le stesse 12 reti congelate a otto relazioni della 14C. I sedici ingressi sono indipendenti. Sette regole usano due ingressi e fascia ne usa uno. Le etichette sono disponibili in calibrazione. Test nuovi, donatori con valore di verità opposto su scala 1,5. Confronti appaiati per rete, medie equiponderate fra relazioni.

## Individuare gli ingressi

1. Riferimento 14C, due ingressi più influenti per permutazione. Controllo senza numero imposto, tutti quelli con almeno il 25% dell'effetto massimo positivo della relazione.
2. Metodo principale supervisionato. Dividere gli 8192 esempi di calibrazione a metà. Sulla prima stimare la frequenza di verità per ciascun ingresso e ciascuna coppia in otto intervalli uniformi per ingresso. Sulla seconda aggiungere un ingresso se migliora l'errore quadratico di almeno 0,02 rispetto alla costante o se aggiungerlo a un altro ingresso migliora di almeno 0,02 rispetto a quell'altro da solo. Unire tutti gli ingressi rilevati. Nessun limite imposto al numero selezionato. Dipendenze di ordine superiore a due possono sfuggire.
3. Per ogni mappa stimare le direzioni come nella 14B con gli ingressi scelti. Se vuota, usare solo la prima direzione. Scegliere il rango fra 1, 2, 4, 8, 16 su 1024 esempi separati massimizzando il netto. Stessi donatori fra metodi. Verificare recupero esatto dell'insieme vero e successo netto senza astensione. Controllo negativo con etichette permutate sul solo rilevatore supervisionato.

## Astensione

Sul metodo supervisionato stimare il successo netto con regressione logistica regolarizzata per rete e relazione, addestrata su altri 2048 esempi. Usare solo margini delle risposte prima dell'intervento, accordo fra previsioni, proiezioni e lunghezze degli spostamenti, senza osservare la risposta dopo l'intervento. Per simulare il test misurare anche le conseguenze dei tentativi rifiutati. Campione finale separato di 2048 coppie per relazione e rete.

Confronto primario a copertura 75% per ogni rete e relazione, accettando i punteggi più alti nel lotto. Riferimento = accettazione casuale alla stessa copertura in valore atteso. Secondari 25%, 50%, 100%. Riportare successi netti fra accettati, successi persi e fallimenti evitati per 100 richieste, interferenze e Brier rispetto alla frequenza storica della relazione. Beneficio dell'ordinamento se l'intervallo t al 95% della differenza appaiata fra le 12 reti supera zero. Una stima utile per ordinare non garantisce probabilità calibrate.

Nessun criterio di costo universale. Mostrare il bilancio se un fallimento costa quanto un successo e un rifiuto vale zero. La quota per lotto non è una soglia pronta all'uso in tempo reale. Nessuna deduzione sulla persistenza dei pesi.
