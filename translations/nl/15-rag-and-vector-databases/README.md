# Retrieval Augmented Generation (RAG) en vectordatabases

[![Retrieval Augmented Generation (RAG) en vectordatabases](../../../translated_images/nl/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

In de les over zoektoepassingen hebben we kort geleerd hoe je je eigen gegevens kunt integreren in Large Language Models (LLM's). In deze les gaan we dieper in op de concepten van het onderbouwen van je gegevens in je LLM-toepassing, de werking van het proces en de methoden voor het opslaan van gegevens, waaronder zowel embeddings als tekst.

> **Video binnenkort beschikbaar**

## Inleiding

In deze les behandelen we het volgende:

- Een inleiding tot RAG, wat het is en waarom het wordt gebruikt in AI (kunstmatige intelligentie).

- Begrijpen wat vectordatabases zijn en er een maken voor onze toepassing.

- Een praktisch voorbeeld van hoe je RAG in een toepassing integreert.

## Leerdoelen

Na het voltooien van deze les kun je:

- Het belang van RAG voor het ophalen en verwerken van gegevens uitleggen.

- Een RAG-toepassing instellen en een LLM onderbouwen met je gegevens

- RAG en vectordatabases effectief integreren in LLM-toepassingen.

## Ons scenario: onze LLM's verbeteren met onze eigen gegevens

In deze les willen we onze eigen aantekeningen toevoegen aan de educatieve startup, zodat de chatbot meer informatie over de verschillende vakken kan ophalen. Met behulp van onze aantekeningen kunnen cursisten beter studeren en de verschillende onderwerpen begrijpen, waardoor ze zich gemakkelijker op hun examens kunnen voorbereiden. Voor ons scenario gebruiken we:

- `Azure OpenAI:` de LLM die we gebruiken om onze chatbot te maken

- `AI for beginners' lesson on Neural Networks`: dit zijn de gegevens waarmee we onze LLM onderbouwen

- `Azure AI Search` en `Azure Cosmos DB:` vectordatabase om onze gegevens op te slaan en een zoekindex te maken

Gebruikers kunnen oefentoetsen en flashcards om te herhalen maken op basis van hun aantekeningen en die aantekeningen samenvatten in beknopte overzichten. Laten we om te beginnen bekijken wat RAG is en hoe het werkt:

## Retrieval Augmented Generation (RAG)

Een door een LLM aangestuurde chatbot verwerkt gebruikersprompts om antwoorden te genereren. De chatbot is ontworpen om interactief te zijn en gaat met gebruikers in gesprek over uiteenlopende onderwerpen. De antwoorden zijn echter beperkt tot de geboden context en de gegevens waarop het model oorspronkelijk is getraind. De kennis van GPT-4 loopt bijvoorbeeld tot september 2021, wat betekent dat het model geen kennis heeft van gebeurtenissen die daarna hebben plaatsgevonden. Bovendien zijn vertrouwelijke gegevens, zoals persoonlijke aantekeningen of de producthandleiding van een bedrijf, niet opgenomen in de gegevens die worden gebruikt om LLM's te trainen.

### Hoe RAG-systemen (Retrieval Augmented Generation) werken

![tekening die laat zien hoe RAG-systemen werken](../../../translated_images/nl/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Stel dat je een chatbot wilt implementeren die toetsen maakt op basis van je aantekeningen. Dan moet je verbinding maken met de kennisbank. Dat is waar RAG uitkomst biedt. RAG-systemen werken als volgt:

- **Kennisbank:** Voordat deze documenten kunnen worden opgehaald, moeten ze worden opgenomen en voorbewerkt. Grote documenten worden doorgaans opgesplitst in kleinere delen, omgezet in tekstembeddings en opgeslagen in een database.

- **Gebruikersvraag:** de gebruiker stelt een vraag

- **Ophalen:** Wanneer een gebruiker een vraag stelt, haalt het embeddingmodel relevante informatie uit onze kennisbank op om meer context te bieden die aan de prompt wordt toegevoegd.

- **Verrijkte generatie:** de LLM verbetert zijn antwoord op basis van de opgehaalde gegevens. Hierdoor is het gegenereerde antwoord niet alleen gebaseerd op de trainingsgegevens, maar ook op relevante informatie uit de toegevoegde context. De opgehaalde gegevens verrijken de antwoorden van de LLM. De LLM geeft vervolgens antwoord op de vraag van de gebruiker.

![Diagram met de RAG-architectuur](../../../translated_images/nl/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG combineert een retriever met een generator: de query wordt omgezet in een vector en vergeleken met de documentindex om relevante tekstfragmenten te vinden. Deze fragmenten worden als context aan een LLM gegeven, die het antwoord genereert. De retriever en generator kunnen verschillende modellen gebruiken; voor RAG is geen encoder-decodertransformer vereist.

Twee manieren om RAG te implementeren volgens het voorgestelde artikel: [Retrieval-Augmented Generation for Knowledge intensive NLP (natural language processing software) Tasks](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst):

- **_RAG-Sequence_** gebruikt opgehaalde documenten om het best mogelijke antwoord op een gebruikersvraag te voorspellen

- **RAG-Token** gebruikt documenten om het volgende token te genereren en haalt die vervolgens op om de vraag van de gebruiker te beantwoorden

### Waarom zou je RAG-systemen gebruiken? 

- **Informatierijkdom:** zorgt ervoor dat tekstantwoorden actueel en up-to-date zijn. Daardoor worden de prestaties bij domeinspecifieke taken verbeterd door toegang tot de interne kennisbank.

- Vermindert verzinsels door **verifieerbare gegevens** in de kennisbank te gebruiken om context te bieden bij gebruikersvragen.

- Het is **kosteneffectief**, omdat het voordeliger is dan een LLM fine-tunen

## Een kennisbank maken

Onze toepassing is gebaseerd op onze persoonlijke gegevens, namelijk de les over neurale netwerken uit het curriculum AI for Beginners.

### Vectordatabases

Een vectordatabase is, in tegenstelling tot traditionele databases, een gespecialiseerde database die is ontworpen voor het opslaan, beheren en doorzoeken van vector-embeddings. De database slaat numerieke representaties van documenten op. Door gegevens om te zetten in numerieke embeddings kan ons AI-systeem de gegevens gemakkelijker begrijpen en verwerken.

Omdat LLM's een limiet hebben voor het aantal invoertokens, splitsen we documenten op in fragmenten voordat we ze omzetten in embeddings. Als je met grote documenten of lange teksten werkt, kun je die opdelen op basis van de queries die je verwacht. Je kunt tekst opdelen op zinsniveau of alinea-niveau. Omdat het opdelen betekenis ontleent aan de omringende woorden, kun je extra context aan een fragment toevoegen, bijvoorbeeld door de documenttitel toe te voegen of tekst vóór of na het fragment op te nemen. Je kunt de gegevens als volgt opdelen:

Enkele populaire vectordatabases zijn Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant en DeepLake. Je kunt met de volgende opdracht een Azure Cosmos DB-model maken met Azure CLI:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### Van tekst naar embeddings

Voordat we onze gegevens opslaan, moeten we ze omzetten in vector-embeddings. Als je met grote documenten of lange teksten werkt, kun je die opdelen op basis van de queries die je verwacht. Opdelen kan op zinsniveau of alinea-niveau. Omdat het opdelen betekenis ontleent aan de omringende woorden, kun je extra context aan een fragment toevoegen, bijvoorbeeld door de documenttitel toe te voegen of tekst vóór of na het fragment op te nemen. Je kunt de gegevens als volgt opdelen:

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

Nadat we de tekst in fragmenten hebben opgedeeld, kunnen we deze omzetten in embeddings met verschillende embeddingmodellen. Enkele modellen die je kunt gebruiken zijn word2vec, ada-002 van OpenAI, Azure Computer Vision en nog veel meer. Welk model je kiest, hangt af van de talen die je gebruikt, het type inhoud dat wordt gecodeerd (tekst/afbeeldingen/audio), de grootte van de invoer die het kan coderen en de lengte van de embeddinguitvoer.

Een voorbeeld van tekst die met het `text-embedding-ada-002`-model van OpenAI is omgezet in embeddings:
![een embedding van het woord kat](../../../translated_images/nl/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Ophalen en vectorzoeken

Wanneer een gebruiker een vraag stelt, zet de retriever deze met de query-encoder om in een vector. Vervolgens doorzoekt de retriever onze documentzoekindex op relevante vectoren in documenten die verband houden met de invoer. Daarna zet de retriever zowel de invoervector als de documentvectoren om in tekst en geeft deze door aan de LLM.

### Ophalen

Ophalen vindt plaats wanneer het systeem snel documenten uit de index probeert te vinden die aan de zoekcriteria voldoen. Het doel van de retriever is documenten op te halen die context bieden en de LLM onderbouwen met je gegevens.

Er zijn verschillende manieren om in onze database te zoeken, zoals:

- **Zoeken op trefwoord** - gebruikt voor tekstzoekopdrachten

- **Vectorzoeken** - zet documenten met behulp van embeddingmodellen om van tekst naar vectorrepresentaties, waardoor **semantisch zoeken** op basis van de betekenis van woorden mogelijk is. Documenten worden opgehaald door te zoeken naar de vectorrepresentaties die het dichtst bij de gebruikersvraag liggen.

- **Hybride** - een combinatie van zoeken op trefwoord en vectorzoeken.

Een probleem bij het ophalen ontstaat wanneer er geen vergelijkbaar antwoord op de query in de database staat. Het systeem geeft dan de beste informatie terug die het kan vinden. Je kunt echter technieken gebruiken zoals een maximale afstand voor relevantie instellen of hybride zoeken gebruiken, waarbij zoeken op trefwoord en vectorzoeken worden gecombineerd. In deze les gebruiken we hybride zoeken, een combinatie van vectorzoeken en zoeken op trefwoord. We slaan onze gegevens op in een dataframe met kolommen voor de fragmenten en de embeddings.

### Vectorovereenkomst

De retriever zoekt in de kennisbank naar embeddings die dicht bij elkaar liggen — de naaste buren — omdat die vergelijkbare teksten vertegenwoordigen. In dit scenario wordt een query van een gebruiker eerst omgezet in een embedding en vervolgens gekoppeld aan vergelijkbare embeddings. De meest gebruikte maatstaf om vectorovereenkomst te vergelijken is cosinusovereenkomst, die is gebaseerd op de hoek tussen twee vectoren.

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

### Herordenen

Nadat je de database hebt doorzocht, moet je de resultaten mogelijk sorteren op relevantie. Een reranking-LLM gebruikt machine learning om de relevantie van zoekresultaten te verbeteren door ze van meest naar minst relevant te ordenen. Met Azure AI Search wordt het herordenen automatisch voor je uitgevoerd met een semantische reranker. Een voorbeeld van hoe herordenen werkt met naaste buren:

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

### Optionele oefening: wijs vragen zonder ondersteunende tekstfragmenten af

De bovenstaande index gebruikt standaard de Euclidische afstand: **kleinere afstanden zijn beter**. `kneighbors` retourneert nog steeds de dichtstbijzijnde tekstfragmenten, zelfs wanneer geen ervan de vraag beantwoordt. Probeer een maximale afstand in te stellen voordat je die fragmenten gebruikt:

1. Maak een gelabelde kalibratieset met verschillende vragen die door de lesgegevens worden beantwoord, zoals "Welk type classificatie voert een perceptron uit?" en "Welke frameworks voor neurale netwerken worden besproken?", en verschillende vragen waarvoor bewust geen ondersteuning is, zoals "Wat is de hoofdstad van Japan?" en "Hoe bak ik desembrood?" Controleer de brontekstfragmenten om de labels te bevestigen.
2. Zet elke vraag met `create_embeddings` om in een embedding, voer een query uit op `nbrs.kneighbors([query_vector])` en noteer de dichtstbijzijnde afstand (`distances[0][0]`) naast het bijbehorende label. Vergelijk de afstanden en kies op basis van deze gelabelde voorbeelden een maximale afstand; de waarden kunnen overlappen, dus houd rekening met zowel ondersteunde vragen die worden afgewezen als niet-ondersteunde vragen die worden geaccepteerd.
3. Test de gekozen maximale afstand op afzonderlijke ondersteunde en niet-ondersteunde vragen die niet voor de kalibratie zijn gebruikt. Controleer de opgehaalde tekstfragmenten en vergelijk de beslissingen met de labels. Als de resultaten tegenvallen, pas dan de kalibratieset aan en evalueer opnieuw met nieuwe, achtergehouden vragen.
4. Breid de onderstaande chatbot uit door elke geretourneerde afstand aan de bijbehorende index te koppelen en alleen fragmenten op te nemen waarvan de afstand **kleiner dan of gelijk aan** je maximum is. Als geen enkel fragment aan de voorwaarde voldoet, retourneer dan een melding zoals "Er is onvoldoende bewijs in de opgegeven documenten om deze vraag te beantwoorden." voordat je het model aanroept. Gebruik anders alleen de fragmenten die aan de voorwaarde voldoen als context.

Afstand is een heuristiek, geen bewijs dat een tekstfragment een vraag beantwoordt. Kalibreer het maximum opnieuw als het corpus of de embeddings veranderen; gebruik geen drempelwaarde van een andere afstands- of overeenkomstmaatstaf.

## Alles samenbrengen

De laatste stap is onze LLM aan het geheel toe te voegen, zodat we antwoorden krijgen die op onze gegevens zijn gebaseerd. We kunnen dit als volgt implementeren:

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

### Evaluatiemaatstaven

- Kwaliteit van de gegeven antwoorden: controleren of ze natuurlijk, vloeiend en menselijk klinken

- Onderbouwing met gegevens: evalueren of het antwoord afkomstig is uit de aangeleverde documenten

- Relevantie: evalueren of het antwoord overeenkomt met en verband houdt met de gestelde vraag

- Vloeiendheid - controleren of het antwoord grammaticaal klopt

## Toepassingen van RAG (Retrieval Augmented Generation) en vectordatabases

Er zijn veel verschillende toepassingen waarin RAG je app kan verbeteren, zoals:

- Vragen en antwoorden: je bedrijfsgegevens gebruiken als onderbouwing voor een chat waarmee werknemers vragen kunnen stellen.

- Aanbevelingssystemen: systemen maken die de meest vergelijkbare waarden koppelen, bijvoorbeeld films, restaurants en nog veel meer.

- Chatbotdiensten: chatgeschiedenis opslaan en het gesprek personaliseren op basis van gebruikersgegevens.

- Afbeeldingen zoeken op basis van vector-embeddings, handig voor beeldherkenning en anomaliedetectie.

## Samenvatting

In deze les zijn de basisprincipes van RAG behandeld, van het toevoegen van gegevens aan je toepassing tot het verwerken van een query en het genereren van een antwoord. Frameworks zoals Semantic Kernel en LangChain kunnen helpen bij het organiseren van retrieval-pipelines. Als je toepassing een agent nodig heeft die kan bepalen wanneer informatie moet worden opgehaald of andere tools moeten worden aangeroepen, ga dan verder met [Les 17: AI-agents bouwen](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), waarin Microsoft Agent Framework en Microsoft Foundry worden gebruikt.

## Opdracht

Om verder te leren over Retrieval Augmented Generation (RAG), kun je het volgende bouwen:

- Een front-end voor de toepassing bouwen met een framework naar keuze

- Een framework gebruiken, LangChain of Semantic Kernel, en je toepassing opnieuw maken.

Gefeliciteerd met het voltooien van de les 👏.

## Leren houdt hier niet op, vervolg je reis

Bekijk na het voltooien van deze les onze [Leercollectie over generatieve AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) om je kennis van generatieve AI verder uit te breiden!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->