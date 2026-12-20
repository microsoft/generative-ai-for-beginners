# ਵਿਸਤਾਰਿਤ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਅਤੇ ਸੁਧਾਰਾਂ ਦਾ ਰੋਡਮੈਪ

ਇਹ ਦਸਤਾਵੇਜ਼ ਵਿਆਪਕ ਕੋਡ ਸਮੀਖਿਆ ਅਤੇ ਉਦਯੋਗ ਦੇ ਸਰਵੋਤਮ ਅਭਿਆਸਾਂ ਦੇ ਵਿਸ਼ਲੇਸ਼ਣ ਦੇ ਆਧਾਰ ’ਤੇ, Generative AI for Beginners ਪਾਠਕ੍ਰਮ ਲਈ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੇ ਸੁਧਾਰਾਂ ਅਤੇ ਬਿਹਤਰੀਆਂ ਦੀ ਰੂਪਰੇਖਾ ਦਿੰਦਾ ਹੈ।

## ਕਾਰਜਕਾਰੀ ਸਾਰ

ਕੋਡਬੇਸ ਦਾ ਸੁਰੱਖਿਆ, ਕੋਡ ਗੁਣਵੱਤਾ ਅਤੇ ਸਿੱਖਿਆਤਮਕ ਪ੍ਰਭਾਵਸ਼ੀਲਤਾ ਦੇ ਪੱਖੋਂ ਵਿਸ਼ਲੇਸ਼ਣ ਕੀਤਾ ਗਿਆ ਹੈ। ਇਹ ਦਸਤਾਵੇਜ਼ ਤੁਰੰਤ ਸੁਧਾਰਾਂ, ਨੇੜਲੇ ਸਮੇਂ ਦੀਆਂ ਬਿਹਤਰੀਆਂ ਅਤੇ ਭਵਿੱਖੀ ਵਿਸਤਾਰਾਂ ਲਈ ਸਿਫ਼ਾਰਸ਼ਾਂ ਦਿੰਦਾ ਹੈ।

---

## 1. ਸੁਰੱਖਿਆ ਵਿੱਚ ਸੁਧਾਰ (ਤਰਜੀਹ: ਅਤਿ ਮਹੱਤਵਪੂਰਨ)

### 1.1 ਤੁਰੰਤ ਸੁਧਾਰ (ਪੂਰਾ ਕੀਤਾ)

| ਮਸਲਾ | ਪ੍ਰਭਾਵਿਤ ਫ਼ਾਈਲਾਂ | ਸਥਿਤੀ |
|-------|----------------|--------|
| ਹਾਰਡਕੋਡ ਕੀਤਾ SECRET_KEY | `05-advanced-prompts/python/aoai-solution.py` | ਠੀਕ ਕੀਤਾ |
| ਵਾਤਾਵਰਣੀ ਵੇਰੀਏਬਲਾਂ ਦੀ ਜਾਂਚ ਗੈਰਮੌਜੂਦ | ਕਈ JS/TS ਫ਼ਾਈਲਾਂ | ਠੀਕ ਕੀਤਾ |
| ਅਸੁਰੱਖਿਅਤ ਫੰਕਸ਼ਨ ਕਾਲਾਂ | `11-integrating-with-function-calling/js-githubmodels/app.js` | ਠੀਕ ਕੀਤਾ |
| ਫ਼ਾਈਲ ਹੈਂਡਲ ਲੀਕ | `08-building-search-applications/scripts/` | ਠੀਕ ਕੀਤਾ |
| ਬੇਨਤੀ ਸਮਾਂ-ਸੀਮਾਵਾਂ ਗੈਰਮੌਜੂਦ | `09-building-image-applications/python/` | ਠੀਕ ਕੀਤਾ |

### 1.2 ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀਆਂ ਵਾਧੂ ਸੁਰੱਖਿਆ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ

1. **ਰੇਟ ਲਿਮਿਟਿੰਗ ਦੀਆਂ ਉਦਾਹਰਨਾਂ**
   - API ਕਾਲਾਂ ਲਈ ਰੇਟ ਲਿਮਿਟਿੰਗ ਲਾਗੂ ਕਰਨ ਦਾ ਤਰੀਕਾ ਦਿਖਾਉਂਦਾ ਉਦਾਹਰਨ ਕੋਡ ਸ਼ਾਮਲ ਕਰੋ
   - ਐਕਸਪੋਨੈਂਸ਼ਲ ਬੈਕਆਫ਼ ਪੈਟਰਨ ਦਿਖਾਓ

2. **API ਕੁੰਜੀ ਰੋਟੇਸ਼ਨ**
   - API ਕੁੰਜੀਆਂ ਨੂੰ ਰੋਟੇਟ ਕਰਨ ਦੇ ਸਰਵੋਤਮ ਅਭਿਆਸਾਂ ਬਾਰੇ ਦਸਤਾਵੇਜ਼ ਸ਼ਾਮਲ ਕਰੋ
   - Azure Key Vault ਜਾਂ ਇਸ ਵਰਗੀਆਂ ਸੇਵਾਵਾਂ ਵਰਤਣ ਦੀਆਂ ਉਦਾਹਰਨਾਂ ਸ਼ਾਮਲ ਕਰੋ

3. **ਸਮੱਗਰੀ ਸੁਰੱਖਿਆ ਏਕੀਕਰਨ**
   - Azure Content Safety API ਦੀ ਵਰਤੋਂ ਵਾਲੀਆਂ ਉਦਾਹਰਨਾਂ ਸ਼ਾਮਲ ਕਰੋ
   - ਇਨਪੁੱਟ/ਅਤੇ ਆਉਟਪੁੱਟ ਮਾਡਰੇਸ਼ਨ ਪੈਟਰਨ ਦਿਖਾਓ

---

## 2. ਕੋਡ ਗੁਣਵੱਤਾ ਵਿੱਚ ਸੁਧਾਰ

### 2.1 ਸੰਰਚਨਾ ਫ਼ਾਈਲਾਂ ਸ਼ਾਮਲ ਕੀਤੀਆਂ

| ਫ਼ਾਈਲ | ਉਦੇਸ਼ |
|------|---------|
| `.eslintrc.json` | JavaScript/TypeScript ਲਿੰਟਿੰਗ ਨਿਯਮ |
| `.prettierrc` | ਕੋਡ ਫ਼ਾਰਮੈਟਿੰਗ ਮਿਆਰ |
| `pyproject.toml` | Python ਟੂਲਿੰਗ ਸੰਰਚਨਾ (Black, Ruff, mypy) |

### 2.2 ਸਾਂਝੀਆਂ ਯੂਟਿਲਿਟੀਆਂ ਬਣਾਈਆਂ

ਨਵਾਂ `shared/python/` ਮੋਡੀਊਲ, ਜਿਸ ਵਿੱਚ ਸ਼ਾਮਲ ਹਨ:
- `env_utils.py` - ਵਾਤਾਵਰਣੀ ਵੇਰੀਏਬਲਾਂ ਦੀ ਸੰਭਾਲ
- `input_validation.py` - ਇਨਪੁੱਟ ਦੀ ਜਾਂਚ ਅਤੇ ਸੈਨੀਟਾਈਜ਼ੇਸ਼ਨ
- `api_utils.py` - ਸੁਰੱਖਿਅਤ API ਬੇਨਤੀ ਰੈਪਰ

### 2.3 ਸਿਫ਼ਾਰਸ਼ ਕੀਤੇ ਕੋਡ ਸੁਧਾਰ

1. **ਟਾਈਪ ਹਿੰਟ ਕਵਰੇਜ**
   - ਸਾਰੀਆਂ Python ਫ਼ਾਈਲਾਂ ਵਿੱਚ ਟਾਈਪ ਹਿੰਟ ਸ਼ਾਮਲ ਕਰੋ
   - ਸਾਰੇ TS ਪ੍ਰੋਜੈਕਟਾਂ ਵਿੱਚ ਸਖ਼ਤ TypeScript ਮੋਡ ਚਾਲੂ ਕਰੋ

2. **ਦਸਤਾਵੇਜ਼ੀਕਰਨ ਦੇ ਮਿਆਰ**
   - ਸਾਰੇ Python ਫੰਕਸ਼ਨਾਂ ਵਿੱਚ docstrings ਸ਼ਾਮਲ ਕਰੋ
   - ਸਾਰੀਆਂ JavaScript/ਅਤੇ TypeScript ਫੰਕਸ਼ਨਾਂ ਵਿੱਚ JSDoc ਟਿੱਪਣੀਆਂ ਸ਼ਾਮਲ ਕਰੋ

3. **ਟੈਸਟਿੰਗ ਫਰੇਮਵਰਕ**
   - pytest ਸੰਰਚਨਾ ਅਤੇ ਉਦਾਹਰਨ ਟੈਸਟ ਸ਼ਾਮਲ ਕਰੋ _(ਪੂਰਾ: pytest ਸੰਰਚਨਾ `pyproject.toml`; ਸਾਂਝੀਆਂ ਯੂਟਿਲਿਟੀਆਂ ਲਈ ਉਦਾਹਰਨ ਟੈਸਟ [`tests/`](../../../tests) CI ਵਿੱਚ ਚਲਾਓ)_
   - JavaScript ਲਈ Jest ਸੰਰਚਨਾ ਸ਼ਾਮਲ ਕਰੋ/ਅਤੇ TypeScript ਲਈ

---

## 3. ਸਿੱਖਿਆਤਮਕ ਸੁਧਾਰ

### 3.1 ਨਵੇਂ ਪਾਠ ਵਿਸ਼ੇ

1. **AI ਐਪਲੀਕੇਸ਼ਨਾਂ ਵਿੱਚ ਸੁਰੱਖਿਆ** (ਪ੍ਰਸਤਾਵਿਤ ਪਾਠ 22)
   - ਪ੍ਰੌਂਪਟ ਇੰਜੈਕਸ਼ਨ ਹਮਲੇ ਅਤੇ ਬਚਾਅ
   - API ਕੁੰਜੀ ਪ੍ਰਬੰਧਨ
   - ਸਮੱਗਰੀ ਮਾਡਰੇਸ਼ਨ
   - ਰੇਟ ਲਿਮਿਟਿੰਗ ਅਤੇ ਦੁਰਵਰਤੋਂ ਦੀ ਰੋਕਥਾਮ

2. **ਉਤਪਾਦਨ ਵਿੱਚ ਡਿਪਲੌਇਮੈਂਟ** (ਪ੍ਰਸਤਾਵਿਤ ਪਾਠ 23)
   - Docker ਨਾਲ ਕੰਟੇਨਰੀਕਰਨ
   - CI/CD ਪਾਈਪਲਾਈਨਾਂ
   - ਨਿਗਰਾਨੀ ਅਤੇ ਲੌਗਿੰਗ
   - ਲਾਗਤ ਪ੍ਰਬੰਧਨ

3. **ਉੱਨਤ RAG ਤਕਨੀਕਾਂ** (ਪ੍ਰਸਤਾਵਿਤ ਪਾਠ 24)
   - ਹਾਈਬ੍ਰਿਡ ਖੋਜ (ਕੀਵਰਡ + ਸੈਮੈਂਟਿਕ)
   - ਰੀ-ਰੈਂਕਿੰਗ ਰਣਨੀਤੀਆਂ
   - ਮਲਟੀ-ਮੋਡਲ RAG
   - ਮੁਲਾਂਕਣ ਮੈਟ੍ਰਿਕਸ

### 3.2 ਮੌਜੂਦਾ ਪਾਠਾਂ ਵਿੱਚ ਸੁਧਾਰ

| ਪਾਠ | ਸਿਫ਼ਾਰਸ਼ ਕੀਤਾ ਸੁਧਾਰ |
|--------|------------------------|
| 06 - ਟੈਕਸਟ ਜਨਰੇਸ਼ਨ | ਸਟ੍ਰੀਮਿੰਗ ਜਵਾਬਾਂ ਦੀਆਂ ਉਦਾਹਰਨਾਂ ਸ਼ਾਮਲ ਕਰੋ |
| 07 - ਚੈਟ ਐਪਲੀਕੇਸ਼ਨਾਂ | ਗੱਲਬਾਤ ਦੀ ਮੈਮੋਰੀ ਦੇ ਪੈਟਰਨ ਸ਼ਾਮਲ ਕਰੋ |
| 08 - ਖੋਜ ਐਪਲੀਕੇਸ਼ਨਾਂ | ਵੈਕਟਰ ਡਾਟਾਬੇਸਾਂ ਦੀ ਤੁਲਨਾ ਸ਼ਾਮਲ ਕਰੋ |
| 09 - ਚਿੱਤਰ ਜਨਰੇਸ਼ਨ | ਚਿੱਤਰ ਸੰਪਾਦਨ/ਅਤੇ ਰੂਪਾਂਤਰ ਦੀਆਂ ਉਦਾਹਰਨਾਂ ਸ਼ਾਮਲ ਕਰੋ |
| 11 - ਫੰਕਸ਼ਨ ਕਾਲਿੰਗ | ਸਮਾਂਤਰ ਫੰਕਸ਼ਨ ਕਾਲਿੰਗ ਸ਼ਾਮਲ ਕਰੋ |
| 15 - RAG | ਚੰਕਿੰਗ ਰਣਨੀਤੀਆਂ ਦੀ ਤੁਲਨਾ ਸ਼ਾਮਲ ਕਰੋ |
| 17 - AI ਏਜੰਟ | ਮਲਟੀ-ਏਜੰਟ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ ਸ਼ਾਮਲ ਕਰੋ |

---

## 4. API ਦਾ ਆਧੁਨਿਕੀਕਰਨ

### 4.1 ਬਰਤਰਫ਼ ਕੀਤੇ API ਪੈਟਰਨ (ਮਾਈਗ੍ਰੇਸ਼ਨ ਪੂਰਾ)

ਸਾਰੇ Python ਅਤੇ TypeScript **ਚੈਟ** ਨਮੂਨਿਆਂ ਨੂੰ Chat Completions API ਤੋਂ **Responses API ਵਿੱਚ ਮਾਈਗ੍ਰੇਟ ਕਰ ਦਿੱਤਾ ਗਿਆ ਹੈ** (`client.responses.create(...)` → `response.output_text`).

| ਪੁਰਾਣਾ ਪੈਟਰਨ | ਨਵਾਂ ਪੈਟਰਨ | ਸਥਿਤੀ |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (ਚੈਟ) | `OpenAI(base_url="<endpoint>/openai/v1/")` (Responses API) | ਪੂਰਾ ਕੀਤਾ |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | ਪੂਰਾ ਕੀਤਾ |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript) | `openai` ਪੈਕੇਜ `client.responses.create()` → `response.output_text` | ਪੂਰਾ ਕੀਤਾ |
| `df.append()` (pandas) | `pd.concat()` | ਪੂਰਾ ਕੀਤਾ |

> **ਨੋਟ:** ਬੀਟਾ `azure-ai-inference` / `@azure-rest/ai-inference` SDK (`client.complete()`) ਨੂੰ 2026-08-26 ਨੂੰ ਬੰਦ ਕਰ ਦਿੱਤਾ ਗਿਆ ਸੀ। Microsoft Foundry Models ਦੇ ਨਮੂਨੇ ਹੁਣ Foundry `openai` ਐਂਡਪੌਇੰਟ ਨਾਲ SDK ਵਰਤਦੇ ਹਨ `/openai/v1/` ਇਨ੍ਹਾਂ ਲਈ: `client.responses.create()` OpenAI ਮਾਡਲਾਂ ਜਿਵੇਂ ਕਿ `gpt-5-mini`ਲਈ, ਅਤੇ `client.chat.completions.create()` ਗੈਰ-OpenAI ਮਾਡਲਾਂ ਲਈ (ਜਿਵੇਂ ਕਿ Llama) ਅਤੇ `temperature` ਡੈਮੋ। `AzureOpenAI()` ਜਿੱਥੇ ਹਾਲੇ ਵੀ ਵੈਧ ਹੈ, ਉੱਥੇ ਜਾਣ-ਬੁੱਝ ਕੇ ਬਰਕਰਾਰ ਰੱਖਿਆ ਗਿਆ ਹੈ (ਐਂਬੈਡਿੰਗ ਅਤੇ ਚਿੱਤਰ ਜਨਰੇਸ਼ਨ).

### 4.2 ਦਿਖਾਉਣ ਲਈ ਨਵੀਆਂ API ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ

1. **ਸੰਰਚਿਤ ਆਉਟਪੁੱਟ** (OpenAI)
   - JSON ਮੋਡ
   - ਸਖ਼ਤ ਸਕੀਮਾਵਾਂ ਨਾਲ ਫੰਕਸ਼ਨ ਕਾਲਿੰਗ

2. **ਵਿਜ਼ਨ ਸਮਰੱਥਾਵਾਂ**
   - GPT-4o ਨਾਲ ਚਿੱਤਰ ਵਿਸ਼ਲੇਸ਼ਣ (ਵਿਜ਼ਨ)
   - ਮਲਟੀ-ਮੋਡਲ ਪ੍ਰੌਂਪਟ

3. **Responses API ਦੇ ਬਿਲਟ-ਇਨ ਟੂਲ** (ਪੁਰਾਣੇ Assistants API ਦੀ ਥਾਂ ਲੈਂਦਾ ਹੈ)
   - ਕੋਡ ਇੰਟਰਪ੍ਰੀਟਰ
   - ਫ਼ਾਈਲ ਖੋਜ
   - ਵੈੱਬ ਖੋਜ ਅਤੇ ਕਸਟਮ ਟੂਲ

---

## 5. ਬੁਨਿਆਦੀ ਢਾਂਚੇ ਵਿੱਚ ਸੁਧਾਰ

### 5.1 CI/CD ਵਿੱਚ ਸੁਧਾਰ

ਵਿੱਚ ਲਾਗੂ ਕੀਤਾ ਗਿਆ [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml): Python ਲਿੰਟਿੰਗ/ਫ਼ਾਰਮੈਟਿੰਗ (Ruff + Black) ਨੂੰ **ਲਾਜ਼ਮੀ ਕੀਤਾ ਗਿਆ ਹੈ** ਸੰਭਾਲੀਆਂ ਜਾ ਰਹੀਆਂ `shared/` ਯੂਟਿਲਿਟੀਜ਼ ਮੋਡੀਊਲ ਵਿੱਚ ਚਲਦਾ ਹੈ **ਸਲਾਹਕਾਰੀ** ਪਾਠਕ੍ਰਮ ਦੇ ਬਾਕੀ ਹਿੱਸੇ ਵਿੱਚ, ਨਾਲ ਹੀ JavaScript/ਅਤੇ TypeScript ਲਈ ਸਲਾਹਕਾਰੀ ESLint ਜਾਂਚ। ਉਦਾਹਰਨਾਤਮਕ ਬੇਸਲਾਈਨ ਇਹ ਸੀ:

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

### 5.2 ਸੁਰੱਖਿਆ ਸਕੈਨਿੰਗ

ਵਿੱਚ ਲਾਗੂ ਕੀਤਾ ਗਿਆ [`.github/workflows/security.yml`](../../../.github/workflows/security.yml): Python ਅਤੇ JavaScript ਲਈ CodeQL ਵਿਸ਼ਲੇਸ਼ਣ/ਅਤੇ TypeScript ਲਈ (push, pull request ਅਤੇ ਹਫ਼ਤਾਵਾਰੀ ਸਮਾਂ-ਸਾਰਣੀ ’ਤੇ) ਨਾਲ ਹੀ pull request ਲਈ ਨਿਰਭਰਤਾ ਸਮੀਖਿਆ। ਉਦਾਹਰਨਾਤਮਕ ਬੇਸਲਾਈਨ ਇਹ ਸੀ:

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

## 6. ਡਿਵੈਲਪਰ ਅਨੁਭਵ ਵਿੱਚ ਸੁਧਾਰ

### 6.1 DevContainer ਵਿੱਚ ਸੁਧਾਰ

ਵਿੱਚ ਲਾਗੂ ਕੀਤਾ ਗਿਆ [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) ਅਤੇ [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh): ਕੰਟੇਨਰ ਵਿੱਚ ਹੁਣ Pylance, Black ਫ਼ਾਰਮੈਟਰ, Ruff, ESLint, Prettier ਅਤੇ Copilot ਐਕਸਟੈਂਸ਼ਨ ਸ਼ਾਮਲ ਹਨ; ਇਹ ਰਿਪੋਜ਼ਟਰੀ ਦੀ Black/ਅਤੇ Prettier ਸੰਰਚਨਾ ਨਾਲ ਜੁੜੀ ਸੇਵ-ਕਰਨ-ਵੇਲੇ ਫ਼ਾਰਮੈਟਿੰਗ ਚਾਲੂ ਕਰਦਾ ਹੈ ਅਤੇ ਡਿਵੈਲਪਰ ਟੂਲਿੰਗ ਸਥਾਪਤ ਕਰਦਾ ਹੈ (`ruff`, `black`, `mypy`, `pytest`) ਤਾਂ ਜੋ [ਕੋਡ-ਗੁਣਵੱਤਾ ਵਰਕਫ਼ਲੋ](../../../.github/workflows/code-quality.yml) ਨੂੰ ਸਥਾਨਕ ਤੌਰ ’ਤੇ ਦੁਹਰਾਇਆ ਜਾ ਸਕੇ। `mcr.microsoft.com/devcontainers/universal` ਬੇਸ ਇਮੇਜ ਵਿੱਚ ਪਹਿਲਾਂ ਹੀ Python ਅਤੇ Node ਸ਼ਾਮਲ ਹਨ, ਇਸ ਲਈ ਵਾਧੂ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਦੀ ਲੋੜ ਨਹੀਂ। ਉਦਾਹਰਨਾਤਮਕ ਬੇਸਲਾਈਨ ਇਹ ਸੀ:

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

### 6.2 ਇੰਟਰਐਕਟਿਵ ਪਲੇਗ੍ਰਾਊਂਡ

ਸ਼ਾਮਲ ਕਰਨ ਬਾਰੇ ਵਿਚਾਰ ਕਰੋ:
- ਪਹਿਲਾਂ ਤੋਂ ਭਰੀਆਂ API ਕੁੰਜੀਆਂ ਵਾਲੀਆਂ Jupyter ਨੋਟਬੁੱਕਾਂ (ਵਾਤਾਵਰਣ ਰਾਹੀਂ)
- Gradio/ਦ੍ਰਿਸ਼ਟੀਗਤ ਤੌਰ ’ਤੇ ਸਿੱਖਣ ਵਾਲਿਆਂ ਲਈ Streamlit ਡੈਮੋ
- ਗਿਆਨ ਦੇ ਮੁਲਾਂਕਣ ਲਈ ਇੰਟਰਐਕਟਿਵ ਕਵਿਜ਼

---

## 7. ਬਹੁ-ਭਾਸ਼ਾਈ ਸਹਾਇਤਾ

### 7.1 ਮੌਜੂਦਾ ਭਾਸ਼ਾ ਕਵਰੇਜ

| ਤਕਨਾਲੋਜੀ | ਸ਼ਾਮਲ ਪਾਠ | ਸਥਿਤੀ |
|------------|-----------------|--------|
| Python | ਸਾਰੇ | ਪੂਰਾ |
| TypeScript | 06-09, 11 | ਅੰਸ਼ਕ |
| JavaScript | 06-08, 11 | ਅੰਸ਼ਕ |
| .NET/C# | ਕੁਝ | ਅੰਸ਼ਕ |

### 7.2 ਸਿਫ਼ਾਰਸ਼ ਕੀਤੇ ਵਾਧੇ

1. **Go** - AI ਵਿੱਚ ਵਧ ਰਹੇ/ਅਤੇ ML ਟੂਲਿੰਗ
2. **Rust** - ਕਾਰਗੁਜ਼ਾਰੀ-ਮਹੱਤਵਪੂਰਨ ਐਪਲੀਕੇਸ਼ਨਾਂ
3. **Java/Kotlin** - ਐਂਟਰਪ੍ਰਾਈਜ਼ ਐਪਲੀਕੇਸ਼ਨਾਂ

---

## 8. ਕਾਰਗੁਜ਼ਾਰੀ ਅਨੁਕੂਲਨ

### 8.1 ਕੋਡ-ਪੱਧਰੀ ਅਨੁਕੂਲਨ

1. **Async/Await ਪੈਟਰਨ**
   - ਬੈਚ ਪ੍ਰੋਸੈਸਿੰਗ ਲਈ async ਉਦਾਹਰਨਾਂ ਸ਼ਾਮਲ ਕਰੋ
   - ਸਮਕਾਲੀ API ਕਾਲਾਂ ਦਿਖਾਓ

2. **ਕੈਸ਼ਿੰਗ ਰਣਨੀਤੀਆਂ**
   - ਐਂਬੈਡਿੰਗ ਕੈਸ਼ਿੰਗ ਦੀਆਂ ਉਦਾਹਰਨਾਂ ਸ਼ਾਮਲ ਕਰੋ
   - ਜਵਾਬ ਕੈਸ਼ਿੰਗ ਪੈਟਰਨ ਦਿਖਾਓ

3. **ਟੋਕਨ ਅਨੁਕੂਲਨ**
   - tiktoken ਦੀ ਵਰਤੋਂ ਦੀਆਂ ਉਦਾਹਰਨਾਂ ਸ਼ਾਮਲ ਕਰੋ
   - ਪ੍ਰੌਂਪਟ ਸੰਕੁਚਨ ਦੀਆਂ ਤਕਨੀਕਾਂ ਦਿਖਾਓ

### 8.2 ਲਾਗਤ ਅਨੁਕੂਲਨ ਦੀਆਂ ਉਦਾਹਰਨਾਂ

ਇਹ ਦਿਖਾਉਣ ਵਾਲੀਆਂ ਉਦਾਹਰਨਾਂ ਸ਼ਾਮਲ ਕਰੋ:
- ਕੰਮ ਦੀ ਜਟਿਲਤਾ ਦੇ ਆਧਾਰ ’ਤੇ ਮਾਡਲ ਚੋਣ
- ਟੋਕਨ-ਕੁਸ਼ਲਤਾ ਲਈ ਪ੍ਰੌਂਪਟ ਇੰਜੀਨੀਅਰਿੰਗ
- ਵੱਡੇ ਪੱਧਰ ਦੇ ਕਾਰਜਾਂ ਲਈ ਬੈਚ ਪ੍ਰੋਸੈਸਿੰਗ

---

## 9. ਪਹੁੰਚਯੋਗਤਾ ਅਤੇ ਅੰਤਰਰਾਸ਼ਟਰੀਕਰਨ

### 9.1 ਮੌਜੂਦਾ ਅਨੁਵਾਦ ਸਥਿਤੀ

ਸਾਰੇ ਅਨੁਵਾਦ **ਪੂਰੇ ਹਨ** ਅਤੇ ਇਹਨਾਂ ਨੂੰ ਆਪਣੇ ਆਪ ਤਿਆਰ ਕਰਦਾ ਹੈ [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst), ਜੋ ਪਾਠਕ੍ਰਮ ਦੇ 50 ਤੋਂ ਵੱਧ ਭਾਸ਼ਾਈ ਸੰਸਕਰਣਾਂ ਨੂੰ ਅੰਗਰੇਜ਼ੀ ਸਰੋਤ ਨਾਲ ਸਮਕਾਲੀ ਰੱਖਦਾ ਹੈ। ਅਨੁਵਾਦਿਤ ਸਮੱਗਰੀ ਇੱਥੇ ਹੈ `translations/` ਅਤੇ ਸਥਾਨਕਕ੍ਰਿਤ ਤਸਵੀਰਾਂ ਇੱਥੇ ਹਨ `translated_images/`; ਉਪਲਬਧ ਭਾਸ਼ਾਵਾਂ ਦੀ ਪੂਰੀ ਸੂਚੀ ਰਿਪੋਜ਼ਟਰੀ ਦੇ README ਦੇ ਸਿਖਰ ’ਤੇ ਪ੍ਰਕਾਸ਼ਿਤ ਹੈ।

| ਪਹਿਲੂ | ਸਥਿਤੀ |
|--------|--------|
| ਅਨੁਵਾਦ ਕਵਰੇਜ | ਪੂਰੀ — 50 ਤੋਂ ਵੱਧ ਭਾਸ਼ਾਵਾਂ, ਸਾਰੇ ਪਾਠ |
| ਅਨੁਵਾਦ ਵਿਧੀ | ਆਟੋਮੈਟਿਕ ਤੌਰ ’ਤੇ [Azure Co-op Translator ਰਾਹੀਂ](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| ਅੰਗਰੇਜ਼ੀ ਸਰੋਤ ਨਾਲ ਸਮਕਾਲੀ ਰੱਖਿਆ ਜਾਂਦਾ ਹੈ | ਹਾਂ — ਆਪਣੇ ਆਪ ਮੁੜ ਤਿਆਰ ਕੀਤਾ ਜਾਂਦਾ ਹੈ |

### 9.2 ਪਹੁੰਚਯੋਗਤਾ ਵਿੱਚ ਸੁਧਾਰ

1. ਸਾਰੀਆਂ ਤਸਵੀਰਾਂ ਲਈ alt text ਸ਼ਾਮਲ ਕਰੋ
2. ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਕੋਡ ਨਮੂਨਿਆਂ ਵਿੱਚ ਢੁੱਕਵੀਂ ਸਿੰਟੈਕਸ ਹਾਈਲਾਈਟਿੰਗ ਹੋਵੇ
3. ਸਾਰੀ ਵੀਡੀਓ ਸਮੱਗਰੀ ਲਈ ਵੀਡੀਓ ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ ਸ਼ਾਮਲ ਕਰੋ
4. ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਰੰਗਾਂ ਦਾ ਕਾਂਟ੍ਰਾਸਟ WCAG ਦਿਸ਼ਾ-ਨਿਰਦੇਸ਼ਾਂ ’ਤੇ ਖਰਾ ਉਤਰੇ

---

## 10. ਲਾਗੂ ਕਰਨ ਦੀ ਤਰਜੀਹ

### ਪੜਾਅ 1: ਤੁਰੰਤ (ਹਫ਼ਤਾ 1-2)
- [x] ਅਤਿ ਮਹੱਤਵਪੂਰਨ ਸੁਰੱਖਿਆ ਮੁੱਦੇ ਠੀਕ ਕਰੋ
- [x] ਕੋਡ ਗੁਣਵੱਤਾ ਸੰਰਚਨਾ ਸ਼ਾਮਲ ਕਰੋ
- [x] ਸਾਂਝੀਆਂ ਯੂਟਿਲਿਟੀਆਂ ਬਣਾਓ
- [x] ਸੁਰੱਖਿਆ ਦਿਸ਼ਾ-ਨਿਰਦੇਸ਼ਾਂ ਦਾ ਦਸਤਾਵੇਜ਼ ਬਣਾਓ

### ਪੜਾਅ 2: ਥੋੜ੍ਹੇ ਸਮੇਂ ਲਈ (ਹਫ਼ਤਾ 3-4)
- [x] ਬਰਤਰਫ਼ API ਪੈਟਰਨ ਅੱਪਡੇਟ ਕਰੋ (Chat Completions → Responses API, Python + TypeScript)
- [ ] ਸਾਰੀਆਂ Python ਫ਼ਾਈਲਾਂ ਵਿੱਚ ਟਾਈਪ ਹਿੰਟ ਸ਼ਾਮਲ ਕਰੋ (ਸੰਭਾਲੇ ਜਾ ਰਹੇ `shared/` ਮੋਡੀਊਲ ਵਿੱਚ ਪੂਰਾ; ਪਾਠ ਦੇ ਨਮੂਨੇ ਸਾਦੇ ਰੱਖੇ ਗਏ)
- [x] CI/ਕੋਡ ਗੁਣਵੱਤਾ ਲਈ CD ਵਰਕਫ਼ਲੋ ਸ਼ਾਮਲ ਕਰੋ
- [x] ਸੁਰੱਖਿਆ ਸਕੈਨਿੰਗ ਵਰਕਫ਼ਲੋ ਬਣਾਓ

### ਪੜਾਅ 3: ਮੱਧ-ਮਿਆਦ (ਮਹੀਨਾ 2-3)
- [ ] ਨਵਾਂ ਸੁਰੱਖਿਆ ਪਾਠ ਸ਼ਾਮਲ ਕਰੋ
- [ ] ਉਤਪਾਦਨ ਵਿੱਚ ਡਿਪਲੌਇਮੈਂਟ ਦਾ ਪਾਠ ਸ਼ਾਮਲ ਕਰੋ
- [x] DevContainer ਸੈੱਟਅੱਪ ਸੁਧਾਰੋ
- [ ] ਇੰਟਰਐਕਟਿਵ ਡੈਮੋ ਸ਼ਾਮਲ ਕਰੋ

### ਪੜਾਅ 4: ਲੰਮੀ ਮਿਆਦ (ਮਹੀਨਾ 4+)
- [ ] ਉੱਨਤ RAG ਪਾਠ ਸ਼ਾਮਲ ਕਰੋ
- [ ] ਭਾਸ਼ਾ ਕਵਰੇਜ ਵਧਾਓ
- [ ] ਵਿਆਪਕ ਟੈਸਟ ਸੂਟ ਸ਼ਾਮਲ ਕਰੋ
- [ ] ਪ੍ਰਮਾਣੀਕਰਨ ਪ੍ਰੋਗਰਾਮ ਬਣਾਓ

---

## ਨਤੀਜਾ

ਇਹ ਰੋਡਮੈਪ Generative AI for Beginners ਪਾਠਕ੍ਰਮ ਨੂੰ ਬਿਹਤਰ ਬਣਾਉਣ ਲਈ ਇੱਕ ਢਾਂਚਾਗਤ ਪਹੁੰਚ ਦਿੰਦਾ ਹੈ। ਸੁਰੱਖਿਆ ਸੰਬੰਧੀ ਚਿੰਤਾਵਾਂ ਦੂਰ ਕਰਕੇ, API ਦਾ ਆਧੁਨਿਕੀਕਰਨ ਕਰਕੇ ਅਤੇ ਸਿੱਖਿਆਤਮਕ ਸਮੱਗਰੀ ਜੋੜ ਕੇ, ਇਹ ਕੋਰਸ ਵਿਦਿਆਰਥੀਆਂ ਨੂੰ ਅਸਲ ਦੁਨੀਆ ਦੀਆਂ AI ਐਪਲੀਕੇਸ਼ਨਾਂ ਦੇ ਵਿਕਾਸ ਲਈ ਹੋਰ ਚੰਗੀ ਤਰ੍ਹਾਂ ਤਿਆਰ ਕਰੇਗਾ।

ਸਵਾਲਾਂ ਜਾਂ ਯੋਗਦਾਨਾਂ ਲਈ, ਕਿਰਪਾ ਕਰਕੇ GitHub ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ ਇੱਕ ਇਸ਼ੂ ਖੋਲ੍ਹੋ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->