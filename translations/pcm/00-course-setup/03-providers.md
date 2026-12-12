# How to choose and configure LLM provider 🔑

Assignments **fit** tune am make e work wit one or more Large Language Model (LLM) deployments through supported service provider like OpenAI, Azure or Hugging Face. Dem dey provide _hosted endpoint_ (API) wey we fit access with code if we get correct credentials (API key or token). For dis course, we go discuss dese providers:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) wey get different models, including di main GPT series.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) for OpenAI models, with focus on enterprise readiness
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) for models from OpenAI, Meta, Mistral, Cohere, Microsoft and more, with Microsoft Entra ID or resource API key authentication, as di endpoint support
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) for open-source models and inference server
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) or [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) if you prefer make models run fully offline for your own device, without need for cloud subscription

**You go need use your own accounts for dese exercises**. Assignments no be compulsory, so you fit choose to set up one, all - or none - of di providers based on wetin interest you. Here be some signup guidance:

| Signup | Cost | API Key | Playground | Comments |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Pricing](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Project-based](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [No-Code, Web](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Different Models Dey Available |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Pricing](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK Quickstart](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studio Quickstart](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [You Must Apply Early to Get Access](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Pricing](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Project setup](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry Playground](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Azure subscription dey required; check di model/tool charges, trial eligibility and quotas |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Pricing](https://huggingface.co/pricing) | [Access Tokens](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat get only small number of models](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Free (e dey run for your device) | No need am | [Local CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | Fully offline, OpenAI-compatible endpoint |
| | | | | |

Follow di directions below to _configure_ dis repository to use am with different providers. Assignments wey need particular provider go get one of dese tags for dia filename:

- `aoai` - e need Azure OpenAI endpoint and key
- `oai` - e need OpenAI endpoint and key
- `hf` - e need Hugging Face token
- `githubmodels` - old filename prefix; dem don migrate dese samples, and dem need Microsoft Foundry Models endpoint and key

You fit configure one, none, or all providers. Related assignments go simply show error if credentials no dey.

## Create `.env` file

We dey assume say you don already read di guidance above, sign up with di correct provider, and get di authentication credentials wey you need (API_KEY or token). For Azure OpenAI, we dey assume say you also get valid deployment for Azure OpenAI Service (endpoint) wey get at least one GPT model deployed for chat completion.

Di next step na to configure your **local environment variables** like dis:

1. Check di root folder for `.env.copy` file wey suppose get content like dis:

   ```bash
   # OpenAI Provider
   OPENAI_API_KEY='<add your OpenAI API key here>'

   ## Azure OpenAI in Microsoft Foundry
   ## (Azure OpenAI Service is now part of Microsoft Foundry: https://ai.azure.com)
   AZURE_OPENAI_API_VERSION='2024-10-21' # Default is set! (current stable GA API version)
   AZURE_OPENAI_API_KEY='<add your Foundry resource key here>'
   AZURE_OPENAI_ENDPOINT='<add your Foundry resource endpoint here, e.g. https://<resource-name>.openai.azure.com>'
   AZURE_OPENAI_DEPLOYMENT='<add your chat completion model deployment name here, e.g. gpt-5-mini>'
   AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='<add your embeddings model deployment name here, e.g. text-embedding-3-small>'

   ## Microsoft Foundry Models (multi-provider model catalogue)
   AZURE_INFERENCE_ENDPOINT='<add your Microsoft Foundry resource endpoint here, e.g. https://<resource-name>.services.ai.azure.com>'
   AZURE_INFERENCE_CREDENTIAL='<add your Microsoft Foundry Models API key here>'

   ## Hugging Face
   HUGGING_FACE_API_KEY='<add your HuggingFace API or token here>'
   ```

2. Copy dat file go `.env` with di command below. Dis file don get _gitignore-d_, to keep secrets safe.

   ```bash
   cp .env.copy .env
   ```

3. Fill in di values (replace di placeholders for di right side of `=`) as dem explain for di next section.

4. (Option) If you dey use GitHub Codespaces, you fit save environment variables as _Codespaces secrets_ wey dey connected to dis repository. If na so, you no go need set up local .env file. **But note say dis option dey work only if you dey use GitHub Codespaces.** You go still need set up .env file if you dey use Docker Desktop instead.

## Fill in `.env` file

Make we quickly check di variable names to understand wetin dem mean:

| Variable  | Description  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Na di user access token wey you set up for your profile |
| OPENAI_API_KEY | Na di authorization key to use di service for endpoints wey no be Azure OpenAI |
| AZURE_OPENAI_API_KEY | Na di authorization key to use dat service |
| AZURE_OPENAI_ENDPOINT | Na di deployed endpoint for Azure OpenAI resource |
| AZURE_OPENAI_DEPLOYMENT | Na dis be di _text generation_ model deployment endpoint |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Na dis be di _text embeddings_ model deployment endpoint |
| AZURE_INFERENCE_ENDPOINT | Na di base endpoint for your Microsoft Foundry resource (for example `https://<resource-name>.services.ai.azure.com`), dem dey use am for Microsoft Foundry Models. Di samples go add `/openai/v1/` join am |
| AZURE_INFERENCE_CREDENTIAL | Na di API key for your Microsoft Foundry project |
| | |

Note: Di last two Azure OpenAI variables show di default model for chat completion (text generation) and vector search (embeddings) respectively. Instructions to set dem go dey inside di assignments wey need dem.

## Configure Azure OpenAI: From Portal

> **Note:** Azure OpenAI Service don become part of [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Resources and deployments still dey show for Azure Portal, but everyday model management (deployments, playground, monitoring) now dey happen for Foundry portal, instead of di old standalone "Azure OpenAI Studio".

You go find di Azure OpenAI endpoint and key values for di [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) so make we start from there.

1. Go to [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Click di **Keys and Endpoint** option for sidebar (menu for di left side).
1. Click **Show Keys** - you suppose see dis: KEY 1, KEY 2 and Endpoint.
1. Use di KEY 1 value for AZURE_OPENAI_API_KEY
1. Use di Endpoint value for AZURE_OPENAI_ENDPOINT

Next, we need di endpoints for di particular models wey we don deploy.

1. Click di **Model deployments** option for sidebar (menu for di left side) for Azure OpenAI resource.
1. For di page wey open, click **Go to Microsoft Foundry portal** (or **Manage Deployments**, depending on your resource type)

Dis one go carry you go Microsoft Foundry portal, where we go find di other values as dem explain below.

## Configure Azure OpenAI: From Microsoft Foundry portal

1. Go to di [Microsoft Foundry portal](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **from your resource** as dem explain above.
1. Click di **Deployments** tab (sidebar, for di left) to see di models wey don deploy now.
1. If di model wey you want never deploy, use **Deploy model** to deploy am from di [model catalog](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. You go need _text-generation_ model - we recommend: **gpt-5-mini**
1. You go need _text-embedding_ model - we recommend **text-embedding-3-small**

Now update di environment variables to match di _Deployment name_ wey dem use. Most times e go be di same as di model name, unless you change am yourself. So, for example, you fit get:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**No forget to save di .env file when you finish**. You fit now close di file and go back to di instructions for running di notebook.

## Configure OpenAI: From Profile

You fit find your OpenAI API key for your [OpenAI account](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). If you never get one, you fit create account and make API key. Once you get di key, you fit use am to fill di `OPENAI_API_KEY` variable for di `.env` file.

## Configure Hugging Face: From Profile

You fit find your Hugging Face token for your profile under [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). No post or share dem publicly. Instead, create new token for dis project and copy am into di `.env` file under di `HUGGING_FACE_API_KEY` variable. _Note:_ Technically, dis one no be API key, but dem dey use am for authentication, so we dey keep dat naming style for consistency.

## Configure Microsoft Foundry Models: From Portal

> **Note:** Microsoft Foundry Models get model catalogue from different providers. Using am no always free: check subscription billing, model pricing and quotas. Di existing course samples dey use standard OpenAI SDK through di resource `/openai/v1/` endpoint.

1. Go to [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) and create (or open) Foundry project.
1. Browse di [model catalog](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) and deploy model, for example `gpt-5-mini`.
1. For di project **Overview** page, copy di **endpoint** and di **API key**.
1. Use di key value for `AZURE_INFERENCE_CREDENTIAL` and di resource base URL for `AZURE_INFERENCE_ENDPOINT` inside your `.env` file - just `https://<resource-name>.services.ai.azure.com`, without any `/models` or `/api/projects/...` suffix. Di samples go add `/openai/v1/` join am and use di `openai` SDK, so di same endpoint dey work for OpenAI models (for example `gpt-5-mini`) and other models for di catalog (for example `Llama-3.3-70B-Instruct`).

### Lesson 17: keyless agent setup

[Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) dey use di **project
endpoint**, instead of di resource base URL above. E need Python 3.12+ (or di .NET 8
SDK), model deployment and Entra identity wey get di **Foundry User** role
(wey dem bin call **Azure AI User**) for di
correct scope. Creating resource/deployment need extra permissions.
Follow di [Foundry resource quickstart](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Run `az login`, choose your subscription, then copy Lesson 17
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) go to `.env` for dat lesson directory:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

Install di pinned requirements for dis lesson instead of adding Agent Framework to di
course-wide environment. Di examples dey use `AzureCliCredential` for Python and
`DefaultAzureCredential` for .NET. For deployed applications, configure managed
identity yourself. You no need model API key or GitHub credential.

## Offline / Local Providers

If you prefer not to use cloud subscription at all, you fit run compatible open models directly for your own device:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - Microsoft's on-device runtime. E dey automatically choose di best execution provider (NPU, GPU, or CPU) and e dey provide OpenAI-compatible endpoint, so you fit reuse most of di sample code for dis course with small changes. Read di [Foundry Local documentation](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) to start, or install am with `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - popular alternative to run open models like Llama, Phi, Mistral, and Gemma locally.

Read [Lesson 19: Building with SLMs](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) to see practical examples wey use both options.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->