# ENGRAM · Dall’esperienza alla memoria plastica

**Domanda guida** — Come può una piccola rete formarsi una rappresentazione utile del mondo, conservarla, correggerla e usarla per simulare conseguenze prima di agire? Quanto della struttura possiamo lasciare all’apprendimento?

Progetto sperimentale di Ale, sviluppato in dialogo con ChatGPT. La direzione a lungo termine è un organismo digitale con storia individuale persistente, capace di imparare selettivamente, prevedere e comunicare. Misuriamo ogni capacità separatamente prima di riunirle.

## Ultima prova · 14B

[Engram-14B.html](Engram-14B.html) è il monitor autonomo dedicato alla dimensionalità dei semi. Scarica il file e aprilo nel browser con JavaScript. [Risultati e replica](docs/14B.md). Il monitor storico resta separato.

## Riprendere il lavoro in cinque minuti

1. Scarica [Engram.html](Engram.html) con il pulsante Download raw file e aprilo in un browser con JavaScript. Funziona offline. Su Android usa un browser che esegua HTML locale. L’anteprima del codice su GitHub non esegue il laboratorio.
2. Nella 13, al passo 520, confronta «Memoria invariata» e «Controllo ogni 8 passi». Al passo 513 cambia la mappa. Confronta la memoria corretta e quella mescolata anche nel compito nuovo.
3. Leggi il [diario](docs/diario.md), il [piano 13](docs/13-protocollo.md), la [prova di ripasso](docs/13-estensione.md) e i [risultati 13](docs/13.md). Scorrendo trovi anche i laboratori precedenti.
4. Nella 14 confronta 2 e 8 relazioni, poi seleziona «Ognuna da sola». Vedi [piano](docs/14-protocollo.md), [controlli](docs/14-controllo.md) e [risultati](docs/14.md).

## Stato della ricerca

La 14 verifica se una singola direzione interna permette di trasferire una relazione. A otto relazioni tre superano le soglie medie, nessuna le supera in tutte le reti. Il monitor riporta separatamente la riuscita e la conservazione delle altre risposte. [Dati](dati/14.csv) · [Controlli](dati/14-controllo.csv) · [Codice](src/14.py)

La 13 apprende quali vie dipendono da ciascun segmento. In 32 mondi stabili la memoria completa riproduce le decisioni del ricalcolo controllando il 21,50% delle vie. Quando cambiano i collegamenti occorre rivedere le associazioni. Il ripasso permanente costa più del ricalcolo. Una nuova prova mostra il compromesso tra aggiornare la memoria e preservare la mappa originaria.

La 12 trova un vantaggio nel riuso di risultati locali. Sulle mappe più ampie la memoria discreta accelera la revisione di 34,67× e l’intera coppia di scelte di 3,22× rispetto alla sequenza esplicita. Il criterio di 10× su entrambe le decisioni non è raggiunto. Un margine appreso consente a un lettore di confrontare due alternative nuove anche con soli 8 bit.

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
| [Decisioni 12](dati/12-decisioni.csv) e [verifica](dati/12-verifica.csv) | [Trasferimento](dati/12-trasferimento.csv), [riposo](dati/12-riposo.csv), [router](dati/12-router.csv) |
| [Decisioni 13](dati/13-decisioni.csv) e [ripasso](dati/13-ripasso.csv) | [Memoria](dati/13-memoria.json), [legami](dati/13-legami.csv), [trasferimento](dati/13-trasferimento.csv) |
| [Sorgenti](src/) | Modello, esperimento, controlli, statistica e interfaccia |

## Riproduzione sul Mac

Dalla radice del clone, con Node.js 24 e Python 3 e NumPy per la 11B e la 14 (verificato con NumPy 2.3.5), esegui i comandi seguenti. La prova riscrive i CSV delle versioni 08–14 e i pesi di esempio. La compilazione incorpora i CSV nel monitor. Per un confronto pulito usa un clone senza modifiche.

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
node src/prova12.js
node src/verifica12.js
node src/verifica12.js --replica
node src/trasferimento12.js
node src/router12.js
python3 src/stats12.py
python3 src/analisi12.py
python3 src/analisi12.py dati/12-replica.csv
node src/prova13.js
node src/prova13.js --ripasso
node src/trasferimento13.js
python3 src/stats13.py
python3 src/stats13.py --ripasso
python3 src/stats13.py --trasferimento
python3 src/14.py
python3 src/14.py --extra
python3 src/build.py
git diff --stat
```

I tempi delle versioni 12 e 13 e il monitor che incorpora quelli della 12 variano fra esecuzioni. Per la 08 la statistica stampa per ogni metrica la media, due errori standard, la mediana e il massimo. Una diversa implementazione delle funzioni trigonometriche può produrre minime differenze numeriche che si propagano nell’ottimizzazione. Confronta anche i risultati aggregati.

## Regola di continuità

Conserva i dati originali. Tieni i nuovi monitor tematici separati dal monitor storico. Aggiorna il diario e questa pagina a ogni ciclo. Usa Git per le revisioni. L’archivio iniziale recupera file anteriori alla creazione della repo. Le date dei commit documentano l’importazione. Non includere credenziali, informazioni personali estranee o dati di altri progetti. Il diario è una sintesi ragionata dei materiali disponibili e delle discussioni sul progetto. Le trascrizioni integrali e alcuni log intermedi non erano disponibili.

## Controlli esterni e confronti aggiuntivi

La [revisione dopo la 13](docs/revisione.md) riporta i nuovi riferimenti per 10, 11A e 13, gli intervalli e le ipotesi da discutere prima del passaggio a un modello linguistico.
