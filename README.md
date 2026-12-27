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
| 14–14B | Possiamo cambiare una sola relazione? | Le reti possono dare risposte corrette anche quando lo scambio di una componente interna fallisce. |

## Ultimo esperimento · 14B

[Monitor 14B](Engram-14B.html) · [Risultati](docs/14B.md) · [Piano](docs/14B-protocollo.md)

Passando da una a due dimensioni il successo netto sale dal 38,15% al 54,84%. La seconda direzione sfrutta la conoscenza dei sensori. Resta da capire quanta parte del beneficio dipenda da questo aiuto.

## Come esplorare le simulazioni

Scarica il file dal collegamento con **Download raw file** e aprilo in un browser con JavaScript. L’anteprima di GitHub mostra il sorgente. Ogni HTML funziona offline.

1. [Vivario 02](archivio/02.html) · Osserva cosa succede quando l’agente evita l’oggetto viola. Il [diario](docs/diario.md) riporta i parametri della prova.
2. [Monitor storico 07–14](Engram.html) · Scorri fino alla 13 e confronta le decisioni ai passi 513 e 520, dopo il cambio di mappa.
3. [Monitor 14B](Engram-14B.html) · Seleziona «Vicinanza» e confronta 1D e 2D. Il monitor esplora misure salvate. Per ripetere l’addestramento usa la [guida](docs/replica.md).

## Che cosa possiamo concludere

I numeri identificano esperimenti spesso indipendenti. La serie 14 modifica temporaneamente attivazioni. La 06 e la 09 studiano invece aggiornamenti dei pesi. Il trasferimento a un modello linguistico e l’apprendimento permanente integrato restano da verificare. La [revisione critica](docs/revisione.md) documenta anche i casi in cui un metodo semplice ottiene risultati simili o migliori.
