# Creare applicazioni di ricerca

[![Introduzione all'IA generativa e ai modelli linguistici di grandi dimensioni](../../../translated_images/it/08-lesson-banner.8fff48c566dad08a.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/W0-nzXjOjr0?si=GcsqiTTvd7RKbo7V)

> > _Fai clic sull'immagine qui sopra per guardare il video di questa lezione_

Gli LLM non servono solo per i chatbot e la generazione di testo. È anche possibile creare applicazioni di ricerca usando gli embedding. Gli embedding sono rappresentazioni numeriche dei dati, note anche come vettori, e possono essere usati per la ricerca semantica dei dati.

In questa lezione, creerai un'applicazione di ricerca per la nostra startup nel settore dell'istruzione. La nostra startup è un'organizzazione senza scopo di lucro che offre istruzione gratuita agli studenti dei paesi in via di sviluppo. La nostra startup dispone di un gran numero di video di YouTube che gli studenti possono usare per imparare l'IA. La nostra startup vuole creare un'applicazione di ricerca che consenta agli studenti di cercare un video di YouTube digitando una domanda.

Ad esempio, uno studente potrebbe digitare "Cosa sono i Jupyter Notebook?" o "Che cos'è Azure ML?" e l'applicazione di ricerca restituirà un elenco di video di YouTube pertinenti alla domanda; meglio ancora, l'applicazione restituirà un link al punto del video in cui si trova la risposta.

## Introduzione

In questa lezione parleremo di:

- Ricerca semantica e ricerca per parole chiave.
- Cosa sono gli embedding testuali.
- Creazione di un indice di embedding testuali.
- Ricerca in un indice di embedding testuali.

## Obiettivi di apprendimento

Al termine di questa lezione, sarai in grado di:

- Distinguere la ricerca semantica dalla ricerca per parole chiave.
- Spiegare cosa sono gli embedding testuali.
- Creare un'applicazione che usa gli embedding per cercare dati.

## Perché creare un'applicazione di ricerca?

Creare un'applicazione di ricerca ti aiuterà a capire come usare gli embedding per cercare dati. Imparerai anche a creare un'applicazione di ricerca che gli studenti possano usare per trovare rapidamente informazioni.

La lezione include un indice di embedding delle trascrizioni dei video di YouTube del canale YouTube [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) di Microsoft. AI Show è un canale YouTube che insegna l'IA e il machine learning. L'indice di embedding contiene gli embedding di tutte le trascrizioni dei video di YouTube pubblicate fino a ottobre 2023. Userai l'indice di embedding per creare un'applicazione di ricerca per la nostra startup. L'applicazione di ricerca restituisce un link al punto del video in cui si trova la risposta. È un ottimo modo per consentire agli studenti di trovare rapidamente le informazioni di cui hanno bisogno.

Di seguito è riportato un esempio di query semantica per la domanda "si può usare RStudio con Azure ML?". Dai un'occhiata all'URL di YouTube: vedrai che contiene un timestamp che porta al punto del video in cui si trova la risposta.

![Query semantica per la domanda "si può usare RStudio con Azure ML?"](../../../translated_images/it/query-results.bb0480ebf025fac6.webp?WT.mc_id=academic-105485-koreyst)

## Che cos'è la ricerca semantica?

Forse ti starai chiedendo: che cos'è la ricerca semantica? La ricerca semantica è una tecnica di ricerca che usa la semantica, ovvero il significato delle parole in una query, per restituire risultati pertinenti.

Ecco un esempio di ricerca semantica. Supponiamo che tu voglia comprare un'auto: potresti cercare "l'auto dei miei sogni". La ricerca semantica capisce che non stai `dreaming` di un'auto, ma che vuoi comprare l'auto dei tuoi `ideal`. L'intenzione viene compresa e vengono restituiti risultati pertinenti. L'alternativa è `keyword search`, che cercherebbe letteralmente sogni sulle auto e spesso restituirebbe risultati non pertinenti.

## Cosa sono gli embedding testuali?

Gli [embedding testuali](https://en.wikipedia.org/wiki/Word_embedding?WT.mc_id=academic-105485-koreyst) sono una tecnica di rappresentazione del testo usata nell'[elaborazione del linguaggio naturale](https://en.wikipedia.org/wiki/Natural_language_processing?WT.mc_id=academic-105485-koreyst). Gli embedding testuali sono rappresentazioni numeriche semantiche del testo. Gli embedding vengono usati per rappresentare i dati in un modo facile da comprendere per una macchina. Esistono molti modelli per creare embedding testuali; in questa lezione ci concentreremo sulla generazione di embedding usando il modello di embedding di OpenAI.

Ecco un esempio: immagina che il testo seguente faccia parte della trascrizione di uno degli episodi del canale YouTube AI Show:

```text
Today we are going to learn about Azure Machine Learning.
```

Passeremmo il testo all'API di embedding di OpenAI, che restituirebbe l'embedding seguente, composto da 1536 numeri, ovvero un vettore. Ogni numero nel vettore rappresenta un aspetto diverso del testo. Per brevità, ecco i primi 10 numeri del vettore.

```python
[-0.006655829958617687, 0.0026128944009542465, 0.008792596869170666, -0.02446001023054123, -0.008540431968867779, 0.022071078419685364, -0.010703742504119873, 0.003311325330287218, -0.011632772162556648, -0.02187200076878071, ...]
```

## Come viene creato l'indice di embedding?

L'indice di embedding per questa lezione è stato creato con una serie di script Python. Gli script e le relative istruzioni si trovano nel [README](./scripts/README.md?WT.mc_id=academic-105485-koreyst) nella cartella 'scripts` di questa lezione. Non è necessario eseguire questi script per completare la lezione, perché l'indice di embedding è già disponibile.

Gli script eseguono le operazioni seguenti:

1. Viene scaricata la trascrizione di ogni video di YouTube nella playlist [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1).
2. Usando [OpenAI Functions](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/function-calling?WT.mc_id=academic-105485-koreyst), si tenta di estrarre il nome dell'oratore dai primi 3 minuti della trascrizione di YouTube. Il nome dell'oratore di ogni video viene salvato nell'indice di embedding denominato `embedding_index_3m.json`.
3. Il testo della trascrizione viene poi suddiviso in **segmenti di testo di 3 minuti**. Ogni segmento include circa 20 parole sovrapposte a quelle del segmento successivo, per assicurarsi che l'embedding del segmento non venga troncato e per fornire un contesto di ricerca migliore.
4. Ogni segmento di testo viene poi passato all'API Chat di OpenAI, che lo riassume in 60 parole. Anche il riepilogo viene salvato nell'indice di embedding `embedding_index_3m.json`.
5. Infine, il testo del segmento viene passato all'API di embedding di OpenAI. L'API restituisce un vettore di 1536 numeri che rappresentano il significato semantico del segmento. Il segmento e il vettore di embedding di OpenAI vengono salvati in un indice di embedding `embedding_index_3m.json`.

### Database vettoriali

Per semplicità, in questa lezione l'indice di embedding è salvato in un file JSON denominato `embedding_index_3m.json` e caricato in un DataFrame Pandas. In un ambiente di produzione, invece, l'indice di embedding verrebbe salvato in un database vettoriale come [Azure Cognitive Search](https://learn.microsoft.com/training/modules/improve-search-results-vector-search?WT.mc_id=academic-105485-koreyst), [Redis](https://cookbook.openai.com/examples/vector_databases/redis/readme?WT.mc_id=academic-105485-koreyst), [Pinecone](https://cookbook.openai.com/examples/vector_databases/pinecone/readme?WT.mc_id=academic-105485-koreyst) o [Weaviate](https://cookbook.openai.com/examples/vector_databases/weaviate/readme?WT.mc_id=academic-105485-koreyst), solo per citarne alcuni.

## Comprendere la similarità coseno

Abbiamo imparato cosa sono gli embedding testuali; il passo successivo è imparare a usarli per cercare dati e, in particolare, trovare gli embedding più simili a una determinata query usando la similarità coseno.

### Che cos'è la similarità coseno?

La similarità coseno è una misura della somiglianza tra due vettori; sentirai anche chiamarla `nearest neighbor search`. Per eseguire una ricerca basata sulla similarità coseno, devi _vettorizzare_ il testo della _query_ usando l'API di embedding di OpenAI. Poi, calcola la _similarità coseno_ tra il vettore della query e ogni vettore nell'indice di embedding. Ricorda che l'indice di embedding contiene un vettore per ogni segmento di testo delle trascrizioni di YouTube. Infine, ordina i risultati in base alla similarità coseno: i segmenti di testo con la similarità coseno più alta sono quelli più simili alla query.

Da un punto di vista matematico, la similarità coseno misura il coseno dell'angolo tra due vettori proiettati in uno spazio multidimensionale. Questa misura è utile perché, se due documenti sono distanti secondo la distanza euclidea a causa delle loro dimensioni, potrebbero comunque formare un angolo più piccolo tra loro e quindi avere una similarità coseno più alta. Per ulteriori informazioni sulle equazioni della similarità coseno, consulta [Similarità coseno](https://en.wikipedia.org/wiki/Cosine_similarity?WT.mc_id=academic-105485-koreyst).

## Creare la prima applicazione di ricerca

Ora impareremo a creare un'applicazione di ricerca usando gli embedding. L'applicazione consentirà agli studenti di cercare un video digitando una domanda. Restituirà un elenco di video pertinenti alla domanda e un link al punto del video in cui si trova la risposta.

Per questa soluzione, usa Python 3.12 o versioni successive; per un nuovo ambiente è consigliato Python 3.14.11. Segui la [guida alla configurazione locale](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) su Windows, macOS o Linux e installa i requisiti di questa lezione in un ambiente separato.

## Esercizio: creare un'applicazione di ricerca per consentire agli studenti

Abbiamo presentato la nostra startup all'inizio di questa lezione. Ora è il momento di consentire agli studenti di creare un'applicazione di ricerca per le loro valutazioni.

In questo esercizio creerai i servizi Azure OpenAI che verranno usati per creare l'applicazione di ricerca. Creerai i servizi Azure OpenAI seguenti. Per completare questo esercizio, ti servirà una sottoscrizione di Azure.

### Avviare Azure Cloud Shell

1. Accedi al [portale di Azure](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst).
2. Seleziona l'icona Cloud Shell nell'angolo in alto a destra del portale di Azure.
3. Seleziona **Bash** come tipo di ambiente.

#### Creare un gruppo di risorse

> In queste istruzioni useremo il gruppo di risorse denominato "semantic-video-search" in East US.
> Puoi cambiare il nome del gruppo di risorse, ma se modifichi la località delle risorse,
> controlla la [tabella di disponibilità dei modelli](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```shell
az group create --name semantic-video-search --location eastus
```

#### Creare una risorsa Azure OpenAI Service

Da Azure Cloud Shell, esegui il comando seguente per creare una risorsa Azure OpenAI Service.

```shell
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

#### Recuperare l'endpoint e le chiavi da usare in questa applicazione

Da Azure Cloud Shell, esegui i comandi seguenti per recuperare l'endpoint e le chiavi della risorsa Azure OpenAI Service.

```shell
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

#### Distribuire il modello di embedding di OpenAI

Da Azure Cloud Shell, esegui il comando seguente per distribuire il modello di embedding di OpenAI.

```shell
az cognitiveservices account deployment create \
    --name semantic-video-openai \
    --resource-group  semantic-video-search \
    --deployment-name text-embedding-3-small \
    --model-name text-embedding-3-small \
    --model-version "1"  \
    --model-format OpenAI \
    --sku-capacity 100 --sku-name "Standard"
```

## Soluzione

Apri il [notebook della soluzione](./python/aoai-solution.ipynb?WT.mc_id=academic-105485-koreyst) in GitHub Codespaces e segui le istruzioni nel notebook Jupyter.

Quando esegui il notebook, ti verrà chiesto di inserire una query. La casella di input sarà simile a questa:

![Casella di input in cui l'utente può inserire una query](../../../translated_images/it/notebook-search.1e320b9c7fcbb0bc.webp?WT.mc_id=academic-105485-koreyst)

## Ottimo lavoro! Continua a imparare

Dopo aver completato questa lezione, visita la nostra [raccolta di apprendimento sull'IA generativa](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) per approfondire le tue conoscenze sull'IA generativa!

Passa alla lezione 9, dove vedremo come [creare applicazioni per la generazione di immagini](../09-building-image-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->