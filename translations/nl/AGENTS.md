# AGENTS.md

## Projectoverzicht

Deze repository bevat een uitgebreid curriculum van 21 lessen over de basisprincipes van generatieve AI en de ontwikkeling van toepassingen. De cursus is bedoeld voor beginners en behandelt alles, van basisconcepten tot het bouwen van productieklaar toepassingen.

**Belangrijke technologieën:**
- Python 3.12+ (Python 3.14.11 aanbevolen) met bibliotheken: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript met Node.js en bibliotheken: `openai` (Azure OpenAI en Microsoft Foundry Models, beide via het `/openai/v1/` eindpunt)
- De bèta- `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK is op 2026-08-26 uitgefaseerd; gebruik deze niet - gebruik de `openai` SDK met het Foundry `/openai/v1/` eindpunt in plaats daarvan
- Azure OpenAI Service, OpenAI API en Microsoft Foundry Models (GitHub Models is eind juli 2026 uitgefaseerd)
- Jupyter Notebooks voor interactief leren
- Dev Containers voor een consistente ontwikkelomgeving

**Repositorystructuur:**
- 21 genummerde lessendirectories (00-21) met README's, codevoorbeelden en opdrachten
- Meerdere implementaties: voorbeelden in Python, TypeScript en soms .NET
- Directory met vertalingen in meer dan 40 talen
- Gecentraliseerde configuratie via het `.env` bestand (gebruik `.env.copy` als sjabloon)

## Installatieopdrachten

### Initiële installatie van de repository

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### Python-omgevingsconfiguratie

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

### Node.js/TypeScript-configuratie

```bash
# Install root-level dependencies (for documentation tooling)
npm install

# For individual lesson TypeScript examples, navigate to the specific lesson:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### Dev Container-configuratie (Aanbevolen)

De repository bevat een `.devcontainer` configuratie voor GitHub Codespaces of VS Code Dev Containers:

1. Open de repository in GitHub Codespaces of VS Code met de Dev Containers-extensie
2. Dev Container voert automatisch de volgende handelingen uit:
   - Python-afhankelijkheden installeren vanuit `requirements.txt`
   - Het script na het aanmaken uitvoeren (`.devcontainer/post-create.sh`)
   - Jupyter-kernel instellen

## Ontwikkelworkflow

### Omgevingsvariabelen

Alle lessen waarvoor API-toegang nodig is, gebruiken omgevingsvariabelen die zijn gedefinieerd in `.env`:

- `OPENAI_API_KEY` - Voor de OpenAI API
- `AZURE_OPENAI_API_KEY` - Voor Azure OpenAI in Microsoft Foundry (Azure OpenAI Service maakt nu deel uit van Microsoft Foundry: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - URL van het Azure OpenAI-eindpunt (Eindpunt van de Foundry-resource)
- `AZURE_OPENAI_DEPLOYMENT` - Implementatienaam van het chat completion-model (standaardwaarde voor de cursus: `gpt-5-mini`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Implementatienaam van het embeddings-model (standaardwaarde voor de cursus: `text-embedding-3-small`)
- `AZURE_OPENAI_API_VERSION` - API-versie (standaardwaarde: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Voor Hugging Face-modellen
- `AZURE_INFERENCE_ENDPOINT` - Basis-URL van de Microsoft Foundry-resource (bijv. `https://<resource-name>.services.ai.azure.com`, geen `/models` achtervoegsel) voor de catalogus met modellen van meerdere providers; voorbeelden voegen `/openai/v1/` toe en gebruiken de `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - API-sleutel voor Microsoft Foundry Models (vervangt de uitgefaseerde `GITHUB_TOKEN`)
- `AZURE_INFERENCE_CHAT_MODEL` - Een model zonder redeneervermogen (bijv. `Llama-3.3-70B-Instruct`) gebruikt door de `temperature` voorbeelden, omdat redeneermodellen geen samplinginstellingen ondersteunen

### Modelconventies (belangrijk)

- **Het standaard chatmodel is een `gpt-5-mini`** - actueel, niet-verouderd **redeneer-** model. In 2026 worden de oudere temperatuurgestuurde "mini"-modellen (`gpt-4o-mini`, `gpt-4.1-mini`) uitgefaseerd *-*, daarom standaardiseert het curriculum op de GPT-5-familie.
- **Redeneermodellen accepteren geen `temperature` en `top_p`**, en gebruiken `max_output_tokens` (Responses API) / `max_completion_tokens` (chat completions) in plaats van `max_tokens`. Voeg **geen** toe `temperature`/`top_p`/`max_tokens` aan voorbeelden die de `gpt-5-mini`.
- **Om `temperature`**, te demonstreren, gebruiken voorbeelden een **Llama** -model (`Llama-3.3-70B-Instruct`) via het Microsoft Foundry Models-eindpunt (`AZURE_INFERENCE_CHAT_MODEL`). Stuur redeneermodellen aan met prompt engineering en redeneerinstellingen in plaats van samplinginstellingen.
- **Fine-tuning (les 18)** behoudt `gpt-4.1-mini`: GPT-5 ondersteunt alleen reinforcement fine-tuning (RFT), niet de supervised fine-tuning (SFT) die daar wordt getoond.
- Lessen 20 (Mistral) en 21 (Meta) behouden `temperature`/`max_tokens` omdat ze gericht zijn op Mistral-/en Llama-modellen, die deze ondersteunen.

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

- **"Leer**: Richt je op de documentatie en concepten in README.md
- **"Bouw**: Bevatten werkende codevoorbeelden in Python en TypeScript
- Elke les heeft een README.md met theorie, uitleg van de code en links naar videomateriaal

## Richtlijnen voor codestijl

### Python

- Gebruik `python-dotenv` voor het beheren van omgevingsvariabelen
- Importeer de `openai` -bibliotheek voor API-interacties
- Gebruik `pylint` voor linting (sommige voorbeelden bevatten `# pylint: disable=all` voor de eenvoud)
- Volg de naamgevingsconventies van PEP 8
- Bewaar API-inloggegevens in het `.env` bestand, nooit in code

### TypeScript

- Gebruik het `dotenv` -pakket voor omgevingsvariabelen
- TypeScript-configuratie in `tsconfig.json` voor elke app
- Gebruik het `openai` -pakket voor zowel Azure OpenAI als Microsoft Foundry Models (richt de client op het `/openai/v1/` eindpunt). Gebruik `client.responses.create` voor OpenAI-modellen zoals `gpt-5-mini`; gebruik `client.chat.completions.create` voor niet-OpenAI-modellen (bijv. Llama, Mistral) en voor de `temperature` demo's
- Gebruik `nodemon` voor ontwikkeling met automatisch opnieuw laden
- Bouw de toepassing vóór het uitvoeren: `npm run build` daarna `npm start`

### Algemene conventies

- Houd codevoorbeelden eenvoudig en leerzaam
- Voeg opmerkingen toe die belangrijke concepten uitleggen
- De code van elke les moet zelfstandig zijn en uitvoerbaar
- Gebruik consistente naamgeving: `aoai-` voorvoegsel voor Azure OpenAI, `oai-` voor de OpenAI API, `githubmodels-` voor Microsoft Foundry Models (verouderd voorvoegsel uit de tijd van GitHub Models)

## Richtlijnen voor documentatie

### Markdown-stijl

- Gebruik beschrijvende Markdown-links, met de linktekst tussen vierkante haken en de URL tussen haakjes
- Relatieve links moeten beginnen met `./` of `../`
- Alle links naar Microsoft-domeinen moeten de tracking-ID bevatten: `?WT.mc_id=academic-105485-koreyst`
- Links naar de gegenereerde `translations/` directory hebben geen tracking-ID nodig; de doelbestanden moeten wel bestaan
- Gebruik geen landspecifieke landinstellingen in URL's (vermijd `/en-us/`)
- Afbeeldingen staan in de `./images` map en hebben beschrijvende namen
- Gebruik Engelse letters, cijfers en streepjes in bestandsnamen

### Ondersteuning voor vertalingen

- De repository ondersteunt meer dan 40 talen via geautomatiseerde GitHub Actions
- Vertalingen staan in de `translations/` directory
- Dien geen gedeeltelijke vertalingen in
- Machinevertalingen worden niet geaccepteerd
- Vertaalde afbeeldingen staan in de `translated_images/` directory

## Testen en valideren

### Controles vóór indiening

Deze repository gebruikt GitHub Actions voor validatie. Voordat je PR's indient:

1. **Markdown-links controleren**:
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
   - Zorg ervoor dat alle code zonder fouten wordt uitgevoerd
   - Test waar van toepassing met zowel Azure OpenAI als de OpenAI API
   - Controleer of voorbeelden werken met Microsoft Foundry Models, indien ondersteund

### Geautomatiseerde tests

Voer vanuit de hoofdmap van de repository de gedeelde tests voor hulpprogramma's en de regressiecontroles voor wetenschappelijke voorbeelden uit:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

Bij de wetenschappelijke controles wordt notebookcode uitgevoerd met echte numerieke bibliotheken en synthetische
reacties van providers. Ze controleren niet of modellen live beschikbaar zijn, of inloggegevens kloppen, of
hoe de service zich gedraagt. Houd controles met live providers gescheiden en commit nooit hun geheimen.

## Richtlijnen voor pull requests

### Voordat je een PR indient

1. Test codewijzigingen, waar van toepassing, in zowel Python als TypeScript
2. Voer Markdown-validatie uit (wordt automatisch gestart bij een PR)
3. Zorg ervoor dat alle Microsoft-URL's tracking-ID's bevatten
4. Controleer of relatieve links geldig zijn
5. Controleer of afbeeldingen correct zijn opgenomen

### Indeling van PR-titels

- Gebruik beschrijvende titels: `[Lesson 06] Fix Python example typo` of `Update README for lesson 08`
- Verwijs waar van toepassing naar issue-nummers: `Fixes #123`

### PR-beschrijving

- Leg uit wat er is gewijzigd en waarom
- Link naar gerelateerde issues
- Vermeld bij codewijzigingen welke voorbeelden zijn getest
- Voeg bij vertaal-PR's alle bestanden voor een volledige vertaling toe

### Bijdragevereisten

- Onderteken de Microsoft CLA (automatisch bij de eerste PR)
- Fork de repository naar je account voordat je wijzigingen aanbrengt
- Eén PR per logische wijziging (combineer geen niet-gerelateerde oplossingen)
- Houd PR's waar mogelijk gericht en klein

## Veelvoorkomende workflows

### Een nieuw codevoorbeeld toevoegen

1. Ga naar de juiste lessendirectory
2. Maak een voorbeeld in de `python/` of `typescript/` subdirectory
3. Volg de naamgevingsconventie: `{provider}-{example-name}.{py|ts|js}`
4. Test met daadwerkelijke API-inloggegevens
5. Documenteer nieuwe omgevingsvariabelen in de README van de les

### Documentatie bijwerken

1. Bewerk README.md in de lessendirectory
2. Volg de Markdown-richtlijnen (tracking-ID's, relatieve links)
3. Het bijwerken van vertalingen wordt afgehandeld door GitHub Actions (bewerk ze niet handmatig)
4. Controleer of alle links geldig zijn

### Werken met Dev Containers

1. De repository bevat `.devcontainer/devcontainer.json`
2. Het script na het aanmaken installeert automatisch Python-afhankelijkheden
3. Extensies voor Python en Jupyter zijn vooraf geconfigureerd
4. De omgeving is gebaseerd op `mcr.microsoft.com/devcontainers/universal:2.13`, met Python 3.14.11 geselecteerd door de Python-functie

## Implementatie en publicatie

Dit is een leerrepository - er is geen implementatieproces. Het curriculum wordt gebruikt via:

1. **GitHub-repository**: Directe toegang tot code en documentatie
2. **GitHub Codespaces**: Direct beschikbare ontwikkelomgeving met vooraf geconfigureerde instellingen
3. **Microsoft Learn**: Inhoud kan worden overgenomen op het officiële leerplatform
4. **docsify**: Documentatiesite opgebouwd uit Markdown (zie `docsifytopdf.js` en `package.json`)

### Documentatiesite bouwen

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## Probleemoplossing

### Veelvoorkomende problemen

**Importfouten in Python**:
- Controleer of de virtuele omgeving is geactiveerd
- Voer `pip install -r requirements.txt`
- Controleer of de Python-versie 3.12 of hoger is (3.14.11 aanbevolen)

**TypeScript-buildfouten**:
- Voer `npm install` uit in de specifieke app-directory
- Controleer of de Node.js-versie compatibel is
- Wis `node_modules` en installeer opnieuw indien nodig

**Fouten bij API-verificatie**:
- Controleer of het `.env` bestand bestaat en de juiste waarden bevat
- Controleer of API-sleutels geldig en niet verlopen zijn
- Controleer of de URL's van de eindpunten juist zijn voor je regio

**Ontbrekende omgevingsvariabelen**:
- Kopieer `.env.copy` naar `.env`
- Vul alle vereiste waarden in voor de les waaraan je werkt
- Start je toepassing opnieuw nadat je wijzigingen hebt aangebracht `.env`

## Aanvullende bronnen

- [Handleiding voor het instellen van de cursus](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Richtlijnen voor bijdragen](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [Gedragscode](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [Beveiligingsbeleid](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Azure AI Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Verzameling geavanceerde codevoorbeelden](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## Projectspecifieke opmerkingen

- Dit is een **educatieve repository** gericht op leren, niet op productiecode
- Voorbeelden zijn bewust eenvoudig gehouden en gericht op het uitleggen van concepten
- De codekwaliteit wordt afgewogen tegen educatieve duidelijkheid
- Elke les staat op zichzelf en kan onafhankelijk worden gevolgd
- De repository ondersteunt meerdere API-providers: Azure OpenAI, OpenAI, Microsoft Foundry Models en offlineproviders zoals Foundry Local en Ollama
- De inhoud is meertalig, met geautomatiseerde vertaalprocessen
- Actieve community op Discord voor vragen en ondersteuning

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->