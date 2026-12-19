# Kuunda Programu za Utafutaji

[![Utangulizi wa AI Zalishi na Miundo Mikubwa ya Lugha](../../../translated_images/sw/08-lesson-banner.8fff48c566dad08a.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/W0-nzXjOjr0?si=GcsqiTTvd7RKbo7V)

> > _Bofya picha iliyo hapo juu ili kutazama video ya somo hili_

LLM zina matumizi mengi zaidi ya roboti za mazungumzo na uzalishaji wa maandishi. Pia inawezekana kuunda programu za utafutaji kwa kutumia Embeddings. Embeddings ni uwakilishi wa data kwa nambari, unaojulikana pia kama vekta, na unaweza kutumiwa kutafuta data kimaana.

Katika somo hili, utaunda programu ya utafutaji kwa ajili ya shirika letu changa la elimu. Shirika letu changa ni lisilo la faida linalotoa elimu bila malipo kwa wanafunzi katika nchi zinazoendelea. Shirika letu changa lina video nyingi za YouTube ambazo wanafunzi wanaweza kutumia kujifunza kuhusu AI. Shirika letu changa linataka kuunda programu ya utafutaji inayowawezesha wanafunzi kutafuta video ya YouTube kwa kuandika swali.

Kwa mfano, mwanafunzi anaweza kuandika 'Jupyter Notebooks ni nini?' au 'Azure ML ni nini?' na programu ya utafutaji itarudisha orodha ya video za YouTube zinazohusiana na swali hilo. Zaidi ya hayo, programu ya utafutaji itarudisha kiungo cha sehemu ya video iliyo na jibu la swali.

## Utangulizi

Katika somo hili, tutajadili:

- Utafutaji wa kimaana dhidi ya utafutaji wa maneno muhimu.
- Embedding za Maandishi ni nini.
- Kuunda Faharasa ya Embedding za Maandishi.
- Kutafuta katika Faharasa ya Embedding za Maandishi.

## Malengo ya Kujifunza

Baada ya kukamilisha somo hili, utaweza:

- Kutofautisha kati ya utafutaji wa kimaana na utafutaji wa maneno muhimu.
- Kueleza Embedding za Maandishi ni nini.
- Kuunda programu inayotumia Embeddings kutafuta data.

## Kwa nini uunde programu ya utafutaji?

Kuunda programu ya utafutaji kutakusaidia kuelewa jinsi ya kutumia Embeddings kutafuta data. Pia utajifunza jinsi ya kuunda programu ya utafutaji ambayo wanafunzi wanaweza kutumia kupata taarifa haraka.

Somo hili linajumuisha Faharasa ya Embedding iliyo na manukuu ya YouTube ya [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) ya YouTube. AI Show ni chaneli ya YouTube inayokufundisha kuhusu AI na ujifunzaji wa mashine. Faharasa ya Embedding ina Embeddings za kila manukuu ya YouTube hadi Oktoba 2023. Utatumia Faharasa ya Embedding kuunda programu ya utafutaji kwa ajili ya shirika letu changa. Programu ya utafutaji hurejesha kiungo cha sehemu ya video iliyo na jibu la swali. Hii ni njia bora kwa wanafunzi kupata taarifa wanazohitaji haraka.

Ifuatayo ni mfano wa swali la utafutaji wa kimaana: 'je, unaweza kutumia rstudio na azure ml?'. Angalia URL ya YouTube; utaona kuwa ina muhuri wa muda unaokupeleka kwenye sehemu ya video iliyo na jibu la swali.

![Swali la utafutaji wa kimaana: "je, unaweza kutumia rstudio na Azure ML"](../../../translated_images/sw/query-results.bb0480ebf025fac6.webp?WT.mc_id=academic-105485-koreyst)

## Utafutaji wa kimaana ni nini?

Huenda sasa unajiuliza, utafutaji wa kimaana ni nini? Utafutaji wa kimaana ni mbinu ya utafutaji inayotumia semantiki, au maana, ya maneno katika swali ili kurudisha matokeo yanayohusiana.

Huu hapa mfano wa utafutaji wa kimaana. Tuseme unatafuta kununua gari; unaweza kutafuta 'gari la ndoto zangu'. Utafutaji wa kimaana unaelewa kuwa hutafuti `dreaming` kuhusu gari, bali unatafuta kununua gari lako la `ideal` ndoto. Utafutaji wa kimaana huelewa nia yako na kurudisha matokeo yanayohusiana. Njia mbadala ni utafutaji wa `keyword search` ndoto, ambao ungetafuta kihalisi ndoto kuhusu magari na mara nyingi kurudisha matokeo yasiyohusiana.

## Embedding za Maandishi ni nini?

[Embedding za maandishi](https://en.wikipedia.org/wiki/Word_embedding?WT.mc_id=academic-105485-koreyst) ni mbinu ya kuwakilisha maandishi inayotumika katika [uchakataji wa lugha asilia](https://en.wikipedia.org/wiki/Natural_language_processing?WT.mc_id=academic-105485-koreyst). Embedding za maandishi ni uwakilishi wa kimaana wa maandishi kwa nambari. Embeddings hutumika kuwakilisha data kwa njia ambayo mashine inaweza kuelewa kwa urahisi. Kuna miundo mingi ya kuunda Embedding za maandishi; katika somo hili, tutazingatia kutengeneza Embeddings kwa kutumia Muundo wa OpenAI Embedding.

Huu hapa mfano: fikiria kwamba maandishi yafuatayo yako katika manukuu ya mojawapo ya vipindi kwenye chaneli ya YouTube ya AI Show:

```text
Today we are going to learn about Azure Machine Learning.
```

Tungepeleka maandishi hayo kwenye OpenAI Embedding API, nayo ingerudisha Embedding ifuatayo yenye nambari 1536, yaani vekta. Kila nambari katika vekta inawakilisha kipengele tofauti cha maandishi. Ili kufupisha, hizi hapa nambari 10 za kwanza katika vekta.

```python
[-0.006655829958617687, 0.0026128944009542465, 0.008792596869170666, -0.02446001023054123, -0.008540431968867779, 0.022071078419685364, -0.010703742504119873, 0.003311325330287218, -0.011632772162556648, -0.02187200076878071, ...]
```

## Faharasa ya Embedding huundwaje?

Faharasa ya Embedding ya somo hili iliundwa kwa mfululizo wa hati za Python. Utapata hati hizo pamoja na maelekezo katika [README](./scripts/README.md?WT.mc_id=academic-105485-koreyst) kwenye folda ya 'scripts` ' ya somo hili. Huhitaji kuendesha hati hizi ili kukamilisha somo hili, kwa kuwa Faharasa ya Embedding imetolewa kwa ajili yako.

Hati hizo hufanya shughuli zifuatazo:

1. Manukuu ya kila video ya YouTube katika orodha ya kucheza ya [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) hupakuliwa.
2. Kwa kutumia [OpenAI Functions](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/function-calling?WT.mc_id=academic-105485-koreyst), jaribio hufanywa la kutoa jina la mzungumzaji kutoka dakika 3 za kwanza za manukuu ya YouTube. Jina la mzungumzaji wa kila video huhifadhiwa katika Faharasa ya Embedding inayoitwa `embedding_index_3m.json`.
3. Kisha maandishi ya manukuu hugawanywa katika vipande vya maandishi vya **dakika 3**. Kipande hicho hujumuisha takriban maneno 20 yanayoingiliana na kipande kinachofuata ili kuhakikisha kuwa Embedding ya kipande hicho haikatizwi na kutoa muktadha bora zaidi wa utafutaji.
4. Kisha kila kipande cha maandishi hutumwa kwa OpenAI Chat API ili kufupisha maandishi hayo kwa maneno 60. Muhtasari pia huhifadhiwa katika Faharasa ya Embedding `embedding_index_3m.json`.
5. Hatimaye, maandishi ya kipande hutumwa kwa OpenAI Embedding API. Embedding API hurejesha vekta yenye nambari 1536 zinazowakilisha maana ya kimaana ya kipande hicho. Kipande pamoja na vekta ya OpenAI Embedding huhifadhiwa katika Faharasa ya Embedding `embedding_index_3m.json`.

### Hifadhidata za Vekta

Ili kurahisisha somo, Faharasa ya Embedding huhifadhiwa katika faili ya JSON inayoitwa `embedding_index_3m.json` na kupakiwa kwenye Pandas DataFrame. Hata hivyo, katika mazingira ya uzalishaji, Faharasa ya Embedding ingehifadhiwa katika hifadhidata ya vekta kama vile [Azure Cognitive Search](https://learn.microsoft.com/training/modules/improve-search-results-vector-search?WT.mc_id=academic-105485-koreyst), [Redis](https://cookbook.openai.com/examples/vector_databases/redis/readme?WT.mc_id=academic-105485-koreyst), [Pinecone](https://cookbook.openai.com/examples/vector_databases/pinecone/readme?WT.mc_id=academic-105485-koreyst), [Weaviate](https://cookbook.openai.com/examples/vector_databases/weaviate/readme?WT.mc_id=academic-105485-koreyst), kwa kutaja baadhi tu.

## Kuelewa ufanano wa cosine

Tumejifunza kuhusu Embedding za maandishi; hatua inayofuata ni kujifunza jinsi ya kuzitumia kutafuta data, na hasa kupata Embeddings zinazofanana zaidi na swali fulani kwa kutumia ufanano wa cosine.

### Ufanano wa cosine ni nini?

Ufanano wa cosine ni kipimo cha ufanano kati ya vekta mbili; pia utasikia ukiitwa `nearest neighbor search`. Ili kufanya utafutaji wa ufanano wa cosine, unahitaji _kubadilisha kuwa vekta_ maandishi ya _swali_ kwa kutumia OpenAI Embedding API. Kisha ukokotoe _ufanano wa cosine_ kati ya vekta ya swali na kila vekta katika Faharasa ya Embedding. Kumbuka, Faharasa ya Embedding ina vekta kwa kila kipande cha maandishi cha manukuu ya YouTube. Hatimaye, panga matokeo kulingana na ufanano wa cosine; vipande vya maandishi vyenye ufanano mkubwa zaidi wa cosine ndivyo vinavyofanana zaidi na swali.

Kwa mtazamo wa hisabati, ufanano wa cosine hupima kosini ya pembe kati ya vekta mbili zilizowekwa katika nafasi yenye vipimo vingi. Kipimo hiki kina manufaa kwa sababu, ikiwa nyaraka mbili ziko mbali kwa umbali wa Euclidean kutokana na ukubwa wake, bado zinaweza kuwa na pembe ndogo kati yake na hivyo kuwa na ufanano mkubwa zaidi wa cosine. Kwa maelezo zaidi kuhusu milinganyo ya ufanano wa cosine, angalia [Ufanano wa cosine](https://en.wikipedia.org/wiki/Cosine_similarity?WT.mc_id=academic-105485-koreyst).

## Kuunda programu yako ya kwanza ya utafutaji

Kisha tutajifunza jinsi ya kuunda programu ya utafutaji kwa kutumia Embeddings. Programu ya utafutaji itawawezesha wanafunzi kutafuta video kwa kuandika swali. Programu itarudisha orodha ya video zinazohusiana na swali. Pia itarudisha kiungo cha sehemu ya video iliyo na jibu la swali.

Tumia Python 3.12 au toleo la baadaye kwa suluhisho hili; Python 3.14.11 inapendekezwa kwa mazingira mapya. Fuata mwongozo wa [usanidi wa ndani](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) kwenye Windows, macOS, au Linux, na usakinishe mahitaji ya somo hili katika mazingira tofauti.

## Kazi - kuunda programu ya utafutaji ili kuwawezesha wanafunzi

Tulilitambulisha shirika letu changa mwanzoni mwa somo hili. Sasa ni wakati wa kuwawezesha wanafunzi kuunda programu ya utafutaji kwa ajili ya tathmini zao.

Katika kazi hii, utaunda Azure OpenAI Services zitakazotumika kuunda programu ya utafutaji. Utaunda Azure OpenAI Services zifuatazo. Utahitaji usajili wa Azure ili kukamilisha kazi hii.

### Anzisha Azure Cloud Shell

1. Ingia kwenye [Azure portal](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst).
2. Chagua ikoni ya Cloud Shell kwenye kona ya juu kulia ya Azure portal.
3. Chagua **Bash** kama aina ya mazingira.

#### Unda kikundi cha rasilimali

> Katika maelekezo haya, tunatumia kikundi cha rasilimali kinachoitwa "semantic-video-search" katika East US.
> Unaweza kubadilisha jina la kikundi cha rasilimali, lakini unapobadilisha eneo la rasilimali,
> hakikisha unaangalia [jedwali la upatikanaji wa modeli](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```shell
az group create --name semantic-video-search --location eastus
```

#### Unda rasilimali ya Azure OpenAI Service

Kutoka Azure Cloud Shell, endesha amri ifuatayo ili kuunda rasilimali ya Azure OpenAI Service.

```shell
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

#### Pata endpoint na funguo za kutumia katika programu hii

Kutoka Azure Cloud Shell, endesha amri zifuatazo ili kupata endpoint na funguo za rasilimali ya Azure OpenAI Service.

```shell
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

#### Sambaza modeli ya OpenAI Embedding

Kutoka Azure Cloud Shell, endesha amri ifuatayo ili kusambaza modeli ya OpenAI Embedding.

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

## Suluhisho

Fungua [daftari la suluhisho](./python/aoai-solution.ipynb?WT.mc_id=academic-105485-koreyst) katika GitHub Codespaces na ufuate maelekezo katika Jupyter Notebook.

Unapoendesha daftari, utaombwa uweke swali. Kisanduku cha kuingiza kitaonekana hivi:

![Kisanduku cha kuingiza ambacho mtumiaji ataweka swali](../../../translated_images/sw/notebook-search.1e320b9c7fcbb0bc.webp?WT.mc_id=academic-105485-koreyst)

## Kazi nzuri! Endelea Kujifunza

Baada ya kukamilisha somo hili, angalia [mkusanyiko wetu wa Mafunzo ya AI Zalishi](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ili kuendelea kuongeza maarifa yako kuhusu AI Zalishi!

Nenda kwenye Somo la 9 ambapo tutaangalia jinsi ya [kuunda programu za uzalishaji wa picha](../09-building-image-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->