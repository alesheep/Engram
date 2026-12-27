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

## Ultimo esperimento · 14F

[Monitor e copie interattive](Engram-14F.html) · [Risultati](docs/14F.md) · [Piano](docs/14F-protocollo.md) · [Codice](src/14F.py) · [Dati](dati/README.md)

La stessa cella di 49 pesi passa dal 97,66% su otto valori al 61,80% su 256 nella serie assistita. Due copie con identici pesi iniziali ed esempi in ordine inverso danno risposte diverse nel 10,32% dei casi. Nel monitor puoi confrontarle direttamente.

## Come esplorare le simulazioni

Scarica il file dal collegamento con **Download raw file** e aprilo in un browser con JavaScript. L’anteprima di GitHub mostra il sorgente. Ogni HTML funziona offline.

1. [Vivario 02](archivio/02.html) · Osserva cosa succede quando l’agente evita l’oggetto viola. Il [diario](docs/diario.md) riporta i parametri della prova.
2. [Monitor storico 07–14](Engram.html) · Scorri fino alla 13 e confronta le decisioni ai passi 513 e 520, dopo il cambio di mappa.
3. [Monitor 14B](Engram-14B.html) · Seleziona «Vicinanza» e confronta 1D e 2D. Il monitor esplora misure salvate. Per ripetere l’addestramento usa la [guida](docs/replica.md).
4. [Monitor 14C](Engram-14C.html) · Seleziona «Segni» e confronta le dimensioni scelte dalle 12 reti. Apri il controllo sulla seconda direzione.
5. [Monitor 14D](Engram-14D.html) · Varia la percentuale di scambi tentati e il costo di un errore. Osserva insieme successi persi e fallimenti evitati.
6. [Monitor 14E](Engram-14E.html) · Confronta le reti 0 e 1 sugli stessi otto ingressi. Cambia un segno ed esamina i passaggi intermedi.
7. [Monitor 14F](Engram-14F.html) · Confronta gli ingressi originali e quelli lontani dallo zero, poi prova le copie in ordine inverso.

## Che cosa possiamo concludere

I numeri identificano esperimenti spesso indipendenti. Le prove 14–14D modificano temporaneamente attivazioni. La 14F confronta anche pesi ottenuti con storie differenti. La 06 e la 09 studiano invece aggiornamenti dei pesi. Il trasferimento a un modello linguistico e l’apprendimento permanente integrato restano da verificare. La [revisione critica](docs/revisione.md) documenta anche i casi in cui un metodo semplice ottiene risultati simili o migliori.
