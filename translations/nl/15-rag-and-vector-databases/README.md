# Retrieval Augmented Generation (RAG) en vectordatabases

[![Retrieval Augmented Generation (RAG) en vectordatabases](../../../translated_images/nl/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

In de les over zoektoepassingen hebben we kort geleerd hoe je je eigen gegevens kunt integreren in grote taalmodellen (LLM's). In deze les gaan we dieper in op de concepten rond het onderbouwen van je gegevens in je LLM-toepassing, de werking van het proces en de methoden voor het opslaan van gegevens, waaronder zowel embeddings als tekst.

> **Video binnenkort beschikbaar**

## Inleiding

In deze les behandelen we het volgende:

- Een inleiding tot RAG: wat het is en waarom het wordt gebruikt in AI (kunstmatige intelligentie).

- Begrijpen wat vectordatabases zijn en er een maken voor onze toepassing.

- Een praktisch voorbeeld van hoe je RAG in een toepassing integreert.

## Leerdoelen

Na het voltooien van deze les kun je:

- Het belang van RAG bij het ophalen en verwerken van gegevens uitleggen.

- Een RAG-toepassing instellen en een LLM onderbouwen met je gegevens

- RAG en vectordatabases effectief integreren in LLM-toepassingen.

## Ons scenario: onze LLM's verbeteren met onze eigen gegevens

Voor deze les willen we onze eigen aantekeningen toevoegen aan de onderwijsstartup, zodat de chatbot meer informatie krijgt over de verschillende vakken. Met de aantekeningen die we hebben, kunnen leerlingen beter studeren en de verschillende onderwerpen begrijpen, waardoor ze zich gemakkelijker op hun examens kunnen voorbereiden. Voor ons scenario gebruiken we:

- `Azure OpenAI:` de LLM die we gebruiken om onze chatbot te maken

- `AI for beginners' lesson on Neural Networks`: dit zijn de gegevens waarop we onze LLM baseren

- `Azure AI Search` en `Azure Cosmos DB:` vectordatabase om onze gegevens op te slaan en een zoekindex te maken

Gebruikers kunnen oefentoetsen en herhalingskaartjes maken op basis van hun aantekeningen en die aantekeningen samenvatten in beknopte overzichten. Laten we eerst bekijken wat RAG is en hoe het werkt:

## Retrieval Augmented Generation (RAG)

Een chatbot op basis van een LLM verwerkt gebruikersprompts om antwoorden te genereren. De chatbot is ontworpen om interactief te zijn en gaat met gebruikers in gesprek over een breed scala aan onderwerpen. De antwoorden zijn echter beperkt tot de verstrekte context en de gegevens waarop het model oorspronkelijk is getraind. De kennis van GPT-4 heeft bijvoorbeeld als peildatum september 2021. Dat betekent dat het geen kennis heeft van gebeurtenissen die daarna hebben plaatsgevonden. Bovendien bevatten de gegevens die zijn gebruikt om LLM's te trainen geen vertrouwelijke informatie, zoals persoonlijke aantekeningen of de producthandleiding van een bedrijf.

### Hoe RAG-systemen (Retrieval Augmented Generation) werken

![tekening die laat zien hoe RAG-systemen werken](../../../translated_images/nl/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Stel dat je een chatbot wilt implementeren die toetsen maakt op basis van je aantekeningen. Dan heb je een verbinding met de kennisbank nodig. Daar komt RAG te hulp. RAG-systemen werken als volgt:

- **Kennisbank:** Voordat documenten kunnen worden opgehaald, moeten ze worden ingelezen en voorbewerkt. Meestal worden grote documenten opgedeeld in kleinere stukken, omgezet in tekstembeddings en opgeslagen in een database.

- **Gebruikersvraag:** de gebruiker stelt een vraag

- **Ophalen:** Wanneer een gebruiker een vraag stelt, haalt het embeddingmodel relevante informatie uit onze kennisbank op om meer context te bieden die in de prompt wordt opgenomen.

- **Generatie met extra context:** de LLM verbetert zijn antwoord op basis van de opgehaalde gegevens. Het antwoord wordt zo niet alleen gebaseerd op vooraf getrainde gegevens, maar ook op relevante informatie uit de toegevoegde context. De opgehaalde gegevens vullen de antwoorden van de LLM aan. De LLM geeft vervolgens antwoord op de vraag van de gebruiker.

![Diagram met de RAG-architectuur](../../../translated_images/nl/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG combineert een retriever met een generator: de vraag wordt omgezet in een vector, vergeleken met de documentindex om relevante tekstfragmenten te vinden, en die fragmenten worden als context aan een LLM gegeven, die het antwoord genereert. De retriever en generator kunnen verschillende modellen gebruiken; voor RAG is geen encoder-decoder-transformer nodig.

Twee benaderingen voor de implementatie van RAG volgens het voorgestelde artikel [Retrieval-Augmented Generation for Knowledge intensive NLP (software voor natuurlijke taalverwerking) Tasks](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst) zijn:

- **_RAG-Sequence_** gebruikt opgehaalde documenten om het best mogelijke antwoord op een gebruikersvraag te voorspellen

- **RAG-Token** gebruikt documenten om het volgende token te genereren en haalt ze vervolgens op om de vraag van de gebruiker te beantwoorden

### Waarom zou je RAG-systemen gebruiken? 

- **Informatierijkdom:** zorgt ervoor dat tekstantwoorden actueel zijn. Hierdoor worden de prestaties op domeinspecifieke taken verbeterd doordat toegang wordt geboden tot de interne kennisbank.

- Vermindert verzinsels door **verifieerbare gegevens** uit de kennisbank te gebruiken als context voor gebruikersvragen.

- Het is **kosteneffectief**, omdat het goedkoper is dan een LLM finetunen

## Een kennisbank maken

Onze toepassing is gebaseerd op onze persoonlijke gegevens, namelijk de les over neurale netwerken uit het AI for Beginners-curriculum.

### Vectordatabases

Een vectordatabase is, in tegenstelling tot traditionele databases, een gespecialiseerde database die is ontworpen om vector-embeddings op te slaan, te beheren en te doorzoeken. De database slaat numerieke representaties van documenten op. Door gegevens om te zetten in numerieke embeddings, kan ons AI-systeem ze gemakkelijker begrijpen en verwerken.

Omdat LLM's een limiet hebben voor het aantal invoertokens, delen we documenten op in fragmenten voordat we er embeddings van maken. Als je met grote documenten of lange teksten werkt, kun je ze opdelen op basis van de vragen die je verwacht. Je kunt teksten opdelen op zinsniveau of op alineaniveau. Omdat de betekenis van fragmenten mede wordt bepaald door de woorden eromheen, kun je extra context aan een fragment toevoegen, bijvoorbeeld door de documenttitel toe te voegen of tekst voor of na het fragment op te nemen. Je kunt de gegevens als volgt opdelen:

Enkele populaire vectordatabases zijn Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant en DeepLake. Je kunt met Azure CLI een Azure Cosmos DB-model maken met de volgende opdracht:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### Van tekst naar embeddings

Voordat we onze gegevens opslaan, moeten we ze omzetten in vector-embeddings. Als je met grote documenten of lange teksten werkt, kun je ze opdelen op basis van de vragen die je verwacht. Opdelen kan op zinsniveau of op alineaniveau. Omdat de betekenis van fragmenten mede wordt bepaald door de woorden eromheen, kun je extra context aan een fragment toevoegen, bijvoorbeeld door de documenttitel toe te voegen of tekst voor of na het fragment op te nemen. Je kunt de gegevens als volgt opdelen:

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

Nadat we de tekst hebben opgedeeld, kunnen we er embeddings van maken met verschillende embeddingmodellen. Enkele modellen die je kunt gebruiken zijn word2vec, ada-002 van OpenAI, Azure Computer Vision en nog veel meer. Welk model je kiest, hangt af van de talen die je gebruikt, het type inhoud dat wordt gecodeerd (tekst/afbeeldingen/audio), de grootte van de invoer die het kan coderen en de lengte van de embeddinguitvoer.

Een voorbeeld van tekst die is omgezet in een embedding met het `text-embedding-ada-002`-model van OpenAI:
![een embedding van het woord kat](../../../translated_images/nl/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Ophalen en zoeken in vectoren

Wanneer een gebruiker een vraag stelt, zet de retriever deze met de query-encoder om in een vector. Vervolgens doorzoekt de retriever onze documentzoekindex op relevante vectoren in documenten die verband houden met de invoer. Daarna zet de retriever zowel de invoervector als de documentvectoren om in tekst en geeft deze door aan de LLM.

### Ophalen

Ophalen gebeurt wanneer het systeem snel probeert de documenten uit de index te vinden die aan de zoekcriteria voldoen. Het doel van de retriever is documenten op te halen die context bieden en de LLM op je gegevens baseren.

Er zijn verschillende manieren om in onze database te zoeken, zoals:

- **Zoeken op trefwoorden** - gebruikt voor tekstzoekopdrachten

- **Vectorzoeken** - zet documenten met embeddingmodellen om van tekst naar vectorrepresentaties, waardoor **semantisch zoeken** op basis van de betekenis van woorden mogelijk is. Bij het ophalen worden de documenten opgevraagd waarvan de vectorrepresentaties het dichtst bij de gebruikersvraag liggen.

- **Hybride** - een combinatie van zoeken op trefwoorden en vectorzoeken.

Bij het ophalen ontstaat een probleem wanneer er in de database geen antwoord staat dat lijkt op de vraag. Het systeem geeft dan de beste informatie terug die het kan vinden. Je kunt echter technieken gebruiken, zoals een maximale afstand voor relevantie instellen of hybride zoeken toepassen, waarbij zoeken op trefwoorden en vectorzoeken worden gecombineerd. In deze les gebruiken we hybride zoeken, een combinatie van vectorzoeken en zoeken op trefwoorden. We slaan onze gegevens op in een dataframe met kolommen voor de fragmenten en de embeddings.

### Vectorovereenkomst

De retriever doorzoekt de kennisdatabase op embeddings die dicht bij elkaar liggen — de naaste buren — omdat deze overeenkomen met vergelijkbare teksten. In dit scenario wordt de vraag van een gebruiker eerst omgezet in een embedding en vervolgens vergeleken met vergelijkbare embeddings. De meestgebruikte maatstaf om vectorovereenkomst te vergelijken is cosinusovereenkomst, die is gebaseerd op de hoek tussen twee vectoren.

Andere maatstaven voor overeenkomst zijn de Euclidische afstand, de rechte lijn tussen de eindpunten van vectoren, en het inwendig product, dat de som meet van de producten van overeenkomstige elementen in twee vectoren.

### Zoekindex

Voor het ophalen moeten we een zoekindex voor onze kennisbank maken. Een index slaat onze embeddings op en kan zelfs in een grote database snel de meest vergelijkbare fragmenten ophalen. We kunnen onze index lokaal maken met:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Resultaten opnieuw rangschikken

Nadat je de database hebt doorzocht, moet je de resultaten mogelijk sorteren op relevantie. Een LLM voor het opnieuw rangschikken gebruikt machine learning om de relevantie van zoekresultaten te verbeteren door ze van meest naar minst relevant te ordenen. Azure AI Search rangschikt resultaten automatisch opnieuw met een semantische herordener. Een voorbeeld van hoe het opnieuw rangschikken werkt met naaste buren:

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

## Alles samenbrengen

De laatste stap is onze LLM toevoegen, zodat we antwoorden krijgen die op onze gegevens zijn gebaseerd. We kunnen dit als volgt implementeren:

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

## Onze toepassing evalueren

### Evaluatiecriteria

- Kwaliteit van de gegeven antwoorden: controleer of ze natuurlijk, vloeiend en menselijk klinken

- Onderbouwing door de gegevens: beoordeel of het antwoord afkomstig is uit de aangeleverde documenten

- Relevantie: beoordeel of het antwoord overeenkomt met de gestelde vraag en daarop betrekking heeft

- Vloeiendheid - of het antwoord grammaticaal correct is

## Toepassingen van RAG (Retrieval Augmented Generation) en vectordatabases

Er zijn veel verschillende toepassingen waarbij RAG je app kan verbeteren, zoals:

- Vraag en antwoord: bedrijfsgegevens gebruiken als basis voor een chat waarmee medewerkers vragen kunnen stellen.

- Aanbevelingssystemen: hiermee kun je een systeem maken dat de waarden vindt die het meest op elkaar lijken, bijvoorbeeld voor films, restaurants en nog veel meer.

- Chatbotdiensten: je kunt de chatgeschiedenis opslaan en het gesprek personaliseren op basis van gebruikersgegevens.

- Afbeeldingen zoeken op basis van vector-embeddings, handig voor beeldherkenning en anomaliedetectie.

## Samenvatting

In deze les zijn de basisbeginselen van RAG behandeld, van het toevoegen van gegevens aan je toepassing tot het verwerken van een vraag en het genereren van een antwoord. Frameworks zoals Semantic Kernel en LangChain kunnen helpen bij het organiseren van ophaalpijplijnen. Als je toepassing een agent nodig heeft die bepaalt wanneer informatie wordt opgehaald of andere tools worden aangeroepen, ga dan verder met [Les 17: AI-agents bouwen](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), waarin Microsoft Agent Framework en Microsoft Foundry worden gebruikt.

## Opdracht

Om verder te leren over Retrieval Augmented Generation (RAG), kun je het volgende bouwen:

- Bouw een front-end voor de toepassing met het framework van je keuze

- Gebruik een framework, LangChain of Semantic Kernel, en bouw je toepassing opnieuw.

Gefeliciteerd met het voltooien van de les 👏.

## Je leertraject gaat verder

Bekijk na het voltooien van deze les onze [leercollectie over generatieve AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) om je kennis van generatieve AI verder uit te breiden!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->