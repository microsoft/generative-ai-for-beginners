# Generering med förstärkt hämtning (RAG) och vektordatabaser

[![Generering med förstärkt hämtning (RAG) och vektordatabaser](../../../translated_images/sv/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

I lektionen om sökapplikationer lärde vi oss kort hur man integrerar egna data i stora språkmodeller (LLM:er). I den här lektionen går vi djupare in på hur du förankrar dina data i din LLM-applikation, hur processen fungerar och vilka metoder som finns för att lagra data, inklusive både inbäddningar och text.

> **Video kommer snart**

## Introduktion

I den här lektionen går vi igenom följande:

- En introduktion till RAG, vad det är och varför det används inom AI (artificiell intelligens).

- Förstå vad vektordatabaser är och skapa en för vår applikation.

- Ett praktiskt exempel på hur man integrerar RAG i en applikation.

## Lärandemål

När du har slutfört den här lektionen kan du:

- Förklara vilken betydelse RAG har för datahämtning och databearbetning.

- Konfigurera en RAG-applikation och förankra en LLM med dina data

- Integrera RAG och vektordatabaser effektivt i LLM-applikationer.

## Vårt scenario: förbättra våra LLM:er med egna data

I den här lektionen vill vi lägga till våra egna anteckningar i utbildningsstartupen så att chatboten får mer information om olika ämnen. Med hjälp av anteckningarna kan eleverna studera bättre och förstå de olika ämnena, vilket gör det enklare att repetera inför prov. För att skapa vårt scenario använder vi:

- `Azure OpenAI:` den LLM som vi använder för att skapa vår chatbot

- `AI for beginners' lesson on Neural Networks`: det här är de data som vi förankrar vår LLM i

- `Azure AI Search` och `Azure Cosmos DB:` vektordatabas för att lagra våra data och skapa ett sökindex

Användare kan skapa övningsquiz och repetitionskort utifrån sina anteckningar och sammanfatta dem till kortfattade översikter. Vi börjar med att titta på vad RAG är och hur det fungerar:

## Generering med förstärkt hämtning (RAG)

En chatbot som drivs av en LLM bearbetar användarfrågor för att generera svar. Den är utformad för att vara interaktiv och föra dialog med användare om många olika ämnen. Svaren begränsas dock av den tillhandahållna kontexten och de grundläggande träningsdata som modellen har. GPT-4 har till exempel kunskapsgränsen september 2021, vilket innebär att modellen saknar kunskap om händelser efter den tidpunkten. Dessutom innehåller data som används för att träna LLM:er inte konfidentiell information, till exempel personliga anteckningar eller en produkthandbok för ett företag.

### Så fungerar (generering med förstärkt hämtning) (RAG)

![Illustration som visar hur RAG fungerar](../../../translated_images/sv/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Anta att du vill distribuera en chatbot som skapar quiz utifrån dina anteckningar. Då behöver du ansluta den till kunskapsbasen. Här kommer RAG till undsättning. RAG fungerar så här:

- **Kunskapsbas:** Innan dokumenten kan hämtas måste de läsas in och förbehandlas. Vanligtvis delas stora dokument upp i mindre textstycken, omvandlas till textinbäddningar och lagras i en databas.

- **Användarfråga:** användaren ställer en fråga

- **Hämtning:** När en användare ställer en fråga hämtar inbäddningsmodellen relevant information från kunskapsbasen för att ge mer kontext som sedan läggs till i prompten.

- **Förstärkt generering:** LLM:en förbättrar sitt svar utifrån de hämtade data. Därmed kan svaret baseras både på förtränade data och på relevant information från den tillagda kontexten. De hämtade data används för att förstärka LLM:ens svar. Därefter returnerar LLM:en ett svar på användarens fråga.

![Diagram som visar RAG-arkitekturen](../../../translated_images/sv/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG kombinerar en hämtare med en generator: frågan omvandlas till en vektor som jämförs med dokumentindexet för att hitta relevanta textstycken. Dessa textstycken skickas som kontext till en LLM, som genererar svaret. Hämtaren och generatorn kan använda olika modeller; RAG kräver inte en encoder-decoder-transformer.

Två metoder för att implementera RAG enligt den föreslagna artikeln: [Generering med förstärkt hämtning för NLP-uppgifter med stort kunskapsbehov (programvara för naturlig språkbehandling) uppgifter](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst) är:

- **_RAG-sekvens_** använda hämtade dokument för att förutsäga det bästa möjliga svaret på en användarfråga

- **RAG-token** använda dokument för att generera nästa token och sedan hämta dem för att besvara användarens fråga

### Varför använda RAG? 

- **Informationsrikedom:** säkerställer att textsvaren är uppdaterade och aktuella. Det förbättrar därför prestandan för uppgifter inom specifika områden genom att komma åt den interna kunskapsbasen.

- Minskar påhittade svar genom att använda **verifierbara data** i kunskapsbasen för att ge användarfrågorna kontext.

- Det är **kostnadseffektivt** eftersom det är mer ekonomiskt än att finjustera en LLM

## Skapa en kunskapsbas

Vår applikation bygger på våra personliga data, det vill säga lektionen om neurala nätverk från läroplanen AI for Beginners.

### Vektordatabaser

Till skillnad från traditionella databaser är en vektordatabas en specialiserad databas som utformats för att lagra, hantera och söka bland vektorinbäddningar. Den lagrar numeriska representationer av dokument. När data omvandlas till numeriska inbäddningar blir det enklare för vårt AI-system att förstå och bearbeta dem.

Eftersom LLM:er har en gräns för antalet indatatoken delar vi upp dokument i textstycken innan vi skapar inbäddningar. Om du arbetar med stora dokument eller långa texter kan du dela upp dem utifrån de frågor du förväntar dig. Textstycken kan skapas på menings- eller styckenivå. Eftersom betydelsen av ett textstycke härleds från orden omkring det kan du lägga till kontext, till exempel dokumentets titel eller text före eller efter stycket. Du kan dela upp data så här:

Några populära vektordatabaser är Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant och DeepLake. Du kan skapa en Azure Cosmos DB-modell med Azure CLI och följande kommando:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### Från text till inbäddningar

Innan vi lagrar våra data måste vi omvandla dem till vektorinbäddningar. Om du arbetar med stora dokument eller långa texter kan du dela upp dem utifrån de frågor du förväntar dig. Du kan dela upp texten på menings- eller styckenivå. Eftersom betydelsen av ett textstycke härleds från orden omkring det kan du lägga till ytterligare kontext, till exempel dokumentets titel eller text före eller efter stycket. Du kan dela upp data så här:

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

När texten har delats upp kan vi skapa inbäddningar med olika inbäddningsmodeller. Några modeller du kan använda är word2vec, ada-002 från OpenAI, Azure Computer Vision och många fler. Vilken modell du väljer beror på vilka språk du använder, vilken typ av innehåll som kodas (text/bilder/ljud), storleken på indata som den kan koda och längden på inbäddningsresultatet.

Ett exempel på inbäddad text med OpenAI:s `text-embedding-ada-002` modell är:
![en inbäddning av ordet katt](../../../translated_images/sv/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Hämtning och vektorsökning

När en användare ställer en fråga omvandlar hämtaren den till en vektor med hjälp av frågekodaren. Därefter söker den efter relevanta vektorer i dokumentens sökindex, som är kopplade till indata. När sökningen är klar omvandlar den både indatavektorn och dokumentvektorerna till text och skickar dem till LLM:en.

### Hämtning

Hämtning sker när systemet försöker hitta de dokument i indexet som uppfyller sökkriterierna. Målet med hämtaren är att hitta dokument som kan ge kontext och förankra LLM:en i dina data.

Det finns flera sätt att söka i databasen, till exempel:

- **Sökning med nyckelord** – används för textsökningar

- **Vektorsökning** – omvandlar dokument från text till vektorrepräsentationer med hjälp av inbäddningsmodeller, vilket möjliggör en **semantisk sökning** utifrån ordens betydelse. Hämtningen görs genom att söka efter dokument vars vektorrepräsentationer ligger närmast användarens fråga.

- **Hybrid** – en kombination av sökning med nyckelord och vektorsökning.

En utmaning med hämtning uppstår när det inte finns något liknande svar på frågan i databasen. Systemet returnerar då den bästa information det kan hitta. Du kan dock använda metoder som att ange ett maximalt avstånd för relevans eller använda hybridsökning, som kombinerar sökning med nyckelord och vektorsökning. I den här lektionen använder vi hybridsökning, en kombination av vektor- och nyckelordssökning. Vi lagrar våra data i en dataframe med kolumner som innehåller både textstyckena och inbäddningarna.

### Vektorsimilaritet

Hämtaren söker i kunskapsdatabasen efter inbäddningar som ligger nära varandra – de närmaste grannarna – eftersom de motsvarar liknande texter. I det här scenariot bäddas användarens fråga först in och matchas sedan mot liknande inbäddningar. Det vanligaste måttet för att jämföra vektorsimilaritet är cosinuslikhet, som baseras på vinkeln mellan två vektorer.

Andra mått som kan användas för att mäta likhet är euklidiskt avstånd, den räta linjen mellan vektorernas ändpunkter, och skalärprodukt, som mäter summan av produkterna av motsvarande element i två vektorer.

### Sökindex

När vi hämtar information behöver vi skapa ett sökindex för kunskapsbasen innan vi utför sökningen. Indexet lagrar våra inbäddningar och kan snabbt hämta de mest likartade textstyckena, även från en stor databas. Vi kan skapa indexet lokalt med:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Omrankning

När du har sökt i databasen kan du behöva sortera resultaten efter relevans. En omranknings-LLM använder maskininlärning för att förbättra sökresultatens relevans genom att ordna dem från mest till minst relevanta. Med Azure AI Search utförs omrankningen automatiskt med en semantisk omrankare. Här är ett exempel på hur omrankning fungerar med närmaste grannar:

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

### Valfri övning: avvisa frågor utan stödjande textavsnitt

Indexet ovan använder euklidiskt avstånd som standard: **mindre avstånd är bättre**. `kneighbors` men returnerar ändå de närmaste textavsnitten även när inget av dem besvarar frågan. Prova att ange ett maximalt avstånd innan du använder textavsnitten:

1. Skapa en märkt kalibreringsuppsättning med flera frågor som besvaras av lektionens data, till exempel ”Vilken typ av klassificering utför en perceptron?” och ”Vilka ramverk för neurala nätverk tas upp?”, samt flera frågor som avsiktligt saknar stöd i data, till exempel ”Vad är Japans huvudstad?” och ”Hur bakar jag surdegsbröd?”. Kontrollera källtextavsnitten för att bekräfta etiketterna.
2. Bädda in varje fråga med `create_embeddings`, fråga `nbrs.kneighbors([query_vector])`, och registrera det närmaste avståndet (`distances[0][0]`) tillsammans med dess etikett. Jämför avstånden och välj ett maxvärde utifrån de märkta exemplen. De kan överlappa, så ta hänsyn till både frågor med stöd som avvisas och frågor utan stöd som godtas.
3. Testa det valda maxvärdet på separata frågor med och utan stöd som inte användes vid kalibreringen. Granska de hämtade textavsnitten och jämför besluten med etiketterna. Om resultaten är dåliga kan du justera kalibreringsuppsättningen och utvärdera igen med nya frågor som hållits utanför.
4. Som en utökning av chatboten nedan kan du koppla varje returnerat avstånd till dess index och bara inkludera textstycken vars avstånd är **mindre än eller lika med** ditt maxvärde. Om inget textstycke uppfyller villkoret kan du returnera ett meddelande som ”Det finns inte tillräckligt med belägg i de angivna dokumenten för att besvara frågan.” innan du anropar modellen. Använd annars bara de textstycken som uppfyller villkoret som kontext.

Avstånd är en tumregel, inte ett bevis på att ett textavsnitt besvarar en fråga. Kalibrera om maxvärdet om korpusen eller inbäddningarna ändras. Återanvänd inte en tröskel från ett annat avstånds- eller likhetsmått.

## Så knyter vi ihop allt

Det sista steget är att lägga till vår LLM så att vi kan få svar som är förankrade i våra data. Vi kan implementera det så här:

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

## Utvärdera vår applikation

### Utvärderingsmått

- Kvaliteten på svaren: kontrollera att de låter naturliga, flytande och mänskliga

- Förankring i data: utvärdera om svaret bygger på de angivna dokumenten

- Relevans: utvärdera om svaret motsvarar och har koppling till den ställda frågan

- Flyt: kontrollera om svaret är grammatiskt begripligt

## Användningsområden för RAG (generering med förstärkt hämtning) och vektordatabaser

Det finns många användningsområden där RAG kan förbättra din app, till exempel:

- Frågor och svar: förankra en chatt i företagets data så att medarbetare kan använda den för att ställa frågor.

- Rekommendationssystem: skapa ett system som matchar värden som liknar varandra, till exempel filmer, restauranger och mycket annat.

- Chatbottjänster: lagra chatthistorik och anpassa samtalet utifrån användarens data.

- Bildsökning utifrån vektorinbäddningar, användbart för bildigenkänning och avvikelsedetektering.

## Sammanfattning

I den här lektionen har vi gått igenom grunderna i RAG, från att lägga till data i applikationen till att bearbeta en fråga och generera ett svar. Ramverk som Semantic Kernel och LangChain kan hjälpa till att organisera hämtningsflöden. Om din applikation behöver en agent som väljer när information ska hämtas eller andra verktyg anropas kan du fortsätta med [Lektion 17: Skapa AI-agenter](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), där Microsoft Agent Framework och Microsoft Foundry används.

## Uppgift

För att fortsätta lära dig om generering med förstärkt hämtning (RAG) kan du bygga:

- Skapa ett användargränssnitt för applikationen med valfritt ramverk

- Använd ett ramverk, antingen LangChain eller Semantic Kernel, och återskapa applikationen.

Grattis till att ha slutfört lektionen 👏.

## Lärandet tar inte slut här – fortsätt resan

När du har slutfört den här lektionen kan du ta en titt på vår [samling med utbildningar i generativ AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) för att fortsätta utveckla dina kunskaper om generativ AI!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->