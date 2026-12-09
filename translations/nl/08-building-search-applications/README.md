# Een zoekapplicatie bouwen

[![Inleiding tot generatieve AI en grote taalmodellen](../../../translated_images/nl/08-lesson-banner.8fff48c566dad08a.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/W0-nzXjOjr0?si=GcsqiTTvd7RKbo7V)

> > _Klik op de afbeelding hierboven om de video van deze les te bekijken_

LLM’s zijn meer dan chatbots en tekstgeneratie. Het is ook mogelijk om zoekapplicaties te bouwen met behulp van embeddings. Embeddings zijn numerieke representaties van gegevens, ook wel vectoren genoemd, en kunnen worden gebruikt om gegevens semantisch te doorzoeken.

In deze les bouw je een zoekapplicatie voor onze educatieve start-up. Onze start-up is een non-profitorganisatie die gratis onderwijs biedt aan studenten in ontwikkelingslanden. Onze start-up heeft een groot aantal YouTube-video’s die studenten kunnen gebruiken om over AI te leren. Onze start-up wil een zoekapplicatie bouwen waarmee studenten een YouTube-video kunnen zoeken door een vraag in te typen.

Een student kan bijvoorbeeld ‘Wat zijn Jupyter Notebooks?’ of ‘Wat is Azure ML?’ typen. De zoekapplicatie geeft dan een lijst met YouTube-video’s terug die relevant zijn voor de vraag. Sterker nog, de zoekapplicatie geeft een link naar de plek in de video waar het antwoord op de vraag te vinden is.

## Inleiding

In deze les behandelen we:

- Semantisch zoeken versus zoeken op trefwoorden.
- Wat tekstembeddings zijn.
- Een index met tekstembeddings maken.
- Een index met tekstembeddings doorzoeken.

## Leerdoelen

Na afloop van deze les kun je:

- Het verschil uitleggen tussen semantisch zoeken en zoeken op trefwoorden.
- Uitleggen wat tekstembeddings zijn.
- Een applicatie maken die embeddings gebruikt om gegevens te doorzoeken.

## Waarom een zoekapplicatie bouwen?

Door een zoekapplicatie te maken, leer je hoe je embeddings kunt gebruiken om gegevens te doorzoeken. Je leert ook hoe je een zoekapplicatie bouwt waarmee studenten snel informatie kunnen vinden.

De les bevat een embedding-index met de transcripties van YouTube-video’s van het Microsoft- [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) -YouTube-kanaal. AI Show is een YouTube-kanaal waar je leert over AI en machine learning. De embedding-index bevat de embeddings van alle YouTube-transcripties tot en met oktober 2023. Je gebruikt de embedding-index om een zoekapplicatie voor onze start-up te bouwen. De zoekapplicatie geeft een link naar de plek in de video waar het antwoord op de vraag te vinden is. Zo kunnen studenten snel de informatie vinden die ze nodig hebben.

Hieronder zie je een voorbeeld van een semantische zoekopdracht voor de vraag ‘kun je RStudio gebruiken met Azure ML?’. Bekijk de YouTube-URL: je ziet dat deze een tijdstempel bevat die je naar de plek in de video brengt waar het antwoord op de vraag te vinden is.

![Semantische zoekopdracht voor de vraag ‘kun je RStudio gebruiken met Azure ML’](../../../translated_images/nl/query-results.bb0480ebf025fac6.webp?WT.mc_id=academic-105485-koreyst)

## Wat is semantisch zoeken?

Je vraagt je misschien af: wat is semantisch zoeken? Semantisch zoeken is een zoektechniek die de semantiek, of betekenis, van de woorden in een zoekopdracht gebruikt om relevante resultaten te geven.

Hier is een voorbeeld van semantisch zoeken. Stel dat je een auto wilt kopen. Je zou kunnen zoeken naar ‘mijn droomauto’. Semantisch zoeken begrijpt dat je niet `dreaming` naar een auto zoekt, maar dat je juist je `ideal` auto wilt kopen. Semantisch zoeken begrijpt je bedoeling en geeft relevante resultaten. Het alternatief is `keyword search` letterlijk zoeken naar dromen over auto’s, wat vaak irrelevante resultaten oplevert.

## Wat zijn tekstembeddings?

[Tekstembeddings](https://en.wikipedia.org/wiki/Word_embedding?WT.mc_id=academic-105485-koreyst) zijn een techniek om tekst weer te geven die wordt gebruikt bij [natuurlijke taalverwerking](https://en.wikipedia.org/wiki/Natural_language_processing?WT.mc_id=academic-105485-koreyst). Tekstembeddings zijn semantische numerieke representaties van tekst. Embeddings worden gebruikt om gegevens weer te geven op een manier die machines gemakkelijk kunnen begrijpen. Er zijn veel modellen om tekstembeddings te maken. In deze les richten we ons op het genereren van embeddings met het OpenAI Embedding Model.

Hier is een voorbeeld. Stel je voor dat de volgende tekst in een transcript staat van een aflevering op het YouTube-kanaal AI Show:

```text
Today we are going to learn about Azure Machine Learning.
```

We geven de tekst door aan de OpenAI Embedding API, die de volgende embedding teruggeeft, bestaande uit 1536 getallen, oftewel een vector. Elk getal in de vector staat voor een ander aspect van de tekst. Voor de beknoptheid zie je hier de eerste 10 getallen van de vector.

```python
[-0.006655829958617687, 0.0026128944009542465, 0.008792596869170666, -0.02446001023054123, -0.008540431968867779, 0.022071078419685364, -0.010703742504119873, 0.003311325330287218, -0.011632772162556648, -0.02187200076878071, ...]
```

## Hoe wordt de embedding-index gemaakt?

De embedding-index voor deze les is gemaakt met een reeks Python-scripts. Je vindt de scripts en instructies in de [README](./scripts/README.md?WT.mc_id=academic-105485-koreyst) in de map ‘scripts` ’ voor deze les. Je hoeft deze scripts niet uit te voeren om de les te voltooien, want de embedding-index is voor je klaargezet.

De scripts voeren de volgende bewerkingen uit:

1. Het transcript van elke YouTube-video in de [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) -afspeellijst wordt gedownload.
2. Met behulp van [OpenAI Functions](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/function-calling?WT.mc_id=academic-105485-koreyst)wordt geprobeerd de naam van de spreker te achterhalen aan de hand van de eerste 3 minuten van het YouTube-transcript. De naam van de spreker van elke video wordt opgeslagen in de embedding-index met de naam `embedding_index_3m.json`.
3. Vervolgens wordt de transcripttekst opgedeeld in **tekstsegmenten van 3 minuten**. Het segment bevat ongeveer 20 overlappende woorden uit het volgende segment. Zo wordt voorkomen dat de embedding van het segment wordt afgebroken en krijgt de zoekopdracht meer context.
4. Vervolgens wordt elk tekstsegment doorgegeven aan de OpenAI Chat API, die de tekst samenvat in 60 woorden. De samenvatting wordt ook opgeslagen in de embedding-index `embedding_index_3m.json`.
5. Tot slot wordt de segmenttekst doorgegeven aan de OpenAI Embedding API. De Embedding API retourneert een vector van 1536 getallen die de semantische betekenis van het segment weergeven. Het segment en de OpenAI-embeddingvector worden opgeslagen in een embedding-index `embedding_index_3m.json`.

### Vectordatabases

Om deze les eenvoudig te houden, is de embedding-index opgeslagen in een JSON-bestand met de naam `embedding_index_3m.json` en geladen in een Pandas DataFrame. In een productieomgeving zou de embedding-index echter worden opgeslagen in een vectordatabase, zoals [Azure Cognitive Search](https://learn.microsoft.com/training/modules/improve-search-results-vector-search?WT.mc_id=academic-105485-koreyst), [Redis](https://cookbook.openai.com/examples/vector_databases/redis/readme?WT.mc_id=academic-105485-koreyst), [Pinecone](https://cookbook.openai.com/examples/vector_databases/pinecone/readme?WT.mc_id=academic-105485-koreyst), [Weaviate](https://cookbook.openai.com/examples/vector_databases/weaviate/readme?WT.mc_id=academic-105485-koreyst), om er maar een paar te noemen.

## Cosinusovereenkomst begrijpen

We hebben geleerd over tekstembeddings. De volgende stap is leren hoe je tekstembeddings gebruikt om gegevens te doorzoeken en, in het bijzonder, hoe je met behulp van cosinusovereenkomst de embeddings vindt die het meest overeenkomen met een bepaalde zoekopdracht.

### Wat is cosinusovereenkomst?

Cosinusovereenkomst is een maatstaf voor de overeenkomst tussen twee vectoren. Je hoort dit ook wel `nearest neighbor search`genoemd. Om een zoekopdracht op basis van cosinusovereenkomst uit te voeren, moet je _vectoriseren_ voor _de zoekopdracht_ met de OpenAI Embedding API. Bereken vervolgens de _cosinusovereenkomst_ tussen de queryvector en elke vector in de embedding-index. Onthoud dat de embedding-index voor elk tekstsegment van een YouTube-transcript een vector bevat. Sorteer tot slot de resultaten op cosinusovereenkomst. De tekstsegmenten met de hoogste cosinusovereenkomst komen het meest overeen met de zoekopdracht.

Wiskundig gezien meet cosinusovereenkomst de cosinus van de hoek tussen twee vectoren die in een multidimensionale ruimte zijn geprojecteerd. Deze maatstaf is nuttig, omdat twee documenten ondanks een grote Euclidische afstand als gevolg van hun omvang toch een kleinere hoek tussen elkaar kunnen hebben en daardoor een hogere cosinusovereenkomst. Zie voor meer informatie over vergelijkingen voor cosinusovereenkomst [Cosinusovereenkomst](https://en.wikipedia.org/wiki/Cosine_similarity?WT.mc_id=academic-105485-koreyst).

## Je eerste zoekapplicatie bouwen

Vervolgens leer je hoe je een zoekapplicatie bouwt met behulp van embeddings. Met de zoekapplicatie kunnen studenten een video zoeken door een vraag te typen. De zoekapplicatie geeft een lijst met video’s terug die relevant zijn voor de vraag. Ook geeft de applicatie een link naar de plek in de video waar het antwoord op de vraag te vinden is.

Deze oplossing is gebouwd en getest op Windows 11, macOS en Ubuntu 22.04 met Python 3.10 of hoger. Je kunt Python downloaden van [python.org](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst).

## Opdracht: een zoekapplicatie bouwen zodat studenten die kunnen gebruiken

Aan het begin van deze les hebben we onze start-up geïntroduceerd. Nu is het tijd om studenten in staat te stellen een zoekapplicatie te bouwen voor hun opdrachten.

In deze opdracht maak je de Azure OpenAI-services die worden gebruikt om de zoekapplicatie te bouwen. Je maakt de volgende Azure OpenAI-services. Je hebt een Azure-abonnement nodig om deze opdracht te voltooien.

### De Azure Cloud Shell starten

1. Meld je aan bij de [Azure-portal](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst).
2. Selecteer het pictogram Cloud Shell in de rechterbovenhoek van de Azure-portal.
3. Selecteer **Bash** als omgevingstype.

#### Een resourcegroep maken

> In deze instructies gebruiken we de resourcegroep met de naam ‘semantic-video-search’ in East US.
> Je kunt de naam van de resourcegroep wijzigen. Als je de locatie voor de resources wijzigt,
> raadpleeg dan de [tabel met modelbeschikbaarheid](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```shell
az group create --name semantic-video-search --location eastus
```

#### Een Azure OpenAI Service-resource maken

Voer vanuit de Azure Cloud Shell de volgende opdracht uit om een Azure OpenAI Service-resource te maken.

```shell
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

#### Het eindpunt en de sleutels ophalen voor gebruik in deze applicatie

Voer vanuit de Azure Cloud Shell de volgende opdrachten uit om het eindpunt en de sleutels voor de Azure OpenAI Service-resource op te halen.

```shell
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

#### Het OpenAI Embedding-model implementeren

Voer vanuit de Azure Cloud Shell de volgende opdracht uit om het OpenAI Embedding-model te implementeren.

```shell
az cognitiveservices account deployment create \
    --name semantic-video-openai \
    --resource-group  semantic-video-search \
    --deployment-name text-embedding-3-small \
    --model-name text-embedding-3-small \
    --model-version "1"  \
    --model-format OpenAI \
    --sku-capacity 100 --sku-name "Standard"
```

## Oplossing

Open het [oplossingsnotebook](./python/aoai-solution.ipynb?WT.mc_id=academic-105485-koreyst) in GitHub Codespaces en volg de instructies in het Jupyter Notebook.

Wanneer je het notebook uitvoert, wordt je gevraagd een zoekopdracht in te voeren. Het invoervak ziet er zo uit:

![Invoervak waarin de gebruiker een zoekopdracht kan invoeren](../../../translated_images/nl/notebook-search.1e320b9c7fcbb0bc.webp?WT.mc_id=academic-105485-koreyst)

## Goed gedaan! Ga verder met leren

Bekijk na afloop van deze les onze [leercollectie over generatieve AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) om je kennis van generatieve AI verder uit te breiden!

Ga naar les 9, waarin we bekijken hoe je [applicaties voor het genereren van afbeeldingen bouwt](../09-building-image-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->