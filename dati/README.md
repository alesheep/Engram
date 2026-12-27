# Dati sperimentali

[Home](../README.md) · [Catalogo](../docs/README.md) · [Replica](../docs/replica.md)

I CSV contengono misure a livelli di aggregazione diversi. I JSON conservano parametri, esempi o riepiloghi. Per identificare le repliche indipendenti consulta il protocollo di ogni prova. I file di revisione hanno un [resoconto separato](../docs/revisione.md).

| Materiale | Contenuto |
|---|---|
| [Archivio](../archivio/) | Sette HTML originali recuperati, rinominati per numero. Ogni versione si può aprire separatamente. |
| [Dati 02](./02/) | Quattro esportazioni originali del vivario, seme 42 |
| [Dati 07](./07.csv) | 1.500 righe esportate dal monitor storico, cinque varianti |
| [Dati 08](./08.csv) | 64 reti × quattro lunghezze, una riga di metriche per rete e lunghezza |
| [Trasferimento 09](./09-trasferimento.csv) | 960 righe, cinque fonti e tre quantità di esempi |
| [Plasticità 09](./09-plasticita.csv) | 448 righe, sette strategie, incluse le verifiche di controllo |
| [Pesi 09](./esempio09.json) | Esempio del seme 4001 prima e dopo l’adattamento congiunto |
| [Dati 10](./10.csv) e [verifica](./10-verifica.csv) | Recupero, adattamento, rumore, aperture e aggiornamenti |
| [Regolatori 11A](./11-verifica.csv) e [semi 11B](./11-semi.csv) | [Prototipi e pacchetti](./semi11/) per le prove di decodifica |
| [Decisioni 12](./12-decisioni.csv) e [verifica](./12-verifica.csv) | [Trasferimento](./12-trasferimento.csv), [riposo](./12-riposo.csv), [router](./12-router.csv) |
| [Decisioni 13](./13-decisioni.csv) e [ripasso](./13-ripasso.csv) | [Memoria](./13-memoria.json), [legami](./13-legami.csv), [trasferimento](./13-trasferimento.csv) |
| [Sorgenti](../src/) | Modello, esperimento, controlli, statistica e interfaccia |
| [14](14.csv) e [controlli](14-controllo.csv) | Una riga per rete e relazione in ciascuna condizione. Collaterali per singola risposta. |
| [14B](14B.csv) | 12 reti × 8 relazioni × 5 ranghi. Altre indica la percentuale di prove con almeno una risposta estranea cambiata. |

Nella serie 14 il successo netto richiede la risposta bersaglio desiderata e la conservazione di tutte le altre risposte, anche quando erano errate. Un valore di 54,84 significa 54,84%. Il campo seed identifica l’inizializzazione pseudocasuale. Il «seme» concettuale è invece la parte di rappresentazione che proviamo a scambiare.

## 14C · Scelta delle dimensioni

- [Validazione](14C-validazione.csv) · 960 righe, una per rete, relazione, mappa e rango. Il punteggio serve a scegliere le dimensioni prima del test.
- [Test](14C.csv) · 768 righe, una per rete, relazione e metodo. x e y sono indici stimati da 0 a 15, riportati anche per i controlli con mappa nota. Il metodo casuale aggrega quattro estrazioni. [Definizioni e controlli](../docs/14C.md).

## 14D · Ingressi e astensione

- [Ingressi](14D-ingressi.csv) · Una riga per rete, relazione e metodo. Indici a partire da zero separati da spazi. Esatto vale 1 se l’insieme coincide con quello vero. Successi e interferenze sono conteggi su 2.048 prove. n_null conta gli ingressi scelti con etichette mescolate dal solo metodo supervisionato.
- [Quote](14D.csv) · Una riga per rete, relazione e copertura percentuale. Tutti gli esiti sono conteggi su 2.048 richieste. Persi ed evitati sono successi e fallimenti fra gli scarti. I due punteggi di Brier si riferiscono all’intero lotto e si ripetono per quota. [Resoconto](../docs/14D.md).
