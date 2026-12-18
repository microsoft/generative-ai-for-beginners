# Pagpili at Pag-configure ng LLM Provider 🔑

Mga Takdang-Aralin **ay** maaari ring i-setup upang gumana sa isa o higit pang Large Language Model (LLM) deployment sa pamamagitan ng sinusuportahang service provider gaya ng OpenAI, Azure o Hugging Face. Nagbibigay ang mga ito ng _naka-host na endpoint_ (API) na maa-access natin sa pamamagitan ng programa gamit ang wastong mga kredensyal (API key o token). Sa kursong ito, tatalakayin natin ang mga provider na ito:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) na may iba’t ibang modelo, kabilang ang pangunahing serye ng GPT.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) para sa mga modelo ng OpenAI na nakatuon sa kahandaan para sa enterprise
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) para sa mga modelo mula sa OpenAI, Meta, Mistral, Cohere, Microsoft at iba pa, na gumagamit ng pagpapatotoo sa pamamagitan ng Microsoft Entra ID o resource API key ayon sa suportado ng endpoint
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) para sa mga open-source na modelo at inference server
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) o [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) kung mas gusto mong patakbuhin ang mga modelo nang ganap na offline sa sarili mong device, nang hindi nangangailangan ng cloud subscription

**Kakailanganin mong gamitin ang sarili mong mga account para sa mga pagsasanay na ito**. Opsyonal ang mga takdang-aralin kaya maaari kang pumili ng isa, lahat—o wala—sa mga provider, ayon sa iyong mga interes. Narito ang ilang gabay sa pag-sign up:

| Pag-sign up | Gastos | API Key | Playground | Mga Komento |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Pagpepresyo](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Batay sa proyekto](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Walang code, Web](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | May maraming modelong mapagpipilian |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Pagpepresyo](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK Quickstart](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studio Quickstart](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Kailangang mag-apply nang maaga para sa access](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Pagpepresyo](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Pag-setup ng proyekto](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry Playground](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Kailangan ng Azure subscription; tingnan ang modelo/mga singil sa tool, pagiging kwalipikado sa trial at mga quota |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Pagpepresyo](https://huggingface.co/pricing) | [Mga Access Token](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Limitado ang mga modelong nasa Hugging Chat](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Libre (tumatakbo sa iyong device) | Hindi kailangan | [Lokal na CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | Ganap na offline, OpenAI-compatible na endpoint |
| | | | | |

Sundin ang mga tagubilin sa ibaba upang _i-configure_ ang repository na ito para magamit sa iba’t ibang provider. Ang mga takdang-araling nangangailangan ng partikular na provider ay magkakaroon ng isa sa mga tag na ito sa pangalan ng file:

- `aoai` - nangangailangan ng Azure OpenAI endpoint at key
- `oai` - nangangailangan ng OpenAI endpoint at key
- `hf` - nangangailangan ng Hugging Face token
- `githubmodels` - lumang prefix ng pangalan ng file; nangangailangan ang mga inilipat na sample na ito ng Microsoft Foundry Models endpoint at key

Maaari kang mag-configure ng isa, wala o lahat ng provider. Magbibigay lang ng error ang mga kaugnay na takdang-aralin kung walang mga kredensyal.

## Gumawa ng `.env` file

Ipagpapalagay naming nabasa mo na ang gabay sa itaas, nag-sign up ka na sa kaugnay na provider, at nakuha mo na ang kinakailangang mga kredensyal sa pagpapatotoo (API_KEY o token). Para sa Azure OpenAI, ipagpapalagay din naming mayroon kang wastong deployment ng Azure OpenAI Service (endpoint) na may kahit isang GPT model na naka-deploy para sa pagkumpleto ng chat.

Ang susunod na hakbang ay i-configure ang iyong **mga lokal na variable ng environment** gaya ng sumusunod:

1. Hanapin sa root folder ang isang `.env.copy` file na dapat maglaman ng ganitong nilalaman:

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

2. Kopyahin ang file na iyon sa `.env` gamit ang command sa ibaba. Ang file na ito ay _saklaw ng gitignore_, upang mapanatiling ligtas ang mga lihim.

   ```bash
   cp .env.copy .env
   ```

3. Punan ang mga value (palitan ang mga placeholder sa kanang bahagi ng `=`) gaya ng inilalarawan sa susunod na seksyon.

4. (Opsyon) Kung gumagamit ka ng GitHub Codespaces, maaari mong i-save ang mga variable ng environment bilang _mga Codespaces secret_ na nauugnay sa repository na ito. Kung ganoon, hindi mo na kailangang mag-setup ng lokal na .env file. **Gayunman, tandaan na gagana lang ang opsyong ito kung gumagamit ka ng GitHub Codespaces.** Kakailanganin mo pa ring mag-setup ng .env file kung Docker Desktop ang gagamitin mo sa halip.

## Punan ang `.env` file

Tingnan natin nang mabilis ang mga pangalan ng variable para maunawaan kung ano ang tinutukoy ng mga ito:

| Variable  | Paglalarawan  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Ito ang user access token na na-setup mo sa iyong profile |
| OPENAI_API_KEY | Ito ang authorization key para magamit ang serbisyo sa mga endpoint na hindi Azure OpenAI |
| AZURE_OPENAI_API_KEY | Ito ang authorization key para magamit ang serbisyong iyon |
| AZURE_OPENAI_ENDPOINT | Ito ang naka-deploy na endpoint para sa Azure OpenAI resource |
| AZURE_OPENAI_DEPLOYMENT | Ito ang _pagbuo ng text_ model deployment endpoint |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Ito ang _text embeddings_ model deployment endpoint |
| AZURE_INFERENCE_ENDPOINT | Ito ang base endpoint ng iyong Microsoft Foundry resource (hal. `https://<resource-name>.services.ai.azure.com`), na ginagamit para sa Microsoft Foundry Models. Idinadagdag ng mga sample ang `/openai/v1/` dito |
| AZURE_INFERENCE_CREDENTIAL | Ito ang API key para sa iyong Microsoft Foundry project |
| | |

Paalala: Tinutukoy ng huling dalawang Azure OpenAI variable ang default na modelo para sa pagkumpleto ng chat (pagbuo ng text) at paghahanap ng vector (mga embedding) ayon sa pagkakasunod-sunod. Ilalarawan sa mga kaugnay na takdang-aralin ang mga tagubilin sa pag-set up ng mga ito.

## I-configure ang Azure OpenAI: Mula sa Portal

> **Paalala:** Bahagi na ngayon ng [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)ang Azure OpenAI Service. Makikita pa rin ang mga resource at deployment sa Azure Portal, ngunit ang pang-araw-araw na pamamahala ng modelo (mga deployment, playground, pagsubaybay) ay ginagawa na ngayon sa Foundry portal sa halip na sa dating hiwalay na “Azure OpenAI Studio.”

Makikita ang mga value ng Azure OpenAI endpoint at key sa [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) kaya doon tayo magsimula.

1. Pumunta sa [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. I-click ang opsyong **Keys and Endpoint** sa sidebar (menu sa kaliwa).
1. I-click ang **Show Keys** —dapat mong makita ang mga sumusunod: KEY 1, KEY 2 at Endpoint.
1. Gamitin ang value ng KEY 1 para sa AZURE_OPENAI_API_KEY
1. Gamitin ang value ng Endpoint para sa AZURE_OPENAI_ENDPOINT

Susunod, kailangan natin ang mga endpoint para sa mga partikular na modelong na-deploy natin.

1. I-click ang **Model deployments** opsyon sa sidebar (menu sa kaliwa) para sa Azure OpenAI resource.
1. Sa pahinang pupuntahan, i-click ang **Go to Microsoft Foundry portal** (o **Manage Deployments**, depende sa uri ng iyong resource)

Dadalhin ka nito sa Microsoft Foundry portal, kung saan makikita natin ang iba pang value gaya ng inilalarawan sa ibaba.

## I-configure ang Azure OpenAI: Mula sa Microsoft Foundry portal

1. Pumunta sa [Microsoft Foundry portal](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **mula sa iyong resource** gaya ng inilalarawan sa itaas.
1. I-click ang tab na **Deployments** tab (sidebar, sa kaliwa) para makita ang mga kasalukuyang naka-deploy na modelo.
1. Kung hindi naka-deploy ang modelong gusto mo, gamitin ang **Deploy model** para i-deploy ito mula sa [model catalog](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Kakailanganin mo ng _text-generation_ modelo—inirerekomenda namin ang: **gpt-5-mini**
1. Kakailanganin mo ng _text-embedding_ modelo—inirerekomenda namin ang **text-embedding-3-small**

I-update ngayon ang mga variable ng environment upang tumugma sa _Deployment name_ na ginamit. Karaniwan, kapareho ito ng pangalan ng modelo maliban kung hayagan mo itong binago. Halimbawa, maaaring ganito ang mayroon ka:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Huwag kalimutang i-save ang .env file kapag tapos ka na**. Maaari mo nang isara ang file at bumalik sa mga tagubilin sa pagpapatakbo ng notebook.

## I-configure ang OpenAI: Mula sa Profile

Makikita ang iyong OpenAI API key sa iyong [OpenAI account](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Kung wala ka pa nito, maaari kang mag-sign up para sa account at gumawa ng API key. Kapag mayroon ka na nito, magagamit mo ito para punan ang `OPENAI_API_KEY` variable sa `.env` file.

## I-configure ang Hugging Face: Mula sa Profile

Makikita ang iyong Hugging Face token sa iyong profile, sa ilalim ng [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Huwag itong ilathala o ibahagi sa publiko. Sa halip, gumawa ng bagong token para sa proyektong ito at kopyahin iyon sa `.env` file sa ilalim ng `HUGGING_FACE_API_KEY` variable. _Paalala:_ Sa teknikal na aspeto, hindi ito API key ngunit ginagamit ito para sa pagpapatotoo, kaya pinananatili namin ang katawagang iyon para sa pagkakapare-pareho.

## I-configure ang Microsoft Foundry Models: Mula sa Portal

> **Paalala:** Nag-aalok ang Microsoft Foundry Models ng katalogo ng mga modelong mula sa iba’t ibang provider. Hindi palaging libre ang paggamit: tingnan ang pagsingil sa subscription, pagpepresyo ng modelo at mga quota. Ginagamit ng mga kasalukuyang sample ng kurso ang karaniwang OpenAI SDK sa pamamagitan ng isang resource `/openai/v1/` endpoint.

1. Pumunta sa [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) at gumawa ng (o magbukas ng) Foundry project.
1. Tingnan ang [model catalog](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) at mag-deploy ng modelo, halimbawa `gpt-5-mini`.
1. Sa pahina ng **Overview** ng proyekto, kopyahin ang **endpoint** at ang **API key**.
1. Gamitin ang key value para sa `AZURE_INFERENCE_CREDENTIAL` at ang base URL ng resource para sa `AZURE_INFERENCE_ENDPOINT` sa iyong `.env` file— `https://<resource-name>.services.ai.azure.com`lang `/models` o `/api/projects/...` suffix. Idinaragdag ng mga sample ang `/openai/v1/` dito at ginagamit ang `openai` SDK, kaya gumagana ang parehong endpoint para sa mga modelo ng OpenAI (hal. `gpt-5-mini`) at iba pang modelo sa katalogo (hal. `Llama-3.3-70B-Instruct`).

### Aralin 17: pag-set up ng agent nang walang key

[Aralin 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) ay gumagamit ng **project
endpoint**, at hindi ng resource base URL sa itaas. Nangangailangan ito ng Python 3.12+ (o ng .NET 8
SDK), isang model deployment at Entra identity na may tungkuling **Foundry User** role
(dating tinatawag na **Azure AI User**) sa
naaangkop na saklaw. Nangangailangan ng karagdagang mga pahintulot ang paggawa ng resource/at deployment.
Sundin ang [Foundry resource quickstart](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Patakbuhin ang `az login`, piliin ang iyong subscription, pagkatapos ay kopyahin ang
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) papunta sa `.env` sa direktoryo ng araling iyon:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

I-install ang mga naka-pin na requirement ng aralin sa halip na idagdag ang Agent Framework sa
buong-kursong environment. Ginagamit ng mga halimbawa ang `AzureCliCredential` sa Python at
`DefaultAzureCredential` sa .NET. Para sa mga naka-deploy na application, tahasang i-configure ang managed
identity. Hindi kailangan ng model API key o GitHub credential.

## Offline / Mga Lokal na Provider

Kung ayaw mong gumamit ng cloud subscription, maaari kang magpatakbo ng mga katugmang open model nang direkta sa sarili mong device:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** —runtime ng Microsoft na tumatakbo sa device. Awtomatiko nitong pinipili ang pinakamahusay na execution provider (NPU, GPU o CPU) at nagbibigay ito ng OpenAI-compatible na endpoint, kaya magagamit mo muli ang karamihan sa sample code sa kursong ito nang kaunti lang ang pagbabago. Tingnan ang [dokumentasyon ng Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) para makapagsimula, o mag-install gamit ang `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** —isang popular na alternatibo para magpatakbo nang lokal ng mga open model gaya ng Llama, Phi, Mistral at Gemma.

Tingnan ang [Aralin 19: Pagbuo gamit ang mga SLM](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) para sa mga praktikal na halimbawang gumagamit ng parehong opsyon.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->