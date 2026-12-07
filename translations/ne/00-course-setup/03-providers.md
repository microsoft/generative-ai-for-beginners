# LLM प्रदायक छान्ने र कन्फिगर गर्ने 🔑

असाइनमेन्टहरूलाई **सम्भवतः** एक वा बढी ठूला भाषा मोडेल (LLM) डिप्लोयमेन्टहरूसँग OpenAI, Azure वा Hugging Face जस्ता समर्थित सेवा प्रदायकमार्फत काम गर्ने गरी पनि सेट अप गर्न सकिन्छ। यी प्रदायकहरूले _होस्ट गरिएको एन्डपोइन्ट_ (API) उपलब्ध गराउँछन्, जसलाई हामी सही प्रमाणीकरण विवरण प्रयोग गरी प्रोग्राममार्फत पहुँच गर्न सक्छौँ (API कुञ्जी वा टोकन)। यस पाठ्यक्रममा हामी यी प्रदायकहरूको चर्चा गर्छौँ:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) मुख्य GPT शृङ्खलासहित विविध मोडेलहरूका लागि।
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) इन्टरप्राइज तयारीमा केन्द्रित OpenAI मोडेलहरूका लागि
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) OpenAI, Meta, Mistral, Cohere, Microsoft लगायतका मोडेलहरूका लागि, एन्डपोइन्टले समर्थन गरेअनुसार Microsoft Entra ID वा रिसोर्स API कुञ्जी प्रमाणीकरणसहित
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) खुला स्रोत मोडेलहरू र इन्फरेन्स सर्भरका लागि
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) वा [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) यदि तपाईं क्लाउड सदस्यता बिना आफ्नै उपकरणमा मोडेलहरू पूर्ण रूपमा अफलाइन चलाउन चाहनुहुन्छ भने

**यी अभ्यासहरूका लागि तपाईंले आफ्नै खाताहरू प्रयोग गर्नुपर्नेछ**. असाइनमेन्टहरू ऐच्छिक छन्, त्यसैले तपाईं आफ्नो रुचिअनुसार एउटा, सबै वा कुनै पनि प्रदायक सेट अप नगर्ने छनोट गर्न सक्नुहुन्छ। साइन अपका लागि केही मार्गदर्शन:

| साइन अप | लागत | API कुञ्जी | प्लेग्राउन्ड | टिप्पणी |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [मूल्य निर्धारण](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [प्रोजेक्टमा आधारित](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [नो-कोड, वेब](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | धेरै मोडेलहरू उपलब्ध |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [मूल्य निर्धारण](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK क्विकस्टार्ट](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studio क्विकस्टार्ट](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [पहुँचका लागि अग्रिम आवेदन दिनुपर्छ](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [मूल्य निर्धारण](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [प्रोजेक्ट सेटअप](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry प्लेग्राउन्ड](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Azure सदस्यता आवश्यक; मोडेल/उपकरण शुल्क, परीक्षणको योग्यता र कोटाहरू जाँच्नुहोस् |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [मूल्य निर्धारण](https://huggingface.co/pricing) | [पहुँच टोकनहरू](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat मा सीमित मोडेलहरू छन्](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | निःशुल्क (तपाईंको उपकरणमा चल्छ) | आवश्यक छैन | [लोकल CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | पूर्ण रूपमा अफलाइन, OpenAI-सँग मिल्दो एन्डपोइन्ट |
| | | | | |

विभिन्न प्रदायकहरूसँग प्रयोग गर्न यो रिपोजिटरी _कन्फिगर_ गर्न तलका निर्देशनहरू पालना गर्नुहोस्। कुनै विशिष्ट प्रदायक आवश्यक पर्ने असाइनमेन्टको फाइल नाममा यीमध्ये एउटा ट्याग हुनेछ:

- `aoai` - Azure OpenAI एन्डपोइन्ट र कुञ्जी आवश्यक
- `oai` - OpenAI एन्डपोइन्ट र कुञ्जी आवश्यक
- `hf` - Hugging Face टोकन आवश्यक
- `githubmodels` - पुरानो फाइल नाम उपसर्ग; यी स्थानान्तरित नमुनाहरूलाई Microsoft Foundry Models एन्डपोइन्ट र कुञ्जी आवश्यक पर्छ

तपाईं एउटा, कुनै पनि होइन वा सबै प्रदायक कन्फिगर गर्न सक्नुहुन्छ। प्रमाणीकरण विवरण नभएमा सम्बन्धित असाइनमेन्टहरूमा त्रुटि आउनेछ।

## सिर्जना गर्नुहोस्: `.env` फाइल

हामी तपाईंले माथिको मार्गदर्शन पढिसक्नुभएको, सम्बन्धित प्रदायकमा साइन अप गरिसक्नुभएको र आवश्यक प्रमाणीकरण विवरण प्राप्त गरिसक्नुभएको मान्छौँ (API_KEY वा टोकन)। Azure OpenAI को हकमा, हामी तपाईंको Azure OpenAI Service को मान्य डिप्लोयमेन्ट पनि छ भन्ने मान्छौँ (एन्डपोइन्ट) जसमा च्याट कम्प्लिसनका लागि कम्तीमा एउटा GPT मोडेल डिप्लोय गरिएको छ।

अर्को चरणमा आफ्ना **लोकल वातावरण चरहरू** यसरी कन्फिगर गर्नुहोस्:

1. रुट फोल्डरमा एउटा `.env.copy` फाइल खोज्नुहोस्, जसको सामग्री यस्तो हुनुपर्छ:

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

2. तलको आदेश प्रयोग गरेर त्यो फाइललाई यहाँ प्रतिलिपि गर्नुहोस्: `.env` । यो फाइल _gitignore मा समावेश गरिएको छ_, जसले गर्दा गोप्य विवरणहरू सुरक्षित रहन्छन्।

   ```bash
   cp .env.copy .env
   ```

3. मानहरू भर्नुहोस् (दायाँपट्टिका प्लेसहोल्डरहरू बदल्नुहोस्: `=`) अर्को खण्डमा वर्णन गरिएअनुसार।

4. (विकल्प) यदि तपाईं GitHub Codespaces प्रयोग गर्नुहुन्छ भने, वातावरण चरहरू यस रिपोजिटरीसँग सम्बन्धित _Codespaces गोप्य विवरणहरू_ का रूपमा सुरक्षित गर्न सक्नुहुन्छ। त्यस अवस्थामा तपाईंले लोकल .env फाइल सेट अप गर्नुपर्दैन। **तर ध्यान दिनुहोस्, यो विकल्प GitHub Codespaces प्रयोग गर्दा मात्र काम गर्छ.** यदि तपाईं Docker Desktop प्रयोग गर्नुहुन्छ भने अझै पनि .env फाइल सेट अप गर्नुपर्छ।

## मान भर्नुहोस्: `.env` फाइल

चरका नामहरूले के जनाउँछन् भनेर बुझ्न तिनलाई एक पटक हेरौँ:

| चर  | विवरण  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | यो तपाईंले आफ्नो प्रोफाइलमा सेट अप गर्नुभएको प्रयोगकर्ता पहुँच टोकन हो |
| OPENAI_API_KEY | यो Azure बाहेकका OpenAI एन्डपोइन्टहरूमा सेवा प्रयोग गर्न चाहिने प्राधिकरण कुञ्जी हो |
| AZURE_OPENAI_API_KEY | यो उक्त सेवा प्रयोग गर्न चाहिने प्राधिकरण कुञ्जी हो |
| AZURE_OPENAI_ENDPOINT | यो Azure OpenAI रिसोर्सको डिप्लोय गरिएको एन्डपोइन्ट हो |
| AZURE_OPENAI_DEPLOYMENT | यो _पाठ उत्पादन_ मोडेल डिप्लोयमेन्ट एन्डपोइन्ट हो |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | यो _पाठ एम्बेडिङ_ मोडेल डिप्लोयमेन्ट एन्डपोइन्ट हो |
| AZURE_INFERENCE_ENDPOINT | यो तपाईंको Microsoft Foundry रिसोर्सको आधार एन्डपोइन्ट हो (जस्तै `https://<resource-name>.services.ai.azure.com`)जुन Microsoft Foundry Models का लागि प्रयोग गरिन्छ। नमुनाहरूले `/openai/v1/` यसमा थप्छन् |
| AZURE_INFERENCE_CREDENTIAL | यो तपाईंको Microsoft Foundry प्रोजेक्टको API कुञ्जी हो |
| | |

नोट: अन्तिम दुई Azure OpenAI चरहरूले क्रमशः च्याट कम्प्लिसन (पाठ उत्पादन) र भेक्टर खोज (एम्बेडिङ) का लागि पूर्वनिर्धारित मोडेल जनाउँछन्। तिनलाई सेट गर्ने निर्देशन सम्बन्धित असाइनमेन्टहरूमा दिइनेछ।

## Azure OpenAI कन्फिगर गर्नुहोस्: पोर्टलबाट

> **नोट:** Azure OpenAI Service अहिले [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)को अंश हो। रिसोर्स र डिप्लोयमेन्टहरू अझै पनि Azure Portal मा देखिन्छन्, तर दैनिक मोडेल व्यवस्थापन (डिप्लोयमेन्ट, प्लेग्राउन्ड, निगरानी) अब पुरानो छुट्टै "Azure OpenAI Studio" को सट्टा Foundry पोर्टलमा गरिन्छ।

Azure OpenAI एन्डपोइन्ट र कुञ्जीका मानहरू [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) मा पाइन्छन्, त्यसैले त्यहीँबाट सुरु गरौँ।

1. यहाँ जानुहोस्: [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. साइडबारमा रहेको **Keys and Endpoint** विकल्पमा क्लिक गर्नुहोस् (बायाँपट्टिको मेनु).
1. यहाँ क्लिक गर्नुहोस्: **Show Keys** - तपाईंले KEY 1, KEY 2 र Endpoint देख्नुपर्छ।
1. यसका लागि KEY 1 को मान प्रयोग गर्नुहोस्: AZURE_OPENAI_API_KEY
1. यसका लागि Endpoint को मान प्रयोग गर्नुहोस्: AZURE_OPENAI_ENDPOINT

अब हामीलाई डिप्लोय गरेका विशिष्ट मोडेलहरूका एन्डपोइन्टहरू चाहिन्छ।

1. Azure OpenAI रिसोर्सको साइडबारमा रहेको **Model deployments** विकल्पमा क्लिक गर्नुहोस् (बायाँ मेनु) ।
1. खुलेको पृष्ठमा यहाँ क्लिक गर्नुहोस्: **Go to Microsoft Foundry portal** (वा **Manage Deployments**, तपाईंको रिसोर्सको प्रकारअनुसार)

यसले तपाईंलाई Microsoft Foundry पोर्टलमा लैजान्छ, जहाँ तल वर्णन गरिएअनुसार अन्य मानहरू फेला पार्नेछौँ।

## Azure OpenAI कन्फिगर गर्नुहोस्: Microsoft Foundry पोर्टलबाट

1. माथि वर्णन गरिएअनुसार [Microsoft Foundry पोर्टल](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **मा आफ्नो रिसोर्सबाट** जानुहोस्।
1. हाल डिप्लोय गरिएका मोडेलहरू हेर्न **Deployments** ट्याबमा क्लिक गर्नुहोस् (साइडबार, बायाँ) ।
1. यदि तपाईंले चाहेको मोडेल डिप्लोय गरिएको छैन भने, **Deploy model** प्रयोग गरेर यसलाई यहाँबाट डिप्लोय गर्नुहोस्: [मोडेल क्याटलग](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. तपाईंलाई एउटा _पाठ उत्पादन गर्ने_ मोडेल चाहिन्छ - हाम्रो सिफारिस: **gpt-5-mini**
1. तपाईंलाई एउटा _पाठ एम्बेडिङ_ मोडेल चाहिन्छ - हाम्रो सिफारिस **text-embedding-3-small**

अब प्रयोग गरिएको _डिप्लोयमेन्टको नाम_ प्रतिबिम्बित हुने गरी वातावरण चरहरू अद्यावधिक गर्नुहोस्। तपाईंले स्पष्ट रूपमा परिवर्तन नगरेसम्म यो सामान्यतया मोडेलको नामसँग समान हुनेछ। उदाहरणका लागि, यस्तो हुन सक्छ:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**सकिएपछि .env फाइल सेभ गर्न नबिर्सनुहोस्**. अब तपाईं फाइलबाट बाहिर निस्केर नोटबुक चलाउने निर्देशनहरूमा फर्कन सक्नुहुन्छ।

## OpenAI कन्फिगर गर्नुहोस्: प्रोफाइलबाट

तपाईंको OpenAI API कुञ्जी तपाईंको [OpenAI खातामा](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst)पाइन्छ। यदि खाता छैन भने साइन अप गरेर API कुञ्जी सिर्जना गर्न सक्नुहुन्छ। कुञ्जी प्राप्त भएपछि यसलाई `OPENAI_API_KEY` चरको मान भर्न `.env` फाइलमा प्रयोग गर्न सक्नुहुन्छ।

## Hugging Face कन्फिगर गर्नुहोस्: प्रोफाइलबाट

तपाईंको Hugging Face टोकन तपाईंको प्रोफाइलको [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst)अन्तर्गत पाइन्छ। यी सार्वजनिक रूपमा पोस्ट वा साझा नगर्नुहोस्। बरु, यस प्रोजेक्टमा प्रयोगका लागि नयाँ टोकन सिर्जना गर्नुहोस् र त्यसलाई `.env` फाइलमा रहेको `HUGGING_FACE_API_KEY` चरमा प्रतिलिपि गर्नुहोस्। _नोट::_ प्राविधिक रूपमा यो API कुञ्जी होइन, तर प्रमाणीकरणका लागि प्रयोग हुने भएकाले एकरूपताका लागि हामी यही नामकरण परम्परा राख्दैछौँ।

## Microsoft Foundry Models कन्फिगर गर्नुहोस्: पोर्टलबाट

> **नोट:** Microsoft Foundry Models ले धेरै प्रदायकका मोडेलहरूको क्याटलग प्रदान गर्छ। यसको प्रयोग निःशुल्क नै हुन्छ भन्ने छैन: सदस्यता बिलिङ, मोडेलको मूल्य र कोटाहरू जाँच्नुहोस्। पाठ्यक्रमका विद्यमान नमुनाहरूले रिसोर्सको `/openai/v1/` एन्डपोइन्टमार्फत मानक OpenAI SDK प्रयोग गर्छन्।

1. यहाँ जानुहोस्: [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) र एउटा Foundry प्रोजेक्ट सिर्जना गर्नुहोस् (वा खोल्नुहोस्) ।
1. यहाँका मोडेलहरू हेर्नुहोस्: [मोडेल क्याटलग](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) र एउटा मोडेल डिप्लोय गर्नुहोस्, उदाहरणका लागि `gpt-5-mini`.
1. प्रोजेक्टको **Overview** पृष्ठमा **एन्डपोइन्ट** र **API कुञ्जी प्रतिलिपि गर्नुहोस्**.
1. कुञ्जीको मान यसका लागि प्रयोग गर्नुहोस्: `AZURE_INFERENCE_CREDENTIAL` र रिसोर्सको आधार URL यसका लागि प्रयोग गर्नुहोस्: `AZURE_INFERENCE_ENDPOINT` आफ्नो `.env` फाइलमा - केवल `https://<resource-name>.services.ai.azure.com`प्रयोग गर्नुहोस्, कुनै `/models` वा `/api/projects/...` प्रत्यय बिना। नमुनाहरूले `/openai/v1/` यसमा थप्छन् र `openai` SDK प्रयोग गर्छन्, त्यसैले एउटै एन्डपोइन्ट OpenAI मोडेलहरू (जस्तै `gpt-5-mini`) र क्याटलगका अन्य मोडेलहरू (जस्तै `Llama-3.3-70B-Instruct`).

### पाठ १७: कुञ्जीरहित एजेन्ट सेटअप

[पाठ १७](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) ले माथिको रिसोर्स आधार URL नभई **प्रोजेक्टको
एन्डपोइन्ट**, प्रयोग गर्छ। यसलाई Python 3.11+ (वा .NET 8
SDK), एउटा मोडेल डिप्लोयमेन्ट र **Foundry User** भूमिका भएको Entra पहिचान चाहिन्छ
(पहिले **Azure AI User**) जुन
उपयुक्त स्कोपमा हुनुपर्छ। रिसोर्स/डिप्लोयमेन्ट सिर्जना गर्न थप अनुमतिहरू आवश्यक पर्छन्।
यहाँका निर्देशन पालना गर्नुहोस्: [Foundry रिसोर्स क्विकस्टार्ट](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

चलाउनुहोस्: `az login`, आफ्नो सदस्यता छान्नुहोस्, त्यसपछि पाठ १७ को
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) लाई यहाँ प्रतिलिपि गर्नुहोस्: `.env` उक्त पाठको डाइरेक्टरीमा:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

Agent Framework लाई
पाठ्यक्रमभर प्रयोग हुने वातावरणमा थप्नुको सट्टा पाठका निश्चित गरिएका आवश्यक प्याकेजहरू इन्स्टल गर्नुहोस्। उदाहरणहरूले Python मा `AzureCliCredential` र .NET मा
`DefaultAzureCredential` प्रयोग गर्छन्। डिप्लोय गरिएका एप्लिकेसनहरूका लागि व्यवस्थित
पहिचान स्पष्ट रूपमा कन्फिगर गर्नुहोस्। मोडेल API कुञ्जी वा GitHub प्रमाणीकरण विवरण आवश्यक पर्दैन।

## अफलाइन / लोकल प्रदायकहरू

यदि तपाईं क्लाउड सदस्यता प्रयोग गर्न चाहनुहुन्न भने, मिल्दो खुला मोडेलहरू सिधै आफ्नै उपकरणमा चलाउन सक्नुहुन्छ:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - Microsoft को उपकरणमै चल्ने रनटाइम। यसले स्वचालित रूपमा सबैभन्दा राम्रो कार्यान्वयन प्रदायक (NPU, GPU वा CPU) छान्छ र OpenAI-सँग मिल्दो एन्डपोइन्ट उपलब्ध गराउँछ, जसले गर्दा तपाईं यस पाठ्यक्रमका धेरैजसो नमुना कोड न्यूनतम परिवर्तनसहित पुनः प्रयोग गर्न सक्नुहुन्छ। सुरु गर्न हेर्नुहोस्: [Foundry Local दस्तावेज](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) वा यसबाट इन्स्टल गर्नुहोस्: `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - Llama, Phi, Mistral र Gemma जस्ता खुला मोडेलहरू लोकल रूपमा चलाउने लोकप्रिय विकल्प।

दुवै विकल्प प्रयोग गरिएका व्यावहारिक उदाहरणहरूका लागि हेर्नुहोस्: [पाठ १९: SLM हरूसँग निर्माण](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->