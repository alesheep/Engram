# ENGRAM · Dall’esperienza alla rappresentazione

**Domanda guida** — Come può una piccola rete formarsi una rappresentazione utile del mondo, conservarla, correggerla e usarla per simulare conseguenze prima di agire? Quanto della struttura possiamo lasciare all’apprendimento?

Progetto sperimentale di Ale, sviluppato in dialogo con ChatGPT. La direzione a lungo termine è un organismo digitale con storia individuale persistente, capace di imparare selettivamente, prevedere e comunicare. Misuriamo ogni capacità separatamente prima di riunirle.

## Riprendere il lavoro in cinque minuti

1. Scarica [Engram.html](Engram.html) con il pulsante Download raw file e aprilo in un browser con JavaScript. Funziona offline. Su Android usa un browser che esegua HTML locale. L’anteprima del codice su GitHub non esegue il laboratorio.
2. Lascia il seme 4001 e l’esperienza 15. Riproduci la traiettoria. Scegli «Sostituisci al passo 4» e ripeti. Confronta l’errore rispetto alla traiettoria iniziale e a quella del donatore. Il cursore mostra un passaggio alla volta.
3. Leggi il [protocollo 08](docs/08.md) per capire i controlli, poi il [diario 01–08](docs/diario.md) per ricostruire decisioni, risultati e domande aperte.
4. Per continuare parti dalla [proposta 09](docs/diario.md#09--proposta-da-verificare). Registra prima il criterio che potrebbe smentire l’ipotesi.

## Stato della ricerca

La 08 compone fino a otto trasformazioni dopo addestramento su zero, una o due. Con tre valori interni e 57 pesi, l’errore medio a otto passi è 0,000796 contro 0,638 per la risposta nulla. Questo dimostra la fattibilità nel compito costruito. La struttura della trasformazione è in parte predisposta. Restano aperti il trasferimento ad altri compiti e la nascita spontanea di concetti.

| Materiale | Contenuto |
|---|---|
| [Archivio](archivio/) | Sette HTML originali recuperati, rinominati per numero. Ogni versione si può aprire separatamente. |
| [Dati 02](dati/02/) | Quattro esportazioni originali del vivario, seme 42 |
| [Dati 07](dati/07.csv) | 1.500 righe esportate dal monitor storico, cinque varianti |
| [Dati 08](dati/08.csv) | 64 reti × quattro lunghezze, una riga di metriche per rete e lunghezza |
| [Sorgenti](src/) | Modello, esperimento, controlli, statistica e interfaccia |

## Riproduzione sul Mac

Dalla radice del clone, con Node.js 24 e Python 3, senza pacchetti aggiuntivi, esegui i comandi seguenti. La prova riscrive il CSV della 08. La compilazione incorpora quel CSV nel monitor. Per un confronto pulito usa un clone senza modifiche.

```sh
node src/check.js
node src/prova.js
python3 src/stats.py
python3 src/build.py
git diff --stat
```

La statistica stampa per ogni metrica la media, due errori standard, la mediana e il massimo. Una diversa implementazione delle funzioni trigonometriche può produrre minime differenze numeriche che si propagano nell’ottimizzazione. Confronta anche i risultati aggregati.

## Regola di continuità

Conserva i dati originali. Aggiorna il monitor principale, il diario e questa pagina a ogni ciclo. Usa Git per le revisioni. L’archivio iniziale recupera file anteriori alla creazione della repo. Le date dei commit documentano l’importazione. Non includere credenziali, informazioni personali estranee o dati di altri progetti. Il diario è una sintesi ragionata dei materiali disponibili e delle discussioni sul progetto. Le trascrizioni integrali e alcuni log intermedi non erano disponibili.
