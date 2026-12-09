# Een LLM-provider kiezen en configureren 🔑

Opdrachten kunnen **ook** zo worden ingesteld dat ze werken met een of meer implementaties van Large Language Models (LLM's) via een ondersteunde serviceprovider zoals OpenAI, Azure of Hugging Face. Deze bieden een _gehost eindpunt_ (API) waartoe we programmatisch toegang kunnen krijgen met de juiste referenties (API-sleutel of token). In deze cursus bespreken we deze providers:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) met diverse modellen, waaronder de GPT-serie.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) voor OpenAI-modellen, met de nadruk op geschiktheid voor ondernemingen
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) voor modellen van OpenAI, Meta, Mistral, Cohere, Microsoft en meer, met Microsoft Entra ID- of resource-API-sleutelauthenticatie, indien ondersteund door het eindpunt
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) voor opensourcemodellen en inferentieservers
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) of [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) als je modellen liever volledig offline op je eigen apparaat uitvoert, zonder dat je een cloudabonnement nodig hebt

**Je moet voor deze oefeningen je eigen accounts gebruiken**. Opdrachten zijn optioneel, dus je kunt ervoor kiezen om een, alle of geen van de providers in te stellen, afhankelijk van je interesses. Enkele richtlijnen voor het aanmelden:

| Aanmelden | Kosten | API-sleutel | Playground | Opmerkingen |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Prijzen](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Projectgebaseerd](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Zonder code, web](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Meerdere modellen beschikbaar |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Prijzen](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK-snelstartgids](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studio-snelstartgids](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Toegang moet vooraf worden aangevraagd](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Prijzen](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Project instellen](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry Playground](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Azure-abonnement vereist; controleer model-/toolkosten, geschiktheid voor proefversies en quota |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Prijzen](https://huggingface.co/pricing) | [Toegangstokens](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat heeft een beperkt aantal modellen](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Gratis (draait op je apparaat) | Niet vereist | [Lokale CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | Volledig offline, met een OpenAI-compatibel eindpunt |
| | | | | |

Volg de onderstaande aanwijzingen om deze repository te _configureren_ voor gebruik met verschillende providers. Opdrachten waarvoor een specifieke provider nodig is, bevatten een van deze tags in hun bestandsnaam:

- `aoai` - vereist een Azure OpenAI-eindpunt en -sleutel
- `oai` - vereist een OpenAI-eindpunt en -sleutel
- `hf` - vereist een Hugging Face-token
- `githubmodels` - voorvoegsel van een verouderde bestandsnaam; deze gemigreerde voorbeelden vereisen een Microsoft Foundry Models-eindpunt en -sleutel

Je kunt één, geen of alle providers configureren. Bijbehorende opdrachten geven gewoon een foutmelding als referenties ontbreken.

## Het bestand `.env` maken

We gaan ervan uit dat je de bovenstaande richtlijnen al hebt gelezen, je bij de betreffende provider hebt aangemeld en de vereiste verificatiereferenties (API_KEY of token) hebt verkregen. In het geval van Azure OpenAI gaan we er ook van uit dat je beschikt over een geldige implementatie van een Azure OpenAI Service (eindpunt), met ten minste één GPT-model dat is geïmplementeerd voor chatvoltooiing.

De volgende stap is het configureren van je **lokale omgevingsvariabelen**:

1. Zoek in de hoofdmap naar een bestand `.env.copy` met ongeveer deze inhoud:

   ```bash
   # OpenAI Provider
   OPENAI_API_KEY='<add your OpenAI API key here>'

   ## Azure OpenAI in Microsoft Foundry
   ## (Azure OpenAI Service is now part of Microsoft Foundry: https://ai.azure.com)
   AZURE_OPENAI_API_VERSION='2024-10-21' # Default is set! (current stable GA API version)
   AZURE_OPENAI_API_KEY='<add your Foundry resource key here>'
   AZURE_OPENAI_ENDPOINT='<add your Foundry resource endpoint here, e.g. https://<resource-name>.openai.azure.com>'
   AZURE_OPENAI_DEPLOYMENT='<add your chat completion model deployment name here, e.g. gpt-5-mini>'
   AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='<add your embeddings model deployment name here, e.g. text-embedding-3-small>'

   ## Microsoft Foundry Models (multi-provider model catalogue)
   AZURE_INFERENCE_ENDPOINT='<add your Microsoft Foundry resource endpoint here, e.g. https://<resource-name>.services.ai.azure.com>'
   AZURE_INFERENCE_CREDENTIAL='<add your Microsoft Foundry Models API key here>'

   ## Hugging Face
   HUGGING_FACE_API_KEY='<add your HuggingFace API or token here>'
   ```

2. Kopieer dat bestand met de onderstaande opdracht naar `.env`. Dit bestand is _opgenomen in gitignore_, zodat geheimen veilig blijven.

   ```bash
   cp .env.copy .env
   ```

3. Vul de waarden in (vervang de tijdelijke aanduidingen aan de rechterkant van `=`), zoals beschreven in het volgende gedeelte.

4. (Optioneel) Als je GitHub Codespaces gebruikt, kun je omgevingsvariabelen opslaan als _Codespaces-geheimen_ die aan deze repository zijn gekoppeld. In dat geval hoef je geen lokaal .env-bestand in te stellen. **Houd er echter rekening mee dat deze optie alleen werkt als je GitHub Codespaces gebruikt.** Als je in plaats daarvan Docker Desktop gebruikt, moet je het .env-bestand nog steeds instellen.

## Het bestand `.env` invullen

Laten we de variabelenamen kort bekijken om te begrijpen waar ze voor staan:

| Variabele  | Beschrijving  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Dit is het gebruikerstoegangstoken dat je in je profiel hebt ingesteld |
| OPENAI_API_KEY | Dit is de autorisatiesleutel voor het gebruik van de service met niet-Azure OpenAI-eindpunten |
| AZURE_OPENAI_API_KEY | Dit is de autorisatiesleutel voor het gebruik van die service |
| AZURE_OPENAI_ENDPOINT | Dit is het geïmplementeerde eindpunt voor een Azure OpenAI-resource |
| AZURE_OPENAI_DEPLOYMENT | Dit is het implementatie-eindpunt voor het model voor _tekstgeneratie_ |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Dit is het implementatie-eindpunt voor het model voor _tekstinsluitingen_ |
| AZURE_INFERENCE_ENDPOINT | Dit is het basis-eindpunt van je Microsoft Foundry-resource (bijv. `https://<resource-name>.services.ai.azure.com`), dat wordt gebruikt voor Microsoft Foundry Models. De voorbeelden voegen `/openai/v1/` eraan toe |
| AZURE_INFERENCE_CREDENTIAL | Dit is de API-sleutel voor je Microsoft Foundry-project |
| | |

Opmerking: De laatste twee Azure OpenAI-variabelen verwijzen respectievelijk naar een standaardmodel voor chatvoltooiing (tekstgeneratie) en vectorzoekopdrachten (insluitingen). Instructies voor het instellen ervan worden gegeven in de relevante opdrachten.

## Azure OpenAI configureren: vanuit de portal

> **Opmerking:** Azure OpenAI Service maakt nu deel uit van [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Resources en implementaties zijn nog steeds zichtbaar in de Azure Portal, maar het dagelijkse modelbeheer (implementaties, playground, bewaking) vindt nu plaats in de Foundry-portal in plaats van in de oude, zelfstandige 'Azure OpenAI Studio'.

De waarden voor het Azure OpenAI-eindpunt en de sleutel vind je in de [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst), dus laten we daar beginnen.

1. Ga naar de [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Klik op de optie **Keys and Endpoint** in de zijbalk (menu aan de linkerkant).
1. Klik op **Show Keys** - je zou het volgende moeten zien: KEY 1, KEY 2 en Endpoint.
1. Gebruik de waarde van KEY 1 voor AZURE_OPENAI_API_KEY
1. Gebruik de waarde van Endpoint voor AZURE_OPENAI_ENDPOINT

Vervolgens hebben we de eindpunten nodig voor de specifieke modellen die we hebben geïmplementeerd.

1. Klik op de optie **Model deployments** in de zijbalk (menu aan de linkerkant) voor de Azure OpenAI-resource.
1. Klik op de bestemmingspagina op **Go to Microsoft Foundry portal** (of **Manage Deployments**, afhankelijk van het type resource)

Hiermee ga je naar de Microsoft Foundry-portal, waar we de andere waarden vinden zoals hieronder beschreven.

## Azure OpenAI configureren: vanuit de Microsoft Foundry-portal

1. Navigeer naar de [Microsoft Foundry-portal](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **vanuit je resource**, zoals hierboven beschreven.
1. Klik op het tabblad **Deployments** (zijbalk, links) om de momenteel geïmplementeerde modellen te bekijken.
1. Als het gewenste model niet is geïmplementeerd, gebruik je **Deploy model** om het vanuit de [modelcatalogus](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) te implementeren.
1. Je hebt een model voor _tekstgeneratie_ nodig - we raden **gpt-5-mini** aan
1. Je hebt een model voor _tekstinsluitingen_ nodig - we raden **text-embedding-3-small** aan

Werk nu de omgevingsvariabelen bij met de gebruikte _implementatienaam_. Deze is doorgaans hetzelfde als de modelnaam, tenzij je die expliciet hebt gewijzigd. Je zou bijvoorbeeld het volgende kunnen hebben:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Vergeet niet het .env-bestand op te slaan wanneer je klaar bent**. Je kunt het bestand nu sluiten en teruggaan naar de instructies voor het uitvoeren van het notebook.

## OpenAI configureren: vanuit het profiel

Je vindt je OpenAI API-sleutel in je [OpenAI-account](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Als je er nog geen hebt, kun je een account aanmaken en een API-sleutel genereren. Zodra je de sleutel hebt, kun je die gebruiken om de variabele `OPENAI_API_KEY` in het bestand `.env` in te vullen.

## Hugging Face configureren: vanuit het profiel

Je vindt je Hugging Face-token in je profiel onder [Toegangstokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Publiceer of deel deze niet openbaar. Maak in plaats daarvan een nieuw token aan voor dit project en kopieer het naar het bestand `.env` onder de variabele `HUGGING_FACE_API_KEY`. _Opmerking:_ Technisch gezien is dit geen API-sleutel, maar omdat deze voor verificatie wordt gebruikt, houden we voor de consistentie dezelfde naamgevingsconventie aan.

## Microsoft Foundry Models configureren: vanuit de portal

> **Opmerking:** Microsoft Foundry Models biedt een modelcatalogus met meerdere providers. Gebruik is niet per se gratis: controleer de facturering van het abonnement, de modelprijzen en quota. De bestaande cursusvoorbeelden gebruiken de standaard OpenAI SDK via het `/openai/v1/`-eindpunt van een resource.

1. Ga naar [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) en maak een Foundry-project aan (of open er een).
1. Blader door de [modelcatalogus](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) en implementeer een model, bijvoorbeeld `gpt-5-mini`.
1. Kopieer op de pagina **Overview** van het project het **endpoint** en de **API key**.
1. Gebruik de sleutelwaarde voor `AZURE_INFERENCE_CREDENTIAL` en de basis-URL van de resource voor `AZURE_INFERENCE_ENDPOINT` in je bestand `.env` - alleen `https://<resource-name>.services.ai.azure.com`, zonder een achtervoegsel `/models` of `/api/projects/...`. De voorbeelden voegen `/openai/v1/` eraan toe en gebruiken de SDK `openai`, zodat hetzelfde eindpunt werkt voor OpenAI-modellen (bijv. `gpt-5-mini`) en andere modellen uit de catalogus (bijv. `Llama-3.3-70B-Instruct`).

### Les 17: agent instellen zonder sleutel

[Les 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) gebruikt het **project-
eindpunt**, niet de bovenstaande basis-URL van de resource. Hiervoor zijn Python 3.11+ (of de .NET 8
SDK), een modelimplementatie en een Entra-identiteit met de rol **Foundry User**
(voorheen **Azure AI User**) op het
juiste bereik vereist. Voor het aanmaken van resources/implementaties zijn aanvullende machtigingen nodig.
Volg de [snelstartgids voor Foundry-resources](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Voer `az login` uit, selecteer je abonnement en kopieer vervolgens de
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) van Les 17 naar `.env` in de map van die les:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

Installeer de vastgelegde vereisten van de les in plaats van Agent Framework toe te voegen aan de
cursusbrede omgeving. De voorbeelden gebruiken `AzureCliCredential` in Python en
`DefaultAzureCredential` in .NET. Configureer voor geïmplementeerde toepassingen expliciet een beheerde
identiteit. Er is geen model-API-sleutel of GitHub-referentie nodig.

## Offline / lokale providers

Als je liever helemaal geen cloudabonnement gebruikt, kun je compatibele open modellen rechtstreeks op je eigen apparaat uitvoeren:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - De runtime van Microsoft voor gebruik op het apparaat. Deze selecteert automatisch de beste uitvoeringsprovider (NPU, GPU of CPU) en biedt een OpenAI-compatibel eindpunt, zodat je met minimale wijzigingen de meeste voorbeeldcode uit deze cursus opnieuw kunt gebruiken. Raadpleeg de [Foundry Local-documentatie](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) om aan de slag te gaan, of installeer met `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - een populair alternatief voor het lokaal uitvoeren van open modellen zoals Llama, Phi, Mistral en Gemma.

Bekijk [Les 19: Bouwen met SLM's](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) voor praktische voorbeelden met beide opties.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->