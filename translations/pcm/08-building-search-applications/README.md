# How to Build Search Applications

[![Introduction to Generative AI and Large Language Models](../../../translated_images/pcm/08-lesson-banner.8fff48c566dad08a.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/W0-nzXjOjr0?si=GcsqiTTvd7RKbo7V)

> > _Click the image wey dey up to watch video of this lesson_

LLMs no be only for chatbots and text generation. You fit also build search applications using Embeddings. Embeddings na numerical ways to represent data, wey dem also dey call vectors, and you fit use dem to search data by meaning.

For this lesson, you go build search application for our education startup. Our startup na non-profit organization wey dey provide free education to students for developing countries. Our startup get plenty YouTube videos wey students fit use learn about AI. Our startup wan build search application wey go allow students search for YouTube video by typing question.

For example, student fit type 'Wetin be Jupyter Notebooks?' or 'Wetin be Azure ML' and the search application go return list of YouTube videos wey relate to the question. Better pass dat, the search application go return link to the place for the video wey the answer dey.

## Introduction

For this lesson, we go cover:

- Semantic search vs Keyword search.
- Wetin be Text Embeddings.
- How to create Text Embeddings Index.
- How to search Text Embeddings Index.

## Learning Goals

After you complete this lesson, you go fit:

- Tell the difference between semantic search and keyword search.
- Explain wetin Text Embeddings be.
- Create application wey dey use Embeddings to search for data.

## Why build search application?

Creating search application go help you understand how to use Embeddings to search for data. You go still learn how to build search application wey students fit use find information quickly.

This lesson get Embedding Index of the YouTube transcripts for the Microsoft [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) YouTube channel. AI Show na YouTube channel wey dey teach you about AI and machine learning. The Embedding Index get Embeddings for each YouTube transcript up to Oct 2023. You go use the Embedding Index build search application for our startup. The search application dey return link to the place for the video wey the answer to the question dey. This na beta way for students to quickly find the information dem need.

This na example of semantic query for the question 'you fit use rstudio with azure ml?' Check the YouTube URL; you go see say the URL get timestamp wey go take you to the place for the video wey the answer to the question dey.

![Semantic query for the question "you fit use rstudio with Azure ML"](../../../translated_images/pcm/query-results.bb0480ebf025fac6.webp?WT.mc_id=academic-105485-koreyst)

## Wetin be semantic search?

You fit dey wonder now, wetin be semantic search? Semantic search na search technique wey dey use the meaning of words for query to return results wey relate to am.

See example of semantic search. Make we say you dey find car to buy; you fit search for 'my dream car'. Semantic search understand say you no dey search `dreaming` for car wey appear for dream, but say na to buy your `ideal` car you dey find. Semantic search understand wetin you mean and dey return results wey relate to am. The other option na `keyword search` wey go search word for word for dreams about cars, and e dey often return results wey no relate.

## Wetin be Text Embeddings?

[Text embeddings](https://en.wikipedia.org/wiki/Word_embedding?WT.mc_id=academic-105485-koreyst) na technique to represent text wey dem dey use for [natural language processing](https://en.wikipedia.org/wiki/Natural_language_processing?WT.mc_id=academic-105485-koreyst). Text embeddings na numerical representations of text by meaning. Dem dey use Embeddings represent data in way wey machine fit understand easily. Plenty models dey to build text embeddings; for this lesson, we go focus on generating embeddings using the OpenAI Embedding Model.

See example: imagine say the text wey dey follow na part of transcript from one episode for AI Show YouTube channel:

```text
Today we are going to learn about Azure Machine Learning.
```

We go send the text to OpenAI Embedding API, and e go return the embedding wey get 1536 numbers, wey dem also dey call vector. Each number for the vector represent different part of the text. To keep am short, na the first 10 numbers for the vector we show here.

```python
[-0.006655829958617687, 0.0026128944009542465, 0.008792596869170666, -0.02446001023054123, -0.008540431968867779, 0.022071078419685364, -0.010703742504119873, 0.003311325330287218, -0.011632772162556648, -0.02187200076878071, ...]
```

## How dem dey create Embedding index?

Dem create the Embedding index for this lesson with series of Python scripts. You go find the scripts and instructions inside the [README](./scripts/README.md?WT.mc_id=academic-105485-koreyst) inside the 'scripts` folder for this lesson. You no need to run these scripts to complete this lesson because we don provide the Embedding Index for you.

The scripts dey do these things:

1. Dem dey download the transcript for each YouTube video for the [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) playlist.
2. Using [OpenAI Functions](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/function-calling?WT.mc_id=academic-105485-koreyst), dem go try to get the speaker name from the first 3 minutes of the YouTube transcript. Dem dey store the speaker name for each video inside the Embedding Index wey dem name `embedding_index_3m.json`.
3. Then dem dey divide the transcript text into **text segments of 3 minutes**. Each segment get about 20 words wey overlap with the next segment. Dis one dey make sure say dem no cut off the Embedding for the segment and e dey provide better search context.
4. Then dem dey send each text segment to OpenAI Chat API to summarize the text into 60 words. Dem dey store the summary for the Embedding Index too `embedding_index_3m.json`.
5. Last, dem dey send the segment text to OpenAI Embedding API. The Embedding API dey return vector of 1536 numbers wey represent the meaning of the segment. Dem dey store the segment together with the OpenAI Embedding vector inside Embedding Index `embedding_index_3m.json`.

### Vector Databases

To make this lesson simple, dem store the Embedding Index inside JSON file wey dem name `embedding_index_3m.json` and load am into Pandas DataFrame. But for real-world use, dem go store the Embedding Index inside vector database like [Azure Cognitive Search](https://learn.microsoft.com/training/modules/improve-search-results-vector-search?WT.mc_id=academic-105485-koreyst), [Redis](https://cookbook.openai.com/examples/vector_databases/redis/readme?WT.mc_id=academic-105485-koreyst), [Pinecone](https://cookbook.openai.com/examples/vector_databases/pinecone/readme?WT.mc_id=academic-105485-koreyst), [Weaviate](https://cookbook.openai.com/examples/vector_databases/weaviate/readme?WT.mc_id=academic-105485-koreyst), and plenty others.

## Understanding cosine similarity

We don learn about text embeddings. The next step na to learn how to use text embeddings to search data, especially how to find the embeddings wey resemble a query most, using cosine similarity.

### Wetin be cosine similarity?

Cosine similarity na way to measure how similar two vectors be. You go hear people call am `nearest neighbor search`. To do cosine similarity search, you need to _turn into vector form_ the _query_ text using OpenAI Embedding API. Then calculate the _cosine similarity_ between the query vector and each vector for the Embedding Index. Remember, the Embedding Index get one vector for each YouTube transcript text segment. Last, arrange the results by cosine similarity. The text segments wey get the highest cosine similarity na the ones wey resemble the query pass.

For mathematics, cosine similarity dey measure the cosine of the angle between two vectors projected inside multidimensional space. This measurement dey useful because even if two documents dey far from each other by Euclidean distance because of their size, dem fit still get smaller angle between dem, and so get higher cosine similarity. For more information about cosine similarity equations, see [Cosine similarity](https://en.wikipedia.org/wiki/Cosine_similarity?WT.mc_id=academic-105485-koreyst).

## Build your first search application

Next, we go learn how to build search application using Embeddings. The search application go allow students search for video by typing question. E go return list of videos wey relate to the question. The search application go still return link to the place for the video wey the answer to the question dey.

Use Python 3.12 or newer for this solution; Python 3.14.11 na the version we recommend for new environment. Follow the [local setup guide](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) for Windows, macOS, or Linux, then install the requirements for this lesson inside separate environment.

## Assignment - build search application wey go help students

We introduce our startup for the beginning of this lesson. Now na time to help the students build search application for their assessments.

For this assignment, you go create Azure OpenAI Services wey dem go use build the search application. You go create the Azure OpenAI Services wey dey follow. You go need Azure subscription to complete this assignment.

### Start Azure Cloud Shell

1. Sign in to the [Azure portal](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst).
2. Select the Cloud Shell icon for the upper-right corner of Azure portal.
3. Select **Bash** as the environment type.

#### Create resource group

> For these instructions, we dey use resource group wey dem name "semantic-video-search" for East US.
> You fit change the resource group name, but if you dey change where dem go put the resources,
> check the [model availability table](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```shell
az group create --name semantic-video-search --location eastus
```

#### Create Azure OpenAI Service resource

From Azure Cloud Shell, run the command wey dey follow to create Azure OpenAI Service resource.

```shell
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

#### Get endpoint and keys to use for this application

From Azure Cloud Shell, run the commands wey dey follow to get endpoint and keys for the Azure OpenAI Service resource.

```shell
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

#### Deploy OpenAI Embedding model

From Azure Cloud Shell, run the command wey dey follow to deploy OpenAI Embedding model.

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

## Solution

Open the [solution notebook](./python/aoai-solution.ipynb?WT.mc_id=academic-105485-koreyst) for GitHub Codespaces and follow the instructions for the Jupyter Notebook.

When you run the notebook, dem go ask you to enter query. The input box go look like this:

![Input box wey user go use enter query](../../../translated_images/pcm/notebook-search.1e320b9c7fcbb0bc.webp?WT.mc_id=academic-105485-koreyst)

## Great Work! Continue Your Learning

After you complete this lesson, check out our [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) to continue building your knowledge of Generative AI!

Go to Lesson 9, where we go look at how to [build image generation applications](../09-building-image-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->