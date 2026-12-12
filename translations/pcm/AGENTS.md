# AGENTS.md

## Project Overview

Dis repository get complete curriculum wey get 21 lessons, wey dey teach Generative AI fundamentals and how to develop applications. Dem design di course for beginners, and e cover everything from basic concepts reach how to build applications wey ready for production.

**Key Technologies:**
- Python 3.12+ (Dem recommend Python 3.14.11) wey use these libraries: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript with Node.js and libraries: `openai` (Azure OpenAI and Microsoft Foundry Models, both through di `/openai/v1/` endpoint)
- Di beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK stop to dey supported on 2026-08-26; no use am - use di `openai` SDK against di Foundry `/openai/v1/` endpoint instead
- Azure OpenAI Service, OpenAI API, and Microsoft Foundry Models (GitHub Models stop to dey supported for end of July 2026)
- Jupyter Notebooks for interactive learning
- Dev Containers for development environment wey dey consistent

**Repository Structure:**
- 21 lesson folders wey get numbers (00-21) wey contain READMEs, code examples, and assignments
- Different implementations: Python, TypeScript, and sometimes .NET examples
- Translations folder wey get versions for over 40 languages
- Configuration wey dey one place through `.env` file (use `.env.copy` as template)

## Setup Commands

### How to Set Up Repository at First

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### How to Set Up Python Environment

Use Python 3.14.11 for new environments. Python 3.12 na di oldest version wey dem support.
Create separate environment for lessons wey get their own requirements file.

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

### Node.js/How to Set Up TypeScript

```bash
# Install root-level dependencies (for documentation tooling)
npm install

# For individual lesson TypeScript examples, navigate to the specific lesson:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### How to Set Up Dev Container (Dem recommend am)

Di repository include `.devcontainer` configuration for GitHub Codespaces or VS Code Dev Containers:

1. Open repository for GitHub Codespaces or VS Code wey get Dev Containers extension
2. Dev Container go automatically:
   - Install Python dependencies from `requirements.txt`
   - Run post-create script (`.devcontainer/post-create.sh`)
   - Set up Jupyter kernel

## Development Workflow

### Environment Variables

All lessons wey need API access dey use environment variables wey dem define for `.env`:

- `OPENAI_API_KEY` - For OpenAI API
- `AZURE_OPENAI_API_KEY` - For Azure OpenAI inside Microsoft Foundry (Azure OpenAI Service don become part of Microsoft Foundry now: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - Azure OpenAI endpoint URL (Foundry resource endpoint)
- `AZURE_OPENAI_DEPLOYMENT` - Chat completion model deployment name (course default: `gpt-5-mini`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Embeddings model deployment name (course default: `text-embedding-3-small`)
- `AZURE_OPENAI_API_VERSION` - API version (default: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - For Hugging Face models
- `AZURE_INFERENCE_ENDPOINT` - Microsoft Foundry resource base URL (for example `https://<resource-name>.services.ai.azure.com`, no `/models` suffix) for di multi-provider model catalog; samples add `/openai/v1/` and use di `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - Microsoft Foundry Models API key (e replace di one wey stop to dey supported `GITHUB_TOKEN`)
- `AZURE_INFERENCE_CHAT_MODEL` - Model wey no dey use reasoning (for example `Llama-3.3-70B-Instruct`) wey di `temperature` examples dey use, because reasoning models no support sampling controls

### Model conventions (important)

- **Default chat model na `gpt-5-mini`** - current model wey no dey deprecated, and na **reasoning** model. As of 2026, di old "mini" models wey support temperature (`gpt-4o-mini`, `gpt-4.1-mini`) dey *deprecated*, so di curriculum dey standardize on di GPT-5 family.
- **Reasoning models no accept `temperature` and `top_p`**, and dem dey use `max_output_tokens` (Responses API) / `max_completion_tokens` (chat completions) instead of `max_tokens`. No **add** to samples wey dey call `temperature`/`top_p`/`max_tokens` To show how `gpt-5-mini`.
- **samples dey use `temperature`**, Llama **model** through Microsoft Foundry Models endpoint (`Llama-3.3-70B-Instruct`) . Use prompt engineering + reasoning controls to guide reasoning models, instead of sampling knobs. (`AZURE_INFERENCE_CHAT_MODEL`)Fine-tuning
- **lesson 18 (dey keep)** : na only reinforcement fine-tuning GPT-5 support `gpt-4.1-mini`RFT (, e no support supervised fine-tuning)SFT (wey dem show there.) Lessons 20
- Mistral (and 21) Meta (dey keep) because dem dey target Mistral `temperature`/`max_tokens` and Llama models, wey support dem./How to Run Python Examples

### How to Run TypeScript Examples

```bash
# Navigate to lesson directory
cd 06-text-generation-apps/python

# Run a Python script
python aoai-app.py
```

### How to Run Jupyter Notebooks

```bash
# Navigate to TypeScript app directory
cd 06-text-generation-apps/typescript/recipe-app

# Build the TypeScript code
npm run build

# Run the application
npm start
```

### How to Work with Different Lesson Types

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### Learn" lessons

- **"Focus on README.md documentation and concepts**: Build" lessons
- **"Include working code examples for Python and TypeScript**: Each lesson get README.md wey get theory, code explanation, and links to video content
- Code Style Guidelines

## Python

### Use

- for managing environment variables `python-dotenv` Import
- library for API interactions `openai` Use
- for linting `pylint` some examples get (for simplicity `# pylint: disable=all` Follow PEP 8 naming conventions)
- Keep API credentials inside
- file, no put dem inside code `.env` TypeScript

### Use

- package for environment variables `dotenv` TypeScript configuration inside
- for each app `tsconfig.json` Use di
- package for both Azure OpenAI and Microsoft Foundry Models `openai` point di client to di (endpoint `/openai/v1/` . Call)for OpenAI models like `client.responses.create` ; use `gpt-5-mini`for models wey no be OpenAI `client.chat.completions.create` for example Llama, Mistral (and for di) demos `temperature` Use
- for development wey dey auto-reload `nodemon` Build before you run:
- then `npm run build` General Conventions `npm start`

### Make code examples simple and useful for learning

- Add comments wey explain important concepts
- Code for each lesson suppose dey self-contained and fit run
- Use naming wey dey consistent:
- prefix for Azure OpenAI, `aoai-` for OpenAI API, `oai-` for Microsoft Foundry Models `githubmodels-` na old prefix wey dem keep from di GitHub Models time (Documentation Guidelines)

## Markdown Style

### Use links for Markdown wey describe wetin dem link to, with link text inside square brackets and URL inside parentheses

- Relative links must start with
- or `./` All links to Microsoft domains must get tracking ID: `../`
- Links wey go inside di generated `?WT.mc_id=academic-105485-koreyst`
- directory no need tracking IDs; but di files dem dey point to must still dey `translations/` No use country-specific locales for URLs
- avoid (Images dey inside `/en-us/`)
- folder, and dem get names wey describe dem `./images` Use English letters, numbers, and dashes for file names
- Translation Support

### Repository support over 40 languages through automated GitHub Actions

- Translations dey inside
- directory `translations/` No submit translations wey no complete
- Dem no accept machine translations
- Translated images dey inside
- directory `translated_images/` Testing and Validation

## Checks Before You Submit

### Dis repository dey use GitHub Actions for validation. Before you submit PRs:

Check Markdown Links

1. **Manual Testing**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **Test Python examples: Activate venv and run scripts**:
   - Test TypeScript examples:
   - Check say environment variables dey set up correctly `npm install`, `npm run build`, `npm start`
   - Check say API keys dey work with di code examples
   - Code Examples

3. **Make sure all code dey run without errors**:
   - Test with both Azure OpenAI and OpenAI API where e apply
   - Check say examples dey work with Microsoft Foundry Models where dem support am
   - Automated Tests

### Run di shared utility tests and scientific sample regression checks from di repository root:

Di scientific checks dey run notebook code with real numerical libraries and synthetic

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

provider responses. Dem no dey check whether live models dey available, credentials, or
how service dey work. Keep checks for live providers separate and no ever commit their secrets.
Pull Request Guidelines

## Before You Submit

### Test code changes for both Python and TypeScript where e apply

1. Run Markdown validation
2. dem go run am automatically when person open PR (Make sure all Microsoft URLs get tracking IDs)
3. Check say relative links dey valid
4. Check say dem reference images correctly
5. PR Title Format

### Use titles wey describe wetin change:

- or `[Lesson 06] Fix Python example typo` Mention issue numbers where e apply: `Update README for lesson 08`
- PR Description `Fixes #123`

### Explain wetin change and why

- Link to related issues
- For code changes, talk which examples you test
- For translation PRs, include all files so di translation complete
- Contribution Requirements

### Sign Microsoft CLA

- e go happen automatically for your first PR (Fork repository to your account before you make changes)
- One PR for each change wey get one purpose
- no join fixes wey no relate to each other (Make PRs focus and small where possible)
- Common Workflows

## How to Add New Code Example

### Go to di correct lesson directory

1. Create example inside
2. or `python/` subdirectory `typescript/` Follow naming convention:
3. Test with real API credentials `{provider}-{example-name}.{py|ts|js}`
4. Write any new environment variables for lesson README
5. How to Update Documentation

### Edit README.md for di lesson directory

1. Follow Markdown guidelines
2. tracking IDs, relative links (GitHub Actions dey handle translation updates)
3. no edit dem by hand (Test say all links dey valid)
4. How to Work with Dev Containers

### Repository include

1. Post-create script dey install Python dependencies automatically `.devcontainer/devcontainer.json`
2. Extensions for Python and Jupyter don already configure
3. Environment dey based on
4. , and di Python feature don select Python 3.14.11 `mcr.microsoft.com/devcontainers/universal:2.13`Deployment and Publishing

## Dis na learning repository - e no get deployment process. People dey use di curriculum through:

GitHub Repository

1. **Direct access to code and documentation**: GitHub Codespaces
2. **Dev environment wey ready immediately with setup wey don configure**: Microsoft Learn
3. **Dem fit share content to official learning platform**: docsify
4. **Documentation site wey dem build from Markdown**: see (and `docsifytopdf.js` How to Build Documentation Site `package.json`)

### Troubleshooting

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## Common Issues

### Python Import Errors

**Make sure say virtual environment dey active**:
- Run
- Check say Python version na 3.12 or newer `pip install -r requirements.txt`
- Dem recommend 3.14.11 (TypeScript Build Errors)

**Run**:
- inside di specific app directory `npm install` Check say Node.js version dey compatible
- Clear
- and install am again if e need `node_modules` API Authentication Errors

**Check say**:
- file dey and e get correct values `.env` Check say API keys dey valid and never expire
- Make sure say endpoint URLs correct for your region
- Environment Variables Wey No Dey

**Copy**:
- go to `.env.copy` Fill all values wey di lesson you dey work on require `.env`
- Restart your application after you update am
- Additional Resources `.env`

## Course Setup Guide

- [Contributing Guidelines](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Code of Conduct](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [Security Policy](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [Azure AI Discord](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Collection of Advanced Code Samples](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Project-Specific Notes](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## Dis na

- educational repository **wey focus on learning, no be production code** Examples dey simple on purpose and focus on teaching concepts
- Code quality dey balanced with clear teaching
- You fit complete each lesson by itself, without doing other lessons
- Repository support different API providers: Azure OpenAI, OpenAI, Microsoft Foundry Models, and offline providers like Foundry Local and Ollama
- The repository supports multiple API providers: Azure OpenAI, OpenAI, Microsoft Foundry Models, and offline providers such as Foundry Local and Ollama
- Content dey for different languages, with automated translation workflows
- Community wey dey active for Discord to ask questions and get support

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->