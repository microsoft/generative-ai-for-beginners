# Färdplan för utökade funktioner och förbättringar

Det här dokumentet beskriver rekommenderade utökningar och förbättringar av läroplanen Generative AI for Beginners, baserat på en omfattande kodgranskning och analys av branschens bästa praxis.

## Sammanfattning

Kodbasen har analyserats med avseende på säkerhet, kodkvalitet och pedagogisk effektivitet. Det här dokumentet innehåller rekommendationer för omedelbara korrigeringar, förbättringar på kort sikt och framtida utökningar.

---

## 1. Säkerhetsförbättringar (prioritet: kritisk)

### 1.1 Omedelbara korrigeringar (slutförda)

| Problem | Berörda filer | Status |
|-------|----------------|--------|
| Hårdkodad SECRET_KEY | `05-advanced-prompts/python/aoai-solution.py` | Åtgärdat |
| Validering av miljövariabler saknas | Flera JS/TS-filer | Åtgärdat |
| Osäkra funktionsanrop | `11-integrating-with-function-calling/js-githubmodels/app.js` | Åtgärdat |
| Filhandtag läcker | `08-building-search-applications/scripts/` | Åtgärdat |
| Tidsgränser för begäranden saknas | `09-building-image-applications/python/` | Åtgärdat |

### 1.2 Rekommenderade ytterligare säkerhetsfunktioner

1. **Exempel på hastighetsbegränsning**
   - Lägg till exempelkod som visar hur man implementerar hastighetsbegränsning för API-anrop
   - Visa mönster för exponentiell backoff

2. **Rotation av API-nycklar**
   - Lägg till dokumentation om bästa praxis för rotation av API-nycklar
   - Ta med exempel på användning av Azure Key Vault eller liknande tjänster

3. **Integrering av innehållssäkerhet**
   - Lägg till exempel som använder Azure Content Safety API
   - Visa mönster för moderering av indata och utdata

---

## 2. Förbättringar av kodkvaliteten

### 2.1 Konfigurationsfiler tillagda

| Fil | Syfte |
|------|---------|
| `.eslintrc.json` | Lintningsregler för JavaScript/TypeScript |
| `.prettierrc` | Standarder för kodformatering |
| `pyproject.toml` | Konfiguration av Python-verktyg (Black, Ruff, mypy) |

### 2.2 Delade verktyg skapade

Ny `shared/python/`-modul med:
- `env_utils.py` - Hantering av miljövariabler
- `input_validation.py` - Indatavalidering och sanering
- `api_utils.py` - Säkra omslag för API-begäranden

### 2.3 Rekommenderade kodförbättringar

1. **Täckning av typannoteringar**
   - Lägg till typannoteringar i alla Python-filer
   - Aktivera strikt TypeScript-läge i alla TS-projekt

2. **Dokumentationsstandarder**
   - Lägg till docstrings i alla Python-funktioner
   - Lägg till JSDoc-kommentarer i alla JavaScript-/TypeScript-funktioner

3. **Testningsramverk**
   - Lägg till pytest-konfiguration och exempeltester _(klart: pytest-konfiguration i `pyproject.toml`; exempeltester för de delade verktygen i [`tests/`](../../../tests) körs i CI)_
   - Lägg till Jest-konfiguration för JavaScript/TypeScript

---

## 3. Pedagogiska förbättringar

### 3.1 Nya lektionsämnen

1. **Säkerhet i AI-applikationer** (föreslagen lektion 22)
   - Promptinjektionsattacker och försvar
   - Hantering av API-nycklar
   - Innehållsmoderering
   - Hastighetsbegränsning och förebyggande av missbruk

2. **Produktionsdistribution** (föreslagen lektion 23)
   - Containerisering med Docker
   - CI/CD-pipelines
   - Övervakning och loggning
   - Kostnadshantering

3. **Avancerade RAG-tekniker** (föreslagen lektion 24)
   - Hybridsökning (nyckelord + semantik)
   - Strategier för omrankning
   - Multimodal RAG
   - Utvärderingsmått

### 3.2 Förbättringar av befintliga lektioner

| Lektion | Rekommenderad förbättring |
|--------|------------------------|
| 06 - Textgenerering | Lägg till exempel på strömmade svar |
| 07 - Chattapplikationer | Lägg till mönster för konversationsminne |
| 08 - Sökapplikationer | Lägg till jämförelse av vektordatabaser |
| 09 - Bildgenerering | Lägg till exempel på bildredigering/variation |
| 11 - Funktionsanrop | Lägg till parallella funktionsanrop |
| 15 - RAG | Lägg till jämförelse av strategier för chunkning |
| 17 - AI-agenter | Lägg till orkestrering av flera agenter |

---

## 4. Modernisering av API:er

### 4.1 Föråldrade API-mönster (migreringen slutförd)

Alla Python- och TypeScript-exempel för **chatt** har migrerats från Chat Completions API till **Responses API** (`client.responses.create(...)` → `response.output_text`).

| Gammalt mönster | Nytt mönster | Status |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (chatt) | `OpenAI(base_url="<endpoint>/openai/v1/")` (Responses API) | Slutfört |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | Slutfört |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript) | `openai`-paketet `client.responses.create()` → `response.output_text` | Slutfört |
| `df.append()` (pandas) | `pd.concat()` | Slutfört |

> **Obs!** Betaversionen av SDK:t `azure-ai-inference` / `@azure-rest/ai-inference` (`client.complete()`) avvecklades 2026-08-26. Exempel för Microsoft Foundry Models använder nu SDK:t `openai` mot Foundry-slutpunkten `/openai/v1/`: `client.responses.create()` för OpenAI-modeller som `gpt-5-mini`, och `client.chat.completions.create()` för modeller som inte kommer från OpenAI (t.ex. Llama) samt demonstrationerna `temperature`. `AzureOpenAI()` behålls avsiktligt där det fortfarande är giltigt (embeddings och bildgenerering).

### 4.2 Nya API-funktioner att demonstrera

1. **Strukturerade utdata** (OpenAI)
   - JSON-läge
   - Funktionsanrop med strikta scheman

2. **Visuella funktioner**
   - Bildanalys med GPT-4o (vision)
   - Multimodala promptar

3. **Inbyggda verktyg i Responses API** (ersätter det äldre Assistants API)
   - Kodtolk
   - Filsökning
   - Webbsökning och anpassade verktyg

---

## 5. Infrastrukturförbättringar

### 5.1 Förbättringar av CI/CD

Implementerat i [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml): lintning/formatering av Python (Ruff + Black) **upprätthålls** för den underhållna verktygsmodulen `shared/` och körs **vägledande** för resten av läroplanen, plus en vägledande ESLint-genomgång för JavaScript/TypeScript. Den illustrativa grundkonfigurationen var:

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

### 5.2 Säkerhetsskanning

Implementerat i [`.github/workflows/security.yml`](../../../.github/workflows/security.yml): CodeQL-analys för Python och JavaScript/TypeScript (vid push, pull-begäran och enligt ett veckoschema) samt granskning av beroenden vid pull-begäranden. Den illustrativa grundkonfigurationen var:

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

## 6. Förbättringar av utvecklarupplevelsen

### 6.1 Förbättringar av DevContainer

Implementerat i [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) och [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh): containern levereras nu med tilläggen Pylance, Black-formateraren, Ruff, ESLint, Prettier och Copilot, aktiverar formatering vid sparning enligt repo-konfigurationen för Black/Prettier och installerar utvecklarverktygen (`ruff`, `black`, `mypy`, `pytest`) så att [arbetsflödet för kodkvalitet](../../../.github/workflows/code-quality.yml) kan återskapas lokalt. Grundavbildningen `mcr.microsoft.com/devcontainers/universal` innehåller redan Python och Node, så inga ytterligare funktioner krävs. Den illustrativa grundkonfigurationen var:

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

### 6.2 Interaktiv lekplats

Överväg att lägga till:
- Jupyter-anteckningsböcker med förifyllda API-nycklar (via miljön)
- Gradio-/Streamlit-demonstrationer för visuella inlärare
- Interaktiva kunskapstest

---

## 7. Stöd för flera språk

### 7.1 Nuvarande språkstöd

| Teknik | Lektioner som omfattas | Status |
|------------|-----------------|--------|
| Python | Alla | Komplett |
| TypeScript | 06-09, 11 | Delvis |
| JavaScript | 06-08, 11 | Delvis |
| .NET/C# | Vissa | Delvis |

### 7.2 Rekommenderade tillägg

1. **Go** - Växande inom AI/ML-verktyg
2. **Rust** - Prestandakritiska applikationer
3. **Java/Kotlin** - Företagsapplikationer

---

## 8. Prestandaoptimeringar

### 8.1 Optimeringar på kodnivå

1. **Async/await-mönster**
   - Lägg till asynkrona exempel för batchbearbetning
   - Visa samtidiga API-anrop

2. **Strategier för cachning**
   - Lägg till exempel på cachning av embeddings
   - Visa mönster för cachning av svar

3. **Tokenoptimering**
   - Lägg till exempel på användning av tiktoken
   - Visa tekniker för promptkomprimering

### 8.2 Exempel på kostnadsoptimering

Lägg till exempel som visar:
- Modellval baserat på uppgiftens komplexitet
- Promptteknik för effektiv tokenanvändning
- Batchbearbetning för massåtgärder

---

## 9. Tillgänglighet och internationalisering

### 9.1 Aktuell översättningsstatus

Alla översättningar är **kompletta** och genereras automatiskt av [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst), som skapar och håller över 50 språkversioner av läroplanen synkroniserade med den engelska källan. Översatt innehåll finns under `translations/` och lokaliserade bilder under `translated_images/`; den fullständiga listan över tillgängliga språk publiceras högst upp i lagringsplatsens README.

| Aspekt | Status |
|--------|--------|
| Översättningstäckning | Komplett — över 50 språk, alla lektioner |
| Översättningsmetod | Automatiserad via [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| Hålls synkroniserad med den engelska källan | Ja — genereras automatiskt på nytt |

### 9.2 Tillgänglighetsförbättringar

1. Lägg till alternativtext till alla bilder
2. Se till att kodexempel har korrekt syntaxmarkering
3. Lägg till videotranskriptioner för allt videoinnehåll
4. Se till att färgkontrasten uppfyller WCAG-riktlinjerna

---

## 10. Implementeringsprioritet

### Fas 1: Omedelbart (vecka 1–2)
- [x] Åtgärda kritiska säkerhetsproblem
- [x] Lägg till konfiguration för kodkvalitet
- [x] Skapa delade verktyg
- [x] Dokumentera säkerhetsriktlinjer

### Fas 2: Kort sikt (vecka 3–4)
- [x] Uppdatera föråldrade API-mönster (Chat Completions → Responses API, Python + TypeScript)
- [ ] Lägg till typannoteringar i alla Python-filer (klart för den underhållna modulen `shared/`; lektionsexemplen har hållits enkla)
- [x] Lägg till CI/CD-arbetsflöden för kodkvalitet
- [x] Skapa arbetsflöde för säkerhetsskanning

### Fas 3: Medellång sikt (månad 2–3)
- [ ] Lägg till en ny säkerhetslektion
- [ ] Lägg till en lektion om produktionsdistribution
- [x] Förbättra DevContainer-konfigurationen
- [ ] Lägg till interaktiva demonstrationer

### Fas 4: Lång sikt (månad 4+)
- [ ] Lägg till en avancerad RAG-lektion
- [ ] Utöka språkstödet
- [ ] Lägg till en omfattande testsvit
- [ ] Skapa ett certifieringsprogram

---

## Slutsats

Den här färdplanen ger en strukturerad metod för att förbättra läroplanen Generative AI for Beginners. Genom att hantera säkerhetsproblem, modernisera API:er och lägga till pedagogiskt innehåll förbereder kursen studenterna bättre för utveckling av AI-applikationer i verkliga miljöer.

Om du har frågor eller vill bidra kan du öppna ett ärende i GitHub-lagringsplatsen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->