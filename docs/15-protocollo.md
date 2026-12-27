# 15 · Piano prima delle misure

Può il sistema riconoscere esperienze utili dai propri errori, consolidarle in una modifica persistente e migliorare sulle sequenze lunghe senza ricevere la regola di correzione della 14F?

## Disegno

Ricostruire le 24 celle assistite della 14F, semi 24–47. Tenere immutati i 49 parametri di riferimento e salvare separatamente 49 differenze applicabili e rimovibili. Ogni rete incontra 16.384 coppie uniformi in [−1,1] con riscontro corretto. In veglia osserva e classifica gli episodi, senza aggiornamenti. A riposo rivede un archivio di 1.024 esempi per 256 batch da 128, con rimpiazzo. Adam riparte da zero, passo 0,003, errore quadratico. Tutti i coefficienti possono cambiare attraverso le differenze. Il codice non riceve la distanza dalla soglia zero per scegliere gli esempi.

Confronti appaiati a parità di budget di aggiornamento fra i tre ripassi, partendo dagli stessi pesi:

- Base senza aggiornamenti.
- Archivio casuale uniforme.
- Incertezza, 512 risposte con modulo più piccolo e 512 ricordi estratti a caso fra gli altri.
- Errore, 512 maggiori scarti assoluti dal riscontro più 512 estratti fra gli altri.

Contare anche il costo di osservazione e selezione. Misurare solo a posteriori quale quota dell’archivio include almeno un ingresso con modulo inferiore a 0,10. La strategia è programmata e usa riscontri supervisionati. La rete non inventa il riposo né la funzione obiettivo.

## Prova congelata

Su 2.048 righe indipendenti di 256 numeri per rete, confrontare prefissi da 2, 8, 32, 256 e controllo a 256 con modulo minimo 0,10. Il test principale non modifica i numeri. Registrare anche cambi da corretto a errato e viceversa a otto. Verificare su tutte le righe il ripristino delle decisioni dopo salvataggio e la rimozione della modifica. Un ulteriore test di memoria usa 4.096 sequenze da quattro valori della distribuzione di addestramento. Questi sono controlli sullo stesso compito, non una prova di conservazione di competenze indipendenti.

Confronto primario, ripasso per errore meno casuale a 256, con intervallo t appaiato al 95% sulle 24 reti. Successo se il limite inferiore supera zero e la perdita media rispetto alla base a 4 e 8 non supera un punto per lunghezza. Traguardo distinto della 14F, almeno 90% medio a 256 e almeno 18 reti su 24 al 90%. Nessuna regolazione sul test. Confronti secondari descrittivi. Nessun confronto sul momento migliore per dormire.
