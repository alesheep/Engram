# 14E · Controllo esplorativo sull’ordine di apprendimento

Dopo la prova principale (14 reti su 24 sopra il 90% con otto valori), prima di eseguire questa estensione, fissiamo una diagnosi. Alcune reti danno alla coppia una polarità opposta alla convenzione di uscita. Verifichiamo se incontrare prima esempi più semplici aiuti a rendere coerente la composizione.

Nuove inizializzazioni 24–47. Stesse reti da 49 pesi e 1.600 aggiornamenti per condizione. In ciascun confronto usare esattamente gli stessi batch, stessi valori iniziali e stessa prova finale. Nessuna selezione di reti.

* Senza coppie esplicite, alternare 800 batch da 3 e 800 da 4 oppure presentarli in due blocchi da 3 e poi da 4.
* Con esempi espliciti della regola locale, usare 400 batch da 2, 600 da 3 e 600 da 4. Confrontare ordine mescolato e sequenza crescente a blocchi.

Misurare la parità a otto senza addestramento diretto, la quota ≥90%, le prestazioni sulle lunghezze 2–4 e il compito nuovo a due gruppi. Le coppie offrono supervisione diretta sulla funzione che vorremmo emergente. La differenza fra famiglie cambia anche il numero di esempi da tre e quattro. Nessuna condizione sostituisce il criterio originale. A parità di aggiornamenti cambia il numero di valutazioni della cella fra famiglie.
