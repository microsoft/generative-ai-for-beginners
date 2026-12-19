# Roadmap voor uitgebreide functies en verbeteringen

Dit document beschrijft aanbevolen uitbreidingen en verbeteringen voor het curriculum Generatieve AI voor beginners, op basis van een uitgebreide codebeoordeling en analyse van best practices in de sector.

## Samenvatting

De codebase is geanalyseerd op het gebied van beveiliging, codekwaliteit en educatieve effectiviteit. Dit document bevat aanbevelingen voor directe oplossingen, verbeteringen op korte termijn en toekomstige uitbreidingen.

---

## 1. Beveiligingsverbeteringen (Prioriteit: kritiek)

### 1.1 Directe oplossingen (Voltooid)

| Probleem | Betrokken bestanden | Status |
|-------|----------------|--------|
| Hardcoded SECRET_KEY | `05-advanced-prompts/python/aoai-solution.py` | Opgelost |
| Validatie van omgevingsvariabelen ontbreekt | Meerdere JS-/TS-bestanden | Opgelost |
| Onveilige functieaanroepen | `11-integrating-with-function-calling/js-githubmodels/app.js` | Opgelost |
| Lekkende bestandsdescriptors | `08-building-search-applications/scripts/` | Opgelost |
| Time-outs voor aanvragen ontbreken | `09-building-image-applications/python/` | Opgelost |

### 1.2 Aanbevolen aanvullende beveiligingsfuncties

1. **Voorbeelden van snelheidsbegrenzing**
   - Voeg voorbeeldcode toe die laat zien hoe snelheidsbegrenzing voor API-aanroepen kan worden geïmplementeerd
   - Laat patronen voor exponentiële back-off zien

2. **Rotatie van API-sleutels**
   - Voeg documentatie toe over aanbevolen procedures voor het roteren van API-sleutels
   - Voeg voorbeelden toe van het gebruik van Azure Key Vault of vergelijkbare services

3. **Integratie van inhoudsveiligheid**
   - Voeg voorbeelden toe van het gebruik van de Azure Content Safety API
   - Laat patronen zien voor moderatie van invoer/en uitvoer

---

## 2. Verbeteringen van de codekwaliteit

### 2.1 Toegevoegde configuratiebestanden

| Bestand | Doel |
|------|---------|
| `.eslintrc.json` | Lintregels voor JavaScript/TypeScript |
| `.prettierrc` | Standaarden voor codeopmaak |
| `pyproject.toml` | Configuratie van Python-hulpmiddelen (Black, Ruff, mypy) |

### 2.2 Gedeelde hulpprogramma's gemaakt

Nieuwe `shared/python/` module met:
- `env_utils.py` - Omgaan met omgevingsvariabelen
- `input_validation.py` - Invoervalidatie en opschoning
- `api_utils.py` - Veilige wrappers voor API-aanvragen

### 2.3 Aanbevolen codeverbeteringen

1. **Dekking van type-aanduidingen**
   - Voeg type-aanduidingen toe aan alle Python-bestanden
   - Schakel de strikte TypeScript-modus in voor alle TS-projecten

2. **Documentatiestandaarden**
   - Voeg docstrings toe aan alle Python-functies
   - Voeg JSDoc-opmerkingen toe aan alle JavaScript-/en TypeScript-functies

3. **Testframework**
   - Voeg pytest-configuratie en voorbeeldtests toe _(gereed: pytest-configuratie in `pyproject.toml`; voorbeeldtests voor de gedeelde hulpprogramma's in [`tests/`](../../../tests) uitgevoerd in CI)_
   - Voeg Jest-configuratie toe voor JavaScript-/en TypeScript

---

## 3. Educatieve uitbreidingen

### 3.1 Nieuwe lesthema's

1. **Beveiliging in AI-toepassingen** (Voorgestelde les 22)
   - Promptinjectieaanvallen en verdediging
   - Beheer van API-sleutels
   - Inhoudsmoderatie
   - Snelheidsbegrenzing en misbruikpreventie

2. **Implementatie in productie** (Voorgestelde les 23)
   - Containerisatie met Docker
   - CI-/CD-pijplijnen
   - Bewaking en logboekregistratie
   - Kostenbeheer

3. **Geavanceerde RAG-technieken** (Voorgestelde les 24)
   - Hybride zoeken (op trefwoorden + semantisch)
   - Strategieën voor herordening
   - Multimodale RAG
   - Evaluatiestatistieken

### 3.2 Verbeteringen van bestaande lessen

| Les | Aanbevolen verbetering |
|--------|------------------------|
| 06 - Tekstgeneratie | Voeg voorbeelden van streamingreacties toe |
| 07 - Chattoepassingen | Voeg patronen voor gespreksgeheugen toe |
| 08 - Zoektoepassingen | Voeg een vergelijking van vectordatabases toe |
| 09 - Afbeeldingsgeneratie | Voeg voorbeelden toe voor het bewerken van afbeeldingen/en het genereren van variaties |
| 11 - Functieaanroepen | Voeg parallelle functieaanroepen toe |
| 15 - RAG | Voeg een vergelijking van chunkingstrategieën toe |
| 17 - AI-agenten | Voeg orkestratie van meerdere agents toe |

---

## 4. Modernisering van API's

### 4.1 Verouderde API-patronen (Migratie voltooid)

Alle Python- en TypeScript- **chat-** voorbeelden zijn gemigreerd van de Chat Completions-API naar de **Responses-API** (`client.responses.create(...)` → `response.output_text`).

| Oud patroon | Nieuw patroon | Status |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (chat) | `OpenAI(base_url="<endpoint>/openai/v1/")` (Responses-API) | Voltooid |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | Voltooid |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript) | `openai` pakket `client.responses.create()` → `response.output_text` | Voltooid |
| `df.append()` (pandas) | `pd.concat()` | Voltooid |

> **Opmerking:** De bèta- `azure-ai-inference` / `@azure-rest/ai-inference` SDK (`client.complete()`) is op 2026-08-26 buiten gebruik gesteld. Voorbeelden van Microsoft Foundry Models gebruiken nu de `openai` SDK met het Foundry- `/openai/v1/` eindpunt: `client.responses.create()` voor OpenAI-modellen zoals `gpt-5-mini`, en `client.chat.completions.create()` voor niet-OpenAI-modellen (bijv. Llama) en de `temperature` demo's. `AzureOpenAI()` wordt bewust behouden waar dit nog geldig is (embeddings en afbeeldingsgeneratie).

### 4.2 Nieuwe API-functies om te demonstreren

1. **Gestructureerde uitvoer** (OpenAI)
   - JSON-modus
   - Functieaanroepen met strikte schema's

2. **Visiemogelijkheden**
   - Afbeeldingsanalyse met GPT-4o (vision)
   - Multimodale prompts

3. **Ingebouwde hulpprogramma's van de Responses-API** (vervangt de verouderde Assistants-API)
   - Code-interpreter
   - Bestanden zoeken
   - Webzoeken en aangepaste hulpprogramma's

---

## 5. Infrastructuurverbeteringen

### 5.1 Verbeteringen van CI/CD

Geïmplementeerd in [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml): linting voor Python/opmaak (Ruff + Black) wordt **afgedwongen** voor de onderhouden `shared/` hulpprogrammamodule en wordt als adviescontrole uitgevoerd voor de rest van het curriculum, naast een adviserende ESLint-controle voor JavaScript **als advies** in het hele curriculum, plus een adviserende ESLint-controle voor JavaScript-/en TypeScript-code. De illustratieve basisconfiguratie was:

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

Geïmplementeerd in [`.github/workflows/security.yml`](../../../.github/workflows/security.yml): CodeQL-analyse voor Python en JavaScript/en TypeScript (bij push, pull request en volgens een wekelijks schema) plus een afhankelijkheidscontrole bij pull requests. De illustratieve basisconfiguratie was:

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

### 6.1 Verbeteringen van DevContainer

Geïmplementeerd in [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) en [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh): de container bevat nu de extensies Pylance, de Black-opmaakmodule, Ruff, ESLint, Prettier en Copilot, schakelt opmaak bij opslaan in met de Black-/en Prettier-configuratie van de repository en installeert de ontwikkelaarshulpmiddelen (`ruff`, `black`, `mypy`, `pytest`) zodat de [workflow voor codekwaliteit](../../../.github/workflows/code-quality.yml) lokaal kan worden gereproduceerd. De `mcr.microsoft.com/devcontainers/universal` basisimage bevat Python en Node al, dus er zijn geen extra functies nodig. De illustratieve basisconfiguratie was:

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

### 6.2 Interactieve playground

Overweeg het volgende toe te voegen:
- Jupyter-notebooks met vooraf ingevulde API-sleutels (via omgevingsvariabelen)
- Gradio-/en Streamlit-demo's voor visueel ingestelde cursisten
- Interactieve quizzen om kennis te toetsen

---

## 7. Ondersteuning voor meerdere programmeertalen

### 7.1 Huidige taaldekking

| Technologie | Behandelde lessen | Status |
|------------|-----------------|--------|
| Python | Alle | Volledig |
| TypeScript | 06-09, 11 | Gedeeltelijk |
| JavaScript | 06-08, 11 | Gedeeltelijk |
| .NET/C## | Enkele | Gedeeltelijk |

### 7.2 Aanbevolen toevoegingen

1. **Go** - Groeiende hoeveelheid AI-/en ML-hulpmiddelen
2. **Rust** - Prestatiekritieke toepassingen
3. **Java/Kotlin** - Bedrijfstoepassingen

---

## 8. Prestatieoptimalisaties

### 8.1 Optimalisaties op codeniveau

1. **Async/Await-patronen**
   - Voeg async-voorbeelden voor batchverwerking toe
   - Laat gelijktijdige API-aanroepen zien

2. **Cachestrategieën**
   - Voeg voorbeelden toe voor het cachen van embeddings
   - Laat patronen voor het cachen van reacties zien

3. **Tokenoptimalisatie**
   - Voeg voorbeelden toe van het gebruik van tiktoken
   - Laat technieken voor promptcompressie zien

### 8.2 Voorbeelden van kostenoptimalisatie

Voeg voorbeelden toe die het volgende laten zien:
- Modelselectie op basis van de complexiteit van de taak
- Prompt engineering voor efficiënt tokengebruik
- Batchverwerking voor bulkbewerkingen

---

## 9. Toegankelijkheid en internationalisering

### 9.1 Huidige vertaalstatus

Alle vertalingen zijn **volledig** en worden automatisch gegenereerd door de [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst), die meer dan 50 taalversies van het curriculum maakt en synchroniseert met de Engelse bron. Vertaalde inhoud staat onder `translations/` en gelokaliseerde afbeeldingen onder `translated_images/`; de volledige lijst met beschikbare talen staat bovenaan de README van de repository.

| Aspect | Status |
|--------|--------|
| Dekking van vertalingen | Volledig — meer dan 50 talen, alle lessen |
| Vertaalmethode | Automatisch via [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| Gesynchroniseerd met de Engelse bron | Ja — automatisch opnieuw gegenereerd |

### 9.2 Verbeteringen van toegankelijkheid

1. Voeg alternatieve tekst toe aan alle afbeeldingen
2. Zorg voor correcte syntaxisaccentuering in codevoorbeelden
3. Voeg transcripties toe voor alle videocontent
4. Zorg dat het kleurcontrast voldoet aan de WCAG-richtlijnen

---

## 10. Prioriteiten voor implementatie

### Fase 1: direct (Week 1-2)
- [x] Los kritieke beveiligingsproblemen op
- [x] Voeg configuratie voor codekwaliteit toe
- [x] Maak gedeelde hulpprogramma's
- [x] Documenteer beveiligingsrichtlijnen

### Fase 2: korte termijn (Week 3-4)
- [x] Werk verouderde API-patronen bij (Chat Completions → Responses API, Python + TypeScript)
- [ ] Voeg type-aanduidingen toe aan alle Python-bestanden (gereed voor de onderhouden `shared/` module; lesvoorbeelden eenvoudig gehouden)
- [x] Voeg CI-/CD-workflows voor codekwaliteit toe
- [x] Maak een workflow voor beveiligingsscans

### Fase 3: middellange termijn (Maand 2-3)
- [ ] Voeg een nieuwe les over beveiliging toe
- [ ] Voeg een les over implementatie in productie toe
- [x] Verbeter de DevContainer-configuratie
- [ ] Voeg interactieve demo's toe

### Fase 4: lange termijn (Maand 4+)
- [ ] Voeg een les over geavanceerde RAG toe
- [ ] Breid de taaldekking uit
- [ ] Voeg een uitgebreide testsuite toe
- [ ] Ontwikkel een certificeringsprogramma

---

## Conclusie

Deze roadmap biedt een gestructureerde aanpak om het curriculum Generatieve AI voor beginners te verbeteren. Door beveiligingsproblemen aan te pakken, API's te moderniseren en educatieve inhoud toe te voegen, bereidt de cursus studenten beter voor op de ontwikkeling van AI-toepassingen in de praktijk.

Voor vragen of bijdragen kun je een issue openen in de GitHub-repository.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->