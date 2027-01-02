# Retrieval Augmented Generation (RAG) og vektordatabaser

[![Retrieval Augmented Generation (RAG) og vektordatabaser](../../../translated_images/no/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

I leksjonen om søkeapplikasjoner lærte vi kort hvordan du kan integrere dine egne data i store språkmodeller (LLM-er). I denne leksjonen går vi nærmere inn på hvordan du forankrer dataene dine i LLM-applikasjonen, hvordan prosessen fungerer, og metodene for lagring av data, inkludert både embeddings og tekst.

> **Video kommer snart**

## Introduksjon

I denne leksjonen skal vi gå gjennom følgende:

- En introduksjon til RAG, hva det er, og hvorfor det brukes innen kunstig intelligens (kunstig intelligens).

- Forstå hva vektordatabaser er, og opprette en for applikasjonen vår.

- Et praktisk eksempel på hvordan RAG integreres i en applikasjon.

## Læringsmål

Når du har fullført denne leksjonen, skal du kunne:

- Forklare betydningen av RAG for innhenting og behandling av data.

- Sette opp en RAG-applikasjon og forankre en LLM i dataene dine

- Integrere RAG og vektordatabaser effektivt i LLM-applikasjoner.

## Scenarioet vårt: utvide LLM-ene våre med egne data

I denne leksjonen vil vi legge til egne notater i utdanningsoppstarten vår, slik at chatboten får mer informasjon om de ulike fagene. Ved hjelp av notatene våre kan elever studere bedre og forstå forskjellige emner, noe som gjør det enklere å repetere til eksamen. For å lage scenarioet vårt skal vi bruke:

- `Azure OpenAI:` LLM-en vi skal bruke til å lage chatboten vår

- `AI for beginners' lesson on Neural Networks`: Dette blir dataene vi forankrer LLM-en vår i

- `Azure AI Search` og `Azure Cosmos DB:` vektordatabasen der vi lagrer dataene våre og oppretter en søkeindeks

Brukerne skal kunne lage øvingsquizer og repetisjonskort fra notatene sine og oppsummere notatene i korte oversikter. La oss begynne med å se på hva RAG er, og hvordan det fungerer:

## Retrieval Augmented Generation (RAG)

En LLM-drevet chatbot behandler brukerforespørsler for å generere svar. Den er laget for å være interaktiv og engasjerer brukerne i en rekke ulike emner. Svarene er imidlertid begrenset av konteksten som er oppgitt, og de grunnleggende treningsdataene. GPT-4 har for eksempel kunnskap frem til september 2021, noe som betyr at modellen ikke kjenner til hendelser etter dette tidspunktet. I tillegg inneholder ikke dataene som brukes til å trene LLM-er, konfidensiell informasjon som personlige notater eller en produktmanual fra et selskap.

### Slik fungerer (Retrieval Augmented Generation) RAG

![Illustrasjon som viser hvordan RAG fungerer](../../../translated_images/no/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Anta at du vil ta i bruk en chatbot som lager quizer fra notatene dine. Da trenger du en tilkobling til kunnskapsbasen. Her kommer RAG til unnsetning. RAG fungerer slik:

- **Kunnskapsbase:** Før disse dokumentene kan hentes, må de lastes inn og forhåndsbehandles. Vanligvis deles store dokumenter opp i mindre deler, som konverteres til tekstembeddings og lagres i en database.

- **Brukerforespørsel:** brukeren stiller et spørsmål

- **Henting:** Når en bruker stiller et spørsmål, henter embedding-modellen relevant informasjon fra kunnskapsbasen vår for å gi mer kontekst som kan legges til i forespørselen.

- **Utvidet generering:** LLM-en forbedrer svaret sitt basert på de hentede dataene. Dette gjør at svaret ikke bare bygger på forhåndstrente data, men også på relevant informasjon fra den tilførte konteksten. De hentede dataene brukes til å utvide svarene fra LLM-en. Deretter gir LLM-en et svar på brukerens spørsmål.

![Diagram som viser RAG-arkitektur](../../../translated_images/no/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG kombinerer en retriever med en generator: Forespørselen konverteres til en vektor og sammenlignes med dokumentindeksen for å finne relevante tekstutdrag. Disse utdragene gis som kontekst til en LLM, som genererer svaret. Retrieveren og generatoren kan bruke forskjellige modeller; RAG krever ikke en encoder-decoder-transformer.

To tilnærminger ved implementering av RAG, ifølge den foreslåtte artikkelen: [Retrieval-Augmented Generation for Knowledge intensive NLP (programvare for naturlig språkbehandling) oppgaver](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst) er:

- **_RAG-Sequence_** bruk av hentede dokumenter til å forutsi det best mulige svaret på en brukerforespørsel

- **RAG-Token** bruk av dokumenter til å generere det neste tokenet, og deretter hente dem for å besvare brukerens forespørsel

### Hvorfor bruke RAG? 

- **Informasjonsrikdom:** sørger for at tekstsvarene er oppdaterte. Dette forbedrer dermed ytelsen på domenespesifikke oppgaver ved å hente informasjon fra den interne kunnskapsbasen.

- Reduserer fabrikering ved å bruke **verifiserbare data** fra kunnskapsbasen til å gi kontekst til brukerforespørslene.

- Det er **kostnadseffektivt** fordi det er rimeligere enn å finjustere en LLM

## Opprette en kunnskapsbase

Applikasjonen vår bygger på våre personlige data, det vil si leksjonen om nevrale nettverk fra læreplanen AI for Beginners.

### Vektordatabaser

I motsetning til tradisjonelle databaser er en vektordatabase en spesialisert database som er laget for å lagre, administrere og søke i innebygde vektorer. Den lagrer numeriske representasjoner av dokumenter. Når data deles opp i numeriske embeddings, blir det enklere for AI-systemet vårt å forstå og behandle dem.

Fordi LLM-er har en grense for hvor mange inndatatokener de kan håndtere, deler vi dokumenter opp i mindre deler før vi lager embeddings. Hvis du arbeider med store dokumenter eller lange tekster, kan du dele dem opp basert på hvilke spørsmål du forventer. Oppdelingen kan gjøres på setnings- eller avsnittsnivå. Siden oppdelingen henter mening fra ordene rundt teksten, kan du legge til ekstra kontekst i en del, for eksempel ved å legge til dokumenttittelen eller tekst fra før eller etter delen. Du kan dele opp dataene slik:

Blant de populære vektordatabasene finner vi Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant og DeepLake. Du kan opprette en Azure Cosmos DB-modell med Azure CLI ved hjelp av følgende kommando:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### Fra tekst til embeddings

Før vi lagrer dataene våre, må vi konvertere dem til vektorembeddings. Hvis du arbeider med store dokumenter eller lange tekster, kan du dele dem opp ut fra hvilke spørsmål du forventer. Oppdelingen kan gjøres på setnings- eller avsnittsnivå. Siden oppdelingen henter mening fra ordene rundt teksten, kan du legge til ekstra kontekst i en del, for eksempel ved å legge til dokumenttittelen eller tekst fra før eller etter delen. Du kan dele opp dataene slik:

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

Når teksten er delt opp, kan vi lage embeddings av den ved hjelp av ulike embedding-modeller. Noen modeller du kan bruke, er word2vec, ada-002 fra OpenAI, Azure Computer Vision og mange flere. Valget av modell avhenger av språkene du bruker, typen innhold som kodes (tekst/bilder/lyd), størrelsen på inndataene den kan kode, og lengden på embedding-utdataene.

Et eksempel på tekstembedding laget med OpenAI-modellen `text-embedding-ada-002` er:
![en embedding av ordet cat](../../../translated_images/no/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Henting og vektorsøk

Når en bruker stiller et spørsmål, konverterer retrieveren det til en vektor ved hjelp av spørringskoderen. Deretter søker den gjennom dokumentsøkeindeksen vår etter relevante vektorer i dokumentene som henger sammen med inndataene. Når dette er gjort, konverterer den både inndatavektoren og dokumentvektorene til tekst og sender dem til LLM-en.

### Henting

Henting skjer når systemet prøver å finne dokumentene i indeksen som oppfyller søkekriteriene, så raskt som mulig. Målet med retrieveren er å finne dokumenter som kan gi kontekst og forankre LLM-en i dataene dine.

Det finnes flere måter å søke i databasen vår på, blant annet:

- **Søk etter nøkkelord** – brukes til tekstsøk

- **Vektorsøk** – konverterer dokumenter fra tekst til vektorrepresentasjoner ved hjelp av embedding-modeller, slik at man kan utføre et **semantisk søk** basert på ordenes betydning. Hentingen gjøres ved å søke etter dokumentene med vektorrepresentasjoner som ligger nærmest brukerens spørsmål.

- **Hybrid** – en kombinasjon av søk etter nøkkelord og vektorsøk.

En utfordring ved henting oppstår når databasen ikke inneholder et lignende svar på forespørselen. Da returnerer systemet den beste informasjonen det finner. Du kan imidlertid bruke metoder som å angi en maksimal avstand for relevans eller bruke hybridsøk, som kombinerer søk etter nøkkelord og vektorsøk. I denne leksjonen bruker vi hybridsøk, en kombinasjon av vektorsøk og søk etter nøkkelord. Vi lagrer dataene våre i en dataframme med kolonner som inneholder både tekstutdragene og embeddingene.

### Vektorsimilaritet

Retrieveren søker gjennom kunnskapsdatabasen etter embeddings som ligger nær hverandre – de nærmeste naboene – siden de representerer lignende tekster. I dette scenarioet bygges det først en embedding av brukerens forespørsel når den sendes inn, og deretter sammenlignes den med lignende embeddings. Det vanligste målet for å sammenligne vektorsimilaritet er cosinuslikhet, som er basert på vinkelen mellom to vektorer.

Andre mål vi kan bruke for å måle likhet, er euklidsk avstand, som er den rette linjen mellom endepunktene til vektorene, og skalarproduktet, som måler summen av produktene av tilsvarende elementer i to vektorer.

### Søkeindeks

Når vi henter informasjon, må vi opprette en søkeindeks for kunnskapsbasen før vi utfører søk. En indeks lagrer embeddingene våre og kan raskt hente de mest lignende tekstutdragene, selv fra en stor database. Vi kan opprette indeksen lokalt ved hjelp av:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Omrangering

Når du har søkt i databasen, kan det være nødvendig å sortere resultatene etter relevans. En LLM for omrangering bruker maskinlæring til å forbedre relevansen til søkeresultatene ved å sortere dem fra mest til minst relevante. Med Azure AI Search utføres omrangeringen automatisk ved hjelp av en semantisk omrangerer. Her er et eksempel på hvordan omrangering fungerer med nærmeste naboer:

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

### Valgfri øvelse: avvis spørsmål uten støttende tekstutdrag

Indeksen ovenfor bruker standardavstanden, euklidsk avstand: **kortere avstander er bedre**. `kneighbors` returnerer fortsatt de nærmeste tekstutdragene selv når ingen av dem besvarer spørsmålet. Prøv å angi en maksimal avstand før du bruker disse tekstutdragene:

1. Lag et merket kalibreringssett med flere spørsmål som kan besvares med leksjonens data, for eksempel «Hvilken type klassifisering utfører en perceptron?» og «Hvilke rammeverk for nevrale nettverk omtales?», samt flere spørsmål uten støtte i dataene, for eksempel «Hva er hovedstaden i Japan?» og «Hvordan baker jeg surdeigsbrød?». Kontroller kildetekstene for å bekrefte merkingen.
2. Lag en embedding av hvert spørsmål med `create_embeddings`, for spørringen `nbrs.kneighbors([query_vector])`, og registrer den nærmeste avstanden (`distances[0][0]`) sammen med merkingen. Sammenlign avstandene, og velg en maksimalverdi basert på disse merkede eksemplene. Det kan være overlapp, så vurder både støttede spørsmål som avvises og spørsmål uten støtte som godtas.
3. Test den valgte maksimalverdien på separate støttede spørsmål og spørsmål uten støtte som ikke ble brukt til kalibrering. Undersøk tekstutdragene som hentes, og sammenlign avgjørelsene med merkelappene. Hvis resultatene er dårlige, bør du gå gjennom kalibreringssettet på nytt og evaluere på nye spørsmål som ble holdt utenfor.
4. Som en utvidelse av chatboten nedenfor kan du knytte hver returnerte avstand til indeksen og bare inkludere tekstutdrag med en avstand som er **mindre enn eller lik** maksimalverdien din. Hvis ingen tekstutdrag oppfyller kravet, kan du returnere en melding som «Det finnes ikke tilstrekkelig dokumentasjon i de oppgitte dokumentene til å besvare dette spørsmålet.» før du kaller modellen. Hvis ikke bruker du bare tekstutdragene som oppfyller kravet, som kontekst.

Avstand er en heuristikk, ikke et bevis på at et tekstutdrag besvarer et spørsmål. Kalibrer maksimalverdien på nytt hvis korpuset eller embeddingene endres. Ikke bruk en terskel fra et annet avstands- eller likhetsmål om igjen.

## Sette alt sammen

Det siste trinnet er å ta med LLM-en vår, slik at vi kan få svar som er forankret i dataene våre. Vi kan implementere det slik:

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

## Evaluering av applikasjonen vår

### Evalueringsmålinger

- Kvaliteten på svarene: vurder om de virker naturlige, flytende og menneskelige

- Dataenes forankring: vurder om svaret bygger på de oppgitte dokumentene

- Relevans: vurder om svaret samsvarer med spørsmålet og er relevant for det

- Flyt: vurder om svaret er grammatisk forståelig

## Bruksområder for RAG (Retrieval Augmented Generation) og vektordatabaser

Det finnes mange ulike bruksområder der RAG kan forbedre appen din, for eksempel:

- Spørsmål og svar: forankre en chat i bedriftsdataene dine, slik at de ansatte kan stille spørsmål.

- Anbefalingssystemer: Lag et system som finner verdier som ligner mest på hverandre, for eksempel filmer, restauranter og mye mer.

- Chatbottjenester: Du kan lagre chatloggen og tilpasse samtalen ut fra brukerdataene.

- Bildesøk basert på vektorembeddings, nyttig ved bildegjenkjenning og avviksdeteksjon.

## Oppsummering

Denne leksjonen tok for seg grunnleggende RAG, fra å legge til data i applikasjonen til å behandle en forespørsel og generere et svar. Rammeverk som Semantic Kernel og LangChain kan bidra til å organisere henteprosesser. Hvis applikasjonen din trenger en agent som velger når den skal hente informasjon eller kalle andre verktøy, kan du fortsette med [Leksjon 17: Bygging av AI-agenter](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), som bruker Microsoft Agent Framework og Microsoft Foundry.

## Oppgave

For å fortsette læringen om Retrieval Augmented Generation (RAG) kan du lage:

- Lag en frontend for applikasjonen med et valgfritt rammeverk

- Bruk et rammeverk, enten LangChain eller Semantic Kernel, og gjenskap applikasjonen din.

Gratulerer med å ha fullført leksjonen 👏.

## Læringen stopper ikke her. Fortsett reisen

Når du har fullført denne leksjonen, kan du ta en titt på vår [læringssamling om generativ AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) for å fortsette å utvide kunnskapen din om generativ AI!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->