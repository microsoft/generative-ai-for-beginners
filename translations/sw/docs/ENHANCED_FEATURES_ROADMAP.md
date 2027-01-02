# Ramani ya Vipengele Vilivyoboreshwa na Maboresho

Waraka huu unaeleza maboresho yanayopendekezwa kwa mtaala wa Generative AI for Beginners, kwa kuzingatia ukaguzi na uchanganuzi wa kina wa msimbo pamoja na mbinu bora za sekta.

## Muhtasari wa Uongozi

Msingi wa msimbo umechanganuliwa kuhusu usalama, ubora wa msimbo na ufanisi wa kielimu. Waraka huu unatoa mapendekezo ya marekebisho ya haraka, maboresho ya muda mfupi na maboresho ya siku zijazo.

---

## 1. Maboresho ya Usalama (Kipaumbele: Muhimu Sana)

### 1.1 Marekebisho ya Haraka (Yamekamilika)

| Tatizo | Faili Zilizoathiriwa | Hali |
|-------|----------------|--------|
| Iliyowekwa moja kwa moja kwenye msimbo SECRET_KEY | `05-advanced-prompts/python/aoai-solution.py` | Imerekebishwa |
| Uthibitishaji wa env haupo | Faili nyingi za JS/na TS | Imerekebishwa |
| Miito ya vitendaji isiyo salama | `11-integrating-with-function-calling/js-githubmodels/app.js` | Imerekebishwa |
| Uvujaji wa vidhibiti vya faili | `08-building-search-applications/scripts/` | Imerekebishwa |
| Muda wa kusubiri wa maombi haupo | `09-building-image-applications/python/` | Imerekebishwa |

### 1.2 Vipengele vya Ziada vya Usalama Vinavyopendekezwa

1. **Mifano ya Kupunguza Kiwango cha Maombi**
   - Ongeza msimbo wa mfano unaoonyesha jinsi ya kupunguza kiwango cha miito ya API
   - Onyesha mifumo ya kusubiri kwa muda unaoongezeka kwa kasi

2. **Kubadilisha API Key**
   - Ongeza nyaraka kuhusu mbinu bora za kubadilisha API keys
   - Jumuisha mifano ya kutumia Azure Key Vault au huduma zinazofanana

3. **Ujumuishaji wa Usalama wa Maudhui**
   - Ongeza mifano inayotumia Azure Content Safety API
   - Onyesha mifumo ya udhibiti wa/ingizo na matokeo

---

## 2. Maboresho ya Ubora wa Msimbo

### 2.1 Faili za Usanidi Zilizoongezwa

| Faili | Madhumuni |
|------|---------|
| `.eslintrc.json` | JavaScript/sheria za ukaguzi wa msimbo za TypeScript |
| `.prettierrc` | Viwango vya uumbizaji wa msimbo |
| `pyproject.toml` | Usanidi wa zana za Python (Black, Ruff, mypy) |

### 2.2 Zana za Pamoja Zilizoundwa

Moduli mpya `shared/python/` yenye:
- `env_utils.py` - Ushughulikiaji wa vigeu vya mazingira
- `input_validation.py` - Uthibitishaji na usafishaji wa ingizo
- `api_utils.py` - Vifungashio salama vya maombi ya API

### 2.3 Maboresho ya Msimbo Yanayopendekezwa

1. **Ufunikaji wa Vidokezo vya Aina**
   - Ongeza vidokezo vya aina kwenye faili zote za Python
   - Washa hali kali ya TypeScript katika miradi yote ya TS

2. **Viwango vya Nyaraka**
   - Ongeza docstrings kwenye vitendaji vyote vya Python
   - Ongeza maoni ya JSDoc kwenye vitendaji vyote vya JavaScript/na TypeScript

3. **Mfumo wa Majaribio**
   - Ongeza usanidi wa pytest na majaribio ya mfano _(imekamilika: usanidi wa pytest katika `pyproject.toml`; majaribio ya mfano ya zana za pamoja katika [`tests/`](../../../tests) yaendeshwe katika CI)_
   - Ongeza usanidi wa Jest kwa JavaScript/na TypeScript

---

## 3. Maboresho ya Kielimu

### 3.1 Mada Mpya za Masomo

1. **Usalama katika Programu za AI** (Somo Linalopendekezwa la 22)
   - Mashambulizi ya kuingiza maagizo kwenye prompt na ulinzi dhidi yake
   - Usimamizi wa API key
   - Udhibiti wa maudhui
   - Kupunguza kiwango cha maombi na kuzuia matumizi mabaya

2. **Uwekaji wa Programu katika Mazingira ya Uzalishaji** (Somo Linalopendekezwa la 23)
   - Uwekaji kwenye kontena kwa Docker
   - Mabomba ya CI/na CD
   - Ufuatiliaji na uwekaji wa kumbukumbu
   - Usimamizi wa gharama

3. **Mbinu za Kina za RAG** (Somo Linalopendekezwa la 24)
   - Utafutaji mseto (neno muhimu + kisemantiki)
   - Mikakati ya kupanga upya
   - RAG ya njia nyingi
   - Vipimo vya tathmini

### 3.2 Maboresho ya Masomo Yaliyopo

| Somo | Uboreshaji Unaopendekezwa |
|--------|------------------------|
| 06 - Uzalishaji wa Maandishi | Ongeza mifano ya majibu yanayotiririshwa |
| 07 - Programu za Gumzo | Ongeza mifumo ya kumbukumbu ya mazungumzo |
| 08 - Programu za Utafutaji | Ongeza ulinganisho wa hifadhidata za vekta |
| 09 - Uzalishaji wa Picha | Ongeza uhariri wa picha/na mifano ya kubadilisha picha |
| 11 - Kuita Vitendaji | Ongeza miito sambamba ya vitendaji |
| 15 - RAG | Ongeza ulinganisho wa mikakati ya kugawa vipande |
| 17 - Ajenti za AI | Ongeza uratibu wa ajenti nyingi |

---

## 4. Uboreshaji wa API

### 4.1 Miundo ya API Iliyoacha Kutumika (Uhamishaji Umekamilika)

Mifano yote ya Python na TypeScript ya **chat** imehamishwa kutoka Chat Completions API kwenda **Responses API** (`client.responses.create(...)` → `response.output_text`).

| Muundo wa Zamani | Muundo Mpya | Hali |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (chat) | `OpenAI(base_url="<endpoint>/openai/v1/")` (Responses API) | Imekamilika |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | Imekamilika |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript) | `openai` kifurushi `client.responses.create()` → `response.output_text` | Imekamilika |
| `df.append()` (pandas) | `pd.concat()` | Imekamilika |

> **Dokezo:** Beta ya `azure-ai-inference` / `@azure-rest/ai-inference` SDK (`client.complete()`) ilisitishwa tarehe 2026-08-26. Mifano ya Microsoft Foundry Models sasa inatumia `openai` SDK dhidi ya endpoint ya Foundry `/openai/v1/` : `client.responses.create()` kwa modeli za OpenAI kama vile `gpt-5-mini`, na `client.chat.completions.create()` kwa modeli zisizo za OpenAI (kwa mfano Llama) na `temperature` mifano ya maonyesho. `AzureOpenAI()` imeachwa kwa makusudi pale ambapo bado ni halali (embeddings na uzalishaji wa picha).

### 4.2 Vipengele Vipya vya API vya Kuonyesha

1. **Matokeo Yenye Muundo** (OpenAI)
   - Hali ya JSON
   - Kuita vitendaji kwa kutumia miundo thabiti

2. **Uwezo wa Maono**
   - Uchanganuzi wa picha kwa GPT-4o (vision)
   - Maagizo ya njia nyingi

3. **Zana Zilizojengewa Ndani za Responses API** (inachukua nafasi ya Assistants API ya zamani)
   - Mkalimani wa msimbo
   - Utafutaji wa faili
   - Utafutaji wa wavuti na zana maalum

---

## 5. Maboresho ya Miundombinu

### 5.1 CI/na Maboresho ya CD

Imetekelezwa katika [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml): ukaguzi wa msimbo wa Python/na uumbizaji (Ruff + Black) unatekelezwa **kwa lazima** kwenye moduli ya `shared/` utilities **kwa ushauri** katika sehemu nyingine za mtaala, pamoja na ukaguzi wa ushauri wa ESLint kwa JavaScript/na TypeScript. Msingi wa mfano ulikuwa:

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

Imetekelezwa katika [`.github/workflows/security.yml`](../../../.github/workflows/security.yml): uchanganuzi wa CodeQL kwa Python na JavaScript/na TypeScript (wakati wa push, pull request na ratiba ya kila wiki) pamoja na ukaguzi wa utegemezi kwenye pull requests. Msingi wa mfano ulikuwa:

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

Imetekelezwa katika [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) na [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh): kontena sasa linajumuisha viendelezi vya Pylance, Black formatter, Ruff, ESLint, Prettier na Copilot, linawezesha uumbizaji wakati wa kuhifadhi uliounganishwa na usanidi wa Black/na Prettier wa hazina, na kusakinisha zana za msanidi (`ruff`, `black`, `mypy`, `pytest`) ili [mtiririko wa kazi wa ubora wa msimbo](../../../.github/workflows/code-quality.yml) uweze kutekelezwa tena ndani ya kompyuta ya ndani. Picha ya msingi `mcr.microsoft.com/devcontainers/universal` tayari inajumuisha Python na Node, kwa hivyo hakuna vipengele vya ziada vinavyohitajika. Msingi wa mfano ulikuwa:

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

### 6.2 Eneo la Majaribio Shirikishi

Fikiria kuongeza:
- Daftari za Jupyter zenye API keys zilizojazwa mapema (kupitia mazingira)
- Mifano ya maonyesho ya Gradio/na Streamlit kwa wanafunzi wanaojifunza kwa kuona
- Maswali shirikishi ya kupima maarifa

---

## 7. Usaidizi wa Lugha Nyingi

### 7.1 Ufunikaji wa Lugha wa Sasa

| Teknolojia | Masomo Yaliyofunikwa | Hali |
|------------|-----------------|--------|
| Python | Yote | Imekamilika |
| TypeScript | 06-09, 11 | Sehemu |
| JavaScript | 06-08, 11 | Sehemu |
| .NET/C# | Baadhi | Sehemu |

### 7.2 Nyongeza Zinazopendekezwa

1. **Go** - Inaongezeka katika zana za AI/na ML
2. **Rust** - Programu zinazohitaji utendaji wa juu
3. **Java/na Kotlin** - Programu za biashara

---

## 8. Uboreshaji wa Utendaji

### 8.1 Maboresho katika Kiwango cha Msimbo

1. **Mifumo ya Async/na Await**
   - Ongeza mifano ya async ya uchakataji wa kundi
   - Onyesha miito sambamba ya API

2. **Mikakati ya Kuhifadhi Kwenye Akiba**
   - Ongeza mifano ya kuhifadhi embeddings kwenye akiba
   - Onyesha mifumo ya kuhifadhi majibu kwenye akiba

3. **Uboreshaji wa Token**
   - Ongeza mifano ya matumizi ya tiktoken
   - Onyesha mbinu za kufupisha prompt

### 8.2 Mifano ya Kuboresha Gharama

Ongeza mifano inayoonyesha:
- Uteuzi wa modeli kulingana na utata wa kazi
- Uhandisi wa prompt kwa matumizi bora ya token
- Uchakataji wa kundi kwa shughuli nyingi

---

## 9. Ufikikaji na Ujanibishaji

### 9.1 Hali ya Sasa ya Tafsiri

Tafsiri zote **zimekamilika** na zinatengenezwa kiotomatiki na [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst), ambayo hutengeneza na kusawazisha matoleo 50+ ya lugha ya mtaala na chanzo cha Kiingereza. Maudhui yaliyotafsiriwa yako ndani ya `translations/` na picha zilizojanibishwa ndani ya `translated_images/`; orodha kamili ya lugha zinazopatikana imechapishwa juu ya README ya hazina.

| Kipengele | Hali |
|--------|--------|
| Ufunikaji wa tafsiri | Umekamilika — lugha 50+, masomo yote |
| Mbinu ya tafsiri | Imejiendesha kupitia [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| Inasawazishwa na chanzo cha Kiingereza | Ndiyo — hutengenezwa upya kiotomatiki |

### 9.2 Maboresho ya Ufikikaji

1. Ongeza maandishi mbadala kwenye picha zote
2. Hakikisha mifano ya msimbo ina uangaziaji sahihi wa sintaksia
3. Ongeza nakala za video kwa maudhui yote ya video
4. Hakikisha utofautishaji wa rangi unafuata miongozo ya WCAG

---

## 10. Kipaumbele cha Utekelezaji

### Awamu ya 1: Mara Moja (Wiki 1-2)
- [x] Rekebisha masuala muhimu ya usalama
- [x] Ongeza usanidi wa ubora wa msimbo
- [x] Unda zana za pamoja
- [x] Andika miongozo ya usalama

### Awamu ya 2: Muda Mfupi (Wiki 3-4)
- [x] Sasisha miundo ya API iliyoacha kutumika (Chat Completions → Responses API, Python + TypeScript)
- [ ] Ongeza vidokezo vya aina kwenye faili zote za Python (imekamilika kwa moduli ya `shared/` utilities)
- [x] Ongeza mtiririko wa kazi wa CI/na CD kwa ubora wa msimbo
- [x] Unda mtiririko wa kazi wa uchanganuzi wa usalama

### Awamu ya 3: Muda wa Kati (Mwezi 2-3)
- [ ] Ongeza somo jipya la usalama
- [ ] Ongeza somo la uwekaji wa programu katika mazingira ya uzalishaji
- [x] Boresha usanidi wa DevContainer
- [ ] Ongeza maonyesho shirikishi

### Awamu ya 4: Muda Mrefu (Mwezi wa 4 na kuendelea)
- [ ] Ongeza somo la kina la RAG
- [ ] Panua ufunikaji wa lugha
- [ ] Ongeza mkusanyiko kamili wa majaribio
- [ ] Unda programu ya uthibitishaji wa ujuzi

---

## Hitimisho

Ramani hii ya hatua inatoa mbinu yenye muundo ya kuboresha mtaala wa Generative AI for Beginners. Kwa kushughulikia masuala ya usalama, kusasisha API na kuongeza maudhui ya kielimu, kozi itawaandaa wanafunzi vyema zaidi kwa ajili ya uundaji wa programu za AI za ulimwengu halisi.

Kwa maswali au michango, tafadhali fungua issue kwenye hazina ya GitHub.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->