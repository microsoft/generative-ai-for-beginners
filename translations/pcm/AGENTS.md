# AGENTS.md

## Project Overview

Dis repository get full 21-lessons curriculum wey dey teach how Generative AI work plus how to develop app. Di course na for beginners and e cover everything from basic tins to how to build app wey go ready for production.

**Key Technologies:**
- Python 3.9+ wit libraries: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript wit Node.js and libraries: `openai` (Azure OpenAI and Microsoft Foundry Models, both through di `/openai/v1/` endpoint)
- Di beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK stop to dey use on 2026-08-26; no use am - use di `openai` SDK for di Foundry `/openai/v1/` endpoint instead
- Azure OpenAI Service, OpenAI API, and Microsoft Foundry Models (GitHub Models don stop for end of July 2026)
- Jupyter Notebooks for interactive learning
- Dev Containers for correct development environment

**Repository Structure:**
- 21 numbered lesson folders (00-21) wit READMEs, code samples, and assignments
- Different implementations: Python, TypeScript, and sometimes .NET examples
- Translations folder wit 40+ language versions
- Centralized configuration using `.env` file (make you use `.env.copy` as example)

## Setup Commands

### Initial Repository Setup

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### Python Environment Setup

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

### Node.js/TypeScript Setup

```bash
# Install root-level dependencies (for documentation tooling)
npm install

# For individual lesson TypeScript examples, navigate to the specific lesson:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### Dev Container Setup (Recommended)

Dis repository get `.devcontainer` config for GitHub Codespaces or VS Code Dev Containers:

1. Open repository for GitHub Codespaces or VS Code wit Dev Containers extension
2. Dev Container go automatically:
   - Install Python dependencies from `requirements.txt`
   - Run post-create script (`.devcontainer/post-create.sh`)
   - Setup Jupyter kernel

## Development Workflow

### Environment Variables

All di lessons wey need API access dey use environment variables wey dem define inside `.env`:

- `OPENAI_API_KEY` - For OpenAI API
- `AZURE_OPENAI_API_KEY` - For Azure OpenAI inside Microsoft Foundry (Azure OpenAI Service be part of Microsoft Foundry now: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - Azure OpenAI endpoint URL (Foundry resource endpoint)
- `AZURE_OPENAI_DEPLOYMENT` - Chat completion model deployment name (default for course: `gpt-5-mini`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Embeddings model deployment name (default for course: `text-embedding-3-small`)
- `AZURE_OPENAI_API_VERSION` - API version (default: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - For Hugging Face models
- `AZURE_INFERENCE_ENDPOINT` - Microsoft Foundry resource base URL (like `https://<resource-name>.services.ai.azure.com`, no `/models` suffix) for multi-provider model catalog; samples go add `/openai/v1/` and dey use `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - Microsoft Foundry Models API key (e take replace di old `GITHUB_TOKEN`)
- `AZURE_INFERENCE_CHAT_MODEL` - Na non-reasoning model (example `Llama-3.3-70B-Instruct`) wey di `temperature` samples dey use, cus reasoning models no get samping controls

### Model conventions (important)

- **Default chat model na `gpt-5-mini`** - na current, non-deprecated **reasoning** model. From 2026, di old temperature-capable "mini" models (`gpt-4o-mini`, `gpt-4.1-mini`) dey *deprecate*, so di curriculum focus on di GPT-5 family.
- **Reasoning models no go accept `temperature` and `top_p`**, and dem dey use `max_output_tokens` (Responses API) / `max_completion_tokens` (chat completions) instead of `max_tokens`. Do **not** put `temperature`/`top_p`/`max_tokens` for samples wey dey call `gpt-5-mini`.
- **To show `temperature`**, di samples go use **Llama** model (`Llama-3.3-70B-Instruct`) through Microsoft Foundry Models endpoint (`AZURE_INFERENCE_CHAT_MODEL`). Make you use prompt engineering + reasoning controls to guide reasoning models instead of samping knobs.
- **Fine-tuning (lesson 18)** still get `gpt-4.1-mini`: GPT-5 only dey support reinforcement fine-tuning (RFT), no the supervised fine-tuning (SFT) wey dem show there.
- Lessons 20 (Mistral) and 21 (Meta) still get `temperature`/`max_tokens` because dem target Mistral/Llama models wey support dem.

### Running Python Examples

```bash
# Navigate to lesson directory
cd 06-text-generation-apps/python

# Run a Python script
python aoai-app.py
```

### Running TypeScript Examples

```bash
# Navigate to TypeScript app directory
cd 06-text-generation-apps/typescript/recipe-app

# Build the TypeScript code
npm run build

# Run the application
npm start
```

### Running Jupyter Notebooks

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### Working with Different Lesson Types

- **"Learn" lessons**: Focus on README.md docs and concepts
- **"Build" lessons**: Get working code samples for Python and TypeScript
- Each lesson get README.md with theory, code walkthroughs, plus links to video content

## Code Style Guidelines

### Python

- Use `python-dotenv` to manage environment variables
- Import `openai` library for API work
- Use `pylint` for linting (some samples dey use `# pylint: disable=all` for simplicity)
- Follow PEP 8 naming rules
- Keep API credentials for `.env` file, no dey put am for code

### TypeScript

- Use `dotenv` package for environment variables
- TypeScript set up for each app dey for `tsconfig.json`
- Use `openai` package for Azure OpenAI plus Microsoft Foundry Models (point client to `/openai/v1/` endpoint). Call `client.responses.create` for OpenAI models like `gpt-5-mini`; use `client.chat.completions.create` for non-OpenAI models (e.g. Llama, Mistral) and for `temperature` demos
- Use `nodemon` for development with auto-reload
- Build before you run: `npm run build` then `npm start`

### General Conventions

- Keep code examples simple and easy to learn
- Put comments wey explain important concepts
- Each lesson code go self-contained and run well
- Use consistent naming: `aoai-` prefix for Azure OpenAI, `oai-` for OpenAI API, `githubmodels-` for Microsoft Foundry Models (legacy prefix wey still dey from GitHub Models time)

## Documentation Guidelines

### Markdown Style

- All URLs must waka inside `[text](../../url)` format wit no extra spaces
- Relative links must start wit `./` or `../`
- All links to Microsoft domain must get tracking ID: `?WT.mc_id=academic-105485-koreyst`
- No country-specific locales for URLs (avoid `/en-us/`)
- Pictures dem go dey for `./images` folder wit descriptive names
- Use English alphabets, numbers, and dashes for file names

### Translation Support

- Repository fit support 40+ languages using automated GitHub Actions
- Translations dey for `translations/` directory
- No partial translations make you submit
- Machine translations dem no dey allowed
- Translated images dey for `translated_images/` directory

## Testing and Validation

### Pre-submission Checks

Dis repository dey use GitHub Actions for validation. Before you submit PRs:

1. **Check Markdown Links**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **Manual Testing**:
   - Test Python samples: turn on venv and run scripts
   - Test TypeScript samples: `npm install`, `npm run build`, `npm start`
   - Make sure environment variables dem dey correct
   - Check say API keys dey work wit code examples

3. **Code Examples**:
   - Make sure all code run without wahala
   - Test wit both Azure OpenAI and OpenAI API wen you fit
   - Confirm samples dey work wit Microsoft Foundry Models where e fit

### No Automated Tests

Dis na education repository wey focus on tutorials and examples. No get any unit test or integration test to run. Validation na mostly:
- Manual test of code examples
- GitHub Actions for Markdown validation
- Community review for educational content

## Pull Request Guidelines

### Before Submitting

1. Test all your code changes for both Python and TypeScript when e need am
2. Run Markdown validation (e go trigger automatically on PR)
3. Confirm tracking IDs dey for all Microsoft URLs
4. Make sure relative links dey valid
5. Confirm images refer well

### PR Title Format

- Use to correct titles: `[Lesson 06] Fix Python example typo` or `Update README for lesson 08`
- Mention issue numbers wen e fit: `Fixes #123`

### PR Description

- Explain wetin you change and why
- Link to related issues
- For code changes, talk which examples you test
- For translation PRs, include all files for full translation

### Contribution Requirements

- Sign Microsoft CLA (e go happen automatically on first PR)
- Fork di repository to your account before you make changes
- One PR per logical change (no join unrelated fixes)
- Keep PRs sharp and small when you fit

## Common Workflows

### Adding a New Code Example

1. Go di lesson folder wey correct
2. Create example inside `python/` or `typescript/` subfolder
3. Follow naming rule: `{provider}-{example-name}.{py|ts|js}`
4. Test wit real API credentials
5. Put any new environment variables for lesson README

### Updating Documentation

1. Edit README.md inside lesson folder
2. Follow Markdown rules (tracking IDs, relative links)
3. Updates for translations dey done by GitHub Actions (no edit manual)
4. Test all links make sure dem valid

### Working with Dev Containers

1. Repository get `.devcontainer/devcontainer.json`
2. Post-create script dey install Python dependencies automatically
3. Extensions for Python and Jupyter dey pre-set
4. Environment base on `mcr.microsoft.com/devcontainers/universal:2.11.2`

## Deployment and Publishing

Dis one na learning repository - no get deployment process. Di curriculum na:

1. **GitHub Repository**: Direct access to code and docs
2. **GitHub Codespaces**: Quick dev environment wey configure before
3. **Microsoft Learn**: Content fit go official learning platform
4. **docsify**: Documentation site wey dem build from Markdown (see `docsifytopdf.js` and `package.json`)

### Building Documentation Site

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## Troubleshooting

### Common Issues

**Python Import Errors**:
- Make sure virtual environment dey on
- Run `pip install -r requirements.txt`
- Check Python version make e be 3.9 or above

**TypeScript Build Errors**:
- Run `npm install` inside di specific app folder
- Check Node.js version make e fit work
- Clear `node_modules` and install again if necessary

**API Authentication Errors**:
- Confirm `.env` file dey and get correct values
- Check API keys valid and no expire
- Make sure endpoint URLs correct for your region

**Missing Environment Variables**:
- Copy `.env.copy` to `.env`
- Fill all di values wey you need for the lesson wey you dey work on
- Restart your app after you update `.env`

## Additional Resources

- [Course Setup Guide](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Contributing Guidelines](./CONTRIBUTING.md)
- [Code of Conduct](./CODE_OF_CONDUCT.md)
- [Security Policy](./SECURITY.md)
- [Azure AI Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Collection of Advanced Code Samples](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## Project-Specific Notes

- Dis na **educational repository** wey focus on learning, no be for production code
- Examples dey simple on purpose and focus to teach concepts
- Code quality balance with educational clarity
- Each lesson dey self-contained and fit complete on your own
- Di repository dey support different API providers: Azure OpenAI, OpenAI, Microsoft Foundry Models, plus offline providers like Foundry Local and Ollama
- Content dey multilingual wit automated translation workflow
- Get active community for Discord to ask questions and get support

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->