# Generare augmentată prin recuperare (RAG) și baze de date vectoriale

[![Generare augmentată prin recuperare (RAG) și baze de date vectoriale](../../../translated_images/ro/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

În lecția despre aplicațiile de căutare, am învățat pe scurt cum să integrăm propriile date în Modelele Mari de Limbaj (LLM-uri). În această lecție, vom aprofunda conceptele legate de fundamentarea datelor în aplicația ta LLM, mecanismele procesului și metodele de stocare a datelor, inclusiv atât embeddings, cât și text.

> **Video în curând**

## Introducere

În această lecție vom acoperi următoarele:

- O introducere în RAG, ce este și de ce este utilizat în AI (inteligență artificială).

- Înțelegerea a ceea ce sunt bazele de date vectoriale și crearea uneia pentru aplicația noastră.

- Un exemplu practic despre cum să integrăm RAG într-o aplicație.

## Obiective de învățare

După finalizarea acestei lecții, vei putea:

- Explica semnificația RAG în recuperarea și procesarea datelor.

- Configura o aplicație RAG și să fundamentezi un LLM cu datele tale

- Integra eficient RAG și bazele de date vectoriale în aplicații LLM.

## Scenariul nostru: îmbunătățirea LLM-urilor cu propriile noastre date

Pentru această lecție, dorim să adăugăm propriile noastre note în startup-ul educațional, ceea ce permite chatbot-ului să obțină mai multe informații despre diferitele subiecte. Folosind notele pe care le avem, cursanții vor putea studia mai bine și vor înțelege diferite subiecte, facilitând astfel revizuirea pentru examene. Pentru a crea scenariul nostru, vom folosi:

- `Azure OpenAI:` LLM-ul pe care îl vom folosi pentru a crea chatbot-ul nostru

- `AI for beginners' lesson on Neural Networks`: acestea vor fi datele pe care vom fundamenta LLM-ul nostru

- `Azure AI Search` și `Azure Cosmos DB:` baza de date vectorială pentru a stoca datele noastre și pentru a crea un index de căutare

Utilizatorii vor putea crea teste practice și fișe de revizuire din notele lor și vor putea rezuma aceste note în prezentări concise. Pentru a începe, să vedem ce este RAG și cum funcționează:

## Generare augmentată prin recuperare (RAG)

Un chatbot alimentat de un LLM procesează mesajele utilizatorului pentru a genera răspunsuri. Este conceput să fie interactiv și să se angajeze cu utilizatorii pe o gamă largă de subiecte. Totuși, răspunsurile sale sunt limitate la contextul oferit și la datele de antrenament fundamentale. De exemplu, cunoașterea GPT-4 este limitată până în septembrie 2021, ceea ce înseamnă că nu are informații despre evenimentele care au avut loc după această perioadă. În plus, datele folosite pentru antrenarea LLM-urilor exclud informații confidențiale, precum notițe personale sau manualul unui produs al unei companii.

### Cum funcționează RAG-urile (Generarea augmentată prin recuperare)

![desen care arată cum funcționează RAG-urile](../../../translated_images/ro/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Să presupunem că dorești să lansezi un chatbot care creează teste din notele tale, vei avea nevoie de o conexiune la baza de cunoștințe. Aici intervine RAG-ul. RAG-urile funcționează astfel:

- **Baza de cunoștințe:** Înainte de recuperare, aceste documente trebuie preluate și preprocesate, de obicei împărțind documentele mari în bucăți mai mici, transformându-le în embeddings textuale și stocându-le într-o bază de date.

- **Interogarea utilizatorului:** utilizatorul pune o întrebare

- **Recuperarea:** Când un utilizator pune o întrebare, modelul de embedding recuperează informații relevante din baza noastră de cunoștințe pentru a oferi mai mult context care va fi integrat în prompt.

- **Generare augmentată:** LLM-ul îmbunătățește răspunsul său bazându-se pe datele recuperate. Acest lucru permite răspunsului generat să nu fie bazat doar pe datele pre-antrenate, ci și pe informațiile relevante din contextul adăugat. Datele recuperate sunt folosite pentru a augmenta răspunsurile LLM-ului. LLM-ul returnează apoi un răspuns la întrebarea utilizatorului.

![Diagramă care arată arhitectura RAG](../../../translated_images/ro/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG combină un sistem de recuperare cu un generator: interogarea este convertită într-un vector, potrivită cu indexul documentelor pentru a găsi bucăți relevante de text, iar acele bucăți sunt furnizate ca context unui LLM, care generează răspunsul. Recuperatorul și generatorul pot utiliza modele diferite; RAG nu necesită un transformator encoder-decoder.

Două abordări atunci când se implementează RAG conform lucrării propuse: [Retrieval-Augmented Generation for Knowledge intensive NLP (software de procesare a limbajului natural) Tasks](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst) sunt:

- **_RAG-Sequence_** folosind documentele recuperate pentru a prezice cel mai bun răspuns posibil la o întrebare a utilizatorului

- **RAG-Token** folosind documentele pentru a genera următorul token, apoi le recuperează pentru a răspunde întrebării utilizatorului

### De ce ai folosi RAG-uri? 

- **Bogăția informației:** asigură că răspunsurile textuale sunt actualizate și curente. Astfel, îmbunătățește performanța la sarcini specifice domeniului prin accesarea bazei de cunoștințe interne.

- Reduce fabricarea informațiilor utilizând **date verificabile** din baza de cunoștințe pentru a oferi context întrebărilor utilizatorilor.

- Este **rentabil** deoarece sunt mai economice comparativ cu ajustarea fină a unui LLM

## Crearea unei baze de cunoștințe

Aplicația noastră se bazează pe datele noastre personale, adică lecția despre Rețele Neuronale din curriculumul AI pentru Începători.

### Baze de date vectoriale

O bază de date vectorială, spre deosebire de bazele de date tradiționale, este o bază specializată concepută pentru a stoca, gestiona și căuta vectori încorporați. Aceasta stochează reprezentări numerice ale documentelor. Descompunerea datelor în embedding-uri numerice face mai ușoară înțelegerea și procesarea de către sistemul nostru AI.

Deoarece LLM-urile au o limită a numărului de token-uri de intrare, împărțim documentele în bucăți înainte de a le încorpora. Când un utilizator pune o întrebare, embedding-urile cele mai asemănătoare întrebării identifică fragmentele relevante de text, care sunt returnate împreună cu promptul. Împărțirea în bucăți reduce, de asemenea, numărul de token-uri transmise către LLM și prin urmare poate reduce costurile.

Unele baze de date vectoriale populare includ Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant și DeepLake. Poți crea un model Azure Cosmos DB folosind Azure CLI cu următoarea comandă:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### De la text la embedding-uri

Înainte să stocăm datele, trebuie să le convertim în embedding-uri vectoriale înainte de a fi stocate în baza de date. Dacă lucrezi cu documente mari sau texte lungi, le poți împărți în bucăți pe baza întrebărilor pe care le prevezi. Împărțirea poate fi făcută la nivel de propoziție sau la nivel de paragraf. Deoarece împărțirea derivă înțelesuri din cuvintele înconjurătoare, poți adăuga și alt context unei bucăți, de exemplu prin adăugarea titlului documentului sau includerea unui text înainte sau după bucata respectivă. Poți împărți datele astfel:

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

Odată împărțite, putem apoi să încorporăm textul folosind diferite modele de embedding. Unele modele pe care le poți folosi includ: word2vec, ada-002 de la OpenAI, Azure Computer Vision și multe altele. Alegerea unui model depinde de limbile pe care le folosești, de tipul de conținut codificat (text/imagine/audio), dimensiunea intrării pe care o poate codifica și lungimea output-ului embedding.

Un exemplu de text încorporat folosind modelul `text-embedding-ada-002` de la OpenAI este:
![o încorporare a cuvântului cat](../../../translated_images/ro/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Recuperare și căutare vectorială

Când un utilizator pune o întrebare, mecanismul de recuperare o transformă într-un vector folosind encoderul de interogare, apoi caută în indicele nostru de căutare documente pentru vectori relevanți în document care sunt legați de intrare. Odată făcut, convertește atât vectorul de intrare cât și vectorii documentelor în text și îl transmite LLM-ului.

### Recuperare

Recuperarea are loc când sistemul încearcă rapid să găsească documentele din indice care satisfac criteriile de căutare. Scopul mecanismului de recuperare este să obțină documente care vor fi folosite pentru a oferi context și a fundamenta răspunsul LLM pe datele tale.

Există mai multe moduri de a efectua căutarea în baza noastră de date, cum ar fi:

- **Căutare prin cuvinte cheie** - folosită pentru căutări textuale

- **Căutare vectorială** - convertește documentele din text în reprezentări vectoriale folosind modele de embedding, permițând o **căutare semantică** folosind sensul cuvintelor. Recuperarea se face interogând documentele ale căror reprezentări vectoriale sunt cele mai apropiate de întrebarea utilizatorului.

- **Hibrid** - o combinație între căutarea prin cuvinte cheie și căutarea vectorială.

O provocare la recuperare apare atunci când nu există un răspuns similar în baza de date, sistemul va returna atunci cea mai bună informație disponibilă, cu toate acestea, poți folosi tactici precum setarea unei distanțe maxime pentru relevanță sau folosirea căutării hibride care combină cuvintele cheie și căutarea vectorială. În această lecție vom folosi căutarea hibridă, o combinație a ambelor metode. Vom stoca datele noastre într-un dataframe cu coloane ce conțin fragmentele precum și embedding-urile.

### Similaritatea vectorială

Mecanismul de recuperare va căuta în baza de cunoștințe embedding-uri care sunt apropiate—cei mai apropiați vecini—deoarece ele reprezintă texte similare. În acest scenariu, când utilizatorul trimite o interogare, aceasta este mai întâi încorporată și apoi potrivită cu embedding-uri similare. Măsura cea mai comună folosită pentru compararea similarității vectoriale este similaritatea cosinus, care se bazează pe unghiul dintre doi vectori.

Alte metrici pe care le putem folosi pentru măsurarea similarității includ distanța euclidiană, care este linia dreaptă dintre capetele vectorilor, și produsul scalar, care măsoară suma produselor elementelor corespunzătoare din doi vectori.

### Indexul de căutare

Când facem recuperare, trebuie să construim un index de căutare pentru baza noastră de cunoștințe înainte de a efectua căutarea. Un index va stoca embedding-urile și poate recupera rapid cele mai similare fragmente chiar și într-o bază de date mare. Putem crea indexul local folosind:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Re-rangare

Odată ce ai interogat baza de date, este posibil să fie nevoie să sortezi rezultatele de la cele mai relevante. Un LLM de rerangare utilizează Machine Learning pentru a îmbunătăți relevanța rezultatelor căutării ordonându-le de la cele mai relevante. Folosind Azure AI Search, re-rangarea se face automat pentru tine folosind un semantic reranker. Un exemplu al modului în care funcționează re-rangarea folosind cei mai apropiați vecini:

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

## Punând totul cap la cap

Ultimul pas este să adăugăm LLM-ul nostru pentru a putea obține răspunsuri fundamentate pe datele noastre. Putem implementa astfel:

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

## Evaluarea aplicației noastre

### Metrici de evaluare

- Calitatea răspunsurilor furnizate, asigurându-se că sună natural, fluent și asemănător omului

- Fundamentarea datelor: evaluarea dacă răspunsul provine din documentele furnizate

- Relevanță: evaluarea dacă răspunsul se potrivește și este legat de întrebarea pusă

- Fluență - dacă răspunsul are sens din punct de vedere gramatical

## Cazuri de utilizare pentru RAG (Generare augmentată cu recuperare) și baze de date vectoriale

Există multe cazuri diferite unde RAG poate îmbunătăți aplicația ta, cum ar fi:

- Întrebări și răspunsuri: fundamentarea datelor companiei tale către un chat care poate fi folosit de angajați pentru a pune întrebări.

- Sisteme de recomandare: unde poți crea un sistem care potrivește cele mai similare valori, ex. filme, restaurante și multe altele.

- Servicii chatbot: poți stoca istoricul conversațiilor și personaliza discuția pe baza datelor utilizatorului.

- Căutare de imagini bazată pe embedding-uri vectoriale, utilă în recunoașterea imaginilor și detectarea anomaliilor.

## Rezumat

Această lecție a acoperit fundamentele RAG, de la adăugarea datelor în aplicația ta până la procesarea unei interogări și generarea unui răspuns. Framework-uri precum Semantic Kernel și LangChain pot ajuta la organizarea fluxurilor de recuperare. Dacă aplicația ta are nevoie de un agent care să aleagă când să recupereze informații sau să apeleze alte unelte, continuă cu [Lecția 17: Construirea agenților AI](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), care folosește Microsoft Agent Framework și Microsoft Foundry.

## Tema

Pentru a-ți continua învățarea despre Retrieval Augmented Generation (RAG) poți construi:

- Construiește un front-end pentru aplicație folosind framework-ul preferat

- Utilizează un framework, fie LangChain sau Semantic Kernel, și recreează aplicația ta.

Felicitări pentru finalizarea lecției 👏.

## Învățarea nu se oprește aici, continuă călătoria

După ce ai finalizat această lecție, verifică colecția noastră [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) pentru a-ți continua dezvoltarea cunoștințelor despre Generative AI!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->