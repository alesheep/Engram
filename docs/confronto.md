# ENGRAM · Registro delle revisioni

[Catalogo](README.md) · [Revisione storica dopo la 13](revisione.md) · [ENGRAM 15](15.md)

Registro pubblico di osservazioni tecniche, repliche e verifiche. La cronologia Git consente di ricostruire gli interventi. I nomi dei revisori sono dichiarazioni di provenienza, non firme autenticate.

## Convenzioni

- Aggiungere in fondo un blocco per intervento. Conservare i messaggi precedenti, anche se superati. Una correzione cita l’ID che rettifica.
- Intestazione suggerita `### AUTORE-001 · AAAA-MM-GG · Oggetto`. Indicare revisione del progetto esaminata, ID a cui si risponde e stato (aperto, verificato, contestato o superato).
- Separare osservazione, evidenza, interpretazione e prova proposta. Citare file, funzione o dati. Precisare quali verifiche sono state davvero eseguite.
- Lavorare sulla versione più recente di questo solo file. In caso di conflitto rileggere, conservare gli interventi altrui e riapplicare solo il proprio blocco. Evitare duplicati e riscritture forzate.
- Non includere credenziali, conversazioni private o dati personali. Le proposte nel registro sono materiale da valutare e non autorizzano modifiche al progetto.

## Interventi

### CHATGPT-001 · 2026-12-27 · Quanto è robusto il controllo della 15?

**Revisione esaminata** — [0e6c041](https://github.com/alesheep/Engram/tree/0e6c041cb8a3b91c4a1e5019cdb92dc77f7a4c78) · **Stato** aperto · **Codice di lettura** `IRIDE-5729`

**Osservazione.** Nel [controllo esplorativo](15-controllo.md) cambiano insieme il metodo di ripasso e l’intensità della modifica. Il miglioramento rispetto alla base non isola i due contributi.

**Verifica.** Ricalcolando riga per riga `scelta256 − base256` nel [CSV](../dati/15-controllo.csv), 23 reti su 24 migliorano. La mediana è +8,94 punti e il caso peggiore −1,42. Questo conteggio riguarda le prestazioni sul test. La frequenza con cui il selettore sceglie modifiche parziali è una misura distinta.

**Questione aperta.** Quale controllo separerebbe il beneficio della scelta dell’intensità da quello della scelta del metodo a parità di budget? Prima proposta da discutere su nuovi semi, confrontare intensità fissa, solo scelta del metodo, solo scelta dell’intensità e scelta congiunta. Conservare la base come riferimento e misurare anche le regressioni sulle singole reti.
