# Køreplan for udvidede funktioner og forbedringer

Dette dokument beskriver anbefalede udvidelser og forbedringer af pensum for Generativ AI for begyndere, baseret på en omfattende kodegennemgang og analyse af branchens bedste praksis.

## Resumé

Kodebasen er blevet analyseret med fokus på sikkerhed, kodekvalitet og pædagogisk effektivitet. Dette dokument indeholder anbefalinger til øjeblikkelige rettelser, forbedringer på kort sigt og fremtidige udvidelser.

---

## 1. Sikkerhedsforbedringer (prioritet: kritisk)

### 1.1 Øjeblikkelige rettelser (gennemført)

| Problem | Berørte filer | Status |
|-------|----------------|--------|
| Hardkodet SECRET_KEY | `05-advanced-prompts/python/aoai-solution.py` | Rettet |
| Manglende validering af miljøvariabler | Flere JS/TS-filer | Rettet |
| Usikre funktionskald | `11-integrating-with-function-calling/js-githubmodels/app.js` | Rettet |
| Filhåndtag, der ikke lukkes | `08-building-search-applications/scripts/` | Rettet |
| Manglende timeout for forespørgsler | `09-building-image-applications/python/` | Rettet |

### 1.2 Yderligere anbefalede sikkerhedsfunktioner

1. **Eksempler på hastighedsbegrænsning**
   - Tilføj eksempelkode, der viser, hvordan man implementerer hastighedsbegrænsning for API-kald
   - Demonstrer mønstre for eksponentiel tilbagekobling

2. **Rotation af API-nøgler**
   - Tilføj dokumentation om bedste praksis for rotation af API-nøgler
   - Medtag eksempler på brug af Azure Key Vault eller lignende tjenester

3. **Integration af indholdssikkerhed**
   - Tilføj eksempler, der bruger Azure Content Safety API
   - Demonstrer mønstre for moderering af input/output

---

## 2. Forbedringer af kodekvaliteten

### 2.1 Tilføjede konfigurationsfiler

| Fil | Formål |
|------|---------|
| `.eslintrc.json` | Regler for linting af JavaScript/TypeScript |
| `.prettierrc` | Standarder for kodeformatering |
| `pyproject.toml` | Konfiguration af Python-værktøjer (Black, Ruff, mypy) |

### 2.2 Oprettede fælles hjælpeværktøjer

Nyt modul `shared/python/` med:
- `env_utils.py` - Håndtering af miljøvariabler
- `input_validation.py` - Validering og rensning af input
- `api_utils.py` - Sikre omslag til API-forespørgsler

### 2.3 Anbefalede kodeforbedringer

1. **Dækning af typeannoteringer**
   - Tilføj typeannoteringer til alle Python-filer
   - Aktivér streng TypeScript-tilstand i alle TS-projekter

2. **Dokumentationsstandarder**
   - Tilføj docstrings til alle Python-funktioner
   - Tilføj JSDoc-kommentarer til alle JavaScript-/TypeScript-funktioner

3. **Testframework**
   - Tilføj pytest-konfiguration og eksempler på test _(udført: pytest-konfiguration i `pyproject.toml`; eksempler på test af de fælles hjælpeværktøjer i [`tests/`](../../../tests) køres i CI)_
   - Tilføj Jest-konfiguration til JavaScript/TypeScript

---

## 3. Pædagogiske forbedringer

### 3.1 Nye lektionsemner

1. **Sikkerhed i AI-applikationer** (foreslået lektion 22)
   - Prompt-injektionsangreb og forsvar mod dem
   - Håndtering af API-nøgler
   - Indholdsmoderering
   - Hastighedsbegrænsning og forebyggelse af misbrug

2. **Produktionsudrulning** (foreslået lektion 23)
   - Containerisering med Docker
   - CI/CD-pipelines
   - Overvågning og logning
   - Omkostningsstyring

3. **Avancerede RAG-teknikker** (foreslået lektion 24)
   - Hybrid søgning (søgeord + semantisk)
   - Strategier for omrangering
   - Multimodal RAG
   - Evalueringsmålinger

### 3.2 Forbedringer af eksisterende lektioner

| Lektion | Anbefalet forbedring |
|--------|------------------------|
| 06 - Tekstgenerering | Tilføj eksempler på streaming af svar |
| 07 - Chatapplikationer | Tilføj mønstre for samtalehukommelse |
| 08 - Søgeapplikationer | Tilføj sammenligning af vektordatabaser |
| 09 - Billedgenerering | Tilføj eksempler på billedredigering/-variation |
| 11 - Funktionskald | Tilføj parallelle funktionskald |
| 15 - RAG | Tilføj sammenligning af chunking-strategier |
| 17 - AI-agenter | Tilføj orkestrering af flere agenter |

---

## 4. Modernisering af API'er

### 4.1 Forældede API-mønstre (migrering gennemført)

Alle Python- og TypeScript-eksempler på **chat** er migreret fra Chat Completions API til **Responses API** (`client.responses.create(...)` → `response.output_text`).

| Gammelt mønster | Nyt mønster | Status |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (chat) | `OpenAI(base_url="<endpoint>/openai/v1/")` (Responses API) | Gennemført |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | Gennemført |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript) | `openai`-pakke `client.responses.create()` → `response.output_text` | Gennemført |
| `df.append()` (pandas) | `pd.concat()` | Gennemført |

> **Bemærk:** Beta-SDK'et `azure-ai-inference` / `@azure-rest/ai-inference` (`client.complete()`) blev udfaset den 2026-08-26. Eksemplerne på Microsoft Foundry Models bruger nu SDK'et `openai` mod Foundry-`/openai/v1/`-slutpunktet: `client.responses.create()` for OpenAI-modeller som `gpt-5-mini` og `client.chat.completions.create()` for ikke-OpenAI-modeller (f.eks. Llama) samt demonstrationerne af `temperature`. `AzureOpenAI()` er bevidst bevaret, hvor det stadig er gyldigt (indlejringer og billedgenerering).

### 4.2 Nye API-funktioner, der skal demonstreres

1. **Strukturerede output** (OpenAI)
   - JSON-tilstand
   - Funktionskald med strenge skemaer

2. **Visionfunktioner**
   - Billedanalyse med GPT-4o (vision)
   - Multimodale prompts

3. **Indbyggede værktøjer i Responses API** (afløser det forældede Assistants API)
   - Kodefortolker
   - Filsøgning
   - Websøgning og brugerdefinerede værktøjer

---

## 5. Infrastrukturforbedringer

### 5.1 CI/CD-forbedringer

Implementeret i [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml): Python-linting/-formatering (Ruff + Black) **håndhæves** for det vedligeholdte `shared/`-hjælpeværktøjsmodul og køres **vejledende** på resten af pensum, sammen med en vejledende ESLint-kørsel for JavaScript/TypeScript. Det illustrative udgangspunkt var:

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

Implementeret i [`.github/workflows/security.yml`](../../../.github/workflows/security.yml): CodeQL-analyse af Python og JavaScript/TypeScript (ved push, pull requests og efter en ugentlig tidsplan) samt en gennemgang af afhængigheder ved pull requests. Det illustrative udgangspunkt var:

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

Implementeret i [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) og [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh): containeren leveres nu med udvidelserne Pylance, Black formatter, Ruff, ESLint, Prettier og Copilot, aktiverer formatering ved lagring, som bruger repoets Black-/Prettier-konfiguration, og installerer udviklerværktøjerne (`ruff`, `black`, `mypy`, `pytest`), så [arbejdsgangen for kodekvalitet](../../../.github/workflows/code-quality.yml) kan genskabes lokalt. Basisafbildningen `mcr.microsoft.com/devcontainers/universal` indeholder allerede Python og Node, så der kræves ingen ekstra funktioner. Det illustrative udgangspunkt var:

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
- Jupyter-notesbøger med forudfyldte API-nøgler (via miljøet)
- Gradio-/Streamlit-demonstrationer til visuelle lærende
- Interaktive quizzer til vurdering af viden

---

## 7. Understøttelse af flere programmeringssprog

### 7.1 Nuværende sprogunderstøttelse

| Teknologi | Dækkede lektioner | Status |
|------------|-----------------|--------|
| Python | Alle | Fuldført |
| TypeScript | 06-09, 11 | Delvis |
| JavaScript | 06-08, 11 | Delvis |
| .NET/C# | Nogle | Delvis |

### 7.2 Anbefalede tilføjelser

1. **Go** - Voksende inden for AI/ML-værktøjer
2. **Rust** - Ydeevnekritiske applikationer
3. **Java/Kotlin** - Virksomhedsapplikationer

---

## 8. Ydeevneoptimeringer

### 8.1 Optimeringer på kodeniveau

1. **Async/await-mønstre**
   - Tilføj async-eksempler til batchbehandling
   - Demonstrer samtidige API-kald

2. **Strategier for caching**
   - Tilføj eksempler på caching af indlejringer
   - Demonstrer mønstre for caching af svar

3. **Tokenoptimering**
   - Tilføj eksempler på brug af tiktoken
   - Demonstrer teknikker til promptkomprimering

### 8.2 Eksempler på omkostningsoptimering

Tilføj eksempler, der demonstrerer:
- Valg af model baseret på opgavens kompleksitet
- Prompt engineering med henblik på effektiv brug af tokens
- Batchbehandling til masseoperationer

---

## 9. Tilgængelighed og internationalisering

### 9.1 Nuværende oversættelsesstatus

Alle oversættelser er **færdige** og genereres automatisk af [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst), som producerer og holder mere end 50 sprogversioner af pensum synkroniseret med den engelske kilde. Oversat indhold findes under `translations/`, og lokaliserede billeder under `translated_images/`; den fulde liste over tilgængelige sprog offentliggøres øverst i repoets README.

| Aspekt | Status |
|--------|--------|
| Oversættelsesdækning | Færdig — over 50 sprog, alle lektioner |
| Oversættelsesmetode | Automatisk via [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| Holdes synkroniseret med den engelske kilde | Ja — genereres automatisk igen |

### 9.2 Forbedringer af tilgængelighed

1. Tilføj alternativ tekst til alle billeder
2. Sørg for, at kodeeksempler har korrekt syntaksfremhævning
3. Tilføj videotransskriptioner til alt videoindhold
4. Sørg for, at farvekontrasten overholder WCAG-retningslinjerne

---

## 10. Implementeringsprioritet

### Fase 1: Umiddelbart (uge 1-2)
- [x] Ret kritiske sikkerhedsproblemer
- [x] Tilføj konfiguration af kodekvalitet
- [x] Opret fælles hjælpeværktøjer
- [x] Dokumentér sikkerhedsretningslinjer

### Fase 2: Kort sigt (uge 3-4)
- [x] Opdatér forældede API-mønstre (Chat Completions → Responses API, Python + TypeScript)
- [ ] Tilføj typeannoteringer til alle Python-filer (udført for det vedligeholdte `shared/`-modul; eksemplerne i lektionerne er holdt enkle)
- [x] Tilføj CI/CD-arbejdsgange for kodekvalitet
- [x] Opret arbejdsgang for sikkerhedsscanning

### Fase 3: Mellemlang sigt (måned 2-3)
- [ ] Tilføj en ny sikkerhedslektion
- [ ] Tilføj en lektion om produktionsudrulning
- [x] Forbedr DevContainer-konfigurationen
- [ ] Tilføj interaktive demonstrationer

### Fase 4: Lang sigt (måned 4+)
- [ ] Tilføj en avanceret RAG-lektion
- [ ] Udvid sprogunderstøttelsen
- [ ] Tilføj en omfattende testpakke
- [ ] Opret et certificeringsprogram

---

## Konklusion

Denne køreplan beskriver en struktureret tilgang til at forbedre pensum for Generativ AI for begyndere. Ved at håndtere sikkerhedsproblemer, modernisere API'er og tilføje undervisningsindhold vil kurset bedre forberede de studerende på udvikling af AI-applikationer i den virkelige verden.

Hvis du har spørgsmål eller ønsker at bidrage, kan du oprette en issue i GitHub-repositoriet.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->