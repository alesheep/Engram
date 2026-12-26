# Revisione dopo ENGRAM 13 · 26 dicembre 2026

Il documento inviato da Ale con la revisione di Claude suggerisce tre riferimenti più forti. Li abbiamo implementati nel progetto. Sono controlli a posteriori sugli stessi semi, con una procedura indipendente. Non disponiamo degli script originali di Claude. Gli intervalli al 95% sono appaiati per seme e indicativi. Non includono una nuova ricerca degli iperparametri né una correzione per confronti multipli.

## Cosa cambia nella lettura dei risultati

| Prova | Riferimento aggiunto | Esito |
|---|---|---|
| 10 | Filtro bayesiano a due stati | 93,08% contro 93,17% per accumulo. Differenza accumulo meno filtro +0,085 punti, IC da −0,046 a +0,215. Nessun vantaggio chiaro. |
| 11A | Soglia tarata sul solo insieme di validazione | Punteggio 85,03. Primo regolatore 85,49, differenza +0,46, IC da +0,02 a +0,89. Prudente 85,23, differenza +0,20, IC da −0,09 a +0,49. |
| 13 | Minimi quadrati non negativi, NNLS, su 256 osservazioni | 363,66 legami veri contro 361,84 online. Falsi positivi 0,22 contro 16,50. Differenza sui veri +1,81 legami, IC da +1,04 a +2,59. |

**10.** Stesso generatore e stessi lettori del test ABA sui semi 5001–5064. La probabilità iniziale di A è uno, quella di transizione a ogni passo è 1/176, il rumore nominale è 5%. Si aggiorna dopo la scelta usando la risposta deducibile dal riscontro. Il filtro tratta il lettore corretto come infallibile salvo rumore e approssima la durata dei blocchi. È un riferimento informato, non l’ottimo bayesiano del simulatore. Una differenza non significativa non è una dimostrazione di equivalenza.

**11A.** La soglia è scelta fra 48 conteggi di errori comuni su finestra fissa di 48 nei semi di validazione 6101–6116. Si seleziona 14 e si misura solo dopo sullo scenario misto 8001–8064. Il punteggio include il costo delle scritture. Il riferimento 85,19 della revisione esterna non è stato riprodotto esattamente. Potrebbe usare altre finestre o altri criteri. Non abbiamo pareggiato il costo totale della ricerca evolutiva e della taratura.

**13.** Per ciascun seme 15001–15032 ricostruiamo le stesse perturbazioni e le variazioni di costo che il simulatore additivo produce. Si stima ciascuna colonna della matrice dai soli cambi osservati, poi soglia a 0,5. Il riferimento NNLS ha accesso all’intero lotto. Il nostro aggiornamento online non conserva la matrice delle osservazioni. Serve un confronto a memoria e tempo equivalenti prima di decidere quale convenga usare.

Il pareggio di circa 2.609 passi corrisponde a 65.536 totali iniziali divisi per circa 25,12 ispezioni evitate a ogni passo. È una stima in unità di lavoro equiparate, non una durata misurata. La prova principale dura 1.024 passi. Il filtro della seconda prova ha scartato zero episodi. Il suo limite è una condizione necessaria del modello additivo. Abbassarlo lo trasforma in un rilevatore statistico da calibrare, con falsi allarmi da misurare.

## Replica dalla radice della repo

Node.js 24, Python 3 con NumPy e SciPy (verificato con SciPy 1.17.0). I programmi scrivono solo i dati della revisione. Il confronto usa i CSV di verifica 10 e 11 preesistenti.

```sh
node src/revisione/bayes.js
node src/revisione/soglia.js
python3 src/revisione/nnls.py
python3 src/revisione/intervalli.py
```

## Ipotesi di sviluppo da discutere

Il primo obiettivo è preservare il comportamento utile mentre si acquisiscono competenze. Congelare i pesi rende recuperabile la base, ma non garantisce la bontà del sistema con il selettore acceso. I precedenti [CaLLM](https://arxiv.org/abs/2610.36994), [Arrow](https://arxiv.org/abs/2405.11157) e [LoRAHub](https://arxiv.org/abs/2307.13269) motivano riferimenti espliciti. L'originalità del progetto rimane aperta.

Una prima prova potrebbe distinguere richieste singole, composte, generiche e prive del contesto necessario. Per esempio due profili di consegna audio usano lo stesso vocabolario ma richiedono formati di nome differenti. Preparare coppie di richieste identiche salvo un campo determinante del progetto. Nascondere poi quel campo e premiare la richiesta di chiarimento. Un terzo compito indipendente può essere la verifica dei metadati. Generare risultati verificabili automaticamente e separare per progetto e famiglia di formulazione. Nessuna etichetta privata del compito in ingresso. Confrontare base, esempi recuperati nel prompt, LoRA unico sequenziale, specialisti scelti a mano e selettore automatico. Valutare il risultato finale, anche con due competenze, e il costo totale su un orizzonte di utilizzo dichiarato. Soglie proposte, da confermare prima delle prove: 95% di correttezza del selettore per classe, calo massimo di due punti su ogni compito rispetto allo specialista corretto e sui generici rispetto alla base. Confrontare anche il modello base con selettore spento, dopo aver disattivato tutti gli adattatori. Un primo fallimento della selezione manuale contro il prompt a costo comparabile è motivo per fermarsi prima di costruire il selettore.

Per i semi, tenere separata l’ipotesi causale. Si vedano [Function Vectors](https://arxiv.org/abs/2310.15213), [Distributed Alignment Search](https://arxiv.org/abs/2303.02536) e [Coconut](https://arxiv.org/abs/2412.06769). Un candidato è un sottospazio che conserva la relazione con parole diverse e cambia selettivamente la decisione se trasferito. Selezionare strato e dimensione solo su validazione. Controllare scambi casuali di pari norma, cambio di variabili irrilevanti e composizioni mai viste. La possibilità di leggere una variabile non basta a dimostrare che il modello la usi.

Queste sono proposte. Non abbiamo addestrato LoRA o eseguito prove sul Mac in questa revisione.
