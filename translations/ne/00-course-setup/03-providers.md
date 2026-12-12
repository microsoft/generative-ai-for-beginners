# LLM प्रदायक छनोट र कन्फिगर गर्ने 🔑

असाइनमेन्टहरू **लाई** एक वा बढी ठूला भाषा मोडेलसँग काम गर्न पनि सेटअप गर्न सकिन्छ (LLM) OpenAI, Azure वा Hugging Face जस्ता समर्थित सेवा प्रदायकमार्फत। यी सेवाले _होस्ट गरिएको एन्डपोइन्ट_ (API) उपलब्ध गराउँछन्, जसलाई सही प्रमाणपत्रहरू प्रयोग गरेर प्रोग्राममार्फत पहुँच गर्न सकिन्छ (API कुञ्जी वा टोकन)। यस पाठ्यक्रममा हामी यी प्रदायकबारे चर्चा गर्छौँ:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) मुख्य GPT शृङ्खलासहितका विभिन्न मोडेलहरूका साथ।
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) उद्यम प्रयोगका लागि तयार OpenAI मोडेलहरू।
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) OpenAI, Meta, Mistral, Cohere, Microsoft लगायतका मोडेलहरूका लागि। एन्डपोइन्टले समर्थन गरेअनुसार Microsoft Entra ID वा स्रोत API कुञ्जीबाट प्रमाणीकरण गर्न सकिन्छ।
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) खुला-स्रोत मोडेल र इन्फरेन्स सर्भरका लागि
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) वा [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) यदि तपाईं आफ्नै उपकरणमा क्लाउड सदस्यता नलिई पूर्ण रूपमा अफलाइन मोडेल चलाउन चाहनुहुन्छ भने

**यी अभ्यासका लागि तपाईंले आफ्नै खाता प्रयोग गर्नुपर्नेछ**. असाइनमेन्टहरू ऐच्छिक छन्, त्यसैले आफ्नो रुचिअनुसार एक, सबै वा कुनै पनि प्रदायक सेटअप नगर्न सक्नुहुन्छ। साइन अपका लागि केही मार्गदर्शन:

| साइन अप | लागत | API कुञ्जी | प्लेग्राउन्ड | टिप्पणीहरू |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [मूल्य निर्धारण](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [परियोजनामा आधारित](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [कोड नलेखी, वेब](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | धेरै मोडेल उपलब्ध छन् |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [मूल्य निर्धारण](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK द्रुत सुरुवात](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studio द्रुत सुरुवात](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [पहिले नै पहुँचका लागि आवेदन दिनुपर्छ](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [मूल्य निर्धारण](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [परियोजना सेटअप](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry प्लेग्राउन्ड](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Azure सदस्यता आवश्यक; मोडेल/टुल शुल्क, परीक्षण योग्यता र कोटा जाँच्नुहोस् |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [मूल्य निर्धारण](https://huggingface.co/pricing) | [पहुँच टोकनहरू](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat मा सीमित मोडेलहरू छन्](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | निःशुल्क (तपाईंको उपकरणमै चल्छ) | आवश्यक छैन | [स्थानीय CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | पूर्ण रूपमा अफलाइन, OpenAI-सँग मिल्दो एन्डपोइन्ट |
| | | | | |

तलका निर्देशन पालना गरी _कन्फिगर गर्नुहोस्_ यस रिपोजिटरीलाई विभिन्न प्रदायकसँग प्रयोग गर्न। निश्चित प्रदायक आवश्यक पर्ने असाइनमेन्टको फाइलनाममा यीमध्ये एउटा ट्याग हुनेछ:

- `aoai` - Azure OpenAI एन्डपोइन्ट र कुञ्जी आवश्यक
- `oai` - OpenAI एन्डपोइन्ट र कुञ्जी आवश्यक
- `hf` - Hugging Face टोकन आवश्यक
- `githubmodels` - पुरानो फाइलनाम उपसर्ग; यी स्थानान्तरित नमुनाका लागि Microsoft Foundry Models एन्डपोइन्ट र कुञ्जी आवश्यक छन्

तपाईं एक, कुनै पनि होइन वा सबै प्रदायक कन्फिगर गर्न सक्नुहुन्छ। प्रमाणपत्र नभए सम्बन्धित असाइनमेन्टले त्रुटि देखाउनेछ।

## बनाउनुहोस् `.env` फाइल

हामी मान्छौँ कि तपाईंले माथिको मार्गदर्शन पढिसक्नुभएको छ, सम्बन्धित प्रदायकमा साइन अप गर्नुभएको छ र आवश्यक प्रमाणीकरण प्रमाणपत्रहरू प्राप्त गर्नुभएको छ (API_KEY वा टोकन)। Azure OpenAI को हकमा, तपाईंसँग Azure OpenAI Service को मान्य डिप्लोयमेन्ट पनि छ भन्ने हामी मान्छौँ (एन्डपोइन्ट) जहाँ च्याट पूरा गर्न कम्तीमा एउटा GPT मोडेल डिप्लोय गरिएको छ।

अर्को चरण भनेको आफ्नो **स्थानीय वातावरणीय चलहरू** यसरी कन्फिगर गर्नु हो:

1. रूट फोल्डरमा `.env.copy` यो सामग्री भएको फाइल खोज्नुहोस्:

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

2. त्यो फाइललाई `.env` तलको कमान्ड प्रयोग गरेर प्रतिलिपि गर्नुहोस्। यो फाइल _gitignore गरिएको छ_, जसले गोप्य जानकारी सुरक्षित राख्छ।

   ```bash
   cp .env.copy .env
   ```

3. मानहरू भर्नुहोस् (को दायाँपट्टिका प्लेसहोल्डरहरूलाई बदल्नुहोस् `=`) अर्को खण्डमा वर्णन गरिएअनुसार।

4. (विकल्प) GitHub Codespaces प्रयोग गर्नुहुन्छ भने, वातावरणीय चलहरूलाई यस रिपोजिटरीसँग सम्बन्धित _Codespaces गोप्य मानहरू_ का रूपमा सुरक्षित राख्ने विकल्प छ। त्यस अवस्थामा, स्थानीय .env फाइल सेटअप गर्नुपर्दैन। **तर ध्यान दिनुहोस्, यो विकल्प GitHub Codespaces प्रयोग गर्दा मात्र काम गर्छ.** Docker Desktop प्रयोग गर्नुहुन्छ भने पनि .env फाइल सेटअप गर्नुपर्नेछ।

## भर्नुहोस् `.env` फाइल

चलका नामहरूले के जनाउँछन् भन्ने बुझ्न तिनलाई छोटकरीमा हेरौँ:

| चल  | विवरण  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | यो तपाईंले आफ्नो प्रोफाइलमा सेटअप गरेको प्रयोगकर्ता पहुँच टोकन हो |
| OPENAI_API_KEY | यो Azure बाहेकका OpenAI एन्डपोइन्टका लागि सेवा प्रयोग गर्ने अनुमति कुञ्जी हो |
| AZURE_OPENAI_API_KEY | यो उक्त सेवा प्रयोग गर्ने अनुमति कुञ्जी हो |
| AZURE_OPENAI_ENDPOINT | यो Azure OpenAI स्रोतको डिप्लोय गरिएको एन्डपोइन्ट हो |
| AZURE_OPENAI_DEPLOYMENT | यो _पाठ निर्माण_ मोडेल डिप्लोयमेन्ट एन्डपोइन्ट हो |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | यो _पाठ एम्बेडिङ_ मोडेल डिप्लोयमेन्ट एन्डपोइन्ट हो |
| AZURE_INFERENCE_ENDPOINT | यो तपाईंको Microsoft Foundry स्रोतको आधार एन्डपोइन्ट हो (जस्तै `https://<resource-name>.services.ai.azure.com`); Microsoft Foundry Models का लागि प्रयोग गरिन्छ। नमुनाहरूले यसमा `/openai/v1/` थप्छन् |
| AZURE_INFERENCE_CREDENTIAL | यो तपाईंको Microsoft Foundry परियोजनाको API कुञ्जी हो |
| | |

नोट: पछिल्ला दुई Azure OpenAI चलहरूले च्याट पूरा गर्न प्रयोग हुने पूर्वनिर्धारित मोडेल जनाउँछन् (पाठ निर्माण) र भेक्टर खोजका (एम्बेडिङहरू) क्रमशः। तिनलाई सेट गर्ने निर्देशन सम्बन्धित असाइनमेन्टमा दिइनेछ।

## Azure OpenAI कन्फिगर गर्नुहोस्: पोर्टलबाट

> **नोट:** Azure OpenAI Service अब [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)को हिस्सा हो। स्रोत र डिप्लोयमेन्टहरू अझै Azure Portal मा देखिन्छन्, तर दैनिक मोडेल व्यवस्थापन (डिप्लोयमेन्ट, प्लेग्राउन्ड र अनुगमन) अब पुरानो छुट्टै “Azure OpenAI Studio” को सट्टा Foundry पोर्टलमा हुन्छ।

Azure OpenAI एन्डपोइन्ट र कुञ्जीका मानहरू [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) मा भेटिन्छन्, त्यसैले त्यहीँबाट सुरु गरौँ।

1. जानुहोस् [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. क्लिक गर्नुहोस् **Keys and Endpoint** साइडबारको विकल्प (बायाँपट्टिको मेनुमा).
1. क्लिक गर्नुहोस् **Show Keys** — त्यसपछि तपाईंले KEY 1, KEY 2 र Endpoint देख्नुहुनेछ।
1. KEY 1 को मान प्रयोग गर्नुहोस् AZURE_OPENAI_API_KEY
1. Endpoint को मान प्रयोग गर्नुहोस् AZURE_OPENAI_ENDPOINT

अब हामीले डिप्लोय गरेका निश्चित मोडेलका एन्डपोइन्ट चाहिन्छ।

1. क्लिक गर्नुहोस् **Model deployments** साइडबारको विकल्प (बायाँपट्टिको मेनुमा) Azure OpenAI स्रोतका लागि।
1. गन्तव्य पृष्ठमा क्लिक गर्नुहोस् **Go to Microsoft Foundry portal** (वा **Manage Deployments**, तपाईंको स्रोतको प्रकारअनुसार)

यसले तपाईंलाई Microsoft Foundry पोर्टलमा लैजान्छ, जहाँ तल वर्णन गरिएका अन्य मानहरू भेटिन्छन्।

## Azure OpenAI कन्फिगर गर्नुहोस्: Microsoft Foundry पोर्टलबाट

1. जानुहोस् [Microsoft Foundry पोर्टलमा](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **आफ्नो स्रोतबाट** माथि वर्णन गरिएअनुसार।
1. क्लिक गर्नुहोस् **Deployments** ट्याब (साइडबारको बायाँपट्टि) हाल डिप्लोय गरिएका मोडेलहरू हेर्न।
1. तपाईंले चाहेको मोडेल डिप्लोय गरिएको छैन भने, प्रयोग गर्नुहोस् **Deploy model** बाट डिप्लोय गर्न [मोडेल क्याटलग](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. तपाईंलाई एउटा _पाठ-निर्माण_ मोडेल चाहिन्छ — हामी यो सिफारिस गर्छौँ: **gpt-5-mini**
1. तपाईंलाई एउटा _पाठ-एम्बेडिङ_ मोडेल चाहिन्छ — हामी यो सिफारिस गर्छौँ **text-embedding-3-small**

अब वातावरणीय चलहरूलाई प्रयोग गरिएको _डिप्लोयमेन्ट नाम_ अनुसार अद्यावधिक गर्नुहोस्। स्पष्ट रूपमा नबदल्नुभएको भए, यो सामान्यतया मोडेलको नामसँग मिल्छ। उदाहरणका लागि, तपाईंसँग यस्तो हुन सक्छ:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**.env फाइल सकेपछि सुरक्षित गर्न नबिर्सनुहोस्**. अब फाइल बन्द गरेर नोटबुक चलाउने निर्देशनमा फर्कन सक्नुहुन्छ।

## OpenAI कन्फिगर गर्नुहोस्: प्रोफाइलबाट

तपाईंको OpenAI API कुञ्जी [OpenAI खातामा](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst)भेटिन्छ। खाता छैन भने, खाता खोलेर API कुञ्जी बनाउन सक्नुहुन्छ। कुञ्जी पाएपछि त्यसलाई भर्न प्रयोग गर्न सक्नुहुन्छ `OPENAI_API_KEY` चलमा `.env` फाइल।

## Hugging Face कन्फिगर गर्नुहोस्: प्रोफाइलबाट

तपाईंको Hugging Face टोकन प्रोफाइलको [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst)अन्तर्गत भेटिन्छ। यी टोकन सार्वजनिक रूपमा पोस्ट वा साझा नगर्नुहोस्। यसको सट्टा, यस परियोजनाका लागि नयाँ टोकन बनाएर त्यसलाई `.env` चलअन्तर्गतको `HUGGING_FACE_API_KEY` फाइलमा प्रतिलिपि गर्नुहोस्। _नोट:_ प्राविधिक रूपमा यो API कुञ्जी होइन, तर प्रमाणीकरणका लागि प्रयोग हुन्छ। एकरूपताका लागि हामी यही नामकरण परम्परा कायम राख्दैछौँ।

## Microsoft Foundry Models कन्फिगर गर्नुहोस्: पोर्टलबाट

> **नोट:** Microsoft Foundry Models मा धेरै प्रदायकका मोडेलहरूको क्याटलग छ। प्रयोग निःशुल्क नै हुन्छ भन्ने छैन: सदस्यता बिलिङ, मोडेल मूल्य र कोटा जाँच्नुहोस्। पाठ्यक्रमका विद्यमान नमुनाहरूले स्रोतको `/openai/v1/` एन्डपोइन्टमार्फत मानक OpenAI SDK प्रयोग गर्छन्।

1. जानुहोस् [Microsoft Foundry मा](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) र सिर्जना गर्नुहोस् (वा खोल्नुहोस्) एउटा Foundry परियोजना।
1. हेर्नुहोस् [मोडेल क्याटलग](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) र कुनै मोडेल डिप्लोय गर्नुहोस्, उदाहरणका लागि `gpt-5-mini`.
1. परियोजनाको **Overview** पृष्ठमा, प्रतिलिपि गर्नुहोस् **एन्डपोइन्ट** र **API कुञ्जी**.
1. कुञ्जीको मान प्रयोग गर्नुहोस् `AZURE_INFERENCE_CREDENTIAL` र स्रोतको आधार URL प्रयोग गर्नुहोस् `AZURE_INFERENCE_ENDPOINT` आफ्नो `.env` फाइलमा — केवल `https://<resource-name>.services.ai.azure.com`; कुनै पनि `/models` वा `/api/projects/...` प्रत्यय नराख्नुहोस्। नमुनाहरूले यसमा `/openai/v1/` थप्छन् र प्रयोग गर्छन् `openai` SDK, त्यसैले यही एन्डपोइन्टले OpenAI मोडेलहरूमा काम गर्छ (जस्तै `gpt-5-mini`) र क्याटलगका अन्य मोडेलहरूमा पनि (जस्तै `Llama-3.3-70B-Instruct`).

### पाठ १७: कुञ्जीबिनाको एजेन्ट सेटअप

[पाठ १७](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) प्रयोग गर्छ **परियोजनाको
एन्डपोइन्ट**, माथिको स्रोत आधार URL होइन। यसका लागि Python 3.12+ (वा .NET 8
SDK), एउटा मोडेल डिप्लोयमेन्ट र **Foundry User** भूमिका भएको Entra पहिचान चाहिन्छ
(पहिले **Azure AI User**) मा रहेको
उपयुक्त स्कोपमा। स्रोत/डिप्लोयमेन्ट सिर्जना गर्न थप अनुमतिहरू आवश्यक हुन्छन्।
पालना गर्नुहोस् [Foundry स्रोतको द्रुत सुरुवात निर्देशिका](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

चलाउनुहोस् `az login`, आफ्नो सदस्यता छान्नुहोस्, त्यसपछि पाठ १७ को प्रतिलिपि गर्नुहोस्
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) मा `.env` त्यो पाठको डाइरेक्टरीमा:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

पाठ्यक्रमभरि प्रयोग हुने वातावरणमा Agent Framework थप्नुको सट्टा पाठका लागि निश्चित गरिएका आवश्यकताहरू स्थापना गर्नुहोस्। उदाहरणहरूले Python मा
र `AzureCliCredential` प्रयोग गर्छन्
`DefaultAzureCredential` । डिप्लोय गरिएका अनुप्रयोगका लागि, व्यवस्थित
पहिचान स्पष्ट रूपमा कन्फिगर गर्नुहोस्। मोडेल API कुञ्जी वा GitHub प्रमाणपत्र आवश्यक छैन।

## अफलाइन / स्थानीय प्रदायकहरू

क्लाउड सदस्यता नै नलिई खुला मोडेलहरू आफ्नै उपकरणमा सिधै चलाउन चाहनुहुन्छ भने:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - Microsoft को उपकरणमै चल्ने रनटाइम। यसले स्वचालित रूपमा उत्तम कार्यान्वयन प्रदायक (NPU, GPU वा CPU) छान्छ र OpenAI-सँग मिल्दो एन्डपोइन्ट उपलब्ध गराउँछ। त्यसैले यस पाठ्यक्रमका धेरैजसो नमुना कोडमा थोरै परिवर्तन गरेर पुनः प्रयोग गर्न सकिन्छ। सुरु गर्न [Foundry Local का दस्तावेज](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) हेर्नुहोस्, वा यसरी स्थापना गर्नुहोस् `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - Llama, Phi, Mistral र Gemma जस्ता खुला मोडेल स्थानीय रूपमा चलाउने अर्को लोकप्रिय विकल्प।

हेर्नुहोस् [पाठ १९: SLM प्रयोग गरेर निर्माण](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) दुवै विकल्प प्रयोग गर्ने व्यावहारिक उदाहरणहरूका लागि।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->