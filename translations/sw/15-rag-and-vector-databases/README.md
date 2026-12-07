# Uzalishaji Ulioimarishwa kwa Urejeshaji (RAG) na Hifadhidata za Vekta

[![Uzalishaji Ulioimarishwa kwa Urejeshaji (RAG) na Hifadhidata za Vekta](../../../translated_images/sw/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

Katika somo la programu za utafutaji, tulijifunza kwa ufupi jinsi ya kuunganisha data yako mwenyewe kwenye Miundo Mikubwa ya Lugha (LLMs). Katika somo hili, tutachunguza kwa undani zaidi dhana ya kuweka data yako kama msingi katika programu yako ya LLM, jinsi mchakato huo unavyofanya kazi na mbinu za kuhifadhi data, ikiwemo embeddings na maandishi.

> **Video Inakuja Hivi Karibuni**

## Utangulizi

Katika somo hili tutashughulikia yafuatayo:

- Utangulizi wa RAG, maana yake na kwa nini inatumika katika AI (akili bandia).

- Kuelewa hifadhidata za vekta ni nini na kuunda moja kwa ajili ya programu yetu.

- Mfano wa vitendo wa jinsi ya kuunganisha RAG kwenye programu.

## Malengo ya Kujifunza

Baada ya kukamilisha somo hili, utaweza:

- Kueleza umuhimu wa RAG katika urejeshaji na uchakataji wa data.

- Kusanidi programu ya RAG na kuweka LLM kwenye msingi wa data yako

- Kuunganisha RAG na hifadhidata za vekta kwa ufanisi katika programu za LLM.

## Hali Yetu: kuboresha LLM zetu kwa kutumia data yetu wenyewe

Kwa somo hili, tunataka kuongeza madokezo yetu wenyewe kwenye kampuni changa ya elimu, ili chatbot iweze kupata maelezo zaidi kuhusu masomo mbalimbali. Kwa kutumia madokezo tuliyo nayo, wanafunzi wataweza kusoma vizuri zaidi na kuelewa mada mbalimbali, jambo litakalorahisisha marudio ya mitihani yao. Ili kuunda hali yetu, tutatumia:

- `Azure OpenAI:` LLM tutakayotumia kuunda chatbot yetu

- `AI for beginners' lesson on Neural Networks`: hizi zitakuwa data tutakazotumia kuweka LLM yetu kwenye msingi

- `Azure AI Search` na `Azure Cosmos DB:` hifadhidata ya vekta ya kuhifadhi data yetu na kuunda faharasa ya utafutaji

Watumiaji wataweza kuunda maswali ya mazoezi na kadi za kujikumbusha za marudio kutokana na madokezo yao na kuyafupisha madokezo hayo kuwa muhtasari mfupi. Ili kuanza, hebu tuangalie RAG ni nini na jinsi inavyofanya kazi:

## Uzalishaji Ulioimarishwa kwa Urejeshaji (RAG)

Chatbot inayotumia LLM huchakata vidokezo vya watumiaji ili kutoa majibu. Imeundwa ili iweze kuingiliana na watumiaji na kushughulikia mada mbalimbali. Hata hivyo, majibu yake yana mipaka ya muktadha uliotolewa na data iliyotumika kuifundisha awali. Kwa mfano, maarifa ya GPT-4 yanaishia Septemba 2021, yaani haina maarifa kuhusu matukio yaliyotokea baada ya kipindi hicho. Zaidi ya hayo, data iliyotumika kufundisha LLM haijumuishi taarifa za siri kama vile madokezo ya kibinafsi au mwongozo wa bidhaa wa kampuni.

### Jinsi RAG (Uzalishaji Ulioimarishwa kwa Urejeshaji) inavyofanya kazi

![mchoro unaoonyesha jinsi RAG inavyofanya kazi](../../../translated_images/sw/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Tuseme unataka kupeleka chatbot inayounda maswali kutoka kwenye madokezo yako; utahitaji kuiunganisha kwenye hifadhidata ya maarifa. Hapa ndipo RAG inapoingia kusaidia. RAG hufanya kazi kama ifuatavyo:

- **Hifadhidata ya maarifa:** Kabla ya urejeshaji, hati hizi zinahitaji kuingizwa na kuchakatwa mapema, kwa kawaida kwa kugawa hati kubwa katika vipande vidogo, kuvibadilisha kuwa embeddings za maandishi na kuvihifadhi kwenye hifadhidata.

- **Swali la mtumiaji:** mtumiaji anauliza swali

- **Urejeshaji:** Mtumiaji anapouliza swali, modeli ya embedding hurejesha taarifa husika kutoka kwenye hifadhidata yetu ya maarifa ili kutoa muktadha zaidi utakaowekwa kwenye kidokezo.

- **Uzalishaji Ulioimarishwa:** LLM huboresha jibu lake kwa kutumia data iliyorejeshwa. Hii huwezesha jibu linalotolewa kutegemea si tu data ya mafunzo ya awali, bali pia taarifa husika kutoka kwenye muktadha ulioongezwa. Data iliyorejeshwa hutumika kuimarisha majibu ya LLM. Kisha LLM hutoa jibu kwa swali la mtumiaji.

![Mchoro unaoonyesha usanifu wa RAG](../../../translated_images/sw/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG huunganisha mfumo wa urejeshaji na mfumo wa uzalishaji: swali hubadilishwa kuwa vekta, hulinganishwa na faharasa ya hati ili kupata vipande husika vya maandishi, na vipande hivyo hutolewa kama muktadha kwa LLM, ambayo huzalisha jibu. Mfumo wa urejeshaji na mfumo wa uzalishaji unaweza kutumia modeli tofauti; RAG haihitaji transfoma ya encoder-decoder.

Mbinu mbili za kutekeleza RAG kulingana na karatasi iliyopendekezwa: [Retrieval-Augmented Generation for Knowledge intensive NLP (programu ya uchakataji wa lugha asilia) Tasks](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst) ni:

- **_RAG-Sequence_** kutumia hati zilizorejeshwa kutabiri jibu bora zaidi kwa swali la mtumiaji

- **RAG-Token** kutumia hati kuzalisha tokeni inayofuata, kisha kuzirejesha ili kujibu swali la mtumiaji

### Kwa nini utumie RAG?

- **Utajiri wa taarifa:** huhakikisha majibu ya maandishi ni ya kisasa na yana taarifa za sasa. Kwa hiyo, huboresha utendaji katika kazi mahususi za kikoa kwa kupata maarifa kutoka kwenye hifadhidata ya ndani.

- Hupunguza uzushi kwa kutumia **data inayoweza kuthibitishwa** katika hifadhidata ya maarifa ili kutoa muktadha kwa maswali ya watumiaji.

- Ni **nafuu** kwa sababu gharama yake ni ndogo ikilinganishwa na kufanya urekebishaji maalum wa LLM

## Kuunda hifadhidata ya maarifa

Programu yetu inategemea data yetu ya kibinafsi, yaani somo la Neural Network kutoka kwenye mtaala wa AI for Beginners.

### Hifadhidata za Vekta

Hifadhidata ya vekta, tofauti na hifadhidata za kawaida, ni hifadhidata maalum iliyoundwa kuhifadhi, kudhibiti na kutafuta vekta zilizowekwa kama embeddings. Huhifadhi uwakilishi wa nambari wa hati. Kugawa data kuwa embeddings za nambari hurahisisha mfumo wetu wa AI kuelewa na kuchakata data hiyo.

Kwa kuwa LLM zina kikomo cha idadi ya tokeni za ingizo, tunagawanya hati katika vipande kabla ya kuzibadilisha kuwa embeddings. Mtumiaji anapouliza swali, embeddings zinazofanana zaidi na swali hutambua vipande husika vya maandishi, ambavyo hurudishwa pamoja na kidokezo. Kugawa katika vipande pia hupunguza idadi ya tokeni zinazotumwa kwa LLM, hivyo kunaweza kupunguza gharama.

Baadhi ya hifadhidata maarufu za vekta ni Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant na DeepLake. Unaweza kuunda modeli ya Azure Cosmos DB ukitumia Azure CLI kwa amri ifuatayo:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### Kutoka maandishi hadi embeddings

Kabla ya kuhifadhi data yetu, tutahitaji kuibadilisha kuwa embeddings za vekta. Ikiwa unashughulikia hati kubwa au maandishi marefu, unaweza kuyagawa katika vipande kulingana na maswali unayotarajia. Kugawa kunaweza kufanywa katika kiwango cha sentensi au aya. Kwa kuwa kugawa katika vipande hupata maana kutokana na maneno yaliyo karibu navyo, unaweza kuongeza muktadha mwingine kwenye kipande, kwa mfano, kwa kuongeza kichwa cha hati au kujumuisha maandishi kabla au baada ya kipande. Unaweza kugawa data kama ifuatavyo:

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

Baada ya kugawa katika vipande, tunaweza kubadilisha maandishi yetu kuwa embeddings kwa kutumia modeli mbalimbali za embedding. Baadhi ya modeli unazoweza kutumia ni: word2vec, ada-002 ya OpenAI, Azure Computer Vision na nyingine nyingi. Kuchagua modeli ya kutumia kutategemea lugha unazotumia, aina ya maudhui yanayowekwa kwenye embeddings (maandishi/picha/sauti), ukubwa wa ingizo inayoweza kuwekwa kwenye embedding na urefu wa matokeo ya embedding.

Mfano wa maandishi yaliyowekwa kwenye embedding kwa kutumia modeli ya `text-embedding-ada-002` ya OpenAI ni:
![embedding ya neno cat](../../../translated_images/sw/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Urejeshaji na Utafutaji wa Vekta

Mtumiaji anapouliza swali, mfumo wa urejeshaji hulibadilisha kuwa vekta kwa kutumia kisimbaji cha swali, kisha hutafuta vekta husika kwenye faharasa ya utafutaji wa hati zetu. Baada ya hapo, hubadilisha vekta ya ingizo na vekta za hati kuwa maandishi na kuyapitisha kwenye LLM.

### Urejeshaji

Urejeshaji hufanyika mfumo unapojaribu kupata haraka hati kutoka kwenye faharasa zinazokidhi vigezo vya utafutaji. Lengo la mfumo wa urejeshaji ni kupata hati zitakazotumiwa kutoa muktadha na kuweka LLM kwenye msingi wa data yako.

Kuna njia kadhaa za kutafuta ndani ya hifadhidata yetu, kama vile:

- **Utafutaji wa maneno muhimu** - hutumika kutafuta maandishi

- **Utafutaji wa vekta** - hubadilisha hati kutoka maandishi hadi uwakilishi wa vekta kwa kutumia modeli za embedding, hivyo kuruhusu **utafutaji wa kisemantiki** unaotumia maana ya maneno. Urejeshaji hufanywa kwa kutafuta hati ambazo uwakilishi wake wa vekta uko karibu zaidi na swali la mtumiaji.

- **Mseto** - mchanganyiko wa utafutaji wa maneno muhimu na utafutaji wa vekta.

Changamoto ya urejeshaji hutokea wakati hakuna jibu linalofanana na swali kwenye hifadhidata; mfumo basi hurejesha taarifa bora zaidi unazoweza kupata. Hata hivyo, unaweza kutumia mbinu kama kuweka umbali wa juu kabisa wa umuhimu au kutumia utafutaji mseto unaochanganya utafutaji wa maneno muhimu na wa vekta. Katika somo hili tutatumia utafutaji mseto, ambao unachanganya utafutaji wa vekta na wa maneno muhimu. Tutahifadhi data yetu kwenye dataframe yenye safu wima zilizo na vipande pamoja na embeddings.

### Ufanano wa Vekta

Mfumo wa urejeshaji utatafuta embeddings zilizo karibu kwenye hifadhidata ya maarifa—majirani wa karibu—kwa sababu zinawakilisha maandishi yanayofanana. Katika hali hii, mtumiaji anapotuma swali, kwanza hubadilishwa kuwa embedding kisha hulinganishwa na embeddings zinazofanana. Kipimo kinachotumika sana kulinganisha ufanano wa vekta ni ufanano wa kosaini, unaotegemea pembe kati ya vekta mbili.

Vipimo vingine tunavyoweza kutumia kupima ufanano ni pamoja na umbali wa Euclidean, ambao ni mstari ulionyooka kati ya ncha za vekta, na bidhaa ya nukta, inayopima jumla ya bidhaa za vipengele vinavyolingana katika vekta mbili.

### Faharasa ya utafutaji

Tunapofanya urejeshaji, tutahitaji kuunda faharasa ya utafutaji kwa ajili ya hifadhidata yetu ya maarifa kabla ya kuanza kutafuta. Faharasa itahifadhi embeddings zetu na inaweza kurejesha kwa haraka vipande vinavyofanana zaidi, hata katika hifadhidata kubwa. Tunaweza kuunda faharasa yetu ndani ya kompyuta kwa kutumia:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Kupanga upya

Baada ya kutafuta kwenye hifadhidata, huenda ukahitaji kupanga matokeo kuanzia yale yanayohusika zaidi. LLM ya kupanga upya hutumia Mafunzo ya Mashine kuboresha umuhimu wa matokeo ya utafutaji kwa kuyapanga kuanzia yale yanayohusika zaidi. Kwa kutumia Azure AI Search, kupanga upya hufanywa kiotomatiki kwa kutumia kipanga upya cha kisemantiki. Mfano wa jinsi kupanga upya kunavyofanya kazi kwa kutumia majirani wa karibu:

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

## Kuunganisha yote pamoja

Hatua ya mwisho ni kuongeza LLM yetu ili tuweze kupata majibu yanayotegemea data yetu. Tunaweza kutekeleza hili kama ifuatavyo:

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

## Kutathmini programu yetu

### Vipimo vya Tathmini

- Ubora wa majibu yaliyotolewa, kuhakikisha yanasikika ya kawaida, fasaha na kama ya binadamu

- Utegemezi wa data kwenye msingi: kutathmini ikiwa jibu lilitokana na hati zilizotolewa

- Umuhimu: kutathmini ikiwa jibu linalingana na linahusiana na swali lililoulizwa

- Ufasaha - ikiwa jibu linaeleweka kisarufi

## Matumizi ya RAG (Uzalishaji Ulioimarishwa kwa Urejeshaji) na hifadhidata za vekta

Kuna matumizi mengi tofauti ambapo RAG inaweza kuboresha programu yako, kama vile:

- Maswali na Majibu: kuweka data ya kampuni yako kama msingi wa gumzo ambalo wafanyakazi wanaweza kutumia kuuliza maswali.

- Mifumo ya Mapendekezo: ambapo unaweza kuunda mfumo unaolingana na thamani zinazofanana zaidi, k.m. filamu, migahawa na mengine mengi.

- Huduma za Chatbot: unaweza kuhifadhi historia ya gumzo na kubinafsisha mazungumzo kulingana na data ya mtumiaji.

- Utafutaji wa picha unaotegemea embeddings za vekta, muhimu kwa utambuzi wa picha na ugunduzi wa hitilafu.

## Muhtasari

Somo hili lilishughulikia misingi ya RAG, kuanzia kuongeza data kwenye programu yako hadi kuchakata swali na kuzalisha jibu. Miundo kama Semantic Kernel na LangChain inaweza kusaidia kupanga mifumo ya urejeshaji. Ikiwa programu yako inahitaji wakala wa kuchagua wakati wa kurejesha taarifa au kutumia zana nyingine, endelea na [Somo la 17: Kuunda mawakala wa AI](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), linalotumia Microsoft Agent Framework na Microsoft Foundry.

## Kazi

Ili kuendelea kujifunza kuhusu Uzalishaji Ulioimarishwa kwa Urejeshaji (RAG), unaweza kuunda:

- Kiolesura cha mbele cha programu kwa kutumia mfumo unaoupenda

- Tumia mfumo, ama LangChain au Semantic Kernel, na uunde upya programu yako.

Hongera kwa kukamilisha somo 👏.

## Kujifunza hakuishii hapa, endelea na safari

Baada ya kukamilisha somo hili, tembelea [mkusanyiko wetu wa Mafunzo ya AI Zalishi](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ili kuendelea kuongeza maarifa yako kuhusu AI Zalishi!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->