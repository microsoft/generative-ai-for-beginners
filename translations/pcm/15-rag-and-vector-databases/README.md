# Retrieval Augmented Generation (RAG) and Vector Databases

[![Retrieval Augmented Generation (RAG) and Vector Databases](../../../translated_images/pcm/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

For the search applications lesson, we learn small-small how to put your own data inside Large Language Models (LLMs). For this lesson, we go deeper into how to ground your data inside your LLM application, how the process dey work and the ways to store data, including embeddings and text.

> **Video go soon come**

## Introduction

For this lesson, we go cover these things:

- Introduction to RAG, wetin e be and why people dey use am for AI (artificial intelligence).

- Understanding wetin vector databases be and how to create one for our application.

- Practical example of how to add RAG inside an application.

## Learning Goals

After you don finish this lesson, you go fit:

- Explain why RAG dey important for data retrieval and processing.

- Set up RAG application and ground LLM with your data

- Use RAG and vector databases well-well for LLM applications.

## Our Scenario: making our LLMs better with our own data

For this lesson, we wan add our own notes inside the education startup, so the chatbot go fit get more information about different subjects. With the notes we get, learners go fit study better and understand different topics, so e go easy for them to prepare for their examinations. To create our scenario, we go use:

- `Azure OpenAI:` the LLM we go use to create our chatbot

- `AI for beginners' lesson on Neural Networks`: na this data we go use ground our LLM

- `Azure AI Search` and `Azure Cosmos DB:` vector database to store our data and create search index

Users go fit create practice quizzes and revision flashcards from their notes, and summarize the notes into short overviews. To start, make we see wetin RAG be and how e dey work:

## Retrieval Augmented Generation (RAG)

Chatbot wey LLM power dey process user prompts to generate responses. Dem design am to interact with people and engage with users on plenty topics. But e fit only respond based on the context wey dem give am and the data wey dem use train am originally. For example, GPT-4 knowledge cutoff na September 2021, wey mean say e no get knowledge about events wey happen after that time. Plus, the data wey dem use train LLMs no include confidential information like personal notes or product manual for company.

### How RAGs (Retrieval Augmented Generation) dey work

![drawing wey show how RAGs dey work](../../../translated_images/pcm/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Make we say you wan launch chatbot wey dey create quizzes from your notes, you go need connection to the knowledge base. Na here RAG dey come help. RAGs dey work like this:

- **Knowledge base:** Before dem retrieve these documents, dem need to put am inside the system and preprocess am, usually by breaking big documents into smaller chunks, changing them to text embeddings and storing them inside database.

- **User Query:** user ask question

- **Retrieval:** When user ask question, the embedding model dey retrieve useful information from our knowledge base to give more context wey dem go add inside the prompt.

- **Augmented Generation:** the LLM dey improve the response based on the data wey dem retrieve. This one make the response no depend only on the data wey dem use train am, e also fit use useful information from the context wey dem add. Dem dey use the retrieved data to improve the LLM responses. The LLM go then answer the user's question.

![Diagram wey show RAG architecture](../../../translated_images/pcm/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG dey join retriever with generator: dem dey change the query to vector, compare am with the document index to find useful text chunks, then dem dey give those chunks to the LLM as context, and the LLM dey generate the response. The retriever and generator fit use different models; RAG no need encoder-decoder transformer.

Two ways to implement RAG according to the paper wey dem propose: [Retrieval-Augmented Generation for Knowledge intensive NLP (natural language processing software) Tasks](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst) na:

- **_RAG-Sequence_** use retrieved documents to predict the best answer for user query

- **RAG-Token** use documents to generate the next token, then retrieve them to answer the user's query

### Why you go use RAGs?

- **Plenty information:** e make sure say text responses dey up to date and current. Because of this, e dey improve how the system dey do domain-specific work by checking the internal knowledge base.

- E dey reduce fabrication by using **data wey person fit verify** inside the knowledge base to give context for user queries.

- E dey **save money** because e dey cheaper than fine-tuning LLM

## Creating a knowledge base

Our application dey use our personal data, that is, the Neural Network lesson from the AI for Beginners curriculum.

### Vector Databases

Vector database different from normal databases; na special database wey dem design to store, manage and search embedded vectors. E dey store numerical representations of documents. When we change data into numerical embeddings, e dey easier for our AI system to understand and process am.

Because LLMs get limit for the number of input tokens, we dey split documents into chunks before we embed them. When user ask question, the embeddings wey resemble the query pass dey identify the useful text chunks, wey dem go return together with the prompt. Chunking dey also reduce the number of tokens wey dem send give LLM, so e fit reduce costs.

Some popular vector databases na Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant and DeepLake. You fit create Azure Cosmos DB model with Azure CLI using this command:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### From text to embeddings

Before we store our data, we go need change am to vector embeddings before e enter the database. If you dey work with big documents or long text, you fit divide them into chunks based on the queries wey you expect. You fit do chunking at sentence level or paragraph level. Because chunking dey get meaning from the words around am, you fit add extra context to a chunk, for example, add the document title or include some text before or after the chunk. You fit chunk the data like this:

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

After you don chunk am, you fit embed the text with different embedding models. Some models wey you fit use na: word2vec, ada-002 by OpenAI, Azure Computer Vision and plenty more. The model wey you go choose depend on the languages wey you dey use, the kind content wey e encode (text/images/audio), the size of input wey e fit encode and the length of the embedding output.

Example of embedded text wey OpenAI's `text-embedding-ada-002` model use:
![embedding of the word cat](../../../translated_images/pcm/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Retrieval and Vector Search

When user ask question, the retriever dey change am to vector with the query encoder, then e dey search our document search index for useful vectors inside the document wey connect to the input. After that, e dey change both the input vector and document vectors to text and pass them through the LLM.

### Retrieval

Retrieval dey happen when the system dey try find documents from the index wey match the search criteria quick-quick. The retriever goal na to get documents wey dem go use give context and ground the LLM with your data.

We fit do search inside our database in different ways, like:

- **Keyword search** - dem dey use am to search text

- **Vector search** - e dey change documents from text to vector representations with embedding models, so we fit do **semantic search** based on the meaning of words. Dem go retrieve documents by searching for the ones wey their vector representations dey closest to the user's question.

- **Hybrid** - na combination of keyword and vector search.

One challenge with retrieval na when no similar response dey inside the database for the query. The system go return the best information wey e fit get, but you fit use methods like setting the maximum distance for relevance or using hybrid search wey join keyword and vector search. For this lesson, we go use hybrid search, wey combine vector and keyword search. We go store our data inside dataframe with columns wey contain the chunks and embeddings.

### Vector Similarity

The retriever go search the knowledge database for embeddings wey dey close to each other—the nearest neighbors—because dem represent texts wey resemble each other. For this example, when user send query, dem go first embed am, then match am with similar embeddings. The measurement wey people dey use pass to compare vector similarity na cosine similarity, wey dey use the angle between two vectors.

Other measurements we fit use to measure similarity include Euclidean distance, wey be the straight line between vector endpoints, and dot product, wey dey measure the sum of the products of matching elements inside two vectors.

### Search index

When we dey do retrieval, we go need build search index for our knowledge base before we start search. Index go store our embeddings and fit retrieve the chunks wey resemble each other pass quick-quick, even inside big database. We fit create our index for local machine with:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Re-ranking

After you don search the database, you fit need arrange the results from the most relevant one. Reranking LLM dey use Machine Learning to make search results more relevant by arranging them from the most relevant one. If you dey use Azure AI Search, semantic reranker go do reranking automatically for you. Example of how reranking dey work with nearest neighbours:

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

The index above dey use the default Euclidean distance: **smaller distances better pass**. `kneighbors` still dey return the nearest passages even when none of them answer the question. Try set maximum distance before you use those passages:

1. Create labelled calibration set with several questions wey the lesson data fit answer, like "Wetin kind classification perceptron dey do?" and "Which neural network frameworks dem discuss?", and some questions wey the lesson no support on purpose, like "Wetin be the capital of Japan?" and "How I go bake sourdough bread?" Check the source passages to make sure the labels correct.
2. Embed each question with `create_embeddings`, query `nbrs.kneighbors([query_vector])`, and write down the nearest distance (`distances[0][0]`) together with its label. Compare the distances and choose a maximum from these labelled examples; some fit overlap, so consider both supported questions wey dem reject and unsupported questions wey dem accept.
3. Test the maximum wey you choose with different supported and unsupported questions wey you no use for calibration. Check their retrieved passages and compare the decisions with the labels. If the results no good, check the calibration set again and test with new questions wey you hold out.
4. To add more feature to the chatbot below, match each distance wey e return with its index and include only chunks wey their distance **less than or equal to** your maximum. If no chunk pass, return message like "The documents wey dem provide no get enough evidence to answer this question." before you call the model. If not, use only the chunks wey pass as context.

Distance na just a guide, e no prove say passage answer question. Set the maximum again if the corpus or embeddings change; no use threshold from different distance or similarity metric again.

## Bringing it all together

The last step na to add our LLM so we go fit get responses wey base on our data. We fit do am like this:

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

- Quality of responses: check say e sound natural, fluent and like human talk

- How well data ground the response: check whether the response come from the documents wey dem provide

- Relevance: check whether the response match and relate to the question wey dem ask

- Fluency - check whether the response make sense grammatically

## Use Cases for using RAG (Retrieval Augmented Generation) and vector databases

Plenty different use cases dey where RAG fit make your app better, like:

- Question and Answering: use your company data to ground a chat wey employees fit use ask questions.

- Recommendation Systems: you fit create system wey dey match the values wey resemble each other pass, for example, movies, restaurants and plenty more.

- Chatbot services: you fit store chat history and make conversation personal based on user data.

- Image search wey use vector embeddings, useful for image recognition and anomaly detection.

## Summary

This lesson don cover the basic things about RAG, from adding data to your application to processing query and generating response. Frameworks like Semantic Kernel and LangChain fit help arrange retrieval pipelines. If your application need agent to choose when to retrieve information or call other tools, continue with [Lesson 17: Building AI agents](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), wey dey use Microsoft Agent Framework and Microsoft Foundry.

## Assignment

To continue learning about Retrieval Augmented Generation (RAG), you fit build:

- Build front-end for the application with any framework wey you choose

- Use framework, either LangChain or Semantic Kernel, and create your application again.

Congratulations say you don finish the lesson 👏.

## Learning no dey end here, continue the Journey

After you don finish this lesson, check our [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) to continue to improve your Generative AI knowledge!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->