# Pagbuo ng mga Search Application

[![Panimula sa Generative AI at Large Language Models](../../../translated_images/tl/08-lesson-banner.8fff48c566dad08a.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/W0-nzXjOjr0?si=GcsqiTTvd7RKbo7V)

> > _I-click ang larawan sa itaas para panoorin ang video ng araling ito_

Higit pa sa mga chatbot at pagbuo ng teksto ang kayang gawin ng mga LLM. Posible ring bumuo ng mga search application gamit ang Embeddings. Ang Embeddings ay mga numerikal na representasyon ng datos na tinatawag ding mga vector, at magagamit ang mga ito para sa semantic search ng datos.

Sa araling ito, bubuo ka ng search application para sa aming startup sa edukasyon. Isa itong non-profit na organisasyong nagbibigay ng libreng edukasyon sa mga mag-aaral sa mga umuunlad na bansa. Marami kaming YouTube video na magagamit ng mga mag-aaral para matuto tungkol sa AI. Gusto naming bumuo ng search application na magbibigay-daan sa mga mag-aaral na maghanap ng YouTube video sa pamamagitan ng pag-type ng tanong.

Halimbawa, maaaring i-type ng isang mag-aaral ang “Ano ang Jupyter Notebooks?” o “Ano ang Azure ML?” at magbabalik ang search application ng listahan ng mga YouTube video na may kaugnayan sa tanong. Mas mabuti pa, magbibigay ito ng link papunta sa bahagi ng video kung saan matatagpuan ang sagot sa tanong.

## Panimula

Sa araling ito, tatalakayin natin ang:

- Pagkakaiba ng semantic search at keyword search.
- Ano ang Text Embeddings.
- Paglikha ng Text Embeddings Index.
- Paghahanap sa isang Text Embeddings Index.

## Mga Layunin sa Pagkatuto

Pagkatapos makumpleto ang araling ito, magagawa mong:

- Ilarawan ang pagkakaiba ng semantic search at keyword search.
- Ipaliwanag kung ano ang Text Embeddings.
- Gumawa ng application na gumagamit ng Embeddings para maghanap ng datos.

## Bakit gagawa ng search application?

Makakatulong sa iyo ang paggawa ng search application na maunawaan kung paano gamitin ang Embeddings para maghanap ng datos. Matututuhan mo rin kung paano bumuo ng search application na magagamit ng mga mag-aaral para mabilis na makahanap ng impormasyon.

Kasama sa aralin ang isang Embedding Index ng mga transcript sa YouTube ng [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) na channel sa YouTube ng Microsoft. Isa itong channel sa YouTube na nagtuturo tungkol sa AI at machine learning. Naglalaman ang Embedding Index ng mga Embeddings para sa bawat transcript sa YouTube hanggang Oktubre 2023. Gagamitin mo ang Embedding Index para bumuo ng search application para sa aming startup. Nagbabalik ang search application ng link papunta sa bahagi ng video kung saan matatagpuan ang sagot sa tanong. Mahusay itong paraan para mabilis na mahanap ng mga mag-aaral ang impormasyong kailangan nila.

Narito ang isang halimbawa ng semantic query para sa tanong na “magagamit ba ang rstudio sa azure ml?”. Tingnan ang URL ng YouTube at mapapansin mong may timestamp ito na magdadala sa iyo sa bahagi ng video kung saan matatagpuan ang sagot sa tanong.

![Semantic query para sa tanong na “magagamit ba ang rstudio sa Azure ML”](../../../translated_images/tl/query-results.bb0480ebf025fac6.webp?WT.mc_id=academic-105485-koreyst)

## Ano ang semantic search?

Baka nagtataka ka ngayon kung ano ang semantic search. Isa itong teknik sa paghahanap na gumagamit sa semantika, o kahulugan, ng mga salita sa query para magbalik ng mga kaugnay na resulta.

Narito ang isang halimbawa ng semantic search. Ipagpalagay na naghahanap ka ng bibilhing kotse at hinanap mo ang “pinapangarap kong kotse”; nauunawaan ng semantic search na hindi ka `dreaming` naghahanap ng kotse tungkol sa iyong panaginip, kundi gusto mong bilhin ang pinapangarap mong `ideal` kotse. Nauunawaan ng semantic search ang intensyon mo at nagbabalik ito ng mga kaugnay na resulta. Ang alternatibo ay `keyword search` na literal na maghahanap ng mga panaginip tungkol sa mga kotse at kadalasang nagbabalik ng mga resultang walang kaugnayan.

## Ano ang Text Embeddings?

[Ang mga text embedding](https://en.wikipedia.org/wiki/Word_embedding?WT.mc_id=academic-105485-koreyst) ay isang teknik ng representasyon ng teksto na ginagamit sa [pagproseso ng natural na wika](https://en.wikipedia.org/wiki/Natural_language_processing?WT.mc_id=academic-105485-koreyst). Mga semantikong numerikal na representasyon ng teksto ang Text Embeddings. Ginagamit ang Embeddings para katawanin ang datos sa paraang madaling maunawaan ng makina. Maraming modelo para gumawa ng text embeddings; sa araling ito, magtutuon tayo sa pagbuo ng embeddings gamit ang OpenAI Embedding Model.

Narito ang isang halimbawa: ipagpalagay na kasama sa transcript ng isa sa mga episode ng AI Show sa YouTube ang sumusunod na teksto:

```text
Today we are going to learn about Azure Machine Learning.
```

Ipapasa namin ang teksto sa OpenAI Embedding API, at ibabalik nito ang sumusunod na embedding na binubuo ng 1536 numero, o isang vector. Kumakatawan ang bawat numero sa vector sa magkakaibang aspeto ng teksto. Para maikli, narito ang unang 10 numero sa vector.

```python
[-0.006655829958617687, 0.0026128944009542465, 0.008792596869170666, -0.02446001023054123, -0.008540431968867779, 0.022071078419685364, -0.010703742504119873, 0.003311325330287218, -0.011632772162556648, -0.02187200076878071, ...]
```

## Paano ginagawa ang Embedding index?

Ginawa ang Embedding index para sa araling ito gamit ang sunod-sunod na Python script. Makikita mo ang mga script at ang mga tagubilin sa [README](./scripts/README.md?WT.mc_id=academic-105485-koreyst) sa folder na “scripts` para sa araling ito. Hindi mo kailangang patakbuhin ang mga script na ito para makumpleto ang aralin dahil ibinigay na sa iyo ang Embedding Index.

Isinasagawa ng mga script ang sumusunod na mga operasyon:

1. Dina-download ang transcript ng bawat video sa YouTube sa [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) playlist.
2. Gamit ang [OpenAI Functions](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/function-calling?WT.mc_id=academic-105485-koreyst), sinusubukang kunin ang pangalan ng tagapagsalita mula sa unang 3 minuto ng transcript sa YouTube. Iniimbak sa Embedding Index ang pangalan ng tagapagsalita para sa bawat video na pinangalanang `embedding_index_3m.json`.
3. Pagkatapos, hinahati-hati ang teksto ng transcript sa **mga segment ng teksto na tig-3 minuto**. May humigit-kumulang 20 salitang sumasapaw mula sa susunod na segment sa bawat segment. Tinitiyak nitong hindi mapuputol ang Embedding para sa segment at nagbibigay ito ng mas mahusay na konteksto sa paghahanap.
4. Pagkatapos, ipinapasa ang bawat segment ng teksto sa OpenAI Chat API para ibuod ito sa 60 salita. Iniimbak din ang buod sa Embedding Index `embedding_index_3m.json`.
5. Panghuli, ipinapasa ang teksto ng segment sa OpenAI Embedding API. Nagbabalik ang Embedding API ng vector na may 1536 numero na kumakatawan sa semantikong kahulugan ng segment. Iniimbak sa isang Embedding Index ang segment kasama ng OpenAI Embedding vector `embedding_index_3m.json`.

### Mga Vector Database

Para pasimplehin ang aralin, iniimbak ang Embedding Index sa isang JSON file na pinangalanang `embedding_index_3m.json` at nilo-load ito sa isang Pandas DataFrame. Gayunman, sa production, itatago ang Embedding Index sa isang vector database gaya ng [Azure Cognitive Search](https://learn.microsoft.com/training/modules/improve-search-results-vector-search?WT.mc_id=academic-105485-koreyst), [Redis](https://cookbook.openai.com/examples/vector_databases/redis/readme?WT.mc_id=academic-105485-koreyst), [Pinecone](https://cookbook.openai.com/examples/vector_databases/pinecone/readme?WT.mc_id=academic-105485-koreyst), [Weaviate](https://cookbook.openai.com/examples/vector_databases/weaviate/readme?WT.mc_id=academic-105485-koreyst), ilan lamang ang mga ito sa mga pagpipilian.

## Pag-unawa sa cosine similarity

Natutuhan na natin ang tungkol sa text embeddings; ang susunod na hakbang ay alamin kung paano gamitin ang mga ito para maghanap ng datos, lalo na kung paano hanapin ang mga embedding na pinakakapareho ng isang query gamit ang cosine similarity.

### Ano ang cosine similarity?

Sukat ng pagkakatulad ng dalawang vector ang cosine similarity. Maaari mo rin itong marinig na tawaging `nearest neighbor search`. Para magsagawa ng cosine similarity search, kailangan mong _i-vectorize_ ang _teksto ng query_ gamit ang OpenAI Embedding API. Pagkatapos, kalkulahin ang _cosine similarity_ sa pagitan ng query vector at bawat vector sa Embedding Index. Tandaan na may vector ang Embedding Index para sa bawat segment ng teksto sa mga transcript sa YouTube. Panghuli, ayusin ang mga resulta ayon sa cosine similarity; ang mga segment ng teksto na may pinakamataas na cosine similarity ang pinakakapareho ng query.

Mula sa pananaw ng matematika, sinusukat ng cosine similarity ang cosine ng anggulo sa pagitan ng dalawang vector na naka-project sa isang multidimensiyonal na espasyo. Kapaki-pakinabang ang sukat na ito dahil kahit magkalayo ang dalawang dokumento batay sa Euclidean distance dahil sa laki ng mga ito, maaari pa ring mas maliit ang anggulo sa pagitan ng mga ito at samakatuwid ay mas mataas ang cosine similarity. Para sa karagdagang impormasyon tungkol sa mga equation ng cosine similarity, tingnan ang [Cosine similarity](https://en.wikipedia.org/wiki/Cosine_similarity?WT.mc_id=academic-105485-koreyst).

## Pagbuo ng una mong search application

Susunod, matututuhan natin kung paano bumuo ng search application gamit ang Embeddings. Magbibigay-daan ang search application sa mga mag-aaral na maghanap ng video sa pamamagitan ng pag-type ng tanong. Magbabalik ito ng listahan ng mga video na may kaugnayan sa tanong, pati na rin ng link papunta sa bahagi ng video kung saan matatagpuan ang sagot.

Gamitin ang Python 3.12 o mas bago para sa solusyong ito; inirerekomenda ang Python 3.14.11 para sa bagong environment. Sundin ang [gabay sa lokal na setup](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) sa Windows, macOS, o Linux, at i-install ang mga requirement ng araling ito sa hiwalay na environment.

## Takdang-aralin — paggawa ng search application para matulungan ang mga mag-aaral

Ipinakilala natin ang aming startup sa simula ng araling ito. Ngayon naman, panahon na para bigyang-kakayahan ang mga mag-aaral na gumawa ng search application para sa kanilang mga assessment.

Sa takdang-araling ito, gagawa ka ng mga Azure OpenAI Services na gagamitin sa pagbuo ng search application. Gagawa ka ng mga sumusunod na Azure OpenAI Services. Kakailanganin mo ng Azure subscription para makumpleto ang takdang-araling ito.

### Simulan ang Azure Cloud Shell

1. Mag-sign in sa [Azure portal](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst).
2. Piliin ang icon ng Cloud Shell sa kanang sulok sa itaas ng Azure portal.
3. Piliin ang **Bash** bilang uri ng environment.

#### Gumawa ng resource group

> Para sa mga tagubiling ito, ginagamit namin ang resource group na pinangalanang “semantic-video-search” sa East US.
> Maaari mong palitan ang pangalan ng resource group, pero kapag binabago ang lokasyon ng mga resource,
> tingnan ang [talahanayan ng availability ng modelo](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```shell
az group create --name semantic-video-search --location eastus
```

#### Gumawa ng Azure OpenAI Service resource

Mula sa Azure Cloud Shell, patakbuhin ang sumusunod na command para gumawa ng Azure OpenAI Service resource.

```shell
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

#### Kunin ang endpoint at mga key na gagamitin sa application na ito

Mula sa Azure Cloud Shell, patakbuhin ang mga sumusunod na command para kunin ang endpoint at mga key ng Azure OpenAI Service resource.

```shell
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

#### I-deploy ang OpenAI Embedding model

Mula sa Azure Cloud Shell, patakbuhin ang sumusunod na command para i-deploy ang OpenAI Embedding model.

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

## Solusyon

Buksan ang [notebook ng solusyon](./python/aoai-solution.ipynb?WT.mc_id=academic-105485-koreyst) sa GitHub Codespaces at sundin ang mga tagubilin sa Jupyter Notebook.

Kapag pinatakbo mo ang notebook, sasabihan kang maglagay ng query. Ganito ang magiging hitsura ng input box:

![Input box kung saan maaaring maglagay ng query ang user](../../../translated_images/tl/notebook-search.1e320b9c7fcbb0bc.webp?WT.mc_id=academic-105485-koreyst)

## Mahusay!! Ipagpatuloy ang Pag-aaral

Pagkatapos makumpleto ang araling ito, tingnan ang aming [koleksiyon ng pag-aaral ng Generative AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) para patuloy na mapalalim ang kaalaman mo sa Generative AI!

Pumunta sa Aralin 9, kung saan titingnan natin kung paano [bumuo ng mga application para sa pagbuo ng larawan](../09-building-image-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->