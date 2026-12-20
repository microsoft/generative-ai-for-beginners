# AGENTS.md

## Overview bilong Project

Dis repository get full curriculum wey get 21 lessons to teach Generative AI fundamentals and how to develop application. Dem design di course for beginners, e cover everything from basic concepts reach how to build applications wey ready for production.

**Key Technologies:**
- Python 3.12+ (Dem recommend Python 3.14.11) wit libraries: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript wit Node.js and libraries: `openai` (Azure OpenAI and Microsoft Foundry Models, both through di `/openai/v1/` endpoint)
- Di beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK don retire for 2026-08-26; no use am - use di `openai` SDK against Foundry `/openai/v1/` endpoint instead
- Azure OpenAI Service, OpenAI API, and Microsoft Foundry Models (GitHub Models don retire for end of July 2026)
- Jupyter Notebooks for interactive learning
- Dev Containers to make development environment consistent

**Structure bilong Repository:**
- 21 lesson folders wey get number (00-21) wey contain READMEs, code examples, and assignments
- Different implementations: Python, TypeScript, and sometimes .NET examples
- Translations folder wit versions for 40+ languages
- Central configuration through `.env` file (use `.env.copy` as template)

## Commands to Set Up

### Initial Setup bilong Repository

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### How to Set Up Python Environment

Use Python 3.14.11 for new environments. Python 3.12 na di minimum version wey dem support.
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
- `OPENAI_IMAGE_MODEL` - Optional override for direct OpenAI image snapshot (default: `gpt-image-2.5-flare-2026-09-08`; lifecycle gate still dey open)
- `AZURE_OPENAI_API_KEY` - For Azure OpenAI for Microsoft Foundry (Azure OpenAI Service don become part of Microsoft Foundry now: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - Azure OpenAI endpoint URL (Foundry resource endpoint)
- `AZURE_OPENAI_DEPLOYMENT` - Text model deployment name (course candidate: `gpt-6-luna`, Azure version `2026-09-22`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Embeddings model deployment name (course default: `text-embedding-3-small`)
- `AZURE_OPENAI_IMAGE_DEPLOYMENT` - Separate image deployment for lesson 09; no use di text deployment
- `AZURE_OPENAI_API_VERSION` - API version (default: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - For Hugging Face models
- `AZURE_INFERENCE_ENDPOINT` - Microsoft Foundry resource base URL (e.g. `https://<resource-name>.services.ai.azure.com`, no `/models` suffix) for multi-provider model catalog; samples add `/openai/v1/` and use di `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - Microsoft Foundry Models API key (e replace di retired `GITHUB_TOKEN`)
- `AZURE_INFERENCE_AUTH` - Only di standalone Lesson 06 Python recipe sample: `key` (default) or `entra` wey dey use Azure CLI credentials. Other samples wey use key no read dis switch.
- `AZURE_INFERENCE_CHAT_MODEL` - `gpt-6-luna` deployment wey di standalone Lesson 06 recipe dey use and `temperature` examples wey reasoning dey off
- `AZURE_INFERENCE_EMBEDDINGS_MODEL` - `text-embedding-3-small` deployment wey dem dey use for document and query embeddings for lesson 20

### Model conventions (important)

- **Check deprecation and retirement separately.** Di review wey dem date **2026-12-11** na for **2027-06-11**. Record di provider, hosting path, exact version, deployment type, lifecycle stage and dates. GA label or missing date no be guarantee say dem still support am. See [di provider lifecycle checklist](./00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).
- **Di text migration candidate na `gpt-6-luna`**, wey dey use Responses API. Di verified Azure GA launch on `2026-09-22` plus di normal twelve-month policy mean say di policy-derived deprecation boundary na `2027-09-22`; dem schedule retirement separately for `2028-03-11`Dis support di review window, e no mean say live-lab don complete. No guess dates from version strings alone. Retirement date for Embedding version 1 no prove say new subscriptions go get am throughout di window. Direct OpenAI get separate lifecycle.
- **Sampling support depend on model.** Lesson 04/06 exercises dey use `gpt-6-luna` through Chat Completions wit `reasoning_effort="none"`, `temperature`/`top_p` and `max_completion_tokens`. No send `max_tokens` or assume say other reasoning models go accept dis settings.
- **Make small output budgets still dey useful.** Simple text exercises wey get tight token caps dey disable reasoning (`reasoning={"effort": "none"}` for Responses). For exercises wey need reasoning, budget for reasoning tokens plus visible output. Keep all response output items when you dey return function results.
- **No remove objectives wey dey blocked.** Lesson 18 SFT exercise and lessons 20/21 Mistral/Meta generation go remain blocked for di review window. Inference support or RFT no fit replace SFT; another publisher no be equivalent Mistral/Meta lab. Lesson 20 dey regenerate all document/query vectors and e FAISS index wit di same embedding deployment.
- **Images dey use separate deployment and API.** Lesson 09 candidate Python/TypeScript migration dey use `gpt-image-2.5-flare` wit v1 Images API, medium quality and PNG/base64 output, without dated API version or old `response_format`. Exact lifecycle and live-image validation still dey blocked; dem never validate di .NET path.
- **Foundry Local no be drop-in cloud endpoint.** Di verified CLI 0.14.0 text diagnostic dey use `/v1/chat/completions`, no be cloud `/openai/v1/responses`. Dem never resolve di preview support horizon. Phi text response wey dem cache no validate embeddings, images, hosted agents, SFT, Mistral, or Meta. No use Azure-hosted retirement dates for downloaded weights.
- **Keep local diagnostics within limits.** `19-slm/python/foundrylocal-chat.py` e dey find di existing server dynamic port and one cached model ID without starting server or downloading models. Use native host, no use loopback interface for Codespace or container.

### How to Run Python Examples

```bash
# Navigate to lesson directory
cd 06-text-generation-apps/python

# Run a Python script
python aoai-app.py
```

### How to Run TypeScript Examples

```bash
# Navigate to TypeScript app directory
cd 06-text-generation-apps/typescript/recipe-app

# Build the TypeScript code
npm run build

# Run the application
npm start
```

### How to Run Jupyter Notebooks

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### How to Work wit Different Lesson Types

- **"Learn" lessons**: Focus on README.md documentation and concepts
- **"Build" lessons**: Add working code examples for Python and TypeScript
- Each lesson get README.md wit theory, code walkthroughs, and links to video content

## Guidelines for Code Style

### Python

- Use `python-dotenv` to manage environment variables
- Import `openai` library for API interactions
- Use `pylint` for linting (some examples include `# pylint: disable=all` for simplicity)
- Follow PEP 8 naming conventions
- Keep API credentials for `.env` file, no put dem for code

### TypeScript

- Use `dotenv` package for environment variables
- Configure TypeScript for `tsconfig.json` for each app
- Use di `openai` package for Azure OpenAI and Microsoft Foundry Models (point di client to di `/openai/v1/` endpoint). Call `client.responses.create` for text and function-calling samples wey dey use `gpt-6-luna`; use `client.chat.completions.create` for provider-specific models and demos wey configure temperature directly
- Use `nodemon` for development wit auto-reload
- Build before you run am: `npm run build` then `npm start`

### General Conventions

- Make code examples simple and educational
- Add comments wey explain key concepts
- Code for each lesson suppose dey self-contained and fit run
- Use consistent naming: `aoai-` prefix for Azure OpenAI, `oai-` for OpenAI API, `githubmodels-` for Microsoft Foundry Models (na old prefix wey dem keep from di GitHub Models era)

## Guidelines for Documentation

### Markdown Style

- Use descriptive Markdown links, put link text inside square brackets and URL inside parentheses
- Relative links must start wit `./` or `../`
- All links to Microsoft domains must include tracking ID: `?WT.mc_id=academic-105485-koreyst`
- Links wey go inside generated `translations/` directory no need tracking IDs; but di files wey dem point to must still dey
- No use country-specific locales for URLs (avoid `/en-us/`)
- Images dey inside `./images` folder wit descriptive names
- Use English letters, numbers, and dashes for file names

### Translation Support

- Repository dey support 40+ languages through automated GitHub Actions
- Translations dey inside `translations/` directory
- No submit translations wey no complete
- Dem no accept machine translations
- Translated images dey inside `translated_images/` directory

## Testing and Validation

### Checks Before Submission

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
   - Test Python examples: Activate venv and run scripts
   - Test TypeScript examples: `npm install`, `npm run build`, `npm start`
   - Check say environment variables don configure well
   - Check say API keys dey work wit di code examples

3. **Code Examples**:
   - Make sure all code dey run without errors
   - Test wit both Azure OpenAI and OpenAI API where e apply
   - Check say examples dey work wit Microsoft Foundry Models where dem support am

### Automated Tests

Run shared utility tests and scientific sample regression checks from repository root:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

Di scientific checks dey run notebook code wit real numerical libraries and synthetic
provider responses. Dem no dey validate live model availability, credentials, or
how service dey work. Keep live-provider checks separate and no ever commit their secrets.
Di model-request tests dey use real Python OpenAI SDK wit mock HTTP transport;
dem dey validate request serialization and response handling, no be hosted inference.

## Guidelines for Pull Request

### Before You Submit

1. Test code changes for both Python and TypeScript where e apply
2. Run Markdown validation (wey go start automatically for PR)
3. Make sure all Microsoft URLs get tracking IDs
4. Check say relative links dey valid
5. Check say images get correct references

### PR Title Format

- Use titles wey describe am well: `[Lesson 06] Fix Python example typo` or `Update README for lesson 08`
- Add issue numbers where e apply: `Fixes #123`

### PR Description

- Explain wetin change and why
- Add link to related issues
- For code changes, talk which examples you test
- For translation PRs, include all files wey make translation complete

### Requirements to Contribute

- Sign Microsoft CLA (e go happen automatically for first PR)
- Fork repository to your account before you make changes
- One PR for each logical change (no join fixes wey no relate)
- Keep PRs focused and small when e possible

## Common Workflows

### How to Add New Code Example

1. Go to di correct lesson directory
2. Create example for `python/` or `typescript/` subdirectory
3. Follow naming convention: `{provider}-{example-name}.{py|ts|js}`
4. Test wit real API credentials
5. Write down any new environment variables for lesson README

### How to Update Documentation

1. Edit README.md for di lesson directory
2. Follow Markdown guidelines (tracking IDs, relative links)
3. GitHub Actions dey handle translation updates (no edit dem by hand)
4. Test say all links dey valid

### How to Use Dev Containers

1. Repository get `.devcontainer/devcontainer.json`
2. Post-create script dey install Python dependencies automatically
3. Dem don configure extensions for Python and Jupyter before
4. Environment dey based on `mcr.microsoft.com/devcontainers/universal:2.13`, and Python feature don select Python 3.14.11

## Deployment and Publishing

Dis na learning repository - e no get deployment process. People dey use di curriculum through:

1. **GitHub Repository**: Direct access to code and documentation
2. **GitHub Codespaces**: Dev environment wey ready sharp-sharp, wit setup don configure
3. **Microsoft Learn**: Dem fit syndicate content go official learning platform
4. **docsify**: Documentation website wey dem build from Markdown (check `docsifytopdf.js` and `package.json`)

### Building Documentation Site

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## Troubleshooting

### Common Issues

**Python Import Errors**:
- Make sure say virtual environment dey active
- Run `pip install -r requirements.txt`
- Check say Python version na 3.12 or newer (3.14.11 na di one we recommend)

**TypeScript Build Errors**:
- Run `npm install` inside di particular app directory
- Check say Node.js version dey compatible
- Clear `node_modules` and install am again if e need am

**API Authentication Errors**:
- Verify `.env` file dey and say di values inside am correct
- Check say API keys dey valid and never expire
- Make sure say endpoint URLs correct for your region

**Missing Environment Variables**:
- Copy `.env.copy` go `.env`
- Fill all di values wey di lesson wey you dey work on need
- Restart your application after you update am `.env`

## Additional Resources

- [Course Setup Guide](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Contributing Guidelines](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [Code of Conduct](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [Security Policy](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Azure AI Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Collection of Advanced Code Samples](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## Project-Specific Notes

- Dis na **educational repository** wey focus on learning, no be production code
- Dem make examples simple on purpose, and dem focus on teaching concepts
- Dem balance code quality wit clear teaching
- Each lesson dey complete by itself, and you fit finish am independently
- Di repository dey support plenty API providers: Azure OpenAI, OpenAI, Microsoft Foundry Models, and offline providers like Foundry Local and Ollama
- Content dey for plenty languages, and automated translation workflows dey support am
- Community dey active for Discord to answer questions and give support

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->