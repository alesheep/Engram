# ENGRAM · Dall’esperienza alla memoria plastica

**Domanda guida** — Come può una piccola rete formarsi una rappresentazione utile del mondo, conservarla, correggerla e usarla per simulare conseguenze prima di agire? Quanto della struttura possiamo lasciare all’apprendimento?

Progetto sperimentale di Ale, sviluppato in dialogo con ChatGPT. La direzione a lungo termine è un organismo digitale con storia individuale persistente, capace di imparare selettivamente, prevedere e comunicare. Misuriamo ogni capacità separatamente prima di riunirle.

## Riprendere il lavoro in cinque minuti

1. Scarica [Engram.html](Engram.html) con il pulsante Download raw file e aprilo in un browser con JavaScript. Funziona offline. Su Android usa un browser che esegua HTML locale. L’anteprima del codice su GitHub non esegue il laboratorio.
2. Nella 11 confronta i regolatori nei tre scenari. Inserisci un testo o una breve registrazione, premi Memorizza, poi Svuota ingresso. Confronta Solo semi e Semi + correzioni.
3. Leggi il [diario](docs/diario.md), il [piano 11](docs/11-protocollo.md) e i [risultati 11](docs/11.md). Scorrendo trovi anche i laboratori precedenti.
4. Per riprendere la ricerca parti dall’ipotesi 12 alla fine del diario.

## Stato della ricerca

La 11A impara quando modificare la memoria. La politica prudente riduce le scritture del 33,82% rispetto alla 10 nello scenario misto, con un piccolo costo di accuratezza. La 11B apprende prototipi per testo e audio. Il richiamo esatto richiede anche residui. La compressione tradizionale rimane più efficace sui due campioni.

La 10 recupera due competenze note senza cambiare i pesi, con il 93,17% di scelte corrette sui 64 semi di verifica. Un terzo lettore può imparare quando entrambi i precedenti sbagliano spesso insieme. Si risparmiano aggiornamenti, ma le soglie sono prestabilite e il rumore può ancora provocare scritture inutili.

La 09 verifica se la storia delle esperienze può modificare i pesi preservando competenze precedenti. Lo stato della 08 porta a un’accuratezza dell’88,74% nella scelta dei rifugi con 64 esempi. Nel secondo mondo cambiare solo i pesi interni migliora la nuova scelta di 6,39 punti e ne costa 7,71 sulla precedente. La 10 affronta la scelta del contesto.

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
| [Dati 10](dati/10.csv) e [verifica](dati/10-verifica.csv) | Recupero, adattamento, rumore, aperture e aggiornamenti |
| [Regolatori 11A](dati/11-verifica.csv) e [semi 11B](dati/11-semi.csv) | [Prototipi e pacchetti](dati/semi11/) per le prove di decodifica |
| [Sorgenti](src/) | Modello, esperimento, controlli, statistica e interfaccia |

## Riproduzione sul Mac

Dalla radice del clone, con Node.js 24 e Python 3 e NumPy per la 11B (verificato con NumPy 2.3.5), esegui i comandi seguenti. La prova riscrive i CSV delle versioni 08–11 e i pesi di esempio. La compilazione incorpora i CSV nel monitor. Per un confronto pulito usa un clone senza modifiche.

```sh
node src/check.js
node src/prova.js
python3 src/stats.py
node src/prova09.js
python3 src/stats09.py
node src/prova10.js
node src/prova10.js --verifica
python3 src/stats10.py
python3 src/stats10.py --verifica
node src/prova11.js --train
node src/prova11.js
node src/prova11.js --train --prudente
node src/prova11.js --prudente
python3 src/stats11.py
python3 src/stats11.py --prudente
python3 src/semi11.py
node src/test11.js
python3 src/build.py
git diff --stat
```

Per la 08 la statistica stampa per ogni metrica la media, due errori standard, la mediana e il massimo. Una diversa implementazione delle funzioni trigonometriche può produrre minime differenze numeriche che si propagano nell’ottimizzazione. Confronta anche i risultati aggregati.

## Regola di continuità

Conserva i dati originali. Aggiorna il monitor principale, il diario e questa pagina a ogni ciclo. Usa Git per le revisioni. L’archivio iniziale recupera file anteriori alla creazione della repo. Le date dei commit documentano l’importazione. Non includere credenziali, informazioni personali estranee o dati di altri progetti. Il diario è una sintesi ragionata dei materiali disponibili e delle discussioni sul progetto. Le trascrizioni integrali e alcuni log intermedi non erano disponibili.
