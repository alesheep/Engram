# ENGRAM · Dall’esperienza alla memoria plastica

**Domanda guida** — Come può una piccola rete formarsi una rappresentazione utile del mondo, conservarla, correggerla e usarla per simulare conseguenze prima di agire? Quanto della struttura possiamo lasciare all’apprendimento?

Progetto sperimentale di Ale, sviluppato in dialogo con ChatGPT. La direzione a lungo termine è un organismo digitale con storia individuale persistente, capace di imparare selettivamente, prevedere e comunicare. Misuriamo ogni capacità separatamente prima di riunirle.

## Riprendere il lavoro in cinque minuti

1. Scarica [Engram.html](Engram.html) con il pulsante Download raw file e aprilo in un browser con JavaScript. Funziona offline. Su Android usa un browser che esegua HTML locale. L’anteprima del codice su GitHub non esegue il laboratorio.
2. Nella 09 confronta lo stato della 08 e la rete casuale a 64 esempi. Raddoppia i disturbi. Poi seleziona «Solo rete interna» e «Due lettori, contesto corretto». Guarda insieme le barre dei mondi A e B.
3. Leggi il [diario dai bunker alla plasticità](docs/diario.md), il [piano 09](docs/09-protocollo.md) e i [risultati 09](docs/09.md). Il laboratorio 08 resta disponibile scorrendo la pagina.
4. Per riprendere la ricerca, parti dalla proposta 10 alla fine del diario.

## Stato della ricerca

La 09 verifica se la storia delle esperienze può modificare i pesi preservando competenze precedenti. Lo stato della 08 porta a un’accuratezza dell’88,74% nella scelta dei rifugi con 64 esempi. Nel secondo mondo cambiare solo i pesi interni migliora la nuova scelta di 6,39 punti e ne costa 7,71 sulla precedente. La scelta autonoma del contesto è il prossimo problema aperto.

La 08 compone fino a otto trasformazioni dopo addestramento su zero, una o due. Con tre valori interni e 57 pesi, l’errore medio a otto passi è 0,000796 contro 0,638 per la risposta nulla. Questo dimostra la fattibilità nel compito costruito. La struttura della trasformazione è in parte predisposta. Restano aperti il trasferimento ad altri compiti e la nascita spontanea di concetti.

| Materiale | Contenuto |
|---|---|
| [Archivio](archivio/) | Sette HTML originali recuperati, rinominati per numero. Ogni versione si può aprire separatamente. |
| [Dati 02](dati/02/) | Quattro esportazioni originali del vivario, seme 42 |
| [Dati 07](dati/07.csv) | 1.500 righe esportate dal monitor storico, cinque varianti |
| [Dati 08](dati/08.csv) | 64 reti × quattro lunghezze, una riga di metriche per rete e lunghezza |
| [Trasferimento 09](dati/09-trasferimento.csv) | 960 righe, cinque fonti e tre quantità di esempi |
| [Plasticità 09](dati/09-plasticita.csv) | 448 righe, sette strategie, incluse le verifiche di controllo |
| [Pesi 09](dati/esempio09.json) | Esempio del seme 4001 prima e dopo l’adattamento congiunto |
| [Sorgenti](src/) | Modello, esperimento, controlli, statistica e interfaccia |

## Riproduzione sul Mac

Dalla radice del clone, con Node.js 24 e Python 3, senza pacchetti aggiuntivi, esegui i comandi seguenti. La prova riscrive i CSV della 08 e della 09 e i pesi di esempio. La compilazione incorpora i CSV nel monitor. Per un confronto pulito usa un clone senza modifiche.

```sh
node src/check.js
node src/prova.js
python3 src/stats.py
node src/prova09.js
python3 src/stats09.py
python3 src/build.py
git diff --stat
```

Per la 08 la statistica stampa per ogni metrica la media, due errori standard, la mediana e il massimo. Una diversa implementazione delle funzioni trigonometriche può produrre minime differenze numeriche che si propagano nell’ottimizzazione. Confronta anche i risultati aggregati.

## Regola di continuità

Conserva i dati originali. Aggiorna il monitor principale, il diario e questa pagina a ogni ciclo. Usa Git per le revisioni. L’archivio iniziale recupera file anteriori alla creazione della repo. Le date dei commit documentano l’importazione. Non includere credenziali, informazioni personali estranee o dati di altri progetti. Il diario è una sintesi ragionata dei materiali disponibili e delle discussioni sul progetto. Le trascrizioni integrali e alcuni log intermedi non erano disponibili.
