# ਤਬਦੀਲੀਆਂ ਦਾ ਰਿਕਾਰਡ

ਸ਼ੁਰੂਆਤ ਕਰਨ ਵਾਲਿਆਂ ਲਈ ਜਨਰੇਟਿਵ AI ਪਾਠਕ੍ਰਮ ਵਿੱਚ ਸਾਰੀਆਂ ਮਹੱਤਵਪੂਰਨ ਤਬਦੀਲੀਆਂ ਇਸ ਫਾਈਲ ਵਿੱਚ ਦਰਜ ਹਨ।

ਇਹ ਫਾਰਮੈਟ [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)ਉੱਤੇ ਆਧਾਰਿਤ ਹੈ। ਕਿਉਂਕਿ ਇਹ ਵਰਜਨ ਵਾਲੇ ਸਾਫਟਵੇਅਰ ਪੈਕੇਜ ਦੀ ਥਾਂ ਇੱਕ
ਸਿੱਖਣ ਦਾ ਪਾਠਕ੍ਰਮ ਹੈ, ਇਸ ਲਈ ਐਂਟਰੀਆਂ ਨੂੰ ਤਾਰੀਖ ਮੁਤਾਬਕ ਸਮੂਹਬੱਧ ਕੀਤਾ ਗਿਆ ਹੈ।

## [2026-12-04] — ਪਾਠ 17 ਦੇ ਏਜੰਟ ਵਿਕਾਸ ਨੂੰ ਅੱਪਡੇਟ ਕੀਤਾ

### ਤਬਦੀਲੀਆਂ

- Microsoft Agent Framework ਨੂੰ ਪਾਠ 17 ਦਾ ਮੁੱਖ ਫਰੇਮਵਰਕ ਬਣਾਇਆ ਅਤੇ ਪੁਰਾਣੇ
  ਐਗਜ਼ੀਕਿਊਟਰ ਅਤੇ ਖੋਜ-ਪ੍ਰੋਜੈਕਟ ਟਿਊਟੋਰਿਅਲਾਂ ਦੀ ਥਾਂ Foundry Models, ਪ੍ਰਬੰਧਿਤ ਏਜੰਟ
  ਜੀਵਨ-ਚੱਕਰ, ਟੂਲ ਅਨੁਮਤੀਆਂ, ਆਬਜ਼ਰਵੇਬਿਲਿਟੀ ਅਤੇ ਸਿੱਖਿਆ ਸਟਾਰਟਅੱਪ ਵਰਕਫਲੋ ਜੋੜਿਆ।
- Entra ID, ਟਾਈਪ ਕੀਤੇ ਟੂਲਾਂ ਅਤੇ ਸੁਰੱਖਿਅਤ ਰੱਖੇ ਸੈਸ਼ਨਾਂ ਦੀ ਵਰਤੋਂ ਵਾਲੇ ਨਿਸ਼ਚਿਤ ਵਰਜਨ ਦੇ Python 3.11+ ਨਮੂਨੇ ਅਤੇ ਇੱਕ ਬਰਾਬਰ ਦਾ .NET ਨਮੂਨਾ
  ਜੋੜਿਆ; ਸਾਂਝੇ ਸੈੱਟਅੱਪ ਲਈ ਮਾਰਗਦਰਸ਼ਨ ਅਤੇ ਚਿੱਤਰਾਂ ਦਾ ਵਿਕਲਪੀ ਟੈਕਸਟ ਅੱਪਡੇਟ ਕੀਤਾ।
- ਵਰਕਫਲੋ ਰਾਹੀਂ ਮੁੜ ਤਿਆਰ ਕਰਨ ਲਈ ਜਨਰੇਟ ਕੀਤੇ ਅਨੁਵਾਦਾਂ ਅਤੇ ਚਿੱਤਰ ਮੈਟਾਡਾਟਾ ਨੂੰ ਚਿੰਨ੍ਹਿਤ ਕੀਤਾ;
  ਅਨੁਵਾਦਿਤ ਫਾਈਲਾਂ ਬਿਨਾਂ ਤਬਦੀਲੀ ਦੇ ਰਹਿੰਦੀਆਂ ਹਨ।

## [2026-11-03] — ਸੇਵਾਮੁਕਤ Azure AI Inference SDK ਤੋਂ ਮਾਈਗ੍ਰੇਸ਼ਨ

### ਤਬਦੀਲੀਆਂ

- ਬੀਟਾ `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK ਨੂੰ
  [2026-08-26 ਨੂੰ ਸੇਵਾਮੁਕਤ ਕੀਤਾ ਗਿਆ ਸੀ](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  ਪਾਠ 04, 06, 07, 08, 11 ਅਤੇ 21 ਵਿੱਚ Microsoft Foundry Models ਦੇ ਨਮੂਨੇ (`githubmodels-*` ਅਤੇ
  `js-githubmodels`) ਹੁਣ Foundry ਦੇ `openai` ਐਂਡਪੌਇੰਟ ਨਾਲ ਸਥਿਰ `/openai/v1/` SDK ਵਰਤਦੇ ਹਨ:
  `client.responses.create()` ਲਈ `gpt-5-mini`, ਅਤੇ `client.chat.completions.create()` ਲਈ
  Llama `temperature` ਡੈਮੋ ਅਤੇ ਪਾਠ 21 ਦੇ Llama ਮਾਡਲਾਂ ਵਾਸਤੇ। ਪਾਠ 11 ਦਾ JS ਟੂਲ-ਕਾਲਿੰਗ ਨਮੂਨਾ ਹੁਣ
  Responses API `function_call` / `function_call_output` ਆਈਟਮਾਂ ਵਰਤਦਾ ਹੈ।
- `AZURE_INFERENCE_ENDPOINT` ਹੁਣ Foundry ਸਰੋਤ ਦਾ ਬੇਸ URL ਹੈ
  (`https://<resource-name>.services.ai.azure.com`, ਕੋਈ `/models` ਸਫਿਕਸ ਨਹੀਂ); ਨਮੂਨੇ ਇਸ ਨਾਲ ਜੋੜਦੇ ਹਨ `/openai/v1/`.
- ਹਟਾਇਆ `azure-ai-inference` ਵਿੱਚੋਂ `requirements.txt`, `pyproject.toml`, ਅਤੇ dev ਕੰਟੇਨਰ
  ਵਾਤਾਵਰਣ ਵਿੱਚੋਂ, ਅਤੇ `@azure-rest/ai-inference` / `@azure/core-auth` ਰੂਟ ਅਤੇ
  `js-githubmodels` `package.json` ਫਾਈਲਾਂ ਵਿੱਚੋਂ। Python ਦੀ ਘੱਟੋ-ਘੱਟ `openai` ਲੋੜ ਨੂੰ `>=1.66.0` (Responses API).

## [2026-07-16] — ਸਮੱਗਰੀ ਦੀ ਪੁਸ਼ਟੀ + ਪਾਠ 09 ਦੇ ਚਿੱਤਰ ਅਸੈੱਟ

### ਤਬਦੀਲੀਆਂ

- **ਪਾਠ 10 (ਲੋ-ਕੋਡ AI ਐਪਾਂ):** ਦੋ ਸੇਵਾਮੁਕਤ `docs.microsoft.com/powerapps/...` Dataverse
  ਲਿੰਕਾਂ ਨੂੰ ਮੌਜੂਦਾ ਲਿੰਕਾਂ ਨਾਲ ਅੱਪਡੇਟ ਕੀਤਾ `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (ਚੱਲਦੇ ਹੋਣ ਦੀ ਪੁਸ਼ਟੀ ਕੀਤੀ).
- **ਪਾਠ 17 (AI ਏਜੰਟ):** ਇੱਕ ਪੁਰਾਣੇ ਮਾਡਲ ਦੀ ਉਦਾਹਰਨ (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) ਅਤੇ Agent Framework ਨਮੂਨੇ ਵਿੱਚ ਇੱਕ ਪਲੇਸਹੋਲਡਰ ਡਿਪਲੌਇਮੈਂਟ ਨਾਮ ਨੂੰ ਆਧੁਨਿਕ ਬਣਾਇਆ
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **ਰੂਟ `README.md`:** ਵਿੱਚ ਗੁੰਮ `?WT.mc_id=academic-105485-koreyst` ਟਰੈਕਿੰਗ ID ਨੂੰ
  *Microsoft for Startups* ਲਿੰਕ ਵਿੱਚ ਜੋੜਿਆ।
- **ਪਾਠ 09 ਦੇ ਚਿੱਤਰ ਅਸੈੱਟ** ਮਾਡਲ ਨਾਲ ਮੁੜ ਤਿਆਰ ਕੀਤੇ: `gpt-image` ਮਾਡਲ: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`, ਅਤੇ
  `images/startup.png` (ਸੰਪਾਦਨ ਉਦਾਹਰਨ ਦਾ ਪਹਿਲਾਂ/ਬਾਅਦ ਵਾਲਾ ਜੋੜਾ ਜਨਰੇਟ ਕੀਤੇ ਮਾਸਕ ਨਾਲ ਅਸਲ
  `client.images.edit` ਕਾਲ ਰਾਹੀਂ ਬਣਾਇਆ ਗਿਆ ਸੀ).

### ਪੁਸ਼ਟੀ ਕੀਤੀ

- ਪਾਠ 01, 03, 05, 12, 14 ਅਤੇ 16 ਦੀਆਂ README ਫਾਈਲਾਂ ਦੀ ਜਾਂਚ ਕੀਤੀ — ਸਾਰੀਆਂ ਮੌਜੂਦਾ ਹਨ (ਸਹੀ Microsoft Foundry
  ਨਾਮਕਰਨ ਅਤੇ ਲਿੰਕ); ਕੋਈ ਤਬਦੀਲੀ ਲੋੜੀਂਦੀ ਨਹੀਂ ਸੀ।
- ਰਿਪੋਜ਼ਟਰੀ ਦੀਆਂ ਸਾਰੀਆਂ 41 Markdown ਫਾਈਲਾਂ ਦੀ ਪੂਰੀ ਪੁਸ਼ਟੀ ਕੀਤੀ (ਅਨੁਵਾਦਾਂ ਨੂੰ ਛੱਡ ਕੇ) ਲਈ
  ਬਰਤਰਫ਼ ਕੀਤੇ ਦਸਤਾਵੇਜ਼ ਪਾਥ, `/en-us/` Microsoft ਲੋਕੇਲ, ਪੁਰਾਣੇ ਉਤਪਾਦ/ਮਾਡਲ ਨਾਮ, ਗੁੰਮ ਟਰੈਕਿੰਗ
  ID ਅਤੇ ਟੁੱਟੇ ਰਿਲੇਟਿਵ ਲਿੰਕ/ਚਿੱਤਰ। ਸਿਰਫ਼ ਇੱਕ *Microsoft for Startups* ਟਰੈਕਿੰਗ-ID ਦੀ ਘਾਟ ਉੱਤੇ
  ਕਾਰਵਾਈ ਦੀ ਲੋੜ ਸੀ; ਬਾਕੀ ਸਾਰੇ ਚਿੰਨ੍ਹਿਤ ਮਾਮਲੇ ਗਲਤ ਪਾਜ਼ਿਟਿਵ ਸਾਬਤ ਹੋਏ (ਆਪਣੇ ਆਪ ਜਨਰੇਟ ਹੋਏ ਅਨੁਵਾਦ ਲਿੰਕ,
  ਟਿੱਪਣੀਆਂ ਵਿੱਚ ਅਕਿਰਿਆਸ਼ੀਲ ਕੀਤੇ ਪਲੇਸਹੋਲਡਰ ਅਤੇ ਤੀਜੀ ਧਿਰ ਦੇ `/en/` ਢਾਂਚਾਗਤ URL).

## [2026-07-15] — ਪਾਠ 09 (ਚਿੱਤਰ ਐਪਲੀਕੇਸ਼ਨ) ਨੂੰ GPT Image ਮਾਡਲਾਂ ਲਈ ਮੁੜ ਲਿਖਿਆ

### ਤਬਦੀਲੀਆਂ

- **ਪਾਠ 09 "ਚਿੱਤਰ ਜਨਰੇਸ਼ਨ ਐਪਲੀਕੇਸ਼ਨ ਬਣਾਉਣਾ"** ਨੂੰ ਮੌਜੂਦਾ **`gpt-image`**
  ਮਾਡਲ ਪਰਿਵਾਰ ਦੇ ਆਧਾਰ ਉੱਤੇ ਮੁੜ ਲਿਖਿਆ (ਡਿਫਾਲਟ **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` ਵੀ ਆਮ ਤੌਰ ਉੱਤੇ ਉਪਲਬਧ ਹਨ), ਪੁਰਾਣੀ
  DALL·E 2/3 ਸਮੱਗਰੀ ਨੂੰ ਬਦਲਿਆ। ਮੁੱਖ ਸੁਧਾਰ:
  - `gpt-image` ਮਾਡਲ ਚਿੱਤਰ ਨੂੰ **base64 (`b64_json`)**, ਵਜੋਂ ਵਾਪਸ ਕਰਦੇ ਹਨ, URL ਵਜੋਂ ਨਹੀਂ। ਸਾਰੇ ਨਮੂਨਿਆਂ ਨੂੰ
    `base64.b64decode(...)` ਵਰਤਣ ਲਈ ਅੱਪਡੇਟ ਕੀਤਾ, ਨਾ ਕਿ `url` ਨਾਲ `requests`.
  - ਡਾਊਨਲੋਡ ਕਰਨ ਲਈ। ਚਿੱਤਰ API ਦਾ ਵਰਜਨ ਵਧਾ ਕੇ ਕੀਤਾ `2025-04-01-preview`.
  - ਮਨਘੜਤ "temperature" ਭਾਗ (ਚਿੱਤਰ ਮਾਡਲ ਇਹ ਪੈਰਾਮੀਟਰ ਨਹੀਂ ਲੈਂਦੇ: `temperature`) ਅਤੇ
    ਸਿਰਫ਼ DALL·E-2 ਲਈ ਚਿੱਤਰ **ਵੈਰੀਏਸ਼ਨਾਂ** ਦੀ ਸਮੱਗਰੀ ਨੂੰ **ਚਿੱਤਰ ਸੰਪਾਦਨ** (ਮਾਸਕ/ਇਨਪੇਂਟਿੰਗ) ਭਾਗ ਨਾਲ ਬਦਲਿਆ।
  - ਅੱਪਡੇਟ ਕੀਤੇ `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, ਦੋਵੇਂ
    ਅਸਾਈਨਮੈਂਟ ਨੋਟਬੁੱਕਾਂ (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`), ਅਤੇ .NET `.dib` ਨੋਟਬੁੱਕ।

### ਹਟਾਇਆ

- ਪੁਰਾਣੇ `python/aoai-app-variation.py` ਅਤੇ `python/oai-app-variation.py` ਨਮੂਨੇ ਮਿਟਾਏ
  (`images.create_variation` ਸਿਰਫ਼ DALL·E-2 ਲਈ ਹੈ ਅਤੇ ਇਸ ਵੱਲੋਂ ਸਮਰਥਿਤ ਨਹੀਂ: `gpt-image`).
- ਹਟਾਏ ਗਏ temperature-ਤੁਲਨਾ ਭਾਗ ਨਾਲ ਜੁੜੇ 4 ਅਣਵਰਤੇ ਚਿੱਤਰ ਅਸੈੱਟ ਮਿਟਾਏ
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- ਬੇਲੋੜੀ `requests` ਨਿਰਭਰਤਾ ਨੂੰ ਪਾਠ ਦੇ Python ਨਮੂਨਿਆਂ ਅਤੇ ਲੋੜਾਂ ਵਿੱਚੋਂ ਹਟਾਇਆ।

### ਪੁਸ਼ਟੀ ਕੀਤੀ

- ਚਲਾਇਆ `aoai-app.py` ਨੂੰ ਡਿਪਲੌਇ ਕੀਤੇ `gpt-image-1.5` ਮਾਡਲ ਨਾਲ ਸ਼ੁਰੂ ਤੋਂ ਅੰਤ ਤੱਕ ਅਤੇ ਪੁਸ਼ਟੀ ਕੀਤੀ ਕਿ base64
  ਡੀਕੋਡ/ਸੇਵ ਪ੍ਰਕਿਰਿਆ PNG ਬਣਾਉਂਦੀ ਹੈ। ਨੋਟਬੁੱਕਾਂ ਦੇ ਵੈਧ JSON ਹੋਣ ਦੀ ਪੁਸ਼ਟੀ ਕੀਤੀ।

## [2026-07-14] — ਡਿਫਾਲਟ ਮਾਡਲ ਅੱਪਡੇਟ + ਰੀਜ਼ਨਿੰਗ ਮਾਡਲ ਬਾਰੇ ਮਾਰਗਦਰਸ਼ਨ

### ਤਬਦੀਲੀਆਂ

- **ਡਿਫਾਲਟ ਚੈਟ ਮਾਡਲ `gpt-4o-mini` → `gpt-5-mini`** ਪਾਠਕ੍ਰਮ ਦੇ ਚਲਾਉਣਯੋਗ ਨਮੂਨਿਆਂ,
  ਦਸਤਾਵੇਜ਼ਾਂ ਅਤੇ ਸੰਰਚਨਾ ਵਿੱਚ। ਇਹ ਤਬਦੀਲੀ ਮਾਡਲਾਂ ਦੀ ਜੀਵਨ-ਚੱਕਰ ਸਥਿਤੀ ਕਾਰਨ ਕੀਤੀ ਗਈ: Microsoft Foundry ਉੱਤੇ,
  `gpt-4o-mini` (2026-10-01 ਨੂੰ ਸੇਵਾਮੁਕਤ ਹੁੰਦਾ ਹੈ) ਅਤੇ ਪੂਰਾ `gpt-4.1` ਪਰਿਵਾਰ (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`, 2026-10-14 ਨੂੰ ਸੇਵਾਮੁਕਤ ਹੁੰਦਾ ਹੈ) ਦੀ ਸਥਿਤੀ ਹੈ **ਬਰਤਰਫ਼ ਕੀਤਾ ਜਾ ਰਿਹਾ ਹੈ**, ਜਦਕਿ **GPT-5 ਪਰਿਵਾਰ
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) ਆਮ ਤੌਰ ਉੱਤੇ ਉਪਲਬਧ ਹੈ** (2027-02-06 ਨੂੰ ਸੇਵਾਮੁਕਤ ਹੁੰਦਾ ਹੈ)। ਅੱਪਡੇਟ ਕੀਤੇ:
  - `.env.copy`, `00-course-setup/03-providers.md` (ਸਿਫਾਰਸ਼ੀ ਡਿਪਲੌਇਮੈਂਟ ਅਤੇ `az cognitiveservices`
    ਡਿਪਲੌਇ ਕਮਾਂਡਾਂ), ਅਤੇ ਪਾਠ 04, 06, 07 ਅਤੇ 15 ਦੀਆਂ README ਫਾਈਲਾਂ।
  - ਪਾਠ 06 ਦੇ Python ਨਮੂਨੇ (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) ਅਤੇ ਪਾਠ 08 ਦੀਆਂ ਸਕ੍ਰਿਪਟਾਂ।
  - TypeScript / JavaScript ਨਮੂਨੇ ਪਾਠ 06, 07 ਅਤੇ 11 ਵਿੱਚ, ਅਤੇ `.dib` .NET ਨੋਟਬੁੱਕਾਂ
    ਪਾਠ 06 ਅਤੇ 07 ਲਈ।
  - ਪਾਠ 04, 06, 07 ਅਤੇ 11 ਦੀਆਂ ਅਸਾਈਨਮੈਂਟ ਨੋਟਬੁੱਕਾਂ (ਕੋਡ ਸੈੱਲ), ਨਾਲ ਹੀ `shared/python/api_utils.py`
    ਡੌਕਸਟ੍ਰਿੰਗ ਉਦਾਹਰਨਾਂ।
- **ਰੀਜ਼ਨਿੰਗ ਮਾਡਲ ਪੈਰਾਮੀਟਰਾਂ ਬਾਰੇ ਮਾਰਗਦਰਸ਼ਨ (ਨਵਾਂ).** `gpt-5-mini` ਇੱਕ *ਰੀਜ਼ਨਿੰਗ* ਮਾਡਲ ਹੈ: ਇਹ **ਨਹੀਂ**
  ਸਮਰਥਦਾ `temperature`/`top_p`, ਅਤੇ ਵਰਤਦਾ ਹੈ `max_completion_tokens` (ਚੈਟ ਕੰਪਲੀਸ਼ਨਜ਼) /
  `max_output_tokens` (Responses API) ਦੀ ਥਾਂ `max_tokens`। ਇਸ ਅਨੁਸਾਰ:
  - ਹਟਾਇਆ `temperature`/`top_p`/`max_tokens` ਉਨ੍ਹਾਂ ਨਮੂਨਿਆਂ ਵਿੱਚੋਂ ਜੋ ਹੁਣ ਡਿਫਾਲਟ ਤੌਰ ਉੱਤੇ ਵਰਤਦੇ ਹਨ `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`, ਪਾਠ 15 ਦੀ RAG README).
  - ਇੱਕ ਨੋਟ ਜੋੜਿਆ **"ਰੀਜ਼ਨਿੰਗ ਮਾਡਲ ਨਹੀਂ ਵਰਤਦੇ `temperature`"** ਪਾਠ 06 ਵਿੱਚ, ਜਿਸ ਵਿੱਚ ਸਮਝਾਇਆ ਗਿਆ ਹੈ ਕਿ
    ਰੀਜ਼ਨਿੰਗ ਮਾਡਲਾਂ ਨੂੰ **ਪ੍ਰੌਮਪਟ ਇੰਜੀਨੀਅਰਿੰਗ + ਰੀਜ਼ਨਿੰਗ ਕੰਟਰੋਲਾਂ** ਨਾਲ ਦਿਸ਼ਾ ਦਿੱਤੀ ਜਾਂਦੀ ਹੈ, ਨਾ ਕਿ
    ਸੈਂਪਲਿੰਗ ਸੈਟਿੰਗਾਂ ਨਾਲ, ਜਦਕਿ `temperature`/`top_p` ਗੈਰ-ਰੀਜ਼ਨਿੰਗ ਮਾਡਲਾਂ ਉੱਤੇ ਅਜੇ ਵੀ ਵੈਧ ਹਨ
    (GPT-4.x, Mistral, Llama, Phi, ਓਪਨ ਮਾਡਲ).
- **`gpt-5-mini` ਫਾਈਨ-ਟਿਊਨਿੰਗ ਟਿਊਟੋਰਿਅਲ ਲਈ ਨਹੀਂ ਵਰਤਿਆ ਜਾਂਦਾ (ਪਾਠ 18).** GPT-5 ਸਿਰਫ਼
  ਰੀਇਨਫੋਰਸਮੈਂਟ ਫਾਈਨ-ਟਿਊਨਿੰਗ (RFT)ਨੂੰ ਸਮਰਥਦਾ ਹੈ; ਪਾਠ 18 ਦੀ ਸੁਪਰਵਾਈਜ਼ਡ ਫਾਈਨ-ਟਿਊਨਿੰਗ (SFT) ਗਾਈਡ ਵਿੱਚ ਬਰਕਰਾਰ ਹੈ
  `gpt-4.1-mini`, ਜੋ SFT ਨੂੰ ਸਮਰਥਦਾ ਹੈ/DPO।
- **Temperature ਡੈਮੋ Llama ਮਾਡਲ ਵਰਤਦੇ ਹਨ.** ਇਸ ਨੂੰ ਸਿਖਾਉਣਾ ਜਾਰੀ ਰੱਖਣ ਲਈ `temperature` (ਜਿਸ ਨੂੰ ਰੀਜ਼ਨਿੰਗ ਮਾਡਲ
  ਅਸਵੀਕਾਰ ਕਰਦੇ ਹਨ), ਇੱਕ `Llama-3.3-70B-Instruct` ਮਾਡਲ Foundry Models ਐਂਡਪੌਇੰਟ ਰਾਹੀਂ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ। ਇੱਕ ਨਵਾਂ
  `AZURE_INFERENCE_CHAT_MODEL` ਵੇਰੀਏਬਲ ਜੋੜਿਆ `.env.copy`ਵਿੱਚ; ਪਾਠ 04 ਦੀਆਂ/06 `githubmodels` ਨੋਟਬੁੱਕਾਂ ਅਤੇ
  ਦਾ `06` `js-githubmodels` ਨਮੂਨਾ ਇਸ ਨੂੰ ਪੜ੍ਹਦੇ ਹਨ (ਵਿਕਲਪ ਵਜੋਂ ਵਰਤਦੇ ਹੋਏ `Llama-3.3-70B-Instruct`) ਅਤੇ ਆਪਣੇ
  `temperature`/`top_p`/`max_tokens` ਡੈਮੋ ਬਰਕਰਾਰ ਰੱਖਦੇ ਹਨ।
- **JS / .NET ਨਮੂਨੇ GPT-5 ਲਈ ਅੱਪਡੇਟ ਕੀਤੇ.** ਹਟਾਇਆ `temperature`/`top_p`/`max_tokens` GPT-5 ਦੇ
  ਨਮੂਨਿਆਂ ਵਿੱਚੋਂ (`06` `recipe-app` TypeScript, `06` `.dib` .NET - ਜੋ ਇਹ ਵੀ ਵਧਾਉਂਦਾ ਹੈ `MaxOutputTokenCount`
  ਤਾਂ ਜੋ ਰੀਜ਼ਨਿੰਗ ਆਉਟਪੁੱਟ ਕੱਟੀ ਨਾ ਜਾਵੇ)। `06` `js-githubmodels` ਨਮੂਨਾ ਹੁਣ ਆਪਣਾ
  temperature ਡੈਮੋ ਬਰਕਰਾਰ ਰੱਖਣ ਲਈ Llama ਵਰਤਦਾ ਹੈ। `.dib` ਵਿੱਚ ਨੋਟ ਕੀਤਾ ਹੈ ਕਿ `Azure.AI.Inference` + ਇੱਕ Llama ਮਾਡਲ
  ਦਾ ਪ੍ਰਦਰਸ਼ਨ ਕਰਨ ਦਾ ਤਰੀਕਾ ਹੈ `Temperature` .NET ਵਿੱਚ।
- ਬਰਕਰਾਰ ਰੱਖੇ `gpt-4o-mini` / `gpt-5-mini` ਜਿੱਥੇ ਉਹ ਅਜੇ ਵੀ ਸਹੀ ਹਨ: `tiktoken` ਟੋਕਨ-ਐਨਕੋਡਿੰਗ
  ਹਵਾਲੇ, ਮਾਡਲ-ਕੈਟਾਲਾਗ ਉਪਲਬਧਤਾ ਸੂਚੀਆਂ ਅਤੇ ਪਾਠ 02 ਦੇ ਸਪੀਚ ਮਾਡਲ (`gpt-4o-transcribe`).
- ਪਾਠ 20 (Mistral) ਅਤੇ 21 (Meta) ਦੇ ਨਮੂਨੇ ਬਰਕਰਾਰ ਰੱਖਦੇ ਹਨ `temperature`/`max_tokens` ਕਿਉਂਕਿ ਉਹ
  Mistral/Llama ਮਾਡਲਾਂ ਲਈ ਹਨ, ਜੋ ਉਨ੍ਹਾਂ ਪੈਰਾਮੀਟਰਾਂ ਨੂੰ ਸਮਰਥਦੇ ਹਨ।

## [2026-07-06] — ਸਮੱਗਰੀ ਦਾ ਆਧੁਨਿਕੀਕਰਨ

ਪਾਠਕ੍ਰਮ ਨੂੰ 2026 ਲਈ ਸਹੀ ਰੱਖਣ ਵਾਸਤੇ ਵਿਆਪਕ ਅੱਪਡੇਟ: ਆਧੁਨਿਕ API, ਮੌਜੂਦਾ ਉਤਪਾਦ ਨਾਮ ਅਤੇ
ਮਾਡਲ ਨਾਮ, ਪ੍ਰਦਾਤਾਵਾਂ ਬਾਰੇ ਅੱਪਡੇਟ ਕੀਤਾ ਮਾਰਗਦਰਸ਼ਨ ਅਤੇ ਡਿਵੈਲਪਰ ਅਨੁਭਵ ਲਈ ਨਵੇਂ ਟੂਲ।

### ਜੋੜਿਆ

- **Microsoft Agent Framework** ਭਾਗ ਪਾਠ ਵਿੱਚ `17-ai-agents` ਜਿਸ ਵਿੱਚ ਸਿੰਗਲ ਚੈਟ ਏਜੰਟ,
  ਟੂਲ/ਫੰਕਸ਼ਨ ਕਾਲਿੰਗ, Azure OpenAI (Microsoft Foundry) ਸੰਰਚਨਾ ਅਤੇ ਮਲਟੀ-ਏਜੰਟ
  ਵਰਕਫਲੋ ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ ਸ਼ਾਮਲ ਹਨ (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** ਨੂੰ ਔਫਲਾਈਨ / ਡਿਵਾਈਸ ਉੱਤੇ ਚੱਲਣ ਵਾਲੇ ਪ੍ਰਦਾਤਾ ਵਜੋਂ ਦਰਜ ਕੀਤਾ (Ollama ਦੇ ਨਾਲ) ਵਿੱਚ
  `00-course-setup/03-providers.md` ਅਤੇ ਪਾਠ `19-slm`.
- **ਨਿਰੰਤਰ ਏਕੀਕਰਨ ਵਰਕਫਲੋ**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (ਰੱਖ-ਰਖਾਅ ਕੀਤੇ `shared/`
    ਮੋਡੀਊਲ ਉੱਤੇ ਲਾਗੂ, ਬਾਕੀ ਪਾਠਕ੍ਰਮ ਲਈ ਸਲਾਹਕਾਰੀ), ਇੱਕ ਸਲਾਹਕਾਰੀ ESLint ਜਾਂਚ ਅਤੇ ਇੱਕ pytest ਜੌਬ।
  - `.github/workflows/security.yml` — CodeQL ਵਿਸ਼ਲੇਸ਼ਣ (Python + JavaScript/TypeScript) ਅਤੇ
    ਪੁੱਲ ਰਿਕਵੈਸਟਾਂ ਉੱਤੇ ਨਿਰਭਰਤਾ ਸਮੀਖਿਆ।
- **ਟੈਸਟ ਸੂਟ** ਦੇ ਅਧੀਨ `tests/` — ਸਾਂਝੇ ਯੂਟਿਲਿਟੀ ਮੋਡੀਊਲ ਨੂੰ ਕਵਰ ਕਰਦੇ 41 pytest ਟੈਸਟ।
- **Azure OpenAI → Responses API ਮਾਈਗ੍ਰੇਸ਼ਨ ਸਕਿਲ** ਦੇ ਅਧੀਨ
  `.github/skills/azure-openai-to-responses/` API ਮਾਈਗ੍ਰੇਸ਼ਨ ਦੀ ਅਗਵਾਈ ਲਈ ਵਰਤੀ ਗਈ।

### ਤਬਦੀਲੀਆਂ

- **Chat Completions API → Responses API** ਸਾਰੇ Python ਅਤੇ TypeScript ਚੈਟ ਨਮੂਨਿਆਂ ਵਿੱਚ
  (`client.responses.create(...)` → `response.output_text`), ਪਾਠ 04, 06, 07, 11,
  15 ਅਤੇ 18 ਸਮੇਤ, ਅਤੇ ਉਹਨਾਂ ਦੀਆਂ README ਫਾਈਲਾਂ ਵਿੱਚ ਵੀ।
- **GitHub Models → Microsoft Foundry Models** ਗੱਦ, ਲਿੰਕਾਂ ਅਤੇ ਨਮੂਨਿਆਂ ਵਿੱਚ। GitHub Models
  ਜੁਲਾਈ 2026 ਦੇ ਅੰਤ ਵਿੱਚ ਬੰਦ ਹੋ ਰਿਹਾ ਹੈ; ਨਮੂਨੇ ਹੁਣ Microsoft Foundry ਮਾਡਲ ਕੈਟਾਲਾਗ ਵੱਲ ਇਸ਼ਾਰਾ ਕਰਦੇ ਹਨ ਅਤੇ ਵਰਤਦੇ ਹਨ
  ਇਹ `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ।
- **`.env.copy`, `AGENTS.md`, ਅਤੇ ਪ੍ਰਦਾਤਾ ਦਸਤਾਵੇਜ਼** ਇਹ ਦਰਸਾਉਣ ਲਈ ਅੱਪਡੇਟ ਕੀਤੇ ਗਏ ਹਨ ਕਿ Azure OpenAI ਹੁਣ Microsoft Foundry ਦਾ ਹਿੱਸਾ ਹੈ
  ਅਤੇ ਡਿਫੌਲਟ API ਵਰਜਨ ਨੂੰ ਵਧਾ ਕੇ `2024-10-21`.
- **TypeScript ਨਮੂਨੇ** (ਪਾਠ 06, 07, 08, 11) ਪੁਰਾਣੇ ਹੋ ਚੁੱਕੇ `@azure/openai`
  ਬੀਟਾ SDK ਤੋਂ `openai` ਪੈਕੇਜ ਵੱਲ ਮਾਈਗਰੇਟ ਕੀਤੇ ਗਏ (ਚੈਟ ਐਪਸ Responses API ਵਰਤਦੀਆਂ ਹਨ; ਖੋਜ ਐਪ ਵਰਤਦੀ ਹੈ
  embeddings ਕਲਾਇੰਟ).
- **..NET ਨੋਟਬੁੱਕਾਂ** (`dotnet/*.dib`) ਮਿਆਰੀਕ੍ਰਿਤ ਕੀਤੀਆਂ ਗਈਆਂ ਹਨ `Azure.AI.OpenAI` **2.1.0**: ਪਾਠ 06 ਅਤੇ 07
  ਵਰਤਦੇ ਹਨ `ChatClient` API, ਪਾਠ 08 ਵਰਤਦਾ ਹੈ `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), ਅਤੇ
  ਪਾਠ 09 ਵਰਤਦਾ ਹੈ `ImageClient` (`GenerateImage`) ਨਾਲ `gpt-image-1`, ਪੁਰਾਣੇ ਦੀ ਥਾਂ
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` ਤੋਂ `1.0.0-beta.9`.
- **ਉਤਪਾਦ-ਨਾਂ ਦਾ ਆਧੁਨਿਕੀਕਰਨ**: "Azure AI Studio" / "Azure AI Foundry" → **Microsoft Foundry**
  (ਪਾਠ 14, 16, 17) ਅਤੇ "Bing" → **Microsoft Copilot** (ਪਾਠ 12), ਜਿੱਥੇ ਇਹ ਨਾਂ ਦਰਸਾਉਂਦੇ ਸਨ
  ਮੌਜੂਦਾ ਉਤਪਾਦਾਂ ਨੂੰ।
- **DevContainer** (`.devcontainer/`) ਹੁਣ Pylance, Black, Ruff, ESLint, Prettier ਅਤੇ Copilot ਭੇਜਦਾ ਹੈ
  ਐਕਸਟੈਂਸ਼ਨਾਂ ਨੂੰ ਸਮਰੱਥ ਕਰਦਾ ਹੈ, ਸੇਵ ਕਰਨ ਵੇਲੇ ਫਾਰਮੈਟਿੰਗ ਚਾਲੂ ਕਰਦਾ ਹੈ ਅਤੇ ਇੰਸਟਾਲ ਕਰਦਾ ਹੈ `ruff`, `black`, `mypy`, ਅਤੇ `pytest` ਤਾਂ ਜੋ CI
  ਜਾਂਚਾਂ ਨੂੰ ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਦੁਹਰਾਇਆ ਜਾ ਸਕੇ।
- **ਚਿੱਤਰ ਬਣਾਉਣਾ** (ਪਾਠ 09) ਸਿਫ਼ਾਰਸ਼ ਕਰਦਾ ਹੈ `gpt-image-1` Azure ਲਈ (Azure ਕੈਟਾਲਾਗ ਵਿੱਚੋਂ ਹਟਾ ਦਿੱਤਾ
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** ਮੁਕੰਮਲ ਹੋਏ ਕੰਮ ਨੂੰ ਦਰਸਾਉਣ ਲਈ ਅੱਪਡੇਟ ਕੀਤਾ ਗਿਆ (API ਮਾਈਗ੍ਰੇਸ਼ਨ, CI,
  DevContainer, ਟੈਸਟਾਂ) ਅਤੇ ਮੌਜੂਦਾ ਤੱਥਾਂ ਬਾਰੇ (ਅਨੁਵਾਦ ਆਪਣੇ ਆਪ ਤਿਆਰ ਕੀਤੇ ਜਾਂਦੇ ਹਨ
  Azure Co-op Translator ਦੁਆਰਾ; Assistants API ਦੀ ਥਾਂ Responses API ਨੇ ਲੈ ਲਈ ਹੈ).

### ਠੀਕ ਕੀਤਾ ਗਿਆ

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` ਹੁਣ ਵਾਪਸ ਕਰਦਾ ਹੈ
  ਸਿਰਫ਼ ਖਾਲੀ ਥਾਂਵਾਂ ਵਾਲੇ ਇਨਪੁੱਟ ਲਈ ਖਾਲੀ ਸਤਰ, ਨਾ ਕਿ "ਬਹੁਤ ਛੋਟਾ" ਗਲਤੀ (ਇਸ ਨਾਲ ਇਕਸਾਰ
  `None` ਮਾਮਲੇ ਦੇ). ਨਵੇਂ ਟੈਸਟ ਸੂਟ ਵਿੱਚ ਲੱਭਿਆ ਅਤੇ ਕਵਰ ਕੀਤਾ ਗਿਆ।
- **ਪਾਠ 09 ਦੇ ਚਿੱਤਰ ਨਮੂਨੇ** — ਅਸਲ ਬੱਗ ਠੀਕ ਕੀਤੇ ਗਏ: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  ਅਤੇ ਇੱਕ ਵੇਰੀਏਬਲ ਜੋ `openai` ਮੋਡੀਊਲ ਨੂੰ ਓਹਲੇ ਕਰ ਰਿਹਾ ਸੀ।
- **ਪਾਠ 15 ਦੀ RAG ਨੋਟਬੁੱਕ** — ਕਲਾਇੰਟ ਸੈਟਅੱਪ ਠੀਕ ਕੀਤਾ, ਹਟਾਏ ਗਏ `DataFrame.append`
  ਦੀ ਥਾਂ `pd.concat`ਦੀ ਵਰਤੋਂ ਕੀਤੀ ਅਤੇ ਪੁਰਾਣੇ SDK ਦੀ ਵਰਤੋਂ ਨੂੰ ਆਧੁਨਿਕ ਬਣਾਇਆ।
- ਪੁਰਾਣੇ ਹੋ ਚੁੱਕੇ / ਰਿਟਾਇਰ ਕੀਤੇ ਮਾਡਲ ਨਾਂ (`gpt-3.5-turbo`, `gpt-35-turbo`) ਦੀ ਥਾਂ ਵਰਤੇ ਗਏ `gpt-4o-mini`
  ਸਰਗਰਮ ਨਮੂਨਿਆਂ ਵਿੱਚ; ਪਾਠ 18 ਦੇ ਇਤਿਹਾਸਕ ਫਾਈਨ-ਟਿਊਨਿੰਗ ਨਤੀਜੇ ਜਿਉਂ ਦੇ ਤਿਉਂ ਰੱਖੇ ਗਏ ਅਤੇ ਉਨ੍ਹਾਂ ਬਾਰੇ ਨੋਟ ਜੋੜੇ ਗਏ
  ਮੁੜ ਲਿਖਣ ਦੀ ਬਜਾਏ।

### ਪੁਰਾਣੇ ਹੋ ਚੁੱਕੇ / ਨੋਟ

- **Microsoft Foundry Models ਦੇ ਨਮੂਨੇ** ਜੋ ਵਰਤਦੇ ਹਨ `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — `githubmodels-*` ਅਤੇ `js-githubmodels` ਨਮੂਨੇ ਅਤੇ ਪਾਠ 19, 20,
  ਅਤੇ 21 — Model Inference API ਉੱਤੇ ਹੀ ਰਹਿੰਦੇ ਹਨ, ਜੋ **ਨਹੀਂ** Responses API ਦਾ ਸਮਰਥਨ ਕਰਦਾ। ਇਹ ਨਮੂਨੇ
  ਜਾਣ-ਬੁੱਝ ਕੇ ਉਸ SDK ਉੱਤੇ ਹੀ ਰੱਖੇ ਗਏ ਹਨ।
- `AzureOpenAI()` ਜਿੱਥੇ ਹਾਲੇ ਵੀ ਢੁਕਵਾਂ ਹੋਵੇ, ਉੱਥੇ ਇਸਨੂੰ ਜਾਣ-ਬੁੱਝ ਕੇ ਬਰਕਰਾਰ ਰੱਖਿਆ ਗਿਆ ਹੈ (embeddings ਅਤੇ ਚਿੱਤਰ ਬਣਾਉਣ ਲਈ),
  ਕਿਉਂਕਿ ਇਹ ਕਾਰਜ-ਪ੍ਰਵਾਹ Responses API ਮਾਈਗ੍ਰੇਸ਼ਨ ਦਾ ਹਿੱਸਾ ਨਹੀਂ ਹਨ।
- `text-embedding-ada-002` ਹਵਾਲੇ ਉੱਥੇ ਰੱਖੇ ਗਏ ਹਨ ਜਿੱਥੇ ਪਹਿਲਾਂ ਤੋਂ ਗਣਨਾ ਕੀਤੀ embedding ਇੰਡੈਕਸ ਉਨ੍ਹਾਂ 'ਤੇ ਨਿਰਭਰ ਕਰਦੀ ਹੈ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->