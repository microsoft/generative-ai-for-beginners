# Retrieval Augmented Generation (RAG) at mga Vector Database

[![Retrieval Augmented Generation (RAG) at mga Vector Database](../../../translated_images/tl/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

Sa aralin tungkol sa mga search application, sandali nating natutunan kung paano isama ang sarili mong data sa Large Language Models (LLM). Sa araling ito, higit pa nating tatalakayin ang mga konsepto ng pag-ground ng iyong data sa iyong LLM application, ang mga mekanika ng prosesong ito, at ang mga paraan ng pag-iimbak ng data, kabilang ang mga embedding at text.

> **Malapit nang Ipalabas ang Video**

## Panimula

Tatalakayin natin sa araling ito ang mga sumusunod:

- Isang panimula sa RAG, kung ano ito at kung bakit ito ginagamit sa AI (artificial intelligence).

- Pag-unawa sa mga vector database at paggawa ng isa para sa ating application.

- Isang praktikal na halimbawa kung paano isama ang RAG sa isang application.

## Mga Layunin sa Pagkatuto

Pagkatapos makumpleto ang araling ito, magagawa mong:

- Ipaliwanag ang kahalagahan ng RAG sa pagkuha at pagproseso ng data.

- Mag-set up ng RAG application at i-ground ang isang LLM gamit ang iyong data

- Mabisang isama ang RAG at mga vector database sa mga LLM application.

## Ang Ating Sitwasyon: pagpapahusay sa ating mga LLM gamit ang sarili nating data

Para sa araling ito, gusto nating idagdag ang sarili nating mga tala sa pang-edukasyong startup upang makakuha ng higit pang impormasyon ang chatbot tungkol sa iba't ibang asignatura. Gamit ang mga tala natin, mas mahusay na makakapag-aral ang mga mag-aaral at mauunawaan ang iba't ibang paksa, kaya mas madali silang makapaghahanda para sa kanilang mga pagsusulit. Para buuin ang sitwasyon natin, gagamitin natin ang:

- `Azure OpenAI:` ang LLM na gagamitin natin para gumawa ng chatbot

- `AI for beginners' lesson on Neural Networks`: ito ang magiging data na gagamitin nating pang-ground sa ating LLM

- `Azure AI Search` at `Azure Cosmos DB:` vector database para iimbak ang ating data at gumawa ng search index

Makakagawa ang mga user ng mga practice quiz at flashcard para sa pagrerepaso mula sa kanilang mga tala, at makagagawa rin ng maiikling buod ng mga ito. Para makapagsimula, tingnan natin kung ano ang RAG at kung paano ito gumagana:

## Retrieval Augmented Generation (RAG)

Pinoproseso ng chatbot na pinapagana ng LLM ang mga prompt ng user upang bumuo ng mga sagot. Dinisenyo ito upang maging interaktibo at makipag-ugnayan sa mga user tungkol sa napakaraming paksa. Gayunpaman, limitado ang mga sagot nito sa ibinigay na konteksto at sa paunang data ng pagsasanay nito. Halimbawa, ang knowledge cutoff ng GPT-4 ay Setyembre 2021, kaya wala itong kaalaman tungkol sa mga pangyayaring naganap pagkatapos ng panahong iyon. Bukod dito, hindi kasama sa data na ginagamit sa pagsasanay ng mga LLM ang kumpidensiyal na impormasyon gaya ng mga personal na tala o manwal ng produkto ng isang kumpanya.

### Paano gumagana ang mga RAG (Retrieval Augmented Generation)

![drawing showing how RAGs work](../../../translated_images/tl/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Ipagpalagay na gusto mong mag-deploy ng chatbot na gumagawa ng mga quiz mula sa iyong mga tala; kakailanganin mo itong ikonekta sa knowledge base. Dito sumasaklolo ang RAG. Ganito gumagana ang mga RAG:

- **Knowledge base:** Bago kunin ang impormasyon, kailangang ipasok at paunang iproseso ang mga dokumentong ito—karaniwang hinahati ang malalaking dokumento sa mas maliliit na bahagi, ginagawang text embedding ang mga ito, at iniimbak sa isang database.

- **Query ng user:** nagtatanong ang user

- **Pagkuha ng impormasyon:** Kapag nagtanong ang isang user, kinukuha ng embedding model ang may-kaugnayang impormasyon mula sa ating knowledge base upang magbigay ng higit pang kontekstong isasama sa prompt.

- **Augmented Generation:** pinahuhusay ng LLM ang sagot nito batay sa nakuhang data. Dahil dito, hindi lamang sa paunang sinanay na data ibabatay ang nabuong sagot, kundi pati sa may-kaugnayang impormasyong mula sa idinagdag na konteksto. Ginagamit ang nakuhang data upang dagdagan ang mga sagot ng LLM. Pagkatapos, nagbibigay ang LLM ng sagot sa tanong ng user.

![Diagram showing RAG architecture](../../../translated_images/tl/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

Pinagsasama ng RAG ang isang retriever at isang generator: kino-convert ang query bilang vector, itinutugma ito sa index ng dokumento upang mahanap ang may-kaugnayang mga tipak ng teksto, at ibinibigay ang mga tipak na iyon bilang konteksto sa isang LLM, na bumubuo ng sagot. Maaaring gumamit ng magkaibang modelo ang retriever at generator; hindi nangangailangan ang RAG ng encoder-decoder transformer.

Ang dalawang paraan ng pagpapatupad ng RAG ayon sa iminungkahing papel na [Retrieval-Augmented Generation for Knowledge intensive NLP (natural language processing software) Tasks](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst) ay:

- **_RAG-Sequence_** gumagamit ng mga nakuhang dokumento upang hulaan ang pinakamainam na sagot sa query ng isang user

- **RAG-Token** gumagamit ng mga dokumento upang bumuo ng susunod na token, pagkatapos ay kinukuha ang mga ito upang sagutin ang query ng user

### Bakit gagamit ng mga RAG? 

- **Yamang impormasyon:** tinitiyak na napapanahon at kasalukuyan ang mga sagot na teksto. Dahil dito, pinahuhusay nito ang performance sa mga gawaing partikular sa isang domain sa pamamagitan ng pag-access sa panloob na knowledge base.

- Binabawasan ang paggawa-gawa ng impormasyon sa pamamagitan ng paggamit ng **napapatunayang data** sa knowledge base upang magbigay ng konteksto para sa mga query ng user.

- **Matipid** ito dahil mas ekonomiko ito kumpara sa fine-tuning ng isang LLM

## Paggawa ng knowledge base

Batay ang ating application sa personal nating data, ibig sabihin, sa aralin tungkol sa Neural Network mula sa kurikulum na AI for Beginners.

### Mga Vector Database

Di-gaya ng mga tradisyonal na database, ang vector database ay isang espesyalisadong database na idinisenyo upang mag-imbak, mamahala, at maghanap ng mga naka-embed na vector. Nag-iimbak ito ng mga numerikal na representasyon ng mga dokumento. Kapag hinati ang data sa mga numerikal na embedding, mas madali itong maunawaan at maproseso ng ating AI system.

Dahil may limitasyon ang mga LLM sa dami ng input token, hinahati natin ang mga dokumento sa mga tipak bago i-embed ang mga ito. Kapag nagtanong ang isang user, tinutukoy ng mga embedding na pinakakapareho sa query ang mga may-kaugnayang tipak ng teksto, na ibinabalik kasama ng prompt. Binabawasan din ng paghahati sa mga tipak ang bilang ng mga token na ipinapasa sa LLM, kaya maaari nitong mapababa ang mga gastos.

Kabilang sa ilang sikat na vector database ang Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant at DeepLake. Maaari kang gumawa ng modelo ng Azure Cosmos DB gamit ang Azure CLI sa pamamagitan ng sumusunod na command:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### Mula sa teksto tungo sa mga embedding

Bago natin iimbak ang data, kakailanganin muna natin itong i-convert sa mga vector embedding. Kung malalaki ang mga dokumentong ginagamit mo o mahahaba ang mga teksto, maaari mong hatiin ang mga ito batay sa mga query na inaasahan mo. Maaaring hatiin ang mga ito sa antas ng pangungusap o talata. Dahil kinukuha ng paghahati ang kahulugan mula sa mga salitang nakapaligid sa mga ito, maaari kang magdagdag ng iba pang konteksto sa isang tipak, halimbawa, sa pamamagitan ng pagdaragdag ng pamagat ng dokumento o pagsasama ng ilang teksto bago o pagkatapos ng tipak. Maaari mong hatiin ang data gaya ng sumusunod:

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

Pagkahati sa mga tipak, maaari na nating i-embed ang teksto gamit ang iba't ibang embedding model. Kabilang sa ilang modelong magagamit mo ang: word2vec, ada-002 ng OpenAI, Azure Computer Vision at marami pang iba. Nakadepende ang pagpili ng modelong gagamitin sa mga wikang ginagamit mo, sa uri ng content na ie-encode (teksto/larawan/audio), sa laki ng input na kaya nitong i-encode, at sa haba ng output ng embedding.

Narito ang isang halimbawa ng naka-embed na teksto gamit ang modelong `text-embedding-ada-002` ng OpenAI:
![an embedding of the word cat](../../../translated_images/tl/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Pagkuha ng Impormasyon at Vector Search

Kapag nagtanong ang isang user, ginagawa itong vector ng retriever gamit ang query encoder, at pagkatapos ay hinahanap nito sa search index ng ating mga dokumento ang mga may-kaugnayang vector sa dokumentong may kaugnayan sa input. Kapag tapos na ito, kino-convert nito sa teksto ang input vector at mga vector ng dokumento, at ipinapasa ang mga ito sa LLM.

### Pagkuha ng Impormasyon

Nagaganap ang pagkuha ng impormasyon kapag sinusubukan ng system na mabilis na hanapin sa index ang mga dokumentong tumutugon sa pamantayan ng paghahanap. Layunin ng retriever na kumuha ng mga dokumentong gagamitin upang magbigay ng konteksto at i-ground ang LLM gamit ang iyong data.

May ilang paraan upang magsagawa ng paghahanap sa ating database, gaya ng:

- **Paghahanap ayon sa keyword** - ginagamit para sa mga paghahanap ng teksto

- **Vector search** - kino-convert ang mga dokumento mula sa teksto tungo sa mga representasyong vector gamit ang mga embedding model, na nagbibigay-daan sa **semantic search** gamit ang kahulugan ng mga salita. Isinasagawa ang pagkuha ng impormasyon sa pamamagitan ng pag-query sa mga dokumentong may mga representasyong vector na pinakamalapit sa tanong ng user.

- **Hybrid** - kumbinasyon ng paghahanap ayon sa keyword at vector search.

Nagiging hamon ang pagkuha ng impormasyon kapag walang katulad na sagot sa query sa database. Ibabalik ng system ang pinakamainam na impormasyong makukuha nito; gayunpaman, maaari kang gumamit ng mga taktika gaya ng pagtatakda ng pinakamalaking distansya para sa pagiging may-kaugnayan o paggamit ng hybrid search na pinagsasama ang paghahanap ayon sa keyword at vector search. Sa araling ito, gagamit tayo ng hybrid search, isang kumbinasyon ng vector search at paghahanap ayon sa keyword. Iimbak natin ang ating data sa isang dataframe na may mga column na naglalaman ng mga tipak at mga embedding ng mga ito.

### Pagkakatulad ng mga Vector

Hahanapin ng retriever sa knowledge database ang magkakalapit na embedding—ang mga pinakamalapit na kapitbahay—dahil kumakatawan ang mga ito sa magkatulad na teksto. Sa sitwasyong ito, kapag nagsumite ng query ang isang user, i-e-embed muna ito at pagkatapos ay itutugma sa mga katulad na embedding. Ang pinakakaraniwang panukat sa paghahambing ng pagkakatulad ng mga vector ay cosine similarity, na nakabatay sa anggulo sa pagitan ng dalawang vector.

Kabilang sa iba pang panukat na magagamit natin sa pagsukat ng pagkakatulad ang Euclidean distance, na siyang tuwid na linyang nasa pagitan ng mga dulo ng vector, at dot product, na sumusukat sa kabuuan ng mga produkto ng magkakatugmang elemento sa dalawang vector.

### Search index

Kapag kumukuha ng impormasyon, kailangan nating gumawa ng search index para sa ating knowledge base bago magsagawa ng paghahanap. Iniimbak ng isang index ang ating mga embedding at mabilis nitong makukuha ang mga pinakakaparehong tipak kahit sa isang malaking database. Maaari nating gawin ang index nang lokal gamit ang:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Muling pagraranggo

Kapag nag-query ka na sa database, maaaring kailanganin mong ayusin ang mga resulta mula sa pinaka-may-kaugnayan. Gumagamit ang reranking LLM ng Machine Learning upang pahusayin ang pagiging may-kaugnayan ng mga resulta ng paghahanap sa pamamagitan ng pag-aayos sa mga ito mula sa pinakanauugnay. Gamit ang Azure AI Search, awtomatikong isinasagawa ang muling pagraranggo sa pamamagitan ng semantic reranker. Narito ang isang halimbawa kung paano gumagana ang muling pagraranggo gamit ang mga pinakamalapit na kapitbahay:

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

## Pagsasama-sama ng Lahat

Ang huling hakbang ay idagdag ang ating LLM upang makakuha tayo ng mga sagot na naka-ground sa ating data. Maaari natin itong ipatupad gaya ng sumusunod:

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

## Pagsusuri sa Ating Application

### Mga Sukatan sa Pagsusuri

- Kalidad ng mga ibinigay na sagot, tinitiyak na natural, matatas, at parang tao ang dating ng mga ito

- Pagkakaangkla ng data: pagsusuri kung nagmula sa mga ibinigay na dokumento ang sagot

- Kaugnayan: pagsusuri kung tumutugma at may kaugnayan ang sagot sa itinanong

- Katusayan - kung wasto sa gramatika ang sagot

## Mga Gamit ng RAG (Retrieval Augmented Generation) at mga vector database

Maraming iba't ibang sitwasyon kung saan mapapahusay ng RAG ang iyong app, gaya ng:

- Pagsagot sa mga Tanong: pag-ground sa data ng iyong kumpanya sa isang chat na magagamit ng mga empleyado sa pagtatanong.

- Mga Sistema ng Rekomendasyon: kung saan makakagawa ka ng sistemang nagtutugma sa mga halagang pinakakapareho, halimbawa, mga pelikula, restawran at marami pang iba.

- Mga serbisyo ng chatbot: maaari kang mag-imbak ng kasaysayan ng chat at i-personalize ang usapan batay sa data ng user.

- Paghahanap ng larawan batay sa mga vector embedding, na kapaki-pakinabang sa pagkilala ng larawan at pagtukoy ng anomalya.

## Buod

Tinalakay sa araling ito ang mga batayang kaalaman tungkol sa RAG, mula sa pagdaragdag ng data sa iyong application hanggang sa pagproseso ng query at pagbuo ng sagot. Makakatulong ang mga framework gaya ng Semantic Kernel at LangChain sa pagsasaayos ng mga retrieval pipeline. Kung kailangan ng iyong application ng agent na pipili kung kailan kukuha ng impormasyon o tatawag ng iba pang tool, magpatuloy sa [Aralin 17: Pagbuo ng mga AI agent](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), na gumagamit ng Microsoft Agent Framework at Microsoft Foundry.

## Takdang-Aralin

Upang ipagpatuloy ang pag-aaral mo tungkol sa Retrieval Augmented Generation (RAG), maaari kang bumuo ng:

- Gumawa ng front-end para sa application gamit ang framework na pinili mo

- Gumamit ng framework, alinman sa LangChain o Semantic Kernel, at buuing muli ang iyong application.

Binabati ka namin sa pagkumpleto ng aralin 👏.

## Hindi dito nagtatapos ang pagkatuto, ipagpatuloy ang paglalakbay

Pagkatapos makumpleto ang araling ito, tingnan ang aming [koleksiyon ng Pagkatuto sa Generative AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) upang patuloy na mapalawak ang iyong kaalaman sa Generative AI!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->