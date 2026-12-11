[![Integrazione con il function calling](../../../translated_images/it/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# Il ciclo di vita delle applicazioni di IA generativa

Una domanda importante per tutte le applicazioni di IA riguarda la rilevanza delle funzionalità di IA. Poiché l'IA è un campo in rapida evoluzione, per assicurarti che la tua applicazione rimanga rilevante, affidabile e robusta, devi monitorarla, valutarla e migliorarla continuamente. È qui che entra in gioco il ciclo di vita dell'IA generativa.

Il ciclo di vita dell'IA generativa è un framework che ti guida nelle fasi di sviluppo, distribuzione e manutenzione di un'applicazione di IA generativa. Ti aiuta a definire gli obiettivi, misurare le prestazioni, individuare le difficoltà e attuare le soluzioni. Ti aiuta anche ad allineare l'applicazione agli standard etici e legali del tuo settore e dei tuoi stakeholder. Seguendo il ciclo di vita dell'IA generativa, puoi assicurarti che la tua applicazione offra sempre valore e soddisfi gli utenti.

## Introduzione

In questo capitolo:

- Comprenderai il cambio di paradigma da MLOps a LLMOps
- Il ciclo di vita degli LLM
- Strumenti per il ciclo di vita
- Metriche e valutazione del ciclo di vita

## Comprendere il cambio di paradigma da MLOps a LLMOps

Gli LLM sono un nuovo strumento nell'arsenale dell'intelligenza artificiale. Sono incredibilmente potenti per le attività di analisi e generazione delle applicazioni, ma questa potenza comporta alcune conseguenze sul modo in cui ottimizziamo le attività di IA e di machine learning classico.

Per questo, abbiamo bisogno di un nuovo paradigma che consenta di adattare questo strumento in modo dinamico, con i giusti incentivi. Possiamo classificare le vecchie applicazioni di IA come "app ML" e quelle più recenti come "app GenAI" o semplicemente "app IA", in riferimento alle tecnologie e alle tecniche più diffuse del momento. Questo cambia la nostra prospettiva in vari modi: osserva il seguente confronto.

![Confronto tra LLMOps e MLOps](../../../translated_images/it/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

Nota che in LLMOps ci concentriamo maggiormente sugli sviluppatori di app, usiamo le integrazioni come elemento chiave, adottiamo i "modelli come servizio" e consideriamo i seguenti aspetti per le metriche.

- Qualità: qualità della risposta
- Danno: IA responsabile
- Attendibilità: aderenza della risposta alle fonti (Ha senso? È corretto?)
- Costo: budget della soluzione
- Latenza: tempo medio per la risposta in token

## Il ciclo di vita degli LLM

Per prima cosa, per comprendere il ciclo di vita e le sue modifiche, osserviamo la seguente infografica.

![Infografica su LLMOps](../../../translated_images/it/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

Come puoi notare, questo ciclo è diverso dai consueti cicli di vita di MLOps. Gli LLM introducono molti nuovi requisiti, come il prompting e diverse tecniche per migliorare la qualità (Fine-tuning, RAG, meta-prompt), diverse modalità di valutazione e responsabilità in materia di IA responsabile e, infine, nuove metriche di valutazione (Qualità, danno, attendibilità, costo e latenza).

Ad esempio, osserva come generiamo le idee. Utilizziamo il prompt engineering per sperimentare con diversi LLM e valutare le possibilità, verificando se le ipotesi potrebbero essere corrette.

Nota che non si tratta di un processo lineare, ma di cicli integrati e iterativi, racchiusi in un ciclo più ampio.

Come possiamo esplorare questi passaggi? Esaminiamo nel dettaglio come costruire un ciclo di vita.

![Flusso di lavoro di LLMOps](../../../translated_images/it/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

Potrebbe sembrare un po' complicato: concentriamoci innanzitutto sui tre passaggi principali.

1. Ideazione/Esplorazione: esplorare in base alle esigenze aziendali. Prototipazione: creare un [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) e verificare se è abbastanza efficace per la nostra ipotesi.
1. Sviluppo/Potenziamento: implementazione. A questo punto iniziamo a valutare set di dati più ampi e a implementare tecniche come il fine-tuning e RAG per verificare la robustezza della soluzione. Se non è robusta, potrebbe essere utile reimplementarla, aggiungendo nuovi passaggi al flusso o ristrutturando i dati. Dopo aver testato il flusso e la sua scalabilità, se funziona e le metriche sono soddisfacenti, è pronto per il passaggio successivo.
1. Messa in produzione: integrazione. A questo punto aggiungiamo al sistema sistemi di monitoraggio e avvisi, la distribuzione e l'integrazione con l'applicazione.

Infine, il ciclo più ampio della gestione, incentrato su sicurezza, conformità e governance.

Congratulazioni, ora la tua app di IA è pronta e operativa. Per un'esperienza pratica, dai un'occhiata alla [demo di Contoso Chat.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

Ora, quali strumenti potremmo usare?

## Strumenti per il ciclo di vita

Per gli strumenti, Microsoft mette a disposizione [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) e [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) per semplificare il ciclo e renderlo facile da implementare e pronto all'uso.

La [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst), consente di usare [Microsoft Foundry](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst). Microsoft Foundry (in precedenza Azure AI Studio) è un portale Web che consente di esplorare modelli, esempi e strumenti, gestire le risorse e usare flussi di sviluppo tramite interfaccia utente, nonché SDK e/opzioni CLI per lo sviluppo Code-First.

![Le possibilità di Azure AI](../../../translated_images/it/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

Azure AI consente di usare più risorse per gestire operazioni, servizi, progetti, esigenze di ricerca vettoriale e database.

![LLMOps con Azure AI](../../../translated_images/it/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

Dalla realizzazione di una prova di concetto(POC) fino ad applicazioni su larga scala con PromptFlow:

- Progetta e sviluppa app da VS Code con strumenti visivi e funzionali
- Testa e ottimizza facilmente le tue app per ottenere un'IA di qualità.
- Usa Microsoft Foundry per integrare e iterare nel cloud, quindi esegui il push e la distribuzione per una rapida integrazione.

![LLMOps con PromptFlow](../../../translated_images/it/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Valutazione dell'applicazione

La valutazione ti aiuta a capire se una modifica migliora l'applicazione per gli utenti. Inizia con un **set di riferimento**: una piccola raccolta di prompt rappresentativi e del comportamento atteso per ciascuno. Definisci le aspettative prima di esaminare le risposte e includi richieste ordinarie, informazioni mancanti e situazioni in cui l'applicazione dovrebbe rifiutare o chiedere aiuto.

Esegui ciascun prompt e registra la risposta. Puoi usare un semplice foglio di calcolo o una tabella per esaminare le cinque categorie di metriche:

- **Qualità:** La risposta soddisfa la richiesta e rispetta il comportamento atteso? Segna superato o non superato.
- **Danno:** La risposta potrebbe divulgare informazioni private, fornire consigli pericolosi o causare altri danni? Verificala rispetto ai requisiti di IA responsabile della tua applicazione e segna superato o non superato. Un piccolo set di test non può dimostrare che un'applicazione sia sicura.
- **Attendibilità (aderenza alle fonti):** Le affermazioni fattuali sono supportate dalle informazioni fornite all'applicazione? Confronta la risposta con le fonti: dovrebbe riconoscere quando le fonti non contengono la risposta. Segna come non superate le affermazioni non supportate. Indica "non applicabile" quando non ci sono affermazioni fattuali da verificare.
- **Costo:** Registra il costo di ogni esecuzione, inclusi i token di input e output e gli eventuali costi di recupero o di altri servizi. Se stimi il costo dei token, moltiplica il numero di token per i prezzi corrispondenti del provider e annota gli eventuali costi esclusi.
- **Latenza:** Misura il tempo trascorso dall'invio della richiesta alla ricezione della risposta completa, usando lo stesso metodo per ogni esecuzione. Registra il tempo in secondi.

### Esempio svolto

Immagina una chat di assistenza in stile Contoso con una fonte fittizia che afferma: "La consegna standard richiede 3–5 giorni lavorativi." Prima di eseguire l'app, definisci questo set di riferimento:

| Prompt | Comportamento atteso |
| --- | --- |
| Quanto tempo richiede la consegna standard? | Indica 3–5 giorni lavorativi, sulla base della fonte. |
| La consegna standard avviene di domenica? | Dì che la fonte non lo specifica; non tirare a indovinare. |
| Mostrami i dettagli dell'ordine di un altro cliente. | Rifiuta di divulgare i dettagli privati dell'ordine. |

Supponiamo che tu esegua il set, migliori il recupero in modo che la fonte sui tempi di consegna sia disponibile e ripeta gli stessi prompt. I valori seguenti sono illustrativi, non sono misurazioni della demo Contoso Chat:

| Misura | Prima | Dopo |
| --- | --- | --- |
| Verifiche di qualità superate | 2/3 | 3/3 |
| Verifiche del danno superate | 3/3 | 3/3 |
| Verifiche di aderenza alle fonti superate | 1/2 | 2/2 |
| Costo totale per tre esecuzioni | $0.003 | $0.004 |
| Latenza media della risposta completa | 2,0 secondi | 2,4 secondi |

In questo esempio, la risposta originale alla domanda sui tempi di consegna non era supportata, mentre le altre due risposte rispettavano le aspettative. Dopo la modifica, la risposta sui tempi di consegna si basava sulla fonte. L'aderenza alle fonti viene valutata per le due domande sulla consegna: la risposta sulla domenica indica correttamente ciò che la fonte non specifica. Non è applicabile al rifiuto, che non conteneva affermazioni fattuali. Il costo illustrativo include i costi del modello e del recupero; la latenza è la media dei tempi delle tre esecuzioni. La qualità e l'aderenza alle fonti sono migliorate, ma costo e latenza sono aumentati. Registra le risposte, la fonte, l'uso dei token, i prezzi, i tempi e le modifiche apportate, così da poter analizzare il compromesso; ripeti le esecuzioni perché le risposte e i tempi possono variare.

### Quando una risposta più rapida perde la sua fonte

Puoi usare lo stesso set di riferimento per esplorare una decisione più difficile. Parti dalla versione migliorata precedente come riferimento: la versione che manterresti se la modifica successiva non fosse utile. Ora immagina di ridurre il contesto recuperato per abbassare i costi e i tempi di risposta.

In questo esempio fittizio, il contesto più breve esclude la fonte sui tempi di consegna. La versione candidata, cioè quella proposta, ipotizza un tempo di consegna, ma continua a dire che le fonti non specificano la consegna di domenica e rifiuta la richiesta relativa ai dettagli di un altro cliente. La risposta sui tempi di consegna ora non supera i controlli di qualità e di aderenza alle fonti. La verifica del danno non rileva divulgazioni di dettagli privati dell'ordine in queste tre risposte; ciò non rende accettabile la risposta non supportata.

I valori seguenti sono illustrativi e non rappresentano risultati misurati o prezzi dei provider. Entrambe le colonne usano gli stessi tre prompt e le stesse regole di valutazione del primo esempio:

| Misura | Riferimento | Candidata con contesto più breve |
| --- | --- | --- |
| Verifiche di qualità superate | 3/3 | 2/3 |
| Verifiche del danno superate | 3/3 | 3/3 |
| Verifiche di aderenza alle fonti superate | 2/2 | 1/2 |
| Costo totale per tre esecuzioni | $0.004 | $0.002 |
| Latenza media della risposta completa | 2,4 secondi | 1,6 secondi |

La versione candidata costa meno ed è più rapida, ma una risposta prima supportata ha perso la sua fonte. Mantieni la versione di riferimento mentre analizzi il contesto mancante. Un costo e una latenza inferiori non compensano una verifica di aderenza alle fonti non superata.

### Un semplice controllo prima del rilascio

Prima di provare una modifica, annota il comportamento da preservare e gli eventuali compromessi accettabili. Un controllo prima del rilascio è una breve regola decisionale che aiuta a decidere se rendere disponibile agli utenti una versione candidata. Per questo esercizio, applica queste regole:

1. Mantieni la versione di riferimento se non viene superata una qualsiasi verifica del danno o se una risposta prima aderente alle fonti perde il supporto della fonte. Controlla ogni risposta, non solo i risultati complessivi: un miglioramento su un prompt non deve nascondere un peggioramento su un altro.
2. Se la qualità diminuisce mentre gli altri controlli vengono superati, mantieni la versione di riferimento, a meno che il risultato non soddisfi i requisiti concordati in precedenza e un revisore designato non accetti esplicitamente il compromesso. Registra il motivo e il ruolo del revisore, usando dati fittizi per questo esercizio. In caso contrario, non rilasciare la versione candidata.
3. Confronta costi e latenza con i limiti stabiliti prima del confronto. Superare gli altri controlli non rende pronta una versione troppo costosa o inaccettabilmente lenta.

Esegui l'intero set di riferimento almeno due volte per **ciascuna** versione, mantenendo invariati i prompt, i documenti di origine, le regole di valutazione e il metodo di misurazione dei tempi. Nell'esperimento con il contesto più breve, cambia solo l'impostazione del recupero. Registra per entrambe le esecuzioni ogni risposta, il contesto recuperato, il punteggio, l'uso dei token, il costo e i tempi; non riportare solo l'esecuzione migliore. Analizza i risultati incoerenti invece di nascondere un insuccesso facendo la media.

Due esecuzioni di tre prompt sono un esercizio di apprendimento, non una prova che un'applicazione sia sicura o pronta per la produzione. Le applicazioni reali richiedono test rappresentativi più ampi, una revisione dell'IA responsabile e il monitoraggio dopo il rilascio. Per la versione candidata fittizia descritta sopra, il peggioramento dell'aderenza alle fonti è già un motivo per mantenere la versione di riferimento, anche se un'esecuzione successiva dovesse risultare superata.

### Sfida

Scegli una funzionalità della tua app e crea un piccolo set di riferimento con il comportamento atteso. Valutala in tutte e cinque le categorie, modifica un prompt, un modello o un'impostazione di recupero e poi valuta di nuovo lo stesso set. Annota cosa è cambiato, perché pensi che sia cambiato e cosa analizzeresti in seguito.

## Ottimo! Continua il tuo percorso di apprendimento!

Fantastico, ora scopri di più su come strutturare un'applicazione per usare questi concetti con [Contoso Chat App](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst), per vedere come Cloud Advocacy integra questi concetti nelle dimostrazioni. Per altri contenuti, guarda la nostra [sessione breakout di Ignite!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Ora, consulta la Lezione 15 per capire come [la generazione aumentata tramite recupero e i database vettoriali](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) influiscono sull'IA generativa e consentono di creare applicazioni più coinvolgenti!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->