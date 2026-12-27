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

## 14E · Composizione e trasferimento

- [Prova principale](14E.csv) · 24 inizializzazioni. tree e flat indicano addestramento diretto con albero o rete piatta. mix indica la cella addestrata alternando gruppi da tre e quattro. initial8 è il controllo iniziale. split8 e chain8 cambiano l’albero. patch e flip_correct misurano il trapianto su tutti i casi e sugli inizialmente corretti. same_change conta i cambi con parità identica. Le colonne and_ riportano l’accuratezza bilanciata sulla nuova domanda. Valori in percentuale.
- [Ordine](14E-ordine.csv) · Quattro condizioni per ciascuna delle 24 nuove inizializzazioni. coppie vale 1 se sono inclusi esempi da due.
- [Pesi](14E-pesi.json) · Per ogni cella mista in ordine di inizializzazione, matrice 2 × 12, bias nascosto, vettore di uscita e bias finale. [Metodo](../docs/14E.md).

## 14F · Scala ed esperienze formative

- [Scala](14F-scala.csv) · 48 reti × 6 lunghezze. Margine riporta l’accuratezza con modulo minimo 0,10.
- [Dosi](14F-dosi.csv) · 24 famiglie × 8 storie. Batch numerico indica i gruppi da 128 coppie. reverse e repeat sono i controlli a 40 batch.
- [Copie](14F-copie.csv) · Disaccordo percentuale, differenza in punti e distanza euclidea dei parametri. [Pesi](14F-copie.json) in ordine di famiglia 48–71, prima ordine iniziale, poi inverso. Formato delle celle come nella 14E.
- [OR](14F-or.csv) · singolo vale 1 quando le sequenze positive hanno un solo positivo. Sensibilità e specificità in percentuale.
- [Diagnosi](14F-diagnosi.csv) · Controllo esplorativo a 256, con stima indipendente dell’errore di coppia. [Metodo](../docs/14F.md).

## 15 · Ripasso e persistenza

[Prova principale](15.csv) · [Controllo](15-controllo.csv) · [Pesi](15-pesi.json). n2–n256 e margine sono accuratezze percentuali. Vicini ed errori sono conteggi nell’archivio. Persi e recuperati sono conteggi su 2.048 sequenze da otto. Nel JSON la rete adattata si ricostruisce sommando alla base la differenza del metodo scelta con il fattore di intensità. [Metodo](../docs/15.md).
