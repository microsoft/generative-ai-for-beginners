# Roadmap para sa mga Pinahusay na Feature at Pagpapabuti

Inilalahad ng dokumentong ito ang mga inirerekomendang pagpapahusay at pagpapabuti para sa kurikulum ng Generative AI for Beginners, batay sa masusing pagsusuri ng code at pag-aaral ng pinakamahuhusay na kagawian sa industriya.

## Buod na Pangkalahatan

Sinuri ang codebase para sa seguridad, kalidad ng code, at pagiging epektibo sa pagtuturo. Nagbibigay ang dokumentong ito ng mga rekomendasyon para sa agarang pag-aayos, mga pagpapabuting dapat gawin sa malapit na panahon, at mga pagpapahusay sa hinaharap.

---

## 1. Mga Pagpapahusay sa Seguridad (Prayoridad: Kritikal)

### 1.1 Mga Agarang Pag-aayos (Nakumpleto)

| Isyu | Mga Apektadong File | Katayuan |
|-------|----------------|--------|
| Naka-hardcode ang SECRET_KEY | `05-advanced-prompts/python/aoai-solution.py` | Naayos |
| Walang pagpapatunay ng env | Maramihang JS/TS file | Naayos |
| Mga hindi ligtas na pagtawag sa function | `11-integrating-with-function-calling/js-githubmodels/app.js` | Naayos |
| Mga tumagas na file handle | `08-building-search-applications/scripts/` | Naayos |
| Walang mga timeout para sa request | `09-building-image-applications/python/` | Naayos |

### 1.2 Mga Karagdagang Inirerekomendang Feature para sa Seguridad

1. **Mga Halimbawa ng Rate Limiting**
   - Magdagdag ng halimbawang code na nagpapakita kung paano ipatupad ang rate limiting para sa mga API call
   - Magpakita ng mga pattern ng exponential backoff

2. **Pag-ikot ng API Key**
   - Magdagdag ng dokumentasyon tungkol sa pinakamahuhusay na kagawian sa pag-ikot ng mga API key
   - Magsama ng mga halimbawa ng paggamit sa Azure Key Vault o mga katulad na serbisyo

3. **Pagsasama ng Kaligtasan ng Nilalaman**
   - Magdagdag ng mga halimbawang gumagamit ng Azure Content Safety API
   - Magpakita ng mga pattern ng moderasyon para sa input/at output

---

## 2. Mga Pagpapabuti sa Kalidad ng Code

### 2.1 Mga Idinagdag na Configuration File

| File | Layunin |
|------|---------|
| `.eslintrc.json` | Mga panuntunan sa linting para sa JavaScript/at TypeScript |
| `.prettierrc` | Mga pamantayan sa pag-format ng code |
| `pyproject.toml` | Configuration ng tooling para sa Python (Black, Ruff, mypy) |

### 2.2 Mga Ginawang Shared Utility

Bagong `shared/python/` module na may:
- `env_utils.py` - Pangangasiwa sa mga variable ng environment
- `input_validation.py` - Pagpapatunay at paglilinis ng input
- `api_utils.py` - Mga wrapper para sa ligtas na API request

### 2.3 Mga Inirerekomendang Pagpapabuti sa Code

1. **Saklaw ng Type Hints**
   - Magdagdag ng type hints sa lahat ng Python file
   - Paganahin ang strict TypeScript mode sa lahat ng TS project

2. **Mga Pamantayan sa Dokumentasyon**
   - Magdagdag ng docstring sa lahat ng Python function
   - Magdagdag ng komento ng JSDoc sa lahat ng JavaScript/at TypeScript function

3. **Framework para sa Pagsubok**
   - Magdagdag ng configuration ng pytest at mga halimbawang test _(tapos na: configuration ng pytest sa `pyproject.toml`; mga halimbawang test para sa shared utility sa [`tests/`](../../../tests) na tumatakbo sa CI)_
   - Magdagdag ng configuration ng Jest para sa JavaScript/at TypeScript

---

## 3. Mga Pagpapahusay sa Pagtuturo

### 3.1 Mga Bagong Paksa ng Aralin

1. **Seguridad sa mga AI Application** (Iminungkahing Aralin 22)
   - Mga pag-atake ng prompt injection at mga depensa laban dito
   - Pamamahala ng API key
   - Moderasyon ng nilalaman
   - Rate limiting at pag-iwas sa pang-aabuso

2. **Pag-deploy sa Production** (Iminungkahing Aralin 23)
   - Containerization gamit ang Docker
   - Mga pipeline ng CI/at CD
   - Pagsubaybay at pag-log
   - Pamamahala ng gastos

3. **Mga Advanced na Teknik sa RAG** (Iminungkahing Aralin 24)
   - Hybrid search (keyword + semantic)
   - Mga estratehiya sa muling pagraranggo
   - Multi-modal RAG
   - Mga sukatan sa pagsusuri

### 3.2 Mga Pagpapabuti sa mga Umiiral na Aralin

| Aralin | Inirerekomendang Pagpapabuti |
|--------|------------------------|
| 06 - Pagbuo ng Teksto | Magdagdag ng mga halimbawa ng streaming response |
| 07 - Mga Chat Application | Magdagdag ng mga pattern ng memorya ng usapan |
| 08 - Mga Search Application | Magdagdag ng paghahambing ng mga vector database |
| 09 - Pagbuo ng Larawan | Magdagdag ng mga halimbawa ng pag-edit ng larawan/at variation |
| 11 - Pagtawag ng Function | Magdagdag ng parallel na pagtawag ng function |
| 15 - RAG | Magdagdag ng paghahambing ng mga estratehiya sa paghahati ng teksto |
| 17 - Mga AI Agent | Magdagdag ng orkestrasyon ng maraming agent |

---

## 4. Pagsasapanahon ng API

### 4.1 Mga Hindi na Inirerekomendang Pattern ng API (Nakumpleto ang Paglipat)

Lahat ng Python at TypeScript **chat** sample ay inilipat mula sa Chat Completions API patungo sa **Responses API** (`client.responses.create(...)` → `response.output_text`).

| Lumang Pattern | Bagong Pattern | Katayuan |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (chat) | `OpenAI(base_url="<endpoint>/openai/v1/")` (Responses API) | Nakumpleto |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | Nakumpleto |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript) | `openai` package `client.responses.create()` → `response.output_text` | Nakumpleto |
| `df.append()` (pandas) | `pd.concat()` | Nakumpleto |

> **Paalala:** Ang beta `azure-ai-inference` / `@azure-rest/ai-inference` SDK (`client.complete()`) ay itinigil noong 2026-08-26. Gumagamit na ngayon ang mga sample ng Microsoft Foundry Models ng `openai` SDK para sa Foundry `/openai/v1/` endpoint: `client.responses.create()` para sa mga OpenAI model gaya ng `gpt-5-mini`, at `client.chat.completions.create()` para sa mga model na hindi OpenAI (hal., Llama) at ang `temperature` mga demo. `AzureOpenAI()` ay sadyang pinanatili kung may bisa pa rin ito (mga embedding at pagbuo ng larawan).

### 4.2 Mga Bagong Feature ng API na Ipapakita

1. **Mga Structured Output** (OpenAI)
   - JSON mode
   - Pagtawag ng function gamit ang mahihigpit na schema

2. **Mga Kakayahan sa Vision**
   - Pagsusuri ng larawan gamit ang GPT-4o (vision)
   - Mga multi-modal na prompt

3. **Mga Built-in na Tool ng Responses API** (na pumapalit sa lumang Assistants API)
   - Code interpreter
   - Paghahanap ng file
   - Paghahanap sa web at mga custom na tool

---

## 5. Mga Pagpapahusay sa Imprastraktura

### 5.1 Mga Pagpapahusay sa CI/at CD

Ipinatupad sa [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml): linting ng Python/pag-format (Ruff + Black) ay **ipinatutupad** sa pinananatiling `shared/` module ng utility at tumatakbo **bilang paalala lamang** sa kabuuan ng natitirang kurikulum, kasama ang isang ESLint pass para sa JavaScript/at TypeScript. Narito ang halimbawang baseline:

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

### 5.2 Pag-scan para sa Seguridad

Ipinatupad sa [`.github/workflows/security.yml`](../../../.github/workflows/security.yml): pagsusuri ng CodeQL para sa Python at JavaScript/at TypeScript (sa bawat push, pull request, at lingguhang iskedyul) kasama ang pagsusuri ng dependency sa mga pull request. Narito ang halimbawang baseline:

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

## 6. Mga Pagpapahusay sa Karanasan ng Developer

### 6.1 Mga Pagpapahusay sa DevContainer

Ipinatupad sa [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) at [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh): kasama na ngayon sa container ang mga extension na Pylance, Black formatter, Ruff, ESLint, Prettier, at Copilot; naka-enable ang pag-format tuwing ise-save ayon sa Black/at Prettier config ng repo, at ini-install ang mga tool para sa developer (`ruff`, `black`, `mypy`, `pytest`) upang ang [workflow para sa kalidad ng code](../../../.github/workflows/code-quality.yml) ay maaaring kopyahin nang lokal. Ang `mcr.microsoft.com/devcontainers/universal` base image ay mayroon nang Python at Node, kaya hindi na kailangan ng karagdagang feature. Narito ang halimbawang baseline:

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

Pag-isipang idagdag ang:
- Mga Jupyter notebook na may nakahandang API key (sa pamamagitan ng environment)
- Mga demo sa Gradio/at Streamlit para sa mga mas madaling matuto sa pamamagitan ng biswal
- Mga interactive na quiz para tasahin ang kaalaman

---

## 7. Suporta sa Maraming Wika

### 7.1 Kasalukuyang Saklaw ng mga Wika

| Teknolohiya | Mga Saklaw na Aralin | Katayuan |
|------------|-----------------|--------|
| Python | Lahat | Kumpleto |
| TypeScript | 06-09, 11 | Bahagya |
| JavaScript | 06-08, 11 | Bahagya |
| .NET/C# | Ilan | Bahagya |

### 7.2 Mga Inirerekomendang Dagdag

1. **Go** - Lumalago ang tooling nito sa AI/at ML
2. **Rust** - Mga application na kritikal ang performance
3. **Java/Kotlin** - Mga enterprise application

---

## 8. Mga Pag-optimize sa Performance

### 8.1 Mga Pag-optimize sa Antas ng Code

1. **Mga Pattern ng Async/at Await**
   - Magdagdag ng mga async na halimbawa para sa batch processing
   - Magpakita ng magkakasabay na API call

2. **Mga Estratehiya sa Caching**
   - Magdagdag ng mga halimbawa ng pag-cache ng embedding
   - Magpakita ng mga pattern ng pag-cache ng response

3. **Pag-optimize ng Token**
   - Magdagdag ng mga halimbawa ng paggamit ng tiktoken
   - Magpakita ng mga teknik sa pag-compress ng prompt

### 8.2 Mga Halimbawa ng Pag-optimize ng Gastos

Magdagdag ng mga halimbawang nagpapakita ng:
- Pagpili ng model batay sa pagiging kumplikado ng gawain
- Prompt engineering para sa episyenteng paggamit ng token
- Batch processing para sa maramihang operasyon

---

## 9. Accessibility at Internasyonalisasyon

### 9.1 Kasalukuyang Katayuan ng Pagsasalin

Ang lahat ng pagsasalin ay **kumpleto** at awtomatikong ginagawa ng [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst), na gumagawa at nagpapanatiling nakaayon sa English source ang mga bersyon ng kurikulum sa mahigit 50 wika. Nasa ilalim ng `translations/` ang isinaling nilalaman, at nasa ilalim naman ng `translated_images/`ang mga larawang naka-localize; inilalathala sa itaas ng README ng repository ang buong listahan ng mga wikang magagamit.

| Aspeto | Katayuan |
|--------|--------|
| Saklaw ng pagsasalin | Kumpleto — mahigit 50 wika, lahat ng aralin |
| Paraan ng pagsasalin | Awtomatiko sa pamamagitan ng [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| Nakaayon sa English source | Oo — awtomatikong muling ginagawa |

### 9.2 Mga Pagpapahusay sa Accessibility

1. Magdagdag ng alt text sa lahat ng larawan
2. Tiyaking may wastong syntax highlighting ang mga sample ng code
3. Magdagdag ng mga transcript para sa lahat ng video
4. Tiyaking sumusunod sa mga alituntunin ng WCAG ang contrast ng kulay

---

## 10. Prayoridad sa Pagpapatupad

### Yugto 1: Agaran (Linggo 1-2)
- [x] Ayusin ang mga kritikal na isyu sa seguridad
- [x] Idagdag ang configuration para sa kalidad ng code
- [x] Gumawa ng mga shared utility
- [x] Idokumento ang mga alituntunin sa seguridad

### Yugto 2: Panandalian (Linggo 3-4)
- [x] I-update ang mga hindi na inirerekomendang pattern ng API (Chat Completions → Responses API, Python + TypeScript)
- [ ] Magdagdag ng type hints sa lahat ng Python file (tapos na ito para sa pinananatiling `shared/` module; pinananatiling simple ang mga sample sa aralin)
- [x] Magdagdag ng mga workflow ng CI/at CD para sa kalidad ng code
- [x] Gumawa ng workflow para sa pag-scan ng seguridad

### Yugto 3: Katamtamang Panahon (Buwan 2-3)
- [ ] Magdagdag ng bagong aralin tungkol sa seguridad
- [ ] Magdagdag ng aralin tungkol sa pag-deploy sa production
- [x] Pagbutihin ang setup ng DevContainer
- [ ] Magdagdag ng mga interactive na demo

### Yugto 4: Pangmatagalan (Buwan 4 pataas)
- [ ] Magdagdag ng aralin tungkol sa advanced na RAG
- [ ] Palawakin ang saklaw ng mga wika
- [ ] Magdagdag ng komprehensibong test suite
- [ ] Gumawa ng programa para sa sertipikasyon

---

## Konklusyon

Nagbibigay ang roadmap na ito ng nakabalangkas na paraan upang mapahusay ang kurikulum ng Generative AI for Beginners. Sa pagtugon sa mga alalahanin sa seguridad, pagsasapanahon ng mga API, at pagdaragdag ng nilalamang pang-edukasyon, mas maihahanda ng kurso ang mga mag-aaral sa pagbuo ng AI application sa totoong mundo.

Para sa mga tanong o kontribusyon, magbukas ng issue sa GitHub repository.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->