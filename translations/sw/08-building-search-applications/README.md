# Kuunda Programu za Utafutaji

[![Utangulizi wa AI Zalishi na Miundo Mikubwa ya Lugha](../../../translated_images/sw/08-lesson-banner.8fff48c566dad08a.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/W0-nzXjOjr0?si=GcsqiTTvd7RKbo7V)

> > _Bofya picha iliyo juu ili kutazama video ya somo hili_

Kuna mengi zaidi kuhusu LLM kuliko roboti za mazungumzo na uzalishaji wa maandishi. Pia inawezekana kuunda programu za utafutaji kwa kutumia Embeddings. Embeddings ni uwakilishaji wa data kwa nambari, unaojulikana pia kama vekta, na unaweza kutumika kwa utafutaji wa kisemantiki wa data.

Katika somo hili, utaunda programu ya utafutaji kwa ajili ya kampuni yetu changa ya elimu. Kampuni yetu changa ni shirika lisilo la faida ambalo hutoa elimu bila malipo kwa wanafunzi katika nchi zinazoendelea. Kampuni yetu changa ina idadi kubwa ya video za YouTube ambazo wanafunzi wanaweza kutumia kujifunza kuhusu AI. Kampuni yetu changa inataka kuunda programu ya utafutaji inayowawezesha wanafunzi kutafuta video ya YouTube kwa kuandika swali.

Kwa mfano, mwanafunzi anaweza kuandika 'Jupyter Notebooks ni nini?' au 'Azure ML ni nini?' na programu ya utafutaji itarudisha orodha ya video za YouTube zinazohusiana na swali hilo. Bora zaidi, programu ya utafutaji itarudisha kiungo cha mahali kwenye video ambapo jibu la swali hilo linapatikana.

## Utangulizi

Katika somo hili, tutashughulikia:

- Utafutaji wa kisemantiki dhidi ya utafutaji wa maneno muhimu.
- Embeddings za Maandishi ni nini.
- Kuunda Faharasa ya Embeddings za Maandishi.
- Kutafuta katika Faharasa ya Embeddings za Maandishi.

## Malengo ya Kujifunza

Baada ya kukamilisha somo hili, utaweza:

- Kueleza tofauti kati ya utafutaji wa kisemantiki na wa maneno muhimu.
- Kueleza Embeddings za Maandishi ni nini.
- Kuunda programu inayotumia Embeddings kutafuta data.

## Kwa nini uunde programu ya utafutaji?

Kuunda programu ya utafutaji kutakusaidia kuelewa jinsi ya kutumia Embeddings kutafuta data. Pia utajifunza jinsi ya kuunda programu ya utafutaji ambayo wanafunzi wanaweza kutumia kupata taarifa kwa haraka.

Somo hili linajumuisha Faharasa ya Embedding ya nakala za video za YouTube za chaneli ya Microsoft ya YouTube ya [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1). AI Show ni chaneli ya YouTube inayokufundisha kuhusu AI na ujifunzaji wa mashine. Faharasa ya Embedding ina Embeddings za kila nakala ya video za YouTube hadi Oktoba 2023. Utatumia Faharasa ya Embedding kuunda programu ya utafutaji kwa ajili ya kampuni yetu changa. Programu ya utafutaji inarudisha kiungo cha mahali kwenye video ambapo jibu la swali hilo linapatikana. Hii ni njia nzuri kwa wanafunzi kupata taarifa wanazohitaji kwa haraka.

Ifuatayo ni mfano wa swali la kisemantiki: 'je, unaweza kutumia rstudio na azure ml?'. Angalia URL ya YouTube; utaona kuwa URL ina muhuri wa muda unaokupeleka kwenye mahali kwenye video ambapo jibu la swali hilo linapatikana.

![Swali la kisemantiki la "je, unaweza kutumia rstudio na Azure ML"](../../../translated_images/sw/query-results.bb0480ebf025fac6.webp?WT.mc_id=academic-105485-koreyst)

## Utafutaji wa kisemantiki ni nini?

Huenda sasa unajiuliza, utafutaji wa kisemantiki ni nini? Utafutaji wa kisemantiki ni mbinu ya utafutaji inayotumia semantiki, au maana, ya maneno katika swali ili kurudisha matokeo yanayohusiana.

Huu hapa mfano wa utafutaji wa kisemantiki. Tuseme unatafuta kununua gari; unaweza kutafuta 'gari la ndoto zangu'. Utafutaji wa kisemantiki unaelewa kuwa `dreaming` kuhusu gari, bali unatafuta gari la `ideal`. Utafutaji wa kisemantiki unaelewa nia yako na kurudisha matokeo yanayohusiana. Njia mbadala ni `keyword search` ambayo ingetafuta kihalisi ndoto kuhusu magari na mara nyingi kurudisha matokeo yasiyohusiana.

## Embeddings za Maandishi ni nini?

[Embeddings za maandishi](https://en.wikipedia.org/wiki/Word_embedding?WT.mc_id=academic-105485-koreyst) ni mbinu ya uwakilishaji wa maandishi inayotumika katika [uchakataji wa lugha asilia](https://en.wikipedia.org/wiki/Natural_language_processing?WT.mc_id=academic-105485-koreyst). Embeddings za maandishi ni uwakilishaji wa kisemantiki wa maandishi kwa nambari. Embeddings hutumika kuwakilisha data kwa njia ambayo mashine inaweza kuelewa kwa urahisi. Kuna miundo mingi ya kuunda embeddings za maandishi; katika somo hili, tutazingatia kuzalisha embeddings kwa kutumia Muundo wa OpenAI Embedding.

Huu hapa mfano; fikiria kuwa maandishi yafuatayo yapo kwenye nakala ya mojawapo ya vipindi kwenye chaneli ya YouTube ya AI Show:

```text
Today we are going to learn about Azure Machine Learning.
```

Tungepeleka maandishi hayo kwenye OpenAI Embedding API, nayo ingerudisha embedding ifuatayo yenye nambari 1536, yaani vekta. Kila nambari kwenye vekta inawakilisha kipengele tofauti cha maandishi. Kwa ufupi, hizi hapa nambari 10 za kwanza kwenye vekta.

```python
[-0.006655829958617687, 0.0026128944009542465, 0.008792596869170666, -0.02446001023054123, -0.008540431968867779, 0.022071078419685364, -0.010703742504119873, 0.003311325330287218, -0.011632772162556648, -0.02187200076878071, ...]
```

## Faharasa ya Embedding huundwaje?

Faharasa ya Embedding ya somo hili iliundwa kwa mfululizo wa hati za Python. Utapata hati hizo pamoja na maagizo katika [README](./scripts/README.md?WT.mc_id=academic-105485-koreyst) kwenye folda ya 'scripts` ya somo hili. Huhitaji kutekeleza hati hizi ili kukamilisha somo hili, kwa kuwa Faharasa ya Embedding imetolewa kwa ajili yako.

Hati hizo hufanya shughuli zifuatazo:

1. Nakala ya kila video ya YouTube kwenye orodha ya kucheza ya [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) hupakuliwa.
2. Kwa kutumia [OpenAI Functions](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/function-calling?WT.mc_id=academic-105485-koreyst), jaribio hufanywa la kutoa jina la mzungumzaji kutoka dakika 3 za kwanza za nakala ya YouTube. Jina la mzungumzaji wa kila video huhifadhiwa katika Faharasa ya Embedding inayoitwa `embedding_index_3m.json`.
3. Kisha maandishi ya nakala hugawanywa katika **vipande vya maandishi vya dakika 3**. Kipande hiki kina takriban maneno 20 yanayoingiliana na kipande kinachofuata ili kuhakikisha kuwa Embedding ya kipande haikatizwi na kutoa muktadha bora wa utafutaji.
4. Kisha kila kipande cha maandishi hupelekwa kwenye OpenAI Chat API ili kufupisha maandishi hayo kwa maneno 60. Muhtasari pia huhifadhiwa katika Faharasa ya Embedding `embedding_index_3m.json`.
5. Mwishowe, maandishi ya kipande hupelekwa kwenye OpenAI Embedding API. Embedding API hurudisha vekta yenye nambari 1536 zinazowakilisha maana ya kisemantiki ya kipande hicho. Kipande hicho pamoja na vekta ya OpenAI Embedding huhifadhiwa katika Faharasa ya Embedding `embedding_index_3m.json`.

### Hifadhidata za Vekta

Kwa urahisi wa somo hili, Faharasa ya Embedding huhifadhiwa katika faili ya JSON inayoitwa `embedding_index_3m.json` na kupakiwa kwenye Pandas DataFrame. Hata hivyo, katika mazingira ya uzalishaji, Faharasa ya Embedding ingehifadhiwa katika hifadhidata ya vekta kama vile [Azure Cognitive Search](https://learn.microsoft.com/training/modules/improve-search-results-vector-search?WT.mc_id=academic-105485-koreyst), [Redis](https://cookbook.openai.com/examples/vector_databases/redis/readme?WT.mc_id=academic-105485-koreyst), [Pinecone](https://cookbook.openai.com/examples/vector_databases/pinecone/readme?WT.mc_id=academic-105485-koreyst), [Weaviate](https://cookbook.openai.com/examples/vector_databases/weaviate/readme?WT.mc_id=academic-105485-koreyst), kutaja mifano michache tu.

## Kuelewa ufanano wa kosaini

Tumejifunza kuhusu embeddings za maandishi; hatua inayofuata ni kujifunza jinsi ya kutumia embeddings za maandishi kutafuta data, na hasa jinsi ya kupata embeddings zinazofanana zaidi na swali fulani kwa kutumia ufanano wa kosaini.

### Ufanano wa kosaini ni nini?

Ufanano wa kosaini ni kipimo cha ufanano kati ya vekta mbili; pia utasikia ukiitwa `nearest neighbor search`. Ili kufanya utafutaji wa ufanano wa kosaini, unahitaji _kubadilisha maandishi ya _swali_ kuwa vekta_ kwa kutumia OpenAI Embedding API. Kisha, hesabu _ufanano wa kosaini_ kati ya vekta ya swali na kila vekta katika Faharasa ya Embedding. Kumbuka, Faharasa ya Embedding ina vekta kwa kila kipande cha maandishi ya nakala ya YouTube. Mwishowe, panga matokeo kwa ufanano wa kosaini; vipande vya maandishi vyenye ufanano wa juu zaidi wa kosaini ndivyo vinavyofanana zaidi na swali.

Kwa mtazamo wa hisabati, ufanano wa kosaini hupima kosaini ya pembe kati ya vekta mbili zilizochorwa katika nafasi ya vipimo vingi. Kipimo hiki kina manufaa kwa sababu, hata kama hati mbili ziko mbali kwa umbali wa Euclidean kutokana na ukubwa, bado zinaweza kuwa na pembe ndogo kati yake na hivyo kuwa na ufanano wa juu zaidi wa kosaini. Kwa maelezo zaidi kuhusu milinganyo ya ufanano wa kosaini, tazama [Ufanano wa kosaini](https://en.wikipedia.org/wiki/Cosine_similarity?WT.mc_id=academic-105485-koreyst).

## Kuunda programu yako ya kwanza ya utafutaji

Kisha, tutajifunza jinsi ya kuunda programu ya utafutaji kwa kutumia Embeddings. Programu ya utafutaji itawawezesha wanafunzi kutafuta video kwa kuandika swali. Programu ya utafutaji itarudisha orodha ya video zinazohusiana na swali hilo. Pia itarudisha kiungo cha mahali kwenye video ambapo jibu la swali hilo linapatikana.

Suluhisho hili liliundwa na kujaribiwa kwenye Windows 11, macOS, na Ubuntu 22.04 kwa kutumia Python 3.10 au toleo la baadaye. Unaweza kupakua Python kutoka [python.org](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst).

## Kazi - kuunda programu ya utafutaji ili kuwawezesha wanafunzi

Tulitambulisha kampuni yetu changa mwanzoni mwa somo hili. Sasa ni wakati wa kuwawezesha wanafunzi kuunda programu ya utafutaji kwa ajili ya tathmini zao.

Katika kazi hii, utaunda Azure OpenAI Services zitakazotumika kuunda programu ya utafutaji. Utaunda Azure OpenAI Services zifuatazo. Utahitaji usajili wa Azure ili kukamilisha kazi hii.

### Anzisha Azure Cloud Shell

1. Ingia kwenye [Azure portal](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst).
2. Chagua ikoni ya Cloud Shell kwenye kona ya juu kulia ya Azure portal.
3. Chagua **Bash** kama aina ya mazingira.

#### Unda kikundi cha rasilimali

> Katika maagizo haya, tunatumia kikundi cha rasilimali kinachoitwa "semantic-video-search" katika East US.
> Unaweza kubadilisha jina la kikundi cha rasilimali, lakini ukibadilisha eneo la rasilimali,
> angalia [jedwali la upatikanaji wa miundo](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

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

#### Sambaza muundo wa OpenAI Embedding

Kutoka Azure Cloud Shell, endesha amri ifuatayo ili kusambaza muundo wa OpenAI Embedding.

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

Fungua [daftari la suluhisho](./python/aoai-solution.ipynb?WT.mc_id=academic-105485-koreyst) katika GitHub Codespaces na ufuate maagizo katika Jupyter Notebook.

Unapoendesha daftari, utaombwa uweke swali. Kisanduku cha ingizo kitaonekana hivi:

![Kisanduku cha kuingiza swali kwa mtumiaji](../../../translated_images/sw/notebook-search.1e320b9c7fcbb0bc.webp?WT.mc_id=academic-105485-koreyst)

## Kazi Nzuri! Endelea Kujifunza

Baada ya kukamilisha somo hili, tembelea [mkusanyiko wetu wa Mafunzo ya AI Zalishi](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ili kuendelea kuongeza maarifa yako kuhusu AI Zalishi!

Nenda kwenye Somo la 9 ambako tutaangalia jinsi ya [kuunda programu za uzalishaji wa picha](../09-building-image-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->