# Pagbuo ng mga Search Application

[![Panimula sa Generative AI at Large Language Models](../../../translated_images/tl/08-lesson-banner.8fff48c566dad08a.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/W0-nzXjOjr0?si=GcsqiTTvd7RKbo7V)

> > _I-click ang larawan sa itaas para mapanood ang video ng araling ito_

Higit pa sa mga chatbot at pagbuo ng text ang kayang gawin ng mga LLM. Posible ring bumuo ng mga search application gamit ang mga embedding. Ang mga embedding ay mga numerikal na representasyon ng data na kilala rin bilang mga vector, at magagamit ang mga ito para sa semantic search ng data.

Sa araling ito, bubuo ka ng search application para sa aming startup sa edukasyon. Isa kaming nonprofit na organisasyong nagbibigay ng libreng edukasyon sa mga estudyante sa mga umuunlad na bansa. Marami kaming YouTube video na magagamit ng mga estudyante para matuto tungkol sa AI. Gusto ng aming startup na bumuo ng search application na magbibigay-daan sa mga estudyante na maghanap ng YouTube video sa pamamagitan ng pag-type ng tanong.

Halimbawa, maaaring i-type ng isang estudyante ang 'Ano ang mga Jupyter Notebook?' o 'Ano ang Azure ML' at magbabalik ang search application ng listahan ng mga YouTube video na may kaugnayan sa tanong. Higit pa rito, magbabalik ang search application ng link papunta sa bahagi ng video kung saan matatagpuan ang sagot sa tanong.

## Panimula

Sa araling ito, tatalakayin natin ang:

- Semantic search kumpara sa keyword search.
- Ano ang mga text embedding.
- Paglikha ng index ng mga text embedding.
- Paghahanap sa index ng mga text embedding.

## Mga Layunin sa Pagkatuto

Pagkatapos makumpleto ang araling ito, magagawa mong:

- Maipaliwanag ang pagkakaiba ng semantic search at keyword search.
- Ipaliwanag kung ano ang mga text embedding.
- Gumawa ng application na gumagamit ng mga embedding para maghanap ng data.

## Bakit bubuo ng search application?

Makakatulong sa iyo ang paggawa ng search application na maunawaan kung paano gamitin ang mga embedding para maghanap ng data. Matututuhan mo rin kung paano bumuo ng search application na magagamit ng mga estudyante para mabilis na makahanap ng impormasyon.

Kasama sa aralin ang isang embedding index ng mga transcript ng YouTube mula sa channel ng Microsoft na [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) sa YouTube. Isa itong YouTube channel na nagtuturo tungkol sa AI at machine learning. Naglalaman ang embedding index ng mga embedding para sa bawat transcript ng YouTube hanggang Oktubre 2023. Gagamitin mo ang embedding index para bumuo ng search application para sa aming startup. Nagbabalik ang search application ng link papunta sa bahagi ng video kung saan matatagpuan ang sagot sa tanong. Isa itong mahusay na paraan para mabilis na mahanap ng mga estudyante ang impormasyong kailangan nila.

Ang sumusunod ay isang halimbawa ng semantic query para sa tanong na 'magagamit ba ang rstudio sa azure ml?'. Tingnan ang YouTube URL at mapapansin mong may timestamp ito na magdadala sa iyo sa bahagi ng video kung saan matatagpuan ang sagot sa tanong.

![Semantic query para sa tanong na "magagamit ba ang rstudio sa Azure ML"](../../../translated_images/tl/query-results.bb0480ebf025fac6.webp?WT.mc_id=academic-105485-koreyst)

## Ano ang semantic search?

Baka nagtataka ka ngayon: ano ang semantic search? Ang semantic search ay isang pamamaraan ng paghahanap na gumagamit sa semantics, o kahulugan, ng mga salita sa isang query para magbalik ng mga nauugnay na resulta.

Narito ang isang halimbawa ng semantic search. Ipagpalagay na naghahanap ka ng bibilhing kotse at naghanap ka gamit ang 'pangarap kong kotse'. Nauunawaan ng semantic search na hindi ka `dreaming` tungkol sa isang kotse, kundi naghahanap ka ng bibilhin mong kotse na `ideal`. Nauunawaan ng semantic search ang layunin mo at nagbabalik ito ng mga nauugnay na resulta. Ang alternatibo ay `keyword search` na literal na maghahanap ng mga panaginip tungkol sa mga kotse at kadalasang magbabalik ng mga resultang walang kaugnayan.

## Ano ang mga text embedding?

Ang mga [text embedding](https://en.wikipedia.org/wiki/Word_embedding?WT.mc_id=academic-105485-koreyst) ay isang pamamaraan ng representasyon ng text na ginagamit sa [natural language processing](https://en.wikipedia.org/wiki/Natural_language_processing?WT.mc_id=academic-105485-koreyst). Ang mga text embedding ay mga semantikong numerikal na representasyon ng text. Ginagamit ang mga embedding para katawanin ang data sa paraang madaling maunawaan ng isang makina. Maraming modelo para gumawa ng mga text embedding; sa araling ito, tututukan natin ang pagbuo ng mga embedding gamit ang OpenAI Embedding Model.

Narito ang isang halimbawa. Isipin na nasa transcript mula sa isa sa mga episode sa YouTube channel ng AI Show ang sumusunod na text:

```text
Today we are going to learn about Azure Machine Learning.
```

Ipapasa natin ang text sa OpenAI Embedding API at ibabalik nito ang sumusunod na embedding na binubuo ng 1536 numero, o vector. Kumakatawan ang bawat numero sa vector sa magkakaibang aspekto ng text. Para maikli, narito ang unang 10 numero sa vector.

```python
[-0.006655829958617687, 0.0026128944009542465, 0.008792596869170666, -0.02446001023054123, -0.008540431968867779, 0.022071078419685364, -0.010703742504119873, 0.003311325330287218, -0.011632772162556648, -0.02187200076878071, ...]
```

## Paano ginagawa ang embedding index?

Ginawa ang embedding index para sa araling ito gamit ang ilang Python script. Makikita mo ang mga script at mga tagubilin sa [README](./scripts/README.md?WT.mc_id=academic-105485-koreyst) sa folder na 'scripts` para sa araling ito. Hindi mo kailangang patakbuhin ang mga script na ito para makumpleto ang aralin dahil nakahanda na para sa iyo ang embedding index.

Isinasagawa ng mga script ang mga sumusunod na operasyon:

1. Dina-download ang transcript ng bawat YouTube video sa playlist ng [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1).
2. Gamit ang [OpenAI Functions](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/function-calling?WT.mc_id=academic-105485-koreyst), sinusubukang kunin ang pangalan ng tagapagsalita mula sa unang 3 minuto ng transcript ng YouTube. Iniimbak ang pangalan ng tagapagsalita ng bawat video sa embedding index na pinangalanang `embedding_index_3m.json`.
3. Hinahati naman ang text ng transcript sa **mga segment ng text na tig-3 minuto**. May kasamang humigit-kumulang 20 salitang nag-o-overlap mula sa susunod na segment ang bawat segment para matiyak na hindi mapuputol ang embedding ng segment at para makapagbigay ng mas magandang konteksto sa paghahanap.
4. Ipinapasa naman ang bawat segment ng text sa OpenAI Chat API para ibuod ang text sa 60 salita. Iniimbak din ang buod sa embedding index na `embedding_index_3m.json`.
5. Panghuli, ipinapasa ang text ng segment sa OpenAI Embedding API. Nagbabalik ang Embedding API ng vector na may 1536 numero na kumakatawan sa semantikong kahulugan ng segment. Iniimbak ang segment kasama ang OpenAI Embedding vector sa isang embedding index na `embedding_index_3m.json`.

### Mga Vector Database

Para mapanatiling simple ang aralin, iniimbak ang embedding index sa isang JSON file na pinangalanang `embedding_index_3m.json` at nilo-load ito sa isang Pandas DataFrame. Gayunpaman, sa isang production environment, itatago ang embedding index sa isang vector database gaya ng [Azure Cognitive Search](https://learn.microsoft.com/training/modules/improve-search-results-vector-search?WT.mc_id=academic-105485-koreyst), [Redis](https://cookbook.openai.com/examples/vector_databases/redis/readme?WT.mc_id=academic-105485-koreyst), [Pinecone](https://cookbook.openai.com/examples/vector_databases/pinecone/readme?WT.mc_id=academic-105485-koreyst), [Weaviate](https://cookbook.openai.com/examples/vector_databases/weaviate/readme?WT.mc_id=academic-105485-koreyst), at iba pa.

## Pag-unawa sa cosine similarity

Natutuhan na natin ang tungkol sa mga text embedding; ang susunod na hakbang ay matutuhan kung paano gamitin ang mga ito para maghanap ng data at, partikular na, mahanap ang mga embedding na pinakakapareho ng isang partikular na query gamit ang cosine similarity.

### Ano ang cosine similarity?

Sukat ang cosine similarity ng pagkakapareho ng dalawang vector; maririnig mo rin itong tawaging `nearest neighbor search`. Para magsagawa ng paghahanap gamit ang cosine similarity, kailangan mong i-_vectorize_ ang text ng _query_ gamit ang OpenAI Embedding API. Pagkatapos, kalkulahin ang _cosine similarity_ sa pagitan ng query vector at bawat vector sa embedding index. Tandaan na may vector ang embedding index para sa bawat segment ng text mula sa transcript ng YouTube. Panghuli, ayusin ang mga resulta ayon sa cosine similarity; ang mga segment ng text na may pinakamataas na cosine similarity ang pinakakapareho ng query.

Mula sa pananaw ng matematika, sinusukat ng cosine similarity ang cosine ng anggulo sa pagitan ng dalawang vector na naka-project sa isang multidimensional na espasyo. Kapaki-pakinabang ang sukat na ito dahil kahit malayo ang dalawang dokumento sa isa't isa batay sa Euclidean distance dahil sa laki, maaari pa rin silang magkaroon ng mas maliit na anggulo sa pagitan ng mga ito at samakatuwid ay mas mataas na cosine similarity. Para sa higit pang impormasyon tungkol sa mga equation ng cosine similarity, tingnan ang [Cosine similarity](https://en.wikipedia.org/wiki/Cosine_similarity?WT.mc_id=academic-105485-koreyst).

## Pagbuo ng iyong unang search application

Susunod, matututuhan natin kung paano bumuo ng search application gamit ang mga embedding. Magbibigay-daan ang search application sa mga estudyante na maghanap ng video sa pamamagitan ng pag-type ng tanong. Magbabalik ito ng listahan ng mga video na may kaugnayan sa tanong. Magbabalik din ang search application ng link papunta sa bahagi ng video kung saan matatagpuan ang sagot sa tanong.

Binuo at sinubukan ang solusyong ito sa Windows 11, macOS, at Ubuntu 22.04 gamit ang Python 3.10 o mas bago. Maaari mong i-download ang Python mula sa [python.org](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst).

## Takdang-Aralin - pagbuo ng search application para bigyang-daan ang mga estudyante

Ipinakilala natin ang aming startup sa simula ng araling ito. Ngayon naman, oras na para bigyang-daan ang mga estudyante na bumuo ng search application para sa kanilang mga pagtatasa.

Sa takdang-araling ito, gagawin mo ang Azure OpenAI Services na gagamitin sa pagbuo ng search application. Gagawin mo ang mga sumusunod na Azure OpenAI Services. Kakailanganin mo ng Azure subscription para makumpleto ang takdang-araling ito.

### Simulan ang Azure Cloud Shell

1. Mag-sign in sa [Azure portal](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst).
2. Piliin ang icon ng Cloud Shell sa kanang sulok sa itaas ng Azure portal.
3. Piliin ang **Bash** bilang uri ng environment.

#### Gumawa ng resource group

> Para sa mga tagubiling ito, ginagamit namin ang resource group na pinangalanang "semantic-video-search" sa East US.
> Maaari mong palitan ang pangalan ng resource group, pero kapag binago mo ang lokasyon ng mga resource,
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

Buksan ang [solution notebook](./python/aoai-solution.ipynb?WT.mc_id=academic-105485-koreyst) sa GitHub Codespaces at sundin ang mga tagubilin sa Jupyter Notebook.

Kapag pinatakbo mo ang notebook, hihilingin sa iyong maglagay ng query. Ganito ang magiging hitsura ng input box:

![Input box kung saan maglalagay ng query ang user](../../../translated_images/tl/notebook-search.1e320b9c7fcbb0bc.webp?WT.mc_id=academic-105485-koreyst)

## Mahusay! Ipagpatuloy ang Iyong Pag-aaral

Pagkatapos makumpleto ang araling ito, tingnan ang aming [koleksiyon ng pag-aaral tungkol sa Generative AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) para patuloy na mapalawak ang iyong kaalaman sa Generative AI!

Tumungo sa Aralin 9 kung saan titingnan natin kung paano [bumuo ng mga application para sa pagbuo ng larawan](../09-building-image-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->