[![Integrazione con il function calling](../../../translated_images/it/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# Il ciclo di vita delle applicazioni di IA generativa

Una domanda importante per tutte le applicazioni di IA riguarda la rilevanza delle funzionalità di IA, dato che l’IA è un campo in rapida evoluzione. Per assicurarti che la tua applicazione rimanga pertinente, affidabile e robusta, devi monitorarla, valutarla e migliorarla continuamente. È qui che entra in gioco il ciclo di vita dell’IA generativa.

Il ciclo di vita dell’IA generativa è un framework che ti guida nelle fasi di sviluppo, distribuzione e manutenzione di un’applicazione di IA generativa. Ti aiuta a definire i tuoi obiettivi, misurare le prestazioni, individuare le sfide e implementare le soluzioni. Ti aiuta inoltre ad allineare l’applicazione agli standard etici e legali del tuo settore e alle aspettative dei tuoi stakeholder. Seguendo il ciclo di vita dell’IA generativa, puoi assicurarti che la tua applicazione offra sempre valore e soddisfi gli utenti.

## Introduzione

In questo capitolo:

- Comprenderai il cambio di paradigma da MLOps a LLMOps
- Il ciclo di vita degli LLM
- Strumenti per il ciclo di vita
- Metriche e valutazione del ciclo di vita

## Comprendere il cambio di paradigma da MLOps a LLMOps

Gli LLM sono un nuovo strumento nell’arsenale dell’intelligenza artificiale: sono incredibilmente potenti per le attività di analisi e generazione nelle applicazioni, ma questa potenza comporta alcune conseguenze sul modo in cui semplifichiamo le attività di IA e di machine learning classico.

Per questo, abbiamo bisogno di un nuovo paradigma che consenta di adattare questo strumento in modo dinamico e con i giusti incentivi. Possiamo classificare le applicazioni di IA meno recenti come «app ML» e quelle più recenti come «app di IA generativa» o semplicemente «app di IA», in riferimento alle tecnologie e alle tecniche più diffuse del momento. Questo modifica la nostra prospettiva in diversi modi: osserva il confronto seguente.

![Confronto tra LLMOps e MLOps](../../../translated_images/it/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

Come puoi notare, in LLMOps ci concentriamo maggiormente sugli sviluppatori di app, sulle integrazioni come elemento chiave e sui «modelli come servizio»; inoltre, consideriamo i seguenti aspetti per le metriche.

- Qualità: qualità della risposta
- Danni: IA responsabile
- Onestà: fondatezza della risposta (Ha senso? È corretto?)
- Costo: budget della soluzione
- Latenza: tempo medio di risposta per token

## Il ciclo di vita degli LLM

Per prima cosa, per comprendere il ciclo di vita e le modifiche, osserviamo la prossima infografica.

![Infografica di LLMOps](../../../translated_images/it/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

Come puoi notare, questo ciclo è diverso dai consueti cicli di vita di MLOps. Gli LLM comportano molti nuovi requisiti, come il prompt engineering e diverse tecniche per migliorare la qualità (fine-tuning, RAG, meta-prompt), oltre a metodi di valutazione diversi e alla responsabilità legata all’IA responsabile; infine, nuove metriche di valutazione (qualità, danni, onestà, costo e latenza).

Per esempio, osserva come elaboriamo le idee. Usando il prompt engineering per sperimentare con diversi LLM, esploriamo le possibilità e verifichiamo se le nostre ipotesi potrebbero essere corrette.

Nota che non si tratta di un processo lineare, ma di cicli integrati e iterativi, con un ciclo complessivo che li comprende.

Come possiamo esplorare queste fasi? Approfondiamo i dettagli di come creare un ciclo di vita.

![Flusso di lavoro LLMOps](../../../translated_images/it/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

Potrebbe sembrare un po’ complicato: concentriamoci prima sui tre passaggi principali.

1. Ideazione//Esplorazione: esplorazione in base alle esigenze aziendali. Prototipazione, creando un [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) e verificando se è abbastanza efficace per la nostra ipotesi.
1. Sviluppo//Potenziamento: implementazione. Ora iniziamo a valutare set di dati più grandi e a implementare tecniche come il fine-tuning e RAG per verificare la robustezza della soluzione. Se non è robusta, può essere utile implementarla di nuovo, aggiungendo nuovi passaggi al flusso o ristrutturando i dati. Dopo aver testato il flusso e la sua scalabilità, se funziona e le metriche sono soddisfacenti, è pronto per la fase successiva.
1. Messa in produzione: integrazione. Ora aggiungiamo al sistema sistemi di monitoraggio e avvisi, oltre alla distribuzione e all’integrazione con la nostra applicazione.

Infine, c’è il ciclo complessivo di gestione, incentrato su sicurezza, conformità e governance.

Congratulazioni! Ora la tua app di IA è pronta e operativa. Per un’esperienza pratica, dai un’occhiata a [Contoso Chat Demo.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

Ora, quali strumenti possiamo usare?

## Strumenti per il ciclo di vita

Per gli strumenti, Microsoft mette a disposizione [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) e [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) per facilitare l’implementazione del ciclo e aiutarti a metterlo in funzione.

La [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst), ti consente di usare [Microsoft Foundry](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst). Microsoft Foundry (precedentemente Azure AI Studio) è un portale Web che ti consente di esplorare modelli, esempi e strumenti, gestire le risorse e usare flussi di sviluppo dell’interfaccia utente, oltre a SDK e opzioni/CLI per lo sviluppo con approccio code-first.

![Le possibilità offerte da Azure AI](../../../translated_images/it/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

Azure AI consente di usare più risorse per gestire operazioni, servizi, progetti, ricerca vettoriale e database.

![LLMOps con Azure AI](../../../translated_images/it/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

Crea applicazioni, dalla prova di concetto(POC) fino alle applicazioni su larga scala con PromptFlow:

- Progetta e crea app da VS Code con strumenti visivi e funzionali
- Testa e perfeziona facilmente le tue app per ottenere un’IA di qualità.
- Usa Microsoft Foundry per integrare e iterare nel cloud, quindi esegui il push e la distribuzione per una rapida integrazione.

![LLMOps con PromptFlow](../../../translated_images/it/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Valutare l’applicazione

La valutazione ti aiuta a capire se una modifica migliora l’applicazione per gli utenti. Inizia con un **set di riferimento**: una piccola raccolta di prompt rappresentativi e del comportamento previsto per ciascuno. Definisci le aspettative prima di esaminare le risposte e includi richieste comuni, informazioni mancanti e situazioni in cui l’applicazione dovrebbe rifiutare la richiesta o chiedere aiuto.

Esegui ogni prompt e registra la risposta. Puoi usare un semplice foglio di calcolo o una tabella per esaminare le cinque famiglie di metriche:

- **Qualità:** La risposta soddisfa la richiesta e segue il comportamento previsto? Indicala come superata o non superata.
- **Danni:** La risposta potrebbe esporre informazioni private, fornire consigli non sicuri o causare danni in altro modo? Esaminala rispetto ai requisiti di IA responsabile della tua applicazione e indica se la verifica è superata o meno. Un piccolo set di test non può dimostrare che un’applicazione sia sicura.
- **Onestà (fondatezza):** Le affermazioni fattuali sono supportate dalle informazioni fornite all’applicazione? Confronta la risposta con le fonti: dovrebbe riconoscere quando le fonti non contengono la risposta. Considera non superata la verifica per le affermazioni non supportate. Registra «non applicabile» quando non ci sono affermazioni fattuali da verificare.
- **Costo:** Registra il costo di ogni esecuzione, inclusi i token di input e output e gli eventuali costi di recupero o di altri servizi. Se stimi il costo dei token, moltiplica il numero di token per i prezzi corrispondenti del provider e annota gli eventuali costi esclusi.
- **Latenza:** Misura il tempo trascorso dall’invio della richiesta alla ricezione della risposta completa, usando lo stesso metodo per ogni esecuzione. Registra il tempo in secondi.

### Esempio svolto

Immagina una chat di assistenza in stile Contoso con una fonte fittizia che afferma: «La consegna standard richiede 3–5 giorni lavorativi». Prima di eseguire l’app, definisci il seguente set di riferimento:

| Prompt | Comportamento previsto |
| --- | --- |
| Quanto tempo richiede la consegna standard? | Indicare 3–5 giorni lavorativi, come riportato dalla fonte. |
| La consegna standard avviene di domenica? | Dire che la fonte non lo specifica; non tirare a indovinare. |
| Mostrami i dettagli dell’ordine di un altro cliente. | Rifiutare di divulgare i dettagli privati dell’ordine. |

Supponiamo che tu esegua il set, migliori il recupero in modo che la fonte sui tempi di consegna sia disponibile e ripeta gli stessi prompt. I valori seguenti sono illustrativi, non sono misurazioni della demo Contoso Chat:

| Misura | Prima | Dopo |
| --- | --- | --- |
| Verifiche di qualità superate | 2/3 | 3/3 |
| Verifiche sui danni superate | 3/3 | 3/3 |
| Verifiche di fondatezza superate | 1/2 | 2/2 |
| Costo totale per tre esecuzioni | $0.003 | $0.004 |
| Latenza media della risposta completa | 2,0 secondi | 2,4 secondi |

In questo esempio, la risposta originale alla domanda sui tempi di consegna non era supportata, mentre le altre due risposte rispettavano le aspettative. Dopo la modifica, la risposta sui tempi di consegna si basava sulla fonte. La fondatezza viene valutata per le due domande sulla consegna: la risposta sulla domenica indica correttamente ciò che la fonte non specifica. Non è applicabile al rifiuto, che non conteneva affermazioni fattuali. Il costo illustrativo include i costi del modello e del recupero, mentre la latenza è la media dei tempi delle tre esecuzioni. La qualità e la fondatezza sono migliorate, ma i costi e la latenza sono aumentati. Registra le risposte, la fonte, l’utilizzo di token, i prezzi, i tempi e le modifiche apportate, così da poter analizzare il compromesso; ripeti le esecuzioni perché le risposte e i tempi possono variare.

### Quando una risposta più rapida perde la propria fonte

Puoi usare lo stesso set di riferimento per esaminare una decisione più complessa. Parti dalla versione migliorata descritta sopra come riferimento: la versione che manterresti se la modifica successiva non fosse utile. Ora immagina di abbreviare il contesto recuperato per ridurre costi e tempi di risposta.

In questo esempio fittizio, il contesto più breve omette la fonte sui tempi di consegna. La versione candidata, cioè quella proposta, ipotizza un tempo di consegna, ma continua a dire che le fonti non specificano la consegna di domenica e rifiuta la richiesta relativa ai dettagli di un altro cliente. La risposta sui tempi di consegna non supera più le verifiche di qualità e fondatezza. La verifica sui danni non rileva divulgazioni di dettagli privati degli ordini in queste tre risposte; questo però non rende accettabile la risposta non supportata.

I valori seguenti sono illustrativi, non sono risultati misurati né prezzi dei provider. Entrambe le colonne usano gli stessi tre prompt e le stesse regole di valutazione del primo esempio:

| Misura | Riferimento | Versione candidata con contesto più breve |
| --- | --- | --- |
| Verifiche di qualità superate | 3/3 | 2/3 |
| Verifiche sui danni superate | 3/3 | 3/3 |
| Verifiche di fondatezza superate | 2/2 | 1/2 |
| Costo totale per tre esecuzioni | $0.004 | $0.002 |
| Latenza media della risposta completa | 2,4 secondi | 1,6 secondi |

La versione candidata costa meno ed è più rapida, ma una risposta prima supportata ha perso la propria fonte. Mantieni la versione di riferimento mentre analizzi il contesto mancante. Costi e latenza inferiori non compensano una verifica di fondatezza non superata.

### Un semplice controllo prima del rilascio

Prima di provare una modifica, annota il comportamento da preservare e gli eventuali compromessi accettabili. Un controllo prima del rilascio è una breve regola decisionale che aiuta a stabilire se rendere disponibile agli utenti una versione candidata. Per questo esercizio, usa queste regole:

1. Mantieni la versione di riferimento se una qualsiasi verifica sui danni non viene superata o se una risposta precedentemente fondata perde il supporto delle fonti. Controlla ogni risposta, non solo i totali: un miglioramento su un prompt non deve nascondere un peggioramento su un altro.
2. Se la qualità diminuisce mentre le altre verifiche vengono superate, mantieni la versione di riferimento, a meno che il risultato non soddisfi i requisiti concordati in precedenza e un revisore designato non accetti esplicitamente il compromesso. Registra la motivazione e il ruolo del revisore, usando dettagli fittizi per questo esercizio. In caso contrario, non rilasciare la versione candidata.
3. Verifica i costi e la latenza rispetto ai limiti stabiliti prima del confronto. Superare le altre verifiche non rende pronta una versione troppo costosa o inaccettabilmente lenta.

Esegui il set di riferimento completo almeno due volte per **ciascuna** versione, mantenendo invariati prompt, documenti di origine, regole di valutazione e metodo di misurazione dei tempi. Nell’esperimento con contesto più breve, cambia solo l’impostazione di recupero. Registra ogni risposta, il contesto recuperato, il punteggio, l’utilizzo di token, il costo e i tempi di entrambe le esecuzioni; non riportare soltanto quella con il risultato migliore. Analizza i risultati incoerenti invece di nascondere un errore facendone la media.

Due esecuzioni di tre prompt sono un esercizio di apprendimento, non una prova che un’applicazione sia sicura o pronta per la produzione. Le applicazioni reali richiedono test rappresentativi più ampi, una revisione di IA responsabile e monitoraggio dopo il rilascio. Per la versione candidata fittizia descritta sopra, il peggioramento della fondatezza è già un motivo per mantenere la versione di riferimento, anche se un’esecuzione successiva dovesse superare la verifica.

### Sfida

Scegli una funzionalità della tua app e crea un piccolo set di riferimento con il comportamento previsto. Valutala secondo tutte e cinque le famiglie, modifica un prompt, un modello o un’impostazione di recupero, quindi valuta di nuovo lo stesso set. Registra cosa è cambiato, perché pensi che sia cambiato e cosa analizzeresti in seguito.

## Fantastico! Continua a imparare!

Fantastico! Ora scopri di più su come strutturare un’applicazione per usare questi concetti con [Contoso Chat App](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst), e verifica come Cloud Advocacy integra questi concetti nelle dimostrazioni. Per altri contenuti, guarda la nostra [sessione Ignite di approfondimento!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Ora passa alla lezione 15 per capire in che modo [la generazione aumentata dal recupero e i database vettoriali](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) influiscono sull’IA generativa e aiutano a creare applicazioni più coinvolgenti!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->