# ਬਦਲਾਅ-ਸੂਚੀ

Generative AI for Beginners ਪਾਠਕ੍ਰਮ ਦੇ ਸਾਰੇ ਮਹੱਤਵਪੂਰਨ ਬਦਲਾਅ ਇਸ ਫ਼ਾਈਲ ਵਿੱਚ ਦਰਜ ਕੀਤੇ ਗਏ ਹਨ।

ਇਸ ਦਾ ਫਾਰਮੈਟ ਆਧਾਰਿਤ ਹੈ [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)। ਕਿਉਂਕਿ ਇਹ ਇੱਕ
ਵਰਜਨ ਵਾਲੇ ਸੌਫ਼ਟਵੇਅਰ ਪੈਕੇਜ ਦੀ ਬਜਾਏ ਸਿੱਖਣ ਦਾ ਪਾਠਕ੍ਰਮ ਹੈ, ਇਸ ਲਈ ਐਂਟਰੀਆਂ ਮਿਤੀ ਅਨੁਸਾਰ ਸਮੂਹਬੱਧ ਕੀਤੀਆਂ ਗਈਆਂ ਹਨ।

## [2026-12-04] — ਪਾਠ 17 ਏਜੰਟ ਵਿਕਾਸ ਨੂੰ ਤਾਜ਼ਾ ਕੀਤਾ

### ਬਦਲਾਅ

- ਪਾਠ 17 ਲਈ Microsoft Agent Framework ਨੂੰ ਮੁੱਖ ਫਰੇਮਵਰਕ ਬਣਾਇਆ, ਅਤੇ ਪੁਰਾਣੇ
  executor ਅਤੇ ਖੋਜ-ਪ੍ਰੋਜੈਕਟ ਟਿਊਟੋਰਿਅਲਾਂ ਦੀ ਥਾਂ Foundry Models, ਪ੍ਰਬੰਧਿਤ ਏਜੰਟ
  ਜੀਵਨ-ਚੱਕਰ, ਟੂਲ ਅਨੁਮਤੀਆਂ, ਨਿਗਰਾਨੀ ਅਤੇ ਸਿੱਖਿਆ ਸਟਾਰਟ-ਅੱਪ ਵਰਕਫ਼ਲੋ ਸ਼ਾਮਲ ਕੀਤੇ।
- Entra ID, ਟਾਈਪ ਕੀਤੇ ਟੂਲਾਂ
  ਅਤੇ ਸੁਰੱਖਿਅਤ ਕੀਤੇ ਸੈਸ਼ਨਾਂ ਦੀ ਵਰਤੋਂ ਕਰਦੇ ਹੋਏ, Python 3.11+ ਦੇ ਪਿੰਨ ਕੀਤੇ ਨਮੂਨੇ ਅਤੇ ਇਸਦੇ ਬਰਾਬਰ .NET ਨਮੂਨਾ ਸ਼ਾਮਲ ਕੀਤਾ; ਸਾਂਝੀ ਸੈਟਅੱਪ ਹਦਾਇਤਾਂ ਅਤੇ ਚਿੱਤਰ alt ਟੈਕਸਟ ਅੱਪਡੇਟ ਕੀਤਾ।
- ਵਰਕਫ਼ਲੋ ਮੁੜ ਬਣਾਉਣ ਲਈ ਤਿਆਰ ਕੀਤੇ ਅਨੁਵਾਦਾਂ ਅਤੇ ਚਿੱਤਰ ਮੈਟਾਡੇਟਾ ਨੂੰ ਚਿੰਨ੍ਹਿਤ ਕੀਤਾ;
  ਅਨੁਵਾਦਿਤ ਫ਼ਾਈਲਾਂ ਵਿੱਚ ਕੋਈ ਬਦਲਾਅ ਨਹੀਂ ਕੀਤਾ ਗਿਆ।

## [2026-11-03] — ਬੰਦ ਕੀਤੇ Azure AI Inference SDK ਤੋਂ ਮਾਈਗ੍ਰੇਸ਼ਨ

### ਬਦਲਾਅ

- ਬੀਟਾ `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK ਨੂੰ
  [2026-08-26 ਨੂੰ ਬੰਦ ਕਰ ਦਿੱਤਾ ਗਿਆ](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  ਪਾਠ 04, 06, 07, 08, 11 ਅਤੇ 21 ਵਿੱਚ Microsoft Foundry Models ਦੇ ਨਮੂਨੇ (`githubmodels-*` ਅਤੇ
  `js-githubmodels`) ਹੁਣ ਸਥਿਰ `openai` SDK ਨੂੰ Foundry `/openai/v1/` ਐਂਡਪੌਇੰਟ ਨਾਲ ਵਰਤਦੇ ਹਨ:
  `client.responses.create()` ਲਈ `gpt-5-mini`, ਅਤੇ `client.chat.completions.create()` ਲਈ
  Llama `temperature` ਡੈਮੋ ਅਤੇ ਪਾਠ 21 ਦੇ Llama ਮਾਡਲ। ਪਾਠ 11 ਦਾ JS ਟੂਲ-ਕਾਲਿੰਗ ਨਮੂਨਾ ਹੁਣ ਵਰਤਦਾ ਹੈ
  Responses API `function_call` / `function_call_output` ਆਈਟਮਾਂ।
- `AZURE_INFERENCE_ENDPOINT` ਹੁਣ Foundry ਸਰੋਤ ਦਾ ਬੇਸ URL ਹੈ
  (`https://<resource-name>.services.ai.azure.com`, ਬਿਨਾਂ `/models` ਸਫ਼ਿਕਸ); ਨਮੂਨੇ ਜੋੜਦੇ ਹਨ `/openai/v1/`.
- ਹਟਾਇਆ `azure-ai-inference` ਤੋਂ `requirements.txt`, `pyproject.toml`, ਅਤੇ dev container
  ਵਾਤਾਵਰਣ, ਅਤੇ `@azure-rest/ai-inference` / `@azure/core-auth` ਰੂਟ ਅਤੇ
  `js-githubmodels` `package.json` ਫ਼ਾਈਲਾਂ ਤੋਂ। Python ਦੀ ਘੱਟੋ-ਘੱਟ `openai` ਵਧਾ ਕੇ `>=1.66.0` (Responses API).

## [2026-07-16] — ਸਮੱਗਰੀ ਪ੍ਰਮਾਣਿਕਤਾ + ਪਾਠ 09 ਦੇ ਚਿੱਤਰ ਐਸੈੱਟ

### ਬਦਲਾਅ

- **ਪਾਠ 10 (ਘੱਟ-ਕੋਡ AI ਐਪਾਂ):** ਵਿੱਚ ਦੋ ਬੰਦ ਕੀਤੇ `docs.microsoft.com/powerapps/...` Dataverse
  ਲਿੰਕਾਂ ਨੂੰ ਮੌਜੂਦਾ `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (ਪ੍ਰਮਾਣਿਤ ਸਰਗਰਮ ਲਿੰਕਾਂ ਨਾਲ ਅੱਪਡੇਟ ਕੀਤਾ।).
- **ਪਾਠ 17 (AI ਏਜੰਟਾਂ):** ਵਿੱਚ ਪੁਰਾਣੀ ਮਾਡਲ ਮਿਸਾਲ (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) ਅਤੇ Agent Framework ਨਮੂਨੇ ਵਿੱਚ ਪਲੇਸਹੋਲਡਰ ਡਿਪਲੌਇਮੈਂਟ ਨਾਮ ਨੂੰ ਆਧੁਨਿਕ ਕੀਤਾ।
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **ਰੂਟ `README.md`:** ਗੁੰਮ ਹੋਈ `?WT.mc_id=academic-105485-koreyst` ਟ੍ਰੈਕਿੰਗ ID ਨੂੰ
  *Microsoft for Startups* ਲਿੰਕ ਵਿੱਚ ਜੋੜਿਆ।
- **ਪਾਠ 09 ਦੇ ਚਿੱਤਰ ਐਸੈੱਟ** ਦੁਬਾਰਾ ਬਣਾਏ ਗਏ `gpt-image` ਮਾਡਲ ਨਾਲ: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`, ਅਤੇ
  `images/startup.png` (ਸੰਪਾਦਨ ਉਦਾਹਰਨ ਦੀ ਪਹਿਲਾਂ/ਬਾਅਦ ਵਾਲੀ ਜੋੜੀ ਅਸਲ
  `client.images.edit` ਕਾਲ ਰਾਹੀਂ ਤਿਆਰ ਕੀਤੇ ਮਾਸਕ ਨਾਲ ਬਣਾਈ ਗਈ).

### ਪ੍ਰਮਾਣਿਤ

- ਪਾਠ 01, 03, 05, 12, 14 ਅਤੇ 16 ਦੇ README ਦੀ ਜਾਂਚ ਕੀਤੀ — ਸਾਰੇ ਮੌਜੂਦਾ (ਅਤੇ Microsoft Foundry ਦੇ ਸਹੀ ਨਾਮਕਰਨ
  ਅਤੇ ਲਿੰਕਾਂ ਵਾਲੇ ਹਨ); ਕਿਸੇ ਬਦਲਾਅ ਦੀ ਲੋੜ ਨਹੀਂ ਸੀ।
- ਰਿਪੋਜ਼ਟਰੀ ਦੀਆਂ ਸਾਰੀਆਂ 41 Markdown ਫ਼ਾਈਲਾਂ ਵਿੱਚ ਪੂਰੀ Markdown ਪ੍ਰਮਾਣਿਕਤਾ ਜਾਂਚ ਚਲਾਈ (ਅਨੁਵਾਦਾਂ ਨੂੰ ਛੱਡ ਕੇ) ਲਈ
  ਪੁਰਾਣੇ ਦਸਤਾਵੇਜ਼ ਮਾਰਗਾਂ, `/en-us/` Microsoft ਦੇ ਲੋਕੇਲ, ਪੁਰਾਣੇ ਉਤਪਾਦ/ਮਾਡਲ ਨਾਮਾਂ, ਗੁੰਮ ਟ੍ਰੈਕਿੰਗ
  IDs ਅਤੇ ਟੁੱਟੇ ਸਾਪੇਖ ਲਿੰਕਾਂ/ਅਤੇ ਚਿੱਤਰਾਂ ਦੀ ਜਾਂਚ ਕੀਤੀ। ਸਿਰਫ਼ ਇੱਕ *Microsoft for Startups* ਟ੍ਰੈਕਿੰਗ-ID ਦੀ ਕਮੀ
  ਸੁਧਾਰਯੋਗ ਸੀ; ਬਾਕੀ ਸਾਰੇ ਸੰਕੇਤਾਂ ਨੂੰ ਗਲਤ ਤੌਰ 'ਤੇ ਮਿਲੇ ਨਤੀਜੇ ਵਜੋਂ ਪੁਸ਼ਟੀ ਕੀਤੀ ਗਈ (ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦ ਲਿੰਕ,
  ਟਿੱਪਣੀ ਵਜੋਂ ਬੰਦ ਕੀਤੇ ਪਲੇਸਹੋਲਡਰ ਅਤੇ ਤੀਜੀ-ਧਿਰ ਦੇ `/en/` ਸੰਰਚਨਾਤਮਕ URL).

## [2026-07-15] — ਪਾਠ 09 (ਚਿੱਤਰ ਐਪਲੀਕੇਸ਼ਨਾਂ) GPT Image Models ਲਈ ਮੁੜ ਲਿਖਿਆ

### ਬਦਲਾਅ

- **ਪਾਠ 09 "ਚਿੱਤਰ ਬਣਾਉਣ ਵਾਲੀਆਂ ਐਪਲੀਕੇਸ਼ਨਾਂ ਦਾ ਨਿਰਮਾਣ"** ਮੌਜੂਦਾ **`gpt-image`**
  ਮਾਡਲ ਪਰਿਵਾਰ (ਡਿਫ਼ਾਲਟ **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` ਆਮ ਉਪਲਬਧ ਵੀ ਹੈ)ਦੇ ਆਧਾਰ 'ਤੇ ਮੁੜ ਲਿਖਿਆ, ਅਤੇ
  ਪੁਰਾਣੀ DALL·E 2/3 ਸਮੱਗਰੀ ਦੀ ਥਾਂ ਨਵੀਂ ਸਮੱਗਰੀ ਰੱਖੀ। ਮੁੱਖ ਸੁਧਾਰ:
  - `gpt-image` ਮਾਡਲ ਚਿੱਤਰ ਨੂੰ **base64 (`b64_json`)**, ਵਜੋਂ ਵਾਪਸ ਕਰਦੇ ਹਨ, URL ਵਜੋਂ ਨਹੀਂ। ਸਾਰੇ ਨਮੂਨੇ ਅੱਪਡੇਟ ਕੀਤੇ ਤਾਂ ਜੋ
    `base64.b64decode(...)` ਡਾਊਨਲੋਡ ਕਰਨ ਦੀ ਬਜਾਏ `url` ਦੀ ਵਰਤੋਂ ਕਰਨ `requests`.
  - ਚਿੱਤਰ API ਵਰਜਨ ਨੂੰ ਵਧਾ ਕੇ `2025-04-01-preview`.
  - ਘੜੇ ਹੋਏ "temperature" ਭਾਗ ਦੀ ਥਾਂ (ਚਿੱਤਰ ਮਾਡਲਾਂ ਵਿੱਚ ਇਹ ਪੈਰਾਮੀਟਰ ਨਹੀਂ ਹੁੰਦਾ `temperature`) ਅਤੇ
    ਸਿਰਫ਼ DALL·E-2 ਵਾਲੇ ਚਿੱਤਰ **ਵੈਰੀਏਸ਼ਨ** ਸਮੱਗਰੀ ਦੀ ਥਾਂ **ਚਿੱਤਰ ਸੰਪਾਦਨ** (ਮਾਸਕ/ਇਨਪੇਂਟਿੰਗ) ਭਾਗ ਸ਼ਾਮਲ ਕੀਤਾ।
  - ਅੱਪਡੇਟ ਕੀਤੇ `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, ਦੋਵੇਂ
    ਅਸਾਈਨਮੈਂਟ ਨੋਟਬੁੱਕਾਂ (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)ਅਤੇ .NET `.dib` ਨੋਟਬੁੱਕ ਨੂੰ ਵੀ।

### ਹਟਾਇਆ

- ਪੁਰਾਣੇ `python/aoai-app-variation.py` ਅਤੇ `python/oai-app-variation.py` ਨਮੂਨੇ ਮਿਟਾਏ
  (`images.create_variation` ਕੇਵਲ DALL·E-2 ਲਈ ਹੈ ਅਤੇ ਇਸਦਾ ਸਮਰਥਨ ਨਹੀਂ ਹੈ `gpt-image`).
- ਹਟਾਏ ਗਏ temperature-ਤੁਲਨਾ ਭਾਗ ਨਾਲ ਜੁੜੇ 4 ਅਨਾਥ ਚਿੱਤਰ ਐਸੈੱਟ ਮਿਟਾਏ
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- ਬੇਲੋੜੀ `requests` ਨਿਰਭਰਤਾ ਨੂੰ ਪਾਠ ਦੇ Python ਨਮੂਨਿਆਂ ਅਤੇ requirements ਤੋਂ ਹਟਾਇਆ।

### ਪ੍ਰਮਾਣਿਤ

- ਇੱਕ `aoai-app.py` ਤੈਨਾਤ ਕੀਤੇ ਮਾਡਲ ਦੇ ਖ਼ਿਲਾਫ਼ ਸ਼ੁਰੂ ਤੋਂ ਅੰਤ ਤੱਕ ਚਲਾਇਆ ਅਤੇ ਪੁਸ਼ਟੀ ਕੀਤੀ ਕਿ base64 `gpt-image-1.5` ਡੀਕੋਡ
  ਕਰਨ ਅਤੇ/ਸੰਭਾਲਣ ਦੀ ਪ੍ਰਕਿਰਿਆ PNG ਬਣਾਉਂਦੀ ਹੈ। ਨੋਟਬੁੱਕਾਂ ਨੂੰ ਵੈਧ JSON ਵਜੋਂ ਪ੍ਰਮਾਣਿਤ ਕੀਤਾ।

## [2026-07-14] — ਡਿਫ਼ਾਲਟ ਮਾਡਲ ਅੱਪਡੇਟ + ਰੀਜ਼ਨਿੰਗ ਮਾਡਲ ਮਾਰਗਦਰਸ਼ਨ

### ਬਦਲਾਅ

- **ਡਿਫ਼ਾਲਟ ਚੈਟ ਮਾਡਲ `gpt-4o-mini` → `gpt-5-mini`** ਪਾਠਕ੍ਰਮ ਦੇ ਚਲਾਏ ਜਾ ਸਕਣ ਵਾਲੇ ਨਮੂਨਿਆਂ ਵਿੱਚ
  ਦਸਤਾਵੇਜ਼ਾਂ ਅਤੇ ਸੰਰਚਨਾ ਵਿੱਚ। ਇਹ ਮਾਡਲ ਦੇ ਜੀਵਨ-ਚੱਕਰ ਦੀ ਸਥਿਤੀ ਦੇ ਆਧਾਰ 'ਤੇ ਕੀਤਾ ਗਿਆ: Microsoft Foundry ਵਿੱਚ,
  `gpt-4o-mini` (2026-10-01 ਨੂੰ ਬੰਦ ਹੋ ਰਿਹਾ ਹੈ) ਅਤੇ ਪੂਰਾ `gpt-4.1` ਪਰਿਵਾਰ (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`, 2026-10-14 ਨੂੰ ਬੰਦ ਹੋ ਰਿਹਾ ਹੈ) ਜਦਕਿ **ਬੰਦ ਕੀਤੇ ਜਾ ਰਹੇ ਹਨ**, ਪਰ **GPT-5 ਪਰਿਵਾਰ
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) ਆਮ ਤੌਰ 'ਤੇ ਉਪਲਬਧ ਹੈ** (2027-02-06 ਨੂੰ ਬੰਦ ਹੋ ਰਿਹਾ ਹੈ). ਅੱਪਡੇਟ ਕੀਤੇ ਗਏ:
  - `.env.copy`, `00-course-setup/03-providers.md` (ਸਿਫ਼ਾਰਸ਼ੀ ਡਿਪਲੌਇਮੈਂਟ ਅਤੇ `az cognitiveservices`
    ਡਿਪਲੌਇ ਕਮਾਂਡਾਂ)ਅਤੇ ਪਾਠ 04, 06, 07 ਅਤੇ 15 ਦੇ README।
  - ਪਾਠ 06 ਦੇ Python ਨਮੂਨੇ (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) ਅਤੇ ਪਾਠ 08 ਦੀਆਂ ਸਕ੍ਰਿਪਟਾਂ।
  - TypeScript / ਪਾਠ 06, 07 ਅਤੇ 11 ਦੇ JavaScript ਨਮੂਨੇ, ਅਤੇ `.dib` ਪਾਠ 06 ਅਤੇ 07 ਦੀਆਂ .NET ਨੋਟਬੁੱਕਾਂ।
    ।
  - ਪਾਠ 04, 06, 07 ਅਤੇ 11 ਦੀਆਂ ਅਸਾਈਨਮੈਂਟ ਨੋਟਬੁੱਕਾਂ (ਕੋਡ ਸੈੱਲ)ਅਤੇ `shared/python/api_utils.py`
    docstring ਉਦਾਹਰਨਾਂ ਵੀ।
- **ਰੀਜ਼ਨਿੰਗ-ਮਾਡਲ ਪੈਰਾਮੀਟਰ ਮਾਰਗਦਰਸ਼ਨ (ਨਵਾਂ).** `gpt-5-mini` ਇੱਕ *ਰੀਜ਼ਨਿੰਗ* ਮਾਡਲ ਹੈ: ਇਹ **ਨਹੀਂ**
  ਦਾ ਸਮਰਥਨ ਕਰਦਾ `temperature`/`top_p`ਅਤੇ ਇਸ ਦੀ ਥਾਂ ਵਰਤਦਾ ਹੈ `max_completion_tokens` (ਚੈਟ ਕੰਪਲੀਸ਼ਨਜ਼) /
  `max_output_tokens` (Responses API) ਦੀ ਬਜਾਏ `max_tokens`. ਇਸ ਅਨੁਸਾਰ:
  - ਹਟਾਇਆ `temperature`/`top_p`/`max_tokens` ਉਨ੍ਹਾਂ ਨਮੂਨਿਆਂ ਤੋਂ ਜੋ ਹੁਣ ਡਿਫ਼ਾਲਟ ਤੌਰ 'ਤੇ ਵਰਤਦੇ ਹਨ `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`, ਪਾਠ 15 ਦਾ RAG README).
  - ਇੱਕ **"ਰੀਜ਼ਨਿੰਗ ਮਾਡਲਾਂ ਵਿੱਚ `temperature`"** ਨੋਟ ਪਾਠ 06 ਵਿੱਚ ਜੋੜਿਆ, ਜਿਸ ਵਿੱਚ ਸਮਝਾਇਆ ਗਿਆ ਕਿ
    ਰੀਜ਼ਨਿੰਗ ਮਾਡਲਾਂ ਨੂੰ ਦਿਸ਼ਾ ਦਿੱਤੀ ਜਾਂਦੀ ਹੈ **ਪ੍ਰੌੰਪਟ ਇੰਜੀਨੀਅਰਿੰਗ + ਰੀਜ਼ਨਿੰਗ ਕੰਟਰੋਲਾਂ ਨਾਲ** ਦੀ ਬਜਾਏ
    ਸੈਂਪਲਿੰਗ ਨੌਬਾਂ ਦੇ, ਜਦਕਿ `temperature`/`top_p` ਗੈਰ-ਰੀਜ਼ਨਿੰਗ ਮਾਡਲਾਂ ਲਈ ਵੈਧ ਰਹਿੰਦੇ ਹਨ
    (GPT-4.x, Mistral, Llama, Phi, ਓਪਨ ਮਾਡਲ).
- **`gpt-5-mini` ਫ਼ਾਈਨ-ਟਿਊਨਿੰਗ ਟਿਊਟੋਰਿਅਲ ਲਈ ਵਰਤਿਆ ਨਹੀਂ ਜਾਂਦਾ (ਪਾਠ 18).** GPT-5 ਸਿਰਫ਼ ਸਮਰਥਨ ਕਰਦਾ ਹੈ
  ਰੀਇਨਫੋਰਸਮੈਂਟ ਫ਼ਾਈਨ-ਟਿਊਨਿੰਗ (RFT); ਪਾਠ 18 ਦਾ ਸੁਪਰਵਾਈਜ਼ਡ ਫ਼ਾਈਨ-ਟਿਊਨਿੰਗ (SFT) ਵਾਕਥਰੂ ਵਰਤਦਾ ਰਹਿੰਦਾ ਹੈ
  `gpt-4.1-mini`, ਜੋ SFT ਅਤੇ/DPO ਦਾ ਸਮਰਥਨ ਕਰਦਾ ਹੈ।
- **Temperature ਡੈਮੋ ਵਿੱਚ Llama ਮਾਡਲ ਵਰਤੇ ਜਾਂਦੇ ਹਨ.** ਸਿਖਾਉਣ ਲਈ `temperature` (ਕਿਹੜੇ ਰੀਜ਼ਨਿੰਗ ਮਾਡਲ
  ਨੂੰ ਰੱਦ ਕਰਦੇ ਹਨ), ਇੱਕ `Llama-3.3-70B-Instruct` ਮਾਡਲ Foundry Models ਐਂਡਪੌਇੰਟ ਰਾਹੀਂ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ। ਇੱਕ ਨਵਾਂ
  `AZURE_INFERENCE_CHAT_MODEL` ਵੇਰੀਏਬਲ ਜੋੜਿਆ `.env.copy`; ਪਾਠ 04 ਦੀਆਂ/06 `githubmodels` ਨੋਟਬੁੱਕਾਂ ਅਤੇ
  ਨਮੂਨਾ `06` `js-githubmodels` ਇਸਨੂੰ ਪੜ੍ਹਦਾ ਹੈ (ਦਾ ਵਿਕਲਪ ਰੱਖਦੇ ਹੋਏ `Llama-3.3-70B-Instruct`) ਅਤੇ ਆਪਣੇ
  `temperature`/`top_p`/`max_tokens` ਡੈਮੋ ਜਾਰੀ ਰੱਖਦੇ ਹਨ।
- **JS / GPT-5 ਲਈ ਅੱਪਡੇਟ ਕੀਤੇ .NET ਨਮੂਨੇ.** ਹਟਾਇਆ `temperature`/`top_p`/`max_tokens` GPT-5
  ਨਮੂਨਿਆਂ ਤੋਂ (`06` `recipe-app` TypeScript, `06` `.dib` .NET — ਜਿਸ ਨਾਲ ਇਹ ਵੀ ਯਕੀਨੀ ਬਣਦਾ ਹੈ ਕਿ `MaxOutputTokenCount`
  ਰੀਜ਼ਨਿੰਗ ਆਉਟਪੁੱਟ ਅਧੂਰੀ ਨਾ ਕੱਟੀ ਜਾਵੇ)। `06` `js-githubmodels` ਨਮੂਨਾ ਹੁਣ Llama ਵਰਤਦਾ ਹੈ ਤਾਂ ਜੋ ਇਸਦਾ
  temperature ਡੈਮੋ ਕਾਇਮ ਰਹੇ। `.dib` ਨੋਟ ਵਿੱਚ ਦੱਸਿਆ ਗਿਆ ਹੈ ਕਿ `Azure.AI.Inference` + Llama ਮਾਡਲ .NET ਵਿੱਚ
  ਦਿਖਾਉਣ ਦਾ ਢੰਗ ਹੈ `Temperature` .
- ਬਰਕਰਾਰ ਰੱਖੇ `gpt-4o-mini` / `gpt-5-mini` ਜਿੱਥੇ ਉਹ ਸਹੀ ਹਨ: `tiktoken` ਟੋਕਨ-ਐਨਕੋਡਿੰਗ
  ਹਵਾਲੇ, ਮਾਡਲ-ਕੈਟਾਲੌਗ ਉਪਲਬਧਤਾ ਸੂਚੀਆਂ ਅਤੇ ਪਾਠ 02 ਦੇ ਸਪੀਚ ਮਾਡਲ (`gpt-4o-transcribe`).
- ਪਾਠ 20 ਦੇ (Mistral) ਅਤੇ 21 ਦੇ (Meta) ਨਮੂਨੇ ਵਰਤਦੇ ਰਹਿੰਦੇ ਹਨ `temperature`/`max_tokens` ਕਿਉਂਕਿ ਉਹ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦੇ ਹਨ
  Mistral/ਅਤੇ Llama ਮਾਡਲਾਂ ਨੂੰ, ਜੋ ਉਹਨਾਂ ਪੈਰਾਮੀਟਰਾਂ ਦਾ ਸਮਰਥਨ ਕਰਦੇ ਹਨ।

## [2026-07-06] — ਸਮੱਗਰੀ ਆਧੁਨਿਕੀਕਰਨ ਤਾਜ਼ਾਕਰਨ

2026 ਲਈ ਪਾਠਕ੍ਰਮ ਨੂੰ ਸਹੀ ਰੱਖਣ ਵਾਸਤੇ ਵਿਸ਼ਾਲ ਤਾਜ਼ਾਕਰਨ: ਆਧੁਨਿਕ API, ਮੌਜੂਦਾ ਉਤਪਾਦ ਨਾਮ ਅਤੇ
ਮਾਡਲ ਨਾਮ, ਅੱਪਡੇਟ ਕੀਤੀਆਂ ਪ੍ਰਦਾਤਾ ਹਦਾਇਤਾਂ ਅਤੇ ਡਿਵੈਲਪਰ ਅਨੁਭਵ ਲਈ ਨਵੇਂ ਟੂਲ।

### ਸ਼ਾਮਲ ਕੀਤਾ

- **Microsoft Agent Framework** ਪਾਠ `17-ai-agents` ਵਿੱਚ ਇੱਕ ਭਾਗ, ਜਿਸ ਵਿੱਚ ਸਿੰਗਲ ਚੈਟ ਏਜੰਟ,
  ਟੂਲ,/ਫੰਕਸ਼ਨ ਕਾਲਿੰਗ, Azure OpenAI (ਅਤੇ Microsoft Foundry) ਸੰਰਚਨਾ ਅਤੇ ਬਹੁ-ਏਜੰਟ
  ਵਰਕਫ਼ਲੋ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ ਸ਼ਾਮਲ ਹਨ (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** ਇੱਕ ਆਫ਼ਲਾਈਨ / ਡਿਵਾਈਸ ਉੱਤੇ ਚੱਲਣ ਵਾਲੇ ਪ੍ਰਦਾਤਾ ਵਜੋਂ (Ollama ਦੇ ਨਾਲ) ਪਾਠ
  `00-course-setup/03-providers.md` ਅਤੇ ਪਾਠ `19-slm`.
- **ਨਿਰੰਤਰ ਏਕੀਕਰਨ ਵਰਕਫ਼ਲੋ**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (ਸੰਭਾਲੇ ਜਾ ਰਹੇ `shared/`
    ਮੋਡੀਊਲ ਲਈ ਲਾਜ਼ਮੀ, ਪਾਠਕ੍ਰਮ ਦੇ ਬਾਕੀ ਹਿੱਸਿਆਂ ਲਈ ਸਲਾਹਕਾਰੀ), ਸਲਾਹਕਾਰੀ ESLint ਜਾਂਚ ਅਤੇ pytest ਜੌਬ।
  - `.github/workflows/security.yml` — CodeQL ਵਿਸ਼ਲੇਸ਼ਣ (Python + JavaScript/ਅਤੇ) TypeScript
    ਪੁੱਲ ਰਿਕਵੈਸਟਾਂ 'ਤੇ ਨਿਰਭਰਤਾ ਸਮੀਖਿਆ।
- **ਟੈਸਟ ਸੂਟ** ਹੇਠ `tests/` — ਸਾਂਝੇ ਯੂਟਿਲਿਟੀ ਮੋਡੀਊਲ ਨੂੰ ਕਵਰ ਕਰਨ ਵਾਲੇ 41 pytest ਟੈਸਟ।
- **Azure OpenAI → Responses API ਮਾਈਗ੍ਰੇਸ਼ਨ ਸਕਿੱਲ** ਹੇਠ
  `.github/skills/azure-openai-to-responses/` API ਮਾਈਗ੍ਰੇਸ਼ਨ ਲਈ ਮਾਰਗਦਰਸ਼ਨ ਵਾਸਤੇ ਵਰਤੀ ਗਈ।

### ਬਦਲਾਅ

- **Chat Completions API → Responses API** ਸਾਰੇ Python ਅਤੇ TypeScript ਚੈਟ ਨਮੂਨਿਆਂ ਵਿੱਚ
  (`client.responses.create(...)` → `response.output_text`), ਪਾਠ 04, 06, 07, 11 ਸਮੇਤ,
  15 ਅਤੇ 18, ਅਤੇ ਉਨ੍ਹਾਂ ਦੇ README।
- **GitHub Models → Microsoft Foundry Models** ਗੱਥਾ, ਲਿੰਕਾਂ ਅਤੇ ਨਮੂਨਿਆਂ ਵਿੱਚ। GitHub Models
  ਜੁਲਾਈ 2026 ਦੇ ਅੰਤ ਵਿੱਚ ਬੰਦ ਹੋ ਰਿਹਾ ਹੈ; ਨਮੂਨੇ ਹੁਣ Microsoft Foundry ਮਾਡਲ ਕੈਟਾਲਾਗ ਵੱਲ ਇਸ਼ਾਰਾ ਕਰਦੇ ਹਨ ਅਤੇ ਵਰਤਦੇ ਹਨ
  ਇਹ `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ।
- **`.env.copy`, `AGENTS.md`, ਅਤੇ ਪ੍ਰਦਾਤਾ ਦੇ ਦਸਤਾਵੇਜ਼** ਇਹ ਦਰਸਾਉਣ ਲਈ ਅੱਪਡੇਟ ਕੀਤੇ ਗਏ ਹਨ ਕਿ Azure OpenAI ਹੁਣ Microsoft Foundry ਦਾ ਹਿੱਸਾ ਹੈ
  ਅਤੇ ਡਿਫ਼ਾਲਟ API ਵਰਜਨ ਵਧਾ ਕੇ `2024-10-21`.
- **TypeScript ਨਮੂਨੇ** (ਪਾਠ 06, 07, 08, 11) ਨਾਪਸੰਦ ਕੀਤੇ ਗਏ `@azure/openai`
  ਬੀਟਾ SDK ਤੋਂ `openai` ਪੈਕੇਜ (ਚੈਟ ਐਪਸ Responses API ਵਰਤਦੀਆਂ ਹਨ; ਖੋਜ ਐਪ ਵਰਤਦੀ ਹੈ
  ਐਂਬੈਡਿੰਗਜ਼ ਕਲਾਇੰਟ).
- **..NET ਨੋਟਬੁੱਕਾਂ** (`dotnet/*.dib`) ਮਿਆਰੀਕ੍ਰਿਤ ਕੀਤੀਆਂ ਗਈਆਂ `Azure.AI.OpenAI` **2.1.0**: ਪਾਠ 06 ਅਤੇ 07
  ਵਰਤਦੇ ਹਨ `ChatClient` API, ਪਾਠ 08 ਵਰਤਦਾ ਹੈ `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), ਅਤੇ
  ਪਾਠ 09 ਵਰਤਦਾ ਹੈ `ImageClient` (`GenerateImage`) ਨਾਲ `gpt-image-1`, ਪੁਰਾਣੇ ਨੂੰ ਬਦਲਦਿਆਂ
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` ਤੋਂ `1.0.0-beta.9`.
- **ਉਤਪਾਦਾਂ ਦੇ ਨਾਵਾਂ ਦਾ ਆਧੁਨਿਕੀਕਰਨ**: "Azure AI Studio" / "Azure AI Foundry" → **Microsoft Foundry**
  (ਪਾਠ 14, 16, 17) ਅਤੇ "Bing" → **Microsoft Copilot** (ਪਾਠ 12), ਜਿੱਥੇ ਉਹਨਾਂ ਦਾ ਹਵਾਲਾ
  ਮੌਜੂਦਾ ਉਤਪਾਦਾਂ ਲਈ ਸੀ।
- **DevContainer** (`.devcontainer/`) ਹੁਣ Pylance, Black, Ruff, ESLint, Prettier ਅਤੇ Copilot ਪ੍ਰਦਾਨ ਕਰਦਾ ਹੈ
  ਐਕਸਟੈਂਸ਼ਨਾਂ ਨੂੰ, ਸੇਵ ਕਰਨ ਵੇਲੇ ਫਾਰਮੈਟ ਕਰਨ ਦੀ ਸਹੂਲਤ ਚਾਲੂ ਕਰਦਾ ਹੈ ਅਤੇ ਇੰਸਟਾਲ ਕਰਦਾ ਹੈ `ruff`, `black`, `mypy`, ਅਤੇ `pytest` ਤਾਂ ਜੋ CI
  ਜਾਂਚਾਂ ਨੂੰ ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਦੁਹਰਾਇਆ ਜਾ ਸਕੇ।
- **ਚਿੱਤਰ ਬਣਾਉਣਾ** (ਪਾਠ 09) ਸਿਫ਼ਾਰਸ਼ ਕਰਦਾ ਹੈ `gpt-image-1` Azure ਲਈ (Azure ਕੈਟਾਲਾਗ ਵਿੱਚੋਂ ਹਟਾ ਦਿੱਤਾ ਗਿਆ
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** ਮੁਕੰਮਲ ਹੋਏ ਕੰਮ ਨੂੰ ਦਰਸਾਉਣ ਲਈ ਅੱਪਡੇਟ ਕੀਤਾ ਗਿਆ (API ਮਾਈਗ੍ਰੇਸ਼ਨ, CI,
  DevContainer, ਟੈਸਟ) ਅਤੇ ਮੌਜੂਦਾ ਤੱਥ (ਅਨੁਵਾਦ ਆਪਣੇ ਆਪ ਤਿਆਰ ਕੀਤੇ ਜਾਂਦੇ ਹਨ
  Azure Co-op Translator ਵੱਲੋਂ; Assistants API ਦੀ ਥਾਂ Responses API ਨੇ ਲੈ ਲਈ ਹੈ).

### ਠੀਕ ਕੀਤਾ ਗਿਆ

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` ਹੁਣ ਵ੍ਹਾਈਟਸਪੇਸ-ਮਾਤਰ ਇਨਪੁੱਟ ਲਈ ਖਾਲੀ ਸਤਰ ਵਾਪਸ ਕਰਦਾ ਹੈ
  ਇਸ ਦੀ ਬਜਾਏ ਕਿ "ਬਹੁਤ ਛੋਟਾ" ਗਲਤੀ ਦਿਖਾਏ (ਦੇ ਅਨੁਕੂਲ
  `None` ਮਾਮਲੇ). ਨਵੇਂ ਟੈਸਟ ਸੂਟ ਵਿੱਚ ਇਸਦੀ ਜਾਂਚ ਕੀਤੀ ਗਈ ਹੈ ਅਤੇ ਇਸਨੂੰ ਸ਼ਾਮਲ ਕੀਤਾ ਗਿਆ ਹੈ।
- **ਪਾਠ 09 ਦੇ ਚਿੱਤਰ ਨਮੂਨੇ** — ਅਸਲ ਬੱਗ ਠੀਕ ਕੀਤੇ ਗਏ: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  ਅਤੇ ਇੱਕ ਵੇਰੀਏਬਲ ਜੋ ਓਹਲੇ ਕਰ ਰਿਹਾ ਸੀ `openai` ਮੋਡੀਊਲ ਨੂੰ।
- **ਪਾਠ 15 ਦੀ RAG ਨੋਟਬੁੱਕ** — ਕਲਾਇੰਟ ਸੈੱਟਅੱਪ ਠੀਕ ਕੀਤਾ, ਹਟਾਏ ਗਏ ਨੂੰ ਬਦਲਿਆ `DataFrame.append`
  ਨਾਲ `pd.concat`, ਅਤੇ ਪੁਰਾਣੇ SDK ਦੀ ਵਰਤੋਂ ਨੂੰ ਆਧੁਨਿਕ ਬਣਾਇਆ।
- ਨਾਪਸੰਦ ਕੀਤੇ ਗਏ / ਰਿਟਾਇਰ ਕੀਤੇ ਮਾਡਲ ਨਾਂ (`gpt-3.5-turbo`, `gpt-35-turbo`) ਦੀ ਥਾਂ ਵਰਤੇ ਗਏ `gpt-4o-mini`
  ਸਰਗਰਮ ਨਮੂਨਿਆਂ ਵਿੱਚ; ਪਾਠ 18 ਦੇ ਇਤਿਹਾਸਕ ਫਾਈਨ-ਟਿਊਨਿੰਗ ਆਉਟਪੁੱਟ ਸੰਭਾਲੇ ਅਤੇ ਟਿੱਪਣੀ ਸਮੇਤ ਰੱਖੇ ਗਏ
  ਮੁੜ ਲਿਖਣ ਦੀ ਬਜਾਏ।

### ਨਾਪਸੰਦ ਕੀਤੇ ਗਏ / ਨੋਟਸ

- **Microsoft Foundry Models ਦੇ ਨਮੂਨੇ** ਜੋ ਵਰਤਦੇ ਹਨ `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — `githubmodels-*` ਅਤੇ `js-githubmodels` ਨਮੂਨੇ ਅਤੇ ਪਾਠ 19, 20,
  ਅਤੇ 21 — Model Inference API 'ਤੇ ਹੀ ਰਹਿੰਦੇ ਹਨ, ਜੋ **ਨਹੀਂ** Responses API ਦਾ ਸਮਰਥਨ ਕਰਦਾ। ਇਨ੍ਹਾਂ ਨੂੰ
  ਜਾਣ-ਬੁੱਝ ਕੇ ਉਸ SDK 'ਤੇ ਹੀ ਰੱਖਿਆ ਗਿਆ ਹੈ।
- `AzureOpenAI()` ਜਿੱਥੇ ਹਾਲੇ ਵੀ ਢੁੱਕਵਾਂ ਹੈ, ਉੱਥੇ ਇਸਨੂੰ ਜਾਣ-ਬੁੱਝ ਕੇ ਬਰਕਰਾਰ ਰੱਖਿਆ ਗਿਆ ਹੈ (ਐਂਬੈਡਿੰਗਜ਼ ਅਤੇ ਚਿੱਤਰ ਬਣਾਉਣ ਲਈ),
  ਕਿਉਂਕਿ ਇਹ ਵਰਕਫ਼ਲੋ Responses API ਮਾਈਗ੍ਰੇਸ਼ਨ ਦਾ ਹਿੱਸਾ ਨਹੀਂ ਹਨ।
- `text-embedding-ada-002` ਹਵਾਲੇ ਉੱਥੇ ਰੱਖੇ ਗਏ ਹਨ ਜਿੱਥੇ ਪਹਿਲਾਂ ਤੋਂ ਗਣਨਾ ਕੀਤਾ ਐਂਬੈਡਿੰਗ ਇੰਡੈਕਸ ਉਨ੍ਹਾਂ 'ਤੇ ਨਿਰਭਰ ਕਰਦਾ ਹੈ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->