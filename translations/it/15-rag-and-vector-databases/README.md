# Generazione aumentata tramite recupero (RAG) e database vettoriali

[![Generazione aumentata tramite recupero (RAG) e database vettoriali](../../../translated_images/it/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

Nella lezione sulle applicazioni di ricerca abbiamo imparato brevemente come integrare i propri dati nei modelli linguistici di grandi dimensioni (LLM). In questa lezione approfondiremo i concetti di ancoraggio dei dati nell'applicazione LLM, i meccanismi del processo e i metodi per archiviare i dati, inclusi sia gli embedding sia il testo.

> **Video in arrivo**

## Introduzione

In questa lezione tratteremo i seguenti argomenti:

- Un'introduzione a RAG: cos'è e perché viene usato nell'IA (intelligenza artificiale).

- Capire cosa sono i database vettoriali e crearne uno per la nostra applicazione.

- Un esempio pratico di integrazione di RAG in un'applicazione.

## Obiettivi di apprendimento

Al termine di questa lezione sarai in grado di:

- Spiegare l'importanza di RAG nel recupero e nell'elaborazione dei dati.

- Configurare un'applicazione RAG e ancorare un LLM ai propri dati

- Integrare efficacemente RAG e database vettoriali nelle applicazioni LLM.

## Il nostro scenario: arricchire i nostri LLM con i nostri dati

In questa lezione vogliamo aggiungere i nostri appunti alla startup nel settore dell'istruzione, in modo che il chatbot possa fornire più informazioni sui diversi argomenti. Usando gli appunti a nostra disposizione, gli studenti potranno studiare meglio e comprendere i vari temi, preparandosi più facilmente agli esami. Per realizzare il nostro scenario useremo:

- `Azure OpenAI:` l'LLM che useremo per creare il chatbot

- `AI for beginners' lesson on Neural Networks`: saranno i dati a cui ancoreremo il nostro LLM

- `Azure AI Search` e `Azure Cosmos DB:` un database vettoriale in cui archiviare i dati e creare un indice di ricerca

Gli utenti potranno creare quiz di esercitazione e schede di ripasso dai propri appunti e riassumerli in sintesi concise. Per iniziare, vediamo cos'è RAG e come funziona:

## Generazione aumentata tramite recupero (RAG)

Un chatbot basato su un LLM elabora i prompt degli utenti per generare risposte. È progettato per essere interattivo e coinvolgere gli utenti su un'ampia varietà di argomenti. Tuttavia, le sue risposte sono limitate dal contesto fornito e dai dati di addestramento iniziali. Per esempio, la conoscenza di GPT-4 si ferma a settembre 2021, quindi non include informazioni sugli eventi avvenuti dopo tale data. Inoltre, i dati usati per addestrare gli LLM non includono informazioni riservate, come appunti personali o il manuale dei prodotti di un'azienda.

### Come funzionano i sistemi RAG (Generazione aumentata tramite recupero) ?

![illustrazione che mostra il funzionamento dei sistemi RAG](../../../translated_images/it/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Supponiamo di voler implementare un chatbot che crei quiz dai propri appunti: occorre collegarlo alla base di conoscenza. È qui che interviene RAG. Il funzionamento di RAG è il seguente:

- **Base di conoscenza:** Prima del recupero, questi documenti devono essere acquisiti e preelaborati, in genere suddividendo i documenti più grandi in blocchi più piccoli, trasformandoli in embedding testuali e archiviandoli in un database.

- **Query dell'utente:** l'utente pone una domanda

- **Recupero:** Quando un utente pone una domanda, il modello di embedding recupera informazioni pertinenti dalla nostra base di conoscenza per fornire ulteriore contesto da includere nel prompt.

- **Generazione aumentata:** l'LLM migliora la risposta basandosi sui dati recuperati. In questo modo, la risposta generata non si basa solo sui dati di preaddestramento, ma anche sulle informazioni pertinenti del contesto aggiunto. I dati recuperati arricchiscono le risposte dell'LLM. L'LLM restituisce quindi una risposta alla domanda dell'utente.

![Diagramma che mostra l'architettura RAG](../../../translated_images/it/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG combina un sistema di recupero con un generatore: la query viene convertita in un vettore, confrontata con l'indice dei documenti per trovare blocchi di testo pertinenti e tali blocchi vengono forniti come contesto a un LLM, che genera la risposta. Il sistema di recupero e il generatore possono usare modelli diversi; RAG non richiede un trasformatore encoder-decoder.

I due approcci per implementare RAG secondo l'articolo proposto sono: [Generazione aumentata tramite recupero per (software di elaborazione del linguaggio naturale) intensivo in conoscenza](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst) sono:

- **_RAG-Sequence_** usare i documenti recuperati per prevedere la migliore risposta possibile a una query dell'utente

- **RAG-Token** usare i documenti per generare il token successivo e poi recuperarli per rispondere alla query dell'utente

### Perché usare i sistemi RAG? 

- **Ricchezza di informazioni:** garantisce che le risposte testuali siano aggiornate. Migliora quindi le prestazioni nelle attività specifiche di un dominio, accedendo alla base di conoscenza interna.

- Riduce le risposte inventate grazie all'uso di dati **verificabili** nella base di conoscenza, che forniscono contesto alle query degli utenti.

- È **conveniente** perché è più economico rispetto alla messa a punto di un LLM

## Creazione di una base di conoscenza

La nostra applicazione si basa sui nostri dati personali, ovvero la lezione sulle reti neurali del programma AI for Beginners.

### Database vettoriali

A differenza dei database tradizionali, un database vettoriale è un database specializzato progettato per archiviare, gestire e cercare vettori di embedding. Memorizza rappresentazioni numeriche dei documenti. Trasformare i dati in embedding numerici facilita la comprensione e l'elaborazione da parte del nostro sistema di IA.

Poiché gli LLM hanno un limite al numero di token di input, suddividiamo i documenti in blocchi prima di creare gli embedding. Quando un utente pone una domanda, gli embedding più simili alla query individuano i blocchi di testo pertinenti, che vengono restituiti insieme al prompt. La suddivisione in blocchi riduce anche il numero di token inviati all'LLM e, di conseguenza, può ridurre i costi.

Tra i database vettoriali più diffusi figurano Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant e DeepLake. È possibile creare un modello Azure Cosmos DB usando Azure CLI con il comando seguente:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### Dal testo agli embedding

Prima di archiviare i dati, dovremo convertirli in embedding vettoriali. Se lavori con documenti grandi o testi lunghi, puoi suddividerli in blocchi in base alle query previste. La suddivisione può avvenire a livello di frase o di paragrafo. Poiché il significato dei blocchi dipende dalle parole circostanti, puoi aggiungere ulteriore contesto a un blocco, per esempio aggiungendo il titolo del documento o includendo del testo precedente o successivo. Puoi suddividere i dati in blocchi come segue:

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

Una volta suddiviso il testo in blocchi, possiamo creare i relativi embedding usando diversi modelli. Tra i modelli disponibili figurano word2vec, ada-002 di OpenAI, Azure Computer Vision e molti altri. La scelta del modello dipende dalle lingue utilizzate, dal tipo di contenuto codificato (testo/immagini/audio), dalle dimensioni dell'input che può codificare e dalla lunghezza dell'output dell'embedding.

Un esempio di testo trasformato in embedding usando il modello di OpenAI `text-embedding-ada-002` è:
![un embedding della parola gatto](../../../translated_images/it/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Recupero e ricerca vettoriale

Quando un utente pone una domanda, il sistema di recupero la trasforma in un vettore usando il codificatore di query, quindi cerca nell'indice di ricerca dei documenti vettori pertinenti associati al testo di input. Al termine, converte in testo sia il vettore di input sia i vettori dei documenti e li passa all'LLM.

### Recupero

Il recupero avviene quando il sistema cerca rapidamente nell'indice i documenti che soddisfano i criteri di ricerca. L'obiettivo del sistema di recupero è trovare i documenti che forniranno contesto e ancoreranno l'LLM ai tuoi dati.

Esistono diversi metodi per eseguire ricerche nel nostro database, tra cui:

- **Ricerca per parole chiave** - usata per le ricerche testuali

- **Ricerca vettoriale** - converte i documenti da testo a rappresentazioni vettoriali usando modelli di embedding, consentendo una **ricerca semantica** basata sul significato delle parole. Il recupero avviene interrogando i documenti le cui rappresentazioni vettoriali sono più vicine alla domanda dell'utente.

- **Ibrida** - una combinazione di ricerca per parole chiave e ricerca vettoriale.

Una difficoltà del recupero si presenta quando nel database non esiste una risposta simile alla query: il sistema restituisce le informazioni migliori che riesce a trovare. Tuttavia, si possono usare strategie come impostare una distanza massima per determinare la pertinenza oppure ricorrere alla ricerca ibrida, che combina la ricerca per parole chiave e quella vettoriale. In questa lezione useremo la ricerca ibrida, una combinazione di ricerca vettoriale e per parole chiave. Archivieremo i dati in un dataframe con colonne contenenti i blocchi e i relativi embedding.

### Similarità vettoriale

Il sistema di recupero cercherà nella base di conoscenza gli embedding vicini tra loro, ovvero i vicini più prossimi, perché rappresentano testi simili. In questo scenario, quando un utente invia una query, questa viene prima trasformata in embedding e poi confrontata con embedding simili. La misura più comune per confrontare la similarità vettoriale è la similarità coseno, basata sull'angolo tra due vettori.

Altre metriche per misurare la similarità sono la distanza euclidea, ovvero la linea retta tra le estremità dei vettori, e il prodotto scalare, che misura la somma dei prodotti degli elementi corrispondenti di due vettori.

### Indice di ricerca

Per eseguire il recupero, dovremo creare un indice di ricerca per la nostra base di conoscenza prima di effettuare le ricerche. Un indice archivia gli embedding e può recuperare rapidamente i blocchi più simili anche da un database di grandi dimensioni. Possiamo creare l'indice localmente usando:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Riordinamento

Dopo aver interrogato il database, potrebbe essere necessario ordinare i risultati dal più al meno pertinente. Un LLM di riordinamento usa il machine learning per migliorare la pertinenza dei risultati di ricerca, ordinandoli da quelli più pertinenti. Con Azure AI Search, il riordinamento viene eseguito automaticamente tramite un riordinatore semantico. Ecco un esempio di riordinamento basato sui vicini più prossimi:

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

### Esercizio facoltativo: rifiutare le domande senza passaggi di supporto

L'indice qui sopra usa la distanza euclidea predefinita: **le distanze minori sono migliori**. `kneighbors` restituisce comunque i passaggi più vicini anche quando nessuno risponde alla domanda. Prova a impostare una distanza massima prima di usare questi passaggi:

1. Crea un insieme di calibrazione etichettato con diverse domande a cui è possibile rispondere usando i dati della lezione, ad esempio «Quale tipo di classificazione esegue un percettrone?» e «Quali framework per reti neurali vengono trattati?», e diverse domande volutamente non supportate, ad esempio «Qual è la capitale del Giappone?» e «Come si prepara il pane a lievitazione naturale?». Controlla i passaggi di origine per verificare le etichette.
2. Crea un embedding per ogni domanda con `create_embeddings`, usa come query `nbrs.kneighbors([query_vector])`e registra la distanza più vicina (`distances[0][0]`) insieme all'etichetta. Confronta le distanze e scegli un valore massimo in base a questi esempi etichettati; potrebbero sovrapporsi, quindi considera sia le domande supportate che vengono rifiutate, sia quelle non supportate che vengono accettate.
3. Verifica il valore massimo scelto su domande supportate e non supportate distinte, non usate per la calibrazione. Esamina i passaggi recuperati e confronta le decisioni con le etichette. Se i risultati sono insoddisfacenti, rivedi l'insieme di calibrazione e ripeti la valutazione su nuove domande tenute da parte.
4. Come estensione del chatbot qui sotto, associa ogni distanza restituita al relativo indice e includi solo i blocchi la cui distanza è **minore o uguale a** il valore massimo scelto. Se nessun blocco supera il criterio, prima di chiamare il modello restituisci un messaggio come «I documenti forniti non contengono elementi sufficienti per rispondere a questa domanda». Altrimenti, usa come contesto solo i blocchi che superano il criterio.

La distanza è un criterio euristico, non la prova che un passaggio risponda a una domanda. Ricalibra il valore massimo se cambiano il corpus o gli embedding; non riutilizzare una soglia basata su una metrica di distanza o similarità diversa.

## Mettiamo tutto insieme

L'ultimo passaggio consiste nell'aggiungere il nostro LLM, così da ottenere risposte ancorate ai nostri dati. Possiamo implementarlo come segue:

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
        model="gpt-6-luna",
        max_output_tokens=800,
        reasoning={"effort": "none"},
        input=messages,
        store=False,
    )

    return response.output_text

chatbot(user_input)
```

## Valutazione della nostra applicazione

### Metriche di valutazione

- Qualità delle risposte fornite: verificare che siano naturali, fluide e simili a quelle umane

- Solidità dei dati: valutare se la risposta è basata sui documenti forniti

- Pertinenza: valutare se la risposta corrisponde alla domanda e vi è attinente

- Fluidità: verificare se la risposta è grammaticalmente corretta

## Casi d'uso di RAG (Generazione aumentata tramite recupero) e database vettoriali

Esistono molti casi d'uso in cui RAG può migliorare la tua applicazione, ad esempio:

- Domande e risposte: ancorare una chat ai dati aziendali, così che i dipendenti possano usarla per porre domande.

- Sistemi di raccomandazione: creare un sistema che abbini gli elementi più simili, ad esempio film, ristoranti e molto altro.

- Servizi chatbot: archiviare la cronologia delle chat e personalizzare la conversazione in base ai dati dell'utente.

- Ricerca di immagini basata su embedding vettoriali, utile per il riconoscimento delle immagini e il rilevamento delle anomalie.

## Riepilogo

Questa lezione ha illustrato i concetti fondamentali di RAG, dall'aggiunta di dati all'applicazione fino all'elaborazione di una query e alla generazione di una risposta. Framework come Semantic Kernel e LangChain possono aiutare a organizzare le pipeline di recupero. Se la tua applicazione ha bisogno di un agente che scelga quando recuperare informazioni o chiamare altri strumenti, prosegui con [Lezione 17: Creare agenti di IA](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), che usa Microsoft Agent Framework e Microsoft Foundry.

## Compito

Per continuare a imparare la generazione aumentata tramite recupero (RAG) puoi realizzare:

- Crea un'interfaccia front-end per l'applicazione usando il framework che preferisci

- Usa un framework, LangChain o Semantic Kernel, e ricrea la tua applicazione.

Congratulazioni per aver completato la lezione 👏.

## Il percorso di apprendimento non finisce qui: continua il tuo viaggio

Dopo aver completato questa lezione, dai un'occhiata alla nostra [raccolta di corsi sulla IA generativa](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) per continuare ad approfondire le tue conoscenze sull'IA generativa!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->