# Esplorare e confrontare diversi LLM

[![Esplorare e confrontare diversi LLM](../../../translated_images/it/02-lesson-banner.ef94c84979f97f60.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/KIRUeDKscfI?si=8BHX1zvwzQBn-PlK)

> _Fai clic sull’immagine qui sopra per guardare il video di questa lezione_

Nella lezione precedente abbiamo visto come l’IA generativa stia cambiando il panorama tecnologico, come funzionano i Large Language Model (LLM) e come un’azienda, come la nostra startup, possa applicarli ai propri casi d’uso e crescere! In questo capitolo vogliamo confrontare diversi tipi di Large Language Model (LLM) per comprenderne i pro e i contro.

Il passo successivo nel percorso della nostra startup è esplorare l’attuale panorama degli LLM e capire quali siano adatti al nostro caso d’uso.

## Introduzione

Questa lezione tratterà:

- I diversi tipi di LLM presenti nell’attuale panorama.
- Come testare, perfezionare e confrontare diversi modelli per il tuo caso d’uso in Azure.
- Come distribuire un LLM.

## Obiettivi di apprendimento

Al termine di questa lezione, sarai in grado di:

- Selezionare il modello più adatto al tuo caso d’uso.
- Capire come testare, perfezionare e migliorare le prestazioni del tuo modello.
- Sapere come le aziende distribuiscono i modelli.

## Comprendere i diversi tipi di LLM

Gli LLM possono essere classificati in diversi modi, in base alla loro architettura, ai dati di addestramento e al caso d’uso. Comprendere queste differenze aiuterà la nostra startup a selezionare il modello più adatto allo scenario e a capire come testarne, perfezionarne e migliorarne le prestazioni.

Esistono molti tipi diversi di LLM; la scelta del modello dipende dall’uso che se ne intende fare, dai dati disponibili, da quanto si è disposti a pagare e da altri fattori.

A seconda che si voglia utilizzare i modelli per generare testo, audio, video o immagini e così via, si può scegliere un tipo di modello diverso.

- **Riconoscimento audio e vocale**. I modelli in stile Whisper sono ancora utili per il riconoscimento vocale generico, ma oggi le opzioni per la produzione includono anche modelli speech-to-text più recenti, come `gpt-4o-transcribe`, `gpt-4o-mini-transcribe` e le varianti con diarizzazione. Valuta la copertura linguistica, la diarizzazione, il supporto in tempo reale, la latenza e il costo per il tuo scenario. Scopri di più nella [documentazione di OpenAI sul riconoscimento vocale da testo](https://platform.openai.com/docs/guides/speech-to-text?WT.mc_id=academic-105485-koreyst).

- **Generazione di immagini**. DALL-E e Midjourney sono opzioni note per la generazione di immagini, ma le API per immagini di OpenAI attualmente si basano sui modelli GPT Image, come `gpt-image-2`, mentre Stable Diffusion, Imagen, Flux e altre famiglie di modelli sono anch’esse scelte comuni. Confronta l’aderenza ai prompt, il supporto alla modifica, il controllo dello stile, i requisiti di sicurezza e le licenze. Scopri di più nella [guida di OpenAI alla generazione di immagini](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst) e nel Capitolo 9 di questo programma.

- **Generazione di testo**. Oggi i modelli testuali comprendono modelli all’avanguardia, modelli di ragionamento, modelli più piccoli a bassa latenza e modelli con pesi aperti. Tra gli esempi attuali figurano i modelli OpenAI GPT-5.x, Anthropic Claude 4.x, Google Gemini 3.x, Meta Llama 4 e Mistral. Non scegliere basandoti solo sulla data di rilascio o sul prezzo: confronta la qualità per le attività da svolgere, la latenza, la finestra di contesto, l’uso degli strumenti, il comportamento in termini di sicurezza, la disponibilità regionale e il costo totale. Il [catalogo dei modelli di Microsoft Foundry](https://ai.azure.com/catalog?WT.mc_id=academic-105485-koreyst) è un buon punto di partenza per confrontare i modelli disponibili in Azure.

- **Multimodalità**. Molti modelli attuali possono elaborare contenuti diversi dal testo. Alcuni accettano input di immagini, audio o video; alcuni possono richiamare strumenti; e modelli specializzati possono generare immagini, audio o video. Per esempio, i modelli OpenAI attuali supportano input di testo e immagini, i modelli Gemini possono supportare input di testo, codice, immagini, audio e video a seconda della variante, mentre Llama 4 Scout e Maverick sono modelli multimodali nativi con pesi aperti. Prima di basare un flusso di lavoro su un modello, consulta sempre la relativa scheda per verificare quali modalità di input e output supporta.

Scegliendo un modello si ottengono alcune funzionalità di base, che però potrebbero non essere sufficienti. Spesso un’azienda dispone di dati specifici che deve in qualche modo fornire all’LLM. Esistono diversi approcci possibili, che approfondiremo nelle sezioni successive.

### Modelli di fondazione e LLM

Il termine Foundation Model è stato [coniato da ricercatori di Stanford](https://arxiv.org/abs/2108.07258?WT.mc_id=academic-105485-koreyst) e definito come un modello di IA che soddisfa alcuni criteri, quali:

- **Sono addestrati con l’apprendimento non supervisionato o auto-supervisionato**, ovvero su dati multimodali non etichettati, senza bisogno di annotazioni o etichette umane per il processo di addestramento.
- **Sono modelli molto grandi**, basati su reti neurali molto profonde, addestrate su miliardi di parametri.
- **Sono in genere pensati per fungere da «fondamento» per altri modelli**, ovvero possono essere utilizzati come punto di partenza per creare altri modelli basati su di essi, ad esempio tramite il fine-tuning.

![Modelli di fondazione e LLM](../../../translated_images/it/FoundationModel.e4859dbb7a825c94.webp?WT.mc_id=academic-105485-koreyst)

Fonte dell’immagine: [Guida essenziale ai Foundation Model e ai Large Language Model | di Babar M Bhatti | Medium
](https://thebabar.medium.com/essential-guide-to-foundation-models-and-large-language-models-27dab58f7404)

Per chiarire ulteriormente questa distinzione, prendiamo ChatGPT come esempio storico. Le prime versioni di ChatGPT utilizzavano GPT-3.5 come modello di fondazione. OpenAI ha poi usato dati specifici per le chat e tecniche di allineamento per creare una versione ottimizzata, con prestazioni migliori negli scenari conversazionali, come i chatbot. I servizi di IA moderni spesso distribuiscono le richieste tra diverse varianti di modelli, quindi il nome del servizio e quello del modello sottostante non sempre coincidono.

![Modello di fondazione](../../../translated_images/it/Multimodal.2c389c6439e0fc51.webp?WT.mc_id=academic-105485-koreyst)

Fonte dell’immagine: [2108.07258.pdf (arxiv.org)](https://arxiv.org/pdf/2108.07258.pdf?WT.mc_id=academic-105485-koreyst)

### Modelli con pesi aperti/open source e proprietari

Un altro modo per classificare gli LLM è in base al fatto che siano con pesi aperti, open source o proprietari.

I modelli open source e con pesi aperti rendono disponibili gli artefatti del modello per l’ispezione, il download o la personalizzazione, ma le relative licenze variano. Alcuni sono completamente open source, mentre altri sono modelli con pesi aperti soggetti a restrizioni d’uso. Possono essere utili quando un’azienda ha bisogno di maggiore controllo sulla distribuzione, sulla localizzazione dei dati, sui costi o sulla personalizzazione. Tuttavia, prima di utilizzarli in produzione, i team devono comunque esaminare i termini della licenza, i costi di erogazione, la manutenzione, gli aggiornamenti di sicurezza e la qualità della valutazione. Tra gli esempi figurano [Meta Llama 4](https://ai.meta.com/blog/llama-4-multimodal-intelligence/?WT.mc_id=academic-105485-koreyst), alcuni [modelli Mistral](https://docs.mistral.ai/models/overview?WT.mc_id=academic-105485-koreyst) e molti modelli ospitati su [Hugging Face](https://huggingface.co/models?WT.mc_id=academic-105485-koreyst).

I modelli proprietari sono di proprietà di un fornitore e ospitati da quest’ultimo. Spesso sono ottimizzati per l’uso in produzione gestita e possono offrire un supporto efficace, sistemi di sicurezza, integrazione con gli strumenti e scalabilità. Tuttavia, in genere i clienti non possono ispezionare o modificare i pesi del modello e devono esaminare i termini del fornitore relativi a privacy, conservazione dei dati, conformità e uso consentito. Tra gli esempi figurano i [modelli OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst), [Google Gemini](https://deepmind.google/models/gemini/pro/?WT.mc_id=academic-105485-koreyst) e [Anthropic Claude](https://platform.claude.com/docs/en/about-claude/models/overview?WT.mc_id=academic-105485-koreyst).

### Embedding, generazione di immagini e generazione di testo e codice

Gli LLM possono anche essere classificati in base all’output che generano.

Gli embedding sono una serie di modelli in grado di convertire il testo in una forma numerica, chiamata embedding, ovvero una rappresentazione numerica del testo in input. Gli embedding facilitano la comprensione, da parte delle macchine, delle relazioni tra parole o frasi e possono essere usati come input da altri modelli, come i modelli di classificazione o di clustering, che offrono prestazioni migliori sui dati numerici. I modelli di embedding sono spesso usati per l’apprendimento per trasferimento: si crea un modello per un’attività surrogata per la quale è disponibile una grande quantità di dati, quindi i pesi del modello (embedding) vengono riutilizzati per altre attività a valle. Un esempio di questa categoria è [embedding di OpenAI](https://platform.openai.com/docs/guides/embeddings?WT.mc_id=academic-105485-koreyst).

![Embedding](../../../translated_images/it/Embedding.c3708fe988ccf760.webp?WT.mc_id=academic-105485-koreyst)

I modelli di generazione di immagini sono modelli che generano immagini. Questi modelli sono spesso utilizzati per la modifica, la sintesi e la traduzione di immagini. I modelli di generazione di immagini vengono spesso addestrati su grandi insiemi di dati di immagini, come [LAION-5B](https://laion.ai/blog/laion-5b/?WT.mc_id=academic-105485-koreyst), e possono essere utilizzati per generare nuove immagini o modificare immagini esistenti con tecniche di riempimento, super-risoluzione e colorizzazione. Tra gli esempi figurano [i modelli GPT Image](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst), [i modelli Stable Diffusion](https://github.com/Stability-AI/generative-models?WT.mc_id=academic-105485-koreyst), e i modelli Imagen.

![Generazione di immagini](../../../translated_images/it/Image.349c080266a763fd.webp?WT.mc_id=academic-105485-koreyst)

I modelli di generazione di testo e codice sono modelli che generano testo o codice. Spesso vengono utilizzati per riassumere e tradurre testi e rispondere a domande. I modelli di generazione di testo sono generalmente addestrati su grandi insiemi di dati testuali, come [BookCorpus](https://www.cv-foundation.org/openaccess/content_iccv_2015/html/Zhu_Aligning_Books_and_ICCV_2015_paper.html?WT.mc_id=academic-105485-koreyst), e possono essere usati per generare nuovi testi o rispondere a domande. I modelli di generazione del codice, come [CodeParrot](https://huggingface.co/codeparrot?WT.mc_id=academic-105485-koreyst), sono spesso addestrati su grandi insiemi di dati di codice, come GitHub, e possono essere usati per generare nuovo codice o correggere bug nel codice esistente.

![Generazione di testo e codice](../../../translated_images/it/Text.a8c0cf139e5cc2a0.webp?WT.mc_id=academic-105485-koreyst)

### Encoder-Decoder e solo Decoder

Per parlare dei diversi tipi di architettura degli LLM, usiamo un’analogia.

Immagina che il tuo responsabile ti abbia assegnato il compito di scrivere un quiz per gli studenti. Hai due colleghi: uno si occupa di creare i contenuti e l’altro di rivederli.

Chi crea i contenuti è come un modello solo Decoder: può esaminare l’argomento, vedere ciò che hai già scritto e continuare a generare contenuti in base al contesto. È molto bravo a scrivere contenuti coinvolgenti e informativi, ma non è sempre la scelta migliore quando il compito consiste soltanto nel classificare, recuperare o codificare informazioni. Tra le famiglie di modelli solo Decoder figurano GPT e Llama.

Chi revisiona è come un modello solo Encoder: esamina il corso scritto e le risposte, individua le relazioni tra di essi e comprende il contesto, ma non è bravo a generare contenuti. Un esempio di modello solo Encoder è BERT.

Immagina che ci sia anche qualcuno in grado sia di creare sia di revisionare il quiz: questo è un modello Encoder-Decoder. Alcuni esempi sono BART e T5.

### Servizio e modello

Ora parliamo della differenza tra un servizio e un modello. Un servizio è un prodotto offerto da un provider di servizi cloud ed è spesso una combinazione di modelli, dati e altri componenti. Un modello è il componente centrale di un servizio ed è spesso un modello di fondazione, come un LLM.

I servizi sono spesso ottimizzati per l’uso in produzione e, grazie a un’interfaccia grafica, sono spesso più facili da usare dei modelli. Tuttavia, non sempre sono gratuiti e possono richiedere un abbonamento o un pagamento per poterli usare, in cambio dell’accesso alle apparecchiature e alle risorse del fornitore del servizio, con la possibilità di ottimizzare le spese e scalare facilmente. Un esempio di servizio è [Azure OpenAI Service](https://learn.microsoft.com/azure/ai-foundry/openai/overview?WT.mc_id=academic-105485-koreyst), che offre un piano tariffario a consumo: gli utenti pagano in proporzione all’utilizzo del servizio. Azure OpenAI Service offre inoltre sicurezza di livello aziendale e un framework di IA responsabile, oltre alle funzionalità dei modelli.

I modelli sono artefatti di reti neurali: parametri, pesi, architettura, tokenizer e configurazione di supporto. Per eseguire un modello localmente o in un ambiente privato occorrono hardware adeguato, un’infrastruttura per l’erogazione, strumenti di monitoraggio e una licenza compatibile, open source/con pesi aperti oppure commerciale. I modelli con pesi aperti, come Llama 4 o i modelli Mistral, possono essere ospitati autonomamente, ma richiedono comunque potenza di calcolo e competenze operative.

## Come testare e perfezionare diversi modelli per comprenderne le prestazioni in Azure

Dopo che il nostro team ha esplorato l’attuale panorama degli LLM e individuato alcuni candidati validi per i propri scenari, il passo successivo consiste nel testarli con i propri dati e carichi di lavoro. Si tratta di un processo iterativo, basato su esperimenti e misurazioni.
La maggior parte dei modelli menzionati nei paragrafi precedenti (modelli OpenAI, modelli con pesi aperti come Llama 4 e Mistral e modelli di Hugging Face) è disponibile in [Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst).

[Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry?WT.mc_id=academic-105485-koreyst), precedentemente Azure AI Studio/Azure AI Foundry, è una piattaforma Azure unificata per creare app e agenti di IA. Aiuta gli sviluppatori a gestire l’intero ciclo di vita, dalla sperimentazione e valutazione alla distribuzione, al monitoraggio e alla governance. Il catalogo dei modelli di Microsoft Foundry consente agli utenti di:

- Trovare nel catalogo il modello di fondazione desiderato, compresi i modelli venduti da Azure e quelli offerti da partner e provider della community. Gli utenti possono filtrare per attività, provider, licenza, opzione di distribuzione o nome.

![Catalogo dei modelli](../../../translated_images/it/AzureAIStudioModelCatalog.3cf8a499aa8ba031.webp?WT.mc_id=academic-105485-koreyst)

- Esaminare la scheda del modello, che include una descrizione dettagliata dell’uso previsto e dei dati di addestramento, esempi di codice e risultati di valutazione nella libreria interna delle valutazioni.

![Scheda del modello](../../../translated_images/it/ModelCard.598051692c6e400d.webp?WT.mc_id=academic-105485-koreyst)

- Confrontare i benchmark dei modelli e dei set di dati disponibili nel settore per valutare quale soddisfa meglio lo scenario aziendale, tramite il riquadro [Benchmark dei modelli](https://learn.microsoft.com/azure/ai-foundry/concepts/model-benchmarks?WT.mc_id=academic-105485-koreyst).

![Benchmark dei modelli](../../../translated_images/it/ModelBenchmarks.254cb20fbd06c03a.webp?WT.mc_id=academic-105485-koreyst)

- Eseguire il fine-tuning dei modelli supportati su dati di addestramento personalizzati per migliorarne le prestazioni in uno specifico carico di lavoro, sfruttando le funzionalità di sperimentazione e monitoraggio di Microsoft Foundry.

![Fine-tuning del modello](../../../translated_images/it/FineTuning.aac48f07142e36fd.webp?WT.mc_id=academic-105485-koreyst)

- Distribuire il modello originale pre-addestrato o la versione sottoposta a fine-tuning su un endpoint remoto di inferenza in tempo reale, utilizzando opzioni di distribuzione con risorse di calcolo gestite o serverless, affinché le applicazioni possano utilizzarlo.

![Distribuzione del modello](../../../translated_images/it/ModelDeploy.890da48cbd0bccdb.webp?WT.mc_id=academic-105485-koreyst)

> [!NOTE]
> Non tutti i modelli nel catalogo sono attualmente disponibili per il fine-tuning e/o la distribuzione con pagamento a consumo. Consulta la scheda del modello per informazioni sulle sue capacità e limitazioni.

## Migliorare i risultati degli LLM

Con il nostro team di startup abbiamo esplorato diversi tipi di LLM e una piattaforma cloud (Microsoft Foundry) che ci consente di confrontare diversi modelli, valutarli su dati di test, migliorarne le prestazioni e distribuirli su endpoint di inferenza.

Ma quando dovrebbero prendere in considerazione il fine-tuning di un modello invece di usarne uno preaddestrato? Esistono altri approcci per migliorare le prestazioni di un modello su carichi di lavoro specifici?

Un'azienda può adottare diversi approcci per ottenere da un LLM i risultati di cui ha bisogno. Quando si distribuisce un LLM in produzione, è possibile scegliere modelli diversi con vari livelli di addestramento, complessità, costo e qualità. Ecco alcuni approcci:

- **Prompt engineering con contesto**. L'idea è fornire un contesto sufficiente nel prompt per assicurarsi di ottenere le risposte desiderate.

- **Retrieval Augmented Generation, RAG**. I tuoi dati potrebbero trovarsi, ad esempio, in un database o in un endpoint web. Per assicurarti che questi dati, o una loro parte, vengano inclusi al momento dell'invio del prompt, puoi recuperare i dati pertinenti e inserirli nel prompt dell'utente.

- **Modello sottoposto a fine-tuning**. In questo caso, hai addestrato ulteriormente il modello sui tuoi dati, rendendolo più preciso e reattivo alle tue esigenze, ma il processo potrebbe essere costoso.

![Distribuzione degli LLM](../../../translated_images/it/Deploy.18b2d27412ec8c02.webp?WT.mc_id=academic-105485-koreyst)

Fonte dell'immagine: [Four Ways that Enterprises Deploy LLMs | Fiddler AI Blog](https://www.fiddler.ai/blog/four-ways-that-enterprises-deploy-llms?WT.mc_id=academic-105485-koreyst)

### Prompt engineering con contesto

Gli LLM preaddestrati funzionano molto bene per le attività generiche di elaborazione del linguaggio naturale, anche se li si interroga con un prompt breve, come una frase da completare o una domanda: il cosiddetto apprendimento “zero-shot”.

Tuttavia, più l'utente riesce a inquadrare la propria richiesta con una domanda dettagliata ed esempi – il contesto – più la risposta sarà accurata e vicina alle sue aspettative. In questo caso, parliamo di apprendimento “one-shot” se il prompt include un solo esempio e di “few-shot learning” se ne include più di uno.
Il prompt engineering con contesto è l'approccio più conveniente da cui iniziare.

### Retrieval Augmented Generation (RAG)

Gli LLM hanno il limite di poter usare solo i dati utilizzati durante il loro addestramento per generare una risposta. Ciò significa che non conoscono i fatti avvenuti dopo il processo di addestramento e non possono accedere a informazioni non pubbliche (come i dati aziendali).
Questo limite può essere superato tramite RAG, una tecnica che arricchisce il prompt con dati esterni sotto forma di blocchi di documenti, tenendo conto dei limiti di lunghezza del prompt. Questa tecnica è supportata da strumenti di database vettoriali (come [Azure Vector Search](https://learn.microsoft.com/azure/search/vector-search-overview?WT.mc_id=academic-105485-koreyst)), che recuperano blocchi utili da diverse origini dati predefinite e li aggiungono al contesto del prompt.

Questa tecnica è molto utile quando un'azienda non dispone di dati, tempo o risorse sufficienti per sottoporre un LLM a fine-tuning, ma desidera comunque migliorarne le prestazioni su un carico di lavoro specifico e ridurre il rischio di risposte allucinate, obsolete o non supportate.

### Modello sottoposto a fine-tuning

Il fine-tuning è un processo che sfrutta l'apprendimento per trasferimento per “adattare” il modello a un'attività a valle o per risolvere un problema specifico. A differenza del few-shot learning e di RAG, genera un nuovo modello con pesi e bias aggiornati. Richiede un insieme di esempi di addestramento costituiti da un singolo input (il prompt) e dal relativo output (il completamento).
Questo sarebbe l'approccio preferibile se:

- **Si usano modelli più piccoli e specifici per un'attività**. Un'azienda desidera sottoporre a fine-tuning un modello più piccolo per un'attività circoscritta, anziché inviare ripetutamente prompt a un modello frontier più grande, ottenendo così una soluzione più rapida e conveniente.

- **La latenza è un fattore importante**. La latenza è importante per un caso d'uso specifico, quindi non è possibile usare prompt molto lunghi oppure il numero di esempi da cui il modello dovrebbe apprendere non rientra nei limiti di lunghezza del prompt.

- **Si vuole adattare un comportamento stabile**. Un'azienda dispone di molti esempi di alta qualità e desidera che il modello segua con coerenza uno schema di attività, un formato di output, un tono o uno stile specifico del dominio. Se il problema principale riguarda fatti aggiornati o conoscenze private che cambiano spesso, usa RAG invece di affidarti soltanto al fine-tuning.

### Modello addestrato

Addestrare un LLM da zero è senza dubbio l'approccio più difficile e complesso da adottare, poiché richiede enormi quantità di dati, personale qualificato e una potenza di calcolo adeguata. Questa opzione dovrebbe essere presa in considerazione solo nel caso in cui un'azienda abbia un caso d'uso specifico del dominio e una grande quantità di dati incentrati su quel dominio.

## Verifica delle conoscenze

Quale potrebbe essere un buon approccio per migliorare i risultati di completamento di un LLM?

1. Prompt engineering con contesto
1. RAG
1. Modello sottoposto a fine-tuning

R: Tutti e tre possono essere utili. Inizia con il prompt engineering e il contesto per ottenere miglioramenti rapidi e usa RAG quando il modello ha bisogno di fatti aggiornati o di dati aziendali privati. Scegli il fine-tuning quando disponi di un numero sufficiente di esempi di alta qualità e hai bisogno che il modello segua con coerenza un'attività, un formato, un tono o uno schema specifico del dominio.

## 🚀 Sfida

Approfondisci come puoi [usare RAG](https://learn.microsoft.com/azure/search/retrieval-augmented-generation-overview?WT.mc_id=academic-105485-koreyst) per la tua azienda.

## Ottimo lavoro, continua a imparare

Dopo aver completato questa lezione, visita la nostra [raccolta di contenuti didattici sull'IA generativa](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) per approfondire le tue conoscenze sull'IA generativa!

Passa alla lezione 3, dove vedremo come [sviluppare in modo responsabile con l'IA generativa](../03-using-generative-ai-responsibly/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->