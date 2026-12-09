# Retrieval Augmented Generation (RAG) at mga Vector Database

[![Retrieval Augmented Generation (RAG) at mga Vector Database](../../../translated_images/tl/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

Sa aralin tungkol sa mga search application, maikli nating natutuhan kung paano isama ang sarili mong data sa Large Language Models (LLMs). Sa araling ito, tatalakayin pa natin nang mas malalim ang mga konsepto ng pag-ground ng iyong data sa LLM application, ang mekanismo ng proseso, at ang mga paraan ng pag-iimbak ng data, kabilang ang mga embedding at text.

> **Malapit Nang Magkaroon ng Video**

## Panimula

Tatalakayin natin ang mga sumusunod sa araling ito:

- Panimula sa RAG, kung ano ito at kung bakit ito ginagamit sa AI (artificial intelligence).

- Pag-unawa sa mga vector database at paggawa ng isa para sa ating application.

- Isang praktikal na halimbawa kung paano isama ang RAG sa isang application.

## Mga Layunin sa Pagkatuto

Pagkatapos makumpleto ang araling ito, magagawa mong:

- Ipaliwanag ang kahalagahan ng RAG sa pagkuha at pagproseso ng data.

- Mag-set up ng RAG application at i-ground ang isang LLM gamit ang iyong data

- Mabisang isama ang RAG at mga vector database sa mga LLM application.

## Ang Ating Sitwasyon: pagpapahusay sa ating mga LLM gamit ang sarili nating data

Para sa araling ito, gusto nating idagdag ang sarili nating mga tala sa pang-edukasyong startup, para makakuha ang chatbot ng karagdagang impormasyon tungkol sa iba’t ibang asignatura. Gamit ang mga tala natin, mas makakapag-aral nang mabuti ang mga mag-aaral at mas mauunawaan nila ang iba’t ibang paksa, kaya mas madali silang makapaghahanda para sa kanilang mga pagsusulit. Para buuin ang sitwasyon natin, gagamitin natin ang:

- `Azure OpenAI:` ang LLM na gagamitin natin para gumawa ng chatbot

- `AI for beginners' lesson on Neural Networks`: ito ang data na gagamitin natin para i-ground ang ating LLM

- `Azure AI Search` at `Azure Cosmos DB:` vector database para mag-imbak ng data natin at gumawa ng search index

Magagawa ng mga user na gumawa ng mga practice quiz at revision flashcard mula sa kanilang mga tala, at ibuod ang mga talang iyon sa maiikling pangkalahatang-ideya. Para makapagsimula, alamin muna natin kung ano ang RAG at kung paano ito gumagana:

## Retrieval Augmented Generation (RAG)

Pinoproseso ng chatbot na pinapagana ng LLM ang mga prompt ng user upang makabuo ng mga tugon. Dinisenyo ito para maging interaktibo at makipag-ugnayan sa mga user tungkol sa malawak na hanay ng mga paksa. Gayunman, limitado ang mga tugon nito sa kontekstong ibinigay at sa datos na ginamit sa paunang pagsasanay nito. Halimbawa, Setyembre 2021 ang cutoff ng kaalaman ng GPT-4, ibig sabihin, wala itong alam tungkol sa mga pangyayaring naganap pagkatapos ng panahong iyon. Dagdag pa rito, hindi kasama sa data na ginagamit sa pagsasanay ng mga LLM ang kumpidensiyal na impormasyon gaya ng mga personal na tala o manwal ng produkto ng isang kumpanya.

### Paano gumagana ang mga RAG (Retrieval Augmented Generation)

![drawing na nagpapakita kung paano gumagana ang mga RAG](../../../translated_images/tl/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Ipagpalagay na gusto mong mag-deploy ng chatbot na gumagawa ng mga quiz mula sa iyong mga tala; kakailanganin nito ng koneksyon sa knowledge base. Dito sumasaklolo ang RAG. Ganito gumagana ang mga RAG:

- **Knowledge base:** Bago makuha ang mga dokumentong ito, kailangang ipasok at paunang iproseso ang mga ito. Karaniwang hinahati ang malalaking dokumento sa mas maliliit na bahagi, kino-convert ang mga ito sa text embedding, at iniimbak sa isang database.

- **Query ng User:** nagtatanong ang user

- **Pagkuha:** Kapag nagtanong ang user, kinukuha ng embedding model ang may-kaugnayang impormasyon mula sa ating knowledge base upang magbigay ng karagdagang kontekstong isasama sa prompt.

- **Pinalawak na Pagbuo:** pinahuhusay ng LLM ang tugon nito batay sa nakuhang data. Dahil dito, hindi lamang sa paunang sinanay na data nakabatay ang nabuong tugon kundi pati sa may-kaugnayang impormasyong mula sa idinagdag na konteksto. Ginagamit ang nakuhang data upang palawakin ang mga tugon ng LLM. Pagkatapos, nagbibigay ang LLM ng sagot sa tanong ng user.

![Diagram na nagpapakita ng arkitektura ng RAG](../../../translated_images/tl/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

Pinagsasama ng RAG ang isang retriever at isang generator: kino-convert ang query sa isang vector at itinutugma ito sa index ng dokumento upang mahanap ang mga may-kaugnayang bahagi ng teksto. Pagkatapos, ibinibigay ang mga bahaging iyon bilang konteksto sa isang LLM, na siyang bumubuo ng tugon. Maaaring gumamit ng magkaibang modelo ang retriever at generator; hindi nangangailangan ang RAG ng encoder-decoder transformer.

May dalawang paraan sa pagpapatupad ng RAG ayon sa iminungkahing papel na [Retrieval-Augmented Generation for Knowledge Intensive NLP (natural language processing software) Tasks](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst):

- **_RAG-Sequence_** paggamit ng mga nakuhang dokumento para mahulaan ang pinakamainam na sagot sa query ng user

- **RAG-Token** paggamit ng mga dokumento para bumuo ng susunod na token, at pagkatapos ay kunin ang mga ito upang sagutin ang query ng user

### Bakit gagamit ng mga RAG? 

- **Yaman ng impormasyon:** tinitiyak na napapanahon ang mga tugon sa text. Dahil dito, napapahusay nito ang performance sa mga gawaing partikular sa isang domain sa pamamagitan ng pag-access sa panloob na knowledge base.

- Binabawasan nito ang pag-imbento ng impormasyon sa pamamagitan ng paggamit ng **beripikableng data** sa knowledge base para magbigay ng konteksto sa mga query ng user.

- **Matipid** ito dahil mas mababa ang gastos nito kumpara sa fine-tuning ng isang LLM

## Paggawa ng knowledge base

Nakabatay ang ating application sa personal nating data, ibig sabihin, sa aralin tungkol sa Neural Network mula sa kurikulum ng AI for Beginners.

### Mga Vector Database

Di-gaya ng mga tradisyonal na database, isang espesyalisadong database ang vector database na idinisenyo para mag-imbak, mamahala, at maghanap ng mga naka-embed na vector. Nag-iimbak ito ng mga numerikal na representasyon ng mga dokumento. Kapag hinati ang data sa mga numerikal na embedding, mas madaling maunawaan at maproseso ng ating AI system ang data.

Dahil may limitasyon ang bilang ng mga input token na kayang tanggapin ng mga LLM, hinahati natin ang mga dokumento sa mga bahagi bago i-embed ang mga ito. Kung nagtatrabaho ka gamit ang malalaking dokumento o mahahabang teksto, maaari mong hatiin ang mga ito batay sa mga query na inaasahan mo. Maaaring gawin ang paghahati sa antas ng pangungusap o talata. Dahil kumukuha ng kahulugan ang paghahati mula sa mga salitang nakapaligid sa mga ito, maaari kang magdagdag ng karagdagang konteksto sa isang bahagi, halimbawa, sa pamamagitan ng pagdaragdag ng pamagat ng dokumento o pagsasama ng ilang teksto bago o pagkatapos ng bahagi. Maaari mong hatiin ang data gaya ng sumusunod:

Kabilang sa ilang sikat na vector database ang Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant at DeepLake. Maaari kang gumawa ng Azure Cosmos DB model gamit ang Azure CLI sa pamamagitan ng sumusunod na command:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### Mula text tungo sa mga embedding

Bago natin iimbak ang data, kakailanganin muna natin itong i-convert sa mga vector embedding bago ito ilagay sa database. Kung nagtatrabaho ka gamit ang malalaking dokumento o mahahabang teksto, maaari mong hatiin ang mga ito batay sa mga query na inaasahan mo. Maaaring gawin ang paghahati sa antas ng pangungusap o talata. Dahil kumukuha ng kahulugan ang paghahati mula sa mga salitang nakapaligid sa mga ito, maaari kang magdagdag ng karagdagang konteksto sa isang bahagi, halimbawa, sa pamamagitan ng pagdaragdag ng pamagat ng dokumento o pagsasama ng ilang teksto bago o pagkatapos ng bahagi. Maaari mong hatiin ang data gaya ng sumusunod:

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

Kapag nahati na ang teksto, maaari na natin itong i-embed gamit ang iba’t ibang embedding model. Kabilang sa ilang modelong magagamit mo ang word2vec, ada-002 ng OpenAI, Azure Computer Vision at marami pang iba. Nakadepende ang pagpili ng modelong gagamitin sa mga wikang ginagamit mo, sa uri ng naka-encode na content (text/images/audio), sa laki ng input na kaya nitong i-encode, at sa haba ng output ng embedding.

Narito ang isang halimbawa ng naka-embed na teksto gamit ang modelong `text-embedding-ada-002` ng OpenAI:
![embedding ng salitang cat](../../../translated_images/tl/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Pagkuha at Vector Search

Kapag nagtanong ang user, kino-convert ito ng retriever sa isang vector gamit ang query encoder. Pagkatapos, naghahanap ito sa index ng paghahanap ng dokumento natin ng mga may-kaugnayang vector sa dokumentong nauugnay sa input. Kapag natapos na ito, kino-convert nito sa text ang input vector at mga vector ng dokumento, at ipinapasa ang mga ito sa LLM.

### Pagkuha

Nagaganap ang pagkuha kapag sinusubukan ng system na mabilis na hanapin sa index ang mga dokumentong tumutugon sa pamantayan ng paghahanap. Layunin ng retriever na kunin ang mga dokumentong gagamitin para magbigay ng konteksto at i-ground ang LLM gamit ang iyong data.

May ilang paraan para magsagawa ng paghahanap sa ating database, gaya ng:

- **Paghahanap sa keyword** - ginagamit sa mga paghahanap sa text

- **Vector search** - kino-convert ang mga dokumento mula text tungo sa mga vector representation gamit ang mga embedding model, na nagbibigay-daan sa **semantic search** batay sa kahulugan ng mga salita. Isinasagawa ang pagkuha sa pamamagitan ng pag-query sa mga dokumentong may mga vector representation na pinakamalapit sa tanong ng user.

- **Hybrid** - kombinasyon ng paghahanap sa keyword at vector search.

Nagiging hamon ang pagkuha kapag walang katulad na tugon sa query sa database. Ibabalik ng system ang pinakamainam na impormasyong mahahanap nito; gayunman, maaari kang gumamit ng mga taktika gaya ng pagtatakda ng pinakamalayong distansyang ituturing na may-kaugnayan, o paggamit ng hybrid search na pinagsasama ang paghahanap sa keyword at vector search. Sa araling ito, gagamit tayo ng hybrid search, na pinagsasama ang vector search at paghahanap sa keyword. Iimbak natin ang data sa isang dataframe na may mga column para sa mga bahagi ng teksto at mga embedding.

### Pagkakatulad ng mga Vector

Hahanapin ng retriever sa knowledge database ang magkakalapit na embedding—ang pinakamalalapit na kapitbahay—dahil kumakatawan ang mga ito sa magkahawig na teksto. Sa sitwasyong ito, kapag nagsumite ng query ang user, ie-embed muna ito at pagkatapos ay itutugma sa mga kahawig na embedding. Ang pinakakaraniwang panukat na ginagamit sa paghahambing ng pagkakatulad ng mga vector ay cosine similarity, na nakabatay sa anggulo sa pagitan ng dalawang vector.

Kabilang sa iba pang panukat na magagamit natin para sukatin ang pagkakatulad ang Euclidean distance, na siyang tuwid na linyang nagdurugtong sa mga dulo ng mga vector, at dot product, na sumusukat sa kabuuan ng mga produkto ng magkakatugmang elemento sa dalawang vector.

### Search index

Kapag kumukuha tayo ng impormasyon, kailangan muna nating gumawa ng search index para sa ating knowledge base bago magsagawa ng paghahanap. Iniimbak ng index ang mga embedding natin at mabilis nitong nakukuha ang mga pinakakahawig na bahagi kahit nasa malaking database. Maaari nating gawin ang index nang lokal gamit ang:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Muling pagraranggo

Kapag na-query mo na ang database, maaaring kailanganin mong pagbukud-bukurin ang mga resulta ayon sa antas ng kaugnayan ng mga ito. Gumagamit ng Machine Learning ang reranking LLM para pahusayin ang kaugnayan ng mga resulta ng paghahanap sa pamamagitan ng pag-aayos sa mga ito mula sa pinakanauugnay. Kapag Azure AI Search ang ginagamit, awtomatikong isinasagawa ang reranking gamit ang semantic reranker. Narito ang isang halimbawa kung paano gumagana ang reranking gamit ang pinakamalalapit na kapitbahay:

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

### Opsyonal na ehersisyo: tanggihan ang mga tanong na walang sumusuportang sipi

Ginagamit ng index sa itaas ang default na Euclidean distance: **mas maganda ang mas maiikling distansya**. `kneighbors` ay nagbabalik pa rin ng pinakamalalapit na sipi kahit walang sumasagot sa tanong. Subukang magtakda ng pinakamataas na distansya bago gamitin ang mga siping iyon:

1. Gumawa ng naka-label na calibration set na may ilang tanong na nasasagot gamit ang data ng aralin, gaya ng "Anong uri ng klasipikasyon ang ginagawa ng perceptron?" at "Aling mga neural network framework ang tinatalakay?", at ilang sadyang hindi sinusuportahang tanong, gaya ng "Ano ang kabisera ng Japan?" at "Paano ako magluluto ng sourdough bread?" Suriin ang mga pinagmulang sipi upang kumpirmahin ang mga label.
2. I-embed ang bawat tanong gamit ang `create_embeddings`, i-query ang `nbrs.kneighbors([query_vector])`, at itala ang pinakamalapit na distansya (`distances[0][0]`) kasama ng label nito. Ihambing ang mga distansya at pumili ng pinakamataas na distansya mula sa mga naka-label na halimbawang ito; maaaring may magkakapatong na saklaw, kaya isaalang-alang ang parehong mga sinusuportahang tanong na tinanggihan at mga hindi sinusuportahang tanong na tinanggap.
3. Subukan ang napiling pinakamataas na distansya sa magkakahiwalay na sinusuportahan at hindi sinusuportahang tanong na hindi ginamit sa calibration. Siyasatin ang mga nakuhang sipi at ihambing ang mga naging desisyon sa mga label. Kung hindi maganda ang mga resulta, balikan ang calibration set at muling magsuri gamit ang mga bagong tanong na hindi pa ginamit.
4. Bilang pagpapalawak sa chatbot sa ibaba, itambal ang bawat ibinalik na distansya sa index nito at isama lamang ang mga bahagi na ang distansya ay **mas mababa sa o katumbas ng** itinakda mong pinakamataas na distansya. Kung walang bahaging pumasa, magbalik ng mensaheng gaya ng "Walang sapat na ebidensiya sa mga ibinigay na dokumento para sagutin ang tanong na ito." bago tawagin ang modelo. Kung hindi, gamitin lamang bilang konteksto ang mga bahaging pumasa.

Heuristik lamang ang distansya at hindi ito patunay na sinasagot ng isang sipi ang tanong. Muling mag-calibrate ng pinakamataas na distansya kung magbabago ang corpus o mga embedding; huwag gumamit muli ng threshold mula sa ibang distansya o panukat ng pagkakatulad.

## Pagsasama-sama ng Lahat

Ang huling hakbang ay idagdag ang ating LLM upang makakuha tayo ng mga tugong naka-ground sa data natin. Maaari natin itong ipatupad gaya ng sumusunod:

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

## Pagsusuri sa ating application

### Mga Sukatan sa Pagsusuri

- Kalidad ng mga ibinigay na tugon, tinitiyak na natural, matatas, at parang tao ang dating ng mga ito

- Pagkakaangkla sa data: pagsusuri kung nagmula sa mga ibinigay na dokumento ang tugon

- Kaugnayan: pagsusuri kung tumutugma at may kaugnayan sa itinanong ang tugon

- Kahiratan - kung wasto sa gramatika ang tugon

## Mga Gamit ng RAG (Retrieval Augmented Generation) at mga vector database

Maraming iba’t ibang paraan kung saan mapapahusay ng RAG ang iyong app, gaya ng:

- Pagsagot sa mga tanong: pag-ground ng data ng iyong kumpanya sa isang chat na magagamit ng mga empleyado para magtanong.

- Mga sistema ng rekomendasyon: kung saan makakagawa ka ng sistemang tumutugma sa mga pinakamagkahawig na bagay, gaya ng mga pelikula, restawran, at marami pang iba.

- Mga serbisyo ng chatbot: maaari kang mag-imbak ng kasaysayan ng chat at i-personalize ang usapan batay sa data ng user.

- Paghahanap ng larawan batay sa mga vector embedding, na kapaki-pakinabang sa pagkilala ng larawan at pagtukoy ng anomalya.

## Buod

Tinalakay sa araling ito ang mga batayan ng RAG, mula sa pagdaragdag ng data sa iyong application hanggang sa pagproseso ng query at pagbuo ng tugon. Makakatulong ang mga framework gaya ng Semantic Kernel at LangChain sa pagsasaayos ng mga retrieval pipeline. Kung kailangan ng iyong application ng agent na magpapasya kung kailan kukuha ng impormasyon o tatawag ng iba pang tool, magpatuloy sa [Aralin 17: Pagbuo ng mga AI agent](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), na gumagamit ng Microsoft Agent Framework at Microsoft Foundry.

## Takdang-Aralin

Para ipagpatuloy ang pag-aaral mo tungkol sa Retrieval Augmented Generation (RAG), maaari kang bumuo ng:

- Front-end para sa application gamit ang framework na pipiliin mo

- Gamitin ang LangChain o Semantic Kernel bilang framework at buuin muli ang iyong application.

Binabati kita sa pagkumpleto ng aralin 👏.

## Hindi Dito Nagtatapos ang Pagkatuto, Ipagpatuloy ang Paglalakbay

Pagkatapos makumpleto ang araling ito, tingnan ang aming [koleksiyon sa Pag-aaral ng Generative AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) upang patuloy na palalimin ang iyong kaalaman sa Generative AI!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->