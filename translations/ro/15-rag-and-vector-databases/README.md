# Generarea augmentată prin recuperare (RAG) și bazele de date vectoriale

[![Generarea augmentată prin recuperare (RAG) și bazele de date vectoriale](../../../translated_images/ro/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

În lecția despre aplicațiile de căutare, am învățat pe scurt cum să integrați propriile date în modelele lingvistice de mari dimensiuni (LLM-uri). În această lecție, vom aprofunda conceptele de ancorare a datelor în aplicația dvs. LLM, mecanismele procesului și metodele de stocare a datelor, inclusiv a vectorilor de încorporare și a textului.

> **Videoclip în curând**

## Introducere

În această lecție vom aborda următoarele:

- O introducere în RAG, ce este și de ce este folosit în IA (inteligență artificială).

- Înțelegerea bazelor de date vectoriale și crearea uneia pentru aplicația noastră.

- Un exemplu practic de integrare a RAG într-o aplicație.

## Obiective de învățare

După finalizarea acestei lecții, veți putea:

- Explica importanța RAG în recuperarea și procesarea datelor.

- Configura o aplicație RAG și ancora un LLM cu propriile date

- Integra eficient RAG și bazele de date vectoriale în aplicațiile LLM.

## Scenariul nostru: îmbunătățirea LLM-urilor cu propriile noastre date

Pentru această lecție, vrem să adăugăm propriile noastre notițe în startupul din domeniul educației, astfel încât chatbotul să poată obține mai multe informații despre diferitele materii. Folosind notițele pe care le avem, cursanții vor putea învăța mai bine și vor putea înțelege diferitele subiecte, ceea ce le va facilita recapitularea pentru examene. Pentru a crea scenariul nostru, vom folosi:

- `Azure OpenAI:` LLM-ul pe care îl vom folosi pentru a crea chatbotul nostru

- `AI for beginners' lesson on Neural Networks`: acestea vor fi datele cu care ne vom ancora LLM-ul

- `Azure AI Search` și `Azure Cosmos DB:`, o bază de date vectorială pentru stocarea datelor și crearea unui index de căutare

Utilizatorii vor putea crea teste de exercițiu și carduri de recapitulare din notițele lor și vor putea rezuma acele notițe în prezentări concise. Pentru a începe, să vedem ce este RAG și cum funcționează:

## Generarea augmentată prin recuperare (RAG)

Un chatbot bazat pe un LLM procesează solicitările utilizatorilor pentru a genera răspunsuri. Este conceput să fie interactiv și să discute cu utilizatorii despre o gamă largă de subiecte. Totuși, răspunsurile sale sunt limitate de contextul furnizat și de datele folosite la antrenarea sa inițială. De exemplu, limita de cunoștințe a GPT-4 este septembrie 2021, ceea ce înseamnă că nu cunoaște evenimentele petrecute după această perioadă. În plus, datele folosite pentru antrenarea LLM-urilor exclud informații confidențiale, precum notițele personale sau manualul de produs al unei companii.

### Cum funcționează RAG (generarea augmentată prin recuperare)

![desen care arată cum funcționează RAG](../../../translated_images/ro/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Să presupunem că doriți să implementați un chatbot care creează teste din notițele dvs.; veți avea nevoie de o conexiune la baza de cunoștințe. Aici intervine RAG. RAG funcționează astfel:

- **Baza de cunoștințe:** înainte de recuperare, aceste documente trebuie ingerate și preprocesate, de obicei prin împărțirea documentelor mari în fragmente mai mici, transformarea acestora în vectori de încorporare text și stocarea lor într-o bază de date.

- **Interogarea utilizatorului:** utilizatorul pune o întrebare

- **Recuperare:** când un utilizator pune o întrebare, modelul de încorporare recuperează informații relevante din baza noastră de cunoștințe pentru a oferi mai mult context, care va fi inclus în solicitare.

- **Generare augmentată:** LLM-ul își îmbunătățește răspunsul pe baza datelor recuperate. Astfel, răspunsul generat nu se bazează doar pe datele de antrenare, ci și pe informațiile relevante din contextul adăugat. Datele recuperate sunt folosite pentru a augmenta răspunsurile LLM-ului. Apoi, LLM-ul răspunde la întrebarea utilizatorului.

![diagramă care arată arhitectura RAG](../../../translated_images/ro/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG combină un sistem de recuperare cu un generator: interogarea este transformată într-un vector, comparată cu indexul documentelor pentru a găsi fragmente de text relevante, iar aceste fragmente sunt furnizate ca context unui LLM, care generează răspunsul. Sistemul de recuperare și generatorul pot utiliza modele diferite; RAG nu necesită un transformator de tip encoder-decoder.

Două abordări pentru implementarea RAG conform lucrării propuse: [Generarea augmentată prin recuperare pentru sarcini NLP (procesarea limbajului natural) intensive în cunoștințe](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst):

- **_RAG-Sequence_** utilizează documentele recuperate pentru a prezice cel mai bun răspuns posibil la o interogare a utilizatorului

- **RAG-Token** utilizează documente pentru a genera următorul token, apoi le recuperează pentru a răspunde la interogarea utilizatorului

### De ce ați folosi RAG?

- **Bogăția informațiilor:** asigură că răspunsurile textuale sunt actualizate. Prin urmare, îmbunătățește performanța în sarcinile specifice unui domeniu, accesând baza de cunoștințe internă.

- Reduce fabricarea de informații prin utilizarea **datelor verificabile** din baza de cunoștințe pentru a oferi context interogărilor utilizatorilor.

- Este **eficient din punctul de vedere al costurilor**, fiind mai economic decât ajustarea fină a unui LLM

## Crearea unei baze de cunoștințe

Aplicația noastră se bazează pe datele noastre personale, adică lecția despre rețele neuronale din programa AI for Beginners.

### Baze de date vectoriale

Spre deosebire de bazele de date tradiționale, o bază de date vectorială este o bază de date specializată, concepută pentru a stoca, gestiona și căuta vectori de încorporare. Aceasta stochează reprezentări numerice ale documentelor. Transformarea datelor în vectori numerici de încorporare facilitează înțelegerea și procesarea lor de către sistemul nostru IA.

Deoarece LLM-urile au o limită privind numărul de tokenuri de intrare, împărțim documentele în fragmente înainte de a le transforma în vectori de încorporare. Dacă lucrați cu documente mari sau texte lungi, le puteți împărți în fragmente în funcție de interogările anticipate. Împărțirea în fragmente se poate face la nivel de propoziție sau de paragraf. Deoarece semnificația fragmentelor depinde de cuvintele din jurul lor, puteți adăuga un context suplimentar unui fragment, de exemplu, adăugând titlul documentului sau incluzând text dinaintea sau de după fragment. Puteți împărți datele astfel:

Printre bazele de date vectoriale populare se numără Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant și DeepLake. Puteți crea un model Azure Cosmos DB folosind Azure CLI cu următoarea comandă:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### De la text la vectori de încorporare

Înainte de a stoca datele, va trebui să le convertim în vectori de încorporare înainte de a le salva în baza de date. Dacă lucrați cu documente mari sau texte lungi, le puteți împărți în fragmente în funcție de interogările anticipate. Împărțirea în fragmente se poate face la nivel de propoziție sau de paragraf. Deoarece împărțirea în fragmente extrage semnificația din cuvintele din jur, puteți adăuga context suplimentar unui fragment, de exemplu, adăugând titlul documentului sau incluzând text dinaintea sau de după fragment. Puteți împărți datele astfel:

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

După împărțirea în fragmente, putem transforma textul în vectori de încorporare folosind diferite modele de încorporare. Printre modelele pe care le puteți folosi se numără word2vec, ada-002 de la OpenAI, Azure Computer Vision și multe altele. Alegerea modelului depinde de limbile pe care le folosiți, de tipul de conținut codificat (text/imagini/audio), de dimensiunea intrării pe care o poate codifica și de lungimea vectorului de încorporare rezultat.

Un exemplu de text transformat în vectori de încorporare folosind modelul `text-embedding-ada-002` de la OpenAI:
![o încorporare a cuvântului cat](../../../translated_images/ro/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Recuperare și căutare vectorială

Când un utilizator pune o întrebare, sistemul de recuperare o transformă într-un vector folosind codificatorul de interogări, apoi caută în indexul nostru de căutare a documentelor vectori relevanți din document, care au legătură cu intrarea. După ce termină, transformă atât vectorul de intrare, cât și vectorii documentelor în text și îi transmite LLM-ului.

### Recuperare

Recuperarea are loc atunci când sistemul încearcă să găsească rapid în index documentele care îndeplinesc criteriile de căutare. Scopul sistemului de recuperare este să obțină documente care vor fi folosite pentru a furniza context și a ancora LLM-ul cu datele dvs.

Există mai multe moduri de a efectua căutări în baza noastră de date, cum ar fi:

- **Căutare după cuvinte-cheie** - utilizată pentru căutări textuale

- **Căutare vectorială** - transformă documentele din text în reprezentări vectoriale folosind modele de încorporare, permițând o **căutare semantică** bazată pe semnificația cuvintelor. Recuperarea se realizează prin interogarea documentelor ale căror reprezentări vectoriale sunt cele mai apropiate de întrebarea utilizatorului.

- **Hibridă** - o combinație între căutarea după cuvinte-cheie și cea vectorială.

O dificultate a procesului de recuperare apare atunci când baza de date nu conține un răspuns similar la interogare; în acest caz, sistemul va returna cele mai bune informații pe care le poate găsi. Totuși, puteți folosi tactici precum stabilirea unei distanțe maxime pentru relevanță sau utilizarea căutării hibride, care combină căutarea după cuvinte-cheie cu cea vectorială. În această lecție vom folosi căutarea hibridă, o combinație între căutarea vectorială și cea după cuvinte-cheie. Vom stoca datele într-un cadru de date cu coloane care conțin fragmentele, precum și vectorii de încorporare.

### Similaritate vectorială

Sistemul de recuperare va căuta în baza de cunoștințe vectorii de încorporare aflați aproape unii de alții — cei mai apropiați vecini — deoarece aceștia reprezintă texte similare. În acest scenariu, când un utilizator trimite o interogare, aceasta este mai întâi transformată într-un vector de încorporare și apoi comparată cu vectori de încorporare similari. Cea mai frecventă măsură folosită pentru compararea similarității vectoriale este similaritatea cosinus, bazată pe unghiul dintre doi vectori.

Alte măsuri pe care le putem folosi pentru a calcula similaritatea includ distanța euclidiană, adică distanța în linie dreaptă dintre capetele vectorilor, și produsul scalar, care măsoară suma produselor elementelor corespunzătoare din doi vectori.

### Index de căutare

Pentru a efectua recuperarea, va trebui să construim un index de căutare pentru baza noastră de cunoștințe înainte de a căuta. Un index va stoca vectorii noștri de încorporare și va putea recupera rapid cele mai similare fragmente, chiar și dintr-o bază de date mare. Ne putem crea indexul local folosind:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Reordonare după relevanță

După interogarea bazei de date, poate fi necesar să sortați rezultatele începând cu cele mai relevante. Un LLM de reordonare folosește învățarea automată pentru a îmbunătăți relevanța rezultatelor căutării, ordonându-le de la cele mai relevante. Cu Azure AI Search, reordonarea se face automat folosind un reordonator semantic. Un exemplu de funcționare a reordonării folosind cei mai apropiați vecini:

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

### Exercițiu opțional: respingeți întrebările fără pasaje justificative

Indexul de mai sus folosește distanța euclidiană implicită: **distanțele mai mici sunt mai bune**. `kneighbors` returnează în continuare cele mai apropiate pasaje chiar și atunci când niciunul nu răspunde la întrebare. Încercați să setați o distanță maximă înainte de a folosi aceste pasaje:

1. Creați un set de calibrare etichetat, cu mai multe întrebări la care răspund datele lecției, cum ar fi „Ce tip de clasificare efectuează un perceptron?” și „Ce cadre de rețele neuronale sunt discutate?”, precum și câteva întrebări la care datele nu oferă în mod deliberat răspunsuri, cum ar fi „Care este capitala Japoniei?” și „Cum se coace pâinea cu maia?”. Verificați pasajele sursă pentru a confirma etichetele.
2. Transformați fiecare întrebare într-un vector de încorporare folosind `create_embeddings`, interogați `nbrs.kneighbors([query_vector])` și înregistrați cea mai mică distanță (`distances[0][0]`) împreună cu eticheta. Comparați distanțele și alegeți o valoare maximă dintre aceste exemple etichetate; este posibil să existe suprapuneri, așa că luați în considerare atât întrebările cu răspunsuri acceptate care sunt respinse, cât și întrebările fără răspunsuri acceptate.
3. Testați valoarea maximă aleasă pe întrebări distincte, cu răspunsuri acceptate și neacceptate, care nu au fost folosite la calibrare. Inspectați pasajele recuperate și comparați deciziile cu etichetele. Dacă rezultatele sunt slabe, revizuiți setul de calibrare și evaluați din nou folosind întrebări noi, păstrate separat.
4. Ca extensie a chatbotului de mai jos, asociați fiecare distanță returnată cu indexul său și includeți doar fragmentele a căror distanță este **mai mică sau egală cu** valoarea maximă aleasă. Dacă niciun fragment nu trece acest prag, returnați un mesaj precum „Documentele furnizate nu conțin dovezi suficiente pentru a răspunde la această întrebare.” înainte de a apela modelul. În caz contrar, folosiți doar fragmentele care au trecut pragul ca context.

Distanța este o euristică, nu o dovadă că un pasaj răspunde la o întrebare. Recalibrați valoarea maximă dacă corpusul sau vectorii de încorporare se schimbă; nu reutilizați un prag calculat pentru o altă măsură a distanței sau similarității.

## Punerea tuturor elementelor cap la cap

Ultimul pas este să adăugăm LLM-ul în ecuație, pentru a obține răspunsuri ancorate în datele noastre. Îl putem implementa astfel:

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

### Indicatori de evaluare

- Calitatea răspunsurilor furnizate, asigurându-ne că sunt naturale, fluente și par scrise de oameni

- Ancorarea în date: evaluarea măsurii în care răspunsul provine din documentele furnizate

- Relevanță: evaluarea măsurii în care răspunsul corespunde întrebării și are legătură cu aceasta

- Fluență - dacă răspunsul este corect din punct de vedere gramatical

## Cazuri de utilizare pentru RAG (generarea augmentată prin recuperare) și bazele de date vectoriale

Există multe cazuri de utilizare diferite în care RAG vă poate îmbunătăți aplicația, cum ar fi:

- Întrebări și răspunsuri: ancorarea unui chat în datele companiei dvs., pe care angajații îl pot folosi pentru a pune întrebări.

- Sisteme de recomandare: puteți crea un sistem care găsește cele mai similare valori, de exemplu, filme, restaurante și multe altele.

- Servicii de chatbot: puteți stoca istoricul chatului și personaliza conversația pe baza datelor utilizatorului.

- Căutarea imaginilor pe baza vectorilor de încorporare, utilă pentru recunoașterea imaginilor și detectarea anomaliilor.

## Rezumat

În această lecție am abordat elementele fundamentale ale RAG, de la adăugarea datelor în aplicație până la procesarea unei interogări și generarea unui răspuns. Cadre precum Semantic Kernel și LangChain pot ajuta la organizarea fluxurilor de recuperare. Dacă aplicația dvs. are nevoie de un agent care să decidă când să recupereze informații sau să apeleze alte instrumente, continuați cu [Lecția 17: Crearea agenților IA](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), care folosește Microsoft Agent Framework și Microsoft Foundry.

## Temă

Pentru a vă continua studiul generării augmentate prin recuperare (RAG), puteți crea:

- Creați o interfață front-end pentru aplicație folosind cadrul la alegere

- Folosiți un cadru, fie LangChain, fie Semantic Kernel, și recreați-vă aplicația.

Felicitări pentru finalizarea lecției 👏.

## Învățarea nu se oprește aici, continuați-vă călătoria

După finalizarea acestei lecții, consultați [colecția noastră de materiale de învățare despre IA generativă](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) pentru a vă aprofunda în continuare cunoștințele despre IA generativă!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->