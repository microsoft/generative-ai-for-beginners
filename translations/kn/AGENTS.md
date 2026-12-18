# AGENTS.md

## ಯೋಜನೆಯ ಅವಲೋಕನ

ಈ ರೆಪೊಸಿಟರಿಯಲ್ಲಿ Generative AI ಮೂಲತತ್ತ್ವಗಳು ಮತ್ತು ಅಪ್ಲಿಕೇಶನ್ ಅಭಿವೃದ್ಧಿಯನ್ನು ಕಲಿಸುವ 21 ಪಾಠಗಳ ಸಮಗ್ರ ಪಠ್ಯಕ್ರಮವಿದೆ. ಆರಂಭಿಕರಿಗಾಗಿ ರೂಪಿಸಲಾದ ಈ ಕೋರ್ಸ್ ಮೂಲಭೂತ ಪರಿಕಲ್ಪನೆಗಳಿಂದ ಹಿಡಿದು ಉತ್ಪಾದನೆಗೆ ಸಿದ್ಧವಾದ ಅಪ್ಲಿಕೇಶನ್‌ಗಳನ್ನು ನಿರ್ಮಿಸುವವರೆಗೆ ಎಲ್ಲವನ್ನೂ ಒಳಗೊಂಡಿದೆ.

**ಪ್ರಮುಖ ತಂತ್ರಜ್ಞಾನಗಳು:**
- Python 3.12+ (Python 3.14.11 ಶಿಫಾರಸು ಮಾಡಲಾಗಿದೆ) ಲೈಬ್ರರಿಗಳೊಂದಿಗೆ: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/Node.js ಮತ್ತು ಲೈಬ್ರರಿಗಳೊಂದಿಗೆ JavaScript: `openai` (Azure OpenAI ಮತ್ತು Microsoft Foundry Models, ಎರಡನ್ನೂ ಈ ಮೂಲಕ `/openai/v1/` ಎಂಡ್‌ಪಾಯಿಂಟ್)
- ಬೀಟಾ `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK ಅನ್ನು 2026-08-26 ರಂದು ನಿವೃತ್ತಿಗೊಳಿಸಲಾಗಿದೆ; ಇದನ್ನು ಬಳಸಬೇಡಿ - ಇದರ ಬದಲಿಗೆ `openai` Foundry SDK ಅನ್ನು ಬಳಸಿ `/openai/v1/` ಎಂಡ್‌ಪಾಯಿಂಟ್
- Azure OpenAI Service, OpenAI API, ಮತ್ತು Microsoft Foundry Models (GitHub Models ಅನ್ನು 2026ರ ಜುಲೈ ಅಂತ್ಯದಲ್ಲಿ ನಿವೃತ್ತಿಗೊಳಿಸಲಾಯಿತು)
- ಸಂವಾದಾತ್ಮಕ ಕಲಿಕೆಗಾಗಿ Jupyter Notebooks
- ಸ್ಥಿರವಾದ ಅಭಿವೃದ್ಧಿ ಪರಿಸರಕ್ಕಾಗಿ Dev Containers

**ರೆಪೊಸಿಟರಿಯ ರಚನೆ:**
- ಸಂಖ್ಯೆ ನೀಡಿರುವ 21 ಪಾಠಗಳ ಡೈರೆಕ್ಟರಿಗಳು (00-21) READMEಗಳು, ಕೋಡ್ ಉದಾಹರಣೆಗಳು ಮತ್ತು ಕಾರ್ಯಯೋಜನೆಗಳನ್ನು ಒಳಗೊಂಡಿವೆ
- ಬಹು ಅನುಷ್ಠಾನಗಳು: Python, TypeScript ಮತ್ತು ಕೆಲವೊಮ್ಮೆ .NET ಉದಾಹರಣೆಗಳು
- 40ಕ್ಕೂ ಹೆಚ್ಚು ಭಾಷಾ ಆವೃತ್ತಿಗಳಿರುವ ಅನುವಾದಗಳ ಡೈರೆಕ್ಟರಿ
- ಇದರ ಮೂಲಕ ಕೇಂದ್ರೀಕೃತ ಸಂರಚನೆ `.env` ಫೈಲ್ (ಬಳಸಿ `.env.copy` ಟೆಂಪ್ಲೇಟ್ ಆಗಿ)

## ಸೆಟಪ್ ಆಜ್ಞೆಗಳು

### ರೆಪೊಸಿಟರಿಯ ಆರಂಭಿಕ ಸೆಟಪ್

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### Python ಪರಿಸರದ ಸೆಟಪ್

ಹೊಸ ಪರಿಸರಗಳಿಗಾಗಿ Python 3.14.11 ಬಳಸಿ. Python 3.12 ಕನಿಷ್ಠ ಬೆಂಬಲಿತ ಆವೃತ್ತಿಯಾಗಿದೆ.
ಪಾಠಗಳಿಗಾಗಿ ತಮ್ಮದೇ ಆದ requirements ಫೈಲ್ ಹೊಂದಿರುವ ಪ್ರತ್ಯೇಕ ಪರಿಸರವನ್ನು ರಚಿಸಿ.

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

### Node.js/TypeScript ಸೆಟಪ್

```bash
# Install root-level dependencies (for documentation tooling)
npm install

# For individual lesson TypeScript examples, navigate to the specific lesson:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### Dev Container ಸೆಟಪ್ (ಶಿಫಾರಸು ಮಾಡಲಾಗಿದೆ)

ರೆಪೊಸಿಟರಿಯಲ್ಲಿ ಒಂದು `.devcontainer` GitHub Codespaces ಅಥವಾ VS Code Dev Containers ಗಾಗಿ ಸಂರಚನೆ ಇದೆ:

1. Dev Containers ವಿಸ್ತರಣೆಯೊಂದಿಗೆ ರೆಪೊಸಿಟರಿಯನ್ನು GitHub Codespaces ಅಥವಾ VS Codeನಲ್ಲಿ ತೆರೆಯಿರಿ
2. Dev Container ಸ್ವಯಂಚಾಲಿತವಾಗಿ:
   - ಇಲ್ಲಿಂದ Python ಅವಲಂಬನೆಗಳನ್ನು ಸ್ಥಾಪಿಸುತ್ತದೆ `requirements.txt`
   - ಪೋಸ್ಟ್-ಕ್ರಿಯೇಟ್ ಸ್ಕ್ರಿಪ್ಟ್ ಅನ್ನು ಚಲಾಯಿಸುತ್ತದೆ (`.devcontainer/post-create.sh`)
   - Jupyter ಕರ್ನಲ್ ಅನ್ನು ಸೆಟಪ್ ಮಾಡುತ್ತದೆ

## ಅಭಿವೃದ್ಧಿ ಕಾರ್ಯಪ್ರವಾಹ

### ಪರಿಸರ ಚರಗಳು

API ಪ್ರವೇಶ ಅಗತ್ಯವಿರುವ ಎಲ್ಲಾ ಪಾಠಗಳು ಇಲ್ಲಿ ವ್ಯಾಖ್ಯಾನಿಸಿರುವ ಪರಿಸರ ಚರಗಳನ್ನು ಬಳಸುತ್ತವೆ `.env`:

- `OPENAI_API_KEY` - OpenAI API ಗಾಗಿ
- `AZURE_OPENAI_API_KEY` - Microsoft Foundry ನಲ್ಲಿನ Azure OpenAI ಗಾಗಿ (Azure OpenAI Service ಈಗ Microsoft Foundry ನ ಭಾಗವಾಗಿದೆ: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - Azure OpenAI ಎಂಡ್‌ಪಾಯಿಂಟ್ URL (Foundry ಸಂಪನ್ಮೂಲ ಎಂಡ್‌ಪಾಯಿಂಟ್)
- `AZURE_OPENAI_DEPLOYMENT` - ಚಾಟ್ ಪೂರ್ಣಗೊಳಿಸುವಿಕೆ ಮಾದರಿ ನಿಯೋಜನೆಯ ಹೆಸರು (ಕೋರ್ಸ್‌ನ ಡೀಫಾಲ್ಟ್: `gpt-5-mini`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - ಎಂಬೆಡಿಂಗ್‌ಗಳ ಮಾದರಿ ನಿಯೋಜನೆಯ ಹೆಸರು (ಕೋರ್ಸ್‌ನ ಡೀಫಾಲ್ಟ್: `text-embedding-3-small`)
- `AZURE_OPENAI_API_VERSION` - API ಆವೃತ್ತಿ (ಡೀಫಾಲ್ಟ್: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Hugging Face ಮಾದರಿಗಳಿಗಾಗಿ
- `AZURE_INFERENCE_ENDPOINT` - Microsoft Foundry ಸಂಪನ್ಮೂಲದ ಮೂಲ URL (ಉದಾ. `https://<resource-name>.services.ai.azure.com`ಇಲ್ಲದ `/models` ಪ್ರತ್ಯಯ) ಬಹು-ಪೂರೈಕೆದಾರರ ಮಾದರಿ ಕ್ಯಾಟಲಾಗ್‌ಗಾಗಿ; ಮಾದರಿಗಳು ಸೇರಿಸುತ್ತವೆ `/openai/v1/` ಮತ್ತು ಬಳಸುತ್ತವೆ `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - Microsoft Foundry Models API ಕೀ (ನಿವೃತ್ತಿಗೊಳಿಸಲಾದದನ್ನು ಬದಲಿಸುತ್ತದೆ `GITHUB_TOKEN`)
- `AZURE_INFERENCE_CHAT_MODEL` - ತಾರ್ಕಿಕ ಚಿಂತನೆ ಮಾಡದ ಮಾದರಿ (ಉದಾ. `Llama-3.3-70B-Instruct`) ಬಳಸುವ `temperature` ಉದಾಹರಣೆಗಳು, ಏಕೆಂದರೆ ತಾರ್ಕಿಕ ಚಿಂತನೆಯ ಮಾದರಿಗಳು ಸ್ಯಾಂಪ್ಲಿಂಗ್ ನಿಯಂತ್ರಣಗಳನ್ನು ಬೆಂಬಲಿಸುವುದಿಲ್ಲ

### ಮಾದರಿಗಳ ಬಳಕೆಯ ನಿಯಮಗಳು (ಮುಖ್ಯ)

- **ಡೀಫಾಲ್ಟ್ chat ಮಾದರಿ `gpt-5-mini`** - ಪ್ರಸ್ತುತ, ಸ್ಥಗಿತಗೊಳಿಸದ **reasoning** ಮಾದರಿ. 2026ರ ವೇಳೆಗೆ, ಹಳೆಯ temperature-ಸಾಮರ್ಥ್ಯವಿರುವ "mini" ಮಾದರಿಗಳು (`gpt-4o-mini`, `gpt-4.1-mini`) ಆಗಿವೆ *ಸ್ಥಗಿತಗೊಳ್ಳುತ್ತಿವೆ*, ಆದ್ದರಿಂದ ಪಠ್ಯಕ್ರಮವು GPT-5 ಕುಟುಂಬವನ್ನು ಪ್ರಮಾಣಿತವಾಗಿ ಬಳಸುತ್ತದೆ.
- **Reasoning ಮಾದರಿಗಳು ತಿರಸ್ಕರಿಸುತ್ತವೆ `temperature` ಮತ್ತು `top_p`**, ಮತ್ತು ಬಳಸುತ್ತವೆ `max_output_tokens` (Responses API) / `max_completion_tokens` (chat completions) ಬದಲಿಗೆ `max_tokens`. ಇದನ್ನು **ಮಾಡಬೇಡಿ** ಸೇರಿಸಲು `temperature`/`top_p`/`max_tokens` ಇದನ್ನು ಕರೆಸುವ ಉದಾಹರಣೆಗಳಿಗೆ `gpt-5-mini`.
- **ಪ್ರದರ್ಶಿಸಲು `temperature`**, ಉದಾಹರಣೆಗಳು ಒಂದು **Llama** ಮಾದರಿಯನ್ನು ಬಳಸುತ್ತವೆ (`Llama-3.3-70B-Instruct`) Microsoft Foundry Models ಎಂಡ್‌ಪಾಯಿಂಟ್ ಮೂಲಕ (`AZURE_INFERENCE_CHAT_MODEL`). sampling ಆಯ್ಕೆಗಳ ಬದಲಿಗೆ prompt engineering ಮತ್ತು reasoning ನಿಯಂತ್ರಣಗಳ ಮೂಲಕ reasoning ಮಾದರಿಗಳನ್ನು ನಿಯಂತ್ರಿಸಿ.
- **ಫೈನ್-ಟ್ಯೂನಿಂಗ್ (ಪಾಠ 18)** ಬಳಸುತ್ತದೆ `gpt-4.1-mini`: GPT-5 reinforcement fine-tuning ಅನ್ನು ಮಾತ್ರ ಬೆಂಬಲಿಸುತ್ತದೆ (RFT), supervised fine-tuning ಅನ್ನು ಅಲ್ಲ (SFT) ಅಲ್ಲಿ ತೋರಿಸಲಾಗಿದೆ.
- ಪಾಠಗಳು 20 (Mistral) ಮತ್ತು 21 (Meta) ಬಳಸುತ್ತವೆ `temperature`/`max_tokens` ಏಕೆಂದರೆ ಅವು Mistral ಮಾದರಿಗಳನ್ನು ಗುರಿಯಾಗಿಸಿವೆ/ಅವು ಇವನ್ನು ಬೆಂಬಲಿಸುತ್ತವೆ.

### Python ಉದಾಹರಣೆಗಳನ್ನು ಚಲಾಯಿಸುವುದು

```bash
# Navigate to lesson directory
cd 06-text-generation-apps/python

# Run a Python script
python aoai-app.py
```

### TypeScript ಉದಾಹರಣೆಗಳನ್ನು ಚಲಾಯಿಸುವುದು

```bash
# Navigate to TypeScript app directory
cd 06-text-generation-apps/typescript/recipe-app

# Build the TypeScript code
npm run build

# Run the application
npm start
```

### Jupyter Notebooks ಚಲಾಯಿಸುವುದು

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### ವಿವಿಧ ಪಾಠಗಳ ಪ್ರಕಾರಗಳೊಂದಿಗೆ ಕೆಲಸ ಮಾಡುವುದು

- **"Learn" ಪಾಠಗಳು**: README.md ದಸ್ತಾವೇಜು ಮತ್ತು ಪರಿಕಲ್ಪನೆಗಳ ಮೇಲೆ ಗಮನಹರಿಸುತ್ತವೆ
- **"Build" ಪಾಠಗಳು**: Python ಮತ್ತು TypeScriptನಲ್ಲಿ ಕಾರ್ಯನಿರ್ವಹಿಸುವ ಕೋಡ್ ಉದಾಹರಣೆಗಳನ್ನು ಒಳಗೊಂಡಿರುತ್ತವೆ
- ಪ್ರತಿ ಪಾಠದಲ್ಲೂ ಸಿದ್ಧಾಂತ, ಕೋಡ್ ವಿವರಣೆ ಮತ್ತು ವೀಡಿಯೊ ವಿಷಯದ ಲಿಂಕ್‌ಗಳಿರುವ README.md ಇದೆ

## ಕೋಡ್ ಶೈಲಿಯ ಮಾರ್ಗಸೂಚಿಗಳು

### Python

- ಬಳಸಿ `python-dotenv` ಪರಿಸರ ಚರಗಳ ನಿರ್ವಹಣೆಗಾಗಿ
- ಆಮದು ಮಾಡಿ `openai` API ಸಂವಹನಗಳಿಗಾಗಿ ಲೈಬ್ರರಿ
- ಬಳಸಿ `pylint` ಲಿಂಟಿಂಗ್‌ಗಾಗಿ (ಕೆಲವು ಉದಾಹರಣೆಗಳಲ್ಲಿ `# pylint: disable=all` ಸರಳತೆಗಾಗಿ ಸೇರಿಸಲಾಗಿದೆ)
- PEP 8 ಹೆಸರಿಸುವ ಸಂಪ್ರದಾಯಗಳನ್ನು ಅನುಸರಿಸಿ
- API ರುಜುವಾತುಗಳನ್ನು ಇಲ್ಲಿ ಸಂಗ್ರಹಿಸಿ `.env` ಫೈಲ್‌ನಲ್ಲಿ; ಕೋಡ್‌ನಲ್ಲಿ ಎಂದಿಗೂ ಇರಿಸಬೇಡಿ

### TypeScript

- ಬಳಸಿ `dotenv` ಪರಿಸರ ಚರಗಳಿಗಾಗಿ
- ಇದರಲ್ಲಿನ TypeScript ಸಂರಚನೆ `tsconfig.json` ಪ್ರತಿ ಅಪ್ಲಿಕೇಶನ್‌ಗೆ
- ಬಳಸಿ `openai` Azure OpenAI ಮತ್ತು Microsoft Foundry Models ಎರಡಕ್ಕೂ (ಕ್ಲೈಂಟ್ ಅನ್ನು `/openai/v1/` ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗೆ ಹೊಂದಿಸಿ). ಕರೆ ಮಾಡಿ `client.responses.create` OpenAI ಮಾದರಿಗಳಿಗೆ, ಉದಾಹರಣೆಗೆ `gpt-5-mini`; ಬಳಸಿ `client.chat.completions.create` OpenAI ಅಲ್ಲದ ಮಾದರಿಗಳಿಗೆ (ಉದಾ. Llama, Mistral) ಮತ್ತು `temperature` ಡೆಮೊಗಳಿಗಾಗಿ
- ಬಳಸಿ `nodemon` ಸ್ವಯಂ ಮರುಲೋಡ್‌ನೊಂದಿಗೆ ಅಭಿವೃದ್ಧಿಗಾಗಿ
- ಚಲಾಯಿಸುವ ಮೊದಲು ನಿರ್ಮಿಸಿ: `npm run build` ನಂತರ `npm start`

### ಸಾಮಾನ್ಯ ಸಂಪ್ರದಾಯಗಳು

- ಕೋಡ್ ಉದಾಹರಣೆಗಳನ್ನು ಸರಳವಾಗಿ ಮತ್ತು ಶೈಕ್ಷಣಿಕವಾಗಿ ಇರಿಸಿ
- ಪ್ರಮುಖ ಪರಿಕಲ್ಪನೆಗಳನ್ನು ವಿವರಿಸುವ ಕಾಮೆಂಟ್‌ಗಳನ್ನು ಸೇರಿಸಿ
- ಪ್ರತಿ ಪಾಠದ ಕೋಡ್ ಸ್ವಯಂಪೂರ್ಣವಾಗಿದ್ದು ಚಲಾಯಿಸಬಹುದಾಗಿರಲಿ
- ಏಕರೂಪದ ಹೆಸರಿಸುವಿಕೆಯನ್ನು ಬಳಸಿ: `aoai-` Azure OpenAIಗಾಗಿ ಪೂರ್ವಪ್ರತ್ಯಯ, `oai-` OpenAI APIಗಾಗಿ, `githubmodels-` Microsoft Foundry Modelsಗಾಗಿ (GitHub Models ಕಾಲದಿಂದ ಉಳಿಸಿಕೊಂಡಿರುವ ಹಳೆಯ ಪೂರ್ವಪ್ರತ್ಯಯ)

## ದಸ್ತಾವೇಜು ಮಾರ್ಗಸೂಚಿಗಳು

### Markdown ಶೈಲಿ

- ವಿವರಣಾತ್ಮಕ Markdown ಲಿಂಕ್‌ಗಳನ್ನು ಬಳಸಿ; ಲಿಂಕ್ ಪಠ್ಯವನ್ನು ಚೌಕ ಆವರಣಗಳಲ್ಲಿ ಮತ್ತು URL ಅನ್ನು ಆವರಣಗಳಲ್ಲಿ ಬರೆಯಿರಿ
- ಸಾಪೇಕ್ಷ ಲಿಂಕ್‌ಗಳು ಇದರಿಂದ ಆರಂಭವಾಗಬೇಕು `./` ಅಥವಾ `../`
- Microsoft ಡೊಮೇನ್‌ಗಳಿಗೆ ಇರುವ ಎಲ್ಲಾ ಲಿಂಕ್‌ಗಳಲ್ಲಿ ಈ ಟ್ರ್ಯಾಕಿಂಗ್ ID ಇರಬೇಕು: `?WT.mc_id=academic-105485-koreyst`
- ರಚಿಸಲಾದ `translations/` ಡೈರೆಕ್ಟರಿಗೆ ಇರುವ ಲಿಂಕ್‌ಗಳಿಗೆ ಟ್ರ್ಯಾಕಿಂಗ್ IDಗಳ ಅಗತ್ಯವಿಲ್ಲ; ಅವುಗಳ ಗುರಿ ಫೈಲ್‌ಗಳು ಇನ್ನೂ ಅಸ್ತಿತ್ವದಲ್ಲಿರಬೇಕು
- URLಗಳಲ್ಲಿ ದೇಶ-ನಿರ್ದಿಷ್ಟ ಲೊಕೇಲ್‌ಗಳನ್ನು ಬಳಸಬೇಡಿ (ತಪ್ಪಿಸಿ `/en-us/`)
- ಚಿತ್ರಗಳನ್ನು `./images` ಫೋಲ್ಡರ್‌ನಲ್ಲಿ ವಿವರಣಾತ್ಮಕ ಹೆಸರುಗಳೊಂದಿಗೆ ಸಂಗ್ರಹಿಸಿ
- ಫೈಲ್ ಹೆಸರುಗಳಲ್ಲಿ ಇಂಗ್ಲಿಷ್ ಅಕ್ಷರಗಳು, ಸಂಖ್ಯೆಗಳು ಮತ್ತು ಹೈಫನ್‌ಗಳನ್ನು ಬಳಸಿ

### ಅನುವಾದ ಬೆಂಬಲ

- ಸ್ವಯಂಚಾಲಿತ GitHub Actions ಮೂಲಕ ರೆಪೊಸಿಟರಿ 40ಕ್ಕೂ ಹೆಚ್ಚು ಭಾಷೆಗಳನ್ನು ಬೆಂಬಲಿಸುತ್ತದೆ
- ಅನುವಾದಗಳನ್ನು ಇಲ್ಲಿ ಸಂಗ್ರಹಿಸಲಾಗುತ್ತದೆ `translations/` ಡೈರೆಕ್ಟರಿಯಲ್ಲಿ
- ಅಪೂರ್ಣ ಅನುವಾದಗಳನ್ನು ಸಲ್ಲಿಸಬೇಡಿ
- ಯಂತ್ರಾನುವಾದಗಳನ್ನು ಸ್ವೀಕರಿಸಲಾಗುವುದಿಲ್ಲ
- ಅನುವಾದಿತ ಚಿತ್ರಗಳನ್ನು ಇಲ್ಲಿ ಸಂಗ್ರಹಿಸಲಾಗುತ್ತದೆ `translated_images/` ಡೈರೆಕ್ಟರಿಯಲ್ಲಿ

## ಪರೀಕ್ಷೆ ಮತ್ತು ಪರಿಶೀಲನೆ

### ಸಲ್ಲಿಸುವ ಮುನ್ನದ ಪರಿಶೀಲನೆಗಳು

ಈ ರೆಪೊಸಿಟರಿಯ ಪರಿಶೀಲನೆಗೆ GitHub Actions ಬಳಸಲಾಗುತ್ತದೆ. PRಗಳನ್ನು ಸಲ್ಲಿಸುವ ಮೊದಲು:

1. **Markdown ಲಿಂಕ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸಿ**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **ಹಸ್ತಚಾಲಿತ ಪರೀಕ್ಷೆ**:
   - Python ಉದಾಹರಣೆಗಳನ್ನು ಪರೀಕ್ಷಿಸಿ: venv ಸಕ್ರಿಯಗೊಳಿಸಿ ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳನ್ನು ಚಲಾಯಿಸಿ
   - TypeScript ಉದಾಹರಣೆಗಳನ್ನು ಪರೀಕ್ಷಿಸಿ: `npm install`, `npm run build`, `npm start`
   - ಪರಿಸರ ಚರಗಳನ್ನು ಸರಿಯಾಗಿ ಸಂರಚಿಸಿರುವುದನ್ನು ಪರಿಶೀಲಿಸಿ
   - ಕೋಡ್ ಉದಾಹರಣೆಗಳೊಂದಿಗೆ API ಕೀಗಳು ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತಿವೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸಿ

3. **ಕೋಡ್ ಉದಾಹರಣೆಗಳು**:
   - ಎಲ್ಲಾ ಕೋಡ್ ದೋಷವಿಲ್ಲದೆ ಚಲಿಸುವುದನ್ನು ಖಚಿತಪಡಿಸಿ
   - ಅನ್ವಯಿಸುವಲ್ಲಿ Azure OpenAI ಮತ್ತು OpenAI API ಎರಡರಲ್ಲೂ ಪರೀಕ್ಷಿಸಿ
   - ಬೆಂಬಲವಿರುವಲ್ಲಿ ಉದಾಹರಣೆಗಳು Microsoft Foundry Models ಜೊತೆಗೆ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತವೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸಿ

### ಸ್ವಯಂಚಾಲಿತ ಪರೀಕ್ಷೆಗಳು

ರೆಪೊಸಿಟರಿಯ ಮೂಲ ಡೈರೆಕ್ಟರಿಯಿಂದ ಹಂಚಿಕೆಯ ಯುಟಿಲಿಟಿ ಪರೀಕ್ಷೆಗಳು ಮತ್ತು ವೈಜ್ಞಾನಿಕ ಮಾದರಿ ರಿಗ್ರೆಶನ್ ಪರಿಶೀಲನೆಗಳನ್ನು ನಡೆಸಿ:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

ವೈಜ್ಞಾನಿಕ ಪರಿಶೀಲನೆಗಳು ನೈಜ ಸಂಖ್ಯಾತ್ಮಕ ಲೈಬ್ರರಿಗಳು ಮತ್ತು ಕೃತಕ
ಪೂರೈಕೆದಾರರ ಪ್ರತಿಕ್ರಿಯೆಗಳೊಂದಿಗೆ ನೋಟ್‌ಬುಕ್ ಕೋಡ್ ಅನ್ನು ಚಲಾಯಿಸುತ್ತವೆ. ಅವು ಲೈವ್ ಮಾದರಿಗಳ ಲಭ್ಯತೆ, ರುಜುವಾತುಗಳು ಅಥವಾ
ಸೇವೆಯ ವರ್ತನೆಯನ್ನು ಪರಿಶೀಲಿಸುವುದಿಲ್ಲ. ಲೈವ್ ಪೂರೈಕೆದಾರರ ಪರಿಶೀಲನೆಗಳನ್ನು ಪ್ರತ್ಯೇಕವಾಗಿ ಇರಿಸಿ ಮತ್ತು ಅವುಗಳ ರಹಸ್ಯಗಳನ್ನು ಎಂದಿಗೂ ಕಮಿಟ್ ಮಾಡಬೇಡಿ.

## Pull Request ಮಾರ್ಗಸೂಚಿಗಳು

### ಸಲ್ಲಿಸುವ ಮೊದಲು

1. ಅನ್ವಯಿಸುವಲ್ಲಿ Python ಮತ್ತು TypeScript ಎರಡರಲ್ಲೂ ಕೋಡ್ ಬದಲಾವಣೆಗಳನ್ನು ಪರೀಕ್ಷಿಸಿ
2. Markdown ಪರಿಶೀಲನೆ ಚಲಾಯಿಸಿ (PR ಬಂದಾಗ ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಆರಂಭವಾಗುತ್ತದೆ)
3. ಎಲ್ಲಾ Microsoft URLಗಳಲ್ಲಿ ಟ್ರ್ಯಾಕಿಂಗ್ IDಗಳಿರುವುದನ್ನು ಖಚಿತಪಡಿಸಿ
4. ಸಾಪೇಕ್ಷ ಲಿಂಕ್‌ಗಳು ಮಾನ್ಯವಾಗಿವೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸಿ
5. ಚಿತ್ರಗಳನ್ನು ಸರಿಯಾಗಿ ಉಲ್ಲೇಖಿಸಿರುವುದನ್ನು ಖಚಿತಪಡಿಸಿ

### PR ಶೀರ್ಷಿಕೆಯ ಸ್ವರೂಪ

- ವಿವರಣಾತ್ಮಕ ಶೀರ್ಷಿಕೆಗಳನ್ನು ಬಳಸಿ: `[Lesson 06] Fix Python example typo` ಅಥವಾ `Update README for lesson 08`
- ಅನ್ವಯಿಸುವಲ್ಲಿ issue ಸಂಖ್ಯೆಗಳನ್ನು ಉಲ್ಲೇಖಿಸಿ: `Fixes #123`

### PR ವಿವರಣೆ

- ಏನು ಮತ್ತು ಏಕೆ ಬದಲಾಯಿಸಲಾಗಿದೆ ಎಂಬುದನ್ನು ವಿವರಿಸಿ
- ಸಂಬಂಧಿತ issueಗಳಿಗೆ ಲಿಂಕ್ ಮಾಡಿ
- ಕೋಡ್ ಬದಲಾವಣೆಗಳಿಗಾಗಿ ಯಾವ ಉದಾಹರಣೆಗಳನ್ನು ಪರೀಕ್ಷಿಸಲಾಗಿದೆ ಎಂಬುದನ್ನು ತಿಳಿಸಿ
- ಅನುವಾದ PRಗಳಿಗಾಗಿ, ಸಂಪೂರ್ಣ ಅನುವಾದದ ಎಲ್ಲ ಫೈಲ್‌ಗಳನ್ನು ಸೇರಿಸಿ

### ಕೊಡುಗೆ ನೀಡುವ ಅಗತ್ಯಗಳು

- Microsoft CLAಗೆ ಸಹಿ ಮಾಡಿ (ಮೊದಲ PR ಸಲ್ಲಿಸಿದಾಗ ಸ್ವಯಂಚಾಲಿತವಾಗಿ ನಡೆಯುತ್ತದೆ)
- ಬದಲಾವಣೆ ಮಾಡುವ ಮೊದಲು ರೆಪೊಸಿಟರಿಯನ್ನು ನಿಮ್ಮ ಖಾತೆಗೆ ಫೋರ್ಕ್ ಮಾಡಿ
- ಪ್ರತಿ ತಾರ್ಕಿಕ ಬದಲಾವಣೆಗೆ ಒಂದು PR (ಸಂಬಂಧವಿಲ್ಲದ ತಿದ್ದುಪಡಿಗಳನ್ನು ಒಟ್ಟುಗೂಡಿಸಬೇಡಿ)
- ಸಾಧ್ಯವಾದಾಗ PRಗಳನ್ನು ನಿರ್ದಿಷ್ಟ ವಿಷಯಕ್ಕೆ ಸೀಮಿತವಾಗಿ ಮತ್ತು ಚಿಕ್ಕದಾಗಿ ಇರಿಸಿ

## ಸಾಮಾನ್ಯ ಕಾರ್ಯಪ್ರವಾಹಗಳು

### ಹೊಸ ಕೋಡ್ ಉದಾಹರಣೆ ಸೇರಿಸುವುದು

1. ಸೂಕ್ತವಾದ ಪಾಠದ ಡೈರೆಕ್ಟರಿಗೆ ಹೋಗಿ
2. ಇದರಲ್ಲಿ ಉದಾಹರಣೆಯನ್ನು ರಚಿಸಿ `python/` ಅಥವಾ `typescript/` ಉಪ ಡೈರೆಕ್ಟರಿ
3. ಹೆಸರಿಸುವ ಸಂಪ್ರದಾಯವನ್ನು ಅನುಸರಿಸಿ: `{provider}-{example-name}.{py|ts|js}`
4. ನಿಜವಾದ API ರುಜುವಾತುಗಳೊಂದಿಗೆ ಪರೀಕ್ಷಿಸಿ
5. ಯಾವುದೇ ಹೊಸ ಪರಿಸರ ಚರಗಳನ್ನು ಪಾಠದ READMEಯಲ್ಲಿ ದಾಖಲಿಸಿ

### ದಸ್ತಾವೇಜನ್ನು ನವೀಕರಿಸುವುದು

1. ಪಾಠದ ಡೈರೆಕ್ಟರಿಯಲ್ಲಿರುವ README.md ಅನ್ನು ಸಂಪಾದಿಸಿ
2. Markdown ಮಾರ್ಗಸೂಚಿಗಳನ್ನು ಅನುಸರಿಸಿ (ಟ್ರ್ಯಾಕಿಂಗ್ IDಗಳು, ಸಾಪೇಕ್ಷ ಲಿಂಕ್‌ಗಳು)
3. ಅನುವಾದಗಳನ್ನು ನವೀಕರಿಸುವ ಕೆಲಸವನ್ನು GitHub Actions ನಿರ್ವಹಿಸುತ್ತದೆ (ಕೈಯಾರೆ ಸಂಪಾದಿಸಬೇಡಿ)
4. ಎಲ್ಲಾ ಲಿಂಕ್‌ಗಳು ಮಾನ್ಯವಾಗಿವೆಯೇ ಎಂದು ಪರೀಕ್ಷಿಸಿ

### Dev Containers ಜೊತೆಗೆ ಕೆಲಸ ಮಾಡುವುದು

1. ರೆಪೊಸಿಟರಿಯಲ್ಲಿ ಇವು ಸೇರಿವೆ `.devcontainer/devcontainer.json`
2. ರಚನೆಯ ನಂತರದ ಸ್ಕ್ರಿಪ್ಟ್ Python ಅವಲಂಬನೆಗಳನ್ನು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಸ್ಥಾಪಿಸುತ್ತದೆ
3. Python ಮತ್ತು Jupyter ವಿಸ್ತರಣೆಗಳನ್ನು ಪೂರ್ವ-ಸಂರಚಿಸಲಾಗಿದೆ
4. ಪರಿಸರವು ಇದನ್ನು ಆಧರಿಸಿದೆ `mcr.microsoft.com/devcontainers/universal:2.13`, Python ವೈಶಿಷ್ಟ್ಯದಿಂದ ಆಯ್ಕೆಮಾಡಲಾದ Python 3.14.11 ಜೊತೆಗೆ

## ನಿಯೋಜನೆ ಮತ್ತು ಪ್ರಕಟಣೆ

ಇದು ಕಲಿಕಾ ರೆಪೊಸಿಟರಿ — ನಿಯೋಜನೆ ಪ್ರಕ್ರಿಯೆ ಇಲ್ಲ. ಪಠ್ಯಕ್ರಮವನ್ನು ಇವು ಬಳಸುತ್ತವೆ:

1. **GitHub ರೆಪೊಸಿಟರಿ**: ಕೋಡ್ ಮತ್ತು ದಸ್ತಾವೇಜುಗಳಿಗೆ ನೇರ ಪ್ರವೇಶ
2. **GitHub Codespaces**: ಮುಂಚಿತವಾಗಿ ಸಂರಚಿಸಿದ ಸೆಟಪ್‌ನೊಂದಿಗೆ ತಕ್ಷಣದ ಅಭಿವೃದ್ಧಿ ಪರಿಸರ
3. **Microsoft Learn**: ವಿಷಯವನ್ನು ಅಧಿಕೃತ ಕಲಿಕಾ ವೇದಿಕೆಗೆ ಸಿಂಡಿಕೇಟ್ ಮಾಡಬಹುದು
4. **docsify**: Markdownನಿಂದ ನಿರ್ಮಿಸಿದ ದಸ್ತಾವೇಜು ವೆಬ್‌ಸೈಟ್ (ನೋಡಿ `docsifytopdf.js` ಮತ್ತು `package.json`)

### ದಸ್ತಾವೇಜು ವೆಬ್‌ಸೈಟ್ ನಿರ್ಮಿಸುವುದು

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## ದೋಷನಿವಾರಣೆ

### ಸಾಮಾನ್ಯ ಸಮಸ್ಯೆಗಳು

**Python ಆಮದು ದೋಷಗಳು**:
- ವರ್ಚುವಲ್ ಪರಿಸರವನ್ನು ಸಕ್ರಿಯಗೊಳಿಸಿರುವುದನ್ನು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ
- ಚಲಾಯಿಸಿ `pip install -r requirements.txt`
- Python ಆವೃತ್ತಿ 3.12 ಅಥವಾ ನಂತರದದ್ದೇ ಎಂದು ಪರಿಶೀಲಿಸಿ (3.14.11 ಶಿಫಾರಸು ಮಾಡಲಾಗಿದೆ)

**TypeScript ಬಿಲ್ಡ್ ದೋಷಗಳು**:
- ಚಲಾಯಿಸಿ `npm install` ನಿರ್ದಿಷ್ಟ ಅಪ್ಲಿಕೇಶನ್ ಡೈರೆಕ್ಟರಿಯಲ್ಲಿ
- Node.js ಆವೃತ್ತಿ ಹೊಂದಿಕೆಯಾಗಿದೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸಿ
- ಅಳಿಸಿ `node_modules` ಮತ್ತು ಅಗತ್ಯವಿದ್ದರೆ ಮರುಸ್ಥಾಪಿಸಿ

**API ದೃಢೀಕರಣ ದೋಷಗಳು**:
- ಪರಿಶೀಲಿಸಿ `.env` ಫೈಲ್ ಇದೆ ಮತ್ತು ಅದರಲ್ಲಿ ಸರಿಯಾದ ಮೌಲ್ಯಗಳಿವೆ ಎಂದು
- API ಕೀಗಳು ಮಾನ್ಯವಾಗಿವೆ ಮತ್ತು ಅವಧಿ ಮೀರಿಲ್ಲ ಎಂದು ಪರಿಶೀಲಿಸಿ
- ನಿಮ್ಮ ಪ್ರದೇಶಕ್ಕೆ ಎಂಡ್‌ಪಾಯಿಂಟ್ URLಗಳು ಸರಿಯಾಗಿವೆಯೇ ಎಂದು ಖಚಿತಪಡಿಸಿ

**ಪರಿಸರ ಚರಗಳು ಕಾಣೆಯಾಗಿವೆ**:
- ನಕಲಿಸಿ `.env.copy` ಗೆ `.env`
- ನೀವು ಕೆಲಸ ಮಾಡುತ್ತಿರುವ ಪಾಠಕ್ಕೆ ಅಗತ್ಯವಿರುವ ಎಲ್ಲಾ ಮೌಲ್ಯಗಳನ್ನು ಭರ್ತಿ ಮಾಡಿ
- ನವೀಕರಿಸಿದ ನಂತರ ನಿಮ್ಮ ಅಪ್ಲಿಕೇಶನ್ ಅನ್ನು ಮರುಪ್ರಾರಂಭಿಸಿ `.env`

## ಹೆಚ್ಚುವರಿ ಸಂಪನ್ಮೂಲಗಳು

- [ಕೋರ್ಸ್ ಸೆಟಪ್ ಮಾರ್ಗದರ್ಶಿ](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [ಕೊಡುಗೆ ನೀಡುವ ಮಾರ್ಗಸೂಚಿಗಳು](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [ನಡವಳಿಕೆ ಸಂಹಿತೆ](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [ಭದ್ರತಾ ನೀತಿ](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Azure AI Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [ಸುಧಾರಿತ ಕೋಡ್ ಮಾದರಿಗಳ ಸಂಗ್ರಹ](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## ಯೋಜನೆಗೆ ಸಂಬಂಧಿಸಿದ ಟಿಪ್ಪಣಿಗಳು

- ಇದು ಒಂದು **ಶೈಕ್ಷಣಿಕ ರೆಪೊಸಿಟರಿ** ಉತ್ಪಾದನಾ ಕೋಡ್‌ಗಿಂತ ಕಲಿಕೆಯ ಮೇಲೆ ಗಮನಹರಿಸಿದೆ
- ಪರಿಕಲ್ಪನೆಗಳನ್ನು ಕಲಿಸುವುದರ ಮೇಲೆ ಗಮನಹರಿಸಲು ಉದಾಹರಣೆಗಳನ್ನು ಉದ್ದೇಶಪೂರ್ವಕವಾಗಿ ಸರಳವಾಗಿರಿಸಲಾಗಿದೆ
- ಕೋಡ್ ಗುಣಮಟ್ಟ ಮತ್ತು ಕಲಿಕೆಗೆ ಬೇಕಾದ ಸ್ಪಷ್ಟತೆಯ ನಡುವೆ ಸಮತೋಲನ ಕಾಯ್ದುಕೊಳ್ಳಲಾಗಿದೆ
- ಪ್ರತಿ ಪಾಠವೂ ಸ್ವಯಂಪೂರ್ಣವಾಗಿದ್ದು ಸ್ವತಂತ್ರವಾಗಿ ಪೂರ್ಣಗೊಳಿಸಬಹುದು
- ರೆಪೊಸಿಟರಿ ಅನೇಕ API ಪೂರೈಕೆದಾರರನ್ನು ಬೆಂಬಲಿಸುತ್ತದೆ: Azure OpenAI, OpenAI, Microsoft Foundry Models ಮತ್ತು Foundry Local, Ollama ಮುಂತಾದ ಆಫ್‌ಲೈನ್ ಪೂರೈಕೆದಾರರು
- ವಿಷಯವು ಬಹುಭಾಷೆಯಲ್ಲಿದ್ದು ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದ ಕಾರ್ಯಪ್ರವಾಹಗಳನ್ನು ಹೊಂದಿದೆ
- ಪ್ರಶ್ನೆಗಳು ಮತ್ತು ಬೆಂಬಲಕ್ಕಾಗಿ Discordನಲ್ಲಿ ಸಕ್ರಿಯ ಸಮುದಾಯವಿದೆ

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->