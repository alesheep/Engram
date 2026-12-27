# Quaderno di ricerca · ENGRAM

## Dai bunker alla plasticità dei pesi

Il punto di partenza indicato da Ale è stata la discussione sulle notizie di bunker privati alle Hawaii, in Nuova Zelanda e nella Napa Valley. Come conciliare l’ottimismo pubblico degli imprenditori tecnologici con precauzioni private estreme? Che responsabilità hanno verso chi subirebbe gli effetti delle loro decisioni? E come potrebbe una famiglia proteggersi da interruzioni dei servizi essenziali? Quelle notizie hanno motivato la conversazione. Qui non ne abbiamo verificato la portata e non le usiamo per dedurre che qualcuno conosca in anticipo un disastro.

Il discorso è passato alle capacità dei laboratori di IA, alle possibili accelerazioni della ricerca e all’alternativa tra aumentare le dimensioni di una rete e farle usare meglio le proprie risorse. Ale ha formulato il passaggio decisivo immaginando due copie dello stesso modello, identiche all’avvio, che dovrebbero differenziarsi grazie alla propria storia. Se la storia è solo un testo recuperato all’occorrenza, che cosa rimane nell’organismo quando quel testo scompare?

L’ipotesi fondante di ENGRAM è che alcune esperienze possano cambiare direttamente i pesi di una rete e lasciare tracce che sopravvivano al riavvio. Da qui la scelta di partire da una piccola IA ispezionabile e di verificare nel suo mondo quali esperienze selezionare, quali pesi proteggere, quando consolidare e quando rivedere ciò che si è imparato. Semiotica e stato continuo sono due tappe di questa ricerca. Distinguiamo il contenuto momentaneo delle attivazioni, i cambiamenti durevoli dei parametri e i file che servono per ripristinarli.

## Domande di ricerca

Una conversazione sulla sicurezza collettiva, sul rapporto fra ottimismo tecnologico e precauzioni private e sulla responsabilità di chi sviluppa IA ha fatto emergere una domanda più concreta. Quali meccanismi potrebbero produrre capacità nuove e come distinguerle dalle aspettative di chi le osserva? Le ipotesi su tecnologie riservate, rischi futuri e accelerazione ricorsiva restano fuori dai risultati sperimentali.

Ale ha proposto di spostare l’attenzione dal numero dei parametri a ciò che ogni parametro permette di imparare. Tra le alternative discusse figurano generazione per diffusione, elaborazione latente e comunicazione fra reti senza testo. Sono questioni distinte. La 08 isola il calcolo interno. Non misura velocità rispetto agli LLM e non implementa diffusione. Un aggiornamento ricorrente rimane sequenziale anche quando non produce parole.

L’immagine di partenza è quella di due copie dello stesso sistema che prendono strade diverse grazie alle esperienze. La base conserva competenze iniziali. Una parte plastica apprende dalle conseguenze. Un ricordo utile deve poter essere consolidato durante il riposo e corretto se il mondo cambia. L’idea di memoria incancellabile entra in tensione con la revisione delle credenze. Una possibile soluzione è conservare la storia degli eventi distinguendola dalla previsione attuale.

## Come leggere le prove

I risultati 01–07 sono ricostruiti dai monitor e dalle esportazioni disponibili. I conteggi dei contatti 02 e le medie 07 sono stati ricontrollati dai CSV. I cicli storici completi non sono stati tutti rieseguiti. Le pagine contengono anche risultati precomputati. Cambiare un parametro della simulazione interattiva non rigenera automaticamente quelle tabelle. La 08 è stata addestrata ed eseguita in questa fase.

### 01 · Plasticità e interferenza

[Apri 01](../archivio/01.html). Due regole successive A e B su segnali sintetici permettono di misurare il prezzo dell’adattamento. Nella variante plastica il nucleo casuale di 24 unità tanh alimenta 25 coefficienti modificabili. Su 100 semi, accuratezze finali A/B del modello statico 97,85% / 11,89%, del plastico 37,48% / 96,83%, con ripasso di 16 memorie 93,45% / 94,93%. Il ripasso aggiunge aggiornamenti. Da qui la necessità di pareggiare il lavoro svolto nella 06. Il riposo è un’ipotesi di consolidamento tramite ripresentazione di esempi.

### 02 · Il problema delle esperienze evitate

[Apri 02](../archivio/02.html). Due organismi in 2D incontrano oggetti durante luce, crepuscolo e buio. L’oggetto viola ha conseguenze dipendenti dalla fase. Per la prova breve usare seme 42, 18.000 passi, inversione al passo 9.000, ricerca energia e stress attivi, segnale spento. Contare i contatti escludendo la riga evento di inversione.

| CSV in dati/02 | Riposo | Contatti | Viola al buio dopo il cambio |
|---|---|---:|---:|
| Engram-42-18000.csv | Ripasso | 388 | 9 |
| Engram-42-18000 (1).csv | Spento | 410 | 22 |
| Engram-42-18000 (2).csv | Simulazione interna | 381 | 0 |

Il file Engram-42-90611311.csv conserva solo 5.000 righe finali di una corsa lunga senza inversione registrata nel campione. Non possiamo dedurne l’apprendimento iniziale. Nella serie storica di 100 semi, errore medio assoluto sull’intero insieme delle situazioni 2,621 / 2,904 / 3,946 per ripasso, spento e simulazione. Mancata rivisita 33% / 22% / 88%. Il controllo con simulazione esclusa dalla pianificazione scende al 42%. La rete che evita sistematicamente un oggetto può mostrare pochissimi errori osservati e continuare a sbagliarsi su quell’oggetto. Un sogno qui è un evento sintetico. Stress e autoconservazione sono meccanismi programmati, senza evidenza di esperienze soggettive.

### 03 · Curiosità e revisione

[Apri 03](../archivio/03.html). Separare conoscenza, certezza e desiderio di esplorare permette di chiedere quando una vecchia convinzione meriti una nuova prova. Su 200 semi di verifica 101–300, nel confronto storico con ripasso e simulazione, errore 3,849 → 0,053 e mancate rivisite 82,5% → 0%. Contatti dannosi 32,10 → 39,17. La curiosità ha un costo. L’analogia proposta da Ale con il pregiudizio suggerisce una domanda sulla selezione delle evidenze. Questa simulazione non misura fenomeni sociali umani.

### 04 · Scarsità e comunicazione

[Apri 04](../archivio/04.html). Stagioni, risorse limitate, oggetti dall’esito probabilistico, fatica, costo dell’apprendimento e segnali fra organismi. Serie storica su semi 501–700, 11 configurazioni. Crisi annuali della coppia 4,505 contro 10,465 disabilitando la soglia protettiva. Curiosità fissa 4,37 e casuale 4,48. Segnale spento 4,285 e rimescolato 5,265. Il confronto non stabilisce un vantaggio della curiosità adattiva o della comunicazione. La distinzione tra protezione programmata e autoconservazione appresa rimane centrale.

### 05 · Anticipare il futuro

[Apri 05](../archivio/05.html). Memoria temporale, previsione e scorte su cinque anni simulati. Il calendario è fornito. Su semi 1001–1200, crisi 1,536 con politica fissa e 1,121 con previsione. La riserva massima scende a circa 0,57 con costi maggiori. Nel cambio di regime al quarto anno il confronto storico passa da 2,32 a 0,775. Bisogna misurare sia le crisi sia il costo della protezione e in futuro togliere il calendario esplicito.

### 06 · Una rete con una storia

[Apri 06](../archivio/06.html). Il progetto torna dalla complessità ambientale alla struttura del cervello. Pesi salvabili e ripristinabili, rete standard, struttura fattorizzata e correzione locale. Nella prova storica di persistenza, ripristino a 18.273 passi e prosecuzione per altri 18.000. Su semi 2001–2200 e 8 combinazioni note su 12, errore sulle nuove 5,65 contro 1,06 con struttura U + V × luce. Invertendo U, 12,18 contro 13,12. I ruoli sono predisposti. A 240 aggiornamenti il ripasso abbassa l’errore sul passato da 9,566 a 3,463 e aumenta quello sul nuovo da circa zero a 2,191. La persistenza si verifica riaprendo uno stato salvato e confrontando la prosecuzione con una copia mai fermata.

### 07 · Segni, significati e convenzioni

[Apri 07](../archivio/07.html). A riceve otto misure miscelate. B deve riconoscere una delle due proprietà, scelta dopo l’emissione. Quattro valori per proprietà, 12 coppie studiate su 16. Due posizioni con quattro segni ciascuna oppure un blocco di capacità nominale equivalente. Semi 3001–3300, 360 aggiornamenti salvo il controllo lungo da 1.440. Per ripetere una prova scegliere seme e variante e rivedere l’apprendimento.

Nel [CSV](../dati/07.csv) la media sulle combinazioni nuove è 75,12% con due posizioni, 42,96% con blocco unico, 47,25% con A congelato, 24,79% con stimoli rimescolati e 43,13% col blocco lungo. Solo 101/300 coppie a due posizioni sono regolari e perfette. Messaggio costante o scambiato 25%, ricevente estraneo 25,79%. La sonda interna passa dal 63,42% al 75,25%. Il codice può essere locale alla coppia. L’alfabeto e i due spazi sono imposti. Questa è la ragione per cui nella 08 si elimina la scelta di un segno.

### 08 · Trasformare uno stato

[Protocollo, analisi e limiti](08.md). Si passa dalla comunicazione fra due reti alla memoria di lavoro di una sola. Il compito cambia, quindi non esiste una graduatoria diretta fra la percentuale della 07 e l’errore della 08. La nuova rete è un banco di prova isolato. I pesi delle versioni precedenti non vengono ereditati.

## 09 · Proposta originale dalla 08

Congelare la rete e usare lo stesso stato per un nuovo compito, per esempio scegliere quale di due rifugi è più vicino dopo una sequenza. Fornire al nuovo lettore solo lo stato e le posizioni dei rifugi. Confrontare con lettori identici su stato casuale, sensori grezzi, stato scambiato e coordinate vere. Pareggiare esempi, dimensioni ove possibile e aggiornamenti. Tenere separati semi e traiettorie di verifica. Usare classi bilanciate, riportare accuratezza e differenze appaiate per seme. Se il vantaggio scompare su nuovi disturbi o sul nuovo compito, ridimensionare l’ipotesi di concetto riutilizzabile.

Successivamente confrontare a parità di budget un canale continuo e uno discreto addestrati entrambi da zero, togliere la struttura bilineare, provare due organismi che apprendono canali propri, quindi reinserire memoria persistente e riposo nel vivario. Misurare separatamente previsione, trasferimento, consumo, oblio e comportamento senza ricompensa esplicita di sopravvivenza. Un buon punteggio da solo non basta a stabilire intenzionalità, coscienza o autonomia morale.


### 09 · Esito e decisione

Il [protocollo](09-protocollo.md) è stato registrato prima delle prove. Il [resoconto](09.md) distingue l’esperimento iniziale dal controllo aggiuntivo sui soli pesi interni. Lo stato della 08 è riutilizzabile per scegliere rifugi. Il passaggio da A a B mostra un conflitto fra aggiornare e conservare. La separazione dei lettori risolve il conflitto solo quando un segnale esterno identifica il contesto. Rimane aperta la selezione autonoma delle esperienze significative.

### 10 · Ipotesi da testare

Alternare A → B → A senza etichetta esterna, con durate imprevedibili. Prima della decisione i due mondi producono le stesse osservazioni, quindi la rete dovrà usare gli esiti recenti. Dare al sistema il solo riscontro di successo o insuccesso e confrontare memoria degli errori recenti, aggiornamento indiscriminato e selettore informato. Inserire anche errori occasionali senza cambio di mondo. Misurare il tempo di riadattamento, i falsi cambi, le modifiche dei pesi e la capacità di tornare ad A dopo un riavvio. Se basta un singolo errore a cancellare una competenza, il meccanismo è troppo fragile.

### 10 · Esito e decisione

Ale ha richiamato il valore di conservare un’esperienza senza riscrivere i pesi ogni volta che torna utile. La [prova 10](10.md) separa il cambio di lettore dal cambiamento dei pesi. Le prime 64 reti hanno mostrato un errore nel modo di riconoscere la novità. La correzione su 64 nuove reti protegge meglio i pesi dalle aperture premature. Rimane il problema di chiudere in tempo la scrittura e di distinguere una novità persistente da una fonte di feedback poco affidabile.

### 11 · Proposta

Tenere nascosto il livello di affidabilità dei riscontri. Alternare cambi del mondo e cambi della qualità del feedback separatamente e insieme. Confrontare le soglie fisse della 10 con un regolatore che stimi il rumore recente, con budget di aggiornamenti comparabile. Misurare false aperture, scritture dopo il ritorno ad A, accuratezza e ritardo sul primo C. Un regolatore che eviti le scritture smettendo di apprendere fallisce lo scopo.

### 11 · Imparare quando scrivere e come rappresentare

Ale ha proposto di trasformare token di documenti o audio in semi selezionati dalla rete per condensare l’esperienza e richiamarla. Abbiamo separato la politica che autorizza l’aggiornamento dal modo di codificare il ricordo. La [prova 11](11.md) mostra che una politica appresa può risparmiare scritture a costo di una risposta più lenta ai cambiamenti. La rete competitiva apprende prototipi riutilizzabili. La ricostruzione esatta richiede anche l’ordine e le differenze. L’esperimento non dimostra che un prototipo abbia un significato autonomo.

### 11B · Possibile estensione per la fedeltà dei ricordi

Integrare i due filoni. Confrontare un dizionario immutabile con uno che possa creare un nuovo prototipo quando il costo dei residui ripetuti supera il costo di memorizzarlo. Proteggere i ricordi vecchi verificandone la decodifica dopo ogni cambiamento. Contare anche versioni dei pesi, indici e correzioni. Separare il test di fedeltà letterale da quello semantico, usando parafrasi e coppie quasi identiche con una negazione o un numero cambiato. Nel dominio audio misurare distintamente transienti, silenzi e porzioni sostenute.

### 12 · La velocità del ragionamento concettuale

Ale ha chiarito che lo scopo dei semi è rendere il pensiero più rapido. L'esperimento sulla ricostruzione rimane un ramo secondario. La domanda centrale è se un organismo possa formare una rappresentazione utile, valutare alternative, cambiare piano e apprendere dalle conseguenze senza produrre parole a ogni passaggio. La metafora dei lampi visivi e del sogno suggerisce un esperimento. Non assumiamo che tutti gli esseri umani pensino allo stesso modo.

Definiamo un seme come una configurazione interna candidata a rappresentare una relazione che resta utile in situazioni nuove. Può essere distribuita su più attivazioni e non richiede un alfabeto prestabilito. Per esempio, un ponte può essere attraversabile per un agente leggero e impraticabile per uno pesante. Il seme dovrebbe cambiare con il carico anche quando l'immagine del ponte rimane identica. La sua utilità dipende da ciò che permette di prevedere e fare.

**Proposta da verificare, senza risultati sperimentali.** Mettere due rifugi oltre percorsi alternativi nel vivario. Variare portata, carico, energia e costo del percorso. A metà tragitto introdurre un’informazione che renda inadeguata la scelta iniziale. Tenere fuori dall'addestramento combinazioni di condizioni, topologie e formulazioni. Non fornire la risposta sull'attraversabilità. Confrontare una politica diretta, un pianificatore che esplicita i passaggi in token e uno che aggiorna uno stato continuo. In una variante ibrida un regolatore assegna più calcolo quando le alternative hanno valori simili o l'esperienza smentisce il piano.

- **Rappresentazione.** Variare le parole a parità di situazione e poi cambiare solo un dato decisivo. Sostituire lo stato latente fra episodi controllati e verificare se cambia selettivamente la scelta prevista. Un trasferimento che sopravvive a forme diverse di ingresso è più informativo del semplice raggruppamento di vettori.
- **Decisione.** Misurare successo, costo aggiuntivo rispetto alla strada migliore disponibile, tempo di prima scelta e tempo per correggere il piano. Riportare mediana e 95° percentile, passaggi sequenziali, calcolo totale, memoria e token. Stesso hardware, ingressi, azioni, dati e condizioni di misura. Confrontare curve di accuratezza e costo. Contare anche codifica, ricerca e decodifica. Meno token da soli non dimostrano un'accelerazione.
- **Sogno e pesi.** Separare simulazioni durante la scelta da ripasso durante il riposo. A pari budget confrontare ripasso di episodi reali e traiettorie latenti immaginate, includendo un riferimento senza riposo. Tenere distinte le fonti e misurare gli errori di previsione sul mondo reale simulato. Dopo il riposo azzerare lo stato di lavoro e la memoria degli episodi, conservare solo i pesi e confrontare con il checkpoint precedente. Verificare anche la conservazione delle capacità della 09.

Riferimenti di progetto: [Coconut](https://arxiv.org/abs/2412.06769), [profondità ricorrente](https://arxiv.org/abs/2502.05171), [Dreamer](https://arxiv.org/abs/1912.01603), [Decision Transformer](https://arxiv.org/abs/2106.01345) e [Diffuser](https://arxiv.org/abs/2205.09991). Decisione, instradamento del calcolo e generazione per diffusione sono ipotesi distinte. La scelta di un'architettura specifica resta aperta.

### 12 · Risultati e scelta di progetto

Il [resoconto](12.md) separa l’ipotesi iniziale dai controlli esplorativi. Non è emerso un vantaggio generale di 10× nell’eliminare simboli intermedi. Una revisione locale può essere molto veloce quando l’agente conserva ciò che ha già verificato e sa che cosa è cambiato. Il valore continuo ha un altro vantaggio. Permette di rispondere a una domanda nuova sul margine di sicurezza dei ponti. Una rappresentazione di otto bit ne conserva quasi tutta l’utilità in questa prova. Il regolatore di esclusione appreso ha scartato vie valide. Il ripasso di esperienze ha funzionato meglio dell’autoetichettatura.

### 13 · Ipotesi da verificare

Far apprendere quali ricordi dipendono da un dato cambiato, anziché fornire l’indice del ponte. Passare a percorsi con tratti condivisi, cambi multipli, costi e portate variabili e molte decisioni consecutive. Misurare il costo totale dell’aggiornamento compresa l’identificazione della novità. Confrontare stato continuo, messaggi da otto bit e predizione diretta a budget fisso. Verificare sempre quanti piani diventano errati perché una memoria obsoleta non è stata invalidata.

### 13 · Il concetto di esperienza

Ale ha sintetizzato l’obiettivo come sviluppo di un concetto di esperienza. La [prova 13](13.md) suggerisce una distinzione. Gli episodi sono le osservazioni passate. L’esperienza utilizzabile è la relazione appresa che permette di decidere oggi che cosa ricontrollare. Sul mondo conosciuto la rete recupera le dipendenze e le riusa per una domanda nuova. Quando la mappa cambia, il recupero indiscriminato diventa un rischio. Aggiornare una sola memoria migliora la risposta al presente ma peggiora quella sul passato. La questione della plasticità torna al centro del progetto.

### 14 · Ipotesi da verificare

Far tornare l’agente nel primo mondo dopo la trasformazione. Confrontare una sola memoria riscritta, due mappe con selezione appresa dai riscontri e un riferimento che conosce il contesto. Inserire falsi allarmi e intervalli senza cambiamenti. Chiedere quando conviene controllare, quando recuperare una vecchia mappa e quando crearne una nuova. Misurare il prezzo totale di acquisizione, errori nel ritorno, false aperture, spazio e persistenza. Verificare anche la scelta di controlli locali quando è osservabile solo l’esito di una via alla volta.

## 14 · Che cosa riusciamo a trasferire?

Dopo il confronto con Claude e Kimi, Ale ha scelto di provare i semi prima del passaggio a un LLM, partendo da una situazione semplice e aggiungendo relazioni. La 14 sulle due mappe e gli adattatori linguistici restano ipotesi distinte. Qui la rete riceve coppie di numeri e domande dirette o negate. Per il limite una sola proiezione funziona molto bene. Per la vicinanza la rete sa rispondere anche quando lo scambio fallisce. Con otto relazioni il successo locale può nascondere cambiamenti nelle altre risposte. [Piano](14-protocollo.md) · [Diagnosi](14-controllo.md) · [Risultati](14.md).

Prossima domanda. Quante dimensioni servono per modificare una sola relazione senza alterare le altre? Tenere la rete fissa e confrontare sottospazi di pari dimensione con controlli casuali e con la sostituzione dei sensori. Verificare anche la stessa relazione in posizioni diverse prima di attribuirle un significato indipendente dal canale.

## 14B · Un monitor per il singolo esperimento

Ale ha chiesto una visualizzazione autonoma. [Engram-14B.html](../Engram-14B.html) confronta esclusivamente gli interventi a 1, 2, 4, 8 e 16 dimensioni sulle otto relazioni. La seconda direzione, stimata variando una coppia nota, migliora il netto medio di 16,69 punti. Salire a 16 dimensioni introduce interferenze nel 64,13% dei casi. Prossimo controllo utile, separare il contributo della seconda direzione da quello della conoscenza dei sensori. [Resoconto](14B.md).

## 14C · Una scelta diversa per ogni relazione

Prima della prova abbiamo separato il [catalogo](README.md), la [replica](replica.md) e l’[indice dei dati](../dati/README.md). La 14B lasciava aperto il ruolo della seconda direzione. Aggiungerne una casuale nella 14C non dà lo stesso vantaggio. Stimando gli ingressi e selezionando il rango per relazione su esempi separati, il successo netto medio passa dal 51,66% al 57,50%. Il recupero dei sensori resta debole su cerchio e modulo. [Resoconto](14C.md) · [Monitor autonomo](../Engram-14C.html).

## 14D · Identificazione degli ingressi e astensione

Dalla difficoltà della 14C su cerchio e modulo sono nate due domande. Il rilevatore supervisionato recupera gli ingressi esatti in 96 casi su 96, ma un controllo sulla parità a tre variabili fallisce sempre. La mappa corretta da sola non risolve il trasferimento. Un selettore che ordina un lotto di scambi evita più fallimenti di quanti successi perda al 75% di copertura. Resta aperto il comportamento su un flusso di richieste. [Risultati](14D.md) · [Monitor autonomo](../Engram-14D.html).

## 14E · Dalla parità a tre alla composizione

Il limite del rilevatore della 14D ci ha spinto a isolare una domanda diversa. Dati gli ingressi pertinenti, una rete con una cella condivisa può apprendere la regola da usare in ogni nodo? Alcune reti ci riescono, ma la prova principale manca la soglia stabilita. Su otto valori 14 reti su 24 raggiungono il 90%. Una nuova serie mostra che fornire direttamente esempi della regola di coppia rende il risultato più stabile. Il [monitor](../Engram-14E.html) esegue le 24 celle principali nel browser. [Risultati e limiti](14E.md).

## 14F · La storia delle copie e i limiti della scala

La domanda originaria torna in una prova controllata. Le copie partono dagli stessi pesi e vedono gli stessi batch in ordine inverso. Dopo il ripristino le decisioni divergono mediamente nel 10,32% dei casi. La serie assistita della 14E non supera il criterio su 256 ingressi. Un piccolo errore locale basta a spiegare gran parte della perdita media sulla parità. Cambiando la funzione e allenando una nuova cella per OR si arriva al 96,25%. [Resoconto](14F.md) · [Monitor](../Engram-14F.html).

## 15 · La quantità di cambiamento

Dopo la 14F abbiamo provato a scegliere i ricordi in base agli errori osservati. La prova principale fallisce. In un controllo separato 23 reti su 24 preferiscono una modifica parziale durante la validazione. Resta da verificare quanto dipenda dalla selezione dell’intensità rispetto alla scelta della strategia. [Resoconto](15.md) · [Monitor](../Engram-15.html).
