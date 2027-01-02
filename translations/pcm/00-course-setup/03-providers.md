# How to Choose and Configure LLM Provider 🔑

Tasks **fit** dem set up make dem work wit one or more Large Language Model (LLM) deployments through one supported service provider like OpenAI, Azure or Hugging Face. Dem provide one _hosted endpoint_ (API) wey we fit access programmatically wit the correct credentials (API key or token). For dis course, we go discuss dese providers:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) wit different models, including the main GPT series.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) for OpenAI models wey focus on enterprise readiness
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) for models from OpenAI, Meta, Mistral, Cohere, Microsoft and more, wit Microsoft Entra ID or resource API key authentication, as the endpoint support
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) for open-source models and inference server
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) or [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) for inference on your device after the first downloads, wit separate model/runtime support checks

**You go need to use your own accounts for dese exercises**. Tasks dey optional, so you fit choose to set up one, all—or none—of the providers, based on wetin interest you. Here be some signup guidance:

| Signup | Cost | API Key | Playground | Comments |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Pricing](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Project-based](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [No-Code, Web](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Different Models dey Available |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Pricing](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK Quickstart](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studio Quickstart](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [You Must Apply Early to Get Access](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Pricing](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Project setup](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry Playground](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Azure subscription dey required; check model/tool charges, trial eligibility and quotas |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Pricing](https://huggingface.co/pricing) | [Access Tokens](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat get limited models](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | E dey run for your device; hardware/and storage dey required | No need | [Local CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst) | Preview; offline inference after downloads, e no be equal to cloud API |
| | | | | |

Follow di instructions below to _configure_ dis repository to use am wit different providers. Tasks wey need one specific provider go get one of dese tags for dia filename:

- `aoai` - need Azure OpenAI endpoint, key
- `oai` - need OpenAI endpoint, key
- `hf` - need Hugging Face token
- `githubmodels` - old filename prefix; dese samples dey use Microsoft Foundry Models. Most need one key; di standalone Lesson 06 Python recipe script also support Entra ID.

You fit configure one, none, or all providers. Related tasks go simply show error if credentials no dey.

## Review model lifecycle

Before you deploy, check say your chosen model go still dey available for as long as you need am. **Deprecation** fit stop new learners from deploying one model, even while existing deployments still dey work; **retirement** go stop inference. We check dis review on **11 December 2026** for learning period wey end **11 June 2027**.

Di choices below use information wey dem publish now; e no be promise say providers no go make new announcements. Azure and direct OpenAI get different schedules. Check di exact model **version**, hosting service, region and deployment type (how Azure serve and charge for your model), no be only model name you suppose rely on.

| Sample path | Choice or existing limitation | Review result |
| --- | --- | --- |
| Azure/Foundry text, Responses API | `gpt-6-luna`, version `2026-09-22` | **E meet normal-policy lifecycle window; bounded live text checks pass.** Di verified GA launch on **22 September 2026** plus Azure twelve-month policy mean say di **policy-derived deprecation boundary na 22 September 2027**. Separately, scheduled retirement na **11 March 2028**, Di schedule and Models API confirm am. Both dates dey after di review cutoff; lifecycle dates no validate one whole lab. See di smoke-check scope below. |
| Temperature exercises, lessons 04/06 | `gpt-6-luna` up to Chat Completions | Set `reasoning_effort="none"` and use `max_completion_tokens`. Sampling controls still dey part of di exercise; dis no be general rule for all reasoning models. |
| Direct OpenAI text, Responses API | `gpt-6-luna` | E dey active and di checked schedule announce no shutdown; dis alone **no certify say e go last six months without deprecation**. Direct OpenAI `gpt-5-mini` go shut down on **11 December 2026**, unlike Azure schedule. |
| Azure embeddings, including lesson 20 | `text-embedding-3-small`, version `1` | E currently dey GA; scheduled retirement **9 February 2028** support di inference window for subscriptions wey deploy am while dem still eligible. **We never verify say new subscriptions go get access throughout di learning period.** Later retirement date no extend access for new customers. Use one deployment and matching dimensions for documents and queries; rebuild every stored vector and index when you change di model. |
| Image generation, lesson 09 | Python/TypeScript: `gpt-image-2.5-flare` through di v1 Images API | **E no meet di strict lifecycle window; migration offline only.** Azure schedule list version `2026-09-09` and retirement **9 September 2027**, while di API reference list snapshot `2026-09-08`; dem no be interchangeable. Di regional catalog for di checked resource no return any Flare entry. Direct OpenAI list snapshot `gpt-image-2.5-flare-2026-09-08` wit no announced shutdown, but image models get only three-month minimum retirement notice. Di .NET SDK path still never get validation. |
| SFT training, lesson 18 | Existing `gpt-4.1-mini` exercise | **Blocked.** Direct OpenAI self-serve fine-tuning go close on **15 December 2026**. Azure list training retirement no earlier than **14 April 2027** (for existing customers) and fine-tuned deployment retirement on **14 October 2027**; dese na different guarantees. Model wey only dey for inference no be replacement for SFT. |
| Mistral generation, lesson 20 | Existing Mistral Small/Large exercises | **Blocked.** `mistral-small-2503` get deprecated and go retire on **15 February 2027**. `Mistral-Large-3` na preview and e no get any published retirement date. Di suggested Small replacement use managed compute and we never verify am as drop-in replacement. |
| Meta hosted inference, lesson 21 | Existing Llama 3.3/4 offers | **Blocked.** Dey go retire dese hosted offers on **3 February 2027**. If you replace Meta wit another publisher, e go change di lesson objective. |
| Other hosted catalog examples | Phi-4 family; Cohere v3 embeddings | **No be alternatives for dis period.** Hosted Phi-4 offers go retire on **17 January 2027**; Cohere v3 embedding offers go retire on **15 February 2027**. Dese dates no apply to weights wey dem download locally. |
| Downloaded models/tokenizers, lesson 19 and local parts of 20/21 | Local weights and tokenizer files | Retirement of one hosted offer no **go** retire dese downloads. Check di licence, hardware and local runtime separately; we no certify continued download availability here. |
| Foundry Local, lesson 19 diagnostic | CLI `0.14.0`, cached `Phi-4-mini-instruct-generic-cpu:5` | CLI and OpenAI SDK text requests return nonempty responses. **Approval for six-month support still blocked:** di CLI/REST API dey preview and di documentation allow breaking changes without notice. Dis na evidence of today text path, no be lifecycle promise or validation of di whole lesson. |

For comparison, Azure `gpt-5-mini` version `2025-08-07` currently dey GA wit
scheduled inference retirement **13 July 2027**. Dis date dey after di cutoff,
but e no show when deprecation for new customers go begin. Direct OpenAI
announce deprecation of `gpt-5-mini` / `gpt-5-mini-2025-08-07` on **11 June 2026**
and list shutdown on **11 December 2026**. No schedule fit replace di other one
. OpenAI active general-purpose models get minimum six-month
retirement notice, subject to safety/compliance exceptions; dis no be promise
say dem no go announce any deprecation.

Di first read-only check find no model deployments. After separate approval,
**7 text and 4 embedding requests pass** for bounded live checks wey use temporary
Azure `gpt-6-luna` and `text-embedding-3-small` deployments. One **smoke check** na
small test of selected behavior wey last for limited time; e no be complete lesson run. Dem delete both
temporary deployments after testing.

Dese checks test di keyless Lesson 06 recipe, selected Lesson 04
helpers, di Lesson 08 embedding comparison, and small chat/function API probes.
Dem **no** validate all paths through one sample, whole notebooks, TypeScript
samples or di full course. Di notebook helper checks use Entra ID client
wey di test runner provide, no be dia key-based setup cells. Key-based setups
still no compatible wit resources wey disable API keys, unless dem adapt dem separately.
Keep real account, resource and endpoint details private when you share
results.

Use di [Foundry retirement schedule](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst), [lifecycle policy](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst), and [direct OpenAI deprecations](https://developers.openai.com/api/docs/deprecations) together. Azure standard policy start deprecation after 12 months and retirement after 18 months, wit exceptions for some publishers. No calculate exact deprecation date from model version string or assume say later retirement date extend access for new customers.

For Azure Luna, di [official GA launch announcement](https://azure.microsoft.com/blog/gpt-6-astra-sol-and-luna-for-production-agents-in-microsoft-foundry/?WT.mc_id=academic-105485-koreyst) confirm **22 September 2026** separately from di version string. If you add di policy twelve months, you get **22 September 2027**. Dis na boundary wey come from policy, no be separate deprecation date dem publish for dis particular model. Keep di scheduled retirement date of **11 March 2028** separate instead of recalculating am. Normal-policy commitments provide enough planning evidence for dis review; dem no remove regional capacity limits or exceptional security-driven retirements.

Azure define existing customer based on di **subscription and exact model-version** level: dat subscription must don deploy di version before. New subscription inside di same tenant no inherit access. Dis matter for embeddings: deploying di version wey dey eligible now support continued use until e retire as scheduled, but e no show when new subscription for future learner fit first deploy am.

• **Check your deployment**: Inspect `lifecycleStatus`, `deprecation.inference`, `deprecation.fineTune` and each SKU `deprecationDate` inside di [Models API](https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list?WT.mc_id=academic-105485-koreyst). Di [full lifecycle policy API mapping](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst#programmatic-methods-to-check-model-lifecycle-and-deprecation) explicitly define `GenerallyAvailable` as GA, `Deprecating` as deprecated but e still dey serve existing customers, and `Deprecated` as retired. Read di status and dates together: `deprecation.inference` na di inference retirement boundary, no be when deprecation for new customers start. Compare am wit di current schedule and distinguish dates wey dem publish, boundaries wey come from policy, and dates wey never get resolution.
• **Check di request**: Confirm [Responses support](https://learn.microsoft.com/azure/foundry/openai/how-to/responses?WT.mc_id=academic-105485-koreyst), [reasoning and sampling parameters](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst), and di [GPT-6 migration guidance](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra). Our short examples wey get token limit disable reasoning so di small budget fit produce visible text. No replace `max_tokens` wit `max_output_tokens`.
• **Try one small example**: Check representative prompts, function calls, embeddings and image outputs for your own deployment before you run one whole lesson. Local syntax or mocked-request tests no fit prove service availability, answer quality or cost. Di [GPT-6 Luna model card](https://developers.openai.com/api/docs/models/gpt-6-luna) describe am as cost-efficient option; check your provider actual prices and quotas.
• **Keep configuration private**: Put real keys and endpoints only inside your ignored `.env`. Use placeholders for source, screenshots and notebook outputs. Check lifecycle dates again before each course run and monitor provider notices.

## Create `.env` file

We dey assume say you don already read di guidance wey dey above and sign up wit di provider wey concern, and get di authentication credentials wey dem require (API_KEY or token). For Azure OpenAI, we dey assume say you get valid deployment of Azure OpenAI Service too (endpoint) wey get at least one GPT model deployed for chat completion.

Di next step na to configure your **local environment variables** as e dey here:

1. Check di root folder for `.env.copy` file wey suppose get content like dis:

   ```bash
   # OpenAI Provider
   OPENAI_API_KEY='<add your OpenAI API key here>'
   OPENAI_IMAGE_MODEL='gpt-image-2.5-flare-2026-09-08'

   ## Azure OpenAI in Microsoft Foundry
   ## (Azure OpenAI Service is now part of Microsoft Foundry: https://ai.azure.com)
   AZURE_OPENAI_API_VERSION='2024-10-21' # Default is set! (current stable GA API version)
   AZURE_OPENAI_API_KEY='<add your Foundry resource key here>'
   AZURE_OPENAI_ENDPOINT='<add your Foundry resource endpoint here, e.g. https://<resource-name>.openai.azure.com>'
   AZURE_OPENAI_DEPLOYMENT='<add your text model deployment name here, e.g. gpt-6-luna>'
   AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='<add your embeddings model deployment name here, e.g. text-embedding-3-small>'
   AZURE_OPENAI_IMAGE_DEPLOYMENT='<add your gpt-image-2.5-flare deployment name here>'

   ## Microsoft Foundry Models (multi-provider model catalogue)
   AZURE_INFERENCE_ENDPOINT='<add your Microsoft Foundry resource endpoint here, e.g. https://<resource-name>.services.ai.azure.com>'
   AZURE_INFERENCE_CREDENTIAL='<add your Microsoft Foundry Models API key here>'
   AZURE_INFERENCE_CHAT_MODEL='<add your gpt-6-luna deployment name here>'
   AZURE_INFERENCE_EMBEDDINGS_MODEL='<add your text-embedding-3-small deployment name here>'

   ## Hugging Face
   HUGGING_FACE_API_KEY='<add your HuggingFace API or token here>'
   ```

2. Copy dat file go `.env` using di command wey dey below. Dis file don dey _gitignore_, to keep secrets safe.

   ```bash
   cp .env.copy .env
   ```

3. Put di values inside (replace di placeholders for di right side of `=`) as dem describe for di next section.

4. (Option) If you dey use GitHub Codespaces, you fit save environment variables as _Codespaces secrets_ wey connect to dis repository. For dat case, you no go need set up local .env file. **But note say dis option go work only if you dey use GitHub Codespaces.** You still go need set up di .env file if you dey use Docker Desktop instead.

## Fill `.env` file

Make we quickly check di variable names to understand wetin dem mean:

| Variable  | Description  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Na di user access token wey you set up for your profile |
| OPENAI_API_KEY | Na di authorization key to use di service for endpoints wey no be Azure OpenAI |
| OPENAI_IMAGE_MODEL | Optional image snapshot override for di direct OpenAI script; check how long e go dey available separately from Azure |
| AZURE_OPENAI_API_KEY | Na di authorization key to use dat service |
| AZURE_OPENAI_ENDPOINT | Na di deployed endpoint for Azure OpenAI resource |
| AZURE_OPENAI_DEPLOYMENT | Na di _text generation_ model deployment endpoint |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Na di _text embeddings_ model deployment endpoint |
| AZURE_OPENAI_IMAGE_DEPLOYMENT | Na di separate _image generation_ deployment name wey lesson 09 dey use |
| AZURE_INFERENCE_ENDPOINT | Na di base endpoint for your Microsoft Foundry resource (for example, `https://<resource-name>.services.ai.azure.com`), wey dem dey use for Microsoft Foundry Models. Di samples dey add `/openai/v1/` join am |
| AZURE_INFERENCE_CREDENTIAL | Resource API key for Microsoft Foundry samples wey use key, only where dem allow am |
| AZURE_INFERENCE_AUTH | Na only di standalone Lesson 06 Python sample dey read dis optional switch: `key` (default) or `entra`. E no change any other notebooks or apps. |
| AZURE_INFERENCE_CHAT_MODEL | Deployment name for temperature exercises and di standalone Lesson 06 recipe script wey dey use `gpt-6-luna` wit reasoning off |
| AZURE_INFERENCE_EMBEDDINGS_MODEL | Deployment name for lesson 20 embeddings; use di same model for documents and queries |
| | |

Note: Di Azure OpenAI deployment variables dey keep text, embeddings and image models separate. Follow di model and lifecycle guidance for each assignment when you dey set dem; text deployment no fit generate images.

## Set up Azure OpenAI: From Portal

> **Note:** Azure OpenAI Service don become part of [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Resources and deployments still dey show for Azure Portal, but everyday model management (deployments, playground, monitoring) don dey happen for Foundry portal now instead of di old standalone "Azure OpenAI Studio".

You go find di Azure OpenAI endpoint and key values for di [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) so make we start from there.

1. Go to [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Click di **Keys and Endpoint** option for di sidebar (menu for di left).
1. Click **Show Keys** — you suppose see dis: KEY 1, KEY 2 and Endpoint.
1. Use di KEY 1 value for AZURE_OPENAI_API_KEY
1. Use di Endpoint value for AZURE_OPENAI_ENDPOINT

Next, we need di endpoints for di particular models wey we don deploy.

1. Click di **Model deployments** option for di sidebar (menu for di left) for Azure OpenAI resource.
1. For di destination page, click **Go to Microsoft Foundry portal** (or **Manage Deployments**, depending on di type of your resource)

Dis go carry you go Microsoft Foundry portal, where we go find di other values as dem describe below.

## Set up Azure OpenAI: From Microsoft Foundry portal

1. Go to di [Microsoft Foundry portal](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **from your resource** as dem describe above.
1. Click di **Deployments** tab (sidebar, for di left) to see di models wey dey deployed now.
1. If di model wey you want no dey deployed, use **Deploy model** to deploy am from di [model catalog](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. You go need _text-generation_ model — use **gpt-6-luna**, version **2026-09-22**, after you finish di lifecycle checks wey dey above.
1. You go need _text-embedding_ model — we recommend **text-embedding-3-small**

Now update di environment variables make dem match di _Deployment name_ wey dem use. Most times e go be di same as di model name unless you change am yourself. So, for example, you fit get dis:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-6-luna'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**No forget to save di .env file when you finish**. You fit close di file now and go back to di instructions for how to run di notebook.

## Set up OpenAI: From Profile

You fit find your OpenAI API key for your [OpenAI account](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). If you no get one, you fit sign up for account and create API key. Once you get di key, you fit use am to fill di `OPENAI_API_KEY` variable for di `.env` file.

## Set up Hugging Face: From Profile

You fit find your Hugging Face token for your profile under [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). No post or share dem publicly. Instead, create new token for dis project and copy am enter di `.env` file under di `HUGGING_FACE_API_KEY` variable. _Note:_ Technically, dis no be API key, but dem dey use am for authentication, so we dey keep dat naming style for consistency.

## Set up Microsoft Foundry Models: From Portal

> **Note:** Microsoft Foundry Models get model catalog wey include many providers. E no mean say you go use am free: check subscription billing, model pricing and quotas. Di course samples wey dey already use standard OpenAI SDK through a resource `/openai/v1/` endpoint.

1. Go to [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) and create (or open) Foundry project.
1. Browse di [model catalog](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) and deploy `gpt-6-luna` version `2026-09-22` for region and deployment type wey dem support.
1. Copy di **resource base URL** for `AZURE_INFERENCE_ENDPOINT`: `https://<resource-name>.services.ai.azure.com`, without `/models` or `/api/projects/...`.
1. For sample wey use key, get di resource key only if your organization allow local/key authentication, then set `AZURE_INFERENCE_CREDENTIAL`. If dem disable keys, use di keyless sample wey dey below instead of changing di resource security settings. Di samples dey add `/openai/v1/`; each model still need its own deployment and compatibility check.

### Lesson 06: keyless text generation

Di [standalone recipe sample](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
dey support **Microsoft Entra ID**, wey dey use your signed-in identity instead of
model key wey dem store. Dis one make di recipe exercise still work for resource wey keys
don disable. Other `githubmodels-*` samples still need di keys wey dem document;
dis switch no go quietly move dem to another method.

Use identity wey get permission to run di model, like **Cognitive Services
OpenAI User** for di correct resource scope, and follow di
[keyless request example](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst#usage).
Sign in with `az login` if you need am and select your subscription. Administrator
must handle any access wey dey missing; dis sample no dey create roles, resources or
deployments.

Inside di repository .env wey git dey ignore `.env`, set:

```env
AZURE_INFERENCE_AUTH=entra
AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
AZURE_INFERENCE_CHAT_MODEL=<your-gpt-6-luna-deployment-name>
```

Di first value dey choose authentication. Di second na di resource address, no be
di project address. Di third na **deployment name wey don already dey**, wey fit different
from di catalog model name. `AZURE_INFERENCE_CREDENTIAL` Dem dey ignore am for Entra mode.

Create di separate Lesson 06 Python environment wey di local setup
guide describe, then run dis commands from di repository root:

```shell
python -m pip install -r 06-text-generation-apps/python/requirements.txt
python 06-text-generation-apps/python/githubmodels-app.py
```

Di sample dey use `AzureCliCredential` and token provider wey fit refresh for di
`https://cognitiveservices.azure.com/.default` scope. E dey make one
Responses request wey get limited output budget. Keep di default wey use key if
you dey use existing key setup wey dem allow. If authentication choice no valid, e go fail
clearly instead of switching to another identity.

### Lesson 17: keyless agent setup

[Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) dey use di **project
endpoint**, no be di resource base URL wey dey above. E need Python 3.12+ (or .NET 8
SDK), model deployment and Entra identity wey get di **Foundry User** role
(wey dem use before **Azure AI User**) for di
correct scope. Resource/need extra permissions to create deployment.
Follow di [Foundry resource quickstart](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Run `az login`, select your subscription, then copy Lesson 17
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) enter `.env` for dat lesson directory:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-6-luna-deployment-name>
```

Install di pinned requirements for di lesson instead of adding Agent Framework to di
environment wey di whole course dey use. Di examples dey use `AzureCliCredential` for Python and
`DefaultAzureCredential` for .NET. For applications wey don deploy, set up managed
identity yourself. You no need model API key or GitHub credential.

## Offline / Local Providers

On-device inference mean say di model dey process di prompt for your computer instead
of sending am to cloud resource. Dis fit help when you dey explore small
language models, but installing local runtime no mean say e go work with every course
assignment.

Start with di [Lesson 19 text diagnostic](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic)
for your own machine. Foundry Local need internet connection to download model and
execution-provider for di first time. E [CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
and [REST API](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
still dey preview; dem never set six-month support period.

| Course objective | Foundry Local status for dis review |
| --- | --- |
| Basic text generation and simple prompt | Cached Phi text diagnostic pass through CLI and OpenAI Chat Completions; optional preview path only. |
| Temperature comparisons for lessons 04/06 | One local response no be comparison exercise or model-quality check. Di cloud GPT-6 sampling path still dey separate. |
| Embeddings and RAG for lessons 07/08/15/20 | Dem never validate am locally. Check real embedding model and generate all stored vectors again; text-generation support no reach. |
| Image generation/editing for lesson 09 | No similar local image-generation lab don pass validation. Image input for vision model no be image output. |
| Function tools and hosted agents for lessons 11/17 | Dem never validate am locally. A catalog `supportsToolCalling` flag no prove say tool calls dey work. For dis review, `mistral-nemo-12b-instruct-generic-cpu:1` get dat flag, but Foundry Local return server error when di request include function tool. No local tool loop, hosted service or state-management test pass. |
| SFT for lesson 18 | Di local text diagnostic no provide am; no replace training with inference. |
| Mistral generation for lesson 20 | Di `mistral-nemo-12b-instruct-generic-cpu:1` variant (wey be about 7 GB) answer one short prompt and one Spanish translation. E fail di function-tool request. Dis checks no fit confirm say Large/Small comparison or RAG exercise go work. |
| Meta tools/vision for lesson 21 | No Meta/Llama entry show for di local catalog wey dem check. We no dey claim say Foundry Local fit replace am. |

[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) na separate local
runtime wey dem discuss for Lesson 19. E need its own checks for model support and lifecycle
; e no be fallback wey dem automatically approve for Foundry labs wey dem block.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->