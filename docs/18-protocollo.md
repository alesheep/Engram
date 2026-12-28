# ENGRAM 18A–C · Piano del 28 dicembre 2026

Tre prove sullo stesso encoder. Nessuna modifica delle soglie dopo la lettura dei risultati. Nessun uso dei semi 4000–4999 riservati alla revisione. Il confronto riguarda la classificazione binaria di punti, come in 17C. Il modulo non riceve centro, dimensioni, confini o nome della forma.

## Modello comune

Codice di 8 valori continui. Media di caratteristiche neurali dei positivi, aggregazione per massimo delle caratteristiche dei negativi condizionate dai positivi, proiezione appresa e decodifica da codice più coordinate. Addestramento con retropropagazione dai soli errori sulle sonde. Aggregazioni e separazione per classe scelte dal progettista. Niente rettangolo calcolato a mano nell'encoder. Confronto a parità di architettura con coordinate dei negativi azzerate, lasciando invariati maschera e numero di esempi. Stesse inizializzazioni, esempi e aggiornamenti. Tre coppie di reti (semi 5000–5002), ciascuna con 4.000 lotti di 16 rettangoli generati online. Per rettangolo 64 esempi uniformi, 32 sonde interne e 32 esterne. Adam. Nessun adattamento delle reti condivise al test.

## 18A · Riuso su compiti nuovi

100 compiti, semi 5100–5199, generatore di 17C, 64 esempi e 10.000 test per forma. Primaria accuratezza bilanciata sui rettangoli, media delle tre reti per compito. Richiesti almeno 5 punti medi oltre il migliore in media tra 1, 3, 5, 21 vicini e oltre la rete locale grezza di 17C addestrata da zero, con limite inferiore degli IC t appaiati al 95% sopra zero per entrambi. Riportare anche il decodificatore geometrico originale di 17C, etichette mescolate e trasferimento alle ellissi a pari area. I budget di preaddestramento sono diversi.

## 18B · Informazione negativa

Stessi test appaiati. Confronto principale fra rete completa e rete riaddestrata senza coordinate negative. Richiesti +2 punti medi sui rettangoli e limite inferiore IC 95% >0. Diagnostica con posizioni negative sostituite da punti uniformi, stessi positivi. Verifica anche a numero fissato di positivi (2, 5, 10), mantenendo forme e test, estrazione uniforme condizionata alla classe. Nessuna selezione dei casi riusciti.

## 18C · Continuità e trasferimento

100 coppie nuove, semi 5200–5299. Rettangoli di identica dimensione per coppia, centri separati lungo x di 0,60 e ordinata comune. Stessi 64 ingressi, etichette specifiche, 10.000 test comuni. Inserire alternativamente solo i due codici nello stesso lettore congelato e misurare la percentuale di punti discordanti con entrambe le risposte corrette. Interpolare i codici a 0,25, 0,50 e 0,75. Bersaglio esterno = rettangolo traslato della stessa frazione. Riferimento codice dell'estremo più vicino, a metà media dei punteggi degli estremi. Richiesti almeno 75% di doppi successi medi e vantaggio medio di interpolazione ≥5 punti bilanciati, con limite inferiore IC 95% >0. Controlli con permutazione dell'ordine degli esempi e interpolazione delle probabilità in uscita. Riportare separatamente il vantaggio rispetto a quest'ultima. Il lettore riceve tutto lo stato del compito dal codice: lo scambio da solo non prova un concetto composizionale.

Unità statistica = compito o coppia, IC descrittivi condizionati ai tre modelli, senza correzione per confronti multipli. Riportare tutti gli esiti, i costi e i limiti.
