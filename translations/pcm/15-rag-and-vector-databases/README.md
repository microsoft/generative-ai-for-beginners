# Retrieval Augmented Generation (RAG) and Vector Databases

[![Retrieval Augmented Generation (RAG) and Vector Databases](../../../translated_images/pcm/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

For di search applications lekshon, we learn small how to join your own data inside Large Language Models (LLMs). For dis lekshon, we go dive deeper inside di tins wey mean to ground your data for your LLM application, di way e dey work and di method dem to store data, including both embeddings and text.

> **Video Go Soon**

## Introduction

For dis lekshon, we go cover di following tins:

- Introduction to RAG, wetin e be and why dem dey use am for AI (artificial intelligence).

- Understand wetin vector databases be and how to create one for our application.

- One practical example on how to join RAG inside application.

## Learning Goals

After you don finish dis lekshon, you go fit:

- Explain why RAG important for data retrieval and processing.

- Set up one RAG application and ground LLM with your data

- Join RAG and vector databases well well for LLM applications.

## Our Scenario: improve our LLMs with our own data

For dis lekshon, we wan add our own notes inside education startup, wey go allow chatbot to get better information about different subjects. With di notes we get, learners go fit study better and understand di different topics, e go make am easy to revise for exams. To create our scenario, we go use:

- `Azure OpenAI:` di LLM we go use to create our chatbot

- `AI for beginners' lesson on Neural Networks`: dis na di data we go ground our LLM on

- `Azure AI Search` and `Azure Cosmos DB:` vector database to store our data and create search index

Users go fit create practice quizzes and revision flashcards from their notes and summarize those notes into small, clear overviews. To start, make we look wetin RAG be and how e dey work:

## Retrieval Augmented Generation (RAG)

One LLM powered chatbot dey process user prompts to generate answers. E design make e interactive and e dey talk with people for many different subjects. But e responses limited to di context wey e get and the foundational training data. For example, GPT-4 knowledge cutoff na September 2021, meaning say, e no sabi about tins wey happen after dat time. Di data wey dem use train LLMs no include things wey confidential like personal notes or company product manuals.

### How RAGs (Retrieval Augmented Generation) dey work

![drawing showing how RAGs work](../../../translated_images/pcm/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Suppose you wan run chatbot wey go create quizzes from your notes, you go need connection to knowledge base. Na there RAG come help. RAGs dey work like dis:

- **Knowledge base:** Before retrieval, dem need to put documents inside and preprocess am, normally e mean to break big documents into small parts, turn dem into text embedding and store am for database.

- **User Query:** user ask question

- **Retrieval:** When user ask question, embedding model go find relevant info from knowledge base to add more context wey go go inside prompt.

- **Augmented Generation:** LLM go improve di answer based on di data wey e get. E make response no just depend on pre-trained data, but also on relevant info from di added context. Di data wey dem find go use to boost di LLM responses. Then LLM go return answer to user question.

![Diagram showing RAG architecture](../../../translated_images/pcm/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG na combination of retriever and generator: di query go turn to vector, e go match against document index to find right text chunks, and those chunks go serve as context to LLM, wey go generate di answer. Di retriever and generator fit use different models; RAG no need encoder-decoder transformer.

Two ways to do RAG based on di paper: [Retrieval-Augmented Generation for Knowledge intensive NLP (natural language processing software) Tasks](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst) be:

- **_RAG-Sequence_** wey use retrieved documents to predict di best answer to user query

- **RAG-Token** wey use documents to generate next token, then retrieve dem to answer di user question

### Why you go use RAGs?

- **Information richness:** e make sure say text answers dey up to date and current. E improve performance for domain specific tasks by accessing internal knowledge base.

- E reduce fake info by using **verifiable data** inside knowledge base to answer user questions.

- E dey **cost effective** because e cheap pass to fine-tune LLM

## How to create knowledge base

Our app base on our personal data, like Neural Network lesson from AI for Beginners curriculum.

### Vector Databases

Vector database no be normal database, na special database wey dem design to store, manage and search embedded vectors. E dey store numerical way to represent documents. When we break data into numerical embeddings e easy for AI system to understand and process am.

Because LLMs dey get limit for input tokens, we dey divide documents into chunks before we embed am. When user ask question, embeddings wey resemble question go identify relevant text chunks, then dem go return am with prompt. Chunking reduce tokens wey go pass LLM and e fit reduce cost.

Some popular vector databases be Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant and DeepLake. You fit create Azure Cosmos DB model with Azure CLI using this command:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### From text to embeddings

Before we store our data, we go need change am to vector embeddings before e store inside database. If you dey work with big documents or long texts, you fit divide dem into chunks based on di queries wey you expect. Chunking fit be for sentence level or paragraph level. Because chunking dey take meaning from words around am, you fit add some other context give chunk, like di document title or some text before or after chunk. You fit chunk di data like dis:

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

After chunk, we fit embed our text using different embedding models. Some models include word2vec, ada-002 by OpenAI, Azure Computer Vision and many more. Choosen model go depend on di languages wey you dey use, type of content (text/images/audio), size of input, and length of embedding output.

Example of embedded text using OpenAI's `text-embedding-ada-002` model be:
![an embedding of the word cat](../../../translated_images/pcm/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Retrieval and Vector Search

When user ask question, retriever go convert am to vector using query encoder, e go then search inside our document search index for vectors wey relate to input. After dat, e go convert both input vector and document vectors to text and pass am go LLM.

### Retrieval

Retrieval na when system dey try quickly find documents from index wey fit match search criteria. Retriever goal be to get documents wey go give context and ground LLM for your data.

We get different ways to search for inside our database like:

- **Keyword search** - na wetin dem dey use for text searches

- **Vector search** - e convert documents from text to vector using embedding models, make semantic search possible using meaning of words. Retrieval go happen by searching documents wey vector representations close to user question.

- **Hybrid** - combination of both keyword and vector search.

One wahala for retrieval na when no similar answer dey for database about your query, system go then return best info wey e fit, but you fit use control like setting maximum distance for relevance or use hybrid search wey combine both keyword and vector search. For dis lekshon, we go use hybrid search, combination of both vector and keyword search. We go store our data inside dataframe with columns wey get chunks plus embeddings.

### Vector Similarity

Retriever go search knowledge database for embeddings wey close together—di nearest neighbors—because dem represent similar texts. For dis situation, when user submit query, e go first embed am then match am with similar embeddings. Most common way to check vector similarity na cosine similarity, wey dey based on angle between two vectors.

Other metrics we fit use to measure similarity include Euclidean distance, wey be straight line between vector endpoints, and dot product, wey measure sum of products of matching elements for two vectors.

### Search index

When we dey do retrieval, we need build search index for knowledge base before we begin search. Index go store our embeddings and quickly retrieve most similar chunks even when database big. We fit create our index on local machine using:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Re-ranking

After you query database, you fit need sort results from most relevant. Reranking LLM use Machine Learning to improve relevance of search results by ordering from most relevant first. With Azure AI Search, reranking dey done automatically using semantic reranker. Example of reranking with nearest neighbours:

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

## Bringing it all together

Final step na to add our LLM inside so that we fit get answers wey grounded on our data. We fit do am like dis:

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

## Evaluating our application

### Evaluation Metrics

- Quality of responses, make sure e sound natural, fluent and like human talk

- Groundedness of data: check if answer follow from supplied documents

- Relevance: check if answer match and relate to question wey user ask

- Fluency - if answer make grammatical sense

## Use Cases for using RAG (Retrieval Augmented Generation) and vector databases

Plenty different use cases exist where RAG fit improve your app, like:

- Question and Answering: ground your company data inside chat wey employees fit use to ask questions.

- Recommendation Systems: where you fit create system wey match most similar values like movies, restaurants and many more.

- Chatbot services: you fit store chat history and personalize conversation based on user data.

- Image search based on vector embeddings, useful for image recognition and anomaly detection.

## Summary

Dis lekshon talk about basics of RAG, from adding data to your app, to processing query and generating answer. Frameworks like Semantic Kernel and LangChain fit help organize retrieval pipelines. If your app need agent to decide when to retrieve info or call other tools, continue with [Lesson 17: Building AI agents](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), wey use Microsoft Agent Framework and Microsoft Foundry.

## Assignment

To continue your learning of Retrieval Augmented Generation (RAG) you fit build:

- Build front-end for application using any framework wey you like

- Use framework, either LangChain or Semantic Kernel, and recreate your app.

Congrats for finishing dis lekshon 👏.

## Learning no stop here, continue the Journey

After you finish dis lekshon, check our [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) to continue to improve your Generative AI knowledge!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->