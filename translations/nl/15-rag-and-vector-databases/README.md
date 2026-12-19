# Retrieval Augmented Generation (RAG) en vectordatabases

[![Retrieval Augmented Generation (RAG) en vectordatabases](../../../translated_images/nl/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

In de les over zoektoepassingen hebben we kort geleerd hoe je je eigen gegevens kunt integreren in grote taalmodellen (LLM's). In deze les gaan we dieper in op het verankeren van je gegevens in je LLM-toepassing, de werking van dit proces en de methoden om gegevens op te slaan, waaronder embeddings en tekst.

> **Video volgt binnenkort**

## Inleiding

In deze les behandelen we het volgende:

- Een inleiding tot RAG: wat het is en waarom het wordt gebruikt in AI (kunstmatige intelligentie).

- Begrijpen wat vectordatabases zijn en er een maken voor onze toepassing.

- Een praktisch voorbeeld van hoe je RAG in een toepassing integreert.

## Leerdoelen

Na het voltooien van deze les kun je:

- Het belang van RAG voor het ophalen en verwerken van gegevens uitleggen.

- Een RAG-toepassing opzetten en een LLM verankeren met je gegevens

- RAG en vectordatabases effectief integreren in LLM-toepassingen.

## Ons scenario: onze LLM's uitbreiden met onze eigen gegevens

In deze les willen we onze eigen aantekeningen toevoegen aan de educatieve startup, zodat de chatbot meer informatie kan geven over de verschillende onderwerpen. Met behulp van onze aantekeningen kunnen cursisten beter studeren en de verschillende onderwerpen begrijpen, zodat ze zich gemakkelijker op hun examens kunnen voorbereiden. Voor ons scenario gebruiken we:

- `Azure OpenAI:` de LLM waarmee we onze chatbot maken

- `AI for beginners' lesson on Neural Networks`: dit zijn de gegevens waarmee we onze LLM verankeren

- `Azure AI Search` en `Azure Cosmos DB:` een vectordatabase om onze gegevens op te slaan en een zoekindex te maken

Gebruikers kunnen oefentoetsen en flashcards om mee te leren maken op basis van hun aantekeningen, en die samenvatten tot beknopte overzichten. Laten we om te beginnen bekijken wat RAG is en hoe het werkt:

## Retrieval Augmented Generation (RAG)

Een chatbot op basis van een LLM verwerkt gebruikersprompts om antwoorden te genereren. De chatbot is ontworpen om interactief te zijn en met gebruikers in gesprek te gaan over uiteenlopende onderwerpen. De antwoorden zijn echter beperkt tot de gegeven context en de gegevens waarop het model is getraind. Zo is de kennis van GPT-4 bijvoorbeeld beperkt tot september 2021. Het model weet dus niets over gebeurtenissen die daarna hebben plaatsgevonden. Bovendien bevatten de gegevens waarmee LLM's worden getraind geen vertrouwelijke informatie, zoals persoonlijke aantekeningen of de producthandleiding van een bedrijf.

### Hoe werken (Retrieval Augmented Generation-systemen) ?

![tekening die laat zien hoe RAG-systemen werken](../../../translated_images/nl/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Stel dat je een chatbot wilt implementeren die toetsen maakt op basis van je aantekeningen. Daarvoor moet de chatbot toegang hebben tot de kennisbank. RAG biedt hier uitkomst. RAG werkt als volgt:

- **Kennisbank:** Voordat deze documenten kunnen worden opgehaald, moeten ze worden opgenomen en voorbewerkt. Grote documenten worden doorgaans opgesplitst in kleinere fragmenten, omgezet in tekstembeddings en opgeslagen in een database.

- **Gebruikersvraag:** de gebruiker stelt een vraag

- **Ophalen:** Wanneer een gebruiker een vraag stelt, haalt het embeddingmodel relevante informatie uit onze kennisbank op. Die informatie biedt extra context die in de prompt wordt opgenomen.

- **Generatie met extra context:** De LLM verbetert het antwoord op basis van de opgehaalde gegevens. Daardoor is het gegenereerde antwoord niet alleen gebaseerd op de trainingsgegevens, maar ook op relevante informatie uit de toegevoegde context. De opgehaalde gegevens vullen de antwoorden van de LLM aan. Vervolgens beantwoordt de LLM de vraag van de gebruiker.

![Diagram dat de RAG-architectuur toont](../../../translated_images/nl/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG combineert een retriever met een generator: de vraag wordt omgezet in een vector en vergeleken met de documentindex om relevante tekstfragmenten te vinden. Deze fragmenten worden als context aan een LLM aangeboden, die het antwoord genereert. De retriever en generator kunnen verschillende modellen gebruiken; voor RAG is geen encoder-decodertransformer vereist.

Volgens het voorgestelde artikel zijn er twee manieren om RAG te implementeren: [Retrieval-Augmented Generation for Knowledge-intensive NLP (software voor natuurlijke taalverwerking) taken](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst) zijn:

- **_RAG-Sequence_** opgehaalde documenten gebruiken om het best mogelijke antwoord op een gebruikersvraag te voorspellen

- **RAG-Token** documenten gebruiken om het volgende token te genereren en ze vervolgens ophalen om de vraag van de gebruiker te beantwoorden

### Waarom zou je RAG gebruiken? 

- **Informatierijkdom:** zorgt ervoor dat tekstuele antwoorden actueel en up-to-date zijn. Daardoor worden de prestaties bij domeinspecifieke taken verbeterd, doordat de interne kennisbank wordt geraadpleegd.

- Vermindert verzinsels door gebruik te maken van **verifieerbare gegevens** in de kennisbank om context te bieden bij gebruikersvragen.

- Het is **kosteneffectief** omdat het goedkoper is dan een LLM finetunen

## Een kennisbank maken

Onze toepassing is gebaseerd op onze persoonlijke gegevens, namelijk de les over neurale netwerken uit het curriculum AI for Beginners.

### Vectordatabases

In tegenstelling tot traditionele databases is een vectordatabase speciaal ontworpen om vector-embeddings op te slaan, te beheren en te doorzoeken. De database slaat numerieke representaties van documenten op. Door gegevens om te zetten in numerieke embeddings kan ons AI-systeem de gegevens gemakkelijker begrijpen en verwerken.

Omdat LLM's een limiet hebben voor het aantal invoertokens, splitsen we documenten vóór het maken van embeddings op in fragmenten. Wanneer een gebruiker een vraag stelt, worden de tekstfragmenten die het meest overeenkomen met de embeddings van de vraag gevonden en samen met de prompt teruggegeven. Het opdelen in fragmenten vermindert ook het aantal tokens dat naar de LLM wordt gestuurd en kan zo de kosten verlagen.

Enkele populaire vectordatabases zijn Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant en DeepLake. Je kunt met Azure CLI een Azure Cosmos DB-model maken met de volgende opdracht:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### Van tekst naar embeddings

Voordat we onze gegevens opslaan, moeten we ze omzetten naar vector-embeddings. Werk je met grote documenten of lange teksten, dan kun je die opdelen in fragmenten op basis van de vragen die je verwacht. Je kunt tekst opdelen op zinsniveau of op alineaniveau. Omdat de betekenis van een fragment mede wordt bepaald door de omringende woorden, kun je extra context toevoegen, bijvoorbeeld door de documenttitel toe te voegen of tekst vóór of na het fragment op te nemen. Je kunt de gegevens als volgt opdelen:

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

Nadat we de tekst in fragmenten hebben opgedeeld, kunnen we er embeddings van maken met verschillende embeddingmodellen. Je kunt onder meer de volgende modellen gebruiken: word2vec, ada-002 van OpenAI, Azure Computer Vision en vele andere. Welk model je kiest, hangt af van de talen die je gebruikt en het type inhoud dat wordt gecodeerd (tekst/afbeeldingen/audio), de grootte van de invoer die het kan coderen en de lengte van de embedding-uitvoer.

Een voorbeeld van tekst waarvan met OpenAI's `text-embedding-ada-002` model een embedding is gemaakt:
![een embedding van het woord kat](../../../translated_images/nl/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Ophalen en vectorzoeken

Wanneer een gebruiker een vraag stelt, zet de retriever die met de query-encoder om in een vector. Vervolgens doorzoekt de retriever onze documentindex op relevante vectors in documenten die verband houden met de invoer. Daarna zet de retriever zowel de invoervector als de documentvectors om naar tekst en geeft die door aan de LLM.

### Ophalen

Bij het ophalen probeert het systeem snel documenten uit de index te vinden die aan de zoekcriteria voldoen. Het doel van de retriever is om documenten te vinden die context bieden en de LLM op jouw gegevens baseren.

Er zijn verschillende manieren om in onze database te zoeken, zoals:

- **Zoeken op trefwoorden** - voor zoekopdrachten in tekst

- **Vectorzoeken** - zet documenten met embeddingmodellen om van tekst naar vectorrepresentaties, zodat je kunt zoeken op **semantische betekenis** van woorden. De documenten met vectorrepresentaties die het dichtst bij de gebruikersvraag liggen, worden opgehaald.

- **Hybride zoeken** - een combinatie van zoeken op trefwoorden en vectorzoeken.

Een uitdaging bij het ophalen van gegevens is dat er mogelijk geen vergelijkbaar antwoord op de vraag in de database staat. Het systeem geeft dan de beste informatie terug die het kan vinden. Je kunt dit aanpakken door bijvoorbeeld een maximale afstand voor relevantie in te stellen of hybride zoeken te gebruiken, een combinatie van zoeken op trefwoorden en vectorzoeken. In deze les gebruiken we hybride zoeken. We slaan onze gegevens op in een dataframe met kolommen voor de tekstfragmenten en de embeddings.

### Vectorsimilariteit

De retriever zoekt in de kennisbank naar embeddings die dicht bij elkaar liggen, oftewel de naaste buren, omdat die overeenkomen met vergelijkbare teksten. In dit scenario wordt de vraag van een gebruiker eerst omgezet in een embedding en vervolgens gekoppeld aan vergelijkbare embeddings. De meest gebruikte maatstaf om vectorsimilariteit te vergelijken is cosinussimilariteit, die is gebaseerd op de hoek tussen twee vectoren.

Andere maatstaven voor similariteit zijn onder meer de Euclidische afstand, de rechte lijn tussen de uiteinden van vectoren, en het inwendig product, dat de som berekent van de producten van overeenkomstige elementen in twee vectoren.

### Zoekindex

Voordat we gegevens kunnen ophalen, moeten we een zoekindex voor onze kennisbank maken. Een index slaat onze embeddings op en kan zelfs in een grote database snel de meest vergelijkbare fragmenten ophalen. We kunnen onze index lokaal maken met:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Herschikken

Nadat je de database hebt doorzocht, wil je de resultaten mogelijk sorteren op relevantie. Een LLM voor het herschikken gebruikt machine learning om de relevantie van zoekresultaten te verbeteren door de meest relevante resultaten bovenaan te zetten. In Azure AI Search gebeurt het herschikken automatisch met een semantische herschikker. Hieronder zie je een voorbeeld van hoe herschikken werkt met naaste buren:

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

### Optionele oefening: wijs vragen zonder ondersteunende passages af

De bovenstaande index gebruikt standaard de Euclidische afstand: **kleinere afstanden zijn beter**. `kneighbors` maar geeft nog steeds de dichtstbijzijnde passages terug, zelfs als geen ervan de vraag beantwoordt. Stel een maximale afstand in voordat je deze passages gebruikt:

1. Maak een gelabelde kalibratieset met verschillende vragen die door de lesgegevens worden beantwoord, zoals "Welke classificatie voert een perceptron uit?" en "Welke neurale-netwerkframeworks worden besproken?", en verschillende vragen waarvoor bewust geen ondersteuning aanwezig is, zoals "Wat is de hoofdstad van Japan?" en "Hoe bak ik zuurdesembrood?" Controleer de bronpassages om te bevestigen dat de labels kloppen.
2. Maak van elke vraag een embedding met `create_embeddings`, query `nbrs.kneighbors([query_vector])`, en noteer de dichtstbijzijnde afstand (`distances[0][0]`) samen met het label. Vergelijk de afstanden en kies een maximum op basis van deze gelabelde voorbeelden. Er kan overlap zijn, dus houd rekening met zowel ondersteunde vragen die worden afgewezen als niet-ondersteunde vragen die worden geaccepteerd.
3. Test het gekozen maximum met afzonderlijke ondersteunde en niet-ondersteunde vragen die niet voor de kalibratie zijn gebruikt. Bekijk de opgehaalde passages en vergelijk de beslissingen met de labels. Zijn de resultaten niet goed, stel dan de kalibratieset opnieuw samen en evalueer opnieuw met nieuwe, achtergehouden vragen.
4. Als uitbreiding op de onderstaande chatbot koppel je elke geretourneerde afstand aan de bijbehorende index en neem je alleen fragmenten op waarvan de afstand **kleiner dan of gelijk aan** je maximum is. Als geen enkel fragment hieraan voldoet, geef dan een bericht terug zoals "Er is onvoldoende bewijs in de verstrekte documenten om deze vraag te beantwoorden." voordat je het model aanroept. Gebruik anders alleen de fragmenten die aan de voorwaarde voldoen als context.

Afstand is een vuistregel, geen bewijs dat een passage een vraag beantwoordt. Kalibreer het maximum opnieuw als het corpus of de embeddings veranderen; gebruik geen drempelwaarde van een andere afstands- of similariteitsmaatstaf.

## Alles samenbrengen

De laatste stap is om onze LLM toe te voegen, zodat we antwoorden krijgen die op onze gegevens zijn gebaseerd. We kunnen dit als volgt implementeren:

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

## Onze toepassing evalueren

### Evaluatiemaatstaven

- De kwaliteit van de gegeven antwoorden: nagaan of ze natuurlijk, vloeiend en menselijk klinken

- De onderbouwing door gegevens: nagaan of het antwoord afkomstig is uit de aangeleverde documenten

- Relevantie: nagaan of het antwoord aansluit op de gestelde vraag

- Vloeiendheid: nagaan of het antwoord grammaticaal klopt

## Toepassingen van RAG (Retrieval Augmented Generation) en vectordatabases

Er zijn veel verschillende toepassingen waarin RAG je app kan verbeteren, zoals:

- Vraag en antwoord: je bedrijfsgegevens gebruiken als basis voor een chatfunctie waarmee werknemers vragen kunnen stellen.

- Aanbevelingssystemen: hiermee kun je een systeem maken dat de meest vergelijkbare items vindt, zoals films, restaurants en nog veel meer.

- Chatbotdiensten: je kunt de chatgeschiedenis opslaan en het gesprek personaliseren op basis van gebruikersgegevens.

- Afbeeldingen zoeken op basis van vector-embeddings, nuttig voor beeldherkenning en anomaliedetectie.

## Samenvatting

In deze les hebben we de basisbeginselen van RAG behandeld, van het toevoegen van gegevens aan je toepassing tot het verwerken van een vraag en het genereren van een antwoord. Frameworks zoals Semantic Kernel en LangChain kunnen helpen bij het organiseren van retrieval-pipelines. Heeft je toepassing een agent nodig die bepaalt wanneer informatie moet worden opgehaald of andere tools moeten worden aangeroepen? Ga dan verder met [Les 17: AI-agents bouwen](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), waarin Microsoft Agent Framework en Microsoft Foundry worden gebruikt.

## Opdracht

Om verder te leren over Retrieval Augmented Generation (RAG) kun je het volgende bouwen:

- Bouw een front-end voor de toepassing met een framework naar keuze

- Gebruik een framework, zoals LangChain of Semantic Kernel, en maak je toepassing opnieuw.

Gefeliciteerd met het voltooien van de les 👏.

## Je leertraject houdt hier niet op; vervolg je reis

Bekijk na het voltooien van deze les onze [collectie over generatieve AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) om je kennis van generatieve AI verder uit te breiden!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->