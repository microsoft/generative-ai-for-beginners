# Uzalishaji Ulioboreshwa kwa Urejeshaji (RAG) na Hifadhidata za Vekta

[![Uzalishaji Ulioboreshwa kwa Urejeshaji (RAG) na Hifadhidata za Vekta](../../../translated_images/sw/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

Katika somo la programu za utafutaji, tulijifunza kwa ufupi jinsi ya kuunganisha data yako mwenyewe katika Miundo Mikubwa ya Lugha (LLMs). Katika somo hili, tutachunguza kwa kina zaidi dhana za kuweka data yako kama msingi katika programu yako ya LLM, jinsi mchakato huo unavyofanya kazi, na mbinu za kuhifadhi data, ikijumuisha embeddings na maandishi.

> **Video Inakuja Hivi Karibuni**

## Utangulizi

Katika somo hili tutashughulikia yafuatayo:

- Utangulizi wa RAG, ni nini na kwa nini inatumika katika AI (akili bandia).

- Kuelewa hifadhidata za vekta ni nini na kuunda moja kwa ajili ya programu yetu.

- Mfano wa vitendo wa jinsi ya kuunganisha RAG katika programu.

## Malengo ya Kujifunza

Baada ya kukamilisha somo hili, utaweza:

- Kueleza umuhimu wa RAG katika urejeshaji na uchakataji wa data.

- Kusanidi programu ya RAG na kuweka LLM kama msingi kwa kutumia data yako

- Kuunganisha RAG na hifadhidata za vekta kwa ufanisi katika programu za LLM.

## Hali Yetu: kuboresha LLM zetu kwa data yetu wenyewe

Kwa somo hili, tunataka kuongeza madokezo yetu wenyewe kwenye kampuni changa ya elimu, ili chatbot iweze kupata maelezo zaidi kuhusu masomo mbalimbali. Kwa kutumia madokezo tuliyo nayo, wanafunzi wataweza kusoma vizuri zaidi na kuelewa mada mbalimbali, hivyo kurahisisha kufanya marudio ya mitihani yao. Ili kuunda hali yetu, tutatumia:

- `Azure OpenAI:` LLM tutakayotumia kuunda chatbot yetu

- `AI for beginners' lesson on Neural Networks`: hizi zitakuwa data tutakayotumia kuweka LLM yetu kama msingi

- `Azure AI Search` na `Azure Cosmos DB:` hifadhidata ya vekta ili kuhifadhi data yetu na kuunda faharasa ya utafutaji

Watumiaji wataweza kuunda maswali ya mazoezi na kadi za kukumbushia za marudio kutoka kwenye madokezo yao na kuyafupisha madokezo hayo kuwa muhtasari mfupi. Ili kuanza, tuangalie RAG ni nini na inavyofanya kazi:

## Uzalishaji Ulioboreshwa kwa Urejeshaji (RAG)

Chatbot inayoendeshwa na LLM huchakata maelekezo ya mtumiaji ili kutoa majibu. Imeundwa kuingiliana na watumiaji kuhusu mada mbalimbali. Hata hivyo, majibu yake yana mipaka ya muktadha uliotolewa na data iliyotumika kuifundisha awali. Kwa mfano, tarehe ya mwisho ya maarifa ya GPT-4 ni Septemba 2021, kumaanisha haina maarifa kuhusu matukio yaliyotokea baada ya kipindi hicho. Zaidi ya hayo, data inayotumiwa kufundisha LLM haijumuishi taarifa za siri kama vile madokezo binafsi au mwongozo wa bidhaa wa kampuni.

### Jinsi RAG (Uzalishaji Ulioboreshwa kwa Urejeshaji) zinavyofanya kazi

![mchoro unaoonyesha jinsi RAG zinavyofanya kazi](../../../translated_images/sw/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Tuseme unataka kusambaza chatbot inayounda maswali ya mazoezi kutoka kwenye madokezo yako; utahitaji kuiunganisha na hifadhidata ya maarifa. Hapa ndipo RAG inapokuja kusaidia. RAG hufanya kazi kama ifuatavyo:

- **Hifadhidata ya maarifa:** Kabla ya kurejeshwa, nyaraka hizi zinahitaji kuingizwa na kuchakatwa mapema, kwa kawaida kwa kugawanya nyaraka kubwa katika vipande vidogo, kuzibadilisha kuwa text embedding na kuzihifadhi katika hifadhidata.

- **Hoja ya Mtumiaji:** mtumiaji anauliza swali

- **Urejeshaji:** Mtumiaji anapouliza swali, modeli ya embedding hurejesha taarifa zinazohusika kutoka kwenye hifadhidata yetu ya maarifa ili kutoa muktadha zaidi utakaowekwa katika maelekezo.

- **Uzalishaji Ulioboreshwa:** LLM huboresha jibu lake kulingana na data iliyorejeshwa. Hii huruhusu jibu linalozalishwa kutegemea data iliyotumika kufundisha awali na pia taarifa husika kutoka kwenye muktadha ulioongezwa. Data iliyorejeshwa hutumiwa kuboresha majibu ya LLM. Kisha LLM hutoa jibu kwa swali la mtumiaji.

![Mchoro unaoonyesha usanifu wa RAG](../../../translated_images/sw/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG huunganisha mrejeshaji na jenereta: hoja hubadilishwa kuwa vekta, hulinganishwa na faharasa ya nyaraka ili kupata vipande vya maandishi vinavyohusika, na vipande hivyo hutolewa kama muktadha kwa LLM, ambayo huzalisha jibu. Mrejeshaji na jenereta wanaweza kutumia modeli tofauti; RAG haihitaji transfoma ya encoder-decoder.

Mbinu mbili za kutekeleza RAG kulingana na makala iliyopendekezwa: [Uzalishaji Ulioboreshwa kwa Urejeshaji kwa Kazi za NLP (uchakataji wa lugha asilia) zinazohitaji maarifa mengi](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst) ni:

- **_RAG-Sequence_** kutumia nyaraka zilizorejeshwa kutabiri jibu bora zaidi kwa hoja ya mtumiaji

- **RAG-Token** kutumia nyaraka kuzalisha tokeni inayofuata, kisha kuzirejesha ili kujibu hoja ya mtumiaji

### Kwa nini utumie RAG?

- **Utajiri wa taarifa:** huhakikisha majibu ya maandishi ni ya kisasa. Hivyo, huboresha utendaji katika kazi mahususi za nyanja kwa kupata maarifa kutoka kwenye hifadhidata ya ndani.

- Hupunguza utungaji wa taarifa za kubuni kwa kutumia **data inayoweza kuthibitishwa** katika hifadhidata ya maarifa ili kutoa muktadha kwa hoja za watumiaji.

- Ni **nafuu** kwa sababu gharama yake ni ndogo kuliko kurekebisha LLM kwa data maalum

## Kuunda hifadhidata ya maarifa

Programu yetu inategemea data yetu binafsi, yaani, somo la Neural Network kutoka kwenye mtaala wa AI for Beginners.

### Hifadhidata za Vekta

Tofauti na hifadhidata za kawaida, hifadhidata ya vekta ni hifadhidata maalum iliyoundwa kuhifadhi, kudhibiti na kutafuta vekta zilizowekwa katika mfumo wa embedding. Huhifadhi uwakilishi wa nambari wa nyaraka. Kugawanya data kuwa embeddings za nambari hurahisisha mfumo wetu wa AI kuelewa na kuchakata data.

Kwa kuwa LLM zina kikomo cha idadi ya tokeni za ingizo, tunagawa nyaraka katika vipande kabla ya kuziunda embeddings. Ikiwa unafanya kazi na nyaraka kubwa au maandishi marefu, unaweza kuyagawa kulingana na hoja unazotarajia. Kugawa kunaweza kufanywa kwa kiwango cha sentensi au aya. Kwa kuwa ugawaji hupata maana kutoka kwa maneno yanayozizunguka, unaweza kuongeza muktadha mwingine kwenye kipande, kwa mfano, kwa kuongeza kichwa cha waraka au kujumuisha maandishi fulani kabla au baada ya kipande. Unaweza kugawa data kama ifuatavyo:

Baadhi ya hifadhidata maarufu za vekta ni Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant na DeepLake. Unaweza kuunda modeli ya Azure Cosmos DB kwa kutumia Azure CLI kwa amri ifuatayo:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### Kutoka maandishi hadi embeddings

Kabla ya kuhifadhi data yetu, tutahitaji kuibadilisha kuwa embeddings za vekta. Ikiwa unafanya kazi na nyaraka kubwa au maandishi marefu, unaweza kuyagawa katika vipande kulingana na hoja unazotarajia. Kugawa kunaweza kufanywa kwa kiwango cha sentensi au aya. Kwa kuwa ugawaji hupata maana kutoka kwa maneno yanayozizunguka, unaweza kuongeza muktadha mwingine kwenye kipande, kwa mfano, kwa kuongeza kichwa cha waraka au kujumuisha maandishi fulani kabla au baada ya kipande. Unaweza kugawa data kama ifuatavyo:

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

Baada ya kugawa, tunaweza kuweka maandishi yetu katika mfumo wa embedding kwa kutumia modeli mbalimbali za embedding. Baadhi ya modeli unazoweza kutumia ni: word2vec, ada-002 ya OpenAI, Azure Computer Vision na nyingine nyingi. Kuchagua modeli ya kutumia kunategemea lugha unazotumia, aina ya maudhui yanayowekwa katika mfumo (maandishi/picha/sauti), ukubwa wa ingizo inayoweza kuwekwa katika mfumo na urefu wa matokeo ya embedding.

Mfano wa maandishi yaliyowekwa katika mfumo wa embedding kwa kutumia modeli ya `text-embedding-ada-002` ya OpenAI ni:
![embedding ya neno cat](../../../translated_images/sw/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Urejeshaji na Utafutaji wa Vekta

Mtumiaji anapouliza swali, mrejeshaji hulibadilisha kuwa vekta kwa kutumia kisimbaji cha hoja, kisha hutafuta vekta zinazohusika katika nyaraka kupitia faharasa yetu ya utafutaji wa nyaraka. Baada ya hapo, hubadilisha vekta ya ingizo na vekta za nyaraka kuwa maandishi na kuyapitisha kupitia LLM.

### Urejeshaji

Urejeshaji hutokea mfumo unapojaribu kupata haraka nyaraka kutoka kwenye faharasa zinazotimiza vigezo vya utafutaji. Lengo la mrejeshaji ni kupata nyaraka zitakazotumika kutoa muktadha na kuweka LLM kama msingi kwa kutumia data yako.

Kuna njia kadhaa za kutafuta katika hifadhidata yetu, kama vile:

- **Utafutaji wa maneno muhimu** - hutumika kutafuta maandishi

- **Utafutaji wa vekta** - hubadilisha nyaraka kutoka maandishi kuwa uwakilishi wa vekta kwa kutumia modeli za embedding, na kuruhusu **utafutaji wa kisemantiki** unaotumia maana ya maneno. Urejeshaji hufanywa kwa kuuliza nyaraka ambazo uwakilishi wake wa vekta uko karibu zaidi na swali la mtumiaji.

- **Mseto** - mchanganyiko wa utafutaji wa maneno muhimu na utafutaji wa vekta.

Changamoto ya urejeshaji hutokea pale ambapo hakuna jibu linalofanana na hoja katika hifadhidata. Mfumo utarudisha taarifa bora zaidi unazoweza kupata; hata hivyo, unaweza kutumia mbinu kama kuweka umbali wa juu zaidi wa uhusiano au kutumia utafutaji mseto unaochanganya utafutaji wa maneno muhimu na wa vekta. Katika somo hili tutatumia utafutaji mseto, ambao ni mchanganyiko wa utafutaji wa vekta na wa maneno muhimu. Tutahifadhi data yetu kwenye dataframe yenye safu wima za vipande na embeddings.

### Ufanano wa Vekta

Mrejeshaji atatafuta katika hifadhidata ya maarifa embeddings zilizo karibu—majirani wa karibu zaidi—kwa sababu zinawakilisha maandishi yanayofanana. Katika hali hii, mtumiaji anapotuma hoja, kwanza huwekwa katika mfumo wa embedding kisha hulinganishwa na embeddings zinazofanana. Kipimo kinachotumika zaidi kulinganisha ufanano wa vekta ni ufanano wa kosaini, unaotegemea pembe kati ya vekta mbili.

Vipimo vingine tunavyoweza kutumia kupima ufanano ni pamoja na umbali wa Euclidean, ambao ni mstari wa moja kwa moja kati ya ncha za vekta, na bidhaa ya nukta, ambayo hupima jumla ya bidhaa za vipengele vinavyolingana katika vekta mbili.

### Faharasa ya utafutaji

Tunapofanya urejeshaji, tutahitaji kuunda faharasa ya utafutaji ya hifadhidata yetu ya maarifa kabla ya kufanya utafutaji. Faharasa itahifadhi embeddings zetu na inaweza kurejesha haraka vipande vinavyofanana zaidi hata katika hifadhidata kubwa. Tunaweza kuunda faharasa yetu ndani ya kompyuta kwa kutumia:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Kupanga upya

Baada ya kuuliza hifadhidata, huenda ukahitaji kupanga matokeo kuanzia yale yanayohusika zaidi. LLM ya kupanga upya hutumia Machine Learning kuboresha uhusiano wa matokeo ya utafutaji kwa kuyapanga kuanzia yanayohusika zaidi. Kwa kutumia Azure AI Search, upangaji upya hufanywa kiotomatiki kwa kutumia kipangaji upya cha kisemantiki. Mfano wa jinsi upangaji upya unavyofanya kazi kwa kutumia majirani wa karibu zaidi:

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

### Zoezi la hiari: kataa maswali yasiyo na vifungu vinavyounga mkono majibu

Faharasa iliyo hapo juu hutumia umbali chaguomsingi wa Euclidean: **umbali mdogo zaidi ni bora**. `kneighbors` bado hurejesha vifungu vilivyo karibu zaidi hata kama hakuna kinachojibu swali. Jaribu kuweka umbali wa juu zaidi kabla ya kutumia vifungu hivyo:

1. Tengeneza seti ya kalibresheni iliyo na lebo, yenye maswali kadhaa yanayojibiwa kwa kutumia data ya somo, kama vile "Perceptron hufanya uainishaji wa aina gani?" na "Ni mifumo gani ya neural network inayojadiliwa?", pamoja na maswali kadhaa yasiyoungwa mkono kimakusudi, kama vile "Mji mkuu wa Japani ni upi?" na "Ninawezaje kuoka mkate wa chachu ya asili?" Kagua vifungu vya chanzo ili kuthibitisha lebo.
2. Weka kila swali katika mfumo wa embedding kwa kutumia `create_embeddings`, uliza `nbrs.kneighbors([query_vector])`, na urekodi umbali wa karibu zaidi (`distances[0][0]`) pamoja na lebo yake. Linganisha umbali na uchague umbali wa juu zaidi kutoka kwenye mifano hii yenye lebo; huenda kukawa na mwingiliano, kwa hiyo zingatia maswali yanayoungwa mkono yaliyokataliwa na maswali yasiyoungwa mkono yaliyokubaliwa.
3. Jaribu umbali wa juu zaidi uliochagua kwa maswali tofauti yanayoungwa mkono na yasiyoungwa mkono ambayo hayakutumika katika kalibresheni. Kagua vifungu vilivyorejeshwa na ulinganishe maamuzi na lebo. Ikiwa matokeo si mazuri, kagua upya seti ya kalibresheni na tathmini tena kwa maswali mapya yaliyowekwa kando.
4. Ili kuendeleza chatbot iliyo hapa chini, unganisha kila umbali uliorejeshwa na faharasa yake na ujumuishe tu vipande ambavyo umbali wake ni **mdogo kuliko au sawa na** umbali wako wa juu zaidi. Ikiwa hakuna kipande kinachopita, rudisha ujumbe kama vile "Hakuna ushahidi wa kutosha katika nyaraka zilizotolewa kujibu swali hili." kabla ya kuita modeli. Vinginevyo, tumia vipande vilivyopita pekee kama muktadha.

Umbali ni kipimo cha makadirio, si uthibitisho kwamba kifungu kinajibu swali. Kalibisha upya umbali wa juu zaidi iwapo mkusanyiko wa nyaraka au embeddings zitabadilika; usitumie tena kizingiti kutoka kwa kipimo tofauti cha umbali au ufanano.

## Kuunganisha yote pamoja

Hatua ya mwisho ni kuongeza LLM yetu ili kupata majibu yanayotegemea data yetu. Tunaweza kutekeleza hili kama ifuatavyo:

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

- Utegemezi wa data: kutathmini kama jibu lilitokana na nyaraka zilizotolewa

- Uhusiano: kutathmini kama jibu linalingana na linahusiana na swali lililoulizwa

- Ufasaha - kama jibu lina mantiki kisarufi

## Matumizi ya RAG (Uzalishaji Ulioboreshwa kwa Urejeshaji) na hifadhidata za vekta

Kuna matumizi mengi tofauti ambapo RAG inaweza kuboresha programu yako, kama vile:

- Maswali na Majibu: kuweka data ya kampuni yako kama msingi wa gumzo ambalo wafanyakazi wanaweza kutumia kuuliza maswali.

- Mifumo ya Mapendekezo: ambapo unaweza kuunda mfumo unaolinganishwa na thamani zinazofanana zaidi, k.m. filamu, mikahawa na vingine vingi.

- Huduma za Chatbot: unaweza kuhifadhi historia ya gumzo na kubinafsisha mazungumzo kulingana na data ya mtumiaji.

- Utafutaji wa picha kwa kutumia embeddings za vekta, muhimu kwa utambuzi wa picha na ugunduzi wa hitilafu.

## Muhtasari

Somo hili lilishughulikia misingi ya RAG, kuanzia kuongeza data kwenye programu yako hadi kuchakata hoja na kuzalisha jibu. Mifumo kama Semantic Kernel na LangChain inaweza kusaidia kupanga mabomba ya urejeshaji. Ikiwa programu yako inahitaji wakala wa kuchagua wakati wa kurejesha taarifa au kuita zana nyingine, endelea na [Somo la 17: Kujenga mawakala wa AI](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), linalotumia Microsoft Agent Framework na Microsoft Foundry.

## Kazi ya Ziada

Ili kuendelea kujifunza kuhusu Uzalishaji Ulioboreshwa kwa Urejeshaji (RAG), unaweza kujenga:

- Jenga kiolesura cha mbele cha programu kwa kutumia mfumo unaoupenda

- Tumia mfumo, ama LangChain au Semantic Kernel, kisha uunde upya programu yako.

Hongera kwa kukamilisha somo 👏.

## Kujifunza hakuishii hapa, endelea na Safari

Baada ya kukamilisha somo hili, angalia [mkusanyiko wetu wa Kujifunza AI Zalishi](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ili kuendelea kuimarisha maarifa yako ya AI Zalishi!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->