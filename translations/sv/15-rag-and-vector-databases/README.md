# Retrieval Augmented Generation (RAG) och vektordatabaser

[![Retrieval Augmented Generation (RAG) och vektordatabaser](../../../translated_images/sv/15-lesson-banner.ac49e59506175d4f.webp)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

I lektionen om sökapplikationer lärde vi oss kort hur man integrerar egen data i stora språkmodeller (LLM). I denna lektion kommer vi att fördjupa oss i begreppen kring att förankra din data i din LLM-applikation, processen bakom och metoderna för att lagra data, inklusive både inbäddningar och text.

> **Video kommer snart**

## Introduktion

I denna lektion kommer vi att gå igenom följande:

- En introduktion till RAG, vad det är och varför det används inom AI (artificiell intelligens).

- Förståelse för vad vektordatabaser är och hur man skapar en för vår applikation.

- Ett praktiskt exempel på hur man integrerar RAG i en applikation.

## Inlärningsmål

Efter att ha genomfört denna lektion kommer du att kunna:

- Förklara betydelsen av RAG vid datahämtning och databearbetning.

- Konfigurera ett RAG-program och förankra en LLM i dina data

- Integrera effektivt RAG och vektordatabaser i LLM-applikationer.

## Vårt scenario: förbättra våra LLMs med vår egen data

För denna lektion vill vi lägga till våra egna anteckningar i utbildningsstartupen, vilket gör att chatbotten kan få mer information om olika ämnen. Med hjälp av anteckningarna kan elever studera bättre och förstå olika ämnen, vilket gör det lättare att repetera inför prov. För att skapa vårt scenario kommer vi att använda:

- `Azure OpenAI:` LLM vi kommer använda för att skapa vår chatbot

- `AI for beginners' lesson on Neural Networks`: detta kommer vara datan vi förankrar vår LLM på

- `Azure AI Search` och `Azure Cosmos DB:` vektordatabas för att lagra vår data och skapa ett sökindex

Användare kommer att kunna skapa övningsquiz och repetitionskort utifrån sina anteckningar och sammanfatta anteckningarna i kortfattade översikter. För att komma igång ska vi titta på vad RAG är och hur det fungerar:

## Retrieval Augmented Generation (RAG)

En LLM-driven chatbot bearbetar användarfrågor för att generera svar. Den är designad för att vara interaktiv och engagera sig med användare inom en mängd olika ämnen. Dock är dess svar begränsade till den kontext som tillhandahålls och dess grundläggande träningsdata. Till exempel är GPT-4:s kunskapsavgränsning i september 2021, vilket innebär att den saknar kunskap om händelser efter denna tidpunkt. Dessutom inkluderar inte den data som används för att träna LLM:er konfidentiell information såsom personliga anteckningar eller företagets produktmanual.

### Hur RAG (Retrieval Augmented Generation) fungerar

![ritning som visar hur RAG fungerar](../../../translated_images/sv/how-rag-works.f5d0ff63942bd3a6.webp)

Anta att du vill distribuera en chatbot som skapar quiz från dina anteckningar, då behöver du en koppling till kunskapsbasen. Det är här RAG kommer till undsättning. RAG fungerar på följande sätt:

- **Kunskapsbas:** Innan hämtning måste dessa dokument bearbetas och förbehandlas, vanligtvis genom att dela upp stora dokument i mindre delar, omvandla dem till textinbäddningar och lagra dem i en databas.

- **Användarfråga:** användaren ställer en fråga

- **Hämtning:** När en användare ställer en fråga hämtar inbäddningsmodellen relevant information från vår kunskapsbas för att tillhandahålla mer kontext som inkluderas i prompten.

- **Förstärkt generering:** LLM förbättrar sitt svar baserat på den hämtade datan. Det gör att svaret inte bara bygger på förtränad data utan även relevant information från tillagd kontext. Den hämtade datan används för att förstärka LLM:s svar. LLM returnerar sedan ett svar på användarens fråga.

![Diagram som visar RAG-arkitektur](../../../translated_images/sv/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG kombinerar en retriever med en generator: frågan omvandlas till en vektor, matchas mot dokumentindexet för att hitta relevanta textstycken, och dessa stycken tillhandahålls som kontext till en LLM, som genererar svaret. Retrievern och generatorn kan använda olika modeller; RAG kräver inte en encoder-decoder-transformer.

Två tillvägagångssätt vid implementering av RAG enligt det föreslagna papperet: [Retrieval-Augmented Generation for Knowledge intensive NLP (natural language processing software) Tasks](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst) är:

- **_RAG-Sequence_** använder hämtade dokument för att förutsäga det bästa möjliga svaret på en användarfråga

- **RAG-Token** använder dokument för att generera nästa token, sedan hämtar de för att svara på användarens fråga

### Varför skulle man använda RAG? 

- **Informationsrikedom:** säkerställer att textsvar är uppdaterade och aktuella. Det förbättrar därför prestanda i domänspecifika uppgifter genom att få tillgång till den interna kunskapsbasen.

- Minskar fabrikation genom att använda **verifierbar data** i kunskapsbasen för att ge kontext till användarfrågor.

- Det är **kostnadseffektivt** eftersom det är billigare jämfört med att finjustera en LLM

## Skapa en kunskapsbas

Vår applikation bygger på våra personuppgifter, det vill säga lektionen om neurala nätverk i kursplanen AI for Beginners.

### Vektordatabaser

En vektordatabas är till skillnad från traditionella databaser en specialiserad databas designad för att lagra, hantera och söka inbäddade vektorer. Den lagrar numeriska representationer av dokument. Att bryta ner data till numeriska inbäddningar gör det enklare för vårt AI-system att förstå och bearbeta datan.

Eftersom LLM:er har en gräns för antalet indatatoken delar vi upp dokument i segment innan vi bäddar in dem. När en användare ställer en fråga identifierar de inbäddningar som liknar frågan mest de relevanta textsegmenten, som returneras tillsammans med prompten. Segmentering minskar också antalet token som skickas till LLM:en och kan därför sänka kostnaderna.

Några populära vektordatabaser inkluderar Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant och DeepLake. Du kan skapa en Azure Cosmos DB-modell med Azure CLI med följande kommando:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### Från text till inbäddningar

Innan vi lagrar vår data måste vi konvertera den till vektorinbäddningar innan den lagras i databasen. Om du arbetar med stora dokument eller långa texter kan du dela upp dem baserat på de frågor du förväntar dig. Uppdelning kan göras på meningsnivå eller på styckesnivå. Eftersom avdelning hämtar betydelser från orden runt dem kan du lägga till annan kontext till en del, till exempel dokumenttiteln eller inkludera text före eller efter delen. Du kan dela upp datan på följande sätt:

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

    # Om den sista biten inte nådde minimilängden, lägg till den ändå
    if current_chunk:
        chunks.append(' '.join(current_chunk))

    return chunks
```

När datan är uppdelad kan vi sedan bädda in vår text med olika inbäddningsmodeller. Några modeller du kan använda inkluderar: word2vec, ada-002 från OpenAI, Azure Computer Vision och många fler. Att välja modell beror på vilka språk du använder, typen av innehåll som kodas (text/bilder/ljud), storleken på indata den kan koda och längden på inbäddningsutgången.

Ett exempel på inbäddad text med OpenAIs `text-embedding-ada-002` modell är:
![en inbäddning av ordet katt](../../../translated_images/sv/cat.74cbd7946bc9ca38.webp)

## Hämtning och vektorsökning

När en användare ställer en fråga konverterar hämtaren den till en vektor med hjälp av fråge-kodaren, sedan söker den igenom vårt dokument-sökindex efter relevanta vektorer i dokumentet som är relaterade till indata. När det är klart konverteras både ingångsvektorn och dokumentvektorerna till text och skickas genom LLM.

### Hämtning

Hämtning sker när systemet försöker snabbt hitta dokument från indexet som uppfyller sökkriterierna. Målet för hämtaren är att få dokument som används för att ge kontext och förankra LLM på din data.

Det finns flera sätt att göra sökningar i vår databas såsom:

- **Nyckelordssökning** - används för textsökningar

- **Vektorsökning** - konverterar dokument från text till vektorrepresentationer med hjälp av inbäddningsmodeller, vilket tillåter en **semantisk sökning** baserad på ordens betydelse. Hämtning görs genom att fråga dokument vars vektorrepresentationer är närmast användarens fråga.

- **Hybrid** - en kombination av både nyckelords- och vektorsökning.

En utmaning med hämtning uppstår när det inte finns något liknande svar på frågan i databasen, systemet returnerar då den bästa information som finns tillgänglig, men du kan använda taktiker som att sätta maxavstånd för relevans eller använda hybrid sökning som kombinerar både nyckelord och vektorsökning. I denna lektion kommer vi att använda hybrid sökning, en kombination av både vektor- och nyckelordssökning. Vi lagrar vår data i en dataframe med kolumner som innehåller bitarna samt inbäddningarna.

### Vektorsimilaritet

Hämtaren söker igenom kunskapsdatabasen efter inbäddningar som ligger nära varandra – de närmaste grannarna – eftersom de representerar liknande texter. I det här scenariot bäddas en användares fråga först in och matchas sedan med liknande inbäddningar. Det vanligaste måttet för att jämföra vektorers likhet är cosinuslikhet, som baseras på vinkeln mellan två vektorer.

Andra mått vi kan använda för att mäta likhet är euklidiskt avstånd, som är den raka linjen mellan vektorernas ändpunkter, och skalärprodukt, som mäter summan av produkterna av motsvarande element i två vektorer.

### Sökindex

När hämtning görs behöver vi bygga ett sökindex för vår kunskapsbas innan vi utför sökning. Ett index lagrar våra inbäddningar och kan snabbt hämta de mest liknande delarna även i en stor databas. Vi kan skapa vårt index lokalt med:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Skapa sökindexet
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# För att söka i indexet kan du använda metoden kneighbors
distances, indices = nbrs.kneighbors(embeddings)
```

### Omdömande (Re-ranking)

När du har frågat databasen kan det vara nödvändigt att sortera resultaten från mest relevanta. En omdömande LLM använder maskininlärning för att förbättra relevansen av sökresultaten genom att ordna dem från mest relevanta. Med Azure AI Search görs omdömande automatiskt åt dig med en semantisk omdömare. Ett exempel på hur om­dömning fungerar med närmaste grannar:

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

### Valfri övning: avvisa frågor utan stödjande textpassager

Indexet ovan använder det euklidiska standardavståndet: **mindre avstånd är bättre**. `kneighbors` returnerar fortfarande de närmaste avsnitten även när inget av dem besvarar frågan. Prova att ställa in ett maximalt avstånd innan du använder dessa avsnitt:

1. Skapa en etiketterad kalibreringsuppsättning med flera frågor som kan besvaras med lektionens data, till exempel ”Vilken typ av klassificering utför en perceptron?” och ”Vilka ramverk för neurala nätverk diskuteras?”, och flera avsiktligt frågor utan stöd i materialet, till exempel ”Vad är Japans huvudstad?” och ”Hur bakar jag surdegsbröd?” Kontrollera källavsnitten för att bekräfta etiketterna.
2. Bädda in varje fråga med `create_embeddings`, gör en sökning med `nbrs.kneighbors([query_vector])` och registrera det närmaste avståndet (`distances[0][0]`) tillsammans med etiketten. Jämför avstånden och välj ett högsta värde utifrån dessa etiketterade exempel; det kan finnas överlappning, så ta hänsyn till både frågor som har stöd i materialet men avvisas och frågor som saknar stöd men godtas.
3. Testa det valda högsta värdet på separata frågor med och utan stöd i materialet som inte användes för kalibreringen. Granska de hämtade avsnitten och jämför besluten med etiketterna. Om resultaten är dåliga kan du se över kalibreringsuppsättningen och utvärdera igen med nya frågor som hållits utanför kalibreringen.
4. Som en utökning av chatboten nedan kan du koppla varje returnerat avstånd till dess index och endast inkludera segment vars avstånd är **mindre än eller lika med** ditt högsta värde. Om inget segment klarar villkoret ska du returnera ett meddelande som ”Det finns inte tillräckligt med belägg i de tillhandahållna dokumenten för att besvara den här frågan.” innan du anropar modellen. Använd annars endast de segment som klarar villkoret som kontext.

Avstånd är en heuristik, inte ett bevis för att ett textavsnitt besvarar en fråga. Kalibrera om maxgränsen om korpusen eller inbäddningarna ändras; återanvänd inte en tröskel från ett annat avstånds- eller likhetsmått.

## Att sammanföra allt

Det sista steget är att lägga till vår LLM i mixen för att kunna få svar som är förankrade i vår data. Vi kan implementera det enligt följande:

```python
user_input = "what is a perceptron?"

def chatbot(user_input):
    # Konvertera frågan till en frågevektor
    query_vector = create_embeddings(user_input)

    # Hitta de mest liknande dokumenten
    distances, indices = nbrs.kneighbors([query_vector])

    # lägg till dokument till frågan för att ge kontext
    history = []
    for index in indices[0]:
        history.append(flattened_df['chunks'].iloc[index])

    # kombinera historiken och användarinmatningen
    history.append(user_input)

    # skapa ett meddelandeobjekt
    messages=[
        {"role": "system", "content": "You are an AI assistant that helps with AI questions."},
        {"role": "user", "content": "\n\n".join(history) }
    ]

    # använd Responses API för att generera ett svar
    response = client.responses.create(
        model="gpt-5-mini",
        max_output_tokens=800,
        input=messages,
        store=False,
    )

    return response.output_text

chatbot(user_input)
```

## Utvärdera vår applikation

### Utvärderingsmått

- Kvaliteten på de svar som ges, att det låter naturligt, flytande och människoliknande

- Förankring i datan: utvärdera om svaret kommer från de angivna dokumenten

- Relevans: utvärdera om svaret stämmer och är relaterat till den ställda frågan

- Flyt - om svaret är grammatiskt korrekt

## Användningsområden för att använda RAG (Retrieval Augmented Generation) och vektordatabaser

Det finns många olika användningsfall där RAG kan förbättra din app, till exempel:

- Frågor och svar: förankra ditt företagsdata i en chatt som anställda kan använda för att ställa frågor.

- Rekommendationssystem: där du kan skapa ett system som matchar mest liknande värden t.ex. filmer, restauranger och mycket mer.

- Chatbottjänster: du kan lagra chatt-historik och personalisera konversationen baserat på användardata.

- Bildsökning baserat på vektorinbäddningar, användbart vid bildigenkänning och avvikelsedetektering.

## Sammanfattning

Den här lektionen gick igenom grunderna i RAG, från att lägga till data i ditt program till att bearbeta en fråga och generera ett svar. Ramverk som Semantic Kernel och LangChain kan hjälpa till att organisera hämtningspipelines. Om ditt program behöver en agent som väljer när information ska hämtas eller andra verktyg anropas, fortsätt med [Lektion 17: Bygga AI-agenter](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), som använder Microsoft Agent Framework och Microsoft Foundry.

## Uppgift

För att fortsätta din inlärning av Retrieval Augmented Generation (RAG) kan du bygga:

- Skapa ett gränssnitt för applikationen med valfritt ramverk

- Använd ett ramverk, antingen LangChain eller Semantic Kernel, och återskapa din applikation.

Grattis till att ha slutfört lektionen 👏.

## Lärandet slutar inte här, fortsätt resan

Efter att ha slutfört denna lektion, kolla in vår [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) för att fortsätta öka din kunskap inom Generativ AI!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->