# Pagpili at Pag-configure ng Provider ng LLM 🔑

Maaari ring i-setup ang mga takdang-aralin para gumana sa isa o higit pang deployment ng Large Language Model (LLM) sa pamamagitan ng suportadong service provider tulad ng OpenAI, Azure o Hugging Face. Nagbibigay ang mga ito ng _naka-host na endpoint_ (API) na maa-access natin sa pamamagitan ng programa gamit ang mga tamang kredensyal (API key o token). Sa kursong ito, tatalakayin natin ang mga provider na ito:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) na may iba't ibang modelo, kabilang ang pangunahing serye ng GPT.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) para sa mga modelo ng OpenAI na nakatuon sa kahandaan para sa mga enterprise
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) para sa mga modelo mula sa OpenAI, Meta, Mistral, Cohere, Microsoft at iba pa, na may pagpapatotoo sa pamamagitan ng Microsoft Entra ID o resource API key gaya ng sinusuportahan ng endpoint
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) para sa mga open-source na modelo at inference server
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) o [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) kung mas gusto mong patakbuhin ang mga modelo nang ganap na offline sa sarili mong device, nang hindi nangangailangan ng cloud subscription

**Kakailanganin mong gamitin ang sarili mong mga account para sa mga pagsasanay na ito**. Opsyonal ang mga takdang-aralin kaya maaari mong piliing mag-setup ng isa, lahat - o wala - sa mga provider batay sa iyong mga interes. Narito ang ilang gabay sa pag-sign up:

| Pag-sign up | Gastos | API Key | Playground | Mga Komento |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Pagpepresyo](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Batay sa proyekto](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Walang code, Web](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Maraming available na modelo |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Pagpepresyo](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [Mabilisang pagsisimula ng SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Mabilisang pagsisimula ng Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Dapat mag-apply nang maaga para sa access](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Pagpepresyo](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Pag-setup ng proyekto](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry Playground](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Kailangan ng Azure subscription; tingnan ang mga singil sa modelo/tool, pagiging kwalipikado sa trial at mga quota |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Pagpepresyo](https://huggingface.co/pricing) | [Mga access token](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Limitado ang mga modelo sa Hugging Chat](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Libre (tumatakbo sa iyong device) | Hindi kailangan | [Lokal na CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | Ganap na offline, endpoint na tugma sa OpenAI |
| | | | | |

Sundin ang mga tagubilin sa ibaba para _i-configure_ ang repositoryong ito upang magamit sa iba't ibang provider. Ang mga takdang-aralin na nangangailangan ng partikular na provider ay magkakaroon ng isa sa mga tag na ito sa filename:

- `aoai` - nangangailangan ng Azure OpenAI endpoint, key
- `oai` - nangangailangan ng OpenAI endpoint, key
- `hf` - nangangailangan ng Hugging Face token
- `githubmodels` - legacy na prefix ng filename; nangangailangan ang mga inilipat na sample na ito ng Microsoft Foundry Models endpoint at key

Maaari mong i-configure ang isa, wala, o lahat ng provider. Magbibigay lang ng error ang mga kaugnay na takdang-aralin kung walang mga kredensyal.

## Gumawa ng `.env` file

Ipinapalagay naming nabasa mo na ang gabay sa itaas at nag-sign up na sa kaugnay na provider, at nakuha mo na ang mga kinakailangang kredensyal sa pagpapatotoo (API_KEY o token). Para sa Azure OpenAI, ipinapalagay din naming mayroon kang wastong deployment ng Azure OpenAI Service (endpoint) na may kahit isang GPT model na naka-deploy para sa pagkumpleto ng chat.

Ang susunod na hakbang ay i-configure ang iyong **mga lokal na environment variable** gaya ng sumusunod:

1. Hanapin sa root folder ang isang `.env.copy` file na dapat may nilalamang tulad nito:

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

2. Kopyahin ang file na iyon sa `.env` gamit ang command sa ibaba. _Naka-gitignore_ ang file na ito para mapanatiling ligtas ang mga sikreto.

   ```bash
   cp .env.copy .env
   ```

3. Punan ang mga value (palitan ang mga placeholder sa kanang bahagi ng `=`) gaya ng inilalarawan sa susunod na seksyon.

4. (Opsyonal) Kung gumagamit ka ng GitHub Codespaces, maaari mong i-save ang mga environment variable bilang _Codespaces secrets_ na kaugnay ng repositoryong ito. Sa ganitong kaso, hindi mo na kailangang mag-setup ng lokal na .env file. **Gayunpaman, tandaan na gagana lang ang opsyong ito kung gumagamit ka ng GitHub Codespaces.** Kakailanganin mo pa ring mag-setup ng .env file kung sa halip ay Docker Desktop ang ginagamit mo.

## Punan ang `.env` file

Tingnan natin nang mabilis ang mga pangalan ng variable para maunawaan kung ano ang kinakatawan ng mga ito:

| Variable  | Paglalarawan  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Ito ang user access token na na-setup mo sa iyong profile |
| OPENAI_API_KEY | Ito ang authorization key para magamit ang serbisyo para sa mga endpoint ng OpenAI na hindi Azure |
| AZURE_OPENAI_API_KEY | Ito ang authorization key para magamit ang serbisyong iyon |
| AZURE_OPENAI_ENDPOINT | Ito ang naka-deploy na endpoint para sa isang Azure OpenAI resource |
| AZURE_OPENAI_DEPLOYMENT | Ito ang endpoint ng deployment ng modelong _text generation_ |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Ito ang endpoint ng deployment ng modelong _text embeddings_ |
| AZURE_INFERENCE_ENDPOINT | Ito ang base endpoint ng iyong Microsoft Foundry resource (hal. `https://<resource-name>.services.ai.azure.com`), na ginagamit para sa Microsoft Foundry Models. Idinadagdag ng mga sample ang `/openai/v1/` dito |
| AZURE_INFERENCE_CREDENTIAL | Ito ang API key para sa iyong Microsoft Foundry project |
| | |

Tandaan: Tumutukoy ang huling dalawang Azure OpenAI variable sa default na modelo para sa pagkumpleto ng chat (text generation) at vector search (embeddings). Ilalarawan ang mga tagubilin sa pag-set up ng mga ito sa mga kaugnay na takdang-aralin.

## I-configure ang Azure OpenAI: Mula sa Portal

> **Tandaan:** Bahagi na ngayon ng [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) ang Azure OpenAI Service. Makikita pa rin ang mga resource at deployment sa Azure Portal, ngunit isinasagawa na ngayon ang pang-araw-araw na pamamahala ng modelo (mga deployment, playground, pagsubaybay) sa Foundry portal sa halip na sa dating standalone na "Azure OpenAI Studio".

Makikita ang mga value ng Azure OpenAI endpoint at key sa [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst), kaya magsimula tayo roon.

1. Pumunta sa [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. I-click ang opsyong **Keys and Endpoint** sa sidebar (menu sa kaliwa).
1. I-click ang **Show Keys** - dapat mong makita ang sumusunod: KEY 1, KEY 2 at Endpoint.
1. Gamitin ang value ng KEY 1 para sa AZURE_OPENAI_API_KEY
1. Gamitin ang value ng Endpoint para sa AZURE_OPENAI_ENDPOINT

Susunod, kailangan natin ang mga endpoint para sa mga partikular na modelong na-deploy natin.

1. I-click ang opsyong **Model deployments** sa sidebar (menu sa kaliwa) para sa Azure OpenAI resource.
1. Sa pupuntahang pahina, i-click ang **Go to Microsoft Foundry portal** (o **Manage Deployments**, depende sa uri ng iyong resource)

Dadalhin ka nito sa Microsoft Foundry portal, kung saan natin makikita ang iba pang value gaya ng inilalarawan sa ibaba.

## I-configure ang Azure OpenAI: Mula sa Microsoft Foundry portal

1. Pumunta sa [Microsoft Foundry portal](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **mula sa iyong resource** gaya ng inilarawan sa itaas.
1. I-click ang tab na **Deployments** (sidebar, kaliwa) para makita ang mga kasalukuyang naka-deploy na modelo.
1. Kung hindi naka-deploy ang gusto mong modelo, gamitin ang **Deploy model** para i-deploy ito mula sa [model catalog](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Kakailanganin mo ng modelong _text-generation_ - inirerekomenda namin ang: **gpt-5-mini**
1. Kakailanganin mo ng modelong _text-embedding_ - inirerekomenda namin ang **text-embedding-3-small**

I-update ngayon ang mga environment variable upang tumugma sa ginamit na _Deployment name_. Karaniwan, kapareho ito ng pangalan ng modelo maliban kung tahasan mo itong pinalitan. Kaya, bilang halimbawa, maaari kang magkaroon ng:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Huwag kalimutang i-save ang .env file kapag tapos ka na**. Maaari mo nang isara ang file at bumalik sa mga tagubilin para patakbuhin ang notebook.

## I-configure ang OpenAI: Mula sa Profile

Makikita ang iyong OpenAI API key sa iyong [OpenAI account](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Kung wala ka pa nito, maaari kang mag-sign up para sa account at gumawa ng API key. Kapag mayroon ka na ng key, magagamit mo ito para punan ang variable na `OPENAI_API_KEY` sa file na `.env`.

## I-configure ang Hugging Face: Mula sa Profile

Makikita ang iyong Hugging Face token sa iyong profile sa ilalim ng [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Huwag itong i-post o ibahagi sa publiko. Sa halip, gumawa ng bagong token para sa paggamit sa proyektong ito at kopyahin ito sa file na `.env` sa ilalim ng variable na `HUGGING_FACE_API_KEY`. _Tandaan:_ Sa teknikal na aspeto, hindi ito API key ngunit ginagamit ito para sa pagpapatotoo, kaya pinananatili natin ang kumbensyong iyon sa pagpapangalan para sa pagiging pare-pareho.

## I-configure ang Microsoft Foundry Models: Mula sa Portal

> **Tandaan:** Nag-aalok ang Microsoft Foundry Models ng multi-provider na katalogo ng mga modelo. Hindi nangangahulugang libre ang paggamit nito: tingnan ang pagsingil sa subscription, pagpepresyo ng modelo at mga quota. Ginagamit ng mga kasalukuyang sample ng kurso ang karaniwang OpenAI SDK sa pamamagitan ng `/openai/v1/` endpoint ng isang resource.

1. Pumunta sa [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) at gumawa (o magbukas) ng Foundry project.
1. I-browse ang [model catalog](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) at mag-deploy ng modelo, halimbawa `gpt-5-mini`.
1. Sa pahina ng **Overview** ng proyekto, kopyahin ang **endpoint** at **API key**.
1. Gamitin ang value ng key para sa `AZURE_INFERENCE_CREDENTIAL` at ang base URL ng resource para sa `AZURE_INFERENCE_ENDPOINT` sa iyong `.env` file - ang `https://<resource-name>.services.ai.azure.com` lamang, nang walang anumang panlaping `/models` o `/api/projects/...`. Idinadagdag ng mga sample ang `/openai/v1/` dito at ginagamit ang SDK na `openai`, kaya gumagana ang parehong endpoint para sa mga modelo ng OpenAI (hal. `gpt-5-mini`) at iba pang modelo sa katalogo (hal. `Llama-3.3-70B-Instruct`).

### Aralin 17: pag-setup ng agent nang walang key

Ginagamit ng [Aralin 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) ang **project
endpoint**, hindi ang base URL ng resource sa itaas. Nangangailangan ito ng Python 3.11+ (o ng .NET 8
SDK), deployment ng modelo at Entra identity na may tungkuling **Foundry User**
(dating **Azure AI User**) sa
naaangkop na saklaw. Nangangailangan ng karagdagang pahintulot ang paggawa ng resource/deployment.
Sundin ang [mabilisang pagsisimula para sa Foundry resource](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Patakbuhin ang `az login`, piliin ang iyong subscription, pagkatapos ay kopyahin ang
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) ng Aralin 17 papunta sa `.env` sa direktoryo ng araling iyon:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

I-install ang mga naka-pin na requirement ng aralin sa halip na idagdag ang Agent Framework sa
environment ng buong kurso. Ginagamit ng mga halimbawa ang `AzureCliCredential` sa Python at
`DefaultAzureCredential` sa .NET. Para sa mga na-deploy na application, tahasang i-configure ang isang managed
identity. Hindi kailangan ng API key para sa modelo o kredensyal ng GitHub.

## Mga Offline / Lokal na Provider

Kung mas gusto mong hindi gumamit ng cloud subscription, maaari kang magpatakbo ng mga open model na tugma rito nang direkta sa sarili mong device:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - Runtime ng Microsoft na tumatakbo sa device. Awtomatiko nitong pinipili ang pinakamahusay na execution provider (NPU, GPU, o CPU) at nagbibigay ito ng endpoint na tugma sa OpenAI, kaya maaari mong gamitin muli ang karamihan sa sample code ng kursong ito nang may kaunting pagbabago. Tingnan ang [dokumentasyon ng Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) para makapagsimula, o i-install ito gamit ang `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - isang tanyag na alternatibo para magpatakbo nang lokal ng mga open model gaya ng Llama, Phi, Mistral at Gemma.

Tingnan ang [Aralin 19: Pagbuo gamit ang mga SLM](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) para sa mga praktikal na halimbawa gamit ang dalawang opsyon.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->