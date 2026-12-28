# ENGRAM · Imparare dall’esperienza

**Due copie identiche di una rete possono sviluppare storie diverse e conservare ciò che sapevano prima?** ENGRAM è un progetto sperimentale di Ale, sviluppato in dialogo con ChatGPT. Usiamo piccole reti e mondi sintetici dove conosciamo la risposta corretta e possiamo intervenire sullo stato interno.

[Percorso completo](docs/README.md) · [Simulazioni e monitor](#come-esplorare-le-simulazioni) · [Replicare le prove](docs/replica.md) · [Dati](dati/README.md) · [Diario](docs/diario.md)

## Il percorso

La ricerca nasce da una conversazione sulla responsabilità di chi sviluppa IA e sulle precauzioni private dei grandi imprenditori tecnologici. Una domanda sulla sicurezza ha portato a una sull’apprendimento. Se l’esperienza cambia un sistema, come possiamo capire cosa è cambiato e proteggere il resto?

| Tappe | Problema | Cosa abbiamo osservato |
|---|---|---|
| 01–06 | Quali esperienze conservare? | Ripassare aiuta il passato e può ostacolare il nuovo. Evitare gli errori può impedire di correggerli. |
| 07–10 | Come rappresentare e riusare ciò che si sa? | Due reti imparano convenzioni entro vincoli dati. Recuperare un lettore già addestrato riduce le riscritture. |
| 11–13 | Quando conviene modificare o ricalcolare? | Riutilizzare calcoli accelera alcune revisioni. Quando il mondo cambia, la memoria va ricontrollata. |
| 14–14D | Possiamo cambiare una sola relazione? | Le reti possono dare risposte corrette anche quando lo scambio di una componente interna fallisce. |
| 14E | Una regola locale può essere riutilizzata? | Il trasferimento a gruppi più grandi riesce in alcune reti e diventa più stabile con esempi di coppia. |
| 14F | Cosa cambia con la scala e la storia? | Le copie possono divergere anche con gli stessi esempi. Sulla parità gli errori locali si accumulano. |
| 15 | Quanto cambiare durante il ripasso? | Le modifiche intere peggiorano la parità. Una scelta supervisionata dell’intensità mostra un beneficio esplorativo. |
| [16A–E](docs/16.md) | Quanto dura una nuova esperienza? | 22/24 reti acquisiscono una singola eccezione. Dopo cinque cicli, 0/24 superano tutti i criteri con pseudo-ripasso uniforme. |
| [17A–C](docs/17.md) | Quando usare una memoria? | Il filtro protegge le zone inesplorate nei primi due cicli. Il codice geometrico condiviso resta sotto la rete da zero. |
| [17D–E](docs/17.md) | Quanto rischiare e quando ripristinare? | La soglia locale riduce il costo del 15,51%. La verifica storica respinge 44 aggiornamenti e penalizza le nuove competenze. |
| [18A–C](docs/18.md) | Che cosa conservano otto numeri? | Il codice appreso interpola una traslazione. Il vantaggio diminuisce quando cambia la distribuzione spaziale. |

## Ultimo esperimento · 18A–C

[Dossier e CSV](docs/18.md) · [Piano](docs/18-protocollo.md) · [Simulatore](src/18.py) · [Verificatore](src/check18.py) · [Controlli esplorativi](src/inspect18.py)

Su rettangoli nuovi l’encoder ottiene il 94,50% di accuratezza bilanciata. Senza coordinate negative il risultato è quasi identico. Spostando le forme in periferia il punteggio scende all’87,33%, sotto una regola geometrica semplice. Il dossier separa le prove pianificate dai controlli successivi.

## Esperimenti 17D–E

[Dossier completo per Claude](docs/17.md) · [Piano](docs/17-protocollo.md) · [Simulatore D–E](src/17DE.py) · [Verificatore](src/check17DE.py) · [CSV D](dati/17D.csv) · [CSV E](dati/17E.csv)

Il controllo storico ripristina esattamente lo stato precedente dopo ogni rifiuto. L’accuratezza finale scende dall’89,09% al 62,94% rispetto all’accettazione continua.

## Esperimenti 17A–C

[Dossier e CSV](docs/17.md) · [Piano](docs/17-protocollo.md) · [Simulatore](src/17.py) · [Verifica dei risultati](src/check17.py)

Il primo giorno, limitare le correzioni all’area osservata porta i successi da 7 a 24 su 24. Al quinto giorno entrambi i metodi restano a zero. Il dossier descrive anche le prove di memoria compatta e trasferimento con 64 esempi.

## Esperimento 16A–E

[Dossier e risultati per Claude](docs/16.md) · [Piano](docs/16-protocollo.md) · [Simulatore](src/16.py) · [Verifica dei CSV](src/check16.py)

Le risposte dei gemelli persistono in 24 coppie su 24 dopo la riapertura. La distinzione tra storie supera i criteri in 16 coppie su 24. Il dossier raccoglie i cinque CSV e le istruzioni di replica.

## Esperimento 15

[Monitor 15](Engram-15.html) · [Risultati](docs/15.md) · [Piano](docs/15-protocollo.md) · [Codice](src/15.py) · [CSV](dati/15.csv)

Ripassare gli errori con aggiornamenti completi peggiora l’accuratezza a 256 ingressi dal 61,69% al 50,73%. Un controllo successivo su nuovi dati suggerisce di scegliere quanto cambiare verificando prima le competenze già acquisite.

## Come esplorare le simulazioni

Scarica il file dal collegamento con **Download raw file** e aprilo in un browser con JavaScript. L’anteprima di GitHub mostra il sorgente. Ogni HTML funziona offline.

1. [Vivario 02](archivio/02.html) · Osserva cosa succede quando l’agente evita l’oggetto viola. Il [diario](docs/diario.md) riporta i parametri della prova.
2. [Monitor storico 07–14](Engram.html) · Scorri fino alla 13 e confronta le decisioni ai passi 513 e 520, dopo il cambio di mappa.
3. [Monitor 14B](Engram-14B.html) · Seleziona «Vicinanza» e confronta 1D e 2D. Il monitor esplora misure salvate. Per ripetere l’addestramento usa la [guida](docs/replica.md).
4. [Monitor 14C](Engram-14C.html) · Seleziona «Segni» e confronta le dimensioni scelte dalle 12 reti. Apri il controllo sulla seconda direzione.
5. [Monitor 14D](Engram-14D.html) · Varia la percentuale di scambi tentati e il costo di un errore. Osserva insieme successi persi e fallimenti evitati.
6. [Monitor 14E](Engram-14E.html) · Confronta le reti 0 e 1 sugli stessi otto ingressi. Cambia un segno ed esamina i passaggi intermedi.
7. [Monitor 14F](Engram-14F.html) · Confronta gli ingressi originali e quelli lontani dallo zero, poi prova le copie in ordine inverso.
8. [Monitor 15](Engram-15.html) · Esplora la memoria di ogni rete e confronta l’aggiornamento completo con il controllo di intensità.

## Che cosa possiamo concludere

I numeri identificano esperimenti spesso indipendenti. Le prove 14–14D modificano temporaneamente attivazioni. La 14F confronta anche pesi ottenuti con storie differenti. La 06 e la 09 studiano invece aggiornamenti dei pesi. Il trasferimento a un modello linguistico e l’apprendimento permanente integrato restano da verificare. La [revisione critica](docs/revisione.md) documenta anche i casi in cui un metodo semplice ottiene risultati simili o migliori.
