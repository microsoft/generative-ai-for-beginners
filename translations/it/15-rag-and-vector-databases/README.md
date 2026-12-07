# Generazione aumentata dal recupero (RAG) e database vettoriali

[![Generazione aumentata dal recupero (RAG) e database vettoriali](../../../translated_images/it/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

Nella lezione sulle applicazioni di ricerca, abbiamo imparato brevemente come integrare i propri dati nei modelli linguistici di grandi dimensioni (LLM). In questa lezione approfondiremo i concetti di ancoraggio dei dati nell'applicazione LLM, le meccaniche del processo e i metodi per archiviare i dati, inclusi sia gli embedding che il testo.

> **Video in arrivo**

## Introduzione

In questa lezione tratteremo i seguenti argomenti:

- Introduzione al RAG, cos'è e perché viene utilizzato nell'IA (intelligenza artificiale).

- Comprendere cosa sono i database vettoriali e crearne uno per la nostra applicazione.

- Un esempio pratico di come integrare il RAG in un'applicazione.

## Obiettivi di apprendimento

Al termine di questa lezione, sarai in grado di:

- Spiegare l'importanza del RAG nel recupero e nell'elaborazione dei dati.

- Configurare un'applicazione RAG e ancorare un LLM ai propri dati

- Integrare efficacemente il RAG e i database vettoriali nelle applicazioni LLM.

## Il nostro scenario: arricchire i nostri LLM con i nostri dati

In questa lezione vogliamo aggiungere i nostri appunti alla startup educativa, consentendo al chatbot di ottenere più informazioni sui diversi argomenti. Utilizzando gli appunti a disposizione, gli studenti potranno studiare meglio e comprendere i diversi temi, facilitando il ripasso in vista degli esami. Per creare il nostro scenario, useremo:

- `Azure OpenAI:` l'LLM che useremo per creare il nostro chatbot

- `AI for beginners' lesson on Neural Networks`: saranno i dati a cui ancoreremo il nostro LLM

- `Azure AI Search` e `Azure Cosmos DB:` database vettoriale per archiviare i nostri dati e creare un indice di ricerca

Gli utenti potranno creare quiz di esercitazione e flashcard di ripasso dai propri appunti e riassumerli in brevi panoramiche. Per iniziare, vediamo cos'è il RAG e come funziona:

## Generazione aumentata dal recupero (RAG)

Un chatbot basato su un LLM elabora i prompt degli utenti per generare risposte. È progettato per essere interattivo e coinvolgere gli utenti su un'ampia varietà di argomenti. Tuttavia, le sue risposte sono limitate dal contesto fornito e dai dati usati per il suo addestramento di base. Per esempio, la data limite delle conoscenze di GPT-4 è settembre 2021, il che significa che non conosce gli eventi avvenuti dopo tale periodo. Inoltre, i dati usati per addestrare gli LLM escludono informazioni riservate, come gli appunti personali o il manuale dei prodotti di un'azienda.

### Come funzionano i RAG (Generazione aumentata dal recupero)

![illustrazione che mostra come funzionano i RAG](../../../translated_images/it/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Supponiamo di voler distribuire un chatbot che crei quiz dai propri appunti: sarà necessario connetterlo alla base di conoscenze. È qui che il RAG viene in soccorso. I RAG funzionano nel modo seguente:

- **Base di conoscenze:** prima del recupero, questi documenti devono essere acquisiti e preelaborati, di solito suddividendo i documenti di grandi dimensioni in blocchi più piccoli, trasformandoli in embedding testuali e archiviandoli in un database.

- **Query dell'utente:** l'utente pone una domanda

- **Recupero:** quando un utente pone una domanda, il modello di embedding recupera informazioni pertinenti dalla nostra base di conoscenze per fornire ulteriore contesto, che verrà incorporato nel prompt.

- **Generazione aumentata:** l'LLM migliora la risposta basandosi sui dati recuperati. Questo consente di generare risposte basate non solo sui dati di preaddestramento, ma anche sulle informazioni pertinenti provenienti dal contesto aggiunto. I dati recuperati vengono utilizzati per arricchire le risposte dell'LLM. L'LLM restituisce quindi una risposta alla domanda dell'utente.

![Diagramma che mostra l'architettura RAG](../../../translated_images/it/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

Il RAG combina un retriever con un generatore: la query viene convertita in un vettore e confrontata con l'indice dei documenti per trovare blocchi di testo pertinenti; questi blocchi vengono quindi forniti come contesto a un LLM, che genera la risposta. Il retriever e il generatore possono usare modelli diversi; il RAG non richiede un transformer encoder-decoder.

I due approcci per implementare il RAG, secondo l'articolo proposto: [Generazione aumentata dal recupero per attività di NLP (elaborazione del linguaggio naturale) ad alta intensità di conoscenza](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst), sono:

- **_RAG-Sequence_** usa i documenti recuperati per prevedere la migliore risposta possibile a una query dell'utente

- **RAG-Token** usa i documenti per generare il token successivo, quindi li recupera per rispondere alla query dell'utente

### Perché usare i RAG? 

- **Ricchezza delle informazioni:** garantisce che le risposte testuali siano aggiornate e attuali. Migliora quindi le prestazioni nelle attività specifiche di un dominio, accedendo alla base di conoscenze interna.

- Riduce le allucinazioni utilizzando **dati verificabili** nella base di conoscenze per fornire contesto alle query degli utenti.

- È **conveniente** perché è più economico rispetto alla messa a punto di un LLM

## Creare una base di conoscenze

La nostra applicazione si basa sui nostri dati personali, cioè la lezione sulle reti neurali del programma didattico AI for Beginners.

### Database vettoriali

A differenza dei database tradizionali, un database vettoriale è un database specializzato, progettato per archiviare, gestire e cercare vettori incorporati. Archivia rappresentazioni numeriche dei documenti. Convertire i dati in embedding numerici semplifica la comprensione e l'elaborazione dei dati da parte del nostro sistema di IA.

Poiché gli LLM hanno un limite al numero di token di input, suddividiamo i documenti in blocchi prima di crearne gli embedding. Quando un utente pone una domanda, gli embedding più simili alla query identificano i blocchi di testo pertinenti, che vengono restituiti insieme al prompt. La suddivisione in blocchi riduce anche il numero di token passati all'LLM e può quindi ridurre i costi.

Alcuni database vettoriali molto diffusi sono Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant e DeepLake. Puoi creare un modello Azure Cosmos DB usando Azure CLI con il comando seguente:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### Dal testo agli embedding

Prima di archiviare i nostri dati, dovremo convertirli in embedding vettoriali. Se lavori con documenti di grandi dimensioni o testi lunghi, puoi suddividerli in blocchi in base alle query che prevedi. La suddivisione può essere eseguita a livello di frase o di paragrafo. Poiché la suddivisione ricava significati dalle parole circostanti, puoi aggiungere altro contesto a un blocco, per esempio inserendo il titolo del documento o includendo del testo prima o dopo il blocco. Puoi suddividere i dati come segue:

```python
def split_text(text, max_length, min_length):
    words = text.split()
    chunks = []
    current_chunk = []

    for word in words:
        current_chunk.append(word)
        if len(' '.join(current_chunk)) < max_length and len(' '.join(current_chunk)) > min_length:
            chunks.append(' '.join(current_chunk))
            current_chunk = []

    # If the last chunk didn't reach the minimum length, add it anyway
    if current_chunk:
        chunks.append(' '.join(current_chunk))

    return chunks
```

Una volta suddiviso il testo, possiamo crearne gli embedding usando diversi modelli. Tra i modelli utilizzabili ci sono word2vec, ada-002 di OpenAI, Azure Computer Vision e molti altri. La scelta del modello dipende dalle lingue utilizzate, dal tipo di contenuto codificato (testo/immagini/audio), dalle dimensioni dell'input che può codificare e dalla lunghezza dell'output dell'embedding.

Un esempio di testo convertito in embedding usando il modello `text-embedding-ada-002` di OpenAI è:
![un embedding della parola gatto](../../../translated_images/it/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Recupero e ricerca vettoriale

Quando un utente pone una domanda, il retriever la trasforma in un vettore usando il codificatore delle query, quindi cerca nell'indice di ricerca dei documenti i vettori pertinenti, correlati all'input. Una volta fatto, converte in testo sia il vettore di input che i vettori dei documenti e li passa all'LLM.

### Recupero

Il recupero avviene quando il sistema cerca rapidamente nell'indice i documenti che soddisfano i criteri di ricerca. L'obiettivo del retriever è ottenere i documenti che serviranno a fornire contesto e ad ancorare l'LLM ai tuoi dati.

Esistono diversi modi per effettuare ricerche nel nostro database, tra cui:

- **Ricerca per parole chiave** - usata per le ricerche testuali

- **Ricerca vettoriale** - converte i documenti dal testo in rappresentazioni vettoriali usando modelli di embedding, consentendo una **ricerca semantica** basata sul significato delle parole. Il recupero avviene interrogando i documenti le cui rappresentazioni vettoriali sono più vicine alla domanda dell'utente.

- **Ibrida** - una combinazione di ricerca per parole chiave e ricerca vettoriale.

Una difficoltà del recupero si presenta quando nel database non ci sono risposte simili alla query: il sistema restituisce allora le migliori informazioni che riesce a trovare. Tuttavia, puoi adottare strategie come impostare una distanza massima di pertinenza o usare la ricerca ibrida, che combina la ricerca per parole chiave con quella vettoriale. In questa lezione useremo la ricerca ibrida, una combinazione di ricerca vettoriale e per parole chiave. Archivieremo i dati in un dataframe con colonne contenenti i blocchi e i relativi embedding.

### Similarità vettoriale

Il retriever cercherà nel database di conoscenze gli embedding vicini tra loro, ovvero i vicini più prossimi, perché rappresentano testi simili. In questo scenario, quando un utente invia una query, questa viene prima convertita in embedding e poi confrontata con embedding simili. La misura più comune usata per confrontare la similarità vettoriale è la similarità coseno, basata sull'angolo tra due vettori.

Altre metriche che possiamo usare per misurare la similarità includono la distanza euclidea, ovvero la linea retta tra gli estremi dei vettori, e il prodotto scalare, che misura la somma dei prodotti degli elementi corrispondenti in due vettori.

### Indice di ricerca

Per effettuare il recupero, dovremo creare un indice di ricerca per la nostra base di conoscenze prima di avviare la ricerca. Un indice archivia i nostri embedding e può recuperare rapidamente i blocchi più simili, anche da un database di grandi dimensioni. Possiamo creare il nostro indice in locale usando:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Riordinamento

Dopo aver interrogato il database, potrebbe essere necessario ordinare i risultati dal più pertinente al meno pertinente. Un LLM di riordinamento utilizza l'apprendimento automatico per migliorare la pertinenza dei risultati della ricerca, ordinandoli dal più pertinente. Con Azure AI Search, il riordinamento viene eseguito automaticamente tramite un riordinatore semantico. Ecco un esempio di funzionamento del riordinamento usando i vicini più prossimi:

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

### Esercizio facoltativo: rifiutare le domande senza passaggi a supporto

L'indice qui sopra usa la distanza euclidea predefinita: **le distanze minori sono migliori**. `kneighbors` restituisce comunque i passaggi più vicini anche quando nessuno risponde alla domanda. Prova a impostare una distanza massima prima di usare quei passaggi:

1. Crea un insieme di calibrazione etichettato con diverse domande a cui i dati della lezione possono rispondere, come "Che tipo di classificazione esegue un percettrone?" e "Quali framework per reti neurali vengono trattati?", e diverse domande deliberatamente non supportate dai dati, come "Qual è la capitale del Giappone?" e "Come si prepara il pane a lievitazione naturale?" Controlla i passaggi di origine per confermare le etichette.
2. Crea un embedding per ogni domanda con `create_embeddings`, interroga `nbrs.kneighbors([query_vector])` e registra la distanza minima (`distances[0][0]`) insieme alla relativa etichetta. Confronta le distanze e scegli un valore massimo tra questi esempi etichettati; potrebbe esserci una sovrapposizione, quindi considera sia le domande supportate rifiutate sia quelle non supportate accettate.
3. Prova il valore massimo scelto su domande supportate e non supportate diverse da quelle usate per la calibrazione. Esamina i passaggi recuperati e confronta le decisioni con le etichette. Se i risultati sono scarsi, rivedi l'insieme di calibrazione e ripeti la valutazione su nuove domande messe da parte.
4. Come estensione del chatbot qui sotto, abbina ogni distanza restituita al relativo indice e includi solo i blocchi la cui distanza è **minore o uguale a** quella massima. Se nessun blocco supera il criterio, restituisci un messaggio come "I documenti forniti non contengono prove sufficienti per rispondere a questa domanda." prima di chiamare il modello. Altrimenti, usa come contesto solo i blocchi che superano il criterio.

La distanza è un'euristica, non una prova che un passaggio risponda a una domanda. Ricalibra la distanza massima se cambia il corpus o cambiano gli embedding; non riutilizzare una soglia calcolata con una metrica di distanza o similarità diversa.

## Mettere tutto insieme

L'ultimo passaggio consiste nell'aggiungere il nostro LLM per ottenere risposte ancorate ai nostri dati. Possiamo implementarlo come segue:

```python
user_input = "what is a perceptron?"

def chatbot(user_input):
    # Convert the question to a query vector
    query_vector = create_embeddings(user_input)

    # Find the most similar documents
    distances, indices = nbrs.kneighbors([query_vector])

    # add documents to query  to provide context
    history = []
    for index in indices[0]:
        history.append(flattened_df['chunks'].iloc[index])

    # combine the history and the user input
    history.append(user_input)

    # create a message object
    messages=[
        {"role": "system", "content": "You are an AI assistant that helps with AI questions."},
        {"role": "user", "content": "\n\n".join(history) }
    ]

    # use the Responses API to generate a response
    response = client.responses.create(
        model="gpt-5-mini",
        max_output_tokens=800,
        input=messages,
        store=False,
    )

    return response.output_text

chatbot(user_input)
```

## Valutare la nostra applicazione

### Metriche di valutazione

- Qualità delle risposte fornite, assicurandosi che sembrino naturali, scorrevoli e simili a quelle umane

- Solidità dei dati: valutare se la risposta è stata ricavata dai documenti forniti

- Pertinenza: valutare se la risposta corrisponde alla domanda posta ed è correlata ad essa

- Scorrevolezza - verificare se la risposta è grammaticalmente corretta

## Casi d'uso del RAG (Generazione aumentata dal recupero) e dei database vettoriali

Esistono molti casi d'uso in cui il RAG può migliorare la tua app, per esempio:

- Domande e risposte: ancorare una chat ai dati aziendali affinché i dipendenti possano usarla per porre domande.

- Sistemi di raccomandazione: creare un sistema che abbini gli elementi più simili, ad esempio film, ristoranti e molto altro.

- Servizi di chatbot: archiviare la cronologia delle chat e personalizzare la conversazione in base ai dati dell'utente.

- Ricerca di immagini basata su embedding vettoriali, utile per il riconoscimento delle immagini e il rilevamento delle anomalie.

## Riepilogo

Questa lezione ha trattato i fondamenti del RAG, dall'aggiunta di dati all'applicazione all'elaborazione di una query e alla generazione di una risposta. Framework come Semantic Kernel e LangChain possono aiutare a organizzare le pipeline di recupero. Se la tua applicazione ha bisogno di un agente che scelga quando recuperare informazioni o richiamare altri strumenti, continua con [Lezione 17: Creare agenti di IA](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), che utilizza Microsoft Agent Framework e Microsoft Foundry.

## Compito

Per continuare ad approfondire la generazione aumentata dal recupero (RAG), puoi:

- Creare un'interfaccia front-end per l'applicazione usando il framework che preferisci

- Usare un framework, LangChain o Semantic Kernel, e ricreare la tua applicazione.

Congratulazioni per aver completato la lezione 👏.

## L'apprendimento non si ferma qui, continua il percorso

Dopo aver completato questa lezione, visita la nostra [raccolta di apprendimento sull'IA generativa](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) per continuare ad ampliare le tue conoscenze sull'IA generativa!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->