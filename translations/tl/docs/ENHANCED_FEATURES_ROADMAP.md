# Roadmap ng mga Pinahusay na Feature at Pagpapabuti

Binabalangkas ng dokumentong ito ang mga inirerekomendang pagpapahusay at pagpapabuti para sa kurikulum na Generative AI for Beginners, batay sa masusing pagsusuri ng code at mga pinakamahusay na kasanayan sa industriya.

## Buod para sa mga Ehekutibo

Sinuri ang codebase para sa seguridad, kalidad ng code, at pagiging epektibo sa pagtuturo. Nagbibigay ang dokumentong ito ng mga rekomendasyon para sa agarang pag-aayos, mga pagpapabuti sa malapit na panahon, at mga pagpapahusay sa hinaharap.

---

## 1. Mga Pagpapahusay sa Seguridad (Priyoridad: Kritikal)

### 1.1 Mga Agarang Pag-aayos (Nakumpleto)

| Isyu | Mga Apektadong File | Katayuan |
|-------|----------------|--------|
| Naka-hardcode na SECRET_KEY | `05-advanced-prompts/python/aoai-solution.py` | Naayos |
| Kulang na env validation | Maraming JS/TS file | Naayos |
| Hindi ligtas na mga function call | `11-integrating-with-function-calling/js-githubmodels/app.js` | Naayos |
| Mga leak sa file handle | `08-building-search-applications/scripts/` | Naayos |
| Kulang na mga request timeout | `09-building-image-applications/python/` | Naayos |

### 1.2 Mga Inirerekomendang Karagdagang Feature sa Seguridad

1. **Mga Halimbawa ng Rate Limiting**
   - Magdagdag ng halimbawang code na nagpapakita kung paano magpatupad ng rate limiting para sa mga API call
   - Ipakita ang mga pattern ng exponential backoff

2. **Pagpapalit ng API Key**
   - Magdagdag ng dokumentasyon tungkol sa mga pinakamahusay na kasanayan sa pagpapalit ng mga API key
   - Magsama ng mga halimbawa ng paggamit ng Azure Key Vault o mga katulad na serbisyo

3. **Integrasyon ng Content Safety**
   - Magdagdag ng mga halimbawang gumagamit ng Azure Content Safety API
   - Ipakita ang mga pattern ng moderation para sa input/output

---

## 2. Mga Pagpapabuti sa Kalidad ng Code

### 2.1 Mga Idinagdag na Configuration File

| File | Layunin |
|------|---------|
| `.eslintrc.json` | Mga tuntunin sa linting ng JavaScript/TypeScript |
| `.prettierrc` | Mga pamantayan sa pag-format ng code |
| `pyproject.toml` | Configuration ng mga tool sa Python (Black, Ruff, mypy) |

### 2.2 Mga Nilikha na Shared Utility

Bagong `shared/python/` module na may:
- `env_utils.py` - Pangangasiwa ng environment variable
- `input_validation.py` - Validation at sanitization ng input
- `api_utils.py` - Mga ligtas na wrapper para sa API request

### 2.3 Mga Inirerekomendang Pagpapabuti sa Code

1. **Saklaw ng Type Hints**
   - Magdagdag ng type hints sa lahat ng Python file
   - Paganahin ang strict TypeScript mode sa lahat ng TS project

2. **Mga Pamantayan sa Dokumentasyon**
   - Magdagdag ng docstring sa lahat ng Python function
   - Magdagdag ng JSDoc comment sa lahat ng JavaScript/TypeScript function

3. **Testing Framework**
   - Magdagdag ng pytest configuration at mga halimbawang test _(tapos na: pytest config sa `pyproject.toml`; mga halimbawang test para sa mga shared utility sa [`tests/`](../../../tests) na pinapatakbo sa CI)_
   - Magdagdag ng Jest configuration para sa JavaScript/TypeScript

---

## 3. Mga Pagpapahusay sa Edukasyon

### 3.1 Mga Bagong Paksa ng Aralin

1. **Seguridad sa mga AI Application** (Iminungkahing Aralin 22)
   - Mga pag-atake at panlaban sa prompt injection
   - Pamamahala ng API key
   - Content moderation
   - Rate limiting at pag-iwas sa pang-aabuso

2. **Production Deployment** (Iminungkahing Aralin 23)
   - Containerization gamit ang Docker
   - Mga pipeline ng CI/CD
   - Monitoring at logging
   - Pamamahala ng gastos

3. **Mga Advanced na Teknik sa RAG** (Iminungkahing Aralin 24)
   - Hybrid search (keyword + semantic)
   - Mga estratehiya sa re-ranking
   - Multi-modal RAG
   - Mga sukatan sa pagsusuri

### 3.2 Mga Pagpapabuti sa mga Kasalukuyang Aralin

| Aralin | Inirerekomendang Pagpapabuti |
|--------|------------------------|
| 06 - Pagbuo ng Text | Magdagdag ng mga halimbawa ng streaming response |
| 07 - Mga Chat Application | Magdagdag ng mga pattern ng conversation memory |
| 08 - Mga Search Application | Magdagdag ng paghahambing ng mga vector database |
| 09 - Pagbuo ng Larawan | Magdagdag ng mga halimbawa ng pag-edit/pagkakaiba-iba ng larawan |
| 11 - Function Calling | Magdagdag ng parallel function calling |
| 15 - RAG | Magdagdag ng paghahambing ng mga estratehiya sa chunking |
| 17 - Mga AI Agent | Magdagdag ng multi-agent orchestration |

---

## 4. Modernisasyon ng API

### 4.1 Mga Hindi na Inirerekomendang API Pattern (Nakumpleto ang Migration)

Ang lahat ng Python at TypeScript **chat** sample ay inilipat na mula sa Chat Completions API patungo sa **Responses API** (`client.responses.create(...)` → `response.output_text`).

| Lumang Pattern | Bagong Pattern | Katayuan |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (chat) | `OpenAI(base_url="<endpoint>/openai/v1/")` (Responses API) | Nakumpleto |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | Nakumpleto |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript) | `openai` package `client.responses.create()` → `response.output_text` | Nakumpleto |
| `df.append()` (pandas) | `pd.concat()` | Nakumpleto |

> **Tandaan:** Ang beta `azure-ai-inference` / `@azure-rest/ai-inference` SDK (`client.complete()`) ay itinigil noong 2026-08-26. Ginagamit na ngayon ng mga sample ng Microsoft Foundry Models ang `openai` SDK para sa Foundry `/openai/v1/` endpoint: `client.responses.create()` para sa mga OpenAI model gaya ng `gpt-5-mini`, at `client.chat.completions.create()` para sa mga hindi OpenAI na model (hal. Llama) at sa mga `temperature` demo. `AzureOpenAI()` ay sadyang pinanatili kung saan balido pa (embeddings at pagbuo ng larawan).

### 4.2 Mga Bagong API Feature na Ipapakita

1. **Structured Outputs** (OpenAI)
   - JSON mode
   - Function calling na may mahihigpit na schema

2. **Mga Kakayahan sa Vision**
   - Pagsusuri ng larawan gamit ang GPT-4o (vision)
   - Mga multi-modal na prompt

3. **Mga Built-in na Tool ng Responses API** (pumapalit sa lumang Assistants API)
   - Code interpreter
   - File search
   - Web search at mga custom na tool

---

## 5. Mga Pagpapabuti sa Imprastraktura

### 5.1 Mga Pagpapahusay sa CI/CD

Ipinatupad sa [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml): ang Python linting/formatting (Ruff + Black) ay **ipinapatupad** sa pinananatiling `shared/` utilities module at tumatakbo bilang **payo** sa natitirang bahagi ng kurikulum, kasama ang isang advisory ESLint pass para sa JavaScript/TypeScript. Ang halimbawang baseline ay:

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

### 5.2 Pag-scan ng Seguridad

Ipinatupad sa [`.github/workflows/security.yml`](../../../.github/workflows/security.yml): pagsusuri ng CodeQL para sa Python at JavaScript/TypeScript (sa push, pull request, at lingguhang iskedyul) kasama ang pagsusuri ng dependency sa mga pull request. Ang halimbawang baseline ay:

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

## 6. Mga Pagpapabuti sa Karanasan ng Developer

### 6.1 Mga Pagpapahusay sa DevContainer

Ipinatupad sa [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) at [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh): kasama na ngayon sa container ang mga extension na Pylance, Black formatter, Ruff, ESLint, Prettier, at Copilot, pinapagana ang format-on-save na nakakonekta sa Black/Prettier config ng repo, at ini-install ang mga developer tool (`ruff`, `black`, `mypy`, `pytest`) upang ang [workflow para sa kalidad ng code](../../../.github/workflows/code-quality.yml) ay maaaring ulitin nang lokal. Ang `mcr.microsoft.com/devcontainers/universal` base image ay may kasama nang Python at Node, kaya walang karagdagang feature na kailangan. Ang halimbawang baseline ay:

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

### 6.2 Interactive Playground

Isaalang-alang ang pagdaragdag ng:
- Mga Jupyter notebook na may nakalagay nang API key (sa pamamagitan ng environment)
- Mga Gradio/Streamlit demo para sa mga visual learner
- Mga interactive na pagsusulit para sa pagtatasa ng kaalaman

---

## 7. Suporta sa Maraming Wika

### 7.1 Kasalukuyang Saklaw ng mga Wika

| Teknolohiya | Mga Saklaw na Aralin | Katayuan |
|------------|-----------------|--------|
| Python | Lahat | Kumpleto |
| TypeScript | 06-09, 11 | Bahagya |
| JavaScript | 06-08, 11 | Bahagya |
| .NET/C# | Ilan | Bahagya |

### 7.2 Mga Inirerekomendang Idagdag

1. **Go** - Lumalago sa mga tool para sa AI/ML
2. **Rust** - Mga application na kritikal ang performance
3. **Java/Kotlin** - Mga enterprise application

---

## 8. Mga Optimization sa Performance

### 8.1 Mga Optimization sa Antas ng Code

1. **Mga Pattern ng Async/Await**
   - Magdagdag ng mga async na halimbawa para sa batch processing
   - Ipakita ang mga sabayang API call

2. **Mga Estratehiya sa Caching**
   - Magdagdag ng mga halimbawa ng embedding caching
   - Ipakita ang mga pattern ng response caching

3. **Pag-optimize ng Token**
   - Magdagdag ng mga halimbawa ng paggamit ng tiktoken
   - Ipakita ang mga teknik sa prompt compression

### 8.2 Mga Halimbawa ng Pag-optimize ng Gastos

Magdagdag ng mga halimbawang nagpapakita ng:
- Pagpili ng model batay sa pagiging kumplikado ng gawain
- Prompt engineering para sa episyenteng paggamit ng token
- Batch processing para sa maramihang operasyon

---

## 9. Accessibility at Internationalization

### 9.1 Kasalukuyang Katayuan ng Pagsasalin

Ang lahat ng pagsasalin ay **kumpleto** at awtomatikong binubuo ng [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst), na gumagawa at nagpapanatiling naka-sync sa English na source ng mahigit 50 bersyon ng kurikulum sa iba't ibang wika. Ang isinaling nilalaman ay nasa `translations/` at ang mga localized na larawan ay nasa `translated_images/`; ang buong listahan ng mga available na wika ay nakalathala sa itaas ng README ng repository.

| Aspeto | Katayuan |
|--------|--------|
| Saklaw ng pagsasalin | Kumpleto — mahigit 50 wika, lahat ng aralin |
| Paraan ng pagsasalin | Awtomatiko sa pamamagitan ng [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| Pinananatiling naka-sync sa English na source | Oo — awtomatikong binubuo muli |

### 9.2 Mga Pagpapabuti sa Accessibility

1. Magdagdag ng alt text sa lahat ng larawan
2. Tiyaking may wastong syntax highlighting ang mga code sample
3. Magdagdag ng mga transcript para sa lahat ng video
4. Tiyaking sumusunod sa mga alituntunin ng WCAG ang contrast ng kulay

---

## 10. Priyoridad sa Pagpapatupad

### Phase 1: Agaran (Linggo 1-2)
- [x] Ayusin ang mga kritikal na isyu sa seguridad
- [x] Magdagdag ng configuration para sa kalidad ng code
- [x] Gumawa ng mga shared utility
- [x] Idokumento ang mga alituntunin sa seguridad

### Phase 2: Panandalian (Linggo 3-4)
- [x] I-update ang mga hindi na inirerekomendang API pattern (Chat Completions → Responses API, Python + TypeScript)
- [ ] Magdagdag ng type hints sa lahat ng Python file (tapos na para sa pinananatiling `shared/` module; pinanatiling simple ang mga sample sa aralin)
- [x] Magdagdag ng mga CI/CD workflow para sa kalidad ng code
- [x] Gumawa ng workflow para sa pag-scan ng seguridad

### Phase 3: Katamtamang Panahon (Buwan 2-3)
- [ ] Magdagdag ng bagong aralin sa seguridad
- [ ] Magdagdag ng aralin sa production deployment
- [x] Pahusayin ang setup ng DevContainer
- [ ] Magdagdag ng mga interactive na demo

### Phase 4: Pangmatagalan (Buwan 4 pataas)
- [ ] Magdagdag ng advanced na aralin sa RAG
- [ ] Palawakin ang saklaw ng mga wika
- [ ] Magdagdag ng komprehensibong test suite
- [ ] Gumawa ng programa sa sertipikasyon

---

## Konklusyon

Nagbibigay ang roadmap na ito ng isang nakabalangkas na paraan upang mapabuti ang kurikulum na Generative AI for Beginners. Sa pagtugon sa mga alalahanin sa seguridad, pagmodernisa ng mga API, at pagdaragdag ng nilalamang pang-edukasyon, mas maihahanda ng kurso ang mga mag-aaral para sa pagbuo ng mga AI application sa aktuwal na mundo.

Para sa mga tanong o kontribusyon, mangyaring magbukas ng issue sa GitHub repository.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->