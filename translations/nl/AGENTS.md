# AGENTS.md

## Projectoverzicht

Deze repository bevat een uitgebreide lessenreeks van 21 lessen over de basisprincipes van generatieve AI en de ontwikkeling van applicaties. De cursus is bedoeld voor beginners en behandelt alles, van basisconcepten tot het bouwen van productierijpe applicaties.

**Belangrijkste technologieën:**
- Python 3.12+ (Python 3.14.11 aanbevolen) met bibliotheken: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript met Node.js en bibliotheken: `openai` (Azure OpenAI en Microsoft Foundry Models, beide via het `/openai/v1/` endpoint)
- De bèta- `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK is op 2026-08-26 buiten gebruik gesteld; gebruik deze niet, maar gebruik de `openai` SDK met het Foundry- `/openai/v1/` endpoint in plaats daarvan
- Azure OpenAI Service, OpenAI API en Microsoft Foundry Models (GitHub Models is eind juli 2026 buiten gebruik gesteld)
- Jupyter Notebooks voor interactief leren
- Dev Containers voor een consistente ontwikkelomgeving

**Repositorystructuur:**
- 21 genummerde lesmappen (00-21) met README's, codevoorbeelden en opdrachten
- Meerdere implementaties: Python, TypeScript en soms .NET-voorbeelden
- Een map met vertalingen in meer dan 40 talen
- Gecentraliseerde configuratie via het `.env` bestand (gebruik `.env.copy` als sjabloon)

## Installatieopdrachten

### Eerste configuratie van de repository

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### Python-omgeving instellen

Gebruik Python 3.14.11 voor nieuwe omgevingen. Python 3.12 is de minimaal ondersteunde versie.
Maak een aparte omgeving voor lessen met een eigen requirements-bestand.

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Node.js/TypeScript instellen

```bash
# Install root-level dependencies (for documentation tooling)
npm install

# For individual lesson TypeScript examples, navigate to the specific lesson:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### Dev Container instellen (Aanbevolen)

De repository bevat een `.devcontainer` configuratie voor GitHub Codespaces of VS Code Dev Containers:

1. Open de repository in GitHub Codespaces of VS Code met de extensie Dev Containers
2. De Dev Container zal automatisch:
   - Python-afhankelijkheden installeren vanuit `requirements.txt`
   - Het script na het aanmaken uitvoeren (`.devcontainer/post-create.sh`)
   - Een Jupyter-kernel instellen

## Ontwikkelworkflow

### Omgevingsvariabelen

Alle lessen waarvoor API-toegang nodig is, gebruiken omgevingsvariabelen die zijn gedefinieerd in `.env`:

- `OPENAI_API_KEY` - Voor de OpenAI API
- `OPENAI_IMAGE_MODEL` - Optionele rechtstreekse override voor de OpenAI-image-snapshot (standaard: `gpt-image-2.5-flare-2026-09-08`; de lifecycle-gate blijft open)
- `AZURE_OPENAI_API_KEY` - Voor Azure OpenAI in Microsoft Foundry (Azure OpenAI Service maakt nu deel uit van Microsoft Foundry: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - URL van het Azure OpenAI-endpoint (Foundry-resource-endpoint)
- `AZURE_OPENAI_DEPLOYMENT` - Implementatienaam van het tekstmodel (cursuskandidaat: `gpt-6-luna`, Azure-versie `2026-09-22`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Implementatienaam van het embeddingsmodel (standaard voor de cursus: `text-embedding-3-small`)
- `AZURE_OPENAI_IMAGE_DEPLOYMENT` - Afzonderlijke image-implementatie voor les 09; gebruik nooit de tekstimplementatie
- `AZURE_OPENAI_API_VERSION` - API-versie (standaard: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Voor Hugging Face-modellen
- `AZURE_INFERENCE_ENDPOINT` - Basis-URL van Microsoft Foundry-resource (bijv. `https://<resource-name>.services.ai.azure.com`, zonder `/models` achtervoegsel) voor de modelcatalogus met meerdere providers; voorbeelden voegen `/openai/v1/` toe en gebruiken de `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - API-sleutel voor Microsoft Foundry Models (vervangt de buiten gebruik gestelde `GITHUB_TOKEN`)
- `AZURE_INFERENCE_AUTH` - Alleen voor het zelfstandige Python-receptvoorbeeld van les 06: `key` (standaard) of `entra` met behulp van Azure CLI-referenties. Andere voorbeelden die sleutels gebruiken, lezen deze schakeloptie niet.
- `AZURE_INFERENCE_CHAT_MODEL` - `gpt-6-luna` implementatie die wordt gebruikt door het zelfstandige recept van les 06 en `temperature` voorbeelden waarin redeneren is uitgeschakeld
- `AZURE_INFERENCE_EMBEDDINGS_MODEL` - `text-embedding-3-small` implementatie die wordt gebruikt voor zowel document- als query-embeddings in les 20

### Modelconventies (belangrijk)

- **Beoordeel veroudering en buitengebruikstelling afzonderlijk.** De beoordeling van **2026-12-11** is gericht op **2027-06-11**. Leg de provider, hostingmethode, exacte versie, implementatietype, lifecyclefase en datums vast. Een GA-label of ontbrekende datum is geen garantie voor ondersteuning. Zie [de checklist voor de lifecycle van providers](./00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).
- **De kandidaat voor tekstmigratie is `gpt-6-luna`**, met de Responses API. De geverifieerde algemene beschikbaarheidslancering in Azure op `2026-09-22` plus het gebruikelijke beleid van twaalf maanden geeft een op beleid gebaseerde grensdatum voor veroudering van `2027-09-22`; geplande buitengebruikstelling is afzonderlijk `2028-03-11`. Dit ondersteunt de beoordelingsperiode, maar betekent niet dat de praktijksessies live zijn voltooid. Leid datums niet uitsluitend af uit versietekenreeksen. De buitengebruikstellingsdatum van embeddingsversie 1 toont niet aan dat deze gedurende de hele periode beschikbaar is voor nieuwe abonnementen. Direct OpenAI heeft een afzonderlijke lifecycle.
- **Ondersteuning voor sampling is modelspecifiek.** De oefeningen van les 04/en 06 gebruiken `gpt-6-luna` via Chat Completions met `reasoning_effort="none"`, `temperature`/`top_p` en `max_completion_tokens`. Verzend geen `max_tokens` en ga er niet van uit dat andere redeneermodellen deze instellingen accepteren.
- **Houd kleine uitvoerbudgetten bruikbaar.** Eenvoudige tekstoefeningen met strikte tokenlimieten schakelen redeneren uit (`reasoning={"effort": "none"}` voor Responses). Houd voor oefeningen die redeneren vereisen ook rekening met redeneertokens, naast de zichtbare uitvoer. Behoud alle uitvoeritems van de respons wanneer je functieresultaten retourneert.
- **Behoud geblokkeerde leerdoelen.** De SFT-oefening van les 18 en de lessen 20 en/21 met Mistral-/en Meta-generatie blijven tijdens de beoordelingsperiode geblokkeerd. Ondersteuning voor inferentie of RFT is geen vervanging voor SFT; een andere uitgever is geen gelijkwaardig Mistral-/Meta-practicum. Les 20 genereert alle document-/en queryvectoren en de FAISS-index opnieuw met dezelfde embeddingimplementatie.
- **Afbeeldingen gebruiken een afzonderlijke implementatie en API.** De kandidaat-migratie voor Python/en TypeScript van les 09 gebruikt `gpt-image-2.5-flare` met de v1 Images API, gemiddelde kwaliteit en PNG-/uitvoer in base64, zonder gedateerde API-versie of verouderde `response_format`. De exacte lifecycle en validatie van live afbeeldingen blijven geblokkeerd; het .NET-traject is niet gevalideerd.
- **Foundry Local is geen directe vervanging voor een cloudendpoint.** De geverifieerde tekstd diagnose met CLI 0.14.0 gebruikt `/v1/chat/completions`, niet de cloud- `/openai/v1/responses`. De preview-ondersteuningsperiode is niet vastgesteld. Een gecachet Phi-tekstantwoord valideert geen embeddings, afbeeldingen, gehoste agents, SFT, Mistral of Meta. Pas nooit buitengebruikstellingsdatums voor Azure-hosting toe op gedownloade gewichten.
- **Houd lokale diagnostiek beperkt.** `19-slm/python/foundrylocal-chat.py` detecteert de dynamische poort van de bestaande server en een gecachte model-ID zonder een server te starten of modellen te downloaden. Gebruik de native host, niet de loopbackinterface van een Codespace of container.

### Python-voorbeelden uitvoeren

```bash
# Navigate to lesson directory
cd 06-text-generation-apps/python

# Run a Python script
python aoai-app.py
```

### TypeScript-voorbeelden uitvoeren

```bash
# Navigate to TypeScript app directory
cd 06-text-generation-apps/typescript/recipe-app

# Build the TypeScript code
npm run build

# Run the application
npm start
```

### Jupyter Notebooks uitvoeren

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### Werken met verschillende soorten lessen

- **"Leer-**: Richt je op README.md-documentatie en concepten
- **"Bouw-**: Voeg werkende codevoorbeelden in Python en TypeScript toe
- Elke les heeft een README.md met theorie, uitleg van de code en links naar video-inhoud

## Richtlijnen voor codestijl

### Python

- Gebruik `python-dotenv` voor het beheer van omgevingsvariabelen
- Importeer de `openai` bibliotheek voor API-interacties
- Gebruik `pylint` voor linting (sommige voorbeelden bevatten `# pylint: disable=all` voor de eenvoud)
- Volg de naamgevingsconventies van PEP 8
- Sla API-referenties op in het `.env` bestand, nooit in code

### TypeScript

- Gebruik het `dotenv` -pakket voor omgevingsvariabelen
- TypeScript-configuratie in `tsconfig.json` voor elke app
- Gebruik het `openai` -pakket voor Azure OpenAI en Microsoft Foundry Models (stel de client in op het `/openai/v1/` endpoint). Roep `client.responses.create` aan voor tekst- en functieaanroepvoorbeelden met `gpt-6-luna`; gebruik `client.chat.completions.create` voor modelspecifieke providers en de demo's met expliciet ingestelde temperatuur
- Gebruik `nodemon` voor ontwikkeling met automatisch herladen
- Bouw de app voordat je deze uitvoert: `npm run build` daarna `npm start`

### Algemene conventies

- Houd codevoorbeelden eenvoudig en leerzaam
- Voeg opmerkingen toe die belangrijke concepten uitleggen
- De code van elke les moet zelfstandig uitvoerbaar zijn
- Gebruik consistente naamgeving: `aoai-` prefix voor Azure OpenAI, `oai-` voor de OpenAI API, `githubmodels-` voor Microsoft Foundry Models (verouderd prefix dat behouden is uit de tijd van GitHub Models)

## Documentatierichtlijnen

### Markdown-stijl

- Gebruik beschrijvende Markdown-links, met de linktekst tussen vierkante haken en de URL tussen haakjes
- Relatieve links moeten beginnen met `./` of `../`
- Alle links naar Microsoft-domeinen moeten de tracking-ID bevatten: `?WT.mc_id=academic-105485-koreyst`
- Links naar de gegenereerde `translations/` map hebben geen tracking-ID nodig; de doelbestanden moeten nog steeds bestaan
- Gebruik geen landspecifieke landinstellingen in URL's (vermijd `/en-us/`)
- Afbeeldingen worden opgeslagen in de `./images` map, met beschrijvende namen
- Gebruik Engelse letters, cijfers en streepjes in bestandsnamen

### Ondersteuning voor vertalingen

- De repository ondersteunt meer dan 40 talen via geautomatiseerde GitHub Actions
- Vertalingen worden opgeslagen in de `translations/` map
- Dien geen gedeeltelijke vertalingen in
- Machinevertalingen worden niet geaccepteerd
- Vertaalde afbeeldingen worden opgeslagen in de `translated_images/` map

## Testen en valideren

### Controles vóór indiening

Deze repository gebruikt GitHub Actions voor validatie. Doe het volgende voordat je PR's indient:

1. **Controleer Markdown-links**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **Handmatig testen**:
   - Test Python-voorbeelden: activeer de venv en voer scripts uit
   - Test TypeScript-voorbeelden: `npm install`, `npm run build`, `npm start`
   - Controleer of omgevingsvariabelen correct zijn ingesteld
   - Controleer of API-sleutels werken met de codevoorbeelden

3. **Codevoorbeelden**:
   - Zorg ervoor dat alle code foutloos wordt uitgevoerd
   - Test indien van toepassing met zowel Azure OpenAI als de OpenAI API
   - Controleer of voorbeelden werken met Microsoft Foundry Models, indien ondersteund

### Geautomatiseerde tests

Voer de tests van de gedeelde hulpprogramma's en de regressiecontroles voor wetenschappelijke voorbeelden uit vanuit de hoofdmap van de repository:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

Bij de wetenschappelijke controles wordt notebookcode uitgevoerd met echte numerieke bibliotheken en synthetische
providerresponsen. Ze valideren niet de beschikbaarheid van live modellen, referenties of
servicegedrag. Houd controles met live providers gescheiden en commit nooit hun geheimen.
De tests voor modelaanvragen gebruiken de echte Python OpenAI SDK met een gesimuleerd HTTP-transport;
ze valideren de serialisatie van aanvragen en de verwerking van responsen, niet de inferentie op gehoste modellen.

## Richtlijnen voor pull requests

### Voordat je indient

1. Test codewijzigingen waar van toepassing zowel in Python als TypeScript
2. Voer Markdown-validatie uit (wordt automatisch gestart bij een PR)
3. Zorg ervoor dat alle Microsoft-URL's tracking-ID's bevatten
4. Controleer of relatieve links geldig zijn
5. Controleer of afbeeldingen correct zijn gekoppeld

### Indeling van PR-titels

- Gebruik beschrijvende titels: `[Lesson 06] Fix Python example typo` of `Update README for lesson 08`
- Verwijs waar van toepassing naar issue-nummers: `Fixes #123`

### PR-beschrijving

- Leg uit wat er is gewijzigd en waarom
- Link naar gerelateerde issues
- Vermeld bij codewijzigingen welke voorbeelden zijn getest
- Voeg bij vertaal-PR's alle bestanden voor een volledige vertaling toe

### Vereisten voor bijdragen

- Onderteken de Microsoft CLA (automatisch bij de eerste PR)
- Fork de repository naar je account voordat je wijzigingen aanbrengt
- Eén PR per logische wijziging (combineer geen niet-gerelateerde oplossingen)
- Houd PR's waar mogelijk gericht en klein

## Veelvoorkomende workflows

### Een nieuw codevoorbeeld toevoegen

1. Navigeer naar de juiste lesmap
2. Maak een voorbeeld in de `python/` of `typescript/` submap
3. Volg de naamgevingsconventie: `{provider}-{example-name}.{py|ts|js}`
4. Test met echte API-referenties
5. Vermeld nieuwe omgevingsvariabelen in de README van de les

### Documentatie bijwerken

1. Bewerk README.md in de lesmap
2. Volg de Markdown-richtlijnen (tracking-ID's, relatieve links)
3. Het bijwerken van vertalingen wordt afgehandeld door GitHub Actions (bewerk ze niet handmatig)
4. Controleer of alle links geldig zijn

### Werken met Dev Containers

1. De repository bevat `.devcontainer/devcontainer.json`
2. Het script na het aanmaken installeert Python-afhankelijkheden automatisch
3. Extensies voor Python en Jupyter zijn vooraf geconfigureerd
4. De omgeving is gebaseerd op `mcr.microsoft.com/devcontainers/universal:2.13`, met Python 3.14.11 geselecteerd via de Python-functie

## Implementatie en publicatie

Dit is een leerrepository; er is geen implementatieproces. De lessenreeks wordt gebruikt via:

1. **GitHub-repository**: Directe toegang tot code en documentatie
2. **GitHub Codespaces**: Directe ontwikkelomgeving met vooraf geconfigureerde instellingen
3. **Microsoft Learn**: Inhoud kan worden gesyndiceerd naar het officiële leerplatform
4. **docsify**: Documentatiesite gebouwd met Markdown (zie `docsifytopdf.js` en `package.json`)

### Een documentatiesite bouwen

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## Problemen oplossen

### Veelvoorkomende problemen

**Python-importfouten**:
- Controleer of de virtuele omgeving is geactiveerd
- Voer uit `pip install -r requirements.txt`
- Controleer of de Python-versie 3.12 of hoger is (3.14.11 aanbevolen)

**TypeScript-buildfouten**:
- Voer uit `npm install` in de specifieke appmap
- Controleer of de Node.js-versie compatibel is
- Wis `node_modules` en installeer zo nodig opnieuw

**Fouten bij API-verificatie**:
- Controleer of `.env` het bestand bestaat en de juiste waarden bevat
- Controleer of de API-sleutels geldig en niet verlopen zijn
- Controleer of de eindpunt-URL's correct zijn voor je regio

**Ontbrekende omgevingsvariabelen**:
- Kopieer `.env.copy` naar `.env`
- Vul alle vereiste waarden in voor de les waaraan je werkt
- Start je toepassing opnieuw nadat je de gegevens hebt bijgewerkt `.env`

## Aanvullende bronnen

- [Gids voor het instellen van de cursus](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Richtlijnen voor bijdragen](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [Gedragscode](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [Beveiligingsbeleid](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Azure AI Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Verzameling geavanceerde codevoorbeelden](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## Projectspecifieke opmerkingen

- Dit is een **educatieve repository** gericht op leren, niet op productiecode
- Voorbeelden zijn bewust eenvoudig gehouden en gericht op het onderwijzen van concepten
- Codekwaliteit wordt afgewogen tegen duidelijkheid voor educatieve doeleinden
- Elke les staat op zichzelf en kan onafhankelijk worden afgerond
- De repository ondersteunt meerdere API-providers: Azure OpenAI, OpenAI, Microsoft Foundry Models en offline providers zoals Foundry Local en Ollama
- De inhoud is meertalig, met geautomatiseerde vertaalprocessen
- Actieve community op Discord voor vragen en ondersteuning

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->