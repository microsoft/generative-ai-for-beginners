# Di Building of Search Applications

[![Introduction to Generative AI and Large Language Models](../../../translated_images/pcm/08-lesson-banner.8fff48c566dad08a.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/W0-nzXjOjr0?si=GcsqiTTvd7RKbo7V)

> > _Click di image wey dey above to watch video for dis lesson_

LLMs no be just for chatbots and text production. E possible make you build search apps using Embeddings. Embeddings na numbers wey represent data wey people dey call vectors, and fit use am for semantic search for data.

For dis lesson, you go build search app for our education startup. Our startup no dey collect money and e dey provide free education to students for developing countries. Our startup get plenty YouTube videos wey students fit use learn about AI. Our startup wan build search app wey make students fit find YouTube video by toyping question.

For example, student fit type 'Wetind be Jupyter Notebooks?' or 'Wetind be Azure ML' and search app go show list of YouTube videos wey relate to di question, and better pass dat, search app go show link to the place for di video wey answer dey.

## Introduction

For dis lesson, we go learn:

- Semantic vs Keyword search.
- Wetind be Text Embeddings.
- How to create Text Embeddings Index.
- How to search Text Embeddings Index.

## Learning Goals

After you finish dis lesson, you go fit:

- Tell the difference between semantic and keyword search.
- Explain wetin Text Embeddings be.
- Build app using Embeddings to search for data.

## Why you go build search application?

To build search app go help you sabi how to use Embeddings to search for data. E go still teach you how to build search app wey students fit use find info quick.

Dis lesson get Embedding Index of YouTube transcripts for Microsoft [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) YouTube channel. AI Show na YouTube channel wey teach about AI and machine learning. Di Embedding Index get Embeddings for each YouTube transcript until Oct 2023. You go use Embedding Index build search app for our startup. Search app go return link to place for video wey answer dey. Dis na beta way for students to find info quickly.

Dis na example of semantic query for question 'you fit use rstudio with azure ml?'. Check YouTube url, you go see say url get timestamp wey take you go place for video wey answer dey.

![Semantic query for the question "can you use rstudio with Azure ML"](../../../translated_images/pcm/query-results.bb0480ebf025fac6.webp?WT.mc_id=academic-105485-koreyst)

## Wetin be semantic search?

Now you fit dey wonder, wetin be semantic search? Semantic search na search style wey use meaning of words for query to bring relevant results.

Dis na example of semantic search. Make we talk say you dey find to buy car, you fit search for 'my dream car', semantic search go understand say you no dey `dreaming` about car, but you dey find to buy your `ideal` car. Semantic search dey understand your intention and e go return relevant results. Di alternative na `keyword search` wey go for literal search for dreams about car dem and e dey mostly return irrelevant results.

## Wetin be Text Embeddings?

[Text embeddings](https://en.wikipedia.org/wiki/Word_embedding?WT.mc_id=academic-105485-koreyst) na text representation technique wey dem dey use for [natural language processing](https://en.wikipedia.org/wiki/Natural_language_processing?WT.mc_id=academic-105485-koreyst). Text embeddings na semantic numerical representations of text. Embeddings dey represent data for way wey go easy for machine to understand. Plenty models dey for build text embeddings, for dis lesson, we go focus on how to generate embeddings by using OpenAI Embedding Model.

Dis na example, imagine say dis text dey for transcript from one of di episodes for AI Show YouTube channel:

```text
Today we are going to learn about Azure Machine Learning.
```

We go pass di text to OpenAI Embedding API and e go return di following embedding wey get 1536 numbers aka vector. Each number for di vector dey represent different aspect of di text. For short, here be di first 10 numbers for di vector.

```python
[-0.006655829958617687, 0.0026128944009542465, 0.008792596869170666, -0.02446001023054123, -0.008540431968867779, 0.022071078419685364, -0.010703742504119873, 0.003311325330287218, -0.011632772162556648, -0.02187200076878071, ...]
```

## How di Embedding index dem create am?

Di Embedding index for dis lesson na series of Python scripts dem create am. You fit find di scripts plus instructions inside [README](./scripts/README.md?WT.mc_id=academic-105485-koreyst) for di 'scripts` folder wey dey for dis lesson. You no need run these scripts to finish dis lesson because Embedding Index don provide for you.

Di scripts dey do these operations:

1. Di transcript for each YouTube video wey dey [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) playlist dem download am.
2. Using [OpenAI Functions](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/function-calling?WT.mc_id=academic-105485-koreyst), dem go try extract di speaker name from di first 3 minutes of di YouTube transcript. Di speaker name for each video dey store for di Embedding Index wey dem call `embedding_index_3m.json`.
3. Di transcript text dem go divide am into **3 minute text segments**. Di segment go get about 20 words wey dey overlap from di next segment to make sure say di Embedding for di segment no go cut off and e go provide better search context.
4. Each text segment go pass to OpenAI Chat API so dat e go summarize di text into 60 words. Di summary go also store for di Embedding Index `embedding_index_3m.json`.
5. Last last, di segment text go pass to OpenAI Embedding API. Di Embedding API go return vector of 1536 numbers wey go represent semantic meaning of di segment. Di segment plus di OpenAI Embedding vector go store inside Embedding Index `embedding_index_3m.json`.

### Vector Databases

For simplicity sake of dis lesson, di Embedding Index dey store inside JSON file wey dem name `embedding_index_3m.json` and dem load am inside Pandas DataFrame. But for production, di Embedding Index go dey store for vector database like [Azure Cognitive Search](https://learn.microsoft.com/training/modules/improve-search-results-vector-search?WT.mc_id=academic-105485-koreyst), [Redis](https://cookbook.openai.com/examples/vector_databases/redis/readme?WT.mc_id=academic-105485-koreyst), [Pinecone](https://cookbook.openai.com/examples/vector_databases/pinecone/readme?WT.mc_id=academic-105485-koreyst), [Weaviate](https://cookbook.openai.com/examples/vector_databases/weaviate/readme?WT.mc_id=academic-105485-koreyst), just to name some.

## Wetin be cosine similarity

We don learn about text embeddings, di next step na to learn how to use text embeddings take search for data and specially to find di most similar embeddings to any query by using cosine similarity.

### Wetin be cosine similarity?

Cosine similarity na measure of similarity between two vectors, you still go hear people dey call am `nearest neighbor search`. To perform cosine similarity search, you need to _vectorize_ di _query_ text by using OpenAI Embedding API. Then calculate di _cosine similarity_ between di query vector and each vector for di Embedding Index. Remember, di Embedding Index get vector for each YouTube transcript text segment. Last last, sort di results by cosine similarity, and text segments wey get highest cosine similarity na di ones wey dey most similar to di query.

From mathematic perspective, cosine similarity dey measure di cosine of di angle between two vectors wey project for multidimensional space. Dis measurement dey important, because if two documents dey far apart for Euclidean distance because of size, dem still fit get small angle wey dey between dem and so higher cosine similarity. If you want more info about cosine similarity equations, see [Cosine similarity](https://en.wikipedia.org/wiki/Cosine_similarity?WT.mc_id=academic-105485-koreyst).

## How to build your first search application

Next, we go learn how to build search application by using Embeddings. Di search application go allow students to search for video by them just type question. Di search application go return list of videos wey relate to di question. Di search application go even return link to di place for di video where di answer to di question dey.

Dis solution dem build am and test for Windows 11, macOS, and Ubuntu 22.04 by using Python 3.10 or later. You fit download Python from [python.org](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst).

## Assignment - how to build search application, to help students

We introduce our startup from di beginning of dis lesson. Now na time to make students fit build search application for their assessments.

For this assignment, you go create di Azure OpenAI Services wey dem go use to build the search application. You go create the following Azure OpenAI Services. You go need Azure subscription to finish dis assignment.

### Begin di Azure Cloud Shell

1. Sign in to [Azure portal](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst).
2. Pick di Cloud Shell icon for di upper-right corner of Azure portal.
3. Pick **Bash** for di type of environment.

#### Create resource group

> For these instructions, we dey use resource group wey dem name "semantic-video-search" for East US.
> You fit change resource group name, but if you change di location for di resources,
> check di [model availability table](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```shell
az group create --name semantic-video-search --location eastus
```

#### Create Azure OpenAI Service resource

For Azure Cloud Shell, run this command to create Azure OpenAI Service resource.

```shell
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

#### Get endpoint and keys to use for dis application

For Azure Cloud Shell, run dis commands to get di endpoint and keys for Azure OpenAI Service resource.

```shell
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

#### Deploy OpenAI Embedding model

For Azure Cloud Shell, run dis command to deploy OpenAI Embedding model.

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

Open [solution notebook](./python/aoai-solution.ipynb?WT.mc_id=academic-105485-koreyst) for GitHub Codespaces and follow di instructions inside di Jupyter Notebook.

When you run di notebook, e go ask you to enter query. Di input box go look like dis:

![Input box for user to enter query](../../../translated_images/pcm/notebook-search.1e320b9c7fcbb0bc.webp?WT.mc_id=academic-105485-koreyst)

## Good Work! Continue to Learn

After you don finish dis lesson, make you check our [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) so you fit continue to increase your Generative AI knowledge!

Go lesson 9 where we go see how to [build image generation applications](../09-building-image-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->