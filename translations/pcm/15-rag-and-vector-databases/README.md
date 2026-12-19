# Retrieval Augmented Generation (RAG) and Vector Databases

[![Retrieval Augmented Generation (RAG) and Vector Databases](../../../translated_images/pcm/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

For di lesson about search applications, we quickly learn how to add your own data inside Large Language Models (LLMs). For dis lesson, we go look more deeply into how to ground your data inside your LLM application, how di process dey work and how to store data, including embeddings and text.

> **Video Go Come Soon**

## Introduction

For dis lesson, we go cover dis things:

- Introduction to RAG, wetin e be and why dem dey use am for AI (artificial intelligence).

- Understanding wetin vector databases be and how to create one for our application.

- Practical example of how to add RAG inside an application.

## Learning Goals

After you finish dis lesson, you go fit:

- Explain why RAG dey important for retrieving and processing data.

- Set up RAG application and ground LLM with your data

- Add RAG and vector databases well-well inside LLM applications.

## Our Scenario: make our LLMs better with our own data

For dis lesson, we wan add our own notes to di education startup, so di chatbot fit get more information about different subjects. With di notes we get, learners go fit study better and understand different topics, so e go easier for dem to revise for their exams. To create our scenario, we go use:

- `Azure OpenAI:` di LLM we go use to create our chatbot

- `AI for beginners' lesson on Neural Networks`: na dis data we go use to ground our LLM

- `Azure AI Search` and `Azure Cosmos DB:` vector database to store our data and create search index

Users go fit create practice quizzes and revision flashcards from their notes, and summarize di notes into short overviews. To start, make we look wetin RAG be and how e dey work:

## Retrieval Augmented Generation (RAG)

Chatbot wey LLM dey power go process user prompts to generate answers. Dem design am to interact with users and e fit discuss plenty different topics. But di answers e give dey limited to di context we provide and di data wey e learn from during training. For example, GPT-4 knowledge cutoff na September 2021, meaning say e no sabi wetin happen after dat time. Plus, di data dem use train LLMs no include confidential information like personal notes or company product manual.

### How RAGs (Retrieval Augmented Generation) dey work

![drawing wey dey show how RAGs dey work](../../../translated_images/pcm/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Suppose say you wan launch chatbot wey dey create quizzes from your notes, you go need connect am to knowledge base. Na here RAG dey help. RAG dey work like dis:

- **Knowledge base:** Before retrieval, dem need bring these documents inside and preprocess dem. Most times, dem dey break big documents into smaller chunks, change dem into text embeddings, then store dem inside database.

- **User Query:** di user ask question

- **Retrieval:** When user ask question, di embedding model go retrieve useful information from our knowledge base to add more context wey go enter di prompt.

- **Augmented Generation:** di LLM go improve its answer based on di data wey dem retrieve. Dis means di answer no go come only from data wey dem use train am before, but e go also include useful information from di context wey dem add. Dem dey use di retrieved data to improve di LLM answers. Di LLM go then answer di user question.

![Diagram wey dey show RAG architecture](../../../translated_images/pcm/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG join retriever with generator: dem go change di query into vector, match am against di document index to find useful text chunks, then give those chunks to LLM as context, and e go generate answer. Di retriever and generator fit use different models; RAG no require encoder-decoder transformer.

Two ways to implement RAG according to di paper wey dem propose: [Retrieval-Augmented Generation for Knowledge intensive NLP (natural language processing software) Tasks](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst) na:

- **_RAG-Sequence_** use retrieved documents to predict di best answer for user query

- **RAG-Token** use documents to generate di next token, then retrieve dem to answer di user query

### Why you go use RAGs? 

- **Plenty useful information:** e dey make sure say text answers dey current and up to date. So e dey improve performance for tasks wey need special knowledge by checking di internal knowledge base.

- E dey reduce fake information by using **data wey you fit verify** inside di knowledge base to give context to user questions.

- E dey **save money** because e dey cost less than fine-tuning LLM

## Creating knowledge base

Our application dey use our personal data, wey be di Neural Network lesson from di AI for Beginners curriculum.

### Vector Databases

Vector database no be like normal database; na special database wey dem design to store, manage and search embedded vectors. E dey store documents as numbers. When dem change data into numerical embeddings, e dey easier for our AI system to understand and process am.

Because LLMs get limit to how many input tokens dem fit take, we dey split documents into chunks before we embed dem. When user ask question, di embeddings wey resemble di query pass go identify di useful text chunks, and dem go return am together with di prompt. Chunking dey reduce di number of tokens wey dem send to LLM too, so e fit reduce cost.

Some popular vector databases na Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant and DeepLake. You fit create Azure Cosmos DB model with Azure CLI using dis command:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### From text to embeddings

Before we store our data, we go need change am to vector embeddings before we put am inside database. If you dey work with big documents or long texts, you fit split dem into chunks based on di questions wey you expect. You fit chunk dem at sentence level or paragraph level. Since chunking dey get meaning from di words around each chunk, you fit add some extra context to am, for example, add di document title or include some text before or after di chunk. You fit chunk di data like dis:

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

After we don chunk am, we fit embed our text with different embedding models. Some models wey you fit use na: word2vec, ada-002 by OpenAI, Azure Computer Vision and plenty others. Di model wey you choose go depend on di languages wey you dey use, di kind of content wey dem encode (text/images/audio), di size of input wey e fit encode and di length of di embedding output.

Example of embedded text wey use OpenAI `text-embedding-ada-002` model na:
![embedding of di word cat](../../../translated_images/pcm/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Retrieval and Vector Search

When user ask question, di retriever go change am into vector with di query encoder, then e go search our document search index for useful vectors inside documents wey relate to di input. After dat, e go change both di input vector and document vectors into text, then send am through di LLM.

### Retrieval

Retrieval happen when di system try find documents from di index wey match di search requirements, and do am quickly. Di retriever goal na to find documents wey dem go use to give context and ground di LLM with your data.

Plenty ways dey to search inside our database, like:

- **Keyword search** - dem dey use am to search text

- **Vector search** - e dey change documents from text into vector representations with embedding models, so e fit do **semantic search** wey dey use di meaning of words. Dem go do retrieval by searching documents wey their vector representations dey closest to di user question.

- **Hybrid** - na combination of keyword search and vector search.

One challenge with retrieval na when database no get response wey resemble di query. Di system go return di best information wey e fit find, but you fit use methods like setting di maximum distance for relevance or using hybrid search wey join keyword and vector search. For dis lesson, we go use hybrid search, wey combine vector search and keyword search. We go store our data inside dataframe with columns wey contain di chunks and embeddings.

### Vector Similarity

Di retriever go search di knowledge database for embeddings wey dey close to one another—the nearest neighbors—because dem represent similar texts. For dis scenario, when user send query, dem go first embed am and then match am with similar embeddings. Di measurement wey dem dey use pass to compare vector similarity na cosine similarity, wey dey depend on di angle between two vectors.

Other measurements we fit use to check similarity include Euclidean distance, wey be di straight line between vector endpoints, and dot product, wey dey measure di total of di products of matching elements inside two vectors.

### Search index

When we dey do retrieval, we go need build search index for our knowledge base before we search. Index go store our embeddings and fit quickly retrieve di chunks wey resemble each other pass, even inside big database. We fit create our index locally with:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Re-ranking

After you don search di database, you fit need arrange di results from di most useful one. Reranking LLM dey use Machine Learning to make search results more useful by arranging dem from di most relevant. If you use Azure AI Search, semantic reranker go do reranking automatically for you. Example of how reranking dey work with nearest neighbours:

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

### Optional exercise: reject questions wey no get supporting passages

Di index above dey use default Euclidean distance: **smaller distance better**. `kneighbors` e still dey return di nearest passages even when none of dem answer di question. Try set maximum distance before you use those passages:

1. Create labelled calibration set with some questions wey di lesson data fit answer, like "What kind of classification does a perceptron perform?" and "Which neural network frameworks are discussed?", and some questions wey di data no support on purpose, like "What is the capital of Japan?" and "How do I bake sourdough bread?" Check di source passages to make sure di labels correct.
2. Embed each question with `create_embeddings`, query `nbrs.kneighbors([query_vector])`, and write down di nearest distance (`distances[0][0]`) together with its label. Compare di distances and choose maximum based on these labelled examples; some fit overlap, so check both supported questions wey dem reject and unsupported questions wey dem accept.
3. Test di maximum wey you choose with different supported and unsupported questions wey you no use for calibration. Check di passages wey retrieval bring back and compare di decisions with di labels. If di results no good, check di calibration set again and test with new questions wey you hold back.
4. To extend di chatbot below, match each returned distance with its index and include only chunks wey their distance dey **less than or equal to** your maximum. If no chunk pass, return message like "There is insufficient evidence in the provided documents to answer this question." before you call di model. Otherwise, use only di chunks wey pass as context.

Distance na only estimate; e no prove say passage answer question. Set di maximum again if di corpus or embeddings change; no use threshold from different distance or similarity measurement.

## Put everything together

Di last step na to add our LLM so e fit give answers wey dey grounded in our data. We fit do am like dis:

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

## Evaluating our application

### Evaluation Metrics

- Check di quality of di answers wey dem provide, make sure say dem sound natural, smooth and human-like

- How well di data ground di answer: check whether di answer come from di documents wey dem provide

- Relevance: check whether di answer match and relate to di question dem ask

- Fluency - check whether di answer make grammatical sense

## Ways to use RAG (Retrieval Augmented Generation) and vector databases

Plenty different ways dey wey RAG fit improve your app, like:

- Question and Answering: ground your company data inside chat wey employees fit use to ask questions.

- Recommendation Systems: create system wey match di most similar things, like movies, restaurants and plenty more.

- Chatbot services: store chat history and personalize di conversation based on user data.

- Image search wey dey use vector embeddings, useful for image recognition and finding unusual things.

## Summary

For dis lesson, we cover di basics of RAG, from adding data to your application to processing query and generating answer. Frameworks like Semantic Kernel and LangChain fit help organize retrieval pipelines. If your application need agent wey go choose when to retrieve information or call other tools, continue with [Lesson 17: Building AI agents](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), wey dey use Microsoft Agent Framework and Microsoft Foundry.

## Assignment

To continue learning about Retrieval Augmented Generation (RAG) you fit build:

- Build front-end for di application with framework wey you choose

- Use framework, either LangChain or Semantic Kernel, and recreate your application.

Congratulations say you don finish di lesson 👏.

## Learning no stop here, continue di Journey

After you finish dis lesson, check [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) to continue improving your knowledge of Generative AI!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->