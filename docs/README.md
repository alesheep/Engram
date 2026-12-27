# Catalogo degli esperimenti

[Home](../README.md) · [Diario e origini](diario.md) · [Istruzioni di replica](replica.md) · [Indice dei dati](../dati/README.md)

## 01–06 · Dalla memoria al comportamento

I collegamenti numerati aprono le simulazioni storiche. Le misure provengono dai monitor e dalle esportazioni disponibili. Il [diario](diario.md) specifica quali calcoli sono stati ricontrollati. Le prove 03–06 sono resoconti storici.

| Simulazione | Che cosa varia | Risultato e limite |
|---|---|---|
| [01](../archivio/01.html) | Ripasso durante l’apprendimento di B | Su A, 37,48% con plasticità e 93,45% con ripasso. Il ripasso richiede più lavoro. |
| [02](../archivio/02.html) | Oggetto che cambia effetto al buio | L’evitamento nasconde gli errori. Le [esportazioni](../dati/02/) riguardano il solo seme 42. |
| [03](../archivio/03.html) | Curiosità e revisione | Le mancate rivisite scendono dall’82,5% a zero e aumentano i contatti dannosi. |
| [04](../archivio/04.html) | Scarsità e comunicazione | Nessun chiaro vantaggio per segnalazione o curiosità adattiva. |
| [05](../archivio/05.html) | Previsione delle stagioni | Le crisi medie passano da 1,536 a 1,121 con calendario fornito. |
| [06](../archivio/06.html) | Salvataggio, ripristino e ripasso | L’errore sul passato scende da 9,566 a 3,463. Quello sul nuovo sale. |

## 07–13 · Rappresentazioni, contesto e decisioni

Nel [laboratorio cumulativo](../Engram.html) le prove più recenti compaiono in alto. I collegamenti nella prima colonna portano ai resoconti o alla simulazione originale.

| Prova | Risultato da esaminare | Materiali |
|---|---|---|
| [07 · Segni](../archivio/07.html) | 75,12% contro 42,96% su combinazioni nuove. Alfabeto e posizioni predisposti. | [CSV](../dati/07.csv) |
| [08 · Stato continuo](08.md) | Errore 0,000796 a otto trasformazioni. Architettura predisposta. | [Codice](../src/prova.js) · [CSV](../dati/08.csv) |
| [09 · Riuso](09.md) | Con 64 esempi il lettore raggiunge l’88,74%. La scelta fra lettori richiede il contesto. | [Piano](09-protocollo.md) · [CSV](../dati/09-trasferimento.csv) |
| [10 · Contesto](10.md) | 93,17% nel ritorno ad A, vicino al 93,08% del filtro informato. | [Piano](10-protocollo.md) · [Verifica](10-verifica.md) · [CSV](../dati/10-verifica.csv) |
| [11A · Scrittura](11.md) | La politica prudente riduce le scritture del 33,82% rispetto alla 10. Il vantaggio sulla soglia tarata è incerto. | [Piano](11-protocollo.md) · [CSV](../dati/11-verifica.csv) |
| [11B · Prototipi](11.md) | Sui campioni di testo e audio la compressione tradizionale vince. | [Codice](../src/semi11.py) · [CSV](../dati/11-semi.csv) |
| [12 · Riuso dei calcoli](12.md) | 34,67× sulla revisione, 3,22× sul totale. Obiettivo complessivo di 10× mancato. | [Piano](12-protocollo.md) · [Estensione](12-estensione.md) · [CSV](../dati/12-decisioni.csv) |
| [13 · Dipendenze](13.md) | In ambiente stabile basta controllare il 21,50% delle vie. Il costo iniziale va ammortizzato. | [Piano](13-protocollo.md) · [Estensione](13-estensione.md) · [CSV](../dati/13-decisioni.csv) |

La [revisione dei riferimenti](revisione.md) confronta 10, 11A e 13 con alternative calibrate. Leggila prima di attribuire i vantaggi all’architettura.

## 14 · Trasferire una relazione

Chiamiamo «seme» la componente dello stato interno che proviamo a trasferire. Se il valore atteso cambia e tutte le altre risposte restano uguali contiamo un successo netto. Questo criterio non garantisce che le altre risposte fossero giuste.

| Resoconto | Esito | Materiali |
|---|---|---|
| [14 · Una direzione](14.md) | Con otto relazioni tre superano le soglie medie. Nessuna raggiunge l’85% netto. | [Piano](14-protocollo.md) · [Controlli](14-controllo.md) · [CSV](../dati/14.csv) |
| [14B · Più dimensioni](14B.md) | La seconda direzione migliora il netto di 16,69 punti. A 16 dimensioni crescono le interferenze. | [Piano](14B-protocollo.md) · [Monitor](../Engram-14B.html) · [CSV](../dati/14B.csv) |
| [14C · Scelta adattiva](14C.md) | Con ingressi stimati, scegliere le dimensioni per relazione migliora il netto di 5,84 punti rispetto a una scelta comune. | [Piano](14C-protocollo.md) · [Monitor](../Engram-14C.html) · [Test](../dati/14C.csv) · [Validazione](../dati/14C-validazione.csv) |
| [14D · Ingressi e astensione](14D.md) | Al 75% di copertura la selezione guadagna 8,06 punti di successo netto fra i tentativi rispetto al caso. | [Piano](14D-protocollo.md) · [Monitor](../Engram-14D.html) · [Ingressi](../dati/14D-ingressi.csv) · [Quote](../dati/14D.csv) |
| [14E · Composizione](14E.md) | 14 reti su 24 superano il 90% su otto valori dopo aver visto gruppi da tre e quattro. Con esempi espliciti da due, 24 su 24 in una prova separata. | [Piano](14E-protocollo.md) · [Estensione](14E-estensione.md) · [Monitor](../Engram-14E.html) · [CSV](../dati/14E.csv) |
| [14F · Scala e copie](14F.md) | A 256 valori le reti assistite raggiungono il 61,80%. Copie con ordine inverso divergono nel 10,32% dei casi. | [Piano](14F-protocollo.md) · [Monitor](../Engram-14F.html) · [Scala](../dati/14F-scala.csv) · [Copie](../dati/14F-copie.csv) |

## 15 · Consolidamento

[Resoconto](15.md) · [Piano](15-protocollo.md) · [Controllo esplorativo](15-controllo.md) · [Monitor](../Engram-15.html) · [Dati](../dati/15.csv). Il ripasso completo peggiora la prestazione. Su un secondo campione la scelta fra aggiornamenti di diversa intensità guadagna 8,44 punti rispetto alla base a 256 ingressi.
