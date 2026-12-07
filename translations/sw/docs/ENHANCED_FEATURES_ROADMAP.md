# Ramani ya Vipengele Vilivyoboreshwa na Maboresho

Hati hii inaeleza maboresho na nyongeza zinazopendekezwa kwa mtaala wa AI Zalishi kwa Wanaoanza, kulingana na ukaguzi wa kina wa msimbo na uchanganuzi wa mbinu bora za sekta.

## Muhtasari wa Utendaji

Msingi wa msimbo umechanganuliwa kwa kuzingatia usalama, ubora wa msimbo na ufanisi wa elimu. Hati hii inatoa mapendekezo ya marekebisho ya haraka, maboresho ya muda mfupi na nyongeza za siku zijazo.

---

## 1. Maboresho ya Usalama (Kipaumbele: Muhimu Sana)

### 1.1 Marekebisho ya Haraka (Yamekamilika)

| Tatizo | Faili Zilizoathiriwa | Hali |
|-------|----------------|--------|
| SECRET_KEY iliyowekwa moja kwa moja kwenye msimbo | `05-advanced-prompts/python/aoai-solution.py` | Limerekebishwa |
| Uthibitishaji wa env haupo | Faili nyingi za JS/TS | Limerekebishwa |
| Miito ya vitendaji isiyo salama | `11-integrating-with-function-calling/js-githubmodels/app.js` | Limerekebishwa |
| Uvujaji wa vishikio vya faili | `08-building-search-applications/scripts/` | Limerekebishwa |
| Muda wa kusubiri wa maombi haupo | `09-building-image-applications/python/` | Limerekebishwa |

### 1.2 Vipengele vya Ziada vya Usalama Vinavyopendekezwa

1. **Mifano ya Kuweka Kikomo cha Kiwango cha Maombi**
   - Ongeza msimbo wa mfano unaoonyesha jinsi ya kuweka kikomo cha kiwango cha maombi ya API
   - Onyesha mifumo ya kusubiri inayoongezeka kwa kasi ya kielelezo

2. **Mzunguko wa Ubadilishaji wa Funguo za API**
   - Ongeza nyaraka kuhusu mbinu bora za kubadilisha funguo za API
   - Jumuisha mifano ya kutumia Azure Key Vault au huduma zinazofanana

3. **Ujumuishaji wa Usalama wa Maudhui**
   - Ongeza mifano inayotumia API ya Azure Content Safety
   - Onyesha mifumo ya usimamizi wa maudhui ya ingizo/tokeo

---

## 2. Maboresho ya Ubora wa Msimbo

### 2.1 Faili za Usanidi Zilizoongezwa

| Faili | Madhumuni |
|------|---------|
| `.eslintrc.json` | Kanuni za uchanganuzi wa makosa za JavaScript/TypeScript |
| `.prettierrc` | Viwango vya uumbizaji wa msimbo |
| `pyproject.toml` | Usanidi wa zana za Python (Black, Ruff, mypy) |

### 2.2 Vifaa vya Pamoja Vilivyoundwa

Moduli mpya ya `shared/python/` iliyo na:
- `env_utils.py` - Ushughulikiaji wa vigeu vya mazingira
- `input_validation.py` - Uthibitishaji na usafishaji wa ingizo
- `api_utils.py` - Vifungashio salama vya maombi ya API

### 2.3 Maboresho ya Msimbo Yanayopendekezwa

1. **Ufikiaji wa Vidokezo vya Aina**
   - Ongeza vidokezo vya aina kwenye faili zote za Python
   - Washa hali kali ya TypeScript katika miradi yote ya TS

2. **Viwango vya Nyaraka**
   - Ongeza docstring kwenye vitendaji vyote vya Python
   - Ongeza maoni ya JSDoc kwenye vitendaji vyote vya JavaScript/TypeScript

3. **Mfumo wa Majaribio**
   - Ongeza usanidi wa pytest na majaribio ya mfano _(yamefanywa: usanidi wa pytest katika `pyproject.toml`; majaribio ya mfano ya vifaa vya pamoja katika [`tests/`](../../../tests) yanaendeshwa katika CI)_
   - Ongeza usanidi wa Jest kwa JavaScript/TypeScript

---

## 3. Maboresho ya Kielimu

### 3.1 Mada Mpya za Masomo

1. **Usalama katika Programu za AI** (Somo la 22 Lililopendekezwa)
   - Mashambulizi ya kuingiza maagizo ya ulaghai na ulinzi dhidi yake
   - Usimamizi wa funguo za API
   - Usimamizi wa maudhui
   - Kuweka kikomo cha kiwango cha maombi na kuzuia matumizi mabaya

2. **Utekelezaji katika Mazingira ya Uzalishaji** (Somo la 23 Lililopendekezwa)
   - Uwekaji kwenye kontena kwa kutumia Docker
   - Mifuatano ya CI/CD
   - Ufuatiliaji na uwekaji kumbukumbu
   - Usimamizi wa gharama

3. **Mbinu za Kina za RAG** (Somo la 24 Lililopendekezwa)
   - Utafutaji mseto (neno muhimu + wa kisemantiki)
   - Mikakati ya kupanga upya matokeo
   - RAG ya aina nyingi za data
   - Vipimo vya tathmini

### 3.2 Maboresho ya Masomo Yaliyopo

| Somo | Uboreshaji Unaopendekezwa |
|--------|------------------------|
| 06 - Uzalishaji wa Maandishi | Ongeza mifano ya majibu yanayotiririshwa |
| 07 - Programu za Gumzo | Ongeza mifumo ya kumbukumbu ya mazungumzo |
| 08 - Programu za Utafutaji | Ongeza ulinganisho wa hifadhidata za vekta |
| 09 - Uzalishaji wa Picha | Ongeza mifano ya kuhariri/kutofautisha picha |
| 11 - Kuitisha Vitendaji | Ongeza uitishaji sambamba wa vitendaji |
| 15 - RAG | Ongeza ulinganisho wa mikakati ya kugawa vipande |
| 17 - Mawakala wa AI | Ongeza uratibu wa mawakala wengi |

---

## 4. Uboreshaji wa Kisasa wa API

### 4.1 Miundo ya API Iliyopitwa na Wakati (Uhamishaji Umekamilika)

Sampuli zote za **gumzo** za Python na TypeScript zimehamishwa kutoka Chat Completions API hadi **Responses API** (`client.responses.create(...)` → `response.output_text`).

| Muundo wa Zamani | Muundo Mpya | Hali |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (gumzo) | `OpenAI(base_url="<endpoint>/openai/v1/")` (Responses API) | Umekamilika |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | Umekamilika |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript) | kifurushi cha `openai` `client.responses.create()` → `response.output_text` | Umekamilika |
| `df.append()` (pandas) | `pd.concat()` | Umekamilika |

> **Dokezo:** SDK ya beta ya `azure-ai-inference` / `@azure-rest/ai-inference` (`client.complete()`) ilistaafishwa tarehe 2026-08-26. Sampuli za Microsoft Foundry Models sasa zinatumia SDK ya `openai` dhidi ya endpoint ya Foundry `/openai/v1/`: `client.responses.create()` kwa modeli za OpenAI kama vile `gpt-5-mini`, na `client.chat.completions.create()` kwa modeli zisizo za OpenAI (kwa mfano, Llama) na maonyesho ya `temperature`. `AzureOpenAI()` imehifadhiwa kimakusudi pale ambapo bado ni halali (ujumuishaji wa vekta na uzalishaji wa picha).

### 4.2 Vipengele Vipya vya API vya Kuonyesha

1. **Matokeo Yenye Muundo** (OpenAI)
   - Hali ya JSON
   - Uitishaji wa vitendaji wenye michoro ya data iliyo thabiti

2. **Uwezo wa Maono**
   - Uchambuzi wa picha kwa kutumia GPT-4o (maono)
   - Maagizo ya aina nyingi za data

3. **Zana Zilizojengewa Ndani za Responses API** (zinachukua nafasi ya Assistants API ya zamani)
   - Mkalimani wa msimbo
   - Utafutaji wa faili
   - Utafutaji wa wavuti na zana maalum

---

## 5. Maboresho ya Miundombinu

### 5.1 Maboresho ya CI/CD

Yalitekelezwa katika [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml): uchanganuzi/uumbizaji wa Python (Ruff + Black) **unatekelezwa kwa lazima** kwenye moduli ya zana za `shared/` inayodumishwa na unatumika kama **ushauri** kwenye sehemu nyingine za mtaala; pia kuna ukaguzi wa ushauri wa ESLint kwa JavaScript/TypeScript. Msingi wa mfano ulikuwa:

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

### 5.2 Uchanganuzi wa Usalama

Yalitekelezwa katika [`.github/workflows/security.yml`](../../../.github/workflows/security.yml): uchanganuzi wa CodeQL kwa Python na JavaScript/TypeScript (wakati wa kusukuma mabadiliko, ombi la kuvuta mabadiliko na ratiba ya kila wiki), pamoja na ukaguzi wa vitegemezi kwenye maombi ya kuvuta mabadiliko. Msingi wa mfano ulikuwa:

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

## 6. Maboresho ya Uzoefu wa Msanidi

### 6.1 Maboresho ya DevContainer

Yalitekelezwa katika [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) na [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh): kontena sasa linajumuisha viendelezi vya Pylance, kiumbizaji cha Black, Ruff, ESLint, Prettier na Copilot; linawasha uumbizaji wakati wa kuhifadhi uliounganishwa na usanidi wa Black/Prettier wa repo; na linasakinisha zana za msanidi (`ruff`, `black`, `mypy`, `pytest`) ili [mchakato wa ubora wa msimbo](../../../.github/workflows/code-quality.yml) uweze kuigwa kwenye kompyuta ya ndani. Picha msingi ya `mcr.microsoft.com/devcontainers/universal` tayari inajumuisha Python na Node, kwa hivyo hakuna vipengele vya ziada vinavyohitajika. Msingi wa mfano ulikuwa:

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

### 6.2 Uwanja wa Majaribio Shirikishi

Fikiria kuongeza:
- Notibuku za Jupyter zenye funguo za API zilizojazwa mapema (kupitia mazingira)
- Maonyesho ya Gradio/Streamlit kwa wanafunzi wanaojifunza kwa kuona
- Maswali shirikishi ya kupima maarifa

---

## 7. Usaidizi wa Lugha Nyingi

### 7.1 Upatikanaji wa Lugha kwa Sasa

| Teknolojia | Masomo Yanayoshughulikiwa | Hali |
|------------|-----------------|--------|
| Python | Yote | Imekamilika |
| TypeScript | 06-09, 11 | Sehemu |
| JavaScript | 06-08, 11 | Sehemu |
| .NET/C# | Baadhi | Sehemu |

### 7.2 Nyongeza Zinazopendekezwa

1. **Go** - Inazidi kutumika katika zana za AI/ML
2. **Rust** - Programu zinazohitaji utendaji wa hali ya juu
3. **Java/Kotlin** - Programu za biashara

---

## 8. Uboreshaji wa Utendaji

### 8.1 Uboreshaji katika Kiwango cha Msimbo

1. **Miundo ya Async/Await**
   - Ongeza mifano ya async ya uchakataji wa kundi
   - Onyesha miito sambamba ya API

2. **Mikakati ya Kuhifadhi Akiba**
   - Ongeza mifano ya kuhifadhi akiba ya ujumuishaji wa vekta
   - Onyesha mifumo ya kuhifadhi akiba ya majibu

3. **Uboreshaji wa Tokeni**
   - Ongeza mifano ya matumizi ya tiktoken
   - Onyesha mbinu za kubana maagizo

### 8.2 Mifano ya Uboreshaji wa Gharama

Ongeza mifano inayoonyesha:
- Uteuzi wa modeli kulingana na utata wa kazi
- Uhandisi wa maagizo kwa matumizi bora ya tokeni
- Uchakataji wa kundi kwa shughuli nyingi

---

## 9. Ufikikaji na Ujanibishaji wa Kimataifa

### 9.1 Hali ya Sasa ya Tafsiri

Tafsiri zote **zimekamilika** na hutengenezwa kiotomatiki na [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst), ambayo hutengeneza na kusawazisha matoleo ya mtaala katika lugha zaidi ya 50 na chanzo cha Kiingereza. Maudhui yaliyotafsiriwa yanapatikana chini ya `translations/` na picha zilizojanibishwa chini ya `translated_images/`; orodha kamili ya lugha zinazopatikana imechapishwa juu ya README ya hazina.

| Kipengele | Hali |
|--------|--------|
| Ufikiaji wa tafsiri | Umekamilika — lugha zaidi ya 50, masomo yote |
| Mbinu ya tafsiri | Kiotomatiki kupitia [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| Kusawazishwa na chanzo cha Kiingereza | Ndiyo — huzalishwa upya kiotomatiki |

### 9.2 Maboresho ya Ufikikaji

1. Ongeza maandishi mbadala kwenye picha zote
2. Hakikisha sampuli za msimbo zina uangazishaji sahihi wa sintaksia
3. Ongeza nakala za maandishi za video kwa maudhui yote ya video
4. Hakikisha utofauti wa rangi unakidhi miongozo ya WCAG

---

## 10. Kipaumbele cha Utekelezaji

### Awamu ya 1: Mara Moja (Wiki 1-2)
- [x] Rekebisha masuala muhimu ya usalama
- [x] Ongeza usanidi wa ubora wa msimbo
- [x] Unda vifaa vya pamoja
- [x] Andika miongozo ya usalama

### Awamu ya 2: Muda Mfupi (Wiki 3-4)
- [x] Sasisha miundo ya API iliyopitwa na wakati (Chat Completions → Responses API, Python + TypeScript)
- [ ] Ongeza vidokezo vya aina kwenye faili zote za Python (imefanywa kwa moduli ya `shared/` inayodumishwa; sampuli za masomo zimeachwa rahisi)
- [x] Ongeza mifuatano ya CI/CD ya ubora wa msimbo
- [x] Unda mchakato wa uchanganuzi wa usalama

### Awamu ya 3: Muda wa Kati (Mwezi wa 2-3)
- [ ] Ongeza somo jipya la usalama
- [ ] Ongeza somo la utekelezaji katika mazingira ya uzalishaji
- [x] Boresha usanidi wa DevContainer
- [ ] Ongeza maonyesho shirikishi

### Awamu ya 4: Muda Mrefu (Mwezi wa 4 na kuendelea)
- [ ] Ongeza somo la kina la RAG
- [ ] Panua upatikanaji wa lugha
- [ ] Ongeza seti kamili ya majaribio
- [ ] Unda mpango wa uidhinishaji

---

## Hitimisho

Ramani hii inatoa mbinu iliyopangwa ya kuboresha mtaala wa AI Zalishi kwa Wanaoanza. Kwa kushughulikia masuala ya usalama, kuboresha API na kuongeza maudhui ya kielimu, kozi hii itawaandaa vyema zaidi wanafunzi kwa ajili ya utengenezaji wa programu za AI za ulimwengu halisi.

Kwa maswali au michango, tafadhali fungua suala kwenye hazina ya GitHub.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->