# Routekaart voor uitgebreide functies en verbeteringen

Dit document beschrijft aanbevolen uitbreidingen en verbeteringen voor het curriculum Generatieve AI voor beginners, gebaseerd op een uitgebreide codebeoordeling en analyse van best practices in de sector.

## Samenvatting

De codebase is geanalyseerd op beveiliging, codekwaliteit en educatieve effectiviteit. Dit document bevat aanbevelingen voor onmiddellijke oplossingen, verbeteringen op korte termijn en toekomstige uitbreidingen.

---

## 1. Beveiligingsverbeteringen (prioriteit: kritiek)

### 1.1 Onmiddellijke oplossingen (voltooid)

| Probleem | Getroffen bestanden | Status |
|-------|----------------|--------|
| Hardgecodeerde SECRET_KEY | `05-advanced-prompts/python/aoai-solution.py` | Opgelost |
| Validatie van omgevingsvariabelen ontbreekt | Meerdere JS/TS-bestanden | Opgelost |
| Onveilige functieaanroepen | `11-integrating-with-function-calling/js-githubmodels/app.js` | Opgelost |
| Lekken van bestandsingangen | `08-building-search-applications/scripts/` | Opgelost |
| Time-outs voor aanvragen ontbreken | `09-building-image-applications/python/` | Opgelost |

### 1.2 Aanbevolen aanvullende beveiligingsfuncties

1. **Voorbeelden van snelheidsbeperking**
   - Voeg voorbeeldcode toe die laat zien hoe snelheidsbeperking voor API-aanroepen kan worden geïmplementeerd
   - Demonstreer exponentiële back-offpatronen

2. **API-sleutelrotatie**
   - Voeg documentatie toe over best practices voor het roteren van API-sleutels
   - Neem voorbeelden op van het gebruik van Azure Key Vault of vergelijkbare services

3. **Integratie van inhoudsveiligheid**
   - Voeg voorbeelden toe met de Azure Content Safety API
   - Demonstreer patronen voor moderatie van invoer en uitvoer

---

## 2. Verbeteringen van codekwaliteit

### 2.1 Configuratiebestanden toegevoegd

| Bestand | Doel |
|------|---------|
| `.eslintrc.json` | Lintregels voor JavaScript/TypeScript |
| `.prettierrc` | Standaarden voor codeopmaak |
| `pyproject.toml` | Configuratie van Python-tools (Black, Ruff, mypy) |

### 2.2 Gedeelde hulpprogramma's gemaakt

Nieuwe module `shared/python/` met:
- `env_utils.py` - Afhandeling van omgevingsvariabelen
- `input_validation.py` - Validatie en opschoning van invoer
- `api_utils.py` - Veilige wrappers voor API-aanvragen

### 2.3 Aanbevolen codeverbeteringen

1. **Dekking van typehints**
   - Voeg typehints toe aan alle Python-bestanden
   - Schakel de strikte TypeScript-modus in voor alle TS-projecten

2. **Documentatiestandaarden**
   - Voeg docstrings toe aan alle Python-functies
   - Voeg JSDoc-opmerkingen toe aan alle JavaScript/TypeScript-functies

3. **Testframework**
   - Voeg een pytest-configuratie en voorbeeldtests toe _(gereed: pytest-configuratie in `pyproject.toml`; voorbeeldtests voor de gedeelde hulpprogramma's in [`tests/`](../../../tests) worden uitgevoerd in CI)_
   - Voeg een Jest-configuratie toe voor JavaScript/TypeScript

---

## 3. Educatieve verbeteringen

### 3.1 Nieuwe lesthema's

1. **Beveiliging in AI-toepassingen** (voorgestelde les 22)
   - Promptinjectieaanvallen en verdediging hiertegen
   - Beheer van API-sleutels
   - Inhoudsmoderatie
   - Snelheidsbeperking en misbruikpreventie

2. **Implementatie in productie** (voorgestelde les 23)
   - Containerisatie met Docker
   - CI/CD-pipelines
   - Monitoring en logboekregistratie
   - Kostenbeheer

3. **Geavanceerde RAG-technieken** (voorgestelde les 24)
   - Hybride zoeken (op trefwoorden + semantisch)
   - Strategieën voor opnieuw rangschikken
   - Multimodale RAG
   - Evaluatiemaatstaven

### 3.2 Verbeteringen van bestaande lessen

| Les | Aanbevolen verbetering |
|--------|------------------------|
| 06 - Tekstgeneratie | Voeg voorbeelden van streamingreacties toe |
| 07 - Chattoepassingen | Voeg patronen voor gespreksgeheugen toe |
| 08 - Zoektoepassingen | Voeg een vergelijking van vectordatabases toe |
| 09 - Beeldgeneratie | Voeg voorbeelden voor beeldbewerking/variaties toe |
| 11 - Functieaanroepen | Voeg parallelle functieaanroepen toe |
| 15 - RAG | Voeg een vergelijking van chunkingstrategieën toe |
| 17 - AI-agenten | Voeg orkestratie van meerdere agents toe |

---

## 4. API-modernisering

### 4.1 Verouderde API-patronen (migratie voltooid)

Alle Python- en TypeScript-**chat**-voorbeelden zijn gemigreerd van de Chat Completions API naar de **Responses API** (`client.responses.create(...)` → `response.output_text`).

| Oud patroon | Nieuw patroon | Status |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (chat) | `OpenAI(base_url="<endpoint>/openai/v1/")` (Responses API) | Voltooid |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | Voltooid |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript) | pakket `openai` `client.responses.create()` → `response.output_text` | Voltooid |
| `df.append()` (pandas) | `pd.concat()` | Voltooid |

> **Opmerking:** De bètaversie van de `azure-ai-inference` / `@azure-rest/ai-inference` SDK (`client.complete()`) is op 2026-08-26 buiten gebruik gesteld. De voorbeelden voor Microsoft Foundry Models gebruiken nu de `openai` SDK met het Foundry-eindpunt `/openai/v1/`: `client.responses.create()` voor OpenAI-modellen zoals `gpt-5-mini`, en `client.chat.completions.create()` voor niet-OpenAI-modellen (bijv. Llama) en de `temperature`-demo's. `AzureOpenAI()` blijft bewust behouden waar deze nog geldig is (embeddings en beeldgeneratie).

### 4.2 Nieuwe API-functies om te demonstreren

1. **Gestructureerde uitvoer** (OpenAI)
   - JSON-modus
   - Functieaanroepen met strikte schema's

2. **Visiemogelijkheden**
   - Beeldanalyse met GPT-4o (visie)
   - Multimodale prompts

3. **Ingebouwde tools van de Responses API** (vervangt de verouderde Assistants API)
   - Code-interpreter
   - Bestanden zoeken
   - Zoeken op het web en aangepaste tools

---

## 5. Infrastructuurverbeteringen

### 5.1 CI/CD-verbeteringen

Geïmplementeerd in [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml): linting/opmaak van Python (Ruff + Black) wordt **afgedwongen** voor de onderhouden module `shared/` met hulpprogramma's en wordt **adviserend** uitgevoerd voor de rest van het curriculum, naast een adviserende ESLint-controle voor JavaScript/TypeScript. De illustratieve basisconfiguratie was:

```yaml
# .github/workflows/code-quality.yml
name: Code Quality

on: [push, pull_request]

jobs:
  python-lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.10'
      - run: pip install ruff black mypy
      - run: ruff check .
      - run: black --check .

  js-lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: '20'
      - run: npm ci
      - run: npx eslint .
```

### 5.2 Beveiligingsscans

Geïmplementeerd in [`.github/workflows/security.yml`](../../../.github/workflows/security.yml): CodeQL-analyse voor Python en JavaScript/TypeScript (bij push, pull request en volgens een wekelijks schema), plus een afhankelijkheidsbeoordeling bij pull requests. De illustratieve basisconfiguratie was:

```yaml
# .github/workflows/security.yml
name: Security Scan

on: [push, pull_request]

jobs:
  codeql:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: github/codeql-action/init@v3
        with:
          languages: javascript, python
      - uses: github/codeql-action/analyze@v3

  dependency-review:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/dependency-review-action@v4
```

---

## 6. Verbeteringen van de ontwikkelaarservaring

### 6.1 Verbeteringen aan DevContainer

Geïmplementeerd in [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) en [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh): de container bevat nu de extensies Pylance, de Black-opmaaktool, Ruff, ESLint, Prettier en Copilot, schakelt formatteren bij opslaan in met de Black/Prettier-configuratie van de repository, en installeert de ontwikkelaarstools (`ruff`, `black`, `mypy`, `pytest`), zodat de [workflow voor codekwaliteit](../../../.github/workflows/code-quality.yml) lokaal kan worden gereproduceerd. De basisimage `mcr.microsoft.com/devcontainers/universal` bevat Python en Node al, dus er zijn geen extra functies nodig. De illustratieve basisconfiguratie was:

```json
{
  "name": "Generative AI for Beginners",
  "image": "mcr.microsoft.com/devcontainers/universal:2",
  "features": {
    "ghcr.io/devcontainers/features/python:1": {
      "version": "3.11"
    },
    "ghcr.io/devcontainers/features/node:1": {
      "version": "20"
    }
  },
  "customizations": {
    "vscode": {
      "extensions": [
        "ms-python.python",
        "ms-python.vscode-pylance",
        "ms-toolsai.jupyter",
        "dbaeumer.vscode-eslint",
        "esbenp.prettier-vscode",
        "github.copilot"
      ],
      "settings": {
        "python.formatting.provider": "black",
        "editor.formatOnSave": true
      }
    }
  },
  "postCreateCommand": "pip install -e .[dev] && npm install"
}
```

### 6.2 Interactieve speelomgeving

Overweeg het volgende toe te voegen:
- Jupyter-notebooks met vooraf ingevulde API-sleutels (via de omgeving)
- Gradio/Streamlit-demo's voor visueel ingestelde cursisten
- Interactieve quizzen om kennis te toetsen

---

## 7. Meertalige ondersteuning

### 7.1 Huidige dekking van programmeertalen

| Technologie | Behandelde lessen | Status |
|------------|-----------------|--------|
| Python | Alle | Volledig |
| TypeScript | 06-09, 11 | Gedeeltelijk |
| JavaScript | 06-08, 11 | Gedeeltelijk |
| .NET/C# | Enkele | Gedeeltelijk |

### 7.2 Aanbevolen toevoegingen

1. **Go** - Groeit in AI/ML-tools
2. **Rust** - Prestatiekritieke toepassingen
3. **Java/Kotlin** - Bedrijfstoepassingen

---

## 8. Prestatieoptimalisaties

### 8.1 Optimalisaties op codeniveau

1. **Async/await-patronen**
   - Voeg asynchrone voorbeelden toe voor batchverwerking
   - Demonstreer gelijktijdige API-aanroepen

2. **Cachestrategieën**
   - Voeg voorbeelden toe van caching van embeddings
   - Demonstreer patronen voor het cachen van reacties

3. **Tokenoptimalisatie**
   - Voeg voorbeelden toe van het gebruik van tiktoken
   - Demonstreer technieken voor promptcompressie

### 8.2 Voorbeelden van kostenoptimalisatie

Voeg voorbeelden toe die het volgende demonstreren:
- Modelselectie op basis van taakcomplexiteit
- Promptengineering voor efficiënt tokengebruik
- Batchverwerking voor bulkbewerkingen

---

## 9. Toegankelijkheid en internationalisering

### 9.1 Huidige vertaalstatus

Alle vertalingen zijn **voltooid** en worden automatisch gegenereerd door de [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst), die meer dan 50 taalversies van het curriculum maakt en synchroon houdt met de Engelse bron. Vertaalde inhoud staat onder `translations/` en gelokaliseerde afbeeldingen onder `translated_images/`; de volledige lijst met beschikbare talen staat bovenaan de README van de repository.

| Aspect | Status |
|--------|--------|
| Vertaaldekking | Volledig — meer dan 50 talen, alle lessen |
| Vertaalmethode | Automatisch via [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| Gesynchroniseerd met Engelse bron | Ja — automatisch opnieuw gegenereerd |

### 9.2 Verbeteringen van de toegankelijkheid

1. Voeg alt-tekst toe aan alle afbeeldingen
2. Zorg voor correcte syntaxisaccentuering in codevoorbeelden
3. Voeg videotranscripties toe voor alle videocontent
4. Zorg dat het kleurcontrast voldoet aan de WCAG-richtlijnen

---

## 10. Prioriteiten voor implementatie

### Fase 1: Direct (week 1-2)
- [x] Kritieke beveiligingsproblemen oplossen
- [x] Configuratie voor codekwaliteit toevoegen
- [x] Gedeelde hulpprogramma's maken
- [x] Beveiligingsrichtlijnen documenteren

### Fase 2: Korte termijn (week 3-4)
- [x] Verouderde API-patronen bijwerken (Chat Completions → Responses API, Python + TypeScript)
- [ ] Typehints toevoegen aan alle Python-bestanden (gereed voor de onderhouden module `shared/`; lesvoorbeelden zijn eenvoudig gehouden)
- [x] CI/CD-workflows voor codekwaliteit toevoegen
- [x] Workflow voor beveiligingsscans maken

### Fase 3: Middellange termijn (maand 2-3)
- [ ] Nieuwe beveiligingsles toevoegen
- [ ] Les over implementatie in productie toevoegen
- [x] DevContainer-configuratie verbeteren
- [ ] Interactieve demo's toevoegen

### Fase 4: Lange termijn (maand 4+)
- [ ] Geavanceerde RAG-les toevoegen
- [ ] Dekking van programmeertalen uitbreiden
- [ ] Uitgebreide testsuite toevoegen
- [ ] Certificeringsprogramma opzetten

---

## Conclusie

Deze routekaart biedt een gestructureerde aanpak om het curriculum Generatieve AI voor beginners te verbeteren. Door beveiligingsproblemen aan te pakken, API's te moderniseren en educatieve inhoud toe te voegen, bereidt de cursus studenten beter voor op de ontwikkeling van AI-toepassingen in de praktijk.

Open een issue in de GitHub-repository als je vragen hebt of wilt bijdragen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->