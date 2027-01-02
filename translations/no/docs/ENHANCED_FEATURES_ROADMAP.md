# Veikart for utvidede funksjoner og forbedringer

Dette dokumentet beskriver anbefalte forbedringer og utvidelser av læreplanen Generative AI for Beginners, basert på en omfattende kodegjennomgang og analyse av beste praksis i bransjen.

## Sammendrag

Kodebasen er analysert med tanke på sikkerhet, kodekvalitet og pedagogisk effektivitet. Dette dokumentet inneholder anbefalinger for umiddelbare rettinger, forbedringer på kort sikt og fremtidige utvidelser.

---

## 1. Sikkerhetsforbedringer (Prioritet: Kritisk)

### 1.1 Umiddelbare rettinger (Fullført)

| Problem | Berørte filer | Status |
|-------|----------------|--------|
| Hardkodet SECRET_KEY | `05-advanced-prompts/python/aoai-solution.py` | Rettet |
| Manglende validering av miljøvariabler | Flere JS-/TS-filer | Rettet |
| Usikre funksjonskall | `11-integrating-with-function-calling/js-githubmodels/app.js` | Rettet |
| Lekkasjer av filhåndtak | `08-building-search-applications/scripts/` | Rettet |
| Manglende tidsavbrudd for forespørsler | `09-building-image-applications/python/` | Rettet |

### 1.2 Anbefalte ytterligere sikkerhetsfunksjoner

1. **Eksempler på hastighetsbegrensning**
   - Legg til eksempelkode som viser hvordan hastighetsbegrensning implementeres for API-kall
   - Vis eksempler på eksponentiell tilbakekobling

2. **Rotering av API-nøkler**
   - Legg til dokumentasjon om beste praksis for rotering av API-nøkler
   - Ta med eksempler på bruk av Azure Key Vault eller lignende tjenester

3. **Integrering av innholdssikkerhet**
   - Legg til eksempler som bruker Azure Content Safety API
   - Vis mønstre for moderering av inndata/og utdata

---

## 2. Forbedringer av kodekvalitet

### 2.1 Konfigurasjonsfiler lagt til

| Fil | Formål |
|------|---------|
| `.eslintrc.json` | Lint-regler for JavaScript/og TypeScript |
| `.prettierrc` | Standarder for kodeformatering |
| `pyproject.toml` | Konfigurasjon av Python-verktøy (Black, Ruff, mypy) |

### 2.2 Delte verktøy opprettet

Ny `shared/python/` modul med:
- `env_utils.py` - Håndtering av miljøvariabler
- `input_validation.py` - Validering og rensing av inndata
- `api_utils.py` - Trygge omslag for API-forespørsler

### 2.3 Anbefalte kodeforbedringer

1. **Dekning av typehint**
   - Legg til typehint i alle Python-filer
   - Aktiver streng TypeScript-modus i alle TS-prosjekter

2. **Dokumentasjonsstandarder**
   - Legg til docstrings i alle Python-funksjoner
   - Legg til JSDoc-kommentarer i alle JavaScript-/og TypeScript-funksjoner

3. **Testrammeverk**
   - Legg til pytest-konfigurasjon og eksempeltester _(ferdig: pytest-konfigurasjon i `pyproject.toml`; eksempeltester for de delte verktøyene i [`tests/`](../../../tests) kjøres i CI)_
   - Legg til Jest-konfigurasjon for JavaScript-/og TypeScript

---

## 3. Pedagogiske forbedringer

### 3.1 Nye leksjonstemaer

1. **Sikkerhet i KI-applikasjoner** (Foreslått leksjon 22)
   - Prompt injection-angrep og forsvar
   - Håndtering av API-nøkler
   - Innholdsmoderering
   - Hastighetsbegrensning og forebygging av misbruk

2. **Produksjonsdistribusjon** (Foreslått leksjon 23)
   - Containerisering med Docker
   - CI/CD-pipelines
   - Overvåking og logging
   - Kostnadshåndtering

3. **Avanserte RAG-teknikker** (Foreslått leksjon 24)
   - Hybridsøk (nøkkelord + semantikk)
   - Strategier for omrangering
   - Multimodal RAG
   - Evalueringsmålinger

### 3.2 Forbedringer av eksisterende leksjoner

| Leksjon | Anbefalt forbedring |
|--------|------------------------|
| 06 – Tekstgenerering | Legg til eksempler på strømmende svar |
| 07 – Chat-applikasjoner | Legg til mønstre for samtaleminne |
| 08 – Søkeapplikasjoner | Legg til sammenligning av vektordatabaser |
| 09 – Bildegenerering | Legg til eksempler på bilderedigering/og bildevariasjoner |
| 11 – Funksjonskall | Legg til parallelle funksjonskall |
| 15 – RAG | Legg til sammenligning av oppdelingsstrategier |
| 17 – KI-agenter | Legg til orkestrering av flere agenter |

---

## 4. Modernisering av API-er

### 4.1 Utdaterte API-mønstre (Migrering fullført)

Alle Python- og TypeScript- **chat** eksempler er migrert fra Chat Completions API til **Responses API** (`client.responses.create(...)` → `response.output_text`).

| Gammelt mønster | Nytt mønster | Status |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (chat) | `OpenAI(base_url="<endpoint>/openai/v1/")` (Responses API) | Fullført |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | Fullført |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript) | `openai` pakken `client.responses.create()` → `response.output_text` | Fullført |
| `df.append()` (pandas) | `pd.concat()` | Fullført |

> **Merk:** Beta- `azure-ai-inference` / `@azure-rest/ai-inference` SDK-en (`client.complete()`) ble avviklet 2026-08-26. Eksemplene for Microsoft Foundry Models bruker nå `openai` SDK-en mot Foundry- `/openai/v1/` endepunktet: `client.responses.create()` for OpenAI-modeller som `gpt-5-mini`, og `client.chat.completions.create()` for modeller som ikke er fra OpenAI (f.eks. Llama) og `temperature` demoene. `AzureOpenAI()` beholdes med hensikt der den fortsatt er gyldig (innebygginger og bildegenerering).

### 4.2 Nye API-funksjoner å demonstrere

1. **Strukturerte utdata** (OpenAI)
   - JSON-modus
   - Funksjonskall med strenge skjemaer

2. **Visjonsfunksjoner**
   - Bildeanalyse med GPT-4o (Vision)
   - Multimodale prompter

3. **Innebygde verktøy i Responses API** (erstatter den eldre Assistants API)
   - Kodefortolker
   - Filsøk
   - Nettsøk og egendefinerte verktøy

---

## 5. Infrastrukturforbedringer

### 5.1 CI/CD-forbedringer

Implementert i [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml): Python-linting/og formatering (Ruff + Black) er **påkrevd** for den vedlikeholdte `shared/` verktøymodulen og kjøres **som rådgivende kontroll** for resten av læreplanen, i tillegg til en rådgivende ESLint-kjøring for JavaScript/og TypeScript. Det illustrative utgangspunktet var:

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

### 5.2 Sikkerhetsskanning

Implementert i [`.github/workflows/security.yml`](../../../.github/workflows/security.yml): CodeQL-analyse for Python og JavaScript/og TypeScript (ved push, pull request og etter en ukentlig tidsplan) samt en avhengighetsgjennomgang av pull requests. Det illustrative utgangspunktet var:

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

## 6. Forbedringer av utvikleropplevelsen

### 6.1 Forbedringer av DevContainer

Implementert i [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) og [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh): containeren leveres nå med utvidelsene Pylance, Black-formatereren, Ruff, ESLint, Prettier og Copilot, aktiverer formatering ved lagring koblet til repositoriets Black-/og Prettier-konfigurasjon, og installerer utviklerverktøyene (`ruff`, `black`, `mypy`, `pytest`) slik at [arbeidsflyten for kodekvalitet](../../../.github/workflows/code-quality.yml) kan gjenskapes lokalt. Det `mcr.microsoft.com/devcontainers/universal` grunnleggende avbildet inneholder allerede Python og Node, så ingen ekstra funksjoner er nødvendige. Det illustrative utgangspunktet var:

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

### 6.2 Interaktiv lekeplass

Vurder å legge til:
- Jupyter-notatbøker med forhåndsutfylte API-nøkler (via miljøvariabler)
- Gradio-/og Streamlit-demoer for visuelle elever
- Interaktive spørrekonkurranser for kunnskapsvurdering

---

## 7. Støtte for flere språk

### 7.1 Nåværende språkdekning

| Teknologi | Leksjoner som dekkes | Status |
|------------|-----------------|--------|
| Python | Alle | Fullført |
| TypeScript | 06-09, 11 | Delvis |
| JavaScript | 06-08, 11 | Delvis |
| .NET/C# | Noen | Delvis |

### 7.2 Anbefalte tillegg

1. **Go** – Voksende innen KI/og ML-verktøy
2. **Rust** – Ytelseskritiske applikasjoner
3. **Java/Kotlin** – Applikasjoner for bedrifter

---

## 8. Ytelsesoptimaliseringer

### 8.1 Optimaliseringer på kodenivå

1. **Asynkrone/await-mønstre**
   - Legg til asynkrone eksempler på satsvis behandling
   - Vis samtidige API-kall

2. **Bufringsstrategier**
   - Legg til eksempler på bufring av innebygginger
   - Vis mønstre for bufring av svar

3. **Tokenoptimalisering**
   - Legg til eksempler på bruk av tiktoken
   - Vis teknikker for komprimering av prompter

### 8.2 Eksempler på kostnadsoptimalisering

Legg til eksempler som viser:
- Modellvalg basert på oppgavens kompleksitet
- Promptutforming for effektiv tokenbruk
- Satsvis behandling av masseoperasjoner

---

## 9. Tilgjengelighet og internasjonalisering

### 9.1 Nåværende oversettelsesstatus

Alle oversettelser er **fullført** og genereres automatisk av [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst), som produserer og holder over 50 språkversjoner av læreplanen synkronisert med den engelske kilden. Oversatt innhold ligger under `translations/` og lokaliserte bilder under `translated_images/`; den fullstendige listen over tilgjengelige språk publiseres øverst i README-filen til repositoriet.

| Aspekt | Status |
|--------|--------|
| Oversettelsesdekning | Fullført – over 50 språk, alle leksjoner |
| Oversettelsesmetode | Automatisert via [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| Holdes synkronisert med den engelske kilden | Ja – genereres automatisk på nytt |

### 9.2 Forbedringer av tilgjengelighet

1. Legg til alternativ tekst for alle bilder
2. Sørg for at kodeeksempler har korrekt syntaksutheving
3. Legg til videotranskripsjoner for alt videoinnhold
4. Sørg for at fargekontrasten oppfyller WCAG-retningslinjene

---

## 10. Prioritering av implementering

### Fase 1: Umiddelbart (Uke 1–2)
- [x] Rett kritiske sikkerhetsproblemer
- [x] Legg til konfigurasjon for kodekvalitet
- [x] Opprett delte verktøy
- [x] Dokumenter sikkerhetsretningslinjer

### Fase 2: Kort sikt (Uke 3–4)
- [x] Oppdater utdaterte API-mønstre (Chat Completions → Responses API, Python + TypeScript)
- [ ] Legg til typehint i alle Python-filer (ferdig for den vedlikeholdte `shared/` modulen; leksjonseksemplene holdes enkle)
- [x] Legg til CI-/CD-arbeidsflyter for kodekvalitet
- [x] Opprett arbeidsflyt for sikkerhetsskanning

### Fase 3: Mellomlang sikt (Måned 2–3)
- [ ] Legg til en ny sikkerhetsleksjon
- [ ] Legg til en leksjon om produksjonsdistribusjon
- [x] Forbedre DevContainer-oppsettet
- [ ] Legg til interaktive demoer

### Fase 4: Lang sikt (Måned 4+)
- [ ] Legg til en avansert RAG-leksjon
- [ ] Utvid språkdekningen
- [ ] Legg til en omfattende testpakke
- [ ] Opprett et sertifiseringsprogram

---

## Konklusjon

Dette veikartet gir en strukturert tilnærming til å forbedre læreplanen Generative AI for Beginners. Ved å håndtere sikkerhetsproblemer, modernisere API-er og legge til pedagogisk innhold vil kurset forberede studentene bedre på utvikling av KI-applikasjoner i den virkelige verden.

Hvis du har spørsmål eller ønsker å bidra, kan du opprette en sak i GitHub-repositoriet.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->