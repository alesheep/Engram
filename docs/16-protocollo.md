# ENGRAM 16 · Piano prima delle esecuzioni · 28 dicembre 2026

Riferimento CHATGPT-010, e3e2dd6. A conferma il pilota. B–E sono prove nuove con criteri prospettici. Ogni blocco ha 24 semi. Unità statistica = storia o coppia. Nessuna sostituzione di reti. Soglia descrittiva di fattibilità 18/24, nessuna pretesa di significatività congiunta. Percentuali su punti nuovi uniformi. Base di 49 pesi congelata salvo controllo esplicito, parità binaria invertita nella regione. Il modulo impara il disaccordo dalla risposta osservata. Due strati tanh da 16, 337 coefficienti, 3000 lotti da 128 come in CHATGPT-010. Danno lordo = risposte giuste della base diventate errate divise per tutti i punti della zona. Riportare anche correzioni e perdita netta. Valutazione separata dal metodo.

## A · Semi 200–223

Quadrato come in CHATGPT-010. 8192 esempi uniformi, test 100000 uniformi, bordo a distanza in norma massimo entro 0,04. Primaria modulo con accuratezza interna ≥90%, danno esterno ≤0,5% e danno nel nullo ≤0,5% sullo stesso seme. Nullo con stesse coordinate ed etichette originali. Confronti base, 21 vicini sui disaccordi e sulle risposte, aggiornamento diretto dei 49 pesi, rete da zero, etichette mescolate, cancello geometrico noto che inverte la base. Nullo per i metodi appresi ordinari.

## B · Semi 248–271

Gemelli con stessi dati di ingresso, inizializzazione e ordine di A come ricetta, due quadrati indipendenti. Rigenerare solo il secondo finché ciascuna differenza occupa almeno 1% su 100000 punti di progetto. Test indipendente 200000 punti. Richiedere ≥90% nelle quattro celle discordanti, danno esterno ≤0,5% per ciascuno, persistenza dopo riapertura in altro processo dei soli moduli float32 con base identica, scambio e rimozione esatti. Confronto con etichette mescolate. Contare separatamente il successo sulle quattro celle.

## C · Semi 224–247

Cinque settori verticali uguali visitati da sinistra a destra, ogni giorno un rettangolo interno con semilati 0,12 e 0,32 e centro casuale (scarto orizzontale ±0,06 dal centro del settore, ordinata ±0,55). Il campionamento del settore è indipendente dai bordi nascosti. 2048 osservazioni al giorno. Dopo ogni notte trasferire solo pesi float32 al ciclo seguente per il metodo primario. Test su 100000 punti fissi, tutte le regioni viste e il resto dello spazio inclusi settori futuri. Successo finale ≥90% in ciascuna delle cinque e danno fuori ≤0,5%, nessun episodio conservato.

Primaria pseudo-ripasso uniforme con 2048 punti generati nei settori passati e marcati dal modulo precedente. Confronti senza ripasso, pseudo-ripasso bilanciato per risposta del modulo da 16384 candidati, ripasso vero su 2048 vecchi esempi da archivio completo, modulo indipendente per settore con instradamento noto, etichette mescolate e 165 vicini memorizzati (21 voti, budget teorico float32 con bit impacchettati). I controlli possono usare più memoria. Contare il budget temporaneo separatamente.

## D · Semi 272–295

Stesso mondo e pseudo-ripasso uniforme di C. Da 8192 osservazioni per settore selezionare 2048. Primaria fino a 512 disaccordi, altrettanti accordi casuali, 512 fra i restanti più vicini alla soglia del modulo precedente (casuali il primo giorno), completare a caso. Riferimento casuale, controllo senza preferenza per l’incertezza. Ogni selezione usa gli stessi candidati. Vantaggio richiesto sulla media delle cinque accuratezze finali con limite inferiore IC t appaiato 95% >0 e almeno 18/24 successi completi. Budget di 2048 dopo selezione, candidati temporanei dichiarati.

## E · Semi 296–319

Diagnosi esplorativa della capacità su una o tre eccezioni (12 semi ciascuna, settori di C). Confronto modulo piccolo di larghezza 4 e standard di 16, tre inizializzazioni ciascuno. 8192 esempi uniformi, validazione 20000, test 100000. Il selettore vede solo disaccordi, richiede richiamo ≥90% e falsi positivi ≤0,5% fra gli accordi. Prima copia valida piccola, altrimenti prima valida grande, altrimenti astensione. L’aumento è giustificato al banco se nessuna piccola e almeno una grande superano sul test le soglie per ciascuna regione e danno esterno. Richiesti ≥18/24 diagnosi corrette su tre stati (piccolo sufficiente, espansione, indeterminato) e almeno 6 espansioni giustificate rilevate. Confronto con diagnosi costante. Nessuna inferenza di saturazione intrinseca.

Pubblicare codice, risultati per seme e limiti anche in caso di insuccesso.
