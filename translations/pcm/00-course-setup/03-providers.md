# Chọs & Configure LLM Provider 🔑

Assignments **fit** also set make dem work with one or more Large Language Model (LLM) deployments through di supported service provider like OpenAI, Azure or Hugging Face. Dem dey provide _hosted endpoint_ (API) wey we fit access programmatically with di correct credentials (API key or token). For dis course, we dey talk about dis providers:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) wit different models including di core GPT series.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) for OpenAI models wit enterprise readiness for mind
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) for models from OpenAI, Meta, Mistral, Cohere, Microsoft and more, with Microsoft Entra ID or resource API key authentication as di endpoint support am
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) for open-source models and inference server
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) or [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) if you prefer run models fully offline for your own device, wit no cloud subscription needed

**You go need use your own accounts for these exercises**. Assignments na optional so you fit choose setup one, all - or none - of di providers based on wetin interest you. Small guidance for signup:

| Signup | Cost | API Key | Playground | Comments |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Pricing](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Project-based](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [No-Code, Web](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Multiple Models Available |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Pricing](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK Quickstart](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studio Quickstart](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Make You Apply Ahead For Access](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Pricing](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Project setup](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry Playground](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Azure subscription required; check model/tool charges, trial eligibility and quotas |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Pricing](https://huggingface.co/pricing) | [Access Tokens](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat get limited models](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Free (e dey run for your device) | No need | [Local CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | Fully offline, OpenAI-compatible endpoint |
| | | | | |

Follow di directions below to _configure_ dis repository for use with different providers. Assignments wey need specific provider go get one of these tags for dia filename:

- `aoai` - need Azure OpenAI endpoint, key
- `oai` - need OpenAI endpoint, key
- `hf` - need Hugging Face token
- `githubmodels` - old filename prefix; dis migrated samples need Microsoft Foundry Models endpoint and key

You fit configure one, none, or all providers. Related assignments go just error out if credentials no dey.

## Make `.env` file

We dey assume say you don already read di guidance above and don sign up wit di relevant provider, and don get di required authentication credentials (API_KEY or token). For Azure OpenAI case, we assume say you get valid deployment of Azure OpenAI Service (endpoint) with at least one GPT model deployed for chat completion.

Di next step na to configure your **local environment variables** like this:

1. Look inside root folder for `.env.copy` file wey get content like this:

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

2. Copy dat file to `.env` using command wey dey below. Dis file dey _gitignore-d_, to keep your secrets safe.

   ```bash
   cp .env.copy .env
   ```

3. Fill in di values (replace di placeholders on di right side of `=`) as di next section talk.

4. (Optional) If you use GitHub Codespaces, you fit save environment variables as _Codespaces secrets_ wey associate with dis repository. If na so, you no need setup local .env file. **But, make you sabi say dis option only dey work if you use GitHub Codespaces.** You still go need to setup .env file if you use Docker Desktop instead.

## Fill `.env` file

Make we quick check di variable names to sabi wetin dem mean:

| Variable  | Description  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Na dis user access token wey you setup for your profile |
| OPENAI_API_KEY | Na authorization key to use di service for non-Azure OpenAI endpoints |
| AZURE_OPENAI_API_KEY | Na authorization key to use dat service |
| AZURE_OPENAI_ENDPOINT | Na di deployed endpoint for Azure OpenAI resource |
| AZURE_OPENAI_DEPLOYMENT | Na di _text generation_ model deployment endpoint |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Na di _text embeddings_ model deployment endpoint |
| AZURE_INFERENCE_ENDPOINT | Na di base endpoint of your Microsoft Foundry resource (e.g. `https://<resource-name>.services.ai.azure.com`), e dey used for Microsoft Foundry Models. Di samples go add `/openai/v1/` to am |
| AZURE_INFERENCE_CREDENTIAL | Na API key for your Microsoft Foundry project |
| | |

Note: Di last two Azure OpenAI variables mean default model for chat completion (text generation) and vector search (embeddings) respectively. Instructions for setting dem go dey relevant assignments.

## Configure Azure OpenAI: From Portal

> **Note:** Azure OpenAI Service don become part of [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Resources and deployments still dey show for Azure Portal, but di day-to-day model management (deployments, playground, monitoring) dey happen now for Foundry portal instead of di old standalone "Azure OpenAI Studio".

Di Azure OpenAI endpoint and key values go dey for [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) so make we start from dia.

1. Go to di [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Click di **Keys and Endpoint** option for di sidebar (menu wey dey left).
1. Click **Show Keys** - you go see di following: KEY 1, KEY 2 and Endpoint.
1. Use di KEY 1 value for AZURE_OPENAI_API_KEY
1. Use di Endpoint value for AZURE_OPENAI_ENDPOINT

Next, we need di endpoints for di particular models wey we don deploy.

1. Click di **Model deployments** option for di sidebar (left menu) for Azure OpenAI resource.
1. For di destination page, click **Go to Microsoft Foundry portal** (or **Manage Deployments**, depend on your resource type)

Dis one go carry you go Microsoft Foundry portal, where we go find di oda values wey dem talk about below.

## Configure Azure OpenAI: From Microsoft Foundry portal

1. Navigate go di [Microsoft Foundry portal](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **from your resource** as we talk for on top.
1. Click di **Deployments** tab (sidebar, left) to see models wey dem don deploy.
1. If di model wey you want no dey deployed, use **Deploy model** to deploy am from di [model catalog](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. You go need _text-generation_ model - we recommend: **gpt-5-mini**
1. You go need _text-embedding_ model - we recommend **text-embedding-3-small**

Now change di environment variables to show di _Deployment name_ wey you use. Normally e go be di same as di model name unless you change am purposely. So, example, you fit get:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**No forget to save di .env file after you finish**. Now you fit comot for di file and go back to di instructions to run di notebook.

## Configure OpenAI: From Profile

Your OpenAI API key fit dey your [OpenAI account](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). If you no get am, you fit sign up and create API key. Once you get di key, you fit use am put for di `OPENAI_API_KEY` variable inside di `.env` file.

## Configure Hugging Face: From Profile

Your Hugging Face token dey for your profile under [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). No post am or share am for public. Instead, make new token for dis project use and copy am put for di `.env` file under di `HUGGING_FACE_API_KEY` variable. _Note:_ Dis one no be API key but dem dey use am for authentication so we dey still call am dat to make everything consistent.

## Configure Microsoft Foundry Models: From Portal

> **Note:** Microsoft Foundry Models get multi-provider model catalogue. E no sure say usage free: check subscription billing, model pricing and quotas. Existing course samples dey use di standard OpenAI SDK through resource's `/openai/v1/` endpoint.

1. Go to [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) and create (or open) Foundry project.
1. Browse di [model catalog](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) and deploy model, for example `gpt-5-mini`.
1. For project’s **Overview** page, copy di **endpoint** and **API key**.
1. Use di key value for `AZURE_INFERENCE_CREDENTIAL` and resource base URL for `AZURE_INFERENCE_ENDPOINT` inside your `.env` file - just `https://<resource-name>.services.ai.azure.com`, e no suppose get `/models` or `/api/projects/...` suffix. Di samples dey add `/openai/v1/` and use di `openai` SDK, so di same endpoint fit work for OpenAI models (like `gpt-5-mini`) and oda catalog models (like `Llama-3.3-70B-Instruct`).

### Lesson 17: keyless agent setup

[Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) dey use di **project
endpoint**, no be di resource base URL wey dey on top. E need Python 3.11+ (or di .NET 8
SDK), model deployment and Entra identity with di **Foundry User** role
(wey before be **Azure AI User**) for
di correct scope. You need more permissions to create resource/deployment.
Follow di [Foundry resource quickstart](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Run `az login`, select your subscription, then copy Lesson 17's
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) to `.env` for dat lesson folder:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

Make you install di lesson pinned requirements instead of adding Agent Framework to di
whole course environment. Di examples dey use `AzureCliCredential` for Python and
`DefaultAzureCredential` for .NET. For deployed apps, make managed
identity explicit. No model API key or GitHub credential dey needed.

## Offline / Local Providers

If you no want use any cloud subscription, you fit run open models for your device directly:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - Microsoft on-device runtime. E go choose the best execution provider (NPU, GPU, or CPU) by itself and e dey expose OpenAI-compatible endpoint, so you fit use most of di sample code for dis course with small change. See di [Foundry Local documentation](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) to start, or install with `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - popular option for running open models like Llama, Phi, Mistral, and Gemma locally.

See [Lesson 19: Building with SLMs](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) for hands-on examples using both options.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->