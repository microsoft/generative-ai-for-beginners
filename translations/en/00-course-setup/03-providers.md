# Choosing & Configuring an LLM Provider 🔑

Assignments **may** also be setup to work against one or more Large Language Model (LLM) deployments through a supported service provider like OpenAI, Azure or Hugging Face. These provide a _hosted endpoint_ (API) that we can access programmatically with the right credentials (API key or token). In this course, we discuss these providers:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) with diverse models including the core GPT series.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) for OpenAI models with enterprise readiness in focus
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) for models from OpenAI, Meta, Mistral, Cohere, Microsoft and more, with Microsoft Entra ID or resource API key authentication as supported by the endpoint
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) for open-source models and inference server
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) or [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) for on-device inference after initial downloads, with separate model/runtime support checks

**You will need to use your own accounts for these exercises**. Assignments are optional so you can choose to setup one, all - or none - of the providers based on your interests. Some guidance for signup:

| Signup | Cost | API Key | Playground | Comments |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Pricing](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Project-based](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [No-Code, Web](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Multiple Models Available |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Pricing](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK Quickstart](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studio Quickstart](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Must Apply Ahead For Access](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Pricing](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Project setup](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry Playground](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Azure subscription required; check model/tool charges, trial eligibility and quotas |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Pricing](https://huggingface.co/pricing) | [Access Tokens](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat has limited models](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Runs on your device; hardware/storage required | Not required | [Local CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst) | Preview; offline inference after downloads, not cloud API parity |
| | | | | |

Follow the directions below to _configure_ this repository for use with different providers. Assignments that require a specific provider will contain one of these tags in their filename:

- `aoai` - requires Azure OpenAI endpoint, key
- `oai` - requires OpenAI endpoint, key
- `hf` - requires Hugging Face token
- `githubmodels` - legacy filename prefix; these samples use Microsoft Foundry Models. Most require a key; the standalone Lesson 06 Python recipe script also supports Entra ID.

You can configure one, none, or all providers. Related assignments will simply error out on missing credentials.

## Model lifecycle review

Before deploying, check that your chosen model will remain available for the time you need it. **Deprecation** can stop new learners from deploying a model even while existing deployments still work; **retirement** stops inference. This review was checked on **11 December 2026** for a learning window ending **11 June 2027**.

The choices below use currently published information, not a promise that providers will make no new announcements. Azure and direct OpenAI have different schedules. Check the exact model **version**, hosting service, region and deployment type (the way Azure serves and bills your model), rather than relying on a model name alone.

| Sample path | Choice or existing limitation | Review result |
| --- | --- | --- |
| Azure/Foundry text, Responses API | `gpt-6-luna`, version `2026-09-22` | **Normal-policy lifecycle window supported; bounded live text checks passed.** Its verified GA launch on **22 September 2026** plus Azure's twelve-month policy gives a **policy-derived deprecation boundary of 22 September 2027**. Separately, scheduled retirement is **11 March 2028**, confirmed by the schedule and Models API. Both are beyond the review cutoff; lifecycle dates do not validate a whole lab. See the smoke-check scope below. |
| Temperature exercises, lessons 04/06 | `gpt-6-luna` through Chat Completions | Set `reasoning_effort="none"` and use `max_completion_tokens`. Sampling controls remain part of the exercise; this is not a blanket rule for all reasoning models. |
| Direct OpenAI text, Responses API | `gpt-6-luna` | Active with no announced shutdown in the checked schedule; this alone **does not certify six months without deprecation**. Direct OpenAI `gpt-5-mini` shuts down on **11 December 2026**, unlike Azure's schedule. |
| Azure embeddings, including lesson 20 | `text-embedding-3-small`, version `1` | Currently GA; scheduled retirement **9 February 2028** supports the inference window for subscriptions that deploy while eligible. **Availability to new subscriptions throughout the learning window remains unverified.** An extended retirement date does not extend new-customer access. Use one deployment and matching dimensions for documents and queries; rebuild every stored vector and index when changing the model. |
| Image generation, lesson 09 | Python/TypeScript: `gpt-image-2.5-flare` through the v1 Images API | **Blocked for the strict lifecycle window; offline migration only.** Azure's schedule lists version `2026-09-09` and retirement **9 September 2027**, while the API reference lists snapshot `2026-09-08`; these are not interchangeable. No Flare entry was returned in the checked resource's regional catalog. Direct OpenAI lists snapshot `gpt-image-2.5-flare-2026-09-08` without an announced shutdown, but image models have only a three-month minimum retirement notice. The .NET SDK path remains unvalidated. |
| SFT training, lesson 18 | Existing `gpt-4.1-mini` exercise | **Blocked.** Direct OpenAI self-serve fine-tuning closes **15 December 2026**. Azure lists training retirement no earlier than **14 April 2027** (existing customers) and fine-tuned deployment retirement **14 October 2027**; those are different guarantees. An inference-only model is not an SFT replacement. |
| Mistral generation, lesson 20 | Existing Mistral Small/Large exercises | **Blocked.** `mistral-small-2503` is deprecated and retires **15 February 2027**. `Mistral-Large-3` is preview with no published retirement date. The suggested Small replacement uses managed compute and is not a verified drop-in replacement. |
| Meta hosted inference, lesson 21 | Existing Llama 3.3/4 offers | **Blocked.** These hosted offers retire **3 February 2027**. Replacing Meta with another publisher would change the lesson's objective. |
| Other hosted catalog examples | Phi-4 family; Cohere v3 embeddings | **Not alternatives for this window.** Hosted Phi-4 offers retire **17 January 2027**; Cohere v3 embedding offers retire **15 February 2027**. These dates do not apply to locally downloaded weights. |
| Downloaded models/tokenizers, lesson 19 and local parts of 20/21 | Local weights and tokenizer files | A hosted offer's retirement does **not** retire these downloads. Verify the licence, hardware and local runtime separately; continued download availability is not certified here. |
| Foundry Local, lesson 19 diagnostic | CLI `0.14.0`, cached `Phi-4-mini-instruct-generic-cpu:5` | CLI and OpenAI SDK text requests returned nonempty responses. **Six-month support approval remains blocked:** the CLI/REST API is preview and its documentation permits breaking changes without notice. This is evidence of today's text path, not a lifecycle promise or validation of the full lesson. |

For comparison, Azure `gpt-5-mini` version `2025-08-07` is currently GA with
scheduled inference retirement **13 July 2027**. That date is beyond the cutoff,
but does not establish when new-customer deprecation begins. Direct OpenAI
announced deprecation of `gpt-5-mini` / `gpt-5-mini-2025-08-07` on **11 June 2026**
and lists shutdown on **11 December 2026**. Neither schedule can be substituted
for the other. OpenAI's active general-purpose models have a minimum six-month
retirement notice, subject to safety/compliance exceptions; this is not a promise
that no deprecation will be announced.

The initial read-only check found no model deployments. After separate approval,
**7 text and 4 embedding requests passed** in bounded live checks using temporary
Azure `gpt-6-luna` and `text-embedding-3-small` deployments. A **smoke check** is a
small, time-limited test of selected behavior, not a complete lesson run. Both
temporary deployments were deleted after testing.

These checks exercised the keyless Lesson 06 recipe, selected Lesson 04
helpers, the Lesson 08 embedding comparison, and small chat/function API probes.
They do **not** validate all paths through a sample, whole notebooks, TypeScript
samples or the full course. The notebook helper checks used an Entra ID client
supplied by the test runner, not their key-based setup cells. Key-based setups
remain incompatible with resources where API keys are disabled unless separately
adapted. Keep real account, resource and endpoint details private when sharing
results.

Use the [Foundry retirement schedule](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst), [lifecycle policy](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst), and [direct OpenAI deprecations](https://developers.openai.com/api/docs/deprecations) together. Azure's standard policy starts deprecation at 12 months and retirement at 18 months, with publisher-specific exceptions. Do not calculate an exact deprecation date from a model version string or assume an extended retirement date extends new-customer access.

For Azure Luna, the [official GA launch announcement](https://azure.microsoft.com/blog/gpt-6-astra-sol-and-luna-for-production-agents-in-microsoft-foundry/?WT.mc_id=academic-105485-koreyst) establishes **22 September 2026** independently of the version string. Adding the policy's twelve months gives **22 September 2027**. This is a policy-derived boundary, not a separately published model-specific deprecation date. Keep the scheduled retirement date of **11 March 2028** separate rather than recalculating it. Normal-policy commitments are sufficient planning evidence for this review; they do not remove regional capacity limits or exceptional security-driven retirements.

Azure defines an existing customer at the **subscription and exact model-version** level: that subscription must have deployed the version before. A new subscription in the same tenant does not inherit access. This matters for embeddings: deploying the currently eligible version supports continued use through its scheduled retirement, but does not establish when a future learner's new subscription can first deploy it.

• **Check your deployment**: Inspect `lifecycleStatus`, `deprecation.inference`, `deprecation.fineTune` and each SKU's `deprecationDate` in the [Models API](https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list?WT.mc_id=academic-105485-koreyst). The [full lifecycle policy's API mapping](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst#programmatic-methods-to-check-model-lifecycle-and-deprecation) explicitly defines `GenerallyAvailable` as GA, `Deprecating` as deprecated but still serving existing customers, and `Deprecated` as retired. Read the status and dates together: `deprecation.inference` is the inference retirement boundary, not the start of new-customer deprecation. Compare with the current schedule and distinguish published dates, policy-derived boundaries and unresolved dates.
• **Check the request**: Confirm [Responses support](https://learn.microsoft.com/azure/foundry/openai/how-to/responses?WT.mc_id=academic-105485-koreyst), [reasoning and sampling parameters](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst), and the [GPT-6 migration guidance](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra). Our short, token-limited examples disable reasoning so the small budget can produce visible text. Do not substitute `max_tokens` for `max_output_tokens`.
• **Try a small example**: Check representative prompts, function calls, embeddings and image outputs on your own deployment before running a whole lesson. Local syntax or mocked-request tests cannot prove service availability, answer quality or cost. The [GPT-6 Luna model card](https://developers.openai.com/api/docs/models/gpt-6-luna) describes it as a cost-efficient option; check your provider's actual prices and quotas.
• **Keep configuration private**: Put real keys and endpoints only in your ignored `.env`. Share placeholders in source, screenshots and notebook outputs. Recheck lifecycle dates before each course run and monitor provider notices.

## Create `.env` file

We assume that you have already read the guidance above and signed up with the relevant provider, and obtained the required authentication credentials (API_KEY or token). In the case of Azure OpenAI, we assume you also have a valid deployment of an Azure OpenAI Service (endpoint) with at least one GPT model deployed for chat completion.

The next step is to configure your **local environment variables** as follows:

1. Look in the root folder for a `.env.copy` file that should have contents like this:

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

2. Copy that file to `.env` using the command below. This file is _gitignore-d_, keeping secrets safe.

   ```bash
   cp .env.copy .env
   ```

3. Fill in the values (replace placeholders on right side of `=`) as described in the next section.

4. (Option) If you use GitHub Codespaces, you have the option to save environment variables as _Codespaces secrets_ associated with this repository. In that case, you won't need to setup a local .env file. **However, note that this option works only if you use GitHub Codespaces.** You will still need to setup the .env file if you use Docker Desktop instead.

## Populate `.env` file

Let's take a quick look at the variable names to understand what they represent:

| Variable  | Description  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | This is the user access token you setup in your profile |
| OPENAI_API_KEY | This is the authorization key for using the service for non-Azure OpenAI endpoints |
| OPENAI_IMAGE_MODEL | Optional image snapshot override for the direct OpenAI script; review its lifecycle separately from Azure |
| AZURE_OPENAI_API_KEY | This is the authorization key for using that service |
| AZURE_OPENAI_ENDPOINT | This is the deployed endpoint for an Azure OpenAI resource |
| AZURE_OPENAI_DEPLOYMENT | This is the _text generation_ model deployment endpoint |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | This is the _text embeddings_ model deployment endpoint |
| AZURE_OPENAI_IMAGE_DEPLOYMENT | This is the separate _image generation_ deployment name used by lesson 09 |
| AZURE_INFERENCE_ENDPOINT | This is the base endpoint of your Microsoft Foundry resource (e.g. `https://<resource-name>.services.ai.azure.com`), used for Microsoft Foundry Models. The samples append `/openai/v1/` to it |
| AZURE_INFERENCE_CREDENTIAL | Resource API key for key-based Microsoft Foundry samples, only where permitted |
| AZURE_INFERENCE_AUTH | Only the standalone Lesson 06 Python sample reads this optional switch: `key` (default) or `entra`. It does not change other notebooks or apps. |
| AZURE_INFERENCE_CHAT_MODEL | Deployment name for temperature exercises and the standalone Lesson 06 recipe script using `gpt-6-luna` with reasoning disabled |
| AZURE_INFERENCE_EMBEDDINGS_MODEL | Deployment name for lesson 20 embeddings; use the same model for documents and queries |
| | |

Note: The Azure OpenAI deployment variables keep text, embeddings and image models separate. Follow each assignment's model and lifecycle guidance when setting them; a text deployment cannot generate images.

## Configure Azure OpenAI: From Portal

> **Note:** Azure OpenAI Service is now part of [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Resources and deployments still show up in the Azure Portal, but day-to-day model management (deployments, playground, monitoring) now happens in the Foundry portal instead of the old standalone "Azure OpenAI Studio".

The Azure OpenAI endpoint and key values will be found in the [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) so let's start there.

1. Go to the [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Click the **Keys and Endpoint** option in the sidebar (menu at left).
1. Click **Show Keys** - you should see the following: KEY 1, KEY 2 and Endpoint.
1. Use the KEY 1 value for AZURE_OPENAI_API_KEY
1. Use the Endpoint value for AZURE_OPENAI_ENDPOINT

Next, we need the endpoints for the specific models we've deployed.

1. Click the **Model deployments** option in the sidebar (left menu) for Azure OpenAI resource.
1. In the destination page, click **Go to Microsoft Foundry portal** (or **Manage Deployments**, depending on your resource type)

This will take you to the Microsoft Foundry portal, where we'll find the other values as described below.

## Configure Azure OpenAI: From Microsoft Foundry portal

1. Navigate to the [Microsoft Foundry portal](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **from your resource** as described above.
1. Click the **Deployments** tab (sidebar, left) to view currently deployed models.
1. If your desired model is not deployed, use **Deploy model** to deploy it from the [model catalog](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. You will need a _text-generation_ model - use **gpt-6-luna**, version **2026-09-22**, after completing the lifecycle checks above.
1. You will need a _text-embedding_ model - we recommend **text-embedding-3-small**

Now update the environment variables to reflect the _Deployment name_ used. This will typically be the same as the model name unless you changed it explicitly. So, as an example, you might have:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-6-luna'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Don't forget to save the .env file when done**. You can now exit the file and return to the instructions for running the notebook.

## Configure OpenAI: From Profile

Your OpenAI API key can be found in your [OpenAI account](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). If you don't have one, you can sign up for an account and create an API key. Once you have the key, you can use it to populate the `OPENAI_API_KEY` variable in the `.env` file.

## Configure Hugging Face: From Profile

Your Hugging Face token can be found in your profile under [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Don't post or share these publicly. Instead, create a new token for this project usage and copy that into the `.env` file under the `HUGGING_FACE_API_KEY` variable. _Note:_ This is technically not an API key but is used for authentication so we are keeping that naming convention for consistency.

## Configure Microsoft Foundry Models: From Portal

> **Note:** Microsoft Foundry Models offers a multi-provider model catalogue. Usage is not necessarily free: check subscription billing, model pricing and quotas. Existing course samples use the standard OpenAI SDK through a resource's `/openai/v1/` endpoint.

1. Go to [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) and create (or open) a Foundry project.
1. Browse the [model catalog](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) and deploy `gpt-6-luna` version `2026-09-22` in a supported region and deployment type.
1. Copy the **resource base URL** for `AZURE_INFERENCE_ENDPOINT`: `https://<resource-name>.services.ai.azure.com`, without `/models` or `/api/projects/...`.
1. For a key-based sample, obtain the resource key only if your organization permits local/key authentication, and set `AZURE_INFERENCE_CREDENTIAL`. If keys are disabled, use the keyless sample below rather than changing the resource's security settings. The samples append `/openai/v1/`; each model still needs its own deployment and compatibility check.

### Lesson 06: keyless text generation

The [standalone recipe sample](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
supports **Microsoft Entra ID**, which uses your signed-in identity instead of a
stored model key. This keeps the recipe exercise intact on a resource where keys
are disabled. Other `githubmodels-*` samples still require their documented keys;
this switch does not silently migrate them.

Use an identity with permission to invoke the model, such as **Cognitive Services
OpenAI User** at the appropriate resource scope, and follow the
[keyless request example](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst#usage).
Sign in with `az login` if needed and select your subscription. An administrator
must handle any missing access; this sample does not create roles, resources or
deployments.

In the repository's ignored `.env`, set:

```env
AZURE_INFERENCE_AUTH=entra
AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
AZURE_INFERENCE_CHAT_MODEL=<your-gpt-6-luna-deployment-name>
```

The first value selects authentication. The second is the resource address, not
the project address. The third is an **existing deployment name**, which can differ
from the catalog model name. `AZURE_INFERENCE_CREDENTIAL` is ignored in Entra mode.

Create the separate Lesson 06 Python environment described in the local setup
guide, then run these commands from the repository root:

```shell
python -m pip install -r 06-text-generation-apps/python/requirements.txt
python 06-text-generation-apps/python/githubmodels-app.py
```

The sample uses `AzureCliCredential` and a refreshable token provider for the
`https://cognitiveservices.azure.com/.default` scope. It makes one billable
Responses request with a bounded output budget. Keep the key-based default when
using an existing permitted key setup. Invalid authentication choices fail
explicitly rather than falling back to another identity.

### Lesson 17: keyless agent setup

[Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) uses the **project
endpoint**, not the resource base URL above. It requires Python 3.12+ (or the .NET 8
SDK), a model deployment and an Entra identity with the **Foundry User** role
(previously **Azure AI User**) at the
appropriate scope. Resource/deployment creation requires additional permissions.
Follow the [Foundry resource quickstart](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Run `az login`, select your subscription, then copy Lesson 17's
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) to `.env` in that lesson directory:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-6-luna-deployment-name>
```

Install the lesson's pinned requirements instead of adding Agent Framework to the
course-wide environment. The examples use `AzureCliCredential` in Python and
`DefaultAzureCredential` in .NET. For deployed applications, configure a managed
identity explicitly. No model API key or GitHub credential is needed.

## Offline / Local Providers

On-device inference means the model processes the prompt on your computer rather
than sending it to a cloud resource. This can be useful for exploring small
language models, but installing a local runtime does not make every course
assignment compatible with it.

Start with the [Lesson 19 text diagnostic](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic)
on your native machine. Foundry Local needs internet access for initial model and
execution-provider downloads. Its [CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
and [REST API](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
remain preview; a six-month support horizon has not been established.

| Course objective | Foundry Local status in this review |
| --- | --- |
| Basic text generation and a simple prompt | Cached Phi text diagnostic passed via CLI and OpenAI Chat Completions; optional preview path only. |
| Temperature comparisons in lessons 04/06 | A single local response is not a comparison exercise or model-quality validation. The cloud GPT-6 sampling path remains separate. |
| Embeddings and RAG in lessons 07/08/15/20 | Not validated locally. Check an actual embedding model and regenerate all stored vectors; text-generation support is insufficient. |
| Image generation/editing in lesson 09 | No equivalent local image-generation lab validated. Image input on a vision model is not image output. |
| Function tools and hosted agents in lessons 11/17 | Not validated locally. A catalog `supportsToolCalling` flag does not prove that tool calls work. In this review, `mistral-nemo-12b-instruct-generic-cpu:1` had that flag, but Foundry Local returned a server error when the request offered a function tool. No local tool loop, hosted service or state-management test passed. |
| SFT in lesson 18 | Not supplied by the local text diagnostic; do not replace training with inference. |
| Mistral generation in lesson 20 | The downloaded `mistral-nemo-12b-instruct-generic-cpu:1` variant (about 7 GB) answered one short prompt and one Spanish translation. Its function-tool request failed. These checks cannot certify the Large/Small comparison or RAG exercise. |
| Meta tools/vision in lesson 21 | No Meta/Llama entry was returned by the checked local catalog. No Foundry Local replacement is claimed. |

[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) is a separate local
runtime discussed in Lesson 19. Its model support and lifecycle need their own
checks; it is not an automatically approved fallback for blocked Foundry labs.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->