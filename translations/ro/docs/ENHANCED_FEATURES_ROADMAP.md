# Plan de Dezvoltare pentru Caracteristici și Îmbunătățiri

Acest document conturează îmbunătățiri recomandate pentru curriculumul Generative AI for Beginners, bazate pe o revizuire cuprinzătoare a codului și analiza celor mai bune practici din industrie.

## Rezumat Executiv

Baza de cod a fost analizată pentru securitate, calitatea codului și eficiența educațională. Acest document oferă recomandări pentru remedieri imediate, îmbunătățiri pe termen scurt și extinderi viitoare.

---

## 1. Îmbunătățiri de Securitate (Prioritate: Critică)

### 1.1 Remedieri Imediate (Finalizate)

| Problemă | Fișiere Afectate | Status |
|-------|----------------|--------|
| SECRET_KEY hardcodat | `05-advanced-prompts/python/aoai-solution.py` | Remediat |
| Validare mediu lipsă | Mai multe fișiere JS/TS | Remediat |
| Apeluri de funcții nesigure | `11-integrating-with-function-calling/js-githubmodels/app.js` | Remediat |
| Scurgeri de handle pentru fișiere | `08-building-search-applications/scripts/` | Remediat |
| Timeout-uri request lipsă | `09-building-image-applications/python/` | Remediat |

### 1.2 Caracteristici Suplimentare Recomandate de Securitate

1. **Exemple Rate Limiting**
   - Adăugați cod exemplu care arată cum se implementează limitarea ratelor pentru apeluri API
   - Demonstrați modele de backoff exponențial

2. **Rotirea cheilor API**
   - Adăugați documentație despre cele mai bune practici pentru rotirea cheilor API
   - Includeți exemple de utilizare a Azure Key Vault sau servicii similare

3. **Integrarea siguranței conținutului**
   - Adăugați exemple folosind API-ul Azure Content Safety
   - Demonstrați modele de moderare input/output

---

## 2. Îmbunătățiri ale Calității Codului

### 2.1 Fișiere de Configurare Adăugate

| Fișier | Scop |
|------|---------|
| `.eslintrc.json` | Reguli de linting pentru JavaScript/TypeScript |
| `.prettierrc` | Standardele de formatare a codului |
| `pyproject.toml` | Configurare instrumente Python (Black, Ruff, mypy) |

### 2.2 Utilitare Comune Create

Modul nou `shared/python/` cu:
- `env_utils.py` - Gestionarea variabilelor de mediu
- `input_validation.py` - Validare și sanitizare input
- `api_utils.py` - Wrapper-e sigure pentru cereri API

### 2.3 Îmbunătățiri Recomandate ale Codului

1. **Acoperirea anotărilor de tip**
   - Adăugați tipuri la toate fișierele Python
   - Activați modul TypeScript strict în toate proiectele TS

2. **Standardele de documentație**
   - Adăugați docstring-uri pentru toate funcțiile Python
   - Adăugați comentarii JSDoc pentru toate funcțiile JavaScript/TypeScript

3. **Framework de testare**
   - Adăugați configurația pytest și teste exemplu _(efectuat: config pytest în `pyproject.toml`; teste exemplu pentru utilitarele comune în [`tests/`](../../../tests) rulate în CI)_
   - Adăugați configurația Jest pentru JavaScript/TypeScript

---

## 3. Îmbunătățiri Educaționale

### 3.1 Subiecte noi de lecție

1. **Securitate în aplicațiile AI** (Lecția propusă 22)
   - Atacuri și apărări împotriva injecțiilor de prompt
   - Gestionarea cheilor API
   - Moderarea conținutului
   - Limitarea ratei și prevenirea abuzului

2. **Dezvoltare în producție** (Lecția propusă 23)
   - Containerizare cu Docker
   - Pipeline-uri CI/CD
   - Monitorizare și logare
   - Managementul costurilor

3. **Tehnici avansate RAG** (Lecția propusă 24)
   - Căutare hibridă (chei + semantică)
   - Strategii de re-ranking
   - RAG multimodal
   - Metrice de evaluare

### 3.2 Îmbunătățiri pentru lecțiile existente

| Lecție | Îmbunătățirea Recomandată |
|--------|------------------------|
| 06 - Generare text | Adăugați exemple de răspuns în streaming |
| 07 - Aplicații Chat | Adăugați modele de memorie pentru conversație |
| 08 - Aplicații de căutare | Adăugați comparație bază de date vectorială |
| 09 - Generare imagine | Adăugați exemple de editare/variație imagine |
| 11 - Apelare funcții | Adăugați apelarea paralelă a funcțiilor |
| 15 - RAG | Adăugați comparație strategie de fragmentare |
| 17 - Agenți AI | Adăugați orchestrare multi-agent |

---

## 4. Modernizarea API-ului

### 4.1 Modele API depreciate (Migrare Finalizată)

Toate exemplele Python și TypeScript pentru **chat** au fost migrate de la Chat Completions API la **Responses API** (`client.responses.create(...)` → `response.output_text`).

| Model Vechi | Model Nou | Status |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (chat) | `OpenAI(base_url="<endpoint>/openai/v1/")` (Responses API) | Finalizat |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | Finalizat |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript) | Pachet `openai` `client.responses.create()` → `response.output_text` | Finalizat |
| `df.append()` (pandas) | `pd.concat()` | Finalizat |

> **Notă:** SDK-ul beta `azure-ai-inference` / `@azure-rest/ai-inference` (`client.complete()`) a fost retras la data de 2026-08-26. Exemplele Microsoft Foundry Models folosesc acum SDK-ul `openai` împotriva endpointului Foundry `/openai/v1/`: `client.responses.create()` pentru modelele OpenAI cum ar fi `gpt-5-mini`, și `client.chat.completions.create()` pentru modelele non-OpenAI (de ex. Llama) și demo-urile `temperature`. `AzureOpenAI()` este păstrat intenționat când este încă valid (încorporări și generare de imagini).

### 4.2 Funcționalități noi API de demonstrat

1. **Ieșiri structurate** (OpenAI)
   - Mod JSON
   - Apelare funcții cu scheme stricte

2. **Capabilități de vedere**
   - Analiza imaginilor cu GPT-4o (vedere)
   - Prompturi multimodale

3. **Instrumente încorporate în Responses API** (înlocuiește API-ul legacy Assistants)
   - Interpret de cod
   - Căutare de fișiere
   - Căutare web și instrumente personalizate

---

## 5. Îmbunătățiri ale Infrastructurii

### 5.1 Îmbunătățiri CI/CD

Implementat în [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml): Linting/formatare Python (Ruff + Black) este **impusă** pe modulul de utilitare menținut `shared/` și rulează **consultativ** în restul curriculumului, plus un pas consultativ ESLint pentru JavaScript/TypeScript. Baza ilustrativă a fost:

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

### 5.2 Scanare de securitate

Implementat în [`.github/workflows/security.yml`](../../../.github/workflows/security.yml): Analiză CodeQL pentru Python și JavaScript/TypeScript (la push, pull request și program săptămânal) plus revizuire de dependențe la pull requests. Baza ilustrativă a fost:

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

## 6. Îmbunătățiri ale Experienței Dezvoltatorului

### 6.1 Îmbunătățiri DevContainer

Implementat în [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) și [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh): containerul livrează acum extensiile Pylance, formatterul Black, Ruff, ESLint, Prettier și Copilot, activează format-on-save legat la configurația Black/Prettier a repo-ului, și instalează uneltele dezvoltatorului (`ruff`, `black`, `mypy`, `pytest`) astfel încât [workflow-ul de calitate codului](../../../.github/workflows/code-quality.yml) să poată fi reprodus local. Imaginea de bază `mcr.microsoft.com/devcontainers/universal` include deja Python și Node, deci nu sunt necesare alte funcționalități. Baza ilustrativă a fost:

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

### 6.2 Playground Interactiv

Luați în considerare adăugarea:
- Notebook-uri Jupyter cu chei API precompletate (prin mediu)
- Demo-uri Gradio/Streamlit pentru cursanți vizuali
- Chestionare interactive pentru evaluarea cunoștințelor

---

## 7. Suport Multilingv

### 7.1 Acoperirea curentă a limbajelor

| Tehnologie | Lecții acoperite | Status |
|------------|-----------------|--------|
| Python | Toate | Complet |
| TypeScript | 06-09, 11 | Parțial |
| JavaScript | 06-08, 11 | Parțial |
| .NET/C# | Unele | Parțial |

### 7.2 Extinderi recomandate

1. **Go** - Creștere în uneltele AI/ML
2. **Rust** - Aplicații critice de performanță
3. **Java/Kotlin** - Aplicații enterprise

---

## 8. Optimizări de Performanță

### 8.1 Optimizări la nivel de cod

1. **Modele Async/Await**
   - Adăugați exemple async pentru procesare în batch
   - Demonstrați apeluri concurente API

2. **Strategii de caching**
   - Adăugați exemple de caching pentru embedding-uri
   - Demonstrați modele de caching pentru răspunsuri

3. **Optimizarea tokenilor**
   - Adăugați exemple pentru utilizarea tiktoken
   - Demonstrați tehnici de compresie a prompturilor

### 8.2 Exemple de optimizare a costurilor

Adăugați exemple care demonstrează:
- Selectarea modelului bazată pe complexitatea sarcinii
- Ingineria prompturilor pentru eficiența tokenilor
- Procesare în batch pentru operațiuni în volum

---

## 9. Accesibilitate și Internaționalizare

### 9.1 Stadiul actual al traducerii

Toate traducerile sunt **complete** și generate automat de către [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst), care produce și sincronizează peste 50 de versiuni lingvistice ale curriculumului cu sursa în engleză. Conținutul tradus se află sub `translations/` și imaginile localizate sub `translated_images/`; lista completă a limbilor disponibile este publicată în README-ul principal al depozitului.

| Aspect | Status |
|--------|--------|
| Acoperirea traducerii | Complet — 50+ limbi, toate lecțiile |
| Metoda de traducere | Automat prin [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| Păstrat sincronizat cu sursa în engleză | Da — regenerat automat |

### 9.2 Îmbunătățiri pentru accesibilitate

1. Adăugați text alternativ pentru toate imaginile
2. Asigurați-vă că exemplele de cod au evidențiere sintactică corectă
3. Adăugați transcrieri video pentru tot conținutul video
4. Asigurați contrastul culorilor conform liniilor directoare WCAG

---

## 10. Prioritatea Implementării

### Faza 1: Imediat (Săptâmânile 1-2)
- [x] Remediați probleme critice de securitate
- [x] Adăugați configurație pentru calitatea codului
- [x] Creați utilitare comune
- [x] Documentați liniile directoare de securitate

### Faza 2: Pe termen scurt (Săptâmânile 3-4)
- [x] Actualizați modelele API depreciate (Chat Completions → Responses API, Python + TypeScript)
- [ ] Adăugați tipuri la toate fișierele Python (efectuat pentru modulul menținut `shared/`; exemplele lecțiilor păstrate simple)
- [x] Adăugați workflow-uri CI/CD pentru calitatea codului
- [x] Creați workflow pentru scanare de securitate

### Faza 3: Pe termen mediu (Lunile 2-3)
- [ ] Adăugați lecție nouă de securitate
- [ ] Adăugați lecție despre dezvoltarea în producție
- [x] Îmbunătățiți setup-ul DevContainer
- [ ] Adăugați demo-uri interactive

### Faza 4: Pe termen lung (Lunile 4+)
- [ ] Adăugați lecție avansată RAG
- [ ] Extindeți acoperirea limbajelor
- [ ] Adăugați suită cuprinzătoare de teste
- [ ] Creați program de certificare

---

## Concluzie

Acest plan oferă o abordare structurată pentru îmbunătățirea curriculumului Generative AI for Beginners. Prin abordarea problemelor de securitate, modernizarea API-urilor și adăugarea de conținut educațional, cursul va pregăti mai bine studenții pentru dezvoltarea aplicațiilor AI în lumea reală.

Pentru întrebări sau contribuții, vă rugăm să deschideți un issue în depozitul GitHub.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->