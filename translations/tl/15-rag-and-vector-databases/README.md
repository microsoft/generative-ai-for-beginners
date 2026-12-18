# Retrieval-Augmented Generation (RAG) at mga Vector Database

[![Retrieval-Augmented Generation (RAG) at mga Vector Database](../../../translated_images/tl/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

Sa aralin tungkol sa mga application sa paghahanap, maikli nating tinalakay kung paano isama ang sarili mong data sa malalaking modelo ng wika (LLM). Sa araling ito, susuriin pa natin nang mas malalim ang mga konsepto ng pag-ground ng iyong data sa application mo ng LLM, ang mga mekanismo ng prosesong ito, at ang mga paraan ng pag-iimbak ng data, kabilang ang mga embedding at teksto.

> **Malapit nang ilabas ang video**

## Panimula

Tatalakayin natin sa araling ito ang mga sumusunod:

- Panimula sa RAG, kung ano ito at kung bakit ito ginagamit sa (artipisyal na intelihensiya).

- Pag-unawa sa mga vector database at paggawa ng isa para sa ating application.

- Isang praktikal na halimbawa kung paano isama ang RAG sa isang application.

## Mga Layunin sa Pagkatuto

Pagkatapos makumpleto ang araling ito, magagawa mong:

- Ipaliwanag ang kahalagahan ng RAG sa pagkuha at pagproseso ng data.

- Mag-set up ng RAG application at i-ground ang isang LLM gamit ang iyong data

- Epektibong isama ang RAG at mga vector database sa mga application ng LLM.

## Ang Aming Sitwasyon: pagpapahusay sa aming mga LLM gamit ang sarili naming data

Sa araling ito, gusto naming idagdag ang sarili naming mga tala sa pang-edukasyong startup, upang makakuha ang chatbot ng higit pang impormasyon tungkol sa iba't ibang paksa. Gamit ang mga tala namin, mas makakapag-aral ang mga mag-aaral at mauunawaan nila ang iba't ibang paksa, kaya mas madali silang makapaghahanda para sa kanilang mga pagsusulit. Para buuin ang sitwasyon namin, gagamitin namin ang:

- `Azure OpenAI:` ang LLM na gagamitin namin para gumawa ng chatbot

- `AI for beginners' lesson on Neural Networks`: ito ang data na gagamitin naming pang-ground sa aming LLM

- `Azure AI Search` at `Azure Cosmos DB:` vector database para pag-imbakan ng aming data at paggawa ng search index

Makakagawa ang mga user ng mga pagsusulit para sa pagsasanay at mga flashcard para sa pagrerepaso mula sa kanilang mga tala, at makakagawa rin sila ng maiikling buod ng mga iyon. Para makapagsimula, tingnan natin kung ano ang RAG at kung paano ito gumagana:

## Retrieval-Augmented Generation (RAG)

Pinoproseso ng chatbot na pinapagana ng LLM ang mga prompt ng user upang makabuo ng mga sagot. Dinisenyo ito upang maging interaktibo at makipag-ugnayan sa mga user tungkol sa malawak na hanay ng mga paksa. Gayunman, limitado ang mga sagot nito sa ibinigay na konteksto at sa pundasyong data ng pagsasanay nito. Halimbawa, ang cutoff ng kaalaman ng GPT-4 ay Setyembre 2021, kaya wala itong kaalaman tungkol sa mga pangyayaring naganap pagkatapos nito. Bukod dito, hindi kasama sa data na ginamit sa pagsasanay ng mga LLM ang kumpidensiyal na impormasyon gaya ng mga personal na tala o manwal ng produkto ng isang kumpanya.

### Paano (gumagana ang Retrieval-Augmented Generation) ?

![larawang nagpapakita kung paano gumagana ang RAG](../../../translated_images/tl/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Ipagpalagay na gusto mong mag-deploy ng chatbot na gumagawa ng mga pagsusulit mula sa iyong mga tala. Kakailanganin nito ng koneksyon sa knowledge base. Dito nakakatulong ang RAG. Ganito gumagana ang RAG:

- **Knowledge base:** Bago kunin ang mga dokumentong ito, kailangang i-ingest at paunang iproseso ang mga ito. Karaniwang hinahati ang malalaking dokumento sa mas maliliit na bahagi, kino-convert ang mga ito sa mga text embedding, at iniimbak sa isang database.

- **Tanong ng user:** nagtatanong ang user

- **Pagkuha:** Kapag nagtanong ang isang user, kumukuha ang embedding model ng may-kaugnayang impormasyon mula sa aming knowledge base upang magbigay ng higit pang kontekstong isasama sa prompt.

- **Pinalawak na Pagbuo:** pinahuhusay ng LLM ang sagot nito batay sa nakuhang data. Dahil dito, hindi lamang nakabatay ang nabuong sagot sa paunang sinanay na data, kundi pati sa may-kaugnayang impormasyong idinagdag sa konteksto. Ginagamit ang nakuhang data upang dagdagan ang mga sagot ng LLM. Pagkatapos, ibinibigay ng LLM ang sagot sa tanong ng user.

![Diagram na nagpapakita ng arkitektura ng RAG](../../../translated_images/tl/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

Pinagsasama ng RAG ang retriever at generator: kino-convert ang query sa isang vector, itinutugma ito sa index ng mga dokumento upang makahanap ng mga may-kaugnayang bahagi ng teksto, at ibinibigay ang mga bahaging iyon bilang konteksto sa isang LLM na bumubuo ng sagot. Maaaring gumamit ng magkaibang modelo ang retriever at generator; hindi kinakailangan ng RAG ang encoder-decoder transformer.

May dalawang paraan ng pagpapatupad ng RAG ayon sa iminungkahing papel: [Retrieval-Augmented Generation for Knowledge-Intensive NLP (software sa pagproseso ng natural na wika) Mga Gawain](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst) ay:

- **_RAG-Sequence_** paggamit ng mga nakuhang dokumento upang mahulaan ang pinakamainam na sagot sa query ng user

- **RAG-Token** paggamit ng mga dokumento upang buuin ang susunod na token, at pagkatapos ay kunin ang mga ito upang sagutin ang query ng user

### Bakit gagamit ng RAG? 

- **Yaman ng impormasyon:** tinitiyak na napapanahon ang mga tugon sa teksto. Dahil dito, napapahusay nito ang pagganap sa mga gawaing partikular sa isang larangan sa pamamagitan ng pag-access sa panloob na knowledge base.

- Binabawasan nito ang pag-iimbento ng impormasyon sa pamamagitan ng paggamit ng **beripikableng data** sa knowledge base upang magbigay ng konteksto para sa mga query ng user.

- Ito ay **matipid** dahil mas matipid ito kaysa sa fine-tuning ng isang LLM

## Paggawa ng knowledge base

Nakabatay ang aming application sa personal naming data, ibig sabihin, sa aralin tungkol sa Neural Network mula sa kurikulum na AI for Beginners.

### Mga Vector Database

Di-gaya ng mga tradisyonal na database, ang vector database ay isang espesyalisadong database na idinisenyo upang mag-imbak, mamahala, at maghanap ng mga naka-embed na vector. Nag-iimbak ito ng mga numerikal na representasyon ng mga dokumento. Kapag hinati ang data at ginawang mga numerikal na embedding, mas madali itong mauunawaan at mapoproseso ng aming AI system.

Dahil may limitasyon ang dami ng input token ng mga LLM, hinahati namin sa mga bahagi ang mga dokumento bago gawin ang mga embedding. Kapag nagtanong ang user, tinutukoy ng mga embedding na pinakakahawig ng query ang mga may-kaugnayang bahagi ng teksto, na ibinabalik kasama ng prompt. Binabawasan din ng paghahati-hati ang dami ng token na ipinapasa sa LLM, kaya maaari nitong mapababa ang gastos.

Kabilang sa ilang sikat na vector database ang Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant at DeepLake. Makakagawa ka ng modelo ng Azure Cosmos DB gamit ang Azure CLI sa pamamagitan ng sumusunod na command:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### Mula sa teksto tungo sa mga embedding

Bago namin iimbak ang data, kailangan muna namin itong i-convert sa mga vector embedding. Kung malalaki ang mga dokumentong ginagamit mo o mahahaba ang mga teksto, maaari mong hatiin ang mga ito batay sa mga query na inaasahan mo. Maaaring gawin ang paghahati sa antas ng pangungusap o talata. Dahil hinahango ng paghahati-hati ang kahulugan mula sa mga salitang nakapaligid sa bawat bahagi, maaari kang magdagdag ng karagdagang konteksto rito, halimbawa, sa pagdaragdag ng pamagat ng dokumento o pagsama ng ilang teksto bago o pagkatapos ng bahagi. Maaari mong hatiin ang data gaya ng sumusunod:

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

Kapag nahati na, maaari na nating i-embed ang teksto gamit ang iba't ibang embedding model. Kabilang sa mga modelong maaari mong gamitin ang word2vec, ada-002 ng OpenAI, Azure Computer Vision at marami pang iba. Nakadepende ang pagpili ng modelong gagamitin sa mga wikang ginagamit mo, uri ng nilalamang ine-encode (teksto/mga larawan/audio), laki ng input na kaya nitong i-encode, at haba ng output ng embedding.

Halimbawa ng naka-embed na teksto gamit ang modelo ng OpenAI na `text-embedding-ada-002` ay:
![isang embedding ng salitang cat](../../../translated_images/tl/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Pagkuha at Paghahanap sa mga Vector

Kapag nagtanong ang user, kino-convert ito ng retriever sa vector gamit ang query encoder. Pagkatapos, hinahanap nito sa index ng paghahanap ng dokumento ang mga may-kaugnayang vector sa dokumentong tumutugma sa input. Kapag tapos na, kino-convert nito sa teksto ang input vector at mga vector ng dokumento, at ipinapasa ang mga ito sa LLM.

### Pagkuha

Nagaganap ang pagkuha kapag mabilis na sinusubukan ng system na hanapin sa index ang mga dokumentong tumutugon sa pamantayan ng paghahanap. Layunin ng retriever na kumuha ng mga dokumentong gagamitin upang magbigay ng konteksto at i-ground ang LLM gamit ang iyong data.

May ilang paraan upang magsagawa ng paghahanap sa aming database, gaya ng:

- **Paghahanap gamit ang mga keyword** - ginagamit para sa paghahanap ng teksto

- **Paghahanap gamit ang mga vector** - kino-convert ang mga dokumento mula sa teksto tungo sa mga representasyong vector gamit ang mga embedding model, na nagbibigay-daan sa **paghahanap ayon sa kahulugan** gamit ang kahulugan ng mga salita. Isinasagawa ang pagkuha sa pamamagitan ng pag-query sa mga dokumentong may mga representasyong vector na pinakamalapit sa tanong ng user.

- **Hybrid** - pinagsasama ang paghahanap gamit ang mga keyword at vector.

Nagiging hamon ang pagkuha kapag walang katulad na sagot sa query sa database. Ibabalik ng system ang pinakamainam na impormasyong makukuha nito, ngunit maaari kang gumamit ng mga pamamaraan gaya ng pagtatakda ng pinakamalayong distansyang ituturing na may-kaugnayan o paggamit ng hybrid search na pinagsasama ang paghahanap gamit ang mga keyword at vector. Gagamit tayo sa araling ito ng hybrid search, na pinagsasama ang paghahanap gamit ang vector at keyword. Iimbak natin ang data sa isang dataframe na may mga column para sa mga bahagi ng teksto at mga embedding.

### Pagkakatulad ng mga Vector

Hahanapin ng retriever sa knowledge database ang magkakalapit na embedding—ang mga pinakamalapit na kapitbahay—dahil kumakatawan ang mga ito sa magkakatulad na teksto. Sa sitwasyong ito, kapag nagsumite ng query ang user, una itong ine-embed at pagkatapos ay itinutugma sa mga katulad na embedding. Ang pinakakaraniwang sukat na ginagamit upang paghambingin ang pagkakatulad ng mga vector ay cosine similarity, na nakabatay sa anggulo sa pagitan ng dalawang vector.

Kabilang sa iba pang panukat ng pagkakatulad ang Euclidean distance, na tumutukoy sa tuwid na linyang nagdurugtong sa mga dulo ng vector, at dot product, na sumusukat sa kabuuan ng mga produkto ng magkatugmang elemento sa dalawang vector.

### Search index

Kapag nagsasagawa ng pagkuha, kailangan muna nating gumawa ng search index para sa knowledge base bago magsagawa ng paghahanap. Iniimbak ng index ang mga embedding natin at mabilis nitong nakukuha ang pinakakahawig na mga bahagi kahit malaki ang database. Maaari nating gawin ang index nang lokal gamit ang:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Muling pagraranggo

Pagkatapos mong mag-query sa database, maaaring kailanganin mong ayusin ang mga resulta mula sa pinakanauugnay pababa. Gumagamit ng Machine Learning ang reranking LLM upang pahusayin ang kaugnayan ng mga resulta ng paghahanap sa pamamagitan ng pag-aayos ng mga ito mula sa pinakanauugnay. Kapag Azure AI Search ang ginamit, awtomatikong isinasagawa ang reranking para sa iyo gamit ang semantic reranker. Narito ang halimbawa kung paano gumagana ang reranking gamit ang pinakamalalapit na kapitbahay:

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

### Opsyonal na pagsasanay: tanggihan ang mga tanong na walang sumusuportang sipi

Ginagamit ng index sa itaas ang default na Euclidean distance: **mas mainam ang mas maiikling distansya**. `kneighbors` ibinabalik pa rin nito ang pinakamalalapit na sipi kahit walang sumasagot sa tanong. Subukang magtakda ng pinakamataas na distansya bago gamitin ang mga siping iyon:

1. Gumawa ng may-label na calibration set na may ilang tanong na masasagot mula sa data ng aralin, gaya ng "Anong uri ng klasipikasyon ang ginagawa ng perceptron?" at "Aling mga framework ng neural network ang tinatalakay?", at ilang tanong na sadyang walang sagot rito, gaya ng "Ano ang kabisera ng Japan?" at "Paano ako magluluto ng sourdough bread?" Suriin ang mga pinagmulang sipi upang tiyakin ang mga label.
2. I-embed ang bawat tanong gamit ang `create_embeddings`, i-query gamit ang `nbrs.kneighbors([query_vector])`, at itala ang pinakamalapit na distansya (`distances[0][0]`) kasama ng label nito. Ihambing ang mga distansya at pumili ng pinakamataas na distansya batay sa mga halimbawang ito na may label; maaaring magsapawan ang mga saklaw, kaya isaalang-alang kapwa ang mga tanong na may suporta ngunit tinanggihan at ang mga tanong na walang suporta ngunit tinanggap.
3. Subukan ang napiling pinakamataas na distansya sa hiwalay na mga tanong na may suporta at walang suporta na hindi ginamit sa calibration. Suriin ang mga nakuhang sipi at ihambing ang mga desisyon sa mga label. Kung hindi maganda ang mga resulta, balikan ang calibration set at magsuri muli gamit ang mga bagong tanong na hindi pa ginamit.
4. Bilang karagdagang hakbang sa chatbot sa ibaba, itambal ang bawat ibinalik na distansya sa index nito at isama lamang ang mga bahagi na may distansyang **mas mababa sa o katumbas ng** itinakda mong pinakamataas na distansya. Kung walang bahaging pasok dito, magbalik ng mensaheng gaya ng "Walang sapat na ebidensiya sa mga ibinigay na dokumento upang sagutin ang tanong na ito." bago tawagin ang modelo. Kung mayroon, gamitin lamang bilang konteksto ang mga bahaging pumasa.

Pansuhay lamang ang distansya; hindi nito pinatutunayang sinasagot ng isang sipi ang tanong. Muling i-calibrate ang pinakamataas na distansya kapag nagbago ang corpus o mga embedding; huwag gumamit ng threshold mula sa ibang distansya o panukat ng pagkakatulad.

## Pagsasama-sama ng lahat

Ang huling hakbang ay idagdag ang aming LLM upang makakuha tayo ng mga sagot na naka-ground sa data natin. Maaari natin itong ipatupad gaya ng sumusunod:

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

## Pagsusuri sa aming application

### Mga Sukatan sa Pagsusuri

- Kalidad ng mga ibinigay na sagot—tiyaking natural, matatas, at parang tao ang mga ito

- Pagkakaangkla sa data: pagsusuri kung nagmula sa mga ibinigay na dokumento ang sagot

- Kaugnayan: pagsusuri kung tumutugma ang sagot at may kaugnayan ito sa itinanong

- Kahusayan sa wika—kung tama sa gramatika at may kabuluhan ang sagot

## Mga Gamit ng RAG (Retrieval-Augmented Generation) at mga vector database

Maraming iba't ibang gamit ang RAG na maaaring magpahusay sa iyong app, gaya ng:

- Pagsagot sa mga tanong: i-ground ang data ng kumpanya sa isang chat na magagamit ng mga empleyado upang magtanong.

- Mga sistema ng rekomendasyon: gumawa ng sistemang nagtutugma ng magkakatulad na bagay, gaya ng mga pelikula, restawran, at marami pang iba.

- Mga serbisyo ng chatbot: mag-imbak ng kasaysayan ng chat at iangkop ang usapan batay sa data ng user.

- Paghahanap ng larawan gamit ang mga vector embedding—kapaki-pakinabang sa pagkilala ng larawan at pagtukoy ng anomalya.

## Buod

Tinalakay sa araling ito ang mga batayan ng RAG, mula sa pagdaragdag ng data sa iyong application hanggang sa pagproseso ng query at pagbuo ng sagot. Makakatulong ang mga framework gaya ng Semantic Kernel at LangChain sa pagsasaayos ng mga retrieval pipeline. Kung kailangan ng iyong application ng agent na magpapasya kung kailan kukuha ng impormasyon o tatawag ng iba pang tool, magpatuloy sa [Aralin 17: Pagbuo ng mga AI agent](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), na gumagamit ng Microsoft Agent Framework at Microsoft Foundry.

## Takdang-aralin

Upang ipagpatuloy ang pag-aaral mo tungkol sa Retrieval-Augmented Generation (RAG) maaari mong buuin ang sumusunod:

- Gumawa ng front end para sa application gamit ang framework na pinili mo

- Gumamit ng framework, LangChain man o Semantic Kernel, at buuing muli ang iyong application.

Binabati ka namin sa pagkumpleto ng aralin 👏.

## Hindi rito nagtatapos ang pagkatuto; ipagpatuloy ang paglalakbay

Pagkatapos makumpleto ang araling ito, tingnan ang aming [koleksiyon ng pagkatuto tungkol sa Generative AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) upang higit pang mapalalim ang kaalaman mo tungkol sa Generative AI!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->