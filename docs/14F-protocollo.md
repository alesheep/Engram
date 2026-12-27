# 14F · Piano prima delle misure

Quanto lontano arriva una cella di 49 parametri senza aggiornamenti durante la prova? Separiamo la generalizzazione di pesi esistenti dalla possibilità di addestrare la stessa architettura a una funzione diversa.

## 1 · Scala

Caricare le 24 celle della 14E (semi 0–23, addestrate su 3 e 4). Ricostruire anche le 24 della sua estensione (24–47, blocchi 2, 3, 4) dai generatori originali e verificare le accuratezze della 14E prima di congelarle. Gruppi diversi, nessuna attribuzione causale alla differenza fra loro. Albero bilanciato con 8, 16, 32, 64, 128, 256 ingressi. Per ogni rete 2.048 righe uniformi indipendenti fra −1 e 1, con prefissi riusati per le lunghezze. Accuratezza sulla parità dei valori positivi. Criterio principale per le celle assistite a 256 ingressi, media almeno 90% e almeno 18 reti su 24 al 90%. Differenza appaiata 256 meno 8 con intervallo t al 95% fra le reti. Stesse metriche per le originali. Verifica diagnostica sugli stessi segni imponendo modulo minimo 0,10 agli ingressi, senza toccare i pesi. Non equivale a una soluzione sul test originale.

## 2 · Esperienze formative e copie

24 nuove famiglie di copie (48–71). Identici pesi iniziali dentro la famiglia. Costruire 1.600 batch da 128 alternando 3 e 4. In posizioni casuali annidate sostituire 0, 1, 10, 40, 100 o 400 batch con esempi da due valori. Identici i batch non sostituiti. Misurare su 4.096 esempi nuovi a 2, 8 e 32 ingressi. Riportare la minima dose provata che supera il criterio 90% e 18/24 a otto. È una soglia sulla griglia, non un minimo universale. Verificare anche la coincidenza delle soglie a 2 e 8 suggerita dalla 14E sui nuovi semi a dose zero.

Per isolare l’ordine, confrontare con una copia a dose 40 che vede gli stessi batch in ordine inverso. Controllo con replica esatta. Confrontare anche dose zero e 400. Misurare quota di decisioni diverse a otto sugli stessi esempi, differenza di accuratezza, distanza euclidea dei parametri finali e conservazione delle decisioni dopo serializzazione e ripristino. Nessuna inferenza sull’individualità cosciente.

## 3 · Altra regola

«Almeno un valore è positivo?» (OR). Confrontare le celle assistite della 14E senza modifiche e copie nuove con la stessa inizializzazione addestrate per OR sui gruppi 2, 3 e 4 in blocchi da 400, 600, 600 batch. Metà casi tutti negativi, metà con un numero di positivi uniforme da uno alla lunghezza, posizioni casuali. Moduli uniformi da 0 a 1. Verificare con 2.048 casi bilanciati per lunghezza, incluse le prove difficili con esattamente un positivo fra i casi positivi. Riportare sensibilità e specificità. L’addestramento dedicato verifica l’architettura. Solo il confronto a pesi invariati testa il riuso diretto. Nessun esempio sopra quattro in addestramento.

Le prove successive al criterio principale sono descrittive. Il numero di pesi è costante, il numero di applicazioni cresce come n−1. Non confrontiamo tempi né LLM.
