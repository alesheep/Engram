# ENGRAM 11 · Piano delle due prove

## A · Imparare quando aggiornare

Usare i mondi e i lettori della 10. Cercare per selezione evolutiva i pesi di un piccolo regolatore della scrittura del terzo lettore, premiando decisioni corrette e penalizzando gli aggiornamenti. Il selettore di memoria rimane quello della 10. Nessun contesto o tasso di rumore in ingresso. Proteggere A e B. Separare i semi per ricerca (6001–6024), selezione (6101–6116) e verifica (7001–7064). Congelare il regolatore prima della verifica.

Confronto appaiato con regola 10, terzo lettore sempre aggiornato e solo recupero. Alternare indipendentemente qualità del riscontro e mondo. Valutare anche mondi noti con disturbi e cambi rapidi. Misurare accuratezza, aggiornamenti totali e nei mondi noti, false aperture, prestazione in C. Criterio principale sulla sequenza mista a durata normale: migliorare rispetto alla 10 il punteggio accuratezza in punti percentuali meno 5 volte il rapporto aggiornamenti/episodi, IC appaiato 95% sopra zero. Segnalare se l’accuratezza su C perde oltre due punti. Intervalli indicativi con 1,998 errori standard fra semi. Il costo è una preferenza sperimentale.

## B · Dai token ai semi e ritorno

Chiamare seme un prototipo appreso da una rete competitiva. Separare tre obiettivi: somiglianza, ricostruzione esatta e compressione netta. Apprendere dizionari per blocchi di byte UTF-8 e di campioni PCM usando documenti del progetto e segnali diagnostici sintetici. Verificare su docs/10.md e nuovi segnali audio, mai usati per addestrare. Provare più dimensioni di blocco. Confrontare soli indici e indici con residui compressi che consentono il recupero esatto. Contare intestazioni, modello condiviso e costo del primo invio. Confrontare con DEFLATE tramite zlib sullo stesso input. Verificare uguaglianza byte per byte dopo salvataggio e decodifica. Misurare anche accuratezza dei byte di testo e rapporto segnale/errore audio. La somiglianza non è una misura del significato. Nessun presupposto che un seme contenga un concetto.

## Estensione esplorativa A2 · formulata dopo A

Il primo obiettivo tollera aperture premature in 64 casi su 64. Ripetere la ricerca sugli stessi semi di sviluppo penalizzando di 4 punti un'apertura anticipata. L'informazione sulla novità è disponibile solo al valutatore in addestramento. Confrontare entrambi i regolatori congelati e la 10 su nuovi semi 8001–8064. Verificare che diminuiscano le aperture inutili anche nei mondi noti e controllare il costo su C. A2 resta distinta dal criterio principale.
