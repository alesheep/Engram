# Riprodurre le prove

[Home](../README.md) · [Catalogo](README.md) · [Dati e formati](../dati/README.md)

Lavora in una copia del repository. I comandi riscrivono i file dei risultati. Per consultare i monitor basta scaricare solo il relativo HTML. Per le versioni 01–07 segui il [diario](diario.md) e usa i controlli incorporati negli HTML. Le tabelle storiche possono restare fisse durante le simulazioni.

## Preparare Python su macOS o Linux

Dalla radice del progetto, usa Python 3.11 o successivo compatibile con NumPy 2.3.5. Le prove JavaScript richiedono anche Node.js 24.

```sh
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install numpy==2.3.5
```

## Solo 14F

```sh
python3 src/check14E.py
python3 src/14F.py
python3 src/check14F.py
python3 src/build14F.py
```

Servono i CSV e i pesi della 14E già inclusi. Il primo comando verifica i gradienti condivisi. Il secondo esegue scala, dosi, copie e OR. Il terzo esegue la diagnosi esplorativa a 256 ingressi. L’ultimo ricrea il monitor dai dati salvati. Attesi 61,80% nella scala assistita a 256 e 10,32% di disaccordo medio fra ordini opposti. La ricostruzione delle celle assistite verifica i valori della 14E. Una libreria numerica diversa può cambiare l’ottimizzazione. [Resoconto](14F.md).

## Solo 14E

```sh
python3 src/check14E.py
python3 src/14E.py
python3 src/extra14E.py
python3 src/export14E.py
python3 src/build14E.py
```

Il primo comando verifica i gradienti. Il secondo esegue il confronto principale, il terzo esegue il controllo sull’ordine e il quarto ricostruisce le 24 celle del monitor confrontandone le accuratezze a otto con quelle del CSV. L’ultimo comando da solo rigenera Engram-14E.html dai dati salvati. La dicitura pass False indica che il criterio scientifico non è stato raggiunto. Attesi 14 casi sopra soglia e media 74,35%. [Resoconto](14E.md).

## Solo 14D

```sh
python3 src/14D.py
python3 src/build14D.py
python3 src/check14D.py
```

Il primo comando ricostruisce le 12 reti e scrive i due CSV. Il secondo può essere eseguito da solo sui dati salvati per rigenerare Engram-14D.html. Attesi 288 record per gli ingressi e 384 per le quote di astensione. Al 75% il vantaggio atteso sul riferimento casuale è circa 8,06 punti. Il terzo comando prova separatamente il rilevatore con ingressi permutati, somma e parità a tre variabili. [Risultati e limiti](14D.md).

## Solo 14C

```sh
python3 src/14C.py
python3 src/build14C.py
```

Il primo comando ricostruisce le 12 reti con il codice condiviso di src/14.py. Il secondo può essere eseguito da solo sui CSV già presenti. Controlla la scelta dei ranghi, stampa i confronti e crea Engram-14C.html. Attesi 960 record di validazione e 768 di test, con un vantaggio medio adattivo di circa 5,84 punti. [Metodo e limiti](14C.md).

## Solo 14B

```sh
python3 src/14B.py
python3 src/build14B.py
```

Il secondo comando da solo aggiorna il monitor dai dati salvati. Verifica 96 accuratezze di riferimento, poi controlla che la media netta a 2D sia circa 54,84%. Le ultime cifre possono dipendere dalla libreria numerica.

## Ricostruzione storica 08–14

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

## Solo 15

Dalla radice del progetto con i dati della 14E già presenti, eseguire in ordine i comandi seguenti.

```sh
python3 src/15.py
python3 src/check15.py
python3 src/build15.py
```

L’ultimo comando basta per rigenerare il monitor dai CSV. L’esito primary False indica che l’ipotesi iniziale non è confermata. [Risultati](15.md).
