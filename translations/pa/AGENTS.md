# AGENTS.md

## ਪ੍ਰੋਜੈਕਟ ਦੀ ਝਲਕ

ਇਸ ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ ਜਨਰੇਟਿਵ AI ਦੇ ਬੁਨਿਆਦੀ ਸਿਧਾਂਤਾਂ ਅਤੇ ਐਪਲੀਕੇਸ਼ਨ ਵਿਕਾਸ ਬਾਰੇ ਸਿਖਾਉਣ ਵਾਲਾ 21 ਪਾਠਾਂ ਦਾ ਇੱਕ ਵਿਸਤ੍ਰਿਤ ਪਾਠਕ੍ਰਮ ਹੈ। ਇਹ ਕੋਰਸ ਸ਼ੁਰੂਆਤ ਕਰਨ ਵਾਲਿਆਂ ਲਈ ਤਿਆਰ ਕੀਤਾ ਗਿਆ ਹੈ ਅਤੇ ਬੁਨਿਆਦੀ ਧਾਰਨਾਵਾਂ ਤੋਂ ਲੈ ਕੇ ਉਤਪਾਦਨ ਲਈ ਤਿਆਰ ਐਪਲੀਕੇਸ਼ਨਾਂ ਬਣਾਉਣ ਤੱਕ ਸਭ ਕੁਝ ਸ਼ਾਮਲ ਕਰਦਾ ਹੈ।

**ਮੁੱਖ ਤਕਨੀਕਾਂ:**
- Python 3.12+ (Python 3.14.11 ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ) ਲਾਇਬ੍ਰੇਰੀਆਂ ਸਮੇਤ: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/Node.js ਅਤੇ ਲਾਇਬ੍ਰੇਰੀਆਂ ਨਾਲ JavaScript: `openai` (Azure OpenAI ਅਤੇ Microsoft Foundry Models, ਦੋਵੇਂ ਇਸ ਰਾਹੀਂ `/openai/v1/` ਐਂਡਪੌਇੰਟ)
- ਬੀਟਾ `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK ਨੂੰ 2026-08-26 ਨੂੰ ਬੰਦ ਕਰ ਦਿੱਤਾ ਗਿਆ ਸੀ; ਇਸਦੀ ਵਰਤੋਂ ਨਾ ਕਰੋ - ਇਸ ਦੀ ਬਜਾਏ ਵਰਤੋ `openai` SDK, Foundry `/openai/v1/` ਐਂਡਪੌਇੰਟ ਦੇ ਨਾਲ
- Azure OpenAI Service, OpenAI API, ਅਤੇ Microsoft Foundry Models (GitHub Models ਨੂੰ ਜੁਲਾਈ 2026 ਦੇ ਅੰਤ ਵਿੱਚ ਬੰਦ ਕਰ ਦਿੱਤਾ ਗਿਆ ਸੀ)
- ਇੰਟਰਐਕਟਿਵ ਸਿੱਖਣ ਲਈ Jupyter Notebooks
- ਇਕਸਾਰ ਵਿਕਾਸ ਵਾਤਾਵਰਣ ਲਈ Dev Containers

**ਰਿਪੋਜ਼ਟਰੀ ਦੀ ਬਣਤਰ:**
- ਨੰਬਰ ਵਾਲੀਆਂ 21 ਪਾਠ ਡਾਇਰੈਕਟਰੀਆਂ (00-21) ਜਿਨ੍ਹਾਂ ਵਿੱਚ README, ਕੋਡ ਉਦਾਹਰਨਾਂ ਅਤੇ ਅਸਾਈਨਮੈਂਟ ਹਨ
- ਕਈ ਲਾਗੂਕਰਨ: Python, TypeScript ਅਤੇ ਕਦੇ-ਕਦੇ .NET ਉਦਾਹਰਨਾਂ
- 40 ਤੋਂ ਵੱਧ ਭਾਸ਼ਾਈ ਸੰਸਕਰਣਾਂ ਵਾਲੀ ਅਨੁਵਾਦ ਡਾਇਰੈਕਟਰੀ
- ਇਸ ਰਾਹੀਂ ਕੇਂਦਰੀਕ੍ਰਿਤ ਸੰਰਚਨਾ `.env` ਫ਼ਾਈਲ (ਵਰਤੋ `.env.copy` ਟੈਂਪਲੇਟ ਵਜੋਂ)

## ਸੈੱਟਅੱਪ ਕਮਾਂਡਾਂ

### ਰਿਪੋਜ਼ਟਰੀ ਦਾ ਸ਼ੁਰੂਆਤੀ ਸੈੱਟਅੱਪ

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### Python ਵਾਤਾਵਰਣ ਸੈੱਟਅੱਪ

ਨਵੇਂ ਵਾਤਾਵਰਣਾਂ ਲਈ Python 3.14.11 ਵਰਤੋ। Python 3.12 ਘੱਟੋ-ਘੱਟ ਸਮਰਥਿਤ ਸੰਸਕਰਣ ਹੈ।
ਜਿਨ੍ਹਾਂ ਪਾਠਾਂ ਦੀ ਆਪਣੀ requirements ਫ਼ਾਈਲ ਹੈ, ਉਨ੍ਹਾਂ ਲਈ ਵੱਖਰਾ ਵਾਤਾਵਰਣ ਬਣਾਓ।

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Node.js/TypeScript ਸੈੱਟਅੱਪ

```bash
# Install root-level dependencies (for documentation tooling)
npm install

# For individual lesson TypeScript examples, navigate to the specific lesson:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### Dev Container ਸੈੱਟਅੱਪ (ਸਿਫ਼ਾਰਸ਼ੀ)

ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ ਸ਼ਾਮਲ ਹੈ `.devcontainer` GitHub Codespaces ਜਾਂ VS Code Dev Containers ਲਈ ਸੰਰਚਨਾ:

1. Dev Containers ਐਕਸਟੈਂਸ਼ਨ ਨਾਲ ਰਿਪੋਜ਼ਟਰੀ ਨੂੰ GitHub Codespaces ਜਾਂ VS Code ਵਿੱਚ ਖੋਲ੍ਹੋ
2. Dev Container ਆਪਣੇ ਆਪ ਇਹ ਕਰੇਗਾ:
   - ਇੱਥੋਂ Python ਨਿਰਭਰਤਾਵਾਂ ਇੰਸਟਾਲ ਕਰੋ `requirements.txt`
   - post-create ਸਕ੍ਰਿਪਟ ਚਲਾਓ (`.devcontainer/post-create.sh`)
   - Jupyter kernel ਸੈੱਟ ਅੱਪ ਕਰੋ

## ਵਿਕਾਸ ਕਾਰਜ-ਪ੍ਰਵਾਹ

### ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ

API ਪਹੁੰਚ ਦੀ ਲੋੜ ਵਾਲੇ ਸਾਰੇ ਪਾਠਾਂ ਵਿੱਚ ਇੱਥੇ ਪਰਿਭਾਸ਼ਿਤ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਵਰਤੇ ਜਾਂਦੇ ਹਨ `.env`:

- `OPENAI_API_KEY` - OpenAI API ਲਈ
- `OPENAI_IMAGE_MODEL` - ਵਿਕਲਪਿਕ ਸਿੱਧਾ OpenAI image snapshot ਬਦਲ (ਮੂਲ: `gpt-image-2.5-flare-2026-09-08`; lifecycle gate ਹਾਲੇ ਵੀ ਖੁੱਲ੍ਹਾ ਹੈ)
- `AZURE_OPENAI_API_KEY` - Microsoft Foundry ਵਿੱਚ Azure OpenAI ਲਈ (Azure OpenAI Service ਹੁਣ Microsoft Foundry ਦਾ ਹਿੱਸਾ ਹੈ: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - Azure OpenAI ਐਂਡਪੌਇੰਟ URL (Foundry ਸਰੋਤ ਐਂਡਪੌਇੰਟ)
- `AZURE_OPENAI_DEPLOYMENT` - ਟੈਕਸਟ ਮਾਡਲ ਡਿਪਲੌਇਮੈਂਟ ਨਾਮ (ਕੋਰਸ ਲਈ ਉਮੀਦਵਾਰ: `gpt-6-luna`, Azure ਸੰਸਕਰਣ `2026-09-22`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Embeddings ਮਾਡਲ ਡਿਪਲੌਇਮੈਂਟ ਨਾਮ (ਕੋਰਸ ਦਾ ਮੂਲ: `text-embedding-3-small`)
- `AZURE_OPENAI_IMAGE_DEPLOYMENT` - ਪਾਠ 09 ਲਈ ਵੱਖਰਾ image deployment; ਟੈਕਸਟ deployment ਕਦੇ ਨਾ ਵਰਤੋ
- `AZURE_OPENAI_API_VERSION` - API ਸੰਸਕਰਣ (ਮੂਲ: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Hugging Face ਮਾਡਲਾਂ ਲਈ
- `AZURE_INFERENCE_ENDPOINT` - Microsoft Foundry ਸਰੋਤ ਦਾ ਆਧਾਰ URL (ਜਿਵੇਂ `https://<resource-name>.services.ai.azure.com`, ਕੋਈ ਨਹੀਂ `/models` ਸਫ਼ਿਕਸ) ਮਲਟੀ-ਪ੍ਰੋਵਾਈਡਰ ਮਾਡਲ ਕੈਟਾਲਾਗ ਲਈ; ਨਮੂਨੇ ਜੋੜਦੇ ਹਨ `/openai/v1/` ਅਤੇ ਵਰਤਦੇ ਹਨ `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - Microsoft Foundry Models API ਕੁੰਜੀ (ਪੁਰਾਣੇ ਹੋ ਚੁੱਕੇ ਦੀ ਥਾਂ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ `GITHUB_TOKEN`)
- `AZURE_INFERENCE_AUTH` - ਸਿਰਫ਼ ਇਕੱਲੇ ਪਾਠ 06 Python recipe ਨਮੂਨੇ ਲਈ: `key` (ਮੂਲ) ਜਾਂ `entra` Azure CLI ਪ੍ਰਮਾਣ-ਪੱਤਰਾਂ ਦੀ ਵਰਤੋਂ ਕਰਦੇ ਹੋਏ। ਹੋਰ ਕੁੰਜੀ-ਆਧਾਰਿਤ ਨਮੂਨੇ ਇਸ ਸਵਿੱਚ ਨੂੰ ਨਹੀਂ ਪੜ੍ਹਦੇ।
- `AZURE_INFERENCE_CHAT_MODEL` - `gpt-6-luna` ਇਕੱਲੇ ਪਾਠ 06 recipe ਅਤੇ `temperature` ਤਰਕ-ਸਮਰੱਥਾ ਬੰਦ ਰੱਖ ਕੇ ਉਦਾਹਰਨਾਂ ਲਈ ਵਰਤਿਆ deployment
- `AZURE_INFERENCE_EMBEDDINGS_MODEL` - `text-embedding-3-small` ਪਾਠ 20 ਵਿੱਚ ਦਸਤਾਵੇਜ਼ ਅਤੇ ਪੁੱਛਗਿੱਛ ਦੋਹਾਂ embeddings ਲਈ ਵਰਤਿਆ deployment

### ਮਾਡਲ ਸੰਬੰਧੀ ਰਵਾਇਤਾਂ (ਮਹੱਤਵਪੂਰਨ)

- **ਅਪ੍ਰਚਲਨ ਅਤੇ ਬੰਦ ਹੋਣ ਦੀ ਸਮੀਖਿਆ ਵੱਖ-ਵੱਖ ਕਰੋ.** ਤਾਰੀਖ਼ ਵਾਲੀ ਸਮੀਖਿਆ **2026-12-11** ਨੂੰ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦੀ ਹੈ **2027-06-11**. ਪ੍ਰੋਵਾਈਡਰ, ਹੋਸਟਿੰਗ ਮਾਰਗ, ਸਹੀ ਸੰਸਕਰਣ, deployment ਕਿਸਮ, lifecycle ਪੜਾਅ ਅਤੇ ਤਾਰੀਖਾਂ ਦਰਜ ਕਰੋ। GA ਲੇਬਲ ਜਾਂ ਤਾਰੀਖ਼ ਦੀ ਗੈਰਮੌਜੂਦਗੀ ਸਮਰਥਨ ਦੀ ਗਾਰੰਟੀ ਨਹੀਂ ਹੈ। ਵੇਖੋ [ਪ੍ਰੋਵਾਈਡਰ lifecycle ਜਾਂਚ-ਸੂਚੀ](./00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).
- **ਟੈਕਸਟ ਮਾਈਗ੍ਰੇਸ਼ਨ ਲਈ ਉਮੀਦਵਾਰ ਹੈ `gpt-6-luna`**, Responses API ਦੀ ਵਰਤੋਂ ਕਰਦੇ ਹੋਏ। ਇਸਦੀ ਤਸਦੀਕਸ਼ੁਦਾ Azure GA ਸ਼ੁਰੂਆਤ `2026-09-22` ਨਾਲ ਅਤੇ ਆਮ ਬਾਰਾਂ-ਮਹੀਨੇ ਦੀ ਨੀਤੀ ਅਨੁਸਾਰ ਨੀਤੀ-ਆਧਾਰਿਤ ਅਪ੍ਰਚਲਨ ਹੱਦ `2027-09-22`ਹੈ; ਨਿਰਧਾਰਤ ਬੰਦ ਹੋਣ ਦੀ ਤਾਰੀਖ਼ ਵੱਖਰੇ ਤੌਰ 'ਤੇ `2028-03-11`। ਇਹ ਸਮੀਖਿਆ ਮਿਆਦ ਦਾ ਸਮਰਥਨ ਕਰਦਾ ਹੈ, ਲਾਈਵ-ਲੈਬ ਪੂਰਾ ਹੋਣ ਦਾ ਨਹੀਂ। ਸਿਰਫ਼ ਸੰਸਕਰਣ ਸਤਰਾਂ ਤੋਂ ਤਾਰੀਖਾਂ ਦਾ ਅਨੁਮਾਨ ਨਾ ਲਗਾਓ। Embedding ਸੰਸਕਰਣ 1 ਦੀ ਬੰਦ ਹੋਣ ਦੀ ਤਾਰੀਖ਼ ਇਹ ਸਾਬਤ ਨਹੀਂ ਕਰਦੀ ਕਿ ਪੂਰੀ ਮਿਆਦ ਦੌਰਾਨ ਨਵੀਆਂ ਸਬਸਕ੍ਰਿਪਸ਼ਨਾਂ ਲਈ ਇਹ ਉਪਲਬਧ ਹੈ। Direct OpenAI ਦਾ lifecycle ਵੱਖਰਾ ਹੈ।
- **ਨਮੂਨਾ-ਲੈਣ ਦਾ ਸਮਰਥਨ ਮਾਡਲ ਅਨੁਸਾਰ ਵੱਖਰਾ ਹੁੰਦਾ ਹੈ.** ਪਾਠ 04/06 ਅਭਿਆਸ ਵਰਤਦੇ ਹਨ `gpt-6-luna` Chat Completions ਰਾਹੀਂ `reasoning_effort="none"`, `temperature`/`top_p` ਅਤੇ `max_completion_tokens`ਨੂੰ ਨਾ ਭੇਜੋ `max_tokens` ਜਾਂ ਇਹ ਨਾ ਮੰਨੋ ਕਿ ਹੋਰ reasoning ਮਾਡਲ ਇਹ ਸੈਟਿੰਗਾਂ ਸਵੀਕਾਰ ਕਰਦੇ ਹਨ।
- **ਛੋਟੇ output ਬਜਟ ਵਰਤਣਯੋਗ ਰੱਖੋ.** ਸਖ਼ਤ token ਸੀਮਾਵਾਂ ਵਾਲੇ ਸਧਾਰਨ ਟੈਕਸਟ ਅਭਿਆਸ reasoning ਬੰਦ ਕਰਦੇ ਹਨ (`reasoning={"effort": "none"}` Responses ਲਈ)। ਜਿਨ੍ਹਾਂ ਅਭਿਆਸਾਂ ਨੂੰ reasoning ਦੀ ਲੋੜ ਹੈ, ਉਨ੍ਹਾਂ ਵਿੱਚ reasoning tokens ਅਤੇ ਦਿਖਾਈ ਦੇਣ ਵਾਲੇ output ਦੋਹਾਂ ਲਈ ਬਜਟ ਰੱਖੋ। Function ਨਤੀਜੇ ਵਾਪਸ ਕਰਦੇ ਸਮੇਂ ਸਾਰੇ response output items ਸੰਭਾਲ ਕੇ ਰੱਖੋ।
- **ਰੋਕੇ ਗਏ ਉਦੇਸ਼ਾਂ ਨੂੰ ਜਿਉਂ ਦਾ ਤਿਉਂ ਰੱਖੋ.** ਪਾਠ 18 ਦਾ SFT ਅਭਿਆਸ ਅਤੇ ਪਾਠ 20/21 ਦਾ Mistral/Meta generation ਸਮੀਖਿਆ ਮਿਆਦ ਦੌਰਾਨ ਰੋਕੇ ਰਹਿਣਗੇ। Inference ਸਮਰਥਨ ਜਾਂ RFT, SFT ਦਾ ਬਦਲ ਨਹੀਂ ਹੈ; ਕੋਈ ਹੋਰ ਪ੍ਰਕਾਸ਼ਕ ਬਰਾਬਰ ਦਾ Mistral/Meta ਲੈਬ ਨਹੀਂ ਹੈ। ਪਾਠ 20 ਸਾਰੇ ਦਸਤਾਵੇਜ਼/query vectors ਅਤੇ ਇਸਦਾ FAISS index ਉਸੇ embedding deployment ਨਾਲ ਮੁੜ ਤਿਆਰ ਕਰਦਾ ਹੈ।
- **ਤਸਵੀਰਾਂ ਲਈ ਵੱਖਰਾ deployment ਅਤੇ API ਵਰਤੋ.** ਪਾਠ 09 ਦਾ ਉਮੀਦਵਾਰ Python/TypeScript ਮਾਈਗ੍ਰੇਸ਼ਨ ਵਰਤਦਾ ਹੈ `gpt-image-2.5-flare` v1 Images API, ਦਰਮਿਆਨੀ ਗੁਣਵੱਤਾ ਅਤੇ PNG/base64 ਆਉਟਪੁੱਟ ਨਾਲ, ਬਿਨਾਂ ਤਾਰੀਖ਼ ਵਾਲੇ API ਸੰਸਕਰਣ ਜਾਂ ਪੁਰਾਣੇ `response_format`ਦੇ। ਸਹੀ lifecycle ਅਤੇ ਲਾਈਵ-ਤਸਵੀਰ ਦੀ ਤਸਦੀਕ ਹਾਲੇ ਰੁਕੀ ਹੋਈ ਹੈ; .NET ਮਾਰਗ ਦੀ ਤਸਦੀਕ ਨਹੀਂ ਹੋਈ।
- **Foundry Local, ਕਲਾਊਡ ਐਂਡਪੌਇੰਟ ਦਾ ਸਿੱਧਾ ਬਦਲ ਨਹੀਂ ਹੈ.** ਤਸਦੀਕਸ਼ੁਦਾ CLI 0.14.0 ਟੈਕਸਟ ਡਾਇਗਨੌਸਟਿਕ ਵਰਤਦਾ ਹੈ `/v1/chat/completions`, ਨਾ ਕਿ ਕਲਾਊਡ `/openai/v1/responses`। ਇਸਦੀ preview ਸਮਰਥਨ ਮਿਆਦ ਹਾਲੇ ਅਣਸੁਲਝੀ ਹੈ। ਕੈਸ਼ ਕੀਤਾ Phi ਟੈਕਸਟ ਜਵਾਬ embeddings, ਤਸਵੀਰਾਂ, ਹੋਸਟ ਕੀਤੇ agents, SFT, Mistral ਜਾਂ Meta ਦੀ ਤਸਦੀਕ ਨਹੀਂ ਕਰਦਾ। ਡਾਊਨਲੋਡ ਕੀਤੇ weights 'ਤੇ Azure-hosted ਬੰਦ ਹੋਣ ਦੀਆਂ ਤਾਰੀਖਾਂ ਕਦੇ ਲਾਗੂ ਨਾ ਕਰੋ।
- **ਸਥਾਨਕ ਡਾਇਗਨੌਸਟਿਕਸ ਦੀ ਹੱਦ ਰੱਖੋ.** `19-slm/python/foundrylocal-chat.py` ਮੌਜੂਦਾ ਸਰਵਰ ਦਾ ਗਤੀਸ਼ੀਲ ਪੋਰਟ ਅਤੇ ਕੈਸ਼ ਕੀਤਾ ਮਾਡਲ ID ਲੱਭਦਾ ਹੈ, ਸਰਵਰ ਸ਼ੁਰੂ ਕੀਤੇ ਜਾਂ ਮਾਡਲ ਡਾਊਨਲੋਡ ਕੀਤੇ ਬਿਨਾਂ। Codespace ਜਾਂ container ਦੇ loopback ਇੰਟਰਫੇਸ ਦੀ ਬਜਾਏ native host ਵਰਤੋ।

### Python ਉਦਾਹਰਨਾਂ ਚਲਾਉਣਾ

```bash
# Navigate to lesson directory
cd 06-text-generation-apps/python

# Run a Python script
python aoai-app.py
```

### TypeScript ਉਦਾਹਰਨਾਂ ਚਲਾਉਣਾ

```bash
# Navigate to TypeScript app directory
cd 06-text-generation-apps/typescript/recipe-app

# Build the TypeScript code
npm run build

# Run the application
npm start
```

### Jupyter Notebooks ਚਲਾਉਣਾ

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### ਵੱਖ-ਵੱਖ ਕਿਸਮਾਂ ਦੇ ਪਾਠਾਂ ਨਾਲ ਕੰਮ ਕਰਨਾ

- **"ਸਿੱਖੋ"**: README.md ਦਸਤਾਵੇਜ਼ ਅਤੇ ਧਾਰਨਾਵਾਂ 'ਤੇ ਧਿਆਨ ਦਿਓ
- **"ਬਣਾਓ"**: Python ਅਤੇ TypeScript ਵਿੱਚ ਚੱਲਣ ਵਾਲੀਆਂ ਕੋਡ ਉਦਾਹਰਨਾਂ ਸ਼ਾਮਲ ਕਰੋ
- ਹਰ ਪਾਠ ਵਿੱਚ ਸਿਧਾਂਤ, ਕੋਡ ਦੀ ਵਿਆਖਿਆ ਅਤੇ ਵੀਡੀਓ ਸਮੱਗਰੀ ਦੇ ਲਿੰਕਾਂ ਵਾਲਾ README.md ਹੁੰਦਾ ਹੈ

## ਕੋਡ ਸ਼ੈਲੀ ਦੇ ਦਿਸ਼ਾ-ਨਿਰਦੇਸ਼

### Python

- ਵਰਤੋ `python-dotenv` ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਪ੍ਰਬੰਧਨ ਲਈ
- ਇੰਪੋਰਟ ਕਰੋ `openai` API ਇੰਟਰੈਕਸ਼ਨਾਂ ਲਈ ਲਾਇਬ੍ਰੇਰੀ
- ਵਰਤੋ `pylint` linting ਲਈ (ਕੁਝ ਉਦਾਹਰਨਾਂ ਵਿੱਚ ਸ਼ਾਮਲ ਹੈ `# pylint: disable=all` ਸਾਦਗੀ ਲਈ)
- PEP 8 ਨਾਮਕਰਨ ਰਵਾਇਤਾਂ ਦੀ ਪਾਲਣਾ ਕਰੋ
- API ਪ੍ਰਮਾਣ-ਪੱਤਰ ਇੱਥੇ ਸੰਭਾਲੋ `.env` ਫ਼ਾਈਲ ਵਿੱਚ, ਕੋਡ ਵਿੱਚ ਕਦੇ ਨਹੀਂ

### TypeScript

- ਵਰਤੋ `dotenv` ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲਾਂ ਲਈ package
- TypeScript ਸੰਰਚਨਾ ਇੱਥੇ `tsconfig.json` ਹਰ ਐਪ ਲਈ
- ਵਰਤੋ `openai` Azure OpenAI ਅਤੇ Microsoft Foundry Models ਲਈ package (ਕਲਾਇੰਟ ਨੂੰ ਇਸ ਵੱਲ ਭੇਜੋ `/openai/v1/` ਐਂਡਪੌਇੰਟ)। ਕਾਲ ਕਰੋ `client.responses.create` ਵਰਤਦੇ ਹੋਏ ਟੈਕਸਟ ਅਤੇ function-calling ਨਮੂਨਿਆਂ ਲਈ `gpt-6-luna`; ਵਰਤੋ `client.chat.completions.create` ਪ੍ਰੋਵਾਈਡਰ-ਵਿਸ਼ੇਸ਼ ਮਾਡਲਾਂ ਅਤੇ ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ ਸੰਰਚਿਤ ਤਾਪਮਾਨ ਡੈਮੋ ਲਈ
- ਵਰਤੋ `nodemon` auto-reload ਨਾਲ ਵਿਕਾਸ ਲਈ
- ਚਲਾਉਣ ਤੋਂ ਪਹਿਲਾਂ ਬਣਾਓ: `npm run build` ਫਿਰ `npm start`

### ਆਮ ਰਵਾਇਤਾਂ

- ਕੋਡ ਉਦਾਹਰਨਾਂ ਸਧਾਰਨ ਅਤੇ ਸਿੱਖਿਆਤਮਕ ਰੱਖੋ
- ਮੁੱਖ ਧਾਰਨਾਵਾਂ ਸਮਝਾਉਣ ਵਾਲੀਆਂ ਟਿੱਪਣੀਆਂ ਸ਼ਾਮਲ ਕਰੋ
- ਹਰ ਪਾਠ ਦਾ ਕੋਡ ਆਪਣੇ ਆਪ ਵਿੱਚ ਪੂਰਾ ਅਤੇ ਚਲਾਉਣਯੋਗ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ
- ਇਕਸਾਰ ਨਾਮਕਰਨ ਵਰਤੋ: `aoai-` Azure OpenAI ਲਈ ਅਗੇਤਰ, `oai-` OpenAI API ਲਈ `githubmodels-` Microsoft Foundry Models ਲਈ (GitHub Models ਦੇ ਦੌਰ ਤੋਂ ਬਚਿਆ ਪੁਰਾਣਾ ਅਗੇਤਰ)

## ਦਸਤਾਵੇਜ਼ੀਕਰਨ ਦੇ ਦਿਸ਼ਾ-ਨਿਰਦੇਸ਼

### Markdown ਸ਼ੈਲੀ

- ਵਰਣਨਾਤਮਕ Markdown ਲਿੰਕ ਵਰਤੋ; ਲਿੰਕ ਦਾ ਪਾਠ ਵਰਗ ਬਰੈਕਟਾਂ ਵਿੱਚ ਅਤੇ URL ਗੋਲ ਬਰੈਕਟਾਂ ਵਿੱਚ ਹੋਵੇ
- ਸੰਬੰਧਿਤ ਲਿੰਕਾਂ ਦੀ ਸ਼ੁਰੂਆਤ ਇਸ ਨਾਲ ਹੋਣੀ ਚਾਹੀਦੀ ਹੈ `./` ਜਾਂ `../`
- Microsoft ਡੋਮੇਨਾਂ ਦੇ ਸਾਰੇ ਲਿੰਕਾਂ ਵਿੱਚ ਇਹ tracking ID ਹੋਣੀ ਲਾਜ਼ਮੀ ਹੈ: `?WT.mc_id=academic-105485-koreyst`
- ਤਿਆਰ ਕੀਤੀ `translations/` ਡਾਇਰੈਕਟਰੀ ਦੇ ਅੰਦਰਲੇ ਲਿੰਕਾਂ ਲਈ tracking IDs ਦੀ ਲੋੜ ਨਹੀਂ; ਪਰ ਉਨ੍ਹਾਂ ਦੀਆਂ ਨਿਸ਼ਾਨਾ ਫ਼ਾਈਲਾਂ ਮੌਜੂਦ ਹੋਣੀਆਂ ਚਾਹੀਦੀਆਂ ਹਨ
- URL ਵਿੱਚ ਕਿਸੇ ਦੇਸ਼-ਵਿਸ਼ੇਸ਼ locale ਦੀ ਵਰਤੋਂ ਨਾ ਕਰੋ (ਤੋਂ ਬਚੋ `/en-us/`)
- ਤਸਵੀਰਾਂ ਇੱਥੇ ਸੰਭਾਲੋ `./images` ਵਰਣਨਾਤਮਕ ਨਾਮਾਂ ਵਾਲੇ ਫੋਲਡਰ ਵਿੱਚ
- ਫ਼ਾਈਲ ਨਾਮਾਂ ਵਿੱਚ ਅੰਗਰੇਜ਼ੀ ਅੱਖਰ, ਅੰਕ ਅਤੇ ਡੈਸ਼ ਵਰਤੋ

### ਅਨੁਵਾਦ ਸਮਰਥਨ

- ਰਿਪੋਜ਼ਟਰੀ GitHub Actions ਰਾਹੀਂ 40 ਤੋਂ ਵੱਧ ਭਾਸ਼ਾਵਾਂ ਦਾ ਸਮਰਥਨ ਕਰਦੀ ਹੈ
- ਅਨੁਵਾਦ ਇੱਥੇ ਸੰਭਾਲੇ ਜਾਂਦੇ ਹਨ `translations/` ਡਾਇਰੈਕਟਰੀ
- ਅਧੂਰੇ ਅਨੁਵਾਦ ਜਮ੍ਹਾਂ ਨਾ ਕਰੋ
- ਮਸ਼ੀਨੀ ਅਨੁਵਾਦ ਸਵੀਕਾਰ ਨਹੀਂ ਕੀਤੇ ਜਾਂਦੇ
- ਅਨੁਵਾਦ ਕੀਤੀਆਂ ਤਸਵੀਰਾਂ ਇੱਥੇ ਸੰਭਾਲੀਆਂ ਜਾਂਦੀਆਂ ਹਨ `translated_images/` ਡਾਇਰੈਕਟਰੀ

## ਟੈਸਟਿੰਗ ਅਤੇ ਤਸਦੀਕ

### ਜਮ੍ਹਾਂ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਦੀਆਂ ਜਾਂਚਾਂ

ਇਹ ਰਿਪੋਜ਼ਟਰੀ ਤਸਦੀਕ ਲਈ GitHub Actions ਵਰਤਦੀ ਹੈ। PR ਜਮ੍ਹਾਂ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ:

1. **Markdown ਲਿੰਕਾਂ ਦੀ ਜਾਂਚ ਕਰੋ**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **ਹੱਥੀਂ ਟੈਸਟਿੰਗ**:
   - Python ਉਦਾਹਰਨਾਂ ਟੈਸਟ ਕਰੋ: venv ਸਰਗਰਮ ਕਰੋ ਅਤੇ ਸਕ੍ਰਿਪਟਾਂ ਚਲਾਓ
   - TypeScript ਉਦਾਹਰਨਾਂ ਟੈਸਟ ਕਰੋ: `npm install`, `npm run build`, `npm start`
   - ਤਸਦੀਕ ਕਰੋ ਕਿ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਸਹੀ ਤਰ੍ਹਾਂ ਸੰਰਚਿਤ ਹਨ
   - ਜਾਂਚੋ ਕਿ API ਕੁੰਜੀਆਂ ਕੋਡ ਉਦਾਹਰਨਾਂ ਨਾਲ ਕੰਮ ਕਰਦੀਆਂ ਹਨ

3. **ਕੋਡ ਉਦਾਹਰਨਾਂ**:
   - ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਸਾਰਾ ਕੋਡ ਬਿਨਾਂ ਗਲਤੀਆਂ ਦੇ ਚੱਲਦਾ ਹੈ
   - ਜਿੱਥੇ ਲਾਗੂ ਹੋਵੇ, Azure OpenAI ਅਤੇ OpenAI API ਦੋਹਾਂ ਨਾਲ ਟੈਸਟ ਕਰੋ
   - ਜਿੱਥੇ ਸਮਰਥਿਤ ਹੋਵੇ, ਉਦਾਹਰਨਾਂ Microsoft Foundry Models ਨਾਲ ਕੰਮ ਕਰਦੀਆਂ ਹਨ, ਇਸਦੀ ਤਸਦੀਕ ਕਰੋ

### ਸਵੈਚਾਲਿਤ ਟੈਸਟ

ਰਿਪੋਜ਼ਟਰੀ ਦੇ ਮੁੱਖ ਫੋਲਡਰ ਤੋਂ ਸਾਂਝੀਆਂ utility ਜਾਂਚਾਂ ਅਤੇ ਵਿਗਿਆਨਕ ਨਮੂਨਿਆਂ ਦੀ regression ਜਾਂਚ ਚਲਾਓ:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

ਵਿਗਿਆਨਕ ਜਾਂਚਾਂ notebook ਕੋਡ ਨੂੰ ਅਸਲ ਸੰਖਿਆਤਮਕ ਲਾਇਬ੍ਰੇਰੀਆਂ ਅਤੇ ਸਿੰਥੈਟਿਕ
ਪ੍ਰੋਵਾਈਡਰ ਜਵਾਬਾਂ ਨਾਲ ਚਲਾਉਂਦੀਆਂ ਹਨ। ਇਹ ਲਾਈਵ ਮਾਡਲ ਦੀ ਉਪਲਬਧਤਾ, ਪ੍ਰਮਾਣ-ਪੱਤਰਾਂ ਜਾਂ
ਸੇਵਾ ਦੇ ਵਿਹਾਰ ਦੀ ਤਸਦੀਕ ਨਹੀਂ ਕਰਦੀਆਂ। ਲਾਈਵ-ਪ੍ਰੋਵਾਈਡਰ ਜਾਂਚਾਂ ਵੱਖਰੀਆਂ ਰੱਖੋ ਅਤੇ ਉਨ੍ਹਾਂ ਦੇ ਰਾਜ਼ ਕਦੇ commit ਨਾ ਕਰੋ।
ਮਾਡਲ-ਬੇਨਤੀ ਜਾਂਚਾਂ mock HTTP transport ਨਾਲ ਅਸਲ Python OpenAI SDK ਵਰਤਦੀਆਂ ਹਨ;
ਇਹ ਬੇਨਤੀ serialization ਅਤੇ ਜਵਾਬ ਸੰਭਾਲਣ ਦੀ ਤਸਦੀਕ ਕਰਦੀਆਂ ਹਨ, ਹੋਸਟ ਕੀਤੇ inference ਦੀ ਨਹੀਂ।

## Pull Request ਦਿਸ਼ਾ-ਨਿਰਦੇਸ਼

### ਜਮ੍ਹਾਂ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ

1. ਜਿੱਥੇ ਲਾਗੂ ਹੋਵੇ, ਕੋਡ ਬਦਲਾਅ Python ਅਤੇ TypeScript ਦੋਹਾਂ ਵਿੱਚ ਟੈਸਟ ਕਰੋ
2. Markdown validation ਚਲਾਓ (PR 'ਤੇ ਆਪਣੇ ਆਪ ਸ਼ੁਰੂ ਹੁੰਦੀ ਹੈ)
3. ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਸਾਰੇ Microsoft URL ਵਿੱਚ tracking IDs ਮੌਜੂਦ ਹਨ
4. ਜਾਂਚੋ ਕਿ ਸੰਬੰਧਿਤ ਲਿੰਕ ਵੈਧ ਹਨ
5. ਤਸਦੀਕ ਕਰੋ ਕਿ ਤਸਵੀਰਾਂ ਦੇ ਹਵਾਲੇ ਸਹੀ ਹਨ

### PR ਸਿਰਲੇਖ ਦਾ ਫਾਰਮੈਟ

- ਵਰਣਨਾਤਮਕ ਸਿਰਲੇਖ ਵਰਤੋ: `[Lesson 06] Fix Python example typo` ਜਾਂ `Update README for lesson 08`
- ਜਿੱਥੇ ਲਾਗੂ ਹੋਵੇ, issue ਨੰਬਰਾਂ ਦਾ ਹਵਾਲਾ ਦਿਓ: `Fixes #123`

### PR ਦਾ ਵੇਰਵਾ

- ਸਮਝਾਓ ਕਿ ਕੀ ਬਦਲਿਆ ਗਿਆ ਅਤੇ ਕਿਉਂ
- ਸੰਬੰਧਿਤ issues ਦੇ ਲਿੰਕ ਦਿਓ
- ਕੋਡ ਬਦਲਾਅ ਲਈ ਦੱਸੋ ਕਿ ਕਿਹੜੀਆਂ ਉਦਾਹਰਨਾਂ ਟੈਸਟ ਕੀਤੀਆਂ ਗਈਆਂ
- ਅਨੁਵਾਦ PR ਲਈ, ਪੂਰੇ ਅਨੁਵਾਦ ਦੀਆਂ ਸਾਰੀਆਂ ਫ਼ਾਈਲਾਂ ਸ਼ਾਮਲ ਕਰੋ

### ਯੋਗਦਾਨ ਦੀਆਂ ਲੋੜਾਂ

- Microsoft CLA 'ਤੇ ਦਸਤਖ਼ਤ ਕਰੋ (ਪਹਿਲੇ PR 'ਤੇ ਆਪਣੇ ਆਪ)
- ਬਦਲਾਅ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਰਿਪੋਜ਼ਟਰੀ ਨੂੰ ਆਪਣੇ ਖਾਤੇ ਵਿੱਚ fork ਕਰੋ
- ਹਰ ਤਰਕਸੰਗਤ ਬਦਲਾਅ ਲਈ ਇੱਕ PR (ਗੈਰ-ਸੰਬੰਧਿਤ ਸੁਧਾਰ ਇਕੱਠੇ ਨਾ ਕਰੋ)
- ਜਿੱਥੇ ਸੰਭਵ ਹੋਵੇ PR ਕੇਂਦਰਿਤ ਅਤੇ ਛੋਟੇ ਰੱਖੋ

## ਆਮ ਕਾਰਜ-ਪ੍ਰਵਾਹ

### ਨਵੀਂ ਕੋਡ ਉਦਾਹਰਨ ਸ਼ਾਮਲ ਕਰਨਾ

1. ਢੁਕਵੀਂ ਪਾਠ ਡਾਇਰੈਕਟਰੀ 'ਤੇ ਜਾਓ
2. ਇੱਥੇ ਉਦਾਹਰਨ ਬਣਾਓ `python/` ਜਾਂ `typescript/` ਸਬ-ਡਾਇਰੈਕਟਰੀ
3. ਨਾਮਕਰਨ ਰਵਾਇਤ ਦੀ ਪਾਲਣਾ ਕਰੋ: `{provider}-{example-name}.{py|ts|js}`
4. ਅਸਲ API ਪ੍ਰਮਾਣ-ਪੱਤਰਾਂ ਨਾਲ ਟੈਸਟ ਕਰੋ
5. ਕੋਈ ਵੀ ਨਵੇਂ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਪਾਠ ਦੇ README ਵਿੱਚ ਦਰਜ ਕਰੋ

### ਦਸਤਾਵੇਜ਼ੀਕਰਨ ਅੱਪਡੇਟ ਕਰਨਾ

1. ਪਾਠ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ README.md ਸੋਧੋ
2. Markdown ਦਿਸ਼ਾ-ਨਿਰਦੇਸ਼ਾਂ ਦੀ ਪਾਲਣਾ ਕਰੋ (tracking IDs, ਸੰਬੰਧਿਤ ਲਿੰਕ)
3. ਅਨੁਵਾਦਾਂ ਦੇ ਅੱਪਡੇਟ GitHub Actions ਰਾਹੀਂ ਸੰਭਾਲੇ ਜਾਂਦੇ ਹਨ (ਹੱਥੀਂ ਸੋਧ ਨਾ ਕਰੋ)
4. ਜਾਂਚੋ ਕਿ ਸਾਰੇ ਲਿੰਕ ਵੈਧ ਹਨ

### Dev Containers ਨਾਲ ਕੰਮ ਕਰਨਾ

1. ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ ਸ਼ਾਮਲ ਹੈ `.devcontainer/devcontainer.json`
2. Post-create ਸਕ੍ਰਿਪਟ Python ਨਿਰਭਰਤਾਵਾਂ ਆਪਣੇ ਆਪ ਇੰਸਟਾਲ ਕਰਦੀ ਹੈ
3. Python ਅਤੇ Jupyter ਲਈ ਐਕਸਟੈਂਸ਼ਨ ਪਹਿਲਾਂ ਤੋਂ ਸੰਰਚਿਤ ਹਨ
4. ਵਾਤਾਵਰਣ ਇਸ 'ਤੇ ਆਧਾਰਿਤ ਹੈ `mcr.microsoft.com/devcontainers/universal:2.13`, Python feature ਰਾਹੀਂ Python 3.14.11 ਚੁਣਿਆ ਗਿਆ ਹੈ

## ਡਿਪਲੌਇਮੈਂਟ ਅਤੇ ਪ੍ਰਕਾਸ਼ਨ

ਇਹ ਇੱਕ ਸਿੱਖਣ ਵਾਲੀ ਰਿਪੋਜ਼ਟਰੀ ਹੈ - ਇਸਦੀ ਕੋਈ ਡਿਪਲੌਇਮੈਂਟ ਪ੍ਰਕਿਰਿਆ ਨਹੀਂ ਹੈ। ਪਾਠਕ੍ਰਮ ਇਨ੍ਹਾਂ ਰਾਹੀਂ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ:

1. **GitHub Repository**: ਕੋਡ ਅਤੇ ਦਸਤਾਵੇਜ਼ਾਂ ਤੱਕ ਸਿੱਧੀ ਪਹੁੰਚ
2. **GitHub Codespaces**: ਪਹਿਲਾਂ ਤੋਂ ਸੰਰਚਿਤ ਸੈੱਟਅੱਪ ਵਾਲਾ ਤੁਰੰਤ ਡਿਵੈਲਪਮੈਂਟ ਵਾਤਾਵਰਣ
3. **Microsoft Learn**: ਸਮੱਗਰੀ ਨੂੰ ਅਧਿਕਾਰਤ ਸਿੱਖਣ ਪਲੇਟਫਾਰਮ 'ਤੇ ਸਿੰਡੀਕੇਟ ਕੀਤਾ ਜਾ ਸਕਦਾ ਹੈ
4. **docsify**: Markdown ਤੋਂ ਬਣਾਈ ਗਈ ਦਸਤਾਵੇਜ਼ੀਕਰਨ ਸਾਈਟ (ਦੇਖੋ `docsifytopdf.js` ਅਤੇ `package.json`)

### ਦਸਤਾਵੇਜ਼ੀਕਰਨ ਸਾਈਟ ਬਣਾਉਣਾ

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## ਸਮੱਸਿਆ-ਨਿਵਾਰਣ

### ਆਮ ਸਮੱਸਿਆਵਾਂ

**Python ਇੰਪੋਰਟ ਦੀਆਂ ਗੜਬੜਾਂ**:
- ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਵਰਚੁਅਲ ਵਾਤਾਵਰਣ ਸਰਗਰਮ ਹੈ
- ਚਲਾਓ `pip install -r requirements.txt`
- ਜਾਂਚੋ ਕਿ Python ਦਾ ਵਰਜਨ 3.12 ਜਾਂ ਇਸ ਤੋਂ ਬਾਅਦ ਦਾ ਹੈ (3.14.11 ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ)

**TypeScript ਬਿਲਡ ਦੀਆਂ ਗੜਬੜਾਂ**:
- ਚਲਾਓ `npm install` ਖਾਸ ਐਪ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ
- ਜਾਂਚੋ ਕਿ Node.js ਦਾ ਵਰਜਨ ਅਨੁਕੂਲ ਹੈ
- ਸਾਫ਼ ਕਰੋ `node_modules` ਅਤੇ ਲੋੜ ਪੈਣ 'ਤੇ ਮੁੜ ਇੰਸਟਾਲ ਕਰੋ

**API ਪ੍ਰਮਾਣੀਕਰਨ ਦੀਆਂ ਗੜਬੜਾਂ**:
- ਪੁਸ਼ਟੀ ਕਰੋ ਕਿ `.env` ਫ਼ਾਈਲ ਮੌਜੂਦ ਹੈ ਅਤੇ ਇਸ ਵਿੱਚ ਸਹੀ ਮੁੱਲ ਹਨ
- ਜਾਂਚੋ ਕਿ API ਕੁੰਜੀਆਂ ਵੈਧ ਹਨ ਅਤੇ ਮਿਆਦ ਪੁੱਗੀ ਨਹੀਂ ਹੈ
- ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਐਂਡਪੌਇੰਟ URL ਤੁਹਾਡੇ ਖੇਤਰ ਲਈ ਸਹੀ ਹਨ

**ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਗੁੰਮ ਹਨ**:
- ਕਾਪੀ ਕਰੋ `.env.copy` ਵਿੱਚ `.env`
- ਜਿਸ ਪਾਠ 'ਤੇ ਤੁਸੀਂ ਕੰਮ ਕਰ ਰਹੇ ਹੋ, ਉਸ ਲਈ ਸਾਰੇ ਲੋੜੀਂਦੇ ਮੁੱਲ ਭਰੋ
- ਅੱਪਡੇਟ ਕਰਨ ਤੋਂ ਬਾਅਦ ਆਪਣੀ ਐਪਲੀਕੇਸ਼ਨ ਮੁੜ ਚਾਲੂ ਕਰੋ `.env`

## ਵਾਧੂ ਸਰੋਤ

- [ਕੋਰਸ ਸੈੱਟਅੱਪ ਗਾਈਡ](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [ਯੋਗਦਾਨ ਦੇਣ ਲਈ ਦਿਸ਼ਾ-ਨਿਰਦੇਸ਼](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [ਆਚਾਰ ਸੰਹਿਤਾ](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [ਸੁਰੱਖਿਆ ਨੀਤੀ](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Azure AI Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [ਉੱਨਤ ਕੋਡ ਨਮੂਨਿਆਂ ਦਾ ਸੰਗ੍ਰਹਿ](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## ਪ੍ਰੋਜੈਕਟ-ਵਿਸ਼ੇਸ਼ ਨੋਟਸ

- ਇਹ ਇੱਕ **ਸਿੱਖਿਆਤਮਕ ਰਿਪੋਜ਼ਟਰੀ ਹੈ** ਜੋ ਉਤਪਾਦਨ ਕੋਡ ਦੀ ਬਜਾਏ ਸਿੱਖਣ 'ਤੇ ਕੇਂਦ੍ਰਿਤ ਹੈ
- ਉਦਾਹਰਨਾਂ ਜਾਣਬੁੱਝ ਕੇ ਸਰਲ ਰੱਖੀਆਂ ਗਈਆਂ ਹਨ ਅਤੇ ਧਾਰਨਾਵਾਂ ਸਿਖਾਉਣ 'ਤੇ ਕੇਂਦ੍ਰਿਤ ਹਨ
- ਕੋਡ ਦੀ ਗੁਣਵੱਤਾ ਅਤੇ ਸਿੱਖਿਆਤਮਕ ਸਪਸ਼ਟਤਾ ਵਿਚਕਾਰ ਸੰਤੁਲਨ ਰੱਖਿਆ ਗਿਆ ਹੈ
- ਹਰ ਪਾਠ ਆਪਣੇ ਆਪ ਵਿੱਚ ਪੂਰਾ ਹੈ ਅਤੇ ਇਸਨੂੰ ਸੁਤੰਤਰ ਤੌਰ 'ਤੇ ਪੂਰਾ ਕੀਤਾ ਜਾ ਸਕਦਾ ਹੈ
- ਇਹ ਰਿਪੋਜ਼ਟਰੀ ਕਈ API ਪ੍ਰਦਾਤਾਵਾਂ ਦਾ ਸਮਰਥਨ ਕਰਦੀ ਹੈ: Azure OpenAI, OpenAI, Microsoft Foundry Models ਅਤੇ ਔਫਲਾਈਨ ਪ੍ਰਦਾਤਾ, ਜਿਵੇਂ Foundry Local ਅਤੇ Ollama
- ਸਮੱਗਰੀ ਬਹੁਭਾਸ਼ੀ ਹੈ ਅਤੇ ਇਸ ਵਿੱਚ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦ ਵਰਕਫਲੋ ਸ਼ਾਮਲ ਹਨ
- ਸਵਾਲਾਂ ਅਤੇ ਸਹਾਇਤਾ ਲਈ Discord 'ਤੇ ਸਰਗਰਮ ਭਾਈਚਾਰਾ

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->