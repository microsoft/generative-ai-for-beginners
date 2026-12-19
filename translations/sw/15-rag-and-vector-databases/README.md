# Uzalishaji Ulioboreshwa kwa Urejeshaji (RAG) na Hifadhidata za Vekta

[![Uzalishaji Ulioboreshwa kwa Urejeshaji (RAG) na Hifadhidata za Vekta](../../../translated_images/sw/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

Katika somo la programu za utafutaji, tulijifunza kwa kifupi jinsi ya kuunganisha data yako mwenyewe katika Miundo Mikubwa ya Lugha (LLM). Katika somo hili, tutachunguza kwa kina zaidi dhana za kuweka data yako katika muktadha wa programu yako ya LLM, jinsi mchakato huo unavyofanya kazi na mbinu za kuhifadhi data, ikijumuisha vekta za embedding na maandishi.

> **Video Itapatikana Hivi Karibuni**

## Utangulizi

Katika somo hili tutashughulikia yafuatayo:

- Utangulizi wa RAG, ni nini na kwa nini hutumika katika AI (akili bandia).

- Kuelewa hifadhidata za vekta ni nini na kuunda moja kwa ajili ya programu yetu.

- Mfano wa vitendo wa jinsi ya kuunganisha RAG katika programu.

## Malengo ya Kujifunza

Baada ya kukamilisha somo hili, utaweza:

- Kueleza umuhimu wa RAG katika urejeshaji na uchakataji wa data.

- Kusanidi programu ya RAG na kuweka LLM katika muktadha wa data yako

- Kuunganisha RAG na hifadhidata za vekta kwa ufanisi katika programu za LLM.

## Hali Yetu: kuboresha LLM zetu kwa kutumia data yetu wenyewe

Katika somo hili, tunataka kuongeza madokezo yetu wenyewe kwenye kampuni changa ya elimu, ili chatbot iweze kupata maelezo zaidi kuhusu masomo mbalimbali. Kwa kutumia madokezo tuliyo nayo, wanafunzi wataweza kusoma vizuri zaidi na kuelewa mada mbalimbali, hivyo kurahisisha marudio ya mitihani yao. Ili kuunda hali yetu, tutatumia:

- `Azure OpenAI:` LLM tutakayotumia kuunda chatbot yetu

- `AI for beginners' lesson on Neural Networks`: hii ndiyo data tutakayotumia kuweka LLM yetu katika muktadha

- `Azure AI Search` na `Azure Cosmos DB:` hifadhidata ya vekta ya kuhifadhi data yetu na kuunda faharasa ya utafutaji

Watumiaji wataweza kuunda maswali ya mazoezi na kadi za kukariri za marudio kutokana na madokezo yao, na kuyafupisha madokezo hayo kuwa muhtasari mfupi. Ili kuanza, hebu tuangalie RAG ni nini na inavyofanya kazi:

## Uzalishaji Ulioboreshwa kwa Urejeshaji (RAG)

Chatbot inayotumia LLM huchakata vidokezo vya mtumiaji ili kutoa majibu. Imeundwa kuwa shirikishi na huwasiliana na watumiaji kuhusu mada nyingi tofauti. Hata hivyo, majibu yake yana mipaka ya muktadha uliotolewa na data iliyotumika kuifundisha awali. Kwa mfano, tarehe ya mwisho ya maarifa ya GPT-4 ni Septemba 2021, kumaanisha haina maarifa kuhusu matukio yaliyotokea baada ya kipindi hicho. Zaidi ya hayo, data iliyotumika kufundisha LLM haijumuishi taarifa za siri kama vile madokezo binafsi au mwongozo wa bidhaa wa kampuni.

### Jinsi RAG (Uzalishaji Ulioboreshwa kwa Urejeshaji) zinavyofanya kazi

![mchoro unaoonyesha jinsi RAG zinavyofanya kazi](../../../translated_images/sw/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Tuseme unataka kusambaza chatbot inayounda maswali ya mazoezi kutokana na madokezo yako; utahitaji muunganisho wa hifadhidata ya maarifa. Hapo ndipo RAG husaidia. RAG hufanya kazi kama ifuatavyo:

- **Hifadhidata ya maarifa:** Kabla ya urejeshaji, hati hizi zinahitaji kuingizwa na kuchakatwa mapema. Kwa kawaida, hati kubwa hugawanywa vipande vidogo, hubadilishwa kuwa vekta za embedding za maandishi na kuhifadhiwa kwenye hifadhidata.

- **Swali la Mtumiaji:** mtumiaji anauliza swali

- **Urejeshaji:** Mtumiaji anapouliza swali, modeli ya embedding hurejesha taarifa husika kutoka kwenye hifadhidata yetu ya maarifa ili kutoa muktadha zaidi utakaowekwa kwenye kidokezo.

- **Uzalishaji Ulioboreshwa:** LLM huboresha jibu lake kwa kutumia data iliyorejeshwa. Hii huwezesha jibu linalotolewa kutegemea si data ya mafunzo ya awali pekee, bali pia taarifa husika kutoka kwenye muktadha ulioongezwa. Data iliyorejeshwa hutumika kuboresha majibu ya LLM. Kisha LLM hutoa jibu la swali la mtumiaji.

![Mchoro unaoonyesha usanifu wa RAG](../../../translated_images/sw/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG huunganisha mrejeshaji na jenereta: swali hubadilishwa kuwa vekta, hulinganishwa na faharasa ya hati ili kupata vipande vya maandishi vinavyohusika, na vipande hivyo hutolewa kama muktadha kwa LLM, ambayo huzalisha jibu. Mrejeshaji na jenereta wanaweza kutumia modeli tofauti; RAG haihitaji transformer ya encoder-decoder.

Mbinu mbili za kutekeleza RAG kulingana na makala iliyopendekezwa: [Uzalishaji Ulioboreshwa kwa Urejeshaji kwa Kazi za NLP zenye Maarifa Mengi (programu za uchakataji wa lugha asilia) Kazi](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst) ni:

- **_RAG-Sequence_** kutumia hati zilizorejeshwa kutabiri jibu bora zaidi kwa swali la mtumiaji

- **RAG-Token** kutumia hati kuzalisha tokeni inayofuata, kisha kuzirejesha ili kujibu swali la mtumiaji

### Kwa nini utumie RAG? 

- **Utajiri wa taarifa:** huhakikisha kuwa majibu ya maandishi ni ya kisasa na yana taarifa za sasa. Kwa hiyo, huboresha utendaji kwenye kazi mahususi za nyanja kwa kupata taarifa kutoka kwenye hifadhidata ya ndani ya maarifa.

- Hupunguza utungaji wa taarifa zisizo za kweli kwa kutumia **data inayoweza kuthibitishwa** katika hifadhidata ya maarifa ili kutoa muktadha kwa maswali ya watumiaji.

- Ni **nafuu** kwa kuwa gharama yake ni ndogo kuliko kurekebisha LLM kwa mafunzo ya ziada

## Kuunda hifadhidata ya maarifa

Programu yetu inategemea data yetu binafsi, yaani, somo la Neural Network kutoka kwenye mtaala wa AI for Beginners.

### Hifadhidata za Vekta

Tofauti na hifadhidata za kawaida, hifadhidata ya vekta ni hifadhidata maalumu iliyoundwa kuhifadhi, kusimamia na kutafuta vekta za embedding. Huhifadhi uwakilishi wa hati kwa namba. Kugawa data katika vekta za embedding za namba hurahisisha mfumo wetu wa AI kuelewa na kuchakata data hiyo.

Kwa kuwa LLM zina kikomo cha idadi ya tokeni za ingizo, tunagawanya hati katika vipande kabla ya kutengeneza embedding zake. Mtumiaji anapouliza swali, embedding zilizo karibu zaidi na swali hutambua vipande husika vya maandishi, ambavyo hurudishwa pamoja na kidokezo. Kugawa vipande pia hupunguza idadi ya tokeni zinazotumwa kwa LLM na hivyo kunaweza kupunguza gharama.

Baadhi ya hifadhidata maarufu za vekta ni Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant na DeepLake. Unaweza kuunda modeli ya Azure Cosmos DB kwa kutumia Azure CLI kwa amri ifuatayo:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### Kutoka maandishi hadi embedding

Kabla ya kuhifadhi data yetu, tutahitaji kuibadilisha kuwa vekta za embedding kabla ya kuihifadhi kwenye hifadhidata. Ikiwa unafanya kazi na hati kubwa au maandishi marefu, unaweza kuyagawa katika vipande kulingana na maswali unayotarajia. Kugawa vipande kunaweza kufanywa katika kiwango cha sentensi au aya. Kwa kuwa ugawaji huu hupata maana kutoka kwa maneno yanayovizunguka, unaweza kuongeza muktadha mwingine kwenye kipande, kwa mfano, kwa kuongeza kichwa cha hati au kujumuisha maandishi kabla au baada ya kipande. Unaweza kugawa data kama ifuatavyo:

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

Baada ya kuigawa katika vipande, tunaweza kutengeneza embedding za maandishi yetu kwa kutumia modeli tofauti za embedding. Baadhi ya modeli unazoweza kutumia ni pamoja na: word2vec, ada-002 ya OpenAI, Azure Computer Vision na nyingine nyingi. Kuchagua modeli ya kutumia kutategemea lugha unazotumia, aina ya maudhui yaliyosimbwa (maandishi/picha/sauti), ukubwa wa ingizo inayoweza kusimba na urefu wa matokeo ya embedding.

Mfano wa maandishi yaliyotengenezewa embedding kwa kutumia `text-embedding-ada-002` modeli ya OpenAI ni:
![embedding ya neno cat](../../../translated_images/sw/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Urejeshaji na Utafutaji wa Vekta

Mtumiaji anapouliza swali, mrejeshaji hulibadilisha kuwa vekta kwa kutumia kisimbaji cha swali, kisha hutafuta vekta husika kwenye faharasa yetu ya utafutaji wa hati. Vekta hizo huwa kwenye hati na zinahusiana na ingizo. Baada ya hapo, hubadilisha vekta ya ingizo na vekta za hati kuwa maandishi na kuyapitisha kwenye LLM.

### Urejeshaji

Urejeshaji hutokea mfumo unapojaribu kupata haraka hati kwenye faharasa zinazokidhi vigezo vya utafutaji. Lengo la mrejeshaji ni kupata hati zitakazotumika kutoa muktadha na kuweka LLM katika muktadha wa data yako.

Kuna njia kadhaa za kutafuta ndani ya hifadhidata yetu, kama vile:

- **Utafutaji wa maneno muhimu** - hutumika kutafuta maandishi

- **Utafutaji wa vekta** - hubadilisha hati kutoka maandishi kuwa uwakilishi wa vekta kwa kutumia modeli za embedding, na hivyo kuruhusu **utafutaji wa kisemantiki** unaotumia maana ya maneno. Urejeshaji hufanywa kwa kuuliza hati ambazo uwakilishi wake wa vekta uko karibu zaidi na swali la mtumiaji.

- **Mseto** - mchanganyiko wa utafutaji wa maneno muhimu na utafutaji wa vekta.

Changamoto ya urejeshaji hutokea pale ambapo hakuna jibu linalofanana na swali kwenye hifadhidata. Mfumo hurejesha taarifa bora zaidi unazoweza kupata; hata hivyo, unaweza kutumia mbinu kama vile kuweka umbali wa juu zaidi wa umuhimu au kutumia utafutaji mseto unaounganisha utafutaji wa maneno muhimu na wa vekta. Katika somo hili tutatumia utafutaji mseto, mchanganyiko wa utafutaji wa vekta na wa maneno muhimu. Tutahifadhi data yetu kwenye dataframe yenye safu wima za vipande na embedding zake.

### Ufanano wa Vekta

Mrejeshaji atatafuta kwenye hifadhidata ya maarifa embedding zilizo karibu—majirani wa karibu zaidi—kwa kuwa zinawakilisha maandishi yanayofanana. Katika hali hii, mtumiaji anapotuma swali, kwanza linabadilishwa kuwa embedding na kisha kulinganishwa na embedding zinazofanana. Kipimo kinachotumika zaidi kulinganisha ufanano wa vekta ni ufanano wa cosine, unaotegemea pembe kati ya vekta mbili.

Vipimo vingine tunavyoweza kutumia kupima ufanano ni pamoja na umbali wa Euclidean, ambao ni mstari ulionyooka kati ya ncha za vekta, na zao la nukta, ambalo hupima jumla ya bidhaa za vipengele vinavyolingana katika vekta mbili.

### Faharasa ya utafutaji

Tunapofanya urejeshaji, tunahitaji kuunda faharasa ya utafutaji ya hifadhidata yetu ya maarifa kabla ya kutafuta. Faharasa huhifadhi embedding zetu na inaweza kurejesha haraka vipande vinavyofanana zaidi, hata katika hifadhidata kubwa. Tunaweza kuunda faharasa yetu ndani ya kompyuta kwa kutumia:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Kupanga upya

Baada ya kuuliza hifadhidata, huenda ukahitaji kupanga matokeo kuanzia yale yanayohusika zaidi. LLM ya kupanga upya hutumia Machine Learning kuboresha umuhimu wa matokeo ya utafutaji kwa kuyapanga kuanzia yale yanayohusika zaidi. Kwa kutumia Azure AI Search, upangaji upya hufanywa kiotomatiki kupitia kipangaji upya cha kisemantiki. Huu hapa mfano wa jinsi upangaji upya unavyofanya kazi kwa kutumia majirani wa karibu zaidi:

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

### Zoezi la hiari: kataa maswali yasiyo na vifungu vinavyoyaunga mkono

Faharasa iliyo hapo juu hutumia umbali chaguomsingi wa Euclidean: **umbali mdogo ni bora zaidi**. `kneighbors` bado hurejesha vifungu vilivyo karibu zaidi hata kama hakuna kinachojibu swali. Jaribu kuweka umbali wa juu zaidi kabla ya kutumia vifungu hivyo:

1. Tengeneza seti ya kalibresheni yenye lebo, ikiwa na maswali kadhaa yanayojibiwa na data ya somo hili, kama vile "Perceptron hufanya uainishaji wa aina gani?" na "Ni mifumo ipi ya neural network inayojadiliwa?", pamoja na maswali kadhaa yasiyoungwa mkono kimakusudi, kama vile "Mji mkuu wa Japan ni upi?" na "Ninawezaje kuoka mkate wa unga chachu?" Kagua vifungu vya chanzo ili kuthibitisha lebo hizo.
2. Tengeneza embedding ya kila swali kwa kutumia `create_embeddings`, uliza `nbrs.kneighbors([query_vector])`, na rekodi umbali wa karibu zaidi (`distances[0][0]`) pamoja na lebo yake. Linganisha umbali na uchague kiwango cha juu zaidi kutoka kwenye mifano hii yenye lebo; huenda kukawa na mwingiliano, kwa hiyo zingatia maswali yanayoungwa mkono yaliyokataliwa na maswali yasiyoungwa mkono yaliyokubaliwa.
3. Jaribu kiwango cha juu ulichochagua kwenye maswali tofauti yanayoungwa mkono na yasiyoungwa mkono ambayo hayakutumika kwenye kalibresheni. Kagua vifungu vilivyorejeshwa na ulinganishe maamuzi na lebo. Ikiwa matokeo si mazuri, pitia upya seti ya kalibresheni na tathmini tena kwa kutumia maswali mapya ambayo hayakutumika awali.
4. Kama nyongeza kwenye chatbot iliyo hapa chini, unganisha kila umbali uliorejeshwa na faharasa yake na ujumuishe vipande ambavyo umbali wake ni **chini ya au sawa na** kiwango chako cha juu. Ikiwa hakuna kipande kinachokidhi sharti, rudisha ujumbe kama vile "Hakuna ushahidi wa kutosha katika hati zilizotolewa ili kujibu swali hili." kabla ya kuita modeli. Vinginevyo, tumia vipande vinavyokidhi sharti pekee kama muktadha.

Umbali ni kipimo cha kukadiria, si uthibitisho kwamba kifungu kinajibu swali. Rekebisha kiwango cha juu ikiwa mkusanyiko wa data au embedding zitabadilika; usitumie tena kiwango kilichowekwa kwa kipimo tofauti cha umbali au ufanano.

## Kuunganisha yote pamoja

Hatua ya mwisho ni kuongeza LLM yetu ili tuweze kupata majibu yaliyowekwa katika muktadha wa data yetu. Tunaweza kutekeleza hili kama ifuatavyo:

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
        model="gpt-6-luna",
        max_output_tokens=800,
        reasoning={"effort": "none"},
        input=messages,
        store=False,
    )

    return response.output_text

chatbot(user_input)
```

## Kutathmini programu yetu

### Vipimo vya Tathmini

- Ubora wa majibu yaliyotolewa: kuhakikisha yanasikika ya kawaida, fasaha na kama ya binadamu

- Uegemezwaji kwenye data: kutathmini kama jibu limetokana na hati zilizotolewa

- Uhusiano: kutathmini kama jibu linalingana na linahusiana na swali lililoulizwa

- Ufasaha - kama jibu lina maana kisarufi

## Matumizi ya RAG (Uzalishaji Ulioboreshwa kwa Urejeshaji) na hifadhidata za vekta

Kuna matumizi mengi tofauti ambayo RAG inaweza kuboresha programu yako, kama vile:

- Maswali na Majibu: kuweka data ya kampuni yako katika muktadha wa gumzo ambalo wafanyakazi wanaweza kutumia kuuliza maswali.

- Mifumo ya Mapendekezo: ambapo unaweza kuunda mfumo unaolinganishia thamani zinazofanana zaidi, kwa mfano, filamu, migahawa na mengine mengi.

- Huduma za Chatbot: unaweza kuhifadhi historia ya gumzo na kubinafsisha mazungumzo kulingana na data ya mtumiaji.

- Utafutaji wa picha kwa kutumia vekta za embedding, unaofaa kwa utambuzi wa picha na ugunduzi wa hitilafu.

## Muhtasari

Somo hili limeeleza misingi ya RAG, kuanzia kuongeza data kwenye programu yako hadi kuchakata swali na kutoa jibu. Mifumo kama Semantic Kernel na LangChain inaweza kusaidia kupanga mabomba ya urejeshaji. Ikiwa programu yako inahitaji wakala wa kuchagua wakati wa kurejesha taarifa au kuita zana nyingine, endelea na [Somo la 17: Kuunda mawakala wa AI](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), linalotumia Microsoft Agent Framework na Microsoft Foundry.

## Kazi ya Ziada

Ili kuendelea kujifunza kuhusu Uzalishaji Ulioboreshwa kwa Urejeshaji (RAG) unaweza kuunda:

- Jenga kiolesura cha mbele cha programu kwa kutumia mfumo unaoupenda

- Tumia mfumo, ama LangChain au Semantic Kernel, na uunde upya programu yako.

Hongera kwa kukamilisha somo hili 👏.

## Kujifunza hakuishii hapa, endelea na Safari

Baada ya kukamilisha somo hili, angalia [mkusanyiko wa mafunzo ya AI Zalishi](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ili kuendelea kukuza maarifa yako ya AI Zalishi!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->