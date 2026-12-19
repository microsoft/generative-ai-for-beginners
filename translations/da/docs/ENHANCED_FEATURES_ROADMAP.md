# Roadmap for udvidede funktioner og forbedringer

Dette dokument beskriver anbefalede udvidelser og forbedringer af læseplanen Generative AI for Beginners, baseret på en omfattende kodegennemgang og analyse af bedste praksis i branchen.

## Sammenfatning

Kodebasen er blevet analyseret med hensyn til sikkerhed, kodekvalitet og læringseffektivitet. Dette dokument indeholder anbefalinger til øjeblikkelige rettelser, forbedringer på kort sigt og fremtidige udvidelser.

---

## 1. Sikkerhedsforbedringer (Prioritet: Kritisk)

### 1.1 Øjeblikkelige rettelser (Fuldført)

| Problem | Berørte filer | Status |
|-------|----------------|--------|
| Hardcodet SECRET_KEY | `05-advanced-prompts/python/aoai-solution.py` | Rettet |
| Manglende validering af miljøvariabler | Flere JS-/TS-filer | Rettet |
| Usikre funktionskald | `11-integrating-with-function-calling/js-githubmodels/app.js` | Rettet |
| Lækager af filhåndtag | `08-building-search-applications/scripts/` | Rettet |
| Manglende timeouts for anmodninger | `09-building-image-applications/python/` | Rettet |

### 1.2 Anbefalede yderligere sikkerhedsfunktioner

1. **Eksempler på hastighedsbegrænsning**
   - Tilføj eksempelkode, der viser, hvordan man implementerer hastighedsbegrænsning for API-kald
   - Vis eksempler på eksponentiel backoff

2. **Rotation af API-nøgler**
   - Tilføj dokumentation om bedste praksis for rotation af API-nøgler
   - Medtag eksempler på brug af Azure Key Vault eller lignende tjenester

3. **Integration af indholdssikkerhed**
   - Tilføj eksempler på brug af Azure Content Safety API
   - Vis mønstre for moderering af input/og output

---

## 2. Forbedringer af kodekvaliteten

### 2.1 Tilføjede konfigurationsfiler

| Fil | Formål |
|------|---------|
| `.eslintrc.json` | JavaScript-/TypeScript-lintregler |
| `.prettierrc` | Standarder for kodeformatering |
| `pyproject.toml` | Konfiguration af Python-værktøjer (Black, Ruff, mypy) |

### 2.2 Oprettede delte hjælpefunktioner

Nyt `shared/python/` modul med:
- `env_utils.py` - Håndtering af miljøvariabler
- `input_validation.py` - Validering og rensning af input
- `api_utils.py` - Sikker indpakning af API-anmodninger

### 2.3 Anbefalede kodeforbedringer

1. **Dækning af typeangivelser**
   - Tilføj typeangivelser til alle Python-filer
   - Aktivér streng TypeScript-tilstand i alle TS-projekter

2. **Dokumentationsstandarder**
   - Tilføj docstrings til alle Python-funktioner
   - Tilføj JSDoc-kommentarer til alle JavaScript-/TypeScript-funktioner

3. **Testframework**
   - Tilføj pytest-konfiguration og eksemp tests _(færdigt: pytest-konfiguration i `pyproject.toml`; eksemp tests for de delte hjælpefunktioner i [`tests/`](../../../tests) køres i CI)_
   - Tilføj Jest-konfiguration til JavaScript-/TypeScript

---

## 3. Læringsmæssige forbedringer

### 3.1 Nye emner til lektioner

1. **Sikkerhed i AI-applikationer** (Foreslået lektion 22)
   - Prompt injection-angreb og forsvar
   - Håndtering af API-nøgler
   - Indholdsmoderering
   - Hastighedsbegrænsning og forebyggelse af misbrug

2. **Produktionsudrulning** (Foreslået lektion 23)
   - Containerisering med Docker
   - CI/CD-pipelines
   - Overvågning og logning
   - Omkostningsstyring

3. **Avancerede RAG-teknikker** (Foreslået lektion 24)
   - Hybridsøgning (nøgleord + semantisk)
   - Strategier for omrangering
   - Multimodal RAG
   - Evalueringsmålinger

### 3.2 Forbedringer af eksisterende lektioner

| Lektion | Anbefalet forbedring |
|--------|------------------------|
| 06 - Tekstgenerering | Tilføj eksempler på streaming-svar |
| 07 - Chatapplikationer | Tilføj mønstre for samtalehukommelse |
| 08 - Søgeapplikationer | Tilføj sammenligning af vektordatabaser |
| 09 - Billedgenerering | Tilføj eksempler på billedredigering/og variation |
| 11 - Funktionskald | Tilføj parallelle funktionskald |
| 15 - RAG | Tilføj sammenligning af chunkingstrategier |
| 17 - AI-agenter | Tilføj orkestrering af flere agenter |

---

## 4. Modernisering af API'er

### 4.1 Forældede API-mønstre (Migration fuldført)

Alle Python- og TypeScript- **chat** eksempler er migreret fra Chat Completions API til **Responses API** (`client.responses.create(...)` → `response.output_text`).

| Gammelt mønster | Nyt mønster | Status |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (chat) | `OpenAI(base_url="<endpoint>/openai/v1/")` (Responses API) | Fuldført |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | Fuldført |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript) | `openai` pakke `client.responses.create()` → `response.output_text` | Fuldført |
| `df.append()` (pandas) | `pd.concat()` | Fuldført |

> **Bemærk:** Beta `azure-ai-inference` / `@azure-rest/ai-inference` SDK'et (`client.complete()`) blev udfaset den 2026-08-26. Eksempler på Microsoft Foundry Models bruger nu `openai` SDK'et mod Foundry- `/openai/v1/` slutpunktet: `client.responses.create()` til OpenAI-modeller såsom `gpt-5-mini`, og `client.chat.completions.create()` til modeller, der ikke er fra OpenAI (f.eks. Llama) samt `temperature` demoerne. `AzureOpenAI()` bevares med vilje, hvor det stadig er gyldigt (indlejringer og billedgenerering).

### 4.2 Nye API-funktioner, der skal demonstreres

1. **Strukturerede output** (OpenAI)
   - JSON-tilstand
   - Funktionskald med strenge skemaer

2. **Vision-funktioner**
   - Billedanalyse med GPT-4o (vision)
   - Multimodale prompts

3. **Indbyggede værktøjer i Responses API** (erstatter den ældre Assistants API)
   - Kodefortolker
   - Filsøgning
   - Websøgning og brugerdefinerede værktøjer

---

## 5. Infrastrukturforbedringer

### 5.1 CI-/CD-forbedringer

Implementeret i [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml): Python-linting/formatering (Ruff + Black) håndhæves **obligatorisk** på det vedligeholdte `shared/` modul med hjælpefunktioner og køres **vejledende** på tværs af resten af læseplanen, plus en vejledende ESLint-kontrol af JavaScript/TypeScript. Det illustrative udgangspunkt var:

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

### 5.2 Sikkerhedsscanning

Implementeret i [`.github/workflows/security.yml`](../../../.github/workflows/security.yml): CodeQL-analyse af Python og JavaScript/TypeScript (ved push, pull request og efter en ugentlig tidsplan) samt en afhængighedsgennemgang af pull requests. Det illustrative udgangspunkt var:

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

## 6. Forbedringer af udvikleroplevelsen

### 6.1 Forbedringer af DevContainer

Implementeret i [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) og [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh): containeren leveres nu med udvidelserne Pylance, Black-formateringsværktøjet, Ruff, ESLint, Prettier og Copilot, aktiverer formatering ved lagring, der er koblet til repoets Black-/Prettier-konfiguration, og installerer udviklerværktøjerne (`ruff`, `black`, `mypy`, `pytest`) så [arbejdsgangen for kodekvalitet](../../../.github/workflows/code-quality.yml) kan genskabes lokalt. Det `mcr.microsoft.com/devcontainers/universal` grundlæggende image indeholder allerede Python og Node, så der kræves ingen ekstra funktioner. Det illustrative udgangspunkt var:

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

### 6.2 Interaktiv legeplads

Overvej at tilføje:
- Jupyter-notebooks med forudfyldte API-nøgler (via miljøvariabler)
- Gradio-/Streamlit-demoer til visuelle elever
- Interaktive quizzer til vidensvurdering

---

## 7. Understøttelse af flere sprog

### 7.1 Nuværende sprogunderstøttelse

| Teknologi | Dækkede lektioner | Status |
|------------|-----------------|--------|
| Python | Alle | Fuldført |
| TypeScript | 06-09, 11 | Delvis |
| JavaScript | 06-08, 11 | Delvis |
| .NET/C# | Nogle | Delvis |

### 7.2 Anbefalede tilføjelser

1. **Go** - Værktøjer til AI/og ML i vækst
2. **Rust** - Programmer med høje krav til ydeevne
3. **Java/Kotlin** - Virksomhedsapplikationer

---

## 8. Ydeevneoptimeringer

### 8.1 Optimeringer på kodeniveau

1. **Async/Await-mønstre**
   - Tilføj async-eksempler på batchbehandling
   - Vis eksempler på samtidige API-kald

2. **Cachingstrategier**
   - Tilføj eksempler på caching af indlejringer
   - Vis mønstre for caching af svar

3. **Tokenoptimering**
   - Tilføj eksempler på brug af tiktoken
   - Vis teknikker til promptkomprimering

### 8.2 Eksempler på omkostningsoptimering

Tilføj eksempler, der demonstrerer:
- Modelvalg baseret på opgavens kompleksitet
- Prompt engineering med henblik på effektiv tokenbrug
- Batchbehandling af massehandlinger

---

## 9. Tilgængelighed og internationalisering

### 9.1 Nuværende oversættelsesstatus

Alle oversættelser er **fuldført** og genereres automatisk af [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst), som producerer og holder mere end 50 sprogversioner af læseplanen synkroniseret med den engelske kilde. Oversat indhold findes under `translations/` og lokaliserede billeder under `translated_images/`; den fulde liste over tilgængelige sprog offentliggøres øverst i repoets README.

| Område | Status |
|--------|--------|
| Oversættelsesdækning | Fuldført — mere end 50 sprog, alle lektioner |
| Oversættelsesmetode | Automatiseret via [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| Holdes synkroniseret med den engelske kilde | Ja — gendannes automatisk |

### 9.2 Forbedringer af tilgængelighed

1. Tilføj alternativ tekst til alle billeder
2. Sørg for, at kodeeksempler har korrekt syntaksfremhævning
3. Tilføj videotransskriptioner til alt videoindhold
4. Sørg for, at farvekontrasten overholder WCAG-retningslinjerne

---

## 10. Implementeringsprioritet

### Fase 1: Øjeblikkeligt (Uge 1-2)
- [x] Ret kritiske sikkerhedsproblemer
- [x] Tilføj konfiguration af kodekvalitet
- [x] Opret delte hjælpefunktioner
- [x] Dokumentér sikkerhedsretningslinjer

### Fase 2: Kort sigt (Uge 3-4)
- [x] Opdatér forældede API-mønstre (Chat Completions → Responses API, Python + TypeScript)
- [ ] Tilføj typeangivelser til alle Python-filer (færdigt for det vedligeholdte `shared/` modul; eksemplerne i lektionerne holdes enkle)
- [x] Tilføj CI-/CD-arbejdsgange for kodekvalitet
- [x] Opret arbejdsgang til sikkerhedsscanning

### Fase 3: Mellemlang sigt (Måned 2-3)
- [ ] Tilføj en ny sikkerhedslektion
- [ ] Tilføj en lektion om produktionsudrulning
- [x] Forbedr DevContainer-opsætningen
- [ ] Tilføj interaktive demoer

### Fase 4: Lang sigt (Måned 4+)
- [ ] Tilføj en avanceret RAG-lektion
- [ ] Udvid sprogunderstøttelsen
- [ ] Tilføj en omfattende testpakke
- [ ] Opret et certificeringsprogram

---

## Konklusion

Denne roadmap giver en struktureret tilgang til at forbedre læseplanen Generative AI for Beginners. Ved at håndtere sikkerhedsproblemer, modernisere API'er og tilføje læringsindhold vil kurset bedre forberede eleverne på udvikling af AI-applikationer i den virkelige verden.

Hvis du har spørgsmål eller vil bidrage, kan du oprette et issue i GitHub-repositoriet.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->