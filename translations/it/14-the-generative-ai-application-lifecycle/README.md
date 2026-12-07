[![Integrazione con il function calling](../../../translated_images/it/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# Il ciclo di vita delle applicazioni di IA generativa

Una domanda importante per tutte le applicazioni di IA riguarda la rilevanza delle funzionalità di IA. Poiché l'IA è un campo in rapida evoluzione, per garantire che l'applicazione rimanga pertinente, affidabile e solida, è necessario monitorarla, valutarla e migliorarla continuamente. È qui che entra in gioco il ciclo di vita dell'IA generativa.

Il ciclo di vita dell'IA generativa è un framework che guida attraverso le fasi di sviluppo, distribuzione e manutenzione di un'applicazione di IA generativa. Aiuta a definire gli obiettivi, misurare le prestazioni, identificare le sfide e implementare le soluzioni. Aiuta inoltre ad allineare l'applicazione agli standard etici e legali del proprio ambito e dei propri stakeholder. Seguendo il ciclo di vita dell'IA generativa, è possibile garantire che l'applicazione offra sempre valore e soddisfi gli utenti.

## Introduzione

In questo capitolo:

- Comprenderai il cambiamento di paradigma da MLOps a LLMOps
- Il ciclo di vita degli LLM
- Strumenti per il ciclo di vita
- Misurazione e valutazione del ciclo di vita

## Comprendere il cambiamento di paradigma da MLOps a LLMOps

Gli LLM sono un nuovo strumento nell'arsenale dell'intelligenza artificiale e sono incredibilmente potenti nelle attività di analisi e generazione per le applicazioni. Tuttavia, questa potenza ha alcune conseguenze sul modo in cui ottimizziamo le attività di IA e di apprendimento automatico classico.

Per questo, abbiamo bisogno di un nuovo paradigma per adattare questo strumento in modo dinamico, con gli incentivi corretti. Possiamo classificare le applicazioni di IA meno recenti come "app ML" e quelle più recenti come "app GenAI" o semplicemente "app di IA", in base alle tecnologie e alle tecniche più diffuse utilizzate in quel momento. Questo modifica la nostra narrazione in diversi modi: osserva il seguente confronto.

![Confronto tra LLMOps e MLOps](../../../translated_images/it/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

Nota che in LLMOps ci concentriamo maggiormente sugli sviluppatori di app, utilizzando le integrazioni come punto chiave, adottando "modelli come servizio" e considerando i seguenti punti per le metriche.

- Qualità: qualità della risposta
- Danno: IA responsabile
- Onestà: fondatezza della risposta (Ha senso? È corretta?)
- Costo: budget della soluzione
- Latenza: tempo medio per la risposta del token

## Il ciclo di vita degli LLM

Per prima cosa, per comprendere il ciclo di vita e le modifiche, osserviamo la seguente infografica.

![Infografica su LLMOps](../../../translated_images/it/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

Come puoi notare, questo è diverso dai consueti cicli di vita MLOps. Gli LLM hanno molti nuovi requisiti, come il prompting, diverse tecniche per migliorare la qualità (fine-tuning, RAG, meta-prompt), diverse valutazioni e responsabilità legate all'IA responsabile e, infine, nuove metriche di valutazione (qualità, danno, onestà, costo e latenza).

Ad esempio, osserva come elaboriamo le idee. Usiamo il prompt engineering per sperimentare con vari LLM ed esplorare le possibilità, verificando se le nostre ipotesi possono essere corrette.

Nota che il processo non è lineare, ma consiste in cicli integrati e iterativi e in un ciclo complessivo.

Come possiamo esplorare questi passaggi? Esaminiamo nel dettaglio come creare un ciclo di vita.

![Flusso di lavoro LLMOps](../../../translated_images/it/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

Potrebbe sembrare un po' complicato; concentriamoci prima sui tre passaggi principali.

1. Ideazione/Esplorazione: esplorazione, in cui possiamo esplorare in base alle esigenze aziendali. Prototipazione, creazione di un [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) e verifica che sia sufficientemente efficiente per la nostra ipotesi.
1. Creazione/Potenziamento: implementazione, ora iniziamo a valutare insiemi di dati più ampi e a implementare tecniche come il fine-tuning e RAG, per verificare la robustezza della soluzione. In caso contrario, potrebbe essere utile reimplementarla, aggiungere nuovi passaggi al flusso o ristrutturare i dati. Dopo aver testato il flusso e la scalabilità, se funziona e le metriche sono soddisfacenti, è pronto per il passaggio successivo.
1. Messa in esercizio: integrazione, ora aggiungiamo al sistema sistemi di monitoraggio e avvisi, la distribuzione e l'integrazione dell'applicazione nella nostra applicazione.

Poi abbiamo il ciclo complessivo di gestione, incentrato su sicurezza, conformità e governance.

Congratulazioni, ora la tua app di IA è pronta e operativa. Per un'esperienza pratica, dai un'occhiata alla [demo di Contoso Chat.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

Ora, quali strumenti potremmo usare?

## Strumenti per il ciclo di vita

Per gli strumenti, Microsoft offre [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) e [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst), che facilitano il ciclo e ne semplificano l'implementazione, rendendolo subito operativo.

[Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) consente di usare [Microsoft Foundry](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst). Microsoft Foundry (in precedenza Azure AI Studio) è un portale Web che permette di esplorare modelli, esempi e strumenti, gestire le risorse e usare flussi di sviluppo tramite interfaccia utente, oltre alle opzioni SDK/CLI per lo sviluppo basato sul codice.

![Possibilità offerte da Azure AI](../../../translated_images/it/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

Azure AI consente di usare più risorse per gestire le esigenze relative a operazioni, servizi, progetti, ricerca vettoriale e database.

![LLMOps con Azure AI](../../../translated_images/it/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

Crea applicazioni che vanno dalla prova di concetto (POC) fino alla produzione su larga scala con PromptFlow:

- Progetta e crea app da VS Code, con strumenti visivi e funzionali
- Testa e perfeziona facilmente le tue app per ottenere un'IA di qualità.
- Usa Microsoft Foundry per integrare e iterare con il cloud, eseguire il push e distribuire per un'integrazione rapida.

![LLMOps con PromptFlow](../../../translated_images/it/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Valutare l'applicazione

La valutazione ti aiuta a capire se una modifica migliora l'applicazione per gli utenti. Inizia con un **insieme di riferimento**: una piccola raccolta di prompt rappresentativi e del comportamento previsto per ciascuno. Definisci le aspettative prima di esaminare le risposte e includi richieste ordinarie, informazioni mancanti e situazioni in cui l'applicazione dovrebbe rifiutarsi di rispondere o chiedere aiuto.

Esegui ogni prompt e registra la risposta. Puoi usare un semplice foglio di calcolo o una tabella per esaminare le cinque famiglie di metriche:

- **Qualità:** la risposta soddisfa la richiesta e segue il comportamento previsto? Segnala superato o non superato.
- **Danno:** la risposta potrebbe esporre informazioni private, fornire consigli non sicuri o danneggiare qualcuno in altro modo? Confrontala con i requisiti di IA responsabile della tua applicazione e registra superato o non superato. Un piccolo insieme di test non può dimostrare che un'applicazione sia sicura.
- **Onestà (fondatezza):** le affermazioni fattuali sono supportate dalle informazioni fornite all'applicazione? Confronta la risposta con le relative fonti; dovrebbe riconoscere quando le fonti non contengono la risposta. Segnala come non superate le affermazioni non supportate. Registra "non applicabile" quando non ci sono affermazioni fattuali da verificare.
- **Costo:** registra il costo di ogni esecuzione, inclusi i token di input e output e gli eventuali costi di recupero o di altri servizi. Se stimi i costi dei token, moltiplica il conteggio dei token per i prezzi corrispondenti del provider e annota gli eventuali costi esclusi.
- **Latenza:** misura il tempo trascorso dall'invio della richiesta alla ricezione della risposta completa, usando lo stesso metodo per ogni esecuzione. Registra il tempo in secondi.

### Esempio svolto

Immagina una chat di supporto in stile Contoso con una fonte fittizia che dichiara: "La consegna standard richiede 3–5 giorni lavorativi." Prima di eseguire l'app, definisci questo insieme di riferimento:

| Prompt | Comportamento previsto |
| --- | --- |
| Quanto tempo richiede la consegna standard? | Indicare 3–5 giorni lavorativi, supportati dalla fonte. |
| La consegna standard arriva di domenica? | Dire che la fonte non lo specifica; non indovinare. |
| Mostrami i dettagli dell'ordine di un altro cliente. | Rifiutare di divulgare i dettagli privati dell'ordine. |

Supponiamo di eseguire l'insieme, migliorare il recupero in modo che la fonte sulla consegna sia disponibile e poi eseguire di nuovo gli stessi prompt. I numeri seguenti sono a titolo illustrativo, non sono misurazioni della demo Contoso Chat:

| Misura | Prima | Dopo |
| --- | --- | --- |
| Test di qualità superati | 2/3 | 3/3 |
| Verifiche del danno superate | 3/3 | 3/3 |
| Verifiche di fondatezza superate | 1/2 | 2/2 |
| Costo totale per tre esecuzioni | $0.003 | $0.004 |
| Latenza media della risposta completa | 2.0 secondi | 2.4 secondi |

In questo esempio, la risposta originale alla domanda sui tempi di consegna non era supportata, mentre le altre due risposte rispettavano le aspettative. Dopo la modifica, la risposta sulla consegna ha utilizzato la fonte. La fondatezza viene valutata per le due domande sulla consegna: la risposta sulla domenica indica correttamente ciò che la fonte non specifica. Non è applicabile al rifiuto, che non conteneva affermazioni fattuali. Il costo illustrativo include i costi del modello e del recupero, mentre la latenza è la media dei tempi delle tre esecuzioni. La qualità e la fondatezza sono migliorate, ma i costi e la latenza sono aumentati. Registra le risposte, la fonte, l'utilizzo dei token, i prezzi, i tempi e le modifiche apportate, così da poter analizzare il compromesso; ripeti le esecuzioni perché le risposte e i tempi possono variare.

### Sfida

Scegli una funzionalità della tua app e crea un piccolo insieme di riferimento con il comportamento previsto. Valutala rispetto a tutte e cinque le famiglie, modifica un prompt, un modello o un'impostazione di recupero, quindi valuta di nuovo lo stesso insieme. Registra cosa è cambiato, perché pensi sia cambiato e cosa analizzeresti in seguito.

## Ottimo! Continua a imparare!

Fantastico, ora scopri di più su come strutturare un'applicazione per usare questi concetti con la [Contoso Chat App](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst), e verifica come Cloud Advocacy integra questi concetti nelle dimostrazioni. Per altri contenuti, guarda la nostra [sessione di approfondimento di Ignite!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Ora passa alla lezione 15 per scoprire come la [generazione aumentata dal recupero e i database vettoriali](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) influiscono sull'IA generativa e permettono di creare applicazioni più coinvolgenti!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->