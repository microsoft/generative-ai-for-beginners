# Retrieval Augmented Generation (RAG) og vektordatabaser

[![Retrieval Augmented Generation (RAG) og vektordatabaser](../../../translated_images/da/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

I lektionen om søgeapplikationer lærte vi kort, hvordan man integrerer sine egne data i store sprogmodeller (LLM'er). I denne lektion går vi mere i dybden med begreberne grounding af data i din LLM-applikation, processens mekanik og metoderne til lagring af data, herunder både embeddings og tekst.

> **Video kommer snart**

## Introduktion

I denne lektion gennemgår vi følgende:

- En introduktion til RAG, hvad det er, og hvorfor det bruges inden for AI (kunstig intelligens).

- Forståelse af, hvad vektordatabaser er, og oprettelse af en til vores applikation.

- Et praktisk eksempel på, hvordan man integrerer RAG i en applikation.

## Læringsmål

Når du har gennemført denne lektion, kan du:

- Forklare betydningen af RAG i forbindelse med datahentning og -behandling.

- Konfigurere en RAG-applikation og forankre en LLM i dine data

- Integrere RAG og vektordatabaser effektivt i LLM-applikationer.

## Vores scenarie: berigelse af vores LLM'er med vores egne data

I denne lektion vil vi tilføje vores egne noter til uddannelsesstartuppen, så chatbotten får mere information om forskellige fag. Ved hjælp af vores noter kan eleverne studere bedre og forstå de forskellige emner, så det bliver nemmere at læse op til eksamen. For at skabe vores scenarie bruger vi:

- `Azure OpenAI:` den LLM, vi bruger til at oprette vores chatbot

- `AI for beginners' lesson on Neural Networks`: dette bliver de data, vi forankrer vores LLM i

- `Azure AI Search` og `Azure Cosmos DB:` en vektordatabase til at lagre vores data og oprette et søgeindeks

Brugerne kan oprette øvelsesquizzer og repetitionskort ud fra deres noter og opsummere noterne i korte oversigter. Lad os begynde med at se på, hvad RAG er, og hvordan det fungerer:

## Retrieval Augmented Generation (RAG)

En chatbot, der er drevet af en LLM, behandler brugerforespørgsler for at generere svar. Den er designet til at være interaktiv og engagere brugerne i en lang række emner. Svarene er dog begrænset til den angivne kontekst og dens grundlæggende træningsdata. GPT-4's vidensskæringsdato er for eksempel september 2021, hvilket betyder, at modellen ikke kender til begivenheder, der er indtruffet efter denne dato. Derudover omfatter de data, der bruges til at træne LLM'er, ikke fortrolige oplysninger som personlige noter eller en virksomheds produktmanual.

### Sådan fungerer (Retrieval Augmented Generation) RAG

![illustration, der viser, hvordan RAG fungerer](../../../translated_images/da/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Forestil dig, at du vil udrulle en chatbot, der opretter quizzer ud fra dine noter. Det kræver en forbindelse til vidensbasen. Her kommer RAG til undsætning. RAG fungerer således:

- **Vidensbase:** Før hentning skal disse dokumenter indlæses og forbehandles, typisk ved at opdele store dokumenter i mindre dele, omdanne dem til tekstembeddings og lagre dem i en database.

- **Brugerforespørgsel:** brugeren stiller et spørgsmål

- **Hentning:** Når en bruger stiller et spørgsmål, henter embeddingmodellen relevante oplysninger fra vores vidensbase for at tilføje mere kontekst til prompten.

- **Udvidet generering:** LLM'en forbedrer sit svar på baggrund af de hentede data. Det betyder, at svaret ikke kun baseres på fortræningsdata, men også på relevante oplysninger fra den tilføjede kontekst. De hentede data bruges til at udvide LLM'ens svar. Derefter returnerer LLM'en et svar på brugerens spørgsmål.

![Diagram, der viser RAG-arkitekturen](../../../translated_images/da/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG kombinerer en retriever med en generator: forespørgslen konverteres til en vektor, som sammenlignes med dokumentindekset for at finde relevante tekstdele. Disse tekstdele gives som kontekst til en LLM, der genererer svaret. Retriveren og generatoren kan bruge forskellige modeller; RAG kræver ikke en encoder-decoder-transformer.

To tilgange til implementering af RAG ifølge den foreslåede artikel: [Retrieval-Augmented Generation for Knowledge Intensive NLP (software til behandling af naturligt sprog) opgaver](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst) er:

- **_RAG-Sequence_** brug af hentede dokumenter til at forudsige det bedst mulige svar på en brugerforespørgsel

- **RAG-Token** brug af dokumenter til at generere det næste token og derefter hente dem for at besvare brugerens forespørgsel

### Hvorfor bruge RAG? 

- **Informationsrigdom:** sikrer, at tekstsvar er opdaterede. Det forbedrer derfor ydeevnen på domænespecifikke opgaver ved at tilgå den interne vidensbase.

- Reducerer opdigtede oplysninger ved at bruge **verificerbare data** i vidensbasen til at give brugerforespørgslerne kontekst.

- Det er **omkostningseffektivt** da det er mere økonomisk end finjustering af en LLM

## Oprettelse af en vidensbase

Vores applikation er baseret på vores personlige data, dvs. lektionen om neurale netværk fra AI for Beginners-pensummet.

### Vektordatabaser

En vektordatabase er i modsætning til traditionelle databaser en specialiseret database, der er udviklet til at lagre, administrere og søge i indlejrede vektorer. Den lagrer numeriske repræsentationer af dokumenter. Når data opdeles i numeriske embeddings, bliver det lettere for vores AI-system at forstå og behandle dem.

Da LLM'er har en grænse for antallet af inputtokens, opdeler vi dokumenter i tekstdele, før vi laver embeddings. Hvis du arbejder med store dokumenter eller lange tekster, kan du opdele dem ud fra de forespørgsler, du forventer. Opdelingen kan foretages på sætningsniveau eller afsnitsniveau. Da betydningen af tekstdele afhænger af ordene omkring dem, kan du føje ekstra kontekst til en tekstdel, for eksempel ved at tilføje dokumentets titel eller medtage noget tekst før eller efter tekststykket. Du kan opdele dataene således:

Nogle populære vektordatabaser er Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant og DeepLake. Du kan oprette en Azure Cosmos DB-model med Azure CLI ved hjælp af følgende kommando:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### Fra tekst til embeddings

Før vi lagrer vores data, skal vi konvertere dem til vektorembeddings. Hvis du arbejder med store dokumenter eller lange tekster, kan du opdele dem i tekstdele ud fra de forespørgsler, du forventer. Opdelingen kan foretages på sætningsniveau eller afsnitsniveau. Da betydningen af tekstdele afhænger af ordene omkring dem, kan du føje ekstra kontekst til en tekstdel, for eksempel ved at tilføje dokumentets titel eller medtage noget tekst før eller efter tekststykket. Du kan opdele dataene således:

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

Når teksten er opdelt, kan vi lave embeddings af den ved hjælp af forskellige embeddingmodeller. Nogle modeller, du kan bruge, er word2vec, ada-002 fra OpenAI, Azure Computer Vision og mange flere. Valget af model afhænger af de sprog, du bruger, typen af indhold, der kodes (tekst/billeder/lyd), størrelsen på det input, den kan kode, og længden af embeddingoutputtet.

Et eksempel på tekstembedding ved hjælp af OpenAI's `text-embedding-ada-002` model er:
![en embedding af ordet cat](../../../translated_images/da/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Hentning og vektorsøgning

Når en bruger stiller et spørgsmål, omdanner retrieveren det til en vektor ved hjælp af forespørgselskoderen. Derefter søger den i vores dokumentsøgeindeks efter relevante vektorer i dokumenterne, som relaterer sig til inputtet. Når det er gjort, konverterer den både inputvektoren og dokumentvektorerne til tekst og sender dem gennem LLM'en.

### Hentning

Hentning finder sted, når systemet forsøger hurtigt at finde de dokumenter i indekset, der opfylder søgekriterierne. Målet med retrieveren er at hente dokumenter, som kan bruges til at give kontekst og forankre LLM'en i dine data.

Der er flere måder at søge i vores database på, for eksempel:

- **Søgning efter nøgleord** - bruges til tekstsøgninger

- **Vektorsøgning** - konverterer dokumenter fra tekst til vektorrepræsentationer ved hjælp af embeddingmodeller, hvilket muliggør **semantisk søgning** baseret på ordenes betydning. Hentning sker ved at forespørge efter de dokumenter, hvis vektorrepræsentationer ligger tættest på brugerens spørgsmål.

- **Hybrid** - en kombination af søgning efter nøgleord og vektorsøgning.

En udfordring ved hentning opstår, når databasen ikke indeholder et svar, der ligner forespørgslen. Systemet returnerer så de bedste oplysninger, det kan finde. Du kan dog bruge metoder som at angive en maksimal afstand for relevans eller anvende hybridsøgning, der kombinerer søgning efter nøgleord og vektorsøgning. I denne lektion bruger vi hybridsøgning, en kombination af vektor- og nøgleordssøgning. Vi lagrer vores data i en dataframe med kolonner, der indeholder tekstdele og embeddings.

### Vektorsimilaritet

Retrieveren søger i vidensdatabasen efter embeddings, der ligger tæt på hinanden – de nærmeste naboer – da de repræsenterer tekster, der ligner hinanden. I dette scenarie indlejres en brugerforespørgsel først, hvorefter den sammenlignes med lignende embeddings. Det mest almindelige mål for sammenligning af vektorsimilaritet er cosinuslighed, som er baseret på vinklen mellem to vektorer.

Andre mål for lighed omfatter euklidisk afstand, som er den rette linje mellem vektorernes endepunkter, og prikproduktet, som måler summen af produkterne af tilsvarende elementer i to vektorer.

### Søgeindeks

Når vi foretager hentning, skal vi opbygge et søgeindeks for vores vidensbase, før vi udfører søgningen. Et indeks lagrer vores embeddings og kan hurtigt hente de mest lignende tekstdele, selv i en stor database. Vi kan oprette vores indeks lokalt ved hjælp af:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Omrangering

Når du har forespurgt databasen, kan det være nødvendigt at sortere resultaterne efter relevans. En LLM til omrangering bruger maskinlæring til at forbedre søgeresultaternes relevans ved at sortere dem fra mest til mindst relevante. Med Azure AI Search udføres omrangering automatisk ved hjælp af en semantisk omrangering. Her er et eksempel på, hvordan omrangering fungerer med nærmeste naboer:

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

### Valgfri øvelse: Afvis spørgsmål uden understøttende tekstpassager

Indekset ovenfor bruger den euklidiske afstand som standard: **mindre afstande er bedre**. `kneighbors` returnerer stadig de nærmeste tekstpassager, selv når ingen af dem besvarer spørgsmålet. Prøv at angive en maksimal afstand, før du bruger tekstpassagerne:

1. Opret et mærket kalibreringssæt med flere spørgsmål, som kan besvares ud fra lektionens data, f.eks. "Hvilken type klassifikation udfører en perceptron?" og "Hvilke neurale netværksrammer omtales?", samt flere spørgsmål, der bevidst ikke kan besvares ud fra dataene, f.eks. "Hvad er Japans hovedstad?" og "Hvordan bager jeg surdejsbrød?" Kontrollér kildetekstpassagerne for at bekræfte mærkningerne.
2. Lav en embedding af hvert spørgsmål med `create_embeddings`, forespørg efter `nbrs.kneighbors([query_vector])`og registrer den nærmeste afstand (`distances[0][0]`) sammen med mærkningen. Sammenlign afstandene, og vælg en maksimumsafstand ud fra disse mærkede eksempler. Der kan være overlap, så overvej både understøttede spørgsmål, der afvises, og ikke-understøttede spørgsmål, der accepteres.
3. Afprøv den valgte maksimumsafstand på andre understøttede og ikke-understøttede spørgsmål, som ikke blev brugt til kalibreringen. Undersøg de hentede tekstpassager, og sammenlign afgørelserne med mærkningerne. Hvis resultaterne er dårlige, skal du genoverveje kalibreringssættet og evaluere igen med nye spørgsmål, der er holdt uden for sættet.
4. Som en udvidelse af chatbotten nedenfor kan du parre hver returneret afstand med dens indeks og kun medtage tekstdele, hvis afstand er **mindre end eller lig med** din maksimumsafstand. Hvis ingen tekstdele opfylder kriteriet, skal du returnere en besked som "Der er ikke tilstrækkeligt belæg i de angivne dokumenter til at besvare dette spørgsmål", før du kalder modellen. Ellers skal du kun bruge de tekstdele, der opfylder kriteriet, som kontekst.

Afstand er en heuristik, ikke et bevis på, at en tekstpassage besvarer et spørgsmål. Kalibrer maksimumsafstanden igen, hvis korpusset eller embeddings ændres. Genbrug ikke en tærskel fra en anden afstands- eller lighedsmetrik.

## Det hele samles

Det sidste trin er at føje vores LLM til løsningen, så vi kan få svar, der er forankret i vores data. Vi kan implementere det således:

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

## Evaluering af vores applikation

### Evalueringsmetrikker

- Kvaliteten af de leverede svar: Kontrollér, at de lyder naturlige, flydende og menneskelige

- Dataenes forankring: Evaluér, om svaret stammer fra de angivne dokumenter

- Relevans: Evaluér, om svaret stemmer overens med det stillede spørgsmål og vedrører det

- Sproglig flydendehed – om svaret giver grammatisk mening

## Anvendelsesområder for RAG (Retrieval Augmented Generation) og vektordatabaser

Der er mange forskellige anvendelsesområder, hvor RAG kan forbedre din app, for eksempel:

- Spørgsmål og svar: Forankring af virksomhedens data i en chat, som medarbejderne kan bruge til at stille spørgsmål.

- Anbefalingssystemer: Du kan oprette et system, der matcher de mest lignende værdier, f.eks. film, restauranter og meget mere.

- Chatbottjenester: Du kan lagre chathistorik og tilpasse samtalen ud fra brugerdata.

- Billedsøgning baseret på vektorembeddings, hvilket er nyttigt til billedgenkendelse og anomalidetektion.

## Opsummering

Denne lektion gennemgik de grundlæggende principper for RAG, fra at føje data til din applikation til at behandle en forespørgsel og generere et svar. Rammer som Semantic Kernel og LangChain kan hjælpe med at organisere hentningspipelines. Hvis din applikation har brug for en agent, der kan vælge, hvornår den skal hente oplysninger eller kalde andre værktøjer, kan du fortsætte med [Lektion 17: Opbygning af AI-agenter](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), hvor Microsoft Agent Framework og Microsoft Foundry bruges.

## Opgave

For at fortsætte din læring om Retrieval Augmented Generation (RAG) kan du bygge:

- Byg en frontend til applikationen ved hjælp af det framework, du vælger

- Brug et framework, enten LangChain eller Semantic Kernel, og genskab din applikation.

Tillykke med at have gennemført lektionen 👏.

## Læringen stopper ikke her. Fortsæt rejsen

Når du har gennemført denne lektion, kan du se vores [læringssamling om generativ AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) for at fortsætte med at udvide din viden om generativ AI!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->