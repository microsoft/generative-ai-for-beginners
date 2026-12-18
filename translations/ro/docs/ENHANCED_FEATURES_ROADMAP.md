# Foaie de parcurs pentru funcționalități și îmbunătățiri

Acest document prezintă îmbunătățirile și optimizările recomandate pentru programa Generative AI for Beginners, pe baza unei analize complete a codului și a celor mai bune practici din industrie.

## Rezumat executiv

Baza de cod a fost analizată din perspectiva securității, calității codului și eficienței educaționale. Acest document oferă recomandări pentru remedieri imediate, îmbunătățiri pe termen scurt și optimizări viitoare.

---

## 1. Îmbunătățiri de securitate (Prioritate: critică)

### 1.1 Remedieri imediate (Finalizate)

| Problemă | Fișiere afectate | Stare |
|-------|----------------|--------|
| Valoare codificată direct SECRET_KEY | `05-advanced-prompts/python/aoai-solution.py` | Remediată |
| Lipsește validarea variabilelor de mediu | Mai multe fișiere JS/TS | Remediată |
| Apeluri nesigure de funcții | `11-integrating-with-function-calling/js-githubmodels/app.js` | Remediată |
| Scurgeri de handle-uri de fișiere | `08-building-search-applications/scripts/` | Remediată |
| Lipsesc timeout-urile pentru solicitări | `09-building-image-applications/python/` | Remediată |

### 1.2 Funcționalități de securitate suplimentare recomandate

1. **Exemple de limitare a ratei**
   - Adăugați cod exemplificativ care arată cum se implementează limitarea ratei pentru apelurile API
   - Prezentați modele de backoff exponențial

2. **Rotirea cheilor API**
   - Adăugați documentație despre cele mai bune practici pentru rotirea cheilor API
   - Includeți exemple de utilizare a Azure Key Vault sau a unor servicii similare

3. **Integrarea siguranței conținutului**
   - Adăugați exemple care utilizează Azure Content Safety API
   - Prezentați modele de moderare a intrărilor/și ieșirilor

---

## 2. Îmbunătățirea calității codului

### 2.1 Fișiere de configurare adăugate

| Fișier | Scop |
|------|---------|
| `.eslintrc.json` | Reguli de linting pentru JavaScript/și TypeScript |
| `.prettierrc` | Standarde de formatare a codului |
| `pyproject.toml` | Configurare pentru instrumentele Python (Black, Ruff, mypy) |

### 2.2 Utilitare comune create

Modul nou `shared/python/` cu:
- `env_utils.py` Gestionarea variabilelor de mediu
- `input_validation.py` Validarea și sanitizarea intrărilor
- `api_utils.py` Învelișuri sigure pentru solicitările API

### 2.3 Îmbunătățiri recomandate pentru cod

1. **Acoperirea cu indicii de tip**
   - Adăugați indicii de tip în toate fișierele Python
   - Activați modul strict TypeScript în toate proiectele TS

2. **Standarde de documentare**
   - Adăugați docstring-uri la toate funcțiile Python
   - Adăugați comentarii JSDoc pentru toate funcțiile/JavaScript și TypeScript

3. **Cadru de testare**
   - Adăugați configurarea pytest și teste exemplificative _(realizat: configurarea pytest în `pyproject.toml`; teste exemplificative pentru utilitarele comune în [`tests/`](../../../tests) rulate în CI)_
   - Adăugați configurarea Jest pentru JavaScript/și TypeScript

---

## 3. Îmbunătățiri educaționale

### 3.1 Subiecte pentru lecții noi

1. **Securitatea aplicațiilor AI** (Lecția propusă 22)
   - Atacuri de tip prompt injection și măsuri de apărare
   - Gestionarea cheilor API
   - Moderarea conținutului
   - Limitarea ratei și prevenirea abuzurilor

2. **Implementarea în producție** (Lecția propusă 23)
   - Containerizare cu Docker
   - Fluxuri CI/și CD
   - Monitorizare și înregistrare în jurnal
   - Gestionarea costurilor

3. **Tehnici RAG avansate** (Lecția propusă 24)
   - Căutare hibridă (pe bază de cuvinte-cheie + semantică)
   - Strategii de reordonare
   - RAG multimodal
   - Metrici de evaluare

### 3.2 Îmbunătățiri ale lecțiilor existente

| Lecție | Îmbunătățire recomandată |
|--------|------------------------|
| 06 - Generarea textului | Adăugați exemple de răspunsuri în flux |
| 07 - Aplicații de chat | Adăugați modele pentru memoria conversațională |
| 08 - Aplicații de căutare | Adăugați o comparație între bazele de date vectoriale |
| 09 - Generarea de imagini | Adăugați exemple de editare/și variație a imaginilor |
| 11 - Apelarea funcțiilor | Adăugați apelarea paralelă a funcțiilor |
| 15 - RAG | Adăugați o comparație între strategiile de segmentare |
| 17 - Agenți AI | Adăugați orchestrarea mai multor agenți |

---

## 4. Modernizarea API-urilor

### 4.1 Modele API depreciate (Migrare finalizată)

Toate exemplele Python și TypeScript pentru **chat** au fost migrate de la API-ul Chat Completions la **API-ul Responses** (`client.responses.create(...)` → `response.output_text`).

| Model vechi | Model nou | Stare |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (chat) | `OpenAI(base_url="<endpoint>/openai/v1/")` (API-ul Responses) | Finalizată |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | Finalizată |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript) | `openai` pachet `client.responses.create()` → `response.output_text` | Finalizată |
| `df.append()` (pandas) | `pd.concat()` | Finalizată |

> **Notă:** Versiunea beta a SDK-ului `azure-ai-inference` / `@azure-rest/ai-inference` SDK (`client.complete()`) a fost retrasă la 2026-08-26. Exemplele Microsoft Foundry Models utilizează acum `openai` SDK-ul cu endpoint-ul Foundry `/openai/v1/` : `client.responses.create()` pentru modele OpenAI precum `gpt-5-mini`, și `client.chat.completions.create()` pentru modele non-OpenAI (de exemplu, Llama) și pentru `temperature` demonstrații. `AzureOpenAI()` este păstrat intenționat acolo unde este încă valabil (pentru embeddings și generarea de imagini).

### 4.2 Funcționalități API noi de demonstrat

1. **Ieșiri structurate** (OpenAI)
   - Mod JSON
   - Apelarea funcțiilor cu scheme stricte

2. **Capabilități de viziune**
   - Analiza imaginilor cu GPT-4o (Vision)
   - Prompturi multimodale

3. **Instrumente integrate în Responses API** (înlocuiește vechiul Assistants API)
   - Interpretare de cod
   - Căutare de fișiere
   - Căutare web și instrumente personalizate

---

## 5. Îmbunătățiri ale infrastructurii

### 5.1 CI/și îmbunătățiri CD

Implementat în [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml): linting Python/și formatare (Ruff + Black) este **impusă** pentru modulul `shared/` de utilitare întreținut și rulează **cu caracter consultativ** în restul programei, împreună cu o verificare ESLint consultativă pentru JavaScript/și TypeScript. Configurația de bază ilustrativă a fost:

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

### 5.2 Scanarea de securitate

Implementată în [`.github/workflows/security.yml`](../../../.github/workflows/security.yml): analiză CodeQL pentru Python și JavaScript/și TypeScript (la push, la solicitările de tragere și conform unui program săptămânal) plus o verificare a dependențelor pentru solicitările de tragere. Configurația de bază ilustrativă a fost:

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

## 6. Îmbunătățiri ale experienței dezvoltatorilor

### 6.1 Îmbunătățiri pentru DevContainer

Implementat în [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) și [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh): containerul include acum extensiile Pylance, formatterul Black, Ruff, ESLint, Prettier și Copilot, activează formatarea la salvare configurată cu setările Black/și Prettier din depozit și instalează instrumentele pentru dezvoltatori (`ruff`, `black`, `mypy`, `pytest`) astfel încât [fluxul de lucru pentru calitatea codului](../../../.github/workflows/code-quality.yml) să poată fi reprodus local. Imaginea de `mcr.microsoft.com/devcontainers/universal` bază include deja Python și Node, deci nu sunt necesare funcționalități suplimentare. Configurația de bază ilustrativă a fost:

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

### 6.2 Mediu de testare interactiv

Luați în considerare adăugarea următoarelor:
- Notebook-uri Jupyter cu chei API precompletate (prin variabile de mediu)
- Demonstrații Gradio/și Streamlit pentru cursanții vizuali
- Chestionare interactive pentru evaluarea cunoștințelor

---

## 7. Suport multilingv

### 7.1 Acoperirea actuală a limbilor

| Tehnologie | Lecții acoperite | Stare |
|------------|-----------------|--------|
| Python | Toate | Completă |
| TypeScript | 06-09, 11 | Parțială |
| JavaScript | 06-08, 11 | Parțială |
| .NET/C# | Unele | Parțială |

### 7.2 Adăugiri recomandate

1. **Go** - În creștere în domeniul instrumentelor AI/și ML
2. **Rust** - Aplicații critice din punctul de vedere al performanței
3. **Java/și Kotlin** - Aplicații enterprise

---

## 8. Optimizări de performanță

### 8.1 Optimizări la nivel de cod

1. **Modele async/și await**
   - Adăugați exemple async pentru procesarea în loturi
   - Prezentați apeluri API concurente

2. **Strategii de memorare în cache**
   - Adăugați exemple de memorare în cache a embedding-urilor
   - Prezentați modele de memorare în cache a răspunsurilor

3. **Optimizarea tokenurilor**
   - Adăugați exemple de utilizare a tiktoken
   - Prezentați tehnici de comprimare a prompturilor

### 8.2 Exemple de optimizare a costurilor

Adăugați exemple care demonstrează:
- Selectarea modelului în funcție de complexitatea sarcinii
- Ingineria prompturilor pentru utilizarea eficientă a tokenurilor
- Procesarea în loturi pentru operațiuni de volum mare

---

## 9. Accesibilitate și internaționalizare

### 9.1 Starea actuală a traducerilor

Toate traducerile sunt **complete** și generate automat de [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst), care produce și menține sincronizate cu sursa în engleză peste 50 de versiuni lingvistice ale programei. Conținutul tradus se află în `translations/` iar imaginile localizate în `translated_images/`; lista completă a limbilor disponibile este publicată în partea de sus a fișierului README din depozit.

| Aspect | Stare |
|--------|--------|
| Acoperirea traducerilor | Completă — peste 50 de limbi, toate lecțiile |
| Metoda de traducere | Automatizată prin [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| Menținută sincronizată cu sursa în engleză | Da — regenerată automat |

### 9.2 Îmbunătățiri ale accesibilității

1. Adăugați text alternativ la toate imaginile
2. Asigurați-vă că exemplele de cod au evidențierea sintaxei corespunzătoare
3. Adăugați transcrieri pentru toate materialele video
4. Asigurați-vă că raportul de contrast al culorilor respectă recomandările WCAG

---

## 10. Prioritățile implementării

### Faza 1: Imediat (Săptămânile 1-2)
- [x] Remediați problemele critice de securitate
- [x] Adăugați configurarea pentru calitatea codului
- [x] Creați utilitare comune
- [x] Documentați recomandările de securitate

### Faza 2: Pe termen scurt (Săptămânile 3-4)
- [x] Actualizați modelele API depreciate (Chat Completions → Responses API, Python + TypeScript)
- [ ] Adăugați indicii de tip în toate fișierele Python (realizat pentru modulul `shared/` întreținut; exemplele din lecții au rămas simple)
- [x] Adăugați fluxuri CI/și CD pentru calitatea codului
- [x] Creați fluxul de lucru pentru scanarea de securitate

### Faza 3: Pe termen mediu (Lunile 2-3)
- [ ] Adăugați o lecție nouă despre securitate
- [ ] Adăugați o lecție despre implementarea în producție
- [x] Îmbunătățiți configurarea DevContainer
- [ ] Adăugați demonstrații interactive

### Faza 4: Pe termen lung (Luna 4+)
- [ ] Adăugați o lecție avansată despre RAG
- [ ] Extindeți acoperirea lingvistică
- [ ] Adăugați o suită completă de teste
- [ ] Creați un program de certificare

---

## Concluzie

Această foaie de parcurs oferă o abordare structurată pentru îmbunătățirea programei Generative AI for Beginners. Prin abordarea problemelor de securitate, modernizarea API-urilor și adăugarea de conținut educațional, cursul îi va pregăti mai bine pe cursanți pentru dezvoltarea de aplicații AI în situații reale.

Pentru întrebări sau contribuții, deschideți o problemă în depozitul GitHub.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->