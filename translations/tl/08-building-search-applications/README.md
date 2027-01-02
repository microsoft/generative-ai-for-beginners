# Pagbuo ng mga Application sa Paghahanap

[![Panimula sa Generative AI at Malalaking Language Model](../../../translated_images/tl/08-lesson-banner.8fff48c566dad08a.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/W0-nzXjOjr0?si=GcsqiTTvd7RKbo7V)

> > _I-click ang larawan sa itaas para mapanood ang video ng araling ito_

Hindi lang mga chatbot at pagbuo ng teksto ang kayang gawin ng mga LLM. Posible ring bumuo ng mga application sa paghahanap gamit ang Embeddings. Mga numerikal na representasyon ng data ang Embeddings, na kilala rin bilang mga vector, at magagamit ang mga ito para sa semantikong paghahanap ng data.

Sa araling ito, bubuo ka ng application sa paghahanap para sa aming startup sa edukasyon. Isa kaming non-profit na organisasyong nagbibigay ng libreng edukasyon sa mga estudyante sa mga umuunlad na bansa. Marami kaming YouTube video na magagamit ng mga estudyante para matuto tungkol sa AI. Gusto ng aming startup na bumuo ng application sa paghahanap na magbibigay-daan sa mga estudyante na maghanap ng YouTube video sa pamamagitan ng pag-type ng tanong.

Halimbawa, maaaring mag-type ang isang estudyante ng 'Ano ang Jupyter Notebooks?' o 'Ano ang Azure ML?' at magbabalik ang application sa paghahanap ng listahan ng mga YouTube video na may kaugnayan sa tanong. Mas mabuti pa rito, magbabalik ang application ng link papunta sa bahagi ng video kung saan matatagpuan ang sagot sa tanong.

## Panimula

Sa araling ito, tatalakayin natin ang:

- Semantikong paghahanap kumpara sa paghahanap ayon sa keyword.
- Ano ang mga Text Embedding.
- Paglikha ng indeks ng Text Embeddings.
- Paghahanap sa isang indeks ng Text Embeddings.

## Mga Layunin sa Pagkatuto

Pagkatapos makumpleto ang araling ito, magagawa mong:

- Maipaliwanag ang pagkakaiba ng semantikong paghahanap at paghahanap ayon sa keyword.
- Ipaliwanag kung ano ang mga Text Embedding.
- Bumuo ng application na gumagamit ng Embeddings para maghanap ng data.

## Bakit bumuo ng application sa paghahanap?

Makakatulong sa iyo ang pagbuo ng application sa paghahanap na maunawaan kung paano gamitin ang Embeddings para maghanap ng data. Matututuhan mo rin kung paano bumuo ng application sa paghahanap na magagamit ng mga estudyante para mabilis na makahanap ng impormasyon.

Kasama sa aralin ang isang Embedding Index ng mga transcript sa YouTube mula sa [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) YouTube channel ng Microsoft. Isa itong YouTube channel na nagtuturo tungkol sa AI at machine learning. Naglalaman ang Embedding Index ng mga Embedding para sa bawat transcript sa YouTube hanggang Oktubre 2023. Gagamitin mo ang Embedding Index para bumuo ng application sa paghahanap para sa aming startup. Nagbabalik ang application ng paghahanap ng link papunta sa bahagi ng video kung saan matatagpuan ang sagot sa tanong. Mahusay itong paraan para mabilis na mahanap ng mga estudyante ang impormasyong kailangan nila.

Narito ang isang halimbawa ng semantikong query para sa tanong na 'magagamit ba ang rstudio sa azure ml?'. Tingnan ang URL ng YouTube at mapapansin mong may timestamp ito na magdadala sa iyo sa bahagi ng video kung saan matatagpuan ang sagot sa tanong.

![Semantikong query para sa tanong na "magagamit ba ang rstudio sa Azure ML"](../../../translated_images/tl/query-results.bb0480ebf025fac6.webp?WT.mc_id=academic-105485-koreyst)

## Ano ang semantikong paghahanap?

Maaaring nagtataka ka ngayon kung ano ang semantikong paghahanap. Isa itong pamamaraan ng paghahanap na gumagamit sa semantika, o kahulugan, ng mga salita sa isang query para magbalik ng mga resultang may kaugnayan.

Narito ang isang halimbawa ng semantikong paghahanap. Ipagpalagay na gusto mong bumili ng kotse at hinanap mo ang 'kotse na pangarap ko'. Nauunawaan ng semantikong paghahanap na hindi ka naghahanap `dreaming` ng kotse, kundi gusto mong bumili ng iyong `ideal` kotse. Nauunawaan ng semantikong paghahanap ang intensiyon mo at nagbabalik ito ng mga resultang may kaugnayan. Ang alternatibo ay `keyword search` literal na maghahanap ng mga panaginip tungkol sa mga kotse at kadalasang magbabalik ng mga resultang walang kaugnayan.

## Ano ang mga Text Embedding?

[Ang mga text embedding](https://en.wikipedia.org/wiki/Word_embedding?WT.mc_id=academic-105485-koreyst) ay isang pamamaraan ng representasyon ng teksto na ginagamit sa [pagproseso ng natural na wika](https://en.wikipedia.org/wiki/Natural_language_processing?WT.mc_id=academic-105485-koreyst). Mga semantikong numerikal na representasyon ng teksto ang mga text embedding. Ginagamit ang Embeddings para katawanin ang data sa paraang madaling maunawaan ng isang makina. Maraming modelo para sa pagbuo ng mga text embedding. Sa araling ito, tututukan natin ang pagbuo ng mga embedding gamit ang OpenAI Embedding Model.

Narito ang isang halimbawa. Isipin na nasa transcript mula sa isa sa mga episode ng AI Show YouTube channel ang sumusunod na teksto:

```text
Today we are going to learn about Azure Machine Learning.
```

Ipapasa namin ang teksto sa OpenAI Embedding API at ibabalik nito ang sumusunod na embedding na binubuo ng 1536 numero, o isang vector. Kumakatawan ang bawat numero sa vector sa magkakaibang aspeto ng teksto. Para mas maikli, narito ang unang 10 numero sa vector.

```python
[-0.006655829958617687, 0.0026128944009542465, 0.008792596869170666, -0.02446001023054123, -0.008540431968867779, 0.022071078419685364, -0.010703742504119873, 0.003311325330287218, -0.011632772162556648, -0.02187200076878071, ...]
```

## Paano ginagawa ang Embedding index?

Ginawa ang Embedding index para sa araling ito gamit ang sunod-sunod na Python script. Makikita mo ang mga script at tagubilin sa [README](./scripts/README.md?WT.mc_id=academic-105485-koreyst) sa folder na 'scripts` para sa araling ito. Hindi mo kailangang patakbuhin ang mga script na ito para makumpleto ang aralin dahil ibinigay na sa iyo ang Embedding Index.

Isinasagawa ng mga script ang mga sumusunod na operasyon:

1. Dina-download ang transcript ng bawat YouTube video sa [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) playlist.
2. Gamit ang [OpenAI Functions](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/function-calling?WT.mc_id=academic-105485-koreyst), sinusubukang kunin ang pangalan ng tagapagsalita mula sa unang 3 minuto ng transcript sa YouTube. Iniimbak sa Embedding Index ang pangalan ng tagapagsalita para sa bawat video na pinangalanang `embedding_index_3m.json`.
3. Pagkatapos, hinahati-hati ang teksto ng transcript sa mga **bahaging tig-3 minuto ng teksto**. May humigit-kumulang 20 salitang nag-o-overlap mula sa susunod na bahagi upang matiyak na hindi mapuputol ang Embedding ng bahaging iyon at upang magbigay ng mas magandang konteksto sa paghahanap.
4. Pagkatapos, ipinapasa ang bawat bahagi ng teksto sa OpenAI Chat API para ibuod ito sa 60 salita. Iniimbak din ang buod sa Embedding Index `embedding_index_3m.json`.
5. Panghuli, ipinapasa ang teksto ng bahagi sa OpenAI Embedding API. Nagbabalik ang Embedding API ng vector na may 1536 numero na kumakatawan sa semantikong kahulugan ng bahagi. Iniimbak ang bahagi kasama ng OpenAI Embedding vector sa isang Embedding Index `embedding_index_3m.json`.

### Mga Vector Database

Para mapasimple ang aralin, nakaimbak ang Embedding Index sa isang JSON file na pinangalanang `embedding_index_3m.json` at nilo-load sa isang Pandas DataFrame. Gayunman, sa aktuwal na produksyon, itatago ang Embedding Index sa isang vector database gaya ng [Azure Cognitive Search](https://learn.microsoft.com/training/modules/improve-search-results-vector-search?WT.mc_id=academic-105485-koreyst), [Redis](https://cookbook.openai.com/examples/vector_databases/redis/readme?WT.mc_id=academic-105485-koreyst), [Pinecone](https://cookbook.openai.com/examples/vector_databases/pinecone/readme?WT.mc_id=academic-105485-koreyst), [Weaviate](https://cookbook.openai.com/examples/vector_databases/weaviate/readme?WT.mc_id=academic-105485-koreyst), ilan lamang sa mga halimbawa nito.

## Pag-unawa sa cosine similarity

Natuto na tayo tungkol sa mga text embedding. Ang susunod na hakbang ay matutuhan kung paano gamitin ang mga ito para maghanap ng data at, higit sa lahat, hanapin ang mga embedding na pinakamalapit sa isang partikular na query gamit ang cosine similarity.

### Ano ang cosine similarity?

Panukat ang cosine similarity ng pagkakatulad ng dalawang vector; maririnig mo rin itong tawaging `nearest neighbor search`. Para magsagawa ng paghahanap gamit ang cosine similarity, kailangan mong _i-vectorize_ ang _query_ na teksto gamit ang OpenAI Embedding API. Pagkatapos, kalkulahin ang _sa pagitan ng_ query vector at ng bawat vector sa Embedding Index. Tandaan na may vector ang Embedding Index para sa bawat bahagi ng teksto ng transcript sa YouTube. Panghuli, ayusin ang mga resulta ayon sa cosine similarity. Ang mga bahagi ng teksto na may pinakamataas na cosine similarity ang pinakakahawig ng query.

Mula sa pananaw ng matematika, sinusukat ng cosine similarity ang cosine ng anggulo sa pagitan ng dalawang vector na naka-project sa isang multidimensiyonal na espasyo. Kapaki-pakinabang ang sukat na ito dahil kahit magkalayo ang dalawang dokumento batay sa Euclidean distance dahil sa laki ng mga ito, maaari pa ring mas maliit ang anggulo sa pagitan ng mga ito at samakatuwid ay mas mataas ang cosine similarity. Para sa higit pang impormasyon tungkol sa mga equation ng cosine similarity, tingnan ang [Cosine similarity](https://en.wikipedia.org/wiki/Cosine_similarity?WT.mc_id=academic-105485-koreyst).

## Pagbuo ng una mong application sa paghahanap

Susunod, matututuhan natin kung paano bumuo ng application sa paghahanap gamit ang Embeddings. Bibigyang-daan nito ang mga estudyante na maghanap ng video sa pamamagitan ng pag-type ng tanong. Magbabalik ito ng listahan ng mga video na may kaugnayan sa tanong. Magbabalik din ito ng link papunta sa bahagi ng video kung saan matatagpuan ang sagot sa tanong.

Gumamit ng Python 3.12 o mas bago para sa solusyong ito; inirerekomenda ang Python 3.14.11 para sa bagong environment. Sundin ang [gabay sa lokal na pag-setup](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) sa Windows, macOS, o Linux, at i-install ang mga kinakailangan para sa araling ito sa hiwalay na environment.

## Takdang-aralin — pagbuo ng application sa paghahanap para matulungan ang mga estudyante

Ipinakilala natin ang aming startup sa simula ng araling ito. Panahon na ngayon para bigyang-kakayahan ang mga estudyante na bumuo ng application sa paghahanap para sa kanilang mga pagtatasa.

Sa takdang-araling ito, gagawin mo ang mga Azure OpenAI Services na gagamitin sa pagbuo ng application sa paghahanap. Gagawa ka ng mga sumusunod na Azure OpenAI Services. Kakailanganin mo ng Azure subscription para makumpleto ang takdang-araling ito.

### Simulan ang Azure Cloud Shell

1. Mag-sign in sa [Azure portal](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst).
2. Piliin ang icon ng Cloud Shell sa kanang sulok sa itaas ng Azure portal.
3. Piliin ang **Bash** bilang uri ng environment.

#### Gumawa ng resource group

> Para sa mga tagubiling ito, ginagamit namin ang resource group na pinangalanang "semantic-video-search" sa East US.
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

Kapag pinatakbo mo ang notebook, ipo-prompt kang maglagay ng query. Ganito ang magiging hitsura ng input box:

![Input box kung saan maglalagay ng query ang user](../../../translated_images/tl/notebook-search.1e320b9c7fcbb0bc.webp?WT.mc_id=academic-105485-koreyst)

## Magaling!! Ipagpatuloy ang Pagkatuto

Pagkatapos makumpleto ang araling ito, tingnan ang aming [koleksiyon sa pagkatuto tungkol sa Generative AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) para higit pang mapalawak ang kaalaman mo tungkol sa Generative AI!

Pumunta sa Aralin 9, kung saan titingnan natin kung paano [bumuo ng mga application na lumilikha ng larawan](../09-building-image-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->