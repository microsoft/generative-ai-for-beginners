# Generare augmentată prin recuperare (RAG) și baze de date vectoriale

[![Generare augmentată prin recuperare (RAG) și baze de date vectoriale](../../../translated_images/ro/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

În lecția despre aplicațiile de căutare, am învățat pe scurt cum să integrăm propriile date în modele lingvistice mari (LLM-uri). În această lecție, vom aprofunda conceptele de fundamentare a aplicației LLM pe datele proprii, mecanismele procesului și metodele de stocare a datelor, inclusiv a vectorilor de încorporare și a textului.

> **Videoclip în curând**

## Introducere

În această lecție vom aborda următoarele:

- O introducere în RAG, ce este și de ce se utilizează în inteligența artificială (inteligență artificială).

- Înțelegerea bazelor de date vectoriale și crearea unei baze pentru aplicația noastră.

- Un exemplu practic de integrare a RAG într-o aplicație.

## Obiective de învățare

După finalizarea acestei lecții, vei putea să:

- Explici importanța RAG în regăsirea și procesarea datelor.

- Configurezi o aplicație RAG și să fundamentezi un LLM pe datele tale

- Integrezi eficient RAG și bazele de date vectoriale în aplicațiile LLM.

## Scenariul nostru: îmbunătățirea LLM-urilor cu propriile noastre date

În această lecție, vrem să adăugăm propriile noastre notițe în startup-ul educațional, astfel încât chatbotul să poată obține mai multe informații despre diferite materii. Folosind notițele pe care le avem, cursanții vor putea să studieze mai bine și să înțeleagă diferitele subiecte, ceea ce le va ușura recapitularea pentru examene. Pentru a crea scenariul nostru, vom folosi:

- `Azure OpenAI:` LLM-ul pe care îl vom folosi pentru a crea chatbotul

- `AI for beginners' lesson on Neural Networks`: acestea vor fi datele pe care ne vom baza LLM-ul

- `Azure AI Search` și `Azure Cosmos DB:` o bază de date vectorială pentru stocarea datelor și crearea unui index de căutare

Utilizatorii vor putea crea teste de exersare și carduri de recapitulare din notițele lor și vor putea rezuma acele notițe în prezentări concise. Pentru început, să vedem ce este RAG și cum funcționează:

## Generare augmentată prin recuperare (RAG)

Un chatbot bazat pe un LLM procesează solicitările utilizatorilor pentru a genera răspunsuri. Este conceput să fie interactiv și să interacționeze cu utilizatorii pe o gamă largă de subiecte. Cu toate acestea, răspunsurile sale sunt limitate de contextul furnizat și de datele folosite la antrenarea sa inițială. De exemplu, limita de cunoștințe a GPT-4 este septembrie 2021, ceea ce înseamnă că nu cunoaște evenimentele care au avut loc după această perioadă. În plus, datele folosite pentru antrenarea LLM-urilor nu includ informații confidențiale, precum notițe personale sau manualul de produse al unei companii.

### Cum funcționează (Generarea augmentată prin recuperare) RAG

![ilustrație care arată cum funcționează RAG](../../../translated_images/ro/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Să presupunem că vrei să implementezi un chatbot care creează teste din notițele tale; vei avea nevoie de o conexiune la baza de cunoștințe. Aici intervine RAG. RAG funcționează astfel:

- **Bază de cunoștințe:** Înainte de regăsire, aceste documente trebuie ingerate și preprocesate, de obicei prin împărțirea documentelor mari în fragmente mai mici, transformarea lor în vectori de încorporare a textului și stocarea lor într-o bază de date.

- **Interogarea utilizatorului:** utilizatorul pune o întrebare

- **Regăsire:** Când un utilizator pune o întrebare, modelul de încorporare regăsește informații relevante din baza noastră de cunoștințe, pentru a oferi mai mult context care va fi inclus în solicitare.

- **Generare augmentată:** LLM-ul își îmbunătățește răspunsul pe baza datelor regăsite. Astfel, răspunsul generat se bazează nu doar pe datele de preantrenare, ci și pe informațiile relevante din contextul adăugat. Datele regăsite sunt folosite pentru a îmbogăți răspunsurile LLM-ului. Apoi, LLM-ul răspunde la întrebarea utilizatorului.

![Diagramă care ilustrează arhitectura RAG](../../../translated_images/ro/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG combină un sistem de regăsire cu un generator: interogarea este convertită într-un vector, comparată cu indexul documentelor pentru a găsi fragmente de text relevante, iar aceste fragmente sunt furnizate ca context unui LLM, care generează răspunsul. Sistemul de regăsire și generatorul pot folosi modele diferite; RAG nu necesită un transformer de tip encoder-decoder.

Două abordări pentru implementarea RAG, conform lucrării propuse: [Generare augmentată prin regăsire pentru sarcini NLP cu multe cunoștințe (software de procesare a limbajului natural) Sarcini](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst) sunt:

- **_RAG-Sequence_** utilizarea documentelor regăsite pentru a prezice cel mai bun răspuns posibil la o interogare a utilizatorului

- **RAG-Token** utilizarea documentelor pentru a genera următorul token, apoi regăsirea lor pentru a răspunde la interogarea utilizatorului

### De ce ai folosi RAG? 

- **Bogăția informațiilor:** asigură că răspunsurile textuale sunt actualizate și la zi. Prin urmare, îmbunătățește performanța în sarcini specifice unui domeniu prin accesarea bazei de cunoștințe interne.

- Reduce fabricarea de informații prin utilizarea datelor **verificabile** din baza de cunoștințe, pentru a oferi context interogărilor utilizatorilor.

- Este **rentabil** deoarece este mai economic decât ajustarea fină a unui LLM

## Crearea unei baze de cunoștințe

Aplicația noastră se bazează pe datele noastre personale, și anume lecția despre rețele neuronale din programa AI for Beginners.

### Baze de date vectoriale

O bază de date vectorială, spre deosebire de bazele de date tradiționale, este o bază de date specializată, concepută pentru stocarea, gestionarea și căutarea vectorilor de încorporare. Aceasta stochează reprezentări numerice ale documentelor. Transformarea datelor în vectori numerici de încorporare ajută sistemul nostru de inteligență artificială să le înțeleagă și să le proceseze mai ușor.

Deoarece LLM-urile au o limită privind numărul de tokenuri de intrare, împărțim documentele în fragmente înainte de a le transforma în vectori de încorporare. Când un utilizator pune o întrebare, vectorii de încorporare cei mai asemănători cu interogarea identifică fragmentele de text relevante, care sunt returnate împreună cu solicitarea. Împărțirea în fragmente reduce și numărul de tokenuri transmise LLM-ului și, prin urmare, poate reduce costurile.

Printre bazele de date vectoriale populare se numără Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant și DeepLake. Poți crea un model Azure Cosmos DB folosind Azure CLI cu următoarea comandă:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### De la text la vectori de încorporare

Înainte de a ne stoca datele, va trebui să le convertim în vectori de încorporare înainte de a le salva în baza de date. Dacă lucrezi cu documente mari sau texte lungi, le poți împărți în fragmente pe baza interogărilor pe care te aștepți să le primești. Împărțirea se poate face la nivel de propoziție sau de paragraf. Deoarece sensul fragmentelor este dedus din cuvintele din jur, poți adăuga context suplimentar unui fragment, de exemplu, adăugând titlul documentului sau incluzând text dinaintea ori de după fragment. Poți împărți datele în fragmente astfel:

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

După împărțirea în fragmente, putem transforma textul în vectori de încorporare folosind diferite modele. Printre modelele pe care le poți folosi se numără word2vec, ada-002 de la OpenAI, Azure Computer Vision și multe altele. Alegerea modelului depinde de limbile pe care le folosești, de tipul de conținut codificat (text/imagini/audio), de dimensiunea intrării pe care o poate codifica și de lungimea vectorului de încorporare rezultat.

Un exemplu de text transformat în vector de încorporare folosind modelul `text-embedding-ada-002` OpenAI este:
![un vector de încorporare pentru cuvântul cat](../../../translated_images/ro/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Regăsire și căutare vectorială

Când un utilizator pune o întrebare, sistemul de regăsire o transformă într-un vector folosind codificatorul interogării, apoi caută vectori relevanți în indexul nostru de căutare a documentelor, care au legătură cu intrarea. După aceea, transformă atât vectorul de intrare, cât și vectorii documentelor în text și le transmite LLM-ului.

### Regăsire

Regăsirea are loc când sistemul încearcă să găsească rapid, în index, documentele care îndeplinesc criteriile de căutare. Scopul sistemului de regăsire este să obțină documente care vor fi folosite pentru a oferi context și a fundamenta LLM-ul pe datele tale.

Există mai multe modalități de a efectua căutări în baza noastră de date, cum ar fi:

- **Căutare după cuvinte-cheie** - utilizată pentru căutări textuale

- **Căutare vectorială** - convertește documentele din text în reprezentări vectoriale folosind modele de încorporare, permițând o **căutare semantică** bazată pe sensul cuvintelor. Regăsirea se va face prin interogarea documentelor ale căror reprezentări vectoriale sunt cele mai apropiate de întrebarea utilizatorului.

- **Hibridă** - o combinație între căutarea după cuvinte-cheie și cea vectorială.

O dificultate a regăsirii apare atunci când în baza de date nu există un răspuns similar la interogare; sistemul va returna atunci cele mai bune informații pe care le poate găsi. Totuși, poți folosi strategii precum stabilirea unei distanțe maxime pentru relevanță sau căutarea hibridă, care combină căutarea după cuvinte-cheie cu cea vectorială. În această lecție vom folosi căutarea hibridă, o combinație între căutarea vectorială și cea după cuvinte-cheie. Ne vom stoca datele într-un dataframe cu coloane care conțin fragmentele și vectorii lor de încorporare.

### Similaritate vectorială

Sistemul de regăsire va căuta în baza de cunoștințe vectorii de încorporare apropiați unii de alții — cei mai apropiați vecini — deoarece reprezintă texte similare. În acest scenariu, când un utilizator trimite o interogare, aceasta este mai întâi transformată într-un vector de încorporare, apoi comparată cu vectori de încorporare similari. Cea mai obișnuită măsură de comparare a similarității vectoriale este similaritatea cosinus, bazată pe unghiul dintre doi vectori.

Printre alte metrici pe care le putem folosi pentru a măsura similaritatea se numără distanța euclidiană, adică linia dreaptă dintre extremitățile vectorilor, și produsul scalar, care măsoară suma produselor elementelor corespunzătoare din doi vectori.

### Index de căutare

Pentru a efectua regăsirea, va trebui să construim un index de căutare pentru baza noastră de cunoștințe. Un index va stoca vectorii noștri de încorporare și poate regăsi rapid cele mai similare fragmente, chiar și într-o bază de date mare. Ne putem crea indexul local folosind:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Reordonare

După ce ai interogat baza de date, poate fi nevoie să sortezi rezultatele începând cu cele mai relevante. Un LLM de reordonare folosește învățarea automată pentru a îmbunătăți relevanța rezultatelor căutării, ordonându-le de la cele mai relevante. În Azure AI Search, reordonarea este efectuată automat cu ajutorul unui reordonator semantic. Iată un exemplu de funcționare a reordonării folosind cei mai apropiați vecini:

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

### Exercițiu opțional: respinge întrebările fără pasaje justificative

Indexul de mai sus folosește distanța euclidiană implicită: **distanțele mai mici sunt mai bune**. `kneighbors` returnează în continuare cele mai apropiate pasaje chiar și atunci când niciunul nu răspunde la întrebare. Încearcă să stabilești o distanță maximă înainte de a folosi acele pasaje:

1. Creează un set de calibrare etichetat, cu mai multe întrebări la care datele lecției oferă răspunsuri, precum „Ce tip de clasificare efectuează un perceptron?” și „Ce cadre de rețele neuronale sunt discutate?”, precum și câteva întrebări intenționat fără suport, precum „Care este capitala Japoniei?” și „Cum se coace pâinea cu maia?”. Verifică pasajele sursă pentru a confirma etichetele.
2. Transformă fiecare întrebare în vector de încorporare folosind `create_embeddings`, interoghează `nbrs.kneighbors([query_vector])`și înregistrează distanța până la cel mai apropiat rezultat (`distances[0][0]`) împreună cu eticheta sa. Compară distanțele și alege o valoare maximă pe baza acestor exemple etichetate; este posibil să existe suprapuneri, așadar ia în considerare atât întrebările cu suport respinse, cât și întrebările fără suport acceptate.
3. Testează valoarea maximă aleasă pe întrebări distincte, cu și fără suport, care nu au fost folosite la calibrare. Examinează pasajele regăsite și compară deciziile cu etichetele. Dacă rezultatele sunt slabe, revizuiește setul de calibrare și evaluează din nou folosind întrebări noi, păstrate separat.
4. Ca extensie a chatbotului de mai jos, asociază fiecare distanță returnată cu indexul său și include doar fragmentele a căror distanță este **mai mică sau egală cu** valoarea maximă aleasă. Dacă niciun fragment nu îndeplinește condiția, returnează un mesaj precum „Documentele furnizate nu conțin suficiente dovezi pentru a răspunde la această întrebare.” înainte de a apela modelul. În caz contrar, folosește doar fragmentele care îndeplinesc condiția drept context.

Distanța este o euristică, nu o dovadă că un pasaj răspunde la întrebare. Recalibrează valoarea maximă dacă se schimbă corpusul sau vectorii de încorporare; nu reutiliza un prag provenit de la o altă metrică de distanță sau similaritate.

## Punerea tuturor elementelor cap la cap

Ultimul pas este să adăugăm LLM-ul în ecuație, pentru a obține răspunsuri fundamentate pe datele noastre. Îl putem implementa astfel:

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

## Evaluarea aplicației noastre

### Metrici de evaluare

- Calitatea răspunsurilor furnizate: verificarea faptului că sună natural, fluent și asemănător exprimării umane

- Fundamentarea în date: evaluarea măsurii în care răspunsul provine din documentele furnizate

- Relevanța: evaluarea măsurii în care răspunsul corespunde întrebării și are legătură cu aceasta

- Fluența — dacă răspunsul este corect din punct de vedere gramatical

## Cazuri de utilizare pentru RAG (Generare augmentată prin recuperare) și baze de date vectoriale

Există multe cazuri de utilizare în care RAG îți poate îmbunătăți aplicația, cum ar fi:

- Întrebări și răspunsuri: fundamentarea unui chat pe datele companiei, astfel încât angajații să îl poată folosi pentru a pune întrebări.

- Sisteme de recomandare: poți crea un sistem care potrivește cele mai similare elemente, de exemplu filme, restaurante și multe altele.

- Servicii de chatbot: poți stoca istoricul conversațiilor și personaliza conversația pe baza datelor utilizatorului.

- Căutare de imagini bazată pe vectori de încorporare, utilă pentru recunoașterea imaginilor și detectarea anomaliilor.

## Rezumat

Această lecție a prezentat elementele fundamentale ale RAG, de la adăugarea datelor în aplicație până la procesarea unei interogări și generarea unui răspuns. Cadre precum Semantic Kernel și LangChain pot ajuta la organizarea fluxurilor de regăsire. Dacă aplicația ta are nevoie de un agent care să decidă când să regăsească informații sau să apeleze alte instrumente, continuă cu [Lecția 17: Crearea agenților IA](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), care utilizează Microsoft Agent Framework și Microsoft Foundry.

## Temă

Pentru a-ți continua studiul despre generarea augmentată prin recuperare (RAG) poți crea:

- Creează o interfață pentru aplicație folosind cadrul la alegere

- Folosește un cadru, fie LangChain, fie Semantic Kernel, și recreează-ți aplicația.

Felicitări pentru finalizarea lecției 👏.

## Învățarea nu se oprește aici; continuă parcursul

După finalizarea acestei lecții, consultă [colecția de materiale de învățare despre IA generativă](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) pentru a-ți aprofunda în continuare cunoștințele despre IA generativă!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->